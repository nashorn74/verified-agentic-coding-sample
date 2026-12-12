import json
import re
from datetime import UTC, datetime
from decimal import Decimal
from typing import Annotated
from uuid import uuid4

from fastapi import APIRouter, Depends, Request, Response
from fastapi.concurrency import run_in_threadpool
from fastapi.responses import JSONResponse
from psycopg.errors import ExclusionViolation
from sqlalchemy import select
from sqlalchemy.exc import IntegrityError
from sqlalchemy.orm import Session

from app.database import get_session
from app.models import BOOKING_OVERLAP_CONSTRAINT, Booking, Resource, User


router = APIRouter(prefix="/api/resources")
DatabaseSession = Annotated[Session, Depends(get_session)]

WIRE_TIME = re.compile(
    r"[0-9]{4}-[0-9]{2}-[0-9]{2}T[0-9]{2}:[0-9]{2}:[0-9]{2}"
    r"(?:Z|[+-](?:[01][0-9]|2[0-3]):[0-5][0-9])"
)
MIN_INSTANT = datetime(2000, 1, 1, tzinfo=UTC)
MAX_INSTANT = datetime(2100, 1, 1, tzinfo=UTC)


def parse_instant(value: str) -> datetime | None:
    if not WIRE_TIME.fullmatch(value) or value.endswith("-00:00"):
        return None
    try:
        instant = datetime.fromisoformat(value).astimezone(UTC)
    except (ValueError, OverflowError):
        return None
    return instant if MIN_INSTANT <= instant < MAX_INSTANT else None


def wire_instant(instant: datetime) -> str:
    return instant.astimezone(UTC).isoformat(timespec="seconds").replace("+00:00", "Z")


def booking_body(booking: Booking) -> dict[str, str]:
    return {
        "id": booking.id,
        "resource_id": booking.resource_id,
        "start_at": wire_instant(booking.start_at),
        "end_at": wire_instant(booking.end_at),
    }


def error(status: int, code: str) -> JSONResponse:
    return JSONResponse({"error": {"code": code}}, status_code=status)


def resource_exists(session: Session, resource_id: str) -> bool:
    return "\x00" not in resource_id and session.get(Resource, resource_id) is not None


def validate_caller_and_resource(
    session: Session, caller_ids: list[str], resource_id: str
) -> JSONResponse | None:
    if len(caller_ids) > 1:
        return error(400, "invalid_request")
    if not caller_ids or not caller_ids[0].strip():
        return error(400, "missing_user_id")
    caller_id = caller_ids[0]
    if "\x00" in caller_id or session.get(User, caller_id) is None:
        return error(400, "unknown_user_id")
    if not resource_exists(session, resource_id):
        return error(404, "resource_not_found")
    return None


def reject_non_json_constant(value: str) -> None:
    raise ValueError(f"Invalid JSON constant: {value}")


def save_booking(session: Session, booking: Booking) -> JSONResponse:
    body = booking_body(booking)
    try:
        # Concurrent plain inserts can deadlock inside the exclusion check.
        # Serialize writes to this resource until the insert commits or rolls back.
        session.execute(
            select(Resource.id)
            .where(Resource.id == booking.resource_id)
            .with_for_update(key_share=True)
        )
        session.add(booking)
        session.commit()
    except IntegrityError as exc:
        session.rollback()
        if (
            isinstance(exc.orig, ExclusionViolation)
            and exc.orig.diag.constraint_name == BOOKING_OVERLAP_CONSTRAINT
        ):
            return error(409, "booking_overlap")
        raise
    return JSONResponse(body, status_code=201)


@router.get("")
def list_resources(session: DatabaseSession) -> dict[str, list[dict[str, str]]]:
    resources = sorted(session.scalars(select(Resource)), key=lambda row: (row.name, row.id))
    return {"resources": [{"id": row.id, "name": row.name} for row in resources]}


@router.get("/{resource_id}/bookings")
def list_bookings(resource_id: str, session: DatabaseSession) -> Response:
    if not resource_exists(session, resource_id):
        return error(404, "resource_not_found")
    statement = (
        select(Booking).where(Booking.resource_id == resource_id).order_by(Booking.start_at)
    )
    return JSONResponse({"bookings": [booking_body(row) for row in session.scalars(statement)]})


@router.post("/{resource_id}/bookings", status_code=201)
async def create_booking(resource_id: str, request: Request, session: DatabaseSession) -> Response:
    caller_ids = request.headers.getlist("x-user-id")
    failure = await run_in_threadpool(validate_caller_and_resource, session, caller_ids, resource_id)
    if failure is not None:
        return failure

    media_type = request.headers.get("content-type", "").partition(";")[0]
    if media_type.strip().lower() != "application/json":
        return error(400, "invalid_request")
    try:
        body = json.loads(
            await request.body(), parse_int=Decimal, parse_constant=reject_non_json_constant
        )
    except (ValueError, RecursionError):
        return error(400, "invalid_request")
    if not isinstance(body, dict):
        return error(400, "invalid_request")
    start, end = body.get("start_at"), body.get("end_at")
    if not isinstance(start, str) or not isinstance(end, str):
        return error(400, "invalid_request")

    start_at = parse_instant(start)
    if start_at is None:
        return error(422, "invalid_start_at")
    end_at = parse_instant(end)
    if end_at is None:
        return error(422, "invalid_end_at")
    if end_at <= start_at:
        return error(422, "invalid_time_range")

    booking = Booking(
        id=str(uuid4()), resource_id=resource_id, user_id=caller_ids[0],
        start_at=start_at, end_at=end_at,
    )
    return await run_in_threadpool(save_booking, session, booking)

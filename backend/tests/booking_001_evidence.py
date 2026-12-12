"""Opt-in API evidence for BOOKING-001. Run this file explicitly with pytest."""

import traceback

import pytest
from fastapi.testclient import TestClient
from sqlalchemy import func, select
from sqlalchemy.orm import Session

from app.main import create_app
from app.models import Booking, Resource, User
from test_booking_create import CALLER, ROOM_A, assert_error, database


@pytest.mark.parametrize("shape", ["array", "object"])
def test_booking_001_nested_json_returns_invalid_request(database, monkeypatch, shape):
    monkeypatch.setattr("app.main.create_database_engine", lambda: database)
    app = create_app()

    async def observe_exception(scope, receive, send):
        try:
            await app(scope, receive, send)
        except RecursionError as exc:
            for frame in traceback.extract_tb(exc.__traceback__):
                if frame.filename.endswith("/app/booking_routes.py"):
                    print(f"{frame.filename}:{frame.lineno} in {frame.name}: {frame.line}")
            print(f"{type(exc).__name__}: {exc}")
            raise

    depth = 100_000
    if shape == "array":
        shallow = b"[]"
        nested = b"[" * depth + b"]" * depth
    else:
        shallow = b'{"a":null}'
        nested = b'{"a":' * depth + b"null" + b"}" * depth
    headers = {**CALLER, "Content-Type": "application/json"}

    with Session(database) as session:
        assert session.get(User, CALLER["X-User-Id"]) is not None
        assert session.get(Resource, "room-a") is not None
        before = session.scalar(select(func.count()).select_from(Booking))
    assert before == 0

    with TestClient(observe_exception, raise_server_exceptions=False) as client:
        control = client.post(ROOM_A, headers=headers, content=shallow)
        print(f"{shape} shallow control: HTTP {control.status_code}, body={control.text!r}")
        assert_error(control, 400, "invalid_request")
        result = client.post(ROOM_A, headers=headers, content=nested)

    with Session(database) as session:
        after = session.scalar(select(func.count()).select_from(Booking))
    print(
        f"{shape}, depth={depth}, bytes={len(nested)}: HTTP {result.status_code}, "
        f"Content-Type={result.headers.get('content-type')!r}, body={result.text!r}; "
        f"bookings before={before}, after={after}"
    )
    assert after == before
    assert_error(result, 400, "invalid_request")

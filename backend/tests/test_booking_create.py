import json
from concurrent.futures import ThreadPoolExecutor
from datetime import datetime
from pathlib import Path
from threading import Barrier
from uuid import uuid4

import pytest
from alembic import command
from alembic.config import Config
from fastapi import Request
from fastapi.testclient import TestClient
from sqlalchemy import create_engine, delete, select, text
from sqlalchemy.orm import Session
from sqlalchemy.schema import CreateSchema, DropSchema

from app.database import create_database_engine, get_session
from app.main import create_app
from app.models import Booking, Resource, User
from app.settings import database_url


RESOURCES = "/api/resources"
ROOM_A = f"{RESOURCES}/room-a/bookings"
ROOM_B = f"{RESOURCES}/room-b/bookings"
MISSING_ROOM = f"{RESOURCES}/room-missing/bookings"
CALLER = {"X-User-Id": "user-1"}


@pytest.fixture
def database():
    schema = f"booking_test_{uuid4().hex}"
    admin = create_database_engine()
    engine = create_engine(
        database_url(),
        connect_args={"options": f"-csearch_path={schema},public -ctimezone=America/Los_Angeles"},
    )
    with admin.begin() as connection:
        connection.execute(CreateSchema(schema))
    try:
        backend = Path(__file__).resolve().parents[1]
        config = Config(str(backend / "alembic.ini"))
        config.set_main_option("script_location", str(backend / "alembic"))
        config.set_main_option("path_separator", "os")
        config.attributes["version_table_schema"] = schema
        with engine.begin() as connection:
            config.attributes["connection"] = connection
            command.upgrade(config, "head")
        yield engine
    finally:
        engine.dispose()
        try:
            with admin.begin() as connection:
                connection.execute(DropSchema(schema, cascade=True))
        finally:
            admin.dispose()


@pytest.fixture
def client(database, monkeypatch):
    monkeypatch.setattr("app.main.create_database_engine", lambda: database)
    with TestClient(create_app()) as client:
        yield client


def utc(time, date="2027-01-15"):
    time_with_seconds = time if len(time) == 8 else f"{time}:00"
    return f"{date}T{time_with_seconds}Z"


def post(client, start, end, path=ROOM_A, headers=CALLER):
    return client.post(path, headers=headers, json={"start_at": start, "end_at": end})


def reserve(client, start="10:00", end="11:00", path=ROOM_A):
    response = post(client, utc(start), utc(end), path)
    assert response.status_code == 201, response.text
    result = response.json()
    assert isinstance(result["id"], str) and result["id"]
    return result


def assert_error(response, status, code):
    assert response.status_code == status, response.text
    assert response.json() == {"error": {"code": code}}


def persisted_bookings(database, resource="room-a"):
    with Session(database) as session:
        query = select(Booking).where(Booking.resource_id == resource).order_by(Booking.start_at)
        return list(session.scalars(query))


def test_req_01_create_persists_booking_and_lists_it_only_for_the_resource(client, database):
    assert client.get(RESOURCES).json() == {
        "resources": [{"id": "room-a", "name": "Room A"}, {"id": "room-b", "name": "Room B"}]
    }
    with Session(database) as session:
        assert [(user.id, user.name) for user in session.scalars(select(User).order_by(User.id))] == [
            ("user-1", "Alice"), ("user-2", "Bob"),
        ]
    assert client.get(ROOM_A).json() == {"bookings": []}
    created = reserve(client)
    assert created == {
        "id": created["id"], "resource_id": "room-a",
        "start_at": utc("10:00"), "end_at": utc("11:00"),
    }
    saved, = persisted_bookings(database)
    assert (saved.id, saved.resource_id, saved.user_id) == (created["id"], "room-a", "user-1")
    assert (saved.start_at, saved.end_at) == (
        datetime.fromisoformat(utc("10:00")), datetime.fromisoformat(utc("11:00")),
    )
    assert client.get(ROOM_A).json() == {"bookings": [created]}
    assert client.get(ROOM_B).json() == {"bookings": []}


def test_req_02_invalid_ranges_leave_an_empty_resource_unchanged(client, database):
    for start, end in [("10:00", "10:00"), ("10:00", "09:59")]:
        assert_error(post(client, utc(start), utc(end)), 422, "invalid_time_range")
        assert persisted_bookings(database) == []
    reserve(client, "10:00", "10:01")


def test_req_02_invalid_ranges_inside_an_existing_booking_take_precedence(client, database):
    original = reserve(client)
    for start, end in [("10:30", "10:30"), ("10:45", "10:30")]:
        assert_error(post(client, utc(start), utc(end)), 422, "invalid_time_range")
        assert [row.id for row in persisted_bookings(database)] == [original["id"]]


def test_req_02_range_order_compares_instants_across_offsets(client, database):
    start = "2027-01-15T11:00:00+01:00"
    assert_error(post(client, start, utc("10:00")), 422, "invalid_time_range")
    assert persisted_bookings(database) == []
    assert post(client, start, utc("10:30")).status_code == 201


def test_req_03_overlapping_bookings_for_one_resource_are_rejected(client, database):
    original = reserve(client)
    ranges = [
        ("09:30", "10:30"), ("10:30", "11:30"), ("10:15", "10:45"),
        ("09:30", "11:30"), ("10:00", "11:00"),
    ]
    for start, end in ranges:
        assert_error(post(client, utc(start), utc(end)), 409, "booking_overlap")
        assert [row.id for row in persisted_bookings(database)] == [original["id"]]
    reserve(client, path=ROOM_B)


def test_req_04_bookings_can_touch_either_end_of_an_existing_booking(client):
    original = reserve(client)
    after = reserve(client, "11:00", "12:00")
    before = reserve(client, "09:00", "10:00")
    assert client.get(ROOM_A).json() == {"bookings": [before, original, after]}


def concurrent_rounds(client, database, second_range, expected_statuses):
    # Release both POSTs together, then let validation proceed only after
    # both requests have checked out independent PostgreSQL connections.
    connection_barrier = Barrier(2, timeout=10)
    request_barrier = Barrier(2, timeout=10)
    backend_pids = []

    def synchronized_session(request: Request):
        with Session(database) as session:
            if request.method == "POST":
                backend_pids.append(session.scalar(text("SELECT pg_backend_pid()")))
                connection_barrier.wait()
            yield session

    def send(path, start, end):
        request_barrier.wait()
        return post(client, utc(start), utc(end), path)

    client.app.dependency_overrides[get_session] = synchronized_session
    try:
        with ThreadPoolExecutor(max_workers=2) as pool:
            for round_number in range(50):
                resource_id = f"concurrent-{round_number}"
                with Session(database) as session, session.begin():
                    session.add(Resource(id=resource_id, name=resource_id))
                path = f"{RESOURCES}/{resource_id}/bookings"
                backend_pids.clear()
                first = pool.submit(send, path, "10:00", "11:00")
                second = pool.submit(send, path, *second_range)
                responses = [first.result(timeout=15), second.result(timeout=15)]

                assert len(backend_pids) == len(set(backend_pids)) == 2
                assert sorted(response.status_code for response in responses) == expected_statuses, (
                    f"round {round_number}: {[response.text for response in responses]}"
                )
                winners = []
                for response in responses:
                    if response.status_code == 201:
                        winners.append(response.json())
                    else:
                        assert_error(response, 409, "booking_overlap")
                winners.sort(key=lambda row: row["start_at"])
                assert client.get(path).json() == {"bookings": winners}
                assert [row.id for row in persisted_bookings(database, resource_id)] == [
                    row["id"] for row in winners
                ]
    finally:
        del client.app.dependency_overrides[get_session]


def test_req_05_concurrent_overlapping_pair_has_exactly_one_winner(client, database):
    concurrent_rounds(client, database, ("10:30", "11:30"), [201, 409])


def test_req_04_concurrent_touching_pair_persists_both_bookings(client, database):
    concurrent_rounds(client, database, ("11:00", "12:00"), [201, 201])


def test_req_05_concurrent_separate_pair_persists_both_bookings(client, database):
    concurrent_rounds(client, database, ("13:00", "14:00"), [201, 201])


def test_req_06_overlap_has_exact_http_error_and_preserves_original(client, database):
    original = reserve(client)
    result = post(client, utc("10:30"), utc("11:30"), headers={"X-User-Id": "user-2"})
    assert_error(result, 409, "booking_overlap")
    assert [row.id for row in persisted_bookings(database)] == [original["id"]]


def test_req_07_database_column_types_storage_and_utc_responses(client, database):
    with database.connect() as connection:
        assert connection.execute(text("SHOW TIME ZONE")).scalar_one() == "America/Los_Angeles"
        column_types = dict(connection.execute(text("""
            SELECT column_name, data_type FROM information_schema.columns
            WHERE table_schema = current_schema() AND table_name = 'bookings'
            AND column_name IN ('start_at', 'end_at')
        """)).all())
    assert column_types == {"start_at": "timestamp with time zone", "end_at": "timestamp with time zone"}

    response = post(client, "2027-01-15T11:00:00+01:00", "2027-01-15T12:00:00+01:00")
    assert response.status_code == 201, response.text
    created = response.json()
    assert (created["start_at"], created["end_at"]) == (utc("10:00"), utc("11:00"))
    assert client.get(ROOM_A).json() == {"bookings": [created]}
    saved, = persisted_bookings(database)
    assert (saved.start_at, saved.end_at) == (
        datetime.fromisoformat(utc("10:00")), datetime.fromisoformat(utc("11:00")),
    )
    response = post(client, "2027-01-15T05:30:00-05:00", "2027-01-15T06:30:00-05:00")
    assert_error(response, 409, "booking_overlap")
    response = post(client, "2027-01-15T06:00:00-05:00", "2027-01-15T07:00:00-05:00")
    assert response.status_code == 201, response.text


def test_req_07_berlin_daylight_saving_transition_compares_instants(client, database):
    response = post(client, "2027-03-28T01:30:00+01:00", "2027-03-28T03:30:00+02:00")
    assert response.status_code == 201, response.text
    created = response.json()
    start, end = "2027-03-28T00:30:00Z", "2027-03-28T01:30:00Z"
    assert (created["start_at"], created["end_at"]) == (start, end)
    saved, = persisted_bookings(database)
    assert (saved.start_at, saved.end_at) == (datetime.fromisoformat(start), datetime.fromisoformat(end))
    assert (saved.end_at - saved.start_at).total_seconds() == 3600
    assert_error(post(client, "2027-03-28T01:00:00Z", "2027-03-28T02:00:00Z"), 409, "booking_overlap")
    response = post(client, "2027-03-28T01:30:00Z", "2027-03-28T02:30:00Z")
    assert response.status_code == 201, response.text


def test_post_content_type_and_validation_precedence(client, database):
    valid_body = json.dumps({"start_at": utc("10:00"), "end_at": utc("11:00")})
    for headers in [CALLER, {**CALLER, "Content-Type": "text/plain"}]:
        assert_error(client.post(ROOM_A, headers=headers, content=valid_body), 400, "invalid_request")
        assert persisted_bookings(database) == []
    assert_error(client.post(MISSING_ROOM, content="{"), 400, "missing_user_id")
    assert_error(client.post(MISSING_ROOM, headers=CALLER, content="{"), 404, "resource_not_found")
    json_headers = {**CALLER, "Content-Type": "application/json"}
    assert_error(client.post(MISSING_ROOM, headers=json_headers, content="{"), 404, "resource_not_found")
    assert_error(client.post(ROOM_A, headers=json_headers, content="{"), 400, "invalid_request")
    assert persisted_bookings(database) == []
    response = client.post(
        ROOM_A, headers={**CALLER, "Content-Type": "Application/JSON; charset=utf-8"},
        content=valid_body,
    )
    assert response.status_code == 201, response.text


def test_post_caller_header_and_missing_resource_errors(client, database):
    for headers in ({}, {"X-User-Id": ""}, {"X-User-Id": " \t "}):
        assert_error(post(client, utc("10:00"), utc("11:00"), headers=headers), 400, "missing_user_id")
    for caller in ["unknown", "User-1", "user-1 ", " user-1"]:
        assert_error(
            post(client, utc("10:00"), utc("11:00"), headers={"X-User-Id": caller}),
            400, "unknown_user_id",
        )
    duplicate = [("X-User-Id", "user-1"), ("x-user-id", "user-1")]
    assert_error(post(client, utc("10:00"), utc("11:00"), headers=duplicate), 400, "invalid_request")
    assert_error(client.get(MISSING_ROOM), 404, "resource_not_found")
    assert_error(post(client, utc("10:00"), utc("11:00"), MISSING_ROOM), 404, "resource_not_found")
    assert persisted_bookings(database) == []


def test_post_body_shape_precedes_time_validation_and_unknown_fields_are_ignored(client, database):
    start, end = utc("10:00"), utc("11:00")
    invalid_bodies = [
        [], {"end_at": end}, {"start_at": None, "end_at": end},
        {"start_at": 10, "end_at": end}, {"start_at": "bad"},
        {"start_at": start, "end_at": None}, {"start_at": start, "end_at": False},
    ]
    for body in invalid_bodies:
        assert_error(client.post(ROOM_A, headers=CALLER, json=body), 400, "invalid_request")
        assert persisted_bookings(database) == []
    response = client.post(ROOM_A, headers={"X-User-Id": "user-2"}, json={
        "start_at": start, "end_at": end, "resource_id": "room-b", "user_id": "user-1",
    })
    assert response.status_code == 201, response.text
    saved, = persisted_bookings(database)
    assert (saved.resource_id, saved.user_id) == ("room-a", "user-2")
    assert persisted_bookings(database, "room-b") == []


def test_post_rejects_invalid_time_strings_without_persisting(client, database):
    invalid_starts = [
        "", "2027-01-15T10:00:00z", "2027-01-15t10:00:00Z", "2027-01-15T10:00:00-00:00",
        "2027-01-15T10:00:60Z", "2027-01-15T10:00:00.001Z", "1999-01-15T10:00:00Z",
        "2027-01-15T10:00:00", "2027-02-29T10:00:00Z", "2027-01-15T10:00:00+01:60",
        "2027-01-15T10:00:00+24:00", "0001-01-01T00:00:00+01:00",
    ]
    for start in invalid_starts:
        assert_error(post(client, start, utc("11:00")), 422, "invalid_start_at")
        assert persisted_bookings(database) == []
    assert_error(post(client, "bad", "also bad"), 422, "invalid_start_at")
    assert_error(post(client, utc("10:00"), "2027-01-15T11:00:00.001Z"), 422, "invalid_end_at")
    assert persisted_bookings(database) == []


def test_post_wire_range_limits_apply_after_offset_conversion(client, database):
    response = post(client, "2000-01-01T01:00:00+01:00", "2000-01-01T00:01:00Z")
    assert response.status_code == 201, response.text
    assert response.json()["start_at"] == "2000-01-01T00:00:00Z"
    upper = post(client, "2099-12-31T23:59:59Z", "2099-12-31T19:00:00-05:00", ROOM_B)
    assert_error(upper, 422, "invalid_end_at")
    assert persisted_bookings(database, "room-b") == []


def test_get_resources_empty_and_sorted_by_name_then_id_in_code_point_order(client, database):
    with Session(database) as session, session.begin():
        session.execute(delete(Resource))
    response = client.get(RESOURCES)
    assert response.status_code == 200
    assert response.json() == {"resources": []}
    with Session(database) as session, session.begin():
        session.add_all(Resource(id=resource_id, name=name) for resource_id, name in [
            ("room-b", "Room B"), ("room-z", "Lobby"), ("room-a", "Room A"), ("room-y", "Lobby"),
        ])
    unknown = {"X-User-Id": "unknown"}
    response = client.get(RESOURCES, headers=unknown)
    assert response.status_code == 200
    assert response.json() == {"resources": [
        {"id": "room-y", "name": "Lobby"}, {"id": "room-z", "name": "Lobby"},
        {"id": "room-a", "name": "Room A"}, {"id": "room-b", "name": "Room B"},
    ]}
    with Session(database) as session, session.begin():
        session.add_all([
            Resource(id="r-accent", name="Átrium"), Resource(id="r-lower", name="lobby"),
            Resource(id="R-A", name="Lobby"),
        ])
    response = client.get(RESOURCES)
    assert [row["id"] for row in response.json()["resources"]] == [
        "R-A", "room-y", "room-z", "room-a", "room-b", "r-lower", "r-accent",
    ]


def test_get_bookings_ignores_caller_filters_resource_and_sorts_by_start(client):
    late = reserve(client, "14:00:05", "15:00:06")
    early = reserve(client, "10:00", "11:00")
    other = reserve(client, "12:00", "13:00", ROOM_B)
    unknown = {"X-User-Id": "unknown"}
    response = client.get(ROOM_A, headers=unknown)
    assert response.status_code == 200
    assert response.json() == {"bookings": [early, late]}
    assert client.get(ROOM_B, headers=unknown).json() == {"bookings": [other]}

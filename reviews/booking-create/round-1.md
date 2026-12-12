# Booking create: review round 1

- Reviewed commit: `b3324355400696b1562511bbdc621be2bf43cf1a` (branch `feature/booking-create`, compared against `main`)
- Spec: `docs/specs/booking-create.md` at the reviewed commit
- Role: reviewer
- Agent: Claude Code 2.1.346, Claude Opus 5.5
- Evidence: [`evidence/booking-create/P09.md`](../../evidence/booking-create/P09.md)
- Independence: this round was written without reading `docs/specs/booking-create-notes.md`, `docs/prompts/`, `evidence/booking-create/` (other than writing P09.md), or the pull request description. Sources were the spec, the code and tests at the reviewed commit, and what I observed by running them.

## Method

1. I read the spec, the backend (`booking_routes.py`, `models.py`, migration `0002`, `alembic/env.py`), the screen (`App.tsx`), and both test files.
2. I ran both suites as the README documents. Backend: 20 passed. Frontend: `tsc --noEmit` clean, 18 passed.
3. I ran mutation checks to answer "would the tests fail if the requirement were not met?" Each mutant was a changed copy of one or more files in a scratch directory, bind-mounted read-only over the repository file inside a throwaway container. The repository was not modified. The backend had six mutants (M1–M6) and the screen had two (F1–F2). See the table below.
4. I ran live probes against the running uvicorn server and PostgreSQL. These covered the three concurrent pairs, 50 rounds each, plus REQ-02/REQ-07 spot checks and error-contract probes. Afterwards I deleted the probe rows, which restored the dev database to its prior empty `bookings` table.

### Mutation results

| Mutant | Change | Tests that failed | Verdict |
| --- | --- | --- | --- |
| M1 | Exclusion constraint removed (migration and model) | REQ-03, REQ-05 overlapping pair, REQ-06, both REQ-07 | Killed |
| M2 | Constraint and row lock removed. Replaced by an application-level check-then-insert under READ COMMITTED (the classic race) | `test_req_05_concurrent_overlapping_pair_has_exactly_one_winner` only. Repeated 10 times, it failed in round 0 every time | Killed |
| M3 | Range bounds `'[)'` changed to `'[]'` | Both REQ-04 tests and both REQ-07 tests | Killed |
| M4 | Columns `timestamp without time zone` | Migration fails, so 19 tests error | Killed |
| M5 | Supplied offset ignored (`replace(tzinfo=UTC)`) | REQ-02 offsets, both REQ-07 tests, wire range limits | Killed |
| M6 | `end <= start` changed to `end < start`, DB check constraint removed | All three REQ-02 tests | Killed |
| F1 | Screen: 409 message mapping removed | `shows the 409 conflict…` | Killed |
| F2 | Screen: re-fetch after 409 removed | `shows the 409 conflict…` | Killed |

## Findings

### BOOKING-001: Deeply nested JSON body returns 500 instead of `400 invalid_request`

- **Requirement:** Error contract. The table row "POST body is unreadable JSON, is not a JSON object, or lacks a string value for either required field" maps to `400 invalid_request` ("The booking request is invalid."). This is outside REQ-01 to REQ-07 but inside the spec's error contract.
- **Location:** `backend/app/booking_routes.py:130-135`, where `except ValueError` does not cover `RecursionError` from `json.loads`.
- **Claim:** A POST with a valid caller, an existing resource, `Content-Type: application/json`, and a deeply nested body fails inside `json.loads`. Example bodies are `[` ×100000 followed by `]` ×100000, or `{"a":` nested 100000 deep. The parser raises `RecursionError`, which is not a `ValueError` subclass. The exception escapes the handler and the server answers `500 Internal Server Error` with a plain-text body. The spec requires `400` with `{"error":{"code":"invalid_request"}}`: the array body is "not a JSON object", and the object body "lacks a string value" for the required fields. On the screen, a 500 maps to the unconfirmed-booking message, but the screen cannot produce such a body itself, so the user-visible impact is low. No booking is persisted. No test sends such a body. `test_post_content_type_and_validation_precedence` only covers `"{"` at `backend/tests/test_booking_create.py:274`.
- **Evidence:** In P09 §8, the live probe returned `nested arrays depth 100000: 500 'Internal Server Error'` and `nested objects depth 100000: 500 'Internal Server Error'`. In P09 §9, the backend log shows `File "/app/app/booking_routes.py", line 131, in create_booking` … `RecursionError: Stack overflow (used 8160 kB) while decoding a JSON array from a unicode string`. Truncated JSON, invalid UTF-8, and `NaN` all correctly return `400 invalid_request`.
- **How to verify:** With the stack up, run:
  `python3 -c "import sys; sys.stdout.buffer.write(b'['*100000 + b']'*100000)" | curl -s -i -X POST http://127.0.0.1:8000/api/resources/room-a/bookings -H 'X-User-Id: user-1' -H 'Content-Type: application/json' --data-binary @-`
  The current result is `HTTP/1.1 500`. The expected result is `400` with `{"error":{"code":"invalid_request"}}`.
- **Severity:** Low. It is a contract deviation on hostile or unusual input, with no data corruption and no impact on REQ-01 to REQ-07.
- **Confidence:** High.
- **Basis:** executed.

## Requirement coverage

| ID | Implementation satisfies it? | Would the existing tests fail if it did not? | Basis |
| --- | --- | --- | --- |
| REQ-01 | Yes. POST returns 201 with a UUID id. The row holds `user-1` from the header and the resource from the path, unknown body fields are ignored, and Room B stays empty. | Yes. `test_req_01_…` asserts the response, the persisted row (id, resource, user, instants), the next GET, and Room B. | Executed (suite). Inferred (assertion review). |
| REQ-02 | Yes. `end_at <= start_at` gives 422 after instant conversion (`booking_routes.py:148`). A DB `CHECK (start_at < end_at)` is a backstop. | Yes. M6 killed all three REQ-02 tests. M5 killed the cross-offset case. | Executed |
| REQ-03 | Yes. A GiST exclusion constraint on `(resource_id =, tstzrange(start_at,end_at,'[)') &&)` covers all five overlap shapes, and Room B is independent. | Yes. M1 killed `test_req_03_…`. | Executed |
| REQ-04 | Yes. Half-open `'[)'` ranges let a booking touch at either end, sequentially and concurrently. | Yes. M3 killed both REQ-04 tests (sequential and concurrent touching pair). | Executed |
| REQ-05 | Yes. Overlaps are enforced by the DB constraint, and per-resource writes are serialized by `SELECT … FOR NO KEY UPDATE` on the resource row (`booking_routes.py:86-90`). Through the live uvicorn server, the overlapping pair gave exactly one 201 and one 409 in 50/50 rounds, and the touching and separate pairs gave 201/201 in 50/50 rounds each. Persisted rows matched the winners. | Yes. The test uses two distinct backend PIDs and two barriers. It killed the check-then-insert race mutant (M2) in round 0 on 10/10 repetitions. | Executed |
| REQ-06 | Yes. An `ExclusionViolation` on the named constraint returns `409 {"error":{"code":"booking_overlap"}}`. The screen maps it to "This time overlaps an existing booking.", keeps the inputs, and re-fetches. | Yes. M1 killed `test_req_06_…`, and F1 and F2 killed the screen 409 test. | Executed |
| REQ-07 | Yes. Both columns are `timestamp with time zone` (checked in the live DB with `\d bookings`). Offsets are converted to UTC before comparison and storage, and responses are UTC `Z` regardless of session TimeZone (the test sets `America/Los_Angeles`). The −05:00 409/201 pair and the Berlin DST example all behave as specified, live and in tests. | Yes. M4 breaks the suite at migration, the column-type assertion at `test_booking_create.py:234` is direct, and M5 killed both REQ-07 tests. | Executed |

## Checked, no finding

- The POST validation order (caller header, resource, Content-Type, body shape, start, end, range, overlap) matches the spec. Duplicate `X-User-Id` gives `invalid_request`, blank or whitespace gives `missing_user_id`, and case and whitespace variants give `unknown_user_id` (`booking_routes.py:62-74, 120-149`). This was read and is also covered by passing tests.
- Content-Type is compared case-insensitively, and parameters are allowed (`booking_routes.py:127-129`).
- The time grammar rejects lowercase `t`/`z`, a missing offset, `-00:00`, second 60, fractional seconds, and out-of-range values after offset conversion. The exclusive upper bound `2100-01-01T00:00:00Z` is rejected (`booking_routes.py:23-38`). Inferred from reading, and confirmed by the passing tests.
- `GET /api/resources` sorts by name, then id, in Python code-point order. Empty results return `[]`. The bookings list orders by `start_at` and omits `user_id`.
- Both GET endpoints ignore `X-User-Id`.
- A rejected POST persists nothing. The live probes showed no stray rows, and the row count returned to 0 after cleanup.
- Screen behaviour:
  - Stale responses in an A → B → A sequence are ignored, using a request-identity ref plus `AbortController` (`App.tsx:96-128`).
  - Book and the resource selector are disabled while a POST is pending.
  - An unconfirmed POST blocks Book until a successful refresh or retry.
  - Changing the resource clears the form, list, notice, and Refresh action in the same render, before the request is sent.
  - Client validation runs start, then end, then range, and blank fields show the start message.
  - Values are sent with `:00Z`.

  All of this was read and is covered by passing tests.
- The concurrency test overrides `get_session` with its own sessions, so the production dependency is not what runs concurrently in the test. I checked the production path separately through the live server (P09 §8): 150/150 rounds matched the spec.
- The spec also requires that the PR evidence record the overlapping-pair test failing with protection removed. I did not check this, because `evidence/booking-create/` was off-limits for this round. My own M1 and M2 runs show that the test does fail in that condition.

## Out of scope

These are not required by the spec and are not findings.

- `create_booking` holds the DB transaction opened by the caller/resource lookups open while it awaits the request body (`booking_routes.py:123-131`). A slow client leaves a connection idle in transaction.
- `VITE_DEMO_USER_ID` set to an empty string (for example, `VITE_DEMO_USER_ID=` in `.env`, which `compose.yaml`'s `${VITE_DEMO_USER_ID-user-1}` passes through) sends an empty header, which the API rejects as `missing_user_id`. The spec only defines the unset default.
- The migration's `downgrade()` does not drop the `btree_gist` extension.
- **Start** and **End** are text inputs with a `YYYY-MM-DD HH:mm` placeholder rather than native date/time controls. This is consistent with the spec's displayed format, and I note it only for UX.

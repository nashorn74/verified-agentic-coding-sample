# Booking create: review round 2 (verification)

- Reviewed commit: `e970233c23a441711cad5b12f6e9ec21c394de73` (branch `feature/booking-create`, pull request #3)
  - This is the merge I made when pulling the branch. It joins the pushed PR head `65f001f769dc0df9a660032c42321682d5d0bd28` (the builder's P11/P12 commits) with the developer's local, previously unpushed commit `021bf61d551fb18e8a8e595d1f468906d196f6bf` (the P12 decision). `git diff --stat 65f001f e970233` shows only `reviews/booking-create/decisions.md` (+21). Application code, tests and CI are identical to `65f001f`, the commit that CI run 48992525394 tested.
- Scope: commits after `2d62325` ("decision(booking): judge round 1 findings"). These are `92d8f19`, `2168c29`, `9806d55`, `65f001f`, and `021bf61`.
- Role: reviewer
- Agent: Claude Code 2.1.346, Claude Opus 5.5
- Evidence: [`evidence/booking-create/P13.md`](../../evidence/booking-create/P13.md)
- Sources: round-1.md, decisions.md, the diffs since `2d62325`, the builder's P07, P11 and P12 records, my P09 record, the CI logs of the latest PR run, and the runs listed in P13.

## Fix-now findings

### BOOKING-001: Deeply nested JSON body returns 500 instead of `400 invalid_request`: **resolved**

- **Change:** `backend/app/booking_routes.py:134` now reads `except (ValueError, RecursionError):` and returns `error(400, "invalid_request")` (commit `92d8f19`). The opt-in P10 evidence test was renamed to `backend/tests/test_booking_001.py`, so plain `pytest` collects it. Only its docstring changed.
- **Evidence (executed):**
  1. The full backend suite at the reviewed commit, run with the README command plus `-vv`, gave `collected 22 items` and `22 passed`. Both `test_booking_001_nested_json_returns_invalid_request[array]` and `[object]` PASSED (P13 §3). Frontend: `tsc --noEmit` clean, 18 passed (P13 §4).
  2. Kill check: I mounted the pre-fix `booking_routes.py` from `2d62325` read-only over the file in a throwaway container. `tests/test_booking_001.py` then failed `2 failed`, with `assert 500 == 400`, `RecursionError: Stack overflow ... while decoding a JSON object`, and `bookings before=0, after=0` (P13 §5). The test therefore detects a regression.
  3. Live server: the round 1 "How to verify" command now returns `HTTP/1.1 400 Bad Request` with `{"error":{"code":"invalid_request"}}`. Objects nested 100000 deep, arrays nested 1000 deep, a valid booking body with a 100000-deep unknown field, and `{` all return 400 `invalid_request`. Room A has no bookings afterwards, and the backend log has 0 `RecursionError`/`Traceback` lines (P13 §6).
  4. CI: in run 48992525394 on head `65f001f`, the Backend job logged `collected 22 items`, both BOOKING-001 cases PASSED, and `22 passed in 4.68s` (P13 §8).
- The decision's "Verified by: P11" also holds. P11 records `2 failed` before the handler fix and `2 passed` after it, then 22 passed for the full suite.

## CI workflow change (`9806d55`)

### Feature tests run against PostgreSQL: **yes**

- **Reading:** the `backend` job runs in the pinned `python:3.15.2-slim` container with a `postgres:19.0-bookworm@sha256:f8b8…` service. It sets `POSTGRES_HOST=postgres` and the matching credentials, which `backend/app/settings.py:9-13` reads. It runs `alembic upgrade head`, then `python -m pytest -vv`. `pytest.ini` has `testpaths = tests`, and no test contains a skip or a DB-availability guard (`grep -rn -E "skip|importorskip|environ" backend/tests` finds nothing, P13 §7).
- **Executed:** the Backend job log of run 48992525394 shows the service container started from the pinned digest, `POSTGRES_HOST: postgres` in the test step, all 22 tests PASSED with names, and PostgreSQL logging `conflicting key value violates exclusion constraint "bookings_resource_time_excl"` during the run. The concurrent REQ-04 and REQ-05 tests and the BOOKING-001 tests ran against the real database (P13 §8).

### Decisions-record check uses the PR's own changed files: **yes**

- **Reading:** the job runs only on `pull_request`. It diffs `github.event.pull_request.base.sha...github.event.pull_request.head.sha` (three-dot, so from the merge base) with `fetch-depth: 0` and `--no-renames`. A file under `backend/` or `frontend/` requires a `reviews/*/decisions.md` with status `A` or `M`, so a deleted record does not count. The step uses the default `bash -eo pipefail`, so a failing `git diff` fails the job instead of passing it.
- **Executed:** I extracted the step's script from `ci.yml` and ran it locally (P13 §9, §10):

  | BASE...HEAD | What the range holds | Result |
  | --- | --- | --- |
  | `601f677...65f001f` (the actual PR) | backend/frontend changed, `decisions.md` added | passed, exit 0 |
  | `2d62325...65f001f` | only the BOOKING-001 fix commits (backend, no decisions change) | `::error::…`, exit 1 |
  | `021bf61...65f001f` | the base side changed `decisions.md` after the branch point. The PR side changed only backend files | `::error::…`, exit 1. A two-dot diff would have listed `decisions.md`, but the three-dot diff does not |
  | `601f677...e970233` (the reviewed commit) | as the actual PR | passed, exit 0 |

  CI run 48992525394 shows `BASE_SHA: 601f677…`, `HEAD_SHA: 65f001f…`, and "Pull request decisions check passed."
- **Observations (not findings):** (a) Any `reviews/*/decisions.md` satisfies the check, not only the one for the unit being changed. (b) A decisions change made before later code commits still satisfies it, because the check is per pull request, not per commit. (c) `gh api …/branches/main/protection` returns `Branch not protected` and the repository has no rulesets, so a failing check reports but does not block a merge. (a) and (b) match the workflow's own comment ("A changed record shows that a decision record was written. It cannot verify the decisions are right.") and the error message. I list them so the developer knows what the check does and does not enforce.

## Note for round 2: P07 REQ-05 negative control: **present, meets SPEC-001**

`evidence/booking-create/P07.md` §"Required REQ-05 negative control" (lines 77-153) runs `test_req_05_concurrent_overlapping_pair_has_exactly_one_winner` after `ALTER TABLE bookings DROP CONSTRAINT bookings_resource_time_excl` in the disposable test schema. It records `assert [201, 201] == [201, 409]` at `round 0`, `1 failed`, and "Exit status 1". This meets the spec (`docs/specs/booking-create.md:93`): "show the overlapping-pair test failing at least once with overlap protection deliberately removed and record that run in its evidence". Basis: inferred from reading the record. I did not re-run it, because my round 1 mutant M1 (the same constraint removal) was already executed in P09.

One detail for accuracy: P07 kept the resource-row lock. The handler has no application-level overlap read, so with the constraint gone nothing checks overlap, and the test fails on that basis. P07 does not exercise the check-then-insert race. That case is my P09 M2 run (see below).

## "Builder report from P12" decision: stated facts

| Statement in decisions.md | Record | Matches? |
| --- | --- | --- |
| Reported by the builder in P12 (`evidence/booking-create/P12.md`) | P12 §"Concurrency and timing", lines 14-18 | Yes |
| The test synchronizes two independent DB connections, but a broken check-then-insert implementation can pass if the requests are handled one after the other | P12 line 16 says it "waits until both have checked out different PostgreSQL connections". Line 18 says that "a regression of that kind could escape detection if the requests serialize by chance" | Yes |
| A deterministic test would need a test-only barrier between the overlap read and the insert | P12 line 18 says to "add a test-only barrier immediately after each request's overlap query returns empty and before either insert" | Yes |
| No barrier, no retries | P12 lines 16 and 18 say "No CI retries were added" and "The workflow leaves the test and API unchanged". `git diff 2d62325 65f001f -- backend/tests/test_booking_create.py backend/app` shows only the one-line BOOKING-001 change in `booking_routes.py` (P13 §7) | Yes |
| The test runs 50 rounds | `backend/tests/test_booking_create.py:178` has `for round_number in range(50):` (P13 §7) | Yes |
| With overlap protection removed, it failed in the first round in P07 | P07 line 124: `AssertionError: round 0`, `1 failed` | Yes (constraint removed, row lock kept, see above) |
| …and in the first round in all 10 runs the reviewer made in P09 | P09 §6c (lines 390-413): 10 × "first failing round 0" / "1 failed". These runs used mutant M2 (the check-then-insert race, with the constraint and row lock removed) | Yes |
| The guarantee comes from the database exclusion constraint, which the test exercises | `backend/alembic/versions/0002_booking_create.py:37` and `backend/app/models.py:8` name `bookings_resource_time_excl` (P13 §7), and the CI log shows it rejecting the losing inserts | Yes |

All stated facts match the P07, P09 and P12 records. As instructed, I did not re-argue the decision.

## New findings

None. The four builder commits change one `except` clause, rename one test file and its docstring, add two evidence records, and change `ci.yml`. I found no defect introduced by them. The `021bf61` commit changes only `decisions.md`.

Checked, no finding: catching `RecursionError` turns a body that is valid JSON but too deep for the parser into `400 invalid_request`. This applies even when `start_at` and `end_at` are valid strings and the depth is in an unknown field (P13 §6). The spec maps unreadable bodies to `invalid_request`, and before the fix this case returned a 500. So this is the intended outcome, not a regression.

## Not raised earlier

None.

## Status

all fix-now findings resolved, no new findings. Approved for merge.

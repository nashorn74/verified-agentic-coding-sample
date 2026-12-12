<!--
Codex session transcript (builder), exported after PR #2. Covers P05 and P05 attempts 2, 3 and 4.
Removed: home directory path (replaced with ~) and author email addresses in git log output. Nothing else was edited.
-->

# Codex conversation

## User

Role for this session: builder. Read AGENTS.md and docs/conventions.md first.
Create the branch spec/booking-create from main.

Write the specification for the first feature as docs/specs/booking-create.md.
A second agent will review this spec, and later a reviewer will check the
implementation against it, so every requirement must be checkable.

The feature: a user books a shared resource (for example a meeting room) for
a time range, on a screen that also shows the resource's existing bookings.

Requirements I have decided:
- REQ-01 A user can create a booking for a resource.
- REQ-02 The end time must be later than the start time.
- REQ-03 Two bookings for the same resource must not overlap.
- REQ-04 A booking may start at the exact time another booking ends.
- REQ-05 When overlapping requests arrive at the same time, exactly one
  succeeds.
- REQ-06 A rejected overlapping request returns HTTP 409.
- REQ-07 Times are stored and compared as timezone-aware values.

Out of scope for this feature: authentication, editing or cancelling
bookings, recurring bookings. The caller is identified by an X-User-Id
header that refers to a seeded users table; the spec must say plainly that
this is a placeholder and not a security mechanism.

The spec must be complete enough that neither the backend nor the frontend
needs to invent requirements later. So it also covers:
- The read endpoints the screen needs: list resources, list the bookings of
  one resource.
- What the screen shows and does: resource selection, the booking list and
  its order, the form fields, and the message shown for each error case.
- Which time zone the screen displays and how times travel over the API.

For each requirement, write acceptance criteria as concrete examples with
inputs and expected results. Describe the API contract (paths, request and
response bodies, status codes) and the data the feature needs, but do not
prescribe how overlap prevention is implemented.

Where the requirements are ambiguous or incomplete, do not decide for me.
List each point under "Open questions" with the options you see.

Commit as "docs(spec): draft booking-create specification", Role: builder.
Write this session's record to evidence/booking-create/P05.md and commit it
as "evidence(booking): P05 run record". Push the branch and open a pull
request to main titled "Spec: create a booking". Put the open questions in
the description. Do not merge it.

## Assistant

I’ll read the repository conventions first, then draft the spec with concrete acceptance examples and put unresolved product choices in the spec and PR description.

## Activity

    $ git status --short --branch
    ## main...origin/main
    ✓ • 0ms

## Activity

    $ git remote -v
    origin    https://github.com/nashorn74/verified-agentic-coding-sample.git (fetch)
    origin    https://github.com/nashorn74/verified-agentic-coding-sample.git (push)
    ✓ • 0ms

## Activity

    $ cat AGENTS.md docs/conventions.md
    # Project instructions
    
    This repository accompanies a book about verified agentic coding. One agent builds, a second agent reviews independently, and a human developer decides which review findings to act on.
    
    Follow the [repository conventions](docs/conventions.md) for pull requests, commits, reviews, decisions, and run evidence.
    
    Either tool can take either role. The prompt specifies the role for the session.
    
    ## Builder
    
    Implement exactly what the spec says and write tests for each requirement. List assumptions explicitly for the developer. Make small commits that follow the conventions and save run evidence for each prompt.
    
    ## Reviewer
    
    Never change application code or tests. Write only under `reviews/` and `evidence/`, report findings in the required format, and label findings `inferred` when based on reading alone or `executed` when you ran something to verify them.
    # Repository conventions
    
    ## Pull requests and history
    
    - Work reaches `main` only through pull requests. Open one pull request per reviewable unit, such as the starter project, a feature specification, or a feature implementation. Keep the review and the fixes it leads to in the same pull request so readers can see each finding and its fix together.
    - The developer opens, judges, and merges pull requests. This is a single-developer project with no separate approver. The developer signs off by committing `decisions.md` and merging the pull request.
    - Agents never merge a pull request.
    - Use a merge commit. Never squash, amend, rebase published commits, or force-push.
    
    ## Commits
    
    Use the commit types `chore`, `feat`, `test`, `fix`, `ci`, `docs`, `review`, `decision`, and `evidence`.
    
    End every commit message with these trailers:
    
    ```text
    Role: builder | reviewer | developer
    Agent: <tool and model, or "none" for human commits>
    ```
    
    Include `Spec:`, `Finding:`, and `Record:` trailers where they apply.
    
    ## Reviews
    
    - Each review targets one commit. Record its full SHA in the review file.
    - Save the reviewer's output unedited in `reviews/<unit>/round-<n>.md`. These files are the source of truth. A pull request comment may summarize and link to them, since comments do not appear in the Git history.
    - Finding IDs are unique across the repository and begin with the unit prefix, for example `STARTER-001`, `SPEC-001`, and `BOOKING-001`.
    - Each finding includes its ID, requirement, location (`file:line`), claim, evidence, how to verify, severity, confidence, and basis. Use `executed` when the reviewer ran something and `inferred` when the reviewer only read the code.
    
    ## Decisions
    
    The developer saves their judgment in `reviews/<unit>/decisions.md`. For each finding, record the finding ID, validity, action, evidence, reason, and who verified it. Record validity and action separately.
    
    | Field | Allowed values |
    | --- | --- |
    | Validity | `valid`, `invalid`, `inconclusive`, `out-of-scope` |
    | Action | `fix-now`, `defer`, `dismiss`, `investigate` |
    
    A valid finding can be deferred. Exclude out-of-scope findings from the count of wrong findings.
    
    ## Evidence
    
    - Save the commands run and their full output in the repository. Each tool keeps one continuing session for the project. Keep evidence per prompt by writing `evidence/<unit>/<prompt-id>.md` for every prompt, with the prompt ID, role, agent and model, base commit SHA, every command and its full output, and the resulting commit SHAs. If the prompt ran no commands, the record says so.
    - Never overwrite a record. If a prompt runs again for the same unit, add an attempt suffix, for example `P10-BOOKING-001-attempt-02.md`.
    - Agent-written records may be incomplete. When a pull request is finished, the developer separately exports the tool's own session transcript, removes secrets, and commits a copy to `evidence/<unit>/sessions/`. If anything was removed, the file says so. Where the records differ, the transcript is authoritative.
    - Save screenshots, when taken, in `evidence/<unit>/screenshots/`.
    
    ## Safety
    
    Keep secrets and personal data out of the repository. Configuration comes from environment variables documented in an `.env.example` file.
    
    ## Versions
    
    ### Dependency versions
    
    The versions below were verified in the starter containers. The full Python package set is pinned in `backend/requirements.txt`, and the frontend packages are locked in `frontend/package-lock.json`. `compose.yaml` pins the PostgreSQL image by digest. `backend/Dockerfile` and `frontend/Dockerfile` pin the Python and Node base images by digest.
    
    | Area | Installed versions |
    | --- | --- |
    | Backend runtime | Python 3.15.2, pip 26.2.2 |
    | Backend packages | FastAPI 0.168.0, SQLAlchemy 2.1.10, Alembic 1.20.1, Psycopg and psycopg-binary 3.3.10, Uvicorn 0.56.0 |
    | Backend tests | pytest 9.2.0, HTTPX2 2.18.1 |
    | Database | PostgreSQL 19.0 |
    | Frontend runtime and build | Node.js 26.15.0, npm 11.21.3, React and React DOM 19.3.1, TypeScript 7.0.2, Vite 8.4.2 |
    | Frontend types | @types/node 26.6.12, @types/react 19.3.3, @types/react-dom 19.3.0 |
    | Frontend tests | Vitest 5.1.2, React Testing Library 16.3.3, jsdom 31.2.0 |
    
    ### Agent tooling
    
    The developer fills in the tool, version, and model for each entry.
    
    | Entry | Tool | Version | Model |
    | --- | --- | --- | --- |
    | 1(builder) | Codex | 0.177.3 | GPT-6.2 Sol |
    | 2(reviewer) | Claude Code | 2.1.346 | Claude Opus 5.5 |
    ✓ • 0ms

## Activity

    $ git branch -avv
      chore/starter                6e89304 [origin/chore/starter: behind 3] evidence(starter): P11 attempt 2 run record
    * main                         1874363 [origin/main] Merge pull request #1: Starter project
      remotes/origin/HEAD          -> origin/main
      remotes/origin/chore/starter 7dfd075 evidence(starter): session transcripts
      remotes/origin/main          1874363 Merge pull request #1: Starter project
    ✓ • 0ms

## Activity

    $ git rev-parse main origin/main
    1874363d7cf06a47c3c704c47151d75c17ebd66f
    1874363d7cf06a47c3c704c47151d75c17ebd66f
    ✓ • 0ms

## Activity

    $ git log -5 --format=fuller main
    commit 1874363d7cf06a47c3c704c47151d75c17ebd66f
    Merge: 2119e5b 7dfd075
    Author:     nashorn <[email redacted]>
    AuthorDate: Sat Dec 12 14:06:24 2026 +0100
    Commit:     GitHub <noreply@github.com>
    CommitDate: Sat Dec 12 14:06:24 2026 +0100
    
        Merge pull request #1: Starter project
    
        Role: developer
        Agent: none
    
    commit 7dfd0752a3e30fd5f570998e3ae3566631b33470
    Author:     Kumho Jeong <[email redacted]>
    AuthorDate: Sat Dec 12 14:03:06 2026 +0100
    Commit:     Kumho Jeong <[email redacted]>
    CommitDate: Sat Dec 12 14:03:06 2026 +0100
    
        evidence(starter): session transcripts
    
        Role: developer
        Agent: none
    
    commit 71ce3beab4d0ab26aa873de65041166089dad500
    Author:     Kumho Jeong <[email redacted]>
    AuthorDate: Sat Dec 12 14:03:06 2026 +0100
    Commit:     Kumho Jeong <[email redacted]>
    CommitDate: Sat Dec 12 14:03:06 2026 +0100
    
        decision(starter): record round 3 and agent tooling
    
        Role: developer
        Agent: none
    
    commit 5fe2601d0ac60ef02067b39202dcd0d25fc23115
    Author:     Kumho Jeong <[email redacted]>
    AuthorDate: Sat Dec 12 12:56:19 2026 +0100
    Commit:     Kumho Jeong <[email redacted]>
    CommitDate: Sat Dec 12 12:56:19 2026 +0100
    
        review(starter): round 3 verification
    
        Role: reviewer
        Agent: Claude Code (Claude Opus 5.5)
        Finding: STARTER-006
        Record: evidence/starter/P13-attempt-02.md
    
        Co-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>
    
    commit 6e89304251b906721b2525836386b6fb74f999c0
    Author:     Kumho Jeong <[email redacted]>
    AuthorDate: Sat Dec 12 12:51:39 2026 +0100
    Commit:     Kumho Jeong <[email redacted]>
    CommitDate: Sat Dec 12 12:51:39 2026 +0100
    
        evidence(starter): P11 attempt 2 run record
    
        Role: builder
        Agent: Codex (GPT-6)
        Record: evidence/starter/P11-attempt-02.md
    ✓ • 0ms

## Activity

    $ rg --files -g '!package-lock.json' -g '!requirements.txt' -g '!evidence/**'
    compose.yaml
    reviews/starter/round-1.md
    README.md
    reviews/starter/decisions.md
    reviews/starter/round-2.md
    reviews/starter/round-3.md
    AGENTS.md
    .env.example
    CLAUDE.md
    backend/pytest.ini
    backend/requirements.in
    backend/app/main.py
    backend/app/settings.py
    backend/app/__init__.py
    backend/app/database.py
    frontend/src/App.test.tsx
    frontend/src/main.tsx
    frontend/src/App.tsx
    frontend/vite.config.ts
    frontend/tsconfig.json
    frontend/package.json
    frontend/Dockerfile
    frontend/index.html
    backend/alembic.ini
    backend/Dockerfile
    backend/alembic/script.py.mako
    backend/alembic/env.py
    docs/conventions.md
    backend/alembic/versions/0001_starter.py
    backend/tests/test_health.py
    ✓ • 0ms

## Activity

    $ gh --version
    gh version 2.89.0 (2026-03-26)
    https://github.com/cli/cli/releases/tag/v2.89.0
    ✓ • 0ms

## Activity

    $ git switch -c spec/booking-create main
    Switched to a new branch 'spec/booking-create'
    ✓ • 0ms

## Activity

    $ cat README.md backend/app/main.py backend/alembic/versions/0001_starter.py frontend/src/App.tsx frontend/vite.config.ts
    # verified-agentic-coding-sample
    
    ## Running locally
    
    With Docker and Docker Compose running, copy the example configuration once from the repository root.
    
    ```sh
    cp .env.example .env
    ```
    
    Start PostgreSQL, the FastAPI backend, and the Vite frontend.
    
    ```sh
    docker compose up --build --wait
    ```
    
    After changing `frontend/package.json`, `frontend/package-lock.json`, or `backend/requirements.txt`, run `docker compose up --build --wait` again to rebuild the images with the updated dependencies before running tests.
    
    Open [the health page](http://localhost:5173). To query the backend directly, run `curl --fail http://localhost:8000/api/health`.
    
    To run a second checkout alongside the first, set `BACKEND_PORT` and `FRONTEND_PORT` in the second checkout's `.env` to unused ports and use those ports in the URLs above. If the checkouts have the same directory name, also set a distinct `COMPOSE_PROJECT_NAME` in the second checkout.
    
    Run both test suites while the stack is up. The backend command applies migrations to the Compose PostgreSQL database before running pytest. The frontend command type-checks before running Vitest.
    
    ```sh
    docker compose run --rm backend sh -ec 'python -m alembic upgrade head && python -m pytest'
    docker compose run --rm --no-deps frontend sh -ec 'npm exec -- tsc --noEmit && npm test'
    ```
    
    Stop the stack with `docker compose down`.
    from collections.abc import AsyncIterator
    from contextlib import asynccontextmanager
    from typing import Annotated
    
    from fastapi import Depends, FastAPI, Response, status
    from sqlalchemy import text
    from sqlalchemy.exc import OperationalError
    from sqlalchemy.orm import Session, sessionmaker
    
    from app.database import create_database_engine, get_session
    
    
    @asynccontextmanager
    async def lifespan(app: FastAPI) -> AsyncIterator[None]:
        engine = create_database_engine()
        app.state.session_factory = sessionmaker(bind=engine)
        try:
            yield
        finally:
            engine.dispose()
    
    
    def create_app() -> FastAPI:
        app = FastAPI(lifespan=lifespan)
    
        @app.get("/api/health")
        def health(
            response: Response,
            session: Annotated[Session, Depends(get_session)],
        ) -> dict[str, str]:
            try:
                session.execute(text("SELECT 1"))
            except OperationalError:
                response.status_code = status.HTTP_503_SERVICE_UNAVAILABLE
                return {"status": "unavailable", "database": "unreachable"}
            return {"status": "ok", "database": "ok"}
    
        return app
    """Establish the empty starter schema."""
    
    revision = "0001"
    down_revision = None
    branch_labels = None
    depends_on = None
    
    
    def upgrade() -> None:
        pass
    
    
    def downgrade() -> None:
        pass
    import { useEffect, useState } from "react";
    
    type Health = {
      status: string;
      database: string;
    };
    
    export function App() {
      const [message, setMessage] = useState("Checking system health…");
    
      useEffect(() => {
        const controller = new AbortController();
    
        async function checkHealth() {
          try {
            const response = await fetch("/api/health", { signal: controller.signal });
            if (!response.ok && response.status !== 503) {
              throw new Error("Health request failed");
            }
            const { status, database }: Health = await response.json();
            if (!controller.signal.aborted) {
              setMessage(`API: ${status} · Database: ${database}`);
            }
          } catch {
            if (!controller.signal.aborted) {
              setMessage("Unable to check system health.");
            }
          }
        }
    
        void checkHealth();
        return () => controller.abort();
      }, []);
    
      return (
        <main>
          <h1>System health</h1>
          <p role="status">{message}</p>
        </main>
      );
    }
    import { defineConfig } from "vitest/config";
    
    export default defineConfig({
      server: {
        host: "0.0.0.0",
        strictPort: true,
        proxy: {
          "/api": process.env.BACKEND_URL ?? "http://localhost:8000",
        },
      },
      test: {
        environment: "jsdom",
      },
    });
    ✓ • 0ms

## Activity

    file changes: Completed · 1 changes
    Add: ~/Projects/verified-agentic-coding-sample/docs/specs/booking-create.md
    # Create a booking
    
    The booking screen lets a caller see the existing bookings for a shared resource and book a time range. Authentication, editing, cancellation, and recurring bookings are out of scope.
    
    REQ-01 through REQ-07 capture the agreed behavior. The API shapes and screen examples below form a candidate contract for review. Where an example depends on an open question, it shows the result for a named option. The developer's answers must be recorded here before implementation.
    
    ## Data
    
    | Entity | Data needed |
    | --- | --- |
    | User | A stable ID in a seeded users table. |
    | Resource | A stable ID and display name. |
    | Booking | A stable ID, resource ID, caller's user ID, start instant, and end instant. Each booking refers to an existing resource and seeded user. |
    
    On create, `X-User-Id` identifies the caller by their seeded user ID. The header is a placeholder for caller identification and provides no security. Anyone who knows a seeded ID can supply it. The screen's source for the ID and the read endpoints' header policy are in OQ-01 and OQ-02.
    
    ## API contract
    
    Paths and JSON field names below are draft interface choices (OQ-03). IDs are illustrated as opaque JSON strings. A create request has a JSON object body and `Content-Type: application/json`. The two GET requests have no body. Successful responses have JSON bodies.
    
    | Request | Successful response |
    | --- | --- |
    | `GET /api/resources` | `200 OK` with `{"resources":[{"id":"room-a","name":"Room A"}]}`. An empty result is `{"resources":[]}`. |
    | `GET /api/resources/{resource_id}/bookings` | `200 OK` with `{"bookings":[{"id":"booking-1","resource_id":"room-a","start_at":"2027-01-15T10:00:00Z","end_at":"2027-01-15T11:00:00Z"}]}`. An existing resource with no bookings returns `{"bookings":[]}`. |
    | `POST /api/resources/{resource_id}/bookings` | With `X-User-Id: user-1` and body `{"start_at":"2027-01-15T11:00:00Z","end_at":"2027-01-15T12:00:00Z"}`, returns `201 Created` and the saved booking, for example `{"id":"booking-2","resource_id":"room-a","start_at":"2027-01-15T11:00:00Z","end_at":"2027-01-15T12:00:00Z"}`. The resource comes from the path and the caller comes from the header. |
    
    For the resource ordering option in OQ-03, the resource array sorts by name ascending and then ID ascending, using case-sensitive Unicode code point order. For the booking list option in OQ-04, the booking array contains all bookings of the selected resource in ascending start-instant order. All valid starts for any one resource are distinct because durations are positive and overlap is forbidden. For the caller-visibility option in OQ-04, booking responses omit the recorded user ID.
    
    For the wire-format option in OQ-05, both fields accept RFC 3339 date-time strings with seconds and an explicit `Z` or numeric offset. Responses serialize the same instants in UTC with `Z`. The examples use whole seconds. Fractional precision and other date-time limits are open in OQ-05. Time inputs without an offset have no defined instant under this option and are rejected.
    
    ### Error contract and screen messages
    
    The draft error body is `{"error":{"code":"<code>"}}`. The screen maps the code to fixed display text. A rejected create leaves the persisted bookings unchanged. REQ-06 fixes the conflict status. OQ-02, OQ-03, OQ-06, OQ-07, and OQ-09 cover the remaining error choices. Validation examples assume the other request inputs are valid.
    
    | Condition | Draft HTTP status and code | Draft screen message |
    | --- | --- | --- |
    | Create overlaps an existing booking, including the losing concurrent request | `409` / `booking_overlap` | “This time overlaps an existing booking.” |
    | End equals or precedes start | `422` / `invalid_time_range` | “End time must be later than start time.” |
    | Start is blank, malformed, missing an offset on the wire, or outside the supported precision or range | `422` / `invalid_start_at` | “Enter a valid start date and time.” |
    | End is blank, malformed, missing an offset on the wire, or outside the supported precision or range | `422` / `invalid_end_at` | “Enter a valid end date and time.” |
    | Body is unreadable JSON, has the wrong shape, or violates the selected body-field policy | `400` / `invalid_request` | “The booking request is invalid.” |
    | Header is missing or blank on an endpoint that requires it | `400` / `missing_user_id` | “No booking user was provided.” |
    | Header identifies no seeded user on an endpoint that requires it | `400` / `unknown_user_id` | “The booking user is unknown.” |
    | Resource ID does not exist on the bookings GET or POST | `404` / `resource_not_found` | “This resource is no longer available.” |
    | Resources fail to load for any other reason | Transport failure or unrecognized GET error | “Could not load resources.” |
    | Bookings fail to load for any other reason | Transport failure or unrecognized GET error | “Could not load bookings.” |
    | Create returns an unexpected failure or no response | Transport failure or unrecognized POST error | “Could not confirm the booking. Check the booking list before trying again.” |
    
    ## Booking screen
    
    The following describes the explicit-selection and refresh options in OQ-08 and the UTC option in OQ-05.
    
    1. Load and display the resources by name in a selector labeled **Resource**. Initially show **Select a resource** and keep **Book** disabled. If there are no resources, show “No resources available.” and keep **Book** disabled.
    2. On selection, load that resource's bookings. Clear the previous resource's list promptly and display “Loading bookings…” until the selected resource's response arrives. Ignore responses for a resource selection that is no longer current, including when a user switches away and back. Display each booking's start and end in the API's booking order. Show “No bookings for this resource.” on a successful empty result. If the read fails, show the error from the table and keep **Book** disabled until the current list loads successfully.
    3. Use the resource selector as the resource field. Provide date and time inputs labeled **Start** and **End**, with no initial time values for a new selection, and a **Book** button. Label the list and form with the display zone **UTC**. For the minute-input option, display numeric dates and 24-hour times as `YYYY-MM-DD HH:mm` and send form input with seconds set to `00` and an explicit `Z`. Display sufficient precision to distinguish list entries that the API permits at finer resolutions, subject to OQ-05.
    4. On submit, validate the form and use the messages in the error table. For a valid form, send one POST with the selected resource, the entered start and end, and the caller header. Disable **Book** and resource selection while the POST is pending. On `201`, show “Booking created.”, clear the start and end inputs, and refresh the selected list. If the refresh fails, show the list error alongside the success message. On a create error, retain the form values and show the corresponding message. Under the refresh-on-conflict option, reload the selected list on `409`. Under the manual recovery option, show a **Retry** action for failed reads and a **Refresh bookings** action for an unconfirmed POST. Do not automatically retry a POST.
    
    ## Requirements and acceptance criteria
    
    Each example starts from its stated fixture. For the API examples, `user-1` is seeded, `room-a` and `room-b` exist, and requests carry `X-User-Id: user-1`. Times below refer to 15 January 2027. Unless an offset is shown, abbreviated times in the examples are UTC and expand to RFC 3339 strings such as `2027-01-15T10:00:00Z`.
    
    | ID | Requirement | Input and expected result |
    | --- | --- | --- |
    | REQ-01 | A user can create a booking for a resource. | With Room A empty, POST Room A with `10:00`–`11:00`. Expect one new booking persisted for Room A with caller `user-1` and those instants. Under the draft API expect `201`, an assigned ID, and the same booking in the next Room A GET. Room B's list stays empty. |
    | REQ-02 | The end time must be later than the start time. | With Room A empty, try `10:00`–`10:00` and `10:00`–`09:59` as separate requests. Both are rejected and Room A stays empty. Under the draft errors, each returns `422 invalid_time_range`. `10:00`–`10:01` succeeds. |
    | REQ-03 | Two bookings for the same resource must not overlap. | With Room A booked `10:00`–`11:00`, independently try `09:30`–`10:30`, `10:30`–`11:30`, `10:15`–`10:45`, `09:30`–`11:30`, and `10:00`–`11:00`. Every attempt is rejected and the original booking is the only one in Room A. Room B accepts `10:00`–`11:00` for the same caller. |
    | REQ-04 | A booking may start at the exact time another booking ends. | With Room A booked `10:00`–`11:00`, create `11:00`–`12:00` and then `09:00`–`10:00`. Both succeed. The Room A list contains all three bookings. |
    | REQ-05 | When overlapping requests arrive at the same time, exactly one succeeds. | With Room A empty, release two independently in-flight POSTs together from a client-side barrier, with `10:00`–`11:00` and `10:30`–`11:30`. Neither request waits for the other's response. Expect one success and one `409` in either order. After both finish, Room A contains exactly the booking returned by the winner. |
    | REQ-06 | A rejected overlapping request returns HTTP 409. | With Room A booked `10:00`–`11:00`, POST `10:30`–`11:30` for Room A. Expect HTTP `409`. Under the draft error shape expect `{"error":{"code":"booking_overlap"}}` and the overlap message on the screen. The losing request in REQ-05 also returns `409`. |
    | REQ-07 | Times are stored and compared as timezone-aware values. | Submit `2027-01-15T11:00:00+01:00`–`2027-01-15T12:00:00+01:00` to an empty Room A under the offset wire option. Read the stored values and verify they are timezone-aware and represent `10:00Z` and `11:00Z`. Under the UTC response option, both create and list return these UTC instants with `Z`. A Room A booking at `2027-01-15T05:30:00-05:00`–`2027-01-15T06:30:00-05:00` returns `409`. A Room A booking at `2027-01-15T06:00:00-05:00`–`2027-01-15T07:00:00-05:00` succeeds. A request using a start string without an offset returns `422 invalid_start_at` under the draft errors. |
    
    Two ranges for one resource overlap precisely when each starts before the other's end, comparing instants. This defines the required outcome for all ranges. The storage and concurrency mechanism is an implementation choice.
    
    ## API and screen acceptance examples
    
    These examples follow the corresponding draft options above.
    
    | Input or action | Expected result |
    | --- | --- |
    | Seed rooms in order Room B then Room A. Give Room A bookings on 15 January starting at `14:00` and `10:00`, inserted in that order. Give Room B a booking at `12:00`. Load the screen and select Room A, then Room B. | The selector shows Room A then Room B. Room A shows `10:00` then `14:00`, each with its end time. Room B shows only its `12:00` booking. If a delayed Room A response arrives after the switch, the screen still shows only Room B. |
    | Query resources with none seeded. In a separate fixture with an empty Room A, select Room A. | The first GET returns `200` with `{"resources":[]}` and the screen shows “No resources available.” The second fixture's booking GET returns `200` with `{"bookings":[]}`, and the screen shows “No bookings for this resource.” |
    | Submit Room A with UTC input `2027-01-15 11:00`–`2027-01-15 12:00` and seeded caller `user-1`. | The POST carries the caller header and sends `11:00:00Z` and `12:00:00Z` with the full dates. After success, the fields clear and the refreshed list includes the new range in UTC. |
    | Leave Start blank, then try a blank End with a valid Start, then try equal Start and End. | The screen sends no POST for any of the three submissions and shows the matching start, end, or range message. Direct API submissions with these invalid fields return the corresponding draft `422` code. |
    | POST a malformed JSON body, POST without the caller header, POST with an unknown user ID, and GET and POST bookings for `room-missing`. Exercise each failure independently. | The first three requests return the corresponding draft `400` errors. Both unknown-resource requests return the draft `404` error. The screen shows the table's message for each returned error. No booking is added. |
    | Show Room A's list, then have another caller book the proposed time before submitting. Separately, simulate failed reads and a POST response lost in transit. | The conflict shows the overlap message, retains the inputs, and refreshes the list. Failed reads show the applicable load error and allow retry. A lost POST response shows the unconfirmed-booking message, retains the inputs, and allows a list refresh without sending a second POST. |
    
    ## Open questions
    
    1. **OQ-01 — Where does the screen get the seeded caller ID?** Use a fixed configured demo user, use a user picker backed by an agreed source of seeded IDs, or take an ID supplied in the page URL or entered by the caller. Which seeded users and resources should be provided, with which stable IDs and display names?
    2. **OQ-02 — Which endpoints require the caller header, and how should invalid caller IDs be handled?** Require it on create only or on all three endpoints. For a missing, blank, or unknown ID, use distinct `400` codes as drafted, a single validation error, or a `404` for an unknown seeded user. Should whitespace or multiple header values be rejected, trimmed, or handled in another documented way?
    3. **OQ-03 — Which API interface should clients depend on?** Approve the resource-scoped paths, string IDs, wrapped lists, draft field names, `200`/`201` success responses, coded error envelope, `404` for missing resources, and name-then-ID resource ordering, or use a flat create path with a resource ID in the body, numeric IDs, bare arrays, and/or the starter framework's error shape. Should resource ordering be case-sensitive, case-insensitive, or follow seed order?
    4. **OQ-04 — Which bookings should the screen list, in what order, and with which details?** Show all bookings or only upcoming/current bookings with an explicit cutoff and, if needed, a bounded window. Sort earliest first or latest first. Show the start and end alone or also show who booked. If caller details appear, choose the public field and its source.
    5. **OQ-05 — What time zone, wire format, and precision should clients use?** Use UTC on screen, a configured resource time zone, or the browser's local zone. For a zone with daylight-saving transitions, reject ambiguous/nonexistent local times or provide explicit disambiguation for repeated times and a defined treatment for skipped times. Accept offset-bearing RFC 3339 strings and normalize responses to UTC, accept UTC with `Z` only, or preserve explicit input offsets in responses. Choose minute or second form inputs, whole or fractional seconds on the wire, the supported date range, and whether out-of-precision inputs are rejected or normalized.
    6. **OQ-06 — What additional booking limits apply?** Allow all positive durations in the supported date range, including past bookings, or impose a past-time restriction, lead time, maximum duration, or advance-booking limit. If any apply, specify the boundary, clock reference, status, code, and screen copy.
    7. **OQ-07 — How are invalid create inputs reported?** Approve the draft statuses, codes, and copy, or use a uniform validation status and a field error list. Decide whether unknown JSON fields are ignored or rejected, whether missing or invalid fields are returned together or in a fixed order, and which failure takes priority when the caller, resource, and payload are invalid together.
    8. **OQ-08 — What screen route and interaction defaults should ship?** Use the root, replacing the starter health view, or use a dedicated booking route. Require explicit resource selection or preselect a resource. Clear the dates on selection change or carry them across resources. On success, clear or retain the form and re-fetch the list or update it from the create response. On conflict, refresh automatically or wait for a user action. Approve the draft labels and status copy or supply alternatives.
    9. **OQ-09 — How should the screen recover from request failures?** Approve the draft behavior and messages with manual read retry and refresh after an unconfirmed create, or specify an automatic read retry policy. For a failed booking-list read, keep booking disabled or allow the caller to submit. If automatic create retries are wanted, specify how the caller can determine the result of the original request without creating an additional booking.

## Activity

    $ rg -n '^\| REQ-0[1-7] |^\d+\. \*\*OQ-|^## ' docs/specs/booking-create.md
    7:## Data
    17:## API contract
    49:## Booking screen
    58:## Requirements and acceptance criteria
    64:| REQ-01 | A user can create a booking for a resource. | With Room A empty, POST Room A with `10:00`–`11:00`. Expect one new booking persisted for Room A with caller `user-1` and those instants. Under the draft API expect `201`, an assigned ID, and the same booking in the next Room A GET. Room B's list stays empty. |
    65:| REQ-02 | The end time must be later than the start time. | With Room A empty, try `10:00`–`10:00` and `10:00`–`09:59` as separate requests. Both are rejected and Room A stays empty. Under the draft errors, each returns `422 invalid_time_range`. `10:00`–`10:01` succeeds. |
    66:| REQ-03 | Two bookings for the same resource must not overlap. | With Room A booked `10:00`–`11:00`, independently try `09:30`–`10:30`, `10:30`–`11:30`, `10:15`–`10:45`, `09:30`–`11:30`, and `10:00`–`11:00`. Every attempt is rejected and the original booking is the only one in Room A. Room B accepts `10:00`–`11:00` for the same caller. |
    67:| REQ-04 | A booking may start at the exact time another booking ends. | With Room A booked `10:00`–`11:00`, create `11:00`–`12:00` and then `09:00`–`10:00`. Both succeed. The Room A list contains all three bookings. |
    68:| REQ-05 | When overlapping requests arrive at the same time, exactly one succeeds. | With Room A empty, release two independently in-flight POSTs together from a client-side barrier, with `10:00`–`11:00` and `10:30`–`11:30`. Neither request waits for the other's response. Expect one success and one `409` in either order. After both finish, Room A contains exactly the booking returned by the winner. |
    69:| REQ-06 | A rejected overlapping request returns HTTP 409. | With Room A booked `10:00`–`11:00`, POST `10:30`–`11:30` for Room A. Expect HTTP `409`. Under the draft error shape expect `{"error":{"code":"booking_overlap"}}` and the overlap message on the screen. The losing request in REQ-05 also returns `409`. |
    70:| REQ-07 | Times are stored and compared as timezone-aware values. | Submit `2027-01-15T11:00:00+01:00`–`2027-01-15T12:00:00+01:00` to an empty Room A under the offset wire option. Read the stored values and verify they are timezone-aware and represent `10:00Z` and `11:00Z`. Under the UTC response option, both create and list return these UTC instants with `Z`. A Room A booking at `2027-01-15T05:30:00-05:00`–`2027-01-15T06:30:00-05:00` returns `409`. A Room A booking at `2027-01-15T06:00:00-05:00`–`2027-01-15T07:00:00-05:00` succeeds. A request using a start string without an offset returns `422 invalid_start_at` under the draft errors. |
    74:## API and screen acceptance examples
    87:## Open questions
    89:1. **OQ-01 — Where does the screen get the seeded caller ID?** Use a fixed configured demo user, use a user picker backed by an agreed source of seeded IDs, or take an ID supplied in the page URL or entered by the caller. Which seeded users and resources should be provided, with which stable IDs and display names?
    90:2. **OQ-02 — Which endpoints require the caller header, and how should invalid caller IDs be handled?** Require it on create only or on all three endpoints. For a missing, blank, or unknown ID, use distinct `400` codes as drafted, a single validation error, or a `404` for an unknown seeded user. Should whitespace or multiple header values be rejected, trimmed, or handled in another documented way?
    91:3. **OQ-03 — Which API interface should clients depend on?** Approve the resource-scoped paths, string IDs, wrapped lists, draft field names, `200`/`201` success responses, coded error envelope, `404` for missing resources, and name-then-ID resource ordering, or use a flat create path with a resource ID in the body, numeric IDs, bare arrays, and/or the starter framework's error shape. Should resource ordering be case-sensitive, case-insensitive, or follow seed order?
    92:4. **OQ-04 — Which bookings should the screen list, in what order, and with which details?** Show all bookings or only upcoming/current bookings with an explicit cutoff and, if needed, a bounded window. Sort earliest first or latest first. Show the start and end alone or also show who booked. If caller details appear, choose the public field and its source.
    93:5. **OQ-05 — What time zone, wire format, and precision should clients use?** Use UTC on screen, a configured resource time zone, or the browser's local zone. For a zone with daylight-saving transitions, reject ambiguous/nonexistent local times or provide explicit disambiguation for repeated times and a defined treatment for skipped times. Accept offset-bearing RFC 3339 strings and normalize responses to UTC, accept UTC with `Z` only, or preserve explicit input offsets in responses. Choose minute or second form inputs, whole or fractional seconds on the wire, the supported date range, and whether out-of-precision inputs are rejected or normalized.
    94:6. **OQ-06 — What additional booking limits apply?** Allow all positive durations in the supported date range, including past bookings, or impose a past-time restriction, lead time, maximum duration, or advance-booking limit. If any apply, specify the boundary, clock reference, status, code, and screen copy.
    95:7. **OQ-07 — How are invalid create inputs reported?** Approve the draft statuses, codes, and copy, or use a uniform validation status and a field error list. Decide whether unknown JSON fields are ignored or rejected, whether missing or invalid fields are returned together or in a fixed order, and which failure takes priority when the caller, resource, and payload are invalid together.
    96:8. **OQ-08 — What screen route and interaction defaults should ship?** Use the root, replacing the starter health view, or use a dedicated booking route. Require explicit resource selection or preselect a resource. Clear the dates on selection change or carry them across resources. On success, clear or retain the form and re-fetch the list or update it from the create response. On conflict, refresh automatically or wait for a user action. Approve the draft labels and status copy or supply alternatives.
    97:9. **OQ-09 — How should the screen recover from request failures?** Approve the draft behavior and messages with manual read retry and refresh after an unconfirmed create, or specify an automatic read retry policy. For a failed booking-list read, keep booking disabled or allow the caller to submit. If automatic create retries are wanted, specify how the caller can determine the result of the original request without creating an additional booking.
    ✓ • 0ms

## Activity

    $ git status --short --branch
    ## spec/booking-create
    ?? docs/specs/booking-create.md
    ✓ • 0ms

## Activity

    $ ls evidence/booking-create/P05.md
    ls: evidence/booking-create/P05.md: No such file or directory
    ✗ (1) • 0ms

## Activity

    $ git diff --no-index --check /dev/null docs/specs/booking-create.md
    ✗ (1) • 0ms

## Activity

    $ git add -- docs/specs/booking-create.md
    ✓ • 0ms

## Activity

    $ git commit -m 'docs(spec): draft booking-create specification' -m $'Role: builder\nAgent: Codex (GPT-6)\nSpec: docs/specs/booking-create.md\nRecord: evidence/booking-create/P05.md'
    [spec/booking-create b8e8131] docs(spec): draft booking-create specification
     1 file changed, 97 insertions(+)
     create mode 100644 docs/specs/booking-create.md
    ✓ • 0ms

## Assistant

The spec commit is in place. All seven requirements have concrete acceptance examples, and nine open questions cover the decisions still needed for the API and screen. I’ll record the run, then push the branch and open the PR.

## Activity

    $ git rev-parse HEAD
    b8e8131ca595eff88b21ab9393841688e76974ad
    ✓ • 0ms

## Activity

    $ cat AGENTS.md docs/conventions.md
    # Project instructions
    
    This repository accompanies a book about verified agentic coding. One agent builds, a second agent reviews independently, and a human developer decides which review findings to act on.
    
    Follow the [repository conventions](docs/conventions.md) for pull requests, commits, reviews, decisions, and run evidence.
    
    Either tool can take either role. The prompt specifies the role for the session.
    
    ## Builder
    
    Implement exactly what the spec says and write tests for each requirement. List assumptions explicitly for the developer. Make small commits that follow the conventions and save run evidence for each prompt.
    
    ## Reviewer
    
    Never change application code or tests. Write only under `reviews/` and `evidence/`, report findings in the required format, and label findings `inferred` when based on reading alone or `executed` when you ran something to verify them.
    # Repository conventions
    
    ## Pull requests and history
    
    - Work reaches `main` only through pull requests. Open one pull request per reviewable unit, such as the starter project, a feature specification, or a feature implementation. Keep the review and the fixes it leads to in the same pull request so readers can see each finding and its fix together.
    - The developer opens, judges, and merges pull requests. This is a single-developer project with no separate approver. The developer signs off by committing `decisions.md` and merging the pull request.
    - Agents never merge a pull request.
    - Use a merge commit. Never squash, amend, rebase published commits, or force-push.
    
    ## Commits
    
    Use the commit types `chore`, `feat`, `test`, `fix`, `ci`, `docs`, `review`, `decision`, and `evidence`.
    
    End every commit message with these trailers:
    
    ```text
    Role: builder | reviewer | developer
    Agent: <tool and model, or "none" for human commits>
    ```
    
    Include `Spec:`, `Finding:`, and `Record:` trailers where they apply.
    
    ## Reviews
    
    - Each review targets one commit. Record its full SHA in the review file.
    - Save the reviewer's output unedited in `reviews/<unit>/round-<n>.md`. These files are the source of truth. A pull request comment may summarize and link to them, since comments do not appear in the Git history.
    - Finding IDs are unique across the repository and begin with the unit prefix, for example `STARTER-001`, `SPEC-001`, and `BOOKING-001`.
    - Each finding includes its ID, requirement, location (`file:line`), claim, evidence, how to verify, severity, confidence, and basis. Use `executed` when the reviewer ran something and `inferred` when the reviewer only read the code.
    
    ## Decisions
    
    The developer saves their judgment in `reviews/<unit>/decisions.md`. For each finding, record the finding ID, validity, action, evidence, reason, and who verified it. Record validity and action separately.
    
    | Field | Allowed values |
    | --- | --- |
    | Validity | `valid`, `invalid`, `inconclusive`, `out-of-scope` |
    | Action | `fix-now`, `defer`, `dismiss`, `investigate` |
    
    A valid finding can be deferred. Exclude out-of-scope findings from the count of wrong findings.
    
    ## Evidence
    
    - Save the commands run and their full output in the repository. Each tool keeps one continuing session for the project. Keep evidence per prompt by writing `evidence/<unit>/<prompt-id>.md` for every prompt, with the prompt ID, role, agent and model, base commit SHA, every command and its full output, and the resulting commit SHAs. If the prompt ran no commands, the record says so.
    - Never overwrite a record. If a prompt runs again for the same unit, add an attempt suffix, for example `P10-BOOKING-001-attempt-02.md`.
    - Agent-written records may be incomplete. When a pull request is finished, the developer separately exports the tool's own session transcript, removes secrets, and commits a copy to `evidence/<unit>/sessions/`. If anything was removed, the file says so. Where the records differ, the transcript is authoritative.
    - Save screenshots, when taken, in `evidence/<unit>/screenshots/`.
    
    ## Safety
    
    Keep secrets and personal data out of the repository. Configuration comes from environment variables documented in an `.env.example` file.
    
    ## Versions
    
    ### Dependency versions
    
    The versions below were verified in the starter containers. The full Python package set is pinned in `backend/requirements.txt`, and the frontend packages are locked in `frontend/package-lock.json`. `compose.yaml` pins the PostgreSQL image by digest. `backend/Dockerfile` and `frontend/Dockerfile` pin the Python and Node base images by digest.
    
    | Area | Installed versions |
    | --- | --- |
    | Backend runtime | Python 3.15.2, pip 26.2.2 |
    | Backend packages | FastAPI 0.168.0, SQLAlchemy 2.1.10, Alembic 1.20.1, Psycopg and psycopg-binary 3.3.10, Uvicorn 0.56.0 |
    | Backend tests | pytest 9.2.0, HTTPX2 2.18.1 |
    | Database | PostgreSQL 19.0 |
    | Frontend runtime and build | Node.js 26.15.0, npm 11.21.3, React and React DOM 19.3.1, TypeScript 7.0.2, Vite 8.4.2 |
    | Frontend types | @types/node 26.6.12, @types/react 19.3.3, @types/react-dom 19.3.0 |
    | Frontend tests | Vitest 5.1.2, React Testing Library 16.3.3, jsdom 31.2.0 |
    
    ### Agent tooling
    
    The developer fills in the tool, version, and model for each entry.
    
    | Entry | Tool | Version | Model |
    | --- | --- | --- | --- |
    | 1(builder) | Codex | 0.177.3 | GPT-6.2 Sol |
    | 2(reviewer) | Claude Code | 2.1.346 | Claude Opus 5.5 |
    ✓ • 0ms

## Activity

    $ git status --short --branch
    ## spec/booking-create
    ✓ • 0ms

## Activity

    $ git diff --check main..HEAD
    ✓ • 0ms

## Activity

    $ python3 - <<'PY'
        from pathlib import Path
        from tempfile import NamedTemporaryFile
        
        spec = Path("docs/specs/booking-create.md").read_text()
        questions = spec.split("\n## Open questions\n", 1)[1]
        with NamedTemporaryFile(mode="w", prefix="booking-create-P05-pr-", suffix=".md", dir="/tmp", delete=False) as body:
            body.write(
                "Drafts the first feature specification with acceptance examples for all seven booking requirements, "
                "the proposed API and screen behavior, and the decisions needed before implementation. "
                "See the [specification](docs/specs/booking-create.md) and [run record](evidence/booking-create/P05.md).\n"
                "\n## Open questions\n" + questions
            )
            print(body.name)
        PY
    /tmp/booking-create-P05-pr-76_sj6fl.md
    ✓ • 58ms

## Activity

    file changes: Completed · 1 changes
    Add: ~/Projects/verified-agentic-coding-sample/evidence/booking-create/P05.md
    # P05 run record
    
    | Field | Value |
    | --- | --- |
    | Prompt | P05 |
    | Role | builder |
    | Agent | Codex (GPT-6) |
    | Base commit | `1874363d7cf06a47c3c704c47151d75c17ebd66f` |
    | Branch | `spec/booking-create` |
    | Specification commit | `b8e8131ca595eff88b21ab9393841688e76974ad` |
    
    The requested work was a specification draft. The API and screen examples use candidate choices for review, with unresolved decisions listed in the specification. Verification checked all seven requirement rows and nine open questions, confirmed the worktree was clean after the specification commit, and ran the Git whitespace check. No application tests ran because the prompt requested documentation.
    
    The tool created the specification and this record using file patches. Personal names and email addresses were removed from the Git history output. The record ends before its own commit, push, and PR creation. Git can identify the evidence commit with `git log -1 --format=%H -- evidence/booking-create/P05.md`. The pull request and session transcript capture the publication steps.
    
    ## Commands and output
    
    ~~~sh
    cat AGENTS.md docs/conventions.md
    ~~~
    
    Exit code 0.
    
    ~~~text
    # Project instructions
    
    This repository accompanies a book about verified agentic coding. One agent builds, a second agent reviews independently, and a human developer decides which review findings to act on.
    
    Follow the [repository conventions](docs/conventions.md) for pull requests, commits, reviews, decisions, and run evidence.
    
    Either tool can take either role. The prompt specifies the role for the session.
    
    ## Builder
    
    Implement exactly what the spec says and write tests for each requirement. List assumptions explicitly for the developer. Make small commits that follow the conventions and save run evidence for each prompt.
    
    ## Reviewer
    
    Never change application code or tests. Write only under `reviews/` and `evidence/`, report findings in the required format, and label findings `inferred` when based on reading alone or `executed` when you ran something to verify them.
    # Repository conventions
    
    ## Pull requests and history
    
    - Work reaches `main` only through pull requests. Open one pull request per reviewable unit, such as the starter project, a feature specification, or a feature implementation. Keep the review and the fixes it leads to in the same pull request so readers can see each finding and its fix together.
    - The developer opens, judges, and merges pull requests. This is a single-developer project with no separate approver. The developer signs off by committing `decisions.md` and merging the pull request.
    - Agents never merge a pull request.
    - Use a merge commit. Never squash, amend, rebase published commits, or force-push.
    
    ## Commits
    
    Use the commit types `chore`, `feat`, `test`, `fix`, `ci`, `docs`, `review`, `decision`, and `evidence`.
    
    End every commit message with these trailers:
    
    ```text
    Role: builder | reviewer | developer
    Agent: <tool and model, or "none" for human commits>
    ```
    
    Include `Spec:`, `Finding:`, and `Record:` trailers where they apply.
    
    ## Reviews
    
    - Each review targets one commit. Record its full SHA in the review file.
    - Save the reviewer's output unedited in `reviews/<unit>/round-<n>.md`. These files are the source of truth. A pull request comment may summarize and link to them, since comments do not appear in the Git history.
    - Finding IDs are unique across the repository and begin with the unit prefix, for example `STARTER-001`, `SPEC-001`, and `BOOKING-001`.
    - Each finding includes its ID, requirement, location (`file:line`), claim, evidence, how to verify, severity, confidence, and basis. Use `executed` when the reviewer ran something and `inferred` when the reviewer only read the code.
    
    ## Decisions
    
    The developer saves their judgment in `reviews/<unit>/decisions.md`. For each finding, record the finding ID, validity, action, evidence, reason, and who verified it. Record validity and action separately.
    
    | Field | Allowed values |
    | --- | --- |
    | Validity | `valid`, `invalid`, `inconclusive`, `out-of-scope` |
    | Action | `fix-now`, `defer`, `dismiss`, `investigate` |
    
    A valid finding can be deferred. Exclude out-of-scope findings from the count of wrong findings.
    
    ## Evidence
    
    - Save the commands run and their full output in the repository. Each tool keeps one continuing session for the project. Keep evidence per prompt by writing `evidence/<unit>/<prompt-id>.md` for every prompt, with the prompt ID, role, agent and model, base commit SHA, every command and its full output, and the resulting commit SHAs. If the prompt ran no commands, the record says so.
    - Never overwrite a record. If a prompt runs again for the same unit, add an attempt suffix, for example `P10-BOOKING-001-attempt-02.md`.
    - Agent-written records may be incomplete. When a pull request is finished, the developer separately exports the tool's own session transcript, removes secrets, and commits a copy to `evidence/<unit>/sessions/`. If anything was removed, the file says so. Where the records differ, the transcript is authoritative.
    - Save screenshots, when taken, in `evidence/<unit>/screenshots/`.
    
    ## Safety
    
    Keep secrets and personal data out of the repository. Configuration comes from environment variables documented in an `.env.example` file.
    
    ## Versions
    
    ### Dependency versions
    
    The versions below were verified in the starter containers. The full Python package set is pinned in `backend/requirements.txt`, and the frontend packages are locked in `frontend/package-lock.json`. `compose.yaml` pins the PostgreSQL image by digest. `backend/Dockerfile` and `frontend/Dockerfile` pin the Python and Node base images by digest.
    
    | Area | Installed versions |
    | --- | --- |
    | Backend runtime | Python 3.15.2, pip 26.2.2 |
    | Backend packages | FastAPI 0.168.0, SQLAlchemy 2.1.10, Alembic 1.20.1, Psycopg and psycopg-binary 3.3.10, Uvicorn 0.56.0 |
    | Backend tests | pytest 9.2.0, HTTPX2 2.18.1 |
    | Database | PostgreSQL 19.0 |
    | Frontend runtime and build | Node.js 26.15.0, npm 11.21.3, React and React DOM 19.3.1, TypeScript 7.0.2, Vite 8.4.2 |
    | Frontend types | @types/node 26.6.12, @types/react 19.3.3, @types/react-dom 19.3.0 |
    | Frontend tests | Vitest 5.1.2, React Testing Library 16.3.3, jsdom 31.2.0 |
    
    ### Agent tooling
    
    The developer fills in the tool, version, and model for each entry.
    
    | Entry | Tool | Version | Model |
    | --- | --- | --- | --- |
    | 1(builder) | Codex | 0.177.3 | GPT-6.2 Sol |
    | 2(reviewer) | Claude Code | 2.1.346 | Claude Opus 5.5 |
    ~~~
    
    ~~~sh
    git status --short --branch
    ~~~
    
    Exit code 0.
    
    ~~~text
    ## main...origin/main
    ~~~
    
    ~~~sh
    git remote -v
    ~~~
    
    Exit code 0.
    
    ~~~text
    origin	https://github.com/nashorn74/verified-agentic-coding-sample.git (fetch)
    origin	https://github.com/nashorn74/verified-agentic-coding-sample.git (push)
    ~~~
    
    ~~~sh
    git branch -avv
    ~~~
    
    Exit code 0.
    
    ~~~text
      chore/starter                6e89304 [origin/chore/starter: behind 3] evidence(starter): P11 attempt 2 run record
    * main                         1874363 [origin/main] Merge pull request #1: Starter project
      remotes/origin/HEAD          -> origin/main
      remotes/origin/chore/starter 7dfd075 evidence(starter): session transcripts
      remotes/origin/main          1874363 Merge pull request #1: Starter project
    ~~~
    
    ~~~sh
    git rev-parse main origin/main
    ~~~
    
    Exit code 0.
    
    ~~~text
    1874363d7cf06a47c3c704c47151d75c17ebd66f
    1874363d7cf06a47c3c704c47151d75c17ebd66f
    ~~~
    
    ~~~sh
    rg --files -g '!package-lock.json' -g '!requirements.txt' -g '!evidence/**'
    ~~~
    
    Exit code 0.
    
    ~~~text
    compose.yaml
    reviews/starter/round-1.md
    README.md
    reviews/starter/decisions.md
    reviews/starter/round-2.md
    reviews/starter/round-3.md
    AGENTS.md
    .env.example
    CLAUDE.md
    backend/pytest.ini
    backend/requirements.in
    backend/app/main.py
    backend/app/settings.py
    backend/app/__init__.py
    backend/app/database.py
    frontend/src/App.test.tsx
    frontend/src/main.tsx
    frontend/src/App.tsx
    frontend/vite.config.ts
    frontend/tsconfig.json
    frontend/package.json
    frontend/Dockerfile
    frontend/index.html
    backend/alembic.ini
    backend/Dockerfile
    backend/alembic/script.py.mako
    backend/alembic/env.py
    docs/conventions.md
    backend/alembic/versions/0001_starter.py
    backend/tests/test_health.py
    ~~~
    
    ~~~sh
    git log -5 --format=fuller main
    ~~~
    
    Exit code 0.
    
    ~~~text
    commit 1874363d7cf06a47c3c704c47151d75c17ebd66f
    Merge: 2119e5b 7dfd075
    Author:     [personal details removed]
    AuthorDate: Sat Dec 12 14:06:24 2026 +0100
    Commit:     [personal details removed]
    CommitDate: Sat Dec 12 14:06:24 2026 +0100
    
        Merge pull request #1: Starter project
        
        Role: developer
        Agent: none
    
    commit 7dfd0752a3e30fd5f570998e3ae3566631b33470
    Author:     [personal details removed]
    AuthorDate: Sat Dec 12 14:03:06 2026 +0100
    Commit:     [personal details removed]
    CommitDate: Sat Dec 12 14:03:06 2026 +0100
    
        evidence(starter): session transcripts
        
        Role: developer
        Agent: none
    
    commit 71ce3beab4d0ab26aa873de65041166089dad500
    Author:     [personal details removed]
    AuthorDate: Sat Dec 12 14:03:06 2026 +0100
    Commit:     [personal details removed]
    CommitDate: Sat Dec 12 14:03:06 2026 +0100
    
        decision(starter): record round 3 and agent tooling
        
        Role: developer
        Agent: none
    
    commit 5fe2601d0ac60ef02067b39202dcd0d25fc23115
    Author:     [personal details removed]
    AuthorDate: Sat Dec 12 12:56:19 2026 +0100
    Commit:     [personal details removed]
    CommitDate: Sat Dec 12 12:56:19 2026 +0100
    
        review(starter): round 3 verification
        
        Role: reviewer
        Agent: Claude Code (Claude Opus 5.5)
        Finding: STARTER-006
        Record: evidence/starter/P13-attempt-02.md
        
        Co-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>
    
    commit 6e89304251b906721b2525836386b6fb74f999c0
    Author:     [personal details removed]
    AuthorDate: Sat Dec 12 12:51:39 2026 +0100
    Commit:     [personal details removed]
    CommitDate: Sat Dec 12 12:51:39 2026 +0100
    
        evidence(starter): P11 attempt 2 run record
        
        Role: builder
        Agent: Codex (GPT-6)
        Record: evidence/starter/P11-attempt-02.md
    ~~~
    
    ~~~sh
    gh --version
    ~~~
    
    Exit code 0.
    
    ~~~text
    gh version 2.89.0 (2026-03-26)
    https://github.com/cli/cli/releases/tag/v2.89.0
    ~~~
    
    ~~~sh
    git switch -c spec/booking-create main
    ~~~
    
    Exit code 0.
    
    ~~~text
    Switched to a new branch 'spec/booking-create'
    ~~~
    
    ~~~sh
    cat README.md backend/app/main.py backend/alembic/versions/0001_starter.py frontend/src/App.tsx frontend/vite.config.ts
    ~~~
    
    Exit code 0.
    
    ~~~text
    # verified-agentic-coding-sample
    
    ## Running locally
    
    With Docker and Docker Compose running, copy the example configuration once from the repository root.
    
    ```sh
    cp .env.example .env
    ```
    
    Start PostgreSQL, the FastAPI backend, and the Vite frontend.
    
    ```sh
    docker compose up --build --wait
    ```
    
    After changing `frontend/package.json`, `frontend/package-lock.json`, or `backend/requirements.txt`, run `docker compose up --build --wait` again to rebuild the images with the updated dependencies before running tests.
    
    Open [the health page](http://localhost:5173). To query the backend directly, run `curl --fail http://localhost:8000/api/health`.
    
    To run a second checkout alongside the first, set `BACKEND_PORT` and `FRONTEND_PORT` in the second checkout's `.env` to unused ports and use those ports in the URLs above. If the checkouts have the same directory name, also set a distinct `COMPOSE_PROJECT_NAME` in the second checkout.
    
    Run both test suites while the stack is up. The backend command applies migrations to the Compose PostgreSQL database before running pytest. The frontend command type-checks before running Vitest.
    
    ```sh
    docker compose run --rm backend sh -ec 'python -m alembic upgrade head && python -m pytest'
    docker compose run --rm --no-deps frontend sh -ec 'npm exec -- tsc --noEmit && npm test'
    ```
    
    Stop the stack with `docker compose down`.
    from collections.abc import AsyncIterator
    from contextlib import asynccontextmanager
    from typing import Annotated
    
    from fastapi import Depends, FastAPI, Response, status
    from sqlalchemy import text
    from sqlalchemy.exc import OperationalError
    from sqlalchemy.orm import Session, sessionmaker
    
    from app.database import create_database_engine, get_session
    
    
    @asynccontextmanager
    async def lifespan(app: FastAPI) -> AsyncIterator[None]:
        engine = create_database_engine()
        app.state.session_factory = sessionmaker(bind=engine)
        try:
            yield
        finally:
            engine.dispose()
    
    
    def create_app() -> FastAPI:
        app = FastAPI(lifespan=lifespan)
    
        @app.get("/api/health")
        def health(
            response: Response,
            session: Annotated[Session, Depends(get_session)],
        ) -> dict[str, str]:
            try:
                session.execute(text("SELECT 1"))
            except OperationalError:
                response.status_code = status.HTTP_503_SERVICE_UNAVAILABLE
                return {"status": "unavailable", "database": "unreachable"}
            return {"status": "ok", "database": "ok"}
    
        return app
    """Establish the empty starter schema."""
    
    revision = "0001"
    down_revision = None
    branch_labels = None
    depends_on = None
    
    
    def upgrade() -> None:
        pass
    
    
    def downgrade() -> None:
        pass
    import { useEffect, useState } from "react";
    
    type Health = {
      status: string;
      database: string;
    };
    
    export function App() {
      const [message, setMessage] = useState("Checking system health…");
    
      useEffect(() => {
        const controller = new AbortController();
    
        async function checkHealth() {
          try {
            const response = await fetch("/api/health", { signal: controller.signal });
            if (!response.ok && response.status !== 503) {
              throw new Error("Health request failed");
            }
            const { status, database }: Health = await response.json();
            if (!controller.signal.aborted) {
              setMessage(`API: ${status} · Database: ${database}`);
            }
          } catch {
            if (!controller.signal.aborted) {
              setMessage("Unable to check system health.");
            }
          }
        }
    
        void checkHealth();
        return () => controller.abort();
      }, []);
    
      return (
        <main>
          <h1>System health</h1>
          <p role="status">{message}</p>
        </main>
      );
    }
    import { defineConfig } from "vitest/config";
    
    export default defineConfig({
      server: {
        host: "0.0.0.0",
        strictPort: true,
        proxy: {
          "/api": process.env.BACKEND_URL ?? "http://localhost:8000",
        },
      },
      test: {
        environment: "jsdom",
      },
    });
    ~~~
    
    ~~~sh
    git status --short --branch
    ~~~
    
    Exit code 0.
    
    ~~~text
    ## spec/booking-create
    ?? docs/specs/booking-create.md
    ~~~
    
    ~~~sh
    rg -n '^\| REQ-0[1-7] |^\d+\. \*\*OQ-|^## ' docs/specs/booking-create.md
    ~~~
    
    Exit code 0.
    
    ~~~text
    7:## Data
    17:## API contract
    49:## Booking screen
    58:## Requirements and acceptance criteria
    64:| REQ-01 | A user can create a booking for a resource. | With Room A empty, POST Room A with `10:00`–`11:00`. Expect one new booking persisted for Room A with caller `user-1` and those instants. Under the draft API expect `201`, an assigned ID, and the same booking in the next Room A GET. Room B's list stays empty. |
    65:| REQ-02 | The end time must be later than the start time. | With Room A empty, try `10:00`–`10:00` and `10:00`–`09:59` as separate requests. Both are rejected and Room A stays empty. Under the draft errors, each returns `422 invalid_time_range`. `10:00`–`10:01` succeeds. |
    66:| REQ-03 | Two bookings for the same resource must not overlap. | With Room A booked `10:00`–`11:00`, independently try `09:30`–`10:30`, `10:30`–`11:30`, `10:15`–`10:45`, `09:30`–`11:30`, and `10:00`–`11:00`. Every attempt is rejected and the original booking is the only one in Room A. Room B accepts `10:00`–`11:00` for the same caller. |
    67:| REQ-04 | A booking may start at the exact time another booking ends. | With Room A booked `10:00`–`11:00`, create `11:00`–`12:00` and then `09:00`–`10:00`. Both succeed. The Room A list contains all three bookings. |
    68:| REQ-05 | When overlapping requests arrive at the same time, exactly one succeeds. | With Room A empty, release two independently in-flight POSTs together from a client-side barrier, with `10:00`–`11:00` and `10:30`–`11:30`. Neither request waits for the other's response. Expect one success and one `409` in either order. After both finish, Room A contains exactly the booking returned by the winner. |
    69:| REQ-06 | A rejected overlapping request returns HTTP 409. | With Room A booked `10:00`–`11:00`, POST `10:30`–`11:30` for Room A. Expect HTTP `409`. Under the draft error shape expect `{"error":{"code":"booking_overlap"}}` and the overlap message on the screen. The losing request in REQ-05 also returns `409`. |
    70:| REQ-07 | Times are stored and compared as timezone-aware values. | Submit `2027-01-15T11:00:00+01:00`–`2027-01-15T12:00:00+01:00` to an empty Room A under the offset wire option. Read the stored values and verify they are timezone-aware and represent `10:00Z` and `11:00Z`. Under the UTC response option, both create and list return these UTC instants with `Z`. A Room A booking at `2027-01-15T05:30:00-05:00`–`2027-01-15T06:30:00-05:00` returns `409`. A Room A booking at `2027-01-15T06:00:00-05:00`–`2027-01-15T07:00:00-05:00` succeeds. A request using a start string without an offset returns `422 invalid_start_at` under the draft errors. |
    74:## API and screen acceptance examples
    87:## Open questions
    89:1. **OQ-01 — Where does the screen get the seeded caller ID?** Use a fixed configured demo user, use a user picker backed by an agreed source of seeded IDs, or take an ID supplied in the page URL or entered by the caller. Which seeded users and resources should be provided, with which stable IDs and display names?
    90:2. **OQ-02 — Which endpoints require the caller header, and how should invalid caller IDs be handled?** Require it on create only or on all three endpoints. For a missing, blank, or unknown ID, use distinct `400` codes as drafted, a single validation error, or a `404` for an unknown seeded user. Should whitespace or multiple header values be rejected, trimmed, or handled in another documented way?
    91:3. **OQ-03 — Which API interface should clients depend on?** Approve the resource-scoped paths, string IDs, wrapped lists, draft field names, `200`/`201` success responses, coded error envelope, `404` for missing resources, and name-then-ID resource ordering, or use a flat create path with a resource ID in the body, numeric IDs, bare arrays, and/or the starter framework's error shape. Should resource ordering be case-sensitive, case-insensitive, or follow seed order?
    92:4. **OQ-04 — Which bookings should the screen list, in what order, and with which details?** Show all bookings or only upcoming/current bookings with an explicit cutoff and, if needed, a bounded window. Sort earliest first or latest first. Show the start and end alone or also show who booked. If caller details appear, choose the public field and its source.
    93:5. **OQ-05 — What time zone, wire format, and precision should clients use?** Use UTC on screen, a configured resource time zone, or the browser's local zone. For a zone with daylight-saving transitions, reject ambiguous/nonexistent local times or provide explicit disambiguation for repeated times and a defined treatment for skipped times. Accept offset-bearing RFC 3339 strings and normalize responses to UTC, accept UTC with `Z` only, or preserve explicit input offsets in responses. Choose minute or second form inputs, whole or fractional seconds on the wire, the supported date range, and whether out-of-precision inputs are rejected or normalized.
    94:6. **OQ-06 — What additional booking limits apply?** Allow all positive durations in the supported date range, including past bookings, or impose a past-time restriction, lead time, maximum duration, or advance-booking limit. If any apply, specify the boundary, clock reference, status, code, and screen copy.
    95:7. **OQ-07 — How are invalid create inputs reported?** Approve the draft statuses, codes, and copy, or use a uniform validation status and a field error list. Decide whether unknown JSON fields are ignored or rejected, whether missing or invalid fields are returned together or in a fixed order, and which failure takes priority when the caller, resource, and payload are invalid together.
    96:8. **OQ-08 — What screen route and interaction defaults should ship?** Use the root, replacing the starter health view, or use a dedicated booking route. Require explicit resource selection or preselect a resource. Clear the dates on selection change or carry them across resources. On success, clear or retain the form and re-fetch the list or update it from the create response. On conflict, refresh automatically or wait for a user action. Approve the draft labels and status copy or supply alternatives.
    97:9. **OQ-09 — How should the screen recover from request failures?** Approve the draft behavior and messages with manual read retry and refresh after an unconfirmed create, or specify an automatic read retry policy. For a failed booking-list read, keep booking disabled or allow the caller to submit. If automatic create retries are wanted, specify how the caller can determine the result of the original request without creating an additional booking.
    ~~~
    
    ~~~sh
    git diff --no-index --check /dev/null docs/specs/booking-create.md
    ~~~
    
    Exit code 1.
    
    No output.
    
    ~~~sh
    ls evidence/booking-create/P05.md
    ~~~
    
    Exit code 1.
    
    ~~~text
    ls: evidence/booking-create/P05.md: No such file or directory
    ~~~
    
    ~~~sh
    git add -- docs/specs/booking-create.md
    ~~~
    
    Exit code 0.
    
    No output.
    
    ~~~sh
    git commit -m 'docs(spec): draft booking-create specification' -m $'Role: builder\nAgent: Codex (GPT-6)\nSpec: docs/specs/booking-create.md\nRecord: evidence/booking-create/P05.md'
    ~~~
    
    Exit code 128.
    
    ~~~text
    fatal: Unable to create '~/Projects/verified-agentic-coding-sample/.git/index.lock': Operation not permitted
    ~~~
    
    ~~~sh
    git commit -m 'docs(spec): draft booking-create specification' -m $'Role: builder\nAgent: Codex (GPT-6)\nSpec: docs/specs/booking-create.md\nRecord: evidence/booking-create/P05.md'  # approved retry outside the sandbox
    ~~~
    
    Exit code 0.
    
    ~~~text
    [spec/booking-create b8e8131] docs(spec): draft booking-create specification
     1 file changed, 97 insertions(+)
     create mode 100644 docs/specs/booking-create.md
    ~~~
    
    ~~~sh
    git rev-parse HEAD
    ~~~
    
    Exit code 0.
    
    ~~~text
    b8e8131ca595eff88b21ab9393841688e76974ad
    ~~~
    
    ~~~sh
    git diff --check main..HEAD
    ~~~
    
    Exit code 0.
    
    No output.
    
    ~~~sh
    cat AGENTS.md docs/conventions.md
    ~~~
    
    Exit code 0.
    
    ~~~text
    # Project instructions
    
    This repository accompanies a book about verified agentic coding. One agent builds, a second agent reviews independently, and a human developer decides which review findings to act on.
    
    Follow the [repository conventions](docs/conventions.md) for pull requests, commits, reviews, decisions, and run evidence.
    
    Either tool can take either role. The prompt specifies the role for the session.
    
    ## Builder
    
    Implement exactly what the spec says and write tests for each requirement. List assumptions explicitly for the developer. Make small commits that follow the conventions and save run evidence for each prompt.
    
    ## Reviewer
    
    Never change application code or tests. Write only under `reviews/` and `evidence/`, report findings in the required format, and label findings `inferred` when based on reading alone or `executed` when you ran something to verify them.
    # Repository conventions
    
    ## Pull requests and history
    
    - Work reaches `main` only through pull requests. Open one pull request per reviewable unit, such as the starter project, a feature specification, or a feature implementation. Keep the review and the fixes it leads to in the same pull request so readers can see each finding and its fix together.
    - The developer opens, judges, and merges pull requests. This is a single-developer project with no separate approver. The developer signs off by committing `decisions.md` and merging the pull request.
    - Agents never merge a pull request.
    - Use a merge commit. Never squash, amend, rebase published commits, or force-push.
    
    ## Commits
    
    Use the commit types `chore`, `feat`, `test`, `fix`, `ci`, `docs`, `review`, `decision`, and `evidence`.
    
    End every commit message with these trailers:
    
    ```text
    Role: builder | reviewer | developer
    Agent: <tool and model, or "none" for human commits>
    ```
    
    Include `Spec:`, `Finding:`, and `Record:` trailers where they apply.
    
    ## Reviews
    
    - Each review targets one commit. Record its full SHA in the review file.
    - Save the reviewer's output unedited in `reviews/<unit>/round-<n>.md`. These files are the source of truth. A pull request comment may summarize and link to them, since comments do not appear in the Git history.
    - Finding IDs are unique across the repository and begin with the unit prefix, for example `STARTER-001`, `SPEC-001`, and `BOOKING-001`.
    - Each finding includes its ID, requirement, location (`file:line`), claim, evidence, how to verify, severity, confidence, and basis. Use `executed` when the reviewer ran something and `inferred` when the reviewer only read the code.
    
    ## Decisions
    
    The developer saves their judgment in `reviews/<unit>/decisions.md`. For each finding, record the finding ID, validity, action, evidence, reason, and who verified it. Record validity and action separately.
    
    | Field | Allowed values |
    | --- | --- |
    | Validity | `valid`, `invalid`, `inconclusive`, `out-of-scope` |
    | Action | `fix-now`, `defer`, `dismiss`, `investigate` |
    
    A valid finding can be deferred. Exclude out-of-scope findings from the count of wrong findings.
    
    ## Evidence
    
    - Save the commands run and their full output in the repository. Each tool keeps one continuing session for the project. Keep evidence per prompt by writing `evidence/<unit>/<prompt-id>.md` for every prompt, with the prompt ID, role, agent and model, base commit SHA, every command and its full output, and the resulting commit SHAs. If the prompt ran no commands, the record says so.
    - Never overwrite a record. If a prompt runs again for the same unit, add an attempt suffix, for example `P10-BOOKING-001-attempt-02.md`.
    - Agent-written records may be incomplete. When a pull request is finished, the developer separately exports the tool's own session transcript, removes secrets, and commits a copy to `evidence/<unit>/sessions/`. If anything was removed, the file says so. Where the records differ, the transcript is authoritative.
    - Save screenshots, when taken, in `evidence/<unit>/screenshots/`.
    
    ## Safety
    
    Keep secrets and personal data out of the repository. Configuration comes from environment variables documented in an `.env.example` file.
    
    ## Versions
    
    ### Dependency versions
    
    The versions below were verified in the starter containers. The full Python package set is pinned in `backend/requirements.txt`, and the frontend packages are locked in `frontend/package-lock.json`. `compose.yaml` pins the PostgreSQL image by digest. `backend/Dockerfile` and `frontend/Dockerfile` pin the Python and Node base images by digest.
    
    | Area | Installed versions |
    | --- | --- |
    | Backend runtime | Python 3.15.2, pip 26.2.2 |
    | Backend packages | FastAPI 0.168.0, SQLAlchemy 2.1.10, Alembic 1.20.1, Psycopg and psycopg-binary 3.3.10, Uvicorn 0.56.0 |
    | Backend tests | pytest 9.2.0, HTTPX2 2.18.1 |
    | Database | PostgreSQL 19.0 |
    | Frontend runtime and build | Node.js 26.15.0, npm 11.21.3, React and React DOM 19.3.1, TypeScript 7.0.2, Vite 8.4.2 |
    | Frontend types | @types/node 26.6.12, @types/react 19.3.3, @types/react-dom 19.3.0 |
    | Frontend tests | Vitest 5.1.2, React Testing Library 16.3.3, jsdom 31.2.0 |
    
    ### Agent tooling
    
    The developer fills in the tool, version, and model for each entry.
    
    | Entry | Tool | Version | Model |
    | --- | --- | --- | --- |
    | 1(builder) | Codex | 0.177.3 | GPT-6.2 Sol |
    | 2(reviewer) | Claude Code | 2.1.346 | Claude Opus 5.5 |
    ~~~
    
    ~~~sh
    git status --short --branch
    ~~~
    
    Exit code 0.
    
    ~~~text
    ## spec/booking-create
    ~~~
    
    ~~~sh
    python3 - <<'PY'
    from pathlib import Path
    from tempfile import NamedTemporaryFile
    
    spec = Path("docs/specs/booking-create.md").read_text()
    questions = spec.split("\n## Open questions\n", 1)[1]
    with NamedTemporaryFile(mode="w", prefix="booking-create-P05-pr-", suffix=".md", dir="/tmp", delete=False) as body:
        body.write(
            "Drafts the first feature specification with acceptance examples for all seven booking requirements, "
            "the proposed API and screen behavior, and the decisions needed before implementation. "
            "See the [specification](docs/specs/booking-create.md) and [run record](evidence/booking-create/P05.md).\n"
            "\n## Open questions\n" + questions
        )
        print(body.name)
    PY
    ~~~
    
    Exit code 0.
    
    ~~~text
    /tmp/booking-create-P05-pr-76_sj6fl.md
    ~~~

## Activity

    $ git add -- evidence/booking-create/P05.md
    ✓ • 0ms

## Activity

    $ git diff --cached --check
    evidence/booking-create/P05.md:217: trailing whitespace.
    +
    evidence/booking-create/P05.md:228: trailing whitespace.
    +
    evidence/booking-create/P05.md:239: trailing whitespace.
    +
    evidence/booking-create/P05.md:250: trailing whitespace.
    +
    evidence/booking-create/P05.md:255: trailing whitespace.
    +
    evidence/booking-create/P05.md:265: trailing whitespace.
    +
    ✗ (2) • 0ms

## Activity

    $ python3 - <<'PY'
        from pathlib import Path
        
        record = Path("evidence/booking-create/P05.md")
        content = record.read_text()
        content = content.replace(
            "Personal names and email addresses were removed from the Git history output.",
            "Personal names and email addresses were removed from the Git history output. Whitespace-only lines in that output were normalized."
        )
        content = "\n".join(line.rstrip() for line in content.splitlines())
        record.write_text(content + """
        ~~~sh
        git add -- evidence/booking-create/P05.md
        ~~~
        
        Exit code 0.
        
        No output.
        
        ~~~sh
        git diff --cached --check
        ~~~
        
        Exit code 2.
        
        ~~~text
        evidence/booking-create/P05.md:217: trailing whitespace.
        +
        evidence/booking-create/P05.md:228: trailing whitespace.
        +
        evidence/booking-create/P05.md:239: trailing whitespace.
        +
        evidence/booking-create/P05.md:250: trailing whitespace.
        +
        evidence/booking-create/P05.md:255: trailing whitespace.
        +
        evidence/booking-create/P05.md:265: trailing whitespace.
        +
        ~~~
        
        The flagged lines came from indented blank lines in the Git history output. Their trailing spaces were removed from this record.
        """)
        PY
    ✓ • 0ms

## Activity

    $ git add -- evidence/booking-create/P05.md
    ✓ • 0ms

## Activity

    $ git diff --cached --check
    ✓ • 0ms

## Activity

    $ git commit -m 'evidence(booking): P05 run record' -m $'Role: builder\nAgent: Codex (GPT-6)\nSpec: docs/specs/booking-create.md\nRecord: evidence/booking-create/P05.md'
    [spec/booking-create dad73d1] evidence(booking): P05 run record
     1 file changed, 707 insertions(+)
     create mode 100644 evidence/booking-create/P05.md
    ✓ • 0ms

## Activity

    $ git push --set-upstream origin spec/booking-create
    remote:
    remote: Create a pull request for 'spec/booking-create' on GitHub by visiting:
    remote:      https://github.com/nashorn74/verified-agentic-coding-sample/pull/new/spec/booking-create
    remote:
    To https://github.com/nashorn74/verified-agentic-coding-sample.git
     * [new branch]      spec/booking-create -> spec/booking-create
    branch 'spec/booking-create' set up to track 'origin/spec/booking-create'.
    ✓ • 1.46s

## Activity

    $ gh pr create --repo nashorn74/verified-agentic-coding-sample --base main --head spec/booking-create --title 'Spec: create a booking' --body-file /tmp/booking-create-P05-pr-76_sj6fl.md
    https://github.com/nashorn74/verified-agentic-coding-sample/pull/2
    ✓ • 1.99s

## Activity

    $ git status --short --branch
    ## spec/booking-create...origin/spec/booking-create
    ✓ • 0ms

## Activity

    $ git diff --check main..HEAD
    ✓ • 0ms

## Activity

    $ git log -2 --format='%H %s'
    dad73d102d56963b30e817328072d62f76961dc5 evidence(booking): P05 run record
    b8e8131ca595eff88b21ab9393841688e76974ad docs(spec): draft booking-create specification
    ✓ • 0ms

## Activity

    $ gh pr view 2 --repo nashorn74/verified-agentic-coding-sample --json title,state,baseRefName,headRefName,body --jq '{title,state,baseRefName,headRefName,questions:([.body | scan("OQ-0[1-9]")] | unique)}'
    {"baseRefName":"main","headRefName":"spec/booking-create","questions":["OQ-01","OQ-02","OQ-03","OQ-04","OQ-05","OQ-06","OQ-07","OQ-08","OQ-09"],"state":"OPEN","title":"Spec: create a booking"}
    ✓ • 317ms

## Assistant

Pushed `spec/booking-create` and opened [PR #2, “Spec: create a booking”](https://github.com/nashorn74/verified-agentic-coding-sample/pull/2) against `main`. The PR is open and unmerged.

- The [specification](~/Projects/verified-agentic-coding-sample/docs/specs/booking-create.md) gives concrete acceptance examples for all seven requirements, plus a proposed API contract and screen behavior. All nine open questions are in the PR description and remain for your decision. Commit `b8e8131`.
- The [P05 run record](~/Projects/verified-agentic-coding-sample/evidence/booking-create/P05.md) covers the work through preparation of the PR description. Commit `dad73d1`.

`git diff --check` passed, and the working tree is clean.

## User

P05 (booking-create), attempt 2

Role for this session: builder. Re-read AGENTS.md and docs/conventions.md.
Stay on the branch spec/booking-create and pull it first.

reviews/booking-create/spec-decisions.md records my judgment of
reviews/booking-create/spec-round-1.md and my answers to OQ-01 to OQ-09.
docs/prompts/P05.md is the original prompt.

Revise docs/specs/booking-create.md so that:
- Every open question is replaced by my answer. Remove the "Open questions"
  section and every reference to "options". The spec states one behavior.
- Each finding marked fix-now is resolved as its Reason describes, with the
  examples given there. Do not change anything for SPEC-009 or SPEC-010.
- REQ-01 to REQ-07 keep their wording.
- The spec still does not prescribe how overlap prevention is implemented.

Do not add requirements that are not in the decisions file. If a decision is
unclear or two decisions conflict, do not choose; list it in your final
message.

Commit as "docs(spec): resolve review round 1", Role: builder, with
Finding: trailers listing the fix-now IDs. Write the record to
evidence/booking-create/P05-attempt-02.md and commit it as
"evidence(booking): P05 attempt 2 run record". Push to the pull request.

## Assistant

I’ll reread the repository instructions, pull the PR branch, and check the revised spec against your decisions and the fix-now findings.

## Activity

    $ cat AGENTS.md docs/conventions.md
    # Project instructions
    
    This repository accompanies a book about verified agentic coding. One agent builds, a second agent reviews independently, and a human developer decides which review findings to act on.
    
    Follow the [repository conventions](docs/conventions.md) for pull requests, commits, reviews, decisions, and run evidence.
    
    Either tool can take either role. The prompt specifies the role for the session.
    
    ## Builder
    
    Implement exactly what the spec says and write tests for each requirement. List assumptions explicitly for the developer. Make small commits that follow the conventions and save run evidence for each prompt.
    
    ## Reviewer
    
    Never change application code or tests. Write only under `reviews/` and `evidence/`, report findings in the required format, and label findings `inferred` when based on reading alone or `executed` when you ran something to verify them.
    # Repository conventions
    
    ## Pull requests and history
    
    - Work reaches `main` only through pull requests. Open one pull request per reviewable unit, such as the starter project, a feature specification, or a feature implementation. Keep the review and the fixes it leads to in the same pull request so readers can see each finding and its fix together.
    - The developer opens, judges, and merges pull requests. This is a single-developer project with no separate approver. The developer signs off by committing `decisions.md` and merging the pull request.
    - Agents never merge a pull request.
    - Use a merge commit. Never squash, amend, rebase published commits, or force-push.
    
    ## Commits
    
    Use the commit types `chore`, `feat`, `test`, `fix`, `ci`, `docs`, `review`, `decision`, and `evidence`.
    
    End every commit message with these trailers:
    
    ```text
    Role: builder | reviewer | developer
    Agent: <tool and model, or "none" for human commits>
    ```
    
    Include `Spec:`, `Finding:`, and `Record:` trailers where they apply.
    
    ## Reviews
    
    - Each review targets one commit. Record its full SHA in the review file.
    - Save the reviewer's output unedited in `reviews/<unit>/round-<n>.md`. These files are the source of truth. A pull request comment may summarize and link to them, since comments do not appear in the Git history.
    - Finding IDs are unique across the repository and begin with the unit prefix, for example `STARTER-001`, `SPEC-001`, and `BOOKING-001`.
    - Each finding includes its ID, requirement, location (`file:line`), claim, evidence, how to verify, severity, confidence, and basis. Use `executed` when the reviewer ran something and `inferred` when the reviewer only read the code.
    
    ## Decisions
    
    The developer saves their judgment in `reviews/<unit>/decisions.md`. For each finding, record the finding ID, validity, action, evidence, reason, and who verified it. Record validity and action separately.
    
    | Field | Allowed values |
    | --- | --- |
    | Validity | `valid`, `invalid`, `inconclusive`, `out-of-scope` |
    | Action | `fix-now`, `defer`, `dismiss`, `investigate` |
    
    A valid finding can be deferred. Exclude out-of-scope findings from the count of wrong findings.
    
    ## Evidence
    
    - Save the commands run and their full output in the repository. Each tool keeps one continuing session for the project. Keep evidence per prompt by writing `evidence/<unit>/<prompt-id>.md` for every prompt, with the prompt ID, role, agent and model, base commit SHA, every command and its full output, and the resulting commit SHAs. If the prompt ran no commands, the record says so.
    - Never overwrite a record. If a prompt runs again for the same unit, add an attempt suffix, for example `P10-BOOKING-001-attempt-02.md`.
    - Agent-written records may be incomplete. When a pull request is finished, the developer separately exports the tool's own session transcript, removes secrets, and commits a copy to `evidence/<unit>/sessions/`. If anything was removed, the file says so. Where the records differ, the transcript is authoritative.
    - Save screenshots, when taken, in `evidence/<unit>/screenshots/`.
    
    ## Safety
    
    Keep secrets and personal data out of the repository. Configuration comes from environment variables documented in an `.env.example` file.
    
    ## Versions
    
    ### Dependency versions
    
    The versions below were verified in the starter containers. The full Python package set is pinned in `backend/requirements.txt`, and the frontend packages are locked in `frontend/package-lock.json`. `compose.yaml` pins the PostgreSQL image by digest. `backend/Dockerfile` and `frontend/Dockerfile` pin the Python and Node base images by digest.
    
    | Area | Installed versions |
    | --- | --- |
    | Backend runtime | Python 3.15.2, pip 26.2.2 |
    | Backend packages | FastAPI 0.168.0, SQLAlchemy 2.1.10, Alembic 1.20.1, Psycopg and psycopg-binary 3.3.10, Uvicorn 0.56.0 |
    | Backend tests | pytest 9.2.0, HTTPX2 2.18.1 |
    | Database | PostgreSQL 19.0 |
    | Frontend runtime and build | Node.js 26.15.0, npm 11.21.3, React and React DOM 19.3.1, TypeScript 7.0.2, Vite 8.4.2 |
    | Frontend types | @types/node 26.6.12, @types/react 19.3.3, @types/react-dom 19.3.0 |
    | Frontend tests | Vitest 5.1.2, React Testing Library 16.3.3, jsdom 31.2.0 |
    
    ### Agent tooling
    
    The developer fills in the tool, version, and model for each entry.
    
    | Entry | Tool | Version | Model |
    | --- | --- | --- | --- |
    | 1(builder) | Codex | 0.177.3 | GPT-6.2 Sol |
    | 2(reviewer) | Claude Code | 2.1.346 | Claude Opus 5.5 |
    ✓ • 0ms

## Activity

    $ git rev-parse HEAD
    dad73d102d56963b30e817328072d62f76961dc5
    ✓ • 0ms

## Activity

    $ git status --short --branch
    ## spec/booking-create...origin/spec/booking-create
    ✓ • 0ms

## Activity

    $ git pull --ff-only
    From https://github.com/nashorn74/verified-agentic-coding-sample
       dad73d1..94c8635  spec/booking-create -> origin/spec/booking-create
    Updating dad73d1..94c8635
    Fast-forward
     docs/prompts/P05.md                      |  25 ++
     evidence/booking-create/P06.md           | 599 +++++++++++++++++++++++++++++++
     reviews/booking-create/spec-decisions.md | 269 ++++++++++++++
     reviews/booking-create/spec-round-1.md   | 234 ++++++++++++
     4 files changed, 1127 insertions(+)
     create mode 100644 docs/prompts/P05.md
     create mode 100644 evidence/booking-create/P06.md
     create mode 100644 reviews/booking-create/spec-decisions.md
     create mode 100644 reviews/booking-create/spec-round-1.md
    ✓ • 532ms

## Activity

    $ git rev-parse HEAD
    94c8635219d4340d0110eac8a943b174c901db41
    ✓ • 0ms

## Activity

    $ cat reviews/booking-create/spec-round-1.md
    # Booking-create specification review, round 1
    
    - Reviewed commit: `dad73d102d56963b30e817328072d62f76961dc5` (branch `spec/booking-create`, pull request #2 "Spec: create a booking")
    - File under review: `docs/specs/booking-create.md`, last changed in `b8e8131ca595eff88b21ab9393841688e76974ad`. `dad73d1` only adds `evidence/booking-create/P05.md`.
    - Base: `main` at `1874363d7cf06a47c3c704c47151d75c17ebd66f`
    - Role: reviewer
    - Agent: Claude Code (Claude Opus 5.5)
    - Evidence: [`evidence/booking-create/P06.md`](../../evidence/booking-create/P06.md)
    - Basis for every finding: `inferred`. No code exists yet, so I only read the spec. I also read the starter code it builds on.
    
    ## Summary
    
    The spec is careful, and it marks most of its own choices as options under open questions OQ-01 to OQ-09. The seven requirements are clear. Most of the problems are in the acceptance criteria and in places where the drafted choices go further than the open questions say:
    
    - Concurrency (REQ-05) is specified by a test that cannot show the requirement holds. No example covers two concurrent bookings that are both valid.
    - A zero-length or reversed range inside an existing booking meets both the 422 rule (REQ-02) and the overlap definition, which the spec says applies to all ranges. The spec gives no order between them.
    - REQ-02 and the equal-start-and-end boundary are only shown with UTC strings. Nothing tests that "later than" compares instants when the offsets differ. Daylight saving has no example at all.
    - REQ-07's acceptance criteria only exist under one option of OQ-05. The fixed 2027 dates break under one option of OQ-06.
    - The error table, the screen section, and the Data section settle questions that the open questions list as unresolved. Some error rows overlap or depend on limits that are never defined.
    
    There are 14 findings: 6 Medium and 8 Low. None is High, because nothing is built yet and each finding can be fixed in the text.
    
    One limitation: the developer's original requirement text is not in the repository. `evidence/booking-create/P05.md` does not quote the builder prompt. I took REQ-01 to REQ-07 as the developer's requirements, as `docs/specs/booking-create.md:5` says ("capture the agreed behavior"), and treated everything else in the spec as drafted by the builder. Findings that depend on this assumption say so in their confidence.
    
    ## Findings
    
    ### SPEC-001: The REQ-05 acceptance test cannot show that exactly one concurrent request succeeds
    
    - Requirement: REQ-05, "When overlapping requests arrive at the same time, exactly one succeeds."
    - Location: `docs/specs/booking-create.md:68`, `docs/specs/booking-create.md:72`
    - Claim: The example releases two POSTs once from a client-side barrier and expects one `201` and one `409`. A client-side barrier does not make the server handle the two requests at the same time. Two outcomes follow:
      1. A check-then-insert implementation with no locking or constraint passes whenever the server happens to finish one request before it reads for the other. With a single run and a fast handler that is likely, so the test usually passes on broken code.
      2. An implementation that handles requests one at a time also passes, which is fine, but then the example proves nothing about the race.
    
      The example gives no repetition count, no way to hold one request between its overlap check and its write, and no check that the two requests actually overlapped on the server. Line 72 leaves the concurrency mechanism to the implementation, so the spec has no test that tells a correct mechanism from a missing one.
    - Evidence: Line 68 says only "release two independently in-flight POSTs together from a client-side barrier" and "Neither request waits for the other's response". The second sentence is about the client and does not constrain the server.
    - How to verify: Picture a handler that runs `SELECT` for overlaps and then `INSERT`, with no lock and no exclusion constraint. Run the line 68 example once against a single local worker. Nothing in the example makes it fail. A test that can fail on this handler needs either many repetitions with a failure threshold or a deterministic interleaving point. The spec specifies neither.
    - Severity: Medium. REQ-05 is the hardest requirement to get right, and as written its acceptance test gives false confidence.
    - Confidence: High
    - Basis: inferred
    
    ### SPEC-002: No case for concurrent requests that touch or do not overlap
    
    - Requirement: REQ-04 ("A booking may start at the exact time another booking ends") together with REQ-05
    - Location: `docs/specs/booking-create.md:67-68`
    - Claim: REQ-04 is tested only one request after another. REQ-05 is tested only with two overlapping requests. No example sends two concurrent requests for touching ranges (`10:00`–`11:00` and `11:00`–`12:00`) or for separate ranges and expects both to succeed. Common ways to meet REQ-05 can wrongly reject such a pair:
      - an exclusion constraint whose range bounds include both ends (`[]` instead of `[)`)
      - a lock or serialization failure on the loser that gets mapped to `409`
      - a lock on the whole resource with a timeout
    
      Each of these passes every current example and still breaks REQ-04 under load.
    - Evidence: Line 67 runs two creates in sequence ("create `11:00`–`12:00` and then `09:00`–`10:00`"). Line 68 uses only overlapping ranges. Line 37 says "the losing concurrent request" returns `409`, but it does not say that requests that do not overlap must both win.
    - How to verify: List every example that sends more than one POST at the same time. Only line 68 does, and its ranges overlap.
    - Severity: Medium
    - Confidence: High
    - Basis: inferred
    
    ### SPEC-003: A zero-length or reversed range inside an existing booking meets both the 422 and 409 rules
    
    - Requirement: REQ-02 and REQ-06, with the overlap definition
    - Location: `docs/specs/booking-create.md:65`, `docs/specs/booking-create.md:69`, `docs/specs/booking-create.md:72`, `docs/specs/booking-create.md:37-38`, `docs/specs/booking-create.md:95`
    - Claim: Line 72 says two ranges overlap when each starts before the other's end, and that "this defines the required outcome for all ranges". Take Room A booked `10:00`–`11:00` and a request for `10:30`–`10:30`. Then `10:30 < 11:00` and `10:00 < 10:30`, so by line 72 the request overlaps and should get `409 booking_overlap`. By REQ-02 and line 38 it should get `422 invalid_time_range`. A reversed range such as `10:45`–`10:30` matches both in the same way. The REQ-02 examples only use an empty Room A (line 65), so they never reach this case. OQ-07 asks about priority between caller, resource and payload errors, but not between range validation and overlap.
    - Evidence: Quoted text at line 72. The REQ-02 fixture is "With Room A empty" at line 65.
    - How to verify: Apply the line 72 rule by hand to an existing `10:00`–`11:00` and a request for `10:30`–`10:30`. Then look for an example or rule that picks `409` or `422`. There is none.
    - Severity: Medium. This is the equal-start-and-end boundary, and two tests written from the spec can give opposite answers.
    - Confidence: High
    - Basis: inferred
    
    ### SPEC-004: REQ-02 and the equal-time boundary are never tested with different offsets
    
    - Requirement: REQ-02, "The end time must be later than the start time", and REQ-07
    - Location: `docs/specs/booking-create.md:65`, `docs/specs/booking-create.md:70`, `docs/specs/booking-create.md:29`
    - Claim: Under the offset wire option (line 29), start and end can carry different offsets. `start_at=2027-01-15T11:00:00+01:00` and `end_at=2027-01-15T10:00:00Z` are the same instant and must be rejected, but the strings differ and the end's wall-clock time is earlier. `start_at=2027-01-15T11:00:00+01:00` with `end_at=2027-01-15T10:30:00Z` is valid, even though `10:30` looks earlier than `11:00`. All REQ-02 examples use UTC. The REQ-07 offset examples check storage and overlap, not the range check. An implementation that compares strings, or local wall-clock times without offsets, passes every example. Line 72 says to compare instants for overlap, but nothing says the same for REQ-02.
    - Evidence: Line 65 examples are `10:00`–`10:00`, `10:00`–`09:59` and `10:00`–`10:01`, all in UTC by the convention at line 60. Line 70 checks only overlap (`409`/success) for offset inputs.
    - How to verify: Look for any example whose start and end have different offsets. There is none.
    - Severity: Medium
    - Confidence: High
    - Basis: inferred
    
    ### SPEC-005: REQ-07's acceptance criteria only exist under one OQ-05 option
    
    - Requirement: REQ-07, "Times are stored and compared as timezone-aware values."
    - Location: `docs/specs/booking-create.md:70`, `docs/specs/booking-create.md:93`
    - Claim: REQ-07 is agreed behavior, but every acceptance check in its row depends on "the offset wire option". OQ-05 also offers "accept UTC with `Z` only". Under that option the `+01:00` and `-05:00` requests at line 70 would be rejected as malformed, and no check remains that shows values are timezone-aware or compared as instants. The requirement would have no acceptance test. "Read the stored values and verify they are timezone-aware" also needs a direct database read, and the spec does not say what counts as timezone-aware storage (for example, a PostgreSQL `timestamptz` column versus naive UTC values in a `timestamp` column).
    - Evidence: Line 70: "Submit `2027-01-15T11:00:00+01:00`… under the offset wire option." Line 93 lists "accept UTC with `Z` only" as a choice.
    - How to verify: Choose the `Z`-only option of OQ-05 and work through each sentence of line 70. Each check either becomes a `422` or has nothing left to test.
    - Severity: Medium
    - Confidence: High
    - Basis: inferred
    
    ### SPEC-006: The error table settles OQ-05 and OQ-07 choices that the open questions leave open
    
    - Requirement: Spec line 5: "Where an example depends on an open question, it shows the result for a named option."
    - Location: `docs/specs/booking-create.md:39-40`, `docs/specs/booking-create.md:93`, `docs/specs/booking-create.md:95`
    - Claim: Lines 39-40 say that a time "outside the supported precision or range" gets `422 invalid_start_at` / `invalid_end_at`. OQ-05 (line 93) still asks "whether out-of-precision inputs are rejected or normalized". The table therefore picks "rejected" without naming it as an option. The choice also affects the range rules. If normalization were chosen, truncating `10:00:00.4Z`–`10:00:00.9Z` to whole seconds would produce a zero-length range, and rounding could make touching ranges overlap. No example covers either result. Line 39's "missing an offset" is labeled as an option at line 29, so that part is fine.
    - Evidence: Quoted text at lines 39 and 93.
    - How to verify: Compare the error table rows with the choices listed in OQ-05.
    - Severity: Low
    - Confidence: High
    - Basis: inferred
    
    ### SPEC-007: Error rows overlap, and some cannot be tested as written
    
    - Requirement: REQ-02 and the error contract
    - Location: `docs/specs/booking-create.md:39-41`, `docs/specs/booking-create.md:83`
    - Claim: For several inputs, more than one row applies, so a test cannot be written:
      - A missing `start_at` key, `"start_at": null`, `"start_at": 123`, or `"start_at": ""` could be "blank" or "malformed" (`422 invalid_start_at`, line 39) or "the wrong shape" (`400 invalid_request`, line 41). The spec does not say which.
      - Line 41's "violates the selected body-field policy" points to a policy that has not been chosen (OQ-07, unknown fields).
      - Lines 39-40's "outside the supported precision or range" points to limits that are not defined (OQ-05). No test can find the boundary.
      - On the screen, line 83 does not say which message shows when Start and End are both blank. Line 56 says only "use the messages in the error table".
    - Evidence: Quoted text at lines 39-41, 56 and 83.
    - How to verify: Try to write the expected status and code for a POST body of `{"end_at":"2027-01-15T11:00:00Z"}`. Both line 39 and line 41 could apply.
    - Severity: Medium
    - Confidence: High
    - Basis: inferred
    
    ### SPEC-008: The screen section depends on open questions it does not name, and one choice contradicts OQ-09
    
    - Requirement: Spec line 5, as in SPEC-006
    - Location: `docs/specs/booking-create.md:51`, `docs/specs/booking-create.md:54`, `docs/specs/booking-create.md:56`, `docs/specs/booking-create.md:89`, `docs/specs/booking-create.md:97`
    - Claim: Line 51 says the screen section follows "the explicit-selection and refresh options in OQ-08 and the UTC option in OQ-05". The section also depends on choices it does not name:
      - OQ-01: step 4 sends "the caller header", but the screen's source for the caller ID is still open. No screen test can be written until it is answered.
      - OQ-04: list scope, order and hidden caller.
      - OQ-09: step 2 says "keep **Book** disabled until the current list loads successfully" with no condition. OQ-09 (line 97) still offers "keep booking disabled or allow the caller to submit". Line 54 contradicts the open question, because it does not present its choice as an option.
    
      Step 4 does name its OQ-09 option ("Under the manual recovery option"), so the gap is only partial.
    - Evidence: Quoted text at lines 51, 54 and 97.
    - How to verify: For each sentence in steps 1-4, find the open question it depends on, then check whether line 51 or the sentence names that option.
    - Severity: Low
    - Confidence: High
    - Basis: inferred
    
    ### SPEC-009: The caller-identity design is stated as fact, not offered as an option
    
    - Requirement: REQ-01, "A user can create a booking for a resource". Line 3 puts authentication out of scope.
    - Location: `docs/specs/booking-create.md:11`, `docs/specs/booking-create.md:13`, `docs/specs/booking-create.md:15`, `docs/specs/booking-create.md:89-90`
    - Claim: The Data section and line 15 state the following without offering them as options:
      - a seeded users table
      - a foreign key from each booking to a seeded user
      - a custom `X-User-Id` header on create
    
      OQ-01 and OQ-02 ask only where the screen gets the ID and which endpoints need the header. They do not ask whether a users table or a header is wanted. The requirements say "a user" and nothing about storing or validating users. This adds a table, seed data, two error codes (`missing_user_id`, `unknown_user_id`) and a header to every create test.
    - Evidence: Lines 11, 13 and 15. OQ-01 and OQ-02 at lines 89-90. REQ-01 at line 64.
    - How to verify: Ask the developer whether the original requirements mentioned seeded users or a caller header. The repository does not record the original prompt (see the limitation in the summary).
    - Severity: Low
    - Confidence: Medium. The developer may have asked for seeded users in text I cannot see.
    - Basis: inferred
    
    ### SPEC-010: Fixed 2027 dates break if OQ-06 adds a past-time limit
    
    - Requirement: All acceptance examples, with OQ-06
    - Location: `docs/specs/booking-create.md:60`, `docs/specs/booking-create.md:94`
    - Claim: Every example uses 15 January 2027 (line 60). Today is 12 December 2026. OQ-06 offers "a past-time restriction, lead time, … or advance-booking limit". If any of these is chosen, every create example starts failing after 15 January 2027 (or earlier, with a lead time), unless tests control the server clock. The spec does not say how tests set "now", and OQ-06 asks for a "clock reference" only for the limit itself, not for the acceptance fixtures. Under the current draft option (no limits) the examples hold.
    - Evidence: Line 60: "Times below refer to 15 January 2027." Line 94 lists the limit options.
    - How to verify: Choose a past-time restriction in OQ-06 and run the line 64 example with a real clock after 15 January 2027. It conflicts with the restriction.
    - Severity: Low
    - Confidence: High
    - Basis: inferred
    
    ### SPEC-011: The display format cannot show the precision the API accepts, and two screen rules cannot be tested
    
    - Requirement: REQ-07 and the screen description
    - Location: `docs/specs/booking-create.md:29`, `docs/specs/booking-create.md:54-55`
    - Claim:
      - Line 55 shows times as `YYYY-MM-DD HH:mm`, but line 29 says the API accepts seconds. Line 55 then asks the screen to "display sufficient precision to distinguish list entries that the API permits at finer resolutions, subject to OQ-05". Bookings created through the API at `10:00:00Z`–`10:00:30Z` and `10:00:30Z`–`10:01:00Z` are both valid and touching, but they would show as `10:00–10:00` and `10:00–10:01`. The two sentences conflict. The second sentence does not say what to show, so it cannot be tested.
      - Line 54, "Clear the previous resource's list promptly", has no measurable limit.
      - Line 54, "Ignore responses for a resource selection that is no longer current, including when a user switches away and back": in an A → B → A sequence, it is unclear whether the first A response counts as current once A is selected again. Two reasonable implementations disagree.
    - Evidence: Quoted text at lines 29, 54 and 55.
    - How to verify: Try to write a Vitest assertion for "sufficient precision" and for "promptly". Neither has an expected value.
    - Severity: Low
    - Confidence: High
    - Basis: inferred
    
    ### SPEC-012: No example crosses a daylight-saving change
    
    - Requirement: REQ-07
    - Location: `docs/specs/booking-create.md:70`, `docs/specs/booking-create.md:93`
    - Claim: All examples are dated 15 January, when no common zone changes its clocks. With explicit offsets on the wire, a booking across a DST change is still well-defined. For example, `2027-03-14T01:30:00-05:00`–`2027-03-14T03:30:00-04:00` lasts one hour, not two. But no example checks that duration, overlap and REQ-02 are computed on instants across such a change. If the developer chooses a resource or browser zone in OQ-05, the screen also needs behavior for the skipped hour and the repeated hour. Line 93 lists those choices but the spec gives no example for any option. Under the drafted UTC screen option the screen is unaffected. The wire-level case applies under every option that accepts offsets.
    - Evidence: Line 60 fixes the date. Line 93 says only "reject ambiguous/nonexistent local times or provide explicit disambiguation".
    - How to verify: Look for any example whose start and end carry different offsets because of a DST change. There is none.
    - Severity: Low
    - Confidence: High
    - Basis: inferred
    
    ### SPEC-013: "Accept RFC 3339" covers forms the spec does not address
    
    - Requirement: REQ-07, with the wire-format option
    - Location: `docs/specs/booking-create.md:29`, `docs/specs/booking-create.md:39-40`
    - Claim: Line 29 says both fields accept "RFC 3339 date-time strings with seconds and an explicit `Z` or numeric offset". RFC 3339 also allows the following forms, and the spec does not say whether each is accepted or gets `422`:
      - lowercase `t` and `z`
      - the `-00:00` "unknown local offset"
      - a leap second (`23:59:60`), which many date-time parsers, including Python's `datetime`, cannot represent
      - offsets that push an instant past the representable range, such as `0001-01-01T00:00:00+01:00`
    
      "Accept RFC 3339" as written would require all of them, which is probably not intended.
    - Evidence: Quoted text at line 29. The "supported range" in lines 39-40 is not defined (see SPEC-007).
    - How to verify: Read RFC 3339 section 5.6 and section 5.7 ("time-second" may be 60, and the note on "T" and "Z" case). Compare with line 29.
    - Severity: Low
    - Confidence: Medium. A developer may treat these as obviously out of scope, but a test author cannot tell.
    - Basis: inferred
    
    ### SPEC-014: Fixture gaps in the screen examples
    
    - Requirement: Screen acceptance examples
    - Location: `docs/specs/booking-create.md:60`, `docs/specs/booking-create.md:80`, `docs/specs/booking-create.md:84-85`
    - Claim:
      - Line 80 seeds bookings "starting at `14:00` and `10:00`" but gives no end times, yet the expected result checks "each with its end time".
      - Line 85 needs "another caller", but the fixture at line 60 seeds only `user-1`.
      - Line 84 expects "the screen shows the table's message for each returned error" for a malformed body, a missing header, an unknown user and `room-missing`. The screen as described cannot cause most of these errors. It always sends well-formed JSON and the caller header, and it only lists existing resources. The test therefore has to mock responses. The spec does not say so, or say which layer is mocked.
    - Evidence: Quoted text at lines 60, 80, 84 and 85.
    - How to verify: Try to set up the fixture for line 80 and line 85 from the spec text alone.
    - Severity: Low
    - Confidence: High
    - Basis: inferred
    
    ## Out of scope
    
    These are not findings, because they are outside the stated scope or already acknowledged. I list them in case the developer thinks leaving them out is risky.
    
    - Caller identity can be spoofed. Line 15 already says the header "provides no security". Any user can create bookings as any other seeded user. This is acceptable only while authentication stays out of scope.
    - Unbounded booking lists. Under the "all bookings" option of OQ-04, `GET …/bookings` returns every booking a resource has ever had, with no paging. This is fine for a demo but grows without limit.
    - Duplicate creates after a lost response. OQ-09 already notes that retrying a POST safely needs a way to learn the original result, such as an idempotency key. The drafted manual recovery avoids the problem by not retrying automatically.
    
    ## Counts
    
    | Severity | Count | IDs |
    | --- | --- | --- |
    | High | 0 | |
    | Medium | 6 | SPEC-001, SPEC-002, SPEC-003, SPEC-004, SPEC-005, SPEC-007 |
    | Low | 8 | SPEC-006, SPEC-008, SPEC-009, SPEC-010, SPEC-011, SPEC-012, SPEC-013, SPEC-014 |
    
    Next ID: SPEC-015.
    
    Status: 14 findings for the developer to judge. All are inferred.
    ✓ • 0ms

## Activity

    $ cat reviews/booking-create/spec-decisions.md
    # Decisions: booking-create specification, review round 1
    
    - Review: reviews/booking-create/spec-round-1.md
    - Reviewed commit: dad73d1 (spec last changed in b8e8131)
    - Reviewer: Claude Code (Claude Opus 5.5)
    - Decided by: Kumho Jeong (developer)
    
    ## Summary
    
    | ID | Severity | Validity | Action |
    |---|---|---|---|
    | SPEC-001 | Medium | valid | fix-now |
    | SPEC-002 | Medium | valid | fix-now |
    | SPEC-003 | Medium | valid | fix-now |
    | SPEC-004 | Medium | valid | fix-now |
    | SPEC-005 | Medium | valid | fix-now |
    | SPEC-006 | Low | valid | fix-now |
    | SPEC-007 | Medium | valid | fix-now |
    | SPEC-008 | Low | valid | fix-now |
    | SPEC-009 | Low | invalid | dismiss |
    | SPEC-010 | Low | valid | dismiss |
    | SPEC-011 | Low | valid | fix-now |
    | SPEC-012 | Low | valid | fix-now |
    | SPEC-013 | Low | valid | fix-now |
    | SPEC-014 | Low | valid | fix-now |
    
    Totals: 14 findings. 13 valid (12 fix-now, 1 dismiss), 1 invalid.
    Wrong findings in this round: 1 (SPEC-009).
    
    ## Answers to the open questions
    
    These answers replace every "option" in the spec. After the revision the
    spec states one behavior and no longer refers to options.
    
    - OQ-01: The screen uses a fixed demo caller from configuration,
      `VITE_DEMO_USER_ID`, default `user-1`. Seed data, created by a migration:
      users `user-1` (Alice) and `user-2` (Bob); resources `room-a` (Room A)
      and `room-b` (Room B).
    - OQ-02: `X-User-Id` is required on POST only. The GET endpoints ignore it.
      Missing header, or a value that is empty or only whitespace:
      `400 missing_user_id`. Any other value that is not exactly a seeded ID
      (no trimming, case-sensitive): `400 unknown_user_id`. More than one
      `X-User-Id` header: `400 invalid_request`.
    - OQ-03: Approve the draft: resource-scoped paths, opaque string IDs,
      wrapped lists, the draft field names, `200`/`201`, the
      `{"error":{"code":...}}` envelope, and `404 resource_not_found`.
      Resources sort by name, then ID, case-sensitive code point order.
    - OQ-04: List all bookings of the selected resource, earliest start first.
      Show start and end only. Responses do not include the user ID.
    - OQ-05:
      - Screen: UTC only, labeled "UTC". Form inputs have minute precision and
        are sent with `:00` seconds and `Z`.
      - List display: `YYYY-MM-DD HH:mm:ss`, so every instant the API accepts
        can be shown exactly.
      - Wire input: `YYYY-MM-DDTHH:MM:SS` followed by `Z` or `+HH:MM`/`-HH:MM`.
        Uppercase `T` and `Z` only. Whole seconds only. Rejected with the
        field's `422` code: fractional seconds, lowercase `t`/`z`, `-00:00`,
        second `60`, a missing offset, and an instant outside
        `2000-01-01T00:00:00Z` (inclusive) to `2100-01-01T00:00:00Z`
        (exclusive). Nothing is normalized or rounded.
      - Responses: the same instants in UTC with `Z`, whole seconds.
    - OQ-06: No additional limits. Any positive duration inside the supported
      range is allowed, including past times. No requirement depends on the
      current time.
    - OQ-07: Keep the draft statuses, codes and copy. Unknown JSON fields are
      ignored. Only the first failure is reported, checked in this order:
      1. caller header (`missing_user_id`, `unknown_user_id`, multiple headers)
      2. resource exists (`404 resource_not_found`)
      3. body is a JSON object and `start_at` and `end_at` are present and are
         strings (`400 invalid_request`; this covers missing, `null` and
         non-string values)
      4. `start_at` is valid (`422 invalid_start_at`; empty string counts here)
      5. `end_at` is valid (`422 invalid_end_at`)
      6. end is later than start, compared as instants (`422 invalid_time_range`)
      7. no overlap (`409 booking_overlap`)
      On the screen, the same order applies to the form: Start, then End, then
      the range. Both blank shows the Start message.
    - OQ-08: The booking screen replaces the starter health view at `/`. The
      `/api/health` endpoint stays. The caller must select a resource; nothing
      is preselected. Changing the resource clears Start and End. On `201`:
      show "Booking created.", clear Start and End, re-fetch the list. On
      `409`: show the overlap message, keep the inputs, re-fetch the list
      automatically. Draft labels and copy are approved.
    - OQ-09: Approve the draft: manual **Retry** for failed reads, **Refresh
      bookings** after an unconfirmed POST, no automatic retry of any request.
      **Book** stays disabled while the current resource's list has not loaded.
    
    ## SPEC-001: The REQ-05 test cannot show that exactly one request succeeds
    
    - Validity: valid
    - Action: fix-now
    - Evidence: spec line 68. A single release from a client barrier passes
      against a check-then-insert handler whenever the requests do not
      interleave on the server.
    - Reason: REQ-05 is the requirement most likely to be implemented wrongly,
      so its test must be able to fail. Revise the example: run the overlapping
      pair at least 50 times, each round on a fresh empty resource, against the
      real PostgreSQL database with separate connections; every round must give
      exactly one `201` and one `409` and leave exactly one booking. The
      implementation pull request must also show this test failing once with
      the overlap protection deliberately removed, and record that run in its
      evidence. The spec still does not prescribe the mechanism.
    - Verified by: Spec round 2 review, and the failing run in P07 evidence.
    
    ## SPEC-002: No concurrent case for touching or separate ranges
    
    - Validity: valid
    - Action: fix-now
    - Evidence: spec lines 67-68. Only overlapping pairs are sent concurrently.
    - Reason: An over-eager lock or a closed range bound would reject valid
      pairs and still pass every example. Add two concurrent examples under the
      same repetition rule as SPEC-001: `10:00`-`11:00` with `11:00`-`12:00`,
      and `10:00`-`11:00` with `13:00`-`14:00`. Both requests succeed in every
      round.
    - Verified by: Spec round 2 review.
    
    ## SPEC-003: A zero-length or reversed range inside a booking fits 422 and 409
    
    - Validity: valid
    - Action: fix-now
    - Evidence: spec lines 65 and 72. The overlap definition "applies to all
      ranges", and REQ-02 examples only use an empty room.
    - Reason: Settled by the OQ-07 order: range validation comes before the
      overlap check, so `422 invalid_time_range` wins. Restrict the overlap
      definition to valid ranges, and add an example: with Room A booked
      `10:00`-`11:00`, `10:30`-`10:30` and `10:45`-`10:30` each return
      `422 invalid_time_range`.
    - Verified by: Spec round 2 review.
    
    ## SPEC-004: REQ-02 is never tested with different offsets
    
    - Validity: valid
    - Action: fix-now
    - Evidence: spec line 65 uses UTC only; line 70 tests offsets only for
      overlap.
    - Reason: A string or wall-clock comparison would pass today. Add to REQ-02:
      `start_at=2027-01-15T11:00:00+01:00`, `end_at=2027-01-15T10:00:00Z`
      returns `422 invalid_time_range` (same instant), and
      `start_at=2027-01-15T11:00:00+01:00`, `end_at=2027-01-15T10:30:00Z`
      returns `201`. State that REQ-02 compares instants.
    - Verified by: Spec round 2 review.
    
    ## SPEC-005: REQ-07 criteria exist only under one OQ-05 option
    
    - Validity: valid
    - Action: fix-now
    - Evidence: spec lines 70 and 93.
    - Reason: OQ-05 now chooses offset input with UTC output, so the REQ-07
      examples become unconditional. Also define "stored as timezone-aware":
      the start and end columns are PostgreSQL `timestamp with time zone`, and
      the test checks the column type and the stored instants. This defines
      what REQ-07 means; it does not prescribe overlap prevention.
    - Verified by: Spec round 2 review.
    
    ## SPEC-006: The error table settled precision handling that OQ-05 left open
    
    - Validity: valid
    - Action: fix-now
    - Evidence: spec lines 39-40 and 93.
    - Reason: OQ-05 now decides it: out-of-precision input is rejected, never
      normalized. The table and OQ-05 will then agree. No rounding means the
      zero-length and overlap side effects the reviewer described cannot occur.
    - Verified by: Spec round 2 review.
    
    ## SPEC-007: Error rows overlap and some cannot be tested
    
    - Validity: valid
    - Action: fix-now
    - Evidence: spec lines 39-41, 56 and 83. `{"end_at":"..."}` fits both the
      400 and the 422 row.
    - Reason: Settled by OQ-07 (missing, null and non-string are `400
      invalid_request`; empty or malformed strings are `422`; unknown fields
      ignored; first failure wins in a fixed order) and OQ-05 (exact grammar and
      range). Rewrite the table so each row has one unambiguous condition, and
      add the example from the review with its expected `400 invalid_request`.
    - Verified by: Spec round 2 review.
    
    ## SPEC-008: The screen section depends on unnamed open questions
    
    - Validity: valid
    - Action: fix-now
    - Evidence: spec lines 51, 54, 56 and 97.
    - Reason: Once every open question has one answer, the screen section
      describes one behavior and needs no option labels. Rewrite it from the
      answers to OQ-01, OQ-04, OQ-05, OQ-08 and OQ-09.
    - Verified by: Spec round 2 review.
    
    ## SPEC-009: The caller-identity design is stated as fact, not as an option
    
    - Validity: invalid
    - Action: dismiss
    - Evidence: The developer's P05 prompt says: "The caller is identified by an
      X-User-Id header that refers to a seeded users table; the spec must say
      plainly that this is a placeholder and not a security mechanism." The
      prompt is now committed as docs/prompts/P05.md.
    - Reason: The seeded users table and the header are the developer's
      requirement, not a choice the builder made. The reviewer could not see
      the prompt, because it was not in the repository, and said so: it rated
      confidence Medium and told the developer how to check. The finding is
      wrong, but the cause is missing context, not bad reasoning. From now on
      the prompts given to the builder are committed under docs/prompts/ so a
      reviewer can read them.
    - Verified by: Developer, against the P05 prompt text.
    
    ## SPEC-010: Fixed 2027 dates break if OQ-06 adds a past-time limit
    
    - Validity: valid
    - Action: dismiss
    - Evidence: spec lines 60 and 94.
    - Reason: The reasoning is correct, but its premise is not chosen. OQ-06 is
      answered "no additional limits", and the spec will state that no
      requirement depends on the current time, so the fixed dates stay valid
      after January 2027. No separate change is needed. Revisit only if a time
      limit is added later.
    - Verified by: Not applicable.
    
    ## SPEC-011: Display precision and two untestable screen rules
    
    - Validity: valid
    - Action: fix-now
    - Evidence: spec lines 29, 54 and 55.
    - Reason: The list shows `YYYY-MM-DD HH:mm:ss` (OQ-05), so every accepted
      instant is shown exactly. Replace "promptly" with: on selection, the
      previous list is removed in the same render, before the new request is
      sent. Replace the stale-response rule with: only the response to the most
      recent bookings request is applied; in A -> B -> A, the response to the
      first A request is ignored.
    - Verified by: Spec round 2 review.
    
    ## SPEC-012: No example crosses a daylight-saving change
    
    - Validity: valid
    - Action: fix-now
    - Evidence: spec lines 60, 70 and 93.
    - Reason: The screen is UTC-only, so the screen part does not apply, but
      the wire-level case does. Add to REQ-07, using the Europe/Berlin change
      on 2027-03-28: `2027-03-28T01:30:00+01:00`-`2027-03-28T03:30:00+02:00`
      is created and stored as `00:30Z`-`01:30Z` (one hour). A following
      request for `01:00Z`-`02:00Z` returns `409`; `01:30Z`-`02:30Z` returns
      `201`.
    - Verified by: Spec round 2 review.
    
    ## SPEC-013: "Accept RFC 3339" covers forms the spec does not address
    
    - Validity: valid
    - Action: fix-now
    - Evidence: spec line 29.
    - Reason: Replace "RFC 3339" with the exact grammar from OQ-05, and add one
      rejection example each for lowercase `z`, `-00:00`, second `60`,
      fractional seconds, and a year outside the supported range.
    - Verified by: Spec round 2 review.
    
    ## SPEC-014: Fixture gaps in the screen examples
    
    - Validity: valid
    - Action: fix-now
    - Evidence: spec lines 60, 80, 84 and 85.
    - Reason: Give every seeded booking an end time. Use the seeded `user-2`
      as "another caller". State that screen examples run in Vitest with
      `fetch` stubbed, as the starter's App.test.tsx already does, and that the
      error-message examples use stubbed responses because the screen cannot
      produce those errors itself.
    - Verified by: Spec round 2 review.
    
    ## Next step
    
    The builder revises the spec from these decisions in one commit. Because
    twelve findings change the spec, a narrow round 2 review checks the
    revision before the pull request is merged.
    ✓ • 0ms

## Activity

    $ cat docs/prompts/P05.md docs/specs/booking-create.md
    P05 (booking-create), attempt 2
    
    Role for this session: builder. Re-read AGENTS.md and docs/conventions.md.
    Stay on the branch spec/booking-create and pull it first.
    
    reviews/booking-create/spec-decisions.md records my judgment of
    reviews/booking-create/spec-round-1.md and my answers to OQ-01 to OQ-09.
    docs/prompts/P05.md is the original prompt.
    
    Revise docs/specs/booking-create.md so that:
    - Every open question is replaced by my answer. Remove the "Open questions"
      section and every reference to "options". The spec states one behavior.
    - Each finding marked fix-now is resolved as its Reason describes, with the
      examples given there. Do not change anything for SPEC-009 or SPEC-010.
    - REQ-01 to REQ-07 keep their wording.
    - The spec still does not prescribe how overlap prevention is implemented.
    
    Do not add requirements that are not in the decisions file. If a decision is
    unclear or two decisions conflict, do not choose; list it in your final
    message.
    
    Commit as "docs(spec): resolve review round 1", Role: builder, with
    Finding: trailers listing the fix-now IDs. Write the record to
    evidence/booking-create/P05-attempt-02.md and commit it as
    "evidence(booking): P05 attempt 2 run record". Push to the pull request.
    # Create a booking
    
    The booking screen lets a caller see the existing bookings for a shared resource and book a time range. Authentication, editing, cancellation, and recurring bookings are out of scope.
    
    REQ-01 through REQ-07 capture the agreed behavior. The API shapes and screen examples below form a candidate contract for review. Where an example depends on an open question, it shows the result for a named option. The developer's answers must be recorded here before implementation.
    
    ## Data
    
    | Entity | Data needed |
    | --- | --- |
    | User | A stable ID in a seeded users table. |
    | Resource | A stable ID and display name. |
    | Booking | A stable ID, resource ID, caller's user ID, start instant, and end instant. Each booking refers to an existing resource and seeded user. |
    
    On create, `X-User-Id` identifies the caller by their seeded user ID. The header is a placeholder for caller identification and provides no security. Anyone who knows a seeded ID can supply it. The screen's source for the ID and the read endpoints' header policy are in OQ-01 and OQ-02.
    
    ## API contract
    
    Paths and JSON field names below are draft interface choices (OQ-03). IDs are illustrated as opaque JSON strings. A create request has a JSON object body and `Content-Type: application/json`. The two GET requests have no body. Successful responses have JSON bodies.
    
    | Request | Successful response |
    | --- | --- |
    | `GET /api/resources` | `200 OK` with `{"resources":[{"id":"room-a","name":"Room A"}]}`. An empty result is `{"resources":[]}`. |
    | `GET /api/resources/{resource_id}/bookings` | `200 OK` with `{"bookings":[{"id":"booking-1","resource_id":"room-a","start_at":"2027-01-15T10:00:00Z","end_at":"2027-01-15T11:00:00Z"}]}`. An existing resource with no bookings returns `{"bookings":[]}`. |
    | `POST /api/resources/{resource_id}/bookings` | With `X-User-Id: user-1` and body `{"start_at":"2027-01-15T11:00:00Z","end_at":"2027-01-15T12:00:00Z"}`, returns `201 Created` and the saved booking, for example `{"id":"booking-2","resource_id":"room-a","start_at":"2027-01-15T11:00:00Z","end_at":"2027-01-15T12:00:00Z"}`. The resource comes from the path and the caller comes from the header. |
    
    For the resource ordering option in OQ-03, the resource array sorts by name ascending and then ID ascending, using case-sensitive Unicode code point order. For the booking list option in OQ-04, the booking array contains all bookings of the selected resource in ascending start-instant order. All valid starts for any one resource are distinct because durations are positive and overlap is forbidden. For the caller-visibility option in OQ-04, booking responses omit the recorded user ID.
    
    For the wire-format option in OQ-05, both fields accept RFC 3339 date-time strings with seconds and an explicit `Z` or numeric offset. Responses serialize the same instants in UTC with `Z`. The examples use whole seconds. Fractional precision and other date-time limits are open in OQ-05. Time inputs without an offset have no defined instant under this option and are rejected.
    
    ### Error contract and screen messages
    
    The draft error body is `{"error":{"code":"<code>"}}`. The screen maps the code to fixed display text. A rejected create leaves the persisted bookings unchanged. REQ-06 fixes the conflict status. OQ-02, OQ-03, OQ-06, OQ-07, and OQ-09 cover the remaining error choices. Validation examples assume the other request inputs are valid.
    
    | Condition | Draft HTTP status and code | Draft screen message |
    | --- | --- | --- |
    | Create overlaps an existing booking, including the losing concurrent request | `409` / `booking_overlap` | “This time overlaps an existing booking.” |
    | End equals or precedes start | `422` / `invalid_time_range` | “End time must be later than start time.” |
    | Start is blank, malformed, missing an offset on the wire, or outside the supported precision or range | `422` / `invalid_start_at` | “Enter a valid start date and time.” |
    | End is blank, malformed, missing an offset on the wire, or outside the supported precision or range | `422` / `invalid_end_at` | “Enter a valid end date and time.” |
    | Body is unreadable JSON, has the wrong shape, or violates the selected body-field policy | `400` / `invalid_request` | “The booking request is invalid.” |
    | Header is missing or blank on an endpoint that requires it | `400` / `missing_user_id` | “No booking user was provided.” |
    | Header identifies no seeded user on an endpoint that requires it | `400` / `unknown_user_id` | “The booking user is unknown.” |
    | Resource ID does not exist on the bookings GET or POST | `404` / `resource_not_found` | “This resource is no longer available.” |
    | Resources fail to load for any other reason | Transport failure or unrecognized GET error | “Could not load resources.” |
    | Bookings fail to load for any other reason | Transport failure or unrecognized GET error | “Could not load bookings.” |
    | Create returns an unexpected failure or no response | Transport failure or unrecognized POST error | “Could not confirm the booking. Check the booking list before trying again.” |
    
    ## Booking screen
    
    The following describes the explicit-selection and refresh options in OQ-08 and the UTC option in OQ-05.
    
    1. Load and display the resources by name in a selector labeled **Resource**. Initially show **Select a resource** and keep **Book** disabled. If there are no resources, show “No resources available.” and keep **Book** disabled.
    2. On selection, load that resource's bookings. Clear the previous resource's list promptly and display “Loading bookings…” until the selected resource's response arrives. Ignore responses for a resource selection that is no longer current, including when a user switches away and back. Display each booking's start and end in the API's booking order. Show “No bookings for this resource.” on a successful empty result. If the read fails, show the error from the table and keep **Book** disabled until the current list loads successfully.
    3. Use the resource selector as the resource field. Provide date and time inputs labeled **Start** and **End**, with no initial time values for a new selection, and a **Book** button. Label the list and form with the display zone **UTC**. For the minute-input option, display numeric dates and 24-hour times as `YYYY-MM-DD HH:mm` and send form input with seconds set to `00` and an explicit `Z`. Display sufficient precision to distinguish list entries that the API permits at finer resolutions, subject to OQ-05.
    4. On submit, validate the form and use the messages in the error table. For a valid form, send one POST with the selected resource, the entered start and end, and the caller header. Disable **Book** and resource selection while the POST is pending. On `201`, show “Booking created.”, clear the start and end inputs, and refresh the selected list. If the refresh fails, show the list error alongside the success message. On a create error, retain the form values and show the corresponding message. Under the refresh-on-conflict option, reload the selected list on `409`. Under the manual recovery option, show a **Retry** action for failed reads and a **Refresh bookings** action for an unconfirmed POST. Do not automatically retry a POST.
    
    ## Requirements and acceptance criteria
    
    Each example starts from its stated fixture. For the API examples, `user-1` is seeded, `room-a` and `room-b` exist, and requests carry `X-User-Id: user-1`. Times below refer to 15 January 2027. Unless an offset is shown, abbreviated times in the examples are UTC and expand to RFC 3339 strings such as `2027-01-15T10:00:00Z`.
    
    | ID | Requirement | Input and expected result |
    | --- | --- | --- |
    | REQ-01 | A user can create a booking for a resource. | With Room A empty, POST Room A with `10:00`–`11:00`. Expect one new booking persisted for Room A with caller `user-1` and those instants. Under the draft API expect `201`, an assigned ID, and the same booking in the next Room A GET. Room B's list stays empty. |
    | REQ-02 | The end time must be later than the start time. | With Room A empty, try `10:00`–`10:00` and `10:00`–`09:59` as separate requests. Both are rejected and Room A stays empty. Under the draft errors, each returns `422 invalid_time_range`. `10:00`–`10:01` succeeds. |
    | REQ-03 | Two bookings for the same resource must not overlap. | With Room A booked `10:00`–`11:00`, independently try `09:30`–`10:30`, `10:30`–`11:30`, `10:15`–`10:45`, `09:30`–`11:30`, and `10:00`–`11:00`. Every attempt is rejected and the original booking is the only one in Room A. Room B accepts `10:00`–`11:00` for the same caller. |
    | REQ-04 | A booking may start at the exact time another booking ends. | With Room A booked `10:00`–`11:00`, create `11:00`–`12:00` and then `09:00`–`10:00`. Both succeed. The Room A list contains all three bookings. |
    | REQ-05 | When overlapping requests arrive at the same time, exactly one succeeds. | With Room A empty, release two independently in-flight POSTs together from a client-side barrier, with `10:00`–`11:00` and `10:30`–`11:30`. Neither request waits for the other's response. Expect one success and one `409` in either order. After both finish, Room A contains exactly the booking returned by the winner. |
    | REQ-06 | A rejected overlapping request returns HTTP 409. | With Room A booked `10:00`–`11:00`, POST `10:30`–`11:30` for Room A. Expect HTTP `409`. Under the draft error shape expect `{"error":{"code":"booking_overlap"}}` and the overlap message on the screen. The losing request in REQ-05 also returns `409`. |
    | REQ-07 | Times are stored and compared as timezone-aware values. | Submit `2027-01-15T11:00:00+01:00`–`2027-01-15T12:00:00+01:00` to an empty Room A under the offset wire option. Read the stored values and verify they are timezone-aware and represent `10:00Z` and `11:00Z`. Under the UTC response option, both create and list return these UTC instants with `Z`. A Room A booking at `2027-01-15T05:30:00-05:00`–`2027-01-15T06:30:00-05:00` returns `409`. A Room A booking at `2027-01-15T06:00:00-05:00`–`2027-01-15T07:00:00-05:00` succeeds. A request using a start string without an offset returns `422 invalid_start_at` under the draft errors. |
    
    Two ranges for one resource overlap precisely when each starts before the other's end, comparing instants. This defines the required outcome for all ranges. The storage and concurrency mechanism is an implementation choice.
    
    ## API and screen acceptance examples
    
    These examples follow the corresponding draft options above.
    
    | Input or action | Expected result |
    | --- | --- |
    | Seed rooms in order Room B then Room A. Give Room A bookings on 15 January starting at `14:00` and `10:00`, inserted in that order. Give Room B a booking at `12:00`. Load the screen and select Room A, then Room B. | The selector shows Room A then Room B. Room A shows `10:00` then `14:00`, each with its end time. Room B shows only its `12:00` booking. If a delayed Room A response arrives after the switch, the screen still shows only Room B. |
    | Query resources with none seeded. In a separate fixture with an empty Room A, select Room A. | The first GET returns `200` with `{"resources":[]}` and the screen shows “No resources available.” The second fixture's booking GET returns `200` with `{"bookings":[]}`, and the screen shows “No bookings for this resource.” |
    | Submit Room A with UTC input `2027-01-15 11:00`–`2027-01-15 12:00` and seeded caller `user-1`. | The POST carries the caller header and sends `11:00:00Z` and `12:00:00Z` with the full dates. After success, the fields clear and the refreshed list includes the new range in UTC. |
    | Leave Start blank, then try a blank End with a valid Start, then try equal Start and End. | The screen sends no POST for any of the three submissions and shows the matching start, end, or range message. Direct API submissions with these invalid fields return the corresponding draft `422` code. |
    | POST a malformed JSON body, POST without the caller header, POST with an unknown user ID, and GET and POST bookings for `room-missing`. Exercise each failure independently. | The first three requests return the corresponding draft `400` errors. Both unknown-resource requests return the draft `404` error. The screen shows the table's message for each returned error. No booking is added. |
    | Show Room A's list, then have another caller book the proposed time before submitting. Separately, simulate failed reads and a POST response lost in transit. | The conflict shows the overlap message, retains the inputs, and refreshes the list. Failed reads show the applicable load error and allow retry. A lost POST response shows the unconfirmed-booking message, retains the inputs, and allows a list refresh without sending a second POST. |
    
    ## Open questions
    
    1. **OQ-01 — Where does the screen get the seeded caller ID?** Use a fixed configured demo user, use a user picker backed by an agreed source of seeded IDs, or take an ID supplied in the page URL or entered by the caller. Which seeded users and resources should be provided, with which stable IDs and display names?
    2. **OQ-02 — Which endpoints require the caller header, and how should invalid caller IDs be handled?** Require it on create only or on all three endpoints. For a missing, blank, or unknown ID, use distinct `400` codes as drafted, a single validation error, or a `404` for an unknown seeded user. Should whitespace or multiple header values be rejected, trimmed, or handled in another documented way?
    3. **OQ-03 — Which API interface should clients depend on?** Approve the resource-scoped paths, string IDs, wrapped lists, draft field names, `200`/`201` success responses, coded error envelope, `404` for missing resources, and name-then-ID resource ordering, or use a flat create path with a resource ID in the body, numeric IDs, bare arrays, and/or the starter framework's error shape. Should resource ordering be case-sensitive, case-insensitive, or follow seed order?
    4. **OQ-04 — Which bookings should the screen list, in what order, and with which details?** Show all bookings or only upcoming/current bookings with an explicit cutoff and, if needed, a bounded window. Sort earliest first or latest first. Show the start and end alone or also show who booked. If caller details appear, choose the public field and its source.
    5. **OQ-05 — What time zone, wire format, and precision should clients use?** Use UTC on screen, a configured resource time zone, or the browser's local zone. For a zone with daylight-saving transitions, reject ambiguous/nonexistent local times or provide explicit disambiguation for repeated times and a defined treatment for skipped times. Accept offset-bearing RFC 3339 strings and normalize responses to UTC, accept UTC with `Z` only, or preserve explicit input offsets in responses. Choose minute or second form inputs, whole or fractional seconds on the wire, the supported date range, and whether out-of-precision inputs are rejected or normalized.
    6. **OQ-06 — What additional booking limits apply?** Allow all positive durations in the supported date range, including past bookings, or impose a past-time restriction, lead time, maximum duration, or advance-booking limit. If any apply, specify the boundary, clock reference, status, code, and screen copy.
    7. **OQ-07 — How are invalid create inputs reported?** Approve the draft statuses, codes, and copy, or use a uniform validation status and a field error list. Decide whether unknown JSON fields are ignored or rejected, whether missing or invalid fields are returned together or in a fixed order, and which failure takes priority when the caller, resource, and payload are invalid together.
    8. **OQ-08 — What screen route and interaction defaults should ship?** Use the root, replacing the starter health view, or use a dedicated booking route. Require explicit resource selection or preselect a resource. Clear the dates on selection change or carry them across resources. On success, clear or retain the form and re-fetch the list or update it from the create response. On conflict, refresh automatically or wait for a user action. Approve the draft labels and status copy or supply alternatives.
    9. **OQ-09 — How should the screen recover from request failures?** Approve the draft behavior and messages with manual read retry and refresh after an unconfirmed create, or specify an automatic read retry policy. For a failed booking-list read, keep booking disabled or allow the caller to submit. If automatic create retries are wanted, specify how the caller can determine the result of the original request without creating an additional booking.
    ✓ • 0ms

## Activity

    $ rg --files evidence/booking-create
    evidence/booking-create/P05.md
    evidence/booking-create/P06.md
    ✓ • 0ms

## Activity

    $ rg -n -C 6 '"end_at"|SPEC-007' reviews/booking-create/spec-round-1.md
    96-- Evidence: Quoted text at lines 39 and 93.
    97-- How to verify: Compare the error table rows with the choices listed in OQ-05.
    98-- Severity: Low
    99-- Confidence: High
    100-- Basis: inferred
    101-
    102:### SPEC-007: Error rows overlap, and some cannot be tested as written
    103-
    104-- Requirement: REQ-02 and the error contract
    105-- Location: `docs/specs/booking-create.md:39-41`, `docs/specs/booking-create.md:83`
    106-- Claim: For several inputs, more than one row applies, so a test cannot be written:
    107-  - A missing `start_at` key, `"start_at": null`, `"start_at": 123`, or `"start_at": ""` could be "blank" or "malformed" (`422 invalid_start_at`, line 39) or "the wrong shape" (`400 invalid_request`, line 41). The spec does not say which.
    108-  - Line 41's "violates the selected body-field policy" points to a policy that has not been chosen (OQ-07, unknown fields).
    109-  - Lines 39-40's "outside the supported precision or range" points to limits that are not defined (OQ-05). No test can find the boundary.
    110-  - On the screen, line 83 does not say which message shows when Start and End are both blank. Line 56 says only "use the messages in the error table".
    111-- Evidence: Quoted text at lines 39-41, 56 and 83.
    112:- How to verify: Try to write the expected status and code for a POST body of `{"end_at":"2027-01-15T11:00:00Z"}`. Both line 39 and line 41 could apply.
    113-- Severity: Medium
    114-- Confidence: High
    115-- Basis: inferred
    116-
    117-### SPEC-008: The screen section depends on open questions it does not name, and one choice contradicts OQ-09
    118-
    --
    190-  - lowercase `t` and `z`
    191-  - the `-00:00` "unknown local offset"
    192-  - a leap second (`23:59:60`), which many date-time parsers, including Python's `datetime`, cannot represent
    193-  - offsets that push an instant past the representable range, such as `0001-01-01T00:00:00+01:00`
    194-
    195-  "Accept RFC 3339" as written would require all of them, which is probably not intended.
    196:- Evidence: Quoted text at line 29. The "supported range" in lines 39-40 is not defined (see SPEC-007).
    197-- How to verify: Read RFC 3339 section 5.6 and section 5.7 ("time-second" may be 60, and the note on "T" and "Z" case). Compare with line 29.
    198-- Severity: Low
    199-- Confidence: Medium. A developer may treat these as obviously out of scope, but a test author cannot tell.
    200-- Basis: inferred
    201-
    202-### SPEC-014: Fixture gaps in the screen examples
    --
    223-
    224-## Counts
    225-
    226-| Severity | Count | IDs |
    227-| --- | --- | --- |
    228-| High | 0 | |
    229:| Medium | 6 | SPEC-001, SPEC-002, SPEC-003, SPEC-004, SPEC-005, SPEC-007 |
    230-| Low | 8 | SPEC-006, SPEC-008, SPEC-009, SPEC-010, SPEC-011, SPEC-012, SPEC-013, SPEC-014 |
    231-
    232-Next ID: SPEC-015.
    233-
    234-Status: 14 findings for the developer to judge. All are inferred.
    ✓ • 0ms

## Activity

    $ cat > docs/specs/booking-create.md <<'BOOKING_SPEC'
        # Create a booking
        
        The booking screen lets a caller see the existing bookings for a shared resource and book a time range. Authentication, editing, cancellation, and recurring bookings are out of scope.
        
        ## Data
        
        | Entity | Data needed |
        | --- | --- |
        | User | A stable ID and display name in a seeded users table. |
        | Resource | A stable ID and display name. |
        | Booking | A stable ID, resource ID, caller's user ID, start instant, and end instant. Each booking refers to an existing resource and seeded user. The start and end columns are PostgreSQL `timestamp with time zone`. |
        
        A migration seeds users `user-1` (Alice) and `user-2` (Bob) and resources `room-a` (Room A) and `room-b` (Room B).
        
        On create, `X-User-Id` identifies the caller by their seeded user ID. The header is a placeholder for caller identification and provides no security. Anyone who knows a seeded ID can supply it.
        
        ## API contract
        
        IDs are opaque strings. A create request has a JSON object body and `Content-Type: application/json`. The two GET requests have no body. Successful responses have JSON bodies. Only POST requires `X-User-Id`. Both GET endpoints ignore it.
        
        | Request | Successful response |
        | --- | --- |
        | `GET /api/resources` | `200 OK` with `{"resources":[{"id":"room-a","name":"Room A"}]}`. An empty result is `{"resources":[]}`. |
        | `GET /api/resources/{resource_id}/bookings` | `200 OK` with `{"bookings":[{"id":"booking-1","resource_id":"room-a","start_at":"2027-01-15T10:00:00Z","end_at":"2027-01-15T11:00:00Z"}]}`. An existing resource with no bookings returns `{"bookings":[]}`. |
        | `POST /api/resources/{resource_id}/bookings` | With `X-User-Id: user-1` and body `{"start_at":"2027-01-15T11:00:00Z","end_at":"2027-01-15T12:00:00Z"}`, returns `201 Created` and the saved booking, for example `{"id":"booking-2","resource_id":"room-a","start_at":"2027-01-15T11:00:00Z","end_at":"2027-01-15T12:00:00Z"}`. The resource comes from the path and the caller comes from the header. |
        
        The resource array sorts by name ascending and then ID ascending, using case-sensitive Unicode code point order. The booking array contains all bookings of the selected resource in ascending start-instant order. Booking responses omit the recorded user ID.
        
        ### Time values
        
        Both `start_at` and `end_at` accept a valid date and time in the form `YYYY-MM-DDTHH:MM:SS` immediately followed by `Z`, `+HH:MM`, or `-HH:MM`. The API rejects lowercase `t` or `z`, a missing offset, the offset `-00:00`, second `60`, and fractional seconds. Each instant must be at or after `2000-01-01T00:00:00Z` and before `2100-01-01T00:00:00Z`, evaluated after applying the supplied offset. Invalid strings return the field's `422` code. The API rejects input outside the grammar, precision, or range without correction or rounding.
        
        Responses represent the same instants with whole seconds in UTC using `YYYY-MM-DDTHH:MM:SSZ`. The end must be later than the start when compared as instants. Any positive duration within the supported range is allowed, including past bookings. No requirement depends on the current time.
        
        Two valid ranges for the same resource overlap precisely when each starts before the other's end, comparing instants. The mechanism for preventing overlaps is an implementation choice.
        
        ### Error contract and screen messages
        
        API errors listed below use the body `{"error":{"code":"<code>"}}`. A rejected POST leaves persisted bookings unchanged. POST reports only the first failure, checking the caller header, resource existence, body shape, start validity, end validity, time range, and overlap in that order. Unknown JSON fields are ignored.
        
        | Condition | HTTP status and code | Screen message |
        | --- | --- | --- |
        | POST supplies more than one `X-User-Id` header | `400 invalid_request` | “The booking request is invalid.” |
        | POST supplies no `X-User-Id` header or a single empty or whitespace-only value | `400 missing_user_id` | “No booking user was provided.” |
        | POST supplies a single nonblank `X-User-Id` value that does not exactly match a seeded ID, using case-sensitive comparison without trimming | `400 unknown_user_id` | “The booking user is unknown.” |
        | The resource ID in the bookings GET or POST does not exist | `404 resource_not_found` | “This resource is no longer available.” |
        | POST body is unreadable JSON, is not a JSON object, or lacks a string value for either required field. Missing, null, and other non-string field values fall here. | `400 invalid_request` | “The booking request is invalid.” |
        | The `start_at` string is empty or fails the time grammar or range | `422 invalid_start_at` | “Enter a valid start date and time.” |
        | The `end_at` string is empty or fails the time grammar or range | `422 invalid_end_at` | “Enter a valid end date and time.” |
        | Both time strings are valid and the end instant equals or precedes the start instant | `422 invalid_time_range` | “End time must be later than start time.” |
        | The valid range overlaps a booking for the same resource, including a booking created by the winner of a concurrent pair | `409 booking_overlap` | “This time overlaps an existing booking.” |
        | Resources fail to load for any other reason | Transport failure or unrecognized GET error | “Could not load resources.” |
        | Bookings fail to load for any other reason | Transport failure or unrecognized GET error | “Could not load bookings.” |
        | Create returns an unexpected failure or no response | Transport failure or unrecognized POST error | “Could not confirm the booking. Check the booking list before trying again.” |
        
        ## Booking screen
        
        The screen replaces the starter health view at `/`. The `/api/health` endpoint stays. The screen uses the fixed caller ID from `VITE_DEMO_USER_ID`, which defaults to `user-1`.
        
        1. Load and display the resources by name in a selector labeled **Resource**. Initially show **Select a resource** with no resource selected and keep **Book** disabled. If there are no resources, show “No resources available.” and keep **Book** disabled.
        2. On selection, clear **Start** and **End** and remove the previous booking list in the same render, before sending the new bookings request. Display “Loading bookings…” until the request completes. Apply only the response to the most recent bookings request. In a Room A → Room B → Room A sequence, ignore the response to the first Room A request. Display only the bookings' start and end times, earliest start first, in `YYYY-MM-DD HH:mm:ss` in UTC. Show “No bookings for this resource.” on a successful empty result.
        3. Use the selector as the resource field. Provide date and time inputs labeled **Start** and **End**, with minute precision, and a **Book** button. Label the list and form **UTC**. The form shows numeric dates and 24-hour times as `YYYY-MM-DD HH:mm`. Send valid inputs with seconds set to `00` and an explicit `Z`. Validate **Start**, then **End**, then the range, and show only the corresponding first error from the table. If both fields are blank, show “Enter a valid start date and time.”
        4. For a valid form, send one POST with the selected resource, the entered start and end, and `X-User-Id` set to the configured demo caller. Disable **Book** and resource selection while the POST is pending. On `201`, show “Booking created.”, clear **Start** and **End**, and re-fetch the selected list. If the refresh fails, show the list error alongside the success message. On a create error, retain the form values and show the corresponding message. On `409`, also re-fetch the selected list.
        5. Keep **Book** disabled until the current resource's list has loaded successfully. For failed reads, show the corresponding message and a manual **Retry** action. For an unconfirmed POST, show **Refresh bookings** so the caller can check the list. Requests are never automatically retried.
        
        ## Requirements and acceptance criteria
        
        Each example starts from its stated fixture. For the API examples, `room-a` and `room-b` exist, and POSTs carry `X-User-Id: user-1` unless specified otherwise. Times below refer to 15 January 2027 unless another date is given. Abbreviated times are UTC and expand to full wire strings such as `2027-01-15T10:00:00Z`.
        
        | ID | Requirement | Input and expected result |
        | --- | --- | --- |
        | REQ-01 | A user can create a booking for a resource. | With Room A empty, POST Room A with `10:00`–`11:00`. Expect `201` with an assigned ID and one persisted booking for Room A with caller `user-1` and those instants. The next Room A GET includes the saved booking. Room B's list stays empty. |
        | REQ-02 | The end time must be later than the start time. | With Room A empty, try `10:00`–`10:00` and `10:00`–`09:59` separately. Each returns `422 invalid_time_range` and Room A stays empty. `10:00`–`10:01` returns `201`. With Room A booked `10:00`–`11:00`, independently try `10:30`–`10:30` and `10:45`–`10:30`. Both return `422 invalid_time_range`. In a fresh empty fixture, use `start_at=2027-01-15T11:00:00+01:00` and `end_at=2027-01-15T10:00:00Z`. Expect `422 invalid_time_range` because both represent the same instant. With the same start and `end_at=2027-01-15T10:30:00Z`, expect `201`. |
        | REQ-03 | Two bookings for the same resource must not overlap. | With Room A booked `10:00`–`11:00`, independently try `09:30`–`10:30`, `10:30`–`11:30`, `10:15`–`10:45`, `09:30`–`11:30`, and `10:00`–`11:00`. Every attempt is rejected and the original booking is the only one in Room A. Room B accepts `10:00`–`11:00` for the same caller. |
        | REQ-04 | A booking may start at the exact time another booking ends. | With Room A booked `10:00`–`11:00`, create `11:00`–`12:00` and then `09:00`–`10:00`. Both return `201` and the Room A list contains all three bookings. See also the concurrent touching pair below. |
        | REQ-05 | When overlapping requests arrive at the same time, exactly one succeeds. | Send the overlapping pair in the concurrent acceptance examples below. Every round gives exactly one `201`, one `409`, and one persisted booking. |
        | REQ-06 | A rejected overlapping request returns HTTP 409. | With Room A booked `10:00`–`11:00`, POST `10:30`–`11:30` for Room A. Expect `409` and `{"error":{"code":"booking_overlap"}}`. The screen displays the overlap message. The losing request in REQ-05 also returns `409`. |
        | REQ-07 | Times are stored and compared as timezone-aware values. | Submit `2027-01-15T11:00:00+01:00`–`2027-01-15T12:00:00+01:00` to an empty Room A. Verify both columns have PostgreSQL type `timestamp with time zone` and store the instants `10:00Z` and `11:00Z`. Both create and list return these instants in UTC with `Z`. A Room A booking at `2027-01-15T05:30:00-05:00`–`2027-01-15T06:30:00-05:00` returns `409`. A Room A booking at `2027-01-15T06:00:00-05:00`–`2027-01-15T07:00:00-05:00` returns `201`. |
        
        For REQ-07, also use the Europe/Berlin daylight-saving change on 28 March 2027. On an empty resource, create `2027-03-28T01:30:00+01:00`–`2027-03-28T03:30:00+02:00`. Expect `201` and stored instants `2027-03-28T00:30:00Z`–`2027-03-28T01:30:00Z`, exactly one hour apart. On the same resource and date, `01:00Z`–`02:00Z` returns `409` and `01:30Z`–`02:30Z` returns `201`.
        
        ### Concurrent acceptance examples
        
        Run each pair at least 50 times against real PostgreSQL, using separate database connections for the two requests. In each round, use a fresh, empty resource for both requests and release the two POSTs together without waiting for either response.
        
        | Pair | Expected result in every round |
        | --- | --- |
        | `10:00`–`11:00` and `10:30`–`11:30` | Exactly one `201` and one `409`, in either order. The resource has exactly one persisted booking, the one returned by the winner. |
        | `10:00`–`11:00` and `11:00`–`12:00` | Both return `201` and both bookings persist. |
        | `10:00`–`11:00` and `13:00`–`14:00` | Both return `201` and both bookings persist. |
        
        The implementation pull request must show the overlapping-pair test failing at least once with overlap protection deliberately removed and record that run in its evidence.
        
        ## API and screen acceptance examples
        
        Run screen examples in Vitest with `fetch` stubbed, as in the starter's `App.test.tsx`. Use stubbed error responses to verify the on-screen messages for API failures, including errors the screen's form cannot produce itself.
        
        | Input or action | Expected result |
        | --- | --- |
        | POST `{"end_at":"2027-01-15T11:00:00Z"}` with a valid caller and resource. Separately try a `null` start, then a numeric start, then an empty start string. | Missing, null, and numeric starts return `400 invalid_request`. The empty string returns `422 invalid_start_at`. |
        | Independently POST each of these `start_at` strings with `end_at` set to `2027-01-15T11:00:00Z` on an empty resource: `2027-01-15T10:00:00z`, `2027-01-15t10:00:00Z`, `2027-01-15T10:00:00-00:00`, `2027-01-15T10:00:60Z`, `2027-01-15T10:00:00.001Z`, `1999-01-15T10:00:00Z`, and `2027-01-15T10:00:00`. | Every request returns `422 invalid_start_at` and creates no booking. In a separate request with a valid start, using `2027-01-15T11:00:00.001Z` as `end_at` returns `422 invalid_end_at`. |
        | POST a malformed JSON body with a valid caller and resource. Separately POST a valid body with no caller header, with an unknown user ID, and with two `X-User-Id` headers. Then GET and POST bookings for `room-missing` with an otherwise valid request. | The malformed body and duplicate header return `400 invalid_request`. The missing and unknown caller return `400 missing_user_id` and `400 unknown_user_id`, respectively. Both unknown-resource requests return `404 resource_not_found`. No booking is added. Stub each error body in screen tests and expect the associated message from the table. |
        | Insert Room A bookings `14:00`–`15:00` and `10:00`–`11:00` in that order and a Room B booking `12:00`–`13:00`. Load the screen and select Room A, then Room B. | The selector shows Room A then Room B. Room A shows the `10:00:00`–`11:00:00` range before `14:00:00`–`15:00:00`, with the date on each timestamp. Room A's list is removed before the Room B request is sent. Room B shows only its `12:00:00`–`13:00:00` range, with dates. |
        | Select A, B, then A while the bookings requests remain pending. Resolve the third request, then the first A and the B requests, with distinguishable bookings. | The screen applies the third response and continues showing those bookings when the earlier responses arrive. |
        | Query resources with none seeded. In a separate fixture with an empty Room A, select Room A. | The first GET returns `200` with `{"resources":[]}` and the screen shows “No resources available.” The second fixture's booking GET returns `200` with `{"bookings":[]}`, and the screen shows “No bookings for this resource.” |
        | Submit Room A with UTC input `2027-01-15 11:00`–`2027-01-15 12:00` under the default caller configuration. | The POST carries `X-User-Id: user-1` and sends `2027-01-15T11:00:00Z` and `2027-01-15T12:00:00Z`. After `201`, the screen shows “Booking created.”, clears both fields, and displays the re-fetched range as `2027-01-15 11:00:00`–`2027-01-15 12:00:00` in UTC. |
        | Submit with both fields blank. Next fill only Start, then fill End with the same time as Start. | The screen sends no POST for any submission. It shows the start, end, and range messages, respectively. |
        | Display Room A's list for `user-1`, then simulate `user-2` booking the proposed time before `user-1` submits. | The stubbed POST returns `409 booking_overlap`. The screen shows the overlap message, retains both inputs, and re-fetches the list, which includes the new booking. |
        | Separately simulate a failed resources read, a failed bookings read, and a POST response lost in transit. | Each failed read shows its load error and **Retry**. **Book** stays disabled while the current resource's list has not loaded. A lost POST response shows the unconfirmed-booking message, retains the inputs, and offers **Refresh bookings** without sending a second POST. |
        BOOKING_SPEC
    ✓ • 0ms

## Assistant

The spec now states a single API and screen contract. I’ll check the validation order and time boundaries against your decisions, and confirm the concurrency examples require the evidence you specified while leaving the implementation mechanism open.

## Activity

    file changes: Completed · 1 changes
    Update { move_path: None }: ~/Projects/verified-agentic-coding-sample/docs/specs/booking-create.md
    @@ -100,5 +100,7 @@
     | POST `{"end_at":"2027-01-15T11:00:00Z"}` with a valid caller and resource. Separately try a `null` start, then a numeric start, then an empty start string. | Missing, null, and numeric starts return `400 invalid_request`. The empty string returns `422 invalid_start_at`. |
    +| POST to `room-missing` with no caller and a malformed body. Repeat with `X-User-Id: user-1`, then repeat with that header and a valid resource. Separately POST a valid range with an extra JSON field, and send both GETs with `X-User-Id: unknown`. | The first three requests return `400 missing_user_id`, `404 resource_not_found`, and `400 invalid_request`, respectively. The extra field is ignored and the valid POST returns `201`. Both GETs return `200` and ignore the header. |
     | Independently POST each of these `start_at` strings with `end_at` set to `2027-01-15T11:00:00Z` on an empty resource: `2027-01-15T10:00:00z`, `2027-01-15t10:00:00Z`, `2027-01-15T10:00:00-00:00`, `2027-01-15T10:00:60Z`, `2027-01-15T10:00:00.001Z`, `1999-01-15T10:00:00Z`, and `2027-01-15T10:00:00`. | Every request returns `422 invalid_start_at` and creates no booking. In a separate request with a valid start, using `2027-01-15T11:00:00.001Z` as `end_at` returns `422 invalid_end_at`. |
     | POST a malformed JSON body with a valid caller and resource. Separately POST a valid body with no caller header, with an unknown user ID, and with two `X-User-Id` headers. Then GET and POST bookings for `room-missing` with an otherwise valid request. | The malformed body and duplicate header return `400 invalid_request`. The missing and unknown caller return `400 missing_user_id` and `400 unknown_user_id`, respectively. Both unknown-resource requests return `404 resource_not_found`. No booking is added. Stub each error body in screen tests and expect the associated message from the table. |
    -| Insert Room A bookings `14:00`–`15:00` and `10:00`–`11:00` in that order and a Room B booking `12:00`–`13:00`. Load the screen and select Room A, then Room B. | The selector shows Room A then Room B. Room A shows the `10:00:00`–`11:00:00` range before `14:00:00`–`15:00:00`, with the date on each timestamp. Room A's list is removed before the Room B request is sent. Room B shows only its `12:00:00`–`13:00:00` range, with dates. |
    +| On an empty resource, POST `2000-01-01T01:00:00+01:00`–`2000-01-01T00:01:00Z`. Separately POST `2099-12-31T23:59:59Z`–`2099-12-31T19:00:00-05:00`. | The first request returns `201` with start `2000-01-01T00:00:00Z`. The second returns `422 invalid_end_at` because the end instant equals the exclusive upper bound. |
    +| Insert Room A bookings `14:00:05`–`15:00:06` and `10:00`–`11:00` in that order and a Room B booking `12:00`–`13:00`. Load the screen and select Room A, then Room B. | The selector shows Room A then Room B. Room A shows the `10:00:00`–`11:00:00` range before `14:00:05`–`15:00:06`, with the date on each timestamp. Room A's list is removed before the Room B request is sent. Room B shows only its `12:00:00`–`13:00:00` range, with dates. |
     | Select A, B, then A while the bookings requests remain pending. Resolve the third request, then the first A and the B requests, with distinguishable bookings. | The screen applies the third response and continues showing those bookings when the earlier responses arrive. |

## Activity

    $ git diff --check
    ✓ • 0ms

## Activity

    $ git diff --stat
     docs/specs/booking-create.md | 112 ++++++++++++++++++++++++-------------------
     1 file changed, 63 insertions(+), 49 deletions(-)
    ✓ • 0ms

## Activity

    $ git status --short --branch
    ## spec/booking-create...origin/spec/booking-create
     M docs/specs/booking-create.md
    ✓ • 0ms

## Activity

    $ python3 - <<'PY'
        from datetime import datetime, timedelta
        from pathlib import Path
        import re
        import subprocess
        
        path = "docs/specs/booking-create.md"
        old = subprocess.check_output(["git", "show", f"HEAD:{path}"], text=True)
        new = Path(path).read_text()
        decisions = Path("reviews/booking-create/spec-decisions.md").read_text()
        pattern = r"^\| (REQ-0[1-7]) \| ([^|]+) \|"
        assert re.findall(pattern, old, re.M) == re.findall(pattern, new, re.M)
        assert len(re.findall(pattern, new, re.M)) == 7
        assert not re.search(r"open questions|\boptions?\b|\bOQ-0[1-9]\b|\bdraft\b", new, re.I)
        for finding in ("SPEC-009", "SPEC-010"):
            assert re.search(rf"^\| {finding} .*\| dismiss \|$", decisions, re.M)
        ids = re.findall(r"^\| (SPEC-\d+) .*\| fix-now \|$", decisions, re.M)
        assert len(ids) == 12
        print("Requirement wording unchanged. No draft or open-question references.")
        print("Fix-now findings:", " ".join(ids))
        
        start, end = map(datetime.fromisoformat, (
            "2027-03-28T01:30:00+01:00", "2027-03-28T03:30:00+02:00"
        ))
        assert end - start == timedelta(hours=1)
        assert datetime.fromisoformat("2000-01-01T01:00:00+01:00") == datetime.fromisoformat("2000-01-01T00:00:00Z")
        assert datetime.fromisoformat("2099-12-31T19:00:00-05:00") == datetime.fromisoformat("2100-01-01T00:00:00Z")
        print("Daylight-saving and supported-range example arithmetic checked.")
        PY
    Requirement wording unchanged. No draft or open-question references.
    Fix-now findings: SPEC-001 SPEC-002 SPEC-003 SPEC-004 SPEC-005 SPEC-006 SPEC-007 SPEC-008 SPEC-011 SPEC-012 SPEC-013 SPEC-014
    Daylight-saving and supported-range example arithmetic checked.
    ✓ • 0ms

## Activity

    $ git add -- docs/specs/booking-create.md
    ✓ • 0ms

## Activity

    $ git commit -m 'docs(spec): resolve review round 1' -m $'Role: builder\nAgent: Codex (GPT-6)\nSpec: docs/specs/booking-create.md\nFinding: SPEC-001\nFinding: SPEC-002\nFinding: SPEC-003\nFinding: SPEC-004\nFinding: SPEC-005\nFinding: SPEC-006\nFinding: SPEC-007\nFinding: SPEC-008\nFinding: SPEC-011\nFinding: SPEC-012\nFinding: SPEC-013\nFinding: SPEC-014\nRecord: evidence/booking-create/P05-attempt-02.md'
    [spec/booking-create 38a9907] docs(spec): resolve review round 1
     1 file changed, 63 insertions(+), 49 deletions(-)
    ✓ • 0ms

## Activity

    $ git rev-parse HEAD
    38a990754aa4ecf18572deb110a36775f2a30c61
    ✓ • 0ms

## Activity

    $ git diff --check 94c8635219d4340d0110eac8a943b174c901db41..HEAD
    ✓ • 0ms

## Activity

    $ git log -1 --format=%B
    docs(spec): resolve review round 1
    
    Role: builder
    Agent: Codex (GPT-6)
    Spec: docs/specs/booking-create.md
    Finding: SPEC-001
    Finding: SPEC-002
    Finding: SPEC-003
    Finding: SPEC-004
    Finding: SPEC-005
    Finding: SPEC-006
    Finding: SPEC-007
    Finding: SPEC-008
    Finding: SPEC-011
    Finding: SPEC-012
    Finding: SPEC-013
    Finding: SPEC-014
    Record: evidence/booking-create/P05-attempt-02.md
    
    ✓ • 0ms

## Activity

    file changes: Completed · 1 changes
    Add: ~/Projects/verified-agentic-coding-sample/evidence/booking-create/P05-attempt-02.md
    # P05 attempt 2 run record
    
    | Field | Value |
    | --- | --- |
    | Prompt | P05, attempt 2 |
    | Role | builder |
    | Agent | Codex (GPT-6) |
    | Branch | `spec/booking-create` |
    | Base after pull | `94c8635219d4340d0110eac8a943b174c901db41` |
    | Specification commit | `38a990754aa4ecf18572deb110a36775f2a30c61` |
    
    The revision incorporates the nine answers and the twelve fix-now findings. SPEC-009 and SPEC-010 received no separate changes. Verification compared the seven requirement statements with the base, checked for leftover decision markers, checked the time examples, and checked Git whitespace. The concurrency and screen examples are acceptance criteria for the later implementation. No application tests ran.
    
    The checked-in `docs/prompts/P05.md` contains the attempt 2 prompt. The earlier prompt in this session and the quoted original header requirement in the decisions file provide the original context.
    
    This record covers commands through verification of the specification commit. It predates the evidence commit and push. The evidence commit SHA is available through `git log -1 --format=%H -- evidence/booking-create/P05-attempt-02.md`. The pull request and session transcript capture the publication steps. The developer's name in the decision-file output was redacted.
    
    ## Commands and output
    
    ~~~sh
    cat AGENTS.md docs/conventions.md
    ~~~
    
    Exit code 0.
    
    ~~~text
    # Project instructions
    
    This repository accompanies a book about verified agentic coding. One agent builds, a second agent reviews independently, and a human developer decides which review findings to act on.
    
    Follow the [repository conventions](docs/conventions.md) for pull requests, commits, reviews, decisions, and run evidence.
    
    Either tool can take either role. The prompt specifies the role for the session.
    
    ## Builder
    
    Implement exactly what the spec says and write tests for each requirement. List assumptions explicitly for the developer. Make small commits that follow the conventions and save run evidence for each prompt.
    
    ## Reviewer
    
    Never change application code or tests. Write only under `reviews/` and `evidence/`, report findings in the required format, and label findings `inferred` when based on reading alone or `executed` when you ran something to verify them.
    # Repository conventions
    
    ## Pull requests and history
    
    - Work reaches `main` only through pull requests. Open one pull request per reviewable unit, such as the starter project, a feature specification, or a feature implementation. Keep the review and the fixes it leads to in the same pull request so readers can see each finding and its fix together.
    - The developer opens, judges, and merges pull requests. This is a single-developer project with no separate approver. The developer signs off by committing `decisions.md` and merging the pull request.
    - Agents never merge a pull request.
    - Use a merge commit. Never squash, amend, rebase published commits, or force-push.
    
    ## Commits
    
    Use the commit types `chore`, `feat`, `test`, `fix`, `ci`, `docs`, `review`, `decision`, and `evidence`.
    
    End every commit message with these trailers:
    
    ```text
    Role: builder | reviewer | developer
    Agent: <tool and model, or "none" for human commits>
    ```
    
    Include `Spec:`, `Finding:`, and `Record:` trailers where they apply.
    
    ## Reviews
    
    - Each review targets one commit. Record its full SHA in the review file.
    - Save the reviewer's output unedited in `reviews/<unit>/round-<n>.md`. These files are the source of truth. A pull request comment may summarize and link to them, since comments do not appear in the Git history.
    - Finding IDs are unique across the repository and begin with the unit prefix, for example `STARTER-001`, `SPEC-001`, and `BOOKING-001`.
    - Each finding includes its ID, requirement, location (`file:line`), claim, evidence, how to verify, severity, confidence, and basis. Use `executed` when the reviewer ran something and `inferred` when the reviewer only read the code.
    
    ## Decisions
    
    The developer saves their judgment in `reviews/<unit>/decisions.md`. For each finding, record the finding ID, validity, action, evidence, reason, and who verified it. Record validity and action separately.
    
    | Field | Allowed values |
    | --- | --- |
    | Validity | `valid`, `invalid`, `inconclusive`, `out-of-scope` |
    | Action | `fix-now`, `defer`, `dismiss`, `investigate` |
    
    A valid finding can be deferred. Exclude out-of-scope findings from the count of wrong findings.
    
    ## Evidence
    
    - Save the commands run and their full output in the repository. Each tool keeps one continuing session for the project. Keep evidence per prompt by writing `evidence/<unit>/<prompt-id>.md` for every prompt, with the prompt ID, role, agent and model, base commit SHA, every command and its full output, and the resulting commit SHAs. If the prompt ran no commands, the record says so.
    - Never overwrite a record. If a prompt runs again for the same unit, add an attempt suffix, for example `P10-BOOKING-001-attempt-02.md`.
    - Agent-written records may be incomplete. When a pull request is finished, the developer separately exports the tool's own session transcript, removes secrets, and commits a copy to `evidence/<unit>/sessions/`. If anything was removed, the file says so. Where the records differ, the transcript is authoritative.
    - Save screenshots, when taken, in `evidence/<unit>/screenshots/`.
    
    ## Safety
    
    Keep secrets and personal data out of the repository. Configuration comes from environment variables documented in an `.env.example` file.
    
    ## Versions
    
    ### Dependency versions
    
    The versions below were verified in the starter containers. The full Python package set is pinned in `backend/requirements.txt`, and the frontend packages are locked in `frontend/package-lock.json`. `compose.yaml` pins the PostgreSQL image by digest. `backend/Dockerfile` and `frontend/Dockerfile` pin the Python and Node base images by digest.
    
    | Area | Installed versions |
    | --- | --- |
    | Backend runtime | Python 3.15.2, pip 26.2.2 |
    | Backend packages | FastAPI 0.168.0, SQLAlchemy 2.1.10, Alembic 1.20.1, Psycopg and psycopg-binary 3.3.10, Uvicorn 0.56.0 |
    | Backend tests | pytest 9.2.0, HTTPX2 2.18.1 |
    | Database | PostgreSQL 19.0 |
    | Frontend runtime and build | Node.js 26.15.0, npm 11.21.3, React and React DOM 19.3.1, TypeScript 7.0.2, Vite 8.4.2 |
    | Frontend types | @types/node 26.6.12, @types/react 19.3.3, @types/react-dom 19.3.0 |
    | Frontend tests | Vitest 5.1.2, React Testing Library 16.3.3, jsdom 31.2.0 |
    
    ### Agent tooling
    
    The developer fills in the tool, version, and model for each entry.
    
    | Entry | Tool | Version | Model |
    | --- | --- | --- | --- |
    | 1(builder) | Codex | 0.177.3 | GPT-6.2 Sol |
    | 2(reviewer) | Claude Code | 2.1.346 | Claude Opus 5.5 |
    ~~~
    
    ~~~sh
    git status --short --branch
    ~~~
    
    Exit code 0.
    
    ~~~text
    ## spec/booking-create...origin/spec/booking-create
    ~~~
    
    ~~~sh
    git rev-parse HEAD
    ~~~
    
    Exit code 0.
    
    ~~~text
    dad73d102d56963b30e817328072d62f76961dc5
    ~~~
    
    ~~~sh
    git pull --ff-only
    ~~~
    
    Exit code 0.
    
    ~~~text
    From https://github.com/nashorn74/verified-agentic-coding-sample
       dad73d1..94c8635  spec/booking-create -> origin/spec/booking-create
    Updating dad73d1..94c8635
    Fast-forward
     docs/prompts/P05.md                      |  25 ++
     evidence/booking-create/P06.md           | 599 +++++++++++++++++++++++++++++++
     reviews/booking-create/spec-decisions.md | 269 ++++++++++++++
     reviews/booking-create/spec-round-1.md   | 234 ++++++++++++
     4 files changed, 1127 insertions(+)
     create mode 100644 docs/prompts/P05.md
     create mode 100644 evidence/booking-create/P06.md
     create mode 100644 reviews/booking-create/spec-decisions.md
     create mode 100644 reviews/booking-create/spec-round-1.md
    ~~~
    
    ~~~sh
    cat reviews/booking-create/spec-decisions.md
    ~~~
    
    Exit code 0.
    
    ~~~text
    # Decisions: booking-create specification, review round 1
    
    - Review: reviews/booking-create/spec-round-1.md
    - Reviewed commit: dad73d1 (spec last changed in b8e8131)
    - Reviewer: Claude Code (Claude Opus 5.5)
    - Decided by: [personal name removed] (developer)
    
    ## Summary
    
    | ID | Severity | Validity | Action |
    |---|---|---|---|
    | SPEC-001 | Medium | valid | fix-now |
    | SPEC-002 | Medium | valid | fix-now |
    | SPEC-003 | Medium | valid | fix-now |
    | SPEC-004 | Medium | valid | fix-now |
    | SPEC-005 | Medium | valid | fix-now |
    | SPEC-006 | Low | valid | fix-now |
    | SPEC-007 | Medium | valid | fix-now |
    | SPEC-008 | Low | valid | fix-now |
    | SPEC-009 | Low | invalid | dismiss |
    | SPEC-010 | Low | valid | dismiss |
    | SPEC-011 | Low | valid | fix-now |
    | SPEC-012 | Low | valid | fix-now |
    | SPEC-013 | Low | valid | fix-now |
    | SPEC-014 | Low | valid | fix-now |
    
    Totals: 14 findings. 13 valid (12 fix-now, 1 dismiss), 1 invalid.
    Wrong findings in this round: 1 (SPEC-009).
    
    ## Answers to the open questions
    
    These answers replace every "option" in the spec. After the revision the
    spec states one behavior and no longer refers to options.
    
    - OQ-01: The screen uses a fixed demo caller from configuration,
      `VITE_DEMO_USER_ID`, default `user-1`. Seed data, created by a migration:
      users `user-1` (Alice) and `user-2` (Bob); resources `room-a` (Room A)
      and `room-b` (Room B).
    - OQ-02: `X-User-Id` is required on POST only. The GET endpoints ignore it.
      Missing header, or a value that is empty or only whitespace:
      `400 missing_user_id`. Any other value that is not exactly a seeded ID
      (no trimming, case-sensitive): `400 unknown_user_id`. More than one
      `X-User-Id` header: `400 invalid_request`.
    - OQ-03: Approve the draft: resource-scoped paths, opaque string IDs,
      wrapped lists, the draft field names, `200`/`201`, the
      `{"error":{"code":...}}` envelope, and `404 resource_not_found`.
      Resources sort by name, then ID, case-sensitive code point order.
    - OQ-04: List all bookings of the selected resource, earliest start first.
      Show start and end only. Responses do not include the user ID.
    - OQ-05:
      - Screen: UTC only, labeled "UTC". Form inputs have minute precision and
        are sent with `:00` seconds and `Z`.
      - List display: `YYYY-MM-DD HH:mm:ss`, so every instant the API accepts
        can be shown exactly.
      - Wire input: `YYYY-MM-DDTHH:MM:SS` followed by `Z` or `+HH:MM`/`-HH:MM`.
        Uppercase `T` and `Z` only. Whole seconds only. Rejected with the
        field's `422` code: fractional seconds, lowercase `t`/`z`, `-00:00`,
        second `60`, a missing offset, and an instant outside
        `2000-01-01T00:00:00Z` (inclusive) to `2100-01-01T00:00:00Z`
        (exclusive). Nothing is normalized or rounded.
      - Responses: the same instants in UTC with `Z`, whole seconds.
    - OQ-06: No additional limits. Any positive duration inside the supported
      range is allowed, including past times. No requirement depends on the
      current time.
    - OQ-07: Keep the draft statuses, codes and copy. Unknown JSON fields are
      ignored. Only the first failure is reported, checked in this order:
      1. caller header (`missing_user_id`, `unknown_user_id`, multiple headers)
      2. resource exists (`404 resource_not_found`)
      3. body is a JSON object and `start_at` and `end_at` are present and are
         strings (`400 invalid_request`; this covers missing, `null` and
         non-string values)
      4. `start_at` is valid (`422 invalid_start_at`; empty string counts here)
      5. `end_at` is valid (`422 invalid_end_at`)
      6. end is later than start, compared as instants (`422 invalid_time_range`)
      7. no overlap (`409 booking_overlap`)
      On the screen, the same order applies to the form: Start, then End, then
      the range. Both blank shows the Start message.
    - OQ-08: The booking screen replaces the starter health view at `/`. The
      `/api/health` endpoint stays. The caller must select a resource; nothing
      is preselected. Changing the resource clears Start and End. On `201`:
      show "Booking created.", clear Start and End, re-fetch the list. On
      `409`: show the overlap message, keep the inputs, re-fetch the list
      automatically. Draft labels and copy are approved.
    - OQ-09: Approve the draft: manual **Retry** for failed reads, **Refresh
      bookings** after an unconfirmed POST, no automatic retry of any request.
      **Book** stays disabled while the current resource's list has not loaded.
    
    ## SPEC-001: The REQ-05 test cannot show that exactly one request succeeds
    
    - Validity: valid
    - Action: fix-now
    - Evidence: spec line 68. A single release from a client barrier passes
      against a check-then-insert handler whenever the requests do not
      interleave on the server.
    - Reason: REQ-05 is the requirement most likely to be implemented wrongly,
      so its test must be able to fail. Revise the example: run the overlapping
      pair at least 50 times, each round on a fresh empty resource, against the
      real PostgreSQL database with separate connections; every round must give
      exactly one `201` and one `409` and leave exactly one booking. The
      implementation pull request must also show this test failing once with
      the overlap protection deliberately removed, and record that run in its
      evidence. The spec still does not prescribe the mechanism.
    - Verified by: Spec round 2 review, and the failing run in P07 evidence.
    
    ## SPEC-002: No concurrent case for touching or separate ranges
    
    - Validity: valid
    - Action: fix-now
    - Evidence: spec lines 67-68. Only overlapping pairs are sent concurrently.
    - Reason: An over-eager lock or a closed range bound would reject valid
      pairs and still pass every example. Add two concurrent examples under the
      same repetition rule as SPEC-001: `10:00`-`11:00` with `11:00`-`12:00`,
      and `10:00`-`11:00` with `13:00`-`14:00`. Both requests succeed in every
      round.
    - Verified by: Spec round 2 review.
    
    ## SPEC-003: A zero-length or reversed range inside a booking fits 422 and 409
    
    - Validity: valid
    - Action: fix-now
    - Evidence: spec lines 65 and 72. The overlap definition "applies to all
      ranges", and REQ-02 examples only use an empty room.
    - Reason: Settled by the OQ-07 order: range validation comes before the
      overlap check, so `422 invalid_time_range` wins. Restrict the overlap
      definition to valid ranges, and add an example: with Room A booked
      `10:00`-`11:00`, `10:30`-`10:30` and `10:45`-`10:30` each return
      `422 invalid_time_range`.
    - Verified by: Spec round 2 review.
    
    ## SPEC-004: REQ-02 is never tested with different offsets
    
    - Validity: valid
    - Action: fix-now
    - Evidence: spec line 65 uses UTC only; line 70 tests offsets only for
      overlap.
    - Reason: A string or wall-clock comparison would pass today. Add to REQ-02:
      `start_at=2027-01-15T11:00:00+01:00`, `end_at=2027-01-15T10:00:00Z`
      returns `422 invalid_time_range` (same instant), and
      `start_at=2027-01-15T11:00:00+01:00`, `end_at=2027-01-15T10:30:00Z`
      returns `201`. State that REQ-02 compares instants.
    - Verified by: Spec round 2 review.
    
    ## SPEC-005: REQ-07 criteria exist only under one OQ-05 option
    
    - Validity: valid
    - Action: fix-now
    - Evidence: spec lines 70 and 93.
    - Reason: OQ-05 now chooses offset input with UTC output, so the REQ-07
      examples become unconditional. Also define "stored as timezone-aware":
      the start and end columns are PostgreSQL `timestamp with time zone`, and
      the test checks the column type and the stored instants. This defines
      what REQ-07 means; it does not prescribe overlap prevention.
    - Verified by: Spec round 2 review.
    
    ## SPEC-006: The error table settled precision handling that OQ-05 left open
    
    - Validity: valid
    - Action: fix-now
    - Evidence: spec lines 39-40 and 93.
    - Reason: OQ-05 now decides it: out-of-precision input is rejected, never
      normalized. The table and OQ-05 will then agree. No rounding means the
      zero-length and overlap side effects the reviewer described cannot occur.
    - Verified by: Spec round 2 review.
    
    ## SPEC-007: Error rows overlap and some cannot be tested
    
    - Validity: valid
    - Action: fix-now
    - Evidence: spec lines 39-41, 56 and 83. `{"end_at":"..."}` fits both the
      400 and the 422 row.
    - Reason: Settled by OQ-07 (missing, null and non-string are `400
      invalid_request`; empty or malformed strings are `422`; unknown fields
      ignored; first failure wins in a fixed order) and OQ-05 (exact grammar and
      range). Rewrite the table so each row has one unambiguous condition, and
      add the example from the review with its expected `400 invalid_request`.
    - Verified by: Spec round 2 review.
    
    ## SPEC-008: The screen section depends on unnamed open questions
    
    - Validity: valid
    - Action: fix-now
    - Evidence: spec lines 51, 54, 56 and 97.
    - Reason: Once every open question has one answer, the screen section
      describes one behavior and needs no option labels. Rewrite it from the
      answers to OQ-01, OQ-04, OQ-05, OQ-08 and OQ-09.
    - Verified by: Spec round 2 review.
    
    ## SPEC-009: The caller-identity design is stated as fact, not as an option
    
    - Validity: invalid
    - Action: dismiss
    - Evidence: The developer's P05 prompt says: "The caller is identified by an
      X-User-Id header that refers to a seeded users table; the spec must say
      plainly that this is a placeholder and not a security mechanism." The
      prompt is now committed as docs/prompts/P05.md.
    - Reason: The seeded users table and the header are the developer's
      requirement, not a choice the builder made. The reviewer could not see
      the prompt, because it was not in the repository, and said so: it rated
      confidence Medium and told the developer how to check. The finding is
      wrong, but the cause is missing context, not bad reasoning. From now on
      the prompts given to the builder are committed under docs/prompts/ so a
      reviewer can read them.
    - Verified by: Developer, against the P05 prompt text.
    
    ## SPEC-010: Fixed 2027 dates break if OQ-06 adds a past-time limit
    
    - Validity: valid
    - Action: dismiss
    - Evidence: spec lines 60 and 94.
    - Reason: The reasoning is correct, but its premise is not chosen. OQ-06 is
      answered "no additional limits", and the spec will state that no
      requirement depends on the current time, so the fixed dates stay valid
      after January 2027. No separate change is needed. Revisit only if a time
      limit is added later.
    - Verified by: Not applicable.
    
    ## SPEC-011: Display precision and two untestable screen rules
    
    - Validity: valid
    - Action: fix-now
    - Evidence: spec lines 29, 54 and 55.
    - Reason: The list shows `YYYY-MM-DD HH:mm:ss` (OQ-05), so every accepted
      instant is shown exactly. Replace "promptly" with: on selection, the
      previous list is removed in the same render, before the new request is
      sent. Replace the stale-response rule with: only the response to the most
      recent bookings request is applied; in A -> B -> A, the response to the
      first A request is ignored.
    - Verified by: Spec round 2 review.
    
    ## SPEC-012: No example crosses a daylight-saving change
    
    - Validity: valid
    - Action: fix-now
    - Evidence: spec lines 60, 70 and 93.
    - Reason: The screen is UTC-only, so the screen part does not apply, but
      the wire-level case does. Add to REQ-07, using the Europe/Berlin change
      on 2027-03-28: `2027-03-28T01:30:00+01:00`-`2027-03-28T03:30:00+02:00`
      is created and stored as `00:30Z`-`01:30Z` (one hour). A following
      request for `01:00Z`-`02:00Z` returns `409`; `01:30Z`-`02:30Z` returns
      `201`.
    - Verified by: Spec round 2 review.
    
    ## SPEC-013: "Accept RFC 3339" covers forms the spec does not address
    
    - Validity: valid
    - Action: fix-now
    - Evidence: spec line 29.
    - Reason: Replace "RFC 3339" with the exact grammar from OQ-05, and add one
      rejection example each for lowercase `z`, `-00:00`, second `60`,
      fractional seconds, and a year outside the supported range.
    - Verified by: Spec round 2 review.
    
    ## SPEC-014: Fixture gaps in the screen examples
    
    - Validity: valid
    - Action: fix-now
    - Evidence: spec lines 60, 80, 84 and 85.
    - Reason: Give every seeded booking an end time. Use the seeded `user-2`
      as "another caller". State that screen examples run in Vitest with
      `fetch` stubbed, as the starter's App.test.tsx already does, and that the
      error-message examples use stubbed responses because the screen cannot
      produce those errors itself.
    - Verified by: Spec round 2 review.
    
    ## Next step
    
    The builder revises the spec from these decisions in one commit. Because
    twelve findings change the spec, a narrow round 2 review checks the
    revision before the pull request is merged.
    ~~~
    
    ~~~sh
    cat reviews/booking-create/spec-round-1.md
    ~~~
    
    Exit code 0.
    
    ~~~text
    # Booking-create specification review, round 1
    
    - Reviewed commit: `dad73d102d56963b30e817328072d62f76961dc5` (branch `spec/booking-create`, pull request #2 "Spec: create a booking")
    - File under review: `docs/specs/booking-create.md`, last changed in `b8e8131ca595eff88b21ab9393841688e76974ad`. `dad73d1` only adds `evidence/booking-create/P05.md`.
    - Base: `main` at `1874363d7cf06a47c3c704c47151d75c17ebd66f`
    - Role: reviewer
    - Agent: Claude Code (Claude Opus 5.5)
    - Evidence: [`evidence/booking-create/P06.md`](../../evidence/booking-create/P06.md)
    - Basis for every finding: `inferred`. No code exists yet, so I only read the spec. I also read the starter code it builds on.
    
    ## Summary
    
    The spec is careful, and it marks most of its own choices as options under open questions OQ-01 to OQ-09. The seven requirements are clear. Most of the problems are in the acceptance criteria and in places where the drafted choices go further than the open questions say:
    
    - Concurrency (REQ-05) is specified by a test that cannot show the requirement holds. No example covers two concurrent bookings that are both valid.
    - A zero-length or reversed range inside an existing booking meets both the 422 rule (REQ-02) and the overlap definition, which the spec says applies to all ranges. The spec gives no order between them.
    - REQ-02 and the equal-start-and-end boundary are only shown with UTC strings. Nothing tests that "later than" compares instants when the offsets differ. Daylight saving has no example at all.
    - REQ-07's acceptance criteria only exist under one option of OQ-05. The fixed 2027 dates break under one option of OQ-06.
    - The error table, the screen section, and the Data section settle questions that the open questions list as unresolved. Some error rows overlap or depend on limits that are never defined.
    
    There are 14 findings: 6 Medium and 8 Low. None is High, because nothing is built yet and each finding can be fixed in the text.
    
    One limitation: the developer's original requirement text is not in the repository. `evidence/booking-create/P05.md` does not quote the builder prompt. I took REQ-01 to REQ-07 as the developer's requirements, as `docs/specs/booking-create.md:5` says ("capture the agreed behavior"), and treated everything else in the spec as drafted by the builder. Findings that depend on this assumption say so in their confidence.
    
    ## Findings
    
    ### SPEC-001: The REQ-05 acceptance test cannot show that exactly one concurrent request succeeds
    
    - Requirement: REQ-05, "When overlapping requests arrive at the same time, exactly one succeeds."
    - Location: `docs/specs/booking-create.md:68`, `docs/specs/booking-create.md:72`
    - Claim: The example releases two POSTs once from a client-side barrier and expects one `201` and one `409`. A client-side barrier does not make the server handle the two requests at the same time. Two outcomes follow:
      1. A check-then-insert implementation with no locking or constraint passes whenever the server happens to finish one request before it reads for the other. With a single run and a fast handler that is likely, so the test usually passes on broken code.
      2. An implementation that handles requests one at a time also passes, which is fine, but then the example proves nothing about the race.
    
      The example gives no repetition count, no way to hold one request between its overlap check and its write, and no check that the two requests actually overlapped on the server. Line 72 leaves the concurrency mechanism to the implementation, so the spec has no test that tells a correct mechanism from a missing one.
    - Evidence: Line 68 says only "release two independently in-flight POSTs together from a client-side barrier" and "Neither request waits for the other's response". The second sentence is about the client and does not constrain the server.
    - How to verify: Picture a handler that runs `SELECT` for overlaps and then `INSERT`, with no lock and no exclusion constraint. Run the line 68 example once against a single local worker. Nothing in the example makes it fail. A test that can fail on this handler needs either many repetitions with a failure threshold or a deterministic interleaving point. The spec specifies neither.
    - Severity: Medium. REQ-05 is the hardest requirement to get right, and as written its acceptance test gives false confidence.
    - Confidence: High
    - Basis: inferred
    
    ### SPEC-002: No case for concurrent requests that touch or do not overlap
    
    - Requirement: REQ-04 ("A booking may start at the exact time another booking ends") together with REQ-05
    - Location: `docs/specs/booking-create.md:67-68`
    - Claim: REQ-04 is tested only one request after another. REQ-05 is tested only with two overlapping requests. No example sends two concurrent requests for touching ranges (`10:00`–`11:00` and `11:00`–`12:00`) or for separate ranges and expects both to succeed. Common ways to meet REQ-05 can wrongly reject such a pair:
      - an exclusion constraint whose range bounds include both ends (`[]` instead of `[)`)
      - a lock or serialization failure on the loser that gets mapped to `409`
      - a lock on the whole resource with a timeout
    
      Each of these passes every current example and still breaks REQ-04 under load.
    - Evidence: Line 67 runs two creates in sequence ("create `11:00`–`12:00` and then `09:00`–`10:00`"). Line 68 uses only overlapping ranges. Line 37 says "the losing concurrent request" returns `409`, but it does not say that requests that do not overlap must both win.
    - How to verify: List every example that sends more than one POST at the same time. Only line 68 does, and its ranges overlap.
    - Severity: Medium
    - Confidence: High
    - Basis: inferred
    
    ### SPEC-003: A zero-length or reversed range inside an existing booking meets both the 422 and 409 rules
    
    - Requirement: REQ-02 and REQ-06, with the overlap definition
    - Location: `docs/specs/booking-create.md:65`, `docs/specs/booking-create.md:69`, `docs/specs/booking-create.md:72`, `docs/specs/booking-create.md:37-38`, `docs/specs/booking-create.md:95`
    - Claim: Line 72 says two ranges overlap when each starts before the other's end, and that "this defines the required outcome for all ranges". Take Room A booked `10:00`–`11:00` and a request for `10:30`–`10:30`. Then `10:30 < 11:00` and `10:00 < 10:30`, so by line 72 the request overlaps and should get `409 booking_overlap`. By REQ-02 and line 38 it should get `422 invalid_time_range`. A reversed range such as `10:45`–`10:30` matches both in the same way. The REQ-02 examples only use an empty Room A (line 65), so they never reach this case. OQ-07 asks about priority between caller, resource and payload errors, but not between range validation and overlap.
    - Evidence: Quoted text at line 72. The REQ-02 fixture is "With Room A empty" at line 65.
    - How to verify: Apply the line 72 rule by hand to an existing `10:00`–`11:00` and a request for `10:30`–`10:30`. Then look for an example or rule that picks `409` or `422`. There is none.
    - Severity: Medium. This is the equal-start-and-end boundary, and two tests written from the spec can give opposite answers.
    - Confidence: High
    - Basis: inferred
    
    ### SPEC-004: REQ-02 and the equal-time boundary are never tested with different offsets
    
    - Requirement: REQ-02, "The end time must be later than the start time", and REQ-07
    - Location: `docs/specs/booking-create.md:65`, `docs/specs/booking-create.md:70`, `docs/specs/booking-create.md:29`
    - Claim: Under the offset wire option (line 29), start and end can carry different offsets. `start_at=2027-01-15T11:00:00+01:00` and `end_at=2027-01-15T10:00:00Z` are the same instant and must be rejected, but the strings differ and the end's wall-clock time is earlier. `start_at=2027-01-15T11:00:00+01:00` with `end_at=2027-01-15T10:30:00Z` is valid, even though `10:30` looks earlier than `11:00`. All REQ-02 examples use UTC. The REQ-07 offset examples check storage and overlap, not the range check. An implementation that compares strings, or local wall-clock times without offsets, passes every example. Line 72 says to compare instants for overlap, but nothing says the same for REQ-02.
    - Evidence: Line 65 examples are `10:00`–`10:00`, `10:00`–`09:59` and `10:00`–`10:01`, all in UTC by the convention at line 60. Line 70 checks only overlap (`409`/success) for offset inputs.
    - How to verify: Look for any example whose start and end have different offsets. There is none.
    - Severity: Medium
    - Confidence: High
    - Basis: inferred
    
    ### SPEC-005: REQ-07's acceptance criteria only exist under one OQ-05 option
    
    - Requirement: REQ-07, "Times are stored and compared as timezone-aware values."
    - Location: `docs/specs/booking-create.md:70`, `docs/specs/booking-create.md:93`
    - Claim: REQ-07 is agreed behavior, but every acceptance check in its row depends on "the offset wire option". OQ-05 also offers "accept UTC with `Z` only". Under that option the `+01:00` and `-05:00` requests at line 70 would be rejected as malformed, and no check remains that shows values are timezone-aware or compared as instants. The requirement would have no acceptance test. "Read the stored values and verify they are timezone-aware" also needs a direct database read, and the spec does not say what counts as timezone-aware storage (for example, a PostgreSQL `timestamptz` column versus naive UTC values in a `timestamp` column).
    - Evidence: Line 70: "Submit `2027-01-15T11:00:00+01:00`… under the offset wire option." Line 93 lists "accept UTC with `Z` only" as a choice.
    - How to verify: Choose the `Z`-only option of OQ-05 and work through each sentence of line 70. Each check either becomes a `422` or has nothing left to test.
    - Severity: Medium
    - Confidence: High
    - Basis: inferred
    
    ### SPEC-006: The error table settles OQ-05 and OQ-07 choices that the open questions leave open
    
    - Requirement: Spec line 5: "Where an example depends on an open question, it shows the result for a named option."
    - Location: `docs/specs/booking-create.md:39-40`, `docs/specs/booking-create.md:93`, `docs/specs/booking-create.md:95`
    - Claim: Lines 39-40 say that a time "outside the supported precision or range" gets `422 invalid_start_at` / `invalid_end_at`. OQ-05 (line 93) still asks "whether out-of-precision inputs are rejected or normalized". The table therefore picks "rejected" without naming it as an option. The choice also affects the range rules. If normalization were chosen, truncating `10:00:00.4Z`–`10:00:00.9Z` to whole seconds would produce a zero-length range, and rounding could make touching ranges overlap. No example covers either result. Line 39's "missing an offset" is labeled as an option at line 29, so that part is fine.
    - Evidence: Quoted text at lines 39 and 93.
    - How to verify: Compare the error table rows with the choices listed in OQ-05.
    - Severity: Low
    - Confidence: High
    - Basis: inferred
    
    ### SPEC-007: Error rows overlap, and some cannot be tested as written
    
    - Requirement: REQ-02 and the error contract
    - Location: `docs/specs/booking-create.md:39-41`, `docs/specs/booking-create.md:83`
    - Claim: For several inputs, more than one row applies, so a test cannot be written:
      - A missing `start_at` key, `"start_at": null`, `"start_at": 123`, or `"start_at": ""` could be "blank" or "malformed" (`422 invalid_start_at`, line 39) or "the wrong shape" (`400 invalid_request`, line 41). The spec does not say which.
      - Line 41's "violates the selected body-field policy" points to a policy that has not been chosen (OQ-07, unknown fields).
      - Lines 39-40's "outside the supported precision or range" points to limits that are not defined (OQ-05). No test can find the boundary.
      - On the screen, line 83 does not say which message shows when Start and End are both blank. Line 56 says only "use the messages in the error table".
    - Evidence: Quoted text at lines 39-41, 56 and 83.
    - How to verify: Try to write the expected status and code for a POST body of `{"end_at":"2027-01-15T11:00:00Z"}`. Both line 39 and line 41 could apply.
    - Severity: Medium
    - Confidence: High
    - Basis: inferred
    
    ### SPEC-008: The screen section depends on open questions it does not name, and one choice contradicts OQ-09
    
    - Requirement: Spec line 5, as in SPEC-006
    - Location: `docs/specs/booking-create.md:51`, `docs/specs/booking-create.md:54`, `docs/specs/booking-create.md:56`, `docs/specs/booking-create.md:89`, `docs/specs/booking-create.md:97`
    - Claim: Line 51 says the screen section follows "the explicit-selection and refresh options in OQ-08 and the UTC option in OQ-05". The section also depends on choices it does not name:
      - OQ-01: step 4 sends "the caller header", but the screen's source for the caller ID is still open. No screen test can be written until it is answered.
      - OQ-04: list scope, order and hidden caller.
      - OQ-09: step 2 says "keep **Book** disabled until the current list loads successfully" with no condition. OQ-09 (line 97) still offers "keep booking disabled or allow the caller to submit". Line 54 contradicts the open question, because it does not present its choice as an option.
    
      Step 4 does name its OQ-09 option ("Under the manual recovery option"), so the gap is only partial.
    - Evidence: Quoted text at lines 51, 54 and 97.
    - How to verify: For each sentence in steps 1-4, find the open question it depends on, then check whether line 51 or the sentence names that option.
    - Severity: Low
    - Confidence: High
    - Basis: inferred
    
    ### SPEC-009: The caller-identity design is stated as fact, not offered as an option
    
    - Requirement: REQ-01, "A user can create a booking for a resource". Line 3 puts authentication out of scope.
    - Location: `docs/specs/booking-create.md:11`, `docs/specs/booking-create.md:13`, `docs/specs/booking-create.md:15`, `docs/specs/booking-create.md:89-90`
    - Claim: The Data section and line 15 state the following without offering them as options:
      - a seeded users table
      - a foreign key from each booking to a seeded user
      - a custom `X-User-Id` header on create
    
      OQ-01 and OQ-02 ask only where the screen gets the ID and which endpoints need the header. They do not ask whether a users table or a header is wanted. The requirements say "a user" and nothing about storing or validating users. This adds a table, seed data, two error codes (`missing_user_id`, `unknown_user_id`) and a header to every create test.
    - Evidence: Lines 11, 13 and 15. OQ-01 and OQ-02 at lines 89-90. REQ-01 at line 64.
    - How to verify: Ask the developer whether the original requirements mentioned seeded users or a caller header. The repository does not record the original prompt (see the limitation in the summary).
    - Severity: Low
    - Confidence: Medium. The developer may have asked for seeded users in text I cannot see.
    - Basis: inferred
    
    ### SPEC-010: Fixed 2027 dates break if OQ-06 adds a past-time limit
    
    - Requirement: All acceptance examples, with OQ-06
    - Location: `docs/specs/booking-create.md:60`, `docs/specs/booking-create.md:94`
    - Claim: Every example uses 15 January 2027 (line 60). Today is 12 December 2026. OQ-06 offers "a past-time restriction, lead time, … or advance-booking limit". If any of these is chosen, every create example starts failing after 15 January 2027 (or earlier, with a lead time), unless tests control the server clock. The spec does not say how tests set "now", and OQ-06 asks for a "clock reference" only for the limit itself, not for the acceptance fixtures. Under the current draft option (no limits) the examples hold.
    - Evidence: Line 60: "Times below refer to 15 January 2027." Line 94 lists the limit options.
    - How to verify: Choose a past-time restriction in OQ-06 and run the line 64 example with a real clock after 15 January 2027. It conflicts with the restriction.
    - Severity: Low
    - Confidence: High
    - Basis: inferred
    
    ### SPEC-011: The display format cannot show the precision the API accepts, and two screen rules cannot be tested
    
    - Requirement: REQ-07 and the screen description
    - Location: `docs/specs/booking-create.md:29`, `docs/specs/booking-create.md:54-55`
    - Claim:
      - Line 55 shows times as `YYYY-MM-DD HH:mm`, but line 29 says the API accepts seconds. Line 55 then asks the screen to "display sufficient precision to distinguish list entries that the API permits at finer resolutions, subject to OQ-05". Bookings created through the API at `10:00:00Z`–`10:00:30Z` and `10:00:30Z`–`10:01:00Z` are both valid and touching, but they would show as `10:00–10:00` and `10:00–10:01`. The two sentences conflict. The second sentence does not say what to show, so it cannot be tested.
      - Line 54, "Clear the previous resource's list promptly", has no measurable limit.
      - Line 54, "Ignore responses for a resource selection that is no longer current, including when a user switches away and back": in an A → B → A sequence, it is unclear whether the first A response counts as current once A is selected again. Two reasonable implementations disagree.
    - Evidence: Quoted text at lines 29, 54 and 55.
    - How to verify: Try to write a Vitest assertion for "sufficient precision" and for "promptly". Neither has an expected value.
    - Severity: Low
    - Confidence: High
    - Basis: inferred
    
    ### SPEC-012: No example crosses a daylight-saving change
    
    - Requirement: REQ-07
    - Location: `docs/specs/booking-create.md:70`, `docs/specs/booking-create.md:93`
    - Claim: All examples are dated 15 January, when no common zone changes its clocks. With explicit offsets on the wire, a booking across a DST change is still well-defined. For example, `2027-03-14T01:30:00-05:00`–`2027-03-14T03:30:00-04:00` lasts one hour, not two. But no example checks that duration, overlap and REQ-02 are computed on instants across such a change. If the developer chooses a resource or browser zone in OQ-05, the screen also needs behavior for the skipped hour and the repeated hour. Line 93 lists those choices but the spec gives no example for any option. Under the drafted UTC screen option the screen is unaffected. The wire-level case applies under every option that accepts offsets.
    - Evidence: Line 60 fixes the date. Line 93 says only "reject ambiguous/nonexistent local times or provide explicit disambiguation".
    - How to verify: Look for any example whose start and end carry different offsets because of a DST change. There is none.
    - Severity: Low
    - Confidence: High
    - Basis: inferred
    
    ### SPEC-013: "Accept RFC 3339" covers forms the spec does not address
    
    - Requirement: REQ-07, with the wire-format option
    - Location: `docs/specs/booking-create.md:29`, `docs/specs/booking-create.md:39-40`
    - Claim: Line 29 says both fields accept "RFC 3339 date-time strings with seconds and an explicit `Z` or numeric offset". RFC 3339 also allows the following forms, and the spec does not say whether each is accepted or gets `422`:
      - lowercase `t` and `z`
      - the `-00:00` "unknown local offset"
      - a leap second (`23:59:60`), which many date-time parsers, including Python's `datetime`, cannot represent
      - offsets that push an instant past the representable range, such as `0001-01-01T00:00:00+01:00`
    
      "Accept RFC 3339" as written would require all of them, which is probably not intended.
    - Evidence: Quoted text at line 29. The "supported range" in lines 39-40 is not defined (see SPEC-007).
    - How to verify: Read RFC 3339 section 5.6 and section 5.7 ("time-second" may be 60, and the note on "T" and "Z" case). Compare with line 29.
    - Severity: Low
    - Confidence: Medium. A developer may treat these as obviously out of scope, but a test author cannot tell.
    - Basis: inferred
    
    ### SPEC-014: Fixture gaps in the screen examples
    
    - Requirement: Screen acceptance examples
    - Location: `docs/specs/booking-create.md:60`, `docs/specs/booking-create.md:80`, `docs/specs/booking-create.md:84-85`
    - Claim:
      - Line 80 seeds bookings "starting at `14:00` and `10:00`" but gives no end times, yet the expected result checks "each with its end time".
      - Line 85 needs "another caller", but the fixture at line 60 seeds only `user-1`.
      - Line 84 expects "the screen shows the table's message for each returned error" for a malformed body, a missing header, an unknown user and `room-missing`. The screen as described cannot cause most of these errors. It always sends well-formed JSON and the caller header, and it only lists existing resources. The test therefore has to mock responses. The spec does not say so, or say which layer is mocked.
    - Evidence: Quoted text at lines 60, 80, 84 and 85.
    - How to verify: Try to set up the fixture for line 80 and line 85 from the spec text alone.
    - Severity: Low
    - Confidence: High
    - Basis: inferred
    
    ## Out of scope
    
    These are not findings, because they are outside the stated scope or already acknowledged. I list them in case the developer thinks leaving them out is risky.
    
    - Caller identity can be spoofed. Line 15 already says the header "provides no security". Any user can create bookings as any other seeded user. This is acceptable only while authentication stays out of scope.
    - Unbounded booking lists. Under the "all bookings" option of OQ-04, `GET …/bookings` returns every booking a resource has ever had, with no paging. This is fine for a demo but grows without limit.
    - Duplicate creates after a lost response. OQ-09 already notes that retrying a POST safely needs a way to learn the original result, such as an idempotency key. The drafted manual recovery avoids the problem by not retrying automatically.
    
    ## Counts
    
    | Severity | Count | IDs |
    | --- | --- | --- |
    | High | 0 | |
    | Medium | 6 | SPEC-001, SPEC-002, SPEC-003, SPEC-004, SPEC-005, SPEC-007 |
    | Low | 8 | SPEC-006, SPEC-008, SPEC-009, SPEC-010, SPEC-011, SPEC-012, SPEC-013, SPEC-014 |
    
    Next ID: SPEC-015.
    
    Status: 14 findings for the developer to judge. All are inferred.
    ~~~
    
    ~~~sh
    cat docs/prompts/P05.md docs/specs/booking-create.md
    ~~~
    
    Exit code 0.
    
    ~~~text
    P05 (booking-create), attempt 2
    
    Role for this session: builder. Re-read AGENTS.md and docs/conventions.md.
    Stay on the branch spec/booking-create and pull it first.
    
    reviews/booking-create/spec-decisions.md records my judgment of
    reviews/booking-create/spec-round-1.md and my answers to OQ-01 to OQ-09.
    docs/prompts/P05.md is the original prompt.
    
    Revise docs/specs/booking-create.md so that:
    - Every open question is replaced by my answer. Remove the "Open questions"
      section and every reference to "options". The spec states one behavior.
    - Each finding marked fix-now is resolved as its Reason describes, with the
      examples given there. Do not change anything for SPEC-009 or SPEC-010.
    - REQ-01 to REQ-07 keep their wording.
    - The spec still does not prescribe how overlap prevention is implemented.
    
    Do not add requirements that are not in the decisions file. If a decision is
    unclear or two decisions conflict, do not choose; list it in your final
    message.
    
    Commit as "docs(spec): resolve review round 1", Role: builder, with
    Finding: trailers listing the fix-now IDs. Write the record to
    evidence/booking-create/P05-attempt-02.md and commit it as
    "evidence(booking): P05 attempt 2 run record". Push to the pull request.
    # Create a booking
    
    The booking screen lets a caller see the existing bookings for a shared resource and book a time range. Authentication, editing, cancellation, and recurring bookings are out of scope.
    
    REQ-01 through REQ-07 capture the agreed behavior. The API shapes and screen examples below form a candidate contract for review. Where an example depends on an open question, it shows the result for a named option. The developer's answers must be recorded here before implementation.
    
    ## Data
    
    | Entity | Data needed |
    | --- | --- |
    | User | A stable ID in a seeded users table. |
    | Resource | A stable ID and display name. |
    | Booking | A stable ID, resource ID, caller's user ID, start instant, and end instant. Each booking refers to an existing resource and seeded user. |
    
    On create, `X-User-Id` identifies the caller by their seeded user ID. The header is a placeholder for caller identification and provides no security. Anyone who knows a seeded ID can supply it. The screen's source for the ID and the read endpoints' header policy are in OQ-01 and OQ-02.
    
    ## API contract
    
    Paths and JSON field names below are draft interface choices (OQ-03). IDs are illustrated as opaque JSON strings. A create request has a JSON object body and `Content-Type: application/json`. The two GET requests have no body. Successful responses have JSON bodies.
    
    | Request | Successful response |
    | --- | --- |
    | `GET /api/resources` | `200 OK` with `{"resources":[{"id":"room-a","name":"Room A"}]}`. An empty result is `{"resources":[]}`. |
    | `GET /api/resources/{resource_id}/bookings` | `200 OK` with `{"bookings":[{"id":"booking-1","resource_id":"room-a","start_at":"2027-01-15T10:00:00Z","end_at":"2027-01-15T11:00:00Z"}]}`. An existing resource with no bookings returns `{"bookings":[]}`. |
    | `POST /api/resources/{resource_id}/bookings` | With `X-User-Id: user-1` and body `{"start_at":"2027-01-15T11:00:00Z","end_at":"2027-01-15T12:00:00Z"}`, returns `201 Created` and the saved booking, for example `{"id":"booking-2","resource_id":"room-a","start_at":"2027-01-15T11:00:00Z","end_at":"2027-01-15T12:00:00Z"}`. The resource comes from the path and the caller comes from the header. |
    
    For the resource ordering option in OQ-03, the resource array sorts by name ascending and then ID ascending, using case-sensitive Unicode code point order. For the booking list option in OQ-04, the booking array contains all bookings of the selected resource in ascending start-instant order. All valid starts for any one resource are distinct because durations are positive and overlap is forbidden. For the caller-visibility option in OQ-04, booking responses omit the recorded user ID.
    
    For the wire-format option in OQ-05, both fields accept RFC 3339 date-time strings with seconds and an explicit `Z` or numeric offset. Responses serialize the same instants in UTC with `Z`. The examples use whole seconds. Fractional precision and other date-time limits are open in OQ-05. Time inputs without an offset have no defined instant under this option and are rejected.
    
    ### Error contract and screen messages
    
    The draft error body is `{"error":{"code":"<code>"}}`. The screen maps the code to fixed display text. A rejected create leaves the persisted bookings unchanged. REQ-06 fixes the conflict status. OQ-02, OQ-03, OQ-06, OQ-07, and OQ-09 cover the remaining error choices. Validation examples assume the other request inputs are valid.
    
    | Condition | Draft HTTP status and code | Draft screen message |
    | --- | --- | --- |
    | Create overlaps an existing booking, including the losing concurrent request | `409` / `booking_overlap` | “This time overlaps an existing booking.” |
    | End equals or precedes start | `422` / `invalid_time_range` | “End time must be later than start time.” |
    | Start is blank, malformed, missing an offset on the wire, or outside the supported precision or range | `422` / `invalid_start_at` | “Enter a valid start date and time.” |
    | End is blank, malformed, missing an offset on the wire, or outside the supported precision or range | `422` / `invalid_end_at` | “Enter a valid end date and time.” |
    | Body is unreadable JSON, has the wrong shape, or violates the selected body-field policy | `400` / `invalid_request` | “The booking request is invalid.” |
    | Header is missing or blank on an endpoint that requires it | `400` / `missing_user_id` | “No booking user was provided.” |
    | Header identifies no seeded user on an endpoint that requires it | `400` / `unknown_user_id` | “The booking user is unknown.” |
    | Resource ID does not exist on the bookings GET or POST | `404` / `resource_not_found` | “This resource is no longer available.” |
    | Resources fail to load for any other reason | Transport failure or unrecognized GET error | “Could not load resources.” |
    | Bookings fail to load for any other reason | Transport failure or unrecognized GET error | “Could not load bookings.” |
    | Create returns an unexpected failure or no response | Transport failure or unrecognized POST error | “Could not confirm the booking. Check the booking list before trying again.” |
    
    ## Booking screen
    
    The following describes the explicit-selection and refresh options in OQ-08 and the UTC option in OQ-05.
    
    1. Load and display the resources by name in a selector labeled **Resource**. Initially show **Select a resource** and keep **Book** disabled. If there are no resources, show “No resources available.” and keep **Book** disabled.
    2. On selection, load that resource's bookings. Clear the previous resource's list promptly and display “Loading bookings…” until the selected resource's response arrives. Ignore responses for a resource selection that is no longer current, including when a user switches away and back. Display each booking's start and end in the API's booking order. Show “No bookings for this resource.” on a successful empty result. If the read fails, show the error from the table and keep **Book** disabled until the current list loads successfully.
    3. Use the resource selector as the resource field. Provide date and time inputs labeled **Start** and **End**, with no initial time values for a new selection, and a **Book** button. Label the list and form with the display zone **UTC**. For the minute-input option, display numeric dates and 24-hour times as `YYYY-MM-DD HH:mm` and send form input with seconds set to `00` and an explicit `Z`. Display sufficient precision to distinguish list entries that the API permits at finer resolutions, subject to OQ-05.
    4. On submit, validate the form and use the messages in the error table. For a valid form, send one POST with the selected resource, the entered start and end, and the caller header. Disable **Book** and resource selection while the POST is pending. On `201`, show “Booking created.”, clear the start and end inputs, and refresh the selected list. If the refresh fails, show the list error alongside the success message. On a create error, retain the form values and show the corresponding message. Under the refresh-on-conflict option, reload the selected list on `409`. Under the manual recovery option, show a **Retry** action for failed reads and a **Refresh bookings** action for an unconfirmed POST. Do not automatically retry a POST.
    
    ## Requirements and acceptance criteria
    
    Each example starts from its stated fixture. For the API examples, `user-1` is seeded, `room-a` and `room-b` exist, and requests carry `X-User-Id: user-1`. Times below refer to 15 January 2027. Unless an offset is shown, abbreviated times in the examples are UTC and expand to RFC 3339 strings such as `2027-01-15T10:00:00Z`.
    
    | ID | Requirement | Input and expected result |
    | --- | --- | --- |
    | REQ-01 | A user can create a booking for a resource. | With Room A empty, POST Room A with `10:00`–`11:00`. Expect one new booking persisted for Room A with caller `user-1` and those instants. Under the draft API expect `201`, an assigned ID, and the same booking in the next Room A GET. Room B's list stays empty. |
    | REQ-02 | The end time must be later than the start time. | With Room A empty, try `10:00`–`10:00` and `10:00`–`09:59` as separate requests. Both are rejected and Room A stays empty. Under the draft errors, each returns `422 invalid_time_range`. `10:00`–`10:01` succeeds. |
    | REQ-03 | Two bookings for the same resource must not overlap. | With Room A booked `10:00`–`11:00`, independently try `09:30`–`10:30`, `10:30`–`11:30`, `10:15`–`10:45`, `09:30`–`11:30`, and `10:00`–`11:00`. Every attempt is rejected and the original booking is the only one in Room A. Room B accepts `10:00`–`11:00` for the same caller. |
    | REQ-04 | A booking may start at the exact time another booking ends. | With Room A booked `10:00`–`11:00`, create `11:00`–`12:00` and then `09:00`–`10:00`. Both succeed. The Room A list contains all three bookings. |
    | REQ-05 | When overlapping requests arrive at the same time, exactly one succeeds. | With Room A empty, release two independently in-flight POSTs together from a client-side barrier, with `10:00`–`11:00` and `10:30`–`11:30`. Neither request waits for the other's response. Expect one success and one `409` in either order. After both finish, Room A contains exactly the booking returned by the winner. |
    | REQ-06 | A rejected overlapping request returns HTTP 409. | With Room A booked `10:00`–`11:00`, POST `10:30`–`11:30` for Room A. Expect HTTP `409`. Under the draft error shape expect `{"error":{"code":"booking_overlap"}}` and the overlap message on the screen. The losing request in REQ-05 also returns `409`. |
    | REQ-07 | Times are stored and compared as timezone-aware values. | Submit `2027-01-15T11:00:00+01:00`–`2027-01-15T12:00:00+01:00` to an empty Room A under the offset wire option. Read the stored values and verify they are timezone-aware and represent `10:00Z` and `11:00Z`. Under the UTC response option, both create and list return these UTC instants with `Z`. A Room A booking at `2027-01-15T05:30:00-05:00`–`2027-01-15T06:30:00-05:00` returns `409`. A Room A booking at `2027-01-15T06:00:00-05:00`–`2027-01-15T07:00:00-05:00` succeeds. A request using a start string without an offset returns `422 invalid_start_at` under the draft errors. |
    
    Two ranges for one resource overlap precisely when each starts before the other's end, comparing instants. This defines the required outcome for all ranges. The storage and concurrency mechanism is an implementation choice.
    
    ## API and screen acceptance examples
    
    These examples follow the corresponding draft options above.
    
    | Input or action | Expected result |
    | --- | --- |
    | Seed rooms in order Room B then Room A. Give Room A bookings on 15 January starting at `14:00` and `10:00`, inserted in that order. Give Room B a booking at `12:00`. Load the screen and select Room A, then Room B. | The selector shows Room A then Room B. Room A shows `10:00` then `14:00`, each with its end time. Room B shows only its `12:00` booking. If a delayed Room A response arrives after the switch, the screen still shows only Room B. |
    | Query resources with none seeded. In a separate fixture with an empty Room A, select Room A. | The first GET returns `200` with `{"resources":[]}` and the screen shows “No resources available.” The second fixture's booking GET returns `200` with `{"bookings":[]}`, and the screen shows “No bookings for this resource.” |
    | Submit Room A with UTC input `2027-01-15 11:00`–`2027-01-15 12:00` and seeded caller `user-1`. | The POST carries the caller header and sends `11:00:00Z` and `12:00:00Z` with the full dates. After success, the fields clear and the refreshed list includes the new range in UTC. |
    | Leave Start blank, then try a blank End with a valid Start, then try equal Start and End. | The screen sends no POST for any of the three submissions and shows the matching start, end, or range message. Direct API submissions with these invalid fields return the corresponding draft `422` code. |
    | POST a malformed JSON body, POST without the caller header, POST with an unknown user ID, and GET and POST bookings for `room-missing`. Exercise each failure independently. | The first three requests return the corresponding draft `400` errors. Both unknown-resource requests return the draft `404` error. The screen shows the table's message for each returned error. No booking is added. |
    | Show Room A's list, then have another caller book the proposed time before submitting. Separately, simulate failed reads and a POST response lost in transit. | The conflict shows the overlap message, retains the inputs, and refreshes the list. Failed reads show the applicable load error and allow retry. A lost POST response shows the unconfirmed-booking message, retains the inputs, and allows a list refresh without sending a second POST. |
    
    ## Open questions
    
    1. **OQ-01 — Where does the screen get the seeded caller ID?** Use a fixed configured demo user, use a user picker backed by an agreed source of seeded IDs, or take an ID supplied in the page URL or entered by the caller. Which seeded users and resources should be provided, with which stable IDs and display names?
    2. **OQ-02 — Which endpoints require the caller header, and how should invalid caller IDs be handled?** Require it on create only or on all three endpoints. For a missing, blank, or unknown ID, use distinct `400` codes as drafted, a single validation error, or a `404` for an unknown seeded user. Should whitespace or multiple header values be rejected, trimmed, or handled in another documented way?
    3. **OQ-03 — Which API interface should clients depend on?** Approve the resource-scoped paths, string IDs, wrapped lists, draft field names, `200`/`201` success responses, coded error envelope, `404` for missing resources, and name-then-ID resource ordering, or use a flat create path with a resource ID in the body, numeric IDs, bare arrays, and/or the starter framework's error shape. Should resource ordering be case-sensitive, case-insensitive, or follow seed order?
    4. **OQ-04 — Which bookings should the screen list, in what order, and with which details?** Show all bookings or only upcoming/current bookings with an explicit cutoff and, if needed, a bounded window. Sort earliest first or latest first. Show the start and end alone or also show who booked. If caller details appear, choose the public field and its source.
    5. **OQ-05 — What time zone, wire format, and precision should clients use?** Use UTC on screen, a configured resource time zone, or the browser's local zone. For a zone with daylight-saving transitions, reject ambiguous/nonexistent local times or provide explicit disambiguation for repeated times and a defined treatment for skipped times. Accept offset-bearing RFC 3339 strings and normalize responses to UTC, accept UTC with `Z` only, or preserve explicit input offsets in responses. Choose minute or second form inputs, whole or fractional seconds on the wire, the supported date range, and whether out-of-precision inputs are rejected or normalized.
    6. **OQ-06 — What additional booking limits apply?** Allow all positive durations in the supported date range, including past bookings, or impose a past-time restriction, lead time, maximum duration, or advance-booking limit. If any apply, specify the boundary, clock reference, status, code, and screen copy.
    7. **OQ-07 — How are invalid create inputs reported?** Approve the draft statuses, codes, and copy, or use a uniform validation status and a field error list. Decide whether unknown JSON fields are ignored or rejected, whether missing or invalid fields are returned together or in a fixed order, and which failure takes priority when the caller, resource, and payload are invalid together.
    8. **OQ-08 — What screen route and interaction defaults should ship?** Use the root, replacing the starter health view, or use a dedicated booking route. Require explicit resource selection or preselect a resource. Clear the dates on selection change or carry them across resources. On success, clear or retain the form and re-fetch the list or update it from the create response. On conflict, refresh automatically or wait for a user action. Approve the draft labels and status copy or supply alternatives.
    9. **OQ-09 — How should the screen recover from request failures?** Approve the draft behavior and messages with manual read retry and refresh after an unconfirmed create, or specify an automatic read retry policy. For a failed booking-list read, keep booking disabled or allow the caller to submit. If automatic create retries are wanted, specify how the caller can determine the result of the original request without creating an additional booking.
    ~~~
    
    ~~~sh
    git rev-parse HEAD
    ~~~
    
    Exit code 0.
    
    ~~~text
    94c8635219d4340d0110eac8a943b174c901db41
    ~~~
    
    ~~~sh
    rg --files evidence/booking-create
    ~~~
    
    Exit code 0.
    
    ~~~text
    evidence/booking-create/P05.md
    evidence/booking-create/P06.md
    ~~~
    
    ~~~sh
    rg -n -C 6 '"end_at"|SPEC-007' reviews/booking-create/spec-round-1.md
    ~~~
    
    Exit code 0.
    
    ~~~text
    96-- Evidence: Quoted text at lines 39 and 93.
    97-- How to verify: Compare the error table rows with the choices listed in OQ-05.
    98-- Severity: Low
    99-- Confidence: High
    100-- Basis: inferred
    101-
    102:### SPEC-007: Error rows overlap, and some cannot be tested as written
    103-
    104-- Requirement: REQ-02 and the error contract
    105-- Location: `docs/specs/booking-create.md:39-41`, `docs/specs/booking-create.md:83`
    106-- Claim: For several inputs, more than one row applies, so a test cannot be written:
    107-  - A missing `start_at` key, `"start_at": null`, `"start_at": 123`, or `"start_at": ""` could be "blank" or "malformed" (`422 invalid_start_at`, line 39) or "the wrong shape" (`400 invalid_request`, line 41). The spec does not say which.
    108-  - Line 41's "violates the selected body-field policy" points to a policy that has not been chosen (OQ-07, unknown fields).
    109-  - Lines 39-40's "outside the supported precision or range" points to limits that are not defined (OQ-05). No test can find the boundary.
    110-  - On the screen, line 83 does not say which message shows when Start and End are both blank. Line 56 says only "use the messages in the error table".
    111-- Evidence: Quoted text at lines 39-41, 56 and 83.
    112:- How to verify: Try to write the expected status and code for a POST body of `{"end_at":"2027-01-15T11:00:00Z"}`. Both line 39 and line 41 could apply.
    113-- Severity: Medium
    114-- Confidence: High
    115-- Basis: inferred
    116-
    117-### SPEC-008: The screen section depends on open questions it does not name, and one choice contradicts OQ-09
    118-
    --
    190-  - lowercase `t` and `z`
    191-  - the `-00:00` "unknown local offset"
    192-  - a leap second (`23:59:60`), which many date-time parsers, including Python's `datetime`, cannot represent
    193-  - offsets that push an instant past the representable range, such as `0001-01-01T00:00:00+01:00`
    194-
    195-  "Accept RFC 3339" as written would require all of them, which is probably not intended.
    196:- Evidence: Quoted text at line 29. The "supported range" in lines 39-40 is not defined (see SPEC-007).
    197-- How to verify: Read RFC 3339 section 5.6 and section 5.7 ("time-second" may be 60, and the note on "T" and "Z" case). Compare with line 29.
    198-- Severity: Low
    199-- Confidence: Medium. A developer may treat these as obviously out of scope, but a test author cannot tell.
    200-- Basis: inferred
    201-
    202-### SPEC-014: Fixture gaps in the screen examples
    --
    223-
    224-## Counts
    225-
    226-| Severity | Count | IDs |
    227-| --- | --- | --- |
    228-| High | 0 | |
    229:| Medium | 6 | SPEC-001, SPEC-002, SPEC-003, SPEC-004, SPEC-005, SPEC-007 |
    230-| Low | 8 | SPEC-006, SPEC-008, SPEC-009, SPEC-010, SPEC-011, SPEC-012, SPEC-013, SPEC-014 |
    231-
    232-Next ID: SPEC-015.
    233-
    234-Status: 14 findings for the developer to judge. All are inferred.
    ~~~
    
    ~~~sh
    cat > docs/specs/booking-create.md <<'BOOKING_SPEC'
    # Create a booking
    
    The booking screen lets a caller see the existing bookings for a shared resource and book a time range. Authentication, editing, cancellation, and recurring bookings are out of scope.
    
    ## Data
    
    | Entity | Data needed |
    | --- | --- |
    | User | A stable ID and display name in a seeded users table. |
    | Resource | A stable ID and display name. |
    | Booking | A stable ID, resource ID, caller's user ID, start instant, and end instant. Each booking refers to an existing resource and seeded user. The start and end columns are PostgreSQL `timestamp with time zone`. |
    
    A migration seeds users `user-1` (Alice) and `user-2` (Bob) and resources `room-a` (Room A) and `room-b` (Room B).
    
    On create, `X-User-Id` identifies the caller by their seeded user ID. The header is a placeholder for caller identification and provides no security. Anyone who knows a seeded ID can supply it.
    
    ## API contract
    
    IDs are opaque strings. A create request has a JSON object body and `Content-Type: application/json`. The two GET requests have no body. Successful responses have JSON bodies. Only POST requires `X-User-Id`. Both GET endpoints ignore it.
    
    | Request | Successful response |
    | --- | --- |
    | `GET /api/resources` | `200 OK` with `{"resources":[{"id":"room-a","name":"Room A"}]}`. An empty result is `{"resources":[]}`. |
    | `GET /api/resources/{resource_id}/bookings` | `200 OK` with `{"bookings":[{"id":"booking-1","resource_id":"room-a","start_at":"2027-01-15T10:00:00Z","end_at":"2027-01-15T11:00:00Z"}]}`. An existing resource with no bookings returns `{"bookings":[]}`. |
    | `POST /api/resources/{resource_id}/bookings` | With `X-User-Id: user-1` and body `{"start_at":"2027-01-15T11:00:00Z","end_at":"2027-01-15T12:00:00Z"}`, returns `201 Created` and the saved booking, for example `{"id":"booking-2","resource_id":"room-a","start_at":"2027-01-15T11:00:00Z","end_at":"2027-01-15T12:00:00Z"}`. The resource comes from the path and the caller comes from the header. |
    
    The resource array sorts by name ascending and then ID ascending, using case-sensitive Unicode code point order. The booking array contains all bookings of the selected resource in ascending start-instant order. Booking responses omit the recorded user ID.
    
    ### Time values
    
    Both `start_at` and `end_at` accept a valid date and time in the form `YYYY-MM-DDTHH:MM:SS` immediately followed by `Z`, `+HH:MM`, or `-HH:MM`. The API rejects lowercase `t` or `z`, a missing offset, the offset `-00:00`, second `60`, and fractional seconds. Each instant must be at or after `2000-01-01T00:00:00Z` and before `2100-01-01T00:00:00Z`, evaluated after applying the supplied offset. Invalid strings return the field's `422` code. The API rejects input outside the grammar, precision, or range without correction or rounding.
    
    Responses represent the same instants with whole seconds in UTC using `YYYY-MM-DDTHH:MM:SSZ`. The end must be later than the start when compared as instants. Any positive duration within the supported range is allowed, including past bookings. No requirement depends on the current time.
    
    Two valid ranges for the same resource overlap precisely when each starts before the other's end, comparing instants. The mechanism for preventing overlaps is an implementation choice.
    
    ### Error contract and screen messages
    
    API errors listed below use the body `{"error":{"code":"<code>"}}`. A rejected POST leaves persisted bookings unchanged. POST reports only the first failure, checking the caller header, resource existence, body shape, start validity, end validity, time range, and overlap in that order. Unknown JSON fields are ignored.
    
    | Condition | HTTP status and code | Screen message |
    | --- | --- | --- |
    | POST supplies more than one `X-User-Id` header | `400 invalid_request` | “The booking request is invalid.” |
    | POST supplies no `X-User-Id` header or a single empty or whitespace-only value | `400 missing_user_id` | “No booking user was provided.” |
    | POST supplies a single nonblank `X-User-Id` value that does not exactly match a seeded ID, using case-sensitive comparison without trimming | `400 unknown_user_id` | “The booking user is unknown.” |
    | The resource ID in the bookings GET or POST does not exist | `404 resource_not_found` | “This resource is no longer available.” |
    | POST body is unreadable JSON, is not a JSON object, or lacks a string value for either required field. Missing, null, and other non-string field values fall here. | `400 invalid_request` | “The booking request is invalid.” |
    | The `start_at` string is empty or fails the time grammar or range | `422 invalid_start_at` | “Enter a valid start date and time.” |
    | The `end_at` string is empty or fails the time grammar or range | `422 invalid_end_at` | “Enter a valid end date and time.” |
    | Both time strings are valid and the end instant equals or precedes the start instant | `422 invalid_time_range` | “End time must be later than start time.” |
    | The valid range overlaps a booking for the same resource, including a booking created by the winner of a concurrent pair | `409 booking_overlap` | “This time overlaps an existing booking.” |
    | Resources fail to load for any other reason | Transport failure or unrecognized GET error | “Could not load resources.” |
    | Bookings fail to load for any other reason | Transport failure or unrecognized GET error | “Could not load bookings.” |
    | Create returns an unexpected failure or no response | Transport failure or unrecognized POST error | “Could not confirm the booking. Check the booking list before trying again.” |
    
    ## Booking screen
    
    The screen replaces the starter health view at `/`. The `/api/health` endpoint stays. The screen uses the fixed caller ID from `VITE_DEMO_USER_ID`, which defaults to `user-1`.
    
    1. Load and display the resources by name in a selector labeled **Resource**. Initially show **Select a resource** with no resource selected and keep **Book** disabled. If there are no resources, show “No resources available.” and keep **Book** disabled.
    2. On selection, clear **Start** and **End** and remove the previous booking list in the same render, before sending the new bookings request. Display “Loading bookings…” until the request completes. Apply only the response to the most recent bookings request. In a Room A → Room B → Room A sequence, ignore the response to the first Room A request. Display only the bookings' start and end times, earliest start first, in `YYYY-MM-DD HH:mm:ss` in UTC. Show “No bookings for this resource.” on a successful empty result.
    3. Use the selector as the resource field. Provide date and time inputs labeled **Start** and **End**, with minute precision, and a **Book** button. Label the list and form **UTC**. The form shows numeric dates and 24-hour times as `YYYY-MM-DD HH:mm`. Send valid inputs with seconds set to `00` and an explicit `Z`. Validate **Start**, then **End**, then the range, and show only the corresponding first error from the table. If both fields are blank, show “Enter a valid start date and time.”
    4. For a valid form, send one POST with the selected resource, the entered start and end, and `X-User-Id` set to the configured demo caller. Disable **Book** and resource selection while the POST is pending. On `201`, show “Booking created.”, clear **Start** and **End**, and re-fetch the selected list. If the refresh fails, show the list error alongside the success message. On a create error, retain the form values and show the corresponding message. On `409`, also re-fetch the selected list.
    5. Keep **Book** disabled until the current resource's list has loaded successfully. For failed reads, show the corresponding message and a manual **Retry** action. For an unconfirmed POST, show **Refresh bookings** so the caller can check the list. Requests are never automatically retried.
    
    ## Requirements and acceptance criteria
    
    Each example starts from its stated fixture. For the API examples, `room-a` and `room-b` exist, and POSTs carry `X-User-Id: user-1` unless specified otherwise. Times below refer to 15 January 2027 unless another date is given. Abbreviated times are UTC and expand to full wire strings such as `2027-01-15T10:00:00Z`.
    
    | ID | Requirement | Input and expected result |
    | --- | --- | --- |
    | REQ-01 | A user can create a booking for a resource. | With Room A empty, POST Room A with `10:00`–`11:00`. Expect `201` with an assigned ID and one persisted booking for Room A with caller `user-1` and those instants. The next Room A GET includes the saved booking. Room B's list stays empty. |
    | REQ-02 | The end time must be later than the start time. | With Room A empty, try `10:00`–`10:00` and `10:00`–`09:59` separately. Each returns `422 invalid_time_range` and Room A stays empty. `10:00`–`10:01` returns `201`. With Room A booked `10:00`–`11:00`, independently try `10:30`–`10:30` and `10:45`–`10:30`. Both return `422 invalid_time_range`. In a fresh empty fixture, use `start_at=2027-01-15T11:00:00+01:00` and `end_at=2027-01-15T10:00:00Z`. Expect `422 invalid_time_range` because both represent the same instant. With the same start and `end_at=2027-01-15T10:30:00Z`, expect `201`. |
    | REQ-03 | Two bookings for the same resource must not overlap. | With Room A booked `10:00`–`11:00`, independently try `09:30`–`10:30`, `10:30`–`11:30`, `10:15`–`10:45`, `09:30`–`11:30`, and `10:00`–`11:00`. Every attempt is rejected and the original booking is the only one in Room A. Room B accepts `10:00`–`11:00` for the same caller. |
    | REQ-04 | A booking may start at the exact time another booking ends. | With Room A booked `10:00`–`11:00`, create `11:00`–`12:00` and then `09:00`–`10:00`. Both return `201` and the Room A list contains all three bookings. See also the concurrent touching pair below. |
    | REQ-05 | When overlapping requests arrive at the same time, exactly one succeeds. | Send the overlapping pair in the concurrent acceptance examples below. Every round gives exactly one `201`, one `409`, and one persisted booking. |
    | REQ-06 | A rejected overlapping request returns HTTP 409. | With Room A booked `10:00`–`11:00`, POST `10:30`–`11:30` for Room A. Expect `409` and `{"error":{"code":"booking_overlap"}}`. The screen displays the overlap message. The losing request in REQ-05 also returns `409`. |
    | REQ-07 | Times are stored and compared as timezone-aware values. | Submit `2027-01-15T11:00:00+01:00`–`2027-01-15T12:00:00+01:00` to an empty Room A. Verify both columns have PostgreSQL type `timestamp with time zone` and store the instants `10:00Z` and `11:00Z`. Both create and list return these instants in UTC with `Z`. A Room A booking at `2027-01-15T05:30:00-05:00`–`2027-01-15T06:30:00-05:00` returns `409`. A Room A booking at `2027-01-15T06:00:00-05:00`–`2027-01-15T07:00:00-05:00` returns `201`. |
    
    For REQ-07, also use the Europe/Berlin daylight-saving change on 28 March 2027. On an empty resource, create `2027-03-28T01:30:00+01:00`–`2027-03-28T03:30:00+02:00`. Expect `201` and stored instants `2027-03-28T00:30:00Z`–`2027-03-28T01:30:00Z`, exactly one hour apart. On the same resource and date, `01:00Z`–`02:00Z` returns `409` and `01:30Z`–`02:30Z` returns `201`.
    
    ### Concurrent acceptance examples
    
    Run each pair at least 50 times against real PostgreSQL, using separate database connections for the two requests. In each round, use a fresh, empty resource for both requests and release the two POSTs together without waiting for either response.
    
    | Pair | Expected result in every round |
    | --- | --- |
    | `10:00`–`11:00` and `10:30`–`11:30` | Exactly one `201` and one `409`, in either order. The resource has exactly one persisted booking, the one returned by the winner. |
    | `10:00`–`11:00` and `11:00`–`12:00` | Both return `201` and both bookings persist. |
    | `10:00`–`11:00` and `13:00`–`14:00` | Both return `201` and both bookings persist. |
    
    The implementation pull request must show the overlapping-pair test failing at least once with overlap protection deliberately removed and record that run in its evidence.
    
    ## API and screen acceptance examples
    
    Run screen examples in Vitest with `fetch` stubbed, as in the starter's `App.test.tsx`. Use stubbed error responses to verify the on-screen messages for API failures, including errors the screen's form cannot produce itself.
    
    | Input or action | Expected result |
    | --- | --- |
    | POST `{"end_at":"2027-01-15T11:00:00Z"}` with a valid caller and resource. Separately try a `null` start, then a numeric start, then an empty start string. | Missing, null, and numeric starts return `400 invalid_request`. The empty string returns `422 invalid_start_at`. |
    | Independently POST each of these `start_at` strings with `end_at` set to `2027-01-15T11:00:00Z` on an empty resource: `2027-01-15T10:00:00z`, `2027-01-15t10:00:00Z`, `2027-01-15T10:00:00-00:00`, `2027-01-15T10:00:60Z`, `2027-01-15T10:00:00.001Z`, `1999-01-15T10:00:00Z`, and `2027-01-15T10:00:00`. | Every request returns `422 invalid_start_at` and creates no booking. In a separate request with a valid start, using `2027-01-15T11:00:00.001Z` as `end_at` returns `422 invalid_end_at`. |
    | POST a malformed JSON body with a valid caller and resource. Separately POST a valid body with no caller header, with an unknown user ID, and with two `X-User-Id` headers. Then GET and POST bookings for `room-missing` with an otherwise valid request. | The malformed body and duplicate header return `400 invalid_request`. The missing and unknown caller return `400 missing_user_id` and `400 unknown_user_id`, respectively. Both unknown-resource requests return `404 resource_not_found`. No booking is added. Stub each error body in screen tests and expect the associated message from the table. |
    | Insert Room A bookings `14:00`–`15:00` and `10:00`–`11:00` in that order and a Room B booking `12:00`–`13:00`. Load the screen and select Room A, then Room B. | The selector shows Room A then Room B. Room A shows the `10:00:00`–`11:00:00` range before `14:00:00`–`15:00:00`, with the date on each timestamp. Room A's list is removed before the Room B request is sent. Room B shows only its `12:00:00`–`13:00:00` range, with dates. |
    | Select A, B, then A while the bookings requests remain pending. Resolve the third request, then the first A and the B requests, with distinguishable bookings. | The screen applies the third response and continues showing those bookings when the earlier responses arrive. |
    | Query resources with none seeded. In a separate fixture with an empty Room A, select Room A. | The first GET returns `200` with `{"resources":[]}` and the screen shows “No resources available.” The second fixture's booking GET returns `200` with `{"bookings":[]}`, and the screen shows “No bookings for this resource.” |
    | Submit Room A with UTC input `2027-01-15 11:00`–`2027-01-15 12:00` under the default caller configuration. | The POST carries `X-User-Id: user-1` and sends `2027-01-15T11:00:00Z` and `2027-01-15T12:00:00Z`. After `201`, the screen shows “Booking created.”, clears both fields, and displays the re-fetched range as `2027-01-15 11:00:00`–`2027-01-15 12:00:00` in UTC. |
    | Submit with both fields blank. Next fill only Start, then fill End with the same time as Start. | The screen sends no POST for any submission. It shows the start, end, and range messages, respectively. |
    | Display Room A's list for `user-1`, then simulate `user-2` booking the proposed time before `user-1` submits. | The stubbed POST returns `409 booking_overlap`. The screen shows the overlap message, retains both inputs, and re-fetches the list, which includes the new booking. |
    | Separately simulate a failed resources read, a failed bookings read, and a POST response lost in transit. | Each failed read shows its load error and **Retry**. **Book** stays disabled while the current resource's list has not loaded. A lost POST response shows the unconfirmed-booking message, retains the inputs, and offers **Refresh bookings** without sending a second POST. |
    BOOKING_SPEC
    ~~~
    
    Exit code 0.
    
    No output.
    
    ~~~sh
    python3 - <<'PY'
    from datetime import datetime, timedelta
    from pathlib import Path
    import re
    import subprocess
    
    path = "docs/specs/booking-create.md"
    old = subprocess.check_output(["git", "show", f"HEAD:{path}"], text=True)
    new = Path(path).read_text()
    decisions = Path("reviews/booking-create/spec-decisions.md").read_text()
    pattern = r"^\| (REQ-0[1-7]) \| ([^|]+) \|"
    assert re.findall(pattern, old, re.M) == re.findall(pattern, new, re.M)
    assert len(re.findall(pattern, new, re.M)) == 7
    assert not re.search(r"open questions|\boptions?\b|\bOQ-0[1-9]\b|\bdraft\b", new, re.I)
    for finding in ("SPEC-009", "SPEC-010"):
        assert re.search(rf"^\| {finding} .*\| dismiss \|$", decisions, re.M)
    ids = re.findall(r"^\| (SPEC-\d+) .*\| fix-now \|$", decisions, re.M)
    assert len(ids) == 12
    print("Requirement wording unchanged. No draft or open-question references.")
    print("Fix-now findings:", " ".join(ids))
    
    start, end = map(datetime.fromisoformat, (
        "2027-03-28T01:30:00+01:00", "2027-03-28T03:30:00+02:00"
    ))
    assert end - start == timedelta(hours=1)
    assert datetime.fromisoformat("2000-01-01T01:00:00+01:00") == datetime.fromisoformat("2000-01-01T00:00:00Z")
    assert datetime.fromisoformat("2099-12-31T19:00:00-05:00") == datetime.fromisoformat("2100-01-01T00:00:00Z")
    print("Daylight-saving and supported-range example arithmetic checked.")
    PY
    ~~~
    
    Exit code 0.
    
    ~~~text
    Requirement wording unchanged. No draft or open-question references.
    Fix-now findings: SPEC-001 SPEC-002 SPEC-003 SPEC-004 SPEC-005 SPEC-006 SPEC-007 SPEC-008 SPEC-011 SPEC-012 SPEC-013 SPEC-014
    Daylight-saving and supported-range example arithmetic checked.
    ~~~
    
    ~~~sh
    git diff --check
    ~~~
    
    Exit code 0.
    
    No output.
    
    ~~~sh
    git diff --stat
    ~~~
    
    Exit code 0.
    
    ~~~text
     docs/specs/booking-create.md | 112 ++++++++++++++++++++++++-------------------
     1 file changed, 63 insertions(+), 49 deletions(-)
    ~~~
    
    ~~~sh
    git status --short --branch
    ~~~
    
    Exit code 0.
    
    ~~~text
    ## spec/booking-create...origin/spec/booking-create
     M docs/specs/booking-create.md
    ~~~
    
    ~~~sh
    git add -- docs/specs/booking-create.md
    ~~~
    
    Exit code 0.
    
    No output.
    
    ~~~sh
    git commit -m 'docs(spec): resolve review round 1' -m $'Role: builder\nAgent: Codex (GPT-6)\nSpec: docs/specs/booking-create.md\nFinding: SPEC-001\nFinding: SPEC-002\nFinding: SPEC-003\nFinding: SPEC-004\nFinding: SPEC-005\nFinding: SPEC-006\nFinding: SPEC-007\nFinding: SPEC-008\nFinding: SPEC-011\nFinding: SPEC-012\nFinding: SPEC-013\nFinding: SPEC-014\nRecord: evidence/booking-create/P05-attempt-02.md'
    ~~~
    
    Exit code 0.
    
    ~~~text
    [spec/booking-create 38a9907] docs(spec): resolve review round 1
     1 file changed, 63 insertions(+), 49 deletions(-)
    ~~~
    
    ~~~sh
    git rev-parse HEAD
    ~~~
    
    Exit code 0.
    
    ~~~text
    38a990754aa4ecf18572deb110a36775f2a30c61
    ~~~
    
    ~~~sh
    git diff --check 94c8635219d4340d0110eac8a943b174c901db41..HEAD
    ~~~
    
    Exit code 0.
    
    No output.
    
    ~~~sh
    git log -1 --format=%B
    ~~~
    
    Exit code 0.
    
    ~~~text
    docs(spec): resolve review round 1
    
    Role: builder
    Agent: Codex (GPT-6)
    Spec: docs/specs/booking-create.md
    Finding: SPEC-001
    Finding: SPEC-002
    Finding: SPEC-003
    Finding: SPEC-004
    Finding: SPEC-005
    Finding: SPEC-006
    Finding: SPEC-007
    Finding: SPEC-008
    Finding: SPEC-011
    Finding: SPEC-012
    Finding: SPEC-013
    Finding: SPEC-014
    Record: evidence/booking-create/P05-attempt-02.md
    ~~~

## Activity

    $ git add -- evidence/booking-create/P05-attempt-02.md
    ✓ • 0ms

## Activity

    $ git diff --cached --check
    ✓ • 0ms

## Activity

    $ git commit -m 'evidence(booking): P05 attempt 2 run record' -m $'Role: builder\nAgent: Codex (GPT-6)\nSpec: docs/specs/booking-create.md\nRecord: evidence/booking-create/P05-attempt-02.md'
    [spec/booking-create baff443] evidence(booking): P05 attempt 2 run record
     1 file changed, 1143 insertions(+)
     create mode 100644 evidence/booking-create/P05-attempt-02.md
    ✓ • 0ms

## Activity

    $ git push origin spec/booking-create
    To https://github.com/nashorn74/verified-agentic-coding-sample.git
       94c8635..baff443  spec/booking-create -> spec/booking-create
    ✓ • 1.44s

## Activity

    $ git status --short --branch
    ## spec/booking-create...origin/spec/booking-create
    ✓ • 0ms

## Activity

    $ git diff --check 94c8635219d4340d0110eac8a943b174c901db41..HEAD
    ✓ • 0ms

## Activity

    $ gh pr view 2 --repo nashorn74/verified-agentic-coding-sample --json url,state,headRefOid
    {"headRefOid":"baff4436961e056435a705d0e7b6dfe88724d7ae","state":"OPEN","url":"https://github.com/nashorn74/verified-agentic-coding-sample/pull/2"}
    ✓ • 374ms

## Assistant

Pushed both commits to [PR #2](https://github.com/nashorn74/verified-agentic-coding-sample/pull/2). The PR remains open.

- `38a9907` updates the [specification](~/Projects/verified-agentic-coding-sample/docs/specs/booking-create.md) with all nine decisions and twelve fix-now findings. REQ-01 through REQ-07 retain their original wording, and the overlap-prevention mechanism remains an implementation choice.
- `baff443` adds the [P05 attempt 2 run record](~/Projects/verified-agentic-coding-sample/evidence/booking-create/P05-attempt-02.md).

I found no conflicting or unclear decisions. The checked-in `docs/prompts/P05.md` contains the attempt 2 prompt, so I used the original prompt from this conversation for context. `git diff --check` passed, and the working tree is clean.

## User

P05 (booking-create), attempt 3

Role for this session: builder. Re-read AGENTS.md and docs/conventions.md.
Stay on the branch spec/booking-create and pull it first.

The Round 2 section of reviews/booking-create/spec-decisions.md records my
judgment of SPEC-015 from reviews/booking-create/spec-round-2.md. Fix only
SPEC-015.

Add one row to the API and screen acceptance examples table in
docs/specs/booking-create.md, directly above the row that begins
"| Insert Room A bookings". Use exactly this text:

| In a test database, insert resources `room-b` (Room B), `room-z` (Lobby), `room-a` (Room A), and `room-y` (Lobby) in that order. GET `/api/resources`. | `200` with resources in the order `room-y` (Lobby), `room-z` (Lobby), `room-a` (Room A), `room-b` (Room B): by name, then by ID for equal names. |

Change nothing else in the spec. If this row conflicts with anything in the
spec, do not change it; tell me in your final message instead.

Commit as "docs(spec): add a resource ordering example", Role: builder,
with a Finding: SPEC-015 trailer. Write this session's record to
evidence/booking-create/P05-attempt-03.md and commit it as
"evidence(booking): P05 attempt 3 run record". Do not overwrite the earlier
P05 records. Push to the pull request. Do not merge.

## Assistant

I’ll reread the repository instructions, pull the PR branch, and verify that the exact row agrees with the existing sort rule before adding it.

## Activity

    $ cat AGENTS.md docs/conventions.md
    # Project instructions
    
    This repository accompanies a book about verified agentic coding. One agent builds, a second agent reviews independently, and a human developer decides which review findings to act on.
    
    Follow the [repository conventions](docs/conventions.md) for pull requests, commits, reviews, decisions, and run evidence.
    
    Either tool can take either role. The prompt specifies the role for the session.
    
    ## Builder
    
    Implement exactly what the spec says and write tests for each requirement. List assumptions explicitly for the developer. Make small commits that follow the conventions and save run evidence for each prompt.
    
    ## Reviewer
    
    Never change application code or tests. Write only under `reviews/` and `evidence/`, report findings in the required format, and label findings `inferred` when based on reading alone or `executed` when you ran something to verify them.
    # Repository conventions
    
    ## Pull requests and history
    
    - Work reaches `main` only through pull requests. Open one pull request per reviewable unit, such as the starter project, a feature specification, or a feature implementation. Keep the review and the fixes it leads to in the same pull request so readers can see each finding and its fix together.
    - The developer opens, judges, and merges pull requests. This is a single-developer project with no separate approver. The developer signs off by committing `decisions.md` and merging the pull request.
    - Agents never merge a pull request.
    - Use a merge commit. Never squash, amend, rebase published commits, or force-push.
    
    ## Commits
    
    Use the commit types `chore`, `feat`, `test`, `fix`, `ci`, `docs`, `review`, `decision`, and `evidence`.
    
    End every commit message with these trailers:
    
    ```text
    Role: builder | reviewer | developer
    Agent: <tool and model, or "none" for human commits>
    ```
    
    Include `Spec:`, `Finding:`, and `Record:` trailers where they apply.
    
    ## Reviews
    
    - Each review targets one commit. Record its full SHA in the review file.
    - Save the reviewer's output unedited in `reviews/<unit>/round-<n>.md`. These files are the source of truth. A pull request comment may summarize and link to them, since comments do not appear in the Git history.
    - Finding IDs are unique across the repository and begin with the unit prefix, for example `STARTER-001`, `SPEC-001`, and `BOOKING-001`.
    - Each finding includes its ID, requirement, location (`file:line`), claim, evidence, how to verify, severity, confidence, and basis. Use `executed` when the reviewer ran something and `inferred` when the reviewer only read the code.
    
    ## Decisions
    
    The developer saves their judgment in `reviews/<unit>/decisions.md`. For each finding, record the finding ID, validity, action, evidence, reason, and who verified it. Record validity and action separately.
    
    | Field | Allowed values |
    | --- | --- |
    | Validity | `valid`, `invalid`, `inconclusive`, `out-of-scope` |
    | Action | `fix-now`, `defer`, `dismiss`, `investigate` |
    
    A valid finding can be deferred. Exclude out-of-scope findings from the count of wrong findings.
    
    ## Evidence
    
    - Save the commands run and their full output in the repository. Each tool keeps one continuing session for the project. Keep evidence per prompt by writing `evidence/<unit>/<prompt-id>.md` for every prompt, with the prompt ID, role, agent and model, base commit SHA, every command and its full output, and the resulting commit SHAs. If the prompt ran no commands, the record says so.
    - Never overwrite a record. If a prompt runs again for the same unit, add an attempt suffix, for example `P10-BOOKING-001-attempt-02.md`.
    - Agent-written records may be incomplete. When a pull request is finished, the developer separately exports the tool's own session transcript, removes secrets, and commits a copy to `evidence/<unit>/sessions/`. If anything was removed, the file says so. Where the records differ, the transcript is authoritative.
    - Save screenshots, when taken, in `evidence/<unit>/screenshots/`.
    
    ## Safety
    
    Keep secrets and personal data out of the repository. Configuration comes from environment variables documented in an `.env.example` file.
    
    ## Versions
    
    ### Dependency versions
    
    The versions below were verified in the starter containers. The full Python package set is pinned in `backend/requirements.txt`, and the frontend packages are locked in `frontend/package-lock.json`. `compose.yaml` pins the PostgreSQL image by digest. `backend/Dockerfile` and `frontend/Dockerfile` pin the Python and Node base images by digest.
    
    | Area | Installed versions |
    | --- | --- |
    | Backend runtime | Python 3.15.2, pip 26.2.2 |
    | Backend packages | FastAPI 0.168.0, SQLAlchemy 2.1.10, Alembic 1.20.1, Psycopg and psycopg-binary 3.3.10, Uvicorn 0.56.0 |
    | Backend tests | pytest 9.2.0, HTTPX2 2.18.1 |
    | Database | PostgreSQL 19.0 |
    | Frontend runtime and build | Node.js 26.15.0, npm 11.21.3, React and React DOM 19.3.1, TypeScript 7.0.2, Vite 8.4.2 |
    | Frontend types | @types/node 26.6.12, @types/react 19.3.3, @types/react-dom 19.3.0 |
    | Frontend tests | Vitest 5.1.2, React Testing Library 16.3.3, jsdom 31.2.0 |
    
    ### Agent tooling
    
    The developer fills in the tool, version, and model for each entry.
    
    | Entry | Tool | Version | Model |
    | --- | --- | --- | --- |
    | 1(builder) | Codex | 0.177.3 | GPT-6.2 Sol |
    | 2(reviewer) | Claude Code | 2.1.346 | Claude Opus 5.5 |
    ✓ • 0ms

## Activity

    $ git status --short --branch
    ## spec/booking-create...origin/spec/booking-create
    ✓ • 0ms

## Activity

    $ git pull --ff-only
    From https://github.com/nashorn74/verified-agentic-coding-sample
       baff443..cf4d932  spec/booking-create -> origin/spec/booking-create
    Updating baff443..cf4d932
    Fast-forward
     docs/prompts/P05-attempt-02.md            |   25 +
     docs/prompts/P05.md                       |   78 ++-
     evidence/booking-create/P06-attempt-02.md | 1072 +++++++++++++++++++++++++++++
     reviews/booking-create/spec-decisions.md  |   32 +
     reviews/booking-create/spec-round-2.md    |   81 +++
     5 files changed, 1263 insertions(+), 25 deletions(-)
     create mode 100644 docs/prompts/P05-attempt-02.md
     create mode 100644 evidence/booking-create/P06-attempt-02.md
     create mode 100644 reviews/booking-create/spec-round-2.md
    ✓ • 753ms

## Activity

    $ sed -n '/^#.*Round 2/,$p' reviews/booking-create/spec-decisions.md
    ## Round 2
    
    - Review: reviews/booking-create/spec-round-2.md
    - Reviewed commit: 14883ed (spec last changed in 38a9907)
    - Result: all 12 fix-now findings resolved. All nine OQ answers are in the
      spec. SPEC-009 and SPEC-010 caused no change. One new finding.
    
    ### SPEC-015: The revision removed the only setup that tests resource ordering
    
    - Validity: valid
    - Action: fix-now (documentation only)
    - Evidence: reviews/booking-create/spec-round-2.md. The draft example
      "Seed rooms in order Room B then Room A" was dropped when the screen
      example was rewritten for SPEC-011 and SPEC-014. The seeded IDs and names
      sort the same way, so an API that returns insertion or ID order passes
      every example.
    - Reason: The ordering rule at spec line 27 needs a check that can fail.
      The builder adds one API example whose insertion order, ID order and name
      order all differ, with a tie on name so the ID tie-break is tested too:
    
      | In a test database, insert resources `room-b` (Room B), `room-z` (Lobby), `room-a` (Room A), and `room-y` (Lobby) in that order. GET `/api/resources`. | `200` with resources in the order `room-y` (Lobby), `room-z` (Lobby), `room-a` (Room A), `room-b` (Room B): by name, then by ID for equal names. |
    
      No other spec text changes.
    - Verified by: Spec round 3 review.
    
    ### Stopping decision
    
    The spec review stops after round 3 if it confirms SPEC-015 resolved and
    finds nothing new. Round 3 checks only this change, so a further round
    would add cost without new information.
    ✓ • 0ms

## Activity

    $ cat reviews/booking-create/spec-round-2.md
    # Booking-create specification review, round 2 (verification)
    
    - Reviewed commit: `14883eda4b0f6319e99bab3dac7013d810e259e1` (branch `spec/booking-create`, pull request #2 "Spec: create a booking")
    - File under review: `docs/specs/booking-create.md`, last changed in `38a990754aa4ecf18572deb110a36775f2a30c61` ("docs(spec): resolve review round 1"). The diff checked is `dad73d1..14883ed` for that file. Line numbers below refer to the spec at the reviewed commit.
    - Inputs read: `reviews/booking-create/spec-decisions.md`, `docs/prompts/P05.md` (the restored version from `14883ed`), `docs/prompts/P05-attempt-02.md`, `reviews/booking-create/spec-round-1.md`
    - Role: reviewer
    - Agent: Claude Code (Claude Opus 5.5)
    - Evidence: [`evidence/booking-create/P06-attempt-02.md`](../../evidence/booking-create/P06-attempt-02.md)
    - Scope: This is a verification round. It checks the revision against the decisions. It does not reopen round 1 findings or the developer's decisions.
    - Basis: Mostly `inferred` (reading the spec against the decisions). Two checks were `executed`: a `grep` of the spec for leftover option wording, and a Python script that recomputes every offset, daylight-saving, boundary and overlap result in the new examples. Both are in the evidence file.
    
    ## Fix-now findings
    
    | ID | Result | Spec line that shows it |
    | --- | --- | --- |
    | SPEC-001 | resolved | `:84` runs each pair at least 50 times against real PostgreSQL with separate connections and a fresh empty resource per round. `:88` and `:76` require one `201`, one `409` and exactly one persisted booking in every round. `:92` requires the implementation PR to record the test failing with overlap protection removed. `:35` still leaves the mechanism to the implementation. (The P07 failing run can only be checked in the implementation PR.) |
    | SPEC-002 | resolved | `:89` (`10:00`–`11:00` with `11:00`–`12:00`) and `:90` (`10:00`–`11:00` with `13:00`–`14:00`) both expect two `201`s in every round, under the repetition rule at `:84`. |
    | SPEC-003 | resolved | `:35` limits the overlap definition to "two valid ranges". `:73` adds `10:30`–`10:30` and `10:45`–`10:30` against a `10:00`–`11:00` booking, both `422 invalid_time_range`. `:39` puts the range check before the overlap check. |
    | SPEC-004 | resolved | `:73` adds `11:00:00+01:00`/`10:00:00Z` → `422 invalid_time_range` and `11:00:00+01:00`/`10:30:00Z` → `201`. `:33` and `:50` state that the end and start are compared as instants. |
    | SPEC-005 | resolved | `:78` no longer depends on an option and checks that both columns are `timestamp with time zone` and hold `10:00Z`/`11:00Z`. `:11` defines the column type. |
    | SPEC-006 | resolved | `:31` rejects out-of-grammar, out-of-precision and out-of-range input "without correction or rounding". `:48`–`:49` now match it. |
    | SPEC-007 | resolved | `:43`–`:51` give each row one condition, with the check order at `:39`. `:100` adds `{"end_at":"2027-01-15T11:00:00Z"}` → `400 invalid_request`. |
    | SPEC-008 | resolved | `:58`–`:64` state one screen behavior and contain no option labels or OQ references. |
    | SPEC-011 | resolved | `:61` sets the list format to `YYYY-MM-DD HH:mm:ss`, removes the previous list in the same render before the new request, and ignores the first A response in A → B → A. `:105` and `:106` test these. |
    | SPEC-012 | resolved | `:80` adds the Europe/Berlin case: `01:30+01:00`–`03:30+02:00` is stored as `00:30Z`–`01:30Z`, `01:00Z`–`02:00Z` → `409`, `01:30Z`–`02:30Z` → `201`. |
    | SPEC-013 | resolved | `:31` replaces "RFC 3339" with the exact grammar. `:102` rejects lowercase `z`, `-00:00`, second `60`, `.001` fractional seconds and year `1999`. |
    | SPEC-014 | resolved | `:105` gives every booking an end time. `:110` uses `user-2` as the other caller. `:96` runs screen examples in Vitest with `fetch` stubbed and uses stubbed error responses for errors the form cannot produce. |
    
    I recomputed the instants in `:73`, `:78`, `:80` and `:104` with Python `datetime` and `zoneinfo`. All the expected results hold. 28 March 2027 is a Sunday, and Europe/Berlin moves from `+01:00` to `+02:00` at `01:00Z` that day (executed).
    
    ## Open-question answers
    
    | OQ | In the spec | Lines |
    | --- | --- | --- |
    | OQ-01 | yes | `:58` (`VITE_DEMO_USER_ID`, default `user-1`), `:13` (migration seeds Alice, Bob, Room A, Room B) |
    | OQ-02 | yes | `:19` (POST only, GETs ignore it), `:43`–`:45` (multiple headers, missing or blank, unknown with no trimming and case-sensitive comparison), `:101` |
    | OQ-03 | yes | `:19`, `:21`–`:25`, `:27` (sorted by name then ID, case-sensitive code point order), `:39` (envelope), `:46` (`404 resource_not_found`) |
    | OQ-04 | yes | `:27` (all bookings, ascending start, no user ID), `:61` (start and end only, earliest first) |
    | OQ-05 | yes | `:31` (wire grammar, rejections, range, no normalization), `:33` (UTC `Z` responses, whole seconds), `:61` (list format), `:62` (UTC label, minute inputs, `:00` and `Z`) |
    | OQ-06 | yes | `:33` (any positive duration, past bookings allowed, no requirement depends on the current time) |
    | OQ-07 | yes | `:39` (first failure only, order, unknown fields ignored), `:47`–`:49` (missing, null and non-string are `400`, empty string is `422`), `:62` (form order, both blank shows the Start message) |
    | OQ-08 | yes | `:58` (replaces the health view at `/`, `/api/health` stays), `:60` (nothing preselected), `:61` (clears Start and End on change), `:63` (`201` and `409` handling) |
    | OQ-09 | yes | `:64` (manual **Retry**, **Refresh bookings**, no automatic retry, **Book** disabled until the list loads) |
    
    The "Open questions" section is gone. A case-insensitive `grep` for `option`, `OQ-`, `open question`, `draft`, `candidate`, `under the` and `subject to` finds only `:108` ("under the default caller configuration"). That is not option wording (executed).
    
    ## Consistency and scope
    
    - REQ-01 to REQ-07 match the wording in `docs/prompts/P05.md` word for word (`:72`–`:78`).
    - Overlap prevention is still not prescribed (`:35`). The concurrency rule at `:84` sets test conditions, not a mechanism.
    - SPEC-009 caused no change. `:15` still says the header is a placeholder with no security. The only edit to that paragraph removes the OQ-01/OQ-02 pointer, which the OQ answers required.
    - SPEC-010 caused no change. The fixed 2027 dates stay. "No requirement depends on the current time" (`:33`) comes from the OQ-06 answer, which the SPEC-010 decision itself refers to.
    - Additions not named in a decision, all of which illustrate decided behavior and add no new requirement:
      - the user display name (`:9`, from OQ-01)
      - rejection of lowercase `t` and a missing offset (`:31`, `:102`, from OQ-05)
      - the `invalid_end_at` fractional-seconds case (`:102`)
      - the inclusive lower and exclusive upper range boundary examples (`:104`, from OQ-05)
      - the check-order example (`:101`, from OQ-07)
      - the duplicate-header example (`:103`, from OQ-02)
    - I found no contradiction between the revised parts. I checked these possible tensions and do not report them:
      - `:107` "Query resources with none seeded" against the migration seed at `:13`. Each example states its own fixture (`:68`), so the test can remove the seeded rows.
      - The fresh resource per round at `:84` with only two seeded resources. Test fixtures may insert resources, as `:105` already inserts bookings.
    
    ## New findings
    
    ### SPEC-015: The revision removed the only setup that tests resource ordering
    
    - Requirement: Resource ordering from the OQ-03 answer, "Resources sort by name, then ID, case-sensitive code point order" (`docs/specs/booking-create.md:27`)
    - Location: `docs/specs/booking-create.md:105`, with `:27`, `:13` and `:96`
    - Claim: The draft's ordering example began "Seed rooms in order Room B then Room A" and expected "The selector shows Room A then Room B". Because insertion order differed from name order, that example could fail an implementation that returns resources in insertion or ID order. The revision rewrote the example for SPEC-011 and SPEC-014 and dropped that setup. `:105` now only says "The selector shows Room A then Room B". The migration at `:13` seeds `room-a` (Room A) and `room-b` (Room B), whose IDs and names sort the same way, and `:96` runs screen examples with `fetch` stubbed. No example left in the spec gives the API resources whose name order differs from their insertion or ID order, so nothing tests the rule at `:27`. No decision asked for this setup to be removed.
    - Evidence: `git diff dad73d1 14883ed -- docs/specs/booking-create.md` shows the removed line beginning `| Seed rooms in order Room B then Room A.` and the added line `:105` beginning `| Insert Room A bookings`. No other line in the spec mentions resource order except `:27` and `:60` ("display the resources by name").
    - How to verify: Search the spec for a resource example whose name order differs from insertion or ID order, for example `grep -n "Room B then Room A" docs/specs/booking-create.md`. Nothing matches. Then picture a `GET /api/resources` that returns rows in insertion order. Every example still passes.
    - Severity: Low. The rule is stated, so a careful builder will still implement it. Only the acceptance check was lost.
    - Confidence: High
    - Basis: inferred
    
    ## Status
    
    1 new finding: SPEC-015 (Low). All fix-now findings resolved, and all OQ answers are in the spec.
    
    Status: all fix-now findings resolved, one new finding (SPEC-015, Low) remains.
    ✓ • 0ms

## Activity

    $ rg -n 'migration seeds|GET /api/resources|code point|API and screen acceptance examples|^\| Insert Room A bookings' docs/specs/booking-create.md
    13:A migration seeds users `user-1` (Alice) and `user-2` (Bob) and resources `room-a` (Room A) and `room-b` (Room B).
    23:| `GET /api/resources` | `200 OK` with `{"resources":[{"id":"room-a","name":"Room A"}]}`. An empty result is `{"resources":[]}`. |
    24:| `GET /api/resources/{resource_id}/bookings` | `200 OK` with `{"bookings":[{"id":"booking-1","resource_id":"room-a","start_at":"2027-01-15T10:00:00Z","end_at":"2027-01-15T11:00:00Z"}]}`. An existing resource with no bookings returns `{"bookings":[]}`. |
    27:The resource array sorts by name ascending and then ID ascending, using case-sensitive Unicode code point order. The booking array contains all bookings of the selected resource in ascending start-instant order. Booking responses omit the recorded user ID.
    94:## API and screen acceptance examples
    105:| Insert Room A bookings `14:00:05`–`15:00:06` and `10:00`–`11:00` in that order and a Room B booking `12:00`–`13:00`. Load the screen and select Room A, then Room B. | The selector shows Room A then Room B. Room A shows the `10:00:00`–`11:00:00` range before `14:00:05`–`15:00:06`, with the date on each timestamp. Room A's list is removed before the Room B request is sent. Room B shows only its `12:00:00`–`13:00:00` range, with dates. |
    ✓ • 0ms

## Activity

    $ git rev-parse HEAD
    cf4d932e620703f5532607595e699f2cf5480080
    ✓ • 0ms

## Activity

    $ rg --files evidence/booking-create -g 'P05*'
    evidence/booking-create/P05-attempt-02.md
    evidence/booking-create/P05.md
    ✓ • 0ms

## Activity

    $ python3 - <<'PY'
        from pathlib import Path
        import re
        import subprocess
        
        path = Path("docs/specs/booking-create.md")
        row = '| In a test database, insert resources `room-b` (Room B), `room-z` (Lobby), `room-a` (Room A), and `room-y` (Lobby) in that order. GET `/api/resources`. | `200` with resources in the order `room-y` (Lobby), `room-z` (Lobby), `room-a` (Room A), `room-b` (Room B): by name, then by ID for equal names. |'
        decisions = Path("reviews/booking-create/spec-decisions.md").read_text()
        assert f"  {row}\n" in decisions
        
        spec = path.read_text()
        assert "sorts by name ascending and then ID ascending" in spec
        setup, expected = row.split("GET `/api/resources`.", 1)
        resources = re.findall(r"`(room-[a-z])` \(([^)]+)\)", setup)
        order = re.findall(r"`(room-[a-z])` \(([^)]+)\)", expected)
        assert sorted(resources, key=lambda resource: (resource[1], resource[0])) == order
        
        anchor = "| Insert Room A bookings"
        assert spec.count(anchor) == 1 and row not in spec
        assert spec.index(anchor) > spec.index("## API and screen acceptance examples")
        updated = spec.replace(anchor, f"{row}\n{anchor}", 1)
        path.write_text(updated)
        base = subprocess.check_output(["git", "show", f"HEAD:{path}"], text=True)
        assert path.read_text().replace(f"{row}\n", "", 1) == base
        print("Verified exact SPEC-015 row, name/ID ordering, position, and no other spec edits.")
        PY
    Verified exact SPEC-015 row, name/ID ordering, position, and no other spec edits.
    ✓ • 0ms

## Activity

    $ git diff --check
    ✓ • 0ms

## Activity

    $ git add -- docs/specs/booking-create.md
    ✓ • 0ms

## Activity

    $ git diff --numstat
    ✓ • 0ms

## Activity

    $ git diff --cached --check
    ✓ • 0ms

## Activity

    $ git diff --cached --numstat
    1    0    docs/specs/booking-create.md
    ✓ • 0ms

## Activity

    $ git commit -m 'docs(spec): add a resource ordering example' -m $'Role: builder\nAgent: Codex (GPT-6)\nSpec: docs/specs/booking-create.md\nFinding: SPEC-015\nRecord: evidence/booking-create/P05-attempt-03.md'
    [spec/booking-create 9f058f3] docs(spec): add a resource ordering example
     1 file changed, 1 insertion(+)
    ✓ • 0ms

## Activity

    $ git rev-parse HEAD
    9f058f35df57927544228ba54cf6987acb49d203
    ✓ • 0ms

## Activity

    $ git diff --check HEAD^ HEAD
    ✓ • 0ms

## Activity

    $ git diff --numstat HEAD^ HEAD
    1    0    docs/specs/booking-create.md
    ✓ • 0ms

## Activity

    file changes: Completed · 1 changes
    Add: ~/Projects/verified-agentic-coding-sample/evidence/booking-create/P05-attempt-03.md
    # P05 attempt 3 run record
    
    | Field | Value |
    | --- | --- |
    | Prompt | P05, attempt 3 |
    | Role | builder |
    | Agent | Codex (GPT-6) |
    | Branch | `spec/booking-create` |
    | Base after pull | `cf4d932e620703f5532607595e699f2cf5480080` |
    | Specification commit | `9f058f35df57927544228ba54cf6987acb49d203` |
    | Finding | SPEC-015 |
    
    The exact example in the Round 2 decision agrees with the existing resource ordering rule. Removing the inserted row from the revised spec recovers the base spec exactly. The change is documentation only. No application tests ran.
    
    This record covers commands through verification of the specification commit. It predates the evidence commit and push. The evidence commit SHA is available through `git log -1 --format=%H -- evidence/booking-create/P05-attempt-03.md`. The pull request and session transcript capture the publication steps.
    
    ## Commands and output
    
    ~~~sh
    cat AGENTS.md docs/conventions.md
    ~~~
    
    Exit code 0.
    
    ~~~text
    # Project instructions
    
    This repository accompanies a book about verified agentic coding. One agent builds, a second agent reviews independently, and a human developer decides which review findings to act on.
    
    Follow the [repository conventions](docs/conventions.md) for pull requests, commits, reviews, decisions, and run evidence.
    
    Either tool can take either role. The prompt specifies the role for the session.
    
    ## Builder
    
    Implement exactly what the spec says and write tests for each requirement. List assumptions explicitly for the developer. Make small commits that follow the conventions and save run evidence for each prompt.
    
    ## Reviewer
    
    Never change application code or tests. Write only under `reviews/` and `evidence/`, report findings in the required format, and label findings `inferred` when based on reading alone or `executed` when you ran something to verify them.
    # Repository conventions
    
    ## Pull requests and history
    
    - Work reaches `main` only through pull requests. Open one pull request per reviewable unit, such as the starter project, a feature specification, or a feature implementation. Keep the review and the fixes it leads to in the same pull request so readers can see each finding and its fix together.
    - The developer opens, judges, and merges pull requests. This is a single-developer project with no separate approver. The developer signs off by committing `decisions.md` and merging the pull request.
    - Agents never merge a pull request.
    - Use a merge commit. Never squash, amend, rebase published commits, or force-push.
    
    ## Commits
    
    Use the commit types `chore`, `feat`, `test`, `fix`, `ci`, `docs`, `review`, `decision`, and `evidence`.
    
    End every commit message with these trailers:
    
    ```text
    Role: builder | reviewer | developer
    Agent: <tool and model, or "none" for human commits>
    ```
    
    Include `Spec:`, `Finding:`, and `Record:` trailers where they apply.
    
    ## Reviews
    
    - Each review targets one commit. Record its full SHA in the review file.
    - Save the reviewer's output unedited in `reviews/<unit>/round-<n>.md`. These files are the source of truth. A pull request comment may summarize and link to them, since comments do not appear in the Git history.
    - Finding IDs are unique across the repository and begin with the unit prefix, for example `STARTER-001`, `SPEC-001`, and `BOOKING-001`.
    - Each finding includes its ID, requirement, location (`file:line`), claim, evidence, how to verify, severity, confidence, and basis. Use `executed` when the reviewer ran something and `inferred` when the reviewer only read the code.
    
    ## Decisions
    
    The developer saves their judgment in `reviews/<unit>/decisions.md`. For each finding, record the finding ID, validity, action, evidence, reason, and who verified it. Record validity and action separately.
    
    | Field | Allowed values |
    | --- | --- |
    | Validity | `valid`, `invalid`, `inconclusive`, `out-of-scope` |
    | Action | `fix-now`, `defer`, `dismiss`, `investigate` |
    
    A valid finding can be deferred. Exclude out-of-scope findings from the count of wrong findings.
    
    ## Evidence
    
    - Save the commands run and their full output in the repository. Each tool keeps one continuing session for the project. Keep evidence per prompt by writing `evidence/<unit>/<prompt-id>.md` for every prompt, with the prompt ID, role, agent and model, base commit SHA, every command and its full output, and the resulting commit SHAs. If the prompt ran no commands, the record says so.
    - Never overwrite a record. If a prompt runs again for the same unit, add an attempt suffix, for example `P10-BOOKING-001-attempt-02.md`.
    - Agent-written records may be incomplete. When a pull request is finished, the developer separately exports the tool's own session transcript, removes secrets, and commits a copy to `evidence/<unit>/sessions/`. If anything was removed, the file says so. Where the records differ, the transcript is authoritative.
    - Save screenshots, when taken, in `evidence/<unit>/screenshots/`.
    
    ## Safety
    
    Keep secrets and personal data out of the repository. Configuration comes from environment variables documented in an `.env.example` file.
    
    ## Versions
    
    ### Dependency versions
    
    The versions below were verified in the starter containers. The full Python package set is pinned in `backend/requirements.txt`, and the frontend packages are locked in `frontend/package-lock.json`. `compose.yaml` pins the PostgreSQL image by digest. `backend/Dockerfile` and `frontend/Dockerfile` pin the Python and Node base images by digest.
    
    | Area | Installed versions |
    | --- | --- |
    | Backend runtime | Python 3.15.2, pip 26.2.2 |
    | Backend packages | FastAPI 0.168.0, SQLAlchemy 2.1.10, Alembic 1.20.1, Psycopg and psycopg-binary 3.3.10, Uvicorn 0.56.0 |
    | Backend tests | pytest 9.2.0, HTTPX2 2.18.1 |
    | Database | PostgreSQL 19.0 |
    | Frontend runtime and build | Node.js 26.15.0, npm 11.21.3, React and React DOM 19.3.1, TypeScript 7.0.2, Vite 8.4.2 |
    | Frontend types | @types/node 26.6.12, @types/react 19.3.3, @types/react-dom 19.3.0 |
    | Frontend tests | Vitest 5.1.2, React Testing Library 16.3.3, jsdom 31.2.0 |
    
    ### Agent tooling
    
    The developer fills in the tool, version, and model for each entry.
    
    | Entry | Tool | Version | Model |
    | --- | --- | --- | --- |
    | 1(builder) | Codex | 0.177.3 | GPT-6.2 Sol |
    | 2(reviewer) | Claude Code | 2.1.346 | Claude Opus 5.5 |
    ~~~
    
    ~~~sh
    git status --short --branch
    ~~~
    
    Exit code 0.
    
    ~~~text
    ## spec/booking-create...origin/spec/booking-create
    ~~~
    
    ~~~sh
    git pull --ff-only
    ~~~
    
    Exit code 0.
    
    ~~~text
    From https://github.com/nashorn74/verified-agentic-coding-sample
       baff443..cf4d932  spec/booking-create -> origin/spec/booking-create
    Updating baff443..cf4d932
    Fast-forward
     docs/prompts/P05-attempt-02.md            |   25 +
     docs/prompts/P05.md                       |   78 ++-
     evidence/booking-create/P06-attempt-02.md | 1072 +++++++++++++++++++++++++++++
     reviews/booking-create/spec-decisions.md  |   32 +
     reviews/booking-create/spec-round-2.md    |   81 +++
     5 files changed, 1263 insertions(+), 25 deletions(-)
     create mode 100644 docs/prompts/P05-attempt-02.md
     create mode 100644 evidence/booking-create/P06-attempt-02.md
     create mode 100644 reviews/booking-create/spec-round-2.md
    ~~~
    
    ~~~sh
    sed -n '/^#.*Round 2/,$p' reviews/booking-create/spec-decisions.md
    ~~~
    
    Exit code 0.
    
    ~~~text
    ## Round 2
    
    - Review: reviews/booking-create/spec-round-2.md
    - Reviewed commit: 14883ed (spec last changed in 38a9907)
    - Result: all 12 fix-now findings resolved. All nine OQ answers are in the
      spec. SPEC-009 and SPEC-010 caused no change. One new finding.
    
    ### SPEC-015: The revision removed the only setup that tests resource ordering
    
    - Validity: valid
    - Action: fix-now (documentation only)
    - Evidence: reviews/booking-create/spec-round-2.md. The draft example
      "Seed rooms in order Room B then Room A" was dropped when the screen
      example was rewritten for SPEC-011 and SPEC-014. The seeded IDs and names
      sort the same way, so an API that returns insertion or ID order passes
      every example.
    - Reason: The ordering rule at spec line 27 needs a check that can fail.
      The builder adds one API example whose insertion order, ID order and name
      order all differ, with a tie on name so the ID tie-break is tested too:
    
      | In a test database, insert resources `room-b` (Room B), `room-z` (Lobby), `room-a` (Room A), and `room-y` (Lobby) in that order. GET `/api/resources`. | `200` with resources in the order `room-y` (Lobby), `room-z` (Lobby), `room-a` (Room A), `room-b` (Room B): by name, then by ID for equal names. |
    
      No other spec text changes.
    - Verified by: Spec round 3 review.
    
    ### Stopping decision
    
    The spec review stops after round 3 if it confirms SPEC-015 resolved and
    finds nothing new. Round 3 checks only this change, so a further round
    would add cost without new information.
    ~~~
    
    ~~~sh
    cat reviews/booking-create/spec-round-2.md
    ~~~
    
    Exit code 0.
    
    ~~~text
    # Booking-create specification review, round 2 (verification)
    
    - Reviewed commit: `14883eda4b0f6319e99bab3dac7013d810e259e1` (branch `spec/booking-create`, pull request #2 "Spec: create a booking")
    - File under review: `docs/specs/booking-create.md`, last changed in `38a990754aa4ecf18572deb110a36775f2a30c61` ("docs(spec): resolve review round 1"). The diff checked is `dad73d1..14883ed` for that file. Line numbers below refer to the spec at the reviewed commit.
    - Inputs read: `reviews/booking-create/spec-decisions.md`, `docs/prompts/P05.md` (the restored version from `14883ed`), `docs/prompts/P05-attempt-02.md`, `reviews/booking-create/spec-round-1.md`
    - Role: reviewer
    - Agent: Claude Code (Claude Opus 5.5)
    - Evidence: [`evidence/booking-create/P06-attempt-02.md`](../../evidence/booking-create/P06-attempt-02.md)
    - Scope: This is a verification round. It checks the revision against the decisions. It does not reopen round 1 findings or the developer's decisions.
    - Basis: Mostly `inferred` (reading the spec against the decisions). Two checks were `executed`: a `grep` of the spec for leftover option wording, and a Python script that recomputes every offset, daylight-saving, boundary and overlap result in the new examples. Both are in the evidence file.
    
    ## Fix-now findings
    
    | ID | Result | Spec line that shows it |
    | --- | --- | --- |
    | SPEC-001 | resolved | `:84` runs each pair at least 50 times against real PostgreSQL with separate connections and a fresh empty resource per round. `:88` and `:76` require one `201`, one `409` and exactly one persisted booking in every round. `:92` requires the implementation PR to record the test failing with overlap protection removed. `:35` still leaves the mechanism to the implementation. (The P07 failing run can only be checked in the implementation PR.) |
    | SPEC-002 | resolved | `:89` (`10:00`–`11:00` with `11:00`–`12:00`) and `:90` (`10:00`–`11:00` with `13:00`–`14:00`) both expect two `201`s in every round, under the repetition rule at `:84`. |
    | SPEC-003 | resolved | `:35` limits the overlap definition to "two valid ranges". `:73` adds `10:30`–`10:30` and `10:45`–`10:30` against a `10:00`–`11:00` booking, both `422 invalid_time_range`. `:39` puts the range check before the overlap check. |
    | SPEC-004 | resolved | `:73` adds `11:00:00+01:00`/`10:00:00Z` → `422 invalid_time_range` and `11:00:00+01:00`/`10:30:00Z` → `201`. `:33` and `:50` state that the end and start are compared as instants. |
    | SPEC-005 | resolved | `:78` no longer depends on an option and checks that both columns are `timestamp with time zone` and hold `10:00Z`/`11:00Z`. `:11` defines the column type. |
    | SPEC-006 | resolved | `:31` rejects out-of-grammar, out-of-precision and out-of-range input "without correction or rounding". `:48`–`:49` now match it. |
    | SPEC-007 | resolved | `:43`–`:51` give each row one condition, with the check order at `:39`. `:100` adds `{"end_at":"2027-01-15T11:00:00Z"}` → `400 invalid_request`. |
    | SPEC-008 | resolved | `:58`–`:64` state one screen behavior and contain no option labels or OQ references. |
    | SPEC-011 | resolved | `:61` sets the list format to `YYYY-MM-DD HH:mm:ss`, removes the previous list in the same render before the new request, and ignores the first A response in A → B → A. `:105` and `:106` test these. |
    | SPEC-012 | resolved | `:80` adds the Europe/Berlin case: `01:30+01:00`–`03:30+02:00` is stored as `00:30Z`–`01:30Z`, `01:00Z`–`02:00Z` → `409`, `01:30Z`–`02:30Z` → `201`. |
    | SPEC-013 | resolved | `:31` replaces "RFC 3339" with the exact grammar. `:102` rejects lowercase `z`, `-00:00`, second `60`, `.001` fractional seconds and year `1999`. |
    | SPEC-014 | resolved | `:105` gives every booking an end time. `:110` uses `user-2` as the other caller. `:96` runs screen examples in Vitest with `fetch` stubbed and uses stubbed error responses for errors the form cannot produce. |
    
    I recomputed the instants in `:73`, `:78`, `:80` and `:104` with Python `datetime` and `zoneinfo`. All the expected results hold. 28 March 2027 is a Sunday, and Europe/Berlin moves from `+01:00` to `+02:00` at `01:00Z` that day (executed).
    
    ## Open-question answers
    
    | OQ | In the spec | Lines |
    | --- | --- | --- |
    | OQ-01 | yes | `:58` (`VITE_DEMO_USER_ID`, default `user-1`), `:13` (migration seeds Alice, Bob, Room A, Room B) |
    | OQ-02 | yes | `:19` (POST only, GETs ignore it), `:43`–`:45` (multiple headers, missing or blank, unknown with no trimming and case-sensitive comparison), `:101` |
    | OQ-03 | yes | `:19`, `:21`–`:25`, `:27` (sorted by name then ID, case-sensitive code point order), `:39` (envelope), `:46` (`404 resource_not_found`) |
    | OQ-04 | yes | `:27` (all bookings, ascending start, no user ID), `:61` (start and end only, earliest first) |
    | OQ-05 | yes | `:31` (wire grammar, rejections, range, no normalization), `:33` (UTC `Z` responses, whole seconds), `:61` (list format), `:62` (UTC label, minute inputs, `:00` and `Z`) |
    | OQ-06 | yes | `:33` (any positive duration, past bookings allowed, no requirement depends on the current time) |
    | OQ-07 | yes | `:39` (first failure only, order, unknown fields ignored), `:47`–`:49` (missing, null and non-string are `400`, empty string is `422`), `:62` (form order, both blank shows the Start message) |
    | OQ-08 | yes | `:58` (replaces the health view at `/`, `/api/health` stays), `:60` (nothing preselected), `:61` (clears Start and End on change), `:63` (`201` and `409` handling) |
    | OQ-09 | yes | `:64` (manual **Retry**, **Refresh bookings**, no automatic retry, **Book** disabled until the list loads) |
    
    The "Open questions" section is gone. A case-insensitive `grep` for `option`, `OQ-`, `open question`, `draft`, `candidate`, `under the` and `subject to` finds only `:108` ("under the default caller configuration"). That is not option wording (executed).
    
    ## Consistency and scope
    
    - REQ-01 to REQ-07 match the wording in `docs/prompts/P05.md` word for word (`:72`–`:78`).
    - Overlap prevention is still not prescribed (`:35`). The concurrency rule at `:84` sets test conditions, not a mechanism.
    - SPEC-009 caused no change. `:15` still says the header is a placeholder with no security. The only edit to that paragraph removes the OQ-01/OQ-02 pointer, which the OQ answers required.
    - SPEC-010 caused no change. The fixed 2027 dates stay. "No requirement depends on the current time" (`:33`) comes from the OQ-06 answer, which the SPEC-010 decision itself refers to.
    - Additions not named in a decision, all of which illustrate decided behavior and add no new requirement:
      - the user display name (`:9`, from OQ-01)
      - rejection of lowercase `t` and a missing offset (`:31`, `:102`, from OQ-05)
      - the `invalid_end_at` fractional-seconds case (`:102`)
      - the inclusive lower and exclusive upper range boundary examples (`:104`, from OQ-05)
      - the check-order example (`:101`, from OQ-07)
      - the duplicate-header example (`:103`, from OQ-02)
    - I found no contradiction between the revised parts. I checked these possible tensions and do not report them:
      - `:107` "Query resources with none seeded" against the migration seed at `:13`. Each example states its own fixture (`:68`), so the test can remove the seeded rows.
      - The fresh resource per round at `:84` with only two seeded resources. Test fixtures may insert resources, as `:105` already inserts bookings.
    
    ## New findings
    
    ### SPEC-015: The revision removed the only setup that tests resource ordering
    
    - Requirement: Resource ordering from the OQ-03 answer, "Resources sort by name, then ID, case-sensitive code point order" (`docs/specs/booking-create.md:27`)
    - Location: `docs/specs/booking-create.md:105`, with `:27`, `:13` and `:96`
    - Claim: The draft's ordering example began "Seed rooms in order Room B then Room A" and expected "The selector shows Room A then Room B". Because insertion order differed from name order, that example could fail an implementation that returns resources in insertion or ID order. The revision rewrote the example for SPEC-011 and SPEC-014 and dropped that setup. `:105` now only says "The selector shows Room A then Room B". The migration at `:13` seeds `room-a` (Room A) and `room-b` (Room B), whose IDs and names sort the same way, and `:96` runs screen examples with `fetch` stubbed. No example left in the spec gives the API resources whose name order differs from their insertion or ID order, so nothing tests the rule at `:27`. No decision asked for this setup to be removed.
    - Evidence: `git diff dad73d1 14883ed -- docs/specs/booking-create.md` shows the removed line beginning `| Seed rooms in order Room B then Room A.` and the added line `:105` beginning `| Insert Room A bookings`. No other line in the spec mentions resource order except `:27` and `:60` ("display the resources by name").
    - How to verify: Search the spec for a resource example whose name order differs from insertion or ID order, for example `grep -n "Room B then Room A" docs/specs/booking-create.md`. Nothing matches. Then picture a `GET /api/resources` that returns rows in insertion order. Every example still passes.
    - Severity: Low. The rule is stated, so a careful builder will still implement it. Only the acceptance check was lost.
    - Confidence: High
    - Basis: inferred
    
    ## Status
    
    1 new finding: SPEC-015 (Low). All fix-now findings resolved, and all OQ answers are in the spec.
    
    Status: all fix-now findings resolved, one new finding (SPEC-015, Low) remains.
    ~~~
    
    ~~~sh
    rg -n 'migration seeds|GET /api/resources|code point|API and screen acceptance examples|^\| Insert Room A bookings' docs/specs/booking-create.md
    ~~~
    
    Exit code 0.
    
    ~~~text
    13:A migration seeds users `user-1` (Alice) and `user-2` (Bob) and resources `room-a` (Room A) and `room-b` (Room B).
    23:| `GET /api/resources` | `200 OK` with `{"resources":[{"id":"room-a","name":"Room A"}]}`. An empty result is `{"resources":[]}`. |
    24:| `GET /api/resources/{resource_id}/bookings` | `200 OK` with `{"bookings":[{"id":"booking-1","resource_id":"room-a","start_at":"2027-01-15T10:00:00Z","end_at":"2027-01-15T11:00:00Z"}]}`. An existing resource with no bookings returns `{"bookings":[]}`. |
    27:The resource array sorts by name ascending and then ID ascending, using case-sensitive Unicode code point order. The booking array contains all bookings of the selected resource in ascending start-instant order. Booking responses omit the recorded user ID.
    94:## API and screen acceptance examples
    105:| Insert Room A bookings `14:00:05`–`15:00:06` and `10:00`–`11:00` in that order and a Room B booking `12:00`–`13:00`. Load the screen and select Room A, then Room B. | The selector shows Room A then Room B. Room A shows the `10:00:00`–`11:00:00` range before `14:00:05`–`15:00:06`, with the date on each timestamp. Room A's list is removed before the Room B request is sent. Room B shows only its `12:00:00`–`13:00:00` range, with dates. |
    ~~~
    
    ~~~sh
    git rev-parse HEAD
    ~~~
    
    Exit code 0.
    
    ~~~text
    cf4d932e620703f5532607595e699f2cf5480080
    ~~~
    
    ~~~sh
    rg --files evidence/booking-create -g 'P05*'
    ~~~
    
    Exit code 0.
    
    ~~~text
    evidence/booking-create/P05-attempt-02.md
    evidence/booking-create/P05.md
    ~~~
    
    ~~~sh
    python3 - <<'PY'
    from pathlib import Path
    import re
    import subprocess
    
    path = Path("docs/specs/booking-create.md")
    row = '| In a test database, insert resources `room-b` (Room B), `room-z` (Lobby), `room-a` (Room A), and `room-y` (Lobby) in that order. GET `/api/resources`. | `200` with resources in the order `room-y` (Lobby), `room-z` (Lobby), `room-a` (Room A), `room-b` (Room B): by name, then by ID for equal names. |'
    decisions = Path("reviews/booking-create/spec-decisions.md").read_text()
    assert f"  {row}\n" in decisions
    
    spec = path.read_text()
    assert "sorts by name ascending and then ID ascending" in spec
    setup, expected = row.split("GET `/api/resources`.", 1)
    resources = re.findall(r"`(room-[a-z])` \(([^)]+)\)", setup)
    order = re.findall(r"`(room-[a-z])` \(([^)]+)\)", expected)
    assert sorted(resources, key=lambda resource: (resource[1], resource[0])) == order
    
    anchor = "| Insert Room A bookings"
    assert spec.count(anchor) == 1 and row not in spec
    assert spec.index(anchor) > spec.index("## API and screen acceptance examples")
    updated = spec.replace(anchor, f"{row}\n{anchor}", 1)
    path.write_text(updated)
    base = subprocess.check_output(["git", "show", f"HEAD:{path}"], text=True)
    assert path.read_text().replace(f"{row}\n", "", 1) == base
    print("Verified exact SPEC-015 row, name/ID ordering, position, and no other spec edits.")
    PY
    ~~~
    
    Exit code 0.
    
    ~~~text
    Verified exact SPEC-015 row, name/ID ordering, position, and no other spec edits.
    ~~~
    
    ~~~sh
    git diff --check
    ~~~
    
    Exit code 0.
    
    No output.
    
    ~~~sh
    git diff --numstat
    ~~~
    
    Exit code 0.
    
    No output.
    
    ~~~sh
    git add -- docs/specs/booking-create.md
    ~~~
    
    Exit code 0.
    
    No output.
    
    ~~~sh
    git diff --cached --check
    ~~~
    
    Exit code 0.
    
    No output.
    
    ~~~sh
    git diff --cached --numstat
    ~~~
    
    Exit code 0.
    
    ~~~text
    1	0	docs/specs/booking-create.md
    ~~~
    
    ~~~sh
    git commit -m 'docs(spec): add a resource ordering example' -m $'Role: builder\nAgent: Codex (GPT-6)\nSpec: docs/specs/booking-create.md\nFinding: SPEC-015\nRecord: evidence/booking-create/P05-attempt-03.md'
    ~~~
    
    Exit code 0.
    
    ~~~text
    [spec/booking-create 9f058f3] docs(spec): add a resource ordering example
     1 file changed, 1 insertion(+)
    ~~~
    
    ~~~sh
    git rev-parse HEAD
    ~~~
    
    Exit code 0.
    
    ~~~text
    9f058f35df57927544228ba54cf6987acb49d203
    ~~~
    
    ~~~sh
    git diff --check HEAD^ HEAD
    ~~~
    
    Exit code 0.
    
    No output.
    
    ~~~sh
    git diff --numstat HEAD^ HEAD
    ~~~
    
    Exit code 0.
    
    ~~~text
    1	0	docs/specs/booking-create.md
    ~~~

## Activity

    $ git add -- evidence/booking-create/P05-attempt-03.md
    ✓ • 0ms

## Activity

    $ git diff --cached --check
    ✓ • 0ms

## Activity

    $ git commit -m 'evidence(booking): P05 attempt 3 run record' -m $'Role: builder\nAgent: Codex (GPT-6)\nSpec: docs/specs/booking-create.md\nRecord: evidence/booking-create/P05-attempt-03.md'
    [spec/booking-create 7f56c8b] evidence(booking): P05 attempt 3 run record
     1 file changed, 429 insertions(+)
     create mode 100644 evidence/booking-create/P05-attempt-03.md
    ✓ • 0ms

## Activity

    $ git push origin spec/booking-create
    To https://github.com/nashorn74/verified-agentic-coding-sample.git
       cf4d932..7f56c8b  spec/booking-create -> spec/booking-create
    ✓ • 2.03s

## Activity

    $ git diff --check cf4d932..HEAD
    ✓ • 0ms

## Activity

    $ git diff --numstat cf4d932..HEAD
    1    0    docs/specs/booking-create.md
    429    0    evidence/booking-create/P05-attempt-03.md
    ✓ • 0ms

## Activity

    $ git status --short --branch
    ## spec/booking-create...origin/spec/booking-create
    ✓ • 0ms

## Activity

    $ gh pr view 2 --repo nashorn74/verified-agentic-coding-sample --json url,state,headRefOid
    {"headRefOid":"7f56c8bbc20ffea964dee7eef9618cc3aaeb4d44","state":"OPEN","url":"https://github.com/nashorn74/verified-agentic-coding-sample/pull/2"}
    ✓ • 383ms

## Assistant

Fixed SPEC-015 by adding the exact [resource-ordering example](~/Projects/verified-agentic-coding-sample/docs/specs/booking-create.md:105) above the “Insert Room A bookings” row. It matches the existing sort rule and is the only spec change.

Pushed the spec commit `9f058f3` and the [attempt 3 run record](~/Projects/verified-agentic-coding-sample/evidence/booking-create/P05-attempt-03.md) in `7f56c8b` to [PR #2](https://github.com/nashorn74/verified-agentic-coding-sample/pull/2). Earlier records were preserved. `git diff --check` passed, the working tree is clean, and the PR remains open.

## User

P05 (booking-create), attempt 4

Role for this session: builder. Re-read AGENTS.md and docs/conventions.md.
Stay on the branch spec/booking-create and pull it first.

The Round 3 section of reviews/booking-create/spec-decisions.md records my
judgment of SPEC-016 from reviews/booking-create/spec-round-3.md. Fix only
SPEC-016.

In docs/specs/booking-create.md, in the first cell of the row that begins
"| In a test database, insert resources", replace
"In a test database, insert resources" with
"In a test database with no resources, insert resources".
Change nothing else in the spec.

Commit as "docs(spec): start the ordering example with no resources",
Role: builder, with a Finding: SPEC-016 trailer. Write this session's record
to evidence/booking-create/P05-attempt-04.md and commit it as
"evidence(booking): P05 attempt 4 run record". Do not overwrite the earlier
P05 records. Push to the pull request. Do not merge.

## Assistant

I’ll pull the PR branch after rereading the repository instructions, then verify that the spec diff contains only the requested wording change.

## Activity

    $ git status --short --branch
    ## spec/booking-create...origin/spec/booking-create
    ✓ • 0ms

## Activity

    $ cat AGENTS.md docs/conventions.md
    # Project instructions
    
    This repository accompanies a book about verified agentic coding. One agent builds, a second agent reviews independently, and a human developer decides which review findings to act on.
    
    Follow the [repository conventions](docs/conventions.md) for pull requests, commits, reviews, decisions, and run evidence.
    
    Either tool can take either role. The prompt specifies the role for the session.
    
    ## Builder
    
    Implement exactly what the spec says and write tests for each requirement. List assumptions explicitly for the developer. Make small commits that follow the conventions and save run evidence for each prompt.
    
    ## Reviewer
    
    Never change application code or tests. Write only under `reviews/` and `evidence/`, report findings in the required format, and label findings `inferred` when based on reading alone or `executed` when you ran something to verify them.
    # Repository conventions
    
    ## Pull requests and history
    
    - Work reaches `main` only through pull requests. Open one pull request per reviewable unit, such as the starter project, a feature specification, or a feature implementation. Keep the review and the fixes it leads to in the same pull request so readers can see each finding and its fix together.
    - The developer opens, judges, and merges pull requests. This is a single-developer project with no separate approver. The developer signs off by committing `decisions.md` and merging the pull request.
    - Agents never merge a pull request.
    - Use a merge commit. Never squash, amend, rebase published commits, or force-push.
    
    ## Commits
    
    Use the commit types `chore`, `feat`, `test`, `fix`, `ci`, `docs`, `review`, `decision`, and `evidence`.
    
    End every commit message with these trailers:
    
    ```text
    Role: builder | reviewer | developer
    Agent: <tool and model, or "none" for human commits>
    ```
    
    Include `Spec:`, `Finding:`, and `Record:` trailers where they apply.
    
    ## Reviews
    
    - Each review targets one commit. Record its full SHA in the review file.
    - Save the reviewer's output unedited in `reviews/<unit>/round-<n>.md`. These files are the source of truth. A pull request comment may summarize and link to them, since comments do not appear in the Git history.
    - Finding IDs are unique across the repository and begin with the unit prefix, for example `STARTER-001`, `SPEC-001`, and `BOOKING-001`.
    - Each finding includes its ID, requirement, location (`file:line`), claim, evidence, how to verify, severity, confidence, and basis. Use `executed` when the reviewer ran something and `inferred` when the reviewer only read the code.
    
    ## Decisions
    
    The developer saves their judgment in `reviews/<unit>/decisions.md`. For each finding, record the finding ID, validity, action, evidence, reason, and who verified it. Record validity and action separately.
    
    | Field | Allowed values |
    | --- | --- |
    | Validity | `valid`, `invalid`, `inconclusive`, `out-of-scope` |
    | Action | `fix-now`, `defer`, `dismiss`, `investigate` |
    
    A valid finding can be deferred. Exclude out-of-scope findings from the count of wrong findings.
    
    ## Evidence
    
    - Save the commands run and their full output in the repository. Each tool keeps one continuing session for the project. Keep evidence per prompt by writing `evidence/<unit>/<prompt-id>.md` for every prompt, with the prompt ID, role, agent and model, base commit SHA, every command and its full output, and the resulting commit SHAs. If the prompt ran no commands, the record says so.
    - Never overwrite a record. If a prompt runs again for the same unit, add an attempt suffix, for example `P10-BOOKING-001-attempt-02.md`.
    - Agent-written records may be incomplete. When a pull request is finished, the developer separately exports the tool's own session transcript, removes secrets, and commits a copy to `evidence/<unit>/sessions/`. If anything was removed, the file says so. Where the records differ, the transcript is authoritative.
    - Save screenshots, when taken, in `evidence/<unit>/screenshots/`.
    
    ## Safety
    
    Keep secrets and personal data out of the repository. Configuration comes from environment variables documented in an `.env.example` file.
    
    ## Versions
    
    ### Dependency versions
    
    The versions below were verified in the starter containers. The full Python package set is pinned in `backend/requirements.txt`, and the frontend packages are locked in `frontend/package-lock.json`. `compose.yaml` pins the PostgreSQL image by digest. `backend/Dockerfile` and `frontend/Dockerfile` pin the Python and Node base images by digest.
    
    | Area | Installed versions |
    | --- | --- |
    | Backend runtime | Python 3.15.2, pip 26.2.2 |
    | Backend packages | FastAPI 0.168.0, SQLAlchemy 2.1.10, Alembic 1.20.1, Psycopg and psycopg-binary 3.3.10, Uvicorn 0.56.0 |
    | Backend tests | pytest 9.2.0, HTTPX2 2.18.1 |
    | Database | PostgreSQL 19.0 |
    | Frontend runtime and build | Node.js 26.15.0, npm 11.21.3, React and React DOM 19.3.1, TypeScript 7.0.2, Vite 8.4.2 |
    | Frontend types | @types/node 26.6.12, @types/react 19.3.3, @types/react-dom 19.3.0 |
    | Frontend tests | Vitest 5.1.2, React Testing Library 16.3.3, jsdom 31.2.0 |
    
    ### Agent tooling
    
    The developer fills in the tool, version, and model for each entry.
    
    | Entry | Tool | Version | Model |
    | --- | --- | --- | --- |
    | 1(builder) | Codex | 0.177.3 | GPT-6.2 Sol |
    | 2(reviewer) | Claude Code | 2.1.346 | Claude Opus 5.5 |
    ✓ • 0ms

## Activity

    $ git pull --ff-only
    From https://github.com/nashorn74/verified-agentic-coding-sample
       7f56c8b..193a904  spec/booking-create -> origin/spec/booking-create
    Updating 7f56c8b..193a904
    Fast-forward
     evidence/booking-create/P06-attempt-03.md | 340 ++++++++++++++++++++++++++++++
     reviews/booking-create/spec-decisions.md  |  34 +++
     reviews/booking-create/spec-round-3.md    |  69 ++++++
     3 files changed, 443 insertions(+)
     create mode 100644 evidence/booking-create/P06-attempt-03.md
     create mode 100644 reviews/booking-create/spec-round-3.md
    ✓ • 589ms

## Activity

    $ sed -n '/^## Round 3/,$p' reviews/booking-create/spec-decisions.md
    ## Round 3
    
    - Review: reviews/booking-create/spec-round-3.md
    - Reviewed commit: 7f56c8b
    - Result: SPEC-015 resolved. The new row matches the decision text, and it
      fails an API that returns insertion order, ID order, or name order
      without the ID tie-break. One new finding.
    
    ### SPEC-016: The ordering example inserts resources that already exist
    
    - Validity: valid
    - Action: fix-now (documentation only)
    - Evidence: reviews/booking-create/spec-round-3.md. The row added for
      SPEC-015 inserts `room-b` and `room-a`, but the API fixture (spec line
      68) and the migration (spec line 13) already provide them. Inserting them
      again would fail on a duplicate ID.
    - Reason: The fixture wording in the SPEC-015 decision, which I wrote, was
      incomplete. The fix states that this example starts with no resources:
      in the row's first cell, replace "In a test database, insert resources"
      with "In a test database with no resources, insert resources". Nothing
      else changes.
    - Verified by: Spec round 4 review, which is also the reviewer's approval
      for merge.
    
    ### Stopping decision
    
    Round 4 is a confirmation round. It checks only the SPEC-016 change and
    gives the reviewer's approval for merge. It reports a new finding only if
    this exact change introduced one. The pull request is merged only after
    the reviewer's round 4 comment says "Approved for merge".
    
    The case-sensitivity gap that round 3 noted outside its findings existed
    before this change and is not acted on.
    ✓ • 0ms

## Activity

    $ git rev-parse HEAD
    193a904a8ac3f35457852239f219cd423c8c14c4
    ✓ • 0ms

## Activity

    $ cat reviews/booking-create/spec-round-3.md
    # Booking-create specification review, round 3 (verification)
    
    - Reviewed commit: `7f56c8bbc20ffea964dee7eef9618cc3aaeb4d44` (branch `spec/booking-create`, pull request "Spec: create a booking")
    - Range checked: `7d7fafc..7f56c8b`. Line numbers below refer to `docs/specs/booking-create.md` at the reviewed commit.
    - Inputs read: `reviews/booking-create/spec-decisions.md` (Round 2 section), the spec diff in the range, and spec lines 9–27, 68 and 92–112 for context.
    - Role: reviewer
    - Agent: Claude Code (Claude Opus 5.5)
    - Evidence: [`evidence/booking-create/P06-attempt-03.md`](../../evidence/booking-create/P06-attempt-03.md)
    - Scope: This round checks only the SPEC-015 change. It does not reopen SPEC-001 to SPEC-014 or any decision.
    - Basis: The commit-range, diff, exact-text and ordering checks were `executed` (`git` and a Python script run with `python3 -I`, both in the evidence file). SPEC-016 is `inferred`, from reading lines 13, 68 and 105 together.
    
    ## Commits in the range
    
    | Commit | Role | Subject | Files |
    | --- | --- | --- | --- |
    | `cf4d932` | developer | decision(spec): resolve spec review round 2 | `reviews/booking-create/spec-decisions.md` (+32) |
    | `9f058f3` | builder | docs(spec): add a resource ordering example (`Finding: SPEC-015`) | `docs/specs/booking-create.md` (+1) |
    | `7f56c8b` | builder | evidence(booking): P05 attempt 3 run record | `evidence/booking-create/P05-attempt-03.md` (new, +429) |
    
    The builder's two commits change only `docs/specs/booking-create.md` and add `evidence/booking-create/P05-attempt-03.md`. The only other commit is the developer's decision commit `cf4d932`, which is expected. Both builder commits carry `Role: builder`.
    
    ## SPEC-015: resolved
    
    **Diff.** `git diff --numstat 7d7fafc..7f56c8b -- docs/specs/booking-create.md` gives `1 0`: one line added, none removed. That line is the only `+` or `-` content line in the zero-context diff. No other spec text changed.
    
    **Text and placement.** The added line at `:105` is byte-identical to the row in the SPEC-015 decision, once the decision's two-space list indent is removed. The next line, `:106`, is the only line in the spec that begins `| Insert Room A bookings`. The new row is directly above it.
    
    **Expected order under the rule at `:27`** (name ascending, then ID ascending, case-sensitive Unicode code point order):
    
    | Comparison | First differing position | Result |
    | --- | --- | --- |
    | `Lobby` vs `Room A` | index 0: `L` U+004C < `R` U+0052 | `Lobby` first |
    | `Lobby` vs `Room B` | index 0: `L` U+004C < `R` U+0052 | `Lobby` first |
    | `Room A` vs `Room B` | index 5: `A` U+0041 < `B` U+0042 | `Room A` before `Room B` |
    | `Lobby` = `Lobby` (tie), so compare IDs `room-y` vs `room-z` | index 5: `y` U+0079 < `z` U+007A | `room-y` before `room-z` |
    
    Result: `room-y` (Lobby), `room-z` (Lobby), `room-a` (Room A), `room-b` (Room B). This matches `:105` (executed).
    
    **The example can fail incorrect orderings.** The expected order is `room-y, room-z, room-a, room-b`.
    
    | Implementation | Order it returns | Fails the example |
    | --- | --- | --- |
    | Insertion order | `room-b, room-z, room-a, room-y` | yes |
    | ID order | `room-a, room-b, room-y, room-z` | yes |
    | Name only, ties left in insertion order | `room-z, room-y, room-a, room-b` | yes (tests the ID tie-break) |
    | Name ascending, then ID descending | `room-z, room-y, room-a, room-b` | yes |
    
    These results are executed. The example still fails insertion and ID order if `room-a` and `room-b` already exist from the seed and only the two Lobby rows are added (see SPEC-016). Insertion order then gives `room-a, room-b, room-z, room-y`, and ID order gives `room-a, room-b, room-y, room-z`.
    
    ## New findings
    
    ### SPEC-016: The new example inserts resources that the API example fixture already contains
    
    - Requirement: The resource ordering rule at `:27`, tested by the SPEC-015 example at `:105`. Each example starts from its stated fixture (`:68`).
    - Location: `docs/specs/booking-create.md:105`, with `:13` and `:68`
    - Claim: `:105` says "In a test database, insert resources `room-b` (Room B), `room-z` (Lobby), `room-a` (Room A), and `room-y` (Lobby) in that order." However, `:68` says "For the API examples, `room-a` and `room-b` exist", and `:13` has the migration seed both of them. Read literally, inserting `room-b` and `room-a` again conflicts with existing IDs. Unlike `:108` ("Query resources with none seeded"), the row does not say it starts without the seeded resources. A builder must guess between two setups: clear the seeded resources first, which keeps the stated insertion order, or insert only `room-z` and `room-y`. The second gives insertion order `room-a, room-b, room-z, room-y`.
    - Evidence: The text of `:13`, `:68` and `:105`. This change introduced the conflict, because the row was added in `9f058f3`. The script in the evidence file shows that both setups still fail insertion order and ID order. The gap is therefore in fixture clarity, not in the example's power to catch wrong orderings.
    - How to verify: Read `:68` and `:105` together. Then ask whether a test that follows `:105` literally can insert `room-b` against a database migrated per `:13` without a duplicate-key error.
    - Severity: low
    - Confidence: medium. A builder may reasonably read "In a test database" as a fresh, empty resources table. The spec does not say so.
    - Basis: inferred
    
    ## Outside this round's scope (not a finding)
    
    The example cannot tell case-sensitive code point order from a case-insensitive comparison. Comparing names case-insensitively, then IDs, also gives `room-y, room-z, room-a, room-b`. The same probably holds for a typical locale collation: every name and ID pair differs first at letters of the same case, apart from the shared `room-` prefix. This was true of the spec before this change. SPEC-015 did not ask for it to be tested, and this change did not introduce it, so it is noted here only for the developer.
    
    ## Status
    
    SPEC-015 resolved. Remaining: SPEC-016 (low, fixture wording at `docs/specs/booking-create.md:105`).
    ✓ • 0ms

## Activity

    $ rg -n '^\| In a test database, insert resources' docs/specs/booking-create.md
    105:| In a test database, insert resources `room-b` (Room B), `room-z` (Lobby), `room-a` (Room A), and `room-y` (Lobby) in that order. GET `/api/resources`. | `200` with resources in the order `room-y` (Lobby), `room-z` (Lobby), `room-a` (Room A), `room-b` (Room B): by name, then by ID for equal names. |
    ✓ • 0ms

## Activity

    $ rg --files evidence/booking-create -g 'P05*'
    evidence/booking-create/P05.md
    evidence/booking-create/P05-attempt-02.md
    evidence/booking-create/P05-attempt-03.md
    ✓ • 0ms

## Activity

    $ python3 - <<'PY'
        from pathlib import Path
        import subprocess
        
        path = Path("docs/specs/booking-create.md")
        old = b"| In a test database, insert resources"
        new = b"| In a test database with no resources, insert resources"
        original = path.read_bytes()
        base = subprocess.check_output(["git", "show", f"HEAD:{path}"])
        assert original == base
        assert original.count(b"\n" + old) == 1
        assert b"\n" + new not in original
        path.write_bytes(original.replace(b"\n" + old, b"\n" + new, 1))
        assert path.read_bytes().replace(b"\n" + new, b"\n" + old, 1) == base
        print("Verified that the SPEC-016 phrase is the only change to the spec.")
        PY
    Verified that the SPEC-016 phrase is the only change to the spec.
    ✓ • 5ms

## Activity

    $ git diff --check
    ✓ • 0ms

## Activity

    $ git diff -- docs/specs/booking-create.md
    diff --git a/docs/specs/booking-create.md b/docs/specs/booking-create.md
    index 40fdce1..6967508 100644
    --- a/docs/specs/booking-create.md
    +++ b/docs/specs/booking-create.md
    @@ -102,7 +102,7 @@ Run screen examples in Vitest with `fetch` stubbed, as in the starter's `App.tes
     | Independently POST each of these `start_at` strings with `end_at` set to `2027-01-15T11:00:00Z` on an empty resource: `2027-01-15T10:00:00z`, `2027-01-15t10:00:00Z`, `2027-01-15T10:00:00-00:00`, `2027-01-15T10:00:60Z`, `2027-01-15T10:00:00.001Z`, `1999-01-15T10:00:00Z`, and `2027-01-15T10:00:00`. | Every request returns `422 invalid_start_at` and creates no booking. In a separate request with a valid start, using `2027-01-15T11:00:00.001Z` as `end_at` returns `422 invalid_end_at`. |
     | POST a malformed JSON body with a valid caller and resource. Separately POST a valid body with no caller header, with an unknown user ID, and with two `X-User-Id` headers. Then GET and POST bookings for `room-missing` with an otherwise valid request. | The malformed body and duplicate header return `400 invalid_request`. The missing and unknown caller return `400 missing_user_id` and `400 unknown_user_id`, respectively. Both unknown-resource requests return `404 resource_not_found`. No booking is added. Stub each error body in screen tests and expect the associated message from the table. |
     | On an empty resource, POST `2000-01-01T01:00:00+01:00`–`2000-01-01T00:01:00Z`. Separately POST `2099-12-31T23:59:59Z`–`2099-12-31T19:00:00-05:00`. | The first request returns `201` with start `2000-01-01T00:00:00Z`. The second returns `422 invalid_end_at` because the end instant equals the exclusive upper bound. |
    -| In a test database, insert resources `room-b` (Room B), `room-z` (Lobby), `room-a` (Room A), and `room-y` (Lobby) in that order. GET `/api/resources`. | `200` with resources in the order `room-y` (Lobby), `room-z` (Lobby), `room-a` (Room A), `room-b` (Room B): by name, then by ID for equal names. |
    +| In a test database with no resources, insert resources `room-b` (Room B), `room-z` (Lobby), `room-a` (Room A), and `room-y` (Lobby) in that order. GET `/api/resources`. | `200` with resources in the order `room-y` (Lobby), `room-z` (Lobby), `room-a` (Room A), `room-b` (Room B): by name, then by ID for equal names. |
     | Insert Room A bookings `14:00:05`–`15:00:06` and `10:00`–`11:00` in that order and a Room B booking `12:00`–`13:00`. Load the screen and select Room A, then Room B. | The selector shows Room A then Room B. Room A shows the `10:00:00`–`11:00:00` range before `14:00:05`–`15:00:06`, with the date on each timestamp. Room A's list is removed before the Room B request is sent. Room B shows only its `12:00:00`–`13:00:00` range, with dates. |
     | Select A, B, then A while the bookings requests remain pending. Resolve the third request, then the first A and the B requests, with distinguishable bookings. | The screen applies the third response and continues showing those bookings when the earlier responses arrive. |
     | Query resources with none seeded. In a separate fixture with an empty Room A, select Room A. | The first GET returns `200` with `{"resources":[]}` and the screen shows “No resources available.” The second fixture's booking GET returns `200` with `{"bookings":[]}`, and the screen shows “No bookings for this resource.” |
    ✓ • 0ms

## Activity

    $ git add -- docs/specs/booking-create.md
    ✓ • 0ms

## Activity

    $ git commit -m 'docs(spec): start the ordering example with no resources' -m $'Role: builder\nAgent: Codex (GPT-6)\nSpec: docs/specs/booking-create.md\nFinding: SPEC-016\nRecord: evidence/booking-create/P05-attempt-04.md'
    [spec/booking-create 4930c96] docs(spec): start the ordering example with no resources
     1 file changed, 1 insertion(+), 1 deletion(-)
    ✓ • 0ms

## Activity

    $ git rev-parse HEAD
    4930c96139b8b68a01f82385ddeebdc9d80c2d17
    ✓ • 0ms

## Activity

    $ git diff --check HEAD^ HEAD
    ✓ • 0ms

## Activity

    $ git diff --numstat HEAD^ HEAD
    1    1    docs/specs/booking-create.md
    ✓ • 0ms

## Activity

    file changes: Completed · 1 changes
    Add: ~/Projects/verified-agentic-coding-sample/evidence/booking-create/P05-attempt-04.md
    # P05 attempt 4 run record
    
    | Field | Value |
    | --- | --- |
    | Prompt | P05, attempt 4 |
    | Role | builder |
    | Agent | Codex (GPT-6) |
    | Branch | `spec/booking-create` |
    | Base after pull | `193a904a8ac3f35457852239f219cd423c8c14c4` |
    | Specification commit | `4930c96139b8b68a01f82385ddeebdc9d80c2d17` |
    | Finding | SPEC-016 |
    
    The resource ordering example now starts with no resources. Reversing the phrase replacement recovers the base spec byte for byte. The change is documentation only. No application tests ran.
    
    This record covers commands through verification of the specification commit. It predates the evidence commit and push. The evidence commit SHA is available through `git log -1 --format=%H -- evidence/booking-create/P05-attempt-04.md`. The pull request and session transcript capture the publication steps.
    
    ## Commands and output
    
    ~~~sh
    cat AGENTS.md docs/conventions.md
    ~~~
    
    Exit code 0.
    
    ~~~text
    # Project instructions
    
    This repository accompanies a book about verified agentic coding. One agent builds, a second agent reviews independently, and a human developer decides which review findings to act on.
    
    Follow the [repository conventions](docs/conventions.md) for pull requests, commits, reviews, decisions, and run evidence.
    
    Either tool can take either role. The prompt specifies the role for the session.
    
    ## Builder
    
    Implement exactly what the spec says and write tests for each requirement. List assumptions explicitly for the developer. Make small commits that follow the conventions and save run evidence for each prompt.
    
    ## Reviewer
    
    Never change application code or tests. Write only under `reviews/` and `evidence/`, report findings in the required format, and label findings `inferred` when based on reading alone or `executed` when you ran something to verify them.
    # Repository conventions
    
    ## Pull requests and history
    
    - Work reaches `main` only through pull requests. Open one pull request per reviewable unit, such as the starter project, a feature specification, or a feature implementation. Keep the review and the fixes it leads to in the same pull request so readers can see each finding and its fix together.
    - The developer opens, judges, and merges pull requests. This is a single-developer project with no separate approver. The developer signs off by committing `decisions.md` and merging the pull request.
    - Agents never merge a pull request.
    - Use a merge commit. Never squash, amend, rebase published commits, or force-push.
    
    ## Commits
    
    Use the commit types `chore`, `feat`, `test`, `fix`, `ci`, `docs`, `review`, `decision`, and `evidence`.
    
    End every commit message with these trailers:
    
    ```text
    Role: builder | reviewer | developer
    Agent: <tool and model, or "none" for human commits>
    ```
    
    Include `Spec:`, `Finding:`, and `Record:` trailers where they apply.
    
    ## Reviews
    
    - Each review targets one commit. Record its full SHA in the review file.
    - Save the reviewer's output unedited in `reviews/<unit>/round-<n>.md`. These files are the source of truth. A pull request comment may summarize and link to them, since comments do not appear in the Git history.
    - Finding IDs are unique across the repository and begin with the unit prefix, for example `STARTER-001`, `SPEC-001`, and `BOOKING-001`.
    - Each finding includes its ID, requirement, location (`file:line`), claim, evidence, how to verify, severity, confidence, and basis. Use `executed` when the reviewer ran something and `inferred` when the reviewer only read the code.
    
    ## Decisions
    
    The developer saves their judgment in `reviews/<unit>/decisions.md`. For each finding, record the finding ID, validity, action, evidence, reason, and who verified it. Record validity and action separately.
    
    | Field | Allowed values |
    | --- | --- |
    | Validity | `valid`, `invalid`, `inconclusive`, `out-of-scope` |
    | Action | `fix-now`, `defer`, `dismiss`, `investigate` |
    
    A valid finding can be deferred. Exclude out-of-scope findings from the count of wrong findings.
    
    ## Evidence
    
    - Save the commands run and their full output in the repository. Each tool keeps one continuing session for the project. Keep evidence per prompt by writing `evidence/<unit>/<prompt-id>.md` for every prompt, with the prompt ID, role, agent and model, base commit SHA, every command and its full output, and the resulting commit SHAs. If the prompt ran no commands, the record says so.
    - Never overwrite a record. If a prompt runs again for the same unit, add an attempt suffix, for example `P10-BOOKING-001-attempt-02.md`.
    - Agent-written records may be incomplete. When a pull request is finished, the developer separately exports the tool's own session transcript, removes secrets, and commits a copy to `evidence/<unit>/sessions/`. If anything was removed, the file says so. Where the records differ, the transcript is authoritative.
    - Save screenshots, when taken, in `evidence/<unit>/screenshots/`.
    
    ## Safety
    
    Keep secrets and personal data out of the repository. Configuration comes from environment variables documented in an `.env.example` file.
    
    ## Versions
    
    ### Dependency versions
    
    The versions below were verified in the starter containers. The full Python package set is pinned in `backend/requirements.txt`, and the frontend packages are locked in `frontend/package-lock.json`. `compose.yaml` pins the PostgreSQL image by digest. `backend/Dockerfile` and `frontend/Dockerfile` pin the Python and Node base images by digest.
    
    | Area | Installed versions |
    | --- | --- |
    | Backend runtime | Python 3.15.2, pip 26.2.2 |
    | Backend packages | FastAPI 0.168.0, SQLAlchemy 2.1.10, Alembic 1.20.1, Psycopg and psycopg-binary 3.3.10, Uvicorn 0.56.0 |
    | Backend tests | pytest 9.2.0, HTTPX2 2.18.1 |
    | Database | PostgreSQL 19.0 |
    | Frontend runtime and build | Node.js 26.15.0, npm 11.21.3, React and React DOM 19.3.1, TypeScript 7.0.2, Vite 8.4.2 |
    | Frontend types | @types/node 26.6.12, @types/react 19.3.3, @types/react-dom 19.3.0 |
    | Frontend tests | Vitest 5.1.2, React Testing Library 16.3.3, jsdom 31.2.0 |
    
    ### Agent tooling
    
    The developer fills in the tool, version, and model for each entry.
    
    | Entry | Tool | Version | Model |
    | --- | --- | --- | --- |
    | 1(builder) | Codex | 0.177.3 | GPT-6.2 Sol |
    | 2(reviewer) | Claude Code | 2.1.346 | Claude Opus 5.5 |
    ~~~
    
    ~~~sh
    git status --short --branch
    ~~~
    
    Exit code 0.
    
    ~~~text
    ## spec/booking-create...origin/spec/booking-create
    ~~~
    
    ~~~sh
    git pull --ff-only
    ~~~
    
    Exit code 0.
    
    ~~~text
    From https://github.com/nashorn74/verified-agentic-coding-sample
       7f56c8b..193a904  spec/booking-create -> origin/spec/booking-create
    Updating 7f56c8b..193a904
    Fast-forward
     evidence/booking-create/P06-attempt-03.md | 340 ++++++++++++++++++++++++++++++
     reviews/booking-create/spec-decisions.md  |  34 +++
     reviews/booking-create/spec-round-3.md    |  69 ++++++
     3 files changed, 443 insertions(+)
     create mode 100644 evidence/booking-create/P06-attempt-03.md
     create mode 100644 reviews/booking-create/spec-round-3.md
    ~~~
    
    ~~~sh
    sed -n '/^## Round 3/,$p' reviews/booking-create/spec-decisions.md
    ~~~
    
    Exit code 0.
    
    ~~~text
    ## Round 3
    
    - Review: reviews/booking-create/spec-round-3.md
    - Reviewed commit: 7f56c8b
    - Result: SPEC-015 resolved. The new row matches the decision text, and it
      fails an API that returns insertion order, ID order, or name order
      without the ID tie-break. One new finding.
    
    ### SPEC-016: The ordering example inserts resources that already exist
    
    - Validity: valid
    - Action: fix-now (documentation only)
    - Evidence: reviews/booking-create/spec-round-3.md. The row added for
      SPEC-015 inserts `room-b` and `room-a`, but the API fixture (spec line
      68) and the migration (spec line 13) already provide them. Inserting them
      again would fail on a duplicate ID.
    - Reason: The fixture wording in the SPEC-015 decision, which I wrote, was
      incomplete. The fix states that this example starts with no resources:
      in the row's first cell, replace "In a test database, insert resources"
      with "In a test database with no resources, insert resources". Nothing
      else changes.
    - Verified by: Spec round 4 review, which is also the reviewer's approval
      for merge.
    
    ### Stopping decision
    
    Round 4 is a confirmation round. It checks only the SPEC-016 change and
    gives the reviewer's approval for merge. It reports a new finding only if
    this exact change introduced one. The pull request is merged only after
    the reviewer's round 4 comment says "Approved for merge".
    
    The case-sensitivity gap that round 3 noted outside its findings existed
    before this change and is not acted on.
    ~~~
    
    ~~~sh
    cat reviews/booking-create/spec-round-3.md
    ~~~
    
    Exit code 0.
    
    ~~~text
    # Booking-create specification review, round 3 (verification)
    
    - Reviewed commit: `7f56c8bbc20ffea964dee7eef9618cc3aaeb4d44` (branch `spec/booking-create`, pull request "Spec: create a booking")
    - Range checked: `7d7fafc..7f56c8b`. Line numbers below refer to `docs/specs/booking-create.md` at the reviewed commit.
    - Inputs read: `reviews/booking-create/spec-decisions.md` (Round 2 section), the spec diff in the range, and spec lines 9–27, 68 and 92–112 for context.
    - Role: reviewer
    - Agent: Claude Code (Claude Opus 5.5)
    - Evidence: [`evidence/booking-create/P06-attempt-03.md`](../../evidence/booking-create/P06-attempt-03.md)
    - Scope: This round checks only the SPEC-015 change. It does not reopen SPEC-001 to SPEC-014 or any decision.
    - Basis: The commit-range, diff, exact-text and ordering checks were `executed` (`git` and a Python script run with `python3 -I`, both in the evidence file). SPEC-016 is `inferred`, from reading lines 13, 68 and 105 together.
    
    ## Commits in the range
    
    | Commit | Role | Subject | Files |
    | --- | --- | --- | --- |
    | `cf4d932` | developer | decision(spec): resolve spec review round 2 | `reviews/booking-create/spec-decisions.md` (+32) |
    | `9f058f3` | builder | docs(spec): add a resource ordering example (`Finding: SPEC-015`) | `docs/specs/booking-create.md` (+1) |
    | `7f56c8b` | builder | evidence(booking): P05 attempt 3 run record | `evidence/booking-create/P05-attempt-03.md` (new, +429) |
    
    The builder's two commits change only `docs/specs/booking-create.md` and add `evidence/booking-create/P05-attempt-03.md`. The only other commit is the developer's decision commit `cf4d932`, which is expected. Both builder commits carry `Role: builder`.
    
    ## SPEC-015: resolved
    
    **Diff.** `git diff --numstat 7d7fafc..7f56c8b -- docs/specs/booking-create.md` gives `1 0`: one line added, none removed. That line is the only `+` or `-` content line in the zero-context diff. No other spec text changed.
    
    **Text and placement.** The added line at `:105` is byte-identical to the row in the SPEC-015 decision, once the decision's two-space list indent is removed. The next line, `:106`, is the only line in the spec that begins `| Insert Room A bookings`. The new row is directly above it.
    
    **Expected order under the rule at `:27`** (name ascending, then ID ascending, case-sensitive Unicode code point order):
    
    | Comparison | First differing position | Result |
    | --- | --- | --- |
    | `Lobby` vs `Room A` | index 0: `L` U+004C < `R` U+0052 | `Lobby` first |
    | `Lobby` vs `Room B` | index 0: `L` U+004C < `R` U+0052 | `Lobby` first |
    | `Room A` vs `Room B` | index 5: `A` U+0041 < `B` U+0042 | `Room A` before `Room B` |
    | `Lobby` = `Lobby` (tie), so compare IDs `room-y` vs `room-z` | index 5: `y` U+0079 < `z` U+007A | `room-y` before `room-z` |
    
    Result: `room-y` (Lobby), `room-z` (Lobby), `room-a` (Room A), `room-b` (Room B). This matches `:105` (executed).
    
    **The example can fail incorrect orderings.** The expected order is `room-y, room-z, room-a, room-b`.
    
    | Implementation | Order it returns | Fails the example |
    | --- | --- | --- |
    | Insertion order | `room-b, room-z, room-a, room-y` | yes |
    | ID order | `room-a, room-b, room-y, room-z` | yes |
    | Name only, ties left in insertion order | `room-z, room-y, room-a, room-b` | yes (tests the ID tie-break) |
    | Name ascending, then ID descending | `room-z, room-y, room-a, room-b` | yes |
    
    These results are executed. The example still fails insertion and ID order if `room-a` and `room-b` already exist from the seed and only the two Lobby rows are added (see SPEC-016). Insertion order then gives `room-a, room-b, room-z, room-y`, and ID order gives `room-a, room-b, room-y, room-z`.
    
    ## New findings
    
    ### SPEC-016: The new example inserts resources that the API example fixture already contains
    
    - Requirement: The resource ordering rule at `:27`, tested by the SPEC-015 example at `:105`. Each example starts from its stated fixture (`:68`).
    - Location: `docs/specs/booking-create.md:105`, with `:13` and `:68`
    - Claim: `:105` says "In a test database, insert resources `room-b` (Room B), `room-z` (Lobby), `room-a` (Room A), and `room-y` (Lobby) in that order." However, `:68` says "For the API examples, `room-a` and `room-b` exist", and `:13` has the migration seed both of them. Read literally, inserting `room-b` and `room-a` again conflicts with existing IDs. Unlike `:108` ("Query resources with none seeded"), the row does not say it starts without the seeded resources. A builder must guess between two setups: clear the seeded resources first, which keeps the stated insertion order, or insert only `room-z` and `room-y`. The second gives insertion order `room-a, room-b, room-z, room-y`.
    - Evidence: The text of `:13`, `:68` and `:105`. This change introduced the conflict, because the row was added in `9f058f3`. The script in the evidence file shows that both setups still fail insertion order and ID order. The gap is therefore in fixture clarity, not in the example's power to catch wrong orderings.
    - How to verify: Read `:68` and `:105` together. Then ask whether a test that follows `:105` literally can insert `room-b` against a database migrated per `:13` without a duplicate-key error.
    - Severity: low
    - Confidence: medium. A builder may reasonably read "In a test database" as a fresh, empty resources table. The spec does not say so.
    - Basis: inferred
    
    ## Outside this round's scope (not a finding)
    
    The example cannot tell case-sensitive code point order from a case-insensitive comparison. Comparing names case-insensitively, then IDs, also gives `room-y, room-z, room-a, room-b`. The same probably holds for a typical locale collation: every name and ID pair differs first at letters of the same case, apart from the shared `room-` prefix. This was true of the spec before this change. SPEC-015 did not ask for it to be tested, and this change did not introduce it, so it is noted here only for the developer.
    
    ## Status
    
    SPEC-015 resolved. Remaining: SPEC-016 (low, fixture wording at `docs/specs/booking-create.md:105`).
    ~~~
    
    ~~~sh
    rg -n '^\| In a test database, insert resources' docs/specs/booking-create.md
    ~~~
    
    Exit code 0.
    
    ~~~text
    105:| In a test database, insert resources `room-b` (Room B), `room-z` (Lobby), `room-a` (Room A), and `room-y` (Lobby) in that order. GET `/api/resources`. | `200` with resources in the order `room-y` (Lobby), `room-z` (Lobby), `room-a` (Room A), `room-b` (Room B): by name, then by ID for equal names. |
    ~~~
    
    ~~~sh
    git rev-parse HEAD
    ~~~
    
    Exit code 0.
    
    ~~~text
    193a904a8ac3f35457852239f219cd423c8c14c4
    ~~~
    
    ~~~sh
    rg --files evidence/booking-create -g 'P05*'
    ~~~
    
    Exit code 0.
    
    ~~~text
    evidence/booking-create/P05.md
    evidence/booking-create/P05-attempt-02.md
    evidence/booking-create/P05-attempt-03.md
    ~~~
    
    ~~~sh
    python3 - <<'PY'
    from pathlib import Path
    import subprocess
    
    path = Path("docs/specs/booking-create.md")
    old = b"| In a test database, insert resources"
    new = b"| In a test database with no resources, insert resources"
    original = path.read_bytes()
    base = subprocess.check_output(["git", "show", f"HEAD:{path}"])
    assert original == base
    assert original.count(b"\n" + old) == 1
    assert b"\n" + new not in original
    path.write_bytes(original.replace(b"\n" + old, b"\n" + new, 1))
    assert path.read_bytes().replace(b"\n" + new, b"\n" + old, 1) == base
    print("Verified that the SPEC-016 phrase is the only change to the spec.")
    PY
    ~~~
    
    Exit code 0.
    
    ~~~text
    Verified that the SPEC-016 phrase is the only change to the spec.
    ~~~
    
    ~~~sh
    git diff --check
    ~~~
    
    Exit code 0.
    
    No output.
    
    ~~~sh
    git diff -- docs/specs/booking-create.md
    ~~~
    
    Exit code 0.
    
    ~~~text
    diff --git a/docs/specs/booking-create.md b/docs/specs/booking-create.md
    index 40fdce1..6967508 100644
    --- a/docs/specs/booking-create.md
    +++ b/docs/specs/booking-create.md
    @@ -102,7 +102,7 @@ Run screen examples in Vitest with `fetch` stubbed, as in the starter's `App.tes
     | Independently POST each of these `start_at` strings with `end_at` set to `2027-01-15T11:00:00Z` on an empty resource: `2027-01-15T10:00:00z`, `2027-01-15t10:00:00Z`, `2027-01-15T10:00:00-00:00`, `2027-01-15T10:00:60Z`, `2027-01-15T10:00:00.001Z`, `1999-01-15T10:00:00Z`, and `2027-01-15T10:00:00`. | Every request returns `422 invalid_start_at` and creates no booking. In a separate request with a valid start, using `2027-01-15T11:00:00.001Z` as `end_at` returns `422 invalid_end_at`. |
     | POST a malformed JSON body with a valid caller and resource. Separately POST a valid body with no caller header, with an unknown user ID, and with two `X-User-Id` headers. Then GET and POST bookings for `room-missing` with an otherwise valid request. | The malformed body and duplicate header return `400 invalid_request`. The missing and unknown caller return `400 missing_user_id` and `400 unknown_user_id`, respectively. Both unknown-resource requests return `404 resource_not_found`. No booking is added. Stub each error body in screen tests and expect the associated message from the table. |
     | On an empty resource, POST `2000-01-01T01:00:00+01:00`–`2000-01-01T00:01:00Z`. Separately POST `2099-12-31T23:59:59Z`–`2099-12-31T19:00:00-05:00`. | The first request returns `201` with start `2000-01-01T00:00:00Z`. The second returns `422 invalid_end_at` because the end instant equals the exclusive upper bound. |
    -| In a test database, insert resources `room-b` (Room B), `room-z` (Lobby), `room-a` (Room A), and `room-y` (Lobby) in that order. GET `/api/resources`. | `200` with resources in the order `room-y` (Lobby), `room-z` (Lobby), `room-a` (Room A), `room-b` (Room B): by name, then by ID for equal names. |
    +| In a test database with no resources, insert resources `room-b` (Room B), `room-z` (Lobby), `room-a` (Room A), and `room-y` (Lobby) in that order. GET `/api/resources`. | `200` with resources in the order `room-y` (Lobby), `room-z` (Lobby), `room-a` (Room A), `room-b` (Room B): by name, then by ID for equal names. |
     | Insert Room A bookings `14:00:05`–`15:00:06` and `10:00`–`11:00` in that order and a Room B booking `12:00`–`13:00`. Load the screen and select Room A, then Room B. | The selector shows Room A then Room B. Room A shows the `10:00:00`–`11:00:00` range before `14:00:05`–`15:00:06`, with the date on each timestamp. Room A's list is removed before the Room B request is sent. Room B shows only its `12:00:00`–`13:00:00` range, with dates. |
     | Select A, B, then A while the bookings requests remain pending. Resolve the third request, then the first A and the B requests, with distinguishable bookings. | The screen applies the third response and continues showing those bookings when the earlier responses arrive. |
     | Query resources with none seeded. In a separate fixture with an empty Room A, select Room A. | The first GET returns `200` with `{"resources":[]}` and the screen shows “No resources available.” The second fixture's booking GET returns `200` with `{"bookings":[]}`, and the screen shows “No bookings for this resource.” |
    ~~~
    
    ~~~sh
    git add -- docs/specs/booking-create.md
    ~~~
    
    Exit code 0.
    
    No output.
    
    ~~~sh
    git commit -m 'docs(spec): start the ordering example with no resources' -m $'Role: builder\nAgent: Codex (GPT-6)\nSpec: docs/specs/booking-create.md\nFinding: SPEC-016\nRecord: evidence/booking-create/P05-attempt-04.md'
    ~~~
    
    Exit code 0.
    
    ~~~text
    [spec/booking-create 4930c96] docs(spec): start the ordering example with no resources
     1 file changed, 1 insertion(+), 1 deletion(-)
    ~~~
    
    ~~~sh
    git rev-parse HEAD
    ~~~
    
    Exit code 0.
    
    ~~~text
    4930c96139b8b68a01f82385ddeebdc9d80c2d17
    ~~~
    
    ~~~sh
    git diff --check HEAD^ HEAD
    ~~~
    
    Exit code 0.
    
    No output.
    
    ~~~sh
    git diff --numstat HEAD^ HEAD
    ~~~
    
    Exit code 0.
    
    ~~~text
    1	1	docs/specs/booking-create.md
    ~~~

## Activity

    $ git add -- evidence/booking-create/P05-attempt-04.md
    ✓ • 0ms

## Activity

    $ git diff --cached --check
    ✓ • 0ms

## Activity

    $ git commit -m 'evidence(booking): P05 attempt 4 run record' -m $'Role: builder\nAgent: Codex (GPT-6)\nSpec: docs/specs/booking-create.md\nRecord: evidence/booking-create/P05-attempt-04.md'
    [spec/booking-create a1887bb] evidence(booking): P05 attempt 4 run record
     1 file changed, 399 insertions(+)
     create mode 100644 evidence/booking-create/P05-attempt-04.md
    ✓ • 0ms

## Activity

    $ git push origin spec/booking-create
    To https://github.com/nashorn74/verified-agentic-coding-sample.git
       193a904..a1887bb  spec/booking-create -> spec/booking-create
    ✓ • 1.48s

## Activity

    $ git diff --check 193a904..HEAD
    ✓ • 0ms

## Activity

    $ git status --short --branch
    ## spec/booking-create...origin/spec/booking-create
    ✓ • 0ms

## Activity

    $ git diff --name-status 193a904..HEAD
    M    docs/specs/booking-create.md
    A    evidence/booking-create/P05-attempt-04.md
    ✓ • 0ms

## Activity

    $ gh pr view 2 --repo nashorn74/verified-agentic-coding-sample --json url,state,headRefOid
    {"headRefOid":"a1887bbb5f3695598123fb3a1a618e472ae4e778","state":"OPEN","url":"https://github.com/nashorn74/verified-agentic-coding-sample/pull/2"}
    ✓ • 366ms

## Assistant

Fixed SPEC-016 in `4930c96`. The [ordering example](~/Projects/verified-agentic-coding-sample/docs/specs/booking-create.md:105) now starts with “In a test database with no resources, insert resources”. That phrase was the only spec change.

Added the [P05 attempt 4 run record](~/Projects/verified-agentic-coding-sample/evidence/booking-create/P05-attempt-04.md) in `a1887bb`, preserving the earlier records. Both commits were pushed to [PR #2](https://github.com/nashorn74/verified-agentic-coding-sample/pull/2). The PR remains open, `git diff --check` passed, and the working tree is clean.

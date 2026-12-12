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

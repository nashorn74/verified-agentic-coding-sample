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

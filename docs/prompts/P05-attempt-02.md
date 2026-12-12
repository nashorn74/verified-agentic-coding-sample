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

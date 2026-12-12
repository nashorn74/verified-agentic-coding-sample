P06 (booking-create), attempt 4

Role for this session: reviewer. Re-read CLAUDE.md and docs/conventions.md.
You may write only under reviews/ and evidence/. Do not change the spec,
and do not merge the pull request.

This is the final confirmation round on the pull request "Spec: create a
booking". Pull spec/booking-create and record the reviewed commit SHA at the
top of your review file. Read the Round 3 section of
reviews/booking-create/spec-decisions.md, including its stopping decision,
then look only at the commits after 66efff1.

Check:
- The builder's commits since 66efff1 change only
  docs/specs/booking-create.md and add
  evidence/booking-create/P05-attempt-04.md. List any other commits in the
  range by author role, without treating the developer's decision commit as
  a problem.
- The spec diff changes exactly one line: the first cell of the ordering
  example now begins "In a test database with no resources, insert
  resources". Nothing else in the spec changed.
- With that wording, the example's setup no longer conflicts with the API
  fixture at the line that says room-a and room-b exist, or with the
  migration that seeds them.
- The expected order in the row is unchanged and still follows the
  ordering rule.

Do not reopen SPEC-001 to SPEC-016 or re-argue any decision. Report a new
finding only if this exact change introduced it, with IDs from SPEC-017.

End the review file with one status line. If SPEC-016 is resolved and
there is no new finding, write exactly:
"SPEC-016 resolved, no new findings. Approved for merge."
Otherwise write what remains and do not approve.

Write the result to reviews/booking-create/spec-round-4.md and the commands
you ran with their output to evidence/booking-create/P06-attempt-04.md. Do
not overwrite earlier review or evidence files. Commit only those two files
as "review(spec): round 4 confirmation", Role: reviewer, and push to the
pull request branch.

Then always post one comment on the pull request, whatever the result, with
the reviewed commit SHA, the result for SPEC-016, any new findings, the
status line, and links to reviews/booking-create/spec-round-4.md and
evidence/booking-create/P06-attempt-04.md. Use the GitHub CLI; if it fails,
tell me and paste the comment text so I can post it myself.

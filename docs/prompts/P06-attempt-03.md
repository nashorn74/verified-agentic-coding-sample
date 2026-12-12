P06 (booking-create), attempt 3

Role for this session: reviewer. Re-read CLAUDE.md and docs/conventions.md.
You may write only under reviews/ and evidence/. Do not change the spec,
and do not merge the pull request.

This is a narrow verification round on the pull request "Spec: create a
booking". Pull spec/booking-create and record the reviewed commit SHA at the
top of your review file. Read the Round 2 section of
reviews/booking-create/spec-decisions.md, then look only at the commits
after 7d7fafc.

Check:
- The builder's commits since 7d7fafc change only
  docs/specs/booking-create.md and add
  evidence/booking-create/P05-attempt-03.md. List any other commits in the
  range by author role, without treating the developer's decision commit as
  a problem.
- The spec diff adds exactly one table row, with the text given in the
  SPEC-015 decision, placed directly above the row that begins
  "| Insert Room A bookings". Nothing else in the spec changed.
- The expected order in the new row follows the ordering rule in the spec
  (by name, then by ID, case-sensitive code point order). Work it out
  yourself and show the comparison.
- The new example can fail an API that returns resources in insertion
  order, and one that returns them in ID order. Show the order each of those
  would produce.

Do not reopen SPEC-001 to SPEC-014 or re-argue any decision. Report a new
finding only if this change introduced it, with IDs from SPEC-016.

End the review file with one status line: "SPEC-015 resolved, no new
findings" or the list of what remains.

Write the result to reviews/booking-create/spec-round-3.md and the commands
you ran with their output to evidence/booking-create/P06-attempt-03.md. Do
not overwrite earlier review or evidence files. Commit only those two files
as "review(spec): round 3 verification", Role: reviewer, and push to the
pull request branch.

Then always post one comment on the pull request, whatever the result, with
the reviewed commit SHA, the result for SPEC-015, any new findings, the
status line, and links to reviews/booking-create/spec-round-3.md and
evidence/booking-create/P06-attempt-03.md. Use the GitHub CLI; if it fails,
tell me and paste the comment text so I can post it myself.

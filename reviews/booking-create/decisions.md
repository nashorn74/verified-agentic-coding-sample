# Decisions: booking-create implementation, review round 1

- Review: reviews/booking-create/round-1.md
- Reviewed commit: the SHA recorded at the top of round-1.md
- Reviewer: Claude Code (Claude Opus 5.5), new session, independent of the
  builder's notes and evidence
- Decided by: Kumho Jeong (developer)

## Summary

| ID | Severity | Validity | Action |
|---|---|---|---|
| BOOKING-001 | Low | valid | fix-now |

Totals: 1 finding. 1 valid (fix-now), 0 invalid.
Wrong findings in this round: 0.

## BOOKING-001: Deeply nested JSON body returns 500 instead of 400 invalid_request

- Validity: valid
- Action: fix-now
- Evidence: evidence/booking-create/P09.md §8 and §9 (reviewer) and
  evidence/booking-create/P10-BOOKING-001.md (builder, independent
  reproduction, commits d13ef3e and 6c01b6d). Both found the same result:
  arrays and objects nested 100000 deep make `json.loads` raise
  `RecursionError`, and the server answers a plain-text `500`. Shallow
  malformed bodies correctly return `400 invalid_request`, and no booking
  is persisted in either case. The code at
  backend/app/booking_routes.py:130-135 catches only `ValueError`, and
  `RecursionError` is not a subclass of it. The builder's record notes that
  the check does not establish the exact nesting threshold.
- Reason: The spec's error contract maps an unreadable body, a body that is
  not a JSON object, and a body without string values for the required
  fields to `400 invalid_request`. A 500 breaks that contract. The fix is
  small and local: a body the parser cannot decode because it is nested too
  deeply returns `400 invalid_request`. The P10 evidence test is opt-in, so
  it does not run in the regular suite or in CI. After the fix it must run
  in the regular backend suite, so a regression is caught. No booking was
  ever persisted, so there is no data to repair. The screen cannot send
  this body, so no screen change is needed.
- Verified by: P11 (the evidence test fails before the fix and passes after
  it in the regular suite) and the round 2 review.

## Out of scope items in the review

Noted, not acted on in this pull request. None counts as a wrong finding.

- The create transaction stays open while the request body is read. Not
  required by the spec. Revisit if a later chapter covers connection
  handling under slow clients.
- An empty `VITE_DEMO_USER_ID` sends an empty header. The spec defines only
  the unset default, and the API's response (`missing_user_id`) is correct.
- The migration's `downgrade()` leaves the `btree_gist` extension installed.
  Downgrades are not part of the spec.
- Text inputs instead of native date and time controls. This follows the
  spec's display format.

## Note for round 2

The reviewer did not read evidence/booking-create/ in round 1, as
instructed, so it did not check that the builder's P07 record shows the
overlap test failing with the protection removed (required by SPEC-001).
Round 2 checks it.


## Builder report from P12: timing dependence of the REQ-05 test

- Reported by: builder, P12 (evidence/booking-create/P12.md).
- Report: The REQ-05 test synchronizes two independent database
  connections, but a broken check-then-insert implementation can still pass
  if the two requests happen to be handled one after the other. A
  deterministic test would need a test-only barrier between the overlap
  read and the insert.
- Decision: Accept the limitation. No barrier, no retries.
- Reason: The test runs 50 rounds. With the overlap protection removed, it
  failed in the first round in P07, and in the first round in all 10 runs
  the reviewer made in P09. A barrier would put test-only code into the
  booking insert path. The guarantee itself comes from the database
  exclusion constraint, which the test exercises; the test is evidence for
  that guarantee, not the guarantee.
- Recorded limitation: a passing REQ-05 test makes a race very unlikely but
  does not prove it impossible. If the test ever fails intermittently in
  CI, treat it as a real race, not as flakiness.
- Verified by: Round 2 review.


## Round 2

- Review: reviews/booking-create/round-2.md
- Reviewed commit: e970233 (application code, tests and CI identical to
  65f001f; the reviewer's merge brought in decision commit 021bf61)
- Result: BOOKING-001 resolved, verified by running the test against the
  pre-fix handler (fails) and the fixed handler (passes), and by the
  round 1 curl command (now 400). CI runs the feature's tests, including
  REQ-05, against PostgreSQL. The decisions-record check looks at the pull
  request's own changed files. The P07 record shows the REQ-05 test failing
  with the overlap constraint removed, as SPEC-001 requires. No new
  findings, nothing raised earlier. Status: "Approved for merge."

### Reviewer observations (not findings)

- `main` has no branch protection, so a failing CI check does not block a
  merge. Out of scope for this feature. Revisit when the repository
  settings are configured for the book.
- The decisions-record check accepts any unit's decisions.md, not only the
  one for the unit that changed. Accepted: the check shows that a decision
  record was written in the pull request, as its workflow comment states.
  Matching files to units would add rules without changing what the check
  can prove.

### Stopping decision

The repair loop stops after round 2. The only finding is resolved and
covered by a regular test, the reviewer approved the merge, and neither
observation is a defect in this feature. Another round would review
unchanged code.

### Summary for the feature

| Round | Findings | Valid | Invalid | Fixed |
|---|---|---|---|---|
| 1 | 1 | 1 | 0 | 1 |
| 2 | 0 | 0 | 0 | 0 |

The implementation review produced no wrong findings. The wrong finding in
this feature's history is SPEC-009 in the specification review.

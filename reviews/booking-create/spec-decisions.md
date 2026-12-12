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


## Implementation questions

### IQ-01: Content-Type on POST

- Raised by: builder, P07, before implementation started.
- Question: The spec says a create request has `Content-Type:
  application/json`, but does not say what happens to a valid JSON object
  sent with no `Content-Type` or with another media type such as
  `text/plain`.
- Decision: Reject it with `400 invalid_request`. The media type must be
  `application/json`, compared case-insensitively, with any parameters
  allowed (for example `application/json; charset=utf-8`). The check is the
  first part of step 3 in the validation order, before the body is parsed:
  caller header, resource exists, then Content-Type and body shape.
- Reason: The screen always sends JSON, so this adds no new error code,
  status or screen message. Rejecting keeps the contract strict and matches
  the spec's statement that a create request is JSON.
- Spec change: The builder adds this rule to the error table and the
  validation order in docs/specs/booking-create.md, with one example: a
  valid body sent as `text/plain`, and one sent with no Content-Type, each
  return `400 invalid_request` and create no booking.
- Verified by: PR3 implementation review.


### IQ-02: Book after an unconfirmed POST

- Raised by: builder, P08, before the frontend was changed.
- Question: After a POST whose result is unconfirmed (transport failure or
  unrecognized error), does **Book** stay enabled because the list already
  loaded, or stay disabled until **Refresh bookings** succeeds? Does a
  successful refresh clear the warning and hide the refresh action?
- Decision: **Book** stays disabled from the unconfirmed result until
  **Refresh bookings** succeeds. A successful refresh shows the refreshed
  list, removes the unconfirmed-booking message and the **Refresh bookings**
  action, and enables **Book** again. The Start and End inputs keep their
  values throughout. A failed refresh shows the bookings load error with
  **Retry**, and **Book** stays disabled until a refresh or retry succeeds.
- Reason: Until the list is re-read, the caller cannot know whether the
  first POST created a booking. Keeping **Book** disabled prevents a second
  submission of the same booking, which matches the spec's rule that a POST
  is never retried automatically.
- Spec change: The builder adds this behavior to step 5 of the booking
  screen, with one example: an unconfirmed POST leaves **Book** disabled; a
  successful **Refresh bookings** then hides the message and the action and
  enables **Book**, with the inputs unchanged.
- Verified by: PR3 implementation review.

### IQ-03: Messages when the caller switches resources

- Raised by: builder, P08, before the frontend was changed.
- Question: When the caller selects another resource, are the previous
  resource's create message and **Refresh bookings** action cleared along
  with the inputs and the booking list?
- Decision: Yes. Selecting a resource also removes any create message
  ("Booking created.", a create error, or the unconfirmed-booking message)
  and the **Refresh bookings** action from the previous resource. **Book**
  then follows the normal rule for the newly selected resource. Returning
  to the earlier resource loads its list again, and the list shows whether
  the unconfirmed booking exists.
- Reason: A message about one resource shown next to another resource's
  list would mislead the caller. The duplicate-submission risk from IQ-02
  applies only to the resource whose POST was unconfirmed, and reloading
  that resource's list resolves it.
- Spec change: The builder adds this to step 2 of the booking screen, with
  one example: after an unconfirmed POST on Room A, selecting Room B shows
  no message and no **Refresh bookings** action, and **Book** is enabled
  once Room B's list loads.
- Verified by: PR3 implementation review.

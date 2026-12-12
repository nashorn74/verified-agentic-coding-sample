# P06 attempt 2 run record

- Prompt ID: `P06` (booking-create), attempt 2: spec review round 2, a verification round
- Role: `reviewer`
- Agent and model: Claude Code (Claude Opus 5.5)
- Base commit SHA: `14883eda4b0f6319e99bab3dac7013d810e259e1` (`spec/booking-create`, pull request #2). The spec was last changed in `38a990754aa4ecf18572deb110a36775f2a30c61`.
- Review file: `reviews/booking-create/spec-round-2.md`
- Resulting commit: the commit that adds this file and `spec-round-2.md` ("review(spec): round 2 verification"). Its SHA is not known while this file is being written. See `git log -- evidence/booking-create/P06-attempt-02.md`. The push and the pull request comment come after that commit and are not recorded here. The session transcript records them.

## Notes on the record

- No application code exists for this unit yet. Nothing was built or tested. Two checks were executed: a `grep` for leftover option wording and a Python script that recomputes the time arithmetic in the revised examples.
- The first session command was `cat CLAUDE.md docs/conventions.md && git status && git fetch origin && git pull --ff-only origin spec/booking-create && git rev-parse HEAD && git log --oneline -12`. Its network steps are shown first, with their original output. The read-only commands were run again at the same commit when this record was written, so their output below is byte-exact. `CLAUDE.md` and `docs/conventions.md` are in the repository at the base commit and are not repeated here.
- The untracked file `claude-code-reviewer-round1-P06.md` was already in the working tree at the start of the session. This session did not create it, read it or commit it.
- The Python script was written to a scratch directory outside the repository and run with `python3 -I`. Its source is printed below before its output.
- Long outputs (the spec diff and the full spec) are included in full.

## Commands and output

Original output of the network steps:

`````text
$ git fetch origin && git pull --ff-only origin spec/booking-create
From https://github.com/nashorn74/verified-agentic-coding-sample
 * branch            spec/booking-create -> FETCH_HEAD
Already up to date.
[exit 0]
`````

Re-run at the base commit:

`````text
$ git status --short --branch
## spec/booking-create...origin/spec/booking-create
?? claude-code-reviewer-round1-P06.md
?? reviews/booking-create/spec-round-2.md
[exit 0]
`````

`````text
$ git rev-parse HEAD
14883eda4b0f6319e99bab3dac7013d810e259e1
[exit 0]
`````

`````text
$ git log --oneline -12
14883ed docs(prompts): restore the original P05 prompt
baff443 evidence(booking): P05 attempt 2 run record
38a9907 docs(spec): resolve review round 1
94c8635 decision(spec): resolve spec review round 1
af67bae review(spec): round 1 findings
dad73d1 evidence(booking): P05 run record
b8e8131 docs(spec): draft booking-create specification
1874363 Merge pull request #1: Starter project
7dfd075 evidence(starter): session transcripts
71ce3be decision(starter): record round 3 and agent tooling
5fe2601 review(starter): round 3 verification
6e89304 evidence(starter): P11 attempt 2 run record
[exit 0]
`````

`````text
$ ls reviews/booking-create evidence/booking-create docs/prompts
docs/prompts:
P05-attempt-02.md
P05.md

evidence/booking-create:
P05-attempt-02.md
P05.md
P06.md

reviews/booking-create:
spec-decisions.md
spec-round-1.md
spec-round-2.md
[exit 0]
`````

`````text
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
[exit 0]
`````

`````text
$ cat docs/prompts/P05.md
# P05 prompt (builder, Codex)

Given by the developer to start the booking-create specification. Committed so reviewers can see the requirements the spec was drafted from.

```text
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
```

[exit 0]
`````

`````text
$ cat docs/prompts/P05-attempt-02.md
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
[exit 0]
`````

`````text
$ git log --oneline -- docs/prompts/P05.md
14883ed docs(prompts): restore the original P05 prompt
94c8635 decision(spec): resolve spec review round 1
[exit 0]
`````

`````text
$ git diff --stat dad73d1 HEAD
 docs/prompts/P05-attempt-02.md            |   25 +
 docs/prompts/P05.md                       |   53 ++
 docs/specs/booking-create.md              |  112 +--
 evidence/booking-create/P05-attempt-02.md | 1143 +++++++++++++++++++++++++++++
 evidence/booking-create/P06.md            |  599 +++++++++++++++
 reviews/booking-create/spec-decisions.md  |  269 +++++++
 reviews/booking-create/spec-round-1.md    |  234 ++++++
 7 files changed, 2386 insertions(+), 49 deletions(-)
[exit 0]
`````

`````text
$ git log --oneline dad73d1..HEAD -- docs/specs/booking-create.md
38a9907 docs(spec): resolve review round 1
[exit 0]
`````

`````text
$ git diff dad73d1 HEAD -- docs/specs/booking-create.md
diff --git a/docs/specs/booking-create.md b/docs/specs/booking-create.md
index 6e1e2b4..488df1b 100644
--- a/docs/specs/booking-create.md
+++ b/docs/specs/booking-create.md
@@ -2,21 +2,21 @@
 
 The booking screen lets a caller see the existing bookings for a shared resource and book a time range. Authentication, editing, cancellation, and recurring bookings are out of scope.
 
-REQ-01 through REQ-07 capture the agreed behavior. The API shapes and screen examples below form a candidate contract for review. Where an example depends on an open question, it shows the result for a named option. The developer's answers must be recorded here before implementation.
-
 ## Data
 
 | Entity | Data needed |
 | --- | --- |
-| User | A stable ID in a seeded users table. |
+| User | A stable ID and display name in a seeded users table. |
 | Resource | A stable ID and display name. |
-| Booking | A stable ID, resource ID, caller's user ID, start instant, and end instant. Each booking refers to an existing resource and seeded user. |
+| Booking | A stable ID, resource ID, caller's user ID, start instant, and end instant. Each booking refers to an existing resource and seeded user. The start and end columns are PostgreSQL `timestamp with time zone`. |
+
+A migration seeds users `user-1` (Alice) and `user-2` (Bob) and resources `room-a` (Room A) and `room-b` (Room B).
 
-On create, `X-User-Id` identifies the caller by their seeded user ID. The header is a placeholder for caller identification and provides no security. Anyone who knows a seeded ID can supply it. The screen's source for the ID and the read endpoints' header policy are in OQ-01 and OQ-02.
+On create, `X-User-Id` identifies the caller by their seeded user ID. The header is a placeholder for caller identification and provides no security. Anyone who knows a seeded ID can supply it.
 
 ## API contract
 
-Paths and JSON field names below are draft interface choices (OQ-03). IDs are illustrated as opaque JSON strings. A create request has a JSON object body and `Content-Type: application/json`. The two GET requests have no body. Successful responses have JSON bodies.
+IDs are opaque strings. A create request has a JSON object body and `Content-Type: application/json`. The two GET requests have no body. Successful responses have JSON bodies. Only POST requires `X-User-Id`. Both GET endpoints ignore it.
 
 | Request | Successful response |
 | --- | --- |
@@ -24,74 +24,88 @@ Paths and JSON field names below are draft interface choices (OQ-03). IDs are il
 | `GET /api/resources/{resource_id}/bookings` | `200 OK` with `{"bookings":[{"id":"booking-1","resource_id":"room-a","start_at":"2027-01-15T10:00:00Z","end_at":"2027-01-15T11:00:00Z"}]}`. An existing resource with no bookings returns `{"bookings":[]}`. |
 | `POST /api/resources/{resource_id}/bookings` | With `X-User-Id: user-1` and body `{"start_at":"2027-01-15T11:00:00Z","end_at":"2027-01-15T12:00:00Z"}`, returns `201 Created` and the saved booking, for example `{"id":"booking-2","resource_id":"room-a","start_at":"2027-01-15T11:00:00Z","end_at":"2027-01-15T12:00:00Z"}`. The resource comes from the path and the caller comes from the header. |
 
-For the resource ordering option in OQ-03, the resource array sorts by name ascending and then ID ascending, using case-sensitive Unicode code point order. For the booking list option in OQ-04, the booking array contains all bookings of the selected resource in ascending start-instant order. All valid starts for any one resource are distinct because durations are positive and overlap is forbidden. For the caller-visibility option in OQ-04, booking responses omit the recorded user ID.
+The resource array sorts by name ascending and then ID ascending, using case-sensitive Unicode code point order. The booking array contains all bookings of the selected resource in ascending start-instant order. Booking responses omit the recorded user ID.
+
+### Time values
+
+Both `start_at` and `end_at` accept a valid date and time in the form `YYYY-MM-DDTHH:MM:SS` immediately followed by `Z`, `+HH:MM`, or `-HH:MM`. The API rejects lowercase `t` or `z`, a missing offset, the offset `-00:00`, second `60`, and fractional seconds. Each instant must be at or after `2000-01-01T00:00:00Z` and before `2100-01-01T00:00:00Z`, evaluated after applying the supplied offset. Invalid strings return the field's `422` code. The API rejects input outside the grammar, precision, or range without correction or rounding.
+
+Responses represent the same instants with whole seconds in UTC using `YYYY-MM-DDTHH:MM:SSZ`. The end must be later than the start when compared as instants. Any positive duration within the supported range is allowed, including past bookings. No requirement depends on the current time.
 
-For the wire-format option in OQ-05, both fields accept RFC 3339 date-time strings with seconds and an explicit `Z` or numeric offset. Responses serialize the same instants in UTC with `Z`. The examples use whole seconds. Fractional precision and other date-time limits are open in OQ-05. Time inputs without an offset have no defined instant under this option and are rejected.
+Two valid ranges for the same resource overlap precisely when each starts before the other's end, comparing instants. The mechanism for preventing overlaps is an implementation choice.
 
 ### Error contract and screen messages
 
-The draft error body is `{"error":{"code":"<code>"}}`. The screen maps the code to fixed display text. A rejected create leaves the persisted bookings unchanged. REQ-06 fixes the conflict status. OQ-02, OQ-03, OQ-06, OQ-07, and OQ-09 cover the remaining error choices. Validation examples assume the other request inputs are valid.
+API errors listed below use the body `{"error":{"code":"<code>"}}`. A rejected POST leaves persisted bookings unchanged. POST reports only the first failure, checking the caller header, resource existence, body shape, start validity, end validity, time range, and overlap in that order. Unknown JSON fields are ignored.
 
-| Condition | Draft HTTP status and code | Draft screen message |
+| Condition | HTTP status and code | Screen message |
 | --- | --- | --- |
-| Create overlaps an existing booking, including the losing concurrent request | `409` / `booking_overlap` | “This time overlaps an existing booking.” |
-| End equals or precedes start | `422` / `invalid_time_range` | “End time must be later than start time.” |
-| Start is blank, malformed, missing an offset on the wire, or outside the supported precision or range | `422` / `invalid_start_at` | “Enter a valid start date and time.” |
-| End is blank, malformed, missing an offset on the wire, or outside the supported precision or range | `422` / `invalid_end_at` | “Enter a valid end date and time.” |
-| Body is unreadable JSON, has the wrong shape, or violates the selected body-field policy | `400` / `invalid_request` | “The booking request is invalid.” |
-| Header is missing or blank on an endpoint that requires it | `400` / `missing_user_id` | “No booking user was provided.” |
-| Header identifies no seeded user on an endpoint that requires it | `400` / `unknown_user_id` | “The booking user is unknown.” |
-| Resource ID does not exist on the bookings GET or POST | `404` / `resource_not_found` | “This resource is no longer available.” |
+| POST supplies more than one `X-User-Id` header | `400 invalid_request` | “The booking request is invalid.” |
+| POST supplies no `X-User-Id` header or a single empty or whitespace-only value | `400 missing_user_id` | “No booking user was provided.” |
+| POST supplies a single nonblank `X-User-Id` value that does not exactly match a seeded ID, using case-sensitive comparison without trimming | `400 unknown_user_id` | “The booking user is unknown.” |
+| The resource ID in the bookings GET or POST does not exist | `404 resource_not_found` | “This resource is no longer available.” |
+| POST body is unreadable JSON, is not a JSON object, or lacks a string value for either required field. Missing, null, and other non-string field values fall here. | `400 invalid_request` | “The booking request is invalid.” |
+| The `start_at` string is empty or fails the time grammar or range | `422 invalid_start_at` | “Enter a valid start date and time.” |
+| The `end_at` string is empty or fails the time grammar or range | `422 invalid_end_at` | “Enter a valid end date and time.” |
+| Both time strings are valid and the end instant equals or precedes the start instant | `422 invalid_time_range` | “End time must be later than start time.” |
+| The valid range overlaps a booking for the same resource, including a booking created by the winner of a concurrent pair | `409 booking_overlap` | “This time overlaps an existing booking.” |
 | Resources fail to load for any other reason | Transport failure or unrecognized GET error | “Could not load resources.” |
 | Bookings fail to load for any other reason | Transport failure or unrecognized GET error | “Could not load bookings.” |
 | Create returns an unexpected failure or no response | Transport failure or unrecognized POST error | “Could not confirm the booking. Check the booking list before trying again.” |
 
 ## Booking screen
 
-The following describes the explicit-selection and refresh options in OQ-08 and the UTC option in OQ-05.
+The screen replaces the starter health view at `/`. The `/api/health` endpoint stays. The screen uses the fixed caller ID from `VITE_DEMO_USER_ID`, which defaults to `user-1`.
 
-1. Load and display the resources by name in a selector labeled **Resource**. Initially show **Select a resource** and keep **Book** disabled. If there are no resources, show “No resources available.” and keep **Book** disabled.
-2. On selection, load that resource's bookings. Clear the previous resource's list promptly and display “Loading bookings…” until the selected resource's response arrives. Ignore responses for a resource selection that is no longer current, including when a user switches away and back. Display each booking's start and end in the API's booking order. Show “No bookings for this resource.” on a successful empty result. If the read fails, show the error from the table and keep **Book** disabled until the current list loads successfully.
-3. Use the resource selector as the resource field. Provide date and time inputs labeled **Start** and **End**, with no initial time values for a new selection, and a **Book** button. Label the list and form with the display zone **UTC**. For the minute-input option, display numeric dates and 24-hour times as `YYYY-MM-DD HH:mm` and send form input with seconds set to `00` and an explicit `Z`. Display sufficient precision to distinguish list entries that the API permits at finer resolutions, subject to OQ-05.
-4. On submit, validate the form and use the messages in the error table. For a valid form, send one POST with the selected resource, the entered start and end, and the caller header. Disable **Book** and resource selection while the POST is pending. On `201`, show “Booking created.”, clear the start and end inputs, and refresh the selected list. If the refresh fails, show the list error alongside the success message. On a create error, retain the form values and show the corresponding message. Under the refresh-on-conflict option, reload the selected list on `409`. Under the manual recovery option, show a **Retry** action for failed reads and a **Refresh bookings** action for an unconfirmed POST. Do not automatically retry a POST.
+1. Load and display the resources by name in a selector labeled **Resource**. Initially show **Select a resource** with no resource selected and keep **Book** disabled. If there are no resources, show “No resources available.” and keep **Book** disabled.
+2. On selection, clear **Start** and **End** and remove the previous booking list in the same render, before sending the new bookings request. Display “Loading bookings…” until the request completes. Apply only the response to the most recent bookings request. In a Room A → Room B → Room A sequence, ignore the response to the first Room A request. Display only the bookings' start and end times, earliest start first, in `YYYY-MM-DD HH:mm:ss` in UTC. Show “No bookings for this resource.” on a successful empty result.
+3. Use the selector as the resource field. Provide date and time inputs labeled **Start** and **End**, with minute precision, and a **Book** button. Label the list and form **UTC**. The form shows numeric dates and 24-hour times as `YYYY-MM-DD HH:mm`. Send valid inputs with seconds set to `00` and an explicit `Z`. Validate **Start**, then **End**, then the range, and show only the corresponding first error from the table. If both fields are blank, show “Enter a valid start date and time.”
+4. For a valid form, send one POST with the selected resource, the entered start and end, and `X-User-Id` set to the configured demo caller. Disable **Book** and resource selection while the POST is pending. On `201`, show “Booking created.”, clear **Start** and **End**, and re-fetch the selected list. If the refresh fails, show the list error alongside the success message. On a create error, retain the form values and show the corresponding message. On `409`, also re-fetch the selected list.
+5. Keep **Book** disabled until the current resource's list has loaded successfully. For failed reads, show the corresponding message and a manual **Retry** action. For an unconfirmed POST, show **Refresh bookings** so the caller can check the list. Requests are never automatically retried.
 
 ## Requirements and acceptance criteria
 
-Each example starts from its stated fixture. For the API examples, `user-1` is seeded, `room-a` and `room-b` exist, and requests carry `X-User-Id: user-1`. Times below refer to 15 January 2027. Unless an offset is shown, abbreviated times in the examples are UTC and expand to RFC 3339 strings such as `2027-01-15T10:00:00Z`.
+Each example starts from its stated fixture. For the API examples, `room-a` and `room-b` exist, and POSTs carry `X-User-Id: user-1` unless specified otherwise. Times below refer to 15 January 2027 unless another date is given. Abbreviated times are UTC and expand to full wire strings such as `2027-01-15T10:00:00Z`.
 
 | ID | Requirement | Input and expected result |
 | --- | --- | --- |
-| REQ-01 | A user can create a booking for a resource. | With Room A empty, POST Room A with `10:00`–`11:00`. Expect one new booking persisted for Room A with caller `user-1` and those instants. Under the draft API expect `201`, an assigned ID, and the same booking in the next Room A GET. Room B's list stays empty. |
-| REQ-02 | The end time must be later than the start time. | With Room A empty, try `10:00`–`10:00` and `10:00`–`09:59` as separate requests. Both are rejected and Room A stays empty. Under the draft errors, each returns `422 invalid_time_range`. `10:00`–`10:01` succeeds. |
+| REQ-01 | A user can create a booking for a resource. | With Room A empty, POST Room A with `10:00`–`11:00`. Expect `201` with an assigned ID and one persisted booking for Room A with caller `user-1` and those instants. The next Room A GET includes the saved booking. Room B's list stays empty. |
+| REQ-02 | The end time must be later than the start time. | With Room A empty, try `10:00`–`10:00` and `10:00`–`09:59` separately. Each returns `422 invalid_time_range` and Room A stays empty. `10:00`–`10:01` returns `201`. With Room A booked `10:00`–`11:00`, independently try `10:30`–`10:30` and `10:45`–`10:30`. Both return `422 invalid_time_range`. In a fresh empty fixture, use `start_at=2027-01-15T11:00:00+01:00` and `end_at=2027-01-15T10:00:00Z`. Expect `422 invalid_time_range` because both represent the same instant. With the same start and `end_at=2027-01-15T10:30:00Z`, expect `201`. |
 | REQ-03 | Two bookings for the same resource must not overlap. | With Room A booked `10:00`–`11:00`, independently try `09:30`–`10:30`, `10:30`–`11:30`, `10:15`–`10:45`, `09:30`–`11:30`, and `10:00`–`11:00`. Every attempt is rejected and the original booking is the only one in Room A. Room B accepts `10:00`–`11:00` for the same caller. |
-| REQ-04 | A booking may start at the exact time another booking ends. | With Room A booked `10:00`–`11:00`, create `11:00`–`12:00` and then `09:00`–`10:00`. Both succeed. The Room A list contains all three bookings. |
-| REQ-05 | When overlapping requests arrive at the same time, exactly one succeeds. | With Room A empty, release two independently in-flight POSTs together from a client-side barrier, with `10:00`–`11:00` and `10:30`–`11:30`. Neither request waits for the other's response. Expect one success and one `409` in either order. After both finish, Room A contains exactly the booking returned by the winner. |
-| REQ-06 | A rejected overlapping request returns HTTP 409. | With Room A booked `10:00`–`11:00`, POST `10:30`–`11:30` for Room A. Expect HTTP `409`. Under the draft error shape expect `{"error":{"code":"booking_overlap"}}` and the overlap message on the screen. The losing request in REQ-05 also returns `409`. |
-| REQ-07 | Times are stored and compared as timezone-aware values. | Submit `2027-01-15T11:00:00+01:00`–`2027-01-15T12:00:00+01:00` to an empty Room A under the offset wire option. Read the stored values and verify they are timezone-aware and represent `10:00Z` and `11:00Z`. Under the UTC response option, both create and list return these UTC instants with `Z`. A Room A booking at `2027-01-15T05:30:00-05:00`–`2027-01-15T06:30:00-05:00` returns `409`. A Room A booking at `2027-01-15T06:00:00-05:00`–`2027-01-15T07:00:00-05:00` succeeds. A request using a start string without an offset returns `422 invalid_start_at` under the draft errors. |
+| REQ-04 | A booking may start at the exact time another booking ends. | With Room A booked `10:00`–`11:00`, create `11:00`–`12:00` and then `09:00`–`10:00`. Both return `201` and the Room A list contains all three bookings. See also the concurrent touching pair below. |
+| REQ-05 | When overlapping requests arrive at the same time, exactly one succeeds. | Send the overlapping pair in the concurrent acceptance examples below. Every round gives exactly one `201`, one `409`, and one persisted booking. |
+| REQ-06 | A rejected overlapping request returns HTTP 409. | With Room A booked `10:00`–`11:00`, POST `10:30`–`11:30` for Room A. Expect `409` and `{"error":{"code":"booking_overlap"}}`. The screen displays the overlap message. The losing request in REQ-05 also returns `409`. |
+| REQ-07 | Times are stored and compared as timezone-aware values. | Submit `2027-01-15T11:00:00+01:00`–`2027-01-15T12:00:00+01:00` to an empty Room A. Verify both columns have PostgreSQL type `timestamp with time zone` and store the instants `10:00Z` and `11:00Z`. Both create and list return these instants in UTC with `Z`. A Room A booking at `2027-01-15T05:30:00-05:00`–`2027-01-15T06:30:00-05:00` returns `409`. A Room A booking at `2027-01-15T06:00:00-05:00`–`2027-01-15T07:00:00-05:00` returns `201`. |
+
+For REQ-07, also use the Europe/Berlin daylight-saving change on 28 March 2027. On an empty resource, create `2027-03-28T01:30:00+01:00`–`2027-03-28T03:30:00+02:00`. Expect `201` and stored instants `2027-03-28T00:30:00Z`–`2027-03-28T01:30:00Z`, exactly one hour apart. On the same resource and date, `01:00Z`–`02:00Z` returns `409` and `01:30Z`–`02:30Z` returns `201`.
+
+### Concurrent acceptance examples
+
+Run each pair at least 50 times against real PostgreSQL, using separate database connections for the two requests. In each round, use a fresh, empty resource for both requests and release the two POSTs together without waiting for either response.
+
+| Pair | Expected result in every round |
+| --- | --- |
+| `10:00`–`11:00` and `10:30`–`11:30` | Exactly one `201` and one `409`, in either order. The resource has exactly one persisted booking, the one returned by the winner. |
+| `10:00`–`11:00` and `11:00`–`12:00` | Both return `201` and both bookings persist. |
+| `10:00`–`11:00` and `13:00`–`14:00` | Both return `201` and both bookings persist. |
 
-Two ranges for one resource overlap precisely when each starts before the other's end, comparing instants. This defines the required outcome for all ranges. The storage and concurrency mechanism is an implementation choice.
+The implementation pull request must show the overlapping-pair test failing at least once with overlap protection deliberately removed and record that run in its evidence.
 
 ## API and screen acceptance examples
 
-These examples follow the corresponding draft options above.
+Run screen examples in Vitest with `fetch` stubbed, as in the starter's `App.test.tsx`. Use stubbed error responses to verify the on-screen messages for API failures, including errors the screen's form cannot produce itself.
 
 | Input or action | Expected result |
 | --- | --- |
-| Seed rooms in order Room B then Room A. Give Room A bookings on 15 January starting at `14:00` and `10:00`, inserted in that order. Give Room B a booking at `12:00`. Load the screen and select Room A, then Room B. | The selector shows Room A then Room B. Room A shows `10:00` then `14:00`, each with its end time. Room B shows only its `12:00` booking. If a delayed Room A response arrives after the switch, the screen still shows only Room B. |
+| POST `{"end_at":"2027-01-15T11:00:00Z"}` with a valid caller and resource. Separately try a `null` start, then a numeric start, then an empty start string. | Missing, null, and numeric starts return `400 invalid_request`. The empty string returns `422 invalid_start_at`. |
+| POST to `room-missing` with no caller and a malformed body. Repeat with `X-User-Id: user-1`, then repeat with that header and a valid resource. Separately POST a valid range with an extra JSON field, and send both GETs with `X-User-Id: unknown`. | The first three requests return `400 missing_user_id`, `404 resource_not_found`, and `400 invalid_request`, respectively. The extra field is ignored and the valid POST returns `201`. Both GETs return `200` and ignore the header. |
+| Independently POST each of these `start_at` strings with `end_at` set to `2027-01-15T11:00:00Z` on an empty resource: `2027-01-15T10:00:00z`, `2027-01-15t10:00:00Z`, `2027-01-15T10:00:00-00:00`, `2027-01-15T10:00:60Z`, `2027-01-15T10:00:00.001Z`, `1999-01-15T10:00:00Z`, and `2027-01-15T10:00:00`. | Every request returns `422 invalid_start_at` and creates no booking. In a separate request with a valid start, using `2027-01-15T11:00:00.001Z` as `end_at` returns `422 invalid_end_at`. |
+| POST a malformed JSON body with a valid caller and resource. Separately POST a valid body with no caller header, with an unknown user ID, and with two `X-User-Id` headers. Then GET and POST bookings for `room-missing` with an otherwise valid request. | The malformed body and duplicate header return `400 invalid_request`. The missing and unknown caller return `400 missing_user_id` and `400 unknown_user_id`, respectively. Both unknown-resource requests return `404 resource_not_found`. No booking is added. Stub each error body in screen tests and expect the associated message from the table. |
+| On an empty resource, POST `2000-01-01T01:00:00+01:00`–`2000-01-01T00:01:00Z`. Separately POST `2099-12-31T23:59:59Z`–`2099-12-31T19:00:00-05:00`. | The first request returns `201` with start `2000-01-01T00:00:00Z`. The second returns `422 invalid_end_at` because the end instant equals the exclusive upper bound. |
+| Insert Room A bookings `14:00:05`–`15:00:06` and `10:00`–`11:00` in that order and a Room B booking `12:00`–`13:00`. Load the screen and select Room A, then Room B. | The selector shows Room A then Room B. Room A shows the `10:00:00`–`11:00:00` range before `14:00:05`–`15:00:06`, with the date on each timestamp. Room A's list is removed before the Room B request is sent. Room B shows only its `12:00:00`–`13:00:00` range, with dates. |
+| Select A, B, then A while the bookings requests remain pending. Resolve the third request, then the first A and the B requests, with distinguishable bookings. | The screen applies the third response and continues showing those bookings when the earlier responses arrive. |
 | Query resources with none seeded. In a separate fixture with an empty Room A, select Room A. | The first GET returns `200` with `{"resources":[]}` and the screen shows “No resources available.” The second fixture's booking GET returns `200` with `{"bookings":[]}`, and the screen shows “No bookings for this resource.” |
-| Submit Room A with UTC input `2027-01-15 11:00`–`2027-01-15 12:00` and seeded caller `user-1`. | The POST carries the caller header and sends `11:00:00Z` and `12:00:00Z` with the full dates. After success, the fields clear and the refreshed list includes the new range in UTC. |
-| Leave Start blank, then try a blank End with a valid Start, then try equal Start and End. | The screen sends no POST for any of the three submissions and shows the matching start, end, or range message. Direct API submissions with these invalid fields return the corresponding draft `422` code. |
-| POST a malformed JSON body, POST without the caller header, POST with an unknown user ID, and GET and POST bookings for `room-missing`. Exercise each failure independently. | The first three requests return the corresponding draft `400` errors. Both unknown-resource requests return the draft `404` error. The screen shows the table's message for each returned error. No booking is added. |
-| Show Room A's list, then have another caller book the proposed time before submitting. Separately, simulate failed reads and a POST response lost in transit. | The conflict shows the overlap message, retains the inputs, and refreshes the list. Failed reads show the applicable load error and allow retry. A lost POST response shows the unconfirmed-booking message, retains the inputs, and allows a list refresh without sending a second POST. |
-
-## Open questions
-
-1. **OQ-01 — Where does the screen get the seeded caller ID?** Use a fixed configured demo user, use a user picker backed by an agreed source of seeded IDs, or take an ID supplied in the page URL or entered by the caller. Which seeded users and resources should be provided, with which stable IDs and display names?
-2. **OQ-02 — Which endpoints require the caller header, and how should invalid caller IDs be handled?** Require it on create only or on all three endpoints. For a missing, blank, or unknown ID, use distinct `400` codes as drafted, a single validation error, or a `404` for an unknown seeded user. Should whitespace or multiple header values be rejected, trimmed, or handled in another documented way?
-3. **OQ-03 — Which API interface should clients depend on?** Approve the resource-scoped paths, string IDs, wrapped lists, draft field names, `200`/`201` success responses, coded error envelope, `404` for missing resources, and name-then-ID resource ordering, or use a flat create path with a resource ID in the body, numeric IDs, bare arrays, and/or the starter framework's error shape. Should resource ordering be case-sensitive, case-insensitive, or follow seed order?
-4. **OQ-04 — Which bookings should the screen list, in what order, and with which details?** Show all bookings or only upcoming/current bookings with an explicit cutoff and, if needed, a bounded window. Sort earliest first or latest first. Show the start and end alone or also show who booked. If caller details appear, choose the public field and its source.
-5. **OQ-05 — What time zone, wire format, and precision should clients use?** Use UTC on screen, a configured resource time zone, or the browser's local zone. For a zone with daylight-saving transitions, reject ambiguous/nonexistent local times or provide explicit disambiguation for repeated times and a defined treatment for skipped times. Accept offset-bearing RFC 3339 strings and normalize responses to UTC, accept UTC with `Z` only, or preserve explicit input offsets in responses. Choose minute or second form inputs, whole or fractional seconds on the wire, the supported date range, and whether out-of-precision inputs are rejected or normalized.
-6. **OQ-06 — What additional booking limits apply?** Allow all positive durations in the supported date range, including past bookings, or impose a past-time restriction, lead time, maximum duration, or advance-booking limit. If any apply, specify the boundary, clock reference, status, code, and screen copy.
-7. **OQ-07 — How are invalid create inputs reported?** Approve the draft statuses, codes, and copy, or use a uniform validation status and a field error list. Decide whether unknown JSON fields are ignored or rejected, whether missing or invalid fields are returned together or in a fixed order, and which failure takes priority when the caller, resource, and payload are invalid together.
-8. **OQ-08 — What screen route and interaction defaults should ship?** Use the root, replacing the starter health view, or use a dedicated booking route. Require explicit resource selection or preselect a resource. Clear the dates on selection change or carry them across resources. On success, clear or retain the form and re-fetch the list or update it from the create response. On conflict, refresh automatically or wait for a user action. Approve the draft labels and status copy or supply alternatives.
-9. **OQ-09 — How should the screen recover from request failures?** Approve the draft behavior and messages with manual read retry and refresh after an unconfirmed create, or specify an automatic read retry policy. For a failed booking-list read, keep booking disabled or allow the caller to submit. If automatic create retries are wanted, specify how the caller can determine the result of the original request without creating an additional booking.
+| Submit Room A with UTC input `2027-01-15 11:00`–`2027-01-15 12:00` under the default caller configuration. | The POST carries `X-User-Id: user-1` and sends `2027-01-15T11:00:00Z` and `2027-01-15T12:00:00Z`. After `201`, the screen shows “Booking created.”, clears both fields, and displays the re-fetched range as `2027-01-15 11:00:00`–`2027-01-15 12:00:00` in UTC. |
+| Submit with both fields blank. Next fill only Start, then fill End with the same time as Start. | The screen sends no POST for any submission. It shows the start, end, and range messages, respectively. |
+| Display Room A's list for `user-1`, then simulate `user-2` booking the proposed time before `user-1` submits. | The stubbed POST returns `409 booking_overlap`. The screen shows the overlap message, retains both inputs, and re-fetches the list, which includes the new booking. |
+| Separately simulate a failed resources read, a failed bookings read, and a POST response lost in transit. | Each failed read shows its load error and **Retry**. **Book** stays disabled while the current resource's list has not loaded. A lost POST response shows the unconfirmed-booking message, retains the inputs, and offers **Refresh bookings** without sending a second POST. |
[exit 0]
`````

`````text
$ cat -n docs/specs/booking-create.md
     1	# Create a booking
     2	
     3	The booking screen lets a caller see the existing bookings for a shared resource and book a time range. Authentication, editing, cancellation, and recurring bookings are out of scope.
     4	
     5	## Data
     6	
     7	| Entity | Data needed |
     8	| --- | --- |
     9	| User | A stable ID and display name in a seeded users table. |
    10	| Resource | A stable ID and display name. |
    11	| Booking | A stable ID, resource ID, caller's user ID, start instant, and end instant. Each booking refers to an existing resource and seeded user. The start and end columns are PostgreSQL `timestamp with time zone`. |
    12	
    13	A migration seeds users `user-1` (Alice) and `user-2` (Bob) and resources `room-a` (Room A) and `room-b` (Room B).
    14	
    15	On create, `X-User-Id` identifies the caller by their seeded user ID. The header is a placeholder for caller identification and provides no security. Anyone who knows a seeded ID can supply it.
    16	
    17	## API contract
    18	
    19	IDs are opaque strings. A create request has a JSON object body and `Content-Type: application/json`. The two GET requests have no body. Successful responses have JSON bodies. Only POST requires `X-User-Id`. Both GET endpoints ignore it.
    20	
    21	| Request | Successful response |
    22	| --- | --- |
    23	| `GET /api/resources` | `200 OK` with `{"resources":[{"id":"room-a","name":"Room A"}]}`. An empty result is `{"resources":[]}`. |
    24	| `GET /api/resources/{resource_id}/bookings` | `200 OK` with `{"bookings":[{"id":"booking-1","resource_id":"room-a","start_at":"2027-01-15T10:00:00Z","end_at":"2027-01-15T11:00:00Z"}]}`. An existing resource with no bookings returns `{"bookings":[]}`. |
    25	| `POST /api/resources/{resource_id}/bookings` | With `X-User-Id: user-1` and body `{"start_at":"2027-01-15T11:00:00Z","end_at":"2027-01-15T12:00:00Z"}`, returns `201 Created` and the saved booking, for example `{"id":"booking-2","resource_id":"room-a","start_at":"2027-01-15T11:00:00Z","end_at":"2027-01-15T12:00:00Z"}`. The resource comes from the path and the caller comes from the header. |
    26	
    27	The resource array sorts by name ascending and then ID ascending, using case-sensitive Unicode code point order. The booking array contains all bookings of the selected resource in ascending start-instant order. Booking responses omit the recorded user ID.
    28	
    29	### Time values
    30	
    31	Both `start_at` and `end_at` accept a valid date and time in the form `YYYY-MM-DDTHH:MM:SS` immediately followed by `Z`, `+HH:MM`, or `-HH:MM`. The API rejects lowercase `t` or `z`, a missing offset, the offset `-00:00`, second `60`, and fractional seconds. Each instant must be at or after `2000-01-01T00:00:00Z` and before `2100-01-01T00:00:00Z`, evaluated after applying the supplied offset. Invalid strings return the field's `422` code. The API rejects input outside the grammar, precision, or range without correction or rounding.
    32	
    33	Responses represent the same instants with whole seconds in UTC using `YYYY-MM-DDTHH:MM:SSZ`. The end must be later than the start when compared as instants. Any positive duration within the supported range is allowed, including past bookings. No requirement depends on the current time.
    34	
    35	Two valid ranges for the same resource overlap precisely when each starts before the other's end, comparing instants. The mechanism for preventing overlaps is an implementation choice.
    36	
    37	### Error contract and screen messages
    38	
    39	API errors listed below use the body `{"error":{"code":"<code>"}}`. A rejected POST leaves persisted bookings unchanged. POST reports only the first failure, checking the caller header, resource existence, body shape, start validity, end validity, time range, and overlap in that order. Unknown JSON fields are ignored.
    40	
    41	| Condition | HTTP status and code | Screen message |
    42	| --- | --- | --- |
    43	| POST supplies more than one `X-User-Id` header | `400 invalid_request` | “The booking request is invalid.” |
    44	| POST supplies no `X-User-Id` header or a single empty or whitespace-only value | `400 missing_user_id` | “No booking user was provided.” |
    45	| POST supplies a single nonblank `X-User-Id` value that does not exactly match a seeded ID, using case-sensitive comparison without trimming | `400 unknown_user_id` | “The booking user is unknown.” |
    46	| The resource ID in the bookings GET or POST does not exist | `404 resource_not_found` | “This resource is no longer available.” |
    47	| POST body is unreadable JSON, is not a JSON object, or lacks a string value for either required field. Missing, null, and other non-string field values fall here. | `400 invalid_request` | “The booking request is invalid.” |
    48	| The `start_at` string is empty or fails the time grammar or range | `422 invalid_start_at` | “Enter a valid start date and time.” |
    49	| The `end_at` string is empty or fails the time grammar or range | `422 invalid_end_at` | “Enter a valid end date and time.” |
    50	| Both time strings are valid and the end instant equals or precedes the start instant | `422 invalid_time_range` | “End time must be later than start time.” |
    51	| The valid range overlaps a booking for the same resource, including a booking created by the winner of a concurrent pair | `409 booking_overlap` | “This time overlaps an existing booking.” |
    52	| Resources fail to load for any other reason | Transport failure or unrecognized GET error | “Could not load resources.” |
    53	| Bookings fail to load for any other reason | Transport failure or unrecognized GET error | “Could not load bookings.” |
    54	| Create returns an unexpected failure or no response | Transport failure or unrecognized POST error | “Could not confirm the booking. Check the booking list before trying again.” |
    55	
    56	## Booking screen
    57	
    58	The screen replaces the starter health view at `/`. The `/api/health` endpoint stays. The screen uses the fixed caller ID from `VITE_DEMO_USER_ID`, which defaults to `user-1`.
    59	
    60	1. Load and display the resources by name in a selector labeled **Resource**. Initially show **Select a resource** with no resource selected and keep **Book** disabled. If there are no resources, show “No resources available.” and keep **Book** disabled.
    61	2. On selection, clear **Start** and **End** and remove the previous booking list in the same render, before sending the new bookings request. Display “Loading bookings…” until the request completes. Apply only the response to the most recent bookings request. In a Room A → Room B → Room A sequence, ignore the response to the first Room A request. Display only the bookings' start and end times, earliest start first, in `YYYY-MM-DD HH:mm:ss` in UTC. Show “No bookings for this resource.” on a successful empty result.
    62	3. Use the selector as the resource field. Provide date and time inputs labeled **Start** and **End**, with minute precision, and a **Book** button. Label the list and form **UTC**. The form shows numeric dates and 24-hour times as `YYYY-MM-DD HH:mm`. Send valid inputs with seconds set to `00` and an explicit `Z`. Validate **Start**, then **End**, then the range, and show only the corresponding first error from the table. If both fields are blank, show “Enter a valid start date and time.”
    63	4. For a valid form, send one POST with the selected resource, the entered start and end, and `X-User-Id` set to the configured demo caller. Disable **Book** and resource selection while the POST is pending. On `201`, show “Booking created.”, clear **Start** and **End**, and re-fetch the selected list. If the refresh fails, show the list error alongside the success message. On a create error, retain the form values and show the corresponding message. On `409`, also re-fetch the selected list.
    64	5. Keep **Book** disabled until the current resource's list has loaded successfully. For failed reads, show the corresponding message and a manual **Retry** action. For an unconfirmed POST, show **Refresh bookings** so the caller can check the list. Requests are never automatically retried.
    65	
    66	## Requirements and acceptance criteria
    67	
    68	Each example starts from its stated fixture. For the API examples, `room-a` and `room-b` exist, and POSTs carry `X-User-Id: user-1` unless specified otherwise. Times below refer to 15 January 2027 unless another date is given. Abbreviated times are UTC and expand to full wire strings such as `2027-01-15T10:00:00Z`.
    69	
    70	| ID | Requirement | Input and expected result |
    71	| --- | --- | --- |
    72	| REQ-01 | A user can create a booking for a resource. | With Room A empty, POST Room A with `10:00`–`11:00`. Expect `201` with an assigned ID and one persisted booking for Room A with caller `user-1` and those instants. The next Room A GET includes the saved booking. Room B's list stays empty. |
    73	| REQ-02 | The end time must be later than the start time. | With Room A empty, try `10:00`–`10:00` and `10:00`–`09:59` separately. Each returns `422 invalid_time_range` and Room A stays empty. `10:00`–`10:01` returns `201`. With Room A booked `10:00`–`11:00`, independently try `10:30`–`10:30` and `10:45`–`10:30`. Both return `422 invalid_time_range`. In a fresh empty fixture, use `start_at=2027-01-15T11:00:00+01:00` and `end_at=2027-01-15T10:00:00Z`. Expect `422 invalid_time_range` because both represent the same instant. With the same start and `end_at=2027-01-15T10:30:00Z`, expect `201`. |
    74	| REQ-03 | Two bookings for the same resource must not overlap. | With Room A booked `10:00`–`11:00`, independently try `09:30`–`10:30`, `10:30`–`11:30`, `10:15`–`10:45`, `09:30`–`11:30`, and `10:00`–`11:00`. Every attempt is rejected and the original booking is the only one in Room A. Room B accepts `10:00`–`11:00` for the same caller. |
    75	| REQ-04 | A booking may start at the exact time another booking ends. | With Room A booked `10:00`–`11:00`, create `11:00`–`12:00` and then `09:00`–`10:00`. Both return `201` and the Room A list contains all three bookings. See also the concurrent touching pair below. |
    76	| REQ-05 | When overlapping requests arrive at the same time, exactly one succeeds. | Send the overlapping pair in the concurrent acceptance examples below. Every round gives exactly one `201`, one `409`, and one persisted booking. |
    77	| REQ-06 | A rejected overlapping request returns HTTP 409. | With Room A booked `10:00`–`11:00`, POST `10:30`–`11:30` for Room A. Expect `409` and `{"error":{"code":"booking_overlap"}}`. The screen displays the overlap message. The losing request in REQ-05 also returns `409`. |
    78	| REQ-07 | Times are stored and compared as timezone-aware values. | Submit `2027-01-15T11:00:00+01:00`–`2027-01-15T12:00:00+01:00` to an empty Room A. Verify both columns have PostgreSQL type `timestamp with time zone` and store the instants `10:00Z` and `11:00Z`. Both create and list return these instants in UTC with `Z`. A Room A booking at `2027-01-15T05:30:00-05:00`–`2027-01-15T06:30:00-05:00` returns `409`. A Room A booking at `2027-01-15T06:00:00-05:00`–`2027-01-15T07:00:00-05:00` returns `201`. |
    79	
    80	For REQ-07, also use the Europe/Berlin daylight-saving change on 28 March 2027. On an empty resource, create `2027-03-28T01:30:00+01:00`–`2027-03-28T03:30:00+02:00`. Expect `201` and stored instants `2027-03-28T00:30:00Z`–`2027-03-28T01:30:00Z`, exactly one hour apart. On the same resource and date, `01:00Z`–`02:00Z` returns `409` and `01:30Z`–`02:30Z` returns `201`.
    81	
    82	### Concurrent acceptance examples
    83	
    84	Run each pair at least 50 times against real PostgreSQL, using separate database connections for the two requests. In each round, use a fresh, empty resource for both requests and release the two POSTs together without waiting for either response.
    85	
    86	| Pair | Expected result in every round |
    87	| --- | --- |
    88	| `10:00`–`11:00` and `10:30`–`11:30` | Exactly one `201` and one `409`, in either order. The resource has exactly one persisted booking, the one returned by the winner. |
    89	| `10:00`–`11:00` and `11:00`–`12:00` | Both return `201` and both bookings persist. |
    90	| `10:00`–`11:00` and `13:00`–`14:00` | Both return `201` and both bookings persist. |
    91	
    92	The implementation pull request must show the overlapping-pair test failing at least once with overlap protection deliberately removed and record that run in its evidence.
    93	
    94	## API and screen acceptance examples
    95	
    96	Run screen examples in Vitest with `fetch` stubbed, as in the starter's `App.test.tsx`. Use stubbed error responses to verify the on-screen messages for API failures, including errors the screen's form cannot produce itself.
    97	
    98	| Input or action | Expected result |
    99	| --- | --- |
   100	| POST `{"end_at":"2027-01-15T11:00:00Z"}` with a valid caller and resource. Separately try a `null` start, then a numeric start, then an empty start string. | Missing, null, and numeric starts return `400 invalid_request`. The empty string returns `422 invalid_start_at`. |
   101	| POST to `room-missing` with no caller and a malformed body. Repeat with `X-User-Id: user-1`, then repeat with that header and a valid resource. Separately POST a valid range with an extra JSON field, and send both GETs with `X-User-Id: unknown`. | The first three requests return `400 missing_user_id`, `404 resource_not_found`, and `400 invalid_request`, respectively. The extra field is ignored and the valid POST returns `201`. Both GETs return `200` and ignore the header. |
   102	| Independently POST each of these `start_at` strings with `end_at` set to `2027-01-15T11:00:00Z` on an empty resource: `2027-01-15T10:00:00z`, `2027-01-15t10:00:00Z`, `2027-01-15T10:00:00-00:00`, `2027-01-15T10:00:60Z`, `2027-01-15T10:00:00.001Z`, `1999-01-15T10:00:00Z`, and `2027-01-15T10:00:00`. | Every request returns `422 invalid_start_at` and creates no booking. In a separate request with a valid start, using `2027-01-15T11:00:00.001Z` as `end_at` returns `422 invalid_end_at`. |
   103	| POST a malformed JSON body with a valid caller and resource. Separately POST a valid body with no caller header, with an unknown user ID, and with two `X-User-Id` headers. Then GET and POST bookings for `room-missing` with an otherwise valid request. | The malformed body and duplicate header return `400 invalid_request`. The missing and unknown caller return `400 missing_user_id` and `400 unknown_user_id`, respectively. Both unknown-resource requests return `404 resource_not_found`. No booking is added. Stub each error body in screen tests and expect the associated message from the table. |
   104	| On an empty resource, POST `2000-01-01T01:00:00+01:00`–`2000-01-01T00:01:00Z`. Separately POST `2099-12-31T23:59:59Z`–`2099-12-31T19:00:00-05:00`. | The first request returns `201` with start `2000-01-01T00:00:00Z`. The second returns `422 invalid_end_at` because the end instant equals the exclusive upper bound. |
   105	| Insert Room A bookings `14:00:05`–`15:00:06` and `10:00`–`11:00` in that order and a Room B booking `12:00`–`13:00`. Load the screen and select Room A, then Room B. | The selector shows Room A then Room B. Room A shows the `10:00:00`–`11:00:00` range before `14:00:05`–`15:00:06`, with the date on each timestamp. Room A's list is removed before the Room B request is sent. Room B shows only its `12:00:00`–`13:00:00` range, with dates. |
   106	| Select A, B, then A while the bookings requests remain pending. Resolve the third request, then the first A and the B requests, with distinguishable bookings. | The screen applies the third response and continues showing those bookings when the earlier responses arrive. |
   107	| Query resources with none seeded. In a separate fixture with an empty Room A, select Room A. | The first GET returns `200` with `{"resources":[]}` and the screen shows “No resources available.” The second fixture's booking GET returns `200` with `{"bookings":[]}`, and the screen shows “No bookings for this resource.” |
   108	| Submit Room A with UTC input `2027-01-15 11:00`–`2027-01-15 12:00` under the default caller configuration. | The POST carries `X-User-Id: user-1` and sends `2027-01-15T11:00:00Z` and `2027-01-15T12:00:00Z`. After `201`, the screen shows “Booking created.”, clears both fields, and displays the re-fetched range as `2027-01-15 11:00:00`–`2027-01-15 12:00:00` in UTC. |
   109	| Submit with both fields blank. Next fill only Start, then fill End with the same time as Start. | The screen sends no POST for any submission. It shows the start, end, and range messages, respectively. |
   110	| Display Room A's list for `user-1`, then simulate `user-2` booking the proposed time before `user-1` submits. | The stubbed POST returns `409 booking_overlap`. The screen shows the overlap message, retains both inputs, and re-fetches the list, which includes the new booking. |
   111	| Separately simulate a failed resources read, a failed bookings read, and a POST response lost in transit. | Each failed read shows its load error and **Retry**. **Book** stays disabled while the current resource's list has not loaded. A lost POST response shows the unconfirmed-booking message, retains the inputs, and offers **Refresh bookings** without sending a second POST. |
[exit 0]
`````

`````text
$ sed -n 1,60p reviews/booking-create/spec-round-1.md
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
[exit 0]
`````

`````text
$ grep -n '^## \|^### ' reviews/booking-create/spec-round-1.md
11:## Summary
25:## Findings
27:### SPEC-001: The REQ-05 acceptance test cannot show that exactly one concurrent request succeeds
42:### SPEC-002: No case for concurrent requests that touch or do not overlap
58:### SPEC-003: A zero-length or reversed range inside an existing booking meets both the 422 and 409 rules
69:### SPEC-004: REQ-02 and the equal-time boundary are never tested with different offsets
80:### SPEC-005: REQ-07's acceptance criteria only exist under one OQ-05 option
91:### SPEC-006: The error table settles OQ-05 and OQ-07 choices that the open questions leave open
102:### SPEC-007: Error rows overlap, and some cannot be tested as written
117:### SPEC-008: The screen section depends on open questions it does not name, and one choice contradicts OQ-09
133:### SPEC-009: The caller-identity design is stated as fact, not offered as an option
149:### SPEC-010: Fixed 2027 dates break if OQ-06 adds a past-time limit
160:### SPEC-011: The display format cannot show the precision the API accepts, and two screen rules cannot be tested
174:### SPEC-012: No example crosses a daylight-saving change
185:### SPEC-013: "Accept RFC 3339" covers forms the spec does not address
202:### SPEC-014: Fixture gaps in the screen examples
216:## Out of scope
224:## Counts
[exit 0]
`````

`````text
$ sed -n 1,50p evidence/booking-create/P06.md
# P06 run record

- Prompt ID: `P06`
- Role: `reviewer`
- Agent and model: Claude Code (Claude Opus 5.5)
- Base commit SHA: `dad73d102d56963b30e817328072d62f76961dc5` (`spec/booking-create`, pull request #2 "Spec: create a booking"). The spec was last changed in `b8e8131ca595eff88b21ab9393841688e76974ad`.
- Review file: `reviews/booking-create/spec-round-1.md`
- Resulting commit: the commit that adds this file and `spec-round-1.md` ("review(spec): round 1 findings"). Its SHA is not known while this file is being written. See `git log -- evidence/booking-create/P06.md`. The push and the pull request comment come after that commit and are not recorded here. The session transcript records them.

## Notes on the record

- The task was a reading-only review of a specification. No application code exists for it yet, so nothing was built, run or tested. Every finding is `inferred`.
- The session first ran these commands. Their output is copied below exactly as the tool showed it:
  - `cat docs/conventions.md`
  - `gh pr list --state open`
  - `git fetch --all`
  - `git checkout spec/booking-create`
  - `git rev-parse HEAD`
  - the `git log`/`git diff` listing
  - `gh pr view 2`
  - the `ls` of `reviews/` and `evidence/`
  - `cat -n` of the spec
  - reads of `reviews/starter/round-3.md`, `reviews/starter/round-1.md` and `evidence/starter/P13-attempt-02.md`, used as format references
  - reads of `evidence/booking-create/P05.md`
  - a `grep` of the P05 commands
  - reads of the starter migration, `backend/app/main.py`, `frontend/src/App.tsx` and `README.md`
- The `fetch` and `checkout` steps are shown with their original output. The read-only commands were run again at the same commit when this record was written, so the full output below is byte-exact. While the record was being generated it was written to a scratch file outside the repository, which is why the final `git status` lists only `reviews/booking-create/`.
- `CLAUDE.md` was already loaded into the session as project instructions, so it was not `cat`-ed.
- Output from long format-reference files is limited to the line ranges that were read, as shown in each command.
- One edit was made with a script after the review was written. The summary and the counts table first said "7 Medium and 7 Low". The correct figures, 6 Medium and 8 Low, were checked by counting the `Severity` lines (see the last command).

## Commands and output

````text
$ git fetch --all 2>&1 | tail -3
From https://github.com/nashorn74/verified-agentic-coding-sample
 * [new branch]      spec/booking-create -> origin/spec/booking-create
[exit 0]
````

````text
$ git checkout spec/booking-create
Switched to a new branch 'spec/booking-create'
branch 'spec/booking-create' set up to track 'origin/spec/booking-create'.
[exit 0]
````

````text
$ cat docs/conventions.md
# Repository conventions
[exit 0]
`````

`````text
$ tail -40 evidence/booking-create/P05-attempt-02.md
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
[exit 0]
`````

`````text
$ git show -s --format='%H%n%B' 38a9907 14883ed
38a990754aa4ecf18572deb110a36775f2a30c61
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

14883eda4b0f6319e99bab3dac7013d810e259e1
docs(prompts): restore the original P05 prompt

Role: developer
Agent: none

[exit 0]
`````

`````text
$ grep -n -i -E 'option|OQ-|open question|draft|candidate|under the |subject to' docs/specs/booking-create.md
108:| Submit Room A with UTC input `2027-01-15 11:00`–`2027-01-15 12:00` under the default caller configuration. | The POST carries `X-User-Id: user-1` and sends `2027-01-15T11:00:00Z` and `2027-01-15T12:00:00Z`. After `201`, the screen shows “Booking created.”, clears both fields, and displays the re-fetched range as `2027-01-15 11:00:00`–`2027-01-15 12:00:00` in UTC. |
[exit 0]
`````

`````text
$ for i in 01 02 03 04 05 06 07; do s=$(grep "^| REQ-$i |" docs/specs/booking-create.md | awk -F'|' '{print $3}' | sed 's/^ *//;s/ *$//'); echo "REQ-$i spec: $s"; done; grep -n -A1 'REQ-0[1-7]' docs/prompts/P05.md
REQ-01 spec: A user can create a booking for a resource.
REQ-02 spec: The end time must be later than the start time.
REQ-03 spec: Two bookings for the same resource must not overlap.
REQ-04 spec: A booking may start at the exact time another booking ends.
REQ-05 spec: When overlapping requests arrive at the same time, exactly one succeeds.
REQ-06 spec: A rejected overlapping request returns HTTP 409.
REQ-07 spec: Times are stored and compared as timezone-aware values.
17:- REQ-01 A user can create a booking for a resource.
18:- REQ-02 The end time must be later than the start time.
19:- REQ-03 Two bookings for the same resource must not overlap.
20:- REQ-04 A booking may start at the exact time another booking ends.
21:- REQ-05 When overlapping requests arrive at the same time, exactly one
22-  succeeds.
23:- REQ-06 A rejected overlapping request returns HTTP 409.
24:- REQ-07 Times are stored and compared as timezone-aware values.
25-
[exit 0]
`````

`````text
$ grep -n -i -E 'unclear|conflict|assumption|final message' evidence/booking-create/P05-attempt-02.md | head -20
37:Implement exactly what the spec says and write tests for each requirement. List assumptions explicitly for the developer. Make small commits that follow the conventions and save run evidence for each prompt.
468:One limitation: the developer's original requirement text is not in the repository. `evidence/booking-create/P05.md` does not quote the builder prompt. I took REQ-01 to REQ-07 as the developer's requirements, as `docs/specs/booking-create.md:5` says ("capture the agreed behavior"), and treated everything else in the spec as drafted by the builder. Findings that depend on this assumption say so in their confidence.
600:- How to verify: Choose a past-time restriction in OQ-06 and run the line 64 example with a real clock after 15 January 2027. It conflicts with the restriction.
610:  - Line 55 shows times as `YYYY-MM-DD HH:mm`, but line 29 says the API accepts seconds. Line 55 then asks the screen to "display sufficient precision to distinguish list entries that the API permits at finer resolutions, subject to OQ-05". Bookings created through the API at `10:00:00Z`–`10:00:30Z` and `10:00:30Z`–`10:01:00Z` are both valid and touching, but they would show as `10:00–10:00` and `10:00–10:01`. The two sentences conflict. The second sentence does not say what to show, so it cannot be tested.
612:  - Line 54, "Ignore responses for a resource selection that is no longer current, including when a user switches away and back": in an A → B → A sequence, it is unclear whether the first A response counts as current once A is selected again. Two reasonable implementations disagree.
707:unclear or two decisions conflict, do not choose; list it in your final
746:The draft error body is `{"error":{"code":"<code>"}}`. The screen maps the code to fixed display text. A rejected create leaves the persisted bookings unchanged. REQ-06 fixes the conflict status. OQ-02, OQ-03, OQ-06, OQ-07, and OQ-09 cover the remaining error choices. Validation examples assume the other request inputs are valid.
769:4. On submit, validate the form and use the messages in the error table. For a valid form, send one POST with the selected resource, the entered start and end, and the caller header. Disable **Book** and resource selection while the POST is pending. On `201`, show “Booking created.”, clear the start and end inputs, and refresh the selected list. If the refresh fails, show the list error alongside the success message. On a create error, retain the form values and show the corresponding message. Under the refresh-on-conflict option, reload the selected list on `409`. Under the manual recovery option, show a **Retry** action for failed reads and a **Refresh bookings** action for an unconfirmed POST. Do not automatically retry a POST.
798:| Show Room A's list, then have another caller book the proposed time before submitting. Separately, simulate failed reads and a POST response lost in transit. | The conflict shows the overlap message, retains the inputs, and refreshes the list. Failed reads show the applicable load error and allow retry. A lost POST response shows the unconfirmed-booking message, retains the inputs, and allows a list refresh without sending a second POST. |
809:8. **OQ-08 — What screen route and interaction defaults should ship?** Use the root, replacing the starter health view, or use a dedicated booking route. Require explicit resource selection or preselect a resource. Clear the dates on selection change or carry them across resources. On success, clear or retain the form and re-fetch the list or update it from the create response. On conflict, refresh automatically or wait for a user action. Approve the draft labels and status copy or supply alternatives.
[exit 0]
`````

`````text
$ cat <scratchpad>/timecheck.py
from datetime import datetime, timezone
from zoneinfo import ZoneInfo
p = lambda s: datetime.fromisoformat(s)
Z = timezone.utc
def u(s): return p(s).astimezone(Z).isoformat()
print("2027-03-28 weekday:", p("2027-03-28T00:00:00+00:00").strftime("%A"))
b = ZoneInfo("Europe/Berlin")
print("Berlin 00:59Z ->", p("2027-03-28T00:59:00+00:00").astimezone(b).isoformat(), "| 01:00Z ->", p("2027-03-28T01:00:00+00:00").astimezone(b).isoformat())
print("DST start, end:", u("2027-03-28T01:30:00+01:00"), u("2027-03-28T03:30:00+02:00"), "len", p("2027-03-28T03:30:00+02:00")-p("2027-03-28T01:30:00+01:00"))
s,e = p("2027-03-28T00:30:00+00:00"), p("2027-03-28T01:30:00+00:00")
ov = lambda a,b,c,d: a<d and c<b
print("01:00Z-02:00Z overlaps:", ov(s,e,p("2027-03-28T01:00:00+00:00"),p("2027-03-28T02:00:00+00:00")))
print("01:30Z-02:30Z overlaps:", ov(s,e,p("2027-03-28T01:30:00+00:00"),p("2027-03-28T02:30:00+00:00")))
print("REQ-02 11:00+01:00 vs 10:00Z equal:", p("2027-01-15T11:00:00+01:00")==p("2027-01-15T10:00:00+00:00"), "| 10:30Z later:", p("2027-01-15T10:30:00+00:00")>p("2027-01-15T11:00:00+01:00"))
print("REQ-07:", u("2027-01-15T11:00:00+01:00"), u("2027-01-15T12:00:00+01:00"))
r = (p("2027-01-15T10:00:00+00:00"), p("2027-01-15T11:00:00+00:00"))
print("05:30-05:00..06:30-05:00 overlaps 10-11Z:", ov(*r, p("2027-01-15T05:30:00-05:00"), p("2027-01-15T06:30:00-05:00")))
print("06:00-05:00..07:00-05:00 overlaps 10-11Z:", ov(*r, p("2027-01-15T06:00:00-05:00"), p("2027-01-15T07:00:00-05:00")))
print("lower bound:", u("2000-01-01T01:00:00+01:00"), "| upper:", u("2099-12-31T19:00:00-05:00"))
[exit 0]
`````

`````text
$ python3 -I <scratchpad>/timecheck.py
2027-03-28 weekday: Sunday
Berlin 00:59Z -> 2027-03-28T01:59:00+01:00 | 01:00Z -> 2027-03-28T03:00:00+02:00
DST start, end: 2027-03-28T00:30:00+00:00 2027-03-28T01:30:00+00:00 len 1:00:00
01:00Z-02:00Z overlaps: True
01:30Z-02:30Z overlaps: False
REQ-02 11:00+01:00 vs 10:00Z equal: True | 10:30Z later: True
REQ-07: 2027-01-15T10:00:00+00:00 2027-01-15T11:00:00+00:00
05:30-05:00..06:30-05:00 overlaps 10-11Z: True
06:00-05:00..07:00-05:00 overlaps 10-11Z: False
lower bound: 2000-01-01T00:00:00+00:00 | upper: 2100-01-01T00:00:00+00:00
[exit 0]
`````

`````text
$ grep -n 'Room B then Room A' docs/specs/booking-create.md
[exit 1]
`````

`````text
$ grep -n -i 'Room A then Room B\|by name\|sorts by name' docs/specs/booking-create.md
27:The resource array sorts by name ascending and then ID ascending, using case-sensitive Unicode code point order. The booking array contains all bookings of the selected resource in ascending start-instant order. Booking responses omit the recorded user ID.
60:1. Load and display the resources by name in a selector labeled **Resource**. Initially show **Select a resource** with no resource selected and keep **Book** disabled. If there are no resources, show “No resources available.” and keep **Book** disabled.
105:| Insert Room A bookings `14:00:05`–`15:00:06` and `10:00`–`11:00` in that order and a Room B booking `12:00`–`13:00`. Load the screen and select Room A, then Room B. | The selector shows Room A then Room B. Room A shows the `10:00:00`–`11:00:00` range before `14:00:05`–`15:00:06`, with the date on each timestamp. Room A's list is removed before the Room B request is sent. Room B shows only its `12:00:00`–`13:00:00` range, with dates. |
[exit 0]
`````

`````text
$ git diff dad73d1 HEAD -- docs/specs/booking-create.md | grep -n 'Seed rooms in order\|Insert Room A bookings'
136:-| Seed rooms in order Room B then Room A. Give Room A bookings on 15 January starting at `14:00` and `10:00`, inserted in that order. Give Room B a booking at `12:00`. Load the screen and select Room A, then Room B. | The selector shows Room A then Room B. Room A shows `10:00` then `14:00`, each with its end time. Room B shows only its `12:00` booking. If a delayed Room A response arrives after the switch, the screen still shows only Room B. |
142:+| Insert Room A bookings `14:00:05`–`15:00:06` and `10:00`–`11:00` in that order and a Room B booking `12:00`–`13:00`. Load the screen and select Room A, then Room B. | The selector shows Room A then Room B. Room A shows the `10:00:00`–`11:00:00` range before `14:00:05`–`15:00:06`, with the date on each timestamp. Room A's list is removed before the Room B request is sent. Room B shows only its `12:00:00`–`13:00:00` range, with dates. |
[exit 0]
`````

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

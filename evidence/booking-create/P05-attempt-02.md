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

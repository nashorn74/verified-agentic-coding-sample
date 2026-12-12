# Booking-create specification review, round 3 (verification)

- Reviewed commit: `7f56c8bbc20ffea964dee7eef9618cc3aaeb4d44` (branch `spec/booking-create`, pull request "Spec: create a booking")
- Range checked: `7d7fafc..7f56c8b`. Line numbers below refer to `docs/specs/booking-create.md` at the reviewed commit.
- Inputs read: `reviews/booking-create/spec-decisions.md` (Round 2 section), the spec diff in the range, and spec lines 9–27, 68 and 92–112 for context.
- Role: reviewer
- Agent: Claude Code (Claude Opus 5.5)
- Evidence: [`evidence/booking-create/P06-attempt-03.md`](../../evidence/booking-create/P06-attempt-03.md)
- Scope: This round checks only the SPEC-015 change. It does not reopen SPEC-001 to SPEC-014 or any decision.
- Basis: The commit-range, diff, exact-text and ordering checks were `executed` (`git` and a Python script run with `python3 -I`, both in the evidence file). SPEC-016 is `inferred`, from reading lines 13, 68 and 105 together.

## Commits in the range

| Commit | Role | Subject | Files |
| --- | --- | --- | --- |
| `cf4d932` | developer | decision(spec): resolve spec review round 2 | `reviews/booking-create/spec-decisions.md` (+32) |
| `9f058f3` | builder | docs(spec): add a resource ordering example (`Finding: SPEC-015`) | `docs/specs/booking-create.md` (+1) |
| `7f56c8b` | builder | evidence(booking): P05 attempt 3 run record | `evidence/booking-create/P05-attempt-03.md` (new, +429) |

The builder's two commits change only `docs/specs/booking-create.md` and add `evidence/booking-create/P05-attempt-03.md`. The only other commit is the developer's decision commit `cf4d932`, which is expected. Both builder commits carry `Role: builder`.

## SPEC-015: resolved

**Diff.** `git diff --numstat 7d7fafc..7f56c8b -- docs/specs/booking-create.md` gives `1 0`: one line added, none removed. That line is the only `+` or `-` content line in the zero-context diff. No other spec text changed.

**Text and placement.** The added line at `:105` is byte-identical to the row in the SPEC-015 decision, once the decision's two-space list indent is removed. The next line, `:106`, is the only line in the spec that begins `| Insert Room A bookings`. The new row is directly above it.

**Expected order under the rule at `:27`** (name ascending, then ID ascending, case-sensitive Unicode code point order):

| Comparison | First differing position | Result |
| --- | --- | --- |
| `Lobby` vs `Room A` | index 0: `L` U+004C < `R` U+0052 | `Lobby` first |
| `Lobby` vs `Room B` | index 0: `L` U+004C < `R` U+0052 | `Lobby` first |
| `Room A` vs `Room B` | index 5: `A` U+0041 < `B` U+0042 | `Room A` before `Room B` |
| `Lobby` = `Lobby` (tie), so compare IDs `room-y` vs `room-z` | index 5: `y` U+0079 < `z` U+007A | `room-y` before `room-z` |

Result: `room-y` (Lobby), `room-z` (Lobby), `room-a` (Room A), `room-b` (Room B). This matches `:105` (executed).

**The example can fail incorrect orderings.** The expected order is `room-y, room-z, room-a, room-b`.

| Implementation | Order it returns | Fails the example |
| --- | --- | --- |
| Insertion order | `room-b, room-z, room-a, room-y` | yes |
| ID order | `room-a, room-b, room-y, room-z` | yes |
| Name only, ties left in insertion order | `room-z, room-y, room-a, room-b` | yes (tests the ID tie-break) |
| Name ascending, then ID descending | `room-z, room-y, room-a, room-b` | yes |

These results are executed. The example still fails insertion and ID order if `room-a` and `room-b` already exist from the seed and only the two Lobby rows are added (see SPEC-016). Insertion order then gives `room-a, room-b, room-z, room-y`, and ID order gives `room-a, room-b, room-y, room-z`.

## New findings

### SPEC-016: The new example inserts resources that the API example fixture already contains

- Requirement: The resource ordering rule at `:27`, tested by the SPEC-015 example at `:105`. Each example starts from its stated fixture (`:68`).
- Location: `docs/specs/booking-create.md:105`, with `:13` and `:68`
- Claim: `:105` says "In a test database, insert resources `room-b` (Room B), `room-z` (Lobby), `room-a` (Room A), and `room-y` (Lobby) in that order." However, `:68` says "For the API examples, `room-a` and `room-b` exist", and `:13` has the migration seed both of them. Read literally, inserting `room-b` and `room-a` again conflicts with existing IDs. Unlike `:108` ("Query resources with none seeded"), the row does not say it starts without the seeded resources. A builder must guess between two setups: clear the seeded resources first, which keeps the stated insertion order, or insert only `room-z` and `room-y`. The second gives insertion order `room-a, room-b, room-z, room-y`.
- Evidence: The text of `:13`, `:68` and `:105`. This change introduced the conflict, because the row was added in `9f058f3`. The script in the evidence file shows that both setups still fail insertion order and ID order. The gap is therefore in fixture clarity, not in the example's power to catch wrong orderings.
- How to verify: Read `:68` and `:105` together. Then ask whether a test that follows `:105` literally can insert `room-b` against a database migrated per `:13` without a duplicate-key error.
- Severity: low
- Confidence: medium. A builder may reasonably read "In a test database" as a fresh, empty resources table. The spec does not say so.
- Basis: inferred

## Outside this round's scope (not a finding)

The example cannot tell case-sensitive code point order from a case-insensitive comparison. Comparing names case-insensitively, then IDs, also gives `room-y, room-z, room-a, room-b`. The same probably holds for a typical locale collation: every name and ID pair differs first at letters of the same case, apart from the shared `room-` prefix. This was true of the spec before this change. SPEC-015 did not ask for it to be tested, and this change did not introduce it, so it is noted here only for the developer.

## Status

SPEC-015 resolved. Remaining: SPEC-016 (low, fixture wording at `docs/specs/booking-create.md:105`).

# Booking-create specification review, round 4 (confirmation)

- Reviewed commit: `a1887bbb5f3695598123fb3a1a618e472ae4e778` (branch `spec/booking-create`, pull request "Spec: create a booking")
- Range checked: `66efff1..a1887bb`. Line numbers below refer to `docs/specs/booking-create.md` at the reviewed commit.
- Inputs read: `reviews/booking-create/spec-decisions.md` (Round 3 section, including the stopping decision), the commits and spec diff in the range, and spec lines 13, 27, 68, 105 and 108 for context.
- Role: reviewer
- Agent: Claude Code (Claude Opus 5.5)
- Evidence: [`evidence/booking-create/P06-attempt-04.md`](../../evidence/booking-create/P06-attempt-04.md)
- Scope: This round checks only the SPEC-016 change. It does not reopen SPEC-001 to SPEC-016 or any decision.
- Basis: All checks below were `executed` (`git` commands and a Python script run with `python3 -I`, all in the evidence file). The reading of how `:105` relates to `:68` is supported by the executed duplicate-ID check.

## Commits in the range

| Commit | Role | Subject | Files |
| --- | --- | --- | --- |
| `193a904` | developer | decision(spec): resolve spec review round 3 | `reviews/booking-create/spec-decisions.md` (+34) |
| `4930c96` | builder | docs(spec): start the ordering example with no resources (`Finding: SPEC-016`) | `docs/specs/booking-create.md` (+1 −1) |
| `a1887bb` | builder | evidence(booking): P05 attempt 4 run record | `evidence/booking-create/P05-attempt-04.md` (new, +399) |

The builder's two commits change only `docs/specs/booking-create.md` and add `evidence/booking-create/P05-attempt-04.md`. Both carry `Role: builder`. The only other commit is the developer's decision commit `193a904`, which is expected.

## SPEC-016: resolved

**Diff.** `git diff --numstat 66efff1..a1887bb -- docs/specs/booking-create.md` gives `1 1`: one line changed. The zero-context diff has exactly one `-` and one `+` content line, both at `:105`. The word diff shows the only change is `database,` → `database with no resources,`. No other spec text changed.

**Wording.** `:105` now begins "In a test database with no resources, insert resources", which matches the replacement in the SPEC-016 decision exactly.

**Fixture conflict removed.**

- `:68` says "Each example starts from its stated fixture. For the API examples, `room-a` and `room-b` exist". The row now states its own fixture, a database with no resources, in the same way `:108` does ("Query resources with none seeded"). The row's stated fixture takes precedence over the default, so the two lines no longer conflict.
- `:13` has a migration seed `room-a` and `room-b`. The row now says the database has no resources, so a test must start without those seeded rows. Inserting `room-b` and `room-a` into that database creates no duplicate IDs. The executed check shows two duplicates (`room-a`, `room-b`) against a seeded database and none against an empty one. The four inserted IDs are unique among themselves.
- The insertion order is now unambiguous: `room-b`, `room-z`, `room-a`, `room-y`.

**Expected order unchanged.** The expected-order cell of `:105` is byte-identical before and after the change (executed `diff`, empty). Sorting the inserted rows by name and then ID, in code point order per `:27`, gives `room-y, room-z, room-a, room-b`, which matches the row (executed).

## New findings

None. The change introduced no new issue.

## Status

SPEC-016 resolved, no new findings. Approved for merge.

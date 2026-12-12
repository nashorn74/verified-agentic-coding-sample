# Booking-create specification review, round 2 (verification)

- Reviewed commit: `14883eda4b0f6319e99bab3dac7013d810e259e1` (branch `spec/booking-create`, pull request #2 "Spec: create a booking")
- File under review: `docs/specs/booking-create.md`, last changed in `38a990754aa4ecf18572deb110a36775f2a30c61` ("docs(spec): resolve review round 1"). The diff checked is `dad73d1..14883ed` for that file. Line numbers below refer to the spec at the reviewed commit.
- Inputs read: `reviews/booking-create/spec-decisions.md`, `docs/prompts/P05.md` (the restored version from `14883ed`), `docs/prompts/P05-attempt-02.md`, `reviews/booking-create/spec-round-1.md`
- Role: reviewer
- Agent: Claude Code (Claude Opus 5.5)
- Evidence: [`evidence/booking-create/P06-attempt-02.md`](../../evidence/booking-create/P06-attempt-02.md)
- Scope: This is a verification round. It checks the revision against the decisions. It does not reopen round 1 findings or the developer's decisions.
- Basis: Mostly `inferred` (reading the spec against the decisions). Two checks were `executed`: a `grep` of the spec for leftover option wording, and a Python script that recomputes every offset, daylight-saving, boundary and overlap result in the new examples. Both are in the evidence file.

## Fix-now findings

| ID | Result | Spec line that shows it |
| --- | --- | --- |
| SPEC-001 | resolved | `:84` runs each pair at least 50 times against real PostgreSQL with separate connections and a fresh empty resource per round. `:88` and `:76` require one `201`, one `409` and exactly one persisted booking in every round. `:92` requires the implementation PR to record the test failing with overlap protection removed. `:35` still leaves the mechanism to the implementation. (The P07 failing run can only be checked in the implementation PR.) |
| SPEC-002 | resolved | `:89` (`10:00`–`11:00` with `11:00`–`12:00`) and `:90` (`10:00`–`11:00` with `13:00`–`14:00`) both expect two `201`s in every round, under the repetition rule at `:84`. |
| SPEC-003 | resolved | `:35` limits the overlap definition to "two valid ranges". `:73` adds `10:30`–`10:30` and `10:45`–`10:30` against a `10:00`–`11:00` booking, both `422 invalid_time_range`. `:39` puts the range check before the overlap check. |
| SPEC-004 | resolved | `:73` adds `11:00:00+01:00`/`10:00:00Z` → `422 invalid_time_range` and `11:00:00+01:00`/`10:30:00Z` → `201`. `:33` and `:50` state that the end and start are compared as instants. |
| SPEC-005 | resolved | `:78` no longer depends on an option and checks that both columns are `timestamp with time zone` and hold `10:00Z`/`11:00Z`. `:11` defines the column type. |
| SPEC-006 | resolved | `:31` rejects out-of-grammar, out-of-precision and out-of-range input "without correction or rounding". `:48`–`:49` now match it. |
| SPEC-007 | resolved | `:43`–`:51` give each row one condition, with the check order at `:39`. `:100` adds `{"end_at":"2027-01-15T11:00:00Z"}` → `400 invalid_request`. |
| SPEC-008 | resolved | `:58`–`:64` state one screen behavior and contain no option labels or OQ references. |
| SPEC-011 | resolved | `:61` sets the list format to `YYYY-MM-DD HH:mm:ss`, removes the previous list in the same render before the new request, and ignores the first A response in A → B → A. `:105` and `:106` test these. |
| SPEC-012 | resolved | `:80` adds the Europe/Berlin case: `01:30+01:00`–`03:30+02:00` is stored as `00:30Z`–`01:30Z`, `01:00Z`–`02:00Z` → `409`, `01:30Z`–`02:30Z` → `201`. |
| SPEC-013 | resolved | `:31` replaces "RFC 3339" with the exact grammar. `:102` rejects lowercase `z`, `-00:00`, second `60`, `.001` fractional seconds and year `1999`. |
| SPEC-014 | resolved | `:105` gives every booking an end time. `:110` uses `user-2` as the other caller. `:96` runs screen examples in Vitest with `fetch` stubbed and uses stubbed error responses for errors the form cannot produce. |

I recomputed the instants in `:73`, `:78`, `:80` and `:104` with Python `datetime` and `zoneinfo`. All the expected results hold. 28 March 2027 is a Sunday, and Europe/Berlin moves from `+01:00` to `+02:00` at `01:00Z` that day (executed).

## Open-question answers

| OQ | In the spec | Lines |
| --- | --- | --- |
| OQ-01 | yes | `:58` (`VITE_DEMO_USER_ID`, default `user-1`), `:13` (migration seeds Alice, Bob, Room A, Room B) |
| OQ-02 | yes | `:19` (POST only, GETs ignore it), `:43`–`:45` (multiple headers, missing or blank, unknown with no trimming and case-sensitive comparison), `:101` |
| OQ-03 | yes | `:19`, `:21`–`:25`, `:27` (sorted by name then ID, case-sensitive code point order), `:39` (envelope), `:46` (`404 resource_not_found`) |
| OQ-04 | yes | `:27` (all bookings, ascending start, no user ID), `:61` (start and end only, earliest first) |
| OQ-05 | yes | `:31` (wire grammar, rejections, range, no normalization), `:33` (UTC `Z` responses, whole seconds), `:61` (list format), `:62` (UTC label, minute inputs, `:00` and `Z`) |
| OQ-06 | yes | `:33` (any positive duration, past bookings allowed, no requirement depends on the current time) |
| OQ-07 | yes | `:39` (first failure only, order, unknown fields ignored), `:47`–`:49` (missing, null and non-string are `400`, empty string is `422`), `:62` (form order, both blank shows the Start message) |
| OQ-08 | yes | `:58` (replaces the health view at `/`, `/api/health` stays), `:60` (nothing preselected), `:61` (clears Start and End on change), `:63` (`201` and `409` handling) |
| OQ-09 | yes | `:64` (manual **Retry**, **Refresh bookings**, no automatic retry, **Book** disabled until the list loads) |

The "Open questions" section is gone. A case-insensitive `grep` for `option`, `OQ-`, `open question`, `draft`, `candidate`, `under the` and `subject to` finds only `:108` ("under the default caller configuration"). That is not option wording (executed).

## Consistency and scope

- REQ-01 to REQ-07 match the wording in `docs/prompts/P05.md` word for word (`:72`–`:78`).
- Overlap prevention is still not prescribed (`:35`). The concurrency rule at `:84` sets test conditions, not a mechanism.
- SPEC-009 caused no change. `:15` still says the header is a placeholder with no security. The only edit to that paragraph removes the OQ-01/OQ-02 pointer, which the OQ answers required.
- SPEC-010 caused no change. The fixed 2027 dates stay. "No requirement depends on the current time" (`:33`) comes from the OQ-06 answer, which the SPEC-010 decision itself refers to.
- Additions not named in a decision, all of which illustrate decided behavior and add no new requirement:
  - the user display name (`:9`, from OQ-01)
  - rejection of lowercase `t` and a missing offset (`:31`, `:102`, from OQ-05)
  - the `invalid_end_at` fractional-seconds case (`:102`)
  - the inclusive lower and exclusive upper range boundary examples (`:104`, from OQ-05)
  - the check-order example (`:101`, from OQ-07)
  - the duplicate-header example (`:103`, from OQ-02)
- I found no contradiction between the revised parts. I checked these possible tensions and do not report them:
  - `:107` "Query resources with none seeded" against the migration seed at `:13`. Each example states its own fixture (`:68`), so the test can remove the seeded rows.
  - The fresh resource per round at `:84` with only two seeded resources. Test fixtures may insert resources, as `:105` already inserts bookings.

## New findings

### SPEC-015: The revision removed the only setup that tests resource ordering

- Requirement: Resource ordering from the OQ-03 answer, "Resources sort by name, then ID, case-sensitive code point order" (`docs/specs/booking-create.md:27`)
- Location: `docs/specs/booking-create.md:105`, with `:27`, `:13` and `:96`
- Claim: The draft's ordering example began "Seed rooms in order Room B then Room A" and expected "The selector shows Room A then Room B". Because insertion order differed from name order, that example could fail an implementation that returns resources in insertion or ID order. The revision rewrote the example for SPEC-011 and SPEC-014 and dropped that setup. `:105` now only says "The selector shows Room A then Room B". The migration at `:13` seeds `room-a` (Room A) and `room-b` (Room B), whose IDs and names sort the same way, and `:96` runs screen examples with `fetch` stubbed. No example left in the spec gives the API resources whose name order differs from their insertion or ID order, so nothing tests the rule at `:27`. No decision asked for this setup to be removed.
- Evidence: `git diff dad73d1 14883ed -- docs/specs/booking-create.md` shows the removed line beginning `| Seed rooms in order Room B then Room A.` and the added line `:105` beginning `| Insert Room A bookings`. No other line in the spec mentions resource order except `:27` and `:60` ("display the resources by name").
- How to verify: Search the spec for a resource example whose name order differs from insertion or ID order, for example `grep -n "Room B then Room A" docs/specs/booking-create.md`. Nothing matches. Then picture a `GET /api/resources` that returns rows in insertion order. Every example still passes.
- Severity: Low. The rule is stated, so a careful builder will still implement it. Only the acceptance check was lost.
- Confidence: High
- Basis: inferred

## Status

1 new finding: SPEC-015 (Low). All fix-now findings resolved, and all OQ answers are in the spec.

Status: all fix-now findings resolved, one new finding (SPEC-015, Low) remains.

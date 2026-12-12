# P06 attempt 3 run record

- Prompt ID: `P06` (booking-create), attempt 3: spec review round 3, a narrow verification round for SPEC-015
- Role: `reviewer`
- Agent and model: Claude Code (Claude Opus 5.5)
- Base commit SHA: `7f56c8bbc20ffea964dee7eef9618cc3aaeb4d44` (`spec/booking-create`). The range checked is `7d7fafc..7f56c8b`.
- Review file: `reviews/booking-create/spec-round-3.md`
- Resulting commit: the commit that adds this file and `spec-round-3.md` ("review(spec): round 3 verification"). Its SHA is not known while this file is being written. See `git log -- evidence/booking-create/P06-attempt-03.md`. The push and the pull request comment come after that commit and are not recorded here. The session transcript records them.

## Notes on the record

- No application code exists for this unit. Nothing was built or tested. The checks executed were `git` commands and one Python script.
- The first session command was `cat CLAUDE.md && cat docs/conventions.md && git fetch origin && git checkout spec/booking-create && git pull --ff-only && git rev-parse HEAD && git status --short`. `CLAUDE.md` and `docs/conventions.md` are in the repository at the base commit, so their content is not repeated here. The original output of the network and checkout steps is shown first. The read-only commands were run again at the same commit when this record was written, so their output below is byte-exact.
- Two commands also printed the opening lines of `evidence/booking-create/P06-attempt-02.md` and `reviews/booking-create/spec-round-2.md`, so the format of earlier rounds could be followed. Those files are in the repository unchanged and are not repeated here. The `grep` part of that command is re-run below.
- The untracked files `claude-code-reviewer-round1-P06.md` and `claude-code-reviewer-round2-P06.md` were already in the working tree at the start of the session. This session did not create, read or commit them.
- The Python script was written to a scratch directory outside the repository and run with `python3 -I`. Its source is printed below, before its output.

## Commands and output

Original output of the network and checkout steps:

`````text
$ git fetch origin && git checkout spec/booking-create && git pull --ff-only && git rev-parse HEAD
From https://github.com/nashorn74/verified-agentic-coding-sample
   cf4d932..7f56c8b  spec/booking-create -> origin/spec/booking-create
Already on 'spec/booking-create'
Your branch is behind 'origin/spec/booking-create' by 2 commits, and can be fast-forwarded.
  (use "git pull" to update your local branch)
Updating cf4d932..7f56c8b
Fast-forward
 docs/specs/booking-create.md              |   1 +
 evidence/booking-create/P05-attempt-03.md | 429 ++++++++++++++++++++++++++++++
 2 files changed, 430 insertions(+)
 create mode 100644 evidence/booking-create/P05-attempt-03.md
7f56c8bbc20ffea964dee7eef9618cc3aaeb4d44
[exit 0]
`````

Re-run at the base commit:

`````
$ git rev-parse HEAD
7f56c8bbc20ffea964dee7eef9618cc3aaeb4d44
[exit 0]
`````

`````
$ git log --format='%H%n%an <%ae>%n%s%n%b%n====' 7d7fafc..HEAD
7f56c8bbc20ffea964dee7eef9618cc3aaeb4d44
Kumho Jeong <nashorn74@gmail.com>
evidence(booking): P05 attempt 3 run record
Role: builder
Agent: Codex (GPT-6)
Spec: docs/specs/booking-create.md
Record: evidence/booking-create/P05-attempt-03.md

====
9f058f35df57927544228ba54cf6987acb49d203
Kumho Jeong <nashorn74@gmail.com>
docs(spec): add a resource ordering example
Role: builder
Agent: Codex (GPT-6)
Spec: docs/specs/booking-create.md
Finding: SPEC-015
Record: evidence/booking-create/P05-attempt-03.md

====
cf4d932e620703f5532607595e699f2cf5480080
Kumho Jeong <nashorn74@gmail.com>
decision(spec): resolve spec review round 2
Role: developer
Agent: none

====
[exit 0]
`````

`````
$ git diff --stat 7d7fafc..HEAD
 docs/specs/booking-create.md              |   1 +
 evidence/booking-create/P05-attempt-03.md | 429 ++++++++++++++++++++++++++++++
 reviews/booking-create/spec-decisions.md  |  32 +++
 3 files changed, 462 insertions(+)
[exit 0]
`````

`````
$ for c in $(git rev-list --reverse 7d7fafc..HEAD); do echo "== $c"; git show --stat --format="%h %s" $c; done
== cf4d932e620703f5532607595e699f2cf5480080
cf4d932 decision(spec): resolve spec review round 2

 reviews/booking-create/spec-decisions.md | 32 ++++++++++++++++++++++++++++++++
 1 file changed, 32 insertions(+)
== 9f058f35df57927544228ba54cf6987acb49d203
9f058f3 docs(spec): add a resource ordering example

 docs/specs/booking-create.md | 1 +
 1 file changed, 1 insertion(+)
== 7f56c8bbc20ffea964dee7eef9618cc3aaeb4d44
7f56c8b evidence(booking): P05 attempt 3 run record

 evidence/booking-create/P05-attempt-03.md | 429 ++++++++++++++++++++++++++++++
 1 file changed, 429 insertions(+)
[exit 0]
`````

`````
$ awk '/Round 2/,0' reviews/booking-create/spec-decisions.md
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
[exit 0]
`````

`````
$ git diff 7d7fafc..HEAD -- docs/specs/booking-create.md
diff --git a/docs/specs/booking-create.md b/docs/specs/booking-create.md
index 488df1b..40fdce1 100644
--- a/docs/specs/booking-create.md
+++ b/docs/specs/booking-create.md
@@ -102,6 +102,7 @@ Run screen examples in Vitest with `fetch` stubbed, as in the starter's `App.tes
 | Independently POST each of these `start_at` strings with `end_at` set to `2027-01-15T11:00:00Z` on an empty resource: `2027-01-15T10:00:00z`, `2027-01-15t10:00:00Z`, `2027-01-15T10:00:00-00:00`, `2027-01-15T10:00:60Z`, `2027-01-15T10:00:00.001Z`, `1999-01-15T10:00:00Z`, and `2027-01-15T10:00:00`. | Every request returns `422 invalid_start_at` and creates no booking. In a separate request with a valid start, using `2027-01-15T11:00:00.001Z` as `end_at` returns `422 invalid_end_at`. |
 | POST a malformed JSON body with a valid caller and resource. Separately POST a valid body with no caller header, with an unknown user ID, and with two `X-User-Id` headers. Then GET and POST bookings for `room-missing` with an otherwise valid request. | The malformed body and duplicate header return `400 invalid_request`. The missing and unknown caller return `400 missing_user_id` and `400 unknown_user_id`, respectively. Both unknown-resource requests return `404 resource_not_found`. No booking is added. Stub each error body in screen tests and expect the associated message from the table. |
 | On an empty resource, POST `2000-01-01T01:00:00+01:00`–`2000-01-01T00:01:00Z`. Separately POST `2099-12-31T23:59:59Z`–`2099-12-31T19:00:00-05:00`. | The first request returns `201` with start `2000-01-01T00:00:00Z`. The second returns `422 invalid_end_at` because the end instant equals the exclusive upper bound. |
+| In a test database, insert resources `room-b` (Room B), `room-z` (Lobby), `room-a` (Room A), and `room-y` (Lobby) in that order. GET `/api/resources`. | `200` with resources in the order `room-y` (Lobby), `room-z` (Lobby), `room-a` (Room A), `room-b` (Room B): by name, then by ID for equal names. |
 | Insert Room A bookings `14:00:05`–`15:00:06` and `10:00`–`11:00` in that order and a Room B booking `12:00`–`13:00`. Load the screen and select Room A, then Room B. | The selector shows Room A then Room B. Room A shows the `10:00:00`–`11:00:00` range before `14:00:05`–`15:00:06`, with the date on each timestamp. Room A's list is removed before the Room B request is sent. Room B shows only its `12:00:00`–`13:00:00` range, with dates. |
 | Select A, B, then A while the bookings requests remain pending. Resolve the third request, then the first A and the B requests, with distinguishable bookings. | The screen applies the third response and continues showing those bookings when the earlier responses arrive. |
 | Query resources with none seeded. In a separate fixture with an empty Room A, select Room A. | The first GET returns `200` with `{"resources":[]}` and the screen shows “No resources available.” The second fixture's booking GET returns `200` with `{"bookings":[]}`, and the screen shows “No bookings for this resource.” |
[exit 0]
`````

`````
$ grep -n -i -E 'order|sort|code point|case' docs/specs/booking-create.md
27:The resource array sorts by name ascending and then ID ascending, using case-sensitive Unicode code point order. The booking array contains all bookings of the selected resource in ascending start-instant order. Booking responses omit the recorded user ID.
31:Both `start_at` and `end_at` accept a valid date and time in the form `YYYY-MM-DDTHH:MM:SS` immediately followed by `Z`, `+HH:MM`, or `-HH:MM`. The API rejects lowercase `t` or `z`, a missing offset, the offset `-00:00`, second `60`, and fractional seconds. Each instant must be at or after `2000-01-01T00:00:00Z` and before `2100-01-01T00:00:00Z`, evaluated after applying the supplied offset. Invalid strings return the field's `422` code. The API rejects input outside the grammar, precision, or range without correction or rounding.
39:API errors listed below use the body `{"error":{"code":"<code>"}}`. A rejected POST leaves persisted bookings unchanged. POST reports only the first failure, checking the caller header, resource existence, body shape, start validity, end validity, time range, and overlap in that order. Unknown JSON fields are ignored.
45:| POST supplies a single nonblank `X-User-Id` value that does not exactly match a seeded ID, using case-sensitive comparison without trimming | `400 unknown_user_id` | “The booking user is unknown.” |
88:| `10:00`–`11:00` and `10:30`–`11:30` | Exactly one `201` and one `409`, in either order. The resource has exactly one persisted booking, the one returned by the winner. |
105:| In a test database, insert resources `room-b` (Room B), `room-z` (Lobby), `room-a` (Room A), and `room-y` (Lobby) in that order. GET `/api/resources`. | `200` with resources in the order `room-y` (Lobby), `room-z` (Lobby), `room-a` (Room A), `room-b` (Room B): by name, then by ID for equal names. |
106:| Insert Room A bookings `14:00:05`–`15:00:06` and `10:00`–`11:00` in that order and a Room B booking `12:00`–`13:00`. Load the screen and select Room A, then Room B. | The selector shows Room A then Room B. Room A shows the `10:00:00`–`11:00:00` range before `14:00:05`–`15:00:06`, with the date on each timestamp. Room A's list is removed before the Room B request is sent. Room B shows only its `12:00:00`–`13:00:00` range, with dates. |
[exit 0]
`````

`````
$ sed -n 20,30p docs/specs/booking-create.md

| Request | Successful response |
| --- | --- |
| `GET /api/resources` | `200 OK` with `{"resources":[{"id":"room-a","name":"Room A"}]}`. An empty result is `{"resources":[]}`. |
| `GET /api/resources/{resource_id}/bookings` | `200 OK` with `{"bookings":[{"id":"booking-1","resource_id":"room-a","start_at":"2027-01-15T10:00:00Z","end_at":"2027-01-15T11:00:00Z"}]}`. An existing resource with no bookings returns `{"bookings":[]}`. |
| `POST /api/resources/{resource_id}/bookings` | With `X-User-Id: user-1` and body `{"start_at":"2027-01-15T11:00:00Z","end_at":"2027-01-15T12:00:00Z"}`, returns `201 Created` and the saved booking, for example `{"id":"booking-2","resource_id":"room-a","start_at":"2027-01-15T11:00:00Z","end_at":"2027-01-15T12:00:00Z"}`. The resource comes from the path and the caller comes from the header. |

The resource array sorts by name ascending and then ID ascending, using case-sensitive Unicode code point order. The booking array contains all bookings of the selected resource in ascending start-instant order. Booking responses omit the recorded user ID.

### Time values

[exit 0]
`````

`````
$ sed -n 92,112p docs/specs/booking-create.md
The implementation pull request must show the overlapping-pair test failing at least once with overlap protection deliberately removed and record that run in its evidence.

## API and screen acceptance examples

Run screen examples in Vitest with `fetch` stubbed, as in the starter's `App.test.tsx`. Use stubbed error responses to verify the on-screen messages for API failures, including errors the screen's form cannot produce itself.

| Input or action | Expected result |
| --- | --- |
| POST `{"end_at":"2027-01-15T11:00:00Z"}` with a valid caller and resource. Separately try a `null` start, then a numeric start, then an empty start string. | Missing, null, and numeric starts return `400 invalid_request`. The empty string returns `422 invalid_start_at`. |
| POST to `room-missing` with no caller and a malformed body. Repeat with `X-User-Id: user-1`, then repeat with that header and a valid resource. Separately POST a valid range with an extra JSON field, and send both GETs with `X-User-Id: unknown`. | The first three requests return `400 missing_user_id`, `404 resource_not_found`, and `400 invalid_request`, respectively. The extra field is ignored and the valid POST returns `201`. Both GETs return `200` and ignore the header. |
| Independently POST each of these `start_at` strings with `end_at` set to `2027-01-15T11:00:00Z` on an empty resource: `2027-01-15T10:00:00z`, `2027-01-15t10:00:00Z`, `2027-01-15T10:00:00-00:00`, `2027-01-15T10:00:60Z`, `2027-01-15T10:00:00.001Z`, `1999-01-15T10:00:00Z`, and `2027-01-15T10:00:00`. | Every request returns `422 invalid_start_at` and creates no booking. In a separate request with a valid start, using `2027-01-15T11:00:00.001Z` as `end_at` returns `422 invalid_end_at`. |
| POST a malformed JSON body with a valid caller and resource. Separately POST a valid body with no caller header, with an unknown user ID, and with two `X-User-Id` headers. Then GET and POST bookings for `room-missing` with an otherwise valid request. | The malformed body and duplicate header return `400 invalid_request`. The missing and unknown caller return `400 missing_user_id` and `400 unknown_user_id`, respectively. Both unknown-resource requests return `404 resource_not_found`. No booking is added. Stub each error body in screen tests and expect the associated message from the table. |
| On an empty resource, POST `2000-01-01T01:00:00+01:00`–`2000-01-01T00:01:00Z`. Separately POST `2099-12-31T23:59:59Z`–`2099-12-31T19:00:00-05:00`. | The first request returns `201` with start `2000-01-01T00:00:00Z`. The second returns `422 invalid_end_at` because the end instant equals the exclusive upper bound. |
| In a test database, insert resources `room-b` (Room B), `room-z` (Lobby), `room-a` (Room A), and `room-y` (Lobby) in that order. GET `/api/resources`. | `200` with resources in the order `room-y` (Lobby), `room-z` (Lobby), `room-a` (Room A), `room-b` (Room B): by name, then by ID for equal names. |
| Insert Room A bookings `14:00:05`–`15:00:06` and `10:00`–`11:00` in that order and a Room B booking `12:00`–`13:00`. Load the screen and select Room A, then Room B. | The selector shows Room A then Room B. Room A shows the `10:00:00`–`11:00:00` range before `14:00:05`–`15:00:06`, with the date on each timestamp. Room A's list is removed before the Room B request is sent. Room B shows only its `12:00:00`–`13:00:00` range, with dates. |
| Select A, B, then A while the bookings requests remain pending. Resolve the third request, then the first A and the B requests, with distinguishable bookings. | The screen applies the third response and continues showing those bookings when the earlier responses arrive. |
| Query resources with none seeded. In a separate fixture with an empty Room A, select Room A. | The first GET returns `200` with `{"resources":[]}` and the screen shows “No resources available.” The second fixture's booking GET returns `200` with `{"bookings":[]}`, and the screen shows “No bookings for this resource.” |
| Submit Room A with UTC input `2027-01-15 11:00`–`2027-01-15 12:00` under the default caller configuration. | The POST carries `X-User-Id: user-1` and sends `2027-01-15T11:00:00Z` and `2027-01-15T12:00:00Z`. After `201`, the screen shows “Booking created.”, clears both fields, and displays the re-fetched range as `2027-01-15 11:00:00`–`2027-01-15 12:00:00` in UTC. |
| Submit with both fields blank. Next fill only Start, then fill End with the same time as Start. | The screen sends no POST for any submission. It shows the start, end, and range messages, respectively. |
| Display Room A's list for `user-1`, then simulate `user-2` booking the proposed time before `user-1` submits. | The stubbed POST returns `409 booking_overlap`. The screen shows the overlap message, retains both inputs, and re-fetches the list, which includes the new booking. |
| Separately simulate a failed resources read, a failed bookings read, and a POST response lost in transit. | Each failed read shows its load error and **Retry**. **Book** stays disabled while the current resource's list has not loaded. A lost POST response shows the unconfirmed-booking message, retains the inputs, and offers **Refresh bookings** without sending a second POST. |
[exit 0]
`````

`````
$ git diff --numstat 7d7fafc..HEAD -- docs/specs/booking-create.md
1	0	docs/specs/booking-create.md
[exit 0]
`````

`````
$ git diff -U0 7d7fafc..HEAD -- docs/specs/booking-create.md | grep -E '^[+-][^+-]' | wc -l
       1
[exit 0]
`````

`````
$ grep -c '^| Insert Room A bookings' docs/specs/booking-create.md
1
[exit 0]
`````

`````
$ grep -n -i 'seed\|test database\|fixture' docs/specs/booking-create.md | head -20
9:| User | A stable ID and display name in a seeded users table. |
11:| Booking | A stable ID, resource ID, caller's user ID, start instant, and end instant. Each booking refers to an existing resource and seeded user. The start and end columns are PostgreSQL `timestamp with time zone`. |
13:A migration seeds users `user-1` (Alice) and `user-2` (Bob) and resources `room-a` (Room A) and `room-b` (Room B).
15:On create, `X-User-Id` identifies the caller by their seeded user ID. The header is a placeholder for caller identification and provides no security. Anyone who knows a seeded ID can supply it.
45:| POST supplies a single nonblank `X-User-Id` value that does not exactly match a seeded ID, using case-sensitive comparison without trimming | `400 unknown_user_id` | “The booking user is unknown.” |
68:Each example starts from its stated fixture. For the API examples, `room-a` and `room-b` exist, and POSTs carry `X-User-Id: user-1` unless specified otherwise. Times below refer to 15 January 2027 unless another date is given. Abbreviated times are UTC and expand to full wire strings such as `2027-01-15T10:00:00Z`.
73:| REQ-02 | The end time must be later than the start time. | With Room A empty, try `10:00`–`10:00` and `10:00`–`09:59` separately. Each returns `422 invalid_time_range` and Room A stays empty. `10:00`–`10:01` returns `201`. With Room A booked `10:00`–`11:00`, independently try `10:30`–`10:30` and `10:45`–`10:30`. Both return `422 invalid_time_range`. In a fresh empty fixture, use `start_at=2027-01-15T11:00:00+01:00` and `end_at=2027-01-15T10:00:00Z`. Expect `422 invalid_time_range` because both represent the same instant. With the same start and `end_at=2027-01-15T10:30:00Z`, expect `201`. |
105:| In a test database, insert resources `room-b` (Room B), `room-z` (Lobby), `room-a` (Room A), and `room-y` (Lobby) in that order. GET `/api/resources`. | `200` with resources in the order `room-y` (Lobby), `room-z` (Lobby), `room-a` (Room A), `room-b` (Room B): by name, then by ID for equal names. |
108:| Query resources with none seeded. In a separate fixture with an empty Room A, select Room A. | The first GET returns `200` with `{"resources":[]}` and the screen shows “No resources available.” The second fixture's booking GET returns `200` with `{"bookings":[]}`, and the screen shows “No bookings for this resource.” |
[exit 0]
`````

`````
$ cat /private/tmp/claude-501/s/777458376598/scratchpad/order_check.py
import sys
spec_path, dec_path = sys.argv[1], sys.argv[2]
spec = open(spec_path, encoding="utf-8").read().splitlines()
dec = open(dec_path, encoding="utf-8").read().splitlines()

# 1. Exact text: decision row (indented two spaces in the decision file) vs spec row
dec_rows = [l[2:] for l in dec if l.startswith("  | In a test database")]
spec_rows = [(i + 1, l) for i, l in enumerate(spec) if l.startswith("| In a test database")]
print("decision rows found:", len(dec_rows), "spec rows found:", len(spec_rows))
ln, row = spec_rows[0]
print("spec line:", ln, "| byte-identical to decision:", row == dec_rows[0])
nxt = spec[ln]  # line after (0-based index ln == 1-based ln+1)
print("next line", ln + 1, "starts with '| Insert Room A bookings':", nxt.startswith("| Insert Room A bookings"))

# 2. Ordering rule: name asc, then ID asc, case-sensitive code point order
inserted = [("room-b", "Room B"), ("room-z", "Lobby"), ("room-a", "Room A"), ("room-y", "Lobby")]
cp = lambda s: [hex(ord(c)) for c in s]
print("\nCode points:")
for s in ["Lobby", "Room A", "Room B", "room-y", "room-z", "room-a", "room-b"]:
    print(f"  {s!r:10} {cp(s)}")
print("\nPairwise name comparisons (first differing code point):")
def first_diff(a, b):
    for i, (x, y) in enumerate(zip(a, b)):
        if x != y:
            return i, x, y
    return min(len(a), len(b)), None, None
for a, b in [("Lobby", "Room A"), ("Room A", "Room B"), ("Lobby", "Room B")]:
    i, x, y = first_diff(a, b)
    print(f"  {a!r} vs {b!r}: index {i}: {x!r} U+{ord(x):04X} vs {y!r} U+{ord(y):04X} -> {a!r} < {b!r}: {a < b}")
print("  'Lobby' == 'Lobby' -> tie on name, compare IDs:")
i, x, y = first_diff("room-y", "room-z")
print(f"  'room-y' vs 'room-z': index {i}: {x!r} U+{ord(x):04X} vs {y!r} U+{ord(y):04X} -> 'room-y' < 'room-z': {'room-y' < 'room-z'}")

expected_spec = ["room-y", "room-z", "room-a", "room-b"]
rule = [r[0] for r in sorted(inserted, key=lambda r: (r[1], r[0]))]  # Python str compare = code point order
print("\nrule order (name, id):        ", rule, "matches spec:", rule == expected_spec)

impls = {
    "insertion order":              [r[0] for r in inserted],
    "ID order":                     [r[0] for r in sorted(inserted, key=lambda r: r[0])],
    "name only (stable, insertion)":[r[0] for r in sorted(inserted, key=lambda r: r[1])],
    "name asc, then ID desc":       [r[0] for r in sorted(sorted(inserted, key=lambda r: r[0], reverse=True), key=lambda r: r[1])],
    "case-insensitive name, then ID":[r[0] for r in sorted(inserted, key=lambda r: (r[1].lower(), r[0]))],
}
print("\nWrong implementations vs expected", expected_spec)
for k, v in impls.items():
    print(f"  {k:32} {v}  fails example: {v != expected_spec}")

# 3. Same check if the migration seed (room-a, room-b) is present first and only the
#    two new rows can be inserted (spec line 68: 'For the API examples, room-a and room-b exist')
seeded = [("room-a", "Room A"), ("room-b", "Room B"), ("room-z", "Lobby"), ("room-y", "Lobby")]
print("\nIf room-a, room-b are already seeded and only room-z, room-y are added:")
print("  insertion order:", [r[0] for r in seeded], "fails:", [r[0] for r in seeded] != expected_spec)
print("  ID order:       ", sorted(r[0] for r in seeded), "fails:", sorted(r[0] for r in seeded) != expected_spec)
[exit 0]
`````

`````
$ python3 -I /private/tmp/claude-501/s/777458376598/scratchpad/order_check.py docs/specs/booking-create.md reviews/booking-create/spec-decisions.md
decision rows found: 1 spec rows found: 1
spec line: 105 | byte-identical to decision: True
next line 106 starts with '| Insert Room A bookings': True

Code points:
  'Lobby'    ['0x4c', '0x6f', '0x62', '0x62', '0x79']
  'Room A'   ['0x52', '0x6f', '0x6f', '0x6d', '0x20', '0x41']
  'Room B'   ['0x52', '0x6f', '0x6f', '0x6d', '0x20', '0x42']
  'room-y'   ['0x72', '0x6f', '0x6f', '0x6d', '0x2d', '0x79']
  'room-z'   ['0x72', '0x6f', '0x6f', '0x6d', '0x2d', '0x7a']
  'room-a'   ['0x72', '0x6f', '0x6f', '0x6d', '0x2d', '0x61']
  'room-b'   ['0x72', '0x6f', '0x6f', '0x6d', '0x2d', '0x62']

Pairwise name comparisons (first differing code point):
  'Lobby' vs 'Room A': index 0: 'L' U+004C vs 'R' U+0052 -> 'Lobby' < 'Room A': True
  'Room A' vs 'Room B': index 5: 'A' U+0041 vs 'B' U+0042 -> 'Room A' < 'Room B': True
  'Lobby' vs 'Room B': index 0: 'L' U+004C vs 'R' U+0052 -> 'Lobby' < 'Room B': True
  'Lobby' == 'Lobby' -> tie on name, compare IDs:
  'room-y' vs 'room-z': index 5: 'y' U+0079 vs 'z' U+007A -> 'room-y' < 'room-z': True

rule order (name, id):         ['room-y', 'room-z', 'room-a', 'room-b'] matches spec: True

Wrong implementations vs expected ['room-y', 'room-z', 'room-a', 'room-b']
  insertion order                  ['room-b', 'room-z', 'room-a', 'room-y']  fails example: True
  ID order                         ['room-a', 'room-b', 'room-y', 'room-z']  fails example: True
  name only (stable, insertion)    ['room-z', 'room-y', 'room-a', 'room-b']  fails example: True
  name asc, then ID desc           ['room-z', 'room-y', 'room-a', 'room-b']  fails example: True
  case-insensitive name, then ID   ['room-y', 'room-z', 'room-a', 'room-b']  fails example: False

If room-a, room-b are already seeded and only room-z, room-y are added:
  insertion order: ['room-a', 'room-b', 'room-z', 'room-y'] fails: True
  ID order:        ['room-a', 'room-b', 'room-y', 'room-z'] fails: True
[exit 0]
`````


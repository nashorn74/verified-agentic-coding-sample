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

API errors listed below use the body `{"error":{"code":"<code>"}}`. A rejected POST leaves persisted bookings unchanged. POST reports only the first failure, checking the caller header, resource existence, `Content-Type` before parsing the body, body shape, start validity, end validity, time range, and overlap in that order. Unknown JSON fields are ignored.

| Condition | HTTP status and code | Screen message |
| --- | --- | --- |
| POST supplies more than one `X-User-Id` header | `400 invalid_request` | “The booking request is invalid.” |
| POST supplies no `X-User-Id` header or a single empty or whitespace-only value | `400 missing_user_id` | “No booking user was provided.” |
| POST supplies a single nonblank `X-User-Id` value that does not exactly match a seeded ID, using case-sensitive comparison without trimming | `400 unknown_user_id` | “The booking user is unknown.” |
| The resource ID in the bookings GET or POST does not exist | `404 resource_not_found` | “This resource is no longer available.” |
| POST has no `Content-Type` or its media type is other than `application/json`. The media type is compared case-insensitively and any parameters are allowed. | `400 invalid_request` | “The booking request is invalid.” |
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
2. On selection, clear **Start** and **End** and remove the previous booking list, any create message, and the **Refresh bookings** action in the same render, before sending the new bookings request. **Book** follows the normal rule for the newly selected resource. Returning to a previous resource loads its list again so the caller can see whether an unconfirmed booking exists. Display “Loading bookings…” until the request completes. Apply only the response to the most recent bookings request. In a Room A → Room B → Room A sequence, ignore the response to the first Room A request. Display only the bookings' start and end times, earliest start first, in `YYYY-MM-DD HH:mm:ss` in UTC. Show “No bookings for this resource.” on a successful empty result.
3. Use the selector as the resource field. Provide date and time inputs labeled **Start** and **End**, with minute precision, and a **Book** button. Label the list and form **UTC**. The form shows numeric dates and 24-hour times as `YYYY-MM-DD HH:mm`. Send valid inputs with seconds set to `00` and an explicit `Z`. Validate **Start**, then **End**, then the range, and show only the corresponding first error from the table. If both fields are blank, show “Enter a valid start date and time.”
4. For a valid form, send one POST with the selected resource, the entered start and end, and `X-User-Id` set to the configured demo caller. Disable **Book** and resource selection while the POST is pending. On `201`, show “Booking created.”, clear **Start** and **End**, and re-fetch the selected list. If the refresh fails, show the list error alongside the success message. On a create error, retain the form values and show the corresponding message. On `409`, also re-fetch the selected list.
5. Keep **Book** disabled until the current resource's list has loaded successfully. For failed reads, show the corresponding message and a manual **Retry** action. For an unconfirmed POST, show **Refresh bookings** so the caller can check the list, and keep **Book** disabled until that refresh succeeds. A successful refresh shows the refreshed list, removes the unconfirmed-booking message and **Refresh bookings** action, and enables **Book** again. A failed refresh shows the bookings load error with **Retry** and keeps **Book** disabled until a refresh or retry succeeds. **Start** and **End** keep their values throughout. Requests are never automatically retried.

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
| POST a valid body as `text/plain`, then send it with no `Content-Type`, with a valid caller and resource in both requests. | Each returns `400 invalid_request` and creates no booking. |
| POST `{"end_at":"2027-01-15T11:00:00Z"}` with a valid caller and resource. Separately try a `null` start, then a numeric start, then an empty start string. | Missing, null, and numeric starts return `400 invalid_request`. The empty string returns `422 invalid_start_at`. |
| POST to `room-missing` with no caller and a malformed body. Repeat with `X-User-Id: user-1`, then repeat with that header and a valid resource. Separately POST a valid range with an extra JSON field, and send both GETs with `X-User-Id: unknown`. | The first three requests return `400 missing_user_id`, `404 resource_not_found`, and `400 invalid_request`, respectively. The extra field is ignored and the valid POST returns `201`. Both GETs return `200` and ignore the header. |
| Independently POST each of these `start_at` strings with `end_at` set to `2027-01-15T11:00:00Z` on an empty resource: `2027-01-15T10:00:00z`, `2027-01-15t10:00:00Z`, `2027-01-15T10:00:00-00:00`, `2027-01-15T10:00:60Z`, `2027-01-15T10:00:00.001Z`, `1999-01-15T10:00:00Z`, and `2027-01-15T10:00:00`. | Every request returns `422 invalid_start_at` and creates no booking. In a separate request with a valid start, using `2027-01-15T11:00:00.001Z` as `end_at` returns `422 invalid_end_at`. |
| POST a malformed JSON body with a valid caller and resource. Separately POST a valid body with no caller header, with an unknown user ID, and with two `X-User-Id` headers. Then GET and POST bookings for `room-missing` with an otherwise valid request. | The malformed body and duplicate header return `400 invalid_request`. The missing and unknown caller return `400 missing_user_id` and `400 unknown_user_id`, respectively. Both unknown-resource requests return `404 resource_not_found`. No booking is added. Stub each error body in screen tests and expect the associated message from the table. |
| On an empty resource, POST `2000-01-01T01:00:00+01:00`–`2000-01-01T00:01:00Z`. Separately POST `2099-12-31T23:59:59Z`–`2099-12-31T19:00:00-05:00`. | The first request returns `201` with start `2000-01-01T00:00:00Z`. The second returns `422 invalid_end_at` because the end instant equals the exclusive upper bound. |
| In a test database with no resources, insert resources `room-b` (Room B), `room-z` (Lobby), `room-a` (Room A), and `room-y` (Lobby) in that order. GET `/api/resources`. | `200` with resources in the order `room-y` (Lobby), `room-z` (Lobby), `room-a` (Room A), `room-b` (Room B): by name, then by ID for equal names. |
| Insert Room A bookings `14:00:05`–`15:00:06` and `10:00`–`11:00` in that order and a Room B booking `12:00`–`13:00`. Load the screen and select Room A, then Room B. | The selector shows Room A then Room B. Room A shows the `10:00:00`–`11:00:00` range before `14:00:05`–`15:00:06`, with the date on each timestamp. Room A's list is removed before the Room B request is sent. Room B shows only its `12:00:00`–`13:00:00` range, with dates. |
| Select A, B, then A while the bookings requests remain pending. Resolve the third request, then the first A and the B requests, with distinguishable bookings. | The screen applies the third response and continues showing those bookings when the earlier responses arrive. |
| Query resources with none seeded. In a separate fixture with an empty Room A, select Room A. | The first GET returns `200` with `{"resources":[]}` and the screen shows “No resources available.” The second fixture's booking GET returns `200` with `{"bookings":[]}`, and the screen shows “No bookings for this resource.” |
| Submit Room A with UTC input `2027-01-15 11:00`–`2027-01-15 12:00` under the default caller configuration. | The POST carries `X-User-Id: user-1` and sends `2027-01-15T11:00:00Z` and `2027-01-15T12:00:00Z`. After `201`, the screen shows “Booking created.”, clears both fields, and displays the re-fetched range as `2027-01-15 11:00:00`–`2027-01-15 12:00:00` in UTC. |
| Submit with both fields blank. Next fill only Start, then fill End with the same time as Start. | The screen sends no POST for any submission. It shows the start, end, and range messages, respectively. |
| Display Room A's list for `user-1`, then simulate `user-2` booking the proposed time before `user-1` submits. | The stubbed POST returns `409 booking_overlap`. The screen shows the overlap message, retains both inputs, and re-fetches the list, which includes the new booking. |
| Separately simulate a failed resources read, a failed bookings read, and a POST response lost in transit. | Each failed read shows its load error and **Retry**. **Book** stays disabled while the current resource's list has not loaded. A lost POST response shows the unconfirmed-booking message, retains the inputs, and offers **Refresh bookings** without sending a second POST. |
| After an unconfirmed POST, select **Refresh bookings** and let the refresh succeed. | **Book** stays disabled until the successful refresh shows the refreshed list, hides the message and action, and enables **Book**. Both inputs keep their values. |
| After an unconfirmed POST on Room A, select Room B. | The Room A create message and **Refresh bookings** action are gone. **Book** is enabled once Room B's list loads. |

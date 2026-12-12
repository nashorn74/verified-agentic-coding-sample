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

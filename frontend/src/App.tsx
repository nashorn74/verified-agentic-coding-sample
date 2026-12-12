import { useEffect, useRef, useState, type FormEvent } from "react";

type Resource = { id: string; name: string };
type Booking = { id: string; start_at: string; end_at: string };
type BookingRequest = { resourceId: string };
type Read<T> =
  | { status: "loading" }
  | { status: "loaded"; data: T }
  | { status: "error"; message: string };
type Notice = { kind: "success" | "error" | "unconfirmed"; message: string };

const resourcesUrl = "/api/resources";
const resourcesError = "Could not load resources.";
const bookingsError = "Could not load bookings.";
const startError = "Enter a valid start date and time.";
const endError = "Enter a valid end date and time.";
const rangeError = "End time must be later than start time.";
const unconfirmedMessage = "Could not confirm the booking. Check the booking list before trying again.";

const apiErrors = new Map([
  ["400:invalid_request", "The booking request is invalid."],
  ["400:missing_user_id", "No booking user was provided."],
  ["400:unknown_user_id", "The booking user is unknown."],
  ["404:resource_not_found", "This resource is no longer available."],
  ["422:invalid_start_at", startError],
  ["422:invalid_end_at", endError],
  ["422:invalid_time_range", rangeError],
  ["409:booking_overlap", "This time overlaps an existing booking."],
]);

function bookingsUrl(resourceId: string) {
  return `${resourcesUrl}/${encodeURIComponent(resourceId)}/bookings`;
}

async function errorMessage(response: Response) {
  try {
    const body = await response.json();
    const code = body?.error?.code;
    return typeof code === "string" ? apiErrors.get(`${response.status}:${code}`) : undefined;
  } catch {
    return undefined;
  }
}

function utcMinute(value: string) {
  if (!/^[0-9]{4}-[0-9]{2}-[0-9]{2} [0-9]{2}:[0-9]{2}$/.test(value) || value.length !== 16) {
    return undefined;
  }
  const wire = `${value.replace(" ", "T")}:00Z`;
  if (wire < "2000-01-01T00:00:00Z" || wire >= "2100-01-01T00:00:00Z") {
    return undefined;
  }
  const instant = new Date(wire);
  if (Number.isNaN(instant.getTime()) || instant.toISOString() !== wire.replace("Z", ".000Z")) {
    return undefined;
  }
  return wire;
}

function displayUtc(wire: string) {
  return wire.slice(0, -1).replace("T", " ");
}

export function App() {
  const [resources, setResources] = useState<Read<Resource[]>>({ status: "loading" });
  const [resourceAttempt, setResourceAttempt] = useState(0);
  const [bookingRequest, setBookingRequest] = useState<BookingRequest | null>(null);
  const activeBookingRequest = useRef<BookingRequest | null>(null);
  const [bookings, setBookings] = useState<Read<Booking[]>>({ status: "loading" });
  const [start, setStart] = useState("");
  const [end, setEnd] = useState("");
  const [notice, setNotice] = useState<Notice | null>(null);
  const [posting, setPosting] = useState(false);
  const postPending = useRef(false);
  const selectedResource = bookingRequest?.resourceId ?? "";
  const unconfirmed = notice?.kind === "unconfirmed";
  const canBook = selectedResource !== "" && bookings.status === "loaded" && !posting && !unconfirmed;

  useEffect(() => {
    const controller = new AbortController();
    async function readResources() {
      try {
        const response = await fetch(resourcesUrl, { signal: controller.signal });
        if (response.status !== 200) throw new Error(resourcesError);
        const { resources: rows }: { resources: Resource[] } = await response.json();
        if (!Array.isArray(rows)) throw new Error(resourcesError);
        if (!controller.signal.aborted) setResources({ status: "loaded", data: rows });
      } catch {
        if (!controller.signal.aborted) setResources({ status: "error", message: resourcesError });
      }
    }
    void readResources();
    return () => controller.abort();
  }, [resourceAttempt]);

  useEffect(() => {
    if (!bookingRequest) return;
    const request = bookingRequest;
    const controller = new AbortController();
    const isCurrent = () => activeBookingRequest.current === request && !controller.signal.aborted;
    async function readBookings() {
      try {
        const response = await fetch(bookingsUrl(request.resourceId), { signal: controller.signal });
        if (response.status !== 200) {
          const message = (response.status === 404 ? await errorMessage(response) : undefined) ?? bookingsError;
          if (isCurrent()) setBookings({ status: "error", message });
          return;
        }
        const { bookings: rows }: { bookings: Booking[] } = await response.json();
        if (!Array.isArray(rows)) throw new Error(bookingsError);
        if (isCurrent()) {
          setBookings({ status: "loaded", data: rows });
          setNotice((current) => current?.kind === "unconfirmed" ? null : current);
        }
      } catch {
        if (isCurrent()) setBookings({ status: "error", message: bookingsError });
      }
    }
    void readBookings();
    return () => controller.abort();
  }, [bookingRequest]);

  function loadBookings(resourceId: string) {
    const request = resourceId === "" ? null : { resourceId };
    activeBookingRequest.current = request;
    setBookingRequest(request);
    setBookings({ status: "loading" });
  }

  function selectResource(resourceId: string) {
    if (postPending.current) return;
    setStart("");
    setEnd("");
    setNotice(null);
    loadBookings(resourceId);
  }

  async function submit(event: FormEvent<HTMLFormElement>) {
    event.preventDefault();
    if (!canBook || postPending.current) return;
    const startAt = utcMinute(start);
    const endAt = utcMinute(end);
    if (!startAt || !endAt || endAt <= startAt) {
      setNotice({ kind: "error", message: !startAt ? startError : !endAt ? endError : rangeError });
      return;
    }

    postPending.current = true;
    setPosting(true);
    setNotice(null);
    try {
      const response = await fetch(bookingsUrl(selectedResource), {
        method: "POST",
        headers: {
          "Content-Type": "application/json",
          "X-User-Id": import.meta.env.VITE_DEMO_USER_ID ?? "user-1",
        },
        body: JSON.stringify({ start_at: startAt, end_at: endAt }),
      });
      if (response.status === 201) {
        setNotice({ kind: "success", message: "Booking created." });
        setStart("");
        setEnd("");
        loadBookings(selectedResource);
      } else {
        const message = await errorMessage(response);
        if (message) {
          setNotice({ kind: "error", message });
          if (response.status === 409) loadBookings(selectedResource);
        } else {
          setNotice({ kind: "unconfirmed", message: unconfirmedMessage });
        }
      }
    } catch {
      setNotice({ kind: "unconfirmed", message: unconfirmedMessage });
    } finally {
      postPending.current = false;
      setPosting(false);
    }
  }

  return (
    <main>
      <h1>Create a booking</h1>
      <form onSubmit={submit}>
        <div>
          <label htmlFor="resource">Resource</label>{" "}
          <select id="resource" value={selectedResource} onChange={(event) => selectResource(event.target.value)} disabled={posting}>
            <option value="">Select a resource</option>
            {resources.status === "loaded" && resources.data.map(({ id, name }) => (
              <option key={id} value={id}>{name}</option>
            ))}
          </select>
        </div>
        {resources.status === "error" && (
          <div>
            <p role="alert">{resources.message}</p>
            <button type="button" onClick={() => {
              setResources({ status: "loading" });
              setResourceAttempt((attempt) => attempt + 1);
            }}>Retry</button>
          </div>
        )}
        {resources.status === "loaded" && resources.data.length === 0 && <p>No resources available.</p>}
        <fieldset>
          <legend>UTC</legend>
          <div>
            <label htmlFor="start">Start</label>{" "}
            <input id="start" placeholder="YYYY-MM-DD HH:mm" value={start} onChange={(event) => setStart(event.target.value)} />
          </div>
          <div>
            <label htmlFor="end">End</label>{" "}
            <input id="end" placeholder="YYYY-MM-DD HH:mm" value={end} onChange={(event) => setEnd(event.target.value)} />
          </div>
          <button type="submit" disabled={!canBook}>Book</button>
        </fieldset>
        {notice && <p role={notice.kind === "success" ? "status" : "alert"}>{notice.message}</p>}
      </form>
      {selectedResource !== "" && (
        <section aria-labelledby="bookings-title">
          <h2 id="bookings-title">Bookings (UTC)</h2>
          {bookings.status === "loading" && <p role="status">Loading bookings…</p>}
          {bookings.status === "error" && (
            <div>
              <p role="alert">{bookings.message}</p>
              <button type="button" onClick={() => loadBookings(selectedResource)}>Retry</button>
            </div>
          )}
          {bookings.status === "loaded" && (bookings.data.length === 0 ? (
            <p>No bookings for this resource.</p>
          ) : (
            <ul>
              {bookings.data.map((booking) => (
                <li key={booking.id}>
                  <time dateTime={booking.start_at}>{displayUtc(booking.start_at)}</time>
                  {" – "}
                  <time dateTime={booking.end_at}>{displayUtc(booking.end_at)}</time>
                </li>
              ))}
            </ul>
          ))}
          {unconfirmed && bookings.status !== "error" && (
            <button type="button" disabled={bookings.status === "loading"} onClick={() => loadBookings(selectedResource)}>
              Refresh bookings
            </button>
          )}
        </section>
      )}
    </main>
  );
}

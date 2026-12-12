import { act, cleanup, fireEvent, render, screen, waitFor } from "@testing-library/react";
import { afterEach, beforeEach, expect, it, vi } from "vitest";

import { App } from "./App";

const resourcesPath = "/api/resources";
const roomAPath = `${resourcesPath}/room-a/bookings`;
const roomBPath = `${resourcesPath}/room-b/bookings`;
const startValue = "2027-01-15 11:00";
const endValue = "2027-01-15 12:00";
const unconfirmed = "Could not confirm the booking. Check the booking list before trying again.";

const saved = {
  id: "booking-1", resource_id: "room-a",
  start_at: "2027-01-15T11:00:00Z", end_at: "2027-01-15T12:00:00Z",
};
const late = {
  id: "booking-2", resource_id: "room-a",
  start_at: "2027-01-15T14:00:05Z", end_at: "2027-01-15T15:00:06Z",
};
const otherRoom = {
  id: "booking-3", resource_id: "room-b",
  start_at: "2027-01-15T12:00:00Z", end_at: "2027-01-15T13:00:00Z",
};

function resources() {
  return Response.json({ resources: [{ id: "room-a", name: "Room A" }, { id: "room-b", name: "Room B" }] });
}

function list(...bookings: (typeof saved)[]) {
  return Response.json({ bookings });
}

function apiError(status: number, code: string) {
  return Response.json({ error: { code } }, { status });
}

function mockFetch() {
  const fetchMock = vi.fn<typeof fetch>();
  vi.stubGlobal("fetch", fetchMock);
  return fetchMock;
}

function pendingResponse() {
  let resolve!: (response: Response) => void;
  const promise = new Promise<Response>((complete) => { resolve = complete; });
  return { promise, resolve };
}

const selector = () => screen.getByRole<HTMLSelectElement>("combobox", { name: "Resource" });
const book = () => screen.getByRole<HTMLButtonElement>("button", { name: "Book" });
const start = () => screen.getByLabelText<HTMLInputElement>("Start");
const end = () => screen.getByLabelText<HTMLInputElement>("End");

function fillForm(startAt = startValue, endAt = endValue) {
  fireEvent.change(start(), { target: { value: startAt } });
  fireEvent.change(end(), { target: { value: endAt } });
}

async function openRoomA(fetchMock: ReturnType<typeof mockFetch>, bookings = list()) {
  fetchMock.mockResolvedValueOnce(resources()).mockResolvedValueOnce(bookings);
  render(<App />);
  await screen.findByRole("option", { name: "Room A" });
  fireEvent.change(selector(), { target: { value: "room-a" } });
  await waitFor(() => expect(book().disabled).toBe(false));
}

function postCalls(fetchMock: ReturnType<typeof mockFetch>) {
  return fetchMock.mock.calls.filter(([, options]) => options?.method === "POST");
}

beforeEach(() => vi.stubEnv("VITE_DEMO_USER_ID", undefined));

afterEach(() => {
  cleanup();
  vi.unstubAllEnvs();
  vi.unstubAllGlobals();
});

it("creates a booking once, clears the UTC form and displays the refreshed list", async () => {
  const fetchMock = mockFetch();
  const post = pendingResponse();
  const refresh = pendingResponse();
  await openRoomA(fetchMock);
  fetchMock.mockReturnValueOnce(post.promise).mockReturnValueOnce(refresh.promise);

  expect(screen.getByRole("group", { name: "UTC" })).toBeTruthy();
  expect(screen.getByRole("region", { name: "Bookings (UTC)" })).toBeTruthy();
  fillForm();
  fireEvent.click(book());
  expect(book().disabled).toBe(true);
  expect(selector().disabled).toBe(true);
  fireEvent.submit(book().form!);
  expect(postCalls(fetchMock)).toEqual([[roomAPath, {
    method: "POST",
    headers: { "Content-Type": "application/json", "X-User-Id": "user-1" },
    body: JSON.stringify({ start_at: saved.start_at, end_at: saved.end_at }),
  }]]);

  await act(async () => post.resolve(Response.json(saved, { status: 201 })));
  await screen.findByText("Booking created.");
  expect(start().value).toBe("");
  expect(end().value).toBe("");
  expect(book().disabled).toBe(true);
  expect(selector().disabled).toBe(false);
  expect(fetchMock).toHaveBeenLastCalledWith(roomAPath, { signal: expect.any(AbortSignal) });
  await act(async () => refresh.resolve(list(saved)));
  await screen.findByText("2027-01-15 11:00:00");
  expect(screen.getByText("2027-01-15 12:00:00")).toBeTruthy();
  expect(book().disabled).toBe(false);
});

it("uses the configured caller and retains success when the list refresh fails", async () => {
  vi.stubEnv("VITE_DEMO_USER_ID", "user-2");
  const fetchMock = mockFetch();
  await openRoomA(fetchMock);
  fetchMock.mockResolvedValueOnce(Response.json(saved, { status: 201 })).mockRejectedValueOnce(new Error("offline"));
  fillForm();
  fireEvent.click(book());

  await screen.findByText("Could not load bookings.");
  expect(screen.getByText("Booking created.")).toBeTruthy();
  expect(book().disabled).toBe(true);
  expect(postCalls(fetchMock)[0]?.[1]?.headers).toEqual({
    "Content-Type": "application/json", "X-User-Id": "user-2",
  });
  fetchMock.mockResolvedValueOnce(list(saved));
  fireEvent.click(screen.getByRole("button", { name: "Retry" }));
  await screen.findByText("2027-01-15 11:00:00");
  expect(screen.getByText("Booking created.")).toBeTruthy();
  expect(postCalls(fetchMock)).toHaveLength(1);
});

it("validates start, end and then range and sends no POST for an invalid form", async () => {
  const fetchMock = mockFetch();
  await openRoomA(fetchMock);
  fireEvent.click(book());
  expect(screen.getAllByRole("alert").map((alert) => alert.textContent)).toEqual([
    "Enter a valid start date and time.",
  ]);
  fillForm(startValue, "");
  fireEvent.click(book());
  expect(screen.getAllByRole("alert").map((alert) => alert.textContent)).toEqual([
    "Enter a valid end date and time.",
  ]);
  fillForm(startValue, startValue);
  fireEvent.click(book());
  expect(screen.getAllByRole("alert").map((alert) => alert.textContent)).toEqual([
    "End time must be later than start time.",
  ]);
  expect(postCalls(fetchMock)).toHaveLength(0);
});

it("rejects invalid calendar dates, seconds and out-of-range UTC inputs", async () => {
  const fetchMock = mockFetch();
  await openRoomA(fetchMock);
  for (const [invalidStart, invalidEnd, message] of [
    ["2027-02-29 11:00", endValue, "Enter a valid start date and time."],
    ["1999-12-31 23:59", endValue, "Enter a valid start date and time."],
    [startValue, "2027-01-15 12:00:01", "Enter a valid end date and time."],
    [startValue, "2100-01-01 00:00", "Enter a valid end date and time."],
  ]) {
    fillForm(invalidStart, invalidEnd);
    fireEvent.click(book());
    expect(screen.getByRole("alert").textContent).toBe(message);
  }
  expect(postCalls(fetchMock)).toHaveLength(0);
});

it.each([
  [400, "invalid_request", "The booking request is invalid."],
  [400, "missing_user_id", "No booking user was provided."],
  [400, "unknown_user_id", "The booking user is unknown."],
  [404, "resource_not_found", "This resource is no longer available."],
  [422, "invalid_start_at", "Enter a valid start date and time."],
  [422, "invalid_end_at", "Enter a valid end date and time."],
  [422, "invalid_time_range", "End time must be later than start time."],
])("shows the POST %i %s message and retains the inputs", async (status, code, message) => {
  const fetchMock = mockFetch();
  await openRoomA(fetchMock);
  fetchMock.mockResolvedValueOnce(apiError(status, code));
  fillForm();
  fireEvent.click(book());
  await screen.findByText(message);
  expect(start().value).toBe(startValue);
  expect(end().value).toBe(endValue);
  expect(book().disabled).toBe(false);
  expect(fetchMock).toHaveBeenCalledTimes(3);
});

it("shows the 409 conflict, keeps both inputs and refetches the winning booking", async () => {
  const fetchMock = mockFetch();
  await openRoomA(fetchMock);
  fetchMock.mockResolvedValueOnce(apiError(409, "booking_overlap")).mockResolvedValueOnce(list(saved));
  fillForm();
  fireEvent.click(book());

  await screen.findByText("This time overlaps an existing booking.");
  await screen.findByText("2027-01-15 11:00:00");
  expect(start().value).toBe(startValue);
  expect(end().value).toBe(endValue);
  expect(fetchMock).toHaveBeenLastCalledWith(roomAPath, { signal: expect.any(AbortSignal) });
  expect(postCalls(fetchMock)).toHaveLength(1);
});

it("IQ-02 blocks a second POST until a manual refresh confirms the list", async () => {
  const fetchMock = mockFetch();
  await openRoomA(fetchMock);
  fetchMock.mockRejectedValueOnce(new Error("response lost"));
  fillForm();
  fireEvent.click(book());
  await screen.findByText(unconfirmed);
  expect(book().disabled).toBe(true);
  expect(fetchMock).toHaveBeenCalledTimes(3);

  const refresh = pendingResponse();
  fetchMock.mockReturnValueOnce(refresh.promise);
  fireEvent.click(screen.getByRole("button", { name: "Refresh bookings" }));
  expect(book().disabled).toBe(true);
  expect(screen.getByText(unconfirmed)).toBeTruthy();
  await act(async () => refresh.resolve(list(saved)));

  await screen.findByText("2027-01-15 11:00:00");
  expect(screen.queryByText(unconfirmed)).toBeNull();
  expect(screen.queryByRole("button", { name: "Refresh bookings" })).toBeNull();
  expect(book().disabled).toBe(false);
  expect(start().value).toBe(startValue);
  expect(end().value).toBe(endValue);
  expect(postCalls(fetchMock)).toHaveLength(1);
});

it("IQ-02 keeps Book disabled after a failed recovery read until Retry succeeds", async () => {
  const fetchMock = mockFetch();
  await openRoomA(fetchMock);
  fetchMock.mockResolvedValueOnce(apiError(503, "unexpected_failure"))
    .mockRejectedValueOnce(new Error("read failed"));
  fillForm();
  fireEvent.click(book());
  await screen.findByText(unconfirmed);
  fireEvent.click(screen.getByRole("button", { name: "Refresh bookings" }));
  await screen.findByText("Could not load bookings.");
  expect(book().disabled).toBe(true);
  expect(fetchMock).toHaveBeenCalledTimes(4);

  fetchMock.mockResolvedValueOnce(list());
  fireEvent.click(screen.getByRole("button", { name: "Retry" }));
  await screen.findByText("No bookings for this resource.");
  expect(book().disabled).toBe(false);
  expect(screen.queryByText(unconfirmed)).toBeNull();
  expect(start().value).toBe(startValue);
  expect(end().value).toBe(endValue);
  expect(postCalls(fetchMock)).toHaveLength(1);
});

it("IQ-03 clears the previous resource's form, list and recovery notice before the next request", async () => {
  const fetchMock = mockFetch();
  await openRoomA(fetchMock, list(late));
  fetchMock.mockRejectedValueOnce(new Error("response lost"));
  fillForm();
  fireEvent.click(book());
  await screen.findByText(unconfirmed);
  const roomB = pendingResponse();
  let stateAtRequest;
  fetchMock.mockImplementationOnce(() => {
    stateAtRequest = {
      oldBooking: screen.queryByText("2027-01-15 14:00:05"),
      message: screen.queryByText(unconfirmed),
      refresh: screen.queryByRole("button", { name: "Refresh bookings" }),
      start: start().value,
      end: end().value,
      bookDisabled: book().disabled,
    };
    return roomB.promise;
  });
  fireEvent.change(selector(), { target: { value: "room-b" } });
  expect(stateAtRequest).toEqual({
    oldBooking: null, message: null, refresh: null, start: "", end: "", bookDisabled: true,
  });
  expect(fetchMock).toHaveBeenLastCalledWith(roomBPath, { signal: expect.any(AbortSignal) });
  await act(async () => roomB.resolve(list(otherRoom)));
  await screen.findByText("2027-01-15 13:00:00");
  expect(book().disabled).toBe(false);

  fetchMock.mockResolvedValueOnce(list(saved, late));
  fireEvent.change(selector(), { target: { value: "room-a" } });
  await screen.findByText("2027-01-15 11:00:00");
  const items = screen.getAllByRole("listitem").map((item) => item.textContent);
  expect(items).toEqual([
    "2027-01-15 11:00:00 – 2027-01-15 12:00:00",
    "2027-01-15 14:00:05 – 2027-01-15 15:00:06",
  ]);
});

it("ignores stale booking responses in an A to B to A sequence", async () => {
  const fetchMock = mockFetch();
  const first = pendingResponse();
  const second = pendingResponse();
  const third = pendingResponse();
  fetchMock.mockResolvedValueOnce(resources()).mockReturnValueOnce(first.promise)
    .mockReturnValueOnce(second.promise).mockReturnValueOnce(third.promise);
  render(<App />);
  await screen.findByRole("option", { name: "Room A" });
  expect(screen.getAllByRole("option").map((option) => option.textContent)).toEqual([
    "Select a resource", "Room A", "Room B",
  ]);
  expect(selector().value).toBe("");
  expect(book().disabled).toBe(true);

  for (const resource of ["room-a", "room-b", "room-a"]) {
    fireEvent.change(selector(), { target: { value: resource } });
    expect(screen.getByText("Loading bookings…")).toBeTruthy();
    expect(book().disabled).toBe(true);
  }
  expect(fetchMock.mock.calls.map(([url]) => url)).toEqual([resourcesPath, roomAPath, roomBPath, roomAPath]);
  await act(async () => third.resolve(list(saved)));
  await screen.findByText("2027-01-15 11:00:00");
  await act(async () => {
    first.resolve(list(late));
    second.resolve(list(otherRoom));
  });
  expect(screen.getAllByRole("listitem").map((item) => item.textContent)).toEqual([
    "2027-01-15 11:00:00 – 2027-01-15 12:00:00",
  ]);
});

it("offers manual Retry after a failed resources read and shows an empty result", async () => {
  const fetchMock = mockFetch().mockRejectedValueOnce(new Error("offline"));
  render(<App />);
  await screen.findByText("Could not load resources.");
  expect(book().disabled).toBe(true);
  expect(fetchMock).toHaveBeenCalledTimes(1);

  fetchMock.mockResolvedValueOnce(Response.json({ resources: [] }));
  fireEvent.click(screen.getByRole("button", { name: "Retry" }));
  await screen.findByText("No resources available.");
  expect(book().disabled).toBe(true);
});

it("shows the bookings 404 message and enables Book after a successful manual retry", async () => {
  const fetchMock = mockFetch().mockResolvedValueOnce(resources())
    .mockResolvedValueOnce(apiError(404, "resource_not_found"));
  render(<App />);
  await screen.findByRole("option", { name: "Room A" });
  fireEvent.change(selector(), { target: { value: "room-a" } });
  await screen.findByText("This resource is no longer available.");
  expect(book().disabled).toBe(true);
  expect(fetchMock).toHaveBeenCalledTimes(2);

  fetchMock.mockResolvedValueOnce(list());
  fireEvent.click(screen.getByRole("button", { name: "Retry" }));
  await screen.findByText("No bookings for this resource.");
  expect(book().disabled).toBe(false);
});

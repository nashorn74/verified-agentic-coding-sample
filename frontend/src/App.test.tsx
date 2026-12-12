import { cleanup, render, screen } from "@testing-library/react";
import { afterEach, expect, it, vi } from "vitest";

import { App } from "./App";

afterEach(() => {
  cleanup();
  vi.unstubAllGlobals();
});

it("requests and displays the system health", async () => {
  const fetchHealth = vi.fn().mockResolvedValue(
    Response.json({ status: "ok", database: "ok" }),
  );
  vi.stubGlobal("fetch", fetchHealth);

  render(<App />);

  expect(screen.getByRole("status").textContent).toBe("Checking system health…");
  await screen.findByText("API: ok · Database: ok");
  expect(fetchHealth).toHaveBeenCalledExactlyOnceWith(
    "/api/health",
    expect.objectContaining({ signal: expect.any(AbortSignal) }),
  );
});

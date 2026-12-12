import { useEffect, useState } from "react";

type Health = {
  status: string;
  database: string;
};

export function App() {
  const [message, setMessage] = useState("Checking system health…");

  useEffect(() => {
    const controller = new AbortController();

    async function checkHealth() {
      try {
        const response = await fetch("/api/health", { signal: controller.signal });
        if (!response.ok && response.status !== 503) {
          throw new Error("Health request failed");
        }
        const { status, database }: Health = await response.json();
        if (!controller.signal.aborted) {
          setMessage(`API: ${status} · Database: ${database}`);
        }
      } catch {
        if (!controller.signal.aborted) {
          setMessage("Unable to check system health.");
        }
      }
    }

    void checkHealth();
    return () => controller.abort();
  }, []);

  return (
    <main>
      <h1>System health</h1>
      <p role="status">{message}</p>
    </main>
  );
}

# verified-agentic-coding-sample

## Running locally

With Docker and Docker Compose running, copy the example configuration once from the repository root.

```sh
cp .env.example .env
```

Start PostgreSQL, the FastAPI backend, and the Vite frontend.

```sh
docker compose up --build --wait
```

After changing `frontend/package.json`, `frontend/package-lock.json`, or `backend/requirements.txt`, run `docker compose up --build --wait` again to rebuild the images with the updated dependencies before running tests.

Open [the health page](http://localhost:5173). To query the backend directly, run `curl --fail http://localhost:8000/api/health`.

To run a second checkout alongside the first, set `BACKEND_PORT` and `FRONTEND_PORT` in the second checkout's `.env` to unused ports and use those ports in the URLs above. If the checkouts have the same directory name, also set a distinct `COMPOSE_PROJECT_NAME` in the second checkout.

Run both test suites while the stack is up. The backend command applies migrations to the Compose PostgreSQL database before running pytest. The frontend command type-checks before running Vitest.

```sh
docker compose run --rm backend sh -ec 'python -m alembic upgrade head && python -m pytest'
docker compose run --rm --no-deps frontend sh -ec 'npm exec -- tsc --noEmit && npm test'
```

Stop the stack with `docker compose down`.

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

Open [the health page](http://localhost:5173). To query the backend directly, run `curl --fail http://localhost:8000/api/health`.

Run both test suites while the stack is up. The backend test uses the Compose PostgreSQL database.

```sh
docker compose run --rm backend python -m pytest
docker compose run --rm --no-deps frontend npm test
```

Stop the stack with `docker compose down`.

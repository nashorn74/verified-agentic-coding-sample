# Starter review, round 1

- Reviewed commit: `045cd2ec09074a5cce44bb4ee9714f910f911288` (branch `chore/starter`, pull request #1 "Starter project")
- Base: `main` at `2119e5ba074860aeeaa52f97ce28d99d8979d533`
- Role: reviewer
- Agent: Claude Code (Claude Opus 5.5)
- Evidence: [`evidence/starter/P04.md`](../../evidence/starter/P04.md)

## Summary

The starter mostly holds up as a baseline. The stack starts healthy, both test suites pass, the backend test really exercises PostgreSQL 19.0 and fails when the database is down, CI passed on the reviewed commit, and nothing secret or machine-specific is committed. There are five findings: one Medium and four Low. The Medium one is the trust problem: once a reader starts editing, the README's test commands run against the code baked into the images, not the working tree, so they can report green on broken code. The rest are gaps between the local path and CI, a port clash when two checkouts run side by side, and one inaccurate sentence in the conventions.

One limitation: the README's exact `docker compose up --build --wait` failed on this machine because another checkout of this repository already held `127.0.0.1:8000` and `127.0.0.1:5173` (see STARTER-004). I verified startup again with only the host ports remapped through a reviewer-side override file kept outside the repository. Everything else ran exactly as written.

## Findings

### STARTER-001: README test commands test the image, not the working tree

- Requirement: A reader who follows "Running locally" gets a trustworthy baseline: passing tests mean the reader's code passes.
- Location: `compose.yaml:14`, `compose.yaml:30`, `backend/Dockerfile:6`, `frontend/Dockerfile:6`, `README.md:22-23`
- Claim: Both images `COPY` the source at build time, and Compose mounts no source volumes. `docker compose run --rm backend python -m pytest` and `docker compose run --rm --no-deps frontend npm test` therefore run whatever code was in the last build. After editing a file, a reader who reruns the documented test commands without `--build` sees the old result. The running dev servers have the same problem: Vite HMR and the backend never see edits until the reader rebuilds.
- Evidence: In a throwaway clone of the reviewed commit I built the frontend image, then changed the rendered text in `frontend/src/App.tsx` so the test must fail. `docker compose run --rm --no-deps frontend npm test` still reported `1 passed` (exit 0). The same command with `--build` reported `1 failed` with `Unable to find an element with the text: API: ok · Database: ok` (exit 1). See P04, "STARTER-001 experiment".
- How to verify: Run `docker compose up --build --wait`, break an assertion target in `frontend/src/App.tsx` or `backend/app/main.py`, then run the README test command. It passes until you add `--build` or rebuild.
- Severity: Medium. A green test run that ignores the reader's change is exactly what a trustworthy baseline must not produce, and every later feature in the book builds on this loop.
- Confidence: High
- Basis: executed

### STARTER-002: The local test path skips two steps that CI runs

- Requirement: The CI workflow runs the same tests a reader runs locally.
- Location: `.github/workflows/ci.yml:42-43`, `.github/workflows/ci.yml:60-61`, `README.md:21-24`
- Claim: CI runs `alembic upgrade head` before pytest and `tsc --noEmit` before Vitest. The README runs neither. The test files and pinned images are the same, but the gates are not:
  1. The README's pytest command does not apply migrations. It relies on the backend service having already run them in its startup command. The current test passed against a database with no `alembic_version` table at all. As soon as a migration adds tables that tests use, the local result will depend on whether the backend service started and how recently.
  2. Vitest does not type-check, so a type error passes `npm test` locally and fails the CI "Type-check" step.
- Evidence: After the README's `up` failed on the port clash, so the backend never started, `docker compose run --rm backend python -m pytest` passed, and the probe showed `alembic_version table: None`. With a type error added through a read-only bind mount of a scratch copy of `App.tsx`, `npm test` reported `1 passed` (exit 0) and `npm exec -- tsc --noEmit` reported `error TS2322` (exit 1). See P04, "Backend test uses PostgreSQL" and "STARTER-002 type-check experiment".
- How to verify: Compare the steps in `ci.yml` with the README commands, then repeat the two experiments above.
- Severity: Low
- Confidence: High
- Basis: executed

### STARTER-003: CI never exercises the Compose path the README documents

- Requirement: The CI workflow runs the same tests a reader runs locally.
- Location: `.github/workflows/ci.yml:12-63`
- Claim: CI installs dependencies straight into the pinned `python` and `node` job containers. It never builds `backend/Dockerfile` or `frontend/Dockerfile` and never runs `compose.yaml`. A change that breaks the image build, a Compose healthcheck, `env_file`, the Vite proxy (`BACKEND_URL`), or the backend's `alembic upgrade && uvicorn` startup command would leave CI green while the README's "Running locally" fails.
- Evidence: The workflow has no `docker` or `compose` step. The CI run for the reviewed commit (`48967132672`) shows only pip install, `alembic upgrade head`, pytest, `npm ci`, `tsc`, and Vitest. See P04, "CI on the pull request".
- How to verify: Read `ci.yml`, or introduce a typo in `compose.yaml` (for example in the backend healthcheck) on a test branch and observe that CI stays green.
- Severity: Low
- Confidence: High
- Basis: inferred (from reading the workflow and the CI log; I did not push a breaking change)

### STARTER-004: Fixed host ports prevent a second checkout from starting

- Requirement: Following "Running locally" exactly starts the stack.
- Location: `compose.yaml:18-19`, `compose.yaml:33-34`, `README.md:14`
- Claim: The host ports `127.0.0.1:8000` and `127.0.0.1:5173` are hard-coded. This repository's own workflow has a builder and a reviewer working in separate checkouts, and `evidence/starter/P02.md` records that the builder's stack "was left running". The reviewer's `docker compose up --build --wait` then fails, the README offers no way around it, and its `curl` and browser instructions would silently reach the other checkout's stack.
- Evidence: `Bind for 127.0.0.1:8000 failed: port is already allocated`, and the frontend was never started. The same stack came up healthy when only the host ports were remapped. See P04, "Following Running locally".
- How to verify: With one checkout's stack running, run `docker compose up --build --wait` from a second checkout.
- Severity: Low
- Confidence: High
- Basis: executed

### STARTER-005: Conventions say Compose pins three images by digest; it pins one

- Requirement: AGENTS.md, CLAUDE.md, and docs/conventions.md agree with each other and with the repository.
- Location: `docs/conventions.md:56`
- Claim: "Compose pins the three base images by digest." `compose.yaml` pins only the PostgreSQL image (`compose.yaml:3`). The Python and Node base images are pinned in `backend/Dockerfile:1` and `frontend/Dockerfile:1`. All three are digest-pinned, so the substance holds, but the sentence points readers to the wrong file.
- Evidence: `compose.yaml` has a single `image:` line. The two other digests appear only in the Dockerfiles (and in `ci.yml`).
- How to verify: `grep -n '@sha256' compose.yaml backend/Dockerfile frontend/Dockerfile`
- Severity: Low (documentation wording)
- Confidence: High
- Basis: inferred

## Checked, no finding

- **Both suites pass by the README.** `cp .env.example .env`, `docker compose run --rm backend python -m pytest` (1 passed), and `docker compose run --rm --no-deps frontend npm test` (1 passed) ran exactly as written. I ran both twice, before and after the stack was fully up. `docker compose down` cleaned up. (executed)
- **The stack starts and serves the page** (with host ports remapped, see STARTER-004). All three services reached `healthy` under `--wait`. `GET /api/health` returned `{"status":"ok","database":"ok"}` with HTTP 200, both directly from the backend and through the Vite proxy. The frontend served the health page HTML, and the backend applied migrations on startup (`alembic_version` present afterwards). I did not render the page in a browser. The rendered text is covered by the Vitest test. (executed)
- **The backend test really uses PostgreSQL.** The test container's engine is `postgresql+psycopg://starter:***@db:5432/starter`, and `select version()` returns `PostgreSQL 19.0`. With the `db` container stopped, the same test fails with `assert 503 == 200`. The test cannot pass against anything but a reachable PostgreSQL. (executed)
- **CI passed on the reviewed commit and runs the same test files.** The Backend and Frontend checks passed on run `48967132672` for `045cd2e`. The CI log shows the same `1 passed` results with the same Python, PostgreSQL and Node image digests as Compose and the Dockerfiles. `permissions: contents: read`, `persist-credentials: false`, and `actions/checkout` is pinned to a commit SHA. (executed)
- **Nothing secret or machine-specific is committed.** The only tracked env file is `.env.example`. `.env` and `.env.*` are ignored, and both `.dockerignore` files exclude them. The only credentials are the documented local default (`starter-local`) and a throwaway CI service password (`starter-ci`). A sweep of all tracked files for home paths, usernames, hostnames, private IP addresses, tokens, keys and emails found nothing. The builder's evidence records already redact the home directory and the account handle. What remains is generic environment description (Docker Desktop on arm64, a `/tmp` scratch file name). Host ports are bound to loopback only. (executed)
- **Pinned versions match.** Every version in the `docs/conventions.md` table matches what is installed in the containers (Python 3.15.2, pip 26.2.2, the backend packages, PostgreSQL 19.0, Node 26.15.0, npm 11.21.3, and all frontend packages). `pip check` reports no broken requirements. (executed)
- **AGENTS.md, CLAUDE.md, and docs/conventions.md agree.** AGENTS.md and CLAUDE.md are byte-identical (`cmp`). Their reviewer and builder rules (write only under `reviews/` and `evidence/`, `inferred` and `executed` basis, never change code or tests, evidence per prompt) match the conventions, and the conventions do not contradict them. The only inaccuracy is in the conventions themselves (STARTER-005). (inferred)
- **Commit trailers follow the conventions.** All eight PR commits use allowed types and carry `Role: builder`, `Agent: Codex (GPT-6)`, and `Record:`. (executed)
- **Health behaviour when the database is down.** The backend returns 503 with `database: unreachable`, and the frontend treats 503 as a displayable health response rather than an error. (inferred, backend side executed through the stopped-db test)

## Out of scope

These go beyond what a starter needs. They are recorded so they are not lost.

- `@testing-library/dom` is a required peer of `@testing-library/react` 16 but is not listed in `frontend/package.json`. It is installed implicitly (10.4.2, locked in `package-lock.json`), so builds are reproducible today. Listing it explicitly, as the library's install instructions do, avoids surprises on upgrades.
- `backend/requirements.txt` pins versions but not hashes. `pip install --require-hashes` would close the remaining supply-chain gap.
- Neither side has a test for the unhappy path: backend 503 when the database is unreachable, frontend "Unable to check system health." and the 503 display.
- `frontend/vite.config.ts` sets `server.host: "0.0.0.0"` unconditionally. Inside Compose the host port is loopback-only, but a reader running `npm run dev` outside Docker exposes the dev server on their network.
- CI has no dependency caching and no automated update mechanism (for example Dependabot) for the pinned image digests and the `actions/checkout` SHA.

# Starter review, round 2 (verification)

- Reviewed commit: `d6c9841818c5099c70e52871e23e6dd1e055a62d` (branch `chore/starter`, pull request #1 "Starter project")
- Previous round: [`round-1.md`](round-1.md) at `045cd2e`, judged in [`decisions.md`](decisions.md) at `2d38984`
- Commits verified: `e4fa358` (STARTER-001), `9eae435` (STARTER-002), `6566ab0` (STARTER-004), `92bd1ac` (STARTER-005), `d6c9841` (P11 record)
- Role: reviewer
- Agent: Claude Code (Claude Opus 5.5)
- Evidence: [`evidence/starter/P13.md`](../../evidence/starter/P13.md)

## Summary

All four fix-now findings are resolved. I checked each one myself and did not rely on `evidence/starter/P11.md`. One new Low finding, STARTER-006, comes from the STARTER-001 fix: the frontend mounts only selected files, so a change to `frontend/package.json` is still tested against the copy in the image. STARTER-003 was deferred and is not reopened here.

## Fix-now findings

### STARTER-001: README test commands test the image, not the working tree: resolved

- Fix: `e4fa358` bind-mounts `./backend:/app` and the frontend `src/`, `index.html`, `tsconfig.json` and `vite.config.ts` (`compose.yaml:15-16`, `compose.yaml:33-37`). It also adds `--reload` to the backend command (`backend/Dockerfile:8`).
- Check, frontend: I built the stack with `docker compose up --build --wait`, then changed the status text in `frontend/src/App.tsx`. I ran `docker compose run --rm --no-deps frontend sh -ec 'npm exec -- tsc --noEmit && npm test'` with no rebuild. It reported `1 failed`, `Unable to find an element with the text: API: ok · Database: ok`, and showed the new `API is ok, database is ok` in the rendered DOM `[exit 1]`. The running Vite server also served the edited source (`curl http://localhost:5173/src/App.tsx` contained `API is ${status}, database is ${database}`).
- Check, backend: I changed `backend/app/main.py` to return `"status": "broken"`. With no rebuild, `docker compose run --rm backend sh -ec 'python -m alembic upgrade head && python -m pytest'` reported `1 failed ... {'status': 'broken'} != {'status': 'ok'}` `[exit 1]`. The running backend reloaded within about a second (`{"status":"broken","database":"ok"}`) and went back to `ok` after the revert.
- Baseline: both README commands passed on the unmodified tree, before the breaks and after the reverts.
- Reverts: `git checkout --` each time. `git status --short` was empty afterwards, and nothing was committed.
- Basis: executed

### STARTER-002: The local test path skips two steps that CI runs: resolved

- Fix: `9eae435` changes the README commands to `python -m alembic upgrade head && python -m pytest` and `npm exec -- tsc --noEmit && npm test` (`README.md:24-25`). These match the CI steps.
- Check, type error: I appended `export const typeErrorProbe: number = "not a number";` to `frontend/src/App.tsx`. With no rebuild, the README frontend command stopped at `src/App.tsx(43,14): error TS2322: Type 'string' is not assignable to type 'number'.` `[exit 1]`. For contrast, plain `npm test` on the same tree reported `1 passed` `[exit 0]`, which was the round-1 gap.
- Check, migrations: I used a throwaway Compose project (`COMPOSE_PROJECT_NAME=p13-migrate`, fresh database volume, backend service never started). Before the run, `alembic_version present before: False`. The README backend command then passed (`1 passed`), and afterwards `alembic_version present after: True`, `version: 0001`. `docker compose ps -a` showed only `db running`, so the migration came from the test command, not from the backend service.
- Reverts: as above. The tree was clean afterwards.
- Basis: executed

### STARTER-004: Fixed host ports prevent a second checkout from starting: resolved

- Fix: `6566ab0` maps `127.0.0.1:${BACKEND_PORT:-8000}` and `127.0.0.1:${FRONTEND_PORT:-5173}` (`compose.yaml:21`, `compose.yaml:40`). It documents both variables, commented out, in `.env.example` and adds a README paragraph (`README.md:19`).
- Check: I started this checkout with the default `.env`. In a fresh clone of the same commit (`$SCRATCH/stack2`), I set `BACKEND_PORT=18000` and `FRONTEND_PORT=15173` in its `.env`. Both `docker compose up --build --wait` runs succeeded, and `docker compose ls` showed both projects `running(3)` at once. All six containers were `healthy`, on `127.0.0.1:8000`/`5173` and `127.0.0.1:18000`/`15173`. Each backend and each Vite proxy returned `{"status":"ok","database":"ok"} HTTP 200`, and both frontends served `<title>System health</title>`. Both README test commands passed in the second checkout while the first stack was still running.
- Default behaviour is unchanged when the variables are unset: the first stack bound 8000 and 5173.
- Basis: executed

### STARTER-005: Conventions say Compose pins three images by digest: resolved

- Fix: `92bd1ac` changes `docs/conventions.md:56` to: "`compose.yaml` pins the PostgreSQL image by digest. `backend/Dockerfile` and `frontend/Dockerfile` pin the Python and Node base images by digest."
- Check: `grep -n '@sha256' compose.yaml backend/Dockerfile frontend/Dockerfile` shows `compose.yaml:3` (postgres), `backend/Dockerfile:1` (python) and `frontend/Dockerfile:1` (node). This matches the new text.
- Pinning unchanged: `git diff 2d38984 HEAD -- compose.yaml backend/Dockerfile frontend/Dockerfile .github/workflows/ci.yml` changes no `image:`, `FROM` or `sha256` line. `.github/` is untouched. All three digests are identical to round 1.
- Basis: executed

## New findings

### STARTER-006: The frontend still tests the image's copy of `package.json`

- Requirement: A reader who follows "Running locally" gets a trustworthy baseline: passing tests mean the reader's code passes (the STARTER-001 requirement, as fixed in `e4fa358`).
- Location: `compose.yaml:33-37`, `frontend/Dockerfile:4-6`, `README.md:21-25`
- Claim: `e4fa358` mounts an allowlist of frontend files (`src/`, `index.html`, `tsconfig.json`, `vite.config.ts`). It does not mount `package.json` or `package-lock.json`, and the README now says the commands check the working tree without saying when a rebuild is still needed. A change to an npm script or to the dependencies is ignored by the README commands until the reader runs `--build`. The same applies to any new top-level frontend file, such as a `vitest.config.ts` or a test setup file, which the image does not contain and the allowlist does not mount. This is the STARTER-001 behaviour, narrowed to these files. The backend mounts its whole directory and is not affected, except that installed packages still come from the image when `requirements.txt` changes.
- Evidence: I changed `"test": "vitest run"` to `"test": "echo package.json test script changed && exit 1"` in `frontend/package.json`. With no rebuild, the README frontend command reported `1 passed` `[exit 0]`, and `docker compose run --rm --no-deps frontend cat package.json` still showed `"test": "vitest run"`. Reverted afterwards. See P13, "Probe: frontend files outside the bind mounts".
- How to verify: With the stack built, edit the `test` script in `frontend/package.json` so it fails, then run `docker compose run --rm --no-deps frontend sh -ec 'npm exec -- tsc --noEmit && npm test'`. It passes until you rebuild.
- Severity: Low. Edits to source files are now handled correctly, which covers the common case. The remaining gap affects script, configuration and dependency changes. A sentence in the README saying to rerun `docker compose up --build --wait` after changing those files, or mounting the whole frontend directory with an anonymous volume for `node_modules`, would close it.
- Confidence: High
- Basis: executed

## Checked, no finding

- **Commit hygiene.** All five commits since `2d38984` use allowed types and carry `Role: builder`, `Agent: Codex (GPT-6)` and `Record: evidence/starter/P11.md`. Each fix commit names its finding in `Finding:`. The fixes touch only the files the decisions call for. `.github/workflows/ci.yml` is unchanged, which is consistent with deferring STARTER-003. (executed)
- **Bind-mounted caches stay out of Git.** Because the backend directory is now bind-mounted, test runs write `__pycache__/` and `.pytest_cache/` into the working tree. `git status --short --ignored` lists them only as ignored (`!!`), so the existing `.gitignore` covers them. (executed)
- **Default ports and README URLs.** With `BACKEND_PORT` and `FRONTEND_PORT` unset, the stack binds `127.0.0.1:8000` and `127.0.0.1:5173` as before, so the README URLs still work for a single checkout. Ports are still bound to loopback only. (executed)

## Not raised earlier

None. I found no issue in the round-1 code that round 1 missed.

## Status

Status: all fix-now findings resolved; one new finding remains: STARTER-006 (Low).

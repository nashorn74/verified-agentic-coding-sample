# Starter review, round 3 (narrow verification)

- Reviewed commit: `6e89304251b906721b2525836386b6fb74f999c0` (branch `chore/starter`, pull request #1 "Starter project")
- Previous round: [`round-2.md`](round-2.md) at `d6c9841`, judged in the Round 2 section of [`decisions.md`](decisions.md) at `9e73a79`
- Commits after `d6c9841`: `07dbf41` (round 2 review), `9e73a79` (round 2 decision), `424abc1` (fix for STARTER-006), `6e89304` (P11 attempt 2 record)
- Role: reviewer
- Agent: Claude Code (Claude Opus 5.5)
- Evidence: [`evidence/starter/P13-attempt-02.md`](../../evidence/starter/P13-attempt-02.md)
- Scope: the README note for STARTER-006 only. STARTER-001 to STARTER-005 are not reopened.

## Summary

The README note resolves STARTER-006. I ran it on the frontend: a changed `test` script in `frontend/package.json` is ignored by the README test command until the rebuild, and used after running `docker compose up --build --wait`. The backend part of the note is also accurate. A package added to `backend/requirements.txt` is not installed in the container until the same rebuild, even though the container sees the edited file through the bind mount. The rebuild command works exactly as written. The README change adds no new finding.

## Checks

### 1. Diff since `d6c9841`

- Result: the two builder commits touch only `README.md` and `evidence/starter/P11-attempt-02.md`. The full `git diff --stat d6c9841..HEAD` also lists `evidence/starter/P13.md`, `reviews/starter/round-2.md` and `reviews/starter/decisions.md`. Those files come from the round 2 review commit (`07dbf41`, Role: reviewer) and the developer's decision commit (`9e73a79`, Role: developer), not from the builder.
- Detail: `424abc1` changes only `README.md` (2 lines added, at `README.md:17`). `6e89304` adds only `evidence/starter/P11-attempt-02.md`. `git diff --stat 9e73a79..HEAD` lists exactly those two files. No application code, test, configuration or workflow file changed after `d6c9841`.
- Commit hygiene: both builder commits use allowed types and carry `Role: builder`, `Agent: Codex (GPT-6)` and `Record: evidence/starter/P11-attempt-02.md`. `424abc1` carries `Finding: STARTER-006`.
- Basis: executed

### 2. STARTER-006: frontend `package.json` change needs a rebuild: resolved

- Note under review (`README.md:17`): "After changing `frontend/package.json`, `frontend/package-lock.json`, or `backend/requirements.txt`, run `docker compose up --build --wait` again to rebuild the images with the updated dependencies before running tests."
- Before the rebuild: with the stack built from the clean tree, I changed `"test": "vitest run"` to `"test": "echo package.json test script changed && exit 1"` in `frontend/package.json`. The README frontend command `docker compose run --rm --no-deps frontend sh -ec 'npm exec -- tsc --noEmit && npm test'` still ran `> vitest run` and reported `1 passed` `[exit 0]`. `grep '"test"' package.json` inside the container showed `"test": "vitest run"`.
- After the rebuild: I ran `docker compose up --build --wait`. The frontend image was rebuilt, and the container's `package.json` then showed the changed script. The same README command ran `> echo package.json test script changed && exit 1`, printed `package.json test script changed` and exited `[exit 1]`.
- Revert: `git checkout -- frontend/package.json`, followed by the rebuild command. The README frontend command then reported `1 passed` again. Nothing was committed.
- Conclusion: the note describes the behaviour correctly and tells the reader the step that fixes it. This closes STARTER-006 as the developer scoped it in `decisions.md` ("Frontend bind mounts leave out package.json and package-lock.json"). `package-lock.json` is handled by the same build step (`frontend/Dockerfile:4-5` copies it and runs `npm ci`) and is not bind-mounted (`compose.yaml:33-37`). I did not change the lockfile separately (inferred for that file).
- Basis: executed

### 3. Backend part of the note: accurate

- Claim in the note: `backend/requirements.txt` changes also need `docker compose up --build --wait`. The builder said in P11 attempt 2 that this was checked only by reading the configuration.
- Why it matters: unlike the frontend, the backend bind-mounts its whole directory (`compose.yaml:16`). The container therefore sees the edited `requirements.txt` straight away, but packages are installed into the image's site-packages at build time (`backend/Dockerfile:4-5`), which the mount does not cover.
- Before the change: `docker compose run --rm --no-deps backend python -c "import six; ..."` failed with `ModuleNotFoundError: No module named 'six'` `[exit 1]`.
- Before the rebuild: I appended `six==1.17.0` to `backend/requirements.txt`. Inside the container, `grep six requirements.txt` printed `six==1.17.0`, so the mount delivered the edit, but `import six` still failed with `ModuleNotFoundError` `[exit 1]`. The README backend test command still passed (`1 passed`), because no test uses the package.
- After the rebuild: `docker compose up --build --wait` ran `pip install -r requirements.txt` in the image build (`Collecting six==1.17.0`, `Successfully installed ... six-1.17.0 ...`) and exited 0. `import six` then printed `1.17.0` `[exit 0]`.
- Revert: `git checkout -- backend/requirements.txt`, then the rebuild command. `import six` failed again, which shows the image matches the committed requirements. Both README test commands then passed. Nothing was committed.
- Conclusion: the backend part of the note is accurate for this setup. A change to `backend/requirements.txt` takes effect in the backend container only after the rebuild the note gives.
- Basis: executed

### 4. The rebuild command works as written

- I ran `docker compose up --build --wait` exactly as written in the note four times: once to rebuild the frontend with the changed script, then once each with Docker's own exit code captured (no pipe) after the frontend revert, with the backend change, and after the backend revert. Each rebuilt the images, recreated the backend and frontend containers, waited until all three services were `Healthy`, and exited 0. It works whether or not the stack is already up. Here the stack was up each time, and the first `up --build --wait` of the session started it from nothing.
- `docker compose run` uses the image that `up --build` rebuilds, so the README test commands see the rebuilt images with no further step. The before and after results in checks 2 and 3 show this.
- Basis: executed

## Observation (not a finding)

Round 2 also said, in the claim and severity text for STARTER-006, that a new top-level frontend file (for example `vitest.config.ts` or a test setup file) is not covered by the frontend bind mounts. The new note names only the three dependency files. The developer's decision scoped STARTER-006 to `package.json` and `package-lock.json`, and the README change did not create this gap, so I do not raise it as a new finding. A rebuild would pick such a file up (`frontend/Dockerfile:6` copies the whole directory), but the note does not tell readers to rebuild for it. Basis: inferred, from `compose.yaml:33-37` and `frontend/Dockerfile:6`. The developer can decide whether this needs anything.

## New findings

None. The README change introduced no new issue. The next ID would be STARTER-007.

## Clean-up

The stack was stopped with `docker compose down` and the temporary `.env` was removed. `git status --short --untracked-files=all` was empty before this review was committed. Only git-ignored Python caches were left (`git status --short --ignored`).

Status: STARTER-006 resolved, no new findings

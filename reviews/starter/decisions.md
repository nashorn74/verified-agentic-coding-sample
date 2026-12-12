# Decisions: starter, review round 1

- Review: reviews/starter/round-1.md
- Reviewed commit: 045cd2e
- Reviewer: Claude Code
- Decided by: Kumho Jeong (developer)

## Summary

| ID | Validity | Action |
|---|---|---|
| STARTER-001 | valid | fix-now |
| STARTER-002 | valid | fix-now |
| STARTER-003 | valid | defer |
| STARTER-004 | valid | fix-now |
| STARTER-005 | valid | fix-now |

## STARTER-001: README test commands test a stale image

- Validity: valid
- Action: fix-now
- Evidence: evidence/starter/P04.md. The reviewer broke App.tsx on purpose,
  and the README test command still passed until the images were rebuilt
  with --build. The finding is executed, not inferred.
- Reason: The starter project is what readers edit throughout the book. If
  the documented test command keeps testing the last build, readers get
  false passes from the first chapter. This must be fixed before anything
  is built on top of it.
- Verified by: To be confirmed in P11 by repeating the reviewer's check, and
  by the round 2 review.

## STARTER-002: Local commands skip migrations and the type check

- Validity: valid
- Action: fix-now
- Evidence: reviews/starter/round-1.md. CI runs `alembic upgrade head` and
  `tsc --noEmit`; the README commands run neither, so a type error passes
  `npm test` locally.
- Reason: The starter promises that a reader's local run matches CI. The fix
  is small: make the local commands do the same steps.
- Verified by: To be confirmed in P11 with a type error that now fails
  locally, and by the round 2 review.

## STARTER-003: CI does not build the Dockerfiles or run Compose

- Validity: valid
- Action: defer
- Evidence: reviews/starter/round-1.md. The workflow runs the test suites
  directly and never exercises the README path.
- Reason: P03 kept CI to one minimal workflow on purpose, so that each later
  check is added visibly in its own step. A Compose smoke test is a good
  candidate for one of those later steps. Deferred, not dismissed.
- Verified by: Not applicable. Revisit when CI is extended.

## STARTER-004: Fixed host ports block a second checkout

- Validity: valid
- Action: fix-now
- Evidence: reviews/starter/round-1.md. Ports 8000 and 5173 are fixed in
  compose.yaml, so two checkouts cannot run their stacks at the same time.
- Reason: The method in this book recommends reviewing in a separate
  checkout on the same machine, so this conflicts with the workflow the
  starter is meant to support. Making the ports configurable through
  environment variables with the current values as defaults is a small
  change.
- Verified by: To be confirmed in P11 by starting two stacks on different
  ports, and by the round 2 review.

## STARTER-005: Conventions misdescribe where images are pinned

- Validity: valid
- Action: fix-now (documentation only)
- Evidence: reviews/starter/round-1.md. docs/conventions.md says Compose pins
  three images by digest; only one is pinned in compose.yaml, and the other
  two are pinned in the Dockerfiles.
- Reason: All three images are pinned, so the code is correct. The
  documentation is not. Correct the conventions text; do not change the
  pinning.
- Verified by: Round 2 review.

## Round 2

- Review: reviews/starter/round-2.md
- Reviewed commit: d6c9841
- Result: STARTER-001, 002, 004, and 005 resolved. STARTER-003 stays deferred.

### STARTER-006: Frontend bind mounts leave out package.json and package-lock.json

- Validity: valid
- Action: fix-now (documentation only)
- Evidence: evidence/starter/P13.md. A failing change to the test script
  still passed the README command until the images were rebuilt with
  --build. Introduced by e4fa358, the fix for STARTER-001.
- Reason: Mounting package.json would not solve this. Dependencies are
  installed in the image's node_modules, so adding or changing a dependency
  needs a rebuild anyway. Rebuilding after a dependency change is a normal
  limit of a development container. The right fix is to tell readers when
  to rebuild, not to change the Compose setup again and risk another round.
- Verified by: Developer review of the README change. No round 3 review:
  the change is documentation only and touches no code or configuration.

### Stopping decision

The repair loop stops after this documentation fix. The remaining finding
is resolved by documentation, and a further Compose change would add risk
to a starter project without changing what readers can do.

## Round 3

- Update: I decided to run a round 3 review after all, because the builder
  verified the README note only by reading the build configuration, and the
  backend part of the note had not been run.
- Review: reviews/starter/round-3.md
- Reviewed commit: 6e89304
- Result: STARTER-006 resolved. The backend part of the note was confirmed
  by running it. No new findings.

### Observation: new top-level frontend files are not covered by the note

- Raised by the reviewer as an observation, not a finding.
- Action: dismiss
- Reason: Adding new top-level files to the frontend is rare in this book's
  workflow, and covering every case would turn the README note into a
  manual on Docker bind mounts. The note covers the cases readers will
  meet: dependency changes.

### Final decision

Stop here and merge. All fix-now findings are resolved and verified by
running them; STARTER-003 stays deferred.

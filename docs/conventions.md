# Repository conventions

## Pull requests and history

- Work reaches `main` only through pull requests. Open one pull request per reviewable unit, such as the starter project, a feature specification, or a feature implementation. Keep the review and the fixes it leads to in the same pull request so readers can see each finding and its fix together.
- The developer opens, judges, and merges pull requests. This is a single-developer project with no separate approver. The developer signs off by committing `decisions.md` and merging the pull request.
- Agents never merge a pull request.
- Use a merge commit. Never squash, amend, rebase published commits, or force-push.

## Commits

Use the commit types `chore`, `feat`, `test`, `fix`, `ci`, `docs`, `review`, `decision`, and `evidence`.

End every commit message with these trailers:

```text
Role: builder | reviewer | developer
Agent: <tool and model, or "none" for human commits>
```

Include `Spec:`, `Finding:`, and `Record:` trailers where they apply.

## Reviews

- Each review targets one commit. Record its full SHA in the review file.
- Save the reviewer's output unedited in `reviews/<unit>/round-<n>.md`. These files are the source of truth. A pull request comment may summarize and link to them, since comments do not appear in the Git history.
- Finding IDs are unique across the repository and begin with the unit prefix, for example `STARTER-001`, `SPEC-001`, and `BOOKING-001`.
- Each finding includes its ID, requirement, location (`file:line`), claim, evidence, how to verify, severity, confidence, and basis. Use `executed` when the reviewer ran something and `inferred` when the reviewer only read the code.

## Decisions

The developer saves their judgment in `reviews/<unit>/decisions.md`. For each finding, record the finding ID, validity, action, evidence, reason, and who verified it. Record validity and action separately.

| Field | Allowed values |
| --- | --- |
| Validity | `valid`, `invalid`, `inconclusive`, `out-of-scope` |
| Action | `fix-now`, `defer`, `dismiss`, `investigate` |

A valid finding can be deferred. Exclude out-of-scope findings from the count of wrong findings.

## Evidence

- Save the commands run and their full output in the repository. Each tool keeps one continuing session for the project. Keep evidence per prompt by writing `evidence/<unit>/<prompt-id>.md` for every prompt, with the prompt ID, role, agent and model, base commit SHA, every command and its full output, and the resulting commit SHAs. If the prompt ran no commands, the record says so.
- Never overwrite a record. If a prompt runs again for the same unit, add an attempt suffix, for example `P10-BOOKING-001-attempt-02.md`.
- Agent-written records may be incomplete. When a pull request is finished, the developer separately exports the tool's own session transcript, removes secrets, and commits a copy to `evidence/<unit>/sessions/`. If anything was removed, the file says so. Where the records differ, the transcript is authoritative.
- Save screenshots, when taken, in `evidence/<unit>/screenshots/`.

## Safety

Keep secrets and personal data out of the repository. Configuration comes from environment variables documented in an `.env.example` file.

## Versions

### Dependency versions

The builder records the actual installed versions here. No project dependencies are installed for the starter.

### Agent tooling

The developer fills in the tool, version, and model for each entry.

| Entry | Tool | Version | Model |
| --- | --- | --- | --- |
| 1 | `<tool>` | `<version>` | `<model>` |
| 2 | `<tool>` | `<version>` | `<model>` |

# Project instructions

This repository accompanies a book about verified agentic coding. One agent builds, a second agent reviews independently, and a human developer decides which review findings to act on.

Follow the [repository conventions](docs/conventions.md) for pull requests, commits, reviews, decisions, and run evidence.

Either tool can take either role. The prompt specifies the role for the session.

## Builder

Implement exactly what the spec says and write tests for each requirement. List assumptions explicitly for the developer. Make small commits that follow the conventions and save run evidence for each prompt.

## Reviewer

Never change application code or tests. Write only under `reviews/` and `evidence/`, report findings in the required format, and label findings `inferred` when based on reading alone or `executed` when you ran something to verify them.

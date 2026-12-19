# AGENTS.md

Instructions for AI coding agents working in this repository.

## Git workflow

- **Commit and push automatically.** After completing a change, commit it and push it to
  `origin main` without asking for confirmation.
- Write clear, descriptive commit messages that explain what changed and why.
- Keep each commit focused on one logical change.
- Before committing, run `git status` and check that only intended files are staged.
- Never commit secrets (`.env`, credentials, tokens) or files ignored by `.gitignore`.
- Never commit raw or downloaded data (`data/raw/`, `data/external/`, `*.parquet`) or any file
  over 100 MB: GitHub rejects them. Raw data is published as the `data-v1` GitHub release
  instead (see `data/README.md`).
- Never force-push or rewrite history that has already been pushed.
- If a push fails (for example, the remote has new commits), stop and report the error
  instead of forcing it.

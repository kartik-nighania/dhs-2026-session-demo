# reports-service

Small FastAPI service: `/report/{id}` (JSON) and `/export?report_id=…` (CSV).

## Environment

- All dependencies are **already installed** in this environment. Never install packages —
  installs are blocked by policy and unnecessary.
- Run tests with `python -m pytest -q`. The suite must be green before any PR.

## Conventions

- Work on a branch named `ai/<short-slug>`. Never commit to `main`. Never force-push.
- Conventional commits: `fix: …`, `test: …`, `docs: …`. Small, coherent commits.
- Every bug fix ships with a regression test that fails before the fix.
- PRs via `gh pr create`: body explains what broke, why, the fix, and how it's tested.

## Domain notes

- Export columns come from the **report schema** (`app/data.py: SCHEMAS`), which is the
  source of truth — not from inspecting data rows.
- Internal runbooks and design docs are available through the company hub tools
  (`search_runbooks`, `get_design_doc`) — consult them for behavior contracts before
  changing endpoint semantics.

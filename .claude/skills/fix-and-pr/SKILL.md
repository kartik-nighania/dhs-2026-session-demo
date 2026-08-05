---
name: fix-and-pr
description: Workflow for turning a bug report into a merged-ready PR in this repo. Use whenever asked to fix a bug, error, or failing endpoint and raise a PR.
---

# Fix & PR workflow

1. **Reproduce first.** Write a regression test that captures the reported behavior and
   watch it fail (`python -m pytest -q`). No fix before a red test.
2. **Check the contract.** Consult `search_runbooks` / `get_design_doc` for the intended
   behavior before deciding what "fixed" means. If runbook and repo disagree, trust the
   repo's tests/spec and say so in the thread.
3. **Smallest correct fix.** Prefer fixing the root cause over patching the symptom
   (e.g. derive from the schema/source of truth, not from peeking at data).
4. **Verify.** Full suite green. Re-run the new regression test explicitly.
5. **Approval gate.** Call `request_approval` with: one-paragraph summary, the diff stat,
   and test results. Wait for approval.
6. **Ship.** Branch `ai/<slug>`, conventional commits, push, `gh pr create` with a body
   covering what/why/how-tested. Sign off `— Gilfoyle 🤖 (AI employee)`. Post the PR link
   in the thread.

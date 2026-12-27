# Agentic Workflow Simplifier

When a job is too big and complicated for one AI (like writing a whole report),
this "Captain" AI breaks the job into small pieces and assigns them to different AI specialists
so nobody gets confused or overwhelmed.

<!-- current-status:start -->
## Current status

Last update applied: 2026-12-27.

**Changed in this update**

- The run command in this README now starts the program as a module.
- Updated `.gitignore`.

**Checked**

- Python 3.12 on macOS: dependencies install and the command produces a draft.

**Not checked**

- This repository has no automated tests.
- No AI model is called; the output is produced by the code itself.
<!-- current-status:end -->

## What This Is

A tiny library to run agent workflows as graphs:

- Nodes = tasks (planner, worker, reviewer, etc.).
- Edges = dependencies or feedback loops.
- Engine executes nodes when dependencies are satisfied.

The default example: `Planner -> Worker -> Reviewer -> (back to Worker if needed)`.

## IP-Safety Boundaries

- No advanced scheduling, fairness, or routing.
- No integration with proprietary orchestration platforms.
- All in-memory, straightforward Python.

## Files

- `src/engine.py` -- minimal graph runner.
- `src/nodes.py` -- sample planner/worker/reviewer nodes.
- `src/examples.py` -- example workflow.
- `src/main.py` -- CLI entry.

## Quickstart

```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt

python -m src.main "Write a short report about caching."
```

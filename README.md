# Agentic Workflow Simplifier

> 10th Grade Explanation
When a job is too big and complicated for one AI (like writing a whole report),
this "Captain" AI breaks the job into small pieces and assigns them to different AI specialists
so nobody gets confused or overwhelmed.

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

python src/main.py "Write a short report about caching."
```

---
name: idea-to-experiment
description: Use when turning raw research ideas into threads, hypotheses, experiment plans, evidence notes, or next actions in an agentic research repo.
---

# Idea To Experiment

Use this skill when the user is brainstorming, triaging ideas, creating a research thread, or planning experiments.

## Workflow

1. Check `ideas/inbox.md` for related raw ideas.
2. If the idea needs repeated attention, create or update a thread:

```bash
python3 scripts/new_thread.py <thread-id> --title "Working title"
```

3. Fill the thread files:
   - `overview.md`: core question and why it matters
   - `hypotheses.md`: testable hypotheses
   - `experiments.md`: planned experiments
   - `evidence.md`: supporting and contradicting observations
   - `status.md`: current blocker and next action
4. Add small follow-ups to `memory/todo.md`.
5. Add larger next actions to `memory/next_steps.md`.

## Good Experiment Plans

Prefer plans that include:

- one question
- config or command
- inputs
- expected outputs
- success criteria
- artifact path
- how the result would change the thread status

For a promotion checklist, read `references/thread-promotion.md`.

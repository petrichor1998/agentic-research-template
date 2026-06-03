# Agent Protocol

This document keeps agent behavior predictable and context efficient.

## Context Budget

Read in layers:

1. Manifest and current memory.
2. Relevant thread or paper files.
3. Relevant code/config files.
4. Generated artifacts only when needed.

Do not load every memory file by default.
Use `scripts/context_pack.py` for task-specific file suggestions.

## When To Update Files

Update durable files when a future session would otherwise need chat history.

Use:

- `memory/decision_log.md` for decisions.
- `memory/current_focus.md` for current priorities.
- `memory/next_steps.md` for next actions.
- `memory/todo.md` for small checklist items.
- `memory/experiment_log.md` for run outcomes.
- thread files for exploratory lines of inquiry.
- paper files for claim and submission planning.

## Handoff Standard

A useful handoff answers:

- What is the current state?
- What changed this session?
- What was verified?
- What is blocked?
- What is the next concrete action?

Generate a starting point with:

```bash
python3 scripts/prepare_handoff.py
```

## Skill Use

Repo-owned skills live under `codex_skills/`.
Install them with:

```bash
python3 scripts/install_codex_skills.py
```

Add a new skill only when a workflow repeats or needs reliable procedural guidance.

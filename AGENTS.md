# AGENTS.md

This repository is designed for agent-enabled research. Optimize for continuity, reproducibility, and traceability.

## Startup

At the start of each task, read these files when they exist:

1. `research_manifest.yaml`
2. `memory/project_brief.md`
3. `memory/current_focus.md`
4. `memory/next_steps.md`
5. `memory/todo.md`
6. `memory/decision_log.md`

If the task involves an exploratory idea, also read the relevant `threads/<thread-id>/` folder.
If the task involves a paper claim, also read the relevant `papers/<paper-id>/` folder.
If context is unclear, run:

```bash
python3 scripts/context_pack.py --task "<task description>"
```

## Working Rules

- Prefer small, attributable changes.
- Keep stable experiment behavior in configs, not in ad hoc code branches.
- Keep generated artifacts under `artifacts/runs/` or another documented artifact root.
- Do not rely on chat history as project memory.
- Use `memory/todo.md` for small durable follow-ups.
- Use `memory/decision_log.md` for decisions future sessions must respect.
- Use `memory/project_journal.md` only for dated narrative, not as the main source of truth.

## Updating Memory

Update memory when the work changes project state:

- `memory/current_focus.md`: current priorities changed.
- `memory/next_steps.md`: new concrete next actions.
- `memory/todo.md`: small task added, removed, or completed.
- `memory/decision_log.md`: durable research or architecture decision.
- `memory/project_journal.md`: meaningful work, result, or direction shift.
- `memory/experiment_log.md`: experiment was run or analyzed.

Before editing memory, say which files are changing and why.

## Idea Lifecycle

- Raw thoughts start in `ideas/inbox.md`.
- Active but uncertain directions live in `threads/<thread-id>/`.
- Submission-facing stories live in `papers/<paper-id>/`.
- Separate repos are appropriate only when the direction no longer shares the main code, environment, artifacts, or paper timeline.

## Handoff

Before ending substantial work:

1. Update current focus, next steps, todo, and relevant thread/paper files.
2. Run `python3 scripts/prepare_handoff.py`.
3. Mention what changed, what was verified, and what remains next.

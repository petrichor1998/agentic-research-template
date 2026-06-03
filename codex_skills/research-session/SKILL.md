---
name: research-session
description: Use for starting, orienting, ending, or handing off work in an agentic research repo; gathers minimal context, updates durable memory, and prepares a concise session handoff.
---

# Research Session

Use this skill when the user asks to start work, resume work, summarize state, hand off to another session, or update project memory.

## Startup

1. Read `AGENTS.md`.
2. Read `research_manifest.yaml`.
3. Read only the startup memory files listed in the manifest.
4. If the task is specific, run:

```bash
python3 scripts/context_pack.py --task "<task>"
```

Read the suggested thread, paper, config, or code files only when relevant.

## During Work

Record durable state when future agents need it:

- decisions -> `memory/decision_log.md`
- priorities -> `memory/current_focus.md`
- next concrete actions -> `memory/next_steps.md`
- small checklist items -> `memory/todo.md`
- experiment outcomes -> `memory/experiment_log.md`
- meaningful narrative -> `memory/project_journal.md`

Before editing memory, announce which files are changing and why.

## Handoff

Before ending substantial work:

1. Update the relevant memory, thread, and paper files.
2. Run `python3 scripts/prepare_handoff.py`.
3. Report changed files, verification, blockers, and next action.

For a stricter checklist, read `references/handoff-checklist.md`.

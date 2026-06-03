---
name: repo-consistency
description: Use when checking whether an agentic research repo's manifest, docs, memory, threads, papers, scripts, artifacts, and skills still agree.
---

# Repo Consistency

Use this skill for consistency audits, workflow drift checks, or post-change validation.

## Workflow

1. Run:

```bash
python3 scripts/check_repo_consistency.py
```

2. Treat errors as first priority.
3. Read `research_manifest.yaml`.
4. Read canonical docs named in the manifest.
5. Check active memory files:
   - `memory/current_focus.md`
   - `memory/next_steps.md`
   - `memory/todo.md`
   - `memory/decision_log.md`
6. If papers or threads changed, inspect their folders.
7. If skills changed, verify `codex_skills/*/SKILL.md` still matches the workflow.

For a semantic checklist, read `references/consistency-checklist.md`.

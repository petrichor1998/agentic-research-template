# Agentic Research Template

Use this template to start a research project that AI agents can understand, continue, and hand off across many sessions.

The goal is simple: keep ideas, experiments, papers, decisions, and generated artifacts in predictable places so future work does not depend on chat history.

## Start A New Project

Clone or copy this template and then run the scaffold check.

Linux, macOS, WSL, or Git Bash:

```bash
python3 scripts/check_repo_consistency.py
```

Windows PowerShell:

```powershell
python scripts/check_repo_consistency.py
```

Then edit two files:

1. `research_manifest.yaml` - project name, important paths, and default commands.
2. `memory/project_brief.md` - what the project is, what it is trying to answer, and what success looks like.

If you use Codex skills, install the bundled skills:

Linux, macOS, WSL, or Git Bash:

```bash
python3 scripts/install_codex_skills.py
```

Windows PowerShell:

```powershell
python scripts/install_codex_skills.py
```

## How To Work With An Agent

Agents should start with:

1. `AGENTS.md`
2. `research_manifest.yaml`
3. the key files in `memory/`

For any focused task, ask the agent to run one of these:

Linux, macOS, WSL, or Git Bash:

```bash
python3 scripts/context_pack.py --task "<task description>"
```

Windows PowerShell:

```powershell
python scripts/context_pack.py --task "<task description>"
```

At the end of meaningful work, ask the agent:

```text
Please update the relevant memory, thread, paper, and handoff files.
```

The agent should then update the right files and run:

Linux, macOS, WSL, or Git Bash:

```bash
python3 scripts/prepare_handoff.py
python3 scripts/check_repo_consistency.py
```

Windows PowerShell:

```powershell
python scripts/prepare_handoff.py
python scripts/check_repo_consistency.py
```

## Where Things Go

- `ideas/inbox.md`: quick raw ideas.
- `threads/`: exploratory directions that need repeated work.
- `papers/`: paper-facing claims, experiments, figures, and evidence.
- `memory/`: current state, decisions, next steps, todos, experiment logs, and journal entries.
- `configs/experiments/`: stable experiment definitions.
- `artifacts/runs/`: generated outputs and run provenance.
- `docs/`: details about workflow, artifacts, repo lifecycle, and agent behavior.
- `codex_skills/`: reusable agent workflows bundled with the repo.

## Common Commands

Create a research thread:

Linux, macOS, WSL, or Git Bash:

```bash
python3 scripts/new_thread.py <thread-id> --title "Working title"
```

Windows PowerShell:

```powershell
python scripts/new_thread.py <thread-id> --title "Working title"
```

Create a paper folder:

Linux, macOS, WSL, or Git Bash:

```bash
python3 scripts/new_paper.py <paper-id> --title "Working title"
```

Windows PowerShell:

```powershell
python scripts/new_paper.py <paper-id> --title "Working title"
```

Prepare a session handoff:

Linux, macOS, WSL, or Git Bash:

```bash
python3 scripts/prepare_handoff.py
```

Windows PowerShell:

```powershell
python scripts/prepare_handoff.py
```

Check the scaffold:

Linux, macOS, WSL, or Git Bash:

```bash
python3 scripts/check_repo_consistency.py
```

Windows PowerShell:

```powershell
python scripts/check_repo_consistency.py
```

Install bundled skills:

Linux, macOS, WSL, or Git Bash:

```bash
python3 scripts/install_codex_skills.py
```

Windows PowerShell:

```powershell
python scripts/install_codex_skills.py
```

## The Basic Research Loop

1. Put rough ideas in `ideas/inbox.md`.
2. Promote serious ideas into `threads/`.
3. Define repeatable experiments in `configs/experiments/`.
4. Save generated outputs under `artifacts/runs/`.
5. Promote mature stories into `papers/`.
6. Link paper claims to artifacts in `papers/<paper-id>/evidence.yaml`.
7. Keep `memory/` updated so the next session can resume quickly.

## Rule Of Thumb

If future agents need to know it, write it down locally.
If a result supports a claim, link the claim to the artifact.
If a process becomes repeated, make it a script or a skill.

More detailed guidance lives in `docs/workflow.md` and `docs/agent_protocol.md`.

# Skills

Repo-owned skills make repeated agent workflows reliable and context efficient.

## Included Skills

- `research-session`: session startup, context gathering, and handoff.
- `idea-to-experiment`: promote ideas into threads and experiment plans.
- `paper-evidence`: maintain claim-to-evidence mappings for papers.
- `repo-consistency`: check whether manifest, docs, memory, threads, papers, and skills agree.

## Install

```bash
python3 scripts/install_codex_skills.py
```

On Windows, use `python` instead of `python3` if needed. The Bash wrapper `scripts/install_codex_skills.sh` is available for Linux, macOS, WSL, and Git Bash.

## Add A Skill

Add a skill when:

- a workflow repeats across sessions
- agents need exact procedural guidance
- a check should be performed consistently
- the process is easy to forget

Keep `SKILL.md` short. Put longer details in `references/`.

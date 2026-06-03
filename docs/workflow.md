# Workflow

This project uses a lightweight agent-enabled research loop.

## Start A Session

1. Read `AGENTS.md`.
2. Read `research_manifest.yaml`.
3. Read the startup memory files listed in the manifest.
4. Run `python3 scripts/context_pack.py --task "<task>"` if the task touches code, experiments, papers, or threads.

## Work On Ideas

Use `ideas/inbox.md` for rough thoughts.
When an idea needs repeated attention, promote it:

```bash
python3 scripts/new_thread.py <thread-id> --title "Working title"
```

Use threads for hypotheses, experiments, evidence, and unresolved questions.

## Work On Experiments

Keep stable experiment definitions in `configs/experiments/`.
Keep generated outputs in `artifacts/runs/`.
Each meaningful run should have enough local information to recover:

- objective
- config or command
- inputs
- seed or split identity when relevant
- metrics or observations
- artifact path

Summarize meaningful runs in `memory/experiment_log.md`.

## Work On Papers

When a contribution story stabilizes:

```bash
python3 scripts/new_paper.py <paper-id> --title "Working title"
```

Use `papers/<paper-id>/claims.md` for claim text.
Use `papers/<paper-id>/evidence.yaml` for machine-readable claim-to-artifact links.

## End A Session

Before handoff:

1. Update the relevant memory, thread, and paper files.
2. Run `python3 scripts/prepare_handoff.py`.
3. Report what changed, what was verified, and the next concrete action.

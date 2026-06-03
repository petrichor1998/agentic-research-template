---
name: paper-evidence
description: Use when working on paper claims, evidence manifests, figures, experiment trackers, or claim-to-artifact traceability in an agentic research repo.
---

# Paper Evidence

Use this skill when the user asks about a paper, claim, table, figure, submission plan, or evidence traceability.

## Workflow

1. Read the relevant `papers/<paper-id>/` files.
2. If no paper folder exists and the story is mature, create one:

```bash
python3 scripts/new_paper.py <paper-id> --title "Working title"
```

3. Keep claim prose in `claims.md`.
4. Keep machine-readable links in `evidence.yaml`.
5. Record required experiments in `experiments.md`.
6. Record figure/table dependencies in `figures.md`.
7. Reflect mature paper mappings in `memory/paper_alignment.md`.

## Evidence Rules

Every important claim should link to:

- artifact path
- metric, figure, table, log, or analysis type
- whether it supports or contradicts the claim
- short note on what it shows
- blockers or missing evidence

For a compact schema guide, read `references/evidence-schema.md`.

# Evidence Schema

Recommended `papers/<paper-id>/evidence.yaml` shape:

```yaml
paper:
  id: paper-id
  title: Working title

claims:
  - id: C1
    text: Claim text.
    status: draft|supported|mixed|blocked
    evidence:
      - artifact: artifacts/runs/example/summary.json
        kind: metric|figure|table|log|analysis
        supports: true
        note: What this artifact shows.
    blockers:
      - Missing ablation on dataset X.
```

Use stable claim IDs. Do not renumber existing claims casually.

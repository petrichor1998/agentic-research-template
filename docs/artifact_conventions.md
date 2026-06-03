# Artifact Conventions

Generated outputs belong under `artifacts/`, not in memory files.

## Recommended Run Layout

```text
artifacts/runs/<experiment-id>/<execution-id>/
  config.yaml
  summary.json
  logs/
  outputs/
```

For multi-run experiments:

```text
artifacts/runs/<experiment-id>/<execution-id>/run-001/
```

## Minimum Provenance

Each meaningful execution should preserve:

- config or command
- code version when available
- input data identity
- seed or split identity when relevant
- metrics or observations
- output paths

## Paper Evidence

Paper claims should link to artifact paths through:

```text
papers/<paper-id>/evidence.yaml
```

Avoid copying large generated output into `memory/`, `threads/`, or `papers/`.

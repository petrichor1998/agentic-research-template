# Repo Lifecycle

Research projects change shape. This guide keeps that change explicit.

## Idea To Thread

Create a thread when an idea:

- will need multiple sessions
- has hypotheses to test
- may split or merge later
- is not yet paper-facing

Use:

```bash
python3 scripts/new_thread.py <thread-id> --title "Working title"
```

## Thread To Paper

Create a paper folder when:

- the contribution story is stable enough to name
- claims can be written down
- experiments can be tied to those claims
- figures or tables are being planned

Use:

```bash
python3 scripts/new_paper.py <paper-id> --title "Working title"
```

## Thread Split

Split a thread when two lines need different hypotheses, experiments, or artifact sets.
Cross-link the old and new thread folders in their `overview.md` files.

## Project To Separate Repo

Split into a separate repo when at least two are true:

- it needs a different dependency stack
- it no longer shares the main code path
- it has independent datasets or artifacts
- it has an independent paper timeline
- changes for it make the original repo harder to maintain
- collaborators need a clean boundary

When splitting, create `docs/lineage.md` in the new repo with:

- parent repo URL
- parent commit
- source thread or paper
- copied code paths
- copied configs
- copied artifacts
- open provenance risks

Keep the old thread or paper folder as historical memory and link to the new repo.

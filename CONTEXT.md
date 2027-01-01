# CONTEXT.md: how a change moves through the repo

Each step reads the one before it. Start at the first step your change touches, then carry it to the end.

| Step | Folder | Holds |
|---|---|---|
| 1 | [sources/](sources/CONTEXT.md) | what the books say |
| 2 | [adr/](adr/CONTEXT.md) | what we decided where they disagree |
| 3 | [specs/](specs/CONTEXT.md) | the rules, as numbered clauses |
| 4 | [tables/](tables/CONTEXT.md) | the rules, as data |
| 5 | [src/](src/CONTEXT.md) | the engine |
| 6 | [tests/](tests/CONTEXT.md) | the check |
| 7 | [docs/](docs/CONTEXT.md), [state/](state/CONTEXT.md) | what readers and the next run see |

## Check

`uv run pytest` passes; it also checks that every relative link resolves.

## Why the folders are not numbered

These are shelves that grow, not the stages of one run with an `output/` each. Their paths are also cited by
ADRs, the run log, the golden vectors and the packaging, so the order is written here and not in the names.

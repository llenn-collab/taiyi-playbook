# AGENTS.md: the rules are code

- `uv run python check.py` must pass before a change is done. It is the only rule book; a failure says what to fix.
- `uv run python check.py next` prints the gap to work on and what to read for it.
- A rule you are tempted to write here goes in `tests/test_repo.py` or a schema instead.

Data: `sources/` texts, `specs/` clauses, `tables/`, `src/` engine, `tests/`, `adr/` decisions,
`state/` run state and gaps, `docs/` for readers. Using the calculator: [README.md](README.md).

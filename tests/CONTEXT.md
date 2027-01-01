# tests/: the check on every step before

- **Inputs:** `../specs/schemas/`, `../src/taiyi/`.
- **Process:** worked examples go in `golden_vectors.json`; outside comparisons in `oracle/`
  ([oracle/README.md](oracle/README.md)).
- **Outputs:** pass or fail.
- **Check:** `uv run pytest`

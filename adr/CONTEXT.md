# adr/: decisions

- **Inputs:** `../sources/registry.yaml`, the gap in `../state/GAP_REGISTER.md`.
- **Process:** one new `ADR-NNNN-name.md`, next number. Never rewrite an old one; supersede it.
- **Outputs:** decisions that specs cite.
- **Check:** `uv run pytest tests/test_docs.py`

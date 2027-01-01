# state/: where the research stands

- **Inputs:** `RUN_STATE.yaml` first, then the row of [routing.md](routing.md) for the active gap.
- **Process:** one run works one gap cluster and follows [../CONTEXT.md](../CONTEXT.md).
- **Outputs:** `RUN_STATE.yaml` updated, statuses in `GAP_REGISTER.md`, an entry appended to `RUN_LOG.md`.
- **Check:** `uv run pytest`

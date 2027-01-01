# src/: the engine and CLI

- **Inputs:** `../specs/`, `../tables/`.
- **Process:** `taiyi/kernel.py` holds shared mechanics; `*_jia.py`, `ming_fa.py` and `spirits.py` the scales;
  `port.py` the calendar; `chart.py` and `cli.py` the entry points; `trace.py` the rule citations. No meanings (ADR-0018).
- **Outputs:** ChartState and DerivationTrace, shaped by `../specs/schemas/`.
- **Check:** `uv run pytest`

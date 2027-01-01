# specs/: the rules and the output contract

- **Inputs:** `../sources/transcriptions/`, `../adr/`.
- **Process:** shared mechanics in `core_kernel.md` (K clauses); per-scale rules in `adapters/`; output shapes in
  `schemas/`; every output name in `glossary.yaml`. `annex_tongzong.md` is retired (ADR-0011).
- **Outputs:** numbered clauses that tables, code and traces cite.
- **Check:** `uv run pytest tests/test_glossary.py tests/test_golden.py`

## Baselines (locked in RUN-0001)

- **Base witness, both scales:** 太乙金鏡式經 (唐 王希明), 文淵閣四庫全書本, 開元 layer, `SRC-JJ-WS`
  ([ADR-0001](../adr/ADR-0001-base-witness-nian-jia.md), [ADR-0002](../adr/ADR-0002-base-witness-shi-jia.md)).
- **Lineage profiles** ([ADR-0003](../adr/ADR-0003-lineage-profiles-and-apparatus.md)): `jinjing_kaiyuan`, and
  `tongzong_dade`, the default since [ADR-0015](../adr/ADR-0015-tongzong-default.md) (太乙統宗寶鑑, 元 曉山老人,
  epoch anchored at 大德七年癸卯 = 10,155,219; the 金鏡 卷七 景祐 interpolation belongs here).

```
王希明 太乙金鏡式經 (開元, 724)  ──►  景祐 interpolation in 金鏡 卷七 (1034)
            │                                   │ same epoch offset
            └──── "推擴之" (四庫總目) ────►  曉山老人 太乙統宗寶鑑 (大德七年, 1303)
```

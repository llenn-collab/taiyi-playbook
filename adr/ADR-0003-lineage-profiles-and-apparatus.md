# ADR-0003: Lineage profiles (max 2) and apparatus criticus policy

- Status: ACCEPTED (RUN-0001, 2026-12-31). Immutable; changes need a new ADR.

## Decision
Two `lineage_profiles` are active for both scales:

| id | witness | role | 積年 anchor |
|---|---|---|---|
| `jinjing_kaiyuan` | 太乙金鏡式經, 開元 layer (`SRC-JJ-WS`) | default | 開元十二年甲子 (724) → 1,937,281, counted inclusively |
| `tongzong_dade` | 太乙統宗寶鑑 (`SRC-TZ-SDG-A/B`) + 金鏡 卷七 景祐 interpolation | alternative | 大德七年癸卯 (1303) → 10,155,219; 景祐元年 (1034) → 10,154,950; elapsed count |

Every disagreement between or within witnesses is recorded in `tables/apparatus_criticus.yaml` with `base_witness`, `variant_witness`, `rule_impact` and `selected_profile` (null until resolved). Readings are never blended; a chart is always computed under exactly one profile, named in `lineage_profile`.

## Notes (INFORMATIVE)
- The scratch audit of RUN-0001 suggests the two 積年 statements are one epoch written in two notations (1-based vs 0-based); if confirmed, the profiles coincide for annual 局 and differ only in 時計 constants and in whether 定算 exists. This is GAP-002 and is not yet normative.
- The cap of two profiles means any third reading (e.g. a modern school or an oracle's convention) enters only as an apparatus entry, never as a profile.

# ADR-0002: Base witness (底本) for `shi_jia`

- Status: ACCEPTED (RUN-0001, 2026-12-31). Immutable; superseded only by an explicit `SWITCH_LINEAGE` resolution.
- Scale: `shi_jia` (時家, 時計)

## Decision
The base witness for `shi_jia` is the same **太乙金鏡式經, 文淵閣四庫全書本 (`SRC-JJ-WS`)**: 卷一 時計 rules (推時計差法 … 推隂陽二遁時計計神法, 推冬至/夏至加時所直門法) and 卷三 陽局/陰局 立成 tables. 太乙統宗寶鑑 卷一 (求時計入太乙紀元局法, 求四計 … 所在) is the tier-2 corroborating witness and the source of profile `tongzong_dade`.

## Why
1. Same lineage argument as ADR-0001; using one 底本 for both scales keeps the shared kernel single-sourced.
2. It is the only open witness found with a worked 時計 example (卷一 推太公考時法: 陰遁 二十七局 …), and that example matches the stated 算 rule.
3. It prints the full 72-row 陰局 table; 統宗 卷十八 (its tables) is not available online (BLOCKED_EXTERNAL, BLK-001).

## Consequences
- The base witness states the 陰局 天目 start only through its table; the explicit rule (命起吕申，過大炅、和德 重留一算) comes from 統宗 卷一 and is tagged tier 2 until a base passage is found (GAP-007).
- The 金鏡 時計 epoch uses its own mean-冬至 constants, partly garbled in the OCR (全數二十六萬 闕千八百四十三 / 氣法三萬三千一百九十三); 統宗 uses 授時-type constants (歲實 3,835,046.25 / 10,500). How these map onto the hermetic Calendrical Input Port is unresolved (GAP-006).
- The open witnesses give **no fully date-anchored** `shi_jia` worked example (the one example lacks its year), so the primary-vector floor cannot be met from open sources (GAP-001, BLK-001).

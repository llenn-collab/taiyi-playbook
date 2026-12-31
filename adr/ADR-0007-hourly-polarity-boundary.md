# ADR-0007: Hourly polarity turns at 冬至 and half a year later (平氣 夏至)

- Status: ACCEPTED (RUN-0013, 2026-12-31). Immutable; changes need a new ADR. Any chart may choose another
  `boundary_params.xia_zhi_basis`.
- Gaps: GAP-006 (partly).

## Context
The hourly chart (時計) runs 陽遁 from 冬至 and 陰遁 from 夏至 (金鏡 卷一 求太乙冬夏至入紀; 統宗 卷一). The witnesses do not
say whether 夏至 is the true (定氣) solstice or the mean (平氣) one, and modern programs use the true one. The two differ
by under a day each June; 冬至 is the same in both.

## Decision
Default `ping_qi`: the yin half begins at the preceding 冬至 instant plus half the interval to the next 冬至 instant.
`ding_qi` (the true 夏至) and `named` (polarity printed by a witness) stay available (shi_jia.md S2.2).

## Why
王希明 gives the length of the yang half directly: 凡一百八十二日 … 分日之 … 為太乙變行 (金鏡 卷一 求太乙冬夏至入紀), i.e.
half a mean year counted from 冬至. That is the 平氣 夏至. His calendar (and 統宗's 授時-type 歲實) placed 夏至 by mean
division of the solar year for this purpose; the true 夏至 is a later astronomical refinement. Taking 冬至 instants from the
Port keeps the adapter hermetic.

## Consequences
- For up to about a day each June (21.5 hours in 2026) the default chart is 陽遁 where a true-solstice program shows 陰遁.
- 冬至 instants come from the Port (true solstice); a mean-冬至 option waits on the witnesses' own constants (GAP-006).
- `tests/port_shi_cases.json` fixes the Port facts on both sides of each boundary; INV-20 checks them.

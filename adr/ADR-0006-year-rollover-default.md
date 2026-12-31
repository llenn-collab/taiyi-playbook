# ADR-0006: Default year boundary for the annual chart is the 天正冬至

- Status: ACCEPTED (RUN-0011, 2026-12-31). Immutable; changes need a new ADR. The user may override it in any chart by
  choosing another `boundary_params.year_rollover`.
- Gap: GAP-005.

## Context
`year_rollover` already had four values (`dong_zhi`, `li_chun`, `lunar_new_year`, `named_sui`) but no default, so a
dated instant near New Year had no defined 歲. No witness states the 歲計 boundary directly, and the dated examples name
the 歲 by era year without a month, so they cannot distinguish the three solar or lunar boundaries.

## Decision
`dong_zhi` is the default under both profiles (nian_jia.md N0.4). The 歲 Y runs from the 天正冬至 before Y's 正月.

## Why
王希明's own account of his 積年 (金鏡 卷一 推上元積年) builds the 歲計 count on a 四分曆 whose epoch is 上元甲子冬至
and counts one 筭 per year from it; his 求冬至法 turns 積年 straight into the 天正冬至 that opens that 歲 (積年 − 1 whole
years after the epoch solstice). That makes the base witness's 歲 a solstice-to-solstice year. 立春 is the boundary of the
later 四柱 (八字) convention and has no support in the three witnesses read; 正月朔 is the civil year that the era names
follow, but nothing in the method counts from it.

## Consequences
- For instants from the winter solstice to 立春 (about six weeks) the default chart is the next 歲's; callers who want
  the 立春 or civil-year convention must say so.
- `tests/port_rollover_cases.json` fixes the expected 歲 for each rollover around the three boundaries; INV-16 checks it.
- The 統宗 profile shares the default until 統宗's own 積年 statement is checked (GAP-005 note).

# ADR-0004: Count classes and 和/不和 follow the 統宗 卷三 lists

- Status: ACCEPTED (RUN-0007, 2026-12-31). Immutable; changes need a new ADR.
- Decision owner: Tanish, resolving deviation memo DEV-002 with SWITCH_LINEAGE ("Adopt the count lists", 2026-12-31 09:32 UTC).
- Gap: GAP-017. Apparatus: APP-010.

## Context
The three witnesses state two different tests for 陰陽和: a positional parity test (張良; 金鏡 卷二, 統宗 卷三, 秘書) and
fixed lists that sort every count into a class (王希明 in 金鏡 卷二; 統宗 卷三 with the digit reasoning; 秘書 主客算).
No single rule reproduces every printed 和/不和 verdict (RUN-0005: best 15 of 24; RUN-0006: the lists fit 10 of 13
verdicts printed by 金鏡 and 統宗, 13 of 25 overall). Retry budget for GAP-017 was spent; DEV-001 authorised more sourcing
(RUN-0006) and DEV-002 put the choice to the user.

## Decision
1. Every count 1–40 has exactly one class, taken from the 統宗 卷三 lists (shared word for word by 秘書, and by 金鏡 apart
   from one slip), under both lineage profiles:
   | class | counts |
   |---|---|
   | `men_du` (八門杜塞) | 5, 15, 25, 35 |
   | `wu_tian` (無天, single digit) | 1–4, 6–9 |
   | `dan_yang` (單陽) | 10, 30 |
   | `gu_yin` (孤陰) | 20, 40 |
   | `shang_he` (上和) | 14, 18 |
   | `ci_he` (次和) | 23, 29, 32, 36 |
   | `xia_he` (下和) | 12, 16, 21, 27, 34, 38 |
   | `chun_yang` (純陽 / 重陽) | 33, 39 |
   | `chun_yin` (純陰 / 重陰) | 22, 26 |
   | `yin_zhong_chong_yang` (陰中重陽) | 11, 17 |
   | `za_chong_yang` (雜重陽) | 13, 19, 31, 37 |
   | `za_chong_yin` (雜重陰) | 24, 28 |
2. A count is 和 exactly when its class is `shang_he`, `ci_he` or `xia_he`; every other class is 不和.
3. The positional parity test is not emitted. It stays in the apparatus (APP-010) as a stated rule the printed verdicts do
   not follow consistently.
4. Contrary printed verdicts are recorded, not followed: 金鏡 卷三 陰局 37 (主算一 printed 和); 統宗 卷四 魏甘露五年
   (客算二七 printed 不和); 統宗 卷三 唐武德二年 (主筭單一 printed 筭和); and 秘書's habit of calling some single-digit
   counts 和.
5. 金鏡 卷二's 上和 entry 三十三 is read as a slip for 三十六 (the same page lists 三十三 as 重陽); its omission of 21 and
   36 is filled from 統宗.

## Consequences
- `ChartState.board` gains `zhu_suan_class`, `ke_suan_class`, `zhu_suan_he`, `ke_suan_he` (core_kernel.md K9).
- 單陽 / 孤陰 come from 秘書 (rank 3) and agree with 統宗 卷四's labels 單十 and 孤陽; 無天 and 八門杜 come from 統宗 卷三 and
  the 金鏡 tables.
- 無地 / 無人 (三才 classes) are not adopted: 統宗 卷三's list for them is garbled in the only text available.

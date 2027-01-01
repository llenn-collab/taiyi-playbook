# Ri Jia Adapter (日家, 日計)

Day charts. Turns a day count into `ji_ri_360`, `ji_sixty`, `wu_zi_yuan`, `ju`, `dun`, `ba_men_ri` and `zhi_ti`, then
calls the kernel with the 統宗 fields (K11, K13).

- Spec status: RUN-0019. Source: 太乙統宗寶鑑 read on page images (SRC-TZ-IA). `tongzong_dade` only, as Y0.1 (ADR-0012).
- Two worked day charts are printed (卷十七, n50–n51 and n55–n57). Every value they state is reproduced (V-RJ-0001, 0002).

## R0. Inputs

**R0.1 NORMATIVE.** The Port supplies `day_count_720` (0–719, 甲子 day of 局 1 = 0), `day_sexagenary_index`, and
`solar_half` only when `boundary_params.day_dun` is not `yang_only`.
- provenance: structural decision, ADR-0012.

**R0.2 NORMATIVE.** `boundary_params.day_rollover`: `zi_zheng` (midnight, DEFAULT), `zi_chu` (23:00, variant that
matches the hourly count S0.1) or `named_day`.
- source_id: SRC-TZ-IA · juan_passage: 卷一 n55 (晨前夜半子正之初) · evidence_tier: 2 · confidence: VERIFIED_PRIMARY · scan_check: RUN-0019

**R0.3 NORMATIVE.** For a civil day with Julian day number JDN, `day_count_720 = (JDN + 649) mod 720`.
```
積日 of a 歲's 天正冬至 = (3835046.25 * (積年 - 1) + 375946.10) / 10500      # inclusive: a 甲子 day counts as 1
大德七年 歲 (1303): 3709117611.41  ->  day count 3709117610, mod 720 = 170, mod 60 = 50 (甲寅)
that 冬至 day is 1302-12-14 (Julian), JDN 2196961;  170 - 2196961 = 649 (mod 720)
```
- source_id: SRC-TZ-IA · juan_passage: 卷一 求天正冬至積日術 (n33) and n29–n31 (constants) · evidence_tier: 2 · confidence: VERIFIED_PRIMARY · scan_check: RUN-0019
- corroboration: SRC-TZ-MS-CNTS pp. 47–48 gives the day figure of three 甲子 years (1444, 1504, 1564). All three match this
  count mod 360 to within 0.05 day, so the 局 is attested twice. They differ by exactly 360 mod 720 (GAP-019).
- **Against (RUN-0020, GAP-019):** the same manuscript, pp. 9–10, works 1569-12-07 (Julian) from a 甲子 day in 423 and gets 局30 where this count
  gives 局54. Its start keeps the 60-day cycle but not the 360-day one. The section is marked 新增 (later addition).
- corroboration: 局 1 of 甲子元 must be a 甲子 day, so 局 and day branch must agree mod 12. Both worked charts do.

**R0.4 NORMATIVE.** When `solar_half` is supplied, the whole day takes the half in force when the day ends.
- provenance: structural decision, ADR-0012; no witness states it.

## R1. 紀, 元 and 局

**R1.1 NORMATIVE.**
```
ji_ri_360  = day_count_720 mod 360
ji_sixty   = floor(ji_ri_360 / 60) + 1
wu_zi_yuan = floor(ji_ri_360 / 72)
ju         = (ji_ri_360 mod 72) + 1
```
- source_id: SRC-TZ-IA · juan_passage: 卷一 求日計 … 局法 (n53: 積日 plus the days sought; 所求同月計) · evidence_tier: 2 · confidence: VERIFIED_PRIMARY · scan_check: RUN-0019

**R1.2 NORMATIVE.** `ri_gan_zhi = day_count_720 mod 60` and MUST equal the Port's `day_sexagenary_index`.
- source_id: SRC-TZ-IA · juan_passage: 卷一 n33 · evidence_tier: 2 · confidence: VERIFIED_PRIMARY · scan_check: RUN-0019

## R2. Polarity: the book contradicts itself (GAP-020)

**R2.1 NORMATIVE.** With `day_dun = yang_only` (DEFAULT), `dun = yang_dun`.
- source_id: SRC-TZ-IA · juan_passage: 卷一 n55 and n57 (唯時計夏至後用陰局) · evidence_tier: 2 · confidence: VERIFIED_PRIMARY · scan_check: RUN-0019

**R2.2 NORMATIVE.** With `day_dun` = `ping_qi`, `ding_qi` or `named`, `dun` follows `solar_half`, as S2.1 and S2.2.
- source_id: SRC-TZ-IA · juan_passage: 卷十九 明太乙出兵舉事用日之術 (n103: 冬至用以陽局夏至用以陰局) · evidence_tier: 2 · confidence: VERIFIED_PRIMARY · scan_check: RUN-0019
- NOTE (INFORMATIVE): the default follows 卷一 because that is the chapter that teaches the calculation, and it says so twice.
  Both worked day charts are 陽局 but neither gives a season, so neither settles it. From 夏至 to 冬至 the choice changes
  the whole board.

## R3–R4. 合神 and duty gate

**R3.1 NORMATIVE.** `heshen = branch_order[(1 - ri_gan_zhi) mod 12]`.
- source_id: SRC-TZ-IA · juan_passage: 卷二 n69 and n75–n77 · evidence_tier: 2 · confidence: VERIFIED_PRIMARY · scan_check: RUN-0019

**R4.1 NORMATIVE.** `ba_men_ri = gate_order[floor((day_count_720 mod 240) / 30)]`.
- source_id: SRC-TZ-IA · juan_passage: 卷一 n59 (月日之計所求皆同) · evidence_tier: 2 · confidence: PROVISIONAL · scan_check: RUN-0019
- **Disputed (GAP-019):** the rule is verified, its phase is not. The manuscript's figures put the count 360 days away,
  which moves the gate by four (開 becomes 杜). The code follows the printed book. No worked chart states a day gate.

**R4.2 NORMATIVE.** `zhi_ti` is true when `ba_men_ri` is `du_men` or `si_men`, as N4.3. It inherits R4.1's doubt.
- source_id: SRC-TZ-IA · juan_passage: 卷二 n107 · evidence_tier: 2 · confidence: PROVISIONAL · scan_check: RUN-0019

## Outside check
kintaiyi 0.2.3 gives a different 局 on 158 of 158 days, always 17 ahead. Its count cannot be right: 17 is not a multiple
of 12, so 局 1 never falls on a 甲子 day, and it breaks both printed examples (tests/oracle/README.md §7).

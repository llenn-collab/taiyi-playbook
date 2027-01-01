# Ri Jia Adapter (日家, 日計)

Day charts. Turns a day count into `ji_ri_360`, `ji_sixty`, `wu_zi_yuan`, `ju`, `dun`, `ba_men_ri` and `zhi_ti`, then
calls the kernel with the 統宗 fields (K11, K13).

- Spec status: RUN-0021. Sources: 太乙統宗寶鑑 read on page images (SRC-TZ-IA), 太乙金鏡式經 卷一 (SRC-JJ-KR).
- **The two books count days apart.** Each profile keeps its own count (R0.3, R0.5, ADR-0014).
- Two worked day charts are printed in 統宗, without dates (V-RJ-0001, 0002). Three dated days are known, all on 金鏡's
  count (V-RJ-0006 to 0008). Every value they state is reproduced.

## R0. Inputs

**R0.1 NORMATIVE.** The Port supplies `day_count_720` (0–719, 甲子 day of 局 1 = 0), `day_sexagenary_index`, and
`solar_half` only when `boundary_params.day_dun` is not `yang_only`.
- provenance: structural decision, ADR-0012.

**R0.2 NORMATIVE.** `boundary_params.day_rollover`: `zi_zheng` (midnight, DEFAULT), `zi_chu` (23:00, variant that
matches the hourly count S0.1) or `named_day`.
- source_id: SRC-TZ-IA · juan_passage: 卷一 n55 (晨前夜半子正之初) · evidence_tier: 2 · confidence: VERIFIED_PRIMARY · scan_check: RUN-0019

**R0.3 NORMATIVE.** Under `tongzong_dade`, for a civil day with Julian day number JDN, `day_count_720 = (JDN + 649) mod 720`.
```
積日 of a 歲's 天正冬至 = (3835046.25 * (積年 - 1) + 375946.10) / 10500      # inclusive: a 甲子 day counts as 1
大德七年 歲 (1303): 3709117611.41  ->  day count 3709117610, mod 720 = 170, mod 60 = 50 (甲寅)
that 冬至 day is 1302-12-14 (Julian), JDN 2196961;  170 - 2196961 = 649 (mod 720)
```
- source_id: SRC-TZ-IA · juan_passage: 卷一 求天正冬至積日術 (n33) and n29–n31 (constants) · evidence_tier: 2 · confidence: VERIFIED_PRIMARY · scan_check: RUN-0019
- corroboration: SRC-TZ-MS-CNTS pp. 47–48 gives the day figure of three 甲子 years (1444, 1504, 1564). All three match this
  count mod 360 to within 0.05 day, so the 局 is attested twice. They differ by exactly 360 mod 720 (GAP-019).
- dated day: the print's worked birth, 1688-05-28 (ming_fa.md M0.3): 天數 188, and this rule gives 548 = 188 + 360. Found in RUN-0023.
- NOTE (INFORMATIVE): the copy's two dated days (pp. 9–10 and 57, both added later) use the other count, R0.5. By the copy's own 求日計 rule
  (pp. 46–48) the 1569 day would be 局54, as this count gives.
- corroboration: 局 1 of 甲子元 must be a 甲子 day, so 局 and day branch must agree mod 12. Both worked charts do.

**R0.5 NORMATIVE.** Under `jinjing_kaiyuan`, for a civil day with Julian day number JDN, `day_count_720 = (JDN + 49) mod 720`.
```
梁天監三年六月八日 甲申 = 504-07-06 (Julian), JDN 1905331:  積日 707,501,061 (inclusive)  ->  707501060 mod 720 = 260
260 - 1905331 = 49 (mod 720)
```
- source_id: SRC-JJ-KR · juan_passage: 卷一 001-7b to 8b · evidence_tier: 2 · confidence: VERIFIED_PRIMARY · scan_check: none; the printed quotient, remainder, 紀 and day all follow from the total
- corroboration: the book's own constants make the 天正朔 of 424 a multiple of 360. SRC-TZ-MS-CNTS counts from that day in
  1569 (418,566, 局30) and 1729 (477,007, 庚午), and both equal this count mod 360.
- NOTE (INFORMATIVE): a true new moon would make JDN 1905331 the 9th of the month, a mean one within a day of the 8th. The printed
  remainder (21st of its 紀, 甲申) fixes the day, and no other 甲申 falls in that month.

**R0.4 NORMATIVE.** When `solar_half` is supplied, the whole day takes the half in force when the day ends.
- provenance: structural decision, ADR-0012; no witness states it.

**R0.6 NORMATIVE, no book.** With `boundary_params.day_count = modern_29277` (`tongzong_dade` only), `day_count_720 = (JDN + 229) mod 360`.
- provenance: ADR-0016. The count of present-day tutorials, `(29277 + year) × 365.2425`. **It rests on no book**, and is never a default.
- It is known mod 360 only, so `ba_men_ri` and `zhi_ti` are absent.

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

## R2. Polarity: 陽局 all year

**R2.1 NORMATIVE.** Under `tongzong_dade` with `day_dun = yang_only` (DEFAULT), `dun = yang_dun`.
- source_id: SRC-TZ-IA · juan_passage: 卷一 n55 and n57 (唯時計夏至後用陰局) · evidence_tier: 2 · confidence: VERIFIED_PRIMARY · scan_check: RUN-0019

**R2.2 NORMATIVE.** Under `tongzong_dade` with `day_dun` = `ping_qi`, `ding_qi` or `named`, `dun` follows `solar_half`, as S2.1 and S2.2.
- source_id: SRC-TZ-IA · juan_passage: 卷十九 明太乙出兵舉事用日之術 (n103: 冬至用以陽局夏至用以陰局) · evidence_tier: 2 · confidence: VERIFIED_PRIMARY · scan_check: RUN-0019
- NOTE (INFORMATIVE): a minority reading, kept as an option. It is advice on choosing days for war. Against it: 卷一 twice, the
  close of 卷十八 (n96, only 時計 has both sets of 72), the copy's p. 9 and its later table of day 局 (pp. 67–70, 陽局), and the 1569 day,
  worked as 陽局 five days before 冬至 (ADR-0014 D2).

**R2.3 NORMATIVE.** Under `jinjing_kaiyuan`, `day_dun` MUST be `yang_only` and `dun = yang_dun`.
- source_id: SRC-JJ-KR · juan_passage: 卷一 001-8b, 9a (日計: 命起一宫, 計神命起寅) against 001-11b, 12a (時計: 陽遁 and 隂遁 apart) · evidence_tier: 2 · confidence: VERIFIED_PRIMARY · scan_check: none

## R3–R4. 合神 and duty gate

**R3.1 NORMATIVE (both profiles).** `heshen = branch_order[(1 - ri_gan_zhi) mod 12]`.
- source_id: SRC-TZ-IA · juan_passage: 卷二 n69 and n75–n77 · evidence_tier: 2 · confidence: VERIFIED_PRIMARY · scan_check: RUN-0019

**R4.1 NORMATIVE (`tongzong_dade`).** `ba_men_ri = gate_order[floor((day_count_720 mod 240) / 30)]`.
- source_id: SRC-TZ-IA · juan_passage: 卷一 n59 (月日之計所求皆同) · evidence_tier: 2 · confidence: PROVISIONAL · scan_check: RUN-0019
- **Phase (GAP-019):** the printed book gives its count mod 720 in full and the code follows it. The manuscript's figures sit 360 days
  away, which would move the gate by four (開 becomes 杜); they look like one figure reduced by 360 too early (ADR-0014 D3).
  Still PROVISIONAL, because no worked chart states a day gate.

**R4.2 NORMATIVE.** `zhi_ti` is true when `ba_men_ri` is `du_men` or `si_men`, as N4.3. It inherits R4.1's doubt.
- source_id: SRC-TZ-IA · juan_passage: 卷二 n107 · evidence_tier: 2 · confidence: PROVISIONAL · scan_check: RUN-0019

**R4.3 NORMATIVE (`jinjing_kaiyuan`).** No `ba_men_ri` and no `zhi_ti`: 金鏡 states its 240 rule for years only.
- source_id: SRC-JJ-KR · juan_passage: 卷一 推八門占嵗計法 (001-23a to 24a) · evidence_tier: 2 · confidence: VERIFIED_PRIMARY · scan_check: RUN-0015

## Outside check
kintaiyi 0.2.3 gives a different 局 on 158 of 158 days, always 17 ahead. Its count cannot be right: 17 is not a multiple
of 12, so 局 1 never falls on a 甲子 day, and it breaks both printed examples (tests/oracle/README.md §7).

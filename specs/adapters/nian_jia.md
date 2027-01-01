# Nian Jia Adapter (年家, 歲計)

Turns the Calendrical Port's resolved 歲 into `ju`, `dun` and the annual-only fields, then calls the kernel.

- Spec status: RUN-0019. Clauses are NORMATIVE unless tagged INFORMATIVE; confidences are `PROVISIONAL`
  until scan-checked (GAP-014). Identifiers in backticks resolve in `glossary.yaml`.

## N0. Port contract (inputs)

**N0.1 NORMATIVE.** `inputs.calendrical_port` MUST supply:
- `sui_year_astronomical` — integer astronomical year number (1 BCE = 0, 2 BCE = −1) of the 歲 being charted,
  after the Calendrical Port has applied `boundary_params.year_rollover`.
- `sui_sexagenary_index` — integer 0–59, 0 = 甲子, of that 歲.
- provenance: architecture (mission §2.3); hermetic boundary.

**N0.2 NORMATIVE.** `boundary_params.year_rollover` is one of `li_chun`, `dong_zhi`, `lunar_new_year`, `named_sui`.
`named_sui` means the caller names the 歲 directly (as every classical worked example does) and the Port performs no
rollover. For a dated instant the Port MUST resolve the 歲 as follows; in each case the 歲 named Y is the one whose
正月 falls in civil year Y:
- `dong_zhi`: 歲 Y runs from the instant of the 天正冬至 (the winter solstice in the 11th month before Y's 正月) up to,
  not including, the next winter solstice.
- `li_chun`: 歲 Y runs from the instant of 立春 in Y up to the next 立春.
- `lunar_new_year`: 歲 Y runs from 正月朔 (the first day of the first month) of Y up to the next 正月朔.
- provenance: Boundary Contract (mission §2.3); the solar-term and new-moon instants come from the Port, never the kernel.

**N0.4 NORMATIVE.** The default `year_rollover`, used when a caller converts a dated instant without choosing one, is
`dong_zhi` under both lineage profiles. Conforming callers MAY choose another value; it is recorded in `boundary_params`
and so changes `chart_id`.
- source_id: SRC-JJ-WS · juan_passage: 卷一 推上元積年 (臣今別修甲子元四分曆法與太乙同元，舉而備用，得上元甲子冬至，引而下之，齊距歲計太乙行宮 … 上考往古每年減一筭，下檢將來每年加一筭) and 求冬至法 (置積年減一 … 即天正冬至日辰也) · evidence_tier: 1 · confidence: VERIFIED_PRIMARY · scan_check: RUN-0016 Page 865
- decision: ADR-0006.
- NOTE (INFORMATIVE): no witness states the 歲計 boundary in so many words, and no dated example gives a month, so the
  examples cannot tell 冬至, 立春 and 正月朔 apart. The 統宗 profile follows the base witness here; 統宗's own 積年 statement
  has not yet been checked for a boundary. Between the winter solstice and 立春 or 正月朔, `dong_zhi` gives the next 歲's
  chart where the other two give the current one.

**N0.3 INFORMATIVE.** Historical bridge: a 年號 year is converted to `sui_year_astronomical` outside the kernel;
each conformance vector records that conversion in `inputs_note` (GAP-013).

## N1. Accumulated years (積年)

**N1.1 NORMATIVE.** The adapter computes the elapsed count `E` (0-based: the epoch year has E = 0):
```
E = sui_year_astronomical + offset[lineage_profile]
offset[jinjing_kaiyuan] = 1936556
offset[tongzong_dade]   = 10153916
```
- jinjing_kaiyuan: source_id SRC-JJ-WS · juan_passage 卷一 推上元積年 (至今大唐開元十二年甲子嵗積得一百九十三萬七千二百八十一筭) · evidence_tier 1 · confidence VERIFIED_PRIMARY · scan_check RUN-0016 Page 865 (the figure reads 一百九十三萬七千二百八十一筭 on the image).
  The witness counts inclusively, so its printed figure is `E + 1` (724 → 1,937,281 → E = 1,937,280).
- tongzong_dade: source_id SRC-JJ-WS · juan_passage 卷七 推太乙積年法 (置演紀上元甲子嵗至今大宋景祐元年甲戌嵗得一千一十五萬四十九百五十: 1034 → 10,154,950 = 1034 + 10153916) · evidence_tier 1 · confidence VERIFIED_PRIMARY · scan_check RUN-0017 Page 908 (the image prints 四十九百五十, i.e. 4,950).
  corroboration: SRC-TZ-SDG-A 卷一 求太乙積年術 (距大元大德七年癸卯歲積一千零一十五萬五千二百一十九年: 1303 → 10,155,219) and SRC-SKZM-111.

**N1.2 NORMATIVE.** `ji_nian_native` (ChartState) is the witness's own notation: `E + 1` with
`ji_nian_notation = inclusive` under `jinjing_kaiyuan`; `E` with `ji_nian_notation = elapsed` under `tongzong_dade`.
- source_id: SRC-JJ-WS · juan_passage: 卷一 推上元積年 (開元十二年 → 一百九十三萬七千二百八十一筭 = E + 1, Page 865) and 卷七 推太乙積年法 (景祐元年 → 一千一十五萬四十九百五十 = E, Page 908) · evidence_tier: 1 · confidence: VERIFIED_PRIMARY · scan_check: RUN-0016/RUN-0017

**N1.3 INFORMATIVE.** The two offsets differ by 8,217,360 = 720 × 11,413, so every quantity below (all reduced modulo a
divisor of 720) is identical under both profiles. This closes APP-002 as a difference of notation, not of rule.

## N2. Year pillar and combining spirit

**N2.1 NORMATIVE.** `taisui` (sexagenary index, 0 = 甲子) = `E mod 60`. Implementations MUST check
`taisui == sui_sexagenary_index` and reject the chart otherwise.
- corroboration: SRC-TZ-SDG-A 卷一 求年計太歲所在辰次術 (置所求積年以紀法六十去之不𥁞命甲子算外), same rule in elapsed notation.
- source_id SRC-JJ-WS · juan_passage 卷一 推太嵗所在法 (置上元甲子積年以三百六十去之不盡以六十去之又不盡命甲子筭外即太嵗所在辰也; the same rule in inclusive notation) · evidence_tier 1 · confidence VERIFIED_PRIMARY · scan_check RUN-0016 Page 865

**N2.2 NORMATIVE.** `heshen` (branch) = `branch_order[(1 − (taisui mod 12)) mod 12]`.
- source_id SRC-JJ-WS · juan_passage 卷一 推太嵗支合神法 (假令太嵗在子合神在丑𨒫行十二辰) · evidence_tier 1 · confidence VERIFIED_PRIMARY · scan_check RUN-0016 Page 865

## N3. Period, element-cycle and board number

**N3.1 NORMATIVE.** `ji_sixty` (1–6) = `floor((E mod 360) / 60) + 1`.
- source_id SRC-JJ-WS · juan_passage 卷一 推入六紀三元法; 卷二 推帝王年紀法 (27 dated 甲子 years) · evidence_tier 1 · confidence VERIFIED_PRIMARY · scan_check RUN-0016 Page 865 (rule) and 881 (23 of the 27 years)

**N3.2 NORMATIVE.** `wu_zi_yuan` (0–4: 甲子元, 丙子元, 戊子元, 庚子元, 壬子元) = `floor((E mod 360) / 72)`.
- corroboration: SRC-TZ-SDG-A 卷一 求歲計入太乙五元七十二局法
- source_id SRC-JJ-WS · juan_passage 卷三 五子元積年立成法 (先以周紀法三百六十去之餘以七十二約之不盡為入元局數也: the quotient is the 元) · evidence_tier 1 · confidence VERIFIED_PRIMARY · scan_check RUN-0016 Page 891

**N3.3 NORMATIVE.** `ju` = `(E mod 360) mod 72 + 1`; `dun` = `yang_dun` for every annual chart.
- source_id SRC-JJ-WS · juan_passage 卷三 五子元積年立成法 (… 餘以七十二約之不盡為入元局數也) · evidence_tier 1 · confidence VERIFIED_PRIMARY · scan_check RUN-0016 Page 891 (the 局 reduction).
- source_id SRC-JJ-WS · juan_passage 卷一 積太乙所在法 (推上元積年 … 命起一宫順行八宫不遊中五: the annual Tai-Yi runs the 陽遁 way) and 卷七 推太乙積年法 (若月日時並置其積同法求之惟隂遁取陽遁所衝各得所在也: only the 陰遁 of the shorter counts differs) · evidence_tier 1 · confidence VERIFIED_PRIMARY · scan_check RUN-0016 Page 865, RUN-0017 Page 908 (the `dun` half).
- corroboration: SRC-TZ-SDG-A 卷一 求歲計入太乙五元七十二局法 (其入元數就起第一局) and 求四計入太乙所在宫次術 (歲、月、時四計皆同，唯時計夏至後用陰局).
  Its 積 figure "三萬一" is printed so on the image, so the corruption is in the 四庫 print, not the OCR (APP-002).

## N4. Annual gate (八門 直使)

**N4.1 NORMATIVE.** `ba_men_year` = `gate_order[ floor((E mod 240) / 30) ]`.
- source_id SRC-JJ-WS · juan_passage 卷一 推八門占嵗計法 (… 以三分紀法二百四十除之餘以三十約之為直門數 … 命起開門以次休生門) and 卷四 推三門具不具 (置演紀上元甲子所求積年與小遊同以二百四十去之不盡以三十約之為直門數 … 命起開門次休生左行八門周而復始) · evidence_tier 1 · confidence VERIFIED_PRIMARY · scan_check RUN-0016 Page 875 and 891;
  corroboration SRC-TZ-SDG-A 卷一 求歲計八門略例 (15 dated years).

**N4.2 NORMATIVE.** 執提 (`zhi_ti`, boolean), under `jinjing_kaiyuan`: true when `ba_men_year` is `kai_men` and
`taiyi_palace` is 9 (opposite 開門's own palace, 乾 一), or `ba_men_year` is `sheng_men` and `taiyi_palace` is 7 (opposite
生門's own palace, 艮 三).
- source_id: SRC-JJ-WS · juan_passage: 卷三 推執提法 (執提者為開生二門合衝 … 所謂開生二門合衝者，假令開門為直事，不可與開門合衝，生門為直事，不可與生門合衝，大凶) · evidence_tier: 1 · confidence: VERIFIED_PRIMARY · scan_check: RUN-0016 Page 883
- NOTE (INFORMATIVE): read with the gates in their own palaces (開 乾一, 生 艮三), as 金鏡's wording requires; no dated
  金鏡 example states a 執提.

**N4.3 NORMATIVE.** 執提 under `tongzong_dade`: place `ba_men_year` on the Tai-Yi palace and the other gates around it
in gate order; 執提 is true when 開門 or 生門 then stands opposite the Tai-Yi palace, that is when `ba_men_year` is
`du_men` or `si_men`.
- source_id: SRC-TZ-IA · juan_passage: 卷之二 明太乙八門所主術 (推之法，置所求八門直事，視太乙在何宮分，即命直事加之) with SRC-JJ-WS 卷三 推執提法 (開生二門合衝) · evidence_tier: 2 · confidence: VERIFIED_PRIMARY · scan_check: RUN-0019 02094393.cn n107
- corroboration: SRC-TZ-SDG-A 卷四 釋執提, 梁乾化二年 (局21, Tai-Yi in 八宮; the year's gate is 死門, so 生門 falls on 離二, opposite the Tai-Yi palace), reproduced (V-NJ-0305).
- NOTE (INFORMATIVE): the two profiles read the same sentence with different gate placements (APP-014).

## N5. Board

**N5.1 NORMATIVE.** `board` = kernel(`ju`, `dun`) per `specs/core_kernel.md`.
- provenance: structural decision (microkernel, ADR-0001); the kernel clauses carry the citations.

**N5.2 NORMATIVE.** Under `tongzong_dade` the adapter passes K11 `ji_branch` = `branch_order[taisui mod 12]` and
`ji_heshen` = `heshen` (N2.2).
- source_id: SRC-TZ-IA · juan_passage: 卷之二 第九 (法歲月日時，所用之計合神，命加歲月日時之辰) · evidence_tier: 2 · confidence: VERIFIED_PRIMARY · scan_check: RUN-0019 02094393.cn n75–n77

**N5.4 NORMATIVE.** Under `tongzong_dade` `board` also carries the K11 and K13 fields.
- provenance: ADR-0011.

## N6. Pending

| Topic | Gap |
|---|---|
| Years-in-palace (入宫以來年數) notation | GAP-018 |
| Annual variant 太乙 (五福, 君基 …) | GAP-011 |

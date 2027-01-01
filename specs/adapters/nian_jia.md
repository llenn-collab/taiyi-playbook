# Nian Jia Adapter (年家, 歲計)

Turns the Calendrical Port's resolved 歲 into `ju`, `dun` and the annual-only fields, then calls the kernel.

- Spec status: RUN-0023. Clauses are NORMATIVE unless tagged INFORMATIVE; confidences are `PROVISIONAL`
  until scan-checked (GAP-014). Identifiers in backticks resolve in `specs/glossary.yaml`.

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

## N7. The spirits outside the board (ADR-0013)

Courses and epochs are in `tables/spirit_cycles.yaml`. `n` is the year plus the epoch of the book the profile follows; the figure
each book prints is inclusive in 金鏡 (less one here) and elapsed in 統宗. "Forward" is the order of `branch_order`.

**N7.1 NORMATIVE.** 三基 (`san_ji`): `jun_ji` moves one branch every 30 years, `chen_ji` every 3, `min_ji` every year, all forward.
```
n(jinjing_kaiyuan) = Y + 284286   君基 臣基 民基 start at 戌
n(tongzong_dade)   = Y + 10154166 君基 臣基 start at 午, 民基 at 戌
```
- source_id: SRC-JJ-WS · juan_passage: 卷五 推君基/臣基/民基太乙法 (以三十除之為邦數 … 命起戍邦順行十二邦; 開元十二年 二十八萬五千一十一筭) · evidence_tier: 1 · confidence: VERIFIED_PRIMARY · scan_check: RUN-0020 Page 896–897
- source_id: SRC-TZ-IA · juan_passage: 卷六 (盈差二百五十, 行邦率三十) · evidence_tier: 2 · confidence: VERIFIED_PRIMARY · scan_check: RUN-0020 02094395.cn n78–n92
- dated examples: 714 君基入午, 642 臣基入午, 627 民基入未 (V-NJ-0334–0336).

**N7.2 NORMATIVE.** `wu_fu` = [乾, 艮, 巽, 坤, 中][`floor((n mod 225) / 45)`]; n = Y + 12606 (金鏡), Y + 10154031 (統宗).
- source_id: SRC-JJ-WS · juan_passage: 卷五 推五福太乙法 (命起乾艮巽坤中宫筭外 … 今開元十二年甲子在遼東十一年也) · evidence_tier: 1 · confidence: VERIFIED_PRIMARY · scan_check: RUN-0020 Page 897
- source_id: SRC-TZ-IA · juan_passage: 卷六 (盈差一百一十五) · evidence_tier: 2 · confidence: VERIFIED_PRIMARY · scan_check: RUN-0020 02094395.cn n78–n92
- outside check: SRC-SONGSHI-103 dates three moves, 984 巽, 1029 坤 and 1074 中; all three are met to the year (V-NJ-0344–0346).

**N7.3 NORMATIVE.** `da_you` = [7, 8, 9, 1, 2, 3, 4, 6][`floor((n mod 288) / 36)`]; `da_you_tian_mu` = an 18-step course from 天道,
大武 and 陰德 counted twice. n = Y + 12606 (金鏡); Y + 10153950 and Y + 10154130 (統宗).
- source_id: SRC-JJ-WS · juan_passage: 卷五 推大遊太乙所在, 推大遊天目所在法 (命起七宫順行八宫不遊中五; 命起天道順行十六神遇大武隂徳重留一筭) · evidence_tier: 1 · confidence: VERIFIED_PRIMARY · scan_check: RUN-0020 Page 898
- source_id: SRC-TZ-IA · juan_passage: 卷七 (盈差三十四, 二百一十四) · evidence_tier: 2 · confidence: VERIFIED_PRIMARY · scan_check: RUN-0020 02094396.cn n24–n28
- NOTE (INFORMATIVE): 統宗 adds a second way to place the 天目, from 大遊's own palace (GAP-025, APP-023).

**N7.4 NORMATIVE.** `xiao_you` = [1, 2, 3, 4, 6, 7, 8, 9][`floor((n mod 24) / 3)`], which is `taiyi_palace`. `si_shen`, `tian_yi`,
`di_yi`, `zhi_fu` stand `floor((n mod 36) / 3)` stations forward from 1, 6, 9 and 5, the stations being palaces 1–9, then 絳宮,
明堂, 玉堂. n = Y + 2636 (金鏡), Y + 10153916 (統宗).
- source_id: SRC-JJ-WS · juan_passage: 卷五 推四神/天乙/直符太乙法 (順行盡九宫又以絳宫明堂玉堂接之) and its 60-year table · evidence_tier: 1 · confidence: VERIFIED_PRIMARY · scan_check: RUN-0020 Page 898–903
- source_id: SRC-TZ-IA · juan_passage: 卷七 天乙, 地乙, 直符, 四神 and the 60-year table · evidence_tier: 2 · confidence: VERIFIED_PRIMARY · scan_check: RUN-0020 02094396.cn n2–n23
- NOTE (INFORMATIVE): 金鏡 lists 推地乙太乙法 in its contents but this copy prints no such paragraph; its table gives the course.
- NOTE (INFORMATIVE): 687 of the table's 720 year-cells follow the rule. The other 33 are one column misprinted (APP-022).

**N7.5 NORMATIVE.** 九宮貴神 (`jiu_gong_gui_shen`), `tongzong_dade` only. With the gods numbered 太乙 1, 攝提 2, 軒轅 3, 招搖 4, 天符 5,
青龍 6, 咸池 7, 太陰 8, 天乙 9, the duty god is `(E + 3) mod 9` steps backward from 太乙. It takes the centre, and the next gods
take 乾, 兌, 艮, 離, 坎, 坤, 震, 巽.
- source_id: SRC-TZ-IA · juan_passage: 卷十一 求九宮太乙貴神所在術, 求太乙貴神釣宮飛行所臨宮分術 (加宮盈差三 … 命起一宮逆行九宮; 假令小周餘三即得太陰) · evidence_tier: 2 · confidence: VERIFIED_PRIMARY · scan_check: RUN-0020 02094397.cn n60–n66
- outside check: SRC-SONGSHI-103 (自天聖己巳入曆，太一在一宮，歲進一位): 太乙 on 坎 in 1029, one 洛書 place a year.
- NOTE (INFORMATIVE): the example names the third god for a remainder of 3, so its 積年 counts the year itself; that equals 算外 on `E`.

**N7.6 NORMATIVE.** 三旗 (`san_qi`), `tongzong_dade` only: `qing_long_qi` = the branch of the year; `hei_qi` =
`floor(((E + 25) mod 36) / 3)` branches back from 亥; `chi_qi` = `3 * ((E + 1) mod 4)` branches back from 亥 (亥, 申, 巳, 寅).
- source_id: SRC-TZ-IA · juan_passage: 卷十一 求太歲青龍旗術, 求太陰黑旗所在術, 求害氣赤旗所在術 · evidence_tier: 2 · confidence: VERIFIED_PRIMARY · scan_check: RUN-0020 02094397.cn n108–n120
- corroboration: 三年有一二之合 九年有一三之會, 三合會於孟辰之歲: the rule gives exactly those years.

**N7.7 NORMATIVE.** 九星直符 (`jiu_xing`), `tongzong_dade` only: the duty star is number `floor((E mod 90) / 10) + 1` of 天蓬, 天內, 天衝, 天輔,
天禽, 天心, 天柱, 天任, 天英. It stands on the palace of the year's stem (戊 1, 己 2, 庚 3, 辛 4, 壬 5, 癸 6, 丁 7, 丙 8, 乙 9; in a 甲 year its own
palace), and the others follow in number order.
- source_id: SRC-TZ-IA · juan_passage: 卷六 明九星行支干造化所主術 (其星命起天蓬順行九星算外; 假令六丙年 …) · evidence_tier: 2 · confidence: VERIFIED_PRIMARY · scan_check: RUN-0020 02094395.cn n55–n64

**N7.8 NORMATIVE.** 文昌九宮 (`wen_chang_jiu_gong`), `tongzong_dade` only: `palace` = `floor((E mod 270) / 30) + 1`; `star` = its 文昌.
- source_id: SRC-TZ-IA · juan_passage: 卷六 明文昌九宮所主分野術 (以文昌大周法二千七百除之 … 命起一宮文昌順行九宮算外) · evidence_tier: 2 · confidence: VERIFIED_PRIMARY · scan_check: RUN-0020 02094395.cn n64–n66
- NOTE (INFORMATIVE): rule text only; the book prints no example.

**N7.9 NORMATIVE.** 陽九 (`yang_jiu_xian`), `tongzong_dade` only: n = (E + 130) mod 4560; `xiao_xian` = `floor(n / 456) + 1`; `nian` = `(n mod 456) + 1`.
- source_id: SRC-TZ-IA · juan_passage: 卷十 求陽九災變之期大小限數 (加陽盈差一百三十 … 四千五百六十除之 … 四百五十六約之) · evidence_tier: 2 · confidence: VERIFIED_PRIMARY · scan_check: RUN-0023 02094397.cn n27–n28

**N7.10 NORMATIVE.** 百六 (`bai_liu_xian`), `tongzong_dade` only: n = (E + 2050) mod 4320, in fifteen rounds of 288.
- source_id: SRC-TZ-IA · juan_passage: 卷十 求百六災變之期大小限數術 (加陰盈差二千單五十) · evidence_tier: 2 · confidence: VERIFIED_PRIMARY · scan_check: RUN-0023 n29

**N7.11 NORMATIVE.** 九厄 (`jiu_e`), `tongzong_dade` only: n of N7.9 counted through nine 曆 of 106, 374, 480, 720, 720, 600, 600, 480 and 480 years. `li` is the
曆, `nian` the year in it, `zai` and `zai_nian` the drought or flood the book puts at its end and its length.
- source_id: SRC-TZ-IA · juan_passage: 卷十 陰陽水旱括 (n31–n32) and 求陰陽九厄水災旱期之會術 · evidence_tier: 2 · confidence: VERIFIED_PRIMARY · scan_check: RUN-0023 n30–n42
- NOTE (INFORMATIVE): the nine calamities add 57 years (總合一元起數四千六百一十七策), but the rule divides by 4560. Whether the calamity years fall inside the
  曆 or after it is not said, so only the place in the 曆 is output (GAP-029).
- outside check for N7.9 and N7.10: the 上元甲寅 epoch of 金鏡 (13,331 at 724) gives the same years, and so does kintaiyi 0.2.3. No dated example in the pages read.

## N6. Pending

| Topic | Gap |
|---|---|
| Years-in-palace (入宫以來年數) notation | GAP-018 |
| A second course for 大遊天目 | GAP-025 |

# Differential test against kintaiyi 0.2.3 (INFORMATIVE)

RUN-0012, 2026-12-31. Oracle: kintaiyi 0.2.3 (PyPI, MIT; source github.com/kentang2017/kintaiyi), run with the user's
consent in an isolated environment; file hashes, inputs and raw outputs are in `kintaiyi_0.2.3_runs.json`. Per the
mission the oracle ranks below every book: it can corroborate, suggest hypotheses for gaps, or reveal our own slips,
but it never overrides a book-backed value. No oracle-only vector was added (count: 0).

## 1. How far to trust it: agreement on fields the books anchor

Same inputs as the 69 conformance vectors (mid-year date, so no boundary effect). CE years only; see §3.6 for BCE.

| Field | Agree | Field | Agree |
|---|---|---|---|
| ju | 53/53 | heshen | 53/53 |
| taiyi_palace | 53/53 | jishen | 53/53 |
| tianmu | 53/53 | taisui branch | 53/53 |
| shiji | 53/53 | ba_men_year | 52/53 |
| zhu_suan | 51/53 | ke_suan | 52/53 |
| zhu_da_jiang / zhu_can_jiang | 45/53 | ke_da_jiang / ke_can_jiang | 46/53 |
| ding_ji_mu (統宗) | 39/39 | ding_suan (統宗) | 39/39 |

786 of 820 field comparisons agree (96%). All 34 disagreements trace to five causes (§3), and in each the books side
with the spec. Over every board (72 陽局 and 72 陰局, from 160 consecutive 時計 charts) the oracle agrees on Tai-Yi's
palace 144/144, 文昌 144/144, 始擊 140/144, 主算 138/144, 客算 136/144.

Weight given: the oracle is reliable on the board tables and the 定算 method, unreliable on edge rules (zero units,
count 1, eyes on Tai-Yi's palace, year numbering before 1 CE). Its answers in gaps are treated as hypotheses only.

## 2. What it corroborates

- **Board tables, both polarities:** all 144 boards match on Tai-Yi and 文昌, including the 12 rows of GAP-003 where the
  printed 金鏡 cell contradicts the rule: on each the oracle has the rule value the spec uses (陰局 70: 主算 32, 客算 28),
  not the printed one. This is oracle corroboration only; GAP-003 陰70 stays open on the books.
- **定算 (K11, 統宗 profile):** 定目 and 定算 agree 39/39 on CE years; the oracle places the 合神 on the 太歲 the same way.
- **Year gate (N4.1):** agrees on all eight 甲子/甲午 gate-change years in 統宗 卷一's list.
- **合神, 計神 (annual), 太歲:** 53/53.

## 3. Where it disagrees, which side is likely right, and why

| # | Mismatch | Severity | Likely right | Why |
|---|---|---|---|---|
| 3.1 | Count of 10, 20, 30, 40: oracle puts the general on 中五 (5); spec uses the tens digit (1–4) | BOUNDARY_PRECISION | Spec | 金鏡 卷二 第八 若得十置一; 統宗 卷之二 第八 以九去之 (20→2, 30→3, 40→4); 統宗 卷四 晋太元十年 主筭三十 → 主大將三宮. |
| 3.2 | Count of 1: oracle puts the 大將 on Tai-Yi's palace; spec on palace 1 | BOUNDARY_PRECISION | Spec (unproven) | K7.1's units-digit rule gives 1; no book example has 主算 一 with Tai-Yi off 一宮. Recorded as an oracle hypothesis (APP-015). |
| 3.3 | Count 0 returned when the eye stands on Tai-Yi's palace (陽 9, 17, 18, 33, 55; 陰 8, 9, 17, 18, 46) | CORE_STRUCTURAL | Spec | 金鏡 卷三 立成 prints these counts (e.g. 陽九 三, 陽十七 七, 陽五十五 客三); 統宗 卷四 prints 單三 and 單七 for 局9 and 局17. Oracle defect. |
| 3.4 | 始擊 on 陽德 instead of 武德 in 局 30 and 66 of both polarities (and the 客算 that follows) | CORE_STRUCTURAL | Spec | 金鏡 卷三 立成 rows 陽三十, 陽六十六, 陰三十, 陰六十六 all print 武德. Four wrong cells in the oracle's table. |
| 3.5 | Year gate changes one year early (once in 30 years; V-NJ-0303, 213 CE) | BOUNDARY_PRECISION | Spec | Both books anchor each gate change on a 甲子 or 甲午 year (金鏡 卷一 開元十二年甲子 開門 … 三十一年甲午 休門); the oracle counts from the inclusive 積年. |
| 3.6 | Years before 1 CE are one year off | BOUNDARY_PRECISION | Spec | The oracle adds a year for negative years though its date library already numbers astronomically (1 BCE = 0); 16 BCE vectors are excluded from §1. |
| 3.7 | 時計 計神 in 陰遁 starts from 寅 like 陽遁 | CORE_STRUCTURAL (shi_jia) | Spec | 金鏡 卷一 推隂陽二遁時計計神法: 陽遁命起寅 … 隂遁命起申. |
| 3.8 | Year boundary: oracle turns the 歲 at 正月朔 (lunar new year) | BOUNDARY_PRECISION | Open | The spec's 冬至 default is an inference from 王希明's 積年 (ADR-0006); the oracle shows modern practice. Kept as a variant (APP-016); `year_rollover = lunar_new_year` reproduces it. |

## 4. Hypotheses it offers for open gaps (not adopted)

- **時計 accumulation (GAP-006):** counts 積日 from a fixed day number and 積時 = (積日 − 1) × 12 + 時辰 + 1, switching
  陽/陰遁 at the solstices by true solar terms. A candidate to test once the hourly rules are written.
- **門具 under the 統宗 profile (APP-012):** gates placed with the year's gate on Tai-Yi's palace; 三門具 unless that gate
  is 開, 休 or 生. 統宗 卷之二's own wording reads differently, so this needs the books first.
- **五將發:** from a per-局 summary list of flags; coarser than the spec's flags (its 囚 covers generals too).

## 5. RUN-0013: hourly charts (時計)

Inputs and outputs: `kintaiyi_0.2.3_hourly_run13.json` (670 more hourly charts: 庚申日 寅時 days, every 2 h and every
6 h across the three solstices from 2025-12 to 2026-12, and the hours either side of 23:00). Scored only between the
2025-12-21 冬至 and 2027-06-01, where the solstice instants are published (tests/port_shi_cases.json). Raw values from
RUN-0012's hourly charts in the same window are included.

| Field (統宗 mode, `acumyear` 0) | Agreement with shi_jia.md | Note |
|---|---|---|
| 局 (`ju`) | 382/382 | Same count as S1.1, 23:00 rolling into the next day included |
| 遁 (`dun`) | 254/382 against the true 夏至; 240/382 against the default 平氣 | The oracle turns about 7½ days before each solstice (see 5.2) |
| Tai-Yi palace, same board | 254/254 | |
| 主算 / 客算, same board | 249/254, 243/254 | Every miss is §3.3 (zero counts) or §3.4 (局 30) |
| 計神, same board | 陽遁 134/135; 陰遁 0/119 | §3.7 again; the one 陽遁 miss is the 23:00 hour (5.4) |

In 金鏡 mode (`acumyear` 1) the oracle's 局 agrees on 0/138 hourly charts: it is always 12 double-hours behind.

| # | Mismatch | Severity | Likely right | Why |
|---|---|---|---|---|
| 5.1 | 金鏡-mode 時計 count runs 12 double-hours (one day) behind the 統宗 mode | CORE_STRUCTURAL (shi_jia) | Spec | 金鏡's own worked example (卷一 推太公考時法: 庚申日 寅時 → 第六紀 壬子元 二十七局) fits S1.1; the oracle's 金鏡 mode gives 局 15 for a 庚申日 寅時 (2026-08-14 04:00), its 統宗 mode gives 27. |
| 5.2 | 陽/陰遁 turns about 7½ days before each solstice (2025-12-14, 2026-06-12, 2026-12-14 against 12-21, 06-21, 12-21) | CORE_STRUCTURAL (shi_jia) | Spec | Both books turn the polarity at the solstice (金鏡 卷一 求太乙冬夏至入紀; 統宗 卷一 夏至後用陰局). The oracle looks up the solar term 7 days before the requested instant. |
| 5.3 | 夏至 taken as the true solstice | BOUNDARY_PRECISION | Open | The spec's default follows 金鏡's half-year rule (ADR-0007); the true 夏至 is kept as `xia_zhi_basis = ding_qi` (APP-017). |
| 5.4 | At 23:00 the oracle rolls the 局 into the next day but not the 計神 | BOUNDARY_PRECISION | Spec | 金鏡 卷一 推隂陽二遁時計計神法 takes 計神 from the same 時實 as the 局, so both turn together. |

What the oracle confirms on the hourly side: the double-hour count and its 23:00 rollover (統宗 mode), and the boards it
draws once 局 and 遁 are fixed. Nothing in shi_jia.md was taken from it; 0 oracle-only vectors.

## 6. RUN-0014: hourly duty gate and 統宗 門具

- **Hourly 八門值事:** 62 of 310 hourly charts agree with shi_jia.md S5.1. The oracle runs the annual eight-gate count
  (積時 mod 240, eight gates of 30) on the hourly count, in both polarities. 金鏡 卷一 推八門用法 gives four gates per
  polarity (陽 開生驚休, 陰 杜死傷景), each for 30 double-hours, so the books side with the spec (CORE_STRUCTURAL, shi_jia).
- **統宗 門具:** the oracle's 推三門具不具 (year gate on Tai-Yi's palace) is not 統宗 卷之二's rule, which places 開門 on
  Tai-Yi's and each 大將's palace (K13.1). Not compared field by field; recorded in APP-012.

## 7. RUN-0019: month and day charts

Inputs and outputs: `kintaiyi_0.2.3_month_day_run19.json` (132 months, 2020–2030, and 158 days, 1950–2090, 統宗 mode). Same
files as before by hash. A numeral helper library was replaced by a few lines written for this run, which cannot change a
chart. Our side used the default boundaries.

| Field | Months | Days |
|---|---|---|
| 局 | 132/132 | **0/158** |
| Pillar, 合神 | 125/132 | 158/158 |
| Duty gate | 128/132 | 0/158 |
| Tai-Yi, 文昌 (same 局) | 132/132 | not comparable |
| 始擊 (same 局) | 129/132 | not comparable |
| 主算 / 客算 (same 局) | 126/132, 125/132 | not comparable |

| # | Mismatch | Likely right | Why |
|---|---|---|---|
| 7.1 | Every day 局 is 17 higher | Spec | 局 1 must fall on a 甲子 day, so 局 and day branch agree mod 12. An offset of 17 breaks that on every day, and the two worked day charts (局13 丙子日, 局16 己卯日) contradict it. |
| 7.2 | 7 month pillars, with the 合神, 計神 and 定計目 that follow | Spec | The oracle counts 局 by the lunar month and takes the pillar from the solar term, so the two drift apart near a 節. |
| 7.3 | 4 month gates | Spec | It changes gate one month early (§3.5). |
| 7.4 | 始擊, counts and generals | Spec | The same defects as §3.1, §3.3 and §3.4. |

The match on all 132 months includes dates in the leap months of 2020, 2025 and 2028: the oracle also gives a leap month the
count of the month before it. That is its only weight on GAP-021; no book says so.

Count classes: for every count the two share, the oracle prints the class K9.1 gives, except 36: 統宗 卷三 lists it
as 次和 and the oracle gives it no class.

No value was taken from the oracle. Oracle-only vectors: 0.

## 8. RUN-0020: the spirits outside the board

`kintaiyi_0.2.3_spirits_run20.json`: the oracle's own functions for every year 1900–2100 (統宗 mode, 1 July), 201 years.

| Spirit | Agree | Why the rest differ |
|---|---|---|
| 臣基, 民基, 四神, 天乙, 地乙, 直符 | 201 each | |
| 君基 | 194 | It moves one year early at each change: inclusive count, 算外 rule. 統宗's 714 example fits the spec. |
| 五福 | 0 | It adds 250 (the 君基 figure) where both 統宗 and the dated examples need 115. |
| 大遊 | 45 | It divides by 388 where both books print 288, and inverts the palace order. |
| 小遊 | 18 | It contradicts the oracle's own Tai-Yi, which 小遊 is. |
| 帝符, 天尊, 飛鳥, 五行, 八風, 五風, 三風 | 0–90 | Its courses are not those of the manuscript, and each fails the manuscript's worked day. |

The five sets 九宮貴神, 三旗, 九星直符, 文昌九宮 and 天皇/天時 were not compared. No value was taken from the oracle.

# Yue Jia Adapter (月家, 月計)

Month charts. Turns a 歲 and a month of it into `ji_yue_360`, `ji_sixty`, `wu_zi_yuan`, `ju`, `dun`, `ba_men_yue` and
`zhi_ti`, then calls the kernel with the 統宗 fields (K11, K13).

- Spec status: RUN-0019. Source: 太乙統宗寶鑑 read on page images (SRC-TZ-IA; `n` numbers are the reader's leaf numbers).
- `tongzong_dade` only (Y0.1). **No book prints a worked month chart**, so the rule text is verified and the vectors are
  hand derivations from it.

## Y0. Inputs

**Y0.1 NORMATIVE.** A `yue_jia` request MUST use `lineage_profile = tongzong_dade`. 金鏡 says only 若月日時並置其積同法求之
(卷七, Page 908): reduce the month count as the year count. It never says how to form that count.
- provenance: scope decision, ADR-0012.

**Y0.2 NORMATIVE.** The Port supplies `sui_year_astronomical` (the 歲 whose 天正十一月 opened it), `month_index` (0 = the
11th month 子 … 2 = 正月 寅 … 11 = the 10th month 亥) and `month_sexagenary_index`. `boundary_params.month_rollover` says
where a month begins:
| value | a month begins | status |
|---|---|---|
| `shuo` | on the day of the true new moon, China standard time; month 11 holds 冬至; the first month without a 中氣 is leap | DEFAULT |
| `jie_qi` | at the 節 (大雪 opens 子, 立春 opens 寅) | variant, modern practice; no Tai-Yi source |
| `named_month` | the caller names the month | fixtures |
- source_id: SRC-TZ-IA · juan_passage: 卷一 n37–n51 (求經朔 … 定朔; 無中氣者為閏月) · evidence_tier: 2 · confidence: VERIFIED_PRIMARY · scan_check: RUN-0019
- NOTE (INFORMATIVE): a new moon within a few minutes of midnight can put a month start on either of two days. Against the
  sxtwl calendar tables, 1900–2100, every leap month agrees and 3 month starts differed by one day.

**Y0.4 NORMATIVE.** Where a new moon falls so near midnight that the published calendar starts the month on the other day, the Port follows the
published calendar: 1906-04-24, 2057-09-28 and 2097-08-07.
- source_id: SRC-HKO-CAL (Hong Kong Observatory conversion tables) · scan_check: RUN-0023. The Observatory names 2057-09-28, 2089-09-04 and 2097-08-07 as the
  cases a prediction decades ahead can get wrong by a day. The Port's own moment is 40 seconds after midnight in 2057 and 15 in 2097.
- NOTE (INFORMATIVE): the nearest to the present is 2027-02-06 (正月朔, 23:57); all tables agree on it. No 冬至 or 夏至 of 2026–2100 falls within six
  minutes of midnight in China.
- **No source (GAP-021):** neither book says which count a leap month takes. The Port gives it the index of the month it follows.

## Y1. Accumulated months, 紀, 元 and 局

**Y1.1 NORMATIVE.**
```
E          = sui_year_astronomical + 10153916                 # N1.1, tongzong_dade
months     = 12 * E + month_index                             # 積月, 天正十一月 first
ji_yue_360 = months mod 360
ji_sixty   = floor(ji_yue_360 / 60) + 1
wu_zi_yuan = floor(ji_yue_360 / 72)
ju         = (ji_yue_360 mod 72) + 1
```
- source_id: SRC-TZ-IA · juan_passage: 卷一 求天正積月術 (n31: 積年 less one, times twelve) and 求月計入太乙紀元局法 (n53: 積月 plus the months sought; 360, 60, 72; 命起第一局) · evidence_tier: 2 · confidence: VERIFIED_PRIMARY · scan_check: RUN-0019
- corroboration: 卷一 n29 (the four counts share one 上元甲子 epoch); SRC-JJ-WS 卷七, Page 908.
- NOTE (INFORMATIVE): the text's 積年 here is the inclusive one. Only that reading gives 壬子 for the 11th month of 1302 (V-YJ-0001).

**Y1.2 NORMATIVE.** `yue_gan_zhi = months mod 60` and MUST equal the Port's `month_sexagenary_index`.
- source_id: SRC-TZ-IA · juan_passage: 卷一 n31 (以旬周去之 … 天正十一月 … 月建之辰) · evidence_tier: 2 · confidence: VERIFIED_PRIMARY · scan_check: RUN-0019

## Y2–Y4. 合神, polarity, duty gate

**Y2.1 NORMATIVE.** `heshen` = the 六合 partner of the month branch: `branch_order[(1 - month_index) mod 12]`.
- source_id: SRC-TZ-IA · juan_passage: 卷二 n69 (合神) and n75–n77 (定計目: 歲月日時, each with its own 合神 and branch) · evidence_tier: 2 · confidence: VERIFIED_PRIMARY · scan_check: RUN-0019

**Y3.1 NORMATIVE.** `dun = yang_dun` always.
- source_id: SRC-TZ-IA · juan_passage: 卷一 n55 (the four counts alike; only 時計 uses 陰局, after 夏至) · evidence_tier: 2 · confidence: VERIFIED_PRIMARY · scan_check: RUN-0019

**Y4.1 NORMATIVE.** `ba_men_yue = gate_order[floor((months mod 240) / 30)]`.
- source_id: SRC-TZ-IA · juan_passage: 卷一 n59 (八門直事; 月日之計所求皆同) · evidence_tier: 2 · confidence: VERIFIED_PRIMARY · scan_check: RUN-0019

**Y4.2 NORMATIVE.** `zhi_ti` is true when `ba_men_yue` is `du_men` or `si_men`, as N4.3.
- source_id: SRC-TZ-IA · juan_passage: 卷二 n107 (推之法) · evidence_tier: 2 · confidence: VERIFIED_PRIMARY · scan_check: RUN-0019
- NOTE (INFORMATIVE): the text lays the duty gate on Tai-Yi without limiting it to years. Every 執提 example is annual.

## Outside check
kintaiyi 0.2.3 gives the same 局 on 132 of 132 months of 2020–2030, leap months included (tests/oracle/README.md §7).

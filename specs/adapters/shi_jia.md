# Shi Jia Adapter (時家, 時計)

Hourly epoch, 局 numbering and 陰/陽遁 polarity. Turns three Calendrical Port facts (day, double-hour, solar half)
into `ji_shi_360`, `ji_sixty`, `wu_zi_yuan`, `ju` and `dun`, then calls the kernel.

- Spec status: RUN-0013. Clauses below are NORMATIVE unless tagged INFORMATIVE; all are `PROVISIONAL` (GAP-014).
- Base witness SRC-JJ-WS (ADR-0002); boundary default ADR-0007.
- Both lineage profiles use the same 時計 rules: 統宗 卷一 求時計入太乙紀元局法 restates 金鏡 卷一 推冬至太乙加時變行,
  and the 金鏡's own worked example fits it. `lineage_profile` changes no `shi_jia` output in this draft.

## S0. Port facts

**S0.1 NORMATIVE.** The Calendrical Port supplies, for the requested instant:
- `day_sexagenary_index`: 0–59, 甲子 = 0, of the day the instant falls in, where a day runs from 23:00 to 23:00 on the
  caller's clock (so 23:00–23:59 belongs to the next civil date);
- `shi_branch_index`: 0–11, 子 = 0, the double-hour, with 子 = 23:00–00:59, 丑 = 01:00–02:59, … 亥 = 21:00–22:59;
- `solar_half`: `after_dong_zhi` or `after_xia_zhi`, decided by `boundary_params.xia_zhi_basis` (S2.2).
- source_id: SRC-TZ-SDG-A · juan_passage: 卷一 求時計入太乙紀元局法 (置冬至、夏至所求積减一，以十二乘之，爲晨前、夜半、子正之初積時也。所求時爲實) · evidence_tier: 2 · confidence: PROVISIONAL
- corroboration: SRC-JJ-WS 卷一 推冬至太乙加時變行 (置積日减一以十二乘之幷加時辰數為天正時實)
- NOTE (INFORMATIVE): 積時 is a running count of double-hours, so it cannot fall back at midnight. The double-hour that
  starts at 23:00 is the 子 that opens the next day's twelve (12·(d+1) + 0 = 12·d + 12). Counting 23:00 as 子 of the same
  date would give it the same 積時 as 00:00 of that date and break the count; the 23:00 rule is therefore a consequence
  of the definition, not a boundary choice.
- NOTE (INFORMATIVE): the witnesses reckon double-hours on local apparent solar time. This draft takes the caller's
  clock as given; a caller who wants solar time converts before calling the Port (DELTA_FROM_TRADITION.md).

## S1. Accumulated double-hours, 紀, 元 and 局

**S1.1 NORMATIVE.**
```
ji_shi_360 = (12 * day_sexagenary_index + shi_branch_index) mod 360     # 積時 reduced by 周紀法 360
ji_sixty   = floor(ji_shi_360 / 60) + 1                                 # 紀 1-6, 算外
wu_zi_yuan = floor(ji_shi_360 / 72)                                     # 0 甲子元 … 4 壬子元
ju         = (ji_shi_360 mod 72) + 1                                    # 局 1-72, 命起第一局 算外
```
- source_id: SRC-TZ-SDG-A · juan_passage: 卷一 求時計入太乙紀元局法 (以周紀法三百六十去之 … 以紀法六十約而一，所得爲紀數 … 以元法七十二約之，爲元數 … 命起第一局，即得時計入局所在) · evidence_tier: 2 · confidence: PROVISIONAL
- corroboration: SRC-JJ-WS 卷一 推太公考時法, worked example: 庚申日 寅時 → 入第六紀壬子元二十七局. With d = 56, b = 2:
  674 mod 360 = 314; 紀 = 5 + 1 = 6; 元 = 4 → 壬子; 局 = 26 + 1 = 27. All three printed values agree.
- NOTE (INFORMATIVE): the witnesses count 積日 from the 上元甲子 day, so (積日 − 1) mod 60 is the day's sexagenary
  index; 12 × 60 = 720 is a multiple of 360, so the reduced form above equals the witnesses' full count mod 360.

## S2. Polarity (`dun`)

**S2.1 NORMATIVE.** `dun` = `yang_dun` when `solar_half` = `after_dong_zhi`, else `yin_dun`.
- source_id: SRC-JJ-WS · juan_passage: 卷一 求太乙冬夏至入紀 (陽遁太乙冬至起乾，隂遁太乙夏至起巽); 卷一 推冬夏二至以後太乙所在法 · evidence_tier: 1 · confidence: PROVISIONAL
- corroboration: SRC-TZ-SDG-A 卷一 求四計入太乙所在宫次術 (唯時計，夏至後用陰局太乙); the worked example's 十月 立冬 date is 隂遁.

**S2.2 NORMATIVE.** `boundary_params.xia_zhi_basis` sets when `after_xia_zhi` begins. The yang half always begins at the
冬至 instant supplied by the Port.
| value | yin half begins at | status |
|---|---|---|
| `ping_qi` | the preceding 冬至 instant + half the interval to the next 冬至 instant | DEFAULT (ADR-0007) |
| `ding_qi` | the true 夏至 instant supplied by the Port | variant (APP-017) |
| `named` | the witness names the polarity; the Port passes it through | for fixtures that print 陰遁/陽遁 |
- source_id: SRC-JJ-WS · juan_passage: 卷一 求太乙冬夏至入紀 (凡一百八十二日 … 分日之 … 為太乙變行: the yin half starts half a year after 冬至) · evidence_tier: 1 · confidence: PROVISIONAL
- NOTE (INFORMATIVE): the two bases differ by under a day around 夏至; they agree at 冬至.

## S3. Kernel call

**S3.1 NORMATIVE.** The adapter calls the kernel with (`ju`, `dun`) and copies its `board`, except that `ding_*` (K11)
and `zhu_men_ju_jiang_fa` (K12) MUST NOT be emitted under `shi_jia`: K11 needs a year branch that 時計 does not define,
and no witness found so far ties the K12 鈐 table to 時計.
- provenance: structural decision; kernel K0.1.
- NOTE (INFORMATIVE): K4's 計神 equals the witnesses' 時實 mod 12 counted from 寅 (陽遁) or 申 (陰遁), because 72 is a
  multiple of 12 (金鏡 卷一 推隂陽二遁時計計神法). The worked example's 午 is reproduced: 8 − 26 mod 12 = 6.

## S4. Candidate rules (not yet normative)

| Candidate | Witness | Gap |
|---|---|---|
| 時計 合神 = the 六合 partner of the day branch (example: 庚申日 → 巳) | SRC-JJ-WS 卷一 推太公考時法 (one example only) | GAP-006 |
| Mean-冬至 instants from the witnesses' own constants in place of the Port's true 冬至 | SRC-JJ-WS 卷一 推時計差法 (OCR garbled); SRC-TZ-SDG-A 卷一 歲實 3,835,046.25 / 10,500 | GAP-006 |
| 時計 八門 (推冬至/夏至加時所直門法) | SRC-JJ-WS 卷一 | GAP-006 |

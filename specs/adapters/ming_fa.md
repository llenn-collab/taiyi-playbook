# Ming Fa Adapter (命法, 太乙人道命法)

Birth charts. Turns a birth and a sex into the day's 局, twelve palaces, the places of sixteen stars, the limits (限) of a life and its
hexagrams, and, for a year of life, where each of those stands.

- Spec status: RUN-0023. `tongzong_dade` only: 金鏡 has no 命法. Output: `ming` and the day `board`. 定算, 門具 and 十精 are not part of it.
- Sources: **SRC-TSJC-698** = 古今圖書集成 藝術典 卷697–698, read as text, its tables and drawings as page images.
  **SRC-TZ-MS-CNTS** = the handwritten 統宗 copy, by page number.
- **The copy teaches two methods**, and they do not mix (ADR-0017). `xing_pan` (五福星盤, pp. 61–72) is also the print's, and the default.
  `ming_shu` (太乙命書, pp. 23–34 and 53–56) is the other.
- This is a calculation. What a book says a result means is in [../../docs/DICTIONARY.md](../../docs/DICTIONARY.md), which nothing here reads.

## M0. Inputs

**M0.1 NORMATIVE.** `boundary_params.ming_method` is `xing_pan` (DEFAULT) or `ming_shu`. `inputs.xing_bie` is `nan` or `nv`; `inputs.sui` (1–120, optional)
is a year of life, 1 at birth.

**M0.2 NORMATIVE.** The Port supplies the four pillars. `pillar_basis`:
| value | year and month turn at | status |
|---|---|---|
| `jie_qi` | 立春 and the twelve 節 | DEFAULT; the print counts a birth from the 節氣 before it (如戊辰年丁巳月 … 小滿 … 後八日) |
| `shuo` | 正月朔 and the new moons | variant; the copy names a month and day (甲子年正月十五日) |
| `named` | the caller names the pillars | fixtures |

The day turns at 23:00, as the pillars of a 子 hour require. `time_basis = local_apparent` reads day and hour on sundial time (S0.3).
- **No source** settles where the year turns when 立春 and 正月朔 disagree (GAP-027).

**M0.3 NORMATIVE.** `day_count_720 = (JDN + 289) mod 720`.
- source_id: SRC-TSJC-698 · juan_passage: 卷697 太乙真訣祖數 (上元甲子 … 一億三千三百二十三萬五千四百五十分); 卷698 起例 · evidence_tier: 2 · confidence: VERIFIED_PRIMARY
- The worked birth 戊辰年丁巳月辛未日庚寅時 fixes it. Under 上元甲子 1684 it is 1688-05-28 (JDN 2,337,738), and the print's 天數 is 188.
  Its sum comes to 190, and the print says why it takes two off: 因用古法比局却多了二日應減去二日作一百八十八. The day's 干支 decides.
- corroboration: the copy's day figures for 1444, 1504 and 1564 (pp. 46–48) are the same chain, 60 years and 314.55 days apart.
- This is 統宗's day count (R0.3) with its rounds of 720 cut 360 days apart. The 局 is therefore the day chart's own 局.

## M1. The three numbers and the 局

**M1.1 NORMATIVE.** The month's stem MUST follow from the year's (五虎遁) and the hour's from the day's (五鼠遁).

**M1.2 NORMATIVE.** `tian_shu = day_count_720 + 1`; `di_shu = ((tian_shu − 1) mod 72) + 1`; `ren_shu = ((tian_shu − 1) mod 12) + 1`.
- source_id: SRC-TSJC-698 · 起例 (用七百二十除之不盡者天數也 … 用七十二除之不盡者為地數即局數也 … 用十二除之不盡者人數也)

**M1.3 NORMATIVE.** `ju = di_shu`, `dun = yang_dun` always.
- evidence: the print's own table 七十二局十二神方位表 is the 陽局 set; the copy's 新增 table too (ADR-0014 D2).

## M2. Palaces

**M2.1 NORMATIVE.** `shun_ni`: 陽男陰女 `shun`, 陰男陽女 `ni`. 陰陽 is read from **the day** under `xing_pan` (須看生日干支陰陽) and from **the year** under
`ming_shu`. The copy's second example (乙丑年 … 丙午日, 陰男) can only be the year.

**M2.2 NORMATIVE.** With Y, M, D, H the four branches and w = +1 for `shun`, −1 for `ni`:
| | `xing_pan` | `ming_shu` |
|---|---|---|
| 命宮 | M + w(H − Y): 生年支加生月支, 數至生時 | Y + w(H − M): 生之月建加當生之年支, 數至當生之時 |
| 身宮 | D − w(H − M): 生月支加生日支, the other way | Y + w(D − M): 視日支所到 |
| the twelve palaces from 命宮 | always forward | the way of w |

Order: 命宮 兄弟 妻妾 男女 財帛 田宅 官祿 奴僕 疾厄 福德 相貌 父母.
- examples: the print's birth gives 命宮 未, 身宮 辰; the copy's two give 命宮 午 and 未, 身宮 寅 and 酉, with all twelve palaces listed.
- **Backward births agree on 命宮 and forward ones do not**, so the two are different rules and not two wordings (APP-027).

**M2.3 NORMATIVE (`xing_pan`).** 天盤: the sky branch over ground branch p is M + H − p, for both sexes (不論男女陰陽皆逆行).

## M3. The sixteen stars

**M3.1 NORMATIVE.** 五福 19 days a branch from 亥 and 君基 30 from 戌, by 天數; 臣基 3 from 戌 by 地數; 民基 1 from 戌 by 人數; all forward.

**M3.2 NORMATIVE.** 四神, 天乙, 地乙 and 飛符 move one of twelve stations every 3 days, from stations 1, 6, 9 and 5 (亥 酉 巳 辰).
Course: 亥 午 寅 卯 辰 酉 申 子 巳, then 戌 未 丑 (`xing_pan`) or 丑 未 戌 (`ming_shu`).

**M3.3 NORMATIVE.** 小遊, 文昌, 計神, 始擊 and the four generals are the 局's, each on a branch:
| | `xing_pan` | `ming_shu` |
|---|---|---|
| 乾 艮 巽 坤 | 亥 寅 巳 申 | 戌 丑 辰 未 |
| palaces 1 2 3 4 6 7 8 9 | 亥 午 寅 卯 酉 申 子 巳 | the same |
| a count ending in 5: 大將 | 主 5 戌, 客 5 辰; 15 未, 25 戌, 35 丑 | 5 辰, 15 未, 25 戌, 35 丑 |
| and its 參將 | the branch opposite (主參取對衝) | the same branch |
- check: 25 of the print's 72 rows were legible on the images reached. All 300 star places match, and 47 of 50 counts. The other three
  drop a stroke (APP-029).
- NOTE: the centre rule for 客算 follows 卷697; the print itself calls it 傅會 and follows 統宗's 72 局.

**M3.4 NORMATIVE.** Under `xing_pan` a star is read at the ground branch over which 天盤 shows its branch; under `ming_shu` at the branch itself.

## M4. 祿主, 飛祿, 飛馬, 黑符

**M4.1 NORMATIVE.** 天元祿主 by the day's stem: 甲己 君基, 乙庚 主大, 丙辛 客大, 丁壬 小遊, 戊癸 始擊. Both witnesses.

**M4.2 NORMATIVE (`xing_pan`).** 飛祿 starts at 長生 of the year's stem and follows `shun_ni`; 飛馬 at 長生 of the hour's stem, the other way. One year a
palace, but three in 官祿 (飛祿) and in 疾厄 (飛馬).

**M4.3 NORMATIVE (`xing_pan`).** 黑符 by the hour's stem: 寅 卯 子 亥 戌 酉 申 未 午 巳.

## M5. Limits

Each limit gives its first palace, the years there, the years in each later palace, and its direction.

**M5.1** 陽九: 長生 of what the day's stem changes into (甲己土 5 午, 乙庚金 4 巳, 丙辛水 1 申, 丁壬木 3 亥, 戊癸火 2 寅), then 10 years a palace, 男順女逆.

**M5.2** 受氣: add the 生成數 of the day's and the hour's stem, branch and 納音 (水7 火9 木11 金13 土15) and 55; less 60s; count that many back from the day,
itself first.

**M5.3** 百六: as M5.1 from the stem of 受氣. 百六小限: the same start and first stay, then one year a palace, 男逆女順.
- source_id: SRC-TZ-MS-CNTS pp. 26–29, 55 · example: 甲子日 丙寅時 → 55 → 庚午 → 金, 巳; at thirty the 大限 is in 申, its sixth year, and the 小限 in 卯.
- **The print's own example is not followed**: it adds by another set of numbers and counts to 壬戌, against its own rule (APP-028).

**M5.4 (`xing_pan`)** 大運: 5 years in the month's branch, then 10 a palace, by `shun_ni`. 大遊真限: 丑5 酉6 午7 亥7 寅11 巳4 子4 卯13 辰12 未6 申5 戌5, from the
branch 六合 with the hour; 85 years, then again.

**M5.5 (`xing_pan`)** 限元: a year a palace from 命宮, 男順女逆. 真運: 長生 of what the year's stem changes into, its 生數 of years, then a year a palace forward.
小運: 男 from 丙寅 forward, 女 from 壬申 back.

## M6. Hexagrams

**M6.1 NORMATIVE.** 出身卦 = (the 生成數 of all four pillars + 55) mod 64 in the copy's order of 卦 (pp. 53–54). Its 直事爻 is found from the branch of 受氣: 陽
branches count only 陽 lines upward, 陰 branches only 陰 lines downward, 子 or 丑 first. 立業卦 is the same 卦 with that line changed.
- source_id: SRC-TZ-MS-CNTS pp. 29–33, 54 · example: 138 + 55 → 乾, 初九; then 姤.
- When the 卦 has no line of that kind (乾 and a 陰 branch, 坤 and a 陽 one) `yao` is null: no rule found (GAP-028).

## M7. A year of life

**M7.1–M7.2** place each limit in year `sui`. 三限: 初 to 25, 中 to 50, 末 to 75.

**M7.3** 流年卦 = (出身卦 + `sui`) mod 64, its line from the branch of the 百六 大限. 月卦 = 流年卦 + 2 + the month, 正月 being 1.
卦限: 9 years a 陽 line and 6 a 陰 line, from 直事爻 upward through 出身卦, then 立業卦.
- example (p. 30–33): at thirty 咸 九五; 正月 大壯, 二月 晉; 乾 九四 third year; 姤 begins at 55.

## Not built
- 日卦 and 時卦: the copy gives them in passing; 飛祿飛馬 under `ming_shu` (p. 34) move ten years at a time by another rule.
- 化曜, 廟旺, 科名 and 祿庫 tables, 格 and the 賦: the next layer, listed in [../../DOMAINS.md](../../docs/DOMAINS.md).

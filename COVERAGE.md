# Coverage: what each part rests on

As of RUN-0022 (2027-01-01). Charts follow 統宗 unless 金鏡 is asked for (ADR-0015). "Page image" means the rule was read on a photograph of the printed book. "Worked example"
means the book prints a finished chart that the calculator reproduces.

| Part | Year | Month | Day | Hour |
|---|---|---|---|---|
| Count and 局 | Page image, dated examples | Page image, no worked example | **The books count days apart.** 金鏡: text of 卷一, 3 dated days. 統宗: page image, 2 undated worked examples | Page image, 16 worked examples |
| Board (Tai-Yi, two eyes, counts, generals) | Page image, all 144 table rows | same | same | same |
| 陽局 or 陰局 | Page image | Page image | 陽局 all year: both books, and a dated day. One 統宗 passage on war days differs | Page image |
| Duty gate | Page image, dated examples | Page image, no example | 統宗 only: rule and full count on page image; **the copy's figures sit 360 days off**. None under 金鏡 | Page image |
| 合神 | Page image | Page image | Page image | Page image; 金鏡 and 統宗 differ |
| 和/不和 by number | Page image | same | same | same |
| 和 by position | Page image | same | same | same |
| 三才 (無天, 無地, 無人) | Page image, dated examples | same | same | same |
| 定算 | Page image, no worked example (統宗) | same | same | same |
| 門具 | Page image, no worked verdict (統宗); printed table (金鏡) | 統宗 rule | 統宗 rule | 統宗 rule; none under 金鏡 |
| 將發 | Page image, printed examples | 統宗 rule | 統宗 rule, 2 worked examples | 統宗 rule |
| 執提 | Page image | By extension | By extension, same doubt as the gate | Not output |

**The default day chart.** It uses 統宗's count. The three dated days found in old books (504, 1569, 1729) use 金鏡's, and the
calculator gives them under `--profile jinjing_kaiyuan`.

## The spirits outside the board

| Set | Charts | Rests on |
|---|---|---|
| 君基, 臣基, 民基 | Year | Page images of both books; a dated example of each |
| 五福 | Year | Page images of both books; 2 dated examples, and 3 dated moves in 宋史 |
| 大遊, 小遊 | Year | Page images of both books; a dated example of each |
| 大遊天目 | Year | Page images of both books, no example; **統宗 adds a second way** |
| 四神, 天乙, 地乙 | Year | Page images of both books; a dated example of each and 金鏡's 60-year table |
| 直符 | Year | Page images of both books; 金鏡's table, less one misprinted column |
| 九宮貴神 | Year, 統宗 | Page image; the book's worked layout and a dated record in 宋史 |
| 三旗 | Year, 統宗 | Page image; they meet in the years the book says they do |
| 九星直符 | Year, 統宗 | Page image; a worked layout, no dated example |
| 文昌九宮 | Year, 統宗 | Page image, rule only |
| 十精 | All four, 統宗 | The handwritten 統宗 copy; one worked day. **In 陰局 three of them are disputed** |

## No source
- Which count a leap month takes. The calculator repeats the month before it.
- Whether 時計 must use sundial time. It is an option, off by default.
- Month boundaries at the solar terms (`--rollover jie_qi`) and days from 23:00 (`--rollover zi_chu`). Options only.

## Left out
- Month charts under 金鏡: the book has rules for them (GAP-026).
- 長/短: a label on counts. 統宗 gives the rule; it is not output yet.
- Hourly 門具 under 金鏡: the book lays the gates but never prints the full test. The 統宗 profile has it.
- 飛行四殺: cast from the letters of a city's name, not from a date.

Two things rest on a transcription and not a page image: 金鏡's day count and its rule that days have no 陰局 (ri_jia.md R0.5, R2.3).
The printed day total proves its own digits. Nothing rests on kintaiyi.

# Coverage: what each part rests on

As of RUN-0024 (2027-01-01). For each feature's state in plain words see [docs/STATUS.md](docs/STATUS.md). Charts follow 統宗 unless 金鏡 is asked for (ADR-0015). "Page image" means the rule was read on a photograph of the printed book. "Worked example"
means the book prints a finished chart that the calculator reproduces.

| Part | Year | Month | Day | Hour |
|---|---|---|---|---|
| Count and 局 | Page image, dated examples | Page image, no worked example | **The books count days apart.** 金鏡: text of 卷一, 3 dated days. 統宗: page image, 2 undated worked examples and 1 dated day | Page image, 16 worked examples |
| Board (Tai-Yi, two eyes, counts, generals) | Page image, all 144 table rows | same | same | same |
| 陽局 or 陰局 | Page image | Page image | 陽局 all year: both books, and a dated day. One 統宗 passage on war days differs | Page image |
| Duty gate | Page image, dated examples | Page image, no example | 統宗 only: rule and full count on page image; **the copy's figures sit 360 days off**. None under 金鏡 | Page image |
| 合神 | Page image | Page image | Page image | Page image; 金鏡 and 統宗 differ |
| 長短 and 多少 (統宗) | Page image, 3 dated examples | same | same | same |
| 和/不和 by number | Page image | same | same | same |
| 和 by position | Page image | same | same | same |
| 三才 (無天, 無地, 無人) | Page image, dated examples | same | same | same |
| 定算 | Page image, no worked example (統宗) | same | same | same |
| 門具 | Page image, no worked verdict (統宗); printed table (金鏡) | 統宗 rule | 統宗 rule | 統宗 rule; none under 金鏡 |
| 將發 | Page image, printed examples | 統宗 rule | 統宗 rule, 2 worked examples | 統宗 rule |
| 執提 | Page image | By extension | By extension, same doubt as the gate | Not output |

**The default day chart.** It uses 統宗's count. One dated day found so far uses it too: a birth of 1688 in 古今圖書集成. Three others (504, 1569, 1729) use
金鏡's, and the calculator gives them under `--profile jinjing_kaiyuan`. Present-day tutorials use a third count that **rests on no book**
(ADR-0016); it is there as `--count modern_29277` and is never the default.

## Birth charts (命法)

| Part | Rests on |
|---|---|
| Day count, 局, the three numbers | 圖書集成's worked birth of 1688; the copy's figures for 1444, 1504 and 1564 |
| Twelve palaces, `xing_pan` | 圖書集成's worked birth, drawn on the page; the copy gives the same rule |
| Twelve palaces, `ming_shu` | The copy, 2 worked births |
| Sixteen stars | 300 star places in the print's own table, all matching; the other 47 局 are not legible where it was read |
| 陽九, 百六, 小限, the hexagrams | The copy, one life worked to age thirty |
| 大運, 限元, 真運, 小運, 大遊真限, 飛祿, 飛馬 | Rule only; starting points checked on the 1688 birth where it gives them |
| Where the birth year turns | **No source**: 立春 by default, 正月朔 as an option (GAP-027) |

The book gives two methods that do not agree with each other. `xing_pan` is the default (ADR-0017 D2), which is this project's choice and not a book's.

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
| 陽九, 百六, 九厄 | Year, 統宗 | Page image, rule only; another epoch gives the same years |
| 十精 | All four, 統宗 | The handwritten 統宗 copy; one worked day. **In 陰局 three of them are disputed** |

## No source
- Which count a leap month takes. The calculator repeats the month before it.
- Whether 時計 must use sundial time. It is an option, off by default.
- Minute charts (分計): no book teaches them, so there are none.
- Month boundaries at the solar terms (`--rollover jie_qi`) and days from 23:00 (`--rollover zi_chu`). Options only.

## Left out
- Month charts under 金鏡: the book has rules for them (GAP-026).
- Hourly 門具 under 金鏡: the book lays the gates but never prints the full test. The 統宗 profile has it.
- The uses not built yet, each with its size: [DOMAINS.md](DOMAINS.md).
- What results mean: in [docs/DICTIONARY.md](docs/DICTIONARY.md), which the calculator does not read (ADR-0018).
- 飛行四殺: cast from the letters of a city's name, not from a date.

## The calendar, 2027 to 2100
Every new moon, solar term and year boundary was computed and compared. Two months start a day later in the astronomy than in the published calendar,
by 40 and 15 seconds (2057-09-28 and 2097-08-07); the calculator follows the published dates. No solstice falls near midnight.

Two things rest on a transcription and not a page image: 金鏡's day count and its rule that days have no 陰局 (ri_jia.md R0.5, R2.3).
The printed day total proves its own digits. The rules of 命法 taken from 圖書集成 were read as text, its tables as page images. Nothing rests on kintaiyi.

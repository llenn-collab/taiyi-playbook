# What works, and how far to trust it

The state of every feature on 2027-01-01, after RUN-0024. Written for someone who does not read the code. What a result *means* is in the [dictionary](DICTIONARY.md).

| Mark | Meaning |
|---|---|
| **Working** | Built, tested, and its rule was read in a book that can be named. |
| **Caveat** | Built and tested, but the books disagree, or a step rests on thin evidence. Read the limits. |
| **Option** | Off unless you ask for it. |
| **Not built** | The calculator does not do it. |

Two books stand behind the charts: **統宗** (太乙統宗寶鑑), which is the default, and **金鏡** (太乙金鏡式經), which you ask for with `--profile jinjing_kaiyuan`. “Dated example” means a book prints a finished chart for a known date and the calculator gives the same one.

## At a glance

| You want | State | In one line |
|---|---|---|
| A chart for a year | **Working** | The best-tested part, with dozens of dated examples |
| A chart for an hour | **Working** | 16 worked examples match; none of them names its year |
| A chart for a month | **Caveat** | The rule is clear, but no book prints a finished month chart to test against |
| A chart for a day | **Caveat** | The two books count days from different starting points, so they give different charts |
| A birth chart | **Caveat** | Two old methods that disagree with each other; both are built |
| What a result means | **Working**, as a document | [DICTIONARY.md](DICTIONARY.md); the calculator itself gives no meanings |
| Search a range of dates for a good day | **Not built** | Each day can be cast and compared by hand |

Dates with a clock time work from 1900 to 2100. Named years (`taiyi annual 724`) also work far outside that.

## The four charts

| Feature | State | Rests on | Default | Known limits |
|---|---|---|---|---|
| **Year chart** (歲計) | Working | Both books on page images; dated examples in both | 統宗; the year turns at the winter solstice | No example says where the year turns. 立春 and the lunar new year are options, and change the chart only for dates between the solstice and that day |
| **Month chart** (月計) | Caveat | 統宗 on page images; a second program agrees on 132 of 132 months | Months start at the new moon | No worked example. A leap month repeats the month before, and **no book says so**. Not available under 金鏡 |
| **Day chart** (日計) | Caveat | 統宗: 2 worked charts without a date, 1 dated day. 金鏡: 3 dated days | 統宗's count; days start at midnight | The two books are always 24 boards apart. Neither is a mistake. Today's tutorials use a third count, which **rests on no book** |
| **Hour chart** (時計) | Working | Both books on page images; 16 worked examples | 統宗; your clock as you give it | The books assume sundial time. Near the edge of a double-hour the clock can give the next one; `--longitude` switches to sun time |

## What is on a chart

| Feature | Where | State | Rests on | Known limits |
|---|---|---|---|---|
| Tai-Yi, the two eyes, counts and four generals | All charts | Working | All 144 printed boards | 12 printed rows break the book's own rule; the rule is followed |
| Relations to Tai-Yi (掩 迫 關 囚 擊 格 對 挾) | All | Working | 金鏡's definitions; 21 of 22 dated examples | 挾 appears more often than the books trouble to print it |
| 四郭固, 四郭杜 | All | Working | Definitions, and two or three dated examples each | 四郭杜 is read a little more widely than its definition |
| Harmony of the counts (和 and 不和) | All | Caveat | Page images of 統宗 | The books use **two tests that often disagree**. Both are given; you choose |
| Missing heaven, earth or man (三才) | All | Working | Page images, dated examples | None |
| Long and short, larger and smaller (長短, 多少) | 統宗 | Working | Page images, 3 dated examples | 10 counts as short, where another book calls it long |
| Third reckoning (定算) | 統宗 | Working | Page images; a second program agrees on 39 of 39 | No book prints a worked one |
| Gates present, generals in motion (門具, 將發) | 統宗 | Caveat | Page images; printed 將發 verdicts match | No book prints a 門具 verdict to test against |
| The same under 金鏡 (`zhu_men_ju_jiang_fa`) | Year, 金鏡, host side | Caveat | 金鏡's printed table | 13 of its 128 cells look misprinted and are kept as printed |
| Duty gate (八門) | Year, month, hour; day under 統宗 | Working; **Caveat on days** | Page images | On days, two copies of 統宗 place the gate four gates apart. The printed one is followed |
| 執提 | Year, month, day | Working on years; Caveat on the others | Page images, one dated example | Extended to months and days by likeness |
| The ten 太乙 (五福, 君基 …) | Year | Working | Both books; dated examples of most | 大遊's own eye has a second method in 統宗 that is not used |
| 九宮貴神, 三旗, 九星, 文昌九宮 | Year, 統宗 | Working | Page images | No dated example for 九星 or 文昌九宮 |
| Disaster cycles (陽九, 百六, 九厄) | Year, 統宗 | Working | Page images; another starting point gives the same years | No dated example. Whether 九厄's disaster years fall inside its cycle is not said |
| Ten essences for weather (十精) | All, 統宗 | Caveat | A handwritten copy, one worked day | On hour charts after the summer solstice, three of the ten are disputed |

## Birth charts (命法)

| Feature | State | Rests on | Known limits |
|---|---|---|---|
| `xing_pan` method (default) | Caveat | 圖書集成 (1726): a worked birth of 1688, and 300 printed star places that all match | Its choice as default is this project's, not a book's |
| `ming_shu` method | Option | The handwritten copy: two worked births | Differs from the other in the houses |
| Twelve houses and sixteen stars | Working | As above | 47 of the 72 star tables could not be read where they were found |
| Limits 陽九 and 百六, and the hexagrams | Caveat | One life worked to age thirty in the handwritten copy | In two corner cases the book gives no line, and the chart leaves it empty |
| Other limits (大運, 限元, 真運, 小運, 大遊真限, 飛祿, 飛馬) | Caveat | Rules only | No worked life to test them |
| A year of life (`--sui`) | Working | The same worked life | None beyond those above |
| Where the birth year turns | Caveat | **No source** | 立春 by default, the lunar new year as an option |

## Options

| Option | On | What it does |
|---|---|---|
| `--profile jinjing_kaiyuan` | annual, daily, hourly | Follow 金鏡 in place of 統宗. Drops 定算, the day gate, and the sets only 統宗 has |
| `--rollover` | annual | Turn the year at `dong_zhi` (default), `li_chun` or `lunar_new_year` |
| `--rollover` | monthly | Start months at `shuo` (new moon, default) or `jie_qi` (solar term) |
| `--rollover` | daily | Start days at `zi_zheng` (midnight, default) or `zi_chu` (23:00) |
| `--dun` | daily, 統宗 | `yang_only` (default), or the other set of boards after the summer solstice, reckoned by `ping_qi` or `ding_qi`. One passage of 統宗 on war teaches it |
| `--count modern_29277` | daily, 統宗 | The count in today's tutorials. It rests on no book |
| `--basis` | hourly | Turn the boards at the mean (`ping_qi`, default) or true (`ding_qi`) summer solstice. Matters for about a day each June |
| `--longitude` | hourly, birth | Read the hour by the sun at that place, not the clock |
| `--method`, `--pillars`, `--sui` | birth | The birth method, where its months turn, and a year of life to look at |
| `--trace` | all | Show the rule behind every number |

## The calendar

**Working.** Every new moon and solar term from 2027 to 2100 was checked against the published calendar. Two months, in September 2057 and August 2097, fall within a minute of midnight; the calculator follows the published dates.

## Not built

| Feature | Why, and what it would take |
|---|---|
| Hexagrams of an age (大遊, 小遊 and 統運卦) | 統宗 teaches them with dated examples. One module, and about 100 pages to read |
| The second layer of birth charts (化曜, 廟旺, 科名, 祿庫, 格) | The tables exist as text. One table and one module |
| How long a reign lasts | 統宗 卷十 has two worked reigns. Small; needs the accession year as input |
| Regions by palace (分野) as an output | A table in 金鏡 卷八 and 統宗 卷八. Small. The dictionary lists the regions of the nine palaces |
| Searching for a favourable day or hour | All the tests are output already. Small; you would say which tests must hold |
| Month charts under 金鏡 | The book has rules, but two of them have to be reconciled first |
| The full gate test on 金鏡's hour charts | The book lays the gates and never prints the test |
| A second way to place 大遊's eye; 日卦 and 時卦 in birth charts | Read, not built |
| Cities by name (飛行四殺) | Cast from the sound of a city's name, not from a date |
| Minute charts (分計) | No book teaches them |
| Meanings from the calculator | Left out on purpose: they are in the dictionary, which stands alone ([ADR-0018](../adr/ADR-0018-meanings-layer.md)) |

## Still your choice

These work, but no book settles them. Each has a default that can be changed with a word.

1. **Leap months:** they repeat the month before.
2. **Birth method:** `xing_pan`.
3. **Where a birth year turns:** 立春.
4. **十精 after the summer solstice:** opposite their usual place.

What each part rests on, with page references, is in [COVERAGE.md](COVERAGE.md). What the calculator gives up against a reading straight from the books is in [DELTA_FROM_TRADITION.md](DELTA_FROM_TRADITION.md). Open questions are in [GAP_REGISTER.md](../state/GAP_REGISTER.md).

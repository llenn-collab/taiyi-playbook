# Delta from tradition (INFORMATIVE)

What this draft gives up or leaves out compared with a reading done straight from the books, which chart fields each
item touches, and how much it matters to a reading. Kept current by each run; as of RUN-0024 (2027-01-01). RUN-0012 also checked the spec against the kintaiyi program (tests/oracle/README.md): it agrees on 96% of book-anchored fields, and where it differs the books side with the spec, except the year boundary, where it follows the lunar new year.

Importance: **High** = can change the chart itself or leave a whole scale unchecked; **Medium** = can change a judgment
an interpreter would draw (who is favoured, an omen present or absent); **Low** = edge cases or labels.

## Decisions taken on the user's word

| Item | Decided | Fields affected | Effect on a reading | Importance |
|---|---|---|---|---|
| Hourly vector floor set to 0 | RUN-0003, `min_primary_vectors.shi_jia` | the whole shi_jia (時計) chart | Since RUN-0013 the hourly rules are written (shi_jia.md S0–S3) and 13 book charts check them: 金鏡's 庚申日 寅時 chart and the twelve 紀-start charts of its 直使法, which name day, hour and polarity but no year. Every printed value matches. Nothing checks the polarity boundary or the clock against a dated book chart. | Medium |
| Hourly polarity turns at the 平氣 夏至 | RUN-0013, ADR-0007 | `dun` and the whole board of an hourly chart for up to about a day each June | Follows 金鏡's half-year rule; a program using the true 夏至 (kintaiyi, most modern apps) shows 陰遁 for those hours where the draft shows 陽遁. `xia_zhi_basis = ding_qi` reproduces it (APP-017). | Low–Medium |
| 和/不和 by the 統宗 count lists, with the positional test beside them | RUN-0007, ADR-0004; RUN-0019, ADR-0011 | `*_suan_class`, `*_suan_he`, `*_suan_he_gong` | The two tests often disagree and the books use both. Neither reproduces every printed verdict. A reader must choose which to follow. | Medium |
| 定算 for the 統宗 profile only | RUN-0009, ADR-0005; RUN-0019, ADR-0011 | `ding_ji_mu`, `ding_suan`, `ding_da_jiang`, `ding_can_jiang` | A 金鏡-profile chart has no 定算. Under 統宗 the rule is read on the page images, but no book prints a worked 定算. | Medium |
| Year boundary defaults to the 天正冬至 | RUN-0011, ADR-0006 | every field of an annual chart for instants between the winter solstice and 立春 / 正月朔 | The default follows 王希明's solstice-based 積年. Someone used to the 立春 (四柱) or civil-year convention gets next year's chart for about six weeks unless they set `year_rollover`. No example can test it. | Medium |
| 統宗 門具 and 將發 by the 卷之二 gate rule | RUN-0014, K13, APP-018 | `tai_yi_men_ju`, `zhu_men_ju`, `ke_men_ju`, `jiang_fa` (統宗 profile) | The rule text is explicit, and every printed 發 and 杜 fits, but no chart in the books prints a 門具 verdict, so the gate direction and the handling of an eye between palaces are the draft's reading. | Medium |
| 門具將發 from the printed 金鏡 table | RUN-0010, K12 (plan the user approved) | `zhu_men_ju_jiang_fa` (金鏡 profile only) | 13 of 128 printed cells disagree with the simple reading of the table, and several look shifted by one cell in the print; they are kept as printed. 3 blank cells are filled by the reading. Under 統宗 the field is absent, because 統宗 defines 門具 by gate positions. | Low–Medium |
| Day charts always 陽局 by default | RUN-0019, ADR-0012 D2; settled by ADR-0014 D2 | the whole day chart from 夏至 to 冬至 | Both books say so in 卷一, and a dated day agrees; 統宗 卷十九 says 陰局 after 夏至. `day_dun` gives the other reading. | High |
| A leap month repeats the month before | RUN-0019, ADR-0012 D3 (default, open to change) | the whole month chart in a leap month | No source. | Medium |
| 十精 in 陰局 opposite their 陽局 place; 天時 from 寅 | RUN-0020, ADR-0013 D4, D5 (defaults, open to change) | `shi_jing` | The manuscript gives two ways for 天皇, 帝符 and 天時. | Low–Medium |
| Day-anchored hourly charts accepted as the hourly examples | RUN-0017, ADR-0008 D2 | the whole shi_jia chart | No book prints an hourly chart with its year, so the year-to-day link is checked only against published solstice instants (tests/port_shi_cases.json). | Low |
| Mean 冬至 left out of Tier 1 | RUN-0017, ADR-0008 D3 | none emitted | 金鏡 prints 闕 where its own mean-冬至 constant should be. | Low |

## Readings chosen where the witnesses disagree (apparatus)

| Item | Where | Fields affected | Effect | Importance |
|---|---|---|---|---|
| 局 table cells that contradict the witness's own rules | GAP-003, APP-001/004 | `board` counts for the 12 rows whose printed cell breaks the rule (陽39, 50; 陰11, 15, 25, 26, 27, 37, 43, 44, 46, 70) | For those 局, the count (and so the generals and flags) follows the rule, not the printed cell. RUN-0015 found that each such cell disagrees with another cell of the same table for the same eye and palace, and that cell gives the rule value, so these are slips of the print. | Low |
| 内/外 orientation | APP-009 | flags `*_wai`/`*_nei` | One dated 統宗 example (建安十八年) and 秘書 陽4 swap inner and outer; the draft follows the other 21 examples. | Low |
| 執提 read differently per profile | N4.2/N4.3, APP-014 | `zhi_ti` | The 金鏡 profile flags different years from the 統宗 profile; only the 統宗 reading has a dated example. 伍子胥's wider 三門 reading is not used. | Low–Medium |
| 四郭杜 on a wider reading | K8.8, APP-013 | `board.si_guo_du` | The definition names one pairing (客參將 with 文昌); the clause takes any general with 文昌 because each of the three dated examples uses a different one. A strict reader would flag fewer charts. | Low–Medium |
| 四郭固 on two examples | K8.7 | `board.si_guo_gu` | Rests on the definition and two dated examples; the books print 固 only now and then. | Low |
| 提挾 by 李淳風 only | K8.6, APP-011 | flags `xie_*` | The wider readings (張良: the guest eye also flanks, Tai-Yi can be flanked; 秘書: Tai-Yi's palace can be flanked) are not used. The draft flags 挾 in many charts where the books print none; the books label 挾 only now and then. | Low |
| 金鏡 上和 三十三 read as 三十六 | ADR-0004 | count classes | Follows 統宗 and 秘書; 金鏡's own page has the slip. | Low |

## Rules resting on thin evidence

| Item | Where | Fields affected | Effect | Importance |
|---|---|---|---|---|
| Hourly chart read on the caller's clock | shi_jia.md S0.1, S0.3 | `ji_shi_360`, `ju`, board, near each double-hour boundary | The books' readers used sundials. Near a boundary the clock can give the neighbouring double-hour's chart; `--longitude` switches to sundial time. | Medium |
| Day duty gate (統宗) | ri_jia.md R4.1, GAP-019 | `ba_men_ri`, day `zhi_ti` | The handwritten copy places the count 360 days away, which swaps 開 for 杜. The printed book is followed. | Medium |
| Day count | ri_jia.md R0.3, R0.5, ADR-0014 | the day 局, 天目, 始擊, counts, generals | 金鏡 and 統宗 count days from different epochs, so a reader of one gets another 局 than a reader of the other. Each profile follows its book. The default is 統宗 (ADR-0015). Of four dated days found, three follow 金鏡 and one 統宗. Present-day tutorials use a third count (ADR-0016). | High |
| Month charts | yue_jia.md, GAP-023 | the whole month chart | The rule is on the page image; no book prints a worked month chart. | Medium |
| Hourly 冬至 from the Port's true solstice | GAP-006 | `dun` for a few hours each December | The witnesses' own mean-冬至 constants are incomplete: 金鏡 prints 闕 in its 時計 constant on the page itself (RUN-0016), so the Port's true 冬至 stands in for them. | Low |
| Rule text checked on the page images | RUN-0015–0018 | all normative fields | Every normative clause and table rests on passages read on page images of 金鏡 or 統宗, except the phase of the day gate and 金鏡's day rules (R0.5, R2.3, read as text); three faults are in the print itself (two 闕, 積三萬一筭). | Low |
| Board rows reached by vectors | GAP-016 (closed) | `board` | Every one of the 144 局 rows now has a vector that asserts its six printed values (RUN-0016); 133 of those vectors are day-and-hour charts chosen to land on a row, not dated examples from the books. | Low |

## Not in the spec yet (a reading done from the books would have these)

| Item | Gap | Effect | Importance |
|---|---|---|---|
| Hourly 門具 under the 金鏡 profile | GAP-009, S4 | 金鏡 lays the gates but does not print the full test; the 統宗 profile has it. | Low–Medium |
| The guest side's 門具 under the 金鏡 profile | APP-012 | 金鏡's printed table covers the host only. | Low–Medium |
| Hexagrams of an age: 大遊, 小遊 軌運卦, 統運卦 | GAP-030 | 統宗 gives five 卷 to them. | Medium |
| 命法's second layer: 化曜, 廟旺, 科名, 祿庫, 格 | GAP-031 | A practitioner would weigh these beside the stars. | Medium |
| A reign's length, 分野 as an output | DOMAINS.md | Uses of 統宗 卷八 and 卷十 that the charts do not cover. | Low |
| 飛行四殺 | ADR-0013 D6 | Cast from a city's name, not a date. | Low |
| What each result foretells | ADR-0018 | The calculator gives none. [docs/DICTIONARY.md](docs/DICTIONARY.md) quotes the books for every output, and lists what was read and not copied. | Low |
| Labels not emitted: 掩 of 天目, 關 between an eye and a general, 二目關 | K8.5 | Occasional labels in the books are missing. | Low |

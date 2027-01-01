# ADR-0014: Two day counts, one polarity

- Status: ACCEPTED (RUN-0021, 2027-01-01). Merged at Tanish's request, 2027-01-01 13:20 UTC. D1 to D4 follow the evidence. D5 is superseded by ADR-0015: the default is now `tongzong_dade`.
- Asked for by: Tanish, 2027-01-01 09:40 UTC ("Settle the day charts").
- Amended by ADR-0017 (RUN-0023): a dated day on 統宗's count is now known, 1688-05-28 in 古今圖書集成 卷698.
- Supersedes: ADR-0012 D1 for day charts, and settles ADR-0012 D2. Gaps: closes GAP-020, narrows GAP-019, opens GAP-026.

## Evidence
| Witness | Date | Says |
|---|---|---|
| 金鏡 卷一 | 504-07-06 | 707,501,061 days; 5th 紀, day 21 (甲申); so 局45 |
| 統宗 copy pp. 9–10, marked 新增 | 1569-12-07 | 418,566 days from the new moon of 423-12-19; 局30, 離宮 |
| 統宗 copy p. 57, in a later hand | 1729-12-19 | 477,007 days from the same new moon; 庚午; so 局7 |
| 統宗 卷一 | 1302-12-14 | its rule gives 170 mod 720 |
| 統宗 copy pp. 46–48, 求日計 | 1444, 1504, 1564 | solstice figures equal to 統宗's rule mod 360 |

- The first three are one count. 金鏡's own month constants make the new moon that opens 424 day 707,471,640, a multiple of
  360, so the copy's short count from 元嘉元年 is 金鏡's long count with whole rounds dropped.
- The last two are the other count. For any day the two differ by 120 or 240 mod 360. By its own 求日計 the copy would give 局54 for the 1569 day.
- Both books put years in the same 局. They part on days because 統宗 rebuilt the count from an older epoch with another
  year length, and kept only the 60-day cycle.

## Decisions
- **D1. Each profile follows its own book.** `jinjing_kaiyuan` counts days as (JDN + 49), `tongzong_dade` as (JDN + 649), mod 720.
  Neither is an error, so neither is corrected into the other.
- **D2. Day charts are always 陽局.** 金鏡 gives one course for days and two for hours. 統宗 says twice in 卷一 that only 時計
  turns to 陰局, and again at the end of 卷十八 (時計太乙者各有陰陽七十二局之用). The copy's p. 9 says the same of 時計. Its birth
  charts are day charts, and their later table of 72 局 (pp. 67–70) is the 陽局 set. An older table before it (pp. 65–67) fits neither set. The 1569 day falls between 夏至 and 冬至 and is worked as 陽局.
  Against all this stands 卷十九's advice on choosing a day for war. `day_dun` keeps that reading as an option under 統宗.
- **D3. 統宗's day gate follows the printed count.** 170 mod 720 is the only figure given in full. The copy's three figures
  are one chain (each is the last plus 60 years), so they are one witness, 360 away. That is what remains if the first was reduced by 360, as
  the copy's own text tells the reader to do, before a year's 365.2425 days were taken off. This is an inference.
- **D4. No day gate under 金鏡.** It gives the 240 rule for years only.
- **D5. `taiyi daily` defaults to `jinjing_kaiyuan`**, as year and hour charts do. That count has the three dated days; no dated
  day chart was found on 統宗's count, in the book or in the copy.

## Consequences
- The two profiles always give a day different 局, 24 apart. Tai-Yi's palace, 計神 and 合神 come out the same; 天目, 始擊, the counts
  and the generals do not.
- The year 504 leaves the same remainder as the day (261), so 金鏡's quoted sky (八宫, 和徳) fits both and proves neither alone.

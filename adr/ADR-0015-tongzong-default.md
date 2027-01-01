# ADR-0015: 統宗 is the default for all four charts

- Status: ACCEPTED (RUN-0022, 2027-01-01). Decided by Tanish, 2027-01-01 10:24 UTC: "Yes, use 統宗".
- Supersedes: the "default" role in ADR-0003's table, and ADR-0014 D5. Closes the open half of ADR-0014. The rest of both stands.

## Decision
`tongzong_dade` is the default `lineage_profile` of the command line and of `annual_request`, `named_sui_request`, `daily_request` and
`hourly_request`. Month charts were already on it. `jinjing_kaiyuan` stays, one switch away (`--profile jinjing_kaiyuan`, or the
`lineage_profile` argument). The year still turns over at the winter solstice (ADR-0006), and no other default moves.

## Why
- One book carries all four charts. Under 金鏡 the calculator has no month charts.
- It turns on 定算, the 門具 verdicts, the day gate, 九宮貴神, 三旗, 九星直符, 文昌九宮 and the 十精.
- It looks like the more common base today: two of the three present-day tools that could be read use it.

## What changes for someone who never chose a profile
| Chart | Same | Different |
|---|---|---|
| Year | 局, Tai-Yi, both eyes, counts, generals, 太歲, every spirit both books share | 積年 is written as 統宗's figure; 執提 in some years; the additions above |
| Month | everything | nothing |
| Day | pillar, 合神, Tai-Yi's palace, 計神, 陽局 all year | **局, 24 apart**, and with it both eyes, the counts and the generals; the additions above |
| Hour | 局, polarity, board, duty gate | 合神 pairs the double-hour and not the day (S6.2); the additions above |

## The trade-off
- **The three dated day charts found so far (504, 1569, 1729) follow 金鏡's count, not 統宗's.** The default day chart does not
  reproduce them; `--profile jinjing_kaiyuan` does. What stands behind 統宗's day count is its own rule, the total it prints for
  1302-12-14, and the solstice figures in the handwritten copy, equal to it mod 360 (ADR-0014).
- RUN-0023 found one dated day on 統宗's count, a worked birth of 1688-05-28 in 古今圖書集成 (ADR-0017). Three to one, where it was three to none.
- The day duty gate (R4.1, R4.2) is PROVISIONAL (GAP-019), and is now in the default output.
- A script that relied on the old default gets another chart and another `chart_id`. Requests that name their profile are unaffected, and
  no existing `chart_id` changes.

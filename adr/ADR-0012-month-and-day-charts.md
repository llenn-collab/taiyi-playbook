# ADR-0012: Month and day charts

- Status: IN FORCE (RUN-0019, 2027-01-01). Merged at Tanish's request, 2027-01-01 13:20 UTC. D1 and D2 are replaced by ADR-0014. D3 (leap months) rests on no book and Tanish has not ruled on it, so it stays open to change.
- Asked for by: Tanish, 2027-01-01 08:26 UTC ("build the day and month and hour charts").
- Gaps: opens GAP-019, GAP-020, GAP-021.
- Amended by ADR-0014 (RUN-0021): D1 was wrong about 金鏡, whose 卷一 forms both counts. Day charts now exist under both
  profiles; month charts are still 統宗 only (GAP-026). D2 is settled there on evidence.

## Decisions
- **D1. 統宗 only.** Month and day charts exist only under `tongzong_dade`. 金鏡 never says how to form the two counts.
- **D2. Day polarity defaults to `yang_only`.** 統宗 卷一 says twice that only 時計 uses 陰局; 卷十九 says days use 陰局 after
  夏至. 卷一 teaches the calculation, so it is the default. `day_dun = ping_qi | ding_qi` gives the other reading.
- **D3. Leap months repeat the month before.** No source. Giving a leap month its own count would break the twelve-a-year
  rule of Y1.1 and the month pillar.
- **D4. A day begins at midnight** (卷一 子正). `zi_chu` starts it at 23:00, as the hourly count must.
- **D5. Solar time is an option, off by default.** `time_basis = local_apparent` reads the hour on a sundial at a given
  longitude (S0.3). The books assume sundial time but no passage found states it as a rule for 時計.

## Consequences
- From 夏至 to 冬至 a day chart depends on D2. A reader must know which reading a chart used; `boundary_params` records it.
- The day duty gate stays PROVISIONAL, because two copies of the book place the count 360 days apart (GAP-019).

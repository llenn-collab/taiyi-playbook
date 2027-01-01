# ADR-0016: The modern day count is an option, labelled as resting on no book

- Status: ACCEPTED for scope (RUN-0023, 2027-01-01). Adds R0.6. Changes no default.
- Asked for by: Tanish, 2027-01-01 10:20 UTC (modern practice), through the project notes.

## What present-day tutorials do
`冬至積日 = (29277 + year) × 365.2425`, then mod 360 and mod 72. Two pages were read: one of 2022 that names no source, and an anonymous text passed
around since at least 2005, whose worked day is 2004-06-01, 局60.

## Where 29277 comes from
It is 統宗's 積年 offset 10,153,917 less 28,124 rounds of 360 years. For **year** charts that loses nothing. For **days** it does: 360 years are
131,487.3 days, which is not a whole number of 360-day rounds, and 統宗's 氣盈差 is dropped too. The day count so made is 180 days from 金鏡's and
60 from 統宗's. No book prints it.

## Decision
- `boundary_params.day_count = modern_29277` (`taiyi daily --count modern_29277`) gives that count, as `(JDN + 229) mod 360`. The formula itself
  wanders by up to two days from year to year; the 干支 of the day fixes it, as the tutorial's own example does.
- It goes with `tongzong_dade` only. It is known mod 360, so no day gate (mod 240) and no 執提 is given.
- Hour charts are unaffected: they need the day only mod 60, where all counts agree.
- The parameter appears only when chosen, so no existing `chart_id` changes.

| 2027-01-01 | 局 |
|---|---|
| 統宗 (default) | 17 |
| 金鏡 | 65 |
| `modern_29277` | 29 |

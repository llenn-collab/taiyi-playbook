<img src="assets/icon.svg" width="64" height="64" alt="">

# taiyi-playbook

A Python library and `taiyi` command that computes the annual (歲計), monthly (月計), daily (日計) and hourly
(時計) Tai-Yi charts and birth charts (命法) specified in `specs/`, together with a derivation trace citing every rule.

Install dependencies with `uv sync`, then run the CLI via `uv run taiyi ...`:

```
taiyi annual 724                                             # named year; 0 = 1 BCE, -208 = 209 BCE
taiyi annual 2027-01-15T12:00+08:00 [--rollover dong_zhi|li_chun|lunar_new_year]
taiyi monthly 2027-01-15T12:00+08:00 [--rollover shuo|jie_qi]
taiyi daily 2027-01-15T12:00+08:00 [--rollover zi_zheng|zi_chu] [--dun yang_only|ping_qi|ding_qi]    # --dun: not with 金鏡
                                         [--count modern_29277]                                        # a modern count; rests on no book
taiyi hourly 2026-08-14T04:00+08:00 [--basis ping_qi|ding_qi] [--longitude DEGREES_EAST]
taiyi birth 2031-03-03T03:03+08:00 --sex nan|nv [--sui YEAR_OF_LIFE] [--method xing_pan|ming_shu] [--pillars jie_qi|shuo] [--longitude DEGREES_EAST]
     all take [--trace]; annual, daily and hourly take [--profile tongzong_dade|jinjing_kaiyuan]
```

Every chart follows **統宗** (太乙統宗寶鑑, `tongzong_dade`) unless you ask for **金鏡** (太乙金鏡式經) with
`--profile jinjing_kaiyuan` (ADR-0015).

Warnings:

- Annual charts turn over at the **winter solstice** by default (`dong_zhi`, ADR-0006); use `--rollover`
  to select 立春 or 正月朔 instead.
- Hourly charts take the **caller's clock as given** unless `--longitude` asks for local apparent solar time; a UTC offset
  is always required.
- **Day charts differ by profile.** 金鏡 and 統宗 count days from different epochs, so the day 局 is always 24 apart (ADR-0014).
  The default is 統宗. Of the four dated days found in old books, three follow 金鏡's count and one 統宗's. Both are 陽局 all year.
- Month charts follow 統宗 only. Under 金鏡 there is no 定算 and no day gate.
- 和 comes in two fields, by number list and by position. The books use both tests (GAP-022).
- The ten 太乙 (五福, 君基, 大遊 and the rest) are on year charts. 九宮貴神, 三旗, 九星直符 and 文昌九宮 there, and the 十精 on
  every chart, come from 統宗 and are absent under 金鏡 (ADR-0013).

- **Birth charts** have two methods in the old books, and they disagree; `xing_pan` is the default (ADR-0017). A birth time is personal: the
  command stores nothing and sends nothing, but its output repeats the pillars.

## Documents

| To find out | Read |
|---|---|
| Whether a feature works, and its limits | [docs/STATUS.md](docs/STATUS.md) |
| What a result means, in the books' own words | [docs/DICTIONARY.md](docs/DICTIONARY.md). It stands alone: the calculator gives no meanings |
| What Tai-Yi is used for, and how much of each use is covered | [DOMAINS.md](docs/DOMAINS.md) |
| What each part rests on | [COVERAGE.md](docs/COVERAGE.md) |
| What is left out against a reading from the books | [DELTA_FROM_TRADITION.md](docs/DELTA_FROM_TRADITION.md) |
| Everything else | [AGENTS.md](AGENTS.md), the map of the repo |

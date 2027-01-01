<img src="assets/icon.svg" width="64" height="64" alt="">

# taiyi-playbook

A Python library and `taiyi` command that computes the annual (歲計), monthly (月計), daily (日計) and hourly
(時計) Tai-Yi charts specified in `specs/`, together with a derivation trace citing every rule.

Install dependencies with `uv sync`, then run the CLI via `uv run taiyi ...`:

```
taiyi annual 724                                             # named year; 0 = 1 BCE, -208 = 209 BCE
taiyi annual 2027-01-15T12:00+08:00 [--rollover dong_zhi|li_chun|lunar_new_year]
taiyi monthly 2027-01-15T12:00+08:00 [--rollover shuo|jie_qi]
taiyi daily 2027-01-15T12:00+08:00 [--rollover zi_zheng|zi_chu] [--dun yang_only|ping_qi|ding_qi]    # --dun: 統宗 only
taiyi hourly 2026-08-14T04:00+08:00 [--basis ping_qi|ding_qi] [--longitude DEGREES_EAST]
     all take [--trace]; all but monthly take [--profile jinjing_kaiyuan|tongzong_dade]
```

Warnings:

- Annual charts turn over at the **winter solstice** by default (`dong_zhi`, ADR-0006); use `--rollover`
  to select 立春 or 正月朔 instead.
- Hourly charts take the **caller's clock as given** unless `--longitude` asks for local apparent solar time; a UTC offset
  is always required.
- **Day charts differ by profile.** 金鏡 and 統宗 count days from different epochs, so the day 局 is always 24 apart (ADR-0014). The default is
  金鏡, whose count has three dated days behind it. Both are 陽局 all year.
- Month charts follow 統宗 only. 定算, the gate verdicts and the day gate need `--profile tongzong_dade`.
- 和 comes in two fields, by number list and by position. The books use both tests (GAP-022).

- The ten 太乙 (五福, 君基, 大遊 and the rest) are on year charts. `--profile tongzong_dade` adds 九宮貴神, 三旗, 九星直符 and 文昌九宮 there,
  and the 十精 on every chart (ADR-0013).

What each part rests on is in [COVERAGE.md](COVERAGE.md); what is left out is in [DELTA_FROM_TRADITION.md](DELTA_FROM_TRADITION.md).

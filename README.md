<img src="assets/icon.svg" width="64" height="64" alt="">

# taiyi-playbook

A Python library and `taiyi` command that computes the annual (歲計), monthly (月計), daily (日計) and hourly
(時計) Tai-Yi charts specified in `specs/`, together with a derivation trace citing every rule.

Install dependencies with `uv sync`, then run the CLI via `uv run taiyi ...`:

```
taiyi annual 724                                             # named year; 0 = 1 BCE, -208 = 209 BCE
taiyi annual 2027-01-15T12:00+08:00 [--rollover dong_zhi|li_chun|lunar_new_year]
taiyi monthly 2027-01-15T12:00+08:00 [--rollover shuo|jie_qi]
taiyi daily 2027-01-15T12:00+08:00 [--rollover zi_zheng|zi_chu] [--dun yang_only|ping_qi|ding_qi]
taiyi hourly 2026-08-14T04:00+08:00 [--basis ping_qi|ding_qi] [--longitude DEGREES_EAST]
     all take [--trace]; annual and hourly take [--profile jinjing_kaiyuan|tongzong_dade]
```

Warnings:

- Annual charts turn over at the **winter solstice** by default (`dong_zhi`, ADR-0006); use `--rollover`
  to select 立春 or 正月朔 instead.
- Hourly charts take the **caller's clock as given** unless `--longitude` asks for local apparent solar time; a UTC offset
  is always required.
- **Day charts from 夏至 to 冬至** depend on `--dun`, because 統宗 contradicts itself (GAP-020). The default is always 陽局.
- Month and day charts follow 統宗 only. 定算 and the gate verdicts need `--profile tongzong_dade` on the other two scales.
- 和 comes in two fields, by number list and by position. The books use both tests (GAP-022).

- The ten 太乙 (五福, 君基, 大遊 and the rest) are on year charts. `--profile tongzong_dade` adds 九宮貴神, 三旗, 九星直符 and 文昌九宮 there,
  and the 十精 on every chart (ADR-0013).

What each part rests on is in [COVERAGE.md](COVERAGE.md); what is left out is in [DELTA_FROM_TRADITION.md](DELTA_FROM_TRADITION.md).

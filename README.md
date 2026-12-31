<img src="assets/icon.svg" width="64" height="64" alt="">

# taiyi-playbook

A Python library and `taiyi` command that computes the annual (歲計) and hourly (時計) Tai-Yi charts
specified in `specs/`, together with a derivation trace citing every rule.

Install dependencies with `uv sync`, then run the CLI via `uv run taiyi ...`:

```
taiyi annual 724                                             # named year; 0 = 1 BCE, -208 = 209 BCE
taiyi annual 2027-01-15T12:00+08:00 [--rollover dong_zhi|li_chun|lunar_new_year]
taiyi hourly 2026-08-14T04:00+08:00 [--basis ping_qi|ding_qi]
     both take [--profile jinjing_kaiyuan|tongzong_dade] [--trace]
```

Warnings:

- Annual charts turn over at the **winter solstice** by default (`dong_zhi`, ADR-0006); use `--rollover`
  to select 立春 or 正月朔 instead.
- Hourly charts take the **caller's clock as given**, not local apparent solar time; a UTC offset is required.
- 統宗-only judgments (count classes, 定算, 統宗 門具/將發 and 執提) are not emitted — see
  [DELTA_FROM_TRADITION.md](DELTA_FROM_TRADITION.md).

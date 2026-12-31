# ADR-0010: Calendrical Port decisions

- Status: ACCEPTED (2026-12-31). Immutable; changes need a new ADR.

## Context
The specs fix what the Calendrical Port must supply (S0.1, S2.2, N0.2, N0.4) but leave four choices open
for an implementation turning a dated instant into a `Request`. This ADR records the choices made in
`src/taiyi/port.py` so that charts are reproducible and `chart_id` is stable.

## Decision
1. **Dated instants are limited to civil years 1900–2100** (the year on the caller's clock). Outside that
   range `annual_request` and `hourly_request` raise `ValueError`. Named years have no such limit, so
   classical and BCE years still work through `named_sui_request`.
2. **`lunar_new_year` compares the caller's local date** with the date of 正月朔. That date is reckoned in
   China: UTC+7:45:40 (Beijing mean time) before 1929, UTC+8 from 1929.
3. **`astronomy-engine` supplies solstices, 立春 and new moons.** It is a pure-Python package with no
   ephemeris download. Checked while planning (version 2.1.19): the three true solstices in
   `port_shi_cases.json` agree to about one minute, and all 202 lunar new years 1900–2101 agree with
   `lunar_python`.
4. **Python**, because the tables are YAML and the only known outside calculator (kintaiyi) is Python.

## Why
- The 1900–2100 window applies only to dated instants and claims no ephemeris accuracy outside the checked
  range. Named years such as 724 bypass it; their `sui_year_astronomical` is unbounded above the epoch.
- 1916 in `tests/test_port.py` pins the pre-1929 meridian; 2034 pins the leap-month rule (its first month
  is not the one holding 雨水). `lunar_new_year` compares the caller's plain calendar date, so it turns over at
  local midnight, not at 23:00 as the day in S0.1 does; it follows the caller-clock rule in S0.1's note.
- `astronomy-engine` keeps the Port self-contained and offline, with no runtime ephemeris fetch.
- Python matches the repository's YAML tables and keeps the pure functional core, the Port and the CLI in
  one package with only PyYAML and astronomy-engine as runtime dependencies.

## Consequences
- Only the Port (`port.py`) knows astronomy; `cli.py` also imports `datetime`, to parse the argument.
  `chart.py`, `kernel.py`, `nian_jia.py` and `shi_jia.py` import neither; they stay pure and can be used
  directly with named facts from any source.
- A naive `datetime` is refused (`ValueError`) rather than guessed; a UTC offset is mandatory.
- Tests in `tests/test_port.py` assert the boundary cases and pin eight lunar new years. The algorithm was
  checked against `lunar_python` for 1900–2101 during planning, outside the test suite.

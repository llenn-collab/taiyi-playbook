# Tai-Yi Calculator Implementation Plan

> History: the plan the first calculator was built from. It is not kept up to date; see [STATUS.md](../docs/STATUS.md) for what exists now.

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:executing-plans to implement this plan task-by-task. Do not dispatch sub-agents (user instruction). Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** A Python library and command-line tool that turns a year or a dated instant into the annual (歲計) or hourly (時計) Tai-Yi chart this repo specifies, with its derivation trace.

**Architecture:** One deep, pure module, `cast(request)`, holds every K/N/S rule. A request is exactly the object the spec hashes into `chart_id`. A separate module, the Calendrical Port, turns instants into requests and is the only code that knows astronomy. The CLI joins the two.

**Tech Stack:** Python ≥ 3.11, PyYAML, astronomy-engine; pytest and jsonschema for tests; uv.

**Spec:** `specs/core_kernel.md`, `specs/adapters/nian_jia.md`, `specs/adapters/shi_jia.md`, `specs/schemas/*.json`, `tables/*.yaml`. The clause numbers below (K2.1, N3.3, …) refer to these. Read the clause before coding it; formulas are not repeated here.

## Design

### Two shapes considered

| | A. Request in, chart out (chosen) | B. Clause registry |
|---|---|---|
| Interface | `cast(request) -> Chart`; the port builds requests | `Engine(rules, tables).run(scale, facts)`; each clause is a registered object with declared inputs and outputs |
| Caller must know | the request shape, which `golden_vectors.json` already uses | the registry, rule ordering, how to pick a rule set |
| Who owns each value | one trace step; the ChartState is collected from step outputs | the engine's fact store, plus the projection from it |
| Cost | rule order is fixed in code | a small rule engine for about 25 fixed rules |

A wins. The rules are frozen and never vary at run time, so B's seam would be hypothetical. A's interface is also the test surface: all 220 golden vectors pass through it unchanged.

### Modules

```
CLI ──► port.py (instant → Request) ──► chart.cast(Request) → Chart(state, trace)
        astronomy-engine lives here      ├─ nian_jia.py   N-clauses
                                         ├─ shi_jia.py    S-clauses
                                         ├─ kernel.py     K-clauses
                                         ├─ trace.py      step ledger
                                         └─ tables.py     reads tables/*.yaml
```

| File | Responsibility |
|---|---|
| `src/taiyi/__init__.py` | Re-exports `cast`, `Chart`, `annual_request`, `hourly_request`, `named_sui_request` |
| `src/taiyi/chart.py` | `cast`: validates the request, computes `chart_id`, runs the adapter |
| `src/taiyi/nian_jia.py`, `shi_jia.py`, `kernel.py` | The clauses of the matching spec file |
| `src/taiyi/trace.py` | `Trace` and the rule → source map |
| `src/taiyi/tables.py` | Loads `kernel_cycles`, `sixteen_spirits`, `men_ju_jinjing` |
| `src/taiyi/port.py` | Calendrical Port (N0, S0, S2.2) |
| `src/taiyi/cli.py` | `taiyi annual`, `taiyi hourly` |

### External interface

```python
Request = dict[str, Any]   # {"lineage_profile", "boundary_params", "inputs"}, as in golden_vectors.json

class Chart(NamedTuple):
    state: dict[str, Any]  # valid against chart_state.schema.json
    trace: dict[str, Any]  # valid against derivation_trace.schema.json

def cast(request: Request) -> Chart: ...   # pure; ValueError on any invalid request

def named_sui_request(year: int, lineage_profile: str = "jinjing_kaiyuan") -> Request: ...
def annual_request(when: datetime, lineage_profile: str = "jinjing_kaiyuan", year_rollover: str = "dong_zhi") -> Request: ...
def hourly_request(when: datetime, lineage_profile: str = "jinjing_kaiyuan", xia_zhi_basis: str = "ping_qi") -> Request: ...
```

### Decisions the spec leaves open

These go into `adr/ADR-0010` in Task 3.

1. **Dated instants are limited to civil years 1900–2100** (the year on the caller's clock). Outside that the port raises `ValueError`. Named years have no such limit, so classical and BCE years still work.
2. **`lunar_new_year` compares the caller's local date** with the date of 正月朔. That date is reckoned in China: UTC+7:45:40 (Beijing mean time) before 1929, UTC+8 from 1929.
3. **astronomy-engine supplies solstices, 立春 and new moons.** It is a pure-Python package with no ephemeris download. Checked while planning (version 2.1.19): the three true solstices in `port_shi_cases.json` agree to about one minute, and all 202 lunar new years 1900–2101 agree with `lunar_python`.
4. **Python**, because the tables are YAML and the only known outside calculator (kintaiyi) is Python.

## Global Constraints

- Python `>=3.11`. Runtime dependencies: only `PyYAML>=6` and `astronomy-engine>=2.1.19,<3`. Dev group: `pytest`, `jsonschema`.
- Do not edit `specs/`, `tables/`, `tests/golden_vectors.json`, `tests/port_*.json`, existing ADRs, `RUN_STATE.yaml` or `RUN_LOG.md`. If code and a vector disagree, the code is wrong.
- `kernel.py`, `nian_jia.py`, `shi_jia.py` and `chart.py` never import `datetime`, `astronomy` or `port`.
- The board comes from the K-rules. `tables/ju_lookup_jinjing.yaml` is used only by tests, taking `selected_*` values where present.
- `specs/annex_tongzong.md` is not implemented (ADR-0009). Emit none of its fields.
- `chart_id` = `"sha256:" + sha256(JCS({boundary_params, inputs, lineage_profile}))`.
- Defaults: `jinjing_kaiyuan`, `dong_zhi`, `ping_qi`.
- All rejected input raises `ValueError` with a message naming the bad field.
- Work on a branch `calculator`, not on `main`.

## Review Focus

1. **An instant with no UTC offset** must be refused, not guessed. (Task 3)
2. **23:00–23:59 on the last day of a month or year** belongs to the next day's 子 hour, across the year end. (Task 3)
3. **A caller far from UTC+8 near a solstice**: day and double-hour follow the caller's clock, polarity follows the instant. (Task 3)
4. **A malformed request** (contradictory 干支, `True` as an integer, a stray key, a boundary for the other scale) must be refused, because it would otherwise get a valid-looking `chart_id`. (Tasks 1 and 2)
5. **`20270115` typed as a date** must not be read as the year 20,270,115. (Task 4)

---

### Task 1: Hourly chart from Port facts

Builds the whole kernel, because an hourly chart is the smallest request that exercises it.

**Files:**
- Create: `pyproject.toml`, `.gitignore`, `src/taiyi/{__init__,chart,shi_jia,kernel,trace,tables}.py`
- Test: `tests/conftest.py`, `tests/test_golden.py`, `tests/test_board.py`, `tests/test_requests.py`

**Interfaces:**
- Consumes: nothing.
- Produces:
  - `chart.cast(request) -> Chart`, `chart.Chart`, as above
  - `kernel.board(ju: int, dun: str, trace: Trace) -> dict` — the `board` object without `zhu_men_ju_jiang_fa`
  - `shi_jia.derive(facts: dict, trace: Trace) -> dict` — every ChartState field except `chart_id`, `lineage_profile`, `boundary_params`, `scale`
  - `trace.Trace().step(rule_ref: str, formula: str, inputs: dict, output: dict, intermediates: dict | None = None) -> dict` — appends a step and returns `output`; `.steps: list[dict]`
  - `tables.CYCLES: dict`, `tables.SPIRITS: list[dict]` (ring order)
  - test helper `conftest.hourly(n: int, half: str, profile="jinjing_kaiyuan") -> Request` with `day = n // 12`, `branch = n % 12`, basis `named`. `n` 0–71 with each half gives 局 `n + 1`, so 144 calls reach every board through `cast`.

- [ ] **Step 1: Scaffold the project**

`pyproject.toml`: name `taiyi`, version `0.1.0`, `src` layout, hatchling with `packages = ["src/taiyi"]`, the dependencies from Global Constraints. `.gitignore`: `.venv/`, `__pycache__/`, `.pytest_cache/`.

`tables.py` finds the YAML at `Path(__file__).parents[2] / "tables"`. Mark it: `# shortcut: works from a repo checkout only, bundle tables/ into the wheel when publishing`.

Run: `uv sync`. Expected: exit 0.

- [ ] **Step 2: Write the failing golden test** in `tests/test_golden.py`

```python
VECTORS = [v for v in json.loads((ROOT / "tests/golden_vectors.json").read_text())["vectors"]
           if v["scale"] == "shi_jia"]          # Task 2 removes this filter

@pytest.mark.parametrize("v", VECTORS, ids=lambda v: v["vector_id"])
def test_golden(v):
    chart = cast({k: v[k] for k in ("lineage_profile", "boundary_params", "inputs")})
    assert chart.state["chart_id"] == v["chart_id"]
    for pointer, want in v["expected"].items():
        got = functools.reduce(lambda o, k: o[k], pointer[1:].split("/"), chart.state)
        if want.get("match") == "contains":
            assert set(want["value"]) <= set(got), pointer
        else:
            assert got == want["value"], pointer
    STATE_SCHEMA.validate(chart.state)
    TRACE_SCHEMA.validate(chart.trace)
    assert chart.trace["chart_id"] == chart.state["chart_id"]
```

`STATE_SCHEMA` and `TRACE_SCHEMA` are `Draft202012Validator`s over the two schema files.

- [ ] **Step 3: Write the failing board tests** in `tests/test_board.py`

Each test sweeps the 144 boards through `hourly(...)` unless noted.

| Test | Assertion |
|---|---|
| `test_matches_printed_table` | the row's `taiyi_palace`, `tianmu`, `zhu_suan`, `ke_mu` (= `shiji`), `ke_suan`, `jishen` in `ju_lookup_jinjing.yaml`, using `selected_*` where present, equal the board (INV-23) |
| `test_cycles` | `taiyi_palace` depends only on `(ju-1) % 24`, `tianmu` on `% 18`, `jishen` on `% 12` (INV-01) |
| `test_shiji_shift` | INV-03, with ring data read from the YAML |
| `test_counts_and_generals` | counts in 1..40; `da = c % 10 or c // 10`; `can = 3 * da % 10`; all in 1..9 (INV-02, 08, 09) |
| `test_flag_lists` | lists sorted and duplicate-free; palace-5 generals have `[]`; each `guan_x` has its mirror (INV-10); `qiu`, `dui`, `yan` equivalences (INV-11); `xie_*` placement (INV-13) |
| `test_si_guo_du_count` | true on exactly 36 boards (INV-18) |
| `test_hour_steps` | over all 720 `(day, branch)` pairs, wrapping at the end, `ju` advances by 1 mod 72 and `ji_shi_360` by 1 mod 360; day `d` and `d + 30` agree (INV-19) |
| `test_hour_gates` | each gate lasts 30 double-hours, repeats every 120, in the S5.1 order for each `dun` (INV-22) |
| `test_trace_accounts_for_state` | merging all step outputs in order reproduces every ChartState field except `chart_id`, `lineage_profile`, `boundary_params`, `scale` and `board.flags`; for each actor, the sorted union of its tokens in the K8.2, K8.3, K8.4 and K8.6 outputs equals `board.flags` |

- [ ] **Step 4: Write the failing rejection tests** in `tests/test_requests.py`

`test_rejects_bad_hourly_request`, parametrized; each change to a valid request must raise `ValueError`:

```python
[("facts", "day_sexagenary_index", 60), ("facts", "day_sexagenary_index", True),
 ("facts", "shi_branch_index", 12), ("facts", "shi_branch_index", 2.0),
 ("facts", "solar_half", "summer"), ("facts", "extra", 1),
 ("boundary_params", "xia_zhi_basis", "true"), ("boundary_params", "year_rollover", "dong_zhi"),
 ("inputs", "scale", "ri_jia"), ("request", "lineage_profile", "other"), ("request", "note", "x")]
```

Also `test_rejects_missing_key`: deleting any one key at any level raises `ValueError`, not `KeyError`. `test_cast_leaves_request_alone`: a deep copy taken before `cast` equals the request after it, and changing `chart.state["boundary_params"]` does not change the request.

- [ ] **Step 5: Run the tests to see them fail**

Run: `uv run pytest -q`. Expected: FAIL, `cast` cannot be imported.

- [ ] **Step 6: Implement `trace.py`**

`Trace.step` fills `step_id` (from 1), `provenance_ref` and `table_ref`. `provenance_ref` is `SRC-TZ-SDG-B` for K7.2 and `SRC-JJ-WS` for every other rule. `table_ref` is:

| Rules | `table_ref` |
|---|---|
| K2.1, K3.1, K4.1, N2.2, N4.1 | `TBL-KERNEL-CYCLES` |
| K5.1, K6.1, K6.2 | `TBL-SIXTEEN-SPIRITS` |
| all others | `null` (`men_ju_jinjing.yaml` has no `table_id`; the K12.1 formula names the file instead) |

- [ ] **Step 7: Implement `kernel.board`**

One step per clause, in this order: K2.1, K3.1, K4.1, K5.1, host count, guest count, K7.1, K7.2, K8.2, K8.3, K8.4, K8.6, K8.7, K8.8. A count step cites K6.2 when the eye stands on the Tai-Yi palace, else K6.1. Step outputs use ChartState field names. Flag steps output `{actor: [tokens]}`. The final merge and sort is K8.0, a structural clause with no source, so it gets no step.

Two traps: K8.2's `yan_zhu_*` tokens apply only when `shiji` is off the Tai-Yi palace, and generals in palace 5 are left out of every K8 test, including K8.7's `ke_da_jiang` = `ke_can_jiang`.

- [ ] **Step 8: Implement `shi_jia.derive`**

Steps S1.1, S2.1, S5.1, then `kernel.board`. No `zhu_men_ju_jiang_fa` (S3.1).

- [ ] **Step 9: Implement `chart.cast`**

Validate, hash, dispatch on `inputs.scale`, assemble. Key sets must match exactly at every level. Integers are checked with `type(x) is int`, so `True` and `2.0` fail. `nian_jia` raises `ValueError` until Task 2.

For the hash, use `json.dumps(obj, sort_keys=True, separators=(",", ":"), ensure_ascii=False)`. Comment it: `# equals RFC 8785 here: validated requests hold only integers and ASCII strings`. This reproduces all 220 stored ids.

- [ ] **Step 10: Run the tests**

Run: `uv run pytest -q`. Expected: PASS, including 151 golden vectors.

- [ ] **Step 11: Commit**

```bash
git add pyproject.toml uv.lock .gitignore src tests/conftest.py tests/test_*.py
git commit -m "feat: cast hourly charts from Port facts"
```

---

### Task 2: Annual chart from a named year

**Files:**
- Create: `src/taiyi/nian_jia.py`, `tests/test_annual.py`
- Modify: `src/taiyi/chart.py`, `kernel.py`, `tables.py`; `tests/conftest.py`, `tests/test_golden.py` (drop the filter), `tests/test_requests.py`

**Interfaces:**
- Consumes: `Trace.step`, `kernel.board`, `tables.CYCLES`.
- Produces:
  - `nian_jia.derive(facts: dict, lineage_profile: str, trace: Trace) -> dict`
  - `kernel.host_gates(tianmu: str, taiyi_palace: int, trace: Trace) -> bool` (K12.1)
  - `tables.HOST_GATES: dict[tuple[str, int], bool]`
  - test helper `conftest.annual(year: int, profile="jinjing_kaiyuan") -> Request`, basis `named_sui`, index `(year - 4) % 60`

- [ ] **Step 1: Write the failing tests**

Remove the `shi_jia` filter in `test_golden.py`. In `tests/test_annual.py`:

| Test | Assertion |
|---|---|
| `test_year_cycles` | for years −1000..2199: `ju(Y+1) == ju(Y) % 72 + 1`, `ju(Y+360) == ju(Y)`, `taisui == (Y - 4) % 60` (INV-04, 05) |
| `test_year_gate_steps` | for the same years, `ba_men_year(Y+30)` is the next gate in `gate_order` (INV-07) |
| `test_profiles_agree` | for 1900..2100, the two profiles' states are equal after dropping `chart_id`, `lineage_profile`, `ji_nian_native`, `ji_nian_notation`, `zhi_ti` and `board.zhu_men_ju_jiang_fa` (INV-06) |
| `test_zhi_ti` | under `jinjing_kaiyuan`, true exactly for (`kai_men`, 9) and (`sheng_men`, 7); absent under `tongzong_dade` (INV-17) |
| `test_host_gate_table` | 128 rows with 128 distinct (`tianmu`, `taiyi_palace`) keys (first half of INV-15) |
| `test_annual_trace_accounts_for_state` | the Task 1 trace check, for `annual(724)` under both profiles |

In `test_requests.py`, `test_rejects_bad_annual_request`; each raises `ValueError`:

```python
[("facts", "sui_sexagenary_index", 1),               # 724 is 甲子 = 0 (N2.1)
 ("facts", "sui_year_astronomical", 724.0), ("facts", "sui_year_astronomical", True),
 ("boundary_params", "year_rollover", "new_year"), ("boundary_params", "xia_zhi_basis", "named")]
```

Plus `test_rejects_year_before_epoch`: `annual(-1936557)` raises (E < 0); `annual(-1936556)` gives `ji_nian_native == 1`.

- [ ] **Step 2: Run them to see them fail**

Run: `uv run pytest -q tests/test_annual.py tests/test_golden.py tests/test_requests.py`. Expected: FAIL on the annual cases only.

- [ ] **Step 3: Implement `nian_jia.derive` and `kernel.host_gates`**

Steps N1.1, N1.2, N2.1, N2.2, N3.1, N3.2, N3.3, N4.1, then `kernel.board`. Under `jinjing_kaiyuan` add K12.1 (written into `board`) and N4.2. Under `tongzong_dade` leave both fields out. N1.1 outputs `{"E": E}`; the trace test ignores that key because it is not a ChartState field.

- [ ] **Step 4: Run the full suite**

Run: `uv run pytest -q`. Expected: PASS, including 220 golden vectors.

- [ ] **Step 5: Commit**

```bash
git add src tests
git commit -m "feat: cast annual charts"
```

---

### Task 3: Calendrical Port

**Files:**
- Create: `src/taiyi/port.py`, `tests/test_port.py`, `adr/ADR-0010-calculator-port.md`
- Modify: `src/taiyi/__init__.py`

**Interfaces:**
- Consumes: the request shape accepted by `cast`.
- Produces: `named_sui_request`, `annual_request`, `hourly_request`, as in External interface.

- [ ] **Step 1: Write the failing tests** in `tests/test_port.py`

```python
def facts(request): return request["inputs"]["calendrical_port"]
def at(text): return datetime.fromisoformat(text)
```

| Test | Assertion |
|---|---|
| `test_rollover_cases` | every case in `port_rollover_cases.json`, taken at `T12:00+08:00`, gives the expected year for each rollover; the default equals `dong_zhi` (INV-16) |
| `test_hourly_cases` | every case in `port_shi_cases.json` (`local_datetime + utc_offset`) gives the three expected facts for each basis; the default equals `ping_qi` (INV-20) |
| `test_lunar_new_year_dates` | noon (+08:00) on the date gives year Y, noon the day before gives Y − 1, for 1916-02-03, 1985-02-20, 2000-02-05, 2015-02-19, 2024-02-10, 2027-02-06, 2033-01-31, 2034-02-19 |
| `test_year_end_late_evening` | `2026-12-31T23:30+08:00` → day 16, branch 0 |
| `test_far_time_zone` | `2026-12-21T15:55-05:00` → day 5, branch 8, `after_dong_zhi` |
| `test_requires_utc_offset` | a naive `datetime` raises `ValueError` from both functions |
| `test_date_range` | 1899-12-31 and 2101-01-01 (noon, +08:00) raise `ValueError`; 1900-01-01 and 2100-12-31 work in both functions, under every rollover and basis |
| `test_port_rejects_named` | `annual_request(..., year_rollover="named_sui")` and `hourly_request(..., xia_zhi_basis="named")` raise `ValueError`: a dated instant has no named value |
| `test_named_sui` | −208 → index 28; 0 → 56; 724 → 0 |
| `test_requests_cast` | `cast` accepts the output of all three functions |

1916 pins the pre-1929 meridian. 2034 pins the leap-month rule: its first month is not the one holding 雨水.

- [ ] **Step 2: Run them to see them fail**

Run: `uv run pytest -q tests/test_port.py`. Expected: FAIL, `taiyi.port` not found.

- [ ] **Step 3: Implement the day and double-hour (S0.1)**

On the caller's own clock:

```python
day = ((when + timedelta(hours=1)).date().toordinal() + 1721425 + 49) % 60
branch = (when.hour + 1) // 2 % 12
```

- [ ] **Step 4: Implement solar half and year rollover (S2.2, N0.2)**

Compare in UTC; a boundary instant itself belongs to the new period. Find solar terms with `astronomy.SearchSunLongitude(degrees, start, limit_days)`: 冬至 270, 夏至 90, 立春 315. It returns `None` when the window misses, so start 冬至 at 1 December with a 40-day limit and 立春 at 20 January with a 40-day limit.

- `ping_qi`: the yin half starts at `d0 + (d1 - d0) / 2`, where `d0` and `d1` are the 冬至 on either side of the instant.
- `dong_zhi`: 歲 = the preceding 冬至's year + 1.

- [ ] **Step 5: Implement the date of 正月朔**

The signature does not determine this algorithm. This version was checked against `lunar_python` for 1900–2101:

```python
def _lunar_new_year(year: int) -> date:
    offset = timedelta(hours=7, minutes=45, seconds=40) if year < 1929 else timedelta(hours=8)
    def day(t): return (t.Utc() + offset).date()
    def new_moon(t): return astronomy.SearchMoonPhase(0, t, 40)
    def month_11(y):                      # the month holding 冬至
        solstice = astronomy.SearchSunLongitude(270, astronomy.Time.Make(y, 12, 1, 0, 0, 0), 40)
        t = new_moon(solstice.AddDays(-32))
        while day(following := new_moon(t.AddDays(1))) <= day(solstice):
            t = following
        return t
    months = [month_11(year - 1)]
    for _ in range(3):
        months.append(new_moon(months[-1].AddDays(1)))
    if round((month_11(year).ut - months[0].ut) / 29.530588) == 13:   # leap year: is month 11 or 12 doubled?
        terms = [day(astronomy.SearchSunLongitude(d, months[0], 100)) for d in (300, 330)]
        if any(not any(day(months[i]) <= t < day(months[i + 1]) for t in terms) for i in (1, 2)):
            return day(months[3])
    return day(months[2])
```

- [ ] **Step 6: Run the port tests**

Run: `uv run pytest -q tests/test_port.py`. Expected: PASS.

- [ ] **Step 7: Write `adr/ADR-0010-calculator-port.md`**

Use the headings of ADR-0006 (Status, Context, Decision, Why, Consequences) and record the four items under "Decisions the spec leaves open".

- [ ] **Step 8: Commit**

```bash
git add src tests/test_port.py adr/ADR-0010-calculator-port.md
git commit -m "feat: resolve dated instants through the Calendrical Port"
```

---

### Task 4: Command line and docs

**Files:**
- Create: `src/taiyi/cli.py`, `tests/test_cli.py`
- Modify: `pyproject.toml` (`[project.scripts] taiyi = "taiyi.cli:main"`), `README.md`, `PLAYBOOK.md`

**Interfaces:**
- Consumes: `cast` and the three request functions.
- Produces: `cli.main(argv: list[str] | None = None) -> int`

```
taiyi annual 724                                             # named year; 0 = 1 BCE, -208 = 209 BCE
taiyi annual 2027-01-15T12:00+08:00 [--rollover dong_zhi|li_chun|lunar_new_year]
taiyi hourly 2026-08-14T04:00+08:00 [--basis ping_qi|ding_qi]
     both take [--profile jinjing_kaiyuan|tongzong_dade] [--trace]
```

- [ ] **Step 1: Write the failing tests** in `tests/test_cli.py`, calling `main([...])` with `capsys`

| Test | Assertion |
|---|---|
| `test_named_year` | `annual 724` exits 0; stdout is JSON with `ju` 49 and `chart_id` `sha256:7ac8011125cda850999e3070308222e3ff632f3ebe75bfc52be6ecc27e764200` |
| `test_bce_year` | `annual -208` exits 0 with `taisui` 28 |
| `test_dated_annual` | `annual 2027-01-15T12:00+08:00` gives `taisui` 43; with `--rollover li_chun`, 42 |
| `test_hourly` | `hourly 2026-08-14T04:00+08:00` gives `ju` 27 and `dun` `yin_dun` |
| `test_basis` | `hourly 2026-06-21T20:00+08:00` gives `yang_dun`; with `--basis ding_qi`, `yin_dun` |
| `test_trace` | `--trace` prints an object with exactly the keys `chart_state` and `derivation_trace` |
| `test_errors` | `annual 20270115`, `annual 2027-01-15`, `annual 724 --rollover li_chun`, `annual soon` and `hourly 2026-08-14T04:00` each return 2, print nothing to stdout, and print one line starting `taiyi: ` to stderr |

- [ ] **Step 2: Run them to see them fail**

Run: `uv run pytest -q tests/test_cli.py`. Expected: FAIL, `taiyi.cli` not found.

- [ ] **Step 3: Implement `main`**

An argument matching `-?\d{1,4}` is a named year; anything else goes to `datetime.fromisoformat`. `--rollover` defaults to `None`, so using it with a named year can be refused. Print with `json.dumps(..., indent=2)`. Catch only `ValueError`.

- [ ] **Step 4: Run the CLI tests, then the full suite once**

Run: `uv run pytest -q tests/test_cli.py && uv run pytest -q`. Expected: PASS.

- [ ] **Step 5: Update the docs**

- `README.md`: what the tool does, `uv sync`, the usage block above, and three warnings: annual charts turn over at the winter solstice by default; hourly charts take the clock as given, not local solar time; 統宗-only judgments are not emitted (link `DELTA_FROM_TRADITION.md`).
- `PLAYBOOK.md`: under Contents, add a "Calculator" section linking `src/taiyi/` and ADR-0010.

- [ ] **Step 6: Commit**

```bash
git add pyproject.toml uv.lock src tests/test_cli.py README.md PLAYBOOK.md
git commit -m "feat: add the taiyi command"
```

---

## Not in this plan

- A graphical or web view, month and day charts, prose readings: excluded in `RUN_STATE.yaml`.
- The 統宗 annex rules and conversion of a clock time to local solar time.
- A command for hourly charts whose polarity a book names (`xia_zhi_basis = named`): `cast` accepts them, the CLI does not.
- INV-24 and the second half of INV-15. They check the frozen data files against themselves, not the calculator.

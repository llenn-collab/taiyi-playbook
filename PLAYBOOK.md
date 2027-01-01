# Tai-Yi Playbook — Master Index

Baseline justification, lineage map, and pointers to every project artifact. To use the calculator, start at [README.md](README.md).

## Contents

- [docs/STATUS.md](docs/STATUS.md) — the state of every feature, in plain words
- [docs/DICTIONARY.md](docs/DICTIONARY.md) — what each output means in the books' own words; a document, not part of the engine (ADR-0018)
- [COVERAGE.md](COVERAGE.md) — what each part of each chart rests on
- [RUN_STATE.yaml](RUN_STATE.yaml) — lockfile state machine (read first every run)
- [GAP_REGISTER.md](GAP_REGISTER.md) — tracked gaps, ambiguities, severities & statuses
- [RUN_LOG.md](RUN_LOG.md) — append-only audit trail of every run + memos
- [glossary.yaml](glossary.yaml) — bilingual glossary (Trad. Chinese + Pinyin + EN ID)
- [sources/registry.yaml](sources/registry.yaml) — source metadata, tier, URL, confidence & status
- [sources/drop_in/](sources/drop_in/) — landing folder for human-unblocked files
- [sources/primary_examples_inventory.yaml](sources/primary_examples_inventory.yaml) — candidate primary-text worked examples (basis of `min_primary_vectors`)
- [sources/transcriptions/](sources/transcriptions/) — verbatim witness excerpts captured per run (OCR-grade, hashed in the registry)
- [adr/](adr/) — immutable Architecture Decision Records (base witnesses, lineage profiles, waivers)

## Calculator

- [src/taiyi/](src/taiyi/) — Python library (`cast`, Calendrical Port, `taiyi` CLI)
- [adr/ADR-0010-calculator-port.md](adr/ADR-0010-calculator-port.md) — Port decisions

## Specs

- [specs/core_kernel.md](specs/core_kernel.md) — shared Tai-Yi mechanics (ring, Suan, generals, flags)
- [specs/adapters/nian_jia.md](specs/adapters/nian_jia.md) — annual epoch, Ju, polarity & defaults
- [specs/adapters/shi_jia.md](specs/adapters/shi_jia.md) — hourly epoch, Ju, polarity & defaults
- [specs/adapters/yue_jia.md](specs/adapters/yue_jia.md) — month count, Ju, leap months (統宗)
- [specs/adapters/ri_jia.md](specs/adapters/ri_jia.md) — the two day counts, Ju, polarity
- [specs/adapters/ming_fa.md](specs/adapters/ming_fa.md) — birth charts: numbers, palaces, stars, limits, hexagrams (統宗)
- [DOMAINS.md](DOMAINS.md) — every use the books teach, against the output
- [specs/annex_tongzong.md](specs/annex_tongzong.md) — retired; its clauses are back in the contract (ADR-0011)

## Contracts

- [specs/schemas/chart_state.schema.json](specs/schemas/chart_state.schema.json) — pure ChartState output contract
- [specs/schemas/derivation_trace.schema.json](specs/schemas/derivation_trace.schema.json) — separate DerivationTrace audit contract
- [tests/golden_vectors.json](tests/golden_vectors.json) — historical worked examples + 1900–2100 edge cases

## Tables

- [tables/](tables/) — language-agnostic JSON/YAML lookup tables
  - [tables/ju_lookup_jinjing.yaml](tables/ju_lookup_jinjing.yaml) — 72 陽局 + 72 陰局 rows (太乙宮, 天目, 主算, 客目, 客算, 計神) — `core_kernel`, both scales
  - [tables/sixteen_spirits.yaml](tables/sixteen_spirits.yaml) — 十六神 ring order, positions, palace numbers — `core_kernel`
  - [tables/palaces.yaml](tables/palaces.yaml) — 九宮 geometry, travel orders, palace classes — `core_kernel`
  - [tables/kernel_cycles.yaml](tables/kernel_cycles.yaml) — 太乙 travel order, 18-step 天目 cycles, 計神 starts, branch and gate orders — `core_kernel`, `nian_jia`
  - [tables/men_ju_jinjing.yaml](tables/men_ju_jinjing.yaml) — 金鏡's printed 門具將發 table — `core_kernel` K12
  - [tables/spirit_cycles.yaml](tables/spirit_cycles.yaml) — courses and epochs of the spirits outside the board — `nian_jia` N7, `core_kernel` K14
  - [tables/ming_fa.yaml](tables/ming_fa.yaml) — courses, lodgings, element numbers and 六十四卦 — `ming_fa`
  - [tables/apparatus_criticus.yaml](tables/apparatus_criticus.yaml) — every witness disagreement, never blended

## Baseline Justification & Lineage Map

Locked in RUN-0001 (see `adr/`):

- **Base witness, both scales:** 太乙金鏡式經 (唐 王希明), 文淵閣四庫全書本, 開元 layer — `SRC-JJ-WS` ([ADR-0001](adr/ADR-0001-base-witness-nian-jia.md), [ADR-0002](adr/ADR-0002-base-witness-shi-jia.md)).
- **Lineage profiles** ([ADR-0003](adr/ADR-0003-lineage-profiles-and-apparatus.md)): `jinjing_kaiyuan` and `tongzong_dade` (the default since [ADR-0015](adr/ADR-0015-tongzong-default.md); 太乙統宗寶鑑, 元 曉山老人, epoch anchored at 大德七年癸卯 = 10,155,219; the 金鏡 卷七 景祐 interpolation belongs here).

```
王希明 太乙金鏡式經 (開元, 724)  ──►  景祐 interpolation in 金鏡 卷七 (1034)
            │                                   │ same epoch offset
            └──── "推擴之" (四庫總目) ────►  曉山老人 太乙統宗寶鑑 (大德七年, 1303)
```

### Routing manifest (read only the slices for the active gap cluster)

| Gap cluster | Read |
|---|---|
| 局 table / kernel geometry (GAP-003, 007; GAP-004, 010 closed) | `specs/core_kernel.md`, `tables/kernel_cycles.yaml`, `tables/ju_lookup_jinjing.yaml`, `tables/sixteen_spirits.yaml`, `tables/palaces.yaml`, `sources/transcriptions/jinjing_wikisource_excerpts.md` §卷二–三 |
| 積年 / epoch / boundary (GAP-005, 013; GAP-002 closed) | `specs/adapters/nian_jia.md`, `tables/apparatus_criticus.yaml` APP-002/005, transcriptions §卷一/卷五/卷七, 統宗 §卷一 |
| 時計 adapter (GAP-001, 006; ADR-0007) | `specs/adapters/shi_jia.md`, `tests/port_shi_cases.json`, transcriptions §卷一 時計 and 推太公考時法, 統宗 §卷一 求時計…, APP-017 |
| Month charts (GAP-021, 023, ADR-0012) | `specs/adapters/yue_jia.md`, `sources/transcriptions/tongzong_ia_passages.md` |
| Day charts (GAP-019, ADR-0012, ADR-0014) | `specs/adapters/ri_jia.md`, APP-020/021/026, `sources/transcriptions/tongzong_ia_passages.md`, `sources/transcriptions/jinjing_kanripo_day_rules.md` |
| Spirits outside the board (GAP-024, 025, ADR-0013) | `specs/adapters/nian_jia.md` N7, `specs/core_kernel.md` K14, `tables/spirit_cycles.yaml`, APP-022 to 025, `tests/test_spirits.py` |
| Birth charts (GAP-027, 028, 031, ADR-0017) | `specs/adapters/ming_fa.md`, `tables/ming_fa.yaml`, APP-027 to 029, `sources/transcriptions/ming_fa_passages.md`, `tests/test_ming_fa.py` |
| Meanings | `docs/DICTIONARY.md`, ADR-0018, `tests/test_docs.py` |
| Uses not built (GAP-029, 030) | `DOMAINS.md`, 統宗 卷八–十, 卷十三–十六 |
| Flags (GAP-009) | `specs/core_kernel.md` K8 (K8.6 提挾), transcriptions §卷三 flag definitions, §三門五將立成勝敗鈐, 統宗 §卷四, `sources/transcriptions/taiyi_mishu_wikisource_excerpts.md`, APP-008/009/011 |
| Year boundary (N0.2, N0.4, ADR-0006) | `specs/adapters/nian_jia.md` N0, `tests/port_rollover_cases.json` |
| 四郭固 (K8.7), 四郭杜 (K8.8), 執提 (N4.2/N4.3) | `specs/core_kernel.md` K8.7, `specs/adapters/nian_jia.md` N4, APP-013/014 |
| 門具將發 (K12 jinjing_kaiyuan; K13 tongzong_dade) | `specs/core_kernel.md` K12, K13, `tables/men_ju_jinjing.yaml`, APP-012/018, 統宗 §卷之二 八門所主術 and §卷四 |
| What the draft gives up | `DELTA_FROM_TRADITION.md` |
| Outside check (oracle) | `tests/oracle/README.md`, `tests/oracle/kintaiyi_0.2.3_runs.json`, `tests/oracle/kintaiyi_0.2.3_hourly_run13.json`, `tests/oracle/kintaiyi_0.2.3_month_day_run19.json`, `tests/oracle/kintaiyi_0.2.3_spirits_run20.json`, APP-015/016/017 |
| 定算 (K11, ADR-0005/0011) | `specs/core_kernel.md` K11, `sources/transcriptions/tongzong_b_shidianguji_excerpts.md` §卷之二 第九 |
| Count classes, 和/不和, 三才 (GAP-022, ADR-0004/0011) | `specs/core_kernel.md` K9, [ADR-0004](adr/ADR-0004-count-classes-and-he.md), APP-010, 統宗 §卷三, 金鏡 §卷二 推隂陽和不和, 秘書 §主客算 and §七十二局賦 |
| Scope (GAP-011, 012) | ADR-0001 consequences, 統宗 §卷六 |

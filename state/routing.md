# Routing: what to read for a gap

Read only the row for the active gap cluster. Paths are from the repo root.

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
| Uses not built (GAP-029, 030) | `docs/DOMAINS.md`, 統宗 卷八–十, 卷十三–十六 |
| Flags (GAP-009) | `specs/core_kernel.md` K8 (K8.6 提挾), transcriptions §卷三 flag definitions, §三門五將立成勝敗鈐, 統宗 §卷四, `sources/transcriptions/taiyi_mishu_wikisource_excerpts.md`, APP-008/009/011 |
| Year boundary (N0.2, N0.4, ADR-0006) | `specs/adapters/nian_jia.md` N0, `tests/port_rollover_cases.json` |
| 四郭固 (K8.7), 四郭杜 (K8.8), 執提 (N4.2/N4.3) | `specs/core_kernel.md` K8.7, `specs/adapters/nian_jia.md` N4, APP-013/014 |
| 門具將發 (K12 jinjing_kaiyuan; K13 tongzong_dade) | `specs/core_kernel.md` K12, K13, `tables/men_ju_jinjing.yaml`, APP-012/018, 統宗 §卷之二 八門所主術 and §卷四 |
| What the draft gives up | `docs/DELTA_FROM_TRADITION.md` |
| Outside check (oracle) | `tests/oracle/README.md`, `tests/oracle/kintaiyi_0.2.3_runs.json`, `tests/oracle/kintaiyi_0.2.3_hourly_run13.json`, `tests/oracle/kintaiyi_0.2.3_month_day_run19.json`, `tests/oracle/kintaiyi_0.2.3_spirits_run20.json`, APP-015/016/017 |
| 定算 (K11, ADR-0005/0011) | `specs/core_kernel.md` K11, `sources/transcriptions/tongzong_b_shidianguji_excerpts.md` §卷之二 第九 |
| Count classes, 和/不和, 三才 (GAP-022, ADR-0004/0011) | `specs/core_kernel.md` K9, [ADR-0004](../adr/ADR-0004-count-classes-and-he.md), APP-010, 統宗 §卷三, 金鏡 §卷二 推隂陽和不和, 秘書 §主客算 and §七十二局賦 |
| Scope (GAP-011, 012) | ADR-0001 consequences, 統宗 §卷六 |

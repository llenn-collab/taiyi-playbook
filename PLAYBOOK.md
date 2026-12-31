# Tai-Yi Playbook — Master Index

Baseline justification, lineage map, and pointers to every project artifact.

## Contents

- [RUN_STATE.yaml](RUN_STATE.yaml) — lockfile state machine (read first every run)
- [GAP_REGISTER.md](GAP_REGISTER.md) — tracked gaps, ambiguities, severities & statuses
- [RUN_LOG.md](RUN_LOG.md) — append-only audit trail of every run + memos
- [glossary.yaml](glossary.yaml) — bilingual glossary (Trad. Chinese + Pinyin + EN ID)
- [sources/registry.yaml](sources/registry.yaml) — source metadata, tier, URL, confidence & status
- [sources/drop_in/](sources/drop_in/) — landing folder for human-unblocked files

## Specs

- [specs/core_kernel.md](specs/core_kernel.md) — shared Tai-Yi mechanics (ring, Suan, generals, flags)
- [specs/adapters/nian_jia.md](specs/adapters/nian_jia.md) — annual epoch, Ju, polarity & defaults
- [specs/adapters/shi_jia.md](specs/adapters/shi_jia.md) — hourly epoch, Ju, polarity & defaults

## Contracts

- [specs/schemas/chart_state.schema.json](specs/schemas/chart_state.schema.json) — pure ChartState output contract
- [specs/schemas/derivation_trace.schema.json](specs/schemas/derivation_trace.schema.json) — separate DerivationTrace audit contract
- [tests/golden_vectors.json](tests/golden_vectors.json) — historical worked examples + 1900–2100 edge cases

## Tables

- [tables/](tables/) — language-agnostic JSON/YAML lookup tables

## Baseline Justification & Lineage Map

_Pending Run 1._

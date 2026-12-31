# ADR-0005: 定算 (fixed-reckoning eye and generals) is specified for `tongzong_dade` only

- Status: ACCEPTED (RUN-0009, 2026-12-31). Immutable; changes need a new ADR.
- Decision owner: Tanish ("統宗 profile only", 2026-12-31 09:52 UTC), answering the scope question raised in RUN-0008.
- Gap: GAP-012.

## Context
The mission asks for 定算 in the kernel. The base witness (金鏡) has none: 統宗 卷六 says of the 客定計目大將 "本經元無，
起自太乙 … 附於客計之後". 統宗 卷之二 (明太乙運式之法, 第九) gives the method.

## Decision
1. K11 (定計目, 定算, 定大將, 定參將) is normative under `lineage_profile = tongzong_dade` only. Under `jinjing_kaiyuan`
   the four fields are absent (schema `allOf` enforces both directions).
2. The 定計目 is found the way K5 finds 始擊: the reckoning's 合神 is placed on the reckoning's own branch, and the spirit
   under 文昌 is the 定計目. Its count and generals follow K6 and K7 unchanged.
3. For nian_jia the reckoning branch is the year branch (N5.2). The shi_jia adapter will supply the hour branch when the
   shi_jia rules are written.

## Consequences
- INV-06 (profile equivalence 1900–2100) excludes the four 定算 fields; INV-14 checks their presence and placement.
- No dated example states a 定計目 or 定算, so the clauses rest on the method text alone (PROVISIONAL), and the vectors
  carry them as hand derivations.

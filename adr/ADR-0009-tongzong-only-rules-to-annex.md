# ADR-0009: The 統宗-only rules move to an informative annex

- Status: ACCEPTED (RUN-0018, 2026-12-31). Immutable; changes need a new ADR.
- Decided by: Tanish, 2026-12-31 13:18 UTC, "Move them to an annex", choosing between this and supplying a 統宗 scan.
- Supersedes: ADR-0008 D1 (keep them normative at transcription grade). Changes the normative effect of ADR-0004 (count
  classes) and ADR-0005 (定算), which stay as the record of how those rules were chosen.
- Gaps: GAP-014 closed; BLK-003 cleared by this decision instead of by a drop-in file.

## Context
After RUN-0017, 33 of 49 normative clauses and all tables rest on 金鏡 passages read on the page images. Eight clauses rest
only on 太乙統宗寶鑑 OCR text with no page images online: K9.1, K9.2 (count classes, 和), K11.0–K11.2 (定算), K13.1, K13.2
(統宗 門具/將發), N4.3 (統宗 執提) and N5.2 (定算 input). The exit gate (mission Section 7, items 2 and 3) does not allow an
output-affecting PROVISIONAL rule, so the playbook could not complete with them in the contract.

## Decision
The eight clauses move to `specs/annex_tongzong.md`, marked INFORMATIVE, with their text unchanged. ChartState drops the
fields they produced: `zhu_suan_class`, `ke_suan_class`, `zhu_suan_he`, `ke_suan_he`, `ding_ji_mu`, `ding_suan`,
`ding_da_jiang`, `ding_can_jiang`, `tai_yi_men_ju`, `zhu_men_ju`, `ke_men_ju`, `jiang_fa`, and `zhi_ti` under
`tongzong_dade`. The 265 expectations on those fields leave `tests/golden_vectors.json`; INV-12, INV-14 and INV-21 leave
the suite and INV-06 and INV-17 are restated. The scratch verifier still checks the annex rules and the removed expectations.

## Consequences
- A conforming engine no longer has to output 和/不和 classes, 定算 (主/客/定算 named in the mission's kernel list), the 統宗
  門具/將發 verdicts, or 執提 under the 統宗 profile. Under `jinjing_kaiyuan` the 金鏡 門具將發 table (K12) and 執提 (N4.2) stay.
- The `tongzong_dade` profile keeps its own year count (N1.1) and otherwise yields the same chart as `jinjing_kaiyuan`.
- A later edition can restore any annex clause once a scan of its 統宗 passage is read (capture list in BLK-003, RUN_LOG).

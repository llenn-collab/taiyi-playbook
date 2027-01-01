# ADR-0011: The 統宗-only rules return to the contract

- Status: ACCEPTED (RUN-0019, 2027-01-01). Immutable; changes need a new ADR.
- Asked for by: Tanish, 2027-01-01 08:26 UTC, who wants 和/不和 and 定算 brought to 100%.
- Supersedes: ADR-0009. ADR-0004 and ADR-0005 apply again. ADR-0008 D3 is superseded for hourly 合神 and 門具 only.

## Context
ADR-0009 moved eight clauses to an annex because 統宗 existed online only as OCR, and said a clause could return once a scan
of its passage was read. All ten volumes of a Peking University Library copy turned out to be on the Internet Archive as page
images (SRC-TZ-IA). Every passage behind the eight clauses was read there and matches the transcription.

## Decision
- K9.1, K9.2, K11.0–K11.2, K13.1, K13.2, N4.3 and N5.2 are NORMATIVE again, sourced to the page images.
- New from the same pages: 三才 (K9.3) and 張良's positional 和 (K9.4).
- K11 and K13 apply to hourly charts under `tongzong_dade`: 統宗 says 歲月日時 for 定算 and 歲月日時計同 for 門具.
- Hourly `heshen` follows each profile's own book: the day branch under 金鏡 (S6.1), the hour branch under 統宗 (S6.2).
- The 265 expectations removed in RUN-0018 return unchanged.

## Consequences
- 和 is output twice. `*_suan_he` uses the printed number lists; `*_suan_he_gong` uses the positional test. They disagree
  often, and no single rule reproduces every 和 the books print (APP-010).
- 定算 rests on a verified rule, but no book prints a worked 定算.
- Hourly 門具 is absent under `jinjing_kaiyuan`: 金鏡 gives the gate-laying but no full test.
- Annual and hourly `chart_id` values do not change. The id hashes inputs, not outputs.

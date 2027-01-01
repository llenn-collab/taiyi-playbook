# ADR-0008: Closing scope decisions (統宗-only clauses, hourly examples, Tier-1 exclusions)

- Status: ACCEPTED (RUN-0017, 2026-12-31). Immutable; changes need a new ADR.
- Decided by: Tanish, 2026-12-31 13:12 UTC, "Yes to all", answering three questions put after RUN-0016.
- Gaps: GAP-001, GAP-006, GAP-011 (closed); GAP-014 (stays open, see D1).

## D1. 統宗-only clauses stay at transcription grade
K9.1, K9.2, K11.1, K11.2, K13.1, K13.2, N4.3 and N5.2 rest on 太乙統宗寶鑑 text that exists online only as OCR (識典古籍
CADAL02055529 and CADAL02094393), with no page images; the supplied manuscript scan (SRC-TZ-MS-CNTS) holds other juan.
They stay PROVISIONAL and normative as written.

Consequence: the exit gate (mission Section 7, items 2 and 3) requires zero output-affecting PROVISIONAL rules and zero open
CORE_STRUCTURAL gaps. These eight clauses keep GAP-014 open, so the gate cannot pass while they stay normative. Section 4
then puts the run in PAUSED_NEEDS_SOURCE with an Unblocking Card (BLK-003). Two ways out: a scan of the 統宗 passages is
dropped in, or a later decision moves these eight clauses out of the normative Tier-1 contract.

## D2. Hourly primary examples
`min_primary_vectors.shi_jia = 0` (user override, RUN-0003) stands. The 13 hourly charts printed by 金鏡 卷一 (the 推太公考時法
worked example and the 直使法 紀 starts), each anchored by day, double-hour and polarity but not by year, are accepted as the
hourly primary examples. No year-dated hourly example exists in the open witnesses. GAP-001 closes.

## D3. Left out of Tier 1
- A mean-冬至 option for the hourly count: the Port supplies true 冬至 instants (ADR-0007). 金鏡's own 時計 constant prints 闕
  on the page itself (Page 868), so the mean computation cannot be rebuilt from the base witness.
- Hourly 合神 and hourly 門具 (直使門 laid on Tai-Yi and the generals): no rule text beyond one example; 金鏡 also prints 闕 in
  推夏至加時所直門法 (Page 875).
- (Superseded by ADR-0013, RUN-0020.) The annual variant 太乙 (五福, 君基, 臣基, 民基, 大遊, 小遊, 四神, 天乙, 地乙, 直符, 十精 …): not named by the mission.
GAP-006 and GAP-011 close. These items are listed in DELTA_FROM_TRADITION.md as left out.

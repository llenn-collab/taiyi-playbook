# Run Log

Append-only audit trail of every run and deviation memo.

| Run | Date | Status | Summary |
|-----|------|--------|---------|
| RUN-0001 | 2026-12-31 | ACTIVE → PAUSED_NEEDS_SOURCE | Bootstrap. Surveyed 太乙金鏡式經 (卷1–5, 7) and 太乙統宗寶鑑 (卷1, 6); locked ADR-0001/0002/0003; transcribed 72+72 局 tables, 16-spirit ring, palace geometry; seeded glossary (138 terms), registry, apparatus (5 entries), gap register (15 gaps); proposed min_primary_vectors nian_jia 8 / shi_jia 3; paused on BLK-001 (shi_jia floor). |
| RUN-0002 | 2026-12-31 | PAUSED_NEEDS_SOURCE → ACTIVE → PAUSED_NEEDS_SOURCE | Resume predicate passed for BLK-001 (25.9 MB PDF + CLEARED); ingested and surveyed the 136-page manuscript; it holds 十精 and 太乙命法 material, no dated 時計 example and no palace-number 陰局 table; shi_jia floor still 0/3; paused on BLK-002. |
| RUN-0003 | 2026-12-31 | PAUSED_NEEDS_SOURCE → ACTIVE | BLK-002 cleared by user override `min_primary_vectors.shi_jia = 0`. Clusters: kernel 局→board (K0–K6) and annual epoch (N0–N5). 21 cited NORMATIVE clauses, 2 strict schemas, 47 nian_jia vectors (43 primary-text) and 7 invariants, all passing; 47/47 chart_ids verified; glossary lint clean. GAP-002 closed. Exit gate not met. |
| RUN-0004 | 2026-12-31 | ACTIVE → ACTIVE | Clusters: scan check of the disputed 局 rows (GAP-003/004/014) and generals (GAP-010). All 12 disputed rows print as transcribed on the 文淵閣 page images (witness errors, not OCR); 陰27 → 29, 陽39 → 35, 陽50 → 16 selected; 陽41 reads 戌. Kernel K7.1/K7.2 written; 12 dated vectors from 統宗 卷四. 59/59 vectors, 9/9 invariants pass; lint clean. GAP-004, GAP-010 closed; GAP-017, 018 opened. Exit gate not met. |
| RUN-0005 | 2026-12-31 | ACTIVE → PAUSED_NEEDS_WAIVER | Clusters: positional flags (GAP-009) and count classes (GAP-017). Kernel K8 written (掩 擊 迫 囚 關 格 對), matching 21 of 22 dated 統宗 examples; 10 new dated vectors, 22 vectors assert flags; 69/69 vectors, 11/11 invariants. New witness 太乙秘書 settles 7 more disputed 陰局 rows. 和/不和: 5 rules falsified (best 15/24) → DEV-001. |
| RUN-0006 | 2026-12-31 | PAUSED_NEEDS_WAIVER → ACTIVE → PAUSED_NEEDS_WAIVER | DEV-001 resolved AUTHORIZE_SOURCING. Read 統宗 卷三 and the 金鏡 卷二 page image: one shared set of count classes (金鏡 has a 33/36 slip). As the 和 verdict it fits 10 of 13 senior verdicts, 13 of 25 overall. New memo DEV-002 asks whether to adopt it. No spec change. |
| RUN-0007 | 2026-12-31 | PAUSED_NEEDS_WAIVER → ACTIVE | DEV-002 resolved SWITCH_LINEAGE ("Adopt the count lists"). ADR-0004; core_kernel.md K9.1 (12 count classes) and K9.2 (和 = 上/次/下和); schema fields; 74 new expectations on 37 sides of 24 vectors (7 from printed labels); INV-12. GAP-017 closed by ADR. 69/69 vectors, 12/12 invariants. |
| RUN-0008 | 2026-12-31 | ACTIVE → ACTIVE | K8.6 提挾/挾閉 from 金鏡 卷三 (李淳风); reproduces all 3 printed 挾 instances; INV-13. 金鏡 三門五將立成鈐 transcribed for 門具將發; OCR order unreliable, page images next. 定算 scope put to the user. 69/69 vectors, 13/13 invariants. |
| RUN-0009 | 2026-12-31 | ACTIVE → ACTIVE | 定算 scoped to tongzong_dade by the user (ADR-0005); K11 from 統宗 卷之二 第九, N5.2, schema allOf, 172 hand-derived expectations on 43 vectors, INV-14. 門具將發: Page 884 image read; candidate rule fits 109/120 cells; 統宗 gate definition recorded (APP-012). GAP-012 closed. 69/69 vectors, 14/14 invariants. |
| RUN-0010 | 2026-12-31 | ACTIVE → ACTIVE | 門具將發 table copied from Pages 884–886 (128 cells) and made normative for jinjing_kaiyuan (K12); 26 vectors assert it; INV-15. DELTA_FROM_TRADITION.md written at the user's request. 四郭固/四郭杜/執提 not reached. 69/69 vectors, 15/15 invariants. |
| RUN-0011 | 2026-12-31 | ACTIVE → ACTIVE | Year boundary: N0.2 defines all three, N0.4 default dong_zhi (ADR-0006), port cases + INV-16; GAP-005 closed. 四郭固 K8.7 (2 examples); 執提 N4.2/N4.3 per profile (APP-014), INV-17. 四郭杜 not written (APP-013). 69/69 vectors, 17/17 invariants. |
| RUN-0012 | 2026-12-31 | ACTIVE → ACTIVE (part 1) | Solstice default kept by the user. 四郭杜 K8.8 on a wider reading fitting all 3 dated examples (APP-013); INV-18. Oracle search: kintaiyi (MIT, Python) is the only open calculator found; running it waits on the user's yes to download it. 69/69 vectors, 18/18 invariants. |
| RUN-0012 (part 2) | 2026-12-31 | ACTIVE → ACTIVE | kintaiyi 0.2.3 run on the user's yes: 786/820 (96%) agreement on book-anchored fields of the vector charts; 144 boards checked; 34 disagreements traced to 5 oracle defects, each contradicted by the books; year-boundary variant (lunar new year) and count-1 general logged as hypotheses (APP-015/016). GAP-015 closed. No spec change; 0 oracle-only vectors. |
| RUN-0013 | 2026-12-31 | ACTIVE → ACTIVE | Hourly (時計) rules written: Port facts, 積時/紀/元/局, polarity with 平氣 夏至 default (shi_jia.md S0–S3, ADR-0007). 金鏡 worked example (庚申日 寅時 陰遁二十七局) reproduced in every printed value; V-SJ-0001–0005 added; coverage 43/43; INV-19/20. kintaiyi cross-check: 統宗-mode 局 382/382; its 金鏡-mode count and early polarity switch contradicted by the books. APP-017. |
| RUN-0014 | 2026-12-31 | ACTIVE → ACTIVE | 統宗 門具/將發 written (K13; all 4 printed 發 and 4 printed 杜 reproduced; APP-018). Hourly duty gate written (S5.1, 金鏡 推八門用法). 金鏡 直使法 紀 starts give 12 more hourly book charts (V-SJ-0006–0017), all reproduced; GAP-007 and GAP-009 closed. 86/86 vectors, 22/22 invariants. Remaining work estimated at 3 runs (RUN_STATE remaining_to_exit). |
| RUN-0015 | 2026-12-31 | ACTIVE → ACTIVE | All 144 局-table rows read on the 文淵閣 page images (Pages 886–890): 144/144 match the transcription. Same-eye, same-palace cross-check: each of the 12 disputed cells contradicts another printed cell that gives the rule value; 陰70 settled at 32 by 陽26 (GAP-003 closed). V-SJ-0018, INV-23. 87/87 vectors, 23/23 invariants. |
| RUN-0016 | 2026-12-31 | ACTIVE → ACTIVE | Every 金鏡 passage behind a clause read on the page images (18 pages) and matched; 27 clauses VERIFIED_PRIMARY (was 2), 9 rest on 統宗 OCR alone. V-SJ-0019–0151 assert all 144 局 rows; GAP-016 closed; INV-24. 220/220 vectors, 24/24 invariants. |
| RUN-0017 | 2026-12-31 | ACTIVE → PAUSED_NEEDS_SOURCE | Your three scope decisions recorded (ADR-0008); GAP-001, 006, 011 closed. 6 more clauses and 3 tables verified on the 金鏡 page images (Page 908 added): 33 of 49 clauses and all 5 tables VERIFIED_PRIMARY. Exit gate fails only on the 8 統宗-only clauses kept at transcription grade (items 2, 3), so BLK-003. 220/220 vectors, 24/24 invariants. |
| RUN-0018 | 2026-12-31 | PAUSED_NEEDS_SOURCE → COMPLETE | BLK-003 cleared by your decision ("Move them to an annex", ADR-0009): the 8 統宗-only clauses moved to specs/annex_tongzong.md (INFORMATIVE) and their fields left ChartState. 40 normative clauses, 33 VERIFIED_PRIMARY + 7 structural; all 5 tables VERIFIED_PRIMARY. Exit gate 9/9. 220/220 vectors, 21/21 invariants. |
| RUN-0019 | 2027-01-01 | COMPLETE → ACTIVE | 統宗 page images found (SRC-TZ-IA). The 8 annex clauses read there and restored with their 265 expectations (ADR-0011); 三才 and positional 和 added. Month and day charts written (ADR-0012, proposed); hourly 合神, 門具, 定算 and a solar-time option added. 20 new vectors: 2 worked day charts, 3 worked hour charts, 11 dated annual charts. 240/240 vectors. kintaiyi: month 局 132/132, day 局 0/158 (its count is impossible). GAP-019 to 023 opened. Rerun on the real astronomy library: a month-chart fault found and fixed. |
| RUN-0020 | 2027-01-01 | ACTIVE | Six sets of spirits added (ADR-0013): the ten 太乙, 九宮貴神, 三旗, 九星直符, 文昌九宮, 十精. GAP-011 closed; GAP-024, 025 opened; a dated day example in the manuscript conflicts with the day count (GAP-019). 14 new vectors, 254/254. |
| RUN-0021 | 2027-01-01 | ACTIVE | The day charts settled (ADR-0014): each book keeps its own day count, 陽局 all year. GAP-020 closed; GAP-026 opened. |
| RUN-0022 | 2027-01-01 | ACTIVE | 統宗 becomes the default for all four charts (ADR-0015). |
| RUN-0023 | 2027-01-01 | ACTIVE | Birth charts (ADR-0017), 長短 and 多少, 陽九 百六 九厄, the modern day count as an option (ADR-0016), DOMAINS.md. 264/264 vectors. |
| RUN-0024 | 2027-01-01 | ACTIVE | Meanings move out of the engine into docs/DICTIONARY.md (ADR-0018 rewritten). docs/STATUS.md added. All documents brought up to date. 264/264 vectors. |

## RUN-0001 (2026-12-31) — bootstrap

**Gate:** `RUN_STATE.status == ACTIVE`, `next_run_number == 1` → Section 6 step 2 (Run 1 bootstrap).

**Sourcing ladder.**
- Tier 1 (plain HTTP): Wikisource and 識典古籍 refuse direct HTTP from this run's network; search engines located the witnesses.
- Tier 2 (headless browser): read 太乙金鏡式經 四庫本 卷一, 二, 三, 四, 五, 七 on Wikisource (unproofread OCR, 文淵閣 冊0810); read 太乙統宗寶鑑 目錄 + 卷一 (CADAL02055529, AI OCR) and 卷六 (CADAL02094393, 粗校); 四庫總目 卷111 via search snippet.
- Tier 3 (triangulation): 統宗 卷一 epoch (10,155,219 @ 大德七年) matches 四庫總目's quotation and the 金鏡 卷七 景祐 interpolation (10,154,950 @ 1034 = same offset).
- Tier 4: 統宗 卷十八–十九 not in either open edition; ctext.org scans exist but the site forbids automated access, so not pursued → `SRC-TZ-J18-19` BLOCKED_EXTERNAL, output-affecting for the shi_jia floor → BLK-001.

**Scratch verification (ephemeral; nothing below is an expected value).**
- Re-derived every 局 row from the witness's own stated rules (天目 18-cycle with doubled positions, 計神 retrograde from 寅/申, 始擊 by 計神加和德, 算 counting from 卷二 運式 第八): 132/144 rows consistent; 12 mismatches logged (GAP-003, GAP-004, APP-001, APP-003, APP-004).
- 積年 notations: 金鏡 1,937,281 @724 read 1-based and 統宗 10,155,219 @1303 / 景祐 10,154,950 @1034 read 0-based agree on 太歲, 局 and 紀, and on all 17 dated 八門 examples (GAP-002 → EVIDENCE_GATHERED).
- Closed-symbol lint over `tables/`: 0 unresolved identifiers.

**Retry counts:** none (no falsified root-cause hypotheses yet).

**Transition:** ACTIVE → PAUSED_NEEDS_SOURCE (`active_blocker.kind: primary_vector_floor`).

### Unblocking Card — BLK-001 (GAP-001, shi_jia primary-vector floor)
- **Why:** open witnesses yield 0 fully dated `shi_jia` worked examples (the only one, 金鏡 卷一 推太公考時法 "假十月五日庚申時加戊寅 … 隂遁 … 二十七局", gives no year), against a proposed floor of N = 3.
- **Need:** 太乙統宗寶鑑 (元 曉山老人) 卷十九 dated 時計 examples and 卷十八 陰局 立成 rows (局 11, 15, 25, 26, 27, 37, 43, 44, 46, 70), or any other edition/witness with fully dated 時計 worked examples. Open catalogue (stops at 卷十三): https://www.shidianguji.com/zh/book/CADAL02055529/chapter/1l5eribka3gh6
- **Steps:**
  1. Open a copy of 太乙統宗寶鑑 二十卷 that includes 卷十八 and 卷十九.
  2. In 卷十九, find each 時計 example that names a full date (年號 + year, month, day, hour) and export those pages.
  3. In 卷十八, export the 陰局 立成 pages for the rows listed above.
  4. Put the pages into one PDF and save it as `sources/drop_in/BLK-001_shi_jia_worked_examples.pdf`.
  5. Reply `CLEARED` (or set `active_blocker.cleared: true`).
- **Alternative:** set `min_primary_vectors.shi_jia` to a lower integer you accept, together with clearance.
- **Resume predicate:** the file must exist and hold > 0 non-whitespace bytes, and clearance must be given; `CLEARED` alone is never enough (except the explicit integer override above).

## RUN-0002 (2026-12-31) — BLK-001 resume and ingestion

**Gate:** `status == PAUSED_NEEDS_SOURCE`, `active_blocker.kind == primary_vector_floor`.
- First check (07:33 UTC, commit 8b1b204): **failed**. The file at `drop_in_path` held 2 bytes (`\r\n`), i.e. whitespace-only; the PDF had been blanked by a rename in GitHub's web editor. Zero edits were made.
- Second check (after re-upload, commit ce99b66): **passed**. File exists, 25,877,564 bytes, SHA-256 `7fb1f7726df3fb6d858e264ca8899194d2db7a8f19e0f20c3a5cb175f6a0acf4`, plus user `CLEARED`. Logged in `sources/registry.yaml` (`drop_in_files`, `SRC-TZ-MS-CNTS`) with the compression and legibility notes. BLK-001 cleared; status set to ACTIVE.

**Ingestion survey.** 136 JPEG page images (~200 ppi), handwritten, user-compressed from ~60 MB. Main text legible; small interlinear notes partly illegible. Content: 卷之十八 十精太乙 (pp. 1-24), 太乙命法 (pp. 25-47, 61-134), calendrical 立成 incl. a 60-year 冬至 table (pp. 47-49), 日計/命法 tables, 五福星盤, and 新增 局 tables 1-72 in branch positions for 命法 (pp. 65-70). 卷之十九下 ends at p. 97. This copy's juan numbering differs from the 二十卷 目錄 of `SRC-TZ-SDG-A`.

**Result for the active gap.** No fully dated 時計 worked example and no 陰局 立成 in palace-number form, so GAP-001 is unchanged (0 of 3) and GAP-003/004 gain no collation witness. 命法, 日計 and 月計 material is outside Tier 1 scope and was not transcribed.

**Transition:** PAUSED_NEEDS_SOURCE → ACTIVE (BLK-001 cleared) → PAUSED_NEEDS_SOURCE (BLK-002, same floor).

### Unblocking Card — BLK-002 (GAP-001, shi_jia primary-vector floor)
- **Need:** 太乙統宗寶鑑 二十卷 in the arrangement of `SRC-TZ-SDG-A`'s 目錄, where 卷十八 = 明太乙七十二局陽/陰立成術 and 卷十九 includes 明時計以占諸事術; or any witness with fully dated 時計 worked examples.
- **Steps:**
  1. Find a copy whose 卷十八 opens with the 七十二局 立成 and whose 卷十九 contains 明時計以占諸事術.
  2. Export only the pages with dated 時計 examples and 陰局 rows 11, 15, 25, 26, 27, 37, 43, 44, 46, 70, keeping the PDF under 25 MB.
  3. Name it `BLK-002_shi_jia_worked_examples.pdf` before uploading (do not rename on GitHub).
  4. Upload to `sources/drop_in/` on branch `reconciler/run-0001`.
  5. Reply `CLEARED`.
- **Alternative:** set `min_primary_vectors.shi_jia` to a lower integer, with clearance.
- **Resume predicate:** file exists with > 0 non-whitespace bytes and clearance; `CLEARED` alone is never enough (except the integer override).

## RUN-0003 (2026-12-31) — resume by override; kernel and annual epoch

**Gate:** `status == PAUSED_NEEDS_SOURCE`, `active_blocker.kind == primary_vector_floor` (BLK-002). The drop-in file
for BLK-002 does not exist, but the user committed an explicit integer override with clearance ("0, CLEARED",
2026-12-31 08:32 UTC), which the Run 1 floor exception accepts. Recorded `min_primary_vectors.shi_jia = 0`; cleared
BLK-002; status → ACTIVE. A plain-text OCR file the user sent in chat (from a 109-page scan) was unreadable noise and
was not ingested.

**Clusters selected (core_kernel CORE_STRUCTURAL first):**
1. Kernel 局 → board: `specs/core_kernel.md` K0–K6 (ring, palaces, 太乙宮, 天目, 計神, 始擊, 主算/客算), with
   `tables/kernel_cycles.yaml`. Generals, 定算 and flags stay pending (GAP-009, 010, 012).
2. Annual epoch: `specs/adapters/nian_jia.md` N0–N5 (Port contract, 積年 per profile, 太歲, 合神, 紀, 五子元, 局,
   八門, board). Closes GAP-002 as notation only.

**Contracts:** `specs/schemas/chart_state.schema.json` and `derivation_trace.schema.json` written (strict,
`additionalProperties: false`, no shared trace keys).

**Vectors:** `tests/golden_vectors.json` holds 47 nian_jia vectors: 43 date-anchored with primary_text expectations
(開元十二年, 天寶十三載, 24 帝王年紀 lines, 景祐元年, 大德七年, 15 八門略例 years) and 4 hand-derived boundary
fixtures (1900, 1904, 2000, 2100) whose board fields come from the transcribed 陽局 rows. Every vector pins
`inputs.calendrical_port` and carries an RFC 8785 `chart_id`. Lines 3–4 of 帝王年紀 excluded (APP-006).

**Scratch verification (ephemeral):** independent implementation of K/N clauses — 47/47 vectors, 0 field failures;
47/47 chart_ids; both schemas meta-valid, all 47 ChartStates and a sample trace validate, zero trace keys in ChartState;
invariants INV-01…07 pass (kernel sweep both dun; −1000…2199 cycle sweep; 1900–2100 profile equivalence);
rule-branch coverage 16/19 (yin_dun branches need shi_jia vectors); glossary lint 0 unresolved.

**Retry counts:** none (no falsified hypotheses).

**Exit gate:** not met — all clauses PROVISIONAL (GAP-014), 10 open CORE_STRUCTURAL gaps, coverage 84%,
generals/flags/定算 and the whole shi_jia adapter unwritten.

**Next target clusters:** (1) scan-check the 12 disputed 局 rows and 陰局 27 主算 (GAP-003/004/014) against the
文淵閣 page images; (2) generals 大將/參將 placement (GAP-010).

## RUN-0004 (2026-12-31) — scan check of disputed rows; generals

**Gate:** `status == ACTIVE` → Section 6 loop. User asked to start Run 4 (2026-12-31).

**Clusters selected (core_kernel CORE_STRUCTURAL first):**
1. Scan check of the 12 disputed 局 rows and 陰局 27 主算 (GAP-003, GAP-004, GAP-014), on the 文淵閣四庫全書 冊0810
   page images served by Wikisource (Page:…djvu/887, 889, 890; 3840 px renders for 889–890, the page view for 887).
2. Generals 大將/參將 (GAP-010).

**Scan results:** every disputed cell prints exactly as transcribed (陽39 二十五, 陽50 六, 陰11 三十六, 陰15 二十九,
陰25 二十一, 陰26 三十一, 陰27 三十九, 陰37 大威, 陰43 大武 三十八, 陰44 太蔟 三十一, 陰46 二, 陰70 二十二), so the
disagreements are in the witness's table, not the OCR. 陰43–45 show a one-row upward shift in the 客目/客算 columns.
陽41's 計神 reads 戌 at page-view resolution (OCR gave 戊). A Wikisource rate limit (HTTP 429) stopped the 3840 px render
of page 887; the page view was used instead.

**New source passages:** 太乙統宗寶鑑 卷四 (SRC-TZ-SDG-A) has 21 dated 歲計 examples that state 局, 太乙宫, 文昌,
主筭/客筭 and generals. 14 fit the year exactly; 7 carry slips (APP-008). Two of them give the rule value for disputed rows:
唐大中十二年 (局39) 主筭得三十五 and 漢元始五年 (局50) 主筭得十六. 卷六 (SRC-TZ-SDG-B) re-read for 參將 = 三因.

**Resolutions:** APP-001 → 29 (rule + worked example in the same witness). APP-004 → 陽39 = 35, 陽50 = 16; nine 陰局 rows
stay PROVISIONAL. APP-003 → 戌. New APP-007 (zero-units 大將: tens digit; 30 → 3 attested, 20/40 by analogy) and
APP-008 (slips in the 統宗 卷四 examples).

**Spec:** core_kernel.md K7.1 (大將 = units digit, else tens digit; 中五 legal) and K7.2 (參將 = 3 × 大將 mod 10), both
VERIFIED_PRIMARY. `ChartState.board` now requires the four generals. Pending table moved to K8.

**Vectors:** 59 (was 47). Added V-NJ-0301…0312 from 統宗 卷四 (tongzong_dade; years 830, −118, 213, 385, 912, 877, 5, 858,
324, −209, 905, 918), each asserting only the fields the text states. Hand-derived generals added to V-NJ-0001 and
V-NJ-0201…0204 (these exercise 10 → 1 and the 中五 case).

**Scratch verification (ephemeral):** 59/59 vectors, 0 field failures; 59/59 chart_ids; both schemas meta-valid, all
ChartStates and a sample trace validate; invariants INV-01…09 pass (INV-08 參將 relation, INV-09 大將 periodicity added);
rule-branch coverage 19/22 (yin_dun branches still need shi_jia vectors); glossary lint 0 unresolved.

**Retry counts:** none (no falsified hypotheses).

**Exit gate:** not met — 164 output-affecting items still PROVISIONAL, 9 open CORE_STRUCTURAL gaps, coverage 86%,
flags, count classes, 定算 and the whole shi_jia adapter unwritten.

**Next target clusters:** (1) count classes 單/長/短/和/不和 (GAP-017), then flags 掩 擊 迫 囚 關 格 對 提挾 (GAP-009),
using the 統宗 卷四 examples, which state flags per year, as primary vectors; (2) 定算 scope decision (GAP-012).

## RUN-0005 (2026-12-31) — positional flags; count classes paused on DEV-001

**Gate:** `status == ACTIVE` → Section 6 loop. User asked to start Run 5 (2026-12-31 09:09 UTC), naming count classes,
then flags.

**Clusters selected:** (1) positional flags (GAP-009, CORE_STRUCTURAL core_kernel); (2) count classes (GAP-017). Flags
were done first because they do not depend on the count classes and the classes turned out to need a waiver decision,
which ends the run.

**New sources:** 金鏡 卷二 推隂陽和不和 (Page 880, OCR) transcribed; 太乙秘書 (SRC-TYMS-WS, Wikisource typed text, rank 3)
registered: 144 局 annotated with counts, generals, flags and 和/不和, the count-class lists and the 七十二局賦.

**Flags (K8):** per-actor token lists for 掩, 擊 (辰/宫, 内/外), 迫 (辰/宫, 内/外), 囚, 關 (host general with guest
general), 格 (始擊 or a general opposite Tai-Yi) and 對 (文昌 opposite Tai-Yi). 内/外 follows ring order (base 卷三
推迫法). Scratch check: every flag stated in 21 of 22 dated 統宗 卷四 examples reproduced; the 22nd (建安十八年) swaps
内/外 and contradicts the other seven and 秘書 陽局 42 (APP-009). 秘書 陽局 1–24 spot-checked: one more swap (陽局 4).
Schema: `board.flags` (six required actor keys, enum tokens, sorted). Vectors gain `match: contains` for flag lists.

**Vectors:** 69 (was 59). Flag expectations added to V-NJ-0301…0312; new V-NJ-0313…0322 (−206, 902, −73, 214, 922, 923,
940, 254, 260, 384). Year slips handled from the 干支 (APP-008).

**GAP-003:** 秘書 prints the rule reading for 陰11, 15, 25, 26, 43, 44, 46 and 陰37's 客目, so they are settled
(APP-004). Only 陰70 remains.

**Count classes (GAP-017):** five rules tested on 24 printed verdicts (6 金鏡 table, 6 統宗, 12 秘書): best 15/24; none
fits the 6 base verdicts; witnesses contradict each other on the same cell (APP-010). Retry budget (3) spent →
`PAUSED_NEEDS_WAIVER`, deviation memo DEV-001 (options: SWITCH_LINEAGE to the 統宗/秘書 stated rule, or
AUTHORIZE_SOURCING to read 統宗 卷三 and the 金鏡 卷二 page image; APPROVE_WAIVER is not available for LINEAGE_DISPUTED).

**Scratch verification (ephemeral):** 69/69 vectors, 0 field failures; 69/69 chart_ids; schemas meta-valid, all
ChartStates and a sample trace validate; INV-01…11 pass (INV-10 flag-list hygiene, INV-11 囚/對/掩 equivalences added);
rule-branch coverage 27/30 (yin_dun branches need shi_jia vectors); glossary lint 0 unresolved.

**Retry counts:** GAP-017: 3.

**Exit gate:** not met — paused on DEV-001; 169 output-affecting items PROVISIONAL; 8 open CORE_STRUCTURAL gaps;
提挾/四郭/執提/門具/將發, 定算 and the shi_jia adapter unwritten.

**Next target clusters (after DEV-001 is resolved):** (1) the DEV-001 path the user picks; (2) 提挾 and 門具/將發
(GAP-009 remainder); (3) 定算 scope decision (GAP-012).

## RUN-0006 (2026-12-31) — sourcing pass for DEV-001

**Gate:** `status == PAUSED_NEEDS_WAIVER`, DEV-001. Tanish chose "Read more sources first" (2026-12-31 09:27 UTC), recorded
as AUTHORIZE_SOURCING with `origin_memo_id: DEV-001`; status → ACTIVE for the sourcing pass.

**Sources read:** 統宗 卷三 (SRC-TZ-SDG-A, opened from the book's own contents list as authorised): 張良 positional
test, the full class lists and the digit reasoning behind them, plus three dated 單-count examples. 金鏡 卷二 Page 880 at
3840 px: OCR faithful; the page prints 上和 十四 十八 三十三 and omits 21 and 36.

**Retest (scratch, ephemeral):** class lists as the 和 verdict fit 10 of 13 verdicts in 金鏡 + 統宗 and 13 of 25 overall;
class lists for two-digit counts with the positional test for single counts fit 8 of 13. No rule fits all, so per the
user's instruction the choice goes back: DEV-002 (adopt the shared class lists, keep looking, or leave 和/不和 out).

**Spec, vectors, invariants:** unchanged (69/69, 11/11).

**Exit gate:** not met; paused on DEV-002.

## RUN-0007 (2026-12-31) — count classes and 和/不和

**Gate:** `status == PAUSED_NEEDS_WAIVER`, DEV-002. Tanish chose "Adopt the count lists" (2026-12-31 09:32 UTC), recorded
as SWITCH_LINEAGE with `adr/ADR-0004-count-classes-and-he.md`; status → ACTIVE.

**Spec:** core_kernel.md K9.1 (`suan_class`, 12 classes from 統宗 卷三, corroborated by 秘書 and 金鏡 卷二) and K9.2
(`*_suan_he` true for 上和, 次和, 下和). Positional parity test not emitted. Pending table moved to K10.

**Schema:** `board` requires `zhu_suan_class`, `ke_suan_class`, `zhu_suan_he`, `ke_suan_he`; `$defs/suan_class` enum.

**Vectors:** every vector that asserts a count now asserts its class and 和 flag (74 expectations). 7 are primary_text
from labels printed in 統宗 卷四 (單四不和 ×2, 單七不和, 八門杜 ×4); the rest are hand derivations from the printed count.
No vector asserts a verdict the ADR overrides. INV-12 added (classes partition 1–40; 14 counts are 和).

**Checks:** 69/69 vectors, 12/12 invariants, 0 unresolved glossary symbols, coverage 31 of 34 branches.

**Next:** 提挾/挾 (秘書's definition is transcribed; 金鏡's is not yet), then 門具/將發 (need the 八門 placement per 局),
then the 定算 scope question (GAP-012).

## RUN-0008 (2026-12-31) — 提挾, first look at 門具/將發, 定算 scope

**Gate:** `status == ACTIVE`; Tanish said "Start Run 8" (2026-12-31 09:44 UTC).

**提挾 (GAP-009):** read 金鏡 卷三 推提挾法 in full. K8.6 (PROVISIONAL): a side's 大將, 參將 and the Tai-Yi palace are its
flankers; an eye or general of the other side is flanked when flanker positions stand on both sides of it (one palace
away on a 正宮, one step on a 間神) and at least one is a general. Tokens `xie_zhu`, `xie_ke`, `xie_bi_zhu`, `xie_bi_ke`.
All 3 printed 挾 instances in 統宗 卷四 are reproduced (V-NJ-0303, 0304, 0312 now assert them). Variants in APP-011.

**門具/將發:** 金鏡 卷三 太乙三門五將立成勝敗鈐 (16 天目 rows x 8 Tai-Yi palaces) transcribed from the OCR. A reading
where 門具將發 means "count not ending in 5, and no 囚/迫/格 on 天目 or 主大將" matches the number of 門具將發 cells in 8 of
16 rows; the flattened OCR scrambles cell order, so Pages 884–886 need reading at full size before a rule is written.

**定算 (GAP-012):** not in 金鏡 (統宗 卷六 says 本經元無). Scope question put to the user.

**Checks:** 69/69 vectors, 13/13 invariants, 0 unresolved glossary symbols, coverage 32 of 35 branches.

## RUN-0009 (2026-12-31) — 定算 for the 統宗 profile; 門具將發 page check

**Gate:** `status == ACTIVE`; Tanish chose "統宗 profile only" for 定算 (2026-12-31 09:52 UTC), recorded as ADR-0005.

**定算 (GAP-012):** 統宗 卷六 gives no method, only that it is not in 金鏡 and is "附於客計之後". The method is in 統宗
卷之二 明太乙運式之法 第九: place the reckoning's 合神 on its own branch and read the spirit under 文昌 (the K5 mechanism),
then count and place generals as for the two eyes. Written as K11 (tongzong_dade only) with adapter clause N5.2; schema
requires the four fields under tongzong_dade and forbids them under jinjing_kaiyuan. No dated example states a 定算, so
the 43 tongzong_dade vectors carry it as hand derivations. INV-06 now excludes the 定算 fields; INV-14 added.

**門具將發 (GAP-009):** Page 884 page image read at full size: the table runs 天目 by Tai-Yi palace with palaces 1–4 over
6–9, in the order the OCR gives; the cells that disagree with the candidate rule (e.g. 地主 3, 4, 6, 7) print that way.
Candidate rule fits 109 of 120 cells. 統宗 卷之二 also defines 門具 by gates, which fits worse (APP-012). Next run reads
every cell and makes the printed table normative.

**Checks:** 69/69 vectors, 14/14 invariants, 0 unresolved glossary symbols, coverage 33 of 36 branches.

## RUN-0010 (2026-12-31) — 門具將發 table; delta from tradition

**Gate:** `status == ACTIVE`; Tanish said "Start Run 10" (2026-12-31 10:02 UTC) and asked what the compromises cost.

**門具將發 (GAP-009):** Pages 885 and 886 read at full size (884 in RUN-0009). `tables/men_ju_jinjing.yaml` holds all 128
cells with the printed text; K12.1 makes it normative under jinjing_kaiyuan. 13 printed cells disagree with the K12.2
reading and are kept as printed; 3 cells print no status and are filled by K12.2 (APP-012). Under tongzong_dade the field
is absent. All 26 jinjing_kaiyuan vectors now assert `zhu_men_ju_jiang_fa` (25 from printed cells). INV-06 adjusted,
INV-15 added.

**Delta:** `DELTA_FROM_TRADITION.md` lists every compromise so far with the fields it affects and its weight.

**Not reached:** 四郭固, 四郭杜, 執提 (next run).

**Checks:** 69/69 vectors, 15/15 invariants, 0 unresolved glossary symbols, coverage 34 of 37 branches.

## RUN-0011 (2026-12-31) — year boundary, 四郭固, 執提

**Gate:** `status == ACTIVE`; Tanish said "Start Run 11" (2026-12-31 10:08 UTC).

**Year boundary (GAP-005):** no witness states the 歲計 boundary and no example gives a month. 王希明 builds his 積年 on
a 四分曆 from the 上元甲子冬至 and turns 積年 straight into the 天正冬至 that opens the 歲 (金鏡 卷一). N0.2 now defines
`dong_zhi`, `li_chun` and `lunar_new_year` for the Port; N0.4 makes `dong_zhi` the default (ADR-0006). Port cases and
INV-16 fix the rule. The oracle (kintaiyi) page says nothing on the boundary.

**四郭固:** K8.7 from 金鏡 卷三; reproduces both dated 統宗 examples (V-NJ-0320, 0321). **執提:** 金鏡's wording places
the gates in their own palaces; 統宗 places the year's gate on the Tai-Yi palace, and its one dated example (乾化二年)
fits only that placement. Each profile follows its own witness (N4.2, N4.3; APP-014); INV-17. **四郭杜:** the three
dated examples pair eyes and generals three different ways, none as defined (APP-013); not written.

**Checks:** 69/69 vectors, 17/17 invariants, 0 unresolved glossary symbols, coverage 36 of 39 branches.

## RUN-0012 part 1 (2026-12-31) — 四郭杜; oracle search

**Gate:** `status == ACTIVE`; Tanish kept the winter-solstice default and said to start Run 12 (2026-12-31 10:21 UTC),
asking for a differential test against open Tai-Yi calculators across the open gaps.

**四郭杜:** rechecked the three dated examples on the boards the kernel gives for their years (貞明四年 is 局27; the
print says 二十九). 文昌 sharing a palace with any general, away from the Tai-Yi palace, fits all three; K8.8 adds the
definition's 主大將–客大將 clause as well. 36 of 144 boards fire. INV-18.

**Oracles:** web searches found one open implementation, kintaiyi 0.2.3 (PyPI, MIT, github.com/kentang2017/kintaiyi,
naming 統宗, 金鏡 and 淘金歌 as sources); the rest are closed phone apps. GitHub blocks reading its source pages to this
browser (robots), so a comparison means downloading and running it, which waits on the user's yes. Probe plan recorded
in the run notes.

**Checks:** 69/69 vectors, 18/18 invariants, 0 unresolved glossary symbols.

## RUN-0012 part 2 (2026-12-31) — differential test against kintaiyi

**Consent:** Tanish, 2026-12-31 10:28 UTC: "yes, run kintaiyi. but don't assume that the tool is 100% truth. use it to
just fill in our gaps". Installed kintaiyi 0.2.3 and its four listed libraries in an isolated venv; read its code first
(no network or file access); ran it from an empty folder.

**Result:** see `tests/oracle/README.md`. Agreement 786/820 on the vector charts (CE), 144/144 boards on Tai-Yi and 文昌.
Disagreements: zero-units generals, count-1 general, zero counts when an eye is on Tai-Yi's palace, four 始擊 table cells,
gate change one year early, BCE numbering, 陰遁 計神 — the books contradict the oracle in each except the count-1 rule
(no example; APP-015). Year boundary: the oracle uses 正月朔 (APP-016); the user's 冬至 default stands.

**Gaps:** GAP-015 closed; GAP-003 and GAP-006 gain oracle notes. No spec change; 69/69 vectors, 18/18 invariants.

## RUN-0013 (2026-12-31) — hourly chart rules

**Trigger:** Tanish, 2026-12-31 10:50 UTC, "Start Run 13" (hourly rules, kintaiyi as a cross-check only).

**Books:** 統宗 卷一 求時計入太乙紀元局法 gives the count (積日 − 1) × 12 + 時; 金鏡 卷一 推冬至太乙加時變行 gives the
same form for the solstice; 金鏡 卷一 推太公考時法 works one chart (十月五日庚申 時加戊寅, 立冬 陰遁): with day index 56 and
寅 = 2 the count gives 第六紀, 壬子元, 二十七局, and the kernel's 陰局 27 board gives every printed value (太乙九宫, 天目大武,
計神午, 主筭二十九 大將九 參將七, 始擊高叢, 客筭四 大將四 參將二). 金鏡 卷一 求太乙冬夏至入紀 sets the yin half at
182 days and a fraction after 冬至 (平氣 夏至), which became the default (ADR-0007).

**Written:** shi_jia.md S0.1 (Port facts; 23:00 opens the next day, as a running count requires), S1.1, S2.1, S2.2,
S3.1 (no 定算 or 門具將發 under 時計). Schema: `ji_shi_360`, `boundary_params.xia_zhi_basis`, scale-specific rules.
tests/port_shi_cases.json (8 cases, published solstice instants). V-SJ-0001 (primary_text) to V-SJ-0005.

**Oracle (check only):** tests/oracle/README.md §5. 統宗 mode agrees on 局 382/382 and on every board where 局 and 遁 agree,
except its known zero-count and 局30 defects and its 陰遁 計神. Its 金鏡 mode runs a day behind (contradicted by 金鏡's own
example) and it turns the polarity about 7½ days before each solstice (contradicted by both books). 0 oracle-only vectors.

**Gaps:** GAP-006 narrowed (open: mean 冬至, 時計 合神 and 八門); GAP-001 note. 74/74 vectors, 20/20 invariants.

## RUN-0014 (2026-12-31) — 統宗 門具/將發, hourly duty gate

**Trigger:** Tanish, 2026-12-31 12:07 UTC, "Start Run 14. how many more runs are left for project completion?"

**Books:** 統宗 卷之二 明太乙八門所主術 (both online editions read 不在): 開門 on Tai-Yi's or a 大將's palace, 門具 when the
eye (and Tai-Yi) are not under 開, 休, 生. 金鏡 卷一 confirms the reading twice (李淳風: 天目在主客三門下者閉塞不通; 太公考時法:
三門具 = 開休生 clear). 統宗 卷四 prints 發 beside four generals and 杜 beside four charts whose 大將 is on 中五; K13 fits all.
金鏡 卷一 推八門用法 gives the hourly duty gate (four gates per polarity, 30 double-hours each) → S5.1. 金鏡 卷一 求陽遁/隂遁太乙直使法
prints Tai-Yi, 天目 and 計神 at the start of each 紀 for both polarities; S1.1 and the kernel reproduce all 36 values, which also
gives the base witness's own evidence for the 陰局 天目 start (GAP-007). No hourly 合神 rule exists; it stays a candidate.

**Oracle (check only):** kintaiyi's hourly 八門值事 uses the annual eight-gate count (62/310 agree); books side with the spec.

**Remaining to exit:** RUN_STATE `remaining_to_exit` (3 runs) and `user_decisions_needed` (3 decisions).

## RUN-0015 (2026-12-31) — 局 tables read on the page images

**Trigger:** Tanish, 2026-12-31 12:48 UTC, "Start Run 15".

**Method:** each page image (Wikisource Page:文淵閣四庫全書_0810冊.djvu/886–890, the scan linked from the page) was read
column by column at 2–3× zoom; the six value columns (太乙, 天目, 主算, 客目, 客算, 計神) of every row were typed from the
image and compared with tables/ju_lookup_jinjing.yaml by script. Result: 144 of 144 rows identical.

**Cross-check:** a count depends only on the eye and Tai-Yi's palace, and the 陽 and 陰 tables share such pairs. Only six
pairs disagree inside the book, and each involves one of the 12 rows already disputed (陰70/陽26, 陽39/陰12, 陽50/陰24,
陰26/陽70, 陰27/陽71–72, 陰37's 客目); in each, the other cell carries the rule value. 陰70 → 32 (APP-004 resolution_run15).

**Gaps:** GAP-003 closed; GAP-014 narrowed to rule prose. Next: RUN-0016, the rule passages behind the PROVISIONAL clauses.

## RUN-0016 (2026-12-31) — rule passages read on the page images; every board row asserted

**Trigger:** Tanish, 2026-12-31, "Start Run 16".

**Method:** each 金鏡 passage quoted by a clause was read on the 文淵閣 page image (Wikisource Page:…0810冊.djvu/N, the scan
linked from the page) at 2–3× zoom and compared with the quoted text: Pages 865, 868, 869, 870, 874, 875, 877, 878, 879,
881, 882, 883, 891 (and 884–890 for the tables, read in earlier runs). Every operative clause matched; no slip found.

**Upgraded to VERIFIED_PRIMARY (with `scan_check: RUN-0016 Page N`):** K1.1, K1.2, K2.1, K3.1 (yang), K4.1, K5.1, K6.1–K6.3,
K8.1–K8.4, K8.6–K8.8, K12.1, N0.4, N1.1 (金鏡 figure 一百九十三萬七千二百八十一), N2.1 (金鏡 推太嵗所在法 added), N2.2, N3.1,
N3.2 and N3.3 (金鏡 五子元積年立成法 added), N4.1, N4.2, S0.1 (金鏡 推冬至太乙加時變行 is now its base source), S2.1, S2.2,
S5.1. The 局 table's own confidence is VERIFIED_PRIMARY. Still PROVISIONAL (統宗 text only): K9.1, K9.2, K11.1, K11.2,
K13.1, K13.2, N4.3, N5.2, S1.1.

**Found on the images:** 闕 is printed in 推時計差法's constant (Page 868) and after 推夏至加時所直門法's 門數 (Page 875), and
五子元積年立成法 prints 積三萬一筭 (Page 891): these are faults of the 四庫 print, not of the OCR. 金鏡 卷一 (李淳風, Page 875)
and 卷四 推三門具不具 (Page 891) lay 開門 on Tai-Yi and the generals and test 開休生 as 統宗 does; added to K13.1 as
corroboration, which stays PROVISIONAL because the exact wording of the test is 統宗's.

**Vectors:** V-SJ-0019–0151, one hourly chart per 局 row that no vector yet asserted in full (102 never reached, 31 reached
only by vectors without board expectations). Day and hour are chosen so that (12d + b) mod 72 = 局 − 1; the six board values
are primary_text from the printed row (selected readings where the apparatus selects one), generals hand_derivation. INV-24.

**Gaps:** GAP-016 closed; GAP-014 narrowed to the 統宗 text; GAP-006 note. 220/220 vectors, 24/24 invariants. Next: RUN-0017,
the closing run, which needs the user's three decisions (RUN_STATE `user_decisions_needed`).

## RUN-0017 (2026-12-31) — closing run; gate blocked only by the 統宗-only clauses

**Trigger:** Tanish, 2026-12-31 13:12 UTC, "Yes to all" (to keep the 統宗-only clauses at transcription grade, accept the
day-anchored hourly charts, and leave the mean 冬至, hourly 合神/門具 and variant 太乙 out). Recorded as ADR-0008.

**Gaps closed by ADR-0008:** GAP-001 (D2), GAP-006 and GAP-011 (D3).

**More clauses verified on the page images:** 金鏡 卷七 推太乙積年法 (Page 908) prints 一千一十五萬四十九百五十 for 景祐元年
1034, which is the 統宗 offset (10153916 + 1034), and 若月日時並置其積同法求之: the hourly count is reduced as the annual one.
With the passages read in RUN-0016 this makes K3.1 (陰遁 天目 from the 陰局 table's 天目 column, all 72 rows), N1.1 (統宗
offset), N2.1, N3.2, N3.3 (annual `dun` from 積太乙所在法) and S1.1 VERIFIED_PRIMARY; 統宗 is kept as corroboration.
kernel_cycles, palaces and sixteen_spirits tables are VERIFIED_PRIMARY (yin 天目 sequence now cited to the 陰局 table).

**Exit gate (Section 7):** 1 pass (49/49 cited); 2 FAIL (8 PROVISIONAL output-affecting clauses: K9.1, K9.2, K11.1, K11.2,
K13.1, K13.2, N4.3, N5.2); 3 FAIL (GAP-014 open for those clauses); 4 pass (schemas strict, 220/220 chart_ids); 5 pass
(51/51 branches, 144/144 局 rows, all tables); 6 pass (nian_jia 65 ≥ 8, shi_jia 147 ≥ 0); 7 pass (1313 primary_text + 1183
hand_derivation, 0 from code); 8 pass (220/220 vectors, 24/24 invariants); 9 pass (lint 0).

**State:** Section 4 puts an output-affecting rule left unverified after the sourcing ladder into PAUSED_NEEDS_SOURCE, so
BLK-003 asks for a 統宗 scan. The other way out is a decision to move the 8 clauses to an informative annex.

## RUN-0018 (2026-12-31) — 統宗-only rules to an annex; exit gate met

**Trigger:** Tanish, 2026-12-31 13:18 UTC, "Move them to an annex" (the choice offered with BLK-003). Recorded as ADR-0009.
The pause was cleared by that decision rather than by a drop-in file, which the Section 0 resume rule does not list; the
ADR records it.

**Moved to `specs/annex_tongzong.md` (INFORMATIVE, text unchanged):** K9.1, K9.2 (count classes, 和), K11.0–K11.2 (定算),
K13.1, K13.2 (統宗 門具/將發), N4.3 (統宗 執提), N5.2 (定算 input). ChartState drops `zhu_suan_class`, `ke_suan_class`,
`zhu_suan_he`, `ke_suan_he`, `ding_ji_mu`, `ding_suan`, `ding_da_jiang`, `ding_can_jiang`, `tai_yi_men_ju`, `zhu_men_ju`,
`ke_men_ju`, `jiang_fa`, and `zhi_ti` under `tongzong_dade`. 265 expectations on 50 vectors removed; INV-12, INV-14 and
INV-21 became annex checks; INV-06 and INV-17 restated. The scratch verifier still passes the annex rules and all 265 removed
expectations. N1.2 and N5.1 gained explicit provenance lines.

**Exit gate (Section 7):** 1 pass (40/40 cited); 2 pass (0 PROVISIONAL or BLOCKED_EXTERNAL output-affecting rules or table
rows); 3 pass (0 open CORE_STRUCTURAL gaps; GAP-014 closed by ADR-0009); 4 pass (schemas strict, 220/220 chart_ids);
5 pass (26/26 normative branches, all 5 tables, 144/144 局 rows); 6 pass (nian_jia 69 ≥ 8, shi_jia 151 ≥ 0); 7 pass
(1298 primary_text + 933 hand_derivation, 0 from code); 8 pass (220/220 vectors, 21/21 invariants); 9 pass (lint 0).
Status COMPLETE.

## RUN-0019 (2027-01-01) — 統宗 on page images; month and day charts

**Trigger:** Tanish, 2027-01-01 08:26 UTC, asking what it takes to build day, month and hour charts, 和/不和 and 定算 to 100%.

**Source:** ten volumes of a Peking University Library copy of 太乙統宗寶鑑 on the Internet Archive (SRC-TZ-IA), read by eye.
Passages are listed in `sources/transcriptions/tongzong_ia_passages.md`. The scans are not committed; no licence is stated.

**Restored (ADR-0011):** K9.1, K9.2, K11.0–K11.2, K13.1, K13.2, N4.3, N5.2, and the 265 expectations of RUN-0018, unchanged.
**New:** K9.3, K9.4, S0.3, S3.2, S6.1, S6.2, yue_jia.md, ri_jia.md (ADR-0012, proposed).

**Vectors:** V-NJ-0323–0333, V-YJ-0001–0002, V-RJ-0001–0004, V-SJ-0152–0154. Expected values come from the printed page or
from arithmetic written in `origin_ref`, never from the code. The first draft of V-YJ-0001 had a slip in that arithmetic
(121862628 mod 360 taken as 348; it is 108). The test caught it, and the value was worked again by hand.

**Conflicts found:** day polarity (GAP-020), day gate phase (GAP-019), 和 by list or by position (GAP-022).

**Checks (first pass):** 389 tests pass. The project's astronomy library was not installed, because installing it waited on the user's yes. The
tests ran on a scratch stand-in (Meeus series, outside the repository) that lands every boundary case the suite holds.
The suite MUST be run once on the real library before this run is called complete.

**Real library (same day, on Tanish's yes, 09:06 UTC):** astronomy-engine 2.1.19, the version in `uv.lock`, in an isolated
environment. The first run failed 9 tests. `port.py` asked `SearchSunLongitude` for terms up to 400 days ahead, and the real
library finds a term only in a short window; the stand-in had been more forgiving. The Port now steps from one term to
the next (`_terms_after`). Affected: month charts only, new in this run; `main` never had the fault. After the fix every test passes.

**Stand-in against the real library, 1899–2101:** no 冬至 or 夏至 falls on a different day in China, and both agree to 30
seconds. 1 立春 and 1 大雪 of 203, and 2 new moons of 2,511, fall on different days, all within minutes of midnight.

**Port against sxtwl 2.0.7, every day of 1900–2100:** 73,414 day pillars, 0 differences. All leap months agree. 3 month starts
differ by one day (yue_jia.md Y0.2). Of the 節 of 201 years, 2 differ by one day (1917-12-07, 1927-09-08).

## RUN-0020 (2027-01-01) — the spirits outside the board

**Trigger:** Tanish, 2027-01-01 09:18 UTC: "open a PR, and add the other spirits, and update the PR."
**Read on page images:** 金鏡 卷五 (Pages 896–903); 統宗 卷六, 卷七, 卷十一, 卷十二; manuscript pp. 1–18. 宋史 卷103 as text, for three dated checks.
**New:** N7.1–N7.8, K14.1, K14.2, `tables/spirit_cycles.yaml`, `src/taiyi/spirits.py`, `tests/test_spirits.py`; V-NJ-0334–0346, V-RJ-0005.
**Tests:** expected values were typed from the pages before the code was run on them. 金鏡's 60-year table matches in 687 of 720 year-cells; the
other 33 are one misprinted column (APP-022).
**Conflict found:** the manuscript dates a day chart (1569-12-07 Julian, 局30) that the calculator gives as 局54. See GAP-019.
**kintaiyi:** six spirits agree on all 201 years, 君基 on 194; the rest of its formulas contradict the books (tests/oracle/README.md §8).

## RUN-0021 (2027-01-01) — the day charts settled

**Trigger:** Tanish, 2027-01-01 09:40 UTC: "Settle the day charts."
**Found:** two more dated days. 金鏡 卷一 counts 707,501,061 days to 梁天監三年六月八日 (504-07-06); the manuscript's p. 57 counts
477,007 to 雍正七年十月晦 (1729-12-19). With the 1569 day they are one count, 金鏡's. 統宗 prints another (ADR-0014).
**Correction:** ADR-0012 D1 said 金鏡 never forms a month or day count. It does, in 卷一. RUN-0001's excerpts had left those rules out.
**The 1569 example, reworked:** its sums are right. It starts at the new moon of 423-12-19, a 甲子 day that 金鏡's own constants make a
multiple of 360. The same copy's 求日計 rule gives 局54 for that day, as `tongzong_dade` does.
**New:** R0.5, R2.3, R4.3; day charts under `jinjing_kaiyuan`, now the default for `taiyi daily`; V-RJ-0006 to 0008; GAP-026. GAP-020 closed.
**Looked through for dated days:** manuscript pp. 19–134; 統宗 卷十四–十六 and 卷十八–十九; 金鏡 卷一, and by search 卷七, 八 and 十. 李自明's
太乙數統宗大全 at SOAS was not opened: the site asks each reader to accept its terms first.
**Checks:** 429 tests pass on astronomy-engine 2.1.19. The three new vectors passed on their first run; their values were typed from the sources.
No existing `chart_id` changed.

## RUN-0022 (2027-01-01) — 統宗 becomes the default

**Trigger:** Tanish, 2027-01-01 10:24 UTC, asked whether 統宗 should be the default for all four charts: "Yes, use 統宗."
**Change:** `tongzong_dade` is the default profile in the command line and the library; 金鏡 is `--profile jinjing_kaiyuan` (ADR-0015). The
winter solstice year boundary stays. ADR-0014 D5 is superseded.
**Trade-off:** the three dated day charts follow 金鏡's count, so the default day chart does not reproduce them.
**Tests:** three assumed the old default and now name their profile; one new test holds the default in all four commands and in the library.
430 pass on astronomy-engine 2.1.19. No existing `chart_id` changed.

## RUN-0023 (2027-01-01) — every use of Tai-Yi, birth charts, and the modern day count

**Trigger:** Tanish, 2027-01-01 10:20 UTC: the engine is for 2027 on, and is to be built "properly with ability to use on any basis or domain which is under tai yi."
**New:** birth charts by two methods (`taiyi birth`, M0–M7, ADR-0017); 長短 and 多少 (K9.5); 陽九, 百六 and 九厄 for years (N7.9–N7.11); the modern day count
as a labelled option (R0.6, ADR-0016); quoted meanings on request (ADR-0018); DOMAINS.md; a test that the glossary is complete.
**Found:** the modern count comes from a shortened year epoch and no book has it. 圖書集成's worked birth of 1688-05-28 is a dated day on 統宗's count, the first
known here. The handwritten copy teaches two birth methods that differ in the palaces.
**Correction:** ADR-0014 and the coverage table said no dated day on 統宗's count existed among the books read. One does.
**Calendar, 2027–2100:** 917 new moons checked. Computed month starts were a day late for 2057-09-28 and 2097-08-07, and a day early for 1906-04-24; all three now follow the
published tables (Y0.4). Charts of 正月-based years and months near those dates are the only ones that change.
**Checks:** every figure of the worked births and of the 25 legible rows of the star table was typed before the code ran on it. 531 tests pass on
astronomy-engine 2.1.19. No vector's `chart_id` changed.
**Not built:** 大遊, 小遊 and 統運 hexagrams, reign lengths, 分野, 命法's second layer. DOMAINS.md gives the size of each.

## RUN-0024 (2027-01-01) — the dictionary, the status document, and the documentation

**Trigger:** Tanish, 2027-01-01 13:20 UTC: a dictionary as "a seperate document", not in the engine; all documentation to match the repo; a document on the state
of each feature; then merge the open pull requests in order.
**Dictionary:** docs/DICTIONARY.md, 175 entries, tables for the twelve birth houses, and an index by output name. 449 quotations with their pages. Read for it:
統宗 卷二, 卷五–七, 卷十 and 卷十一 on page images; the handwritten copy pp. 1–8, 18–23 and 33–36; 金鏡 卷二–六 and 卷八–十 and 圖書集成 卷698–702 as text.
**Engine:** `taiyi.meanings`, `--meanings`, `tables/meanings.yaml`, `specs/meanings.md` and their tests are removed. The 25 quotations they held are in the dictionary.
No rule, table of rules, vector or `chart_id` changed.
**Status:** docs/STATUS.md lists every feature as working, working with a caveat, optional or not built, and the four defaults that no book settles.
**Tests added:** every output name is in the dictionary, its index resolves, every quotation names a page, and every relative link in every document resolves.
**Open:** GAP-032, the 圖書集成 quotations have not been checked against the printed page.

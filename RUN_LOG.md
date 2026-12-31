# Run Log

Append-only audit trail of every run and deviation memo.

| Run | Date | Status | Summary |
|-----|------|--------|---------|
| RUN-0001 | 2026-12-31 | ACTIVE → PAUSED_NEEDS_SOURCE | Bootstrap. Surveyed 太乙金鏡式經 (卷1–5, 7) and 太乙統宗寶鑑 (卷1, 6); locked ADR-0001/0002/0003; transcribed 72+72 局 tables, 16-spirit ring, palace geometry; seeded glossary (138 terms), registry, apparatus (5 entries), gap register (15 gaps); proposed min_primary_vectors nian_jia 8 / shi_jia 3; paused on BLK-001 (shi_jia floor). |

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

# Run Log

Append-only audit trail of every run and deviation memo.

| Run | Date | Status | Summary |
|-----|------|--------|---------|
| RUN-0001 | 2026-12-31 | ACTIVE → PAUSED_NEEDS_SOURCE | Bootstrap. Surveyed 太乙金鏡式經 (卷1–5, 7) and 太乙統宗寶鑑 (卷1, 6); locked ADR-0001/0002/0003; transcribed 72+72 局 tables, 16-spirit ring, palace geometry; seeded glossary (138 terms), registry, apparatus (5 entries), gap register (15 gaps); proposed min_primary_vectors nian_jia 8 / shi_jia 3; paused on BLK-001 (shi_jia floor). |
| RUN-0002 | 2026-12-31 | PAUSED_NEEDS_SOURCE → ACTIVE → PAUSED_NEEDS_SOURCE | Resume predicate passed for BLK-001 (25.9 MB PDF + CLEARED); ingested and surveyed the 136-page manuscript; it holds 十精 and 太乙命法 material, no dated 時計 example and no palace-number 陰局 table; shi_jia floor still 0/3; paused on BLK-002. |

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

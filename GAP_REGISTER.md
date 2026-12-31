# Gap Register

Tracked gaps, ambiguities, severities and statuses.

Severity vocabulary: `CORE_STRUCTURAL` · `LINEAGE_DISPUTED` · `BOUNDARY_PRECISION` · `INFORMATIVE` (does not affect outputs).
Status vocabulary: `OPEN` · `BLOCKED` · `EVIDENCE_GATHERED` (hypothesis supported, not yet normative) · `CLOSED`.

| ID | Scale | Summary | Severity | Status | Notes |
|----|-------|---------|----------|--------|-------|
| GAP-001 | shi_jia | Primary-text worked-example floor: open witnesses give 0 fully date-anchored `shi_jia` examples (1 partial: 金鏡 卷一 陰遁二十七局, year not stated) against proposed N = 3. | CORE_STRUCTURAL | BLOCKED | BLK-001 in RUN_STATE.yaml. Resume by a non-empty drop-in + CLEARED, or a user-set lower `min_primary_vectors.shi_jia`. |
| GAP-002 | both | 上元積年 counting convention: 金鏡 開元 1,937,281 @724 (1-based) vs 統宗 10,155,219 @1303 and 景祐 10,154,950 @1034 (0-based, elapsed); meaning of 筭外. | LINEAGE_DISPUTED | EVIDENCE_GATHERED | APP-002. Scratch audit: same 太歲, 局 (724→49, 1034→71, 1303→52), 紀 and all 17 dated 八門 examples under the two notations. 卷三 五子元 line "積三萬一筭" is corrupt. Next: write one normative clause for elapsed count E and the 1-based/0-based mapping, then vectors under both profiles. |
| GAP-003 | both | 局-table transcription: 12 of 144 rows (陽39, 陽50; 陰11, 15, 25, 26, 27, 37, 43, 44, 46, 70) do not re-derive from the witness's own rules. | CORE_STRUCTURAL | OPEN | APP-004. Next: read the djvu page scans (Index:文淵閣四庫全書_0810冊.djvu, Page 886–890) for each row; then 統宗 卷十八 if it becomes available. |
| GAP-004 | shi_jia | 陰局27 主算: table 39 vs 卷一 worked example 29 (rule gives 29). | CORE_STRUCTURAL | OPEN | APP-001. Tier-1 worked example + rule agree on 29; confirm on scan before selecting. |
| GAP-005 | nian_jia | Year rollover for 歲計 (立春 / 冬至 / 正月朔): the base witness counts 歲 from 天正冬至 for 時計 and never states the 歲計 boundary. | CORE_STRUCTURAL | OPEN | Must become a parameter in the Boundary Contract with a cited default. |
| GAP-006 | shi_jia | 時計 epoch and constants: 金鏡 mean-冬至 constants are garbled in OCR (全數 / 闕 / 氣法); 統宗 uses 授時-type 歲實 3,835,046.25/10,500 and 半辰法 437.5. Whether the Port supplies true 冬至 instants or the kernel recomputes mean 冬至 is undecided. | CORE_STRUCTURAL | OPEN | Needs ADR on Port boundary; likely two `boundary_params` options with one cited default. |
| GAP-007 | shi_jia | 陰局 天目 start rule (命起吕申，大炅/和德 重留) is explicit only in 統宗 卷一 (tier 2); 金鏡 lists "推隂陽二遁時計天目法" in its 卷一 table of contents, but the body text was not found in the captured page. | CORE_STRUCTURAL | OPEN | 陰局 table rows agree with the 統宗 rule (scratch audit). Look for the missing 金鏡 body passage on the scans. |
| GAP-008 | both | Eye terminology: 卷二 calls 上目 = 始擊 (客) and 下目 = 文昌 (主); 卷三 table header says 天目/地目; a 卷四 example appears to swap roles. | INFORMATIVE | OPEN | Glossary fixes role-based ids (`tianmu`=文昌=host, `shiji`=客目=guest); confirm no rule depends on the 上/下 naming. |
| GAP-009 | both | Flag inventory: the mission names 破 (po), but the base witness defines 迫 (pò, press) and no 破 rule; it also defines 關, 對, 四郭固, 四郭杜, 執提, 提挾. | CORE_STRUCTURAL | OPEN | Needs ADR fixing the flag set and each predicate's palace/position semantics (宮迫 vs 辰迫, 前/後 direction). |
| GAP-010 | both | 大將/參將 placement edge cases: "若得十置一 / 二十四棄二十置四", 算 = 10/20/30/40, 中五 (陰局1 prints 主算5 → 大將5 參將5), parity classes 單/重/和. | CORE_STRUCTURAL | OPEN | Only 局1 rows print 大將/參將; derive rule from 卷二 第七/第八 + worked example PEX-S-001. |
| GAP-011 | nian_jia | Scope of annual variant 太乙 (五福, 君基, 臣基, 民基, 大遊, 小遊, 四神, 天乙, 地乙, 直符, 十精…) in `ChartState`. | INFORMATIVE | OPEN | Mission names none of them; propose excluding from Tier 1 by ADR unless the user wants them. |
| GAP-012 | both | 定算 / 定大將 / 定參將 are not in the base witness (統宗 卷六: 客定計目大將，本經元無). | CORE_STRUCTURAL | OPEN | Mission requires Ding-Suan in the kernel; needs a sourced rule (統宗 or later) and an ADR scoping it to `tongzong_dade`, or a mission-scope decision. |
| GAP-013 | both | Historical calendar bridge: era-name errors in witness lists (龍朔 attributed to 高祖; 統宗 "中統元年甲子" = 1264 not 1260; "至元和年" = 至和元年; "豎正和" = 政和). | INFORMATIVE | OPEN | APP-005. Affects vector inputs, not kernel rules. Bridge must map 年號+year → proleptic astronomical year with apparatus refs. |
| GAP-014 | both | OCR integrity: all captured text is unproofread OCR (Wikisource 未校對; 識典古籍 AI OCR). Observed glyph risks: 戊/戌, 己/已/巳, 二/三, 武/威, 千/十. | CORE_STRUCTURAL | OPEN | APP-003. Every output-affecting passage needs a scan-level check before leaving PROVISIONAL. |
| GAP-015 | both | Reference oracle not yet consulted (kintaiyi). | INFORMATIVE | OPEN | Run differential once kernel pseudocode exists; oracle can never override tiers 1–3. |

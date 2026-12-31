# ADR-0001: Base witness (底本) for `nian_jia`

- Status: ACCEPTED (RUN-0001, 2026-12-31). Immutable; superseded only by an explicit `SWITCH_LINEAGE` resolution.
- Scale: `nian_jia` (年家, 歲計)

## Decision
The base witness for `nian_jia` is **太乙金鏡式經 (唐 王希明), 文淵閣四庫全書本**, read through the Wikisource transcription of 冊0810 (`SRC-JJ-WS`), restricted to its **開元 layer** (the text 王希明 dates to 開元十二年甲子, 724 CE). The 宋 景祐 interpolation in 卷七 is treated as belonging to the alternative profile `tongzong_dade` (ADR-0003), not to the base reading.

## Why
1. It is the oldest complete Tai-Yi manual that survives in open access, and the 統宗寶鑑 describes itself as an expansion of it (四庫總目 卷111: 大約本王希明金鏡式經而推擴之), so both candidate witnesses are one lineage.
2. It states every annual rule the kernel needs in algorithmic form (積年, 太歲, 六紀, 太乙所在, 天目 18-cycle with doubled 陰德/大武, 計神, the 算 rule with a worked example, the flag definitions, 八門) and prints the full 72-row 陽局 table.
3. Its own worked figures cohere: 積年 1,937,281 at 724 → 甲子, 第三紀, 局 49, 開門; the 帝王年紀 list agrees with the 紀 rule; and 132 of 144 局-table rows re-derive from its stated rules (scratch audit, RUN-0001). The 12 non-conforming rows are logged (APP-003, APP-004) and not silently corrected.

## Consequences
- Every `nian_jia` normative clause must cite a `SRC-JJ-WS` passage, or a same-lineage tier-2 witness where the base is silent, with an apparatus entry.
- The base text is unproofread OCR. No table row or formula may leave `PROVISIONAL` until it is checked against the page scans (GAP-014).
- 定算 / 定大將 are absent from the base witness (統宗 卷六: 客定計目大將，本經元無). Including them needs a further ADR (GAP-012).

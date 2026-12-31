# Delta from tradition (INFORMATIVE)

What this draft gives up or leaves out compared with a reading done straight from the books, which chart fields each
item touches, and how much it matters to a reading. Kept current by each run; as of RUN-0010 (2026-12-31).

Importance: **High** = can change the chart itself or leave a whole scale unchecked; **Medium** = can change a judgment
an interpreter would draw (who is favoured, an omen present or absent); **Low** = edge cases or labels.

## Decisions taken on the user's word

| Item | Decided | Fields affected | Effect on a reading | Importance |
|---|---|---|---|---|
| Hourly vector floor set to 0 | RUN-0003, `min_primary_vectors.shi_jia` | the whole shi_jia (時計) chart | No dated hourly example exists in the open witnesses, so nothing in an hourly chart is checked against the books. The shi_jia adapter has no NORMATIVE clause yet, and the three 陰遁 kernel branches (K2–K4) are exercised by no vector. An hourly chart from this draft is unverified. | High |
| 和/不和 by the 統宗 count lists | RUN-0007, ADR-0004 | `zhu_suan_class`, `ke_suan_class`, `zhu_suan_he`, `ke_suan_he` | 3 of the 13 verdicts printed in 金鏡 and 統宗 come out the other way (金鏡 陰局37 主一和; 統宗 甘露五年 客二七不和; 統宗 武德二年 主單一和), and 太乙秘書's habit of calling some single-digit counts 和 is not followed. The stated positional (張良) test is not emitted. Where 和/不和 decides which side is favoured, a reader following 秘書 or the positional test will sometimes disagree. | Medium |
| 定算 for the 統宗 profile only | RUN-0009, ADR-0005 | `ding_ji_mu`, `ding_suan`, `ding_da_jiang`, `ding_can_jiang` | A 金鏡-profile chart has no 定算 at all, so the guest's "second look" (重審為客) is missing there. Under 統宗 it rests on the method text alone: no dated example states a 定算. | Medium |
| 門具將發 from the printed 金鏡 table | RUN-0010, K12 (plan the user approved) | `zhu_men_ju_jiang_fa` (金鏡 profile only) | 13 of 128 printed cells disagree with the simple reading of the table, and several look shifted by one cell in the print; they are kept as printed. 3 blank cells are filled by the reading. Under 統宗 the field is absent, because 統宗 defines 門具 by gate positions. | Low–Medium |

## Readings chosen where the witnesses disagree (apparatus)

| Item | Where | Fields affected | Effect | Importance |
|---|---|---|---|---|
| 局 table cells that contradict the witness's own rules | GAP-003, APP-001/004 | `board` counts for 陰局 70 (still open) and the 3 cells replaced in RUN-0004 (陰27, 陽39, 陽50) | For those 局, the count (and so the generals and flags) follows the rule, not the printed table. 陰局 70 is unsettled. | Medium (few 局) |
| 内/外 orientation | APP-009 | flags `*_wai`/`*_nei` | One dated 統宗 example (建安十八年) and 秘書 陽4 swap inner and outer; the draft follows the other 21 examples. | Low |
| 提挾 by 李淳風 only | K8.6, APP-011 | flags `xie_*` | The wider readings (張良: the guest eye also flanks, Tai-Yi can be flanked; 秘書: Tai-Yi's palace can be flanked) are not used. The draft flags 挾 in many charts where the books print none; the books label 挾 only now and then. | Low |
| 金鏡 上和 三十三 read as 三十六 | ADR-0004 | count classes | Follows 統宗 and 秘書; 金鏡's own page has the slip. | Low |

## Rules resting on thin evidence

| Item | Where | Fields affected | Effect | Importance |
|---|---|---|---|---|
| Zero-units 大將 for counts 20 and 40 | K7.1, APP-007 | `*_da_jiang`, `*_can_jiang` and their flags | Rests on analogy with 10 and 30; no example prints a count of 20 or 40 with its general. | Low |
| PROVISIONAL clauses and OCR-grade table cells | RUN_STATE metrics | most board fields | 33 clauses are PROVISIONAL and 143 table cells are unproofread OCR not yet checked against the page images. A wrong cell would change a board for one 局. | Medium |
| Board rows reached by vectors | GAP-016 | `board` | 24 of 72 陽局 rows are reached by dated vectors; the rest are checked only by the kernel sweep against the transcribed tables. | Medium |

## Not in the spec yet (a reading done from the books would have these)

| Item | Gap | Effect | Importance |
|---|---|---|---|
| Year boundary (立春 / 冬至 / 正月朔) | GAP-005 | A date near New Year can land in the wrong 歲, which changes every field of the annual chart. Vectors name the 歲 directly to avoid it. | High |
| Hourly (時計) rules | GAP-001, 006, 007 | No normative hourly chart at all (see above). | High |
| 四郭固, 四郭杜, 執提 | GAP-009 | Major omens a reader would look for are absent. 執提 also needs the 八門 placement. | Medium |
| 門具/將發 under the 統宗 profile; the guest side's 門具 | GAP-009, APP-012 | A 統宗 reader gets no 門具將發; the guest side is not given at all. | Medium |
| 長/短 and 無地/無人 (三才) count classes | GAP-017 notes | Labels a reader uses to weigh a count; 統宗's text for 無地/無人 is garbled. | Low–Medium |
| Annual variant 太乙 (五福, 君基, 大遊, 小遊 …) | GAP-011 | Not part of the mission; a fuller reading would use them. | Out of scope |
| Labels not emitted: 掩 of 天目, 關 between an eye and a general, 二目關 | K8.5 | Occasional labels in the books are missing. | Low |

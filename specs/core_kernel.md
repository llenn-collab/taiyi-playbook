# Core Kernel

Shared Tai-Yi mechanics for both scales: the 16-position ring, palace geometry, and the board that a
(`ju`, `dun`) pair determines. Scale adapters (`specs/adapters/`) produce `ju` and `dun`; the kernel never
reads a date.

- Spec status: RUN-0003 draft. Clauses below are NORMATIVE unless tagged INFORMATIVE.
- Keywords: MUST / SHOULD as in RFC 2119. An INFORMATIVE note never changes an output.
- Every clause carries `source_id`, `juan_passage`, `evidence_tier`, `confidence`. All confidences are
  `PROVISIONAL` until the witness text is scan-checked (GAP-014).
- Identifiers in backticks resolve in `glossary.yaml`.

## K0. Inputs and outputs

**K0.1 NORMATIVE.** The kernel input is `ju` (integer 1–72) and `dun` (`yang_dun` | `yin_dun`).
The kernel output is the `board` object of `ChartState`: `taiyi_palace`, `tianmu`, `jishen`, `shiji`,
`zhu_suan`, `ke_suan`. The generals (`zhu_da_jiang` …) and configuration flags are NOT yet specified
(GAP-010, GAP-009) and MUST NOT be emitted by an implementation claiming conformance to this draft.
- provenance: structural decision; see ADR-0001/0002.

## K1. Ring and palaces

**K1.1 NORMATIVE.** The ring has 16 positions with `ring_index` 0–15 in the order of
`tables/sixteen_spirits.yaml`. "Forward" means increasing `ring_index` modulo 16.
- source_id: SRC-JJ-WS · juan_passage: 卷二 推十六神所主法 · evidence_tier: 1 · confidence: PROVISIONAL

**K1.2 NORMATIVE.** Eight ring positions are `zheng_gong` and carry a palace number
(地主 8, 和德 3, 高叢 4, 大炅 9, 大威 2, 大武 7, 太蔟 6, 陰德 1); the other eight are `jian_shen`.
Function `palace_at(i)` returns that number, or null for a `jian_shen`. `ring_of_palace(p)` is its inverse.
- source_id: SRC-JJ-WS · juan_passage: 卷二 推九宫所主法 (一宫在乾 … 九宫在巽) + 推十六神所主法 · evidence_tier: 1 · confidence: PROVISIONAL

## K2. Tai-Yi palace

**K2.1 NORMATIVE.**
```
k = (ju - 1) mod 24
taiyi_palace = taiyi_palace_sequence[dun][ floor(k / 3) ]      # tables/kernel_cycles.yaml
```
- source_id: SRC-JJ-WS · juan_passage: 卷一 積太乙所在法 (…以太乙小周法二十四除之又不盡以三約之為宫數…命起一宫順行八宫不遊中五); 卷一 推冬夏二至以後太乙所在法 (隂遁命起九宫𨒫行) · evidence_tier: 1 · confidence: PROVISIONAL
- NOTE (INFORMATIVE): the witness applies the rule to the remainder of 積年 (or 積時); since 72 is a multiple of 24 the
  remainder and `ju` select the same palace. Table check: 144/144 rows agree.

## K3. Heavenly Eye (`tianmu`, 文昌)

**K3.1 NORMATIVE.**
```
tianmu = tianmu_cycle[dun][ (ju - 1) mod 18 ]                    # tables/kernel_cycles.yaml
```
- yang: source_id: SRC-JJ-WS · juan_passage: 卷一 推天目所在法 · evidence_tier: 1 · confidence: PROVISIONAL
- yin: source_id: SRC-TZ-SDG-A · juan_passage: 卷一 求四計天文昌所在 · evidence_tier: 2 · confidence: PROVISIONAL (GAP-007)
- NOTE (INFORMATIVE): table check 144/144 rows agree.

## K4. Reckoning Spirit (`jishen`)

**K4.1 NORMATIVE.**
```
start = branch_order.index(jishen_start[dun].start_branch)       # yang: 寅 (2), yin: 申 (8)
jishen = branch_order[ (start - (ju - 1)) mod 12 ]
```
- source_id: SRC-JJ-WS · juan_passage: 卷一 推計神所在法 (命起寅宫𨒫行十二辰); 卷一 推隂陽二遁時計計神法 (隂遁命起申) · evidence_tier: 1 · confidence: PROVISIONAL
- NOTE (INFORMATIVE): the witness reduces 積年 by 60 before counting; 72 and 360 are multiples of 12, so this equals the `ju` form.
  Table check 144/144 (陽局 41's "戊" read as 戌, APP-003).

## K5. Initial Strike (`shiji`, 客目)

**K5.1 NORMATIVE.** Place `jishen` on the position of 和德 and read off where `tianmu` lands:
```
shift = ring_index(he_de) - branch_ring_index[jishen]            # 和德 = 2
shiji = spirit_at( (ring_index(tianmu) + shift) mod 16 )
```
- source_id: SRC-JJ-WS · juan_passage: 卷二 推太乙運式法 第五 (以計神加和徳宫求文昌所臨宫) · evidence_tier: 1 · confidence: PROVISIONAL
- corroboration: SRC-TZ-SDG-B 卷六 明始擊加臨二十八舍 (古法常以計神加和德，視始擊所臨之下)
- NOTE (INFORMATIVE): the reading "rotate the ring so 計神 sits on 和德; 始擊 is the position 文昌 then occupies" is an interpretation of a terse rule; it reproduces 141/144 table rows (陰局 37, 43, 44 differ; GAP-003).

## K6. Counts (`zhu_suan`, `ke_suan`)

**K6.1 NORMATIVE.** `count(e, t)` sums palace numbers moving forward from eye position `e` up to, but not including,
the Tai-Yi position `t = ring_of_palace(taiyi_palace)`:
```
function count(e, t):
    if e == t: return palace_at(t)                                # see K6.2
    s = palace_at(e) if palace_at(e) != null else 1               # 天目在正宫則按本數; 間神則加一數
    i = (e + 1) mod 16
    while i != t:
        s += palace_at(i) if palace_at(i) != null else 0          # passing 間神 add nothing
        i = (i + 1) mod 16
    return s
zhu_suan = count(ring_index(tianmu), t)
ke_suan  = count(ring_index(shiji),  t)
```
- source_id: SRC-JJ-WS · juan_passage: 卷二 推太乙運式法 第六–第八 (各視天目所在宫而行筭若天目在正宫則按本數若天目間神則加一數而行筭至太乙宫止矣) with its worked example (太乙在九宫大義為天目 … 計得十六) · evidence_tier: 1 · confidence: PROVISIONAL

**K6.2 NORMATIVE.** When the eye stands on the Tai-Yi palace itself the count is that palace's number.
- source_id: SRC-JJ-WS · juan_passage: 卷三 陽局立成 rows 11 (主算 4) and 34 (客算 4); 隂局立成 row 63 (客算 4) · evidence_tier: 1 · confidence: PROVISIONAL
- NOTE (INFORMATIVE): inferred from table rows; no prose statement found.

**K6.3 NORMATIVE.** The same forward direction applies under `yin_dun`.
- source_id: SRC-JJ-WS · juan_passage: 卷三 隂局立成 (rows agree with forward counting); 卷一 worked example 隂遁二十七局 主筭得二十九 · evidence_tier: 1 · confidence: PROVISIONAL
- NOTE (INFORMATIVE): applied to each row's own printed eyes, `count` reproduces the printed 主算 and 客算 in 134/144 rows; the 10 disputed rows (陽 39, 50; 陰 11, 15, 25, 26, 27, 37, 46, 70) are GAP-003/GAP-004.

## K7. Pending (not yet normative)

| Topic | Gap |
|---|---|
| 主/客 大將 and 參將 placement (若得十置一 …), 中五 case | GAP-010 |
| 定算 / 定大將 / 定參將 | GAP-012 |
| Flags 掩 擊 迫 囚 關 格 對 四郭固 四郭杜 執提 提挾 | GAP-009 |
| 陰陽和不和 classes | GAP-010 |

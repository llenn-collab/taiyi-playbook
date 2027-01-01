# Core Kernel

Shared Tai-Yi mechanics for all four scales: the 16-position ring, palace geometry, and the board that a
(`ju`, `dun`) pair determines. Scale adapters (`specs/adapters/`) produce `ju` and `dun`; the kernel never
reads a date.

- Spec status: RUN-0023. Clauses below are NORMATIVE unless tagged INFORMATIVE.
- Keywords: MUST / SHOULD as in RFC 2119. An INFORMATIVE note never changes an output.
- Every clause carries `source_id`, `juan_passage`, `evidence_tier`, `confidence`. A clause is
  `VERIFIED_PRIMARY` once its passage has been read on a page image, and `PROVISIONAL` until then.
- Identifiers in backticks resolve in `specs/glossary.yaml`.

## K0. Inputs and outputs

**K0.1 NORMATIVE.** The kernel input is `ju` (integer 1–72) and `dun` (`yang_dun` | `yin_dun`).
The kernel output is the `board` object of `ChartState`: `taiyi_palace`, `tianmu`, `jishen`, `shiji`,
`zhu_suan`, `ke_suan`, `zhu_da_jiang`, `zhu_can_jiang`, `ke_da_jiang`, `ke_can_jiang` (K7, RUN-0004)
and `flags` (K8, RUN-0005); under `jinjing_kaiyuan` only `zhu_men_ju_jiang_fa` (K12, RUN-0010); `si_guo_gu` (K8.7,
RUN-0011); `si_guo_du` (K8.8, RUN-0012); the count classes (K9); and under `tongzong_dade` only, 定算 (K11) and the gate
verdicts (K13). Under `scale` = `shi_jia` K12 is not emitted (shi_jia.md S3.1).
- provenance: structural decision; see ADR-0001/0002.

## K1. Ring and palaces

**K1.1 NORMATIVE.** The ring has 16 positions with `ring_index` 0–15 in the order of
`tables/sixteen_spirits.yaml`. "Forward" means increasing `ring_index` modulo 16.
- source_id: SRC-JJ-WS · juan_passage: 卷二 推十六神所主法 · evidence_tier: 1 · confidence: VERIFIED_PRIMARY · scan_check: RUN-0016 Page 878–879

**K1.2 NORMATIVE.** Eight ring positions are `zheng_gong` and carry a palace number
(地主 8, 和德 3, 高叢 4, 大炅 9, 大威 2, 大武 7, 太蔟 6, 陰德 1); the other eight are `jian_shen`.
Function `palace_at(i)` returns that number, or null for a `jian_shen`. `ring_of_palace(p)` is its inverse.
- source_id: SRC-JJ-WS · juan_passage: 卷二 推九宫所主法 (一宫在乾 … 九宫在巽) + 推十六神所主法 · evidence_tier: 1 · confidence: VERIFIED_PRIMARY · scan_check: RUN-0016 Page 877–879

## K2. Tai-Yi palace

**K2.1 NORMATIVE.**
```
k = (ju - 1) mod 24
taiyi_palace = taiyi_palace_sequence[dun][ floor(k / 3) ]      # tables/kernel_cycles.yaml
```
- source_id: SRC-JJ-WS · juan_passage: 卷一 積太乙所在法 (…以太乙小周法二十四除之又不盡以三約之為宫數…命起一宫順行八宫不遊中五); 卷一 推冬夏二至以後太乙所在法 (隂遁命起九宫𨒫行) · evidence_tier: 1 · confidence: VERIFIED_PRIMARY · scan_check: RUN-0016 Page 865, 869
- NOTE (INFORMATIVE): the witness applies the rule to the remainder of 積年 (or 積時); since 72 is a multiple of 24 the
  remainder and `ju` select the same palace. Table check: 144/144 rows agree.

## K3. Heavenly Eye (`tianmu`, 文昌)

**K3.1 NORMATIVE.**
```
tianmu = tianmu_cycle[dun][ (ju - 1) mod 18 ]                    # tables/kernel_cycles.yaml
```
- yang: source_id: SRC-JJ-WS · juan_passage: 卷一 推天目所在法 · evidence_tier: 1 · confidence: VERIFIED_PRIMARY · scan_check: RUN-0016 Page 865
- yin: source_id: SRC-JJ-WS · juan_passage: 卷三 隂局天目地目計神主客大小將立成, 天目 column (all 72 rows read on Pages 888–890 in RUN-0015; K3.1 reproduces every row) and 卷一 求隂遁太乙直使之法 (天目 at each 紀 start, Page 870) · evidence_tier: 1 · confidence: VERIFIED_PRIMARY · scan_check: RUN-0017
- corroboration (yin): SRC-TZ-SDG-A 卷一 求四計天文昌所在, which states the rule in words (GAP-007)
- NOTE (INFORMATIVE): table check 144/144 rows agree.

## K4. Reckoning Spirit (`jishen`)

**K4.1 NORMATIVE.**
```
start = branch_order.index(jishen_start[dun].start_branch)       # yang: 寅 (2), yin: 申 (8)
jishen = branch_order[ (start - (ju - 1)) mod 12 ]
```
- source_id: SRC-JJ-WS · juan_passage: 卷一 推計神所在法 (命起寅宫𨒫行十二辰); 卷一 推隂陽二遁時計計神法 (隂遁命起申) · evidence_tier: 1 · confidence: VERIFIED_PRIMARY · scan_check: RUN-0016 Page 865, 869
- NOTE (INFORMATIVE): the witness reduces 積年 by 60 before counting; 72 and 360 are multiples of 12, so this equals the `ju` form.
  Table check 144/144 (陽局 41's "戊" read as 戌, APP-003).

## K5. Initial Strike (`shiji`, 客目)

**K5.1 NORMATIVE.** Place `jishen` on the position of 和德 and read off where `tianmu` lands:
```
shift = ring_index(he_de) - branch_ring_index[jishen]            # 和德 = 2
shiji = spirit_at( (ring_index(tianmu) + shift) mod 16 )
```
- source_id: SRC-JJ-WS · juan_passage: 卷二 推太乙運式法 第五 (以計神加和徳宫求文昌所臨宫) · evidence_tier: 1 · confidence: VERIFIED_PRIMARY · scan_check: RUN-0016 Page 879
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
- source_id: SRC-JJ-WS · juan_passage: 卷二 推太乙運式法 第六–第八 (各視天目所在宫而行筭若天目在正宫則按本數若天目間神則加一數而行筭至太乙宫止矣) with its worked example (太乙在九宫大義為天目 … 計得十六) · evidence_tier: 1 · confidence: VERIFIED_PRIMARY · scan_check: RUN-0016 Page 879

**K6.2 NORMATIVE.** When the eye stands on the Tai-Yi palace itself the count is that palace's number.
- source_id: SRC-JJ-WS · juan_passage: 卷三 陽局立成 rows 11 (主算 4) and 34 (客算 4); 隂局立成 row 63 (客算 4) · evidence_tier: 1 · confidence: VERIFIED_PRIMARY · scan_check: RUN-0016 Page 886–890 (table rows, RUN-0015)
- NOTE (INFORMATIVE): inferred from table rows; no prose statement found.

**K6.3 NORMATIVE.** The same forward direction applies under `yin_dun`.
- source_id: SRC-JJ-WS · juan_passage: 卷三 隂局立成 (rows agree with forward counting); 卷一 worked example 隂遁二十七局 主筭得二十九 · evidence_tier: 1 · confidence: VERIFIED_PRIMARY · scan_check: RUN-0016 Page 886–890 (table rows, RUN-0015)
- NOTE (INFORMATIVE): applied to each row's own printed eyes, `count` reproduces the printed 主算 and 客算 in 134/144 rows; the 10 disputed rows (陽 39, 50; 陰 11, 15, 25, 26, 27, 37, 46, 70) are GAP-003/GAP-004. RUN-0004 checked all of them on the 文淵閣 page images: each prints exactly as transcribed, so the disagreement is in the witness's table, not in the OCR. The rule reading is independently attested for 陽 39 (統宗 卷四 唐大中十二年 主筭得三十五), 陽 50 (統宗 卷四 漢元始五年 主筭得十六) and 陰 27 (金鏡 卷一 worked example 主筭得二十九).

## K7. Generals (`zhu_da_jiang`, `zhu_can_jiang`, `ke_da_jiang`, `ke_can_jiang`)

**K7.1 NORMATIVE.** A count `c` (1 ≤ `c` ≤ 40) places its great general (大將) by its units digit; when the units digit is 0 the tens digit is used instead:
```
function da_jiang(c):
    u = c mod 10
    return u if u != 0 else floor(c / 10)                         # 若得十置一; 二十四棄二十置四
zhu_da_jiang = da_jiang(zhu_suan)
ke_da_jiang  = da_jiang(ke_suan)
```
- source_id: SRC-JJ-WS · juan_passage: 卷二 推太乙運式法 第七–第八 (第七詳置筭之數以定主客大將之宫 第八論主客置筭若得十置一若得二十四棄二十置四餘皆以例而推之) · evidence_tier: 1 · confidence: VERIFIED_PRIMARY
- corroboration: SRC-JJ-WS 卷一 推太公考時法 (主筭得二十九主大將在九宫 … 客筭得單四客大將在四宫); 卷三 陽局立成 row 1 (主筭七 → 七坤; 客筭十三 → 三艮) and 隂局立成 row 1 (主筭五 → 五); SRC-TZ-SDG-A 卷四, 21 dated 歲計 examples (e.g. 晋太元十年乙酉 主筭得三十 主大將三宫; 後梁龍德二年 客筭得單十 客參將三宫, i.e. 客大將一宫).
- NOTE (INFORMATIVE): attested values of the zero-units branch are 10 → 1 (卷二 rule text; 統宗 龍德二年) and 30 → 3 (統宗 太元十年). 20 → 2 and 40 → 4 are stated outright in 統宗 卷二 (SRC-TZ-IA 02094393.cn n75, 以九去之), and a worked hour chart prints 客算 四十 with 大將 四宮 (卷十九 n111–n112), closing APP-007. A units digit of 5 places the general in 中五 (隂局 row 1 prints 五五五); the board then has no gate for that general (統宗 卷四 records 主筭得二十五 together with 八門杜).

**K7.2 NORMATIVE.** The deputy general (參將) is three times the great general's palace number, reduced to its units digit:
```
zhu_can_jiang = (3 * zhu_da_jiang) mod 10
ke_can_jiang  = (3 * ke_da_jiang)  mod 10
```
- source_id: SRC-TZ-SDG-B · juan_passage: 卷六 明主大將主參將所主之術 (主參將者大將宫數故三因取之入宫) and 明客大將客參將所主之術 (客參將者在大將之前故三因取之) · evidence_tier: 2 · confidence: VERIFIED_PRIMARY
- corroboration: SRC-JJ-WS 卷一 推太公考時法 (主大將九 → 主參將七; 客大將四 → 參將二); 卷三 陽局 row 1 (七 → 一乾; 三 → 九巽), 隂局 row 1 (五 → 五); SRC-TZ-SDG-A 卷四 (15 dated examples with both generals stated, all consistent).
- NOTE (INFORMATIVE): because `da_jiang` is 1..9, `3 * da_jiang` is never a multiple of 10, so `can_jiang` is always 1..9; 5 maps to 5.

## K8. Positional flags (`flags`)

**K8.0 NORMATIVE (structure).** `board.flags` is an object with exactly six keys, `tianmu`, `shiji`, `zhu_da_jiang`,
`zhu_can_jiang`, `ke_da_jiang`, `ke_can_jiang`. Each value is the array of flag tokens that actor carries, without
duplicates, sorted by code point. An actor with no flag carries `[]`. Positions are ring indices (K1): `tianmu` and
`shiji` stand at their spirit's index; a general stands at `ring_of_palace` of its palace; a general in 中五 (palace 5)
has no ring position and carries no flag. `R = ring_of_palace(taiyi_palace)` and, for an actor at position `p`,
`d = (p - R) mod 16`.
- provenance: structural decision (CQRS read model; one token list per actor keeps vectors able to assert a stated subset).

**K8.1 NORMATIVE.** Direction: a position ahead of Tai-Yi in ring order is 外 (token suffix _wai), behind it 内
(suffix _nei). `d = 1` or `2` is ahead; `d = 15` or `14` is behind. `d = 1, 15` is a 辰 step (infix _chen_);
`d = 2, 14` is a 宫 step (infix _gong_).
- source_id: SRC-JJ-WS · juan_passage: 卷三 推迫法 (下目在太乙前一辰為外辰迫在後一辰為内辰迫在太乙前一宫為外宫迫後一宫為内宫迫) · evidence_tier: 1 · confidence: VERIFIED_PRIMARY · scan_check: RUN-0016 Page 882
- corroboration: SRC-TZ-SDG-A 卷四 dated 歲計 examples whose stated 内/外 all follow ring order (漢元始五年, 漢元平元年, 秦辛卯, 唐天祐二年, 後唐同光元年, 漢元狩四年, 晋太元十年); SRC-TYMS-WS 陽局 2, 7, 10, 12, 14, 15, 20, 21.
- NOTE (INFORMATIVE): two printed examples swap 内 and 外 (統宗 卷四 漢建安十八年; 秘書 陽局 4); APP-009.

**K8.2 NORMATIVE.** `shiji` (始擊, the guest eye):
| condition | token |
|---|---|
| `d = 0` | `yan` (掩 Tai-Yi) |
| `d = 1` / `15` | `ji_chen_wai` / `ji_chen_nei` (辰擊) |
| `d = 2` / `14` | `ji_gong_wai` / `ji_gong_nei` (宫擊) |
| `d = 8` | `ge` (格) |
| same position as `zhu_da_jiang` / `zhu_can_jiang`, not on Tai-Yi | `yan_zhu_da_jiang` / `yan_zhu_can_jiang` (掩 a host general) |
- source_id: SRC-JJ-WS · juan_passage: 卷三 推掩法 (始擊將臨太乙宫謂之掩 … 掩主大將), 推擊法 (太乙所在宫客目在太乙前一辰為前擊 … 前一宫為外宫擊), 推格法 (客目大小將與太乙對宫為格) · evidence_tier: 1 · confidence: VERIFIED_PRIMARY · scan_check: RUN-0016 Page 882–883
- corroboration: SRC-TZ-SDG-A 卷四 (秦二世 甲午 始擊臨和德犯太乙宫爲掩; 後唐同光元年 始擊在地主内宫擊; 漢元狩四年 始擊在大神爲擊; 王希明金鏡云 … 若參將被掩); SRC-TYMS-WS 陽局 1 (始擊將大武掩主大將), 12, 15, 70, 72.

**K8.3 NORMATIVE.** `tianmu` (文昌, the host eye):
| condition | token |
|---|---|
| `d = 0` | `qiu` (囚) |
| `d = 1` / `15` | `po_chen_wai` / `po_chen_nei` (辰迫) |
| `d = 2` / `14` | `po_gong_wai` / `po_gong_nei` (宫迫) |
| `d = 8` | `dui` (對) |
- source_id: SRC-JJ-WS · juan_passage: 卷三 推迫法, 推囚法 (文昌將并主客大小四將俱與太乙同宫總名曰囚), 推對法 (下目文昌將與太乙衝而相當者為對) · evidence_tier: 1 · confidence: VERIFIED_PRIMARY · scan_check: RUN-0016 Page 882–883
- corroboration: SRC-TZ-SDG-A 卷四 (唐天復二年 文昌在高叢犯太乙宫曰囚; 秦辛卯 文昌在天道外辰迫; 後唐天福五年 文昌在大炅與太乙相衝爲對).

**K8.4 NORMATIVE.** Each general (`zhu_da_jiang`, `zhu_can_jiang`, `ke_da_jiang`, `ke_can_jiang`) with a ring position:
| condition | token |
|---|---|
| `d = 0` | `qiu` (囚) |
| `d = 2` / `14` | `po_gong_wai` / `po_gong_nei` (宫迫) |
| `d = 8` | `ge` (格) |
| same palace as a general of the other side | `guan_<that general>` (關), e.g. `guan_ke_da_jiang` |
- source_id: SRC-JJ-WS · juan_passage: 卷三 推迫法 (主客大小四將在太乙左右為迫), 推囚法, 推格法 (客目大小將與太乙對宫為格), 推闗法 (主客大小將同宫數齊皆為闗) · evidence_tier: 1 · confidence: VERIFIED_PRIMARY · scan_check: RUN-0016 Page 882–883
- corroboration: SRC-TZ-SDG-B 卷六 明主大將主參將所主之術 (如與太乙同宫相對名曰格 — 格 for host generals; the base names 格 only for guest generals and is silent on host generals); SRC-TZ-SDG-A 卷四 (唐太和四年 爲之關囚; 梁乾化二年 主大將二宫格; 晋太元十年 客大將四宫内迫 … 客參將二宫外迫); SRC-TYMS-WS 陽局 1, 2, 7, 13–24.
- NOTE (INFORMATIVE): a general's position is always a palace (even ring index), so `d` is never 1 or 15 for a general.

**K8.6 NORMATIVE.** 提挾 (flanking). For each side `s` (`zhu` or `ke`), its flankers are the ring positions of its
大將, its 參將 and the Tai-Yi palace; generals on 中五 have no position (K8.0). A side flanks only the other side's
actors: `zhu` may flank `shiji`, `ke_da_jiang`, `ke_can_jiang`; `ke` may flank `tianmu`, `zhu_da_jiang`, `zhu_can_jiang`.
An actor at ring position `x` is flanked by side `s` when the positions `(x - step) mod 16` and `(x + step) mod 16` are
both flanker positions of `s` and at least one of them holds a general of `s`, where `step = 2` on a 正宮 (`x` even)
and `step = 1` on a 間神 (`x` odd; only eyes can stand there). The flanked actor's list gains `xie_<s>` on a 正宮
(提挾) or `xie_bi_<s>` on a 間神 (挾閉).
- source_id: SRC-JJ-WS · juan_passage: 卷三 推提挾法 (李淳風云：客主兩將或一將而共太乙挾客主目或大小將於正宮者為提挾；若客主二目臨間神，客主二將共太乙挾二目於間神謂之挾閉) · evidence_tier: 1 · confidence: VERIFIED_PRIMARY · scan_check: RUN-0016 Page 883
- corroboration: SRC-TYMS-WS 九宮… 大小將在主客目或太乙宮前后為挾; SRC-TZ-SDG-A 卷四 釋提挾 and 釋四郭杜, three dated examples that print 挾 (漢建安十八年 主大將 客挾; 晋寧康十年 客大將 主挾; 梁貞明四年 客大將 主挾), all reproduced (V-NJ-0303, V-NJ-0304, V-NJ-0312).
- NOTE (INFORMATIVE): the witnesses print 挾 only now and then, so most charts flagged here carry no printed 挾; no
  printed example contradicts the clause. Readings not adopted (APP-011): 張良's 客目 as a flanker, 秘書's Tai-Yi as a
  flanked target, and a side flanking its own actors.

**K8.7 NORMATIVE.** 四郭固 (`board.si_guo_gu`, boolean) is true when `tianmu` is 囚 (stands on the Tai-Yi palace)
and at least one of the following holds: a host general shares a palace with a guest general (關); `shiji` also stands
on the Tai-Yi palace (掩); or `ke_da_jiang` and `ke_can_jiang` share a palace. Generals on 中五 never count.
- source_id: SRC-JJ-WS · juan_passage: 卷三 推四郭固法 (四郭固者，文昌將囚太乙宮，至大將參將又相關，或客目臨之，或客大小將相關，皆四郭固也) · evidence_tier: 1 · confidence: VERIFIED_PRIMARY · scan_check: RUN-0016 Page 883
- corroboration: SRC-TZ-SDG-A 卷四 釋四郭固, 魏嘉平六年 (文昌囚於太乙宮 … 主大將與客大將俱在四宮) and 魏甘露五年 (文昌因(囚)乙宮 … 主大將七宮囚 … 客大將七宮囚), both reproduced (V-NJ-0320, V-NJ-0321).
- NOTE (INFORMATIVE): the third example under 釋四郭固 (唐乾符四年) has 文昌 off the Tai-Yi palace and prints no 固, so
  it neither supports nor contradicts the clause.

**K8.8 NORMATIVE.** 四郭杜 (`board.si_guo_du`, boolean) is true when, away from the Tai-Yi palace, `tianmu` shares a
palace with any general, or `zhu_da_jiang` shares a palace with `ke_da_jiang`. A `tianmu` on a 間神 has no palace and
cannot meet a general; generals on 中五 never count.
- source_id: SRC-JJ-WS · juan_passage: 卷三 郭杜法 (四郭杜者，為客參將與文昌將并，主大將與客大將并，兼之掩迫關格提挾，以出兵為閉杜不通) · evidence_tier: 1 · confidence: VERIFIED_PRIMARY · scan_check: RUN-0016 Page 883
- corroboration: SRC-TZ-SDG-A 卷四 釋四郭杜, three examples, all reproduced: 晋太元九年 (文昌 with 客大將 in 二宮; V-NJ-0322), 梁貞明四年 (文昌 with 主參將 in 三宮; V-NJ-0312, printed 局 二十九 for 二十七), and the 假令 庚子元 四十七局 (文昌 with 主大將 in 四宮).
- NOTE (INFORMATIVE): the definition names only 客參將 with 文昌; each dated example pairs 文昌 with a different general,
  so the clause takes any general (APP-013). It fires on 36 of the 144 boards.

**K8.5 INFORMATIVE.** Verification (scratch, ephemeral): these clauses reproduce every flag stated in 21 of the 22 dated
歲計 examples of 統宗 卷四 that give one; the exception swaps 内/外 (APP-009). Labels the witnesses also use but this
draft does not emit: 掩 of 天目 (秘書 陰局 67), 關 between an eye and a general (統宗 卷四 quoting 宋琨), 二目關
(文昌 with 始擊, 統宗 卷六), and 擊 used loosely for 掩 (統宗 卷四 晋太和五年).

## K9. Count classes, 和 and 三才 (ADR-0004, restored by ADR-0011)

**K9.1 NORMATIVE.** Each count `c` (1–40) has exactly one class, checked in this order:
```
function suan_class(c):
    if c mod 10 == 5:              return men_du                  # 八門杜塞
    if c <= 9:                     return wu_tian                 # 無天
    if c in {10, 30}:              return dan_yang                # 單陽
    if c in {20, 40}:              return gu_yin                  # 孤陰
    if c in {14, 18}:              return shang_he                # 上和
    if c in {23, 29, 32, 36}:      return ci_he                   # 次和
    if c in {12, 16, 21, 27, 34, 38}: return xia_he               # 下和
    if c in {33, 39}:              return chun_yang               # 純陽 (重陽)
    if c in {22, 26}:              return chun_yin                # 純陰 (重陰)
    if c in {11, 17}:              return yin_zhong_chong_yang    # 陰中重陽
    if c in {13, 19, 31, 37}:      return za_chong_yang           # 雜重陽
    if c in {24, 28}:              return za_chong_yin            # 雜重陰
zhu_suan_class = suan_class(zhu_suan)
ke_suan_class  = suan_class(ke_suan)
```
- source_id: SRC-TZ-IA · juan_passage: 卷三 明太乙主客陰陽不和之數術 and 明太乙陰陽相資爲用術 (上和 十四 十八; 次和 二十三 二十九 三十二 三十六; 下和 十二 十六 二十一 二十七 三十四 三十八; 重陽 三十三 三十九; 重陰 二十二 二十六; 陰中重陽 十一 十七; 雜重陽 十三 十九 三十一 三十七; 雜重陰 二十四 二十八; 筭中無十者爲無天 … 一二三四五六七八九) · evidence_tier: 2 · confidence: VERIFIED_PRIMARY · scan_check: RUN-0019 02094394.cn n5, n7, n11
- corroboration: SRC-JJ-WS 卷二 推隂陽和不和 (王希明 lists; page image Page 880 prints 三十三 in 上和 and omits 21 and 36, read as slips, ADR-0004); SRC-TYMS-WS 主客算 (identical lists, adding 一十 三十 單陽; 二十 四十 孤陰; 五 十五 二十五 三十五 八門杜塞); SRC-JJ-WS 卷三 立成 and SRC-TZ-SDG-A 卷四 (主筭得二十五 八門杜).
- decision: ADR-0004 (user resolution of DEV-002, SWITCH_LINEAGE).
- NOTE (INFORMATIVE): the order puts 八門杜 before 無天, so 5 is `men_du`. The classes cover 1–40 with no gaps or overlaps (INV-12).

**K9.2 NORMATIVE.** A count is 和 exactly when its class is `shang_he`, `ci_he` or `xia_he`:
`zhu_suan_he = zhu_suan_class in {shang_he, ci_he, xia_he}`, and likewise `ke_suan_he`.
- source_id: SRC-TZ-IA · juan_passage: 卷三 (二目筭得十四十八爲上和之筭 … 爲次和之筭 … 爲下和之筭) · evidence_tier: 2 · confidence: VERIFIED_PRIMARY · scan_check: RUN-0019 02094394.cn n5, n7, n11
- decision: ADR-0004.
- corroboration: the 和, 重陽 and 重陰 labels printed in the 144 立成 rows of 卷十八 (02094402.cn n65–n101) follow these lists, apart from 陰局31 客算二十八 (printed 和) and a few rows at 二十六.
- NOTE (INFORMATIVE): the positional test is K9.4, a separate field (APP-010). Printed verdicts that disagree with
  K9.2 are listed in ADR-0004 and APP-010.

**K9.3 NORMATIVE.** 三才. `zhu_suan_san_cai` and `ke_suan_san_cai` are arrays sorted by code point: `wu_tian` when `c <= 9`;
`wu_di` when the units digit is 1–4; `wu_ren` when it is 0; `san_cai_ju` when `c > 9` and the units digit is 6–9. A count
of 15, 25 or 35 carries none.
- source_id: SRC-TZ-IA · juan_passage: 卷三 (02094394.cn n19 無天, n21 無地 and 無人, n25 三才具足) · evidence_tier: 2 · confidence: VERIFIED_PRIMARY · scan_check: RUN-0019
- corroboration: three dated charts there (唐景福二年 無天, 貞觀八年 無地, 天祐二年 無人); V-NJ-0332 and V-NJ-0328 assert the first two.

**K9.4 NORMATIVE.** 張良's positional 和. `zhu_suan_he_gong` and `ke_suan_he_gong` are true when the count is even and Tai-Yi is
in a yang palace (8, 3, 4, 9), or odd and Tai-Yi is in a yin palace (2, 7, 6, 1).
- source_id: SRC-TZ-IA · juan_passage: 卷三 明太乙主客陰陽不和之數術 (02094394.cn n3) · evidence_tier: 2 · confidence: VERIFIED_PRIMARY · scan_check: RUN-0019
- corroboration: the two worked day charts (卷十七) print 客算 19 and 33 as 長和, which K9.4 gives and K9.2 does not.
- NOTE (INFORMATIVE): neither K9.2 nor K9.4 reproduces every printed 和. The first of those day charts also prints 主算 18 as 和,
  which only K9.2 gives; a worked hour chart (卷十九 n110) calls 客單七 和,
  which both reject. An implementation MUST output both and MUST NOT merge them.

**K9.5 NORMATIVE.** Under `tongzong_dade`: `zhu_suan_chang_duan` and `ke_suan_chang_duan` are `chang` when the count is 11 or more, else `duan`.
`duo_suan` is the side with the larger count, null when they are equal.
- source_id: SRC-TZ-IA · juan_passage: 卷五 明長短之數以占緩急術 (數之十一以上為長 十一以下為短), 明多少之數占勝負術 · evidence_tier: 2 · confidence: VERIFIED_PRIMARY · scan_check: RUN-0023 02094395.cn n13–n16
- corroboration: 貞觀四年 (630) 主算三十一 長 there; 卷四 晋寧康十年 (385) 三十 長 and 單四 短, 梁乾化二年 (912) 單二 短; the day charts of 卷十七.
- NOTE (INFORMATIVE): 秘書 calls a count of 10 長 (陰局70). Under this rule it is 短 (APP-030).

## K11. 定計目 and 定算 (ADR-0005, restored by ADR-0011)

**K11.0 NORMATIVE.** K11 applies only when `lineage_profile = tongzong_dade` (ADR-0005). Under
`jinjing_kaiyuan` the four fields below are absent. K11 takes two inputs from the scale adapter besides the board:
`ji_branch`, the branch of the reckoning (the year branch for nian_jia, N5.2; the month, day or hour branch for the other scales), and `ji_heshen`, its combining branch.
- provenance: scope decision by the user, ADR-0005 (統宗 卷六: 客定計目大將，本經元無).

**K11.1 NORMATIVE.** Place `ji_heshen` on `ji_branch` and read the spirit under 文昌, as K5 does for 始擊 with 計神 on
和德: `ding_ji_mu = ring[(index(tianmu) + branch_ring_index[ji_branch] - branch_ring_index[ji_heshen]) mod 16]`.
- source_id: SRC-TZ-IA · juan_passage: 卷之二 明太乙運式之法 第九 詳定計目大小將所在 (所用之計合神，命加歲月日時之辰，視天上文昌所臨何宮，其下即為定計目也) · evidence_tier: 2 · confidence: VERIFIED_PRIMARY · scan_check: RUN-0019 02094393.cn n75–n77
- corroboration: SRC-TZ-SDG-B 卷之二 第一 (合神者，太歲在子，合神在丑之類 … 在寅則與亥合); 卷之二 第五 (計神命加和德宮 … 視天上文昌所臨之下而為始擊), the same placement that K5 encodes; 卷六 明客大將客參將所主之術 (客定計目大將，本經元無，起自太乙 … 附於客計之後).
- NOTE (INFORMATIVE): no worked example in either book prints a 定計目 or 定算. The rule text is verified; its results are checked by hand derivation and agree with kintaiyi (39/39 annual charts).

**K11.2 NORMATIVE.** `ding_suan` = count(`ding_ji_mu` → Tai-Yi) by K6.1/K6.2; `ding_da_jiang` and `ding_can_jiang`
follow from `ding_suan` by K7.1 and K7.2.
- source_id: SRC-TZ-IA · juan_passage: 卷之二 第九 (與二目取算相同，依宮間之神算至太乙前，視得幾何，仍去十用零，命為定計大將之宮，三因取參將) · evidence_tier: 2 · confidence: VERIFIED_PRIMARY · scan_check: RUN-0019 02094393.cn n75–n77

## K12. Host gates and generals ready (`zhu_men_ju_jiang_fa`, 門具將發), `jinjing_kaiyuan` only

**K12.1 NORMATIVE.** Under `jinjing_kaiyuan`, `zhu_men_ju_jiang_fa` is the `men_ju_jiang_fa` value of the row of
`tables/men_ju_jinjing.yaml` keyed by (`tianmu`, `taiyi_palace`). Under `tongzong_dade` the field MUST be absent (統宗
defines 門具 by gates instead, K13; GAP-009, APP-012).
- source_id: SRC-JJ-WS · juan_passage: 卷三 太乙三門五將立成勝敗鈐 (16 天目 rows by Tai-Yi palaces 1–4 and 6–9; cell text 門具將發 or a warning such as 大將囚, 天目外迫, 八門杜) · evidence_tier: 1 · confidence: VERIFIED_PRIMARY · scan_check: RUN-0016 Page 884–886 (all 128 cells read at full size in RUN-0009/0010)
- NOTE (INFORMATIVE): the table is printed, not derived; 125 of 128 cells print a status and are copied as printed,
  including 13 that disagree with K12.2 (several look like cells shifted by one in the print). The 3 cells that print no
  status (呂申 九宮, 大威 三宮, 大武 九宮) are filled by K12.2.

**K12.2 INFORMATIVE.** Candidate reading of the table: 門具將發 holds when the host count does not end in 5 (門具), and
`tianmu` carries no 囚, 迫 or 對, `zhu_da_jiang` no 囚, 迫 or 格, and `zhu_can_jiang` no 囚 (將發). It agrees with 112
of the 125 printed cells.

## K13. 門具 and 將發 by gates, `tongzong_dade` only

**K13.1 NORMATIVE.** Under `tongzong_dade` (all four scales), place 開門 on a palace P; 休門 and 生門 then fall on the
next two palaces forward (increasing `ring_index`), following 開乾 休坎 生艮 … ("三門" of P = P and the next two palaces
in ring order 8, 3, 4, 9, 2, 7, 6, 1). A spirit is under a gate only when it stands on a `zheng_gong`.
```
tai_yi_men_ju = palace(tianmu) not in san_men(taiyi_palace)
zhu_men_ju    = zhu_da_jiang != 5 and taiyi_palace not in san_men(zhu_da_jiang) and palace(tianmu) not in san_men(zhu_da_jiang)
ke_men_ju     = ke_da_jiang  != 5 and taiyi_palace not in san_men(ke_da_jiang)  and palace(shiji)  not in san_men(ke_da_jiang)
```
- source_id: SRC-TZ-IA · juan_passage: 卷之二 明太乙八門所主術 (常以開門加太乙宮，視天目不在開休生三門之下，為太乙開門具也。又以開門加主大將之宮，視太乙、文昌不在開休生三門之下，為主之門具也。又以開門加客大將之宮，視太乙、始擊不在開休生三門之下，為客之門具也; 開門直乾 … 休門直坎 … 生門直艮) · evidence_tier: 2 · confidence: VERIFIED_PRIMARY · scan_check: RUN-0019 02094393.cn n109; 02094395.cn n9 (歲月日時計同)
- corroboration (RUN-0016, read on the page images): SRC-JJ-WS 卷一 李淳風 on 推八門占嵗計法 (常以開門加太乙即太乙之八門也又以開門加主大將即主大將之八門也又以開門加客大將即客大將之八門也 … 主客八門與太乙八門開休生合者大利 … 主客三門下者閉塞不通), Page 875; 卷四 推三門具不具 (古法曰三門者謂開休生三門也若太乙天目在開生二門下為兩門不具若在休門下為三門不具), Page 891. The base witness thus has the same gate-laying and the same 開休生 test, but not which eye is tested for which side; that comes from 統宗 alone.
- corroboration: SRC-TZ-SDG-A 卷之二 (same wording, 不在 in all three sentences); SRC-JJ-WS 卷一 推八門占嵗計法 (李淳風: 常以開門加太乙 … 加主大將 … 加客大將 … 太乙天目在主客三門下者閉塞不通) and 推太公考時法 (吉道謂開休生三門是也，清虗謂門無凶惡之神也，則三門具), both of which read 門具 as the three gates being clear, so 不在 is not a slip.
- corroboration: SRC-TZ-SDG-B 卷四: every dated chart whose 大將 sits on 中五 is printed 門杜 (大中十二年 主大小將門杜閉塞; 天福五年 客大小將杜塞無門; 元始五年 and 同光元年 八門杜), which K13.1 reproduces (no palace to place 開門).
- NOTE (INFORMATIVE): "forward" follows 李淳風's 命起開門以次休生門左行 (金鏡 卷一); no dated example prints a 門具 verdict
  that tests the gate geometry itself (APP-018).

**K13.2 NORMATIVE.** Under `tongzong_dade`, `jiang_fa` lists, sorted by code point, every general (`zhu_da_jiang`, `zhu_can_jiang`, `ke_da_jiang`,
`ke_can_jiang`) that is not on 中五 and whose `flags` carry no token other than `guan_*`.
- source_id: SRC-TZ-IA · juan_passage: 卷四 dated charts printing 發 beside a general (寧康十年 主大將三宮發; 乾符四年 主大將在二宮發 … 客參將在八宮發; 建安二十年甲申 主大將在六宮發, its 主大將 sharing a palace with 客參將, i.e. 關) and 杜 beside generals on 中五 · evidence_tier: 2 · confidence: VERIFIED_PRIMARY · scan_check: RUN-0019 02094395.cn n11
- corroboration: SRC-JJ-WS 卷一 推太公考時法 (上下無掩擊迫囚 … 格對 … 則三門具五將發); SRC-TZ-SDG-B 卷四 quoting 王希明 on 關 (關之為義，但將相自相忌之事，不忌於人君也).
- NOTE (INFORMATIVE): the books print 發 only now and then; the four printed cases all satisfy K13.2, but no example shows
  a general without flags that the books call not 發.

## K14. 十精 (`shi_jing`), `tongzong_dade` only, all four scales (ADR-0013)

**K14.1 NORMATIVE.** In 陽局 each spirit stands at its course (`tables/spirit_cycles.yaml`) at `count mod length`, the count being the
elapsed years, months, days or double-hours of the scale.
```
天皇 20: 十六神 from 武德, 乾 艮 巽 坤 counted twice      帝符 20: from 陰主, 子 卯 午 酉 counted twice
天時 12: branches from 寅       天尊 4: 8 6 2 4       飛鳥 9: 1 to 9      五行 5: 1 8 3 9 7
八風 9: 2 3 4 5 6 7 8 9 1      五風 9: 1 3 5 7 9 2 4 6 8      三風 9: 3 7 2 6 1 5 9 4 8
```
- source_id: SRC-TZ-MS-CNTS · juan_passage: 卷之十八 明十精太乙所主術, manuscript pp. 1–6, and the 新增 section pp. 8–16 · evidence_tier: 2 · confidence: VERIFIED_PRIMARY · scan_check: RUN-0020 (天時's start: PROVISIONAL, APP-024)
- scales: 太乙歲月日時之計同法求之 (p. 8).
- worked example: pp. 9–16, 己巳日, 庚子元第三十局 (V-RJ-0005): seven of the nine spirits and the board. Margin notes work a count of 3,275; seven match, and 天時 and 五行 are covered there.
- NOTE (INFORMATIVE): the tenth, 太乙數, is `ju`; 小遊 is `taiyi_palace`.

**K14.2 NORMATIVE.** In 陰局 each stands opposite: palace p becomes 10 − p, a branch or 十六神 seat the one across.
- source_id: SRC-TZ-MS-CNTS · juan_passage: p. 1 (夏至陰長當用陰局取陽局對冲而求之), p. 8 (惟夏至陰局十精以陽局所冲則各得諸神之所在也) · evidence_tier: 2 · confidence: PROVISIONAL · scan_check: RUN-0020
- NOTE (INFORMATIVE): the 新增 section prints backward courses for 陰局. They equal K14.2 for the six palace spirits. For 天皇, 帝符 and 天時 they
  start opposite but run the other way (GAP-024, APP-025).

## K10. Pending (not yet normative)

| Topic | Gap |
|---|---|
| Hourly 門具 under `jinjing_kaiyuan` (gate-laying printed, test not) | GAP-009 |

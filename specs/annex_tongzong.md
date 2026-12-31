# Annex: 統宗-only rules (INFORMATIVE)

Moved out of the normative contract in RUN-0018 at the user's word (ADR-0009). Every clause below rests on 太乙統宗寶鑑 text
that exists online only as OCR, with no page images, so none can reach VERIFIED_PRIMARY. Nothing here is a conformance
requirement: ChartState carries none of these fields, no golden vector asserts them, and an implementation that computes them
does so outside this specification. The text is kept as it stood in RUN-0017, with each clause marked INFORMATIVE, so that a
later edition can restore a clause to the contract once a scan of the 統宗 passage is read (GAP-014, BLK-003 capture list).
Clause numbers are the former ones, so APP and ADR references still resolve.

## A1. Count classes and 和 (former K9; ADR-0004)


**K9.1 INFORMATIVE (annex; former NORMATIVE clause).** Each count `c` (1–40) has exactly one class, checked in this order:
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
- source_id: SRC-TZ-SDG-A · juan_passage: 卷三 明太乙主客陰陽不和之數術 and 明太乙陰陽相資爲用術 (上和 十四 十八; 次和 二十三 二十九 三十二 三十六; 下和 十二 十六 二十一 二十七 三十四 三十八; 重陽 三十三 三十九; 重陰 二十二 二十六; 陰中重陽 十一 十七; 雜重陽 十三 十九 三十一 三十七; 雜重陰 二十四 二十八; 筭中無十者爲無天 … 一二三四五六七八九) · evidence_tier: 2 · confidence: PROVISIONAL
- corroboration: SRC-JJ-WS 卷二 推隂陽和不和 (王希明 lists; page image Page 880 prints 三十三 in 上和 and omits 21 and 36, read as slips, ADR-0004); SRC-TYMS-WS 主客算 (identical lists, adding 一十 三十 單陽; 二十 四十 孤陰; 五 十五 二十五 三十五 八門杜塞); SRC-JJ-WS 卷三 立成 and SRC-TZ-SDG-A 卷四 (主筭得二十五 八門杜).
- decision: ADR-0004 (user resolution of DEV-002, SWITCH_LINEAGE).
- NOTE (INFORMATIVE): the order puts 八門杜 before 無天, so 5 is `men_du`. The classes cover 1–40 with no gaps or overlaps (INV-12).

**K9.2 INFORMATIVE (annex; former NORMATIVE clause).** A count is 和 exactly when its class is `shang_he`, `ci_he` or `xia_he`:
`zhu_suan_he = zhu_suan_class in {shang_he, ci_he, xia_he}`, and likewise `ke_suan_he`.
- source_id: SRC-TZ-SDG-A · juan_passage: 卷三 (二目筭得十四十八爲上和之筭 … 爲次和之筭 … 爲下和之筭) · evidence_tier: 2 · confidence: PROVISIONAL
- decision: ADR-0004.
- NOTE (INFORMATIVE): the stated positional parity test (張良) is not emitted (APP-010). Printed verdicts that disagree with
  K9.2 are listed in ADR-0004 and APP-010.


## A2. 定計目 and 定算 (former K11; ADR-0005)


**K11.0 INFORMATIVE (annex; former NORMATIVE clause).** K11 applies only when `lineage_profile = tongzong_dade` (ADR-0005). Under
`jinjing_kaiyuan` the four fields below would be absent. K11 takes two inputs from the scale adapter besides the board:
`ji_branch`, the branch of the reckoning (the year branch for nian_jia, N5.2), and `ji_heshen`, its combining branch.
- provenance: scope decision by the user, ADR-0005 (統宗 卷六: 客定計目大將，本經元無).

**K11.1 INFORMATIVE (annex; former NORMATIVE clause).** Place `ji_heshen` on `ji_branch` and read the spirit under 文昌, as K5 does for 始擊 with 計神 on
和德: `ding_ji_mu = ring[(index(tianmu) + branch_ring_index[ji_branch] - branch_ring_index[ji_heshen]) mod 16]`.
- source_id: SRC-TZ-SDG-B · juan_passage: 卷之二 明太乙運式之法 第九 詳定計目大小將所在 (所用之計合神，命加歲月日時之辰，視天上文昌所臨何宮，其下即為定計目也) · evidence_tier: 2 · confidence: PROVISIONAL
- corroboration: SRC-TZ-SDG-B 卷之二 第一 (合神者，太歲在子，合神在丑之類 … 在寅則與亥合); 卷之二 第五 (計神命加和德宮 … 視天上文昌所臨之下而為始擊), the same placement that K5 encodes; 卷六 明客大將客參將所主之術 (客定計目大將，本經元無，起自太乙 … 附於客計之後).
- NOTE (INFORMATIVE): no dated example states a 定計目 or 定算, so K11 is checked only for internal consistency.

**K11.2 INFORMATIVE (annex; former NORMATIVE clause).** `ding_suan` = count(`ding_ji_mu` → Tai-Yi) by K6.1/K6.2; `ding_da_jiang` and `ding_can_jiang`
follow from `ding_suan` by K7.1 and K7.2.
- source_id: SRC-TZ-SDG-B · juan_passage: 卷之二 第九 (與二目取算相同，依宮間之神算至太乙前，視得幾何，仍去十用零，命為定計大將之宮，三因取參將) · evidence_tier: 2 · confidence: PROVISIONAL


## A3. 統宗 門具 and 將發 (former K13)


**K13.1 INFORMATIVE (annex; former NORMATIVE clause).** Under `tongzong_dade` (scale `nian_jia`), place 開門 on a palace P; 休門 and 生門 then fall on the
next two palaces forward (increasing `ring_index`), following 開乾 休坎 生艮 … ("三門" of P = P and the next two palaces
in ring order 8, 3, 4, 9, 2, 7, 6, 1). A spirit is under a gate only when it stands on a `zheng_gong`.
```
tai_yi_men_ju = palace(tianmu) not in san_men(taiyi_palace)
zhu_men_ju    = zhu_da_jiang != 5 and taiyi_palace not in san_men(zhu_da_jiang) and palace(tianmu) not in san_men(zhu_da_jiang)
ke_men_ju     = ke_da_jiang  != 5 and taiyi_palace not in san_men(ke_da_jiang)  and palace(shiji)  not in san_men(ke_da_jiang)
```
- source_id: SRC-TZ-SDG-B · juan_passage: 卷之二 明太乙八門所主術 (常以開門加太乙宮，視天目不在開休生三門之下，為太乙開門具也。又以開門加主大將之宮，視太乙、文昌不在開休生三門之下，為主之門具也。又以開門加客大將之宮，視太乙、始擊不在開休生三門之下，為客之門具也; 開門直乾 … 休門直坎 … 生門直艮) · evidence_tier: 2 · confidence: PROVISIONAL
- corroboration (RUN-0016, read on the page images): SRC-JJ-WS 卷一 李淳風 on 推八門占嵗計法 (常以開門加太乙即太乙之八門也又以開門加主大將即主大將之八門也又以開門加客大將即客大將之八門也 … 主客八門與太乙八門開休生合者大利 … 主客三門下者閉塞不通), Page 875; 卷四 推三門具不具 (古法曰三門者謂開休生三門也若太乙天目在開生二門下為兩門不具若在休門下為三門不具), Page 891. The base witness thus has the same gate-laying and the same 開休生 test, but not 統宗's exact wording of which eye is tested for which side, so the clause stays PROVISIONAL.
- corroboration: SRC-TZ-SDG-A 卷之二 (same wording, 不在 in all three sentences); SRC-JJ-WS 卷一 推八門占嵗計法 (李淳風: 常以開門加太乙 … 加主大將 … 加客大將 … 太乙天目在主客三門下者閉塞不通) and 推太公考時法 (吉道謂開休生三門是也，清虗謂門無凶惡之神也，則三門具), both of which read 門具 as the three gates being clear, so 不在 is not a slip.
- corroboration: SRC-TZ-SDG-B 卷四: every dated chart whose 大將 sits on 中五 is printed 門杜 (大中十二年 主大小將門杜閉塞; 天福五年 客大小將杜塞無門; 元始五年 and 同光元年 八門杜), which K13.1 reproduces (no palace to place 開門).
- NOTE (INFORMATIVE): "forward" follows 李淳風's 命起開門以次休生門左行 (金鏡 卷一); no dated example prints a 門具 verdict
  that tests the gate geometry itself (APP-018).

**K13.2 INFORMATIVE (annex; former NORMATIVE clause).** Under `tongzong_dade`, `jiang_fa` lists, sorted by code point, every general (`zhu_da_jiang`, `zhu_can_jiang`, `ke_da_jiang`,
`ke_can_jiang`) that is not on 中五 and whose `flags` carry no token other than `guan_*`.
- source_id: SRC-TZ-SDG-B · juan_passage: 卷四 dated charts printing 發 beside a general (寧康十年 主大將三宮發; 乾符四年 主大將在二宮發 … 客參將在八宮發; 建安二十年甲申 主大將在六宮發, its 主大將 sharing a palace with 客參將, i.e. 關) and 杜 beside generals on 中五 · evidence_tier: 2 · confidence: PROVISIONAL
- corroboration: SRC-JJ-WS 卷一 推太公考時法 (上下無掩擊迫囚 … 格對 … 則三門具五將發); SRC-TZ-SDG-B 卷四 quoting 王希明 on 關 (關之為義，但將相自相忌之事，不忌於人君也).
- NOTE (INFORMATIVE): the books print 發 only now and then; the four printed cases all satisfy K13.2, but no example shows
  a general without flags that the books call not 發.


## A4. 統宗 執提 (former N4.3)

**N4.3 INFORMATIVE (annex; former NORMATIVE clause).** 執提 under `tongzong_dade`: place `ba_men_year` on the Tai-Yi palace and the other gates around it
in gate order; 執提 is true when 開門 or 生門 then stands opposite the Tai-Yi palace, that is when `ba_men_year` is
`du_men` or `si_men`.
- source_id: SRC-TZ-SDG-B · juan_passage: 卷之二 明太乙八門所主術 (推之法，置所求八門直事，視太乙在何宮分，即命直事加之) with SRC-JJ-WS 卷三 推執提法 (開生二門合衝) · evidence_tier: 2 · confidence: PROVISIONAL
- corroboration: SRC-TZ-SDG-A 卷四 釋執提, 梁乾化二年 (局21, Tai-Yi in 八宮; the year's gate is 死門, so 生門 falls on 離二, opposite the Tai-Yi palace), reproduced (V-NJ-0305).
- NOTE (INFORMATIVE): the two profiles read the same sentence with different gate placements (APP-014).


## A5. Adapter input for 定算 (former N5.2)

**N5.2 INFORMATIVE (annex; former NORMATIVE clause).** Under `tongzong_dade` the adapter passes K11 `ji_branch` = `branch_order[taisui mod 12]` and
`ji_heshen` = `heshen` (N2.2).
- source_id: SRC-TZ-SDG-B · juan_passage: 卷之二 第九 (法歲月日時，所用之計合神，命加歲月日時之辰) · evidence_tier: 2 · confidence: PROVISIONAL


## Annex checks (scratch, not conformance)
The former invariants INV-12 (classes cover 1–40 once each), INV-14 (定計目 offset) and INV-21 (K13 regression counts) and
the 統宗 執提 half of INV-17 still hold when the scratch verifier computes these rules, and the expectations the RUN-0017 suite
held for these fields (265 values on 50 vectors) still pass; they are no longer part of `tests/golden_vectors.json`.

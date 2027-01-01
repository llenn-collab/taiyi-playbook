# Tai-Yi dictionary

What each thing in a Tai-Yi chart is, and what the old books say it means. It is for someone reading a chart. It is a document on its own: the calculator does not read it, and nothing here changes a chart.

**How to use it.** Take a name from a chart, such as `yan` or `zhu_suan_class`, and find it in [the index](#index-by-output-name) at the end. Each entry gives the Chinese term, what it is in plain words, and then the book's own words with a translation and the page.

**What it is not.** These are quotations of what books from the eighth to the eighteenth century claim. They are not findings, and not advice on health, money, law or anything else. Where no meaning has been read, the entry says so; none has been made up. Books disagree, and the entries leave the disagreement standing.

**How sure the text is.** “…” marks words left out. Translations are this project's own. Three grades of reading:

| Source | What it is | How it was read |
|---|---|---|
| 金鏡 | 太乙金鏡式經, 8th century, 四庫全書 edition; pages of the scanned set | a transcription. The rules behind the calculator were also read on the page images; not every line quoted here was |
| 統宗 卷二 to 十一 | 太乙統宗寶鑑, the scanned edition; n is the image number in the scan named | on the page images |
| 統宗 handwritten copy | 統宗 卷十八 and the birth text bound with it; page numbers of the scan | handwriting read by eye: **provisional** |
| 圖書集成 藝術典 | 古今圖書集成, 卷698 to 702, 太乙部 | a transcription, not checked against the page; spaces replace its modern punctuation |

Full details of each source are in [../sources/registry.yaml](../sources/registry.yaml).

## Contents

- [The board: Tai-Yi and the two sides](#the-board-tai-yi-and-the-two-sides)
- [The nine palaces](#the-nine-palaces)
- [The sixteen spirits (十六神)](#the-sixteen-spirits-十六神)
- [The eight gates (八門)](#the-eight-gates-八門)
- [Gates and generals that are ready (門具, 將發)](#gates-and-generals-that-are-ready-門具-將發)
- [Relations to Tai-Yi (the flags)](#relations-to-tai-yi-the-flags)
- [The counts (算)](#the-counts-算)
- [The ten 太乙 and their courses](#the-ten-太乙-and-their-courses)
- [九宮貴神, the nine noble spirits](#九宮貴神-the-nine-noble-spirits)
- [三旗, the three banners](#三旗-the-three-banners)
- [九星, the nine stars](#九星-the-nine-stars)
- [文昌九宮](#文昌九宮)
- [十精, the ten essences](#十精-the-ten-essences)
- [Cycles of disaster](#cycles-of-disaster)
- [Calendar and working fields](#calendar-and-working-fields)
- [Birth charts (命法): the three numbers and the pillars](#birth-charts-命法-the-three-numbers-and-the-pillars)
- [The sixteen stars in a birth chart](#the-sixteen-stars-in-a-birth-chart)
- [The twelve houses](#the-twelve-houses)
- [An empty house](#an-empty-house)
- [A year of life](#a-year-of-life)
- [What the charts were used for](#what-the-charts-were-used-for)
- [Read but not copied](#read-but-not-copied)
- [Index by output name](#index-by-output-name)

## The board: Tai-Yi and the two sides

Every chart has one board. Tai-Yi stands in a palace; a host (主) and a guest (客) face each other, each with an eye, a count and two generals. 金鏡 says who is who: in open country the side that moves first is the guest and the one that answers is the host; at rest it is the other way round (金鏡 卷四 p. 892).

<a id="taiyi_palace"></a>
### 太乙 tài yǐ

`taiyi_palace`

The ruling spirit. It visits eight palaces and never the centre, three steps in each: one to order heaven, one earth, one people.

> 太乙者天帝之神也主使十六神知風雨水旱兵革飢饉疾疫災害之國也
>
> The spirit of the lord of heaven. It commands the sixteen spirits and knows which land will have wind and rain, flood, drought, war, famine, sickness and disaster. *(金鏡 卷二 p. 876)*

> 太乙所臨之國有道則昌無道則殃
>
> The land where Tai-Yi stands prospers if it is well ruled and suffers if it is not. *(金鏡 卷二 p. 876)*

> 太乙為人君二目法輔相五將定主客八門分勝負
>
> Tai-Yi is the ruler, the two eyes his ministers; the five generals settle host and guest, the eight gates victory and defeat. *(金鏡 卷二 p. 877)*

<a id="taiyi_palace-2"></a>
### 太乙在內, 在外 tài yǐ zài nèi, wài

`taiyi_palace`

Which side Tai-Yi's own palace helps. Read it off `taiyi_palace`; it is not a separate output.

> 太乙在八三四宫者為地内宫𦔳主人太乙在九二七六宫者為天外宫助於客
>
> In palaces 8, 3 and 4 Tai-Yi is inside the earth and helps the host; in 9, 2, 7 and 6 it is beyond heaven and helps the guest. *(金鏡 卷四 p. 894)*

*The passage leaves out palace 1.*

<a id="tianmu"></a>
### 文昌, 天目, 主目 wén chāng

`tianmu`

The host's eye. 金鏡 also calls it 下目, the lower eye.

> 下目者中宫鎮星之精受土徳之正氣在地為隂號文昌將屬主王在四季
>
> The essence of Saturn at the centre, of earth's virtue; on earth, 陰; it belongs to the host and is strong in the last month of each season. *(金鏡 卷二 p. 877)*

> 文昌將名天目亦名上目為主常靜守位
>
> 文昌 is called the heavenly eye or upper eye; it is the host and keeps its place. *(統宗 卷二, 02094393.cn n73)*

*The two books swap the names “upper eye” and “lower eye”. The calculation is the same.*

<a id="shiji"></a>
### 始擊, 地目, 客目 shǐ jī

`shiji`

The guest's eye, 上目, the upper eye.

> 上目者南方熒惑之精受火徳之正氣在天為陽號始擊將屬客王在夏三月
>
> The essence of Mars in the south, of fire's virtue; in heaven, 陽; it belongs to the guest and is strong in summer. *(金鏡 卷二 p. 877)*

> 始擊名地目亦名下目
>
> 始擊 is called the earthly eye or lower eye. *(統宗 卷二, 02094393.cn n73)*

> 凡始擊經行次舍分也皆主國命為亂為賊為疾為喪為飢為兵 人君宜修德行政祗畏天戒
>
> Wherever 始擊 passes it bears on the fate of the state: disorder, rebels, sickness, mourning, hunger, war. The ruler should mend his conduct and heed the warning. *(統宗 卷六, 02094395.cn n42)*

*統宗 卷六 also reads 始擊 by the year's stem and 納音 (n42–n48) and by the 28 lodges (n49–n51). The calculator gives neither, so those lines are not copied.*

<a id="jishen"></a>
### 計神 jì shén

`jishen`

The branch from which the guest's eye is counted.

> 詳何神為計神以知主客計
>
> See which spirit is 計神, to know the reckoning of host and guest. *(金鏡 卷二 p. 879)*

> 以艮為鬼門方求幽冥吉凶故加和徳而計之
>
> 艮 is the gate of ghosts, where hidden fortune is sought; so one counts from 和德. *(金鏡 卷二 p. 879)*

> 太乙如與計神同宮名曰謀主臣下有篡弒之象
>
> Tai-Yi in one palace with 計神 is called “plotting against the lord”: the sign of ministers who would seize the throne. *(統宗 卷六, 02094395.cn n55)*

*Otherwise a step in the working: this is the only omen of its own that was read.*

<a id="heshen"></a>
### 合神 hé shén

`heshen`

The branch that pairs with the year, month, day or double-hour. Used to find 定算.

*No meaning read yet.*

<a id="zhu_da_jiang"></a>
### 主大將 zhǔ dà jiàng

`zhu_da_jiang`

The host's commander.

> 主大將者西方太白之精受金徳之正氣主戰鬬王在秋三月
>
> The essence of Venus in the west, of metal's virtue; it rules battle and is strong in autumn. *(金鏡 卷二 p. 877)*

> 義虧信失則罰見進退亂紀流亡為兵為喪 … 犯太乙宮為爭明又為囚必有篡戮之禍
>
> Where right and good faith fail, the penalty shows: disorder in advance and retreat, flight, war and mourning. In Tai-Yi's own palace it contends for the light and is 囚: usurpation and killing. *(統宗 卷六, 02094395.cn n51–n52)*

<a id="ke_da_jiang"></a>
### 客大將 kè dà jiàng

`ke_da_jiang`

The guest's commander.

> 客大將者北方辰星之精受水徳之正氣主兵革王在冬三月
>
> The essence of Mercury in the north, of water's virtue; it rules arms and is strong in winter. *(金鏡 卷二 p. 877)*

> 智虧聽失則罰見兵刑寒暑失節邦國大飢
>
> Where wisdom and hearing fail, the penalty shows: war and punishment, cold and heat out of season, a great famine. *(統宗 卷六, 02094395.cn n53)*

> 若臨太乙之宮在三七之位其年地有震動之變 … 若同太乙在一八宮者其年大水
>
> With Tai-Yi in palace 3 or 7, the earth shakes that year; with Tai-Yi in 1 or 8, there are great floods. *(統宗 卷六, 02094395.cn n53–n54)*

<a id="zhu_can_jiang"></a>
### 主參將, 客參將 zhǔ / kè cān jiàng

`zhu_can_jiang`, `ke_can_jiang`

Each commander's second, three times his palace number.

> 裨護大將而為參副也
>
> The host's: he supports and guards the commander as his deputy. *(統宗 卷六, 02094395.cn n52–n53)*

> 客參將者在大將之前 … 為客參將副大將輔於客也
>
> The guest's: he stands before the commander, assists him, and helps the guest. *(統宗 卷六, 02094395.cn n55)*

> 如值囚迫格挾之年參將不利有為 大小將自相同宮為之相關乘生旺者勝
>
> In a year of 囚, 迫, 格 or 挾 the deputy should not act. Commander and deputy in one palace are 關; the one in its season wins. *(統宗 卷六, 02094395.cn n55)*

<a id="zhu_da_jiang-2"></a>
### 休王 xiū wàng

`zhu_da_jiang`, `ke_da_jiang`

How strong a general is in its season. Not an output: read it from the month.

> 主客兩陣相當乘生氣者勝乘死氣者敗
>
> When host and guest are matched, the one riding living qi wins and the one riding dead qi loses. *(金鏡 卷二 p. 877)*

> 常以同類為旺生我為相尅我為死我尅為囚我生為休
>
> Same element, 旺; what feeds me, 相; what overcomes me, 死; what I overcome, 囚; what I feed, 休. *(金鏡 卷六 p. 906)*

## The nine palaces

`taiyi_palace`, the generals and several spirits are given as palace numbers. Tai-Yi's numbering is one place off the usual 洛書 numbering. The regions are those of old China.

<a id="palace-1"></a>
### 1 宮 (乾)

Northwest. Regions: 兾州, 并州.

> 若文昌將闗囚必有迫脇君父之象矣
>
> If 文昌 is 關 or 囚 here, ruler or father will be coerced. *(金鏡 卷二 p. 877)*

<a id="palace-2"></a>
### 2 宮 (離)

South. Regions: 荆州.

> 若太乙臨之君誅大臣將相矣
>
> If Tai-Yi comes here, the ruler puts a great minister or general to death. *(金鏡 卷二 p. 877)*

<a id="palace-3"></a>
### 3 宮 (艮)

Northeast. Regions: 青州.

> 若始撃臨之嬖寵進中宫兵起
>
> If 始擊 comes here, favourites rise and arms stir inside the palace. *(金鏡 卷二 p. 877)*

<a id="palace-4"></a>
### 4 宮 (震)

East. Regions: 徐州.

> 若始擊臨之主西戎来侵
>
> If 始擊 comes here, the western tribes invade. *(金鏡 卷二 p. 877)*

<a id="palace-6"></a>
### 6 宮 (兑)

West. Regions: 雍州.

> 若客大將臨之南楚来侵
>
> If the guest's commander comes here, 楚 in the south invades. *(金鏡 卷二 p. 877)*

<a id="palace-7"></a>
### 7 宮 (坤)

Southwest. Regions: 梁州, 益州.

> 若主天將臨之梁益二州兵起
>
> If the host's commander comes here, war breaks out in 梁 and 益. *(金鏡 卷二 p. 877)*

<a id="palace-8"></a>
### 8 宮 (坎)

North. Regions: 兖州.

> 若太乙臨之臣欺君也
>
> If Tai-Yi comes here, ministers deceive the ruler. *(金鏡 卷二 p. 877)*

<a id="palace-9"></a>
### 9 宮 (巽)

Southeast. Regions: 揚州.

> 客大將臨之幽兾二州来侵
>
> If the guest's commander comes here, 幽 and 冀 invade. *(金鏡 卷二 p. 877)*

<a id="palace-5"></a>
### 中五 zhōng wǔ

The centre. Tai-Yi does not stop here; a general whose count ends in 5 does, and is then shut in (see 八門杜塞).

> 順行八宫不遊中五
>
> It goes forward through eight palaces and does not visit the centre. *(金鏡 卷二 p. 876)*

<a id="taiyi_palace-3"></a>
### 陽宮, 陰宮, 絕陽, 絕陰, 絕氣

`taiyi_palace`

Classes of palace that other passages lean on. Not an output.

> 八三四九為陽二七六一為隂一宫為純陽九宫為純隂
>
> 8, 3, 4 and 9 are 陽; 2, 7, 6 and 1 are 陰; 1 is pure 陽 and 9 pure 陰. *(金鏡 卷二 p. 877)*

> 一宫之地故曰絶陽 … 九宫之地故曰絶隂 凡六四為絶氣二午八子 … 故曰絶氣凡至陽絶之氣與事皆凶也
>
> Palace 1 is 絕陽 and 9 is 絕陰; 6, 4, 2 and 8 are 絕氣. Any undertaking there is unlucky. *(金鏡 卷二 pp. 877–878)*

*絕陽 and 絕陰 are used below under 掩, 囚, 格 and 提挾.*

## The sixteen spirits (十六神)

`tianmu`, `shiji` and `ding_ji_mu` are always one of these. 金鏡 explains each name by the season of its place. It gives no omen for a spirit alone: what matters is how it stands to Tai-Yi, which the flags below say.

<a id="di_zhu"></a>
### 地主 dì zhǔ

`di_zhu`

Stands at 子.

> 建子之月陽氣初發萬物隂生
>
> The month of 子: 陽 first stirs, and things begin to live unseen. *(金鏡 卷二 p. 878)*

<a id="yang_de"></a>
### 陽德 yáng dé

`yang_de`

Stands at 丑.

> 二陽用事布育萬物
>
> The second 陽 is at work, spreading and raising all things. *(金鏡 卷二 p. 878)*

<a id="he_de"></a>
### 和德 hé dé

`he_de`

Stands at 艮.

> 冬春將交隂陽氣合羣物方生
>
> Winter and spring meet, 陰 and 陽 join, and everything is about to live. *(金鏡 卷二 p. 878)*

<a id="lu_shen"></a>
### 呂申 lǚ shēn

`lu_shen`

Stands at 寅.

> 陽氣大申草木甲拆
>
> 陽 stretches out and the seeds split. *(金鏡 卷二 p. 878)*

<a id="gao_cong"></a>
### 高叢 gāo cóng

`gao_cong`

Stands at 卯.

> 萬物皆出自地叢生
>
> Everything comes up out of the ground in thickets. *(金鏡 卷二 p. 878)*

<a id="tai_yang"></a>
### 太陽 tài yáng

`tai_yang`

Stands at 辰.

> 雷出震勢陽氣大盛
>
> Thunder breaks out and 陽 is in full strength. *(金鏡 卷二 p. 878)*

<a id="da_jiong"></a>
### 大炅 (太炅) dà jiǒng

`da_jiong`

Stands at 巽.

> 春夏將交盛暑方至陽氣炎酷
>
> Spring and summer meet, the great heat is coming, and 陽 burns. *(金鏡 卷二 p. 878)*

<a id="da_shen"></a>
### 大神 (太神) dà shén

`da_shen`

Stands at 巳.

> 少隂用事隂陽不測
>
> Young 陰 is at work, and 陰 and 陽 cannot be fathomed. *(金鏡 卷二 p. 878)*

<a id="da_wei"></a>
### 大威 dà wēi

`da_wei`

Stands at 午.

> 陽附隂生刑暴始行
>
> 陰 is born from 陽, and punishment and violence begin. *(金鏡 卷二 p. 878)*

<a id="tian_dao"></a>
### 天道 tiān dào

`tian_dao`

Stands at 未.

> 火能生土土王於未
>
> Fire makes earth, and earth is strong in 未. *(金鏡 卷二 p. 878)*

<a id="da_wu"></a>
### 大武 dà wǔ

`da_wu`

Stands at 坤.

> 夏秋將交隂氣施令殺傷萬物
>
> Summer and autumn meet; 陰 gives the orders and kills. *(金鏡 卷二 p. 878)*

<a id="wu_de"></a>
### 武德 wǔ dé

`wu_de`

Stands at 申.

> 萬物欲死薺麥將生
>
> Everything is about to die, and the winter wheat about to grow. *(金鏡 卷二 p. 878)*

<a id="tai_cu"></a>
### 太蔟 tài cù

`tai_cu`

Stands at 酉.

> 萬物皆成有大品蔟
>
> Everything is ripe and gathered in heaps. *(金鏡 卷二 pp. 878–879)*

<a id="yin_zhu"></a>
### 陰主 yīn zhǔ

`yin_zhu`

Stands at 戌.

> 陽氣不長隂氣用事
>
> 陽 no longer grows and 陰 is at work. *(金鏡 卷二 p. 879)*

<a id="yin_de"></a>
### 陰德 yīn dé

`yin_de`

Stands at 乾.

> 秋冬將交隂前生陽大有其情
>
> Autumn and winter meet, and 陰 gives birth to 陽 ahead of itself. *(金鏡 卷二 p. 879)*

<a id="da_yi"></a>
### 大義 dà yì

`da_yi`

Stands at 亥.

> 萬物懐垢羣陽欲盡
>
> All things hold their dregs, and the 陽 lines are nearly gone. *(金鏡 卷二 p. 879)*

## The eight gates (八門)

`ba_men_year`, `ba_men_yue`, `ba_men_ri` and `ba_men_shi` name the gate on duty. Each gate is strong for forty-five days from one of the eight seasonal points; 遇王以戰勝吉不王凶, in its strength it is lucky for battle and out of it not (金鏡 卷二 p. 878).

<a id="kai_men"></a>
### 開門 kāi mén

`kai_men`

Home seat 乾, northwest. Great good (大吉).

> 主開向通達
>
> Opening and passing through. *(金鏡 卷二 p. 878)*

<a id="xiu_men"></a>
### 休門 xiū mén

`xiu_men`

Home seat 坎, north. Great good (大吉).

> 主休息安居
>
> Rest and a settled home. *(金鏡 卷二 p. 878)*

<a id="sheng_men"></a>
### 生門 shēng mén

`sheng_men`

Home seat 艮, northeast. Great good (大吉).

> 主生育萬物
>
> Birth and the raising of all things. *(金鏡 卷二 p. 878)*

<a id="shang_men"></a>
### 傷門 shāng mén

`shang_men`

Home seat 震, east. Great harm (大凶).

> 主疾病灾殃
>
> Sickness and disaster. *(金鏡 卷二 p. 878)*

<a id="du_men"></a>
### 杜門 dù mén

`du_men`

Home seat 巽, southeast. Great harm (大凶).

> 主閉塞不通
>
> Blocked; nothing passes. *(金鏡 卷二 p. 878)*

<a id="jing3_men"></a>
### 景門 jǐng mén

`jing3_men`

Home seat 離, south. Small good (小吉).

> 主鬼怪亡遺驚恐奔走
>
> Ghosts, losses, fright and flight. *(金鏡 卷二 p. 878)*

<a id="si_men"></a>
### 死門 sǐ mén

`si_men`

Home seat 坤, southwest. Great harm (大凶).

> 主死喪葬埋
>
> Death, mourning and burial. *(金鏡 卷二 p. 878)*

<a id="jing1_men"></a>
### 驚門 jīng mén

`jing1_men`

Home seat 兌, west. Small harm (小凶).

> 主驚恐奔走
>
> Fright and flight. *(金鏡 卷二 p. 878)*

<a id="ba_men_year"></a>
### 嵗計直門

`ba_men_year`, `ba_men_yue`, `ba_men_ri`, `ba_men_shi`

The duty gate read over a region.

> 嵗計州郡遇三吉門下為大吉景門小吉若在死驚傷杜門下者大凶也
>
> In a year chart a region under one of the three good gates has great good, under 景 small good, and under 死, 驚, 傷 or 杜 great harm. *(金鏡 卷四 p. 891)*

## Gates and generals that are ready (門具, 將發)

The two tests for whether to act.

<a id="tai_yi_men_ju"></a>
### 三門具 sān mén jù

`tai_yi_men_ju`, `zhu_men_ju`, `ke_men_ju`

開, 休 and 生 are “present” for Tai-Yi, the host or the guest when that side does not stand under one of them.

> 三門者謂開休生三門也若太乙天目在開生二門下為兩門不具若在休門下為三門不具
>
> The three gates are 開, 休 and 生. Under 開 or 生 two gates are missing; under 休 all three. *(金鏡 卷四 p. 891)*

> 若三門不具不可出兵五將不發不可臨戰也
>
> If the three gates are not present do not send out troops; if the five generals are not in motion do not give battle. *(金鏡 卷四 p. 892)*

<a id="jiang_fa"></a>
### 五將發 wǔ jiàng fā

`jiang_fa`

The generals who are free to move: no 掩, 擊, 囚 or 迫, and not at odds (關) with another.

> 始擊将無掩擊文昌将無囚迫主客大小将無相闗即門具将發也
>
> 始擊 without 掩 or 擊, 文昌 without 囚 or 迫, and no 關 among the four generals: then the gates are present and the generals in motion. *(金鏡 卷四 p. 892)*

> 若得三門具五將發隂陽和稱兵所向必克先勝後負
>
> With three gates present, five generals in motion and 陰 and 陽 in harmony, arms prevail wherever they are sent. *(金鏡 卷四 p. 892)*

*The last four characters say “first victory, then defeat”, which fits badly; they may belong to another sentence.*

<a id="zhu_men_ju_jiang_fa"></a>
### 門具將發 (立成)

`zhu_men_ju_jiang_fa`

The same verdict for the host, read from 金鏡's printed table. Only under 金鏡.

> 門具將發 … 客大勝
>
> “Gates present, generals in motion”, most often followed in the table by “the guest wins greatly”. *(金鏡 卷三 pp. 884–886)*

## Relations to Tai-Yi (the flags)

`board.flags` lists, for each of `tianmu`, `shiji` and the four generals, how it stands to Tai-Yi or to the others. This is where most of the omens are. The first quotation is for a year or a state; lines marked “birth” come from the handwritten copy's 太乙命書, which reads the same relation in the year a person has reached.

<a id="yan"></a>
### 掩 yǎn

`yan`

始擊 in Tai-Yi's own palace.

> 始擊將臨太乙宫謂之掩嵗計遇之王綱失序臣張君弱宜修徳以禳之盖掩襲刼殺之義
>
> The ruler's hold slips, ministers swell and the throne is weak; good conduct may avert it. The sense is ambush and killing. *(金鏡 卷三 p. 882)*

> 若掩太乙在陽絶之地君凶隂絶之地臣誅 … 主人筭和吉不和凶
>
> On 絕陽 ground the ruler suffers, on 絕陰 a minister dies. If the host's count is 和 it is lucky, if not unlucky. *(金鏡 卷三 p. 882)*

> 主父子難別有私奸哭泣之事
>
> Birth: father and son part in trouble; secret affairs and weeping. *(統宗 handwritten copy pp. 21–23)*

<a id="yan_zhu_da_jiang"></a>
### 掩主大將, 掩主參將

`yan_zhu_da_jiang`, `yan_zhu_can_jiang`

始擊 on the host's commander or deputy.

*No separate line read beyond the one for 掩.*

<a id="ji_gong_wai"></a>
### 擊 jī

`ji_gong_wai`, `ji_gong_nei`, `ji_chen_wai`, `ji_chen_nei`

始擊 next to Tai-Yi: one palace (宮) or one of the sixteen places (辰) away, ahead of Tai-Yi (外, outside) or behind it (內, inside).

> 前一辰為前擊後一辰為後撃前一宫為外宫擊後一宫為内宫撃
>
> One place ahead is 前擊, one behind 後擊; one palace ahead is 擊 from outside, one behind 擊 from inside. *(金鏡 卷三 p. 882)*

> 臣凌君卑凌尊下凌上僭也嵗計遇之將相相伐之義也
>
> Minister over ruler, low over high. In a year, generals and ministers attack one another. *(金鏡 卷三 p. 882)*

> 主宅舍驚怪風火盜賊 … 宮擊災緩辰擊災速
>
> Birth: alarms at home, wind, fire and theft. By palace the harm is slow, by place quick. *(統宗 handwritten copy pp. 21–23)*

<a id="po_gong_wai"></a>
### 迫 pò

`po_gong_wai`, `po_gong_nei`, `po_chen_wai`, `po_chen_nei`

文昌 or a general next to Tai-Yi, counted the same way.

> 宫迫災㣲緩辰迫災急疾嵗計遇迫人君慎之
>
> By palace the harm is slight and slow, by place sudden. The ruler should take care. *(金鏡 卷三 p. 883)*

> 太乙前後之宮曰迫皆臣下逼迫於上也
>
> In the palace before or behind Tai-Yi is 迫: those below press on the one above. *(統宗 卷六, 02094395.cn n52)*

> 主災禍併發 … 宮迫災緩辰迫災急
>
> Birth: troubles come together; slow by palace, sudden by place. *(統宗 handwritten copy pp. 21–23)*

<a id="qiu"></a>
### 囚 qiú

`qiu`

文昌 or a general in Tai-Yi's own palace.

> 簒戮之義也 … 近大將謀在同類近參將謀在内也筭和者利筭不和者謀不成也
>
> Usurpation and killing. By the commander, the plot is among equals; by the deputy, inside. If the count is 和 it profits, if not the plot fails. *(金鏡 卷三 p. 883)*

> 宅舍驚怪官府相撓
>
> Birth: alarms at home and trouble with officials. *(統宗 handwritten copy pp. 21–23)*

<a id="guan_zhu_da_jiang"></a>
### 關 guān

`guan_zhu_da_jiang`, `guan_zhu_can_jiang`, `guan_ke_da_jiang`, `guan_ke_can_jiang`

Two generals in one palace; the name says which one is met.

> 客主大小將目相宫齊為闗 … 但將相怕忌之事不及於君也
>
> Host and guest level in one palace is 關. It is a matter for generals and ministers and does not reach the ruler. *(金鏡 卷三 p. 883)*

> 客闗得主人則客勝主人闗得客則主勝
>
> If the guest holds the host at the pass the guest wins; if the host holds the guest, the host. *(金鏡 卷四 p. 892)*

> 太乙在天內助主則主人勝太乙在天外助客則客人勝
>
> Tai-Yi inside helps the host, who wins; outside, the guest. *(統宗 卷六, 02094395.cn n55)*

> 六親不睦恩義隔絕 … 臨官祿則失職
>
> Birth: family at odds and kindness cut off; in the house of office, the post is lost. *(統宗 handwritten copy pp. 21–23)*

<a id="ge"></a>
### 格 gé

`ge`

始擊 or any general in the palace opposite Tai-Yi.

> 客目大小將與太乙對宫為格言政事上下格也 … 若格太乙者盜侮其君主客筭不和者必敗
>
> Government is blocked between high and low. Robbers insult the ruler; the side whose count is not 和 is sure to lose. *(金鏡 卷三 p. 883)*

> 格者隔絕杜塞之謂也
>
> 格 means cut off and blocked. *(統宗 卷六, 02094395.cn n52)*

> 多生危難 … 日格妻妾受殃時格子嗣傷損
>
> Birth: many dangers; by the day chart the wife suffers, by the hour chart the children. *(統宗 handwritten copy pp. 21–23)*

<a id="dui"></a>
### 對 duì

`dui`

文昌 in the palace opposite Tai-Yi.

> 下目文昌將與太乙衝而相當者為對 … 大臣懐二心君逐良將兇奸生下臣欺上
>
> Great ministers are of two minds, the ruler drives out good generals, treachery grows and those below deceive. *(金鏡 卷三 p. 883)*

> 事宜止靜不可動為有憂怪之事生也
>
> Birth: keep still and do not act; worry and strange events arise. *(統宗 handwritten copy pp. 21–23)*

<a id="xie_zhu"></a>
### 提挾: 挾, 挾閉 xié, xié bì

`xie_zhu`, `xie_ke`, `xie_bi_zhu`, `xie_bi_ke`

An eye or general held between the other side's generals, or between one of them and Tai-Yi. `xie_ke` means held by the guest, `xie_zhu` by the host; `bi` (挾閉) when the one held stands between palaces.

> 主人雖見提挟而在内猶可戰 … 客雖提挾而在外猶可戰 … 嵗計遇提挟凶
>
> The host though held may still fight if Tai-Yi is inside, the guest if outside. In a year chart it is unlucky. *(金鏡 卷三 p. 884)*

> 客目大將參將挟主目客勝挟太乙先勝後敗
>
> Guest eye and generals round the host's eye: the guest wins. Round Tai-Yi: first victory, then defeat. *(金鏡 卷三 p. 884 (張良))*

<a id="si_guo_gu"></a>
### 四郭固 sì guō gù

`si_guo_gu`

文昌 is in Tai-Yi's own palace, and generals meet or 始擊 is there too.

> 主人勝固者憑勝不利先起 … 嵗計遇之主簒廢之禍利以修徳禳之也
>
> The host wins by holding; it does not pay to move first. In a year: deposing and usurping, to be averted by good conduct. *(金鏡 卷三 p. 883)*

<a id="si_guo_du"></a>
### 四郭杜 sì guō dù

`si_guo_du`

Away from Tai-Yi, 文昌 shares a palace with a general, or the two commanders share one.

> 以出兵為閉杜不通及謀諸事不成嵗計遇之無大祸也
>
> Troops sent out are blocked and plans do not succeed. In a year, no great harm. *(金鏡 卷三 p. 883)*

<a id="zhi_ti"></a>
### 執提 zhí tí

`zhi_ti`

The year's duty gate leaves 開 or 生 clashing with its opposite palace. The two books place the gates differently.

> 開生二門合衝皆為不利 … 嵗計遇之不可舉事
>
> Joined or opposed to 開 and 生, all is unlucky. In such a year begin nothing. *(金鏡 卷三 p. 884)*

## The counts (算)

`zhu_suan` is the host's count, `ke_suan` the guest's, `ding_suan` a third reckoning. Each runs from 1 to 40. The books read its class, its size and its last digit.

<a id="zhu_suan"></a>
### 主算, 客算 zhǔ / kè suàn

`zhu_suan`, `ke_suan`

The count itself.

> 十為將軍五為吏士一為兵卒無此筭者凶若數得十六以上將吏卒備百事吉
>
> Ten is the general, five the officers, one the men. A count without them is unlucky; sixteen or more has all three and everything goes well. *(金鏡 卷六 pp. 906–907)*

> 和則吉
>
> In harmony it is lucky. *(金鏡 卷二 p. 880)*

<a id="zhu_suan_class"></a>
### 算之和不和

`zhu_suan_class`, `ke_suan_class`, `zhu_suan_he`, `ke_suan_he`

One of twelve classes, below. `zhu_suan_he` and `ke_suan_he` say whether the class is a harmonious one.

> 和則為吉不和為凶
>
> Harmony is lucky, its lack unlucky. *(統宗 handwritten copy p. 18)*

<a id="shang_he"></a>
### 上和

`shang_he`

Counts 14, 18.

> 上和之算天地慶會 陰陽交通 士人高第 宦者榮遷 庶人財帛豐盛 田疇廣盈
>
> Birth: heaven and earth meet, 陰 and 陽 pass freely. Scholars place high, officials rise, others have goods and land. *(圖書集成 藝術典 卷698)*

<a id="ci_he"></a>
### 次和 (中和)

`ci_he`

Counts 23, 29, 32, 36.

> 中和之算福祿遷崇 災咎不作
>
> Birth: fortune and rank rise and no harm comes. *(圖書集成 藝術典 卷698)*

<a id="xia_he"></a>
### 下和

`xia_he`

Counts 12, 16, 21, 27, 34, 38.

> 下和之算福平安吉 平生幽雅 財祿滋實
>
> Birth: a calm and quiet life with solid means. *(圖書集成 藝術典 卷698)*

> 值此三和之算雖遇陽九百六凶災之限則反凶而成吉矣
>
> Birth: with any of these three, even a 陽九 or 百六 limit turns from bad to good. *(統宗 handwritten copy p. 19)*

<a id="chun_yang"></a>
### 純陽, 重陽

`chun_yang`

Counts 33, 39.

> 重陽有重吉重隂有重凶
>
> Double 陽 has double good, double 陰 double harm. *(金鏡 卷十 p. 924)*

> 算得純陽之數為人太過剛暴 乃陽之過也
>
> Birth: too hard and violent, an excess of 陽. *(圖書集成 藝術典 卷698)*

<a id="chun_yin"></a>
### 純陰, 重陰

`chun_yin`

Counts 22, 26.

> 太乙在陽宫筭得奇為重陽厄在火太乙在隂宫筭得偶為重隂厄在水
>
> Tai-Yi in a 陽 palace with an odd count is 重陽, and the harm is by fire; in a 陰 palace with an even count, 重陰, by water. *(金鏡 卷六 p. 907)*

> 算得純陰之數為人不及柔狠 乃陰之過也
>
> Birth: falling short, soft and hard-hearted, an excess of 陰. *(圖書集成 藝術典 卷698)*

<a id="yin_zhong_chong_yang"></a>
### 陰中重陽

`yin_zhong_chong_yang`

Counts 11, 17.

> 算得陰中重陽之數 … 乃波浪駁雜之人 多經險阻
>
> Birth: a person tossed about, who meets many obstacles. *(圖書集成 藝術典 卷698)*

<a id="za_chong_yang"></a>
### 雜重陽

`za_chong_yang`

Counts 13, 19, 31, 37.

> 算得雜重陽之數為窮蹇駁雜之人
>
> Birth: hard pressed and of mixed fortune. *(圖書集成 藝術典 卷698)*

> 宜修德以禳之
>
> Birth: good conduct may avert it. *(統宗 handwritten copy p. 20)*

<a id="za_chong_yin"></a>
### 雜重陰

`za_chong_yin`

Counts 24, 28.

> 算得雜重陰之數為飄流駁雜之人
>
> Birth: a drifting person of mixed fortune. *(圖書集成 藝術典 卷698)*

<a id="dan_yang"></a>
### 單陽

`dan_yang`

Counts 10, 30.

> 單隂筭并不利下不利客單陽筭不利上不利主人也
>
> A single 陰 count is bad for those below and the guest, a single 陽 count for those above and the host. *(金鏡 卷六 p. 907)*

<a id="gu_yin"></a>
### 孤陰

`gu_yin`

Counts 20, 40.

> 單陽幷孤陽為重陽
>
> [The book counts lone with lone as doubled.] See 單陽 for what it says of 單陰. *(金鏡 卷六 p. 907)*

<a id="wu_tian"></a>
### 無天

`wu_tian`

Counts 1–4, 6–9.

> 天變則二曜虧蝕五緯失度彗孛飛流霜雹為害
>
> Heaven changes: eclipses, planets out of course, comets and meteors, harm by frost and hail. *(金鏡 卷六 p. 906)*

<a id="men_du"></a>
### 八門杜塞

`men_du`

Counts 5, 15, 25, 35.

> 若筭得單五十五二十五三十五皆為杜塞無門不利出軍宜深溝髙壘畫地而守之吉
>
> 5, 15, 25 and 35 are shut in, with no gate. Do not march; dig in and hold the ground. *(金鏡 卷九 p. 920)*

<a id="zhu_suan_he_gong"></a>
### 張良's test

`zhu_suan_he_gong`, `ke_suan_he_gong`

A second test of harmony: the count's odd or even against Tai-Yi's palace. The two tests often disagree and the calculator gives both.

> 太乙在陽宮算得耦在陰宮算得奇其陰陽相配為和也 … 太乙在陽宮算得奇在陰宮算得耦陰陽相亢為不和之數也
>
> In a 陽 palace with an even count, or a 陰 palace with an odd one, the two are matched: 和. The other way round they clash: not 和. *(統宗 handwritten copy p. 18)*

<a id="zhu_suan_san_cai"></a>
### 三才 sān cái

`zhu_suan_san_cai`, `ke_suan_san_cai`

Whether the count holds heaven (ten), earth (five) and man (one).

*No meaning read yet.*

<a id="san_cai_ju"></a>
### 三才具足

`san_cai_ju`

All three present.

> 十六以上將吏卒備百事吉
>
> Sixteen or more: general, officers and men are all there, and everything goes well. *(金鏡 卷六 p. 907)*

<a id="wu_tian-2"></a>
### 無天 in a birth chart

`wu_tian`

No ten in the count.

> 無天數者 少而傷父 破產失業
>
> Birth: loses the father young, and property and trade with him. *(圖書集成 藝術典 卷698)*

<a id="wu_di"></a>
### 無地 wú dì

`wu_di`

No five in the count.

> 地有變山崩地震川竭蝗蝻
>
> Earth changes: landslides, earthquakes, dry rivers, locusts. *(金鏡 卷六 p. 907)*

> 無地數者 少而傷母 破廢田宅 而損妻也
>
> Birth: loses the mother young; land, house and wife suffer. *(圖書集成 藝術典 卷698)*

<a id="wu_ren"></a>
### 無人 wú rén

`wu_ren`

No one in the count.

> 人有變口舌妖言更相殘賊疾疫遷移流亡
>
> People change: quarrels, strange rumours, mutual harm, sickness, flight. *(金鏡 卷六 p. 907)*

> 無人數者 有家不立 有官不守 失人之所
>
> Birth: a home that does not stand and an office not kept. *(圖書集成 藝術典 卷698)*

<a id="zhu_suan_chang_duan"></a>
### 長短 cháng duǎn

`zhu_suan_chang_duan`, `ke_suan_chang_duan`, `chang`, `duan`

Long (`chang`) is eleven or more, short (`duan`) ten or less.

> 算長者可久遠而事之宜緩也
>
> Long: one may go far and long; act without haste. *(統宗 卷五, 02094395.cn n13–n14)*

> 算短者乃促逼而事之宜急也
>
> Short: one is pressed; act quickly. *(統宗 卷五, 02094395.cn n13–n14)*

> 長多利深入短少利淺入長為勝短為負
>
> Long and large, go deep; short and small, keep shallow. Long wins, short loses. *(金鏡 卷六 p. 906)*

*金鏡 calls only a single-digit count short and leaves 10 unplaced; the calculator follows 統宗.*

<a id="duo_suan"></a>
### 多少 duō shǎo

`duo_suan`, `zhu`, `ke`

Which side has the larger count, host (`zhu`) or guest (`ke`); empty when equal.

> 客以多算臨少算則主人敗
>
> The guest brings the larger count against the smaller: the host is beaten. *(統宗 卷五, 02094395.cn n15)*

> 客以少算臨多算則主人勝
>
> The guest brings the smaller against the larger: the host wins. *(統宗 卷五, 02094395.cn n15)*

<a id="zhu_suan-2"></a>
### 五音 (last digit) wǔ yīn

`zhu_suan`, `ke_suan`

Not a separate output: read the last digit. 1 or 2 is 宮, the ruler; 3 or 4 徵, the ancestral temple; 5 羽, the consort; 7 商, the heirs; 9 or 10 角, sickness.

*A summary of 金鏡 卷六 p. 906–907, not a quotation. The passage gives no note for 6 and 8 that could be read safely.*

<a id="ding_ji_mu"></a>
### 定計目, 定算, 定大將, 定參將 dìng

`ding_ji_mu`, `ding_suan`, `ding_da_jiang`, `ding_can_jiang`

A third eye, count and pair of generals, worked from 合神 on the guest's side.

> 客定計目大將本經元無起自太乙術之以助客也其法幽微故聖人隱此
>
> The original classic has no such eye and general; a Tai-Yi text began them to help the guest. The method is subtle, so the sages kept it hidden. *(統宗 卷六, 02094395.cn n56)*

*No omen of its own read. Only under 統宗.*

## The ten 太乙 and their courses

Slow spirits that matter in year charts. Each is read by the region of the palace it stands in, and by who stands there with it. Under 統宗's names, 直符 is a fire spirit and not the duty star below.

<a id="san_ji"></a>
### 三基太乙 sān jī

`san_ji`

The three foundations: `jun_ji`, `chen_ji` and `min_ji`, each on a branch.

*No meaning read yet.*

<a id="jun_ji"></a>
### 君基 jūn jī

`jun_ji`

The ruler. Thirty years in a place.

> 君基太乙者人君之象也 … 君基所臨之邦其君修德上符天道下合民心則其化昇平民登富壽兵強將勇遠近歸服
>
> The sign of the ruler. Where it stands, if he is good, there is peace, wealth, long life, and strong arms, and near and far submit. *(統宗 卷六, 02094395.cn n76–n77)*

> 其若人君妄興徭役 … 則主水旱災傷兵革疾疫災害並臻
>
> If he raises needless labour, then flood, drought, war and sickness come together. *(統宗 卷六, 02094395.cn n76–n77)*

> 所臨之地至宜服其地或幸其方以應兆也
>
> It is best to hold that land or visit it, to answer the sign. *(金鏡 卷五 p. 896)*

> 皇室鞏固海宇肅清
>
> With 五福: the royal house is firm and the realm clear. *(統宗 卷六, 02094395.cn n77–n78)*

<a id="chen_ji"></a>
### 臣基 chén jī

`chen_ji`

The ministers. Three years in a place.

> 臣基太乙者輔相之象也 … 所臨之邦其地人可引為文武之任於王室有益也
>
> The sign of the chief ministers. People from where it stands may be raised to civil and military office, to the good of the throne. *(統宗 卷六, 02094395.cn n85–n86)*

> 所臨之分宜進獻以供聖人也
>
> That region should send gifts to the sage. *(金鏡 卷五 p. 896)*

> 賢者進朝民安其業政訟和平
>
> With 民基: the worthy come to court, people are settled, government is calm. *(統宗 卷六, 02094395.cn n85–n86)*

> 其分兵盜
>
> With 天乙: war and robbers in that region. *(統宗 卷六, 02094395.cn n85–n86)*

> 禮法不中民無所措化為火旱
>
> With 直符: laws miss the mark and people do not know what to do; fire and drought. *(統宗 卷六, 02094395.cn n85–n86)*

<a id="min_ji"></a>
### 民基 mín jī

`min_ji`

The common people. One year in a place.

> 民基太乙者庶民之象也 … 所在之邦其民富庶五谷豐登無兵徭疾疫之災
>
> The sign of the common people. Where it stands they are many and well off, harvests are full, and there is no war, forced labour or plague. *(統宗 卷六, 02094395.cn n89)*

> 其民富壽
>
> With 五福: the people are rich and long-lived. *(統宗 卷六, 02094395.cn n90–n91)*

> 其分兵盜飢荒霜雪殺物
>
> With 天乙: war, robbers, famine, killing frost. *(統宗 卷六, 02094395.cn n90–n91)*

> 火旱傷災飛蝗為害
>
> With 直符: fire, drought and locusts. *(統宗 卷六, 02094395.cn n90–n91)*

> 水澇飢荒民多流蕩
>
> With 四神: flood, famine and people adrift. *(統宗 卷六, 02094395.cn n90–n91)*

> 稼穡豐收及興兵役之事
>
> With 小遊: a good harvest, and troops and labour raised. *(統宗 卷六, 02094395.cn n90–n91)*

<a id="wu_fu"></a>
### 五福 wǔ fú

`wu_fu`

The five blessings. Forty-five years in each of five palaces: 乾, 艮, 巽, 坤 and the centre.

> 五福太乙者上天賜福之神也所臨分野四十五年理天十五年風調雨順 … 理地十五年山出美玉地產靈芝 理人十五年世出英傑
>
> The spirit by which heaven gives blessings. Of its forty-five years fifteen order heaven, with wind and rain in season; fifteen earth, with jade and rare herbs; fifteen people, with great men. *(統宗 卷六, 02094395.cn n92–n94)*

> 有五德一曰君壽二曰國英三曰邊靜四曰臣賢五曰民安
>
> Its five gifts: a long-lived ruler, talent, quiet borders, worthy ministers, a people at peace. *(統宗 卷六, 02094395.cn n92–n94)*

> 所臨之分無兵革疾疫饑荒水旱之災
>
> Where it stands there is no war, plague, famine, flood or drought. *(金鏡 卷五 p. 897)*

<a id="da_you"></a>
### 大遊 dà yóu

`da_you`

The great traveller. Thirty-six years in each of eight palaces; 288 years round.

> 十二年治天十二年治地十二年治人考較人君善惡
>
> Twelve years it orders heaven, twelve earth, twelve people, weighing the good and ill of rulers. *(金鏡 卷五 p. 898)*

> 太遊太乙者馭七宮之氣金神也 … 二百八十八年一周而行其罰
>
> It drives the qi of palace 7 and is a metal spirit; in 288 years it goes round and deals its penalties. *(統宗 卷七, 02094396.cn n23)*

> 若太遊太乙臨二七六乙之地為治陰宮則災在夷狄之國中原陽國得安
>
> In palaces 2, 7, 6 and 1 it governs the 陰 side: the harm is among the outer peoples and the central plain is safe. [一 is written 乙 on the page.] *(統宗 卷七, 02094396.cn n24)*

> 太遊太乙與五福同宮兵革之災降於對衝之分
>
> With 五福: war falls on the region opposite. *(統宗 卷七, 02094396.cn n24)*

> 太遊與天乙同宮其分亦興兵革為害天變怪異
>
> With 天乙: war in that region, and strange signs in the sky. *(統宗 卷七, 02094396.cn n24)*

> 盜賊飛蝗草木不生
>
> With 地乙: robbers and locusts, and nothing grows. *(統宗 卷七, 02094396.cn n25)*

> 兵刃火旱
>
> With 直符: blades, fire and drought. *(統宗 卷七, 02094396.cn n25)*

> 水旱飢饉人民流移
>
> With 四神: flood, drought, famine, people on the move. *(統宗 卷七, 02094396.cn n25)*

> 兵喪水旱凶暴大作
>
> With 小遊: war, mourning, flood, drought and great violence. *(統宗 卷七, 02094396.cn n25)*

<a id="da_you_tian_mu"></a>
### 大遊天目 dà yóu tiān mù

`da_you_tian_mu`

The great traveller's eye, on one of the sixteen places.

*No meaning of its own read yet.*

<a id="xiao_you"></a>
### 小遊 xiǎo yóu

`xiao_you`

The small traveller: the same round as Tai-Yi on the annual board.

*統宗 reads the annual board itself for it, so see `taiyi_palace` and the flags. With other spirits, see 民基 and 大遊.*

<a id="si_shen"></a>
### 四神 sì shén

`si_shen`

A water spirit. Three years in each of twelve stations.

> 四神太乙者水神也其神所臨之分紀綱有道之代即昌無道之代即亡 … 若臨生旺有氣有道之邦其殃自息
>
> A water spirit. An age of good order prospers where it stands, a lawless one falls. In a well-ruled land in its strength the harm stops by itself. *(統宗 卷七, 02094396.cn n9)*

> 兵革水旱飢荒
>
> War, flood, drought and famine. *(金鏡 卷五 p. 899)*

<a id="tian_yi"></a>
### 天乙 tiān yǐ

`tian_yi`

A metal spirit. Three years in each of twelve stations.

> 天乙太乙者金神之謂也 … 其神所經之分為兵為喪多主暴兵殺戮 … 及霜雪而肅物也
>
> A metal spirit. Where it passes there is war and mourning, sudden troops and slaughter, and frost that kills. *(統宗 卷七, 02094396.cn n1)*

> 為金能决斷主兵喪也
>
> Being metal it decides; it rules war and mourning. *(金鏡 卷五 p. 899)*

<a id="di_yi"></a>
### 地乙 dì yǐ

`di_yi`

An earth spirit. Three years in each of twelve stations.

> 地乙太乙者土神也掌地之方 … 所守之宮有災兵喪若臨無道之邦主飛蝗疾疫五谷荒儉庶民流亡
>
> An earth spirit. Where it keeps there is harm, war and mourning; in a lawless land locusts, plague, poor harvests and people in flight. *(統宗 卷七, 02094396.cn n4)*

*金鏡's paragraph on it is missing in the edition read.*

<a id="zhi_fu"></a>
### 直符 (太乙) zhí fú

`zhi_fu`

A fire spirit. Three years in each of twelve stations.

> 直符太乙者火神也乃天地之使者天遣觀察治道 … 得道者助之失道者咎之若臨失理之國無道之邦主火光旱涸之災
>
> A fire spirit, a messenger sent to watch how lands are ruled. It helps the good and faults the bad; a lawless land has fires and dries up. *(統宗 卷七, 02094396.cn n7)*

<a id="jiang_gong"></a>
### 絳宮, 明堂, 玉堂

`jiang_gong`, `ming_tang`, `yu_tang`

The three stations beyond the nine palaces, for the four spirits above. Regions: 交州, 益州, 幽州 (金鏡 卷八 p. 912–918).

*Places only. No omen of their own read.*

## 九宮貴神, the nine noble spirits

`jiu_gong_gui_shen` gives the palace of each, in a year chart. 統宗's general rule: with 五福 or the three foundations their harm is removed; with 太乙, 大遊, 小遊 or 四神 it comes. The side a spirit overcomes is good to attack and the side it fears good to hold (統宗 卷十一 n59–n75).

<a id="jiu_gong_gui_shen"></a>
### 九宮貴神 jiǔ gōng guì shén

`jiu_gong_gui_shen`

The nine as a set, one to a palace.

*The general rule is above; each spirit follows.*

<a id="tai_yi"></a>
### 太乙 tài yǐ

`jiu_gong_gui_shen.tai_yi`

Belongs to 坎, water.

> 天氣溟渤地氣堅寒 … 霖雨作河決水湧五谷不實
>
> Dark skies and frozen ground; long rain, burst rivers, empty grain. *(統宗 卷十一, 02094397.cn n59–n75)*

<a id="she_ti"></a>
### 攝提 shè tí

`jiu_gong_gui_shen.she_ti`

Belongs to 坤, earth.

> 天多陰霧霜傷萬物
>
> Much fog and cloud; frost harms everything. *(統宗 卷十一, 02094397.cn n59–n75)*

> 雨露溫潤萬物平康國生嘉瑞
>
> With a lucky spirit: gentle rain and dew, all at peace, good signs in the land. *(統宗 卷十一, 02094397.cn n59–n75)*

<a id="xuan_yuan"></a>
### 軒轅 xuān yuán

`jiu_gong_gui_shen.xuan_yuan`

Belongs to 震, wood.

> 木氣化風万物舒榮
>
> Wood turns to wind and everything opens and thrives. *(統宗 卷十一, 02094397.cn n59–n75)*

> 風災損物禾稼不成
>
> With an unlucky one: wind damage and failed crops. *(統宗 卷十一, 02094397.cn n59–n75)*

<a id="zhao_yao"></a>
### 招搖 zhāo yáo

`jiu_gong_gui_shen.zhao_yao`

Belongs to 巽, wood.

> 風災傷物節令不調旱澇不均禾稼不收絲麻致損政令不興
>
> Harm by wind, seasons out of step, uneven rain, lost crops and silk; orders are not carried out. *(統宗 卷十一, 02094397.cn n59–n75)*

<a id="tian_fu"></a>
### 天符 tiān fú

`jiu_gong_gui_shen.tian_fu`

Belongs to the centre, earth.

> 亦名天之使而居中行八方也主土工動徭旱澇飛蝗疾疫之事
>
> Heaven's envoy, who sits at the centre and travels the eight sides: building works, forced labour, drought, flood, locusts and plague. *(統宗 卷十一, 02094397.cn n59–n75)*

<a id="qing_long"></a>
### 青龍 qīng lóng

`jiu_gong_gui_shen.qing_long`

Belongs to 乾, metal.

> 天氣不通地氣不滋 … 嚴霜傷物白埃四起
>
> Heaven's qi does not pass and earth gives no moisture; hard frost, white dust on all sides. *(統宗 卷十一, 02094397.cn n59–n75)*

<a id="xian_chi"></a>
### 咸池 xián chí

`jiu_gong_gui_shen.xian_chi`

Belongs to 兌, metal.

> 西風至醎鹵生白埃起霜杀物
>
> West wind, salt earth, white dust, killing frost. *(統宗 卷十一, 02094397.cn n59–n75)*

<a id="tai_yin"></a>
### 太陰 tài yīn

`jiu_gong_gui_shen.tai_yin`

Belongs to 艮, earth.

> 天地失色日月無光昏霧晦暝 … 歲無豐稔
>
> Sky and earth lose their colour, sun and moon their light; fog and dark, no full harvest. *(統宗 卷十一, 02094397.cn n59–n75)*

<a id="tian_yi-2"></a>
### 天乙 tiān yǐ

`jiu_gong_gui_shen.tian_yi`

Belongs to 離, fire.

> 又名禍神 … 酷燥氣蒸暴虐令行亢旱飛蝗時發瘟瘴
>
> Also called the spirit of harm: burning dry, cruel orders, drought, locusts, outbreaks of fever. *(統宗 卷十一, 02094397.cn n59–n75)*

## 三旗, the three banners

`san_qi` gives a branch for each, in a year chart. 統宗 says the three are Tai-Yi's messengers, who go round the lands below and deal its penalties, and that it is worst when they meet the year's own branch (統宗 卷十一 n113–n114).

<a id="qing_long_qi"></a>
### 青龍旗 qīng lóng qí

`qing_long_qi`

Goes with the year branch.

> 在木多風在火炎旱在土土工在金兵戈在水湧澇
>
> On wood much wind, on fire drought, on earth building works, on metal arms, on water floods. *(統宗 卷十一, 02094397.cn n115–n117)*

<a id="hei_qi"></a>
### 黑旗 (太陰) hēi qí

`hei_qi`

Three years in a place.

> 三年一小考九年一大考小考則小飢大考則大飢以行其罰
>
> A small trial every three years and a great one every nine: a small trial brings a small famine, a great one a great famine. *(統宗 卷十一, 02094397.cn n119)*

<a id="chi_qi"></a>
### 赤旗 (害氣) chì qí

`chi_qi`

Starts at 亥 and goes back through 亥, 申, 巳, 寅, one a year.

> 其神所考合會之歲水旱災傷飛蝗竟野兵戈盜賊五谷不登以行其罰
>
> In a year it meets the others: flood, drought, locusts over the fields, arms, robbers and failed grain. *(統宗 卷十一, 02094397.cn n121)*

> 考治寅卯木鄉之年歲旱亢熱人民不安桑麻不成木果不實
>
> On 寅 or 卯: drought and heat, people uneasy, no silk or hemp, no fruit. *(統宗 卷十一, 02094397.cn n121)*

> 考治巳午火鄉之年亢旱焦禾
>
> On 巳 or 午: drought that scorches the crops. *(統宗 卷十一, 02094397.cn n121)*

> 考治申酉金鄉之年寒熱不調雷電不時兵火侵凌民多疾疫
>
> On 申 or 酉: cold and heat out of order, thunder out of season, war and fire, much sickness. *(統宗 卷十一, 02094397.cn n121)*

> 考治亥子水鄉之年水旱不均民飢疫疠
>
> On 亥 or 子: uneven rain, hunger and plague. *(統宗 卷十一, 02094397.cn n121)*

<a id="san_qi"></a>
### 二合, 三合

`san_qi`

When banners share a branch.

> 三年有一二之合九年有一三之會二合災輕 … 三合災重
>
> Two meet once in three years and all three once in nine. Two together is light harm, three heavy. *(統宗 卷十一, 02094397.cn n122)*

## 九星, the nine stars

`jiu_xing.palaces` gives each star's palace and `zhi_fu_xing` the star on duty, in a year chart. 統宗 ties them to the Dipper and adds: 已上九星遇太乙掩迫關囚擊格提挾之年災發如其所主, in a year when one meets 掩, 迫, 關, 囚, 擊, 格 or 提挾, harm breaks out in what it rules (統宗 卷六 n59).

<a id="tian_peng"></a>
### 天蓬 tiān péng

`tian_peng`

Unlucky as a duty star, by 統宗's list.

> 主撼動不寧更易之事
>
> Shaking, unrest and change. *(統宗 卷六, 02094395.cn n57–n62)*

<a id="tian_nei"></a>
### 天內 (天芮) tiān nèi

`tian_nei`

Unlucky as a duty star, by 統宗's list.

> 主戈甲盜賊法興之事
>
> Arms and armour, robbers, laws brought in. *(統宗 卷六, 02094395.cn n57–n62)*

<a id="tian_chong"></a>
### 天衝 tiān chōng

`tian_chong`

Unlucky as a duty star, by 統宗's list.

> 主兵戈殺法之事
>
> Arms, killing and the law. *(統宗 卷六, 02094395.cn n57–n62)*

<a id="tian_fu_star"></a>
### 天輔 tiān fǔ

`tian_fu_star`

Lucky as a duty star, by 統宗's list.

> 主倉廩五谷之事
>
> Granaries and grain. *(統宗 卷六, 02094395.cn n57–n62)*

<a id="tian_qin"></a>
### 天禽 tiān qín

`tian_qin`

Lucky as a duty star, by 統宗's list.

> 主中央四方殺有罪之事
>
> Putting the guilty to death, at the centre and on all sides. *(統宗 卷六, 02094395.cn n57–n62)*

<a id="tian_xin"></a>
### 天心 tiān xīn

`tian_xin`

Lucky as a duty star, by 統宗's list.

> 主理伐無道之事
>
> Ordering things and punishing the lawless. *(統宗 卷六, 02094395.cn n57–n62)*

<a id="tian_zhu"></a>
### 天柱 tiān zhù

`tian_zhu`

Unlucky as a duty star, by 統宗's list.

> 主中過號令之象
>
> Faults at the centre; commands. *(統宗 卷六, 02094395.cn n57–n62)*

<a id="tian_ren"></a>
### 天任 tiān rèn

`tian_ren`

Lucky as a duty star, by 統宗's list.

> 主陰刑女主之象
>
> Hidden punishment; a woman who rules. *(統宗 卷六, 02094395.cn n57–n62)*

<a id="tian_ying"></a>
### 天英 tiān yīng

`tian_ying`

Unlucky as a duty star, by 統宗's list.

> 主陽德天子之象
>
> 陽 virtue; the Son of Heaven. *(統宗 卷六, 02094395.cn n57–n62)*

<a id="jiu_xing"></a>
### 直符星 zhí fú xīng

`jiu_xing`, `zhi_fu_xing`

The star on duty: one of the nine above.

*Read the star itself.*

## 文昌九宮

`wen_chang_jiu_gong` gives a `palace` and a `star`, thirty years each, in a year chart. 統宗 reads the region by the year's stem, and worse when it meets Tai-Yi's palace (會於太乙宮者為災重, 統宗 卷六 n72).

<a id="wen_chang_jiu_gong"></a>
### 文昌, 玄鳳, 明雄, 陰德, 招搖, 華明, 玄武, 玄冥, 雄明

`wen_chang_jiu_gong`, `wen_chang_star`, `xuan_feng`, `ming_xiong`, `yin_de_star`, `zhao_yao_star`, `hua_ming`, `xuan_wu`, `xuan_ming`, `xiong_ming`

Palaces 1 to 9 in that order. Regions: 冀州, 荊州, 青州, 徐州, 豫州, 雍州, 梁州 and 益州, 兗州, 揚州.

> 甲乙之下其分野有疾風雷雨之災
>
> 甲 or 乙 year: gales, thunder and rain in that region. *(統宗 卷六, 02094395.cn n71–n72)*

> 丙丁之下其分也有火旱之災口舌妖言
>
> 丙 or 丁: fire, drought, quarrels and rumours. *(統宗 卷六, 02094395.cn n71–n72)*

> 戊己之下 … 有土工蝗蟲崩陷喪亡之災
>
> 戊 or 己: building works, locusts, landslides and deaths. *(統宗 卷六, 02094395.cn n71–n72)*

> 庚辛之下 … 有兵戈盜賊攻戰死喪之災
>
> 庚 or 辛: arms, robbers, battle and mourning. *(統宗 卷六, 02094395.cn n71–n72)*

> 壬癸之下 … 大水之災及后妃不安之事
>
> 壬 or 癸: great floods, and trouble among the consorts. *(統宗 卷六, 02094395.cn n71–n72)*

## 十精, the ten essences

`shi_jing`. The handwritten copy uses these for weather only: 是十精太乙者顓算風雨陰晴之法也, “a method just for wind, rain, cloud and sun” (p. 8). A day or hour chart is the natural place for them. In season the change is quick, out of season slow (值旺相氣天變速休囚氣天變遲, p. 8).

<a id="tian_huang"></a>
### 天皇 tiān huáng

`tian_huang`

One of the ten.

> 日暈大風
>
> With Tai-Yi: a halo round the sun and great wind. *(統宗 handwritten copy p. 1)*

<a id="di_fu"></a>
### 帝符 dì fú

`di_fu`

One of the ten.

> 日暈大風
>
> With Tai-Yi: a halo round the sun and great wind. *(統宗 handwritten copy p. 2)*

<a id="tian_shi"></a>
### 天時 tiān shí

`tian_shi`

One of the ten.

> 有風雲卒起或即陰雨
>
> With Tai-Yi: wind and cloud rise suddenly, or it turns to rain. *(統宗 handwritten copy pp. 2–3)*

<a id="tian_zun"></a>
### 天尊 tiān zūn

`tian_zun`

One of the ten.

> 大陰雨寒
>
> With Tai-Yi, in strength: heavy cloud, rain and cold. *(統宗 handwritten copy p. 3)*

<a id="fei_niao"></a>
### 飛鳥 fēi niǎo

`fei_niao`

One of the ten.

> 天星有變 … 有大風
>
> In strength, signs among the stars; otherwise great wind. *(統宗 handwritten copy p. 3)*

<a id="wu_xing"></a>
### 五行 wǔ xíng

`wu_xing`

One of the ten.

> 暴風大寒雲氣昏暗或雨
>
> Gales, great cold, dark cloud, or rain. *(統宗 handwritten copy p. 4)*

<a id="ba_feng"></a>
### 八風 bā fēng

`ba_feng`

One of the ten.

> 雲氣小雨合在陰宮為雨陽宮為風
>
> Cloud and light rain; with Tai-Yi in a 陰 palace rain, in a 陽 palace wind. *(統宗 handwritten copy pp. 4–5)*

<a id="wu_feng"></a>
### 五風 wǔ fēng

`wu_feng`

One of the ten.

> 日月有變連陰或不見天日暴風疾雨並作
>
> Signs in sun and moon, days of cloud or no sky at all, gales and driving rain. *(統宗 handwritten copy p. 5)*

<a id="san_feng"></a>
### 三風 sān fēng

`san_feng`

One of the ten.

> 日月無光寒風四起
>
> Sun and moon without light; cold wind on all sides. *(統宗 handwritten copy pp. 5–6)*

<a id="shi_jing"></a>
### 合在陽宮, 陰宮

`shi_jing`

帝符, 天尊, 天時, 五風, 八風, 三風 or 五行 with Tai-Yi.

> 合在陽宮則為晴為旱合在陰宮則為陰為雨
>
> Together in a 陽 palace: sun and drought. In a 陰 palace: cloud and rain. *(統宗 handwritten copy p. 7)*

*The tenth essence, 太乙數, is the 局 number itself (`ju`).*

## Cycles of disaster

Long counts of years, in a year chart under 統宗.

<a id="yang_jiu_xian"></a>
### 陽九 yáng jiǔ

`yang_jiu_xian`, `xiao_xian`, `nian`

Which small round of 456 years the year stands in (`xiao_xian`) and which year of it (`nian`).

> 極有大小 禍有淺深 … 小數之極大國弱小國強
>
> Endings are great or small and the harm deep or shallow. At the end of a small round great states weaken and small ones grow strong. *(統宗 卷十, 02094397.cn n27)*

<a id="bai_liu_xian"></a>
### 百六 bǎi liù

`bai_liu_xian`

The same for rounds of 288 years.

> 大數之終災深 小限之終災淺
>
> At the end of the great round the harm is deep; at the end of a small one, shallow. *(統宗 卷十, 02094397.cn n29–n30)*

<a id="jiu_e"></a>
### 九厄 jiǔ è

`jiu_e`, `li`, `li_nian`, `zai`, `zai_nian`

Which of nine long 曆 the year stands in (`li`), the year in it (`nian`) of its length (`li_nian`), what closes it (`zai`) and for how many years (`zai_nian`).

*No meaning read yet.*

<a id="han"></a>
### 旱, as `zai` hàn

`han`

Drought closes the 曆.

> 五陽主旱 … 旱為凶荒炎旱之年也
>
> The five 陽 crises are droughts: years of scorching and dearth. *(統宗 卷十, 02094397.cn n44)*

*Said of what closes the 曆, not of this year.*

<a id="shui"></a>
### 水, as `zai` shuǐ

`shui`

Flood closes the 曆.

> 四陰主水 … 水為雨澇
>
> The four 陰 crises are floods: years of rain and standing water. *(統宗 卷十, 02094397.cn n44)*

*Said of what closes the 曆, not of this year.*

## Calendar and working fields

These place the moment or feed the calculation. Where a passage says what the scale is for, it is given. Otherwise no meaning has been read, and none is expected.

<a id="scale"></a>
### 歲計, 月計, 日計, 時計

`scale`

Which of the four charts it is, and whom it is read for. The handwritten copy gives the year chart to the ruler, the month chart to high ministers, the day chart to officials and the people, and the hour chart to generals (p. 18; a summary).

> 日計之篇專論人之命限
>
> The day reckoning speaks of a person's own span. *(統宗 handwritten copy p. 18)*

<a id="ju"></a>
### 局, 遁 jú, dùn

`ju`, `dun`, `yang_dun`, `yin_dun`

Which of 72 boards, and whether the 陽 or the 陰 set.

*No meaning read yet.*

<a id="ji_nian_native"></a>
### 積年, 紀, 元

`ji_nian_native`, `ji_nian_notation`, `inclusive`, `elapsed`, `ji_shi_360`, `ji_yue_360`, `ji_ri_360`, `ji_sixty`, `wu_zi_yuan`

The running count from the book's starting point, and the place in its rounds of 360 and 60.

*Working steps.*

<a id="taisui"></a>
### 太歲, 干支

`taisui`, `yue_gan_zhi`, `ri_gan_zhi`, `nian_gan_zhi`, `shi_gan_zhi`

The year, month, day and double-hour in the cycle of sixty, 0 for 甲子 to 59 for 癸亥.

*No meaning read yet for a pillar by itself.*

<a id="zi"></a>
### 十二支 shí èr zhī

`zi`, `chou`, `yin_branch`, `mao`, `chen`, `si`, `wu_branch`, `wei`, `shen`, `you`, `xu`, `hai`

The twelve branches, in order: 子 丑 寅 卯 辰 巳 午 未 申 酉 戌 亥. Here, a place on the ring.

*No meaning read yet.*

<a id="qian"></a>
### 八卦, 中

`qian`, `kan`, `gen`, `zhen`, `xun`, `li`, `kun`, `dui`, `zhong`

The eight directions and the centre, in order: 乾 坎 艮 震 巽 離 坤 兌 中. For their palaces see “The nine palaces”.

*No meaning read yet.*

<a id="nian_jia"></a>
### 年家, 月家, 日家, 時家, 命法

`nian_jia`, `yue_jia`, `ri_jia`, `shi_jia`, `ming_fa`

Names of the charts in `scale`: year, month, day, double-hour, birth.

*Names only.*

<a id="chart_id"></a>
### Settings

`chart_id`, `lineage_profile`, `tongzong_dade`, `jinjing_kaiyuan`, `boundary_params`, `year_rollover`, `dong_zhi`, `li_chun`, `lunar_new_year`, `named_sui`, `month_rollover`, `jie_qi`, `shuo`, `named_month`, `day_rollover`, `zi_chu`, `zi_zheng`, `named_day`, `day_count`, `modern_29277`, `day_dun`, `yang_only`, `xia_zhi_basis`, `ping_qi`, `ding_qi`, `time_basis`, `local_apparent`, `pillar_basis`, `ming_method`, `xing_pan`, `ming_shu`, `named`

The request as the calculator understood it: which book it follows, where a year, month or day begins, and which birth method was used.

*Settings, not results. They are explained in [STATUS.md](STATUS.md).*

<a id="board"></a>
### Groups of fields

`board`, `flags`, `ming`, `xing`, `palaces`, `palace`, `star`, `gan_zhi`

Names that only hold other fields: the board and its flags, the birth chart and its sixteen stars, the palaces of the nine stars, and a pillar.

*Look inside them.*

## Birth charts (命法): the three numbers and the pillars

A birth chart is under `ming`. It is read from twelve houses and sixteen stars. The meanings in this part and the next three are from 圖書集成 藝術典 卷698–702 (太乙星命) and the handwritten copy.

<a id="xing_bie"></a>
### 男女, 順逆

`xing_bie`, `nan`, `nv`, `shun_ni`, `shun`, `ni`

Sex, and the way the limits run: forward (順) or back (逆).

*Working fields.*

<a id="tian_shu"></a>
### 天數, 地數, 人數

`tian_shu`, `di_shu`, `ren_shu`

Three remainders of the day count, by 720, 72 and 12. They place the stars.

*Working fields.*

<a id="gong_wei"></a>
### 命宮, 身宮 mìng gōng, shēn gōng

`gong_wei`, `shen_gong`, `tian_pan`

The branch of each house (`gong_wei`), the palace of the body (`shen_gong`), and the sky plate turned over the ground one (`tian_pan`). Read the star in them first.

> 如所臨宮中無星取對宮星用若對宮無星取三合星用之
>
> If no star stands in the palace, use those of the palace opposite; if that is empty too, those of the two in 三合 with it. *(統宗 handwritten copy p. 36)*

<a id="zhi"></a>
### 星在支, 地盤, 宮

`zhi`, `di_pan`, `gong`

For each star: its branch, the ground branch it is read at, and the house it falls in.

*Places only.*

<a id="lu_zhu"></a>
### 天元祿主 lù zhǔ

`lu_zhu`

The star that rules the person's rank, from the day's stem: 甲己 君基, 乙庚 主大將, 丙辛 客大將, 丁壬 小遊, 戊癸 始擊.

*Read the star, and the house it stands in.*

<a id="fei_lu"></a>
### 飛祿, 飛馬 fēi lù, fēi mǎ

`fei_lu`, `fei_ma`

Two courses that visit a house a year.

> 福星多凶星少凶不能勝吉其福自伏
>
> Where lucky stars are many and unlucky few, the bad cannot beat the good. *(統宗 handwritten copy p. 34)*

<a id="hei_fu"></a>
### 黑符, 受氣 hēi fú, shòu qì

`hei_fu`, `shou_qi`

A branch taken from the hour's stem; and the sexagenary place from which 百六 is counted.

*No meaning read yet for 黑符. 受氣 is a working step.*

<a id="xian"></a>
### 限 (limits) xiàn

`xian`, `qi_gong`, `zhu_nian`, `hou_nian`

Spans of life. Each gives a starting branch (`qi_gong`), the years in it (`zhu_nian`), the years in each later one (`hou_nian`) and the way it runs. To read one, find the house and the stars it has reached.

*No meaning read yet.*

<a id="yang_jiu"></a>
### 陽九限, 百六限, 百六小限

`yang_jiu`, `bai_liu`, `bai_liu_xiao`

The limits of trouble: ten years a house for the great ones, one for the small.

*The harm they bring is softened by a harmonious count: see 下和. No separate text for each house read.*

<a id="da_yun"></a>
### 大運, 大遊真限, 限元, 真運, 小運

`da_yun`, `da_you_zhen`, `xian_yuan`, `zhen_yun`, `xiao_yun`

Other courses through the houses.

*No meaning read yet beyond that of the houses and stars they reach.*

<a id="liu_nian"></a>
### 流年, 歲, 三限 (初 中 末) liú nián

`liu_nian`, `sui`, `san_xian`, `chu`, `mo`

The year of life asked for: the age, which third of life it is in, and the house each limit has reached.

*Read the houses and stars reached, and “A year of life” below.*

<a id="gua_xian"></a>
### 卦限, 流年卦, 月卦

`gua_xian`, `liu_nian_gua`, `yue_gua`

The line of the birth hexagrams now running, and the hexagrams of the year and the month.

*See 出身卦 for how the copy uses them.*

<a id="chu_shen_gua"></a>
### 出身卦, 立業卦 chū shēn guà, lì yè guà

`chu_shen_gua`, `li_ye_gua`, `gua`, `yao`

Two hexagrams (1 to 64 in the copy's order) and the line on duty.

> 當生取得卦爻以明平生分定進退之事 流年所得卦爻以明一年所係之事 逐月所得之卦以明一月所係之事
>
> The hexagram of birth shows what is set for a whole life; that of a year, the year's affairs; that of a month, the month's. *(統宗 handwritten copy p. 33)*

*The copy sends the reader to the hexagrams themselves. No meaning for each one is copied here.*

## The sixteen stars in a birth chart

`ming.xing`. What each star stands for, by itself. “Strong” and “weak” are the branches where the book calls it 旺 and 陷.

<a id="wu_fu-2"></a>
### 五福

`ming.xing.wu_fu`

Of 陽 earth. Strong in 辰戌丑未; weak in 寅卯.

> 上天賜福之神 … 主五福兼備 聰敏正直
>
> The spirit by which heaven gives blessings. All five blessings, a quick mind and an upright nature. *(圖書集成 藝術典 卷699)*

<a id="jun_ji-2"></a>
### 君基

`ming.xing.jun_ji`

Of 陽 earth. Strong in 辰戌丑未; weak in 寅卯.

> 貴人星 … 主科甲巍峨 職任清顯 … 秉性威嚴 立身純正
>
> A noble star. High examination honours, clean and eminent office; stern and upright. *(圖書集成 藝術典 卷699)*

<a id="chen_ji-2"></a>
### 臣基

`ming.xing.chen_ji`

Of 陽 earth. Strong in 辰戌丑未; weak in 寅卯.

> 為人心性純樸謹信 臨事不苟 聰明正直 … 最忌五凶同宮
>
> Plain, careful, true to their word, thorough and upright. Most fears to share a house with the five unlucky stars. *(圖書集成 藝術典 卷699)*

<a id="min_ji-2"></a>
### 民基

`ming.xing.min_ji`

Of 陰 earth. Strong in 子丑辰未申; weak in 寅卯酉.

> 財富星 … 主財祿豐盈 … 利實名虛
>
> A star of wealth. Goods in plenty; the profit is real and the fame is not. *(圖書集成 藝術典 卷699)*

<a id="tianmu-2"></a>
### 文昌

`ming.xing.tianmu`

Of 陽 earth. Strong in 辰戌丑未; weak in 寅卯酉.

> 進賢星 … 文明之宿 … 學術精微 天姿俊逸
>
> The star that raises the worthy. Fine learning and a gifted nature. *(圖書集成 藝術典 卷699)*

<a id="jishen-2"></a>
### 計神

`ming.xing.jishen`

Of 陰 earth. Strong in 辰戌丑未; weak in 寅卯.

> 財寶星 … 主千變萬化 百謀百中 … 與凶神相會虛名虛利
>
> A star of treasure. Endless resource, and every plan hits. With unlucky stars, name and profit are empty. *(圖書集成 藝術典 卷699)*

<a id="xiao_you-2"></a>
### 小遊

`ming.xing.xiao_you`

Of 陽 wood. Strong in 亥卯未寅; weak in 申酉.

> 主文章秀麗 學業精微 功名超著
>
> Fine writing, deep study, outstanding success. *(圖書集成 藝術典 卷699)*

<a id="zhu_da_jiang-3"></a>
### 主大將

`ming.xing.zhu_da_jiang`

Of 陽 metal. Strong in 巳酉丑申; weak in 寅午戌.

> 主稟性果敢 學問高明 智謀敏捷 經略出眾
>
> Bold, learned, quick to plan, an able manager. *(圖書集成 藝術典 卷700)*

<a id="ke_da_jiang-2"></a>
### 客大將

`ming.xing.ke_da_jiang`

Of 陽 water. Strong in 申子辰亥; weak in 戌未丑.

> 為人剛烈性快 易喜怒 正直公平 … 宜游宦
>
> Fiery and quick, soon pleased and soon angry, fair. Suited to office away from home. *(圖書集成 藝術典 卷700)*

<a id="zhu_can_jiang-2"></a>
### 主參將

`ming.xing.zhu_can_jiang`

Of 陰 water. Strong in 申子辰亥; weak in 戌未丑.

> 主近貴 成名立業 … 禍福不能自專 乃因人成事
>
> Close to people of rank; makes a name and a living. Luck is not in their own hands: they succeed through others. *(圖書集成 藝術典 卷700)*

<a id="ke_can_jiang"></a>
### 客參將

`ming.xing.ke_can_jiang`

Of 陰 wood. Strong in 亥卯未寅; weak in 申酉.

> 福力本輕 不能自立 必須依貴發福成名 … 宜出遊 不宜坐守
>
> Little luck of their own; rises by leaning on people of rank. Better to travel than to stay. *(圖書集成 藝術典 卷700)*

<a id="shiji-2"></a>
### 始擊

`ming.xing.shiji`

Of fire. Strong in 寅午戌巳. No weak branch is given here.

> 凶神也 … 主性強好殺 … 早離父母 … 惟戊癸生人 … 主有權貴顯
>
> Unlucky. Hard and violent; leaves the parents early. Only for those born on a 戊 or 癸 day does it give power and rank. *(圖書集成 藝術典 卷700)*

<a id="zhi_fu-2"></a>
### 飛符 (直符)

`ming.xing.zhi_fu`

Of 陰 fire. Strong in 寅午戌巳; weak in 亥子.

> 凶神也 … 主破祖離鄉 身孤六親無靠 … 惟寅午戌巳則變凶成吉
>
> Unlucky. Breaks with family and home and stands alone. Only in 寅, 午, 戌 or 巳 does bad turn to good. *(圖書集成 藝術典 卷700)*

<a id="si_shen-2"></a>
### 四神

`ming.xing.si_shen`

Of 陰 water. Strong in 申子辰亥; weak in 戌未丑.

> 凶星也 … 主財物不聚 作事歇滅 孤獨無依 乃僧道高尚之士 … 聚散之星 進退無常
>
> Unlucky. Goods do not gather and work breaks off; alone, a monk or recluse of high mind. A star of gathering and scattering. *(圖書集成 藝術典 卷700)*

<a id="tian_yi-3"></a>
### 天乙

`ming.xing.tian_yi`

Of 陰 metal. Strong in 巳酉丑申; weak in 寅午.

> 凶神也 … 孤獨之星 … 心性耿介 高尚寡合 … 又主剛明果斷
>
> Unlucky. A lonely star: upright, high-minded, few friends; also firm, clear and decided. *(圖書集成 藝術典 卷700)*

<a id="di_yi-2"></a>
### 地乙

`ming.xing.di_yi`

Of 陰 earth. Strong in 子丑辰未申; weak in 寅卯酉.

> 凶神也 實為鰥寡之星 … 主孤僻自強 … 若修德必致大貴
>
> Unlucky, a star of widowhood. Solitary and self-reliant; with good conduct it leads to great rank. *(圖書集成 藝術典 卷700)*

## The twelve houses

For each house, what 圖書集成 藝術典 卷702 (諸神在十二宮吉凶斷) says when a star stands there. Find the star's house in `ming.xing.<star>.gong`. “Strong” means the star is in one of its strong branches, listed above. The lines are short rules from a fortune-telling book of another age, and say so about family, women and illness as such a book would; they are kept as written.

<a id="ming_gong"></a>
### 命宮: Life

`ming_gong`

| Star | The book | In English |
|---|---|---|
| 五福 | 居旺有福壽主貴顯 | Strong: luck, long life and rank |
| 君基 | 寬德多仁 不狡詐 | Generous and kind, not sly |
| 臣基 | 為人本分 謹言多猶豫 | Keeps to their place, speaks with care, often hesitates |
| 民基 | 好德去災 享悠長之福 | Loves good, so trouble leaves; long happiness |
| 文昌 | 仁識義理 | Kind, and knows what is right |
| 計神 | 計較多端 百事成就 | Full of schemes; everything gets done |
| 小遊 | 善於記識 | A good memory |
| 主大將 | 秉性清奇 為人清秀 | Clear and uncommon, refined |
| 客大將 | 性華麗 喜賓朋近貴 | Showy; fond of company and people of rank |
| 主參將 | 依人成事 假貴人之力而發福 | Succeeds through others, by the strength of someone of rank |
| 客參將 | 逢吉星主近貴發福 遇凶則漂流 | With lucky stars, rises near the great; with unlucky ones, drifts |
| 始擊 | 在旺鄉戊癸人遇之貴極 | Strong, and born on a 戊 or 癸 day: the highest rank |
| 飛符 | 聰明伶俐 慷慨成性 … 陷則孤貧困苦 | Clever and open-handed; weak, lonely and poor |
| 四神 | 主孤獨疏六親 | Solitary, distant from family |
| 天乙 | 為人剛介平心 | Firm, upright and even-minded |
| 地乙 | 逢旺會吉主守土邊隅 … 為人性剛 | Strong with lucky stars: guards a border; a hard nature |
| no star | 命宮空 主虛花詐偽 | Empty show and pretence |

<a id="xiong_di"></a>
### 兄弟: Brothers and sisters

`xiong_di`

| Star | The book | In English |
|---|---|---|
| 五福 | 兄弟富貴 我必卑微 | They are rich and honoured, and oneself is low |
| 君基 | 立旺主棠棣生華 外合內差 | Strong: brothers flourish, in harmony outside and at odds within |
| 臣基 | 姊妹多 兄弟少 | Many sisters, few brothers |
| 民基 | 主兄弟成家 合德合心 | They make their homes, of one heart |
| 文昌 | 兄弟聯芳 | All of them do well |
| 計神 | 主兄弟兩母無益 | Two mothers, and no help |
| 小遊 | 兄弟和睦 | On good terms |
| 主大將 | 必居長 | Is the eldest |
| 客大將 | 兩苗異母 不相和睦 | Different mothers, and no harmony |
| 主參將 | 和睦 | On good terms |
| 客參將 | 兩母重出 | Two mothers |
| 始擊 | 各自離散 | Each goes their own way |
| 飛符 | 異居不義 | Live apart, without loyalty |
| 四神 | 離異不睦 | Parted and at odds |
| 天乙 | 兄弟壽不長 | They do not live long |
| 地乙 | 過房隔脈 | Adopted across families |
| no star | 兄弟各居 … 剋薄不義 | They live apart, mean and disloyal |

<a id="qi_qie"></a>
### 妻妾: Wife (partner)

`qi_qie`

| Star | The book | In English |
|---|---|---|
| 五福 | 主得妻力 內助成家 | Her help makes the household |
| 君基 | 德隆位尊 | Great virtue and high place |
| 臣基 | 主能內治 必奪夫權 家業充實 | Runs the house, takes the husband's authority, and it prospers |
| 民基 | 主善治家 有蓄積 | Manages well and saves |
| 文昌 | 內治材美 婚詩禮之門 | Able and fine, from a lettered family |
| 計神 | 能內治 多才德 積蓄財物 | Able, talented and good; lays up goods |
| 小遊 | 妻性愛清潔 | Loves cleanliness |
| 主大將 | 必擅夫權 立旺主諧老 | Holds the husband's authority; strong, they grow old together |
| 客大將 | 贅婿他門 不然重婚離散 | He joins her family, or marries twice and parts |
| 主參將 | 乘旺必納寵扶正 | Strong: a second wife raised to first |
| 客參將 | 主入贅或納寵 | He joins her family, or takes a second |
| 始擊 | 主好色 … 妨三四妻 | Lustful; harms three or four wives |
| 飛符 | 主初婚刑剋 年長方諧白首 | A first marriage fails; a later one lasts to white hair |
| 四神 | 主清潔 德性沉靜 | Clean, calm and good |
| 天乙 | 善能持家 可謂中饋得人 | Keeps house well |
| 地乙 | 宜長配 不然有病刑傷 | Best with an older partner, or there is illness and hurt |
| no star | 刑剋鰥寡休離 | Widowhood, divorce and separation |

<a id="nan_nv"></a>
### 子孫 (男女): Children

`nan_nv`

| Star | The book | In English |
|---|---|---|
| 五福 | 主子孫貴顯 晚景安樂 | Children of rank, and an easy old age |
| 君基 | 止一子 主極貴 | One son only, of the highest rank |
| 臣基 | 女多男少 | Many daughters, few sons |
| 民基 | 子孫富厚 勤儉成家 | Rich, by work and thrift |
| 文昌 | 子孫博文 榮貴顯達 | Learned, honoured and well known |
| 計神 | 才學出眾 | Outstanding talent |
| 小遊 | 一子為貴 | One child, of rank |
| 主大將 | 男女精神 | Lively children |
| 客大將 | 寄養過房 | Fostered or adopted |
| 主參將 | 二子良貴 | Two good sons |
| 客參將 | 庶出遲生 | Born late, or of a second wife |
| 始擊 | 剋子 | Hard on the children |
| 飛符 | 男女早年刑剋 或一子 | Early losses, or only one |
| 四神 | 早生難育 | Those born early are hard to raise |
| 天乙 | 長子不利 | Bad for the eldest |
| 地乙 | 多災 早生難育 | Much trouble; those born early are hard to raise |
| no star | 主傷夭 | Harm and early death |

<a id="cai_bo"></a>
### 財帛: Money

`cai_bo`

| Star | The book | In English |
|---|---|---|
| 五福 | 金玉滿堂 粟陳貫朽 | A house full of gold, grain and cash past using |
| 君基 | 得貴人恩惠財帛 | Money by the favour of someone of rank |
| 臣基 | 財物豐盛 多得陰人之利 | Plenty, much of it through women |
| 民基 | 資財豐盛 | Plenty |
| 文昌 | 因文字發財 書寫獲利 | Money by writing |
| 計神 | 財帛充實 善能計度生財利 | Well filled; good at reckoning and profit |
| 小遊 | 財帛豐盛 只愁日用不足 | Plenty, yet short from day to day |
| 主大將 | 主財發如湧泉 | Money comes up like a spring |
| 客大將 | 游商得外財 | A travelling trader, with money from outside |
| 主參將 | 外郡人扶持得財 因人成事 | People from elsewhere help; succeeds through others |
| 客參將 | 得外人財 | Other people's money |
| 始擊 | 財帛聚散無常 | Comes and goes |
| 飛符 | 蓄財聚散不常 | Savings come and go |
| 四神 | 成敗聚散不常 | Gains and losses come and go |
| 天乙 | 成敗無常 虛而不實 先散後聚 | Uncertain and more show than substance; first scattered, then gathered |
| 地乙 | 得田園之利 多成敗 | Income from land, with ups and downs |
| no star | 家計蕭索 財帛失喪 | A thin household; goods lost |

<a id="tian_zhai"></a>
### 田宅: Land and house

`tian_zhai`

| Star | The book | In English |
|---|---|---|
| 五福 | 祖業光榮 父母厚產 | A proud inheritance and rich parents |
| 君基 | 良田萬頃 大廈高堂 | Endless good fields and great halls |
| 臣基 | 資產基業壯茂 | A strong estate |
| 民基 | 主財富田多 | Rich, with much land |
| 文昌 | 因讀書起家 | The family rises by study |
| 計神 | 宅舍華麗 | A splendid house |
| 小遊 | 立旺主家業田茂盛 | Strong: the estate thrives |
| 主大將 | 基業高聳 煥然日新 | A high estate, new every day |
| 客大將 | 遷移更改 離祖成家 | Moves and changes; a home away from the family |
| 主參將 | 基業壯盛 或依附祖父 | Strong, or leaning on father and grandfather |
| 客參將 | 離祖移家 依人享福 | Leaves home and lives well through others |
| 始擊 | 破祖業 … 立旺地則無礙 | Breaks the inheritance; in a strong place no harm |
| 飛符 | 祖業更遷 應遭火厄 | The family property changes hands; fire |
| 四神 | 更改門戶 離祖成家 | Changes house; a home away from the family |
| 天乙 | 祖業消散 更立成家 | The inheritance is lost and a new home made |
| 地乙 | 立旺主事業悠久 祖孫相繼 | Strong: lasts from grandfather to grandchild |
| no star | 借貸賃房 | Borrows and rents |

<a id="guan_lu"></a>
### 官祿: Office and career

`guan_lu`

| Star | The book | In English |
|---|---|---|
| 五福 | 官祿崇高 一生無驚懼 | High office and a life without alarms |
| 君基 | 功名早發 科甲聯登 | Early success, one honour after another |
| 臣基 | 會吉星必主大貴 | With lucky stars, great rank |
| 民基 | 會吉星主納粟求名 | With lucky stars, buys a title |
| 文昌 | 文章冠世 朝野聞名 | Writing the best of the age, known everywhere |
| 計神 | 為圖計之職 與民興利除害 | A post in planning and accounts that helps the people |
| 小遊 | 在旺一路功名到白頭 | Strong: success all the way to white hair |
| 主大將 | 清顯節大名高 | Clean, principled, of great name |
| 客大將 | 遊宦發福 | Prospers in posts away from home |
| 主參將 | 得貴人提挈 成就功名 | Someone of rank lifts them to success |
| 客參將 | 依貴食祿 | Lives by someone of rank |
| 始擊 | 文士不宜而武弁最喜 | Bad for scholars, best for soldiers |
| 飛符 | 逢旺會吉主功名驟發 立陷必因名破家 | Strong with lucky stars: sudden success; weak: ruined by ambition |
| 四神 | 逢吉星功名悠久 | With lucky stars, lasting success |
| 天乙 | 武強文弱 傲上不和 | Strong in arms, weak in letters; proud to superiors |
| 地乙 | 祿位悠長 但不得大顯 | A long career that never shines |
| no star | 狐假虎威 羊質虎皮 | Borrowed authority: a sheep in a tiger's skin |

<a id="nu_pu"></a>
### 奴僕: Servants and helpers

`nu_pu`

| Star | The book | In English |
|---|---|---|
| 五福 | 奴僕有福 己身卻無福矣 | The servants have the luck and oneself none |
| 君基 | 因僕人致禍敗家 | Ruin through a servant |
| 臣基 | 親友陷害 小人欺凌 | Harmed by friends, bullied by petty people |
| 民基 | 親友扶持 得外郡人財 | Friends help; money from people elsewhere |
| 文昌 | 親友輔佐 | Friends assist |
| 計神 | 扶助家長 百計出眾 | They help the head of the house with every plan |
| 小遊 | 立旺主作事威猛有利 | Strong: acts with force and profit |
| 主大將 | 得親友扶助 | Helped by friends |
| 客大將 | 得僕人之力 在外經營獲利 | Servants' work brings profit in business away from home |
| 主參將 | 臨旺主得力 | Strong: good help |
| 客參將 | 親友扶持 | Friends support |
| 始擊 | 因奴破財 | Money lost through servants |
| 飛符 | 因親友破財 | Money lost through friends |
| 四神 | 招親友口舌是非 | Quarrels with friends |
| 天乙 | 親友寡情 施恩多怨 | Cold friends; kindness repaid with blame |
| 地乙 | 操心勞力 | Worry and toil |
| no star | 病亡衰敗 奸詐侵欺 | Sickness, decline, fraud and encroachment |

<a id="ji_e"></a>
### 疾厄: Illness

`ji_e`

| Star | The book | In English |
|---|---|---|
| 五福 | 一生疾厄最少 | Very little illness in a whole life |
| 君基 | 一生安康 | Healthy all life long |
| 臣基 | 陰盛陽衰 下元虛冷 | 陰 strong and 陽 weak; cold in the lower body |
| 民基 | 五穀傷食 不成大患 | Upset by food, nothing great |
| 文昌 | 有預防之備 災不近身 | Is prepared, and harm keeps away |
| 計神 | 多思多慮生災 | Trouble from too much thinking |
| 小遊 | 慎目疾 … 肺肝之患 | Beware of the eyes, lungs and liver |
| 主大將 | 肺經受患 大腸之疾 | Lungs and large bowel |
| 客大將 | 酒色成下元虛損 | Wine and lust wear out the lower body |
| 主參將 | 氣疾偏疝 | Trouble with the breath; hernia |
| 客參將 | 肝家受傷 患眼目之疾 | Liver, and the eyes |
| 始擊 | 慎血光之厄 | Beware of bleeding |
| 飛符 | 眼目有傷殘 | Harm to the eyes |
| 四神 | 下元虛冷 … 脾胃 | Cold in the lower body; spleen and stomach |
| 天乙 | 肝經之疾 眼目不明 | Liver; dim eyes |
| 地乙 | 脾胃之患 風疾之咎 | Spleen and stomach; wind illness |
| no star | 主虛狂磨難 | Delirium and suffering |

<a id="fu_de"></a>
### 福德: Happiness and old age

`fu_de`

| Star | The book | In English |
|---|---|---|
| 五福 | 五福兼全 晚年榮貴 | All five blessings, and an honoured old age |
| 君基 | 平生康泰 子孫貴顯 | A sound life; descendants of rank |
| 臣基 | 子貴孫賢 晚景清幽 | Good children and a quiet old age |
| 民基 | 一生操持勞碌 | Toil all life long |
| 文昌 | 文章富貴 享福悠久 | Letters and wealth, long enjoyed |
| 計神 | 心中常不足 | Never content at heart |
| 小遊 | 享福清幽 | A quiet happiness |
| 主大將 | 享用無窮 | Endless enjoyment |
| 客大將 | 享福因人 身心操持 | Happy through others, yet busy in body and mind |
| 主參將 | 福壽依貴人之蔭庇 | Luck and long life under someone's protection |
| 客參將 | 相隨游宦發福 | Prospers by following an official on his travels |
| 始擊 | 一生操持 到老不閒 | Busy to the end |
| 飛符 | 出身微弱 勞力勞心 | A humble start; toil of hand and mind |
| 四神 | 孤獨無靠 | Alone, with no one to lean on |
| 天乙 | 孤高耿介寡合 | Aloof and upright, few friends |
| 地乙 | 立旺主祖業相承不移 | Strong: the inheritance passes on unchanged |
| no star | 僧尼道家 … 隱居閒散 | A monk, nun or hermit, living apart |

<a id="xiang_mao"></a>
### 相貌: Looks and manner

`xiang_mao`

| Star | The book | In English |
|---|---|---|
| 五福 | 容貌威儀 春風和氣 | Dignified, with a spring-like warmth |
| 君基 | 相貌魁偉 秉性尊嚴 | Tall and grand, stern by nature |
| 臣基 | 身體厚重 寬洪大量 | Solid and large-hearted |
| 民基 | 威儀重厚 立心勤儉 | Weighty; hard-working and thrifty |
| 文昌 | 清華文秀 高尚不俗 | Refined and lettered, above the common |
| 計神 | 體相淳厚 喜愛潔淨 | Plain and honest; loves cleanliness |
| 小遊 | — | Blank in the text |
| 主大將 | 體正剛烈 魁偉 | Upright, fiery and tall |
| 客大將 | 威嚴清秀 口直心慈 | Stern and refined; blunt, with a kind heart |
| 主參將 | 清奇自重 斯文之象 | Uncommon and self-respecting, a scholar's look |
| 客參將 | 骨格清奇 言辭利便 | Fine-boned and quick of speech |
| 始擊 | 相貌赤色 性急躁 | Ruddy and impatient |
| 飛符 | 性急躁 塵俗愚蒙 | Impatient, common and dull |
| 四神 | 清奇風流 | Uncommon and graceful |
| 天乙 | 清白方面 骨格清奇 | Fair, square-faced, fine-boned |
| 地乙 | 純厚簡言語 面帶黑黃 | Simple and sparing of words; a dark, sallow face |
| no star | 談虛說空 形容破陋 | Empty talk; shabby looks |

<a id="fu_mu"></a>
### 父母: Parents

`fu_mu`

| Star | The book | In English |
|---|---|---|
| 五福 | 雙親遐筭 三代一門 | Both live long; three generations under one roof |
| 君基 | 祖業興隆 得父母遺產 | The family thrives; an inheritance |
| 臣基 | 母德高賢 家道嚴肅 | A good and worthy mother; a strict house |
| 民基 | 得父母財產厚業 | Property and a solid business from the parents |
| 文昌 | 三代文華 詩書根本 | Three generations of letters |
| 計神 | 得父母財 或外家財物 | Money from the parents or the mother's side |
| 小遊 | 祖業悠久 父母厚蔭 | Old property and the parents' full protection |
| 主大將 | 立旺主壽永福全 | Strong: long life and every blessing |
| 客大將 | 過房庶出 或兩姓成人 | Adopted, or raised under two names |
| 主參將 | 重拜父母 | Takes second parents |
| 客參將 | 重拜父母 | Takes second parents |
| 始擊 | 父母不利 | Bad for the parents |
| 飛符 | 父母早年離別 | Parted from the parents early |
| 四神 | 少失父母 或庶出過房 | Loses the parents young, or is adopted |
| 天乙 | 過房庶出 或先剋母 | Adopted, or the mother goes first |
| 地乙 | 父母賢德 教子有方 | Good parents who teach well |
| no star | 主傷剋 不利六親 | Harm and conflict; bad for the family |

## An empty house

When none of the sixteen stars is in a house, the last line of its table applies. The handwritten copy has its own list (pp. 34–35), close to it:

| House | The copy | In English |
|---|---|---|
| 命宮 | 虛華詐偽 | Empty show and pretence. |
| 妻妾 | 刑剋鰥寡休離 | Widowhood or separation. |
| 子孫 | 子孫傷夭 | Children harmed or lost early. |
| 財帛 | 家計蕭索 財帛失喪 | A thin household; goods lost. |
| 官祿 | 狐假虎威 羊質虎皮 | Borrowed authority: a sheep in a tiger's skin. |
| 父母 | 父母相剋 不利六親 | At odds with the parents; hard on the family. |

Before reading a house as empty, look across to the opposite house: see 命宮, 身宮 above.

## A year of life

When a year's course reaches a star (圖書集成 藝術典 卷702, 流年諸飛星吉凶斷).

| Star | The book | In English |
|---|---|---|
| 五福 | 官吏加職 庶民發財 | Officials rise a post; others make money |
| 君基 | 官吏加職 士登科 庶人發財 | Officials rise, scholars pass, others make money |
| 臣基 | 官吏進職 庶人進財 | Officials rise; others gain money |
| 民基 | 主吉慶 進財帛 事事順 | Joy, money, and all goes well |
| 文昌 | 發科甲 … 得文書交易之利 | Examination success; gain from documents and deals |
| 計神 | 主發福 商民發財 | Good luck; traders make money |
| 小遊 | 旺位發福發財 | In a strong place, luck and money |
| 主大將 | 受恩加職 | Favour and a higher post |
| 客大將 | 出入謀望吉慶 | Travel and plans go well |
| 主參將 | 貴人扶持 | Help from someone of rank |
| 客參將 | 進人口喜慶 | New members of the family, and joy |
| 始擊 | 主血光腫毒 … 官非破財之事 四火則利 | Bleeding and swellings, lawsuits and lost money; good where fire is strong |
| 飛符 | 主眼目之患 … 火光之厄 | Eye trouble; danger of fire |
| 四神 | 主孝服哭泣 及脾胃之咎 | Mourning and weeping; spleen and stomach |
| 天乙 | 主官非刑獄 血光破財 | Lawsuits and prison, bleeding, lost money |
| 地乙 | 主刑剋上下 脾胃之患 | Harm to old and young at home; spleen and stomach |

## What the charts were used for

How the books put the pieces together for a question. The map of every use, and how much of each the calculator covers, is in [../DOMAINS.md](../DOMAINS.md).

**Choosing a day or an hour.** Look at `tai_yi_men_ju`, `jiang_fa`, `zhu_suan_he`, `ke_suan_he` and `flags`.

> 但取時計太乙門具將發陽隂和主客無掩迫則為吉時
>
> Take the hour chart: gates present, generals in motion, 陰 and 陽 in harmony, host and guest free of 掩 and 迫. Then the hour is lucky. *(金鏡 卷十 p. 922–925)*

**Everyday business, travel, building, buying and selling.** `flags.tianmu` contains `qiu`. The book's word here is 掩; for 文昌 the calculator says 囚.

> 天目掩太乙出征興造買賣百事皆敗
>
> The heavenly eye on Tai-Yi: war, building, trade, everything fails. *(金鏡 卷十 p. 922–925)*

**Whether an enemy will come.** `ke_suan_class` is `men_du`.

> 客計諸五敵不來
>
> The guest's count a five: the enemy does not come. *(金鏡 卷九 p. 918)*

**Inside and outside.** The spirit named in `tianmu` or `shiji`.

> 隂徳至太陽為内大炅至隂主為外
>
> From 陰德 to 太陽 is inside, from 大炅 to 陰主 outside. *(金鏡 卷六 p. 906–907)*

金鏡 卷十 (p. 922–925) also takes up royal tours, choosing able men, when in the year a disaster will break out, whether news is true, travellers, prisoners, lost things and deserters; 卷九 enemy movements, envoys, spies and the direction an enemy comes from; 卷四 sending out an army. Each is a set of short rules over the same counts and flags.

## Read but not copied

Found in the books and left out here, so that a reader knows where to look:

- each birth star in each branch, and in three grades of strength: 圖書集成 藝術典 卷699–700; handwritten copy pp. 38–39
- two stars in one house: 卷701; three to six: 卷702
- women's charts: 卷702
- callings by star: handwritten copy pp. 39–43
- 始擊 by stem and 納音, and over the 28 lodges: 統宗 卷六, n42–n51
- each region's omens by palace: 金鏡 卷八 p. 912–918
- a meaning for each of the 64 hexagrams: the copy gives none of its own in the pages read

## Index by output name

| Name in the chart | Entry |
|---|---|
| `ba_feng` | [八風](#ba_feng) |
| `ba_men_ri` | [嵗計直門](#ba_men_year) |
| `ba_men_shi` | [嵗計直門](#ba_men_year) |
| `ba_men_year` | [嵗計直門](#ba_men_year) |
| `ba_men_yue` | [嵗計直門](#ba_men_year) |
| `bai_liu` | [陽九限](#yang_jiu) |
| `bai_liu_xian` | [百六](#bai_liu_xian) |
| `bai_liu_xiao` | [陽九限](#yang_jiu) |
| `board` | [Groups of fields](#board) |
| `boundary_params` | [Settings](#chart_id) |
| `cai_bo` | [財帛](#cai_bo) |
| `chang` | [長短](#zhu_suan_chang_duan) |
| `chart_id` | [Settings](#chart_id) |
| `chen` | [十二支](#zi) |
| `chen_ji` | [臣基](#chen_ji), [臣基](#chen_ji-2) |
| `chi_qi` | [赤旗 (害氣)](#chi_qi) |
| `chou` | [十二支](#zi) |
| `chu` | [流年](#liu_nian) |
| `chu_shen_gua` | [出身卦](#chu_shen_gua) |
| `chun_yang` | [純陽](#chun_yang) |
| `chun_yin` | [純陰](#chun_yin) |
| `ci_he` | [次和 (中和)](#ci_he) |
| `da_jiong` | [大炅 (太炅)](#da_jiong) |
| `da_shen` | [大神 (太神)](#da_shen) |
| `da_wei` | [大威](#da_wei) |
| `da_wu` | [大武](#da_wu) |
| `da_yi` | [大義](#da_yi) |
| `da_you` | [大遊](#da_you) |
| `da_you_tian_mu` | [大遊天目](#da_you_tian_mu) |
| `da_you_zhen` | [大運](#da_yun) |
| `da_yun` | [大運](#da_yun) |
| `dan_yang` | [單陽](#dan_yang) |
| `day_count` | [Settings](#chart_id) |
| `day_dun` | [Settings](#chart_id) |
| `day_rollover` | [Settings](#chart_id) |
| `di_fu` | [帝符](#di_fu) |
| `di_pan` | [星在支](#zhi) |
| `di_shu` | [天數](#tian_shu) |
| `di_yi` | [地乙](#di_yi), [地乙](#di_yi-2) |
| `di_zhu` | [地主](#di_zhu) |
| `ding_can_jiang` | [定計目](#ding_ji_mu) |
| `ding_da_jiang` | [定計目](#ding_ji_mu) |
| `ding_ji_mu` | [定計目](#ding_ji_mu) |
| `ding_qi` | [Settings](#chart_id) |
| `ding_suan` | [定計目](#ding_ji_mu) |
| `dong_zhi` | [Settings](#chart_id) |
| `du_men` | [杜門](#du_men) |
| `duan` | [長短](#zhu_suan_chang_duan) |
| `dui` | [對](#dui), [八卦](#qian) |
| `dun` | [局](#ju) |
| `duo_suan` | [多少](#duo_suan) |
| `elapsed` | [積年](#ji_nian_native) |
| `fei_lu` | [飛祿](#fei_lu) |
| `fei_ma` | [飛祿](#fei_lu) |
| `fei_niao` | [飛鳥](#fei_niao) |
| `flags` | [Groups of fields](#board) |
| `fu_de` | [福德](#fu_de) |
| `fu_mu` | [父母](#fu_mu) |
| `gan_zhi` | [Groups of fields](#board) |
| `gao_cong` | [高叢](#gao_cong) |
| `ge` | [格](#ge) |
| `gen` | [八卦](#qian) |
| `gong` | [星在支](#zhi) |
| `gong_wei` | [命宮](#gong_wei) |
| `gu_yin` | [孤陰](#gu_yin) |
| `gua` | [出身卦](#chu_shen_gua) |
| `gua_xian` | [卦限](#gua_xian) |
| `guan_ke_can_jiang` | [關](#guan_zhu_da_jiang) |
| `guan_ke_da_jiang` | [關](#guan_zhu_da_jiang) |
| `guan_lu` | [官祿](#guan_lu) |
| `guan_zhu_can_jiang` | [關](#guan_zhu_da_jiang) |
| `guan_zhu_da_jiang` | [關](#guan_zhu_da_jiang) |
| `hai` | [十二支](#zi) |
| `han` | [旱](#han) |
| `he_de` | [和德](#he_de) |
| `hei_fu` | [黑符](#hei_fu) |
| `hei_qi` | [黑旗 (太陰)](#hei_qi) |
| `heshen` | [合神](#heshen) |
| `hou_nian` | [限 (limits)](#xian) |
| `hua_ming` | [文昌](#wen_chang_jiu_gong) |
| `inclusive` | [積年](#ji_nian_native) |
| `ji_chen_nei` | [擊](#ji_gong_wai) |
| `ji_chen_wai` | [擊](#ji_gong_wai) |
| `ji_e` | [疾厄](#ji_e) |
| `ji_gong_nei` | [擊](#ji_gong_wai) |
| `ji_gong_wai` | [擊](#ji_gong_wai) |
| `ji_nian_native` | [積年](#ji_nian_native) |
| `ji_nian_notation` | [積年](#ji_nian_native) |
| `ji_ri_360` | [積年](#ji_nian_native) |
| `ji_shi_360` | [積年](#ji_nian_native) |
| `ji_sixty` | [積年](#ji_nian_native) |
| `ji_yue_360` | [積年](#ji_nian_native) |
| `jiang_fa` | [五將發](#jiang_fa) |
| `jiang_gong` | [絳宮](#jiang_gong) |
| `jie_qi` | [Settings](#chart_id) |
| `jing1_men` | [驚門](#jing1_men) |
| `jing3_men` | [景門](#jing3_men) |
| `jinjing_kaiyuan` | [Settings](#chart_id) |
| `jishen` | [計神](#jishen), [計神](#jishen-2) |
| `jiu_e` | [九厄](#jiu_e) |
| `jiu_gong_gui_shen` | [九宮貴神](#jiu_gong_gui_shen) |
| `jiu_gong_gui_shen.qing_long` | [青龍](#qing_long) |
| `jiu_gong_gui_shen.she_ti` | [攝提](#she_ti) |
| `jiu_gong_gui_shen.tai_yi` | [太乙](#tai_yi) |
| `jiu_gong_gui_shen.tai_yin` | [太陰](#tai_yin) |
| `jiu_gong_gui_shen.tian_fu` | [天符](#tian_fu) |
| `jiu_gong_gui_shen.tian_yi` | [天乙](#tian_yi-2) |
| `jiu_gong_gui_shen.xian_chi` | [咸池](#xian_chi) |
| `jiu_gong_gui_shen.xuan_yuan` | [軒轅](#xuan_yuan) |
| `jiu_gong_gui_shen.zhao_yao` | [招搖](#zhao_yao) |
| `jiu_xing` | [直符星](#jiu_xing) |
| `ju` | [局](#ju) |
| `jun_ji` | [君基](#jun_ji), [君基](#jun_ji-2) |
| `kai_men` | [開門](#kai_men) |
| `kan` | [八卦](#qian) |
| `ke` | [多少](#duo_suan) |
| `ke_can_jiang` | [主參將](#zhu_can_jiang), [客參將](#ke_can_jiang) |
| `ke_da_jiang` | [客大將](#ke_da_jiang), [休王](#zhu_da_jiang-2), [客大將](#ke_da_jiang-2) |
| `ke_men_ju` | [三門具](#tai_yi_men_ju) |
| `ke_suan` | [主算](#zhu_suan), [五音 (last digit)](#zhu_suan-2) |
| `ke_suan_chang_duan` | [長短](#zhu_suan_chang_duan) |
| `ke_suan_class` | [算之和不和](#zhu_suan_class) |
| `ke_suan_he` | [算之和不和](#zhu_suan_class) |
| `ke_suan_he_gong` | [張良's test](#zhu_suan_he_gong) |
| `ke_suan_san_cai` | [三才](#zhu_suan_san_cai) |
| `kun` | [八卦](#qian) |
| `li` | [九厄](#jiu_e), [八卦](#qian) |
| `li_chun` | [Settings](#chart_id) |
| `li_nian` | [九厄](#jiu_e) |
| `li_ye_gua` | [出身卦](#chu_shen_gua) |
| `lineage_profile` | [Settings](#chart_id) |
| `liu_nian` | [流年](#liu_nian) |
| `liu_nian_gua` | [卦限](#gua_xian) |
| `local_apparent` | [Settings](#chart_id) |
| `lu_shen` | [呂申](#lu_shen) |
| `lu_zhu` | [天元祿主](#lu_zhu) |
| `lunar_new_year` | [Settings](#chart_id) |
| `mao` | [十二支](#zi) |
| `men_du` | [八門杜塞](#men_du) |
| `min_ji` | [民基](#min_ji), [民基](#min_ji-2) |
| `ming` | [Groups of fields](#board) |
| `ming.xing.chen_ji` | [臣基](#chen_ji-2) |
| `ming.xing.di_yi` | [地乙](#di_yi-2) |
| `ming.xing.jishen` | [計神](#jishen-2) |
| `ming.xing.jun_ji` | [君基](#jun_ji-2) |
| `ming.xing.ke_can_jiang` | [客參將](#ke_can_jiang) |
| `ming.xing.ke_da_jiang` | [客大將](#ke_da_jiang-2) |
| `ming.xing.min_ji` | [民基](#min_ji-2) |
| `ming.xing.shiji` | [始擊](#shiji-2) |
| `ming.xing.si_shen` | [四神](#si_shen-2) |
| `ming.xing.tian_yi` | [天乙](#tian_yi-3) |
| `ming.xing.tianmu` | [文昌](#tianmu-2) |
| `ming.xing.wu_fu` | [五福](#wu_fu-2) |
| `ming.xing.xiao_you` | [小遊](#xiao_you-2) |
| `ming.xing.zhi_fu` | [飛符 (直符)](#zhi_fu-2) |
| `ming.xing.zhu_can_jiang` | [主參將](#zhu_can_jiang-2) |
| `ming.xing.zhu_da_jiang` | [主大將](#zhu_da_jiang-3) |
| `ming_fa` | [年家](#nian_jia) |
| `ming_gong` | [命宮](#ming_gong) |
| `ming_method` | [Settings](#chart_id) |
| `ming_shu` | [Settings](#chart_id) |
| `ming_tang` | [絳宮](#jiang_gong) |
| `ming_xiong` | [文昌](#wen_chang_jiu_gong) |
| `mo` | [流年](#liu_nian) |
| `modern_29277` | [Settings](#chart_id) |
| `month_rollover` | [Settings](#chart_id) |
| `named` | [Settings](#chart_id) |
| `named_day` | [Settings](#chart_id) |
| `named_month` | [Settings](#chart_id) |
| `named_sui` | [Settings](#chart_id) |
| `nan` | [男女](#xing_bie) |
| `nan_nv` | [子孫 (男女)](#nan_nv) |
| `ni` | [男女](#xing_bie) |
| `nian` | [陽九](#yang_jiu_xian) |
| `nian_gan_zhi` | [太歲](#taisui) |
| `nian_jia` | [年家](#nian_jia) |
| `nu_pu` | [奴僕](#nu_pu) |
| `nv` | [男女](#xing_bie) |
| `palace` | [Groups of fields](#board) |
| `palaces` | [Groups of fields](#board) |
| `pillar_basis` | [Settings](#chart_id) |
| `ping_qi` | [Settings](#chart_id) |
| `po_chen_nei` | [迫](#po_gong_wai) |
| `po_chen_wai` | [迫](#po_gong_wai) |
| `po_gong_nei` | [迫](#po_gong_wai) |
| `po_gong_wai` | [迫](#po_gong_wai) |
| `qi_gong` | [限 (limits)](#xian) |
| `qi_qie` | [妻妾](#qi_qie) |
| `qian` | [八卦](#qian) |
| `qing_long` | [青龍](#qing_long) |
| `qing_long_qi` | [青龍旗](#qing_long_qi) |
| `qiu` | [囚](#qiu) |
| `ren_shu` | [天數](#tian_shu) |
| `ri_gan_zhi` | [太歲](#taisui) |
| `ri_jia` | [年家](#nian_jia) |
| `san_cai_ju` | [三才具足](#san_cai_ju) |
| `san_feng` | [三風](#san_feng) |
| `san_ji` | [三基太乙](#san_ji) |
| `san_qi` | [二合](#san_qi) |
| `san_xian` | [流年](#liu_nian) |
| `scale` | [歲計](#scale) |
| `shang_he` | [上和](#shang_he) |
| `shang_men` | [傷門](#shang_men) |
| `she_ti` | [攝提](#she_ti) |
| `shen` | [十二支](#zi) |
| `shen_gong` | [命宮](#gong_wei) |
| `sheng_men` | [生門](#sheng_men) |
| `shi_gan_zhi` | [太歲](#taisui) |
| `shi_jia` | [年家](#nian_jia) |
| `shi_jing` | [合在陽宮](#shi_jing) |
| `shiji` | [始擊](#shiji), [始擊](#shiji-2) |
| `shou_qi` | [黑符](#hei_fu) |
| `shui` | [水](#shui) |
| `shun` | [男女](#xing_bie) |
| `shun_ni` | [男女](#xing_bie) |
| `shuo` | [Settings](#chart_id) |
| `si` | [十二支](#zi) |
| `si_guo_du` | [四郭杜](#si_guo_du) |
| `si_guo_gu` | [四郭固](#si_guo_gu) |
| `si_men` | [死門](#si_men) |
| `si_shen` | [四神](#si_shen), [四神](#si_shen-2) |
| `star` | [Groups of fields](#board) |
| `sui` | [流年](#liu_nian) |
| `tai_cu` | [太蔟](#tai_cu) |
| `tai_yang` | [太陽](#tai_yang) |
| `tai_yi` | [太乙](#tai_yi) |
| `tai_yi_men_ju` | [三門具](#tai_yi_men_ju) |
| `tai_yin` | [太陰](#tai_yin) |
| `taisui` | [太歲](#taisui) |
| `taiyi_palace` | [太乙](#taiyi_palace), [太乙在內](#taiyi_palace-2), [陽宮](#taiyi_palace-3) |
| `tian_chong` | [天衝](#tian_chong) |
| `tian_dao` | [天道](#tian_dao) |
| `tian_fu` | [天符](#tian_fu) |
| `tian_fu_star` | [天輔](#tian_fu_star) |
| `tian_huang` | [天皇](#tian_huang) |
| `tian_nei` | [天內 (天芮)](#tian_nei) |
| `tian_pan` | [命宮](#gong_wei) |
| `tian_peng` | [天蓬](#tian_peng) |
| `tian_qin` | [天禽](#tian_qin) |
| `tian_ren` | [天任](#tian_ren) |
| `tian_shi` | [天時](#tian_shi) |
| `tian_shu` | [天數](#tian_shu) |
| `tian_xin` | [天心](#tian_xin) |
| `tian_yi` | [天乙](#tian_yi), [天乙](#tian_yi-2), [天乙](#tian_yi-3) |
| `tian_ying` | [天英](#tian_ying) |
| `tian_zhai` | [田宅](#tian_zhai) |
| `tian_zhu` | [天柱](#tian_zhu) |
| `tian_zun` | [天尊](#tian_zun) |
| `tianmu` | [文昌](#tianmu), [文昌](#tianmu-2) |
| `time_basis` | [Settings](#chart_id) |
| `tongzong_dade` | [Settings](#chart_id) |
| `wei` | [十二支](#zi) |
| `wen_chang_jiu_gong` | [文昌](#wen_chang_jiu_gong) |
| `wen_chang_star` | [文昌](#wen_chang_jiu_gong) |
| `wu_branch` | [十二支](#zi) |
| `wu_de` | [武德](#wu_de) |
| `wu_di` | [無地](#wu_di) |
| `wu_feng` | [五風](#wu_feng) |
| `wu_fu` | [五福](#wu_fu), [五福](#wu_fu-2) |
| `wu_ren` | [無人](#wu_ren) |
| `wu_tian` | [無天](#wu_tian), [無天 in a birth chart](#wu_tian-2) |
| `wu_xing` | [五行](#wu_xing) |
| `wu_zi_yuan` | [積年](#ji_nian_native) |
| `xia_he` | [下和](#xia_he) |
| `xia_zhi_basis` | [Settings](#chart_id) |
| `xian` | [限 (limits)](#xian) |
| `xian_chi` | [咸池](#xian_chi) |
| `xian_yuan` | [大運](#da_yun) |
| `xiang_mao` | [相貌](#xiang_mao) |
| `xiao_xian` | [陽九](#yang_jiu_xian) |
| `xiao_you` | [小遊](#xiao_you), [小遊](#xiao_you-2) |
| `xiao_yun` | [大運](#da_yun) |
| `xie_bi_ke` | [提挾: 挾](#xie_zhu) |
| `xie_bi_zhu` | [提挾: 挾](#xie_zhu) |
| `xie_ke` | [提挾: 挾](#xie_zhu) |
| `xie_zhu` | [提挾: 挾](#xie_zhu) |
| `xing` | [Groups of fields](#board) |
| `xing_bie` | [男女](#xing_bie) |
| `xing_pan` | [Settings](#chart_id) |
| `xiong_di` | [兄弟](#xiong_di) |
| `xiong_ming` | [文昌](#wen_chang_jiu_gong) |
| `xiu_men` | [休門](#xiu_men) |
| `xu` | [十二支](#zi) |
| `xuan_feng` | [文昌](#wen_chang_jiu_gong) |
| `xuan_ming` | [文昌](#wen_chang_jiu_gong) |
| `xuan_wu` | [文昌](#wen_chang_jiu_gong) |
| `xuan_yuan` | [軒轅](#xuan_yuan) |
| `xun` | [八卦](#qian) |
| `yan` | [掩](#yan) |
| `yan_zhu_can_jiang` | [掩主大將](#yan_zhu_da_jiang) |
| `yan_zhu_da_jiang` | [掩主大將](#yan_zhu_da_jiang) |
| `yang_de` | [陽德](#yang_de) |
| `yang_dun` | [局](#ju) |
| `yang_jiu` | [陽九限](#yang_jiu) |
| `yang_jiu_xian` | [陽九](#yang_jiu_xian) |
| `yang_only` | [Settings](#chart_id) |
| `yao` | [出身卦](#chu_shen_gua) |
| `year_rollover` | [Settings](#chart_id) |
| `yin_branch` | [十二支](#zi) |
| `yin_de` | [陰德](#yin_de) |
| `yin_de_star` | [文昌](#wen_chang_jiu_gong) |
| `yin_dun` | [局](#ju) |
| `yin_zhong_chong_yang` | [陰中重陽](#yin_zhong_chong_yang) |
| `yin_zhu` | [陰主](#yin_zhu) |
| `you` | [十二支](#zi) |
| `yu_tang` | [絳宮](#jiang_gong) |
| `yue_gan_zhi` | [太歲](#taisui) |
| `yue_gua` | [卦限](#gua_xian) |
| `yue_jia` | [年家](#nian_jia) |
| `za_chong_yang` | [雜重陽](#za_chong_yang) |
| `za_chong_yin` | [雜重陰](#za_chong_yin) |
| `zai` | [九厄](#jiu_e) |
| `zai_nian` | [九厄](#jiu_e) |
| `zhao_yao` | [招搖](#zhao_yao) |
| `zhao_yao_star` | [文昌](#wen_chang_jiu_gong) |
| `zhen` | [八卦](#qian) |
| `zhen_yun` | [大運](#da_yun) |
| `zhi` | [星在支](#zhi) |
| `zhi_fu` | [直符 (太乙)](#zhi_fu), [飛符 (直符)](#zhi_fu-2) |
| `zhi_fu_xing` | [直符星](#jiu_xing) |
| `zhi_ti` | [執提](#zhi_ti) |
| `zhong` | [八卦](#qian) |
| `zhu` | [多少](#duo_suan) |
| `zhu_can_jiang` | [主參將](#zhu_can_jiang), [主參將](#zhu_can_jiang-2) |
| `zhu_da_jiang` | [主大將](#zhu_da_jiang), [休王](#zhu_da_jiang-2), [主大將](#zhu_da_jiang-3) |
| `zhu_men_ju` | [三門具](#tai_yi_men_ju) |
| `zhu_men_ju_jiang_fa` | [門具將發 (立成)](#zhu_men_ju_jiang_fa) |
| `zhu_nian` | [限 (limits)](#xian) |
| `zhu_suan` | [主算](#zhu_suan), [五音 (last digit)](#zhu_suan-2) |
| `zhu_suan_chang_duan` | [長短](#zhu_suan_chang_duan) |
| `zhu_suan_class` | [算之和不和](#zhu_suan_class) |
| `zhu_suan_he` | [算之和不和](#zhu_suan_class) |
| `zhu_suan_he_gong` | [張良's test](#zhu_suan_he_gong) |
| `zhu_suan_san_cai` | [三才](#zhu_suan_san_cai) |
| `zi` | [十二支](#zi) |
| `zi_chu` | [Settings](#chart_id) |
| `zi_zheng` | [Settings](#chart_id) |

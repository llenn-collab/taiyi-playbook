# ADR-0013: The spirits outside the 局 board

- Status: ACCEPTED for scope (RUN-0020, 2027-01-01). Merged at Tanish's request, 2027-01-01 13:20 UTC. D4 and D5 are defaults that Tanish has not ruled on, so they stay open to change.
- Asked for by: Tanish, 2027-01-01 09:18 UTC ("add the other spirits"). Replaces the part of ADR-0008 D3 that left them out.
- Gaps: closes GAP-011. Opens GAP-024 and GAP-025. Adds evidence to GAP-019.

## Decisions
- **D1. What is added.** Six sets, each with a rule read on a page image:
  1. the ten 太乙: 君基, 臣基, 民基, 五福, 大遊 (with its 天目), 小遊, 四神, 天乙, 地乙, 直符 (N7.1–N7.4);
  2. 九宮貴神 (N7.5); 3. 三旗 (N7.6); 4. 九星直符 (N7.7); 5. 文昌九宮 (N7.8);
  6. 十精 (K14): 天皇, 帝符, 天時, 天尊, 飛鳥, 五行, 八風, 五風, 三風. The tenth, 太乙數, is `ju`.
- **D2. Year charts only, except 十精.** Both books count sets 1 to 5 in 積年 and give no month, day or hour count. The manuscript
  says of the 十精 that 歲月日時 are found the same way, so they stand on all four scales.
- **D3. Profiles.** 金鏡 and 統宗 both teach the ten 太乙, from different epochs, and never disagree on a year, so both profiles
  have them. Only 統宗 teaches the other five sets.
- **D4. 十精 in 陰局 stand opposite their 陽局 place** (proposed). The body text says so. A later section lays 天皇, 帝符 and 天時
  backward instead (GAP-024). For the other six the two ways give the same palace.
- **D5. 天時 starts from 寅** (proposed). The body text says 酉 and adds 一本呂申 (寅); the later section and a reader's count use 寅.
- **D6. 飛行四殺 is left out.** It is cast from the letters of a besieged city's name (統宗 卷十二), not from a date.

## Consequences
- `chart_id` does not change: it hashes the request, not the result.
- 九宮貴神 are given by trigram (`kan`, `zhong` …), not by number: 統宗 numbers them by the 洛書, where 坎 is 1, and Tai-Yi's 乾 is 1.

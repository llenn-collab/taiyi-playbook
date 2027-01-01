# ADR-0017: Birth charts (命法), two methods

- Status: IN FORCE (RUN-0023, 2027-01-01). Merged at Tanish's request, 2027-01-01 13:20 UTC. D2 and D3 are defaults that Tanish has not ruled on, so they stay open to change.
- Asked for by: Tanish, 2027-01-01 10:20 UTC ("ability to use on any basis or domain which is under tai yi").

## Evidence
| Witness | Gives |
|---|---|
| 古今圖書集成 藝術典 卷697–698, 太乙人道命法 | the full method; one worked birth; the 72 局 table of star places |
| Handwritten 統宗 copy, pp. 61–72 (五福星盤) | the same method |
| The same copy, pp. 23–34 and 53–56 (太乙命書) | a different one; two births with all palaces, one life worked to age thirty |
| A present-day tutorial (2011) | one birth of 1971, the first method; used only as an outside check |

## Decisions
- **D1. Two methods, never mixed.** `ming_method` is `xing_pan` or `ming_shu` (ming_fa.md M2, M3).
- **D2. `xing_pan` is the default.** A print and the copy both give it, and it is what the present-day example uses.
- **D3. Year and month turn at 立春 and the 節 by default** (`pillar_basis = jie_qi`). The print counts a birth from the 節氣 before it. `shuo` is the other.
- **D4. The day count is 統宗's.** The print's birth of 1688-05-28 and the tutorial's of 1971 both give it, with rounds of 720 cut 360 days apart.
- **D5. Where the print's 百六 example breaks its own rule, the copy's worked life is followed** (APP-028).
- **D6. No example in the tests is a living person's.** The 1971 pillars are a published teaching example with no name attached.

## Consequence for the day charts
**ADR-0014 said no dated day chart was found on 統宗's count. That is no longer so:** the print's worked birth is one. It supports the default chosen in
ADR-0015. The count of dated days is now three for 金鏡 and one for 統宗.

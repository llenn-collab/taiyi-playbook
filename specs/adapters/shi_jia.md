# Shi Jia Adapter (時家, 時計)

Hourly epoch, 局 numbering and 陰/陽遁 polarity. Turns the Calendrical Port's 冬至/夏至 data and the requested
double-hour into `ju` and `dun`, then calls the kernel.

- Spec status: RUN-0003. No NORMATIVE clause yet; every rule below is a recorded candidate.
- `min_primary_vectors.shi_jia` = 0 by user override (RUN-0003); GAP-001 stays open for dated hourly examples.

## S0. Candidate rules (not yet normative)

| Candidate | Witness | Gap |
|---|---|---|
| 積時 = (冬至 or 夏至 積日 − 1) × 12 + double-hours elapsed since the solstice's 子正 | SRC-TZ-SDG-A 卷一 求時計入太乙紀元局法; SRC-JJ-WS 卷一 推冬夏二至以後太乙所在法 | GAP-006 |
| `ju` = (積時 mod 360) mod 72 + 1 | SRC-TZ-SDG-A 卷一 | GAP-006 |
| `dun` = `yang_dun` from 冬至, `yin_dun` from 夏至 | SRC-JJ-WS 卷一 求太乙冬夏至入紀; SRC-TZ-SDG-A 卷一 | GAP-006 |
| Port supplies true solstice instants vs. the witnesses' mean 冬至 constants | SRC-JJ-WS 卷一 推時計差法 (OCR garbled); SRC-TZ-SDG-A 卷一 歲實 3,835,046.25 / 10,500 | GAP-006 |
| 子時 split, clock basis (true solar vs civil) | none found | GAP-005 / GAP-006 |

The kernel (`specs/core_kernel.md`) already covers the hourly board once `ju` and `dun` are known, including `yin_dun`.

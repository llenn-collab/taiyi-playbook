"""Core kernel: K-clauses shared by all four scales. No dates, no astronomy, no I/O."""

from typing import Any

from .tables import CYCLES, HOST_GATES, SPIRITS
from .trace import Trace

RING_INDEX = {row["spirit"]: row["ring_index"] for row in SPIRITS}
PALACE_AT = [row["palace"] for row in SPIRITS]
RING_OF_PALACE = {row["palace"]: row["ring_index"] for row in SPIRITS if row["palace"] is not None}
BRANCH_ORDER = CYCLES["branch_order"]
BRANCH_RING_INDEX = CYCLES["branch_ring_index"]
GATE_ORDER = CYCLES["gate_order"]["sequence"]

GENERALS = ("zhu_da_jiang", "zhu_can_jiang", "ke_da_jiang", "ke_can_jiang")
ACTORS = ("tianmu", "shiji") + GENERALS

# K9.1: every class is a fixed list of counts; the units digit 5 and counts under 10 are tested first.
SUAN_CLASSES = {
    "dan_yang": (10, 30),
    "gu_yin": (20, 40),
    "shang_he": (14, 18),
    "ci_he": (23, 29, 32, 36),
    "xia_he": (12, 16, 21, 27, 34, 38),
    "chun_yang": (33, 39),
    "chun_yin": (22, 26),
    "yin_zhong_chong_yang": (11, 17),
    "za_chong_yang": (13, 19, 31, 37),
    "za_chong_yin": (24, 28),
}
CLASS_OF_COUNT = {c: name for name, counts in SUAN_CLASSES.items() for c in counts}
HE_CLASSES = ("shang_he", "ci_he", "xia_he")
YANG_PALACES = (8, 3, 4, 9)
# K13.1: palaces in ring order, from 坎; the gate-laying steps along this tuple.
PALACES_FORWARD = tuple(row["palace"] for row in SPIRITS if row["palace"] is not None)


def _count(eye: int, target: int) -> int:
    """K6.1 / K6.2: forward sum of palace numbers from eye up to (not including) target."""
    if eye == target:
        return PALACE_AT[target]
    s = PALACE_AT[eye] if PALACE_AT[eye] is not None else 1
    i = (eye + 1) % 16
    while i != target:
        s += PALACE_AT[i] if PALACE_AT[i] is not None else 0
        i = (i + 1) % 16
    return s


def _da_jiang(c: int) -> int:
    """K7.1."""
    u = c % 10
    return u if u != 0 else c // 10


def he_branch(branch_index: int) -> str:
    """The 六合 partner of a branch: 子丑, 寅亥, 卯戌, 辰酉, 巳申, 午未."""
    return BRANCH_ORDER[(1 - branch_index) % 12]


def _suan_class(c: int) -> str:
    """K9.1."""
    if c % 10 == 5:
        return "men_du"
    return "wu_tian" if c <= 9 else CLASS_OF_COUNT[c]


def _san_cai(c: int) -> list[str]:
    """K9.3, sorted by code point."""
    tens, units = divmod(c, 10)
    tokens = []
    if tens == 0:
        tokens.append("wu_tian")
    if 1 <= units <= 4:
        tokens.append("wu_di")
    if units == 0:
        tokens.append("wu_ren")
    if tens > 0 and units >= 6:
        tokens.append("san_cai_ju")
    return sorted(tokens)


def board(ju: int, dun: str, trace: Trace) -> dict[str, Any]:
    """Compute the board for (ju, dun), recording one step per clause.

    The `zhu_men_ju_jiang_fa` field (K12.1) is added by the annual adapter only.
    """
    # K2.1 Tai-Yi palace
    k = (ju - 1) % 24
    taiyi_seq = CYCLES["taiyi_palace_sequence"][dun]["sequence"]
    taiyi_palace = taiyi_seq[k // 3]
    trace.step(
        "K2.1",
        "k = (ju - 1) mod 24; taiyi_palace = taiyi_palace_sequence[dun][floor(k / 3)]",
        {"ju": ju, "dun": dun},
        {"taiyi_palace": taiyi_palace},
        {"k": k, "index": k // 3},
    )

    # K3.1 Heavenly Eye (tianmu)
    idx18 = (ju - 1) % 18
    tianmu_cycle = CYCLES["tianmu_cycle"][dun]["sequence"]
    tianmu = tianmu_cycle[idx18]
    trace.step(
        "K3.1",
        "tianmu = tianmu_cycle[dun][(ju - 1) mod 18]",
        {"ju": ju, "dun": dun},
        {"tianmu": tianmu},
        {"index": idx18},
    )

    # K4.1 Reckoning Spirit (jishen)
    start = BRANCH_ORDER.index(CYCLES["jishen_start"][dun]["start_branch"])
    idx12 = (start - (ju - 1)) % 12
    jishen = BRANCH_ORDER[idx12]
    trace.step(
        "K4.1",
        "start = branch_order.index(jishen_start[dun].start_branch); "
        "jishen = branch_order[(start - (ju - 1)) mod 12]",
        {"ju": ju, "dun": dun},
        {"jishen": jishen},
        {"start": start, "index": idx12},
    )

    # K5.1 Initial Strike (shiji)
    shift = RING_INDEX["he_de"] - BRANCH_RING_INDEX[jishen]
    shiji_index = (RING_INDEX[tianmu] + shift) % 16
    shiji = SPIRITS[shiji_index]["spirit"]
    trace.step(
        "K5.1",
        "shift = ring_index(he_de) - branch_ring_index[jishen]; "
        "shiji = spirit_at((ring_index(tianmu) + shift) mod 16)",
        {"tianmu": tianmu, "jishen": jishen},
        {"shiji": shiji},
        {"shift": shift, "ring_index": shiji_index},
    )

    # K6.1 / K6.2 counts
    t = RING_OF_PALACE[taiyi_palace]
    result: dict[str, Any] = {
        "taiyi_palace": taiyi_palace,
        "tianmu": tianmu,
        "jishen": jishen,
        "shiji": shiji,
    }
    for eye_name, count_name, rule in (
        ("tianmu", "zhu_suan", "host"),
        ("shiji", "ke_suan", "guest"),
    ):
        e = RING_INDEX[result[eye_name]]
        count = _count(e, t)
        clause = "K6.2" if e == t else "K6.1"
        trace.step(
            clause,
            "count(e, t) = palace_at(t) if e = t else forward palace sum from e to t (exclusive)",
            {eye_name: result[eye_name], "taiyi_palace": taiyi_palace},
            {count_name: count},
            {"eye_ring_index": e, "taiyi_ring_index": t, "count_type": rule},
        )
        result[count_name] = count

    # K9 count classes, 和/不和 and 三才
    counts = {"zhu_suan": result["zhu_suan"], "ke_suan": result["ke_suan"]}
    classes = {f"{name}_class": _suan_class(c) for name, c in counts.items()}
    trace.step(
        "K9.1",
        "suan_class(c): men_du if c mod 10 = 5, else wu_tian if c <= 9, else the printed class list holding c",
        counts,
        classes,
    )
    he = {f"{name}_he": classes[f"{name}_class"] in HE_CLASSES for name in counts}
    trace.step("K9.2", "suan_he = suan_class in {shang_he, ci_he, xia_he}", classes, he)
    san_cai = {f"{name}_san_cai": _san_cai(c) for name, c in counts.items()}
    trace.step(
        "K9.3",
        "wu_tian if c <= 9; wu_di if c mod 10 in 1..4; wu_ren if c mod 10 = 0; "
        "san_cai_ju if c > 9 and c mod 10 in 6..9",
        counts,
        san_cai,
    )
    yang_palace = taiyi_palace in YANG_PALACES
    he_gong = {f"{name}_he_gong": (c % 2 == 0) is yang_palace for name, c in counts.items()}
    trace.step(
        "K9.4",
        "suan_he_gong = count parity differs from the Tai-Yi palace: "
        "even in a yang palace (8, 3, 4, 9) or odd in a yin palace (2, 7, 6, 1)",
        {**counts, "taiyi_palace": taiyi_palace},
        he_gong,
        {"yang_palace": yang_palace},
    )
    for fields in (classes, he, san_cai, he_gong):
        result.update(fields)

    # K7.1 great generals
    zhu_da = _da_jiang(result["zhu_suan"])
    ke_da = _da_jiang(result["ke_suan"])
    trace.step(
        "K7.1",
        "da_jiang(c) = c mod 10 if nonzero else floor(c / 10)",
        {"zhu_suan": result["zhu_suan"], "ke_suan": result["ke_suan"]},
        {"zhu_da_jiang": zhu_da, "ke_da_jiang": ke_da},
    )
    result["zhu_da_jiang"] = zhu_da
    result["ke_da_jiang"] = ke_da

    # K7.2 deputy generals
    zhu_can = (3 * zhu_da) % 10
    ke_can = (3 * ke_da) % 10
    trace.step(
        "K7.2",
        "can_jiang = (3 * da_jiang) mod 10",
        {"zhu_da_jiang": zhu_da, "ke_da_jiang": ke_da},
        {"zhu_can_jiang": zhu_can, "ke_can_jiang": ke_can},
    )
    result["zhu_can_jiang"] = zhu_can
    result["ke_can_jiang"] = ke_can

    # K8.0 positions
    R = RING_OF_PALACE[taiyi_palace]
    pos: dict[str, int | None] = {
        "tianmu": RING_INDEX[tianmu],
        "shiji": RING_INDEX[shiji],
    }
    for actor in GENERALS:
        pos[actor] = RING_OF_PALACE.get(result[actor])

    # K8.2 shiji flags
    p = pos["shiji"]
    d = (p - R) % 16
    tokens: list[str] = []
    if d == 0:
        tokens.append("yan")
    elif d == 1:
        tokens.append("ji_chen_wai")
    elif d == 15:
        tokens.append("ji_chen_nei")
    elif d == 2:
        tokens.append("ji_gong_wai")
    elif d == 14:
        tokens.append("ji_gong_nei")
    elif d == 8:
        tokens.append("ge")
    if d != 0:
        for host in ("zhu_da_jiang", "zhu_can_jiang"):
            if pos[host] is not None and pos[host] == p:
                tokens.append("yan_" + host)
    shiji_flags = {"shiji": sorted(set(tokens))}
    trace.step(
        "K8.2",
        "d = (ring_index(shiji) - R) mod 16; positional tokens and host-general 掩",
        {"shiji": shiji, "taiyi_palace": taiyi_palace, **{a: result[a] for a in ("zhu_da_jiang", "zhu_can_jiang")}},
        shiji_flags,
        {"d": d},
    )

    # K8.3 tianmu flags
    p = pos["tianmu"]
    d = (p - R) % 16
    tokens = []
    if d == 0:
        tokens.append("qiu")
    elif d == 1:
        tokens.append("po_chen_wai")
    elif d == 15:
        tokens.append("po_chen_nei")
    elif d == 2:
        tokens.append("po_gong_wai")
    elif d == 14:
        tokens.append("po_gong_nei")
    elif d == 8:
        tokens.append("dui")
    tianmu_flags = {"tianmu": sorted(set(tokens))}
    trace.step(
        "K8.3",
        "d = (ring_index(tianmu) - R) mod 16; 囚, 迫 and 對 tokens",
        {"tianmu": tianmu, "taiyi_palace": taiyi_palace},
        tianmu_flags,
        {"d": d},
    )

    # K8.4 general flags
    general_flags: dict[str, list[str]] = {}
    for actor in GENERALS:
        p = pos[actor]
        if p is None:
            general_flags[actor] = []
            continue
        d = (p - R) % 16
        tokens = []
        if d == 0:
            tokens.append("qiu")
        elif d == 2:
            tokens.append("po_gong_wai")
        elif d == 14:
            tokens.append("po_gong_nei")
        elif d == 8:
            tokens.append("ge")
        other_side = "ke" if actor.startswith("zhu_") else "zhu"
        for other in (f"{other_side}_da_jiang", f"{other_side}_can_jiang"):
            if pos[other] is not None and result[actor] == result[other]:
                tokens.append("guan_" + other)
        general_flags[actor] = sorted(set(tokens))
    trace.step(
        "K8.4",
        "for each general with a ring position: d = (p - R) mod 16; 囚, 宫迫, 格 and 關 tokens",
        {"taiyi_palace": taiyi_palace, **{a: result[a] for a in GENERALS}},
        general_flags,
    )

    # K8.6 提挾 / 挾閉
    flankers: dict[str, set[int]] = {}
    flank_generals: dict[str, set[int]] = {}
    for side in ("zhu", "ke"):
        gpos = {
            p
            for a in (f"{side}_da_jiang", f"{side}_can_jiang")
            if (p := pos[a]) is not None
        }
        flank_generals[side] = gpos
        flankers[side] = gpos | {R}
    targets = {
        "zhu": ("shiji", "ke_da_jiang", "ke_can_jiang"),
        "ke": ("tianmu", "zhu_da_jiang", "zhu_can_jiang"),
    }
    xie_flags: dict[str, list[str]] = {}
    for side, actors in targets.items():
        for actor in actors:
            x = pos[actor]
            if x is None:
                continue
            step_len = 2 if x % 2 == 0 else 1
            before, after = (x - step_len) % 16, (x + step_len) % 16
            if (
                before in flankers[side]
                and after in flankers[side]
                and (before in flank_generals[side] or after in flank_generals[side])
            ):
                xie_flags.setdefault(actor, []).append("xie_" + side if x % 2 == 0 else "xie_bi_" + side)
    xie_flags = {actor: sorted(set(tokens)) for actor, tokens in xie_flags.items()}
    trace.step(
        "K8.6",
        "actor at x is flanked by side s when (x - step) and (x + step) are both flankers of s "
        "and at least one holds a general of s; step = 2 on 正宮, 1 on 間神",
        {"taiyi_palace": taiyi_palace, "tianmu": tianmu, "shiji": shiji, **{a: result[a] for a in GENERALS}},
        xie_flags,
        {"R": R},
    )

    # K8.0 final merge and sort (structural; no step)
    collected: dict[str, list[str]] = {actor: [] for actor in ACTORS}
    for flags in (shiji_flags, tianmu_flags, general_flags, xie_flags):
        for actor, tokens in flags.items():
            collected[actor].extend(tokens)
    result["flags"] = {actor: sorted(set(tokens)) for actor, tokens in collected.items()}

    # K8.7 四郭固
    tianmu_qiu = (pos["tianmu"] - R) % 16 == 0
    shiji_yan = (pos["shiji"] - R) % 16 == 0
    host_palaces = {result[a] for a in ("zhu_da_jiang", "zhu_can_jiang")} - {5}
    guest_palaces = {result[a] for a in ("ke_da_jiang", "ke_can_jiang")} - {5}
    guan = bool(host_palaces & guest_palaces)
    ke_pair = result["ke_da_jiang"] == result["ke_can_jiang"] and result["ke_da_jiang"] != 5
    si_guo_gu = tianmu_qiu and (guan or shiji_yan or ke_pair)
    trace.step(
        "K8.7",
        "tianmu 囚 and (host/guest 關 or shiji 掩 or ke_da_jiang = ke_can_jiang), excluding 中五",
        {"taiyi_palace": taiyi_palace, "tianmu": tianmu, "shiji": shiji, **{a: result[a] for a in GENERALS}},
        {"si_guo_gu": si_guo_gu},
        {"tianmu_qiu": tianmu_qiu, "guan": guan, "shiji_yan": shiji_yan, "ke_pair": ke_pair},
    )
    result["si_guo_gu"] = si_guo_gu

    # K8.8 四郭杜
    tianmu_palace = PALACE_AT[RING_INDEX[tianmu]]
    all_generals = {result[a] for a in GENERALS} - {5}
    tianmu_with_general = (
        not tianmu_qiu
        and tianmu_palace is not None
        and tianmu_palace in all_generals
    )
    da_pair = (
        result["zhu_da_jiang"] == result["ke_da_jiang"]
        and result["zhu_da_jiang"] != 5
    )
    si_guo_du = not tianmu_qiu and (tianmu_with_general or da_pair)
    trace.step(
        "K8.8",
        "tianmu off Tai-Yi and (tianmu shares a palace with a general or "
        "zhu_da_jiang = ke_da_jiang), excluding 中五",
        {"taiyi_palace": taiyi_palace, "tianmu": tianmu, **{a: result[a] for a in GENERALS}},
        {"si_guo_du": si_guo_du},
        {"tianmu_with_general": tianmu_with_general, "da_pair": da_pair},
    )
    result["si_guo_du"] = si_guo_du

    return result


def host_gates(tianmu: str, taiyi_palace: int, trace: Trace) -> bool:
    """K12.1: 門具將發 from tables/men_ju_jinjing.yaml (jinjing_kaiyuan only)."""
    value = HOST_GATES[(tianmu, taiyi_palace)]
    trace.step(
        "K12.1",
        "zhu_men_ju_jiang_fa = men_ju_jiang_fa of tables/men_ju_jinjing.yaml "
        "keyed by (tianmu, taiyi_palace)",
        {"tianmu": tianmu, "taiyi_palace": taiyi_palace},
        {"zhu_men_ju_jiang_fa": value},
    )
    return value


def count_length(board: dict[str, Any], trace: Trace) -> dict[str, Any]:
    """K9.5: 長短 and 多少 of the two counts (tongzong_dade only)."""
    host, guest = board["zhu_suan"], board["ke_suan"]
    return trace.step(
        "K9.5",
        "chang when the count is 11 or more, else duan; duo_suan = the side with the larger count, null when equal",
        {"zhu_suan": host, "ke_suan": guest},
        {
            "zhu_suan_chang_duan": "chang" if host >= 11 else "duan",
            "ke_suan_chang_duan": "chang" if guest >= 11 else "duan",
            "duo_suan": None if host == guest else "zhu" if host > guest else "ke",
        },
    )


def fixed_reckoning(
    board: dict[str, Any], ji_branch: str, ji_heshen: str, trace: Trace
) -> dict[str, Any]:
    """K11.1, K11.2: 定計目 and 定算 from the reckoning's own branch (tongzong_dade only)."""
    shift = BRANCH_RING_INDEX[ji_branch] - BRANCH_RING_INDEX[ji_heshen]
    index = (RING_INDEX[board["tianmu"]] + shift) % 16
    eye = SPIRITS[index]["spirit"]
    trace.step(
        "K11.1",
        "place ji_heshen on ji_branch: ding_ji_mu = spirit_at((ring_index(tianmu) "
        "+ branch_ring_index[ji_branch] - branch_ring_index[ji_heshen]) mod 16)",
        {"tianmu": board["tianmu"], "ji_branch": ji_branch, "ji_heshen": ji_heshen},
        {"ding_ji_mu": eye},
        {"shift": shift, "ring_index": index},
    )
    suan = _count(index, RING_OF_PALACE[board["taiyi_palace"]])
    da = _da_jiang(suan)
    counted = {"ding_suan": suan, "ding_da_jiang": da, "ding_can_jiang": (3 * da) % 10}
    trace.step(
        "K11.2",
        "ding_suan = count(ding_ji_mu, taiyi_palace) as K6.1/K6.2; generals as K7.1 and K7.2",
        {"ding_ji_mu": eye, "taiyi_palace": board["taiyi_palace"]},
        counted,
    )
    return {"ding_ji_mu": eye, **counted}


def _san_men(palace: int) -> set[int]:
    """K13.1: 開門 laid on a palace, 休門 and 生門 on the next two palaces forward."""
    i = PALACES_FORWARD.index(palace)
    return {PALACES_FORWARD[(i + k) % 8] for k in range(3)}


def tongzong_gates(board: dict[str, Any], trace: Trace) -> dict[str, Any]:
    """K13.1, K13.2: 門具 and 將發 by the 統宗 rule (tongzong_dade only)."""
    taiyi = board["taiyi_palace"]
    tianmu = PALACE_AT[RING_INDEX[board["tianmu"]]]
    shiji = PALACE_AT[RING_INDEX[board["shiji"]]]

    def ready(general: int, eye: int | None) -> bool:
        return general != 5 and not {taiyi, eye} & _san_men(general)

    gates = {
        "tai_yi_men_ju": tianmu not in _san_men(taiyi),
        "zhu_men_ju": ready(board["zhu_da_jiang"], tianmu),
        "ke_men_ju": ready(board["ke_da_jiang"], shiji),
    }
    trace.step(
        "K13.1",
        "san_men(P) = P and the next two palaces forward; each 門具 holds when the tested "
        "spirits stand outside san_men of Tai-Yi, the host or the guest great general; 中五 fails",
        {k: board[k] for k in ("taiyi_palace", "tianmu", "shiji", "zhu_da_jiang", "ke_da_jiang")},
        gates,
    )
    jiang_fa = sorted(
        actor
        for actor in GENERALS
        if board[actor] != 5 and all(t.startswith("guan_") for t in board["flags"][actor])
    )
    trace.step(
        "K13.2",
        "jiang_fa = generals off 中五 whose flags hold nothing but guan_* tokens",
        {**{a: board[a] for a in GENERALS}, "flags": {a: board["flags"][a] for a in GENERALS}},
        {"jiang_fa": jiang_fa},
    )
    return {**gates, "jiang_fa": jiang_fa}


def zhi_ti_on_taiyi(rule_ref: str, gate_field: str, gate: str, trace: Trace) -> bool:
    """執提 by the 統宗 rule: the duty gate laid on Tai-Yi puts 開門 or 生門 opposite it."""
    value = gate in ("du_men", "si_men")
    trace.step(
        rule_ref,
        f"lay {gate_field} on the Tai-Yi palace; zhi_ti when kai_men or sheng_men falls "
        f"opposite, i.e. {gate_field} in {{du_men, si_men}}",
        {gate_field: gate},
        {"zhi_ti": value},
    )
    return value

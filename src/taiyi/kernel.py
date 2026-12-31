"""Core kernel: K-clauses shared by both scales. No dates, no astronomy, no I/O."""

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
    tianmu_palace = PALACE_AT[pos["tianmu"]]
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

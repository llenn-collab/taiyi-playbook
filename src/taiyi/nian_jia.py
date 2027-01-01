"""Nian Jia adapter (nian_jia.md N1-N5, N7). No dates, no astronomy."""

from typing import Any

from . import kernel, spirits
from .trace import Trace

EPOCH_OFFSETS = {"jinjing_kaiyuan": 1936556, "tongzong_dade": 10153916}


def derive(facts: dict[str, Any], lineage_profile: str, trace: Trace) -> dict[str, Any]:
    """Every ChartState field except chart_id, lineage_profile, boundary_params, scale."""
    year = facts["sui_year_astronomical"]
    sexagenary = facts["sui_sexagenary_index"]

    # N1.1 accumulated years
    e = year + EPOCH_OFFSETS[lineage_profile]
    trace.step(
        "N1.1",
        "E = sui_year_astronomical + offset[lineage_profile]",
        {"sui_year_astronomical": year, "lineage_profile": lineage_profile},
        {"E": e},
        {"offset": EPOCH_OFFSETS[lineage_profile]},
    )

    # N1.2 witness notation
    inclusive = lineage_profile == "jinjing_kaiyuan"
    native = e + 1 if inclusive else e
    notation = "inclusive" if inclusive else "elapsed"
    trace.step(
        "N1.2",
        "ji_nian_native = E + 1 with inclusive notation under jinjing_kaiyuan, "
        "else E with elapsed notation",
        {"E": e, "lineage_profile": lineage_profile},
        {"ji_nian_native": native, "ji_nian_notation": notation},
    )

    # N2.1 year pillar
    taisui = e % 60
    if taisui != sexagenary:
        raise ValueError(
            f"sui_sexagenary_index: {sexagenary} contradicts sui_year_astronomical {year} (N2.1)"
        )
    trace.step(
        "N2.1",
        "taisui = E mod 60; check taisui == sui_sexagenary_index",
        {"E": e, "sui_sexagenary_index": sexagenary},
        {"taisui": taisui},
    )

    # N2.2 combining spirit
    heshen = kernel.BRANCH_ORDER[(1 - (taisui % 12)) % 12]
    trace.step(
        "N2.2",
        "heshen = branch_order[(1 - (taisui mod 12)) mod 12]",
        {"taisui": taisui},
        {"heshen": heshen},
    )

    # N3.1, N3.2, N3.3 period, element-cycle, board number
    e360 = e % 360
    ji_sixty = e360 // 60 + 1
    trace.step(
        "N3.1",
        "ji_sixty = floor((E mod 360) / 60) + 1",
        {"E": e},
        {"ji_sixty": ji_sixty},
        {"E_mod_360": e360},
    )
    wu_zi_yuan = e360 // 72
    trace.step(
        "N3.2",
        "wu_zi_yuan = floor((E mod 360) / 72)",
        {"E": e},
        {"wu_zi_yuan": wu_zi_yuan},
        {"E_mod_360": e360},
    )
    ju = e360 % 72 + 1
    dun = "yang_dun"
    trace.step(
        "N3.3",
        "ju = (E mod 360) mod 72 + 1; dun = yang_dun",
        {"E": e},
        {"ju": ju, "dun": dun},
        {"E_mod_360": e360},
    )

    # N4.1 annual duty gate
    ba_men_year = kernel.GATE_ORDER[(e % 240) // 30]
    trace.step(
        "N4.1",
        "ba_men_year = gate_order[floor((E mod 240) / 30)]",
        {"E": e},
        {"ba_men_year": ba_men_year},
        {"E_mod_240": e % 240, "index": (e % 240) // 30},
    )

    board = kernel.board(ju, dun, trace)

    if lineage_profile == "jinjing_kaiyuan":
        # K12.1 host gates; written into board
        value = kernel.host_gates(board["tianmu"], board["taiyi_palace"], trace)
        board["zhu_men_ju_jiang_fa"] = value

        # N4.2 執提
        zhi_ti = (ba_men_year == "kai_men" and board["taiyi_palace"] == 9) or (
            ba_men_year == "sheng_men" and board["taiyi_palace"] == 7
        )
        trace.step(
            "N4.2",
            "zhi_ti = (ba_men_year = kai_men and taiyi_palace = 9) or "
            "(ba_men_year = sheng_men and taiyi_palace = 7)",
            {"ba_men_year": ba_men_year, "taiyi_palace": board["taiyi_palace"]},
            {"zhi_ti": zhi_ti},
        )
    else:
        board.update(
            kernel.fixed_reckoning(board, kernel.BRANCH_ORDER[taisui % 12], heshen, trace)
        )
        board.update(kernel.count_length(board, trace))
        board.update(kernel.tongzong_gates(board, trace))
        zhi_ti = kernel.zhi_ti_on_taiyi("N4.3", "ba_men_year", ba_men_year, trace)

    more = spirits.annual(year, lineage_profile, trace)
    if not inclusive:
        more |= spirits.annual_tongzong(e, trace) | spirits.shi_jing(e, dun, trace)

    return {
        "ji_nian_native": native,
        "ji_nian_notation": notation,
        "taisui": taisui,
        "heshen": heshen,
        "ji_sixty": ji_sixty,
        "wu_zi_yuan": wu_zi_yuan,
        "ba_men_year": ba_men_year,
        "ju": ju,
        "dun": dun,
        "board": board,
        "zhi_ti": zhi_ti,
        **more,
    }

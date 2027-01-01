"""Shi Jia adapter (shi_jia.md S1, S2, S5, S6). No dates, no astronomy."""

from typing import Any

from . import kernel, spirits
from .trace import Trace

YANG_GATES = ("kai_men", "sheng_men", "jing1_men", "xiu_men")
YIN_GATES = ("du_men", "si_men", "shang_men", "jing3_men")


def derive(facts: dict[str, Any], lineage_profile: str, trace: Trace) -> dict[str, Any]:
    """Every ChartState field except chart_id, lineage_profile, boundary_params, scale."""
    day = facts["day_sexagenary_index"]
    branch = facts["shi_branch_index"]
    solar_half = facts["solar_half"]

    double_hours = 12 * day + branch
    ji_shi_360 = double_hours % 360
    ji_sixty = ji_shi_360 // 60 + 1
    wu_zi_yuan = ji_shi_360 // 72
    ju = ji_shi_360 % 72 + 1
    trace.step(
        "S1.1",
        "ji_shi_360 = (12 * day_sexagenary_index + shi_branch_index) mod 360; "
        "ji_sixty = floor(ji_shi_360 / 60) + 1; wu_zi_yuan = floor(ji_shi_360 / 72); "
        "ju = (ji_shi_360 mod 72) + 1",
        {"day_sexagenary_index": day, "shi_branch_index": branch},
        {
            "ji_shi_360": ji_shi_360,
            "ji_sixty": ji_sixty,
            "wu_zi_yuan": wu_zi_yuan,
            "ju": ju,
        },
        {"double_hours": double_hours},
    )

    dun = "yang_dun" if solar_half == "after_dong_zhi" else "yin_dun"
    trace.step(
        "S2.1",
        "dun = yang_dun when solar_half = after_dong_zhi else yin_dun",
        {"solar_half": solar_half},
        {"dun": dun},
    )

    k = (ji_shi_360 % 120) // 30
    gates = YANG_GATES if dun == "yang_dun" else YIN_GATES
    ba_men_shi = gates[k]
    trace.step(
        "S5.1",
        "k = floor((ji_shi_360 mod 120) / 30); "
        "ba_men_shi = [kai_men, sheng_men, jing1_men, xiu_men][k] under yang_dun else "
        "[du_men, si_men, shang_men, jing3_men][k]",
        {"ji_shi_360": ji_shi_360, "dun": dun},
        {"ba_men_shi": ba_men_shi},
        {"k": k},
    )

    # S6 combining spirit: the 金鏡 example pairs the day branch, 統宗 the double-hour's own branch.
    if lineage_profile == "jinjing_kaiyuan":
        heshen = kernel.he_branch(day % 12)
        trace.step(
            "S6.1",
            "heshen = branch_order[(1 - (day_sexagenary_index mod 12)) mod 12]",
            {"day_sexagenary_index": day},
            {"heshen": heshen},
        )
    else:
        heshen = kernel.he_branch(branch)
        trace.step(
            "S6.2",
            "heshen = branch_order[(1 - shi_branch_index) mod 12]",
            {"shi_branch_index": branch},
            {"heshen": heshen},
        )

    board = kernel.board(ju, dun, trace)
    more = {}
    if lineage_profile == "tongzong_dade":
        board.update(kernel.fixed_reckoning(board, kernel.BRANCH_ORDER[branch], heshen, trace))
        board.update(kernel.count_length(board, trace))
        board.update(kernel.tongzong_gates(board, trace))
        more = spirits.shi_jing(double_hours, dun, trace)
    return {
        "ji_shi_360": ji_shi_360,
        "ji_sixty": ji_sixty,
        "wu_zi_yuan": wu_zi_yuan,
        "ju": ju,
        "dun": dun,
        "ba_men_shi": ba_men_shi,
        "heshen": heshen,
        "board": board,
        **more,
    }

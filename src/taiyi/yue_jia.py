"""Yue Jia adapter (yue_jia.md Y1-Y5), tongzong_dade only. No dates, no astronomy."""

from typing import Any

from . import kernel, spirits
from .trace import Trace


def derive(facts: dict[str, Any], epoch_offset: int, trace: Trace) -> dict[str, Any]:
    """Every ChartState field except chart_id, lineage_profile, boundary_params, scale."""
    year = facts["sui_year_astronomical"]
    month = facts["month_index"]

    months = 12 * (year + epoch_offset) + month
    ji_yue_360 = months % 360
    ji_sixty = ji_yue_360 // 60 + 1
    wu_zi_yuan = ji_yue_360 // 72
    ju = ji_yue_360 % 72 + 1
    trace.step(
        "Y1.1",
        "ji_yue_360 = (12 * (sui_year_astronomical + offset) + month_index) mod 360; "
        "ji_sixty = floor(ji_yue_360 / 60) + 1; wu_zi_yuan = floor(ji_yue_360 / 72); "
        "ju = (ji_yue_360 mod 72) + 1",
        {"sui_year_astronomical": year, "month_index": month},
        {"ji_yue_360": ji_yue_360, "ji_sixty": ji_sixty, "wu_zi_yuan": wu_zi_yuan, "ju": ju},
        {"months": months, "offset": epoch_offset},
    )

    pillar = months % 60
    trace.step(
        "Y1.2",
        "yue_gan_zhi = accumulated months mod 60; check yue_gan_zhi == month_sexagenary_index",
        {
            "sui_year_astronomical": year,
            "month_index": month,
            "month_sexagenary_index": facts["month_sexagenary_index"],
        },
        {"yue_gan_zhi": pillar},
    )

    heshen = kernel.he_branch(month)
    trace.step(
        "Y2.1",
        "heshen = branch_order[(1 - month_index) mod 12]",
        {"month_index": month},
        {"heshen": heshen},
    )

    dun = "yang_dun"
    trace.step("Y3.1", "dun = yang_dun for every month chart", {"ju": ju}, {"dun": dun})

    gate = kernel.GATE_ORDER[(months % 240) // 30]
    trace.step(
        "Y4.1",
        "ba_men_yue = gate_order[floor((accumulated months mod 240) / 30)]",
        {"sui_year_astronomical": year, "month_index": month},
        {"ba_men_yue": gate},
        {"months_mod_240": months % 240},
    )

    board = kernel.board(ju, dun, trace)
    board.update(kernel.fixed_reckoning(board, kernel.BRANCH_ORDER[month], heshen, trace))
    board.update(kernel.count_length(board, trace))
    board.update(kernel.tongzong_gates(board, trace))
    zhi_ti = kernel.zhi_ti_on_taiyi("Y4.2", "ba_men_yue", gate, trace)
    return {
        "ji_yue_360": ji_yue_360,
        "yue_gan_zhi": pillar,
        "heshen": heshen,
        "ji_sixty": ji_sixty,
        "wu_zi_yuan": wu_zi_yuan,
        "ba_men_yue": gate,
        "ju": ju,
        "dun": dun,
        "board": board,
        "zhi_ti": zhi_ti,
        **spirits.shi_jing(months, dun, trace),
    }

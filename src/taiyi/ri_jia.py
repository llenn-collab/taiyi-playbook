"""Ri Jia adapter (ri_jia.md R1-R4). No dates, no astronomy."""

from typing import Any

from . import kernel, spirits
from .trace import Trace


def derive(
    facts: dict[str, Any], lineage_profile: str, day_dun: str, trace: Trace, modern: bool = False
) -> dict[str, Any]:
    """Every ChartState field except chart_id, lineage_profile, boundary_params, scale."""
    ji_ri = facts["day_count_720"]

    ji_ri_360 = ji_ri % 360
    ji_sixty = ji_ri_360 // 60 + 1
    wu_zi_yuan = ji_ri_360 // 72
    ju = ji_ri_360 % 72 + 1
    trace.step(
        "R1.1",
        "ji_ri_360 = day_count_720 mod 360; ji_sixty = floor(ji_ri_360 / 60) + 1; "
        "wu_zi_yuan = floor(ji_ri_360 / 72); ju = (ji_ri_360 mod 72) + 1",
        {"day_count_720": ji_ri},
        {"ji_ri_360": ji_ri_360, "ji_sixty": ji_sixty, "wu_zi_yuan": wu_zi_yuan, "ju": ju},
    )

    pillar = ji_ri % 60
    trace.step(
        "R1.2",
        "ri_gan_zhi = day_count_720 mod 60; check ri_gan_zhi == day_sexagenary_index",
        {"day_count_720": ji_ri, "day_sexagenary_index": facts["day_sexagenary_index"]},
        {"ri_gan_zhi": pillar},
    )

    jinjing = lineage_profile == "jinjing_kaiyuan"
    if jinjing:
        dun = "yang_dun"
        trace.step("R2.3", "dun = yang_dun for every day chart", {"day_dun": day_dun}, {"dun": dun})
    elif day_dun == "yang_only":
        dun = "yang_dun"
        trace.step("R2.1", "dun = yang_dun for every day chart", {"day_dun": day_dun}, {"dun": dun})
    else:
        solar_half = facts["solar_half"]
        dun = "yang_dun" if solar_half == "after_dong_zhi" else "yin_dun"
        trace.step(
            "R2.2",
            "dun = yang_dun when solar_half = after_dong_zhi else yin_dun",
            {"day_dun": day_dun, "solar_half": solar_half},
            {"dun": dun},
        )

    heshen = kernel.he_branch(pillar % 12)
    trace.step(
        "R3.1",
        "heshen = branch_order[(1 - (ri_gan_zhi mod 12)) mod 12]",
        {"ri_gan_zhi": pillar},
        {"heshen": heshen},
    )

    state = {
        "ji_ri_360": ji_ri_360,
        "ri_gan_zhi": pillar,
        "heshen": heshen,
        "ji_sixty": ji_sixty,
        "wu_zi_yuan": wu_zi_yuan,
        "ju": ju,
        "dun": dun,
    }
    if jinjing:  # R4.3: 金鏡 states no day gate
        return state | {"board": kernel.board(ju, dun, trace)}

    board = kernel.board(ju, dun, trace)
    board.update(kernel.fixed_reckoning(board, kernel.BRANCH_ORDER[pillar % 12], heshen, trace))
    board.update(kernel.count_length(board, trace))
    board.update(kernel.tongzong_gates(board, trace))
    state |= {"board": board, **spirits.shi_jing(ji_ri, dun, trace)}
    if modern:  # R0.6: a count known only mod 360 names no day gate, which runs mod 240
        return state

    gate = kernel.GATE_ORDER[(ji_ri % 240) // 30]
    trace.step(
        "R4.1",
        "ba_men_ri = gate_order[floor((day_count_720 mod 240) / 30)]",
        {"day_count_720": ji_ri},
        {"ba_men_ri": gate},
        {"days_mod_240": ji_ri % 240},
    )

    return state | {"ba_men_ri": gate, "zhi_ti": kernel.zhi_ti_on_taiyi("R4.2", "ba_men_ri", gate, trace)}

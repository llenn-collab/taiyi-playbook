"""The spirits outside the 局 board: nian_jia N7 and core_kernel K14. No dates, no astronomy."""

from typing import Any

from .kernel import BRANCH_ORDER, RING_INDEX
from .tables import SPIRIT_CYCLES as TABLE
from .tables import SPIRITS
from .trace import Trace

RING = [row["spirit"] for row in SPIRITS]


def _stay(n: int, cycle: int, years: int) -> tuple[int, int]:
    """Which stop a course has reached and which year of the stay this is (1-based)."""
    stop, into = divmod(n % cycle, years)
    return stop, into + 1


def annual(year: int, profile: str, trace: Trace) -> dict[str, Any]:
    """N7.1-N7.4: the ten 太乙, which both books teach, each from its own epoch."""
    epoch = TABLE["epochs"][profile]
    source = "SRC-TZ-IA" if profile == "tongzong_dade" else "SRC-JJ-WS"
    given = {"sui_year_astronomical": year, "lineage_profile": profile}
    out: dict[str, Any] = {}

    n = year + epoch["san_ji"]
    start = {k: BRANCH_ORDER.index(v) for k, v in TABLE["san_ji_start"][profile].items()}
    courses = {"jun_ji": _stay(n, 360, 30), "chen_ji": _stay(n, 36, 3), "min_ji": _stay(n, 12, 1)}
    out |= trace.step(
        "N7.1",
        "n = sui_year_astronomical + epoch; jun_ji = floor((n mod 360) / 30), "
        "chen_ji = floor((n mod 36) / 3), min_ji = n mod 12, each counted forward from its start",
        given,
        {"san_ji": {k: BRANCH_ORDER[(start[k] + stop) % 12] for k, (stop, _) in courses.items()}},
        {"n": n, "start": TABLE["san_ji_start"][profile], "year_of_stay": {k: v[1] for k, v in courses.items()}},
        source,
    )

    n = year + epoch["wu_fu"]
    stop, into = _stay(n, 225, 45)
    out |= trace.step(
        "N7.2",
        "n = sui_year_astronomical + epoch; wu_fu = [qian, gen, xun, kun, zhong][floor((n mod 225) / 45)]",
        given,
        {"wu_fu": TABLE["wu_fu_sequence"][stop]},
        {"n": n, "year_of_stay": into},
        source,
    )

    n, m = year + epoch["da_you"], year + epoch["da_you_tian_mu"]
    stop, into = _stay(n, 288, 36)
    out |= trace.step(
        "N7.3",
        "n = sui_year_astronomical + epoch; da_you = [7, 8, 9, 1, 2, 3, 4, 6][floor((n mod 288) / 36)]; "
        "da_you_tian_mu = the 18-step course from tian_dao at (m mod 18)",
        given,
        {
            "da_you": TABLE["da_you_sequence"][stop],
            "da_you_tian_mu": TABLE["da_you_tian_mu_sequence"][m % 18],
        },
        {"n": n, "m": m, "year_of_stay": into},
        source,
    )

    n = year + epoch["xiao_you"]
    stop, into = _stay(n, 36, 3)
    stations = TABLE["twelve_stations"]
    out |= trace.step(
        "N7.4",
        "n = sui_year_astronomical + epoch; xiao_you = [1, 2, 3, 4, 6, 7, 8, 9][floor((n mod 24) / 3)]; "
        "si_shen, tian_yi, di_yi, zhi_fu = floor((n mod 36) / 3) stations forward from 1, 6, 9, 5",
        given,
        {"xiao_you": TABLE["xiao_you_sequence"][_stay(n, 24, 3)[0]]}
        | {k: stations[(first - 1 + stop) % 12] for k, first in TABLE["twelve_stations_start"].items()},
        {"n": n, "year_of_stay": into},
        source,
    )
    return out


def annual_tongzong(e: int, trace: Trace) -> dict[str, Any]:
    """N7.5-N7.8: sets that only 統宗 teaches."""
    out: dict[str, Any] = {}

    gods, flight = TABLE["jiu_gong_gui_shen"]["gods"], TABLE["jiu_gong_gui_shen"]["flight"]
    step = (e + TABLE["jiu_gong_gui_shen"]["ying_cha"]) % 9
    duty = (-step) % 9
    out |= trace.step(
        "N7.5",
        "duty god = the ((E + 3) mod 9)th god backward from tai_yi; it takes the centre and the gods "
        "after it fly to qian, dui, gen, li, kan, kun, zhen, xun",
        {"E": e},
        {"jiu_gong_gui_shen": {gods[(duty + i) % 9]: place for i, place in enumerate(flight)}},
        {"steps_back": step, "duty_god": gods[duty]},
    )

    black, into = _stay(e + TABLE["san_qi"]["hei_qi_ying_cha"], 36, 3)
    red = (e + TABLE["san_qi"]["chi_qi_ying_cha"]) % 4
    out |= trace.step(
        "N7.6",
        "qing_long_qi = branch_order[E mod 12]; hei_qi = floor(((E + 25) mod 36) / 3) branches back from hai; "
        "chi_qi = 3 * ((E + 1) mod 4) branches back from hai",
        {"E": e},
        {
            "san_qi": {
                "qing_long_qi": BRANCH_ORDER[e % 12],
                "hei_qi": BRANCH_ORDER[(11 - black) % 12],
                "chi_qi": BRANCH_ORDER[(11 - 3 * red) % 12],
            }
        },
        {"hei_qi_year_of_stay": into},
    )

    stars = TABLE["jiu_xing"]["stars"]
    duty, into = _stay(e, 90, 10)
    palace = TABLE["jiu_xing"]["palace_of_stem"][e % 10] or duty + 1
    out |= trace.step(
        "N7.7",
        "duty star = stars[floor((E mod 90) / 10)]; it stands on the palace of the year's stem "
        "(its own palace in a 甲 year) and the other stars follow in number order",
        {"E": e},
        {
            "jiu_xing": {
                "zhi_fu_xing": stars[duty],
                "palaces": {star: (palace - 1 + i - duty) % 9 + 1 for i, star in enumerate(stars)},
            }
        },
        {"year_of_stay": into, "stem_index": e % 10},
    )

    stop, into = _stay(e, 270, 30)
    out |= trace.step(
        "N7.8",
        "palace = floor((E mod 270) / 30) + 1; star = the 文昌 of that palace",
        {"E": e},
        {"wen_chang_jiu_gong": {"palace": stop + 1, "star": TABLE["wen_chang_jiu_gong"][stop]}},
        {"year_of_stay": into},
    )

    for field, ref in (("yang_jiu", "N7.9"), ("bai_liu", "N7.10")):
        row = TABLE["e_hui"][field]
        grand = (e + row["ying_cha"]) % row["da"]
        out |= trace.step(
            ref,
            f"n = (E + {row['ying_cha']}) mod {row['da']}; xiao_xian = floor(n / {row['xiao']}) + 1; nian = (n mod {row['xiao']}) + 1",
            {"E": e},
            {field + "_xian": {"xiao_xian": grand // row["xiao"] + 1, "nian": grand % row["xiao"] + 1}},
            {"n": grand},
        )
    n = (e + TABLE["e_hui"]["yang_jiu"]["ying_cha"]) % TABLE["e_hui"]["yang_jiu"]["da"]
    left = n
    for li, (years, kind, length) in enumerate(TABLE["e_hui"]["jiu_e"], 1):  # noqa: B007 (read after the break)
        if left < years:
            break
        left -= years
    out |= trace.step(
        "N7.11",
        "n as N7.9, counted through nine 曆 of 106, 374, 480, 720, 720, 600, 600, 480 and 480 years; "
        "zai = the drought (han) or flood (shui) the book sets at the end of that 曆, and its years",
        {"E": e},
        {"jiu_e": {"li": li, "nian": left + 1, "li_nian": years, "zai": kind, "zai_nian": length}},
        {"n": n},
    )
    return out


def _opposite(place: int | str) -> int | str:
    if isinstance(place, int):
        return 10 - place
    if place in RING_INDEX:
        return RING[(RING_INDEX[place] + 8) % 16]
    return BRANCH_ORDER[(BRANCH_ORDER.index(place) + 6) % 12]


def shi_jing(n: int, dun: str, trace: Trace) -> dict[str, Any]:
    """K14: the 十精, from the count of the scale (elapsed, known at least mod 360)."""
    places = {name: course[n % len(course)] for name, course in TABLE["shi_jing"].items()}
    yang = dun == "yang_dun"
    if not yang:
        places = {name: _opposite(place) for name, place in places.items()}
    return trace.step(
        "K14.1" if yang else "K14.2",
        "each spirit = its course at (count mod course length)"
        + ("" if yang else ", then the place opposite"),
        {"count_mod_360": n % 360, "dun": dun},
        {"shi_jing": places},
    )

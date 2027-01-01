"""Ming Fa adapter, 命法 (specs/adapters/ming_fa.md M1-M7): a birth chart cast on the day 局. No dates, no astronomy."""

from typing import Any

from . import kernel
from .kernel import BRANCH_ORDER, RING_INDEX
from .tables import MING_FA as T
from .tables import SPIRITS
from .trace import Trace

COPY, PRINT = "SRC-TZ-MS-CNTS", "SRC-TSJC-698"
PALACES = T["gong_wei_order"]
LINES = [row["lines"] for row in T["gua"]]
BRANCH_OF_POSITION = dict(zip("子丑寅卯辰巳午未申酉戌亥", BRANCH_ORDER, strict=True))
GENERALS = ("zhu_da_jiang", "zhu_can_jiang", "ke_da_jiang", "ke_can_jiang")


def _at(index: int) -> str:
    return BRANCH_ORDER[index % 12]


def _element_of_change(stem: int) -> dict[str, Any]:
    """化氣: what a stem turns into with its partner five stems away."""
    return T["elements"][T["stem_hua"][stem % 5]]


def _pillar_number(pillar: int) -> int:
    """生成數 of one pillar: stem, branch and 納音."""
    return sum(
        T["elements"][e]["he"]
        for e in (T["stem_element"][pillar % 10], T["branch_element"][pillar % 12], T["na_yin"][pillar // 2])
    )


def _line(gua: int, branch: int) -> int | None:
    """M6.2: the line (1-6 from the bottom) a branch picks out; None when 卦 has no line of its kind."""
    kind = "1" if branch % 2 == 0 else "0"
    lines = [i + 1 for i, line in enumerate(LINES[gua - 1]) if line == kind]
    if kind == "0":
        lines.reverse()
    return lines[branch % len(lines)] if lines else None


def _change(gua: int, line: int) -> int:
    lines = list(LINES[gua - 1])
    lines[line - 1] = "0" if lines[line - 1] == "1" else "1"
    return LINES.index("".join(lines)) + 1


def _years(gua: int, line: int) -> list[tuple[int, int]]:
    """M6.3: (line, years) upward from the line in charge, 9 for 陽 and 6 for 陰."""
    return [(k, 9 if LINES[gua - 1][k - 1] == "1" else 6) for k in ((line - 1 + i) % 6 + 1 for i in range(6))]


def _stay(limit: dict[str, Any], age: int) -> tuple[int, int]:
    """Palaces passed and the year of the stay at an age, for a limit of `zhu_nian` years and then `hou_nian` each."""
    if age <= limit["zhu_nian"]:
        return 0, age
    moves, year = divmod(age - limit["zhu_nian"] - 1, limit["hou_nian"])
    return moves + 1, year + 1


def _where(limit: dict[str, Any], age: int) -> dict[str, Any]:
    moves, year = _stay(limit, age)
    step = 1 if limit["shun_ni"] == "shun" else -1
    return {"zhi": _at(BRANCH_ORDER.index(limit["qi_gong"]) + step * moves), "nian": year}


def _fly(start: dict[str, str], halt: str, age: int) -> str:
    """M4.2: one palace a year, three years in `halt`."""
    at, step = BRANCH_ORDER.index(start["qi_gong"]), 1 if start["shun_ni"] == "shun" else -1
    left = age
    while (left := left - (3 if _at(at) == halt else 1)) > 0:
        at += step
    return _at(at)


def _stars(facts: dict[str, Any], board: dict[str, Any], method: dict[str, Any], trace: Trace, source: str) -> dict[str, str]:
    """M3.1-M3.3: the branch each of the sixteen stars is counted to."""
    tian, di, ren = facts["tian_shu"], facts["di_shu"], facts["ren_shu"]
    of = {"wu_fu": tian, "jun_ji": tian, "chen_ji": di, "min_ji": ren}
    stars = trace.step(
        "M3.1",
        "branch = start + floor((number - 1) / days), forward; wu_fu and jun_ji read tian_shu, chen_ji di_shu, min_ji ren_shu",
        {"tian_shu": tian, "di_shu": di, "ren_shu": ren},
        {k: _at(BRANCH_ORDER.index(T["course_start"][k]) + (n - 1) // T["course_days"][k]) for k, n in of.items()},
        source=source,
    )
    step = ((tian - 1) % 36) // 3
    stars |= trace.step(
        "M3.2",
        "si_shen, tian_yi, di_yi, zhi_fu = floor(((tian_shu - 1) mod 36) / 3) stations forward from 1, 6, 9, 5",
        {"tian_shu": tian},
        {k: method["stations"][(first - 1 + step) % 12] for k, first in T["stations_start"].items()},
        {"steps": step},
        source,
    )

    def of_position(spirit: str) -> str:
        return method["corner"].get(spirit) or BRANCH_OF_POSITION[SPIRITS[RING_INDEX[spirit]]["position"]]

    palace = T["palace_branch"]
    out = {
        "xiao_you": palace[board["taiyi_palace"]],
        "tianmu": of_position(board["tianmu"]),
        "jishen": board["jishen"],
        "shiji": of_position(board["shiji"]),
    }
    for side in ("zhu", "ke"):
        grand, deputy = board[side + "_da_jiang"], board[side + "_can_jiang"]
        centre = method["centre_" + side]
        if grand == 5:
            at = centre[board[side + "_suan"]]
            out[side + "_da_jiang"] = at
            out[side + "_can_jiang"] = _at(BRANCH_ORDER.index(at) + 6) if method["deputy_opposite"] else at
        else:
            out[side + "_da_jiang"], out[side + "_can_jiang"] = palace[grand], palace[deputy]
    return stars | trace.step(
        "M3.3",
        "Tai-Yi, the two eyes, jishen and the four generals of the 局, each on the branch its palace or position lodges in; "
        "a count ending in 5 sends the generals to an earth branch",
        {k: board[k] for k in ("taiyi_palace", "tianmu", "jishen", "shiji", "zhu_suan", "ke_suan", *GENERALS)},
        out,
        source=source,
    )


def derive(facts: dict[str, Any], sex: str, method_id: str, age: int | None, trace: Trace) -> dict[str, Any]:
    """Every ChartState field except chart_id, lineage_profile, boundary_params, scale."""
    pillars = {k: facts[k] for k in ("year_sexagenary_index", "month_sexagenary_index", "day_sexagenary_index", "hour_sexagenary_index")}
    year, month, day, hour = pillars.values()
    y, m, d, h = (p % 12 for p in (year, month, day, hour))
    disc = method_id == "xing_pan"
    method = T["methods"][method_id]
    source = PRINT if disc else COPY
    male = sex == "nan"

    ming: dict[str, Any] = {"xing_bie": sex}
    ming |= trace.step(
        "M1.1",
        "the four pillars as the Port gives them; check that hour = (12 * day + branch) mod 60",
        pillars,
        {"nian_gan_zhi": year, "yue_gan_zhi": month, "ri_gan_zhi": day, "shi_gan_zhi": hour},
        source=source,
    )
    count = facts["day_count_720"]
    numbers = trace.step(
        "M1.2",
        "tian_shu = day_count_720 + 1; di_shu = ((tian_shu - 1) mod 72) + 1 = ju; ren_shu = ((tian_shu - 1) mod 12) + 1",
        {"day_count_720": count},
        {"tian_shu": count + 1, "di_shu": count % 72 + 1, "ren_shu": count % 12 + 1},
        source=source,
    )
    ming |= numbers
    ju = numbers["di_shu"]
    trace.step("M1.3", "ju = di_shu; dun = yang_dun for every birth chart", {"di_shu": ju}, {"ju": ju, "dun": "yang_dun"}, source=source)

    ruler = day if disc else year
    forward = (ruler % 2 == 0) == male
    ming |= trace.step(
        "M2.1",
        "shun_ni = shun for 陽男 and 陰女, ni for 陰男 and 陽女; 陰陽 from the day's stem (xing_pan) or the year's stem (ming_shu)",
        {"xing_bie": sex, "day_sexagenary_index": day} if disc else {"xing_bie": sex, "year_sexagenary_index": year},
        {"shun_ni": "shun" if forward else "ni"},
        source=source,
    )
    way = 1 if forward else -1
    if disc:
        own, body, run = m + way * (h - y), d - way * (h - m), 1
        rule = (
            "ming_gong = month branch + way * (hour - year); shen_gong = day branch - way * (hour - month); "
            "the twelve palaces run forward from ming_gong"
        )
    else:
        own, body, run = y + way * (h - m), y + way * (d - m), way
        rule = (
            "ming_gong = year branch + way * (hour - month); shen_gong = year branch + way * (day - month); "
            "the twelve palaces run the same way from ming_gong"
        )
    gong_wei = {p: _at(own + run * i) for i, p in enumerate(PALACES)}
    ming |= trace.step("M2.2", rule, pillars | {"shun_ni": ming["shun_ni"]}, {"gong_wei": gong_wei, "shen_gong": _at(body)}, source=source)
    palace_at = {branch: p for p, branch in gong_wei.items()}

    board = kernel.board(ju, "yang_dun", trace)
    board.update(kernel.count_length(board, trace))

    on = _stars(numbers, board, method, trace, source)
    ground = {b: b for b in BRANCH_ORDER}
    if disc:
        ground = {_at(m + h - p): _at(p) for p in range(12)}
        ming |= trace.step(
            "M2.3",
            "tian_pan at ground branch p = month branch + hour branch - p, whatever the sex",
            {"month_sexagenary_index": month, "hour_sexagenary_index": hour},
            {"tian_pan": {_at(p): _at(m + h - p) for p in range(12)}},
            source=source,
        )
    ming |= trace.step(
        "M3.4",
        "di_pan = the ground branch under which tian_pan shows the star's branch (xing_pan), or the same branch (ming_shu); "
        "gong = the palace standing there",
        {"stars": on},
        {"xing": {k: {"zhi": b, "di_pan": ground[b], "gong": palace_at[ground[b]]} for k, b in on.items()}},
        source=source,
    )

    ming |= trace.step(
        "M4.1",
        "lu_zhu by the day's stem: 甲己 jun_ji, 乙庚 zhu_da_jiang, 丙辛 ke_da_jiang, 丁壬 xiao_you, 戊癸 shiji",
        {"day_sexagenary_index": day},
        {"lu_zhu": T["lu_zhu"][day % 5]},
        source=COPY,
    )
    if disc:
        birth = lambda p: T["elements"][T["stem_element"][p % 10]]["chang_sheng"]  # noqa: E731
        ming |= trace.step(
            "M4.2",
            "fei_lu starts at 長生 of the year's stem and follows shun_ni; fei_ma at 長生 of the hour's stem, the other way",
            {"year_sexagenary_index": year, "hour_sexagenary_index": hour, "shun_ni": ming["shun_ni"]},
            {
                "fei_lu": {"qi_gong": birth(year), "shun_ni": "shun" if forward else "ni"},
                "fei_ma": {"qi_gong": birth(hour), "shun_ni": "ni" if forward else "shun"},
            },
            source=source,
        )
        ming |= trace.step(
            "M4.3", "hei_fu by the hour's stem", {"hour_sexagenary_index": hour}, {"hei_fu": T["hei_fu"][hour % 10]}, source=source
        )

    def limit(element: dict[str, Any], later: int, runs_forward: bool) -> dict[str, Any]:
        return {
            "qi_gong": element["chang_sheng"],
            "zhu_nian": element["sheng"],
            "hou_nian": later,
            "shun_ni": "shun" if runs_forward else "ni",
        }

    limits: dict[str, Any] = trace.step(
        "M5.1",
        "yang_jiu starts at 長生 of what the day's stem changes into, for its 生數 of years, then 10 years a palace; 男順女逆",
        {"day_sexagenary_index": day, "xing_bie": sex},
        {"yang_jiu": limit(_element_of_change(day % 10), 10, male)},
        source=COPY,
    )
    total = _pillar_number(day) + _pillar_number(hour) + 55
    back = (total - 1) % 60
    breath = (day - back) % 60
    ming |= trace.step(
        "M5.2",
        "shou_qi = the day's pillar counted back, itself first, by (number(day) + number(hour) + 55) mod 60",
        {"day_sexagenary_index": day, "hour_sexagenary_index": hour},
        {"shou_qi": breath},
        {"number": total, "steps_back": back},
        COPY,
    )
    change = _element_of_change(breath % 10)
    limits |= trace.step(
        "M5.3",
        "bai_liu as yang_jiu, from the stem of shou_qi; bai_liu_xiao the same start and first stay, then one year a palace, 男逆女順",
        {"shou_qi": breath, "xing_bie": sex},
        {"bai_liu": limit(change, 10, male), "bai_liu_xiao": limit(change, 1, not male)},
        source=COPY,
    )
    if disc:
        partner = BRANCH_ORDER.index(kernel.he_branch(h))
        first = next(i for i, (b, _) in enumerate(T["da_you_zhen"]) if b == _at(partner))
        grand = T["da_you_zhen"][first:] + T["da_you_zhen"][:first]
        limits |= trace.step(
            "M5.4",
            "da_yun: 5 years in the month's branch, then 10 years a palace, by shun_ni; "
            "da_you_zhen: the fixed course of twelve stays, from the branch 六合 with the hour",
            {"month_sexagenary_index": month, "hour_sexagenary_index": hour, "shun_ni": ming["shun_ni"]},
            {
                "da_yun": {"qi_gong": _at(m), "zhu_nian": 5, "hou_nian": 10, "shun_ni": ming["shun_ni"]},
                "da_you_zhen": [{"zhi": b, "nian": n} for b, n in grand],
            },
            source=source,
        )
        limits |= trace.step(
            "M5.5",
            "xian_yuan: one year a palace from ming_gong, 男順女逆; zhen_yun: from 長生 of what the year's stem changes into, "
            "its 生數 of years and then one a palace, forward; xiao_yun: 男 from 丙寅 forward, 女 from 壬申 back, one a year",
            {"year_sexagenary_index": year, "xing_bie": sex, "ming_gong": gong_wei["ming_gong"]},
            {
                "xian_yuan": {"qi_gong": gong_wei["ming_gong"], "zhu_nian": 1, "hou_nian": 1, "shun_ni": "shun" if male else "ni"},
                "zhen_yun": limit(_element_of_change(year % 10), 1, True),
                "xiao_yun": {"gan_zhi": 2 if male else 8, "shun_ni": "shun" if male else "ni"},
            },
            source=source,
        )
    ming["xian"] = limits

    total = sum(_pillar_number(p) for p in (year, month, day, hour)) + 55
    gua = (total - 1) % 64 + 1
    line = _line(gua, breath % 12)
    later = None if line is None else {"gua": _change(gua, line), "yao": line}
    ming |= trace.step(
        "M6.1",
        "chu_shen_gua: 卦 number (sum of the four pillars' numbers + 55) mod 64; its 直事爻 from the branch of shou_qi, "
        "counting 子 as the first line of the branch's own kind, 陽 from the bottom and 陰 from the top; "
        "li_ye_gua: the same 卦 with that line changed",
        pillars | {"shou_qi": breath},
        {"chu_shen_gua": {"gua": gua, "yao": line}, "li_ye_gua": later},
        {"number": total},
        COPY,
    )

    if age is not None:
        ming["liu_nian"] = _year_of_life(ming, limits, year, age, disc, trace)
    return {"ju": ju, "dun": "yang_dun", "board": board, "ming": ming}


def _year_of_life(ming: dict[str, Any], limits: dict[str, Any], year: int, age: int, disc: bool, trace: Trace) -> dict[str, Any]:
    """M7: where the limits and 卦 stand in one year of life, counted from 1 at birth."""
    out: dict[str, Any] = {"sui": age}
    courses = ["yang_jiu", "bai_liu", "bai_liu_xiao"] + (["da_yun", "xian_yuan", "zhen_yun"] if disc else [])
    out |= trace.step(
        "M7.1",
        "each limit after `sui` years; san_xian = chu to 25, zhong to 50, mo to 75; the year's pillar = birth year + sui - 1",
        {"sui": age, "year_sexagenary_index": year},
        {
            "nian_gan_zhi": (year + age - 1) % 60,
            "san_xian": "chu" if age <= 25 else "zhong" if age <= 50 else "mo" if age <= 75 else None,
            **{k: _where(limits[k], age) for k in courses},
        },
        source=COPY,
    )
    if disc:
        left = (age - 1) % 85
        for stay in limits["da_you_zhen"]:
            if left < stay["nian"]:
                break
            left -= stay["nian"]
        small = limits["xiao_yun"]
        out |= trace.step(
            "M7.2",
            "da_you_zhen by its course of 85 years; xiao_yun one pillar a year; fei_lu and fei_ma one palace a year, "
            "but three years in guan_lu (fei_lu) and in ji_e (fei_ma)",
            {"sui": age},
            {
                "da_you_zhen": {"zhi": stay["zhi"], "nian": left + 1},
                "xiao_yun": (small["gan_zhi"] + (age - 1) * (1 if small["shun_ni"] == "shun" else -1)) % 60,
                "fei_lu": _fly(ming["fei_lu"], ming["gong_wei"]["guan_lu"], age),
                "fei_ma": _fly(ming["fei_ma"], ming["gong_wei"]["ji_e"], age),
            },
            source=PRINT,
        )

    gua = (ming["chu_shen_gua"]["gua"] + age - 1) % 64 + 1
    branch = BRANCH_ORDER.index(out["bai_liu"]["zhi"])
    standing = None
    if ming["li_ye_gua"] is not None:
        left = age
        for part in ("chu_shen_gua", "li_ye_gua"):
            for line, years in _years(ming[part]["gua"], ming[part]["yao"]):
                if standing is None and left <= years:
                    standing = {"gua": ming[part]["gua"], "yao": line, "nian": left}
                left -= years
    return out | trace.step(
        "M7.3",
        "liu_nian_gua = (chu_shen_gua + sui) mod 64, its line from the branch of bai_liu; yue_gua = liu_nian_gua + 2 + month, 正月 first; "
        "gua_xian: 9 years a 陽 line and 6 a 陰 line, upward from 直事爻 through chu_shen_gua, then li_ye_gua",
        {"sui": age, "chu_shen_gua": ming["chu_shen_gua"], "li_ye_gua": ming["li_ye_gua"], "bai_liu": out["bai_liu"]},
        {
            "liu_nian_gua": {"gua": gua, "yao": _line(gua, branch)},
            "yue_gua": [(gua + 1 + k) % 64 + 1 for k in range(1, 13)],
            "gua_xian": standing,
        },
        source=COPY,
    )

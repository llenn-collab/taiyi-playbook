"""Month (月計) and day (日計) charts, and the 統宗 fields restored in RUN-0019."""

from datetime import date, datetime, timedelta

import pytest

from conftest import annual, assert_trace_accounts_for_state, hourly
from taiyi import daily_request, hourly_request, kernel, monthly_request, port
from taiyi.chart import cast
from taiyi.tables import CYCLES, SPIRITS
from taiyi.trace import Trace

BRANCHES = CYCLES["branch_order"]
PAIRS = [{"zi", "chou"}, {"yin_branch", "hai"}, {"mao", "xu"}, {"chen", "you"}, {"si", "shen"}, {"wu_branch", "wei"}]


def month(year, index, **changes):
    facts = {
        "sui_year_astronomical": year,
        "month_index": index,
        "month_sexagenary_index": (12 * (year - 4) + index) % 60,
    }
    return {
        "lineage_profile": "tongzong_dade",
        "boundary_params": {"month_rollover": "named_month"},
        "inputs": {"scale": "yue_jia", "calendrical_port": facts | changes},
    }


def day(count, dun="yang_only", half=None, profile="tongzong_dade"):
    facts = {"day_count_720": count, "day_sexagenary_index": count % 60}
    if half:
        facts["solar_half"] = half
    return {
        "lineage_profile": profile,
        "boundary_params": {"day_rollover": "named_day", "day_dun": dun},
        "inputs": {"scale": "ri_jia", "calendrical_port": facts},
    }


def at(text):
    return datetime.fromisoformat(text)


def facts(request):
    return request["inputs"]["calendrical_port"]


def every_board(profile="tongzong_dade"):
    for half in ("yang", "yin"):
        for n in range(72):
            yield cast(hourly(n, half, profile)).state["board"]


# --- counts -------------------------------------------------------------------------------


def test_month_count_is_continuous():
    """INV-22: months step by one, 360 months (30 歲) close the cycle, 甲子 years open on 甲子."""
    previous = None
    for year in range(1984, 2016):
        for index in range(12):
            s = cast(month(year, index)).state
            assert s["ji_yue_360"] == (previous + 1) % 360 if previous is not None else True
            assert s["ju"] == s["ji_yue_360"] % 72 + 1
            previous = s["ji_yue_360"]
    assert cast(month(1984, 0)).state["yue_gan_zhi"] == 0
    assert cast(month(1984, 5)).state["board"] == cast(month(2014, 5)).state["board"]


def test_day_count_matches_the_pillar():
    """INV-23: the count and the day pillar agree, and 局 1 of 甲子元 is a 甲子 day."""
    for count in range(720):
        s = cast(day(count)).state
        assert s["ri_gan_zhi"] == count % 60
        assert s["ju"] == count % 72 + 1
    assert cast(day(0)).state["ri_gan_zhi"] == 0


def test_day_epoch_from_the_tongzong_solstice_rule():
    """R0.3: 統宗's 積日 of every 天正冬至 from 1280 to 1320 lands on the Port's own count."""
    for year in range(1280, 1321):
        elapsed = 10153916 + year
        ji_ri = (383504625 * elapsed + 37594610) // 1050000
        solstice = date(year - 1, 12, 14) + timedelta(days=8)  # Julian 12-14 ~ Gregorian 12-22
        near = [solstice + timedelta(days=k) for k in range(-3, 4)]
        counts = {(d.toordinal() + 1721425 + 649) % 720 for d in near}
        assert (ji_ri - 1) % 720 in counts, year


@pytest.mark.parametrize("year,anchor", [(1444, 5453450), (1504, 1398950), (1564, 4544450)])
def test_day_epoch_against_the_manuscript_anchors(year, anchor):
    """SRC-TZ-MS-CNTS p. 47-48 gives the 日計準 of three 甲子 years in days x 10,000; with the year's
    365.2425 added, each is 統宗's 積日 mod 360. Mod 720 the two differ by 360 (GAP-019)."""
    manuscript = (anchor + 3652425) / 10000
    tongzong = (3835046.25 * (10153916 + year) + 375946.10) / 10500
    assert abs((manuscript - tongzong + 180) % 360 - 180) < 0.05
    assert abs((manuscript - tongzong) % 720 - 360) < 0.05


@pytest.mark.parametrize(
    "jdn,total,ju",
    [
        (1905331, 707501061, 45),  # 504-07-06, 梁天監三年六月八日, 金鏡 卷一
        (2294476, 418566, 30),  # 1569-12-07, 隆慶三年十月二十九日, manuscript pp. 9-10
        (2352917, 477007, 7),  # 1729-12-19, 雍正七年十月晦, manuscript p. 57
    ],
)
def test_dated_days_share_the_jinjing_count(jdn, total, ju):
    """R0.5: three printed day totals, twelve centuries apart, are one count mod 360."""
    count = (jdn + port.DAY_COUNT_OF_JDN["jinjing_kaiyuan"]) % 360
    assert count == (total - 1) % 360
    assert count % 72 + 1 == ju


def test_jinjing_count_from_its_own_constants():
    """R0.5: 金鏡's months (8,126 in 657 years, 1,447/49 days each) make the 天正朔 of 424 day 0 of a 360-day
    round, and put the day it dates in 504 (the 8th of the 6th month) seven months and a week after that year's."""

    def first_day(year):
        months = (1936556 + year) * 8126 // 657
        return months * 1447 // 49

    assert first_day(424) % 360 == 0
    assert 707501061 - first_day(504) in range(214, 218)


def test_the_two_books_count_days_apart():
    """ADR-0014: 統宗's count runs 240 days ahead of 金鏡's mod 360, so the 局 always differs and the pillar never."""
    for n in range(0, 720, 7):
        when = at("2026-01-01T12:00+08:00") + timedelta(days=n)
        jinjing, tongzong = (cast(daily_request(when, p)).state for p in ("jinjing_kaiyuan", "tongzong_dade"))
        assert (tongzong["ji_ri_360"] - jinjing["ji_ri_360"]) % 360 == 240
        assert (tongzong["ju"] - jinjing["ju"]) % 72 == 24
        assert tongzong["ri_gan_zhi"] == jinjing["ri_gan_zhi"]


def test_jinjing_day_holds_only_what_the_book_states():
    """R4.3: no day gate under 金鏡; for the same count the two profiles draw the same board."""
    for count in range(0, 720, 11):
        jinjing = cast(day(count, profile="jinjing_kaiyuan")).state
        tongzong = cast(day(count)).state
        assert not {"ba_men_ri", "zhi_ti", "shi_jing"} & set(jinjing)
        assert all(tongzong["board"][k] == v for k, v in jinjing["board"].items() if k != "flags")
        assert jinjing["heshen"] == tongzong["heshen"]


# --- restored rules -----------------------------------------------------------------------


def test_count_classes():
    """INV-12 and K9.3 / K9.4 over every count the 144 局 produce."""
    he = {12, 14, 16, 18, 21, 23, 27, 29, 32, 34, 36, 38}
    seen = set()
    for b in every_board("jinjing_kaiyuan"):
        for side in ("zhu", "ke"):
            c = b[f"{side}_suan"]
            seen.add(c)
            assert b[f"{side}_suan_he"] is (c in he), c
            assert (b[f"{side}_suan_class"] == "men_du") is (c % 10 == 5), c
            tokens = b[f"{side}_suan_san_cai"]
            assert ("wu_tian" in tokens) is (c < 10), c
            assert ("wu_di" in tokens) is (c % 10 in (1, 2, 3, 4)), c
            assert ("wu_ren" in tokens) is (c % 10 == 0), c
            assert ("san_cai_ju" in tokens) is (c > 9 and c % 10 > 5), c
            yang = b["taiyi_palace"] in (3, 4, 8, 9)
            assert b[f"{side}_suan_he_gong"] is (yang != bool(c % 2)), c
    assert len(seen) > 30


def test_ding_suan():
    """INV-14: 定計目 stands from 文昌 as the branch stands from its 合神, on all four scales."""
    ring = [row["spirit"] for row in SPIRITS]
    place = CYCLES["branch_ring_index"]
    for req, branch in (
        (annual(2027, "tongzong_dade"), 2023 % 12),
        (month(2027, 2), 2),
        (day(171), 171 % 12),
        (hourly(29, "yin", "tongzong_dade"), 29 % 12),
    ):
        s = cast(req).state
        own, partner = BRANCHES[branch], s["heshen"]
        assert {own, partner} in PAIRS
        want = (ring.index(s["board"]["tianmu"]) + place[own] - place[partner]) % 16
        assert s["board"]["ding_ji_mu"] == ring[want]


@pytest.mark.parametrize(
    "host, guest, want",
    [
        (31, 28, ("chang", "chang", "zhu")),  # 貞觀四年 630: 主算三十一 … 客算得二十八 … 其年算長利以深入 (卷五 n14)
        (11, 10, ("chang", "duan", "zhu")),  # 十一以上為長, 十一以下為短
        (1, 15, ("duan", "chang", "ke")),
        (7, 7, ("duan", "duan", None)),
    ],
)
def test_long_short_and_more(host, guest, want):
    """K9.5, 統宗 卷五 n13-n16."""
    got = kernel.count_length({"zhu_suan": host, "ke_suan": guest}, Trace())
    assert tuple(got.values()) == want


@pytest.mark.parametrize(
    "year, side, label",
    [(385, "zhu", "chang"), (385, "ke", "duan"), (912, "zhu", "duan")],  # 主筭得三十，筭長; 客算得單四，算得短; 主算得單二 … 短
)
def test_long_short_of_the_dated_years(year, side, label):
    """卷四, 釋提挾 and 釋執提 (sources/transcriptions/tongzong_shidianguji_excerpts.md)."""
    assert cast(annual(year, "tongzong_dade")).state["board"][side + "_suan_chang_duan"] == label


def test_long_short_on_the_printed_charts():
    """The worked charts of 630 (卷五 n14) and of 局13 and 局16 (卷十七) call their counts 長."""
    assert cast(annual(630, "tongzong_dade")).state["board"]["zhu_suan_chang_duan"] == "chang"
    for count, side in ((12, "ke"), (15, "ke")):  # 客算十九長和, 客算三十三長和
        board = cast(day(count)).state["board"]
        assert board[side + "_suan_chang_duan"] == "chang"
        assert board[side + "_suan"] in (19, 33)


@pytest.mark.parametrize("date, ju", [("1999-12-22", 21), ("2000-03-23", 41), ("2004-06-01", 60)])
def test_modern_day_count(date, ju):
    """R0.6. 2004-06-01 is the worked day of the tutorial copied at china95.net; the others are the formula worked by hand."""
    when = at(date + "T12:00+08:00")
    request = daily_request(when, day_count="modern_29277")
    state = cast(request).state
    assert state["ju"] == ju
    assert state["ri_gan_zhi"] == cast(daily_request(when)).state["ri_gan_zhi"]
    assert not {"ba_men_ri", "zhi_ti"} & set(state)
    assert "day_count" not in daily_request(when)["boundary_params"]


def test_modern_day_count_follows_its_formula():
    """(29277 + year) * 365.2425 days to the winter solstice that opens the year: within two days of the count used, always."""
    for year in range(1901, 2101):
        solstice = port._dong_zhi(year - 1).Utc() + timedelta(hours=8)
        ours = facts(daily_request(at(f"{solstice:%Y-%m-%d}T12:00+08:00"), day_count="modern_29277"))["day_count_720"]
        assert ((29277 + year - 1) * 365.2425 - ours + 180) % 360 - 180 == pytest.approx(0, abs=2), year


def test_modern_day_count_needs_tongzong():
    with pytest.raises(ValueError, match="day_count"):
        cast(daily_request(at("2027-01-01T12:00+08:00"), "jinjing_kaiyuan", day_count="modern_29277"))


def test_gate_verdicts():
    """INV-21: 中五 has no gates, and a 大將 standing on Tai-Yi can never have them clear."""
    for b in every_board():
        for side in ("zhu", "ke"):
            if b[f"{side}_da_jiang"] in (5, b["taiyi_palace"]):
                assert b[f"{side}_men_ju"] is False
        for actor in b["jiang_fa"]:
            assert b[actor] != 5
            assert all(t.startswith("guan_") for t in b["flags"][actor])


def test_hourly_heshen_by_profile():
    """S6.1 pairs the day branch, S6.2 the double-hour's own branch."""
    assert cast(hourly(26, "yang", "jinjing_kaiyuan")).state["heshen"] == "hai"  # 丙寅 day
    assert cast(hourly(25, "yang", "tongzong_dade")).state["heshen"] == "zi"  # 丑 hour


def test_traces_account_for_state():
    for req in (
        month(2027, 1),
        day(400),
        day(400, profile="jinjing_kaiyuan"),
        day(400, "ping_qi", "after_xia_zhi"),
        hourly(40, "yin", "tongzong_dade"),
        annual(2027, "tongzong_dade"),
    ):
        assert_trace_accounts_for_state(cast(req))


# --- calendar -----------------------------------------------------------------------------


@pytest.mark.parametrize(
    "text,sui,index",
    [
        ("2026-02-16", 2026, 1),  # 臘月, the eve of 丙午 new year
        ("2026-02-17", 2026, 2),  # 正月初一
        ("2023-03-21", 2023, 3),  # 二月三十
        ("2023-03-22", 2023, 3),  # 閏二月初一
        ("2023-04-20", 2023, 4),  # 三月初一
        ("2025-07-25", 2025, 7),  # 閏六月初一
        ("2025-08-23", 2025, 8),  # 七月初一
        ("2033-12-21", 2034, 0),  # 十一月, holding 冬至
        ("2033-12-22", 2034, 0),  # 閏十一月初一
        ("2034-01-20", 2034, 1),  # 十二月初一
        ("2034-02-19", 2034, 2),  # 正月初一
    ],
)
def test_lunar_months(text, sui, index):
    got = facts(monthly_request(at(text + "T12:00+08:00")))
    assert (got["sui_year_astronomical"], got["month_index"]) == (sui, index)


@pytest.mark.parametrize(
    "text,sui,index",
    [
        ("2026-02-03T12:00+08:00", 2026, 1),
        ("2026-02-05T12:00+08:00", 2026, 2),
        ("2026-12-06T12:00+08:00", 2026, 11),
        ("2026-12-08T12:00+08:00", 2027, 0),
        ("2027-01-01T12:00+08:00", 2027, 0),
        ("2027-01-06T12:00+08:00", 2027, 1),
    ],
)
def test_solar_months(text, sui, index):
    got = facts(monthly_request(at(text), "jie_qi"))
    assert (got["sui_year_astronomical"], got["month_index"]) == (sui, index)


def test_day_pillars_and_rollover():
    assert facts(daily_request(at("2000-01-01T12:00+08:00")))["day_sexagenary_index"] == 54  # 戊午
    late = at("2000-01-01T23:30+08:00")
    assert facts(daily_request(late))["day_sexagenary_index"] == 54
    assert facts(daily_request(late, day_rollover="zi_chu"))["day_sexagenary_index"] == 55
    assert facts(hourly_request(late))["day_sexagenary_index"] == 55


def test_day_dun_options():
    june, december = at("2026-08-01T12:00+08:00"), at("2026-12-25T12:00+08:00")
    for profile in ("jinjing_kaiyuan", "tongzong_dade"):
        assert cast(daily_request(june, profile)).state["dun"] == "yang_dun"
    assert cast(daily_request(june, "tongzong_dade", day_dun="ping_qi")).state["dun"] == "yin_dun"
    assert cast(daily_request(december, "tongzong_dade", day_dun="ping_qi")).state["dun"] == "yang_dun"
    with pytest.raises(ValueError, match="day_dun"):  # R2.3: 金鏡 has no 陰局 days
        cast(daily_request(june, "jinjing_kaiyuan", day_dun="ping_qi"))
    # 夏至 2026 falls at 16:25 on June 21 in China: the whole day takes the new half.
    halves = {facts(daily_request(at(f"2026-06-21T{h}:00+08:00"), day_dun="ding_qi"))["solar_half"] for h in ("00", "12", "23")}
    assert halves == {"after_xia_zhi"}


def test_solar_time():
    when = at("2026-02-11T13:10+08:00")  # Beijing in February: about 28 minutes behind the clock
    assert facts(hourly_request(when))["shi_branch_index"] == 7
    solar = hourly_request(when, longitude=116.4)
    assert facts(solar)["shi_branch_index"] == 6
    assert solar["boundary_params"]["time_basis"] == "local_apparent"
    assert "time_basis" not in hourly_request(when)["boundary_params"]
    assert cast(solar).state["chart_id"] != cast(hourly_request(when)).state["chart_id"]
    for bad in (181, -200.0, True, "116"):
        with pytest.raises(ValueError, match="longitude"):
            hourly_request(when, longitude=bad)


def test_requests_guard_the_scales():
    jinjing = month(2027, 1)
    jinjing["lineage_profile"] = "jinjing_kaiyuan"
    with pytest.raises(ValueError, match="tongzong_dade"):
        cast(jinjing)
    with pytest.raises(ValueError, match="month_sexagenary_index"):
        cast(month(2027, 1, month_sexagenary_index=0))
    with pytest.raises(ValueError, match="month_index"):
        cast(month(2027, 12))
    wrong = day(100)
    wrong["inputs"]["calendrical_port"]["day_sexagenary_index"] = 0
    with pytest.raises(ValueError, match="day_sexagenary_index"):
        cast(wrong)
    with pytest.raises(ValueError, match="solar_half"):
        cast(day(100, "ping_qi"))
    with pytest.raises(ValueError, match="unexpected key solar_half"):
        cast(day(100, "yang_only", "after_xia_zhi"))
    with pytest.raises(ValueError, match="month_rollover"):
        monthly_request(at("2027-01-01T12:00+08:00"), "named_month")
    with pytest.raises(ValueError, match="day_dun"):
        daily_request(at("2027-01-01T12:00+08:00"), day_dun="named")


@pytest.mark.parametrize("text", ["1900-01-01T00:00+08:00", "2100-12-31T23:59+08:00"])
def test_range_ends(text):
    when = at(text)
    for rollover in ("shuo", "jie_qi"):
        cast(monthly_request(when, rollover))
    cast(daily_request(when))
    for dun in ("yang_only", "ping_qi", "ding_qi"):
        cast(daily_request(when, "tongzong_dade", day_dun=dun))


# Every leap month of 1900-2100 as (lunar year, month repeated), from the sxtwl 2.0.7 calendar tables (an oracle,
# independent of the library the Port uses).
LEAP_MONTHS = {
    (1900, 8), (1903, 5), (1906, 4), (1909, 2), (1911, 6), (1914, 5), (1917, 2), (1919, 7),
    (1922, 5), (1925, 4), (1928, 2), (1930, 6), (1933, 5), (1936, 3), (1938, 7), (1941, 6),
    (1944, 4), (1947, 2), (1949, 7), (1952, 5), (1955, 3), (1957, 8), (1960, 6), (1963, 4),
    (1966, 3), (1968, 7), (1971, 5), (1974, 4), (1976, 8), (1979, 6), (1982, 4), (1984, 10),
    (1987, 6), (1990, 5), (1993, 3), (1995, 8), (1998, 5), (2001, 4), (2004, 2), (2006, 7),
    (2009, 5), (2012, 4), (2014, 9), (2017, 6), (2020, 4), (2023, 2), (2025, 6), (2028, 5),
    (2031, 3), (2033, 11), (2036, 6), (2039, 5), (2042, 2), (2044, 7), (2047, 5), (2050, 3),
    (2052, 8), (2055, 6), (2058, 4), (2061, 3), (2063, 7), (2066, 5), (2069, 4), (2071, 8),
    (2074, 6), (2077, 4), (2080, 3), (2082, 7), (2085, 5), (2088, 4), (2090, 8), (2093, 6),
    (2096, 4), (2099, 2),
}


def test_every_lunar_month_of_the_range():
    """Each 歲 holds months 0-11 in order, 29 or 30 days long, and repeats exactly the oracle's leap months."""
    leaps, previous = set(), None
    for sui in range(1900, 2102):
        months = port._sui_months(sui)
        indices = [index for _, index in months]
        assert sorted(set(indices)) == list(range(12)) and indices == sorted(indices), sui
        for start, index in months:
            if previous:
                assert (start - previous[0]).days in (29, 30), start
                if index == previous[1]:
                    leaps.add((sui - (index < 2), (index + 10) % 12 + 1))
            previous = (start, index)
    assert {(y, m) for y, m in leaps if 1900 <= y <= 2100} == LEAP_MONTHS


def test_every_solar_month_of_the_range():
    """The 20th of each civil month lies well inside its solar month: January in 丑 … December in 子."""
    for year in range(1900, 2101):
        for month in range(1, 13):
            got = facts(monthly_request(datetime.fromisoformat(f"{year}-{month:02}-20T12:00+08:00"), "jie_qi"))
            assert (got["sui_year_astronomical"], got["month_index"]) == (year + month // 12, month % 12)

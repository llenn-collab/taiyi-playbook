"""The spirits outside the 局 board (nian_jia N7, core_kernel K14). Expected values come from the books."""

from math import lcm

import pytest
from conftest import annual, assert_trace_accounts_for_state, hourly
from test_month_day import day, month

from taiyi import spirits
from taiyi.chart import cast
from taiyi.tables import CYCLES
from taiyi.trace import Trace

BRANCHES = CYCLES["branch_order"]
TEN = ("san_ji", "wu_fu", "da_you", "da_you_tian_mu", "xiao_you", "si_shen", "tian_yi", "di_yi", "zhi_fu")
STATION = dict(zip("一二三四五六七八九絳明玉", [1, 2, 3, 4, 5, 6, 7, 8, 9, "jiang_gong", "ming_tang", "yu_tang"]))  # noqa: B905

# 金鏡 卷五 四神三元五紀立成, Pages 899-903: one row per three years from 甲子; each cell group is
# 四神, 天乙, 地乙, 直符, each for 上元, 中元, 下元.
JINJING_TABLE = """一九五六二絳九五一五一九 二絳六七三明絳六二六二絳 三明七八四玉明七三七三明
四玉八九五一玉八四八四玉 五一九絳六二一九五九五一 六二絳明七三二絳六絳六二 七三明玉八四三明七明七三
八四玉一九五四玉八玉八四 九五一二絳六五一九一九五 絳六二三明七六二絳二一六 明七三四玉八七三明三二七
玉八四五一九八四玉四三八 一九五六二絳九五一五四九 二絳六七三明絳六二六五絳 三明七八四玉明七三七六明
四玉八九五一玉八四八七玉 五一九絳六二一九五九八一 六二絳明七三二絳六絳九二 七三明玉八四三明七明絳三
八四玉一九五四玉八玉明四""".split()


def spirits_of(year, profile="tongzong_dade"):
    return cast(annual(year, profile)).state


@pytest.mark.parametrize("profile", ["jinjing_kaiyuan", "tongzong_dade"])
def test_sixty_year_table(profile):
    """720 cells (60 years x 3 元 x 4 spirits). 金鏡 misprints 直符 中元 from 辛卯 to 癸亥: it runs on
    一 二 三 where its own rule, and 統宗's table, have 絳 明 玉 (APP-022)."""
    wrong = set()
    for cycle in range(3):
        for n in range(60):  # 1864 opens a 上元 of the 180-year round (E mod 180 = 0)
            s = spirits_of(1864 + 60 * cycle + n, profile)
            row = JINJING_TABLE[n // 3]
            for k, name in enumerate(("si_shen", "tian_yi", "di_yi", "zhi_fu")):
                if s[name] != STATION[row[3 * k + cycle]]:
                    wrong.add((name, cycle, n))
    assert wrong == {("zhi_fu", 1, n) for n in range(27, 60)}


def test_the_two_books_agree():
    """Their epochs differ by millions of years and 君基 starts on another branch, yet no year differs."""
    span = lcm(360, 225, 288, 36, 18)
    for year in range(-1000, -1000 + span):
        a, b = (spirits.annual(year, p, Trace()) for p in ("jinjing_kaiyuan", "tongzong_dade"))
        assert a == b, year


def test_xiao_you_is_the_board_palace():
    """統宗 卷七 and the manuscript: 小遊 is Tai-Yi under another name."""
    for year in range(1900, 2000):
        s = spirits_of(year)
        assert s["xiao_you"] == s["board"]["taiyi_palace"]


def test_first_years_of_a_stay():
    """Every dated 統宗 example says 入: the spirit was elsewhere the year before."""
    for year, name in ((714, "jun_ji"), (642, "chen_ji"), (627, "min_ji")):
        assert spirits_of(year)["san_ji"][name] != spirits_of(year - 1)["san_ji"][name]
    for year, name in ((624, "wu_fu"), (622, "tian_yi"), (934, "di_yi"), (907, "si_shen"), (930, "da_you"), (904, "xiao_you")):
        assert spirits_of(year)[name] != spirits_of(year - 1)[name], name
    assert spirits_of(743)["san_ji"]["jun_ji"] == "wu_branch" != spirits_of(744)["san_ji"]["jun_ji"]


def test_wu_fu_in_724():
    """金鏡 卷五: 今開元十二年甲子在遼東十一年也 (艮, eleventh year)."""
    chart = cast(annual(724))
    step = next(s for s in chart.trace["steps"] if s["rule_ref"] == "N7.2")
    assert (chart.state["wu_fu"], step["intermediates"]["year_of_stay"]) == ("gen", 11)
    assert step["provenance_ref"] == "SRC-JJ-WS"


def test_guest_gods():
    """統宗 卷十一, remainder 三: 太陰 in the centre and the other eight as the page lists them."""
    want = {
        "tai_yin": "zhong", "tian_yi": "qian", "tai_yi": "dui", "she_ti": "gen", "xuan_yuan": "li",
        "zhao_yao": "kan", "tian_fu": "kun", "qing_long": "zhen", "xian_chi": "xun",
    }  # fmt: skip
    hits = [y for y in range(1900, 1909) if spirits_of(y)["jiu_gong_gui_shen"]["tai_yin"] == "zhong"]
    assert len(hits) == 1
    assert spirits_of(hits[0])["jiu_gong_gui_shen"] == want
    # The remainder counts the year itself: (積年 + 1 + 盈差 3) mod 9 = 3.
    assert (hits[0] + 10153916 + 1 + 3) % 9 == 3


def test_guest_gods_against_the_song_record():
    """宋史 卷103: 自天聖己巳入曆，太一在一宮，歲進一位 … 周而復始 (洛書 order from 坎一)."""
    luoshu = ["kan", "kun", "zhen", "xun", "zhong", "qian", "dui", "gen", "li"]
    for k in range(36):
        assert spirits_of(1029 + k)["jiu_gong_gui_shen"]["tai_yi"] == luoshu[k % 9], k


def test_three_flags_meet_as_the_book_says():
    """統宗 卷十一: 三年有一二之合，九年有一三之會; 三合會於孟辰之歲; 青龍 goes with 太歲."""
    for year in range(1900, 1972):
        s = spirits_of(year)
        blue, black, red = (s["san_qi"][k] for k in ("qing_long_qi", "hei_qi", "chi_qi"))
        assert blue == BRANCHES[s["taisui"] % 12]
        meeting = len({blue, black, red})
        e = year + 10153916
        assert (meeting < 3) is (e % 3 == 2), year
        assert (meeting == 1) is (e % 9 == 2), year
        if meeting == 1:
            assert blue in ("yin_branch", "si", "shen", "hai")


def test_nine_stars():
    """統宗 卷六: 假令六丙年 求天蓬為直符 → 天蓬 on 八宮, 天內 九, 天衝 一 … 天英 七; 甲 years stay home."""
    years = [y for y in range(1800, 1980) if spirits_of(y)["jiu_xing"]["zhi_fu_xing"] == "tian_peng"]
    bing = next(y for y in years if (y - 4) % 10 == 2)
    assert list(spirits_of(bing)["jiu_xing"]["palaces"].values()) == [8, 9, 1, 2, 3, 4, 5, 6, 7]
    for y in range(1804, 1984, 10):
        assert list(spirits_of(y)["jiu_xing"]["palaces"].values()) == list(range(1, 10))


@pytest.mark.parametrize(
    "count,want",
    [
        # Body text, pp. 10-16: 隆慶三年十月二十九日己巳, 積日 418,566.
        (418566, {"tian_huang": "da_yi", "di_fu": "yang_de", "tian_zun": 6, "fei_niao": 3, "ba_feng": 4, "wu_feng": 5, "san_feng": 2}),
        # A reader's notes in the margin, pp. 1-7: 積年 3,275.
        (3275, {"tian_huang": "da_jiong", "di_fu": "da_wei", "tian_shi": "zi", "wu_xing": 7, "ba_feng": 9, "wu_feng": 6, "san_feng": 4}),
    ],
)  # fmt: skip
def test_ten_essences_against_the_manuscript(count, want):
    got = spirits.shi_jing(count - 1, "yang_dun", Trace())["shi_jing"]  # the manuscript counts 甲子 as 1
    assert {k: got[k] for k in want} == want


def test_ten_essences_under_yin():
    """The manuscript's own 陰局 courses for the six palace spirits; K14.2 gives them by opposition."""
    printed = {
        "tian_zun": [2, 4, 8, 6], "fei_niao": [9, 8, 7, 6, 5, 4, 3, 2, 1], "wu_xing": [9, 2, 7, 1, 3],
        "ba_feng": [8, 7, 6, 5, 4, 3, 2, 1, 9], "wu_feng": [9, 7, 5, 3, 1, 8, 6, 4, 2],
        "san_feng": [7, 3, 8, 4, 9, 5, 1, 6, 2],
    }  # fmt: skip
    for n in range(360):
        got = spirits.shi_jing(n, "yin_dun", Trace())["shi_jing"]
        assert {k: got[k] for k in printed} == {k: v[n % len(v)] for k, v in printed.items()}, n


def test_where_each_set_appears():
    only_tongzong = {"jiu_gong_gui_shen", "san_qi", "jiu_xing", "wen_chang_jiu_gong", "shi_jing"}
    assert set(TEN) | only_tongzong <= set(spirits_of(2027))
    assert set(TEN) <= set(spirits_of(2027, "jinjing_kaiyuan"))
    assert not only_tongzong & set(spirits_of(2027, "jinjing_kaiyuan"))
    for req in (month(2027, 1), day(400), hourly(40, "yin", "tongzong_dade")):
        state = cast(req).state
        assert "shi_jing" in state and not set(TEN) & set(state)
    assert "shi_jing" not in cast(hourly(40, "yin")).state


def test_traces_account_for_spirits():
    for req in (annual(2027, "tongzong_dade"), annual(2027), hourly(40, "yin", "tongzong_dade"), day(245)):
        assert_trace_accounts_for_state(cast(req))


# --- 陽九, 百六 and the nine 厄 (統宗 卷十) ---------------------------------------------------------


def test_disaster_limits_by_hand():
    """N7.9-N7.11 worked by hand for 2027: E = 10,155,943.

    陽九: 10,156,073 mod 4560 = 953 = 2 * 456 + 41. 百六: 10,157,993 mod 4320 = 1673 = 5 * 288 + 233.
    九厄: 953 = 106 + 374 + 473, so the 474th year of the third 曆.
    """
    state = cast(annual(2027, "tongzong_dade")).state
    assert state["yang_jiu_xian"] == {"xiao_xian": 3, "nian": 42}
    assert state["bai_liu_xian"] == {"xiao_xian": 6, "nian": 234}
    assert state["jiu_e"] == {"li": 3, "nian": 474, "li_nian": 480, "zai": "han", "zai_nian": 9}


def test_disaster_limits_close_their_rounds():
    rows = spirits.TABLE["e_hui"]
    assert rows["yang_jiu"]["xiao"] * 10 == rows["yang_jiu"]["da"] == 4560
    assert rows["bai_liu"]["xiao"] * 15 == rows["bai_liu"]["da"] == 4320  # 凡百六經十五小元之限
    assert sum(r[0] for r in rows["jiu_e"]) == 4560
    assert sum(r[0] + r[2] for r in rows["jiu_e"]) == 4617  # 總合一元起數四千六百一十七策


def test_disaster_limits_against_the_other_epoch():
    """金鏡's 上元甲寅 (13,331 at 724) gives the same years; so does kintaiyi 0.2.3 (year + 12607). An outside check."""
    for year in range(1900, 2101):
        state = cast(annual(year, "tongzong_dade")).state
        n = year + 12607 - 1
        assert state["yang_jiu_xian"]["nian"] == n % 4560 % 456 + 1
        assert state["bai_liu_xian"]["nian"] == n % 4320 % 288 + 1

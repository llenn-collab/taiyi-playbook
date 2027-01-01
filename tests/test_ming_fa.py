"""命法. Every figure below was typed from the named page before the code was run on it. No example is a living person's birth."""

from datetime import datetime

import pytest

from taiyi import birth_request, cast
from taiyi.ming_fa import LINES, _pillar_number

STEMS, BRANCHES = "甲乙丙丁戊己庚辛壬癸", "子丑寅卯辰巳午未申酉戌亥"
IDS = ["zi", "chou", "yin_branch", "mao", "chen", "si", "wu_branch", "wei", "shen", "you", "xu", "hai"]
ID = dict(zip(BRANCHES, IDS))  # noqa: B905
ZH = {v: k for k, v in ID.items()}
PALACES = ["ming_gong", "xiong_di", "qi_qie", "nan_nv", "cai_bo", "tian_zhai", "guan_lu", "nu_pu", "ji_e", "fu_de", "xiang_mao", "fu_mu"]
# 卷698, 七十二局十二神方位表: 游四天地飛昌, 主大 主小, 計 擊, 客大 客小
TABLE_ORDER = ["xiao_you", "si_shen", "tian_yi", "di_yi", "zhi_fu", "tianmu", "zhu_da_jiang", "zhu_can_jiang", "jishen", "shiji", "ke_da_jiang", "ke_can_jiang"]
TABLE = """
1 7 13 亥亥酉巳辰申申亥寅申寅巳
2 6 1 亥亥酉巳辰酉酉子丑戌亥寅
3 1 40 亥亥酉巳辰戌亥寅子亥卯午
4 25 17 午午申戌酉亥戌辰亥丑申亥
5 25 14 午午申戌酉亥戌辰戌寅卯午
6 25 10 午午申戌酉亥戌辰酉辰亥寅
7 8 25 寅寅子未申子子卯申巳戌辰
53 38 25 午酉未午戌申子卯戌亥戌辰
54 28 24 午酉未午戌申子卯酉子卯午
55 16 3 寅申丑寅未申酉子申寅寅巳
56 15 24 寅申丑寅未酉未丑未辰卯午
57 10 25 寅申丑寅未戌亥寅午巳戌辰
58 12 26 卯子亥卯丑亥午酉巳未酉子
59 12 19 卯子亥卯丑亥午酉辰申巳申
60 12 13 卯子亥卯丑亥午酉卯戌寅巳
61 33 34 酉巳午辰亥子寅巳寅亥卯午
62 26 25 酉巳午辰亥丑酉子丑寅戌辰
63 25 22 酉巳午辰亥寅戌辰子卯午酉
64 16 11 申戌寅酉午寅酉子亥巳亥寅
65 15 1 申戌寅酉午卯未丑戌未亥寅
66 12 24 申戌寅酉午辰午酉酉申卯午
67 25 2 子未卯申寅巳戌辰申戌午酉
68 17 8 子未卯申寅巳申亥未子子卯
69 16 32 子未卯申寅午酉子午寅午酉
70 30 4 巳丑辰子卯未寅巳巳卯卯午
"""
# The print drops a stroke from 三 in three counts (APP-029). 統宗's and 金鏡's own 陽局 tables have 38, 34 and 34, as the rule gives.
MISPRINTS = {(54, "zhu"): (28, 38), (56, "ke"): (24, 34), (66, "ke"): (24, 34)}


def gz(name):
    return next(i for i in range(60) if STEMS[i % 10] + BRANCHES[i % 12] == name)


def birth(pillars, sex="nan", method="xing_pan", count=None, sui=None):
    year, month, day, hour = map(gz, pillars.split())
    inputs = {
        "scale": "ming_fa",
        "xing_bie": sex,
        "calendrical_port": {
            "day_count_720": day if count is None else count,
            "year_sexagenary_index": year,
            "month_sexagenary_index": month,
            "day_sexagenary_index": day,
            "hour_sexagenary_index": hour,
        },
    }
    if sui is not None:
        inputs["sui"] = sui
    return {"lineage_profile": "tongzong_dade", "boundary_params": {"ming_method": method, "pillar_basis": "named"}, "inputs": inputs}


def ming(*args, **kwargs):
    return cast(birth(*args, **kwargs)).state["ming"]


@pytest.mark.parametrize("row", [r.split() for r in TABLE.split("\n") if r], ids=lambda r: r[0])
def test_star_table_of_the_print(row):
    """卷698: 25 of the 72 局 are legible on the page images reached; 12 stars and 2 counts each."""
    ju, host, guest, stars = int(row[0]), int(row[1]), int(row[2]), row[3]
    day = (ju - 1) % 60
    hour = 12 * day % 60
    pillars = " ".join(STEMS[i % 10] + BRANCHES[i % 12] for i in (0, 2, day, hour))
    state = cast(birth(pillars, count=ju - 1)).state
    assert state["ju"] == ju
    for side, printed in (("zhu", host), ("ke", guest)):
        was, want = MISPRINTS.get((ju, side), (printed, printed))
        assert (printed, state["board"][side + "_suan"]) == (was, want)
    assert "".join(ZH[state["ming"]["xing"][k]["zhi"]] for k in TABLE_ORDER) == stars


def test_worked_birth_of_the_print():
    """卷698: 戊辰年丁巳月辛未日庚寅時, 陰男; 天數 188, 局 44; the disc is drawn on the page."""
    state = cast(birth("戊辰 丁巳 辛未 庚寅", count=187)).state
    m = state["ming"]
    assert (m["tian_shu"], m["di_shu"], m["ren_shu"]) == (188, 44, 8)
    assert (state["ju"], state["board"]["zhu_suan"], state["board"]["ke_suan"]) == (44, 33, 14)
    assert "".join(ZH[m["gong_wei"][p]] for p in PALACES) == "未申酉戌亥子丑寅卯辰巳午"
    assert ZH[m["shen_gong"]] == "辰"
    assert "".join(ZH[m["tian_pan"][ID[b]]] for b in "寅丑子亥卯") == "巳午未申辰"  # 巳加寅, 午丑, 未子, 申亥 … 辰卯
    want = {"wu_fu": "申", "jun_ji": "辰", "chen_ji": "子", "min_ji": "巳", "xiao_you": "子", "si_shen": "寅", "ke_can_jiang": "午"}
    assert {k: ZH[m["xing"][k]["zhi"]] for k in want} == want
    assert m["fei_lu"] == {"qi_gong": "wu_branch", "shun_ni": "ni"}
    assert m["fei_ma"] == {"qi_gong": "si", "shun_ni": "shun"}
    assert m["hei_fu"] == "shen"


@pytest.mark.parametrize(
    "pillars, palaces, body",
    [
        ("甲子 丙寅 戊辰 庚申", "午未申酉戌亥子丑寅卯辰巳", "寅"),  # 陽男
        ("乙丑 戊寅 丙午 丙申", "未午巳辰卯寅丑子亥戌酉申", "酉"),  # 陰男: the day's stem is 陽, so the year decides
    ],
)
def test_worked_palaces_of_the_copy(pillars, palaces, body):
    """Copy pp. 23-24, 明命宮身宮所在術."""
    m = ming(pillars, method="ming_shu")
    assert "".join(ZH[m["gong_wei"][p]] for p in PALACES) == palaces
    assert ZH[m["shen_gong"]] == body


def test_worked_limits_of_the_copy():
    """Copy pp. 27-33: 甲戌年辛未月甲子日丙寅時, a man of thirty."""
    for method in ("ming_shu", "xing_pan"):
        m = ming("甲戌 辛未 甲子 丙寅", method=method, sui=30)
        now = m["liu_nian"]
        assert m["shou_qi"] == gz("庚午")
        assert m["xian"]["bai_liu"] == {"qi_gong": "si", "zhu_nian": 4, "hou_nian": 10, "shun_ni": "shun"}
        assert now["bai_liu"] == {"zhi": "shen", "nian": 6}  # 已行至於申上乃六年矣
        assert now["bai_liu_xiao"]["zhi"] == "mao"  # 三十歲百六小限在於卯
        assert m["chu_shen_gua"] == {"gua": 1, "yao": 1}  # 乾, 初九 直事
        assert m["li_ye_gua"] == {"gua": 44, "yao": 1}  # 姤
        assert now["gua_xian"] == {"gua": 1, "yao": 4, "nian": 3}  # 見在九四之爻已得三年
        assert now["liu_nian_gua"] == {"gua": 31, "yao": 5}  # 咸, 九五 直年
        assert now["yue_gua"][:2] == [34, 35]  # 正月大壯, 二月晉
        assert now["san_xian"] == "zhong"
    # 至五十四歲即滿此出身乾卦之限; 五十五歲行姤卦初六 … 六年; 六十一歲行姤之九二
    for age, want in ((54, (1, 6, 9)), (55, (44, 1, 1)), (60, (44, 1, 6)), (61, (44, 2, 1))):
        got = ming("甲戌 辛未 甲子 丙寅", sui=age)["liu_nian"]["gua_xian"]
        assert tuple(got.values()) == want


@pytest.mark.parametrize("age, zhi, nian", [(1, "午", 1), (5, "午", 5), (6, "未", 1), (15, "未", 10), (16, "申", 1)])
def test_yang_jiu_of_a_jia_day(age, zhi, nian):
    """Copy p. 27: 甲己化土, five years at 午; 六歲 to 未; after 十五歲 to 申."""
    got = ming("甲戌 辛未 甲子 丙寅", sui=age)["liu_nian"]["yang_jiu"]
    assert (ZH[got["zhi"]], got["nian"]) == (zhi, nian)


@pytest.mark.parametrize(
    "hour, course, ages",
    [
        ("子", "丑酉午亥寅巳子卯辰未申戌", (5, 11, 18, 25, 36, 40, 44, 57, 69, 75, 80, 85)),
        ("丑", "子卯辰未申戌丑酉午亥寅巳", (4, 17, 29, 35, 40, 45, 50, 56, 63, 70, 81, 85)),
        ("寅", "亥寅巳子卯辰未申戌丑酉午", (7, 18, 22, 26, 39, 51, 57, 62, 67, 72, 78, 85)),
        ("卯", "戌丑酉午亥寅巳子卯辰未申", (5, 10, 16, 23, 30, 41, 45, 49, 62, 74, 80, 85)),
    ],
)
def test_da_you_limits_of_the_print(hour, course, ages):
    """卷698, 大游限起法, four columns read on the page image: the last age in each palace."""
    day = gz("甲子")
    pillars = f"甲子 丙寅 甲子 {STEMS[BRANCHES.index(hour)]}{hour}"
    stays = ming(pillars, count=day)["xian"]["da_you_zhen"]
    assert "".join(ZH[s["zhi"]] for s in stays) == course
    assert tuple(sum(s["nian"] for s in stays[: i + 1]) for i in range(12)) == ages


def test_numbers_of_the_sixty_pillars():
    """Copy pp. 52-53, 天地生成數."""
    table = [
        31, 39, 29, 29, 41, 35, 37, 43, 33, 33, 35, 27, 23, 31, 41, 41, 41, 35, 27, 33, 31, 31, 39, 31, 31, 39, 35, 35, 29, 23,
        33, 39, 31, 31, 41, 33, 35, 43, 31, 31, 35, 29, 25, 31, 43, 43, 41, 33, 25, 33, 29, 29, 39, 33, 33, 39, 37, 37, 29, 21,
    ]  # fmt: skip
    assert [_pillar_number(i) for i in range(60)] == table


def test_hexagrams_are_sixty_four():
    assert len(set(LINES)) == 64
    assert LINES[0] == "111111" and LINES[1] == "000000"
    assert all(LINES[i + 1] in (LINES[i][::-1], LINES[i].translate(str.maketrans("01", "10"))) for i in range(0, 64, 2))


def test_rules_the_print_states_about_the_palaces():
    """卷698, 安身命宮雜論: a birth that runs forward has its own year branch over 命宮 on the 天盤."""
    for year in range(60):
        for hour in range(12):
            month, day = (12 * year + 2) % 60, 0
            pillars = " ".join(STEMS[i % 10] + BRANCHES[i % 12] for i in (year, month, day, hour))
            m = ming(pillars)
            assert m["tian_pan"][m["gong_wei"]["ming_gong"]] == IDS[year % 12]


def test_a_present_day_chart():
    """Outside check, not a source: a tutorial of 2011 prints 辛亥 壬辰 丙戌 辛卯 as 天數 563, 地數 59, 人數 11."""
    state = cast(birth_request(datetime.fromisoformat("1971-05-01T06:00+08:00"), "nan")).state
    m = state["ming"]
    assert [m[k] for k in ("nian_gan_zhi", "yue_gan_zhi", "ri_gan_zhi", "shi_gan_zhi")] == [gz(x) for x in "辛亥 壬辰 丙戌 辛卯".split()]
    assert (m["tian_shu"], m["di_shu"], m["ren_shu"]) == (563, 59, 11)
    want = dict(wu_fu="辰", jun_ji="辰", chen_ji="巳", min_ji="申", xiao_you="卯", tianmu="亥", shiji="申", jishen="辰")
    want |= dict(zhu_da_jiang="午", zhu_can_jiang="酉", ke_da_jiang="巳", ke_can_jiang="申", si_shen="子", zhi_fu="丑", tian_yi="亥", di_yi="卯")
    assert {k: ZH[m["xing"][k]["zhi"]] for k in want} == want


def test_port_turns_year_and_month():
    at = datetime.fromisoformat
    pillars = lambda text, **kw: [  # noqa: E731
        birth_request(at(text), "nv", **kw)["inputs"]["calendrical_port"][f"{k}_sexagenary_index"] for k in ("year", "month", "day", "hour")
    ]
    # 立春 2027 is 2027-02-04 09:46 in China, 正月朔 2027-02-06, 大雪 2026-12-07
    assert pillars("2027-02-04T09:00+08:00")[:2] == [gz("丙午"), gz("辛丑")]
    assert pillars("2027-02-04T11:00+08:00")[:2] == [gz("丁未"), gz("壬寅")]
    assert pillars("2027-02-05T12:00+08:00", pillar_basis="shuo")[:2] == [gz("丙午"), gz("辛丑")]
    assert pillars("2027-02-06T12:00+08:00", pillar_basis="shuo")[:2] == [gz("丁未"), gz("壬寅")]
    # the day turns at 23:00, as it does for hour charts
    assert pillars("2000-01-01T22:30+08:00")[2:] == [gz("戊午"), gz("癸亥")]
    assert pillars("2000-01-01T23:30+08:00")[2:] == [gz("己未"), gz("甲子")]


def test_birth_request_every_option_casts():
    when = datetime.fromisoformat("2030-08-08T08:08+08:00")
    for sex in ("nan", "nv"):
        for method in ("xing_pan", "ming_shu"):
            for basis in ("jie_qi", "shuo"):
                for sui in (None, 1, 86, 120):
                    cast(birth_request(when, sex, sui, method, basis))
    solar = birth_request(when, "nan", longitude=77.2)
    assert solar["boundary_params"]["time_basis"] == "local_apparent"
    assert cast(solar).state["ming"]["shi_gan_zhi"] != cast(birth_request(when, "nan")).state["ming"]["shi_gan_zhi"]


@pytest.mark.parametrize(
    "change, match",
    [
        (lambda r: r["inputs"].update(sui=0), "sui"),
        (lambda r: r["inputs"].update(xing_bie="x"), "xing_bie"),
        (lambda r: r["inputs"].pop("xing_bie"), "xing_bie"),
        (lambda r: r["inputs"]["calendrical_port"].update(month_sexagenary_index=2), "month_sexagenary_index"),
        (lambda r: r["inputs"]["calendrical_port"].update(hour_sexagenary_index=2), "hour_sexagenary_index"),
        (lambda r: r["inputs"]["calendrical_port"].update(day_count_720=8), "day_sexagenary_index"),
        (lambda r: r["boundary_params"].update(ming_method="x"), "ming_method"),
        (lambda r: r.update(lineage_profile="jinjing_kaiyuan"), "tongzong_dade"),
    ],
)
def test_rejects(change, match):
    request = birth("戊辰 丁巳 辛未 庚寅", count=187, sui=3)
    change(request)
    with pytest.raises(ValueError, match=match):
        cast(request)


def test_trace_accounts_for_the_chart():
    for method in ("xing_pan", "ming_shu"):
        chart = cast(birth("戊辰 丁巳 辛未 庚寅", "nv", method, 187, 40))
        merged = {}
        for step in chart.trace["steps"]:
            if step["rule_ref"][0] == "M" and step["rule_ref"] not in ("M1.3", "M3.1", "M3.2", "M3.3"):
                merged.update(step["output"])
        m = chart.state["ming"]
        flat = {k: v for k, v in m.items() if k not in ("xing_bie", "xian", "liu_nian")}
        now = {k: v for k, v in m["liu_nian"].items() if k != "sui"}
        # a limit's course and its place this year share a name; the later step, the year's, wins in the merge
        want = m["xian"] | flat | now
        assert merged == want


def test_palaces_and_sky_plate_cover_the_ring():
    """INV-29."""
    for year in range(60):
        month = next(i for i in range(2, 60) if i % 12 == 2 and i % 10 == (year % 5 * 2 + 2) % 10)
        for hour in range(12):
            pillars = [year, month, year, (12 * year + hour) % 60]
            m = ming(" ".join(STEMS[i % 10] + BRANCHES[i % 12] for i in pillars), sex=("nan", "nv")[hour % 2])
            assert set(m["gong_wei"].values()) == set(IDS)
            assert all(m["tian_pan"][sky] == ground for ground, sky in m["tian_pan"].items())

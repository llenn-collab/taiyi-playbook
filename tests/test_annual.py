from conftest import annual, assert_trace_accounts_for_state

from taiyi.chart import cast
from taiyi.tables import CYCLES, HOST_GATES, SPIRITS

PROFILE_BOARD_FIELDS = {  # K12 under jinjing_kaiyuan; K9.5, K11 and K13 under tongzong_dade
    "zhu_men_ju_jiang_fa",
    "ding_ji_mu",
    "ding_suan",
    "ding_da_jiang",
    "ding_can_jiang",
    "tai_yi_men_ju",
    "zhu_men_ju",
    "ke_men_ju",
    "jiang_fa",
    "zhu_suan_chang_duan",
    "ke_suan_chang_duan",
    "duo_suan",
}
TONGZONG_ONLY = {"jiu_gong_gui_shen", "san_qi", "jiu_xing", "wen_chang_jiu_gong", "shi_jing", "yang_jiu_xian", "bai_liu_xian", "jiu_e"}  # N7.5-N7.11, K14
GATES = CYCLES["gate_order"]["sequence"]


def test_year_cycles():
    """INV-04, INV-05."""
    for year in range(-1000, 2200):
        s = cast(annual(year)).state
        nxt = cast(annual(year + 1)).state
        per = cast(annual(year + 360)).state
        assert nxt["ju"] == s["ju"] % 72 + 1, year
        assert per["ju"] == s["ju"], year
        assert s["taisui"] == (year - 4) % 60, year


def test_year_gate_steps():
    """INV-07."""
    for year in range(-1000, 2200):
        gate = cast(annual(year)).state["ba_men_year"]
        nxt = cast(annual(year + 30)).state["ba_men_year"]
        assert nxt == GATES[(GATES.index(gate) + 1) % 8], year


def test_profiles_agree():
    """INV-06."""
    dropped = {"chart_id", "lineage_profile", "ji_nian_native", "ji_nian_notation", "zhi_ti"} | TONGZONG_ONLY
    for year in range(1900, 2101):
        jk = dict(cast(annual(year, "jinjing_kaiyuan")).state)
        tz = dict(cast(annual(year, "tongzong_dade")).state)
        for s in (jk, tz):
            for key in dropped:
                s.pop(key, None)
            s["board"] = {k: v for k, v in s["board"].items() if k not in PROFILE_BOARD_FIELDS}
        assert jk == tz, year


def test_zhi_ti():
    """INV-17."""
    for year in range(-1000, 2200):
        state = cast(annual(year, "jinjing_kaiyuan")).state
        want = (state["ba_men_year"], state["board"]["taiyi_palace"]) in (
            ("kai_men", 9),
            ("sheng_men", 7),
        )
        assert state["zhi_ti"] is want, year
        # N4.3: the 統宗 reading lays the duty gate on Tai-Yi, so only the gate decides.
        state = cast(annual(year, "tongzong_dade")).state
        assert state["zhi_ti"] is (state["ba_men_year"] in ("du_men", "si_men")), year


def test_host_gate_table():
    """INV-15, first half: 128 distinct (tianmu, taiyi_palace) keys."""
    assert len(HOST_GATES) == 128
    assert set(HOST_GATES) == {
        (spirit, palace)
        for spirit in {row["spirit"] for row in SPIRITS}
        for palace in (1, 2, 3, 4, 6, 7, 8, 9)
    }


def test_annual_trace_accounts_for_state():
    for profile in ("jinjing_kaiyuan", "tongzong_dade"):
        assert_trace_accounts_for_state(cast(annual(724, profile)))

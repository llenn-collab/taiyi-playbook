from conftest import annual, assert_trace_accounts_for_state
from taiyi.chart import cast
from taiyi.tables import CYCLES, HOST_GATES, SPIRITS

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
    dropped = {"chart_id", "lineage_profile", "ji_nian_native", "ji_nian_notation", "zhi_ti"}
    for year in range(1900, 2101):
        jk = dict(cast(annual(year, "jinjing_kaiyuan")).state)
        tz = dict(cast(annual(year, "tongzong_dade")).state)
        for s in (jk, tz):
            for key in dropped:
                s.pop(key, None)
            s["board"] = {k: v for k, v in s["board"].items() if k != "zhu_men_ju_jiang_fa"}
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
        assert "zhi_ti" not in cast(annual(year, "tongzong_dade")).state, year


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

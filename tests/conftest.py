import pytest

from taiyi.chart import cast


def hourly(n: int, half: str, profile: str = "jinjing_kaiyuan") -> dict:
    """Request for double-hour n of a named 甲子-type day, in the yang or yin half.

    day = n // 12, branch = n % 12, basis `named`; n in 0..71 gives 局 n + 1.
    """
    if half not in ("yang", "yin"):
        raise ValueError(f"half: {half}")
    return {
        "lineage_profile": profile,
        "boundary_params": {"xia_zhi_basis": "named"},
        "inputs": {
            "scale": "shi_jia",
            "calendrical_port": {
                "day_sexagenary_index": n // 12,
                "shi_branch_index": n % 12,
                "solar_half": "after_dong_zhi" if half == "yang" else "after_xia_zhi",
            },
        },
    }


def annual(year: int, profile: str = "jinjing_kaiyuan") -> dict:
    """Request for a named 歲 (no Port rollover)."""
    return {
        "lineage_profile": profile,
        "boundary_params": {"year_rollover": "named_sui"},
        "inputs": {
            "scale": "nian_jia",
            "calendrical_port": {
                "sui_year_astronomical": year,
                "sui_sexagenary_index": (year - 4) % 60,
            },
        },
    }


def hourly_request(day: int, branch: int, solar_half: str = "after_dong_zhi") -> dict:
    return {
        "lineage_profile": "jinjing_kaiyuan",
        "boundary_params": {"xia_zhi_basis": "named"},
        "inputs": {
            "scale": "shi_jia",
            "calendrical_port": {
                "day_sexagenary_index": day,
                "shi_branch_index": branch,
                "solar_half": solar_half,
            },
        },
    }


FLAG_RULES = {"K8.2", "K8.3", "K8.4", "K8.6"}
ACTORS = ("tianmu", "shiji", "zhu_da_jiang", "zhu_can_jiang", "ke_da_jiang", "ke_can_jiang")


def assert_trace_accounts_for_state(chart) -> None:
    state, steps = chart.state, chart.trace["steps"]
    merged = {}
    flags = {actor: [] for actor in ACTORS}
    for step in steps:
        if step["rule_ref"] in FLAG_RULES:
            for actor, tokens in step["output"].items():
                flags[actor].extend(tokens)
        else:
            merged.update(step["output"])
    merged.pop("E", None)  # N1.1 intermediate, not a ChartState field
    expected = {
        k: v
        for k, v in state.items()
        if k not in ("chart_id", "lineage_profile", "boundary_params", "scale", "board")
    }
    expected.update({k: v for k, v in state["board"].items() if k != "flags"})
    assert merged == expected
    for actor in ACTORS:
        assert sorted(set(flags[actor])) == state["board"]["flags"][actor], actor


@pytest.fixture
def make_hourly():
    return hourly

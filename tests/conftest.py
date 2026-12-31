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


@pytest.fixture
def make_hourly():
    return hourly

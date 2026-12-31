import json
from datetime import date, datetime, timedelta
from pathlib import Path

import pytest

from taiyi import annual_request, hourly_request, named_sui_request
from taiyi.chart import cast

ROOT = Path(__file__).parents[1]
ROLLOVER_CASES = json.loads((ROOT / "tests/port_rollover_cases.json").read_text())
SHI_CASES = json.loads((ROOT / "tests/port_shi_cases.json").read_text())


def facts(request):
    return request["inputs"]["calendrical_port"]


def at(text):
    return datetime.fromisoformat(text)


@pytest.mark.parametrize("case", ROLLOVER_CASES["cases"], ids=lambda c: c["id"])
def test_rollover_cases(case):
    when = at(case["example_instant"] + "T12:00+08:00")
    for rollover, want in case["expected"].items():
        assert facts(annual_request(when, year_rollover=rollover))["sui_year_astronomical"] == want
    default = facts(annual_request(when))["sui_year_astronomical"]
    assert default == case["expected"][ROLLOVER_CASES["default"]]


@pytest.mark.parametrize("case", SHI_CASES["cases"], ids=lambda c: c["id"])
def test_hourly_cases(case):
    when = at(case["local_datetime"] + case["utc_offset"])
    for basis, want in case["expected"]["solar_half"].items():
        got = facts(hourly_request(when, xia_zhi_basis=basis))
        assert got["day_sexagenary_index"] == case["expected"]["day_sexagenary_index"]
        assert got["shi_branch_index"] == case["expected"]["shi_branch_index"]
        assert got["solar_half"] == want
    default = facts(hourly_request(when))
    assert default["solar_half"] == case["expected"]["solar_half"][SHI_CASES["default_xia_zhi_basis"]]


@pytest.mark.parametrize(
    "text,year",
    [
        ("1916-02-03", 1916),
        ("1985-02-20", 1985),
        ("2000-02-05", 2000),
        ("2015-02-19", 2015),
        ("2024-02-10", 2024),
        ("2027-02-06", 2027),
        ("2033-01-31", 2033),
        ("2034-02-19", 2034),
    ],
)
def test_lunar_new_year_dates(text, year):
    noon = at(text + "T12:00+08:00")
    assert facts(annual_request(noon, year_rollover="lunar_new_year"))["sui_year_astronomical"] == year
    before = noon - timedelta(days=1)
    assert facts(annual_request(before, year_rollover="lunar_new_year"))["sui_year_astronomical"] == year - 1


def test_year_end_late_evening():
    got = facts(hourly_request(at("2026-12-31T23:30+08:00")))
    assert got["day_sexagenary_index"] == 16
    assert got["shi_branch_index"] == 0


def test_far_time_zone():
    got = facts(hourly_request(at("2026-12-21T15:55-05:00")))
    assert got["day_sexagenary_index"] == 5
    assert got["shi_branch_index"] == 8
    assert got["solar_half"] == "after_dong_zhi"


def test_requires_utc_offset():
    naive = datetime(2026, 8, 14, 4, 0)
    with pytest.raises(ValueError, match="utcoffset"):
        annual_request(naive)
    with pytest.raises(ValueError, match="utcoffset"):
        hourly_request(naive)


@pytest.mark.parametrize("text", ["1899-12-31T12:00+08:00", "2101-01-01T12:00+08:00"])
def test_date_range_rejects(text):
    when = at(text)
    with pytest.raises(ValueError):
        annual_request(when)
    with pytest.raises(ValueError):
        hourly_request(when)


@pytest.mark.parametrize("text", ["1900-01-01T12:00+08:00", "2100-12-31T12:00+08:00"])
def test_date_range_accepts(text):
    when = at(text)
    for rollover in ("li_chun", "dong_zhi", "lunar_new_year"):
        cast(annual_request(when, year_rollover=rollover))
    for basis in ("ping_qi", "ding_qi"):
        cast(hourly_request(when, xia_zhi_basis=basis))


def test_port_rejects_named():
    when = at("2026-08-14T04:00+08:00")
    with pytest.raises(ValueError, match="year_rollover"):
        annual_request(when, year_rollover="named_sui")
    with pytest.raises(ValueError, match="xia_zhi_basis"):
        hourly_request(when, xia_zhi_basis="named")


@pytest.mark.parametrize("year,index", [(-208, 28), (0, 56), (724, 0)])
def test_named_sui(year, index):
    req = named_sui_request(year)
    assert facts(req)["sui_sexagenary_index"] == index
    assert facts(req)["sui_year_astronomical"] == year
    assert req["boundary_params"] == {"year_rollover": "named_sui"}


@pytest.mark.parametrize("profile", ["jinjing_kaiyuan", "tongzong_dade"])
def test_requests_cast(profile):
    when = at("2026-08-14T04:00+08:00")
    for req in (
        named_sui_request(724, profile),
        annual_request(when, profile),
        hourly_request(when, profile),
    ):
        chart = cast(req)
        assert chart.state["lineage_profile"] == profile

"""The calendar behind the charts, 2027 to 2100: turnovers, leap months, and days that fall close to midnight in China."""

from datetime import date, datetime, timedelta, timezone

import pytest

from taiyi import annual_request, birth_request, cast, hourly_request, monthly_request, port

CHINA = timezone(timedelta(hours=8))
YEARS = range(2027, 2101)


def year_of(when, rollover):
    return annual_request(when, year_rollover=rollover)["inputs"]["calendrical_port"]["sui_year_astronomical"]


def local(t):
    return (t.Utc() + timedelta(hours=8)).replace(tzinfo=CHINA)


def from_midnight(t):
    now = local(t)
    seconds = (now - now.replace(hour=0, minute=0, second=0, microsecond=0)).total_seconds()
    return min(seconds, 86400 - seconds)


@pytest.mark.parametrize("rollover", ["dong_zhi", "li_chun", "lunar_new_year"])
def test_each_year_turns_once_and_at_its_boundary(rollover):
    for year in YEARS:
        if rollover == "lunar_new_year":
            edge = datetime.combine(port._lunar_new_year(year), datetime.min.time(), tzinfo=CHINA)
        else:
            edge = local(port._dong_zhi(year - 1) if rollover == "dong_zhi" else port._li_chun(year))
        minute = timedelta(minutes=1)
        assert (year_of(edge - minute, rollover), year_of(edge + minute, rollover)) == (year - 1, year), year
        assert year_of(datetime(year, 7, 1, 12, tzinfo=CHINA), rollover) == year


def test_each_hour_half_turns_at_both_solstices():
    half = lambda when, basis: hourly_request(when, xia_zhi_basis=basis)["inputs"]["calendrical_port"]["solar_half"]  # noqa: E731
    minute = timedelta(minutes=1)
    for year in range(2027, 2100):
        summer, winter = local(port._xia_zhi(year)), local(port._dong_zhi(year))
        assert (half(summer - minute, "ding_qi"), half(summer + minute, "ding_qi")) == ("after_dong_zhi", "after_xia_zhi")
        for basis in ("ping_qi", "ding_qi"):
            assert (half(winter - minute, basis), half(winter + minute, basis)) == ("after_xia_zhi", "after_dong_zhi")


def test_no_solstice_of_the_range_is_near_midnight():
    """So the day of a solstice is sure: the closest are 2048-06-20 23:54 and 2087-12-22 00:09."""
    for year in range(2026, 2101):
        assert from_midnight(port._dong_zhi(year)) > 360
        assert from_midnight(port._xia_zhi(year)) > 360


def test_new_moons_near_midnight():
    """Four of 917 new moons fall within four minutes of midnight, two of them within one."""
    close, t, count = {}, port.astronomy.Time.Make(2026, 12, 1, 0, 0, 0), 0
    while (t := port.astronomy.SearchMoonPhase(0, t, 40)).Utc().year <= 2100:
        count += 1
        if from_midnight(t) < 240:
            close[local(t).date()] = round(from_midnight(t))
        t = t.AddDays(20)
    assert count == 917
    assert set(close) == {date(2027, 2, 6), date(2057, 9, 29), date(2089, 9, 4), date(2097, 8, 8)}
    assert {d for d, s in close.items() if s < 60} == {date(2057, 9, 29), date(2097, 8, 8)}


@pytest.mark.parametrize(
    "first, lunar_month",
    [
        ("2027-02-06", 1),
        ("2057-09-28", 9),
        ("2057-10-28", 10),
        ("2089-09-04", 8),
        ("2097-08-07", 7),
        ("2097-09-06", 8),
        ("1906-04-24", 4),
    ],
)
def test_months_start_as_published(first, lunar_month):
    """Hong Kong Observatory conversion tables, which name 2057, 2089 and 2097 as the uncertain cases (Y0.4)."""
    noon = datetime.fromisoformat(first + "T12:00+08:00")
    index = lambda when: monthly_request(when)["inputs"]["calendrical_port"]["month_index"]  # noqa: E731
    assert index(noon) == (lunar_month + 1) % 12
    assert index(noon - timedelta(days=1)) == lunar_month % 12


def test_every_day_of_four_years_casts():
    """Years with a close new moon or a leap month: every chart that reads the calendar is cast for each day."""
    for year in (2027, 2033, 2057, 2097):
        when, pillar = datetime(year, 1, 1, 12, tzinfo=CHINA), None
        while when.year == year:
            cast(monthly_request(when))
            day = cast(birth_request(when, "nan", pillar_basis="shuo")).state["ming"]["ri_gan_zhi"]
            assert pillar is None or day == (pillar + 1) % 60
            pillar = day
            when += timedelta(days=1)

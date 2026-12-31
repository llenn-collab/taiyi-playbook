"""Calendrical Port: turns a dated instant into a Request (S0.1, S2.2, N0.2).

This is the only module that knows dates or astronomy.
"""

from datetime import date, datetime, timedelta, timezone
from typing import Any

import astronomy

ROLLOVERS = ("li_chun", "dong_zhi", "lunar_new_year")
BASES = ("ping_qi", "ding_qi")
YEAR_MIN = 1900
YEAR_MAX = 2100


def _check_clock(when: datetime) -> None:
    if not isinstance(when, datetime):
        raise ValueError("when: expected a datetime")
    if when.utcoffset() is None:
        raise ValueError("when: utcoffset is required; a naive datetime is refused")
    if not YEAR_MIN <= when.year <= YEAR_MAX:
        raise ValueError(f"when.year: {when.year} outside {YEAR_MIN}..{YEAR_MAX}")


def _utc(when: datetime) -> astronomy.Time:
    u = when.astimezone(timezone.utc)
    return astronomy.Time.Make(u.year, u.month, u.day, u.hour, u.minute, u.second + u.microsecond / 1e6)


def _dong_zhi(year: int) -> astronomy.Time:
    # SearchSunLongitude returns None when the window misses: start Dec 1, 40-day limit.
    return astronomy.SearchSunLongitude(270, astronomy.Time.Make(year, 12, 1, 0, 0, 0), 40)


def _li_chun(year: int) -> astronomy.Time:
    return astronomy.SearchSunLongitude(315, astronomy.Time.Make(year, 1, 20, 0, 0, 0), 40)


def _xia_zhi(year: int) -> astronomy.Time:
    return astronomy.SearchSunLongitude(90, astronomy.Time.Make(year, 6, 1, 0, 0, 0), 40)


def _lunar_new_year(year: int) -> date:
    offset = timedelta(hours=7, minutes=45, seconds=40) if year < 1929 else timedelta(hours=8)

    def day(t: astronomy.Time) -> date:
        return (t.Utc() + offset).date()

    def new_moon(t: astronomy.Time) -> astronomy.Time:
        return astronomy.SearchMoonPhase(0, t, 40)

    def month_11(y: int) -> astronomy.Time:  # the month holding 冬至
        solstice = _dong_zhi(y)
        t = new_moon(solstice.AddDays(-32))
        while day(following := new_moon(t.AddDays(1))) <= day(solstice):
            t = following
        return t

    months = [month_11(year - 1)]
    for _ in range(3):
        months.append(new_moon(months[-1].AddDays(1)))
    if round((month_11(year).ut - months[0].ut) / 29.530588) == 13:  # leap year: is month 11 or 12 doubled?
        terms = [day(astronomy.SearchSunLongitude(d, months[0], 100)) for d in (300, 330)]
        if any(not any(day(months[i]) <= t < day(months[i + 1]) for t in terms) for i in (1, 2)):
            return day(months[3])
    return day(months[2])


def _solar_half(when: datetime, basis: str) -> str:
    u = _utc(when)
    year = when.astimezone(timezone.utc).year
    # The yang half begins at the 冬至 instant, so reaching this year's 冬至 ends the yin half.
    if u.ut >= _dong_zhi(year).ut:
        return "after_dong_zhi"
    if basis == "ding_qi":
        boundary = _xia_zhi(year).ut
    else:  # ping_qi: preceding 冬至 + half the interval to this 冬至
        d0 = _dong_zhi(year - 1)
        boundary = d0.ut + (_dong_zhi(year).ut - d0.ut) / 2
    return "after_xia_zhi" if u.ut >= boundary else "after_dong_zhi"


def _sui_year(when: datetime, rollover: str) -> int:
    u = _utc(when)
    year = when.astimezone(timezone.utc).year
    if rollover == "dong_zhi":
        return year + 1 if u.ut >= _dong_zhi(year).ut else year
    if rollover == "li_chun":
        return year if u.ut >= _li_chun(year).ut else year - 1
    return year if when.date() >= _lunar_new_year(year) else year - 1


def named_sui_request(year: int, lineage_profile: str = "jinjing_kaiyuan") -> dict[str, Any]:
    """Request for a named 歲 (no Port rollover)."""
    return {
        "lineage_profile": lineage_profile,
        "boundary_params": {"year_rollover": "named_sui"},
        "inputs": {
            "scale": "nian_jia",
            "calendrical_port": {
                "sui_year_astronomical": year,
                "sui_sexagenary_index": (year - 4) % 60,
            },
        },
    }


def annual_request(
    when: datetime,
    lineage_profile: str = "jinjing_kaiyuan",
    year_rollover: str = "dong_zhi",
) -> dict[str, Any]:
    """Resolve the 歲 of a dated instant into an annual Request."""
    _check_clock(when)
    if year_rollover not in ROLLOVERS:
        raise ValueError(f"year_rollover: expected one of {', '.join(ROLLOVERS)}, got {year_rollover!r}")
    year = _sui_year(when, year_rollover)
    return {
        "lineage_profile": lineage_profile,
        "boundary_params": {"year_rollover": year_rollover},
        "inputs": {
            "scale": "nian_jia",
            "calendrical_port": {
                "sui_year_astronomical": year,
                "sui_sexagenary_index": (year - 4) % 60,
            },
        },
    }


def hourly_request(
    when: datetime,
    lineage_profile: str = "jinjing_kaiyuan",
    xia_zhi_basis: str = "ping_qi",
) -> dict[str, Any]:
    """Resolve a dated instant into an hourly Request."""
    _check_clock(when)
    if xia_zhi_basis not in BASES:
        raise ValueError(f"xia_zhi_basis: expected one of {', '.join(BASES)}, got {xia_zhi_basis!r}")
    day = ((when + timedelta(hours=1)).date().toordinal() + 1721425 + 49) % 60
    branch = (when.hour + 1) // 2 % 12
    return {
        "lineage_profile": lineage_profile,
        "boundary_params": {"xia_zhi_basis": xia_zhi_basis},
        "inputs": {
            "scale": "shi_jia",
            "calendrical_port": {
                "day_sexagenary_index": day,
                "shi_branch_index": branch,
                "solar_half": _solar_half(when, xia_zhi_basis),
            },
        },
    }

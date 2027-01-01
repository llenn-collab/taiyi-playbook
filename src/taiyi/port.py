"""Calendrical Port: turns a dated instant into a Request (N0.2, Y0.2, R0.2, S0.1, S0.3, S2.2).

This is the only module that knows dates or astronomy.
"""

import math
from datetime import date, datetime, time, timedelta, timezone
from functools import cache
from typing import Any

import astronomy

ROLLOVERS = ("li_chun", "dong_zhi", "lunar_new_year")
BASES = ("ping_qi", "ding_qi")
MONTH_ROLLOVERS = ("shuo", "jie_qi")
DAY_ROLLOVERS = ("zi_zheng", "zi_chu")
DAY_DUNS = ("yang_only",) + BASES
DAY_COUNTS = ("modern_29277",)
PILLAR_BASES = ("jie_qi", "shuo")
MING_METHODS = ("xing_pan", "ming_shu")
SEXES = ("nan", "nv")
JDN_OF_ORDINAL = 1721425  # Julian day number of a civil date = toordinal() + this
DEFAULT_PROFILE = "tongzong_dade"  # ADR-0015
# R0.3, R0.5: each book's 積日 less one, mod 720, = (JDN + this) mod 720
DAY_COUNT_OF_JDN = {"jinjing_kaiyuan": 49, "tongzong_dade": 649}
MODERN_DAY_COUNT_OF_JDN = 229  # R0.6, mod 360 only: the (29277 + year) * 365.2425 formula, in no book
BIRTH_COUNT_OF_JDN = 289  # M0.3: the 祖數 of 命法, 統宗's count with its 720 rounds cut 360 days apart
# Y0.4: new moons so near midnight that the published calendar starts the month on the other day (Hong Kong Observatory tables)
PUBLISHED_MONTH_START = {
    date(1906, 4, 23): date(1906, 4, 24),
    date(2057, 9, 29): date(2057, 9, 28),
    date(2097, 8, 8): date(2097, 8, 7),
}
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


@cache
def _dong_zhi(year: int) -> astronomy.Time:
    # SearchSunLongitude returns None when the window misses: start Dec 1, 40-day limit.
    return astronomy.SearchSunLongitude(270, astronomy.Time.Make(year, 12, 1, 0, 0, 0), 40)


@cache
def _li_chun(year: int) -> astronomy.Time:
    return astronomy.SearchSunLongitude(315, astronomy.Time.Make(year, 1, 20, 0, 0, 0), 40)


@cache
def _xia_zhi(year: int) -> astronomy.Time:
    return astronomy.SearchSunLongitude(90, astronomy.Time.Make(year, 6, 1, 0, 0, 0), 40)


def _terms_after(term: astronomy.Time, longitude: int, count: int) -> list[astronomy.Time]:
    """The next `count` solar terms, 30 degrees apart, after the one at `longitude`.

    Terms fall 29 to 32 days apart, and SearchSunLongitude needs a short window, so step term by term.
    """
    found = []
    for k in range(1, count + 1):
        term = astronomy.SearchSunLongitude((longitude + 30 * k) % 360, term.AddDays(27), 10)
        found.append(term)
    return found


@cache
def _sui_months(sui: int) -> list[tuple[date, int]]:
    """(first day, month_index) of each lunar month of 歲 sui, from its 天正十一月 (Y0.2).

    Dates are China standard time. A leap month carries the index of the month it follows.
    """
    offset = timedelta(hours=7, minutes=45, seconds=40) if sui < 1929 else timedelta(hours=8)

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

    months = [month_11(sui - 1)]
    end = day(month_11(sui))
    while day(following := new_moon(months[-1].AddDays(1))) < end:
        months.append(following)
    starts = [PUBLISHED_MONTH_START.get(day(t), day(t)) for t in months]
    leap = None
    if len(starts) == 13:  # the first month without a 中氣 repeats the month before it
        terms = [day(t) for t in _terms_after(_dong_zhi(sui - 1), 270, 11)]
        ends = starts[1:] + [end]
        leap = next(i for i in range(1, 13) if not any(starts[i] <= t < ends[i] for t in terms))
    return [(start, i - (leap is not None and i >= leap)) for i, start in enumerate(starts)]


def _lunar_new_year(year: int) -> date:
    return next(start for start, index in _sui_months(year) if index == 2)


def _lunar_month(day: date) -> tuple[int, int]:
    """(歲, month_index) of a civil date by new-moon months."""
    months = _sui_months(day.year + 1)
    sui = day.year + 1
    if day < months[0][0]:
        sui = day.year
        months = _sui_months(sui)
    return sui, [index for start, index in months if start <= day][-1]


def _solar_month(when: datetime) -> tuple[int, int]:
    """(歲, month_index) by the twelve 節: 子月 opens at 大雪 (255 deg), 丑月 at 小寒 (285 deg) …"""
    u = _utc(when)
    year = when.astimezone(timezone.utc).year

    def da_xue(y: int) -> astronomy.Time:
        return astronomy.SearchSunLongitude(255, astronomy.Time.Make(y, 11, 20, 0, 0, 0), 40)

    sui = year + 1 if u.ut >= da_xue(year).ut else year
    return sui, sum(u.ut >= t.ut for t in _terms_after(da_xue(sui - 1), 255, 11))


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


def named_sui_request(year: int, lineage_profile: str = DEFAULT_PROFILE) -> dict[str, Any]:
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
    lineage_profile: str = DEFAULT_PROFILE,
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


def _choice(value: str, field: str, allowed: tuple[str, ...]) -> None:
    if value not in allowed:
        raise ValueError(f"{field}: expected one of {', '.join(allowed)}, got {value!r}")


def monthly_request(when: datetime, month_rollover: str = "shuo") -> dict[str, Any]:
    """Resolve the month of a dated instant into a month Request (tongzong_dade)."""
    _check_clock(when)
    _choice(month_rollover, "month_rollover", MONTH_ROLLOVERS)
    sui, month = _lunar_month(when.date()) if month_rollover == "shuo" else _solar_month(when)
    return {
        "lineage_profile": "tongzong_dade",
        "boundary_params": {"month_rollover": month_rollover},
        "inputs": {
            "scale": "yue_jia",
            "calendrical_port": {
                "sui_year_astronomical": sui,
                "month_index": month,
                "month_sexagenary_index": (12 * (sui - 4) + month) % 60,
            },
        },
    }


def daily_request(
    when: datetime,
    lineage_profile: str = DEFAULT_PROFILE,
    day_rollover: str = "zi_zheng",
    day_dun: str = "yang_only",
    day_count: str | None = None,
) -> dict[str, Any]:
    """Resolve the day of a dated instant into a day Request. The two books count days apart (ADR-0014).

    `day_count="modern_29277"` takes the count of present-day tutorials, which no book gives (ADR-0016).
    """
    _check_clock(when)
    _choice(lineage_profile, "lineage_profile", tuple(DAY_COUNT_OF_JDN))
    _choice(day_rollover, "day_rollover", DAY_ROLLOVERS)
    _choice(day_dun, "day_dun", DAY_DUNS)
    if day_count is not None:
        _choice(day_count, "day_count", DAY_COUNTS)
    early = timedelta(hours=1) if day_rollover == "zi_chu" else timedelta(0)
    day = (when + early).date()
    jdn = day.toordinal() + JDN_OF_ORDINAL
    count = (jdn + DAY_COUNT_OF_JDN[lineage_profile]) % 720
    params = {"day_rollover": day_rollover, "day_dun": day_dun}
    if day_count is not None:
        params["day_count"] = day_count
        count = (jdn + MODERN_DAY_COUNT_OF_JDN) % 360
    facts: dict[str, Any] = {"day_count_720": count, "day_sexagenary_index": count % 60}
    if day_dun != "yang_only":  # R0.4: the whole day takes the half in force when it ends
        last = datetime.combine(day, time(23, 59, 59), tzinfo=when.tzinfo) - early
        facts["solar_half"] = _solar_half(last, day_dun)
    return {
        "lineage_profile": lineage_profile,
        "boundary_params": params,
        "inputs": {"scale": "ri_jia", "calendrical_port": facts},
    }


def _local_apparent(when: datetime, longitude: float) -> datetime:
    """The sundial reading at an east longitude: mean solar time plus the equation of time (S0.3)."""
    if isinstance(longitude, bool) or not isinstance(longitude, (int, float)) or not -180 <= longitude <= 180:
        raise ValueError(f"longitude: expected degrees east in -180..180, got {longitude!r}")
    utc = when.astimezone(timezone.utc)
    # Smart's series (Meeus, Astronomical Algorithms, 28.3); good to a few seconds in 1900-2100.
    t = (utc - datetime(2000, 1, 1, 12, tzinfo=timezone.utc)) / timedelta(days=36525)
    mean = math.radians(280.46646 + 36000.76983 * t)
    anomaly = math.radians(357.52911 + 35999.05029 * t)
    e = 0.016708634 - 0.000042037 * t
    y = math.tan(math.radians(23.439291 - 0.0130042 * t) / 2) ** 2
    equation = (
        y * math.sin(2 * mean)
        - 2 * e * math.sin(anomaly)
        + 4 * e * y * math.sin(anomaly) * math.cos(2 * mean)
        - y * y / 2 * math.sin(4 * mean)
        - 1.25 * e * e * math.sin(2 * anomaly)
    )
    return utc + timedelta(hours=longitude / 15 + math.degrees(equation) / 15)


def hourly_request(
    when: datetime,
    lineage_profile: str = DEFAULT_PROFILE,
    xia_zhi_basis: str = "ping_qi",
    longitude: float | None = None,
) -> dict[str, Any]:
    """Resolve a dated instant into an hourly Request.

    With a longitude (degrees east) the day and double-hour are read on local apparent solar time
    instead of the caller's clock; the solstice comparison always uses the instant itself.
    """
    _check_clock(when)
    if xia_zhi_basis not in BASES:
        raise ValueError(f"xia_zhi_basis: expected one of {', '.join(BASES)}, got {xia_zhi_basis!r}")
    clock = when if longitude is None else _local_apparent(when, longitude)
    day = ((clock + timedelta(hours=1)).date().toordinal() + JDN_OF_ORDINAL + 49) % 60
    branch = (clock.hour + 1) // 2 % 12
    params = {"xia_zhi_basis": xia_zhi_basis}
    if longitude is not None:
        params["time_basis"] = "local_apparent"
    return {
        "lineage_profile": lineage_profile,
        "boundary_params": params,
        "inputs": {
            "scale": "shi_jia",
            "calendrical_port": {
                "day_sexagenary_index": day,
                "shi_branch_index": branch,
                "solar_half": _solar_half(when, xia_zhi_basis),
            },
        },
    }


def birth_request(
    when: datetime,
    sex: str,
    sui: int | None = None,
    ming_method: str = "xing_pan",
    pillar_basis: str = "jie_qi",
    longitude: float | None = None,
) -> dict[str, Any]:
    """Resolve an instant of birth into a 命法 Request (tongzong_dade), with a year of life when `sui` is given.

    `pillar_basis` decides where the birth year and month turn: at 立春 and the twelve 節, or at the new moons.
    """
    _check_clock(when)
    _choice(sex, "sex", SEXES)
    _choice(ming_method, "ming_method", MING_METHODS)
    _choice(pillar_basis, "pillar_basis", PILLAR_BASES)
    clock = when if longitude is None else _local_apparent(when, longitude)
    if pillar_basis == "jie_qi":
        year = _sui_year(when, "li_chun")
        sui_of_month, month = _solar_month(when)
    else:
        year = clock.year if clock.date() >= _lunar_new_year(clock.year) else clock.year - 1
        sui_of_month, month = _lunar_month(clock.date())
    jdn = (clock + timedelta(hours=1)).date().toordinal() + JDN_OF_ORDINAL
    count = (jdn + BIRTH_COUNT_OF_JDN) % 720
    params = {"ming_method": ming_method, "pillar_basis": pillar_basis}
    if longitude is not None:
        params["time_basis"] = "local_apparent"
    inputs: dict[str, Any] = {
        "scale": "ming_fa",
        "xing_bie": sex,
        "calendrical_port": {
            "day_count_720": count,
            "year_sexagenary_index": (year - 4) % 60,
            "month_sexagenary_index": (12 * (sui_of_month - 4) + month) % 60,
            "day_sexagenary_index": count % 60,
            "hour_sexagenary_index": (12 * count + (clock.hour + 1) // 2 % 12) % 60,
        },
    }
    if sui is not None:
        inputs["sui"] = sui
    return {"lineage_profile": "tongzong_dade", "boundary_params": params, "inputs": inputs}

"""Request validation, chart_id, and dispatch. Pure: no dates, no astronomy, no I/O."""

import copy
import hashlib
import json
from typing import Any, NamedTuple

from . import nian_jia, ri_jia, shi_jia, yue_jia
from .trace import Trace

PROFILES = ("jinjing_kaiyuan", "tongzong_dade")
SCALES = ("nian_jia", "yue_jia", "ri_jia", "shi_jia")
TONGZONG_SCALES = ("yue_jia",)  # 金鏡's month rules are not built yet (GAP-026)
ROLLOVERS = ("li_chun", "dong_zhi", "lunar_new_year", "named_sui")
BASES = ("ping_qi", "ding_qi", "named")
MONTH_ROLLOVERS = ("shuo", "jie_qi", "named_month")
DAY_ROLLOVERS = ("zi_zheng", "zi_chu", "named_day")
DAY_DUNS = ("yang_only",) + BASES
SOLAR_HALVES = ("after_dong_zhi", "after_xia_zhi")
EPOCH_OFFSETS = {"jinjing_kaiyuan": 1936556, "tongzong_dade": 10153916}


class Chart(NamedTuple):
    state: dict[str, Any]
    trace: dict[str, Any]


def _keys(obj: Any, expected: set[str], label: str) -> None:
    if not isinstance(obj, dict):
        raise ValueError(f"{label}: expected an object")
    missing = expected - set(obj)
    if missing:
        raise ValueError(f"{label}: missing key {sorted(missing)[0]}")
    extra = set(obj) - expected
    if extra:
        raise ValueError(f"{label}: unexpected key {sorted(extra, key=repr)[0]}")


def _integer(value: Any, field: str, low: int, high: int | None = None) -> int:
    if type(value) is not int or value < low or (high is not None and value > high):
        raise ValueError(f"{field}: expected an integer in {low}..{high}" if high is not None else f"{field}: expected an integer >= {low}")
    return value


def _enum(value: Any, field: str, allowed: tuple[str, ...]) -> str:
    if type(value) is not str or value not in allowed:
        raise ValueError(f"{field}: expected one of {', '.join(allowed)}")
    return value


def _validate(request: Any) -> None:
    _keys(request, {"lineage_profile", "boundary_params", "inputs"}, "request")
    profile = _enum(request["lineage_profile"], "lineage_profile", PROFILES)

    _keys(request["inputs"], {"scale", "calendrical_port"}, "inputs")
    scale = _enum(request["inputs"]["scale"], "inputs.scale", SCALES)

    if scale in TONGZONG_SCALES and profile != "tongzong_dade":
        raise ValueError(f"lineage_profile: {scale} is defined for tongzong_dade only, got {profile}")
    params = request["boundary_params"]
    facts = request["inputs"]["calendrical_port"]
    {
        "nian_jia": _validate_year,
        "yue_jia": _validate_month,
        "ri_jia": _validate_day,
        "shi_jia": _validate_hour,
    }[scale](params, facts, profile)


def _elapsed_years(facts: dict[str, Any], profile: str) -> int:
    e = _integer(facts["sui_year_astronomical"], "sui_year_astronomical", -10**9) + EPOCH_OFFSETS[profile]
    if e < 0:
        raise ValueError(f"sui_year_astronomical: before the epoch (E = {e})")
    return e


def _pillar(value: Any, field: str, want: int, against: str) -> None:
    if _integer(value, field, 0, 59) != want:
        raise ValueError(f"{field}: {value} contradicts {against}")


def _validate_year(params: Any, facts: Any, profile: str) -> None:
    _keys(params, {"year_rollover"}, "boundary_params")
    _enum(params["year_rollover"], "boundary_params.year_rollover", ROLLOVERS)
    _keys(facts, {"sui_year_astronomical", "sui_sexagenary_index"}, "inputs.calendrical_port")
    e = _elapsed_years(facts, profile)
    _pillar(
        facts["sui_sexagenary_index"],
        "sui_sexagenary_index",
        e % 60,
        f"sui_year_astronomical {facts['sui_year_astronomical']} (N2.1)",
    )


def _validate_month(params: Any, facts: Any, profile: str) -> None:
    _keys(params, {"month_rollover"}, "boundary_params")
    _enum(params["month_rollover"], "boundary_params.month_rollover", MONTH_ROLLOVERS)
    _keys(
        facts,
        {"sui_year_astronomical", "month_index", "month_sexagenary_index"},
        "inputs.calendrical_port",
    )
    e = _elapsed_years(facts, profile)
    month = _integer(facts["month_index"], "month_index", 0, 11)
    _pillar(
        facts["month_sexagenary_index"],
        "month_sexagenary_index",
        (12 * e + month) % 60,
        f"sui_year_astronomical {facts['sui_year_astronomical']} and month_index {month} (Y1.2)",
    )


def _validate_day(params: Any, facts: Any, profile: str) -> None:
    _keys(params, {"day_rollover", "day_dun"}, "boundary_params")
    _enum(params["day_rollover"], "boundary_params.day_rollover", DAY_ROLLOVERS)
    day_dun = _enum(params["day_dun"], "boundary_params.day_dun", DAY_DUNS)
    if profile == "jinjing_kaiyuan" and day_dun != "yang_only":
        raise ValueError("boundary_params.day_dun: 金鏡 casts every day chart as 陽局; use yang_only (R2.3)")
    expected = {"day_count_720", "day_sexagenary_index"}
    if day_dun != "yang_only":
        expected |= {"solar_half"}
    _keys(facts, expected, "inputs.calendrical_port")
    count = _integer(facts["day_count_720"], "day_count_720", 0, 719)
    _pillar(
        facts["day_sexagenary_index"],
        "day_sexagenary_index",
        count % 60,
        f"day_count_720 {count} (R1.2)",
    )
    if day_dun != "yang_only":
        _enum(facts["solar_half"], "solar_half", SOLAR_HALVES)


def _validate_hour(params: Any, facts: Any, profile: str) -> None:
    # time_basis appears only when it is not the caller's clock, so older chart_ids stand.
    optional = {"time_basis"} if isinstance(params, dict) and "time_basis" in params else set()
    _keys(params, {"xia_zhi_basis"} | optional, "boundary_params")
    _enum(params["xia_zhi_basis"], "boundary_params.xia_zhi_basis", BASES)
    if optional:
        _enum(params["time_basis"], "boundary_params.time_basis", ("local_apparent",))
    _keys(facts, {"day_sexagenary_index", "shi_branch_index", "solar_half"}, "inputs.calendrical_port")
    _integer(facts["day_sexagenary_index"], "day_sexagenary_index", 0, 59)
    _integer(facts["shi_branch_index"], "shi_branch_index", 0, 11)
    _enum(facts["solar_half"], "solar_half", SOLAR_HALVES)


def cast(request: dict[str, Any]) -> Chart:
    """Validate a request, compute its chart_id, and derive the chart with its trace."""
    _validate(request)
    canonical = json.dumps(
        {
            "boundary_params": request["boundary_params"],
            "inputs": request["inputs"],
            "lineage_profile": request["lineage_profile"],
        },
        sort_keys=True,
        separators=(",", ":"),
        ensure_ascii=False,
    )  # equals RFC 8785 here: validated requests hold only integers and ASCII strings
    chart_id = "sha256:" + hashlib.sha256(canonical.encode("utf-8")).hexdigest()

    trace = Trace()
    scale = request["inputs"]["scale"]
    profile = request["lineage_profile"]
    facts = request["inputs"]["calendrical_port"]
    if scale == "shi_jia":
        derived = shi_jia.derive(facts, profile, trace)
    elif scale == "ri_jia":
        derived = ri_jia.derive(facts, profile, request["boundary_params"]["day_dun"], trace)
    elif scale == "yue_jia":
        derived = yue_jia.derive(facts, EPOCH_OFFSETS[profile], trace)
    else:
        derived = nian_jia.derive(facts, profile, trace)

    state = {
        "chart_id": chart_id,
        "lineage_profile": request["lineage_profile"],
        "boundary_params": copy.deepcopy(request["boundary_params"]),
        "scale": scale,
        **derived,
    }
    return Chart(state, {"chart_id": chart_id, "lineage_profile": request["lineage_profile"], "steps": trace.steps})

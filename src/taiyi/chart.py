"""Request validation, chart_id, and dispatch. Pure: no dates, no astronomy, no I/O."""

import copy
import hashlib
import json
from typing import Any, NamedTuple

from . import nian_jia, shi_jia
from .trace import Trace

PROFILES = ("jinjing_kaiyuan", "tongzong_dade")
SCALES = ("nian_jia", "shi_jia")
ROLLOVERS = ("li_chun", "dong_zhi", "lunar_new_year", "named_sui")
BASES = ("ping_qi", "ding_qi", "named")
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

    if scale == "nian_jia":
        _keys(request["boundary_params"], {"year_rollover"}, "boundary_params")
        _enum(request["boundary_params"]["year_rollover"], "boundary_params.year_rollover", ROLLOVERS)
        facts = request["inputs"]["calendrical_port"]
        _keys(facts, {"sui_year_astronomical", "sui_sexagenary_index"}, "inputs.calendrical_port")
        year = _integer(facts["sui_year_astronomical"], "sui_year_astronomical", -10**9)
        index = _integer(facts["sui_sexagenary_index"], "sui_sexagenary_index", 0, 59)
        e = year + EPOCH_OFFSETS[profile]
        if e < 0:
            raise ValueError(f"sui_year_astronomical: before the epoch (E = {e})")
        if e % 60 != index:
            raise ValueError(
                f"sui_sexagenary_index: {index} contradicts sui_year_astronomical {year} (N2.1)"
            )
    else:
        _keys(request["boundary_params"], {"xia_zhi_basis"}, "boundary_params")
        _enum(request["boundary_params"]["xia_zhi_basis"], "boundary_params.xia_zhi_basis", BASES)
        facts = request["inputs"]["calendrical_port"]
        _keys(
            facts,
            {"day_sexagenary_index", "shi_branch_index", "solar_half"},
            "inputs.calendrical_port",
        )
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
    if scale == "shi_jia":
        derived = shi_jia.derive(request["inputs"]["calendrical_port"], trace)
    else:
        derived = nian_jia.derive(
            request["inputs"]["calendrical_port"], request["lineage_profile"], trace
        )

    state = {
        "chart_id": chart_id,
        "lineage_profile": request["lineage_profile"],
        "boundary_params": copy.deepcopy(request["boundary_params"]),
        "scale": scale,
        **derived,
    }
    return Chart(state, {"chart_id": chart_id, "lineage_profile": request["lineage_profile"], "steps": trace.steps})

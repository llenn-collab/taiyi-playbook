import copy

import pytest

from conftest import annual, hourly
from taiyi.chart import cast


def valid():
    return hourly(26, "yang")


def mutated(level, key, value):
    req = valid()
    if level == "request":
        req[key] = value
    elif level == "facts":
        req["inputs"]["calendrical_port"][key] = value
    else:
        req[level][key] = value
    return req


@pytest.mark.parametrize(
    "level,key,value",
    [
        ("facts", "day_sexagenary_index", 60),
        ("facts", "day_sexagenary_index", True),
        ("facts", "shi_branch_index", 12),
        ("facts", "shi_branch_index", 2.0),
        ("facts", "solar_half", "summer"),
        ("facts", "extra", 1),
        ("boundary_params", "xia_zhi_basis", "true"),
        ("boundary_params", "year_rollover", "dong_zhi"),
        ("inputs", "scale", "fen_jia"),
        ("request", "lineage_profile", "other"),
        ("request", "note", "x"),
    ],
)
def test_rejects_bad_hourly_request(level, key, value):
    with pytest.raises(ValueError, match=key):
        cast(mutated(level, key, value))


@pytest.mark.parametrize(
    "path",
    [
        ("lineage_profile",),
        ("boundary_params",),
        ("inputs",),
        ("boundary_params", "xia_zhi_basis"),
        ("inputs", "scale"),
        ("inputs", "calendrical_port"),
        ("inputs", "calendrical_port", "day_sexagenary_index"),
        ("inputs", "calendrical_port", "shi_branch_index"),
        ("inputs", "calendrical_port", "solar_half"),
    ],
)
def test_rejects_missing_key(path):
    req = valid()
    node = req
    for key in path[:-1]:
        node = node[key]
    del node[path[-1]]
    with pytest.raises(ValueError):
        cast(req)


@pytest.mark.parametrize(
    "level,key,value",
    [
        ("facts", "sui_sexagenary_index", 1),
        ("facts", "sui_year_astronomical", 724.0),
        ("facts", "sui_year_astronomical", True),
        ("boundary_params", "year_rollover", "new_year"),
        ("boundary_params", "xia_zhi_basis", "named"),
    ],
)
def test_rejects_bad_annual_request(level, key, value):
    req = annual(724)
    if level == "facts":
        req["inputs"]["calendrical_port"][key] = value
    else:
        req[level][key] = value
    with pytest.raises(ValueError, match=key):
        cast(req)


def test_rejects_year_before_epoch():
    with pytest.raises(ValueError, match="sui_year_astronomical"):
        cast(annual(-1936557))
    assert cast(annual(-1936556)).state["ji_nian_native"] == 1


def test_cast_leaves_request_alone():
    req = valid()
    before = copy.deepcopy(req)
    chart = cast(req)
    assert req == before
    chart.state["boundary_params"]["xia_zhi_basis"] = "changed"
    assert req == before


def test_rejects_extra_keys_of_mixed_types():
    req = valid()
    req["a"] = req[1] = "x"
    with pytest.raises(ValueError, match="unexpected key a"):
        cast(req)

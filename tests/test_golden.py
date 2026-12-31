import functools
import json
from pathlib import Path

import pytest
from jsonschema import Draft202012Validator

from taiyi.chart import cast

ROOT = Path(__file__).parents[1]
STATE_SCHEMA = Draft202012Validator(
    json.loads((ROOT / "specs/schemas/chart_state.schema.json").read_text())
)
TRACE_SCHEMA = Draft202012Validator(
    json.loads((ROOT / "specs/schemas/derivation_trace.schema.json").read_text())
)
VECTORS = [
    v
    for v in json.loads((ROOT / "tests/golden_vectors.json").read_text())["vectors"]
    if v["scale"] == "shi_jia"
]


@pytest.mark.parametrize("v", VECTORS, ids=lambda v: v["vector_id"])
def test_golden(v):
    chart = cast({k: v[k] for k in ("lineage_profile", "boundary_params", "inputs")})
    assert chart.state["chart_id"] == v["chart_id"]
    for pointer, want in v["expected"].items():
        got = functools.reduce(lambda o, k: o[k], pointer[1:].split("/"), chart.state)
        if want.get("match") == "contains":
            assert set(want["value"]) <= set(got), pointer
        else:
            assert got == want["value"], pointer
    STATE_SCHEMA.validate(chart.state)
    TRACE_SCHEMA.validate(chart.trace)
    assert chart.trace["chart_id"] == chart.state["chart_id"]

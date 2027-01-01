"""The meanings layer quotes the books and leaves the chart alone."""

import json
from datetime import datetime
from pathlib import Path

import yaml

from conftest import annual
from taiyi import birth_request, cast, hourly_request, meanings
from taiyi.cli import main
from taiyi.tables import MEANINGS

ROOT = Path(__file__).parents[1]
REGISTRY = {s["id"] for s in yaml.safe_load((ROOT / "sources/registry.yaml").read_text(encoding="utf-8"))["sources"]}


def test_every_entry_names_a_registered_source():
    ids = [e["id"] for e in MEANINGS["entries"]]
    assert len(ids) == len(set(ids))
    for entry in MEANINGS["entries"]:
        source = MEANINGS["sources"][entry["by"]]
        assert source["source"] in REGISTRY
        assert source["basis"] in {"page_image", "transcription", "manuscript"}
        assert entry["text"] and entry["en"]
        assert sum(k in entry for k in ("when", "has", "empty_palace")) == 1


def test_the_year_630():
    """卷五 n14-n15 reads the same chart the same way: 主算長 and 利以深入; the host holds the larger count."""
    found = {(m["at"], m["text"][:3]) for m in meanings(cast(annual(630, "tongzong_dade")).state)}
    assert ("/board/zhu_suan_chang_duan", "算長者") in found
    assert any(at == "/board/duo_suan" for at, _ in found)


def test_birth_passages_stay_with_births():
    when = datetime.fromisoformat("2031-03-03T03:03+08:00")
    birth = cast(birth_request(when, "nv")).state
    before = json.dumps(birth)
    topics = {m["topic"] for m in meanings(birth)}
    assert topics == {"birth"}
    assert json.dumps(birth) == before
    assert "birth" not in {m["topic"] for m in meanings(cast(hourly_request(when)).state)}


def test_empty_palace_means_no_star_there():
    state = cast(birth_request(datetime.fromisoformat("2031-03-03T03:03+08:00"), "nan")).state
    full = {star["gong"] for star in state["ming"]["xing"].values()}
    told = {m["at"].rsplit("/", 1)[1] for m in meanings(state) if m["at"].startswith("/ming/gong_wei/")}
    covered = {e["empty_palace"] for e in MEANINGS["entries"] if "empty_palace" in e}
    assert told == covered - full


def test_jinjing_year_has_none_of_the_tongzong_passages():
    assert meanings(cast(annual(2027, "jinjing_kaiyuan")).state) == []


def test_cli(capsys):
    assert main(["annual", "2027", "--meanings"]) == 0
    out = json.loads(capsys.readouterr().out)
    assert set(out) == {"chart_state", "meanings"}
    assert {"at", "topic", "text", "en", "source", "passage", "basis"} == set(out["meanings"][0])

"""The repository's rules, as checks. A rule that only lives in prose is not a rule."""

import hashlib
import json
import re
import subprocess
import tokenize
from pathlib import Path

import jsonschema
import pytest
import yaml

ROOT = Path(__file__).parents[1]
BASELINE = "tests/comment_baseline.json"
TRACKED = [
    ROOT / p
    for p in subprocess.check_output(["git", "ls-files", "-co", "--exclude-standard", "-z"], cwd=ROOT, text=True).split("\0")
    if p and (ROOT / p).is_file()
]
TEXT = [p for p in TRACKED if p.suffix in {".md", ".py", ".yaml", ".json"}]
MARKDOWN = [p for p in TEXT if p.suffix == ".md"]


def load(path):
    return yaml.safe_load((ROOT / path).read_text(encoding="utf-8"))


STATE = load("state/RUN_STATE.yaml")
GAPS = load("state/gaps.yaml")["gaps"]
REGISTRY = load("sources/registry.yaml")
ADRS = sorted((ROOT / "adr").glob("ADR-*.md"))
RETIRED = {"ADR-0003", "ADR-0008", "ADR-0009", "ADR-0018"}  # obvious or superseded; the text is in git history


def rel(path):
    return str(path.relative_to(ROOT))


@pytest.mark.parametrize("doc", MARKDOWN, ids=rel)
def test_relative_links_resolve(doc):
    for target in re.findall(r"\]\(([^)#\s]+)(?:#[^)]*)?\)", doc.read_text(encoding="utf-8")):
        if "://" not in target:
            assert (doc.parent / target).exists(), target


def test_source_files_are_unchanged():
    files = [(s["transcription_file"], s["transcription_sha256"]) for s in REGISTRY["sources"] if "transcription_file" in s]
    files += [(d["path"], d["sha256"]) for d in REGISTRY["drop_in_files"]]
    for path, digest in files:
        assert hashlib.sha256((ROOT / path).read_bytes()).hexdigest() == digest, path
    on_disk = {rel(p) for p in TRACKED if p.parts[-2] in ("transcriptions", "drop_in") and p.name != ".gitkeep"}
    assert on_disk == {path for path, _ in files}, "every source file is registered"


def test_cited_ids_exist():
    known = {s["id"] for s in REGISTRY["sources"]} | {g["id"] for g in GAPS} | {p.name[:8] for p in ADRS} | RETIRED
    known |= {e["id"] for e in load("tables/apparatus_criticus.yaml")["entries"]}
    for path in TEXT:
        cited = set(re.findall(r"\b(?:ADR-\d{4}|GAP-\d{3}(?!\d)|APP-\d{3}|(?:SRC|ORC)(?:-[A-Z0-9]+)+)\b", path.read_text(encoding="utf-8")))
        assert cited - known - {"GAP-XXX"} == set(), rel(path)


def test_cited_clauses_exist():
    specs = "".join(p.read_text(encoding="utf-8") for p in (ROOT / "specs").rglob("*.md"))
    defined = {c for bold in re.findall(r"\*\*([KNSRYM]\d+\.\d+(?:–[KNSRYM]\d+\.\d+)?)", specs) for c in bold.split("–")}
    code = "".join(p.read_text(encoding="utf-8") for p in (ROOT / "src").rglob("*.py"))
    assert set(re.findall(r'"([KNSRYM]\d+\.\d+)"', code)) - defined == set()


def test_decisions_are_numbered_and_never_rewritten():
    """A new ADR adds its line: shasum -a 256 ADR-NNNN-*.md >> LOCK (from adr/). Never edit a locked one; supersede it."""
    ids = sorted([p.name[:8] for p in ADRS] + list(RETIRED))
    assert ids == [f"ADR-{n:04}" for n in range(1, len(ids) + 1)], "numbers are never reused"
    locked = dict(reversed(line.split()) for line in (ROOT / "adr/LOCK").read_text().splitlines())
    assert locked == {p.name: hashlib.sha256(p.read_bytes()).hexdigest() for p in ADRS}
    for p in ADRS:
        assert re.search(r"^- Status: (ACCEPTED|IN FORCE)\b", p.read_text(encoding="utf-8"), re.M), p.name


@pytest.mark.parametrize("data, schema", [(STATE, "run_state"), ({"gaps": GAPS}, "gaps")], ids=["run_state", "gaps"])
def test_state_matches_its_schema(data, schema):
    jsonschema.validate(data, json.loads((ROOT / f"state/schemas/{schema}.schema.json").read_text()))


def test_routes_and_baselines_point_at_files():
    assert [g["id"] for g in GAPS] == [f"GAP-{n:03}" for n in range(1, len(GAPS) + 1)]
    for route in load("state/routing.yaml")["routes"]:
        for path in route["read"]:
            assert (ROOT / path).exists(), path
    for baseline in STATE["locked_baselines"].values():
        assert (ROOT / baseline["justification"]).exists()


def test_run_state_agrees_with_the_repo():
    runs = [int(n) for n in re.findall(r"^## RUN-(\d{4})", (ROOT / "state/RUN_LOG.md").read_text(encoding="utf-8"), re.M)]
    last = max(runs)
    assert (STATE["last_run_id"], STATE["next_run_number"]) == (f"RUN-{last:04}", last + 1)

    vectors = json.loads((ROOT / "tests/golden_vectors.json").read_text(encoding="utf-8"))["vectors"]
    metrics = STATE["exit_gate_metrics"]
    assert metrics["golden_vectors_total"] == metrics["golden_vectors_passed"] == len(vectors)
    open_core = [g["id"] for g in GAPS if g["severity"] == "CORE_STRUCTURAL" and g["status"] in ("OPEN", "BLOCKED")]
    assert metrics["open_high_severity_gaps"] == len(open_core)


def test_the_engine_reads_no_prose():
    """Meanings stay in the documents."""
    for path in (ROOT / "src").rglob("*.py"):
        assert "docs/" not in path.read_text(encoding="utf-8"), rel(path)


def comments(path):
    """Comments that say something: tool directives (noqa, type, fmt) do not count."""
    if path.suffix == ".py":
        with path.open("rb") as f:
            found = [t.string for t in tokenize.tokenize(f.readline) if t.type == tokenize.COMMENT]
    else:
        found = re.findall(r"(?:^|\s)(#(?:\s.*)?)$", path.read_text(encoding="utf-8"), re.M)
    return sum(not re.match(r"#!|#\s*(noqa|type:|fmt:)", c) for c in found)


def test_no_new_comments():
    """Say it with a name or a test. The baseline only goes down: after deleting a comment, lower its number."""
    baseline = json.loads((ROOT / BASELINE).read_text())
    code = [p for p in TRACKED if p.suffix in {".py", ".yaml", ".yml", ".toml"} and p.relative_to(ROOT).parts[0] != ".serena"]
    assert {rel(p): n for p in code if (n := comments(p))} == baseline
    merged = subprocess.run(["git", "show", f"origin/main:{BASELINE}"], cwd=ROOT, capture_output=True, text=True)
    if merged.returncode == 0:
        before = json.loads(merged.stdout)
        assert {f: n for f, n in baseline.items() if n > before.get(f, 0)} == {}, "the ratchet only turns one way"

"""`uv run python check.py` runs every check. `... check.py next` says what to work on."""

import subprocess
import sys
from pathlib import Path

import yaml

ROOT = Path(__file__).parent
SEVERITY = ["CORE_STRUCTURAL", "LINEAGE_DISPUTED", "BOUNDARY_PRECISION", "INFORMATIVE"]


def next_gap() -> None:
    state = yaml.safe_load((ROOT / "state/RUN_STATE.yaml").read_text(encoding="utf-8"))
    if state["status"] != "ACTIVE":
        sys.exit(f"{state['status']}: do not start a run")
    gaps = yaml.safe_load((ROOT / "state/gaps.yaml").read_text(encoding="utf-8"))["gaps"]
    todo = sorted((g for g in gaps if g["status"] == "OPEN"), key=lambda g: (SEVERITY.index(g["severity"]), g["id"]))
    if not todo:
        sys.exit("no open gap")
    gap = todo[0]
    print(f"{gap['id']} {gap['severity']} {gap['scale']}\n{gap['summary']}\n")
    routes = yaml.safe_load((ROOT / "state/routing.yaml").read_text(encoding="utf-8"))["routes"]
    for route in routes:
        if gap["id"] in route["topic"] + route["see"]:
            print(f"{route['topic']}: {' '.join(route['read'])} | {route['see']}")


def check() -> None:
    for command in (["ruff", "check", "."], ["mypy"], ["pytest", "-q"]):
        if subprocess.run([sys.executable, "-m", *command], cwd=ROOT).returncode:
            sys.exit(f"failed: {' '.join(command)}")


if __name__ == "__main__":
    next_gap() if sys.argv[1:] == ["next"] else check()

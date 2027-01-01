"""YAML table loading for the kernel and adapters."""

from pathlib import Path

import yaml

# shortcut: works from a repo checkout only, bundle tables/ into the wheel when publishing
TABLE_DIR = Path(__file__).parents[2] / "tables"


def _load(name: str) -> dict:
    return yaml.safe_load((TABLE_DIR / name).read_text(encoding="utf-8"))


CYCLES = _load("kernel_cycles.yaml")
SPIRITS = _load("sixteen_spirits.yaml")["rows"]
SPIRIT_CYCLES = _load("spirit_cycles.yaml")
MING_FA = _load("ming_fa.yaml")
MEANINGS = _load("meanings.yaml")
MEN_JU_JINJING = _load("men_ju_jinjing.yaml")["rows"]
HOST_GATES = {
    (row["tianmu"], row["taiyi_palace"]): row["men_ju_jiang_fa"]
    for row in MEN_JU_JINJING
}

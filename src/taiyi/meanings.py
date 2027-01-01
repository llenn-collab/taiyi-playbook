"""What the books say a chart's results mean (specs/meanings.md). Quotations with their source; never this project's own reading."""

from typing import Any

from .tables import MEANINGS as T


def _at(state: dict[str, Any], pointer: str) -> Any:
    value: Any = state
    for key in pointer[1:].split("/"):
        if not isinstance(value, dict) or key not in value:
            return None
        value = value[key]
    return value


def meanings(state: dict[str, Any]) -> list[dict[str, str]]:
    """Every recorded passage that speaks of something in this ChartState, in table order."""
    found = []
    birth = state["scale"] == "ming_fa"
    for entry in T["entries"]:
        if (entry.get("scale") == "ming_fa") != birth:
            continue
        where = []
        if "empty_palace" in entry:
            if all(star["gong"] != entry["empty_palace"] for star in state["ming"]["xing"].values()):
                where = ["/ming/gong_wei/" + entry["empty_palace"]]
        else:
            for pointer in entry["asked"]:
                value = _at(state, pointer)
                if entry["has"] in (value or []) if "has" in entry else value == entry["when"]:
                    where.append(pointer)
        source = T["sources"][entry["by"]]
        found += [
            {"at": w, "topic": entry["topic"], "text": entry["text"], "en": entry["en"]}
            | {"source": source["source"], "passage": source["at"], "basis": source["basis"]}
            for w in where
        ]
    return found

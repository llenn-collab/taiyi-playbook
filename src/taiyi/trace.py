"""Immutable, ordered derivation ledger."""

from typing import Any

CYCLE_RULES = {"K2.1", "K3.1", "K4.1", "N2.2", "N4.1", "Y2.1", "Y4.1", "R3.1", "R4.1", "S6.1", "S6.2"}
SPIRIT_RULES = {"K5.1", "K6.1", "K6.2", "K11.1", "K11.2", "K13.1"}
# Clauses whose source_id is the 統宗 page scan; K7.2 keeps its transcription reference.
TONGZONG_RULES = {"K9.1", "K9.2", "K9.3", "K9.4", "K9.5", "K11.1", "K11.2", "K13.1", "K13.2", "N4.3", "S6.2", "N7.5", "N7.6", "N7.7", "N7.8", "N7.9", "N7.10", "N7.11"}
MANUSCRIPT_RULES = {"K14.1", "K14.2"}


def _provenance(rule_ref: str) -> str:
    if rule_ref in TONGZONG_RULES or rule_ref[0] in "YR":
        return "SRC-TZ-IA"
    if rule_ref in MANUSCRIPT_RULES:
        return "SRC-TZ-MS-CNTS"
    return "SRC-TZ-SDG-B" if rule_ref == "K7.2" else "SRC-JJ-WS"


class Trace:
    def __init__(self) -> None:
        self.steps: list[dict[str, Any]] = []

    def step(
        self,
        rule_ref: str,
        formula: str,
        inputs: dict[str, Any],
        output: dict[str, Any],
        intermediates: dict[str, Any] | None = None,
        source: str | None = None,
    ) -> dict[str, Any]:
        step: dict[str, Any] = {
            "step_id": len(self.steps) + 1,
            "rule_ref": rule_ref,
            "provenance_ref": source or _provenance(rule_ref),
            "formula": formula,
            "inputs": inputs,
            "output": output,
        }
        if rule_ref in CYCLE_RULES:
            step["table_ref"] = "TBL-KERNEL-CYCLES"
        elif rule_ref in SPIRIT_RULES:
            step["table_ref"] = "TBL-SIXTEEN-SPIRITS"
        elif rule_ref[0] == "M":
            step["table_ref"] = "TBL-MING-FA"
        elif rule_ref.startswith(("N7.", "K14.")):
            step["table_ref"] = "TBL-SPIRIT-CYCLES"
        else:
            step["table_ref"] = None
        if intermediates is not None:
            step["intermediates"] = intermediates
        self.steps.append(step)
        return output

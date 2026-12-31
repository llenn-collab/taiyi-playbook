"""Immutable, ordered derivation ledger."""

from typing import Any

CYCLE_RULES = {"K2.1", "K3.1", "K4.1", "N2.2", "N4.1"}
SPIRIT_RULES = {"K5.1", "K6.1", "K6.2"}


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
    ) -> dict[str, Any]:
        step: dict[str, Any] = {
            "step_id": len(self.steps) + 1,
            "rule_ref": rule_ref,
            "provenance_ref": "SRC-TZ-SDG-B" if rule_ref == "K7.2" else "SRC-JJ-WS",
            "formula": formula,
            "inputs": inputs,
            "output": output,
        }
        if rule_ref in CYCLE_RULES:
            step["table_ref"] = "TBL-KERNEL-CYCLES"
        elif rule_ref in SPIRIT_RULES:
            step["table_ref"] = "TBL-SIXTEEN-SPIRITS"
        else:
            step["table_ref"] = None
        if intermediates is not None:
            step["intermediates"] = intermediates
        self.steps.append(step)
        return output

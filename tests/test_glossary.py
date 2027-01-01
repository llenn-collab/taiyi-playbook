"""Every key and value of the output contract, and every field of the newer tables, resolves in specs/glossary.yaml."""

import json
from pathlib import Path

import yaml

ROOT = Path(__file__).parents[1]
TERMS = yaml.safe_load((ROOT / "specs/glossary.yaml").read_text(encoding="utf-8"))["terms"]
KNOWN = {t["id"] for t in TERMS} | {a for t in TERMS for a in t.get("aliases", [])}


def contract_names(node):
    """Property names, and string values of enum and const, anywhere in a schema."""
    if isinstance(node, dict):
        yield from node.get("properties", {}) if isinstance(node.get("properties"), dict) else ()
        if isinstance(node.get("enum"), list):
            yield from (v for v in node["enum"] if isinstance(v, str))
        if isinstance(node.get("const"), str):
            yield node["const"]
        for value in node.values():
            yield from contract_names(value)
    elif isinstance(node, list):
        for value in node:
            yield from contract_names(value)


def table_fields(node):
    if isinstance(node, dict):
        for key, value in node.items():
            if isinstance(key, str):
                yield key
            yield from table_fields(value)
    elif isinstance(node, list):
        for value in node:
            yield from table_fields(value)


def test_schema_names_resolve():
    schema = json.loads((ROOT / "specs/schemas/chart_state.schema.json").read_text(encoding="utf-8"))
    assert set(contract_names(schema)) - KNOWN == set()


def test_table_fields_resolve():
    for name in ("ming_fa", "spirit_cycles"):
        table = yaml.safe_load((ROOT / f"tables/{name}.yaml").read_text(encoding="utf-8"))
        assert set(table_fields(table)) - KNOWN == set(), name

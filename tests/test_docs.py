"""The reader's documents keep up with the calculator. They are not part of it: nothing in src/ reads them."""

import json
import re
from pathlib import Path

import pytest

from test_glossary import contract_names

ROOT = Path(__file__).parents[1]
DICTIONARY = (ROOT / "docs/DICTIONARY.md").read_text(encoding="utf-8")
DOCS = [p for p in ROOT.rglob("*.md") if not {".venv", "superpowers", ".git"} & set(p.relative_to(ROOT).parts)]


INDEX = DICTIONARY.rsplit("## Index by output name", 1)[1]


def test_every_output_name_is_in_the_dictionary():
    schema = json.loads((ROOT / "specs/schemas/chart_state.schema.json").read_text(encoding="utf-8"))
    assert {n for n in contract_names(schema) if f"| `{n}` |" not in INDEX} == set()


def test_the_dictionary_index_leads_somewhere():
    anchors = re.findall(r'<a id="([^"]+)"></a>', DICTIONARY)
    assert len(anchors) == len(set(anchors))
    targets = set(re.findall(r"\]\(#([^)]+)\)", INDEX))
    assert targets and targets <= set(anchors)


def test_every_quotation_names_its_page():
    quotes = re.findall(r"^> (.+)\n>\n> (.+)$", DICTIONARY, flags=re.M)
    assert len(quotes) > 200
    for text, english in quotes:
        assert re.search(r"\*\((金鏡|統宗|圖書集成 藝術典) .*\d.*\)\*$", english), text


@pytest.mark.parametrize("doc", DOCS, ids=lambda p: str(p.relative_to(ROOT)))
def test_relative_links_resolve(doc):
    for target in re.findall(r"\]\(([^)#\s]+)(?:#[^)]*)?\)", doc.read_text(encoding="utf-8")):
        if "://" not in target:
            assert (doc.parent / target).exists(), target

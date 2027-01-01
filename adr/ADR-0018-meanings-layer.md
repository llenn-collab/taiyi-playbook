# ADR-0018: Meanings live in a document, not in the engine

- Status: ACCEPTED (RUN-0024, 2027-01-01). Decided by Tanish, 2027-01-01 13:20 UTC: "make a seperate document for that, don't add it to the engine".
- Replaces this ADR's first form (RUN-0023), which put 25 quotations in `tables/meanings.yaml` behind a `--meanings` flag. Both are gone.

## Decision
- **D1. The calculator gives results only.** No code, table, schema field or option carries a meaning.
- **D2. Meanings are in [docs/DICTIONARY.md](../docs/DICTIONARY.md)**, a dictionary for a reader of charts, arranged by what the calculator prints.
- **D3. Quotations only.** Each has its book and page and a plain translation. Where none was read the entry says so. The project writes no meaning of its own,
  ranks no passage and combines none.
- **D4. It is kept complete by a test.** `tests/test_docs.py` fails when an output name is missing from the dictionary. The test reads the document; the engine does not.

## Consequences
- `taiyi.meanings()` and `--meanings` no longer exist. They existed only between pull request 4 and the one after it, and were never in a release.
- Charts, `chart_id` and traces are unchanged.
- RUN_STATE's exclusion of `prose_interpretation` stands.

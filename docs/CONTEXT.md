# docs/: for readers

- **Inputs:** `../specs/`, `../state/GAP_REGISTER.md`.

| File | Answers |
|---|---|
| [STATUS.md](STATUS.md) | does a feature work, and its limits |
| [DICTIONARY.md](DICTIONARY.md) | what a result means, in the books' words |
| [COVERAGE.md](COVERAGE.md) | what each part rests on |
| [DELTA_FROM_TRADITION.md](DELTA_FROM_TRADITION.md) | what is left out |
| [DOMAINS.md](DOMAINS.md) | each use the books teach |

- **Process:** one fact, one file; link to it from the others.
- **Check:** `uv run pytest tests/test_docs.py`

# tables/: rules as language-neutral data

- **Inputs:** `../specs/`, `../sources/transcriptions/`.
- **Process:** transcribe; never replace a transcribed value with a computed one. A disagreement between witnesses
  goes in `apparatus_criticus.yaml`, never blended.
- **Outputs:** YAML read by `../src/taiyi/tables.py`. Each file's header names its clause.
- **Check:** `uv run pytest`

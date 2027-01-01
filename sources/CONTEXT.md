# sources/: what the books say

- **Inputs:** a text or page image. A file a person fetched goes in `drop_in/`.
- **Process:** add it to `registry.yaml` (tier, URL, confidence, status); copy the excerpt word for word into
  `transcriptions/`. Candidate worked examples go in `primary_examples_inventory.yaml`.
- **Outputs:** excerpts that specs and ADRs cite by source id.
- **Check:** the registry records a hash for each excerpt file, so a change to one needs a new hash. Never tidy the text.

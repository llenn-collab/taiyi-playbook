# ADR-0018: Meanings are a separate layer of quotations

- Status: ACCEPTED for scope (RUN-0023, 2027-01-01).

## Decision
- A chart holds results only. What a book says a result means lives in `tables/meanings.yaml` and is returned only when asked for.
- Every entry is a quotation with a source, a page and how it was read. The project writes no interpretation, ranks no passage and combines none.
- The ChartState schema, `chart_id` and trace do not know about meanings, so entries can be added or corrected without touching a chart.
- RUN_STATE's exclusion of `prose_interpretation` stands for the calculation; this layer reports prose and does not write it.

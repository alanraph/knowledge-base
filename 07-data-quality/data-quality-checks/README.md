# Data quality checks

[Português](README.pt-BR.md)

## What is it?
Data quality checks turn expectations about schema, completeness, uniqueness and business rules into executable tests.

## When to use it
Place checks at ingestion boundaries and before publishing curated datasets; assign owners and severity.

## Trade-offs and failure modes
Thresholds need context: false alarms create alert fatigue while weak checks miss incidents.

## How to validate
Track failed rows, trends, freshness and alert response time; test checks with intentionally bad data.

## Interview question
**Which checks should block a pipeline versus only alert?**

## Practice
Explain the trade-off in your own words, create a synthetic example, and record one metric before and after a change. See the labs in [`10-labs`](../../10-labs/).

## Further reading
Consult the official documentation for the relevant engine or service and verify behavior against the version you use.

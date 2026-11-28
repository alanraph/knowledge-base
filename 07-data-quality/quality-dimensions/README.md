# Data Quality Dimensions

> Study note | Data Engineering Knowledge Base | Last reviewed: 2026-11

## Core concept

Quality rules should be tied to decisions and SLAs. Common dimensions include completeness, validity, uniqueness, consistency, timeliness and accuracy.

## Practical example

For a payment feed, validate non-null transaction IDs, unique event keys, nonnegative amounts and freshness below an agreed threshold.

## Trade-offs and failure modes

Row count alone is weak evidence of quality. Track baseline drift, quarantine bad records, define severity and distinguish upstream incidents from downstream symptoms.

## How to validate

1. Write down a measurable hypothesis before changing the system.
2. Capture a baseline (execution time, bytes scanned, failures, or model metrics).
3. Change one variable at a time and repeat on representative input.
4. Document observed outcomes and conditions under which the conclusion does not apply.

## Interview practice

- Explain **data quality dimensions** in 90 seconds.
- Describe a real failure mode and how you would diagnose it.
- What evidence would convince you to choose a different approach?

## Further reading

- Consult the official documentation of the relevant engine, service or format.
- Validate assumptions against the version running in your environment.

**Note:** Examples are educational and do not contain production or employer data.

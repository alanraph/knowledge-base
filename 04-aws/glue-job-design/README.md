# AWS Glue Job Design

> Study note | Data Engineering Knowledge Base | Last reviewed: 2026-11

## Core concept

Glue runs managed Spark workloads. A robust job separates extraction, transformation, validation and publication, with explicit run parameters and predictable output paths.

## Practical example

Parameterize processing date, source version and destination. Log row counts and rejected records. Use IAM least privilege and encrypt data at rest.

## Trade-offs and failure modes

Bookmarks track eligible source progress, but do not replace idempotency or a deliberate backfill strategy. Retrying a write without partition replacement can duplicate data.

## How to validate

1. Write down a measurable hypothesis before changing the system.
2. Capture a baseline (execution time, bytes scanned, failures, or model metrics).
3. Change one variable at a time and repeat on representative input.
4. Document observed outcomes and conditions under which the conclusion does not apply.

## Interview practice

- Explain **aws glue job design** in 90 seconds.
- Describe a real failure mode and how you would diagnose it.
- What evidence would convince you to choose a different approach?

## Further reading

- Consult the official documentation of the relevant engine, service or format.
- Validate assumptions against the version running in your environment.

**Note:** Examples are educational and do not contain production or employer data.

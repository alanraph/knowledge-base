# Data Contracts

> Study note | Data Engineering Knowledge Base | Last reviewed: 2026-11

## Core concept

A data contract makes producer-consumer expectations explicit: schema, semantics, ownership, freshness, quality and change policy.

## Practical example

For an orders dataset, define order_id as non-null and unique, status as an enumerated value, and delivery SLA as a measurable freshness target.

## Trade-offs and failure modes

A schema check alone is not a contract. Include business meaning, versioning, compatibility rules, escalation contacts and monitoring ownership.

## How to validate

1. Write down a measurable hypothesis before changing the system.
2. Capture a baseline (execution time, bytes scanned, failures, or model metrics).
3. Change one variable at a time and repeat on representative input.
4. Document observed outcomes and conditions under which the conclusion does not apply.

## Interview practice

- Explain **data contracts** in 90 seconds.
- Describe a real failure mode and how you would diagnose it.
- What evidence would convince you to choose a different approach?

## Further reading

- Consult the official documentation of the relevant engine, service or format.
- Validate assumptions against the version running in your environment.

**Note:** Examples are educational and do not contain production or employer data.

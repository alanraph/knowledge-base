# Data Skew in Apache Spark

> Study note | Data Engineering Knowledge Base | Last reviewed: 2026-11

## Core concept

Data skew happens when a few partitions receive disproportionately more records or computation, leaving most executors idle while stragglers run.

## Practical example

Inspect Spark UI task duration, shuffle read bytes and partition sizes. Investigate hot keys, null keys and skewed joins.

## Trade-offs and failure modes

Adaptive Query Execution may split skewed shuffle partitions. Salting distributes hot keys but complicates joins and increases data volume. Broadcasting a genuinely small side can avoid shuffle.

## How to validate

1. Write down a measurable hypothesis before changing the system.
2. Capture a baseline (execution time, bytes scanned, failures, or model metrics).
3. Change one variable at a time and repeat on representative input.
4. Document observed outcomes and conditions under which the conclusion does not apply.

## Interview practice

- Explain **data skew in apache spark** in 90 seconds.
- Describe a real failure mode and how you would diagnose it.
- What evidence would convince you to choose a different approach?

## Further reading

- Consult the official documentation of the relevant engine, service or format.
- Validate assumptions against the version running in your environment.

**Note:** Examples are educational and do not contain production or employer data.

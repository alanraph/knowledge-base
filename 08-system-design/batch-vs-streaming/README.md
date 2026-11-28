# Batch vs Streaming

> Study note | Data Engineering Knowledge Base | Last reviewed: 2026-11

## Core concept

Batch processes bounded datasets; streaming processes events continuously or in micro-batches. The right choice follows latency, cost and correctness requirements.

## Practical example

A dashboard refreshed at 9 AM may need only a scheduled batch. Fraud alerts with second-level latency may justify streaming and stateful processing.

## Trade-offs and failure modes

Event time differs from processing time. Late events, deduplication, checkpointing, replay and backpressure must be specified before promising low latency.

## How to validate

1. Write down a measurable hypothesis before changing the system.
2. Capture a baseline (execution time, bytes scanned, failures, or model metrics).
3. Change one variable at a time and repeat on representative input.
4. Document observed outcomes and conditions under which the conclusion does not apply.

## Interview practice

- Explain **batch vs streaming** in 90 seconds.
- Describe a real failure mode and how you would diagnose it.
- What evidence would convince you to choose a different approach?

## Further reading

- Consult the official documentation of the relevant engine, service or format.
- Validate assumptions against the version running in your environment.

**Note:** Examples are educational and do not contain production or employer data.

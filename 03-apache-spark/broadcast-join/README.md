# Broadcast Joins

> Study note | Data Engineering Knowledge Base | Last reviewed: 2026-11

## Core concept

A broadcast hash join copies the smaller join side to executors, avoiding shuffle of the larger input. Spark can choose it automatically or through a hint.

## Practical example

Use explain() to confirm BroadcastHashJoin and measure executor memory and execution time. Compare with sort-merge join on representative data.

## Trade-offs and failure modes

Broadcast is not always faster: a large broadcast may exhaust executor memory or exceed timeout. Do not assume every small table is safe without measuring serialized size.

## How to validate

1. Write down a measurable hypothesis before changing the system.
2. Capture a baseline (execution time, bytes scanned, failures, or model metrics).
3. Change one variable at a time and repeat on representative input.
4. Document observed outcomes and conditions under which the conclusion does not apply.

## Interview practice

- Explain **broadcast joins** in 90 seconds.
- Describe a real failure mode and how you would diagnose it.
- What evidence would convince you to choose a different approach?

## Further reading

- Consult the official documentation of the relevant engine, service or format.
- Validate assumptions against the version running in your environment.

**Note:** Examples are educational and do not contain production or employer data.

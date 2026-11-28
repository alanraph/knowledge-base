# Dimensional Modeling

> Study note | Data Engineering Knowledge Base | Last reviewed: 2026-11

## Core concept

A star schema separates facts (measurable events) from dimensions (business context). Grain defines exactly what one fact row represents.

## Practical example

A sales fact table at order-item grain contains order_id, item_id, product_key, date_key, quantity and net_amount. Product and date are dimensions.

## Trade-offs and failure modes

Changing the grain without documenting it produces double counting. Slowly changing dimension type 2 preserves historical attribute values using effective dates.

## How to validate

1. Write down a measurable hypothesis before changing the system.
2. Capture a baseline (execution time, bytes scanned, failures, or model metrics).
3. Change one variable at a time and repeat on representative input.
4. Document observed outcomes and conditions under which the conclusion does not apply.

## Interview practice

- Explain **dimensional modeling** in 90 seconds.
- Describe a real failure mode and how you would diagnose it.
- What evidence would convince you to choose a different approach?

## Further reading

- Consult the official documentation of the relevant engine, service or format.
- Validate assumptions against the version running in your environment.

**Note:** Examples are educational and do not contain production or employer data.

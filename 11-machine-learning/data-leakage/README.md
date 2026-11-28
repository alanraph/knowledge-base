# Data Leakage

> Study note | Data Engineering Knowledge Base | Last reviewed: 2026-11

## Core concept

Leakage occurs when training uses information unavailable at prediction time or information derived from the target inappropriately.

## Practical example

For credit-risk prediction, a feature recorded after the credit decision must not appear in training. Use time-aware splits and fit preprocessing only on training folds.

## Trade-offs and failure modes

Excellent offline metrics may hide leakage. Audit feature availability timestamps, joins and target encoding carefully.

## How to validate

1. Write down a measurable hypothesis before changing the system.
2. Capture a baseline (execution time, bytes scanned, failures, or model metrics).
3. Change one variable at a time and repeat on representative input.
4. Document observed outcomes and conditions under which the conclusion does not apply.

## Interview practice

- Explain **data leakage** in 90 seconds.
- Describe a real failure mode and how you would diagnose it.
- What evidence would convince you to choose a different approach?

## Further reading

- Consult the official documentation of the relevant engine, service or format.
- Validate assumptions against the version running in your environment.

**Note:** Examples are educational and do not contain production or employer data.

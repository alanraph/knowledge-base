# S3 data lake layout

[Português](README.pt-BR.md)

## What is it?
Object storage can organize raw, validated and curated datasets; partition paths and table formats affect query cost and maintenance.

## When to use it
Choose consistent naming, access controls, encryption, retention and ownership per dataset.

## Trade-offs and failure modes
Too many small files increase listing and query overhead; excessive partition granularity creates operational cost.

## How to validate
Measure scanned bytes, object counts, file sizes, freshness and access failures.

## Interview question
**Why is S3 folder structure not a substitute for a table format?**

## Practice
Explain the trade-off in your own words, create a synthetic example, and record one metric before and after a change. See the labs in [`10-labs`](../../10-labs/).

## Further reading
Consult the official documentation for the relevant engine or service and verify behavior against the version you use.

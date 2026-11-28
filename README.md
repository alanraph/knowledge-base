# Data Engineering Knowledge Base

**Bilingual technical notes (English / Português) | Data Engineering · AWS · Spark · Architecture · ML · MLOps · RAG**

This is a living collection of practical explanations, design trade-offs, runnable examples and interview prompts. English is the default language; open `README.pt-BR.md` for Portuguese.

## Start here

| Topic | English | Português |
|---|---|---|
| Dimensional Modeling | [Read](01-fundamentals/data-modeling/README.md) | [Ler](01-fundamentals/data-modeling/README.pt-BR.md) |
| SQL Window Functions | [Read](02-python-sql/sql-window-functions/README.md) | [Ler](02-python-sql/sql-window-functions/README.pt-BR.md) |
| Data Skew in Apache Spark | [Read](03-apache-spark/data-skew/README.md) | [Ler](03-apache-spark/data-skew/README.pt-BR.md) |
| Broadcast Joins | [Read](03-apache-spark/broadcast-join/README.md) | [Ler](03-apache-spark/broadcast-join/README.pt-BR.md) |
| AWS Glue Job Design | [Read](04-aws/glue-job-design/README.md) | [Ler](04-aws/glue-job-design/README.pt-BR.md) |
| Athena Partitioning | [Read](04-aws/athena-partitioning/README.md) | [Ler](04-aws/athena-partitioning/README.pt-BR.md) |
| Apache Iceberg Fundamentals | [Read](05-data-architecture/apache-iceberg/README.md) | [Ler](05-data-architecture/apache-iceberg/README.pt-BR.md) |
| Data Contracts | [Read](05-data-architecture/data-contracts/README.md) | [Ler](05-data-architecture/data-contracts/README.pt-BR.md) |
| Idempotent Pipelines | [Read](06-orchestration/idempotent-pipelines/README.md) | [Ler](06-orchestration/idempotent-pipelines/README.pt-BR.md) |
| Data Quality Dimensions | [Read](07-data-quality/quality-dimensions/README.md) | [Ler](07-data-quality/quality-dimensions/README.pt-BR.md) |
| Batch vs Streaming | [Read](08-system-design/batch-vs-streaming/README.md) | [Ler](08-system-design/batch-vs-streaming/README.pt-BR.md) |
| Data Leakage | [Read](11-machine-learning/data-leakage/README.md) | [Ler](11-machine-learning/data-leakage/README.pt-BR.md) |
| MLOps Lifecycle | [Read](12-mlops-and-llms/mlops-lifecycle/README.md) | [Ler](12-mlops-and-llms/mlops-lifecycle/README.pt-BR.md) |
| RAG Pipelines | [Read](12-mlops-and-llms/rag-pipelines/README.md) | [Ler](12-mlops-and-llms/rag-pipelines/README.pt-BR.md) |

## Hands-on labs

- [`10-labs/data-quality`](10-labs/data-quality/): pure-Python checks.
- [`10-labs/spark-joins`](10-labs/spark-joins/): compare Spark join strategies (requires PySpark).
- [`10-labs/rag-retrieval`](10-labs/rag-retrieval/): small educational retrieval demo; **not a full production RAG stack**.
- [`03-apache-spark/broadcast-join/example.py`](03-apache-spark/broadcast-join/example.py): inspect a broadcast join physical plan.
- [`02-python-sql/sql-window-functions/latest_per_customer.sql`](02-python-sql/sql-window-functions/latest_per_customer.sql): deterministic window query.

## Run checks

```bash
python -m pip install pytest
python -m pytest -q
```

Spark examples require a separate compatible Java + PySpark environment. No cloud credentials are required for the pure-Python tests.

## Editorial principles

1. Explain *why*, not just *what*.
2. State trade-offs, failure modes and validation methods.
3. Use synthetic examples only; never publish proprietary or confidential data.
4. Cite primary documentation and validate version-sensitive details before production use.
5. A note is a starting point for experimentation, not a claim of production certification.

See [ROADMAP](ROADMAP.md) and [CONTRIBUTING](CONTRIBUTING.md).

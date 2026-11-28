# Spark joins lab

Create a synthetic large dataset and a small lookup table, compare regular and broadcast joins, and inspect the physical plan.

```bash
python 10-labs/spark-joins/benchmark.py
```

Record elapsed time and the `explain()` output. Results vary by Spark version, data size and machine; this is a teaching lab, not a general benchmark.

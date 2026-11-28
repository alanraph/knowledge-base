from time import perf_counter
from pyspark.sql import SparkSession
from pyspark.sql.functions import broadcast

spark = SparkSession.builder.master("local[2]").appName("join-lab").getOrCreate()
spark.conf.set("spark.sql.autoBroadcastJoinThreshold", -1)
large = spark.range(200_000).selectExpr("id", "id % 100 AS key")
small = spark.range(100).selectExpr("id AS key", "concat('category-', id) AS label")

for name, df in [("regular", large.join(small, "key")),
                 ("broadcast", large.join(broadcast(small), "key"))]:
    print(f"\n{name} physical plan:")
    df.explain()
    started = perf_counter()
    print(name, "rows:", df.count(), "seconds:", round(perf_counter() - started, 3))
spark.stop()

from pyspark.sql import SparkSession
from pyspark.sql.functions import broadcast

spark = SparkSession.builder.master("local[2]").appName("broadcast-demo").getOrCreate()
orders = spark.createDataFrame([(1, 10), (2, 20), (3, 10)], ["order_id", "product_id"])
products = spark.createDataFrame([(10, "Book"), (20, "Pen")], ["product_id", "name"])
joined = orders.join(broadcast(products), "product_id")
joined.explain(True)
joined.show()
spark.stop()

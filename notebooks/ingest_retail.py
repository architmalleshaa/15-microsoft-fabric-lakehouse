# Fabric notebook source
from pyspark.sql import functions as F
from delta.tables import DeltaTable

SOURCE_PATH = "Files/landing/online_retail.csv"
BRONZE_TABLE = "retail_bronze"
SILVER_TABLE = "retail_sales"
QUARANTINE_TABLE = "retail_quarantine"

raw = (spark.read.option("header", True).option("inferSchema", True).csv(SOURCE_PATH)
       .withColumn("source_file", F.input_file_name())
       .withColumn("ingested_at", F.current_timestamp()))
raw.write.format("delta").mode("overwrite").option("overwriteSchema", "true").saveAsTable(BRONZE_TABLE)

valid = (raw.filter(F.col("InvoiceNo").isNotNull() & F.col("StockCode").isNotNull() &
                    (F.col("Quantity") > 0) & (F.col("UnitPrice") >= 0))
         .withColumn("line_revenue", F.round(F.col("Quantity") * F.col("UnitPrice"), 2))
         .dropDuplicates(["InvoiceNo", "StockCode", "CustomerID", "InvoiceDate"]))
invalid = raw.subtract(valid.drop("line_revenue"))
invalid.write.format("delta").mode("overwrite").option("overwriteSchema", "true").saveAsTable(QUARANTINE_TABLE)

if spark.catalog.tableExists(SILVER_TABLE):
    target = DeltaTable.forName(spark, SILVER_TABLE)
    condition = "target.InvoiceNo = source.InvoiceNo AND target.StockCode = source.StockCode AND target.CustomerID <=> source.CustomerID AND target.InvoiceDate = source.InvoiceDate"
    (target.alias("target").merge(valid.alias("source"), condition)
        .whenMatchedUpdateAll().whenNotMatchedInsertAll().execute())
else:
    valid.write.format("delta").mode("overwrite").saveAsTable(SILVER_TABLE)

metrics = {"source_rows": raw.count(), "valid_rows": valid.count(), "quarantine_rows": invalid.count(),
           "silver_rows": spark.table(SILVER_TABLE).count()}
assert metrics["source_rows"] == metrics["valid_rows"] + metrics["quarantine_rows"]
display(spark.createDataFrame([metrics]))

# Databricks notebook source
# MAGIC %run "./00_ config"

# COMMAND ----------

from pyspark.sql import functions as F

raw_df = spark.read.option("header", True).schema(churn_schema).csv(RAW_FILE)

bronze_df = (raw_df
             .withColumn("_ingest_ts", F.current_timestamp()).withColumn("_source_file", F.col("_metadata.file_path")))

bronze_df.write.format("delta").mode("overwrite").saveAsTable(BRONZE)
assert spark.table(BRONZE).count() == EXPECTED_ROWS

# COMMAND ----------

# MAGIC %sql
# MAGIC DESCRIBE HISTORY workspace.churn.bronze_churn

# COMMAND ----------

# MAGIC %sql
# MAGIC SELECT Contract, COUNT(*) FROM workspace.churn.bronze_churn GROUP BY Contract;

# COMMAND ----------

# MAGIC %sql
# MAGIC DELETE FROM workspace.churn.bronze_churn WHERE Contract = 'Yes';
# MAGIC
# MAGIC

# COMMAND ----------

# MAGIC %sql
# MAGIC SELECT COUNT(*) FROM workspace.churn.bronze_churn;
# MAGIC DESCRIBE HISTORY workspace.churn.bronze_churn;

# COMMAND ----------

# MAGIC %sql
# MAGIC
# MAGIC RESTORE TABLE workspace.churn.bronze_churn TO VERSION AS OF 0;
# MAGIC SELECT COUNT(*) FROM workspace.churn.bronze_churn;
# Databricks notebook source
# MAGIC %md
# MAGIC # Creating a merged Silver table
# MAGIC
# MAGIC - Use a view, which can be considered equivalent of .createOrReplaceTempView in dataframes.
# MAGIC - I've unioned the data from two dataframes here, created a single column - `source_seq_ts` as field to sequence the updates.
# MAGIC - Used AUTO CDC with SCD type 2, when merging the data.
# MAGIC

# COMMAND ----------

from pyspark import pipelines as dp
from pyspark.sql.functions import *


@dp.view
def union_view():
  active_events_df = (
    spark.readStream.table("bronze_active_package_event")
    .withColumn("source_seq_ts", col("vds_timestamp"))
    .drop("created_ts")
  )

  fxg_events_df = (
    spark.readStream.table("bronze_fxg_commit_event")
    .withColumn("source_seq_ts", col("scan_timestamp"))
    .drop("created_ts")
  )
  # Union by name, allowing missing columns to be filled with nulls
  unioned_df = active_events_df.unionByName(fxg_events_df, allowMissingColumns=True)
  return unioned_df


dp.create_streaming_table("silver_htm_source_event")

dp.create_auto_cdc_flow(
  target = "silver_htm_source_event",
  source = "union_view",
  keys = ["track_id"],
  sequence_by = col("source_seq_ts"),
  ignore_null_updates = True,
  except_column_list = ["source_seq_ts"],
  stored_as_scd_type = 2
)

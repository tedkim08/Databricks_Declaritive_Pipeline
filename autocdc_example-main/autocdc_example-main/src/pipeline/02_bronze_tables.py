# Databricks notebook source
# MAGIC %md
# MAGIC ## Create Bronze streaming tables from the source
# MAGIC
# MAGIC - Here we are persisting the raw data from EH sources as bronze tables. 
# MAGIC - Persisting the data from the source with minimal transformation could be helpful when we have to reprocess data. Data will be there in EH data only for configured retention duration which is usually 7 days.
# MAGIC - Keep the transformation minimal
# MAGIC - Add metadata fields like when the event was processed and written to the bronze table.

# COMMAND ----------

# Import modules
from pyspark import pipelines as dp
from pyspark.sql.functions import *
from pyspark.sql.types import *

# COMMAND ----------

# MAGIC %md
# MAGIC ## Create a bronze tables

# COMMAND ----------

@dp.table(
  name = "bronze_active_package_event",
  comment="Bronze table where all active package events are persisted, source EventHub"
)
def bronze_active_package_event():
  df = (
    spark.readStream.table("eh_active_package_event_view")
    .withColumn("created_ts", current_timestamp())
  )
  return df

# COMMAND ----------

@dp.table(
  name = "bronze_fxg_commit_event",
  comment="Bronze table where all fxg commit events are persisted, source EventHub"
)
def bronze_fxg_commit_event():
  df = (
    spark.readStream.table("eh_fxg_commit_event_view")
    .withColumn("created_ts", current_timestamp())
  )
  return df

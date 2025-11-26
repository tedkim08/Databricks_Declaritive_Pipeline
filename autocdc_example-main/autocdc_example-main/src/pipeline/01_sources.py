# Databricks notebook source
# Import modules
from pyspark import pipelines as dp
from pyspark.sql.functions import *
from pyspark.sql.types import *

# COMMAND ----------

# MAGIC %md
# MAGIC ## Define views for sources. 
# MAGIC - This is optional.I have done this just to show it as a seperate box in the pipeline graph.
# MAGIC - In this prototype i have used delta tables as a source, you will replace it with EH. 
# MAGIC - the function should return a dataframe.

# COMMAND ----------

src_active_package_event_table = "bharath_periyasamy.fedex.acitive_package_event"
src_fxg_commit_table = "bharath_periyasamy.fedex.fxg_commit_event"

# COMMAND ----------

@dp.view
def eh_active_package_event_view():
  df = spark.readStream.table(src_active_package_event_table)
  return df 

# COMMAND ----------

@dp.view
def eh_fxg_commit_event_view():
  df = spark.readStream.table(src_fxg_commit_table)
  return df

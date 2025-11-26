-- Databricks notebook source
-- MAGIC %md
-- MAGIC # Data Simulation
-- MAGIC
-- MAGIC - Notebook to simulate data arrival and test merge scenarios.

-- COMMAND ----------

INSERT INTO bharath_periyasamy.fedex.acitive_package_event (track_id, shipper_id, origin_id, destination_id, vds_timestamp)
  VALUES
    ('TRACK123', 'SHIPPER1', 'ORIGIN1', 'DEST1', current_timestamp()),
    ('TRACK456', 'SHIPPER2', 'ORIGIN2', 'DEST2', current_timestamp());

-- INSERT INTO bharath_periyasamy.fedex.acitive_package_event (track_id, shipper_id, origin_id, destination_id, vds_timestamp)
--   VALUES
--     ('TRACK789', 'SHIPPER3', 'ORIGIN3', 'DEST3', current_timestamp())

-- COMMAND ----------

INSERT INTO bharath_periyasamy.fedex.fxg_commit_event (track_id, commit_dt, scan_timestamp)
  VALUES
    ('TRACK123', current_date() + INTERVAL 1 DAY, current_timestamp()),
    ('TRACK456', current_date() + INTERVAL 2 DAY, current_timestamp());


-- INSERT INTO bharath_periyasamy.fedex.fxg_commit_event (track_id, commit_dt, scan_timestamp)
--   VALUES
--     ('TRACK789', current_date() + INTERVAL 3 DAY, current_timestamp());

-- COMMAND ----------

-- MAGIC %md
-- MAGIC ## Check the data in source tables

-- COMMAND ----------

select * from bharath_periyasamy.fedex.acitive_package_event order by vds_timestamp desc;

-- COMMAND ----------

select * from bharath_periyasamy.fedex.fxg_commit_event order by scan_timestamp desc;

-- COMMAND ----------

select * from bharath_periyasamy.fedex.silver_htm_source_event 
where `__END_AT` is null;

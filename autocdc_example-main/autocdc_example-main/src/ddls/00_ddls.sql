-- Databricks notebook source
-- MAGIC %python
-- MAGIC # Create 2 delta tables with below columns
-- MAGIC
-- MAGIC # table 1: active_package_event
-- MAGIC # Columns: bharath_periyasamy.fedex.acitive_package_event
-- MAGIC #   1. track_id string
-- MAGIC #   2. shipper_id string 
-- MAGIC #   3. origin_id string
-- MAGIC #   4. destination_id string
-- MAGIC #   5. vds_timestamp timestamp
-- MAGIC
-- MAGIC # table 2: bharath_periyasamy.fedex.fxg_commit_event
-- MAGIC # Columns:
-- MAGIC #   1. track_id string
-- MAGIC #   2. commit_dt date
-- MAGIC #   3. scan_timestamp timestamp
-- MAGIC

-- COMMAND ----------

-- Create a catalog
CREATE CATALOG IF NOT EXISTS bharath_periyasamy;

-- Create a schema
CREATE SCHEMA IF NOT EXISTS bharath_periyasamy.fedex;

-- Create table 1: bharath_periyasamy.fedex.acitive_package_event
CREATE OR REPLACE TABLE bharath_periyasamy.fedex.acitive_package_event (
  track_id STRING,
  shipper_id STRING,
  origin_id STRING,
  destination_id STRING,
  vds_timestamp TIMESTAMP
) USING DELTA;

-- Create table 2: bharath_periyasamy.fedex.fxg_commit_event

CREATE OR REPLACE TABLE bharath_periyasamy.fedex.fxg_commit_event (
  track_id STRING,
  commit_dt DATE,
  scan_timestamp TIMESTAMP
) USING DELTA;

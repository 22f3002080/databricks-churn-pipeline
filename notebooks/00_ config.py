# Databricks notebook source
from pyspark.sql import functions as F
from pyspark.sql.types import *

CATALOG = "workspace"
SCHEMA = "churn"
RAW_FILE = f"/Volumes/workspace/churn/raw/WA_Fn-UseC_-Telco-Customer-Churn.csv"

churn_schema = StructType([
    StructField("customerID", StringType()),
    StructField("gender", StringType()),
    StructField("SeniorCitizen", IntegerType()),
    StructField("Partner", StringType()),
    StructField("Dependents", StringType()),
    StructField("tenure", IntegerType()),
    StructField("PhoneService", StringType()),
    StructField("MultipleLines", StringType()),
    StructField("InterntService", StringType()),
    StructField("OnlineSecurity", StringType()),
    StructField("OnlineBackup", StringType()),
    StructField("DeviceProtection", StringType()),
    StructField("TechSupport", StringType()),
    StructField("SteamingTV", StringType()),
    StructField("Contract", StringType()),
    StructField("PaperlessBuilding", StringType()),
    StructField("PaymentMethod", StringType()),
    StructField("MonthlyCharges", DoubleType()),
    StructField("TotalCharges", StringType()), #kept a s string on purpose: it has blanks
    StructField("Churn", StringType())
    
])

df = spark.read.option("header", True).schema(churn_schema).csv(RAW_FILE)
df.printSchema()

# COMMAND ----------

BRONZE = f"{CATALOG}.{SCHEMA}.bronze_churn"
EXPECTED_ROWS = 7043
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

print(df.count()) #total no of rows

# COMMAND ----------

print(df.select("customerID").distinct().count()) #total no of unique customer #all cutomer in this dataset are unique

# COMMAND ----------

df.groupBy("Churn").count().show() # grouping by churn chance of how many customer may leave

# COMMAND ----------

df.filter(F.trim("TotalCharges") == "").count()  # total no of blank values in totalcharges column

# COMMAND ----------

df.select("tenure", "MonthlyCharges").describe().show() # all details about tenure column  usch as its count, mean, etc.)

# COMMAND ----------

df.groupBy("Contract").count().show() # grouping by contract (Yes/No/No internet service)
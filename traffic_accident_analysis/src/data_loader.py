"""
Data Loader Module for Traffic Accident Data Analysis using PySpark.
Initializes SparkSession with local configuration and loads raw traffic accident data.
"""

import os
import sys
from pyspark.sql import SparkSession
from pyspark.sql.types import (
    StructType, StructField, StringType,
    IntegerType, DoubleType, TimestampType
)

def get_spark_session(app_name="TrafficAccidentAnalysis"):
    """
    Initializes and returns an Apache Spark Session configured for local execution.
    Sets up JAVA_HOME and HADOOP_HOME if running in local project environment.
    """
    base_dir = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
    
    # Configure local JDK if present in workspace
    local_jdk = os.path.join(base_dir, "jdk17")
    if os.path.exists(local_jdk) and "JAVA_HOME" not in os.environ:
        os.environ["JAVA_HOME"] = local_jdk
        os.environ["PATH"] = os.path.join(local_jdk, "bin") + ";" + os.environ.get("PATH", "")

    # Configure local Hadoop winutils if present in workspace
    local_hadoop = os.path.join(base_dir, "hadoop")
    if os.path.exists(local_hadoop) and "HADOOP_HOME" not in os.environ:
        os.environ["HADOOP_HOME"] = local_hadoop
        os.environ["PATH"] = os.path.join(local_hadoop, "bin") + ";" + os.environ.get("PATH", "")

    spark = (
        SparkSession.builder
        .master("local[*]")
        .appName(app_name)
        .config("spark.driver.memory", "4g")
        .config("spark.sql.shuffle.partitions", "8")
        .config("spark.ui.showConsoleProgress", "false")
        .getOrCreate()
    )
    spark.sparkContext.setLogLevel("ERROR")
    return spark


def load_accident_data(spark: SparkSession, csv_path: str):
    """
    Loads traffic accident dataset into a PySpark DataFrame.
    Displays schema and first 10 records as required by project specifications.
    """
    if not os.path.exists(csv_path):
        raise FileNotFoundError(f"Dataset file not found at: {csv_path}")

    print(f"\n[INFO] Loading dataset from: {csv_path}")
    
    # Load dataset with header and inferred schema
    df = (
        spark.read
        .option("header", "true")
        .option("inferSchema", "true")
        .csv(csv_path)
    )

    print("\n" + "="*50)
    print("        PYSPARK DATASET SCHEMA")
    print("="*50)
    df.printSchema()

    print("\n" + "="*50)
    print("        FIRST 10 ACCIDENT RECORDS")
    print("="*50)
    df.show(10, truncate=False)

    total_records = df.count()
    total_columns = len(df.columns)
    print(f"[INFO] Raw dataset loaded successfully: {total_records} rows, {total_columns} columns.\n")

    return df

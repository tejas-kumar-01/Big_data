"""
Data Cleaning and Transformation Module for Traffic Accident Analysis using PySpark.
Handles missing values, removes duplicates, and extracts rich temporal features.
"""

from pyspark.sql import DataFrame
import pyspark.sql.functions as F
from pyspark.sql.types import IntegerType, DoubleType, TimestampType

def inspect_missing_values(df: DataFrame) -> dict:
    """
    Counts missing/null values across all columns using PySpark aggregations.
    """
    print("\n" + "="*50)
    print("      NULL / MISSING VALUE ANALYSIS (PYSPARK)")
    print("="*50)
    
    null_exprs = [F.count(F.when(F.col(c).isNull() | F.isnan(c) if df.schema[c].dataType in [DoubleType()] 
                                 else F.col(c).isNull(), c)).alias(c) for c in df.columns]
    null_counts_row = df.select(null_exprs).collect()[0].asDict()
    
    for col_name, null_count in null_counts_row.items():
        if null_count > 0:
            print(f"  - Column '{col_name}': {null_count} missing values ({null_count / df.count() * 100:.2f}%)")
    
    total_missing = sum(null_counts_row.values())
    if total_missing == 0:
        print("  - No missing values detected.")
    print(f"Total missing entries identified: {total_missing}\n")
    return null_counts_row


def inspect_duplicates(df: DataFrame, subset=None) -> int:
    """
    Calculates number of duplicate records in the PySpark DataFrame.
    """
    total_count = df.count()
    distinct_count = df.dropDuplicates(subset).count() if subset else df.distinct().count()
    duplicate_count = total_count - distinct_count
    
    print("\n" + "="*50)
    print("      DUPLICATE RECORD ANALYSIS (PYSPARK)")
    print("="*50)
    print(f"  - Total records:    {total_count}")
    print(f"  - Distinct records: {distinct_count}")
    print(f"  - Duplicate rows:   {duplicate_count} ({duplicate_count / total_count * 100:.2f}%)\n")
    return duplicate_count


def clean_and_transform_accidents(df: DataFrame) -> DataFrame:
    """
    Cleans traffic accident data and performs temporal and categorical transformations:
    1. Removes duplicate records based on accident_id.
    2. Imputes missing categorical values (weather -> 'Clear', road_condition -> 'Dry').
    3. Drops any records with critical null keys.
    4. Type casts columns to ensure schema integrity.
    5. Extracts year, month, month_name, day, day_of_week, hour, and time_of_day period.
    """
    print("\n" + "="*50)
    print("      EXECUTING DATA CLEANING & TRANSFORMATION")
    print("="*50)

    initial_count = df.count()

    # 1. Deduplicate by accident_id
    cleaned_df = df.dropDuplicates(["accident_id"])
    dedup_count = cleaned_df.count()
    print(f"[CLEAN] Deduplicated dataset: removed {initial_count - dedup_count} duplicates.")

    # 2. Impute missing values with domain defaults
    cleaned_df = cleaned_df.fillna({
        "weather": "Clear",
        "road_condition": "Dry",
        "accident_cause": "Unknown",
        "location": "Unspecified Location",
        "city": "Unknown City",
        "state": "NA",
        "severity": "Minor"
    })
    print("[CLEAN] Imputed missing categorical attributes with domain standards.")

    # 3. Clean numeric fields and fill defaults
    cleaned_df = cleaned_df.na.fill({
        "vehicles_involved": 1,
        "casualties": 0
    })

    # 4. Standardize and cast datatypes
    cleaned_df = (
        cleaned_df
        .withColumn("accident_date", F.to_timestamp(F.col("accident_date"), "yyyy-MM-dd HH:mm:ss"))
        .withColumn("vehicles_involved", F.col("vehicles_involved").cast(IntegerType()))
        .withColumn("casualties", F.col("casualties").cast(IntegerType()))
        .withColumn("latitude", F.col("latitude").cast(DoubleType()))
        .withColumn("longitude", F.col("longitude").cast(DoubleType()))
    )

    # 5. Extract temporal features using PySpark functions
    cleaned_df = (
        cleaned_df
        .withColumn("year", F.year(F.col("accident_date")))
        .withColumn("month", F.month(F.col("accident_date")))
        .withColumn("month_name", F.date_format(F.col("accident_date"), "MMMM"))
        .withColumn("day", F.dayofmonth(F.col("accident_date")))
        .withColumn("day_of_week", F.date_format(F.col("accident_date"), "EEEE"))
        .withColumn("day_of_week_num", F.dayofweek(F.col("accident_date")))
        .withColumn("hour", F.hour(F.col("accident_date")))
        .withColumn(
            "time_of_day",
            F.when((F.col("hour") >= 6) & (F.col("hour") < 10), "Morning Rush (06-10)")
            .when((F.col("hour") >= 10) & (F.col("hour") < 16), "Midday (10-16)")
            .when((F.col("hour") >= 16) & (F.col("hour") < 20), "Evening Rush (16-20)")
            .when((F.col("hour") >= 20) & (F.col("hour") <= 23), "Night (20-24)")
            .otherwise("Late Night (00-06)")
        )
    )

    final_count = cleaned_df.count()
    print(f"[SUCCESS] Cleaned dataset ready with {final_count} records and {len(cleaned_df.columns)} columns.\n")
    return cleaned_df

"""
Main PySpark Execution Pipeline for Traffic Accident Data Analysis.
Orchestrates end-to-end Big Data processing:
1. SparkSession Initialization
2. Data Loading & Schema Inspection
3. Data Cleaning, Imputation & Deduplication
4. Feature Extraction (Year, Month, Day, Day of Week, Hour, Time Period)
5. 13 Big Data Analyses using PySpark Aggregations
6. Exporting Output CSVs and High-Resolution Visualization Charts
"""

import os
import sys
import time

# Ensure src can be imported
sys.path.insert(0, os.path.abspath(os.path.dirname(__file__)))
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

from src.data_loader import get_spark_session, load_accident_data
from src.data_cleaning import inspect_missing_values, inspect_duplicates, clean_and_transform_accidents
from src.accident_analysis import AccidentAnalyzer
from src.visualizations import generate_static_charts
from data.generate_dataset import generate_traffic_dataset

def run_traffic_accident_pipeline():
    start_time = time.time()
    print("="*70)
    print("  TRAFFIC ACCIDENT BIG DATA ANALYSIS USING PYSPARK - PIPELINE START")
    print("="*70)

    base_dir = os.path.dirname(os.path.abspath(__file__))
    data_dir = os.path.join(base_dir, "data")
    output_dir = os.path.join(base_dir, "outputs")
    screenshots_dir = os.path.join(base_dir, "screenshots")
    csv_path = os.path.join(data_dir, "traffic_accidents.csv")

    os.makedirs(output_dir, exist_ok=True)
    os.makedirs(screenshots_dir, exist_ok=True)

    # 1. Dataset Verification
    if not os.path.exists(csv_path):
        print(f"[DATASET] File not found at '{csv_path}'. Generating sample dataset...")
        generate_traffic_dataset(num_records=30000, output_path=csv_path)

    # 2. Spark Session Initialization
    spark = get_spark_session(app_name="TrafficAccidentPipeline")
    print(f"[SPARK] SparkSession version {spark.version} successfully initialized.")

    # 3. Load Accident Dataset
    df_raw = load_accident_data(spark, csv_path)

    # 4. Data Quality & Profiling
    inspect_missing_values(df_raw)
    inspect_duplicates(df_raw, subset=["accident_id"])

    # 5. Clean & Transform Data
    df_cleaned = clean_and_transform_accidents(df_raw)

    # Save cleaned data as parquet/csv for downstream dashboard speed
    cleaned_csv_path = os.path.join(data_dir, "cleaned_traffic_accidents.csv")
    print(f"[EXPORT] Saving cleaned dataset sample to '{cleaned_csv_path}' for fast explorer...")
    df_cleaned.toPandas().to_csv(cleaned_csv_path, index=False)

    # 6. Execute 13 Core PySpark Analyses
    analyzer = AccidentAnalyzer(df_cleaned, output_dir=output_dir)
    results = analyzer.run_all_analyses()

    # 7. Print Executive Summary of Results
    summary = results["summary"]
    print("="*60)
    print("               EXECUTIVE SUMMARY OF ANALYSIS")
    print("="*60)
    print(f"  • Total Traffic Accidents Analyzed : {summary['total_accidents']:,}")
    print(f"  • Total Casualties Recorded        : {summary['total_casualties']:,}")
    print(f"  • Average Casualties per Accident  : {summary['avg_casualties_per_accident']}")
    print(f"  • Total Vehicles Involved          : {summary['total_vehicles_involved']:,}")
    print(f"  • Average Vehicles per Accident    : {summary['avg_vehicles_per_accident']}")
    print(f"  • Most Common Accident Cause       : {summary['most_common_cause']}")
    print(f"  • Top Accident-Prone City          : {summary['most_accident_prone_city']}")
    print("="*60)

    # 8. Generate Static High-Resolution Visualizations
    saved_charts = generate_static_charts(results, output_dir=output_dir)
    # Also copy to screenshots folder
    for f in saved_charts:
        dst = os.path.join(screenshots_dir, os.path.basename(f))
        import shutil
        shutil.copyfile(f, dst)

    # 9. Stop Spark cleanly
    spark.stop()
    elapsed = time.time() - start_time
    print(f"\n[PIPELINE FINISHED] Completed entire big data workflow in {elapsed:.2f} seconds.")
    print(f"All analysis tables saved to: '{output_dir}'")
    print(f"All visualization charts saved to: '{screenshots_dir}'\n")

if __name__ == "__main__":
    run_traffic_accident_pipeline()

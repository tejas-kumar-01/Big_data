"""
Accident Analysis Module using PySpark.
Performs 13 core Big Data analytical operations strictly using PySpark aggregations,
groupings, filtering, and sorting, without any Machine Learning models.
"""

import os
import pandas as pd
from pyspark.sql import DataFrame
import pyspark.sql.functions as F

class AccidentAnalyzer:
    def __init__(self, df: DataFrame, output_dir: str = "traffic_accident_analysis/outputs"):
        self.df = df
        self.output_dir = output_dir
        os.makedirs(self.output_dir, exist_ok=True)

    # 1. Total number of traffic accidents and overall summary
    def get_overall_summary(self) -> dict:
        total_accidents = self.df.count()
        agg_row = self.df.select(
            F.sum("casualties").alias("total_casualties"),
            F.avg("casualties").alias("avg_casualties"),
            F.max("casualties").alias("max_casualties"),
            F.sum("vehicles_involved").alias("total_vehicles"),
            F.avg("vehicles_involved").alias("avg_vehicles"),
            F.max("vehicles_involved").alias("max_vehicles")
        ).collect()[0]

        top_cause_row = (
            self.df.groupBy("accident_cause")
            .count()
            .orderBy(F.desc("count"))
            .first()
        )
        top_cause = top_cause_row["accident_cause"] if top_cause_row else "N/A"
        top_city = self.df.groupBy("city").count().orderBy(F.desc("count")).first()["city"]

        summary = {
            "total_accidents": total_accidents,
            "total_casualties": int(agg_row["total_casualties"] or 0),
            "avg_casualties_per_accident": round(float(agg_row["avg_casualties"] or 0), 2),
            "max_casualties_in_accident": int(agg_row["max_casualties"] or 0),
            "total_vehicles_involved": int(agg_row["total_vehicles"] or 0),
            "avg_vehicles_per_accident": round(float(agg_row["avg_vehicles"] or 0), 2),
            "max_vehicles_in_accident": int(agg_row["max_vehicles"] or 0),
            "most_common_cause": top_cause,
            "most_accident_prone_city": top_city
        }
        return summary

    # 2. Accidents by year
    def analyze_by_year(self) -> pd.DataFrame:
        res = (
            self.df.groupBy("year")
            .agg(
                F.count("accident_id").alias("accident_count"),
                F.sum("casualties").alias("total_casualties"),
                F.sum("vehicles_involved").alias("total_vehicles")
            )
            .orderBy("year")
        )
        pdf = res.toPandas()
        pdf.to_csv(os.path.join(self.output_dir, "01_accidents_by_year.csv"), index=False)
        return pdf

    # 3. Accidents by month
    def analyze_by_month(self) -> pd.DataFrame:
        month_order = ["January", "February", "March", "April", "May", "June", 
                       "July", "August", "September", "October", "November", "December"]
        res = (
            self.df.groupBy("month", "month_name")
            .agg(
                F.count("accident_id").alias("accident_count"),
                F.sum("casualties").alias("total_casualties")
            )
            .orderBy("month")
        )
        pdf = res.toPandas()
        pdf.to_csv(os.path.join(self.output_dir, "02_accidents_by_month.csv"), index=False)
        return pdf

    # 4. Accidents by day of the week
    def analyze_by_day_of_week(self) -> pd.DataFrame:
        day_mapping = {1: "Sunday", 2: "Monday", 3: "Tuesday", 4: "Wednesday", 
                       5: "Thursday", 6: "Friday", 7: "Saturday"}
        res = (
            self.df.groupBy("day_of_week_num", "day_of_week")
            .agg(
                F.count("accident_id").alias("accident_count"),
                F.sum("casualties").alias("total_casualties")
            )
            .orderBy("day_of_week_num")
        )
        pdf = res.toPandas()
        pdf.to_csv(os.path.join(self.output_dir, "03_accidents_by_day_of_week.csv"), index=False)
        return pdf

    # 5. Accidents by time of day (hour and time periods)
    def analyze_by_hour(self) -> pd.DataFrame:
        res = (
            self.df.groupBy("hour")
            .agg(
                F.count("accident_id").alias("accident_count"),
                F.sum("casualties").alias("total_casualties")
            )
            .orderBy("hour")
        )
        pdf = res.toPandas()
        pdf.to_csv(os.path.join(self.output_dir, "04_accidents_by_hour.csv"), index=False)
        return pdf

    def analyze_by_time_period(self) -> pd.DataFrame:
        res = (
            self.df.groupBy("time_of_day")
            .agg(
                F.count("accident_id").alias("accident_count"),
                F.sum("casualties").alias("total_casualties")
            )
            .orderBy(F.desc("accident_count"))
        )
        pdf = res.toPandas()
        pdf.to_csv(os.path.join(self.output_dir, "05_accidents_by_time_period.csv"), index=False)
        return pdf

    # 6. Accidents by location and city
    def analyze_by_city(self) -> pd.DataFrame:
        res = (
            self.df.groupBy("city", "state")
            .agg(
                F.count("accident_id").alias("accident_count"),
                F.sum("casualties").alias("total_casualties"),
                F.sum("vehicles_involved").alias("total_vehicles"),
                F.avg("latitude").alias("avg_lat"),
                F.avg("longitude").alias("avg_lon")
            )
            .orderBy(F.desc("accident_count"))
        )
        pdf = res.toPandas()
        pdf.to_csv(os.path.join(self.output_dir, "06_accidents_by_city.csv"), index=False)
        return pdf

    # 7. Accidents by weather conditions
    def analyze_by_weather(self) -> pd.DataFrame:
        total = self.df.count()
        res = (
            self.df.groupBy("weather")
            .agg(
                F.count("accident_id").alias("accident_count"),
                F.sum("casualties").alias("total_casualties"),
                F.avg("casualties").alias("avg_casualties")
            )
            .orderBy(F.desc("accident_count"))
        )
        pdf = res.toPandas()
        pdf["percentage"] = (pdf["accident_count"] / total * 100).round(2)
        pdf.to_csv(os.path.join(self.output_dir, "07_accidents_by_weather.csv"), index=False)
        return pdf

    # 8. Accidents by road conditions
    def analyze_by_road_condition(self) -> pd.DataFrame:
        total = self.df.count()
        res = (
            self.df.groupBy("road_condition")
            .agg(
                F.count("accident_id").alias("accident_count"),
                F.sum("casualties").alias("total_casualties"),
                F.avg("casualties").alias("avg_casualties")
            )
            .orderBy(F.desc("accident_count"))
        )
        pdf = res.toPandas()
        pdf["percentage"] = (pdf["accident_count"] / total * 100).round(2)
        pdf.to_csv(os.path.join(self.output_dir, "08_accidents_by_road_condition.csv"), index=False)
        return pdf

    # 9. Accidents by severity
    def analyze_by_severity(self) -> pd.DataFrame:
        total = self.df.count()
        res = (
            self.df.groupBy("severity")
            .agg(
                F.count("accident_id").alias("accident_count"),
                F.sum("casualties").alias("total_casualties"),
                F.avg("vehicles_involved").alias("avg_vehicles")
            )
            .orderBy(F.desc("accident_count"))
        )
        pdf = res.toPandas()
        pdf["percentage"] = (pdf["accident_count"] / total * 100).round(2)
        pdf.to_csv(os.path.join(self.output_dir, "09_accidents_by_severity.csv"), index=False)
        return pdf

    # 10. Most common causes of accidents
    def analyze_by_cause(self) -> pd.DataFrame:
        total = self.df.count()
        res = (
            self.df.groupBy("accident_cause")
            .agg(
                F.count("accident_id").alias("accident_count"),
                F.sum("casualties").alias("total_casualties"),
                F.sum("vehicles_involved").alias("total_vehicles")
            )
            .orderBy(F.desc("accident_count"))
        )
        pdf = res.toPandas()
        pdf["percentage"] = (pdf["accident_count"] / total * 100).round(2)
        pdf.to_csv(os.path.join(self.output_dir, "10_accidents_by_cause.csv"), index=False)
        return pdf

    # 11. Number of vehicles involved
    def analyze_by_vehicles_involved(self) -> pd.DataFrame:
        res = (
            self.df.groupBy("vehicles_involved")
            .agg(
                F.count("accident_id").alias("accident_count"),
                F.sum("casualties").alias("total_casualties")
            )
            .orderBy("vehicles_involved")
        )
        pdf = res.toPandas()
        pdf.to_csv(os.path.join(self.output_dir, "11_accidents_by_vehicles.csv"), index=False)
        return pdf

    # 12. Casualties and accident statistics
    def analyze_casualties_stats(self) -> pd.DataFrame:
        res = (
            self.df.groupBy("casualties")
            .agg(
                F.count("accident_id").alias("accident_count"),
                F.avg("vehicles_involved").alias("avg_vehicles")
            )
            .orderBy("casualties")
        )
        pdf = res.toPandas()
        pdf.to_csv(os.path.join(self.output_dir, "12_casualties_distribution.csv"), index=False)
        return pdf

    # 13. Top 10 accident-prone locations
    def analyze_top_10_locations(self) -> pd.DataFrame:
        res = (
            self.df.groupBy("location", "city", "state")
            .agg(
                F.count("accident_id").alias("accident_count"),
                F.sum("casualties").alias("total_casualties"),
                F.avg("vehicles_involved").alias("avg_vehicles")
            )
            .orderBy(F.desc("accident_count"))
            .limit(10)
        )
        pdf = res.toPandas()
        pdf["location_label"] = pdf["location"] + " (" + pdf["city"] + ", " + pdf["state"] + ")"
        pdf.to_csv(os.path.join(self.output_dir, "13_top_10_locations.csv"), index=False)
        return pdf

    # Heatmap matrix data: Day of week vs Hour
    def get_day_hour_heatmap_data(self) -> pd.DataFrame:
        res = (
            self.df.groupBy("day_of_week", "hour")
            .count()
            .toPandas()
        )
        days = ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"]
        pivot_df = res.pivot(index="day_of_week", columns="hour", values="count").fillna(0)
        # Reindex days
        pivot_df = pivot_df.reindex([d for d in days if d in pivot_df.index])
        pivot_df.to_csv(os.path.join(self.output_dir, "14_day_hour_heatmap.csv"))
        return pivot_df

    # Severity by Cause Cross-tabulation
    def get_severity_by_cause(self) -> pd.DataFrame:
        res = (
            self.df.groupBy("accident_cause", "severity")
            .count()
            .toPandas()
        )
        pivot_df = res.pivot(index="accident_cause", columns="severity", values="count").fillna(0)
        pivot_df.to_csv(os.path.join(self.output_dir, "15_severity_by_cause.csv"))
        return pivot_df

    def run_all_analyses(self) -> dict:
        """
        Executes all 13 analyses sequentially via PySpark and exports all summary tables.
        """
        print("\n" + "="*50)
        print("  EXECUTING ALL 13 PYSPARK ACCIDENT ANALYSES")
        print("="*50)
        
        results = {
            "summary": self.get_overall_summary(),
            "year": self.analyze_by_year(),
            "month": self.analyze_by_month(),
            "day_of_week": self.analyze_by_day_of_week(),
            "hour": self.analyze_by_hour(),
            "time_period": self.analyze_by_time_period(),
            "city": self.analyze_by_city(),
            "weather": self.analyze_by_weather(),
            "road_condition": self.analyze_by_road_condition(),
            "severity": self.analyze_by_severity(),
            "cause": self.analyze_by_cause(),
            "vehicles": self.analyze_by_vehicles_involved(),
            "casualties": self.analyze_casualties_stats(),
            "top_10_locations": self.analyze_top_10_locations(),
            "day_hour_heatmap": self.get_day_hour_heatmap_data(),
            "severity_by_cause": self.get_severity_by_cause()
        }
        print(f"[SUCCESS] Completed all 13 analyses. Output files saved in: {self.output_dir}\n")
        return results

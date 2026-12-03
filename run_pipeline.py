"""
Root Launcher for Traffic Accident Big Data Analysis Pipeline.
"""
import os
import sys

base_dir = os.path.dirname(os.path.abspath(__file__))
project_dir = os.path.join(base_dir, "traffic_accident_analysis")
sys.path.insert(0, project_dir)

from traffic_accident_analysis.run_pipeline import run_traffic_accident_pipeline

if __name__ == "__main__":
    run_traffic_accident_pipeline()

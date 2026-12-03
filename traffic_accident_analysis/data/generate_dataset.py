"""
Dataset Generator for Traffic Accident Data Analysis Project.
Generates realistic traffic accident records spanning multiple years,
cities, road conditions, weather conditions, causes, and severities,
including realistic coordinates and synthetic missing/duplicate records
to demonstrate PySpark data cleaning.
"""

import os
import random
import pandas as pd
import numpy as np
from datetime import datetime, timedelta

def generate_traffic_dataset(num_records=30000, output_path="traffic_accidents.csv"):
    np.random.seed(42)
    random.seed(42)

    # City configurations: (City, State, Base_Lat, Base_Lon)
    cities_config = [
        ("New York", "NY", 40.7128, -74.0060),
        ("Los Angeles", "CA", 34.0522, -118.2437),
        ("Chicago", "IL", 41.8781, -87.6298),
        ("Houston", "TX", 29.7604, -95.3698),
        ("Phoenix", "AZ", 33.4484, -112.0740),
        ("Philadelphia", "PA", 39.9526, -75.1652),
        ("San Antonio", "TX", 29.4241, -98.4936),
        ("San Diego", "CA", 32.7157, -117.1611),
        ("Dallas", "TX", 32.7767, -96.7970),
        ("Austin", "TX", 30.2672, -97.7431),
        ("Seattle", "WA", 47.6062, -122.3321),
        ("Denver", "CO", 39.7392, -104.9903),
        ("Boston", "MA", 42.3601, -71.0589),
        ("Atlanta", "GA", 33.7490, -84.3880),
        ("Miami", "FL", 25.7617, -80.1918)
    ]

    street_templates = [
        "Main St & 5th Ave", "Broadway & 42nd St", "Interstate 95 Exit 15",
        "Market St & 8th St", "Michigan Ave & Wacker Dr", "Sunset Blvd & Vine St",
        "Interstate 10 Mile 85", "Peachtree St NE & 10th St", "Biscayne Blvd & 14th St",
        "Pike St & 4th Ave", "Colfax Ave & Speer Blvd", "Boylston St & Tremont St",
        "Highway 101 Junction 4", "Grand Ave & 1st St", "Oak St & Elm St",
        "Airport Blvd & 12th St", "River Rd & Bridge St", "Pine St & 7th Ave",
        "Industrial Pkwy Mile 3", "University Ave & College St"
    ]

    weather_list = ["Clear", "Rain", "Fog", "Snow", "Overcast", "Thunderstorm", "Sleet", "Hail"]
    weather_weights = [0.45, 0.22, 0.08, 0.10, 0.08, 0.04, 0.02, 0.01]

    road_conditions = ["Dry", "Wet", "Icy", "Snowy", "Under Construction", "Flooded", "Muddy"]
    road_weights = [0.60, 0.22, 0.07, 0.05, 0.03, 0.02, 0.01]

    severity_list = ["Minor", "Moderate", "Severe", "Fatal"]
    severity_weights = [0.55, 0.28, 0.13, 0.04]

    causes_list = [
        "Speeding", "Distracted Driving", "Driving Under Influence",
        "Reckless Driving", "Bad Weather", "Running Red Light",
        "Vehicle Defect", "Tailgating", "Fatigue", "Road Hazard"
    ]
    causes_weights = [0.22, 0.20, 0.14, 0.12, 0.10, 0.08, 0.05, 0.04, 0.03, 0.02]

    # Generate dates across 2021, 2022, 2023, 2024
    start_date = datetime(2021, 1, 1, 0, 0, 0)
    end_date = datetime(2024, 12, 31, 23, 59, 59)
    total_seconds = int((end_date - start_date).total_seconds())

    records = []
    print(f"Generating {num_records} synthetic traffic accident records...")

    for i in range(1, num_records + 1):
        accident_id = f"ACC-{start_date.year + (i % 4)}-{i:06d}"
        
        # Random date with peak accident hours (morning 7-9 AM, evening 4-7 PM, weekend nights)
        rand_sec = random.randint(0, total_seconds)
        dt = start_date + timedelta(seconds=rand_sec)
        
        # Adjust hour weighting realistically towards rush hours
        if random.random() < 0.40:
            peak_hour = random.choice([7, 8, 9, 16, 17, 18, 19, 21, 22, 23])
            dt = dt.replace(hour=peak_hour)

        city_info = random.choice(cities_config)
        city, state, base_lat, base_lon = city_info
        
        # Slight coordinate jitter within city bounds (~5-10 miles)
        lat = base_lat + np.random.normal(0, 0.04)
        lon = base_lon + np.random.normal(0, 0.04)
        
        location = random.choice(street_templates)
        weather = np.random.choice(weather_list, p=weather_weights)
        
        # Correlate road conditions with weather
        if weather in ["Rain", "Thunderstorm"]:
            road = np.random.choice(["Wet", "Flooded", "Dry"], p=[0.75, 0.15, 0.10])
        elif weather in ["Snow", "Sleet", "Hail"]:
            road = np.random.choice(["Snowy", "Icy", "Wet"], p=[0.55, 0.35, 0.10])
        else:
            road = np.random.choice(road_conditions, p=road_weights)

        cause = np.random.choice(causes_list, p=causes_weights)
        severity = np.random.choice(severity_list, p=severity_weights)

        # Vehicles & casualties correlation with severity
        if severity == "Minor":
            vehicles = random.choice([1, 2, 2, 2, 3])
            casualties = random.choice([0, 0, 0, 1])
        elif severity == "Moderate":
            vehicles = random.choice([1, 2, 2, 3, 3, 4])
            casualties = random.choice([1, 1, 2, 2, 3])
        elif severity == "Severe":
            vehicles = random.choice([2, 2, 3, 3, 4, 5])
            casualties = random.choice([1, 2, 2, 3, 4, 5])
        else:  # Fatal
            vehicles = random.choice([2, 3, 4, 5, 6])
            casualties = random.choice([1, 2, 3, 4, 6, 8])

        records.append({
            "accident_id": accident_id,
            "accident_date": dt.strftime("%Y-%m-%d %H:%M:%S"),
            "location": location,
            "city": city,
            "state": state,
            "weather": weather,
            "road_condition": road,
            "severity": severity,
            "vehicles_involved": vehicles,
            "casualties": casualties,
            "accident_cause": cause,
            "latitude": round(lat, 5),
            "longitude": round(lon, 5)
        })

    df = pd.DataFrame(records)

    # Inject ~1% synthetic null values to demonstrate PySpark data cleaning
    null_indices = np.random.choice(df.index, size=int(0.015 * len(df)), replace=False)
    for idx in null_indices[:len(null_indices)//2]:
        df.at[idx, "road_condition"] = None
    for idx in null_indices[len(null_indices)//2:]:
        df.at[idx, "weather"] = None

    # Inject ~0.5% synthetic duplicate records
    dup_rows = df.sample(n=int(0.005 * len(df)), random_state=42)
    df = pd.concat([df, dup_rows], ignore_index=True)

    os.makedirs(os.path.dirname(output_path), exist_ok=True)
    df.to_csv(output_path, index=False)
    print(f"Dataset successfully created at '{output_path}' with {len(df)} records (including duplicates and missing values).")
    return output_path

if __name__ == "__main__":
    generate_traffic_dataset(num_records=30000, output_path="traffic_accident_analysis/data/traffic_accidents.csv")

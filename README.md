<<<<<<< HEAD
# Traffic Accident Data Analysis Using PySpark & Streamlit 🚦

A distributed Big Data analytics project built with **Apache Spark (PySpark)**, **Pandas**, and **Streamlit**. This project performs large-scale data cleaning, feature engineering, and multi-dimensional traffic accident pattern analysis across years, months, days, peak hours, locations, weather, road conditions, causes, and severity levels without any predictive or machine learning models.

---

## 🌟 Key Features

- **Distributed Big Data Ingestion**: Seamlessly ingests large traffic accident datasets using Apache Spark DataFrames.
- **Data Quality & Cleansing Engine**:
  - Automated missing and null value profiling across all columns.
  - Key-based deduplication on `accident_id`.
  - Missing value imputation using domain heuristics.
  - Strict type casting and schema validation.
- **Temporal Feature Engineering**:
  - Extracts `year`, `month`, `month_name`, `day`, `day_of_week`, `day_of_week_num`, `hour`, and categorizes commute intervals (`time_of_day`).
- **13 Exhaustive Analytical PySpark Queries**:
  1. Total traffic accident count and aggregate metrics.
  2. Yearly accident trajectories.
  3. Monthly seasonal distributions.
  4. Weekly day-of-week patterns.
  5. 24-Hour diurnal cycles and peak rush hour detection.
  6. City and state comparative analysis.
  7. Weather condition impact.
  8. Road surface condition distributions.
  9. Severity level breakdowns (Minor, Moderate, Severe, Fatal).
  10. Top contributing accident causes.
  11. Multi-vehicle collision distributions.
  12. Casualty statistics (total, average, maximum).
  13. Top 10 high-risk accident-prone intersection/corridor hotspots.
  - Day vs Hour density heatmap matrix and Severity-by-Cause cross-tabulation.
- **Modern Luxury Dashboard**:
  - Dark Blue & Royal Purple aesthetic with glowing glassmorphic KPI cards.
  - Interactive Plotly charts with custom colorways.
  - 3D PyDeck spatial map visualization of accident clusters.
  - Full-featured Data Explorer with multi-column filtering, text search, and CSV export.
  - PySpark architectural overview page.

---

## 📂 Project Directory Structure

```
traffic_accident_analysis/
│
├── app.py                            # Interactive Streamlit Dashboard application
├── run_pipeline.py                   # End-to-end PySpark batch pipeline executor
├── capture_dashboard_screenshots.py  # Headless browser automated screenshot capturer
├── requirements.txt                  # Python dependencies
├── README.md                         # Project documentation
├── PROJECT_REPORT.md                 # Detailed project report
│
├── data/                             # Dataset storage
│   ├── generate_dataset.py           # Synthetic high-fidelity dataset generator
│   ├── traffic_accidents.csv         # Raw traffic accident records (30,000+ rows)
│   └── cleaned_traffic_accidents.csv # Cleaned & transformed dataset
│
├── src/                              # Core modular source code
│   ├── __init__.py                   # Package initialization
│   ├── data_loader.py                # SparkSession & CSV ingestion
│   ├── data_cleaning.py              # Profiling, deduplication, imputation & feature engineering
│   ├── accident_analysis.py          # 13 PySpark analytical queries & metric aggregations
│   └── visualizations.py             # Plotly & Matplotlib/Seaborn charting engines
│
├── outputs/                          # PySpark analysis result CSVs & high-res static charts
│   ├── 01_accidents_by_year.csv
│   ├── 02_accidents_by_month.csv
│   ├── 03_accidents_by_day_of_week.csv
│   ├── 04_accidents_by_hour.csv
│   ├── ...
│   └── *.png
│
└── screenshots/                      # Actual screenshots of execution & Streamlit dashboard
    ├── dashboard_01_overview.png
    ├── dashboard_02_trends.png
    ├── dashboard_03_locations.png
    ├── dashboard_04_conditions.png
    ├── dashboard_05_explorer.png
    └── dashboard_06_pyspark.png
```

---

## 💻 Windows Execution & Installation Guide

### Prerequisites
1. **Python 3.10+** (Tested on Python 3.14).
2. **Java JDK 11 or 17 LTS**:
   - The project includes portable OpenJDK 17 in `jdk17/` for zero-install Windows execution.
   - Alternatively, install via `winget install Microsoft.OpenJDK.17` or Oracle JDK.
3. **Hadoop Winutils**:
   - The project automatically resolves `hadoop/bin/winutils.exe` and `hadoop.dll` in the workspace root.

### Step 1: Install Dependencies
Open PowerShell or Command Prompt in the project folder and run:
```powershell
pip install -r requirements.txt
```

### Step 2: Run the PySpark Data Processing Pipeline
Execute the full PySpark batch processing pipeline to ingest data, clean records, run all 13 analyses, and export analytical outputs:
```powershell
python run_pipeline.py
```

### Step 3: Launch the Streamlit Interactive Dashboard
Start the web dashboard on your local browser:
```powershell
streamlit run app.py
```
The dashboard will open automatically at `http://localhost:8501`.
=======
# 🚗 US Traffic Accident Data Analysis Using PySpark

## 📌 Project Overview

This project focuses on analyzing US traffic accident data using **Apache PySpark** in Google Colab.

The main objective is to explore traffic accident patterns, understand the factors associated with accidents, identify accident-prone periods and locations, and visualize important insights from the dataset.

The project uses distributed data processing techniques to handle a large traffic accident dataset efficiently.

## 🎯 Project Objectives

- Analyze traffic accidents across different US states.
- Understand accident severity distribution.
- Identify accident patterns based on time and day.
- Examine weather conditions during accidents.
- Analyze road-related factors associated with accidents.
- Explore temperature, humidity, visibility, and wind speed.
- Clean and preprocess the dataset.
- Generate visualizations to understand accident trends.

## 🛠️ Technologies Used

| Technology | Purpose |
|---|---|
| Python | Programming language |
| Apache PySpark | Large-scale data processing |
| Google Colab | Development environment |
| Pandas | Data handling |
| Matplotlib | Data visualization |
| NumPy | Numerical operations |

## 📂 Dataset

**Dataset Name:** US_Accidents_Dec21_updated.csv

The dataset contains US traffic accident records with information such as:

- Accident severity
- Start and end time
- State and location
- Weather conditions
- Temperature
- Humidity
- Pressure
- Visibility
- Wind speed
- Precipitation
- Traffic signals
- Junctions and crossings
- Sunrise and sunset information

## ⚙️ Project Workflow

### 1. Environment Setup
- Initialize the PySpark environment.
- Create a Spark session.
- Upload the accident dataset into Google Colab.

### 2. Data Loading
- Import the CSV dataset using PySpark.
- Enable header recognition.
- Automatically identify column data types.
- Display sample records and dataset structure.

### 3. Data Exploration
- Examine the dataset schema.
- Calculate total records and columns.
- Identify missing values.
- Generate descriptive statistics.
- Identify duplicate records.

### 4. Traffic Accident Analysis

The following analysis is performed:

- Accident severity analysis.
- State-wise accident distribution.
- Weather condition analysis.
- Hourly accident distribution.
- Traffic signal analysis.
- Temperature analysis.
- Sunrise and sunset accident distribution.
- Day-wise accident analysis.
- Visibility and wind speed analysis.
- Road infrastructure analysis.
- Accident date range analysis.

### 5. Data Cleaning and Preprocessing

- Remove duplicate records.
- Convert numerical columns into appropriate data types.
- Convert date and time columns into timestamp format.
- Validate numerical values.
- Handle invalid and missing data.

### 6. Data Visualization

Generate graphical representations using Matplotlib:

- Accidents by severity.
- Accidents by hour of the day.
- Top 10 states with the most accidents.
- Top 10 weather conditions during accidents.

### 7. Additional Data Analysis

Create additional columns to understand accident patterns:

- Accident hour
- Accident day
- Accident month
- Accident year
- Weekend identification
- Accident duration in minutes

## 📊 Key Analysis Areas

| Analysis | Description |
|---|---|
| Severity Analysis | Distribution of accidents by severity |
| Time Analysis | Accidents during different hours |
| Location Analysis | Accident distribution across states |
| Weather Analysis | Weather conditions during accidents |
| Road Analysis | Traffic signals, junctions, crossings and railway factors |
| Environmental Analysis | Temperature, humidity, visibility and wind speed |
| Duration Analysis | Time difference between accident start and end |

## 💻 Installation and Requirements

Install the required Python libraries:

```bash
pip install pyspark pandas matplotlib numpy
```

## ▶️ How to Run the Project

1. Open Google Colab.
2. Upload the project notebook.
3. Upload the `US_Accidents_Dec21_updated.csv` dataset.
4. Install the required dependencies.
5. Execute the notebook cells in sequence.
6. Explore the generated analysis results and visualizations.

## 📁 Project Structure

```text
US-Traffic-Accident-Analysis/
│
├── final_big(1).ipynb
│
├── US_Accidents_Dec21_updated.csv
│
└── README.md
```

*Note: The dataset is not included in this repository by default because of its large file size.*

## 🌟 Expected Outcomes

- Understand traffic accident patterns across the United States.
- Identify states with higher accident counts.
- Discover accident-prone hours and days.
- Explore the relationship between weather conditions and accident occurrence.
- Understand road and environmental factors associated with accidents.
- Present findings through clear data visualizations.

## 👨‍💻 Development Environment

- Platform: Google Colab
- Language: Python
- Data Processing: Apache PySpark
- Visualization: Matplotlib

---

**Project Title:** US Traffic Accident Data Analysis Using PySpark

**Project Type:** Big Data Analytics

**Domain:** Traffic and Transportation Data Analysis
>>>>>>> b400fcbeb7044859389c42c428a640c5ea81da27

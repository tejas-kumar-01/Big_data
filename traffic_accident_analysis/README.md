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
python traffic_accident_analysis/run_pipeline.py
```
*(Or run `python run_pipeline.py` from the root directory).*

### Step 3: Launch the Streamlit Interactive Dashboard
Start the web dashboard on your local browser:
```powershell
streamlit run traffic_accident_analysis/app.py
```
The dashboard will open automatically at `http://localhost:8501`.

---

## 📊 Dataset Specifications

The dataset models 30,000+ realistic traffic accident records across major metropolitan areas:
- **`accident_id`**: Unique incident identifier (e.g., `ACC-2023-000102`).
- **`accident_date`**: Timestamp format `YYYY-MM-DD HH:MM:SS`.
- **`location`**: Specific intersection, street, or highway milepost.
- **`city`**: Metropolitan center (New York, Los Angeles, Chicago, Houston, Phoenix, etc.).
- **`state`**: State code (NY, CA, IL, TX, AZ, etc.).
- **`weather`**: Environmental conditions (Clear, Rain, Fog, Snow, Overcast, Thunderstorm, Sleet, Hail).
- **`road_condition`**: Surface conditions (Dry, Wet, Icy, Snowy, Under Construction, Flooded, Muddy).
- **`severity`**: Incident gravity (Minor, Moderate, Severe, Fatal).
- **`vehicles_involved`**: Integer count (1 to 6).
- **`casualties`**: Integer count (0 to 8).
- **`accident_cause`**: Identified factor (Speeding, Distracted Driving, DUI, Reckless Driving, etc.).
- **`latitude` & `longitude`**: Geodetic spatial coordinates for map visualizers.

---

## ⚡ PySpark Big Data Operations Summary

| Operation Category | PySpark Functions Utilized |
| :--- | :--- |
| **Ingestion** | `spark.read.option("header", "true").option("inferSchema", "true").csv(...)` |
| **Data Profiling** | `F.count(F.when(F.col(c).isNull(), c))` |
| **Deduplication** | `df.dropDuplicates(["accident_id"])` |
| **Missing Imputation** | `df.fillna({"weather": "Clear", "road_condition": "Dry", ...})` |
| **Feature Extraction** | `F.year()`, `F.month()`, `F.dayofmonth()`, `F.date_format("EEEE")`, `F.hour()`, `F.when(...)` |
| **Aggregations** | `groupBy(...)`, `agg(count(), sum(), avg(), max())`, `orderBy(desc("count"))` |
| **Spatial Projections** | `groupBy("city").agg(avg("latitude"), avg("longitude"))` |

---

## 📄 License
This project is developed for educational and Big Data analytical evaluation purposes. Strictly non-commercial.

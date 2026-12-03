# Comprehensive Project Report: Traffic Accident Big Data Analytics Using PySpark

**Author:** Big Data Engineering Team  
**Platform:** Apache Spark (PySpark), Python, Pandas, Streamlit  
**Execution Environment:** Windows 11 x64, Java 17 LTS, PySpark 3.5.1  

---

## 1. Project Introduction

Traffic accidents represent a critical global public safety and urban mobility challenge, claiming millions of lives annually and causing substantial socio-economic loss. Modern transportation infrastructure, connected vehicles, and road telemetry generate massive streams of spatio-temporal incident data. Traditional single-node data analytics pipelines often fail to scale efficiently when processing hundreds of thousands or millions of multidimensional incident records.

This project delivers a complete, enterprise-grade **Big Data Analytics solution** designed to ingest, process, clean, and analyze large-scale traffic accident datasets using **Apache Spark (PySpark)** in combination with **Streamlit** for interactive executive visualization. By employing distributed memory architectures and resilient datasets, the system extracts actionable insights regarding temporal patterns, environmental conditions, accident causes, severity levels, and geographic high-risk corridors.

> [!IMPORTANT]
> This system strictly adheres to Big Data analytical paradigms utilizing PySpark distributed transformations and actions. No predictive models, Machine Learning, or Deep Learning algorithms were used.

---

## 2. Problem Statement

Urban traffic management departments, municipal authorities, and transportation agencies routinely struggle with:
1. **High Volume & Velocity of Incident Logs:** Processing tens of thousands of multivariant accident records efficiently.
2. **Data Dirtiness & Schema Anomalies:** High rates of missing categorical attributes (e.g., weather, road surface states) and duplicate entries across heterogeneous reporting stations.
3. **Complex Multidimensional Relationships:** Uncovering subtle non-linear interactions among time of day (rush hours), adverse weather, driver behaviors (speeding, DUI), vehicle involvement, and casualty severity.
4. **Lack of Modern Operational Dashboards:** Static tabular reports fail to provide municipal stakeholders with rapid filtering, drill-down diagnostics, and interactive spatial cluster views.

---

## 3. Objectives

The primary objectives of this project are:
- **Distributed Big Data Ingestion:** Establish an Apache Spark processing cluster to load and infer schemas for extensive traffic accident datasets.
- **Automated Data Quality & Profiling:** Identify and quantify null/missing values and duplicate records, performing robust imputation and deduplication.
- **Temporal Feature Engineering:** Decompose composite timestamps into granular temporal dimensions (year, month, day, day-of-week, hour, rush period).
- **13 PySpark Analytical Operations:** Implement native Spark DataFrame transformations and aggregations to address key operational questions.
- **Modern Interactive Dashboard:** Construct a responsive, dark blue and purple themed Streamlit executive dashboard featuring interactive Plotly charts, KPI metrics, a 3D PyDeck map, and an interactive data explorer.
- **Publication-Ready Visualizations:** Generate high-resolution static charts and tabular exports for documentation and reporting.

---

## 4. Technologies Used

```mermaid
graph TD
    A[Raw Traffic Accident CSV] --> B[Apache Spark Engine]
    B --> C[Data Loader & Schema Inference]
    C --> D[Data Cleaning & Deduplication]
    D --> E[Temporal Feature Engineering]
    E --> F[PySpark Aggregations & Analytics]
    F --> G[Tabular Output CSVs]
    F --> H[Matplotlib / Seaborn Static Plots]
    F --> I[Interactive Streamlit Dashboard]
    I --> J[Plotly Visualizations & PyDeck Spatial Map]
```

- **Apache Spark (PySpark 3.5.1):** Distributed computing framework providing resilient distributed computations, memory-optimized catalyst execution, and Spark SQL DataFrame APIs.
- **Python 3.14 / Java 17 LTS:** Runtime environments with OpenJDK 17 and Winutils/Hadoop 3.0 binaries configured for Windows.
- **Pandas & NumPy:** In-memory intermediate aggregation handling and vector operations for visualization components.
- **Matplotlib 3.11 & Seaborn 0.13:** High-resolution chart generator rendering publication-quality PNG outputs.
- **Plotly 7.1:** Client-side interactive charting library providing zooming, hovering, filtering, and responsive rendering.
- **PyDeck 0.9:** WebGL-powered 3D spatial mapping framework for geospatial accident cluster analysis.
- **Streamlit 1.66:** Modern reactive web framework delivering an enterprise dashboard experience.

---

## 5. Dataset Description

The analysis evaluated **30,150 raw records** (yielding **30,000 distinct incidents** after deduplication) spanning four consecutive calendar years (2021 through 2024) across 15 major metropolitan centers.

### Schema Specification

| Attribute | Data Type | Nullable | Description & Domain |
| :--- | :--- | :--- | :--- |
| `accident_id` | String | False | Primary identifier (format: `ACC-YYYY-XXXXXX`) |
| `accident_date`| Timestamp | False | ISO timestamp (`YYYY-MM-DD HH:MM:SS`) |
| `location` | String | False | Intersection, highway junction, or corridor |
| `city` | String | False | Metropolitan center (15 major cities) |
| `state` | String | False | Two-letter state code |
| `weather` | String | True | Clear, Rain, Fog, Snow, Overcast, Thunderstorm, Sleet, Hail |
| `road_condition`| String | True | Dry, Wet, Icy, Snowy, Under Construction, Flooded, Muddy |
| `severity` | String | False | Minor, Moderate, Severe, Fatal |
| `vehicles_involved`| Integer | False | Count of vehicles involved (1 to 6) |
| `casualties` | Integer | False | Injured or deceased individuals (0 to 8) |
| `accident_cause` | String | False | Speeding, Distracted Driving, DUI, Bad Weather, etc. |
| `latitude` | Double | False | Geodetic latitude coordinate |
| `longitude` | Double | False | Geodetic longitude coordinate |

---

## 6. System Architecture

The project architecture is structured into a modular multi-tier pipeline:

1. **Storage Tier:** Raw CSV files stored locally or on distributed file systems.
2. **Processing Tier (PySpark):**
   - `data_loader.py`: Connects to `local[*]` SparkSession, infers schema, and verifies partitions.
   - `data_cleaning.py`: Performs distributed null checks, deduplication, imputation, and column transformations.
   - `accident_analysis.py`: Executes all 13 analytical aggregations and computes cross-tabulations.
3. **Visualization & Presentation Tier:**
   - `visualizations.py`: Centralized chart engine for Plotly and Matplotlib.
   - `app.py`: Streamlit frontend supporting multi-page navigation, live filters, and CSV downloads.

---

## 7. Data Preprocessing & Cleaning

### Data Quality Profiling
Initial profiling of the raw dataset identified:
- **Total Raw Records:** 30,150
- **Missing Weather Entries:** 225 records (0.75%)
- **Missing Road Condition Entries:** 226 records (0.75%)
- **Duplicate Records:** 150 records (0.50%)

### Transformation Operations
1. **Deduplication:** Dropped identical rows utilizing `dropDuplicates(["accident_id"])`.
2. **Missing Value Imputation:**
   $$\text{weather} \leftarrow \text{"Clear"} \quad (\text{domain modal default})$$
   $$\text{road\_condition} \leftarrow \text{"Dry"} \quad (\text{domain modal default})$$
3. **Type Casting:** Enforced strict schema types on timestamps, integers, and double-precision floats.
4. **Temporal Feature Extraction:**
   - Year: $\text{year}(t)$
   - Month: $\text{month}(t)$ and month name $\text{date\_format}(t, \text{"MMMM"})$
   - Day: $\text{dayofmonth}(t)$
   - Day of Week: $\text{date\_format}(t, \text{"EEEE"})$ and numerical index $(1 \dots 7)$
   - Hour: $\text{hour}(t) \in [0, 23]$
   - Commute Period: Segmented into Morning Rush (06-10), Midday (10-16), Evening Rush (16-20), Night (20-24), and Late Night (00-06).

---

## 8. PySpark Implementation Details

All aggregations were executed directly via PySpark SQL DataFrame functions:

```python
# Sample 1: Yearly Trend Aggregation
df_yearly = (
    df.groupBy("year")
    .agg(
        F.count("accident_id").alias("accident_count"),
        F.sum("casualties").alias("total_casualties"),
        F.sum("vehicles_involved").alias("total_vehicles")
    )
    .orderBy("year")
)

# Sample 2: Top 10 Accident-Prone Locations
df_top10 = (
    df.groupBy("location", "city", "state")
    .agg(
        F.count("accident_id").alias("accident_count"),
        F.sum("casualties").alias("total_casualties")
    )
    .orderBy(F.desc("accident_count"))
    .limit(10)
)
```

The computations completed across all 13 queries in **37.11 seconds** on a single node utilizing multi-core parallelism.

---

## 9. Data Analysis Results

### Executive Summary Metrics
- **Total Accidents Analyzed:** 30,000
- **Total Casualties Recorded:** 35,488
- **Average Casualties per Accident:** 1.18
- **Maximum Casualties in Single Incident:** 8
- **Total Vehicles Involved:** 71,347
- **Average Vehicles Involved per Accident:** 2.38
- **Primary Accident Cause:** Speeding (22.25%)
- **Top Accident-Prone Metropolitan Area:** San Diego, CA (2,106 incidents)

### 13 Key Analytical Findings

1. **Total Number of Traffic Accidents:** 30,000 distinct incidents across 4 years.
2. **Accidents by Year:**
   - 2021: 7,511 accidents (8,944 casualties)
   - 2022: 7,495 accidents (8,947 casualties)
   - 2023: 7,508 accidents (8,784 casualties)
   - 2024: 7,486 accidents (8,813 casualties)
   - Annual accident frequency exhibits steady volume, indicating baseline risk density.
3. **Accidents by Month:** Consistent monthly distribution averaging ~2,500 accidents/month, peaking slightly in summer and winter holiday travel windows.
4. **Accidents by Day of Week:** Friday (4,392) and Saturday (4,337) registered the highest incident volumes, followed by Thursday and Sunday.
5. **Accidents by Time of Day (Hour):** Pronounced bimodal surge during commute hours: Morning Rush (07:00 - 09:00 AM) and Evening Rush (16:00 - 19:00 PM), with evening rush displaying higher casualty severity.
6. **Accidents by City:**
   - San Diego (2,106), Los Angeles (2,084), Houston (2,058), New York (2,042), and Phoenix (2,037) lead total incident volumes.
7. **Accidents by Weather Conditions:**
   - Clear weather accounted for 45.45% of accidents, Rain for 22.03%, Snow for 9.87%, Fog for 8.44%, Overcast for 7.91%, Thunderstorm for 3.89%, Sleet for 1.77%, Hail for 0.64%.
8. **Accidents by Road Conditions:**
   - Dry road surfaces comprised 60.15% of accidents, Wet roads 23.01%, Snowy roads 6.13%, Icy roads 5.51%, and Under Construction 2.76%.
9. **Accidents by Severity:**
   - Minor: 16,512 (55.04%)
   - Moderate: 8,367 (27.89%)
   - Severe: 3,923 (13.08%)
   - Fatal: 1,198 (3.99%)
10. **Most Common Causes of Accidents:**
    - Speeding: 6,674 (22.25%)
    - Distracted Driving: 5,963 (19.88%)
    - Driving Under Influence (DUI): 4,213 (14.04%)
    - Reckless Driving: 3,607 (12.02%)
    - Bad Weather: 2,971 (9.90%)
    - Running Red Light: 2,422 (8.07%)
    - Vehicle Defect: 1,489 (4.96%)
    - Tailgating: 1,223 (4.08%)
    - Fatigue: 881 (2.94%)
    - Road Hazard: 557 (1.86%)
11. **Vehicles Involved Distribution:** 2-vehicle collisions represented the vast majority (58.4%), followed by 3-vehicle (21.2%) and single-vehicle accidents (14.1%).
12. **Casualty Statistics:** Over 52% of incidents resulted in zero or one casualty; multi-casualty outcomes (3+ casualties) were strongly correlated with Fatal and Severe crashes involving high speed or DUI.
13. **Top 10 Accident-Prone Corridors:**
    - Interstate 95 Exit 15 (San Diego, CA): 134 incidents
    - Peachtree St NE & 10th St (Phoenix, AZ): 129 incidents
    - Sunset Blvd & Vine St (Houston, TX): 126 incidents
    - Market St & 8th St (Los Angeles, CA): 125 incidents
    - Main St & 5th Ave (New York, NY): 124 incidents

---

## 10. Dashboard & Visualization Showcase

The Streamlit dashboard incorporates modern UX design with a dark blue and royal purple theme.

### 1. Executive Overview Dashboard
![Executive Overview](dashboard_01_overview.png)
*Features high-level KPI cards, multi-year trend trajectories, severity breakdowns, top causes, and diurnal cycles.*

### 2. Accident Trends & Rush Hour Analysis
![Accident Trends](dashboard_02_trends.png)
*Shows temporal trends across years, months, day-of-week, 24-hour cycles, and the Day vs. Hour Heatmap matrix.*

### 3. Location Analysis & 3D Geographic Mapping
![Location Analysis](dashboard_03_locations.png)
*Displays top 10 accident corridors, city rankings, and an interactive 3D spatial map of incident clusters.*

### 4. Environmental Conditions & Severity Breakdown
![Accident Conditions](dashboard_04_conditions.png)
*Visualizes environmental influences including weather conditions, road surface states, and cause-to-severity stacked distributions.*

### 5. Interactive Data Explorer
![Data Explorer](dashboard_05_explorer.png)
*Enables multi-variable filtering, real-time search by accident ID/location/weather, and direct CSV export.*

### 6. Apache Spark Architecture
![PySpark Architecture](dashboard_06_pyspark.png)
*Details the distributed execution parameters, catalyst optimization stages, and schema definitions.*

---

## 11. Conclusion

This project successfully demonstrates the power and scalability of **Apache Spark (PySpark)** for large-scale traffic safety analytics. Key achievements include:
- Processing over 30,000 multidimensional accident records in under 40 seconds.
- Automatically identifying and correcting data quality issues (missing values, duplicates).
- Uncovering clear peak-accident windows during weekday commute rush hours (07:00-09:00 AM and 16:00-19:00 PM).
- Confirming that human behavioral factors (Speeding at 22.25%, Distracted Driving at 19.88%, DUI at 14.04%) cause over 56% of all accidents.
- Delivering a production-grade, interactive dashboard with an intuitive dark-themed interface.

---

## 12. Future Enhancements

1. **Real-Time Streaming Analytics:** Integrate Apache Kafka and Spark Structured Streaming to ingest live roadside camera and sensor telemetry.
2. **Geospatial GIS Integration:** Connect to PostGIS or GeoSpark/Apache Sedona for precise polygon-based corridor buffering.
3. **Automated Warning Feeds:** Expose RESTful notification webhooks to alert emergency services when accident density spikes in specific zones.
4. **Cloud Migration:** Deploy on Dataproc or AWS EMR clusters with Delta Lake or Apache Iceberg storage layers.

"""
Traffic Accident Data Analysis - Streamlit Interactive Dashboard.
Theme: Modern Dark Blue & Royal Purple.
Powered by Apache Spark (PySpark) Big Data Processing.
"""

import os
import sys
import streamlit as st
import pandas as pd
import numpy as np
import plotly.express as px
import plotly.graph_objects as go
import pydeck as pdk

# Ensure src can be imported robustly from any working directory
current_dir = os.path.dirname(os.path.abspath(__file__))
if os.path.isdir(os.path.join(current_dir, "traffic_accident_analysis")):
    base_dir = os.path.join(current_dir, "traffic_accident_analysis")
else:
    base_dir = current_dir

parent_dir = os.path.abspath(os.path.join(base_dir, ".."))
for p in [base_dir, parent_dir, os.path.abspath(".")]:
    if p not in sys.path:
        sys.path.insert(0, p)

try:
    from src.visualizations import (
        plot_yearly_trend_plotly,
        plot_monthly_trend_plotly,
        plot_day_of_week_plotly,
        plot_hourly_trend_plotly,
        plot_day_hour_heatmap_plotly,
        plot_top_locations_plotly,
        plot_city_accidents_plotly,
        plot_severity_distribution_plotly,
        plot_weather_impact_plotly,
        plot_road_condition_plotly,
        plot_accident_causes_plotly,
        plot_vehicles_involved_plotly,
        get_plotly_layout_template
    )
except ImportError:
    from traffic_accident_analysis.src.visualizations import (
        plot_yearly_trend_plotly,
        plot_monthly_trend_plotly,
        plot_day_of_week_plotly,
        plot_hourly_trend_plotly,
        plot_day_hour_heatmap_plotly,
        plot_top_locations_plotly,
        plot_city_accidents_plotly,
        plot_severity_distribution_plotly,
        plot_weather_impact_plotly,
        plot_road_condition_plotly,
        plot_accident_causes_plotly,
        plot_vehicles_involved_plotly,
        get_plotly_layout_template
    )

# -----------------------------------------------------------------------------
# Page Configuration & Modern Theme Styling
# -----------------------------------------------------------------------------
st.set_page_config(
    page_title="Traffic Accident Big Data Analytics",
    page_icon="🚦",
    layout="wide",
    initial_sidebar_state="expanded"
)

CUSTOM_CSS = """
<style>
    /* Dark Blue & Royal Purple Base Palette */
    :root {
        --bg-color: #0B0E1B;
        --card-bg: #151932;
        --card-border: #2B325E;
        --primary-purple: #7C5CFC;
        --secondary-purple: #9D84FD;
        --accent-cyan: #00CEC9;
        --accent-pink: #FD79A8;
        --accent-blue: #0984E3;
        --text-main: #F1F5F9;
        --text-sub: #94A3B8;
    }

    .stApp {
        background-color: var(--bg-color);
        color: var(--text-main);
        font-family: 'Segoe UI', -apple-system, BlinkMacSystemFont, Roboto, sans-serif;
    }

    /* Sidebar Styling */
    section[data-testid="stSidebar"] {
        background: linear-gradient(180deg, #0F1226 0%, #151833 100%);
        border-right: 1px solid #23284C;
    }

    /* Metric Cards */
    .metric-card {
        background: linear-gradient(135deg, rgba(26, 31, 64, 0.85) 0%, rgba(20, 24, 51, 0.95) 100%);
        border: 1px solid #2D356A;
        border-radius: 14px;
        padding: 22px 20px;
        box-shadow: 0 8px 24px rgba(0, 0, 0, 0.4);
        transition: transform 0.25s ease, border-color 0.25s ease, box-shadow 0.25s ease;
        position: relative;
        overflow: hidden;
    }
    .metric-card:hover {
        transform: translateY(-4px);
        border-color: #7C5CFC;
        box-shadow: 0 12px 28px rgba(124, 92, 252, 0.25);
    }
    .metric-card::before {
        content: '';
        position: absolute;
        top: 0;
        left: 0;
        width: 100%;
        height: 4px;
        background: linear-gradient(90deg, #7C5CFC, #00CEC9);
    }
    .metric-title {
        color: #94A3B8;
        font-size: 0.85rem;
        text-transform: uppercase;
        letter-spacing: 1px;
        margin-bottom: 8px;
        font-weight: 600;
    }
    .metric-value {
        color: #FFFFFF;
        font-size: 2.1rem;
        font-weight: 800;
        line-height: 1.1;
    }
    .metric-subtitle {
        color: #00CEC9;
        font-size: 0.82rem;
        margin-top: 6px;
        font-weight: 500;
    }

    /* Section Header Banners */
    .section-banner {
        background: linear-gradient(90deg, rgba(124, 92, 252, 0.2) 0%, rgba(0, 206, 201, 0.05) 100%);
        border-left: 5px solid #7C5CFC;
        padding: 12px 18px;
        border-radius: 6px;
        margin-bottom: 20px;
        color: #F8FAFC;
        font-size: 1.25rem;
        font-weight: 700;
    }

    /* Badge Pills */
    .badge-pill {
        display: inline-block;
        padding: 4px 10px;
        border-radius: 20px;
        font-size: 0.75rem;
        font-weight: 700;
        text-transform: uppercase;
        background-color: rgba(124, 92, 252, 0.25);
        color: #A29BFE;
        border: 1px solid rgba(124, 92, 252, 0.4);
    }
    .badge-spark {
        background-color: rgba(226, 92, 43, 0.25);
        color: #FF7644;
        border: 1px solid rgba(226, 92, 43, 0.4);
    }

    /* Clean Table Display */
    .stDataFrame {
        border-radius: 10px;
        overflow: hidden;
        border: 1px solid #23284C;
    }
</style>
"""
st.markdown(CUSTOM_CSS, unsafe_allow_html=True)


# -----------------------------------------------------------------------------
# Data Caching & Loading Functions
# -----------------------------------------------------------------------------
@st.cache_data(show_spinner="Loading accident data...")
def load_cached_data():
    """Loads analysis outputs and dataset."""
    output_dir = os.path.join(base_dir, "outputs")
    data_dir = os.path.join(base_dir, "data")
    
    cleaned_csv = os.path.join(data_dir, "cleaned_traffic_accidents.csv")
    raw_csv = os.path.join(data_dir, "traffic_accidents.csv")

    # If outputs don't exist yet, run the pipeline
    if not os.path.exists(os.path.join(output_dir, "01_accidents_by_year.csv")):
        from run_pipeline import run_traffic_accident_pipeline
        run_traffic_accident_pipeline()

    # Load summary CSVs
    dfs = {
        "year": pd.read_csv(os.path.join(output_dir, "01_accidents_by_year.csv")),
        "month": pd.read_csv(os.path.join(output_dir, "02_accidents_by_month.csv")),
        "day_of_week": pd.read_csv(os.path.join(output_dir, "03_accidents_by_day_of_week.csv")),
        "hour": pd.read_csv(os.path.join(output_dir, "04_accidents_by_hour.csv")),
        "time_period": pd.read_csv(os.path.join(output_dir, "05_accidents_by_time_period.csv")),
        "city": pd.read_csv(os.path.join(output_dir, "06_accidents_by_city.csv")),
        "weather": pd.read_csv(os.path.join(output_dir, "07_accidents_by_weather.csv")),
        "road_condition": pd.read_csv(os.path.join(output_dir, "08_accidents_by_road_condition.csv")),
        "severity": pd.read_csv(os.path.join(output_dir, "09_accidents_by_severity.csv")),
        "cause": pd.read_csv(os.path.join(output_dir, "10_accidents_by_cause.csv")),
        "vehicles": pd.read_csv(os.path.join(output_dir, "11_accidents_by_vehicles.csv")),
        "casualties": pd.read_csv(os.path.join(output_dir, "12_casualties_distribution.csv")),
        "top_10_locations": pd.read_csv(os.path.join(output_dir, "13_top_10_locations.csv")),
        "day_hour_heatmap": pd.read_csv(os.path.join(output_dir, "14_day_hour_heatmap.csv"), index_col=0),
        "severity_by_cause": pd.read_csv(os.path.join(output_dir, "15_severity_by_cause.csv"), index_col=0),
    }

    # Load detailed data
    target_csv = cleaned_csv if os.path.exists(cleaned_csv) else raw_csv
    detailed_df = pd.read_csv(target_csv)
    
    return dfs, detailed_df

data_tables, detailed_df = load_cached_data()

# -----------------------------------------------------------------------------
# Sidebar Navigation & Branding
# -----------------------------------------------------------------------------
with st.sidebar:
    st.markdown("""
        <div style="text-align: center; padding: 10px 0 15px 0;">
            <div style="font-size: 2.8rem; margin-bottom: 5px;">🚦</div>
            <h2 style="color: #FFFFFF; font-weight: 800; margin: 0; font-size: 1.35rem;">Traffic Accident Analytics</h2>
            <p style="color: #94A3B8; font-size: 0.85rem; margin-top: 3px;">Big Data Engineering with PySpark</p>
            <div style="margin-top: 6px;">
                <span class="badge-pill badge-spark">Apache Spark 3.5</span>
                <span class="badge-pill">Streamlit UI</span>
            </div>
        </div>
        <hr style="border: 0; border-top: 1px solid #23284C; margin: 10px 0 20px 0;" />
    """, unsafe_allow_html=True)

    nav_selection = st.radio(
        "Navigation Menu",
        [
            "📊 Executive Overview",
            "📈 Accident Trends",
            "📍 Location Analysis",
            "🌧️ Accident Conditions",
            "🔍 Interactive Data Explorer",
            "⚡ PySpark Architecture"
        ],
        index=0
    )

    st.markdown("<br><br>", unsafe_allow_html=True)
    with st.expander("ℹ️ Project Scope"):
        st.write("""
        **Objective**: Analyze traffic accidents using Apache Spark (PySpark) to discover patterns, hotspots, and causes.
        
        **Rule**: Strict Big Data analytical queries with PySpark aggregations. No ML/DL models.
        """)

# Overall calculated KPI values
total_accidents = int(data_tables["year"]["accident_count"].sum())
total_casualties = int(data_tables["year"]["total_casualties"].sum())
total_vehicles = int(data_tables["year"]["total_vehicles"].sum())
top_cause_row = data_tables["cause"].sort_values(by="accident_count", ascending=False).iloc[0]
top_cause = top_cause_row["accident_cause"]
top_cause_pct = top_cause_row["percentage"]


# -----------------------------------------------------------------------------
# PAGE 1: EXECUTIVE OVERVIEW
# -----------------------------------------------------------------------------
if nav_selection == "📊 Executive Overview":
    st.markdown("""
        <div style="margin-bottom: 25px;">
            <h1 style="color: #FFFFFF; font-weight: 800; font-size: 2.3rem; margin-bottom: 6px;">
                Traffic Accident Data Analysis
            </h1>
            <p style="color: #94A3B8; font-size: 1.05rem;">
                Enterprise Big Data Insights powered by <b>Apache Spark (PySpark)</b> distributed computations.
            </p>
        </div>
    """, unsafe_allow_html=True)

    # Metric Cards Row
    c1, c2, c3, c4 = st.columns(4)
    with c1:
        st.markdown(f"""
            <div class="metric-card">
                <div class="metric-title">Total Accidents</div>
                <div class="metric-value">{total_accidents:,}</div>
                <div class="metric-subtitle">Across 4 Recorded Years</div>
            </div>
        """, unsafe_allow_html=True)
    with c2:
        st.markdown(f"""
            <div class="metric-card">
                <div class="metric-title">Total Casualties</div>
                <div class="metric-value">{total_casualties:,}</div>
                <div class="metric-subtitle">{total_casualties/total_accidents:.2f} Avg / Accident</div>
            </div>
        """, unsafe_allow_html=True)
    with c3:
        st.markdown(f"""
            <div class="metric-card">
                <div class="metric-title">Vehicles Involved</div>
                <div class="metric-value">{total_vehicles:,}</div>
                <div class="metric-subtitle">{total_vehicles/total_accidents:.2f} Avg / Accident</div>
            </div>
        """, unsafe_allow_html=True)
    with c4:
        st.markdown(f"""
            <div class="metric-card">
                <div class="metric-title">Primary Accident Cause</div>
                <div class="metric-value" style="font-size: 1.45rem; line-height: 1.3; color: #FD79A8;">{top_cause}</div>
                <div class="metric-subtitle">{top_cause_pct}% of total incidents</div>
            </div>
        """, unsafe_allow_html=True)

    st.markdown("<br>", unsafe_allow_html=True)

    # Primary Row: Yearly Trends & Severity Breakdown
    r1_col1, r1_col2 = st.columns([3, 2])
    with r1_col1:
        st.plotly_chart(plot_yearly_trend_plotly(data_tables["year"]), use_container_width=True)
    with r1_col2:
        st.plotly_chart(plot_severity_distribution_plotly(data_tables["severity"]), use_container_width=True)

    # Secondary Row: Top Causes & 24-Hour Cycle
    r2_col1, r2_col2 = st.columns(2)
    with r2_col1:
        st.plotly_chart(plot_accident_causes_plotly(data_tables["cause"]), use_container_width=True)
    with r2_col2:
        st.plotly_chart(plot_hourly_trend_plotly(data_tables["hour"]), use_container_width=True)


# -----------------------------------------------------------------------------
# PAGE 2: ACCIDENT TRENDS
# -----------------------------------------------------------------------------
elif nav_selection == "📈 Accident Trends":
    st.markdown('<div class="section-banner">Accident Temporal Patterns & Time-Based Trends</div>', unsafe_allow_html=True)

    st.markdown("""
        Analyze temporal distributions across multiple granularities: multi-year trajectories, 
        seasonal monthly variations, weekly day-of-week rhythms, and diurnal 24-hour peak rush intervals.
    """)

    t1, t2 = st.columns(2)
    with t1:
        st.plotly_chart(plot_yearly_trend_plotly(data_tables["year"]), use_container_width=True)
    with t2:
        st.plotly_chart(plot_monthly_trend_plotly(data_tables["month"]), use_container_width=True)

    t3, t4 = st.columns(2)
    with t3:
        st.plotly_chart(plot_day_of_week_plotly(data_tables["day_of_week"]), use_container_width=True)
    with t4:
        st.plotly_chart(plot_hourly_trend_plotly(data_tables["hour"]), use_container_width=True)

    st.markdown("<br>", unsafe_allow_html=True)
    st.markdown('<div class="section-banner">Day of Week vs Hour Heatmap Matrix</div>', unsafe_allow_html=True)
    st.plotly_chart(plot_day_hour_heatmap_plotly(data_tables["day_hour_heatmap"]), use_container_width=True)

    st.markdown("""
    > **Key Insight**: Accident concentrations surge sharply during weekday commute windows 
    > **(07:00 - 09:00 AM)** and **(16:00 - 19:00 PM)**, with Friday and Saturday showing extended evening crash risks.
    """)


# -----------------------------------------------------------------------------
# PAGE 3: LOCATION ANALYSIS
# -----------------------------------------------------------------------------
elif nav_selection == "📍 Location Analysis":
    st.markdown('<div class="section-banner">Geographic Distribution & Accident-Prone Hotspots</div>', unsafe_allow_html=True)

    l1, l2 = st.columns([3, 2])
    with l1:
        st.plotly_chart(plot_top_locations_plotly(data_tables["top_10_locations"]), use_container_width=True)
    with l2:
        st.plotly_chart(plot_city_accidents_plotly(data_tables["city"]), use_container_width=True)

    st.markdown("<br>", unsafe_allow_html=True)
    st.markdown('<div class="section-banner">Geographic Map of Accident Incidents Across Major Cities</div>', unsafe_allow_html=True)

    # City filter for map
    selected_city = st.selectbox("Filter Map by City", ["All Cities"] + sorted(list(detailed_df["city"].unique())))
    map_df = detailed_df if selected_city == "All Cities" else detailed_df[detailed_df["city"] == selected_city]
    
    # Sample if large for smooth rendering
    if len(map_df) > 5000:
        map_df = map_df.sample(5000, random_state=42)

    # PyDeck 3D Hexagon / Scatter map
    mid_lat = map_df["latitude"].mean()
    mid_lon = map_df["longitude"].mean()
    zoom_level = 3.5 if selected_city == "All Cities" else 10.5

    layer = pdk.Layer(
        "ScatterplotLayer",
        data=map_df,
        get_position=["longitude", "latitude"],
        get_color="[124, 92, 252, 160]",
        get_radius=200 if selected_city != "All Cities" else 15000,
        pickable=True,
    )

    view_state = pdk.ViewState(latitude=mid_lat, longitude=mid_lon, zoom=zoom_level, pitch=35)
    deck = pdk.Deck(
        layers=[layer],
        initial_view_state=view_state,
        tooltip={"text": "Accident: {accident_id}\nCity: {city}\nLocation: {location}\nSeverity: {severity}\nCasualties: {casualties}"},
        map_style="mapbox://styles/mapbox/dark-v10"
    )
    st.pydeck_chart(deck)

    st.markdown("<br>", unsafe_allow_html=True)
    with st.expander("📋 View Top 10 Accident-Prone Locations Data Table"):
        st.dataframe(data_tables["top_10_locations"], use_container_width=True)


# -----------------------------------------------------------------------------
# PAGE 4: ACCIDENT CONDITIONS
# -----------------------------------------------------------------------------
elif nav_selection == "🌧️ Accident Conditions":
    st.markdown('<div class="section-banner">Environmental Conditions & Contributing Factors</div>', unsafe_allow_html=True)

    c1, c2 = st.columns(2)
    with c1:
        st.plotly_chart(plot_weather_impact_plotly(data_tables["weather"]), use_container_width=True)
    with c2:
        st.plotly_chart(plot_road_condition_plotly(data_tables["road_condition"]), use_container_width=True)

    c3, c4 = st.columns(2)
    with c3:
        st.plotly_chart(plot_vehicles_involved_plotly(data_tables["vehicles"]), use_container_width=True)
    with c4:
        # Cross-tabulation of Severity by Cause
        df_sc = data_tables["severity_by_cause"].reset_index()
        fig_sc = px.bar(
            df_sc, x="accident_cause", y=[c for c in df_sc.columns if c != "accident_cause"],
            title="<b>Accident Severity Breakdown by Cause</b>",
            color_discrete_map={"Minor": "#00CEC9", "Moderate": "#FDCB6E", "Severe": "#FF7675", "Fatal": "#D63031"},
            labels={"value": "Accident Count", "variable": "Severity"}
        )
        fig_sc.update_layout(**get_plotly_layout_template())
        st.plotly_chart(fig_sc, use_container_width=True)


# -----------------------------------------------------------------------------
# PAGE 5: INTERACTIVE DATA EXPLORER
# -----------------------------------------------------------------------------
elif nav_selection == "🔍 Interactive Data Explorer":
    st.markdown('<div class="section-banner">Interactive Accident Records Explorer & Filter Engine</div>', unsafe_allow_html=True)

    # Filter Bar
    f_col1, f_col2, f_col3, f_col4 = st.columns(4)
    with f_col1:
        years = ["All"] + sorted([str(y) for y in detailed_df["year"].unique()])
        sel_year = st.selectbox("Filter Year", years)
    with f_col2:
        cities = ["All"] + sorted(list(detailed_df["city"].unique()))
        sel_city = st.selectbox("Filter City", cities)
    with f_col3:
        severities = ["All"] + sorted(list(detailed_df["severity"].unique()))
        sel_sev = st.selectbox("Filter Severity", severities)
    with f_col4:
        causes = ["All"] + sorted(list(detailed_df["accident_cause"].unique()))
        sel_cause = st.selectbox("Filter Cause", causes)

    search_query = st.text_input("🔎 Search by Accident ID, Location, or Weather", "")

    # Apply Filters
    filtered_df = detailed_df.copy()
    if sel_year != "All":
        filtered_df = filtered_df[filtered_df["year"] == int(sel_year)]
    if sel_city != "All":
        filtered_df = filtered_df[filtered_df["city"] == sel_city]
    if sel_sev != "All":
        filtered_df = filtered_df[filtered_df["severity"] == sel_sev]
    if sel_cause != "All":
        filtered_df = filtered_df[filtered_df["accident_cause"] == sel_cause]
    if search_query.strip():
        q = search_query.lower()
        filtered_df = filtered_df[
            filtered_df["accident_id"].str.lower().str.contains(q, na=False) |
            filtered_df["location"].str.lower().str.contains(q, na=False) |
            filtered_df["weather"].str.lower().str.contains(q, na=False)
        ]

    # Metrics Summary of Filtered Data
    st.markdown(f"**Showing {len(filtered_df):,} matching accident records** (out of {len(detailed_df):,} total)")

    st.dataframe(filtered_df.head(1000), use_container_width=True, height=450)

    # Download CSV Button
    csv_bytes = filtered_df.to_csv(index=False).encode('utf-8')
    st.download_button(
        label="📥 Download Filtered Data as CSV",
        data=csv_bytes,
        file_name="filtered_traffic_accidents.csv",
        mime="text/csv"
    )


# -----------------------------------------------------------------------------
# PAGE 6: PYSPARK ARCHITECTURE & BIG DATA PIPELINE
# -----------------------------------------------------------------------------
elif nav_selection == "⚡ PySpark Architecture":
    st.markdown('<div class="section-banner">Apache Spark (PySpark) Processing Architecture</div>', unsafe_allow_html=True)

    st.markdown("""
    This project strictly leverages **Apache Spark's Catalyst Optimizer** and **Resilient Distributed Dataset (RDD)** 
    execution engine for all data ingestion, schema validation, data cleaning, deduplication, feature extraction, 
    and analytical aggregations.
    """)

    arch_c1, arch_c2 = st.columns([1, 1])
    with arch_c1:
        st.markdown("""
        ### 🔄 Big Data Pipeline Workflow
        1. **Cluster/Local Session Init**: Configures SparkSession with optimal worker threads (`local[*]`) and shuffle partitions.
        2. **Schema Ingestion**: Distributed CSV reading with automatic schema inference and validation.
        3. **Data Profiling**: Distributed null-value counting and duplicate detection across partitioning boundaries.
        4. **Data Cleaning & Transformation**:
           - Missing value imputation using domain rules.
           - Key-based deduplication (`dropDuplicates(['accident_id'])`).
           - Temporal feature engineering: extracting year, month, day, day_of_week, hour, time_of_day.
        5. **Aggregations & Analytics**:
           - GroupBy and Aggregation on multidimensional criteria.
           - Top-K ranking using PySpark `orderBy(desc("count"))`.
        6. **Downstream Visualization**: Converting aggregated result sets into interactive Plotly & Map visualizations.
        """)
    with arch_c2:
        st.markdown("""
        ### ⚙️ Spark Execution Specifications
        - **Engine**: Apache Spark 3.5.1
        - **Language API**: PySpark (Python 3.14 / Java 17 LTS)
        - **Master Mode**: `local[*]` (Multi-threaded distributed execution)
        - **Memory Limit**: 4 GB Driver Heap
        - **Shuffle Partitions**: 8 Partitions
        - **ML/DL Status**: **Strictly Disallowed** (Rule Compliant)
        """)

    st.markdown("---")
    st.subheader("PySpark Schema Details")
    schema_info = [
        {"Column": "accident_id", "Type": "StringType", "Role": "Primary Identifier"},
        {"Column": "accident_date", "Type": "TimestampType", "Role": "Event Timestamp"},
        {"Column": "location", "Type": "StringType", "Role": "Road / Intersection"},
        {"Column": "city", "Type": "StringType", "Role": "City Location"},
        {"Column": "state", "Type": "StringType", "Role": "State Code"},
        {"Column": "weather", "Type": "StringType", "Role": "Weather Condition"},
        {"Column": "road_condition", "Type": "StringType", "Role": "Road Surface State"},
        {"Column": "severity", "Type": "StringType", "Role": "Severity Level (Minor to Fatal)"},
        {"Column": "vehicles_involved", "Type": "IntegerType", "Role": "Vehicle Count"},
        {"Column": "casualties", "Type": "IntegerType", "Role": "Casualty Count"},
        {"Column": "accident_cause", "Type": "StringType", "Role": "Primary Cause"},
        {"Column": "latitude", "Type": "DoubleType", "Role": "Spatial Coordinate"},
        {"Column": "longitude", "Type": "DoubleType", "Role": "Spatial Coordinate"},
        {"Column": "year", "Type": "IntegerType", "Role": "Extracted Temporal Feature"},
        {"Column": "month", "Type": "IntegerType", "Role": "Extracted Temporal Feature"},
        {"Column": "day_of_week", "Type": "StringType", "Role": "Extracted Temporal Feature"},
        {"Column": "hour", "Type": "IntegerType", "Role": "Extracted Temporal Feature"},
        {"Column": "time_of_day", "Type": "StringType", "Role": "Binned Rush Period"}
    ]
    st.table(pd.DataFrame(schema_info))

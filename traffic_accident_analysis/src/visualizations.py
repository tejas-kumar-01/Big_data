"""
Visualizations Module for Traffic Accident Data Analysis.
Provides both high-resolution static Matplotlib/Seaborn figures for exports/reports
and rich interactive Plotly figures for the Streamlit dashboard,
styled with a modern dark blue and purple theme.
"""

import os
import matplotlib.pyplot as plt
import seaborn as sns
import plotly.express as px
import plotly.graph_objects as go
import pandas as pd
import numpy as np

# Theme Color Palette (Dark Blue & Royal Purple)
THEME_BG = "#0E1117"
CARD_BG = "#1A1D2E"
PURPLE_PRIMARY = "#7C5CFC"
PURPLE_LIGHT = "#A29BFE"
PURPLE_DARK = "#4834D4"
BLUE_ACCENT = "#0984E3"
CYAN_ACCENT = "#00CEC9"
PINK_ACCENT = "#FD79A8"
AMBER_ACCENT = "#FDCB6E"
CORAL_ACCENT = "#FF7675"

COLOR_SEQUENCE = [
    "#7C5CFC", "#00CEC9", "#0984E3", "#FD79A8", 
    "#FDCB6E", "#FF7675", "#6C5CE7", "#00B894", "#E17055"
]

def apply_matplotlib_theme():
    """Applies modern dark blue & purple styling to Matplotlib/Seaborn."""
    plt.style.use("dark_background")
    plt.rcParams.update({
        "figure.facecolor": "#121426",
        "axes.facecolor": "#1A1D36",
        "axes.edgecolor": "#2E335A",
        "axes.labelcolor": "#E0E0FC",
        "xtick.color": "#B8B9D6",
        "ytick.color": "#B8B9D6",
        "grid.color": "#282C4E",
        "grid.linestyle": "--",
        "grid.alpha": 0.5,
        "text.color": "#FFFFFF",
        "font.sans-serif": ["Segoe UI", "DejaVu Sans", "Arial"],
        "figure.titlesize": 16,
        "axes.titlesize": 13,
        "axes.labelsize": 11
    })


def get_plotly_layout_template():
    """Returns a unified dark blue/purple Plotly layout dict without axis conflicts."""
    return dict(
        paper_bgcolor="rgba(0,0,0,0)",
        plot_bgcolor="rgba(26,29,54,0.4)",
        font=dict(color="#E2E8F0", family="Segoe UI, sans-serif"),
        legend=dict(
            bgcolor="rgba(26,29,54,0.6)",
            bordercolor="#3B4268",
            font=dict(color="#E2E8F0")
        ),
        margin=dict(l=40, r=40, t=50, b=40)
    )


def format_fig_axes(fig):
    """Applies theme colors to axes without keyword collisions."""
    fig.update_xaxes(gridcolor="#282C4E", zerolinecolor="#3B4268", tickfont=dict(color="#94A3B8"), title_font=dict(color="#E2E8F0"))
    fig.update_yaxes(gridcolor="#282C4E", zerolinecolor="#3B4268", tickfont=dict(color="#94A3B8"), title_font=dict(color="#E2E8F0"))
    return fig


# -------------------------------------------------------------------------
# Plotly Interactive Visualizations (for Streamlit Dashboard)
# -------------------------------------------------------------------------

def plot_yearly_trend_plotly(df_year: pd.DataFrame):
    fig = go.Figure()
    fig.add_trace(go.Bar(
        x=df_year["year"], y=df_year["accident_count"],
        name="Accidents", marker_color=PURPLE_PRIMARY,
        opacity=0.85, text=df_year["accident_count"], textposition="auto"
    ))
    fig.add_trace(go.Scatter(
        x=df_year["year"], y=df_year["total_casualties"],
        name="Casualties", mode="lines+markers",
        line=dict(color=PINK_ACCENT, width=3),
        marker=dict(size=8, color=CORAL_ACCENT), yaxis="y2"
    ))
    fig.update_layout(
        title="<b>Yearly Accident & Casualty Trends</b>",
        xaxis=dict(title="Year", tickmode="linear"),
        yaxis=dict(title="Total Accidents"),
        yaxis2=dict(title="Casualties", overlaying="y", side="right", showgrid=False),
        **get_plotly_layout_template()
    )
    return format_fig_axes(fig)


def plot_monthly_trend_plotly(df_month: pd.DataFrame):
    fig = px.bar(
        df_month, x="month_name", y="accident_count",
        color="accident_count",
        color_continuous_scale=["#3B4268", "#7C5CFC", "#00CEC9"],
        text="accident_count",
        title="<b>Monthly Accident Distribution</b>",
        labels={"month_name": "Month", "accident_count": "Accidents"}
    )
    fig.update_traces(textposition="outside")
    fig.update_layout(showlegend=False, **get_plotly_layout_template())
    return format_fig_axes(fig)


def plot_day_of_week_plotly(df_dow: pd.DataFrame):
    fig = px.bar(
        df_dow, x="day_of_week", y="accident_count",
        color="total_casualties",
        color_continuous_scale="Purples",
        text="accident_count",
        title="<b>Accidents by Day of the Week</b>",
        labels={"day_of_week": "Day", "accident_count": "Accidents", "total_casualties": "Casualties"}
    )
    fig.update_traces(textposition="outside")
    fig.update_layout(**get_plotly_layout_template())
    return format_fig_axes(fig)


def plot_hourly_trend_plotly(df_hour: pd.DataFrame):
    fig = go.Figure()
    fig.add_trace(go.Scatter(
        x=df_hour["hour"], y=df_hour["accident_count"],
        fill="tozeroy", mode="lines+markers",
        name="Accidents",
        line=dict(color=CYAN_ACCENT, width=3),
        fillcolor="rgba(0, 206, 201, 0.2)",
        marker=dict(size=6, color=PURPLE_PRIMARY)
    ))
    # Add vertical rush hour bands
    fig.add_vrect(x0=7, x1=9, fillcolor="#7C5CFC", opacity=0.15, line_width=0, annotation_text="Morning Rush")
    fig.add_vrect(x0=16, x1=19, fillcolor="#FD79A8", opacity=0.15, line_width=0, annotation_text="Evening Rush")
    
    fig.update_layout(
        title="<b>Accidents by Hour of Day (24-Hour Cycle)</b>",
        xaxis=dict(title="Hour (0 - 23)", dtick=1),
        yaxis=dict(title="Accident Count"),
        **get_plotly_layout_template()
    )
    return format_fig_axes(fig)


def plot_day_hour_heatmap_plotly(df_pivot: pd.DataFrame):
    fig = px.imshow(
        df_pivot,
        labels=dict(x="Hour of Day", y="Day of Week", color="Accident Frequency"),
        x=df_pivot.columns,
        y=df_pivot.index,
        color_continuous_scale="Viridis",
        aspect="auto",
        title="<b>Day vs Hour Accident Heatmap Matrix</b>"
    )
    fig.update_layout(**get_plotly_layout_template())
    return fig


def plot_top_locations_plotly(df_top: pd.DataFrame):
    df_sorted = df_top.sort_values(by="accident_count", ascending=True)
    fig = go.Figure(go.Bar(
        x=df_sorted["accident_count"],
        y=df_sorted["location_label"],
        orientation="h",
        marker=dict(
            color=df_sorted["accident_count"],
            colorscale=[[0, "#4834D4"], [1, "#00CEC9"]],
            line=dict(color="#7C5CFC", width=1)
        ),
        text=df_sorted["accident_count"],
        textposition="outside"
    ))
    fig.update_layout(
        title="<b>Top 10 Accident-Prone Locations</b>",
        xaxis=dict(title="Accident Count"),
        yaxis=dict(title="Location & City"),
        height=450,
        **get_plotly_layout_template()
    )
    return format_fig_axes(fig)


def plot_city_accidents_plotly(df_city: pd.DataFrame):
    fig = px.bar(
        df_city, x="city", y="accident_count",
        color="total_casualties",
        color_continuous_scale=["#2B2D5C", "#7C5CFC", "#FD79A8"],
        title="<b>City-Wise Accident Statistics & Casualties</b>",
        labels={"city": "City", "accident_count": "Total Accidents", "total_casualties": "Total Casualties"}
    )
    fig.update_layout(**get_plotly_layout_template())
    return format_fig_axes(fig)


def plot_severity_distribution_plotly(df_sev: pd.DataFrame):
    sev_colors = {
        "Minor": "#00CEC9",
        "Moderate": "#FDCB6E",
        "Severe": "#FF7675",
        "Fatal": "#D63031"
    }
    colors = [sev_colors.get(s, "#7C5CFC") for s in df_sev["severity"]]
    fig = go.Figure(data=[go.Pie(
        labels=df_sev["severity"],
        values=df_sev["accident_count"],
        hole=0.45,
        marker=dict(colors=colors, line=dict(color="#1A1D36", width=2)),
        textinfo="label+percent"
    )])
    fig.update_layout(
        title="<b>Accident Severity Level Distribution</b>",
        **get_plotly_layout_template()
    )
    return fig


def plot_weather_impact_plotly(df_weather: pd.DataFrame):
    fig = px.pie(
        df_weather, names="weather", values="accident_count",
        color_discrete_sequence=COLOR_SEQUENCE,
        hole=0.4,
        title="<b>Accidents by Weather Conditions</b>"
    )
    fig.update_traces(textposition="inside", textinfo="percent+label")
    fig.update_layout(**get_plotly_layout_template())
    return fig


def plot_road_condition_plotly(df_road: pd.DataFrame):
    fig = px.bar(
        df_road, x="road_condition", y="accident_count",
        color="avg_casualties",
        color_continuous_scale="Purples",
        title="<b>Accidents by Road Condition & Avg Casualties</b>",
        labels={"road_condition": "Road Condition", "accident_count": "Accidents", "avg_casualties": "Avg Casualties"}
    )
    fig.update_layout(**get_plotly_layout_template())
    return format_fig_axes(fig)


def plot_accident_causes_plotly(df_cause: pd.DataFrame):
    df_sorted = df_cause.sort_values(by="accident_count", ascending=True)
    fig = go.Figure(go.Bar(
        x=df_sorted["accident_count"],
        y=df_sorted["accident_cause"],
        orientation="h",
        marker=dict(color=PURPLE_PRIMARY),
        text=df_sorted.apply(lambda r: f"{r['accident_count']} ({r['percentage']}%)", axis=1),
        textposition="outside"
    ))
    fig.update_layout(
        title="<b>Primary Causes of Traffic Accidents</b>",
        xaxis=dict(title="Number of Accidents"),
        yaxis=dict(title="Accident Cause"),
        height=450,
        **get_plotly_layout_template()
    )
    return format_fig_axes(fig)


def plot_vehicles_involved_plotly(df_veh: pd.DataFrame):
    fig = px.bar(
        df_veh, x="vehicles_involved", y="accident_count",
        color="total_casualties",
        color_continuous_scale="Tealgrn",
        text="accident_count",
        title="<b>Accidents by Number of Vehicles Involved</b>",
        labels={"vehicles_involved": "Vehicles Involved", "accident_count": "Accidents"}
    )
    fig.update_traces(textposition="outside")
    fig.update_layout(**get_plotly_layout_template())
    return format_fig_axes(fig)


# -------------------------------------------------------------------------
# Static Matplotlib / Seaborn Chart Generator (Saves high-res PNGs)
# -------------------------------------------------------------------------

def generate_static_charts(results: dict, output_dir: str = "traffic_accident_analysis/outputs") -> list:
    """
    Renders and saves comprehensive high-resolution charts as PNG files
    for inclusion in reports, documentation, and screenshots.
    """
    os.makedirs(output_dir, exist_ok=True)
    apply_matplotlib_theme()
    saved_files = []

    # 1. Yearly and Monthly Trends
    fig, axes = plt.subplots(1, 2, figsize=(15, 6))
    sns.barplot(data=results["year"], x="year", y="accident_count", ax=axes[0], palette="crest")
    axes[0].set_title("Annual Traffic Accidents (PySpark Aggregation)", fontsize=13, fontweight="bold")
    axes[0].set_xlabel("Year")
    axes[0].set_ylabel("Accident Count")
    for p in axes[0].patches:
        axes[0].annotate(f"{int(p.get_height())}", (p.get_x() + p.get_width() / 2., p.get_height() / 2),
                         ha="center", va="center", color="white", fontweight="bold")

    sns.barplot(data=results["month"], x="month_name", y="accident_count", ax=axes[1], palette="Purples_r")
    axes[1].set_title("Monthly Accident Distribution", fontsize=13, fontweight="bold")
    axes[1].set_xlabel("Month")
    axes[1].set_ylabel("Accidents")
    axes[1].tick_params(axis="x", rotation=45)
    plt.tight_layout()
    f1 = os.path.join(output_dir, "01_yearly_monthly_trends.png")
    fig.savefig(f1, dpi=200, bbox_inches="tight")
    plt.close(fig)
    saved_files.append(f1)

    # 2. Hourly Trend & 24-Hour Cycle
    fig, ax = plt.subplots(figsize=(12, 5))
    ax.plot(results["hour"]["hour"], results["hour"]["accident_count"], marker="o", color=CYAN_ACCENT, linewidth=2.5)
    ax.fill_between(results["hour"]["hour"], results["hour"]["accident_count"], color=PURPLE_PRIMARY, alpha=0.3)
    ax.axvspan(7, 9, color=PINK_ACCENT, alpha=0.2, label="Morning Rush (7-9 AM)")
    ax.axvspan(16, 19, color=AMBER_ACCENT, alpha=0.2, label="Evening Rush (4-7 PM)")
    ax.set_title("Traffic Accidents by Time of Day (24-Hour Pattern)", fontsize=14, fontweight="bold")
    ax.set_xlabel("Hour of Day (0-23)")
    ax.set_ylabel("Number of Accidents")
    ax.set_xticks(range(0, 24))
    ax.legend(loc="upper left")
    plt.tight_layout()
    f2 = os.path.join(output_dir, "02_hourly_rush_hour_analysis.png")
    fig.savefig(f2, dpi=200, bbox_inches="tight")
    plt.close(fig)
    saved_files.append(f2)

    # 3. Day vs Hour Heatmap Matrix
    fig, ax = plt.subplots(figsize=(13, 6))
    sns.heatmap(results["day_hour_heatmap"], cmap="mako", annot=True, fmt=".0f", cbar_kws={'label': 'Accidents'}, ax=ax)
    ax.set_title("Accident Density Heatmap (Day of Week vs Hour)", fontsize=14, fontweight="bold")
    ax.set_xlabel("Hour of Day")
    ax.set_ylabel("Day of Week")
    plt.tight_layout()
    f3 = os.path.join(output_dir, "03_day_hour_heatmap.png")
    fig.savefig(f3, dpi=200, bbox_inches="tight")
    plt.close(fig)
    saved_files.append(f3)

    # 4. Top 10 Accident Prone Locations
    fig, ax = plt.subplots(figsize=(12, 6))
    top10 = results["top_10_locations"].sort_values(by="accident_count", ascending=True)
    bars = ax.barh(top10["location_label"], top10["accident_count"], color=PURPLE_LIGHT, edgecolor=PURPLE_PRIMARY)
    ax.set_title("Top 10 Accident-Prone Locations (High Density Zones)", fontsize=14, fontweight="bold")
    ax.set_xlabel("Total Accidents Reported")
    for bar in bars:
        ax.text(bar.get_width() + 5, bar.get_y() + bar.get_height()/2, f"{int(bar.get_width())}", 
                va='center', color='white', fontweight='bold')
    plt.tight_layout()
    f4 = os.path.join(output_dir, "04_top_10_accident_locations.png")
    fig.savefig(f4, dpi=200, bbox_inches="tight")
    plt.close(fig)
    saved_files.append(f4)

    # 5. Severity & Weather Conditions
    fig, axes = plt.subplots(1, 2, figsize=(14, 6))
    axes[0].pie(results["severity"]["accident_count"], labels=results["severity"]["severity"], 
               autopct="%1.1f%%", colors=["#00CEC9", "#FDCB6E", "#FF7675", "#D63031"],
               wedgeprops=dict(width=0.45, edgecolor="#121426", linewidth=2))
    axes[0].set_title("Accident Severity Distribution", fontsize=13, fontweight="bold")

    sns.barplot(data=results["weather"], x="accident_count", y="weather", ax=axes[1], palette="viridis")
    axes[1].set_title("Accidents by Weather Condition", fontsize=13, fontweight="bold")
    axes[1].set_xlabel("Accident Count")
    plt.tight_layout()
    f5 = os.path.join(output_dir, "05_severity_and_weather_analysis.png")
    fig.savefig(f5, dpi=200, bbox_inches="tight")
    plt.close(fig)
    saved_files.append(f5)

    # 6. Primary Causes of Accidents
    fig, ax = plt.subplots(figsize=(11, 6))
    causes_sorted = results["cause"].sort_values(by="accident_count", ascending=True)
    ax.barh(causes_sorted["accident_cause"], causes_sorted["accident_count"], color="#6C5CE7")
    ax.set_title("Most Common Causes of Traffic Accidents", fontsize=14, fontweight="bold")
    ax.set_xlabel("Number of Accidents")
    for p in ax.patches:
        ax.annotate(f"{int(p.get_width())}", (p.get_width() + 10, p.get_y() + p.get_height() / 2),
                    va="center", color="white", fontweight="bold")
    plt.tight_layout()
    f6 = os.path.join(output_dir, "06_common_accident_causes.png")
    fig.savefig(f6, dpi=200, bbox_inches="tight")
    plt.close(fig)
    saved_files.append(f6)

    print(f"[VIS] Successfully generated and saved {len(saved_files)} static figures to {output_dir}")
    return saved_files

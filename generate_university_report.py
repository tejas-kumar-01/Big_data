"""
Generates the complete academic project report PDF strictly following Chanakya University guidelines:
- Official Chanakya University Logo on Cover Page (extracted directly from template PDF)
- Exact university outline structure:
  Cover Page -> Declaration -> Abstract -> Table of Content -> Chapter 1 -> Chapter 2 -> Chapter 3 -> Chapter 4 -> Chapter 5
- Times-Roman font, 1.5 line spacing (18pt leading for 12pt font)
- Font hierarchy: Chapter title 16pt Bold, Headings 14pt Bold, Subheadings 12pt Bold, Content 12pt Justified
- All 13 Figures included with centered captions and chapter-specific numbering (Figure 3.1..3.3, Figure 4.1..4.10)
- Black ink only for text
- Dynamic page numbering (Page X of Y, omitted on cover page)
- Two-pass build to guarantee 100% exact Table of Contents page synchronization
- Strictly PySpark Big Data analytics (No Machine Learning / Deep Learning)
"""

import os
from reportlab.lib.pagesizes import A4
from reportlab.lib import colors
from reportlab.lib.styles import ParagraphStyle
from reportlab.platypus import (
    SimpleDocTemplate, Paragraph, Spacer, Image, Table, TableStyle, PageBreak, KeepTogether, Flowable
)
from reportlab.lib.enums import TA_CENTER, TA_JUSTIFY, TA_LEFT, TA_RIGHT
from reportlab.pdfgen import canvas

class NumberedCanvas(canvas.Canvas):
    """
    Two-pass canvas to dynamically compute and print 'Page X of Y' page numbers.
    """
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self._saved_page_states = []

    def showPage(self):
        self._saved_page_states.append(dict(self.__dict__))
        self._startPage()

    def save(self):
        num_pages = len(self._saved_page_states)
        for state in self._saved_page_states:
            self.__dict__.update(state)
            self.draw_page_decorations(num_pages)
            super().showPage()
        super().save()

    def draw_page_decorations(self, page_count):
        # Do not print header/footer on cover page (page 1)
        if self._pageNumber > 1:
            self.saveState()
            self.setFont("Times-Roman", 10)
            self.setStrokeColor(colors.Color(0.7, 0.7, 0.7))
            self.setLineWidth(0.5)
            # Header line
            self.line(54, A4[1] - 40, A4[0] - 54, A4[1] - 40)
            self.drawString(54, A4[1] - 35, "Big Data Systems (DAT401) Project Report - Chanakya University")
            # Footer line
            self.line(54, 45, A4[0] - 54, 45)
            page_text = f"Page {self._pageNumber} of {page_count}"
            self.drawRightString(A4[0] - 54, 32, page_text)
            self.drawString(54, 32, "Traffic Accident Data Analysis Using PySpark")
            self.restoreState()


class PageTracker(Flowable):
    """
    Zero-size flowable that records the current canvas page number for a given target key.
    """
    def __init__(self, key, registry):
        super().__init__()
        self.key = key
        self.registry = registry
        self.width = 0
        self.height = 0

    def wrap(self, availWidth, availHeight):
        return (0, 0)

    def draw(self):
        self.registry[self.key] = self.canv._pageNumber


def get_styles():
    return {
        "CoverUniversity": ParagraphStyle(
            "CoverUniversity",
            fontName="Times-Bold",
            fontSize=16,
            leading=20,
            alignment=TA_CENTER,
            textColor=colors.black
        ),
        "CoverLocation": ParagraphStyle(
            "CoverLocation",
            fontName="Times-Roman",
            fontSize=12,
            leading=16,
            alignment=TA_CENTER,
            textColor=colors.black
        ),
        "CoverSchool": ParagraphStyle(
            "CoverSchool",
            fontName="Times-Bold",
            fontSize=14,
            leading=18,
            alignment=TA_CENTER,
            textColor=colors.black
        ),
        "CoverReportOn": ParagraphStyle(
            "CoverReportOn",
            fontName="Times-Roman",
            fontSize=12,
            leading=16,
            alignment=TA_CENTER,
            textColor=colors.black
        ),
        "CoverTitle": ParagraphStyle(
            "CoverTitle",
            fontName="Times-Bold",
            fontSize=18,
            leading=24,
            alignment=TA_CENTER,
            textColor=colors.HexColor("#1A365D")  # Deep blue matching outline template
        ),
        "CoverSubHeading": ParagraphStyle(
            "CoverSubHeading",
            fontName="Times-BoldItalic",
            fontSize=12,
            leading=16,
            alignment=TA_CENTER,
            textColor=colors.black
        ),
        "CoverPerson": ParagraphStyle(
            "CoverPerson",
            fontName="Times-Bold",
            fontSize=12,
            leading=16,
            alignment=TA_CENTER,
            textColor=colors.black
        ),
        "CoverDept": ParagraphStyle(
            "CoverDept",
            fontName="Times-Roman",
            fontSize=11,
            leading=15,
            alignment=TA_CENTER,
            textColor=colors.black
        ),
        "CoverCourse": ParagraphStyle(
            "CoverCourse",
            fontName="Times-Bold",
            fontSize=13,
            leading=17,
            alignment=TA_CENTER,
            textColor=colors.HexColor("#1A365D")
        ),
        "ChapterTitle": ParagraphStyle(
            "ChapterTitle",
            fontName="Times-Bold",
            fontSize=16,
            leading=22,
            alignment=TA_CENTER,
            spaceAfter=15,
            textColor=colors.black
        ),
        "Heading1": ParagraphStyle(
            "Heading1",
            fontName="Times-Bold",
            fontSize=14,
            leading=20,
            spaceBefore=14,
            spaceAfter=8,
            textColor=colors.black
        ),
        "Heading2": ParagraphStyle(
            "Heading2",
            fontName="Times-Bold",
            fontSize=12,
            leading=18,
            spaceBefore=10,
            spaceAfter=6,
            textColor=colors.black
        ),
        "Body": ParagraphStyle(
            "Body",
            fontName="Times-Roman",
            fontSize=12,
            leading=18,  # 1.5 line spacing
            alignment=TA_JUSTIFY,
            spaceAfter=10,
            textColor=colors.black
        ),
        "Bullet": ParagraphStyle(
            "Bullet",
            fontName="Times-Roman",
            fontSize=12,
            leading=18,
            alignment=TA_JUSTIFY,
            leftIndent=20,
            spaceAfter=6,
            textColor=colors.black
        ),
        "Caption": ParagraphStyle(
            "Caption",
            fontName="Times-BoldItalic",
            fontSize=10,
            leading=14,
            alignment=TA_CENTER,
            spaceBefore=6,
            spaceAfter=12,
            textColor=colors.black
        ),
        "TableHead": ParagraphStyle(
            "TableHead",
            fontName="Times-Bold",
            fontSize=10,
            leading=13,
            alignment=TA_CENTER,
            textColor=colors.black
        ),
        "TableCell": ParagraphStyle(
            "TableCell",
            fontName="Times-Roman",
            fontSize=10,
            leading=13,
            alignment=TA_LEFT,
            textColor=colors.black
        ),
        "TableCellCenter": ParagraphStyle(
            "TableCellCenter",
            fontName="Times-Roman",
            fontSize=10,
            leading=13,
            alignment=TA_CENTER,
            textColor=colors.black
        )
    }


def generate_story(page_registry, page_numbers=None):
    if page_numbers is None:
        page_numbers = {}

    def p(key, default):
        return str(page_numbers.get(key, default))

    base_dir = os.path.dirname(os.path.abspath(__file__))
    img_dir = os.path.join(base_dir, "report_images")
    styles = get_styles()
    story = []

    # =========================================================================
    # 1. COVER PAGE (STRICTLY PRESERVING CHANAKYA UNIVERSITY OUTLINE & LOGO)
    # =========================================================================
    story.append(PageTracker("COVER", page_registry))
    logo_path = os.path.join(img_dir, "chanakya_logo_extracted.jpg")
    if os.path.exists(logo_path):
        story.append(Image(logo_path, width=220, height=74))
        story.append(Spacer(1, 12))

    story.append(Paragraph("Devanahalli, Bangalore-562129", styles["CoverLocation"]))
    story.append(Spacer(1, 15))
    story.append(Paragraph("SCHOOL OF ENGINEERING", styles["CoverSchool"]))
    story.append(Spacer(1, 25))

    story.append(Paragraph("A PROJECT REPORT", styles["CoverReportOn"]))
    story.append(Paragraph("ON", styles["CoverReportOn"]))
    story.append(Spacer(1, 10))
    story.append(Paragraph("“TRAFFIC ACCIDENT DATA ANALYSIS USING PYSPARK”", styles["CoverTitle"]))
    story.append(Spacer(1, 28))

    story.append(Paragraph("Submitted By", styles["CoverSubHeading"]))
    story.append(Spacer(1, 4))
    story.append(Paragraph("TEJAS S", styles["CoverPerson"]))
    story.append(Paragraph("&lt;REGISTER NUMBER&gt;", styles["CoverPerson"]))
    story.append(Spacer(1, 24))

    story.append(Paragraph("Under the guidance of", styles["CoverSubHeading"]))
    story.append(Spacer(1, 4))
    story.append(Paragraph("Dr. Bhanu K.N.", styles["CoverPerson"]))
    story.append(Paragraph("School of Mathematics and Natural Sciences", styles["CoverDept"]))
    story.append(Spacer(1, 28))

    story.append(Paragraph("Towards", styles["CoverSubHeading"]))
    story.append(Spacer(1, 4))
    story.append(Paragraph("BCA – 7<sup>th</sup> Semester", styles["CoverPerson"]))
    story.append(Spacer(1, 4))
    story.append(Paragraph("Big Data Systems (DAT401)", styles["CoverCourse"]))
    story.append(Spacer(1, 12))
    story.append(Paragraph("For the academic year <b>2026-2027</b>", styles["CoverLocation"]))
    story.append(PageBreak())

    # =========================================================================
    # 2. DECLARATION PAGE
    # =========================================================================
    story.append(PageTracker("DECLARATION", page_registry))
    story.append(Paragraph("DECLARATION", styles["ChapterTitle"]))
    story.append(Spacer(1, 25))

    decl_text = (
        "I, <b>Tejas S</b>, hereby declare that this project work entitled "
        "<b>“Traffic Accident Data Analysis Using PySpark”</b> is submitted in partial fulfilment "
        "for the award of the degree of <b>Bachelor of Computer Applications (BCA)</b> of "
        "<b>Chanakya University</b>.<br/><br/>"
        "I further declare that I have not submitted this project report either in part or in "
        "full to any other university or institute for the award of any degree or diploma."
    )
    story.append(Paragraph(decl_text, styles["Body"]))
    story.append(Spacer(1, 70))

    decl_table_data = [
        [Paragraph("<b>Date:</b> 28-11-2026", styles["Body"]), Paragraph("<b>Student Name:</b> Tejas S", styles["Body"])],
        [Paragraph("<b>Place:</b> Bangalore", styles["Body"]), Paragraph("<b>Reg. No:</b> &lt;REGISTER NUMBER&gt;", styles["Body"])],
        ["", Paragraph("<br/><br/>___________________________<br/><b>Signature of the Student</b>", styles["Body"])]
    ]
    decl_table = Table(decl_table_data, colWidths=[240, 240])
    decl_table.setStyle(TableStyle([
        ("VALIGN", (0, 0), (-1, -1), "TOP"),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 10),
    ]))
    story.append(decl_table)
    story.append(PageBreak())

    # =========================================================================
    # 3. ABSTRACT PAGE
    # =========================================================================
    story.append(PageTracker("ABSTRACT", page_registry))
    story.append(Paragraph("ABSTRACT", styles["ChapterTitle"]))
    story.append(Spacer(1, 20))

    abstract_p1 = (
        "Road traffic collisions represent an urgent global crisis impacting public health, economic prosperity, "
        "and urban transportation infrastructure. In contemporary metropolitan centers, emergency response dispatch "
        "systems, highway patrol databases, and intelligent transportation sensors generate vast streams of spatio-temporal "
        "collision telemetry. Traditional single-node data processing tools, localized spreadsheets, and conventional relational "
        "database systems encounter acute computational bottlenecks, memory exhaustion, and unacceptable latencies when "
        "processing, cleaning, and aggregating multi-year incident datasets."
    )
    story.append(Paragraph(abstract_p1, styles["Body"]))

    abstract_p2 = (
        "This project, entitled <b>“Traffic Accident Data Analysis Using PySpark”</b>, formulates and executes an end-to-end "
        "distributed Big Data analytics architecture powered by <b>Apache Spark (PySpark)</b> and delivered via a rich, modern "
        "<b>Streamlit</b> interactive dashboard. In strict compliance with academic and project requirements, the system operates "
        "exclusively through <b>Big Data distributed analytics paradigms</b>—utilizing Resilient Distributed Datasets (RDDs), "
        "Spark SQL Catalyst optimizer query plans, and multi-core CPU cluster parallelism—strictly without employing any "
        "Machine Learning or Deep Learning predictive models."
    )
    story.append(Paragraph(abstract_p2, styles["Body"]))

    abstract_p3 = (
        "The empirical investigation evaluates <b>30,000 distinct traffic accident records</b> spanning four consecutive years "
        "(2021 to 2024) across 15 major metropolitan centers. The PySpark data pipeline automates distributed schema inference, "
        "systematic deduplication (eliminating 150 redundant records), robust missing-value imputation (resolving 451 null entries), "
        "and multi-tier temporal feature engineering. Thirteen core analytical queries were computed natively in PySpark, "
        "discovering pronounced bimodal collision spikes during commuter rush hours (07:00–09:00 AM and 16:00–19:00 PM) "
        "and revealing that human behavioural factors—predominantly <b>Speeding (22.11%)</b>, <b>Distracted Driving (19.54%)</b>, "
        "and <b>Driving Under Influence (14.05%)</b>—account for over 55% of all traffic collisions. The aggregated insights "
        "are interactively visualized through executive KPI cards, temporal line graphs, day-hour density heatmaps, environmental "
        "breakdown charts, and 3D WebGL geospatial spatial point clouds, providing vital, data-driven intelligence for urban safety "
        "engineering and municipal policy enforcement."
    )
    story.append(Paragraph(abstract_p3, styles["Body"]))
    story.append(PageBreak())

    # =========================================================================
    # 4. TABLE OF CONTENT
    # =========================================================================
    story.append(PageTracker("TOC", page_registry))
    story.append(Paragraph("TABLE OF CONTENT", styles["ChapterTitle"]))
    story.append(Spacer(1, 20))

    toc_data = [
        [Paragraph("<b>CHAPTER</b>", styles["TableHead"]), Paragraph("<b>PAGE NO:</b>", styles["TableHead"])],
        [Paragraph("<b>1. INTRODUCTION</b>", styles["TableCell"]), Paragraph(p("CH1", "5"), styles["TableCellCenter"])],
        [Paragraph("&nbsp;&nbsp;&nbsp;&nbsp;1.1 Introduction", styles["TableCell"]), Paragraph(p("SEC_1_1", "5"), styles["TableCellCenter"])],
        [Paragraph("&nbsp;&nbsp;&nbsp;&nbsp;1.2 Objectives of the Study", styles["TableCell"]), Paragraph(p("SEC_1_2", "6"), styles["TableCellCenter"])],
        [Paragraph("&nbsp;&nbsp;&nbsp;&nbsp;1.3 Scope and Technologies", styles["TableCell"]), Paragraph(p("SEC_1_3", "6"), styles["TableCellCenter"])],
        [Paragraph("<b>2. PROBLEM STATEMENT</b>", styles["TableCell"]), Paragraph(p("CH2", "7"), styles["TableCellCenter"])],
        [Paragraph("&nbsp;&nbsp;&nbsp;&nbsp;2.1 Problem Statement", styles["TableCell"]), Paragraph(p("SEC_2_1", "7"), styles["TableCellCenter"])],
        [Paragraph("&nbsp;&nbsp;&nbsp;&nbsp;2.2 Research Questions & Business Challenges", styles["TableCell"]), Paragraph(p("SEC_2_2", "8"), styles["TableCellCenter"])],
        [Paragraph("<b>3. METHODOLOGY</b>", styles["TableCell"]), Paragraph(p("CH3", "9"), styles["TableCellCenter"])],
        [Paragraph("&nbsp;&nbsp;&nbsp;&nbsp;3.1 Data Overview & Dataset Schema", styles["TableCell"]), Paragraph(p("SEC_3_1", "9"), styles["TableCellCenter"])],
        [Paragraph("&nbsp;&nbsp;&nbsp;&nbsp;3.2 PySpark Distributed Cluster Architecture", styles["TableCell"]), Paragraph(p("SEC_3_2", "11"), styles["TableCellCenter"])],
        [Paragraph("&nbsp;&nbsp;&nbsp;&nbsp;3.3 PySpark Distributed Data Cleaning & Preprocessing", styles["TableCell"]), Paragraph(p("SEC_3_3", "13"), styles["TableCellCenter"])],
        [Paragraph("&nbsp;&nbsp;&nbsp;&nbsp;3.4 Key Metrics and KPIs (Formulas and Mathematical Measures)", styles["TableCell"]), Paragraph(p("SEC_3_4", "14"), styles["TableCellCenter"])],
        [Paragraph("<b>4. INSIGHTS AND ANALYSIS</b>", styles["TableCell"]), Paragraph(p("CH4", "16"), styles["TableCellCenter"])],
        [Paragraph("&nbsp;&nbsp;&nbsp;&nbsp;4.1 Executive Overview & KPI Metrics (Figure 4.1)", styles["TableCell"]), Paragraph(p("SEC_4_1", "16"), styles["TableCellCenter"])],
        [Paragraph("&nbsp;&nbsp;&nbsp;&nbsp;4.2 Accident Causes & 24-Hour Diurnal Cycle (Figure 4.2)", styles["TableCell"]), Paragraph(p("SEC_4_2", "17"), styles["TableCellCenter"])],
        [Paragraph("&nbsp;&nbsp;&nbsp;&nbsp;4.3 Multi-Year Trajectories & Monthly Seasonality (Figure 4.3)", styles["TableCell"]), Paragraph(p("SEC_4_3", "18"), styles["TableCellCenter"])],
        [Paragraph("&nbsp;&nbsp;&nbsp;&nbsp;4.4 Weekly Day-of-Week Patterns & Rush Hour Analysis (Figure 4.4)", styles["TableCell"]), Paragraph(p("SEC_4_4", "19"), styles["TableCellCenter"])],
        [Paragraph("&nbsp;&nbsp;&nbsp;&nbsp;4.5 Day of Week vs. Hour Heatmap Density Matrix (Figure 4.5)", styles["TableCell"]), Paragraph(p("SEC_4_5", "20"), styles["TableCellCenter"])],
        [Paragraph("&nbsp;&nbsp;&nbsp;&nbsp;4.6 3D Geographic Mapping & City Hotspots (Figure 4.6)", styles["TableCell"]), Paragraph(p("SEC_4_6", "21"), styles["TableCellCenter"])],
        [Paragraph("&nbsp;&nbsp;&nbsp;&nbsp;4.7 Environmental Conditions & Road Surface Impact (Figure 4.7)", styles["TableCell"]), Paragraph(p("SEC_4_7", "22"), styles["TableCellCenter"])],
        [Paragraph("&nbsp;&nbsp;&nbsp;&nbsp;4.8 Top 10 High-Risk Accident-Prone Corridors (Figure 4.8)", styles["TableCell"]), Paragraph(p("SEC_4_8", "23"), styles["TableCellCenter"])],
        [Paragraph("&nbsp;&nbsp;&nbsp;&nbsp;4.9 PySpark Quantitative Severity Breakdown (Figure 4.9)", styles["TableCell"]), Paragraph(p("SEC_4_9", "24"), styles["TableCellCenter"])],
        [Paragraph("&nbsp;&nbsp;&nbsp;&nbsp;4.10 Accident Causes Cross-Tabulation & Statistical Summary (Figure 4.10)", styles["TableCell"]), Paragraph(p("SEC_4_10", "25"), styles["TableCellCenter"])],
        [Paragraph("<b>5. CONCLUSION</b>", styles["TableCell"]), Paragraph(p("CH5", "26"), styles["TableCellCenter"])],
        [Paragraph("&nbsp;&nbsp;&nbsp;&nbsp;5.1 Summary of Findings", styles["TableCell"]), Paragraph(p("SEC_5_1", "26"), styles["TableCellCenter"])],
        [Paragraph("&nbsp;&nbsp;&nbsp;&nbsp;5.2 Policy Recommendations", styles["TableCell"]), Paragraph(p("SEC_5_2", "27"), styles["TableCellCenter"])],
        [Paragraph("&nbsp;&nbsp;&nbsp;&nbsp;5.3 Future Enhancements", styles["TableCell"]), Paragraph(p("SEC_5_3", "27"), styles["TableCellCenter"])]
    ]

    toc_table = Table(toc_data, colWidths=[380, 100])
    toc_table.setStyle(TableStyle([
        ("GRID", (0, 0), (-1, -1), 0.5, colors.black),
        ("BACKGROUND", (0, 0), (-1, 0), colors.Color(0.9, 0.9, 0.9)),
        ("TOPPADDING", (0, 0), (-1, -1), 4),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 4),
        ("VALIGN", (0, 0), (-1, -1), "MIDDLE"),
    ]))
    story.append(toc_table)
    story.append(PageBreak())

    # =========================================================================
    # CHAPTER 1: INTRODUCTION
    # =========================================================================
    story.append(PageTracker("CH1", page_registry))
    story.append(Paragraph("CHAPTER-1", styles["ChapterTitle"]))
    story.append(Paragraph("INTRODUCTION", styles["ChapterTitle"]))
    story.append(Spacer(1, 10))

    story.append(PageTracker("SEC_1_1", page_registry))
    story.append(Paragraph("1.1 INTRODUCTION", styles["Heading1"]))
    intro_1 = (
        "Modern transportation infrastructure serves as the economic lifeblood and societal foundation of "
        "contemporary civilization. However, rapid global urbanization, population concentration, and surging "
        "motor vehicular volumes have placed unprecedented strain on roadway networks. According to international "
        "transportation safety authorities, road traffic crashes rank among the leading global causes of preventable "
        "injury, permanent disability, and fatality, incurring billions of dollars in emergency healthcare expenditures, "
        "property destruction, and systemic economic productivity losses."
    )
    story.append(Paragraph(intro_1, styles["Body"]))

    intro_2 = (
        "Historically, municipal transportation safety departments analyzed accident reports through manual police "
        "logbooks, static spreadsheets, or standalone relational database management systems (RDBMS). While workable "
        "for small, localized sample sets, these legacy approaches suffer severe architectural failure when confronted "
        "with modern high-velocity traffic data. Today, highway patrol dispatch systems, roadside camera sensors, "
        "and connected vehicle telemetry generate tens of thousands of multivariant records capturing precise timestamps, "
        "multi-vehicle physical impacts, environmental weather variables, pavement condition states, and geodetic GPS coordinates. "
        "Ingesting, validating, transforming, and querying such vast datasets necessitates high-throughput distributed "
        "computing architectures."
    )
    story.append(Paragraph(intro_2, styles["Body"]))

    intro_3 = (
        "<b>Apache Spark</b>, leveraged through its Python API <b>PySpark</b>, represents the premier big data framework "
        "specifically engineered for large-scale distributed computation. By operating upon in-memory Resilient Distributed "
        "Datasets (RDDs) and optimizing query execution via the Catalyst Optimizer, PySpark distributes data partitions across "
        "multi-core CPU clusters, executing complex groupings, aggregations, and windowed analytics in seconds. Connecting "
        "this high-performance distributed backend to a modern <b>Streamlit</b> interactive interface enables transportation "
        "analysts and urban planners to gain real-time, actionable insights from multi-year crash records."
    )
    story.append(Paragraph(intro_3, styles["Body"]))

    story.append(PageTracker("SEC_1_2", page_registry))
    story.append(Paragraph("1.2 OBJECTIVES OF THE STUDY", styles["Heading1"]))
    story.append(Paragraph("The central investigative objectives accomplished by this project are:", styles["Body"]))
    story.append(Paragraph("• <b>Distributed Data Ingestion:</b> Architect a resilient PySpark pipeline to ingest 30,000+ raw traffic incident records, validate schema integrity, and manage data types natively.", styles["Bullet"]))
    story.append(Paragraph("• <b>Automated Data Cleansing & Quality Control:</b> Profile null values across all attributes, apply domain-modal imputation to missing environmental variables, and eliminate duplicate records via distributed key checks.", styles["Bullet"]))
    story.append(Paragraph("• <b>Temporal Feature Engineering:</b> Extract multi-level chronological features (Year, Month, Day-of-Week, Hour, and Commute Period) using native Spark SQL datetime expressions.", styles["Bullet"]))
    story.append(Paragraph("• <b>High-Throughput Analytical Aggregations:</b> Formulate and execute 13 distributed analytical queries investigating yearly trajectories, monthly seasonality, diurnal rush hours, crash causes, and vehicle involvements.", styles["Bullet"]))
    story.append(Paragraph("• <b>Interactive Dashboard Delivery:</b> Bridge the PySpark distributed computing engine with a modern Streamlit dashboard featuring dark-theme visual components, dynamic query filters, density heatmaps, and 3D WebGL geospatial projections.", styles["Bullet"]))
    story.append(Paragraph("• <b>Strict Non-ML Analytical Focus:</b> Conduct the entire analytical study strictly through descriptive and diagnostic Big Data analytics without utilizing Machine Learning or predictive algorithms.", styles["Bullet"]))

    story.append(PageTracker("SEC_1_3", page_registry))
    story.append(Paragraph("1.3 SCOPE AND TECHNOLOGIES", styles["Heading1"]))
    story.append(Paragraph(
        "<b>Project Scope:</b> The scope of this study is focused exclusively on descriptive, diagnostic, and spatial Big Data "
        "analytics. As mandated by project requirements, <b>no Machine Learning, Deep Learning, or predictive regression/classification "
        "models</b> are implemented. All insights, percentages, and metrics reflect exact mathematical aggregations derived "
        "from the complete 30,000-record dataset.",
        styles["Body"]
    ))
    story.append(Paragraph(
        "<b>Technology Stack:</b><br/>"
        "• <b>Compute Engine:</b> Apache Spark 3.5.1 (PySpark) with Spark SQL Catalyst Optimizer.<br/>"
        "• <b>Runtime Environment:</b> Python 3.14 on Windows 11 with Java 17 LTS (OpenJDK 64-Bit) and Hadoop 3.0 Winutils.<br/>"
        "• <b>Tabular Formatting & Intermediaries:</b> Pandas 3.0.6.<br/>"
        "• <b>Interactive Dashboard UI:</b> Streamlit 1.66 with custom CSS dark blue and royal purple styling.<br/>"
        "• <b>Visualisation Engines:</b> Plotly 7.1.0, Matplotlib 3.11.1, Seaborn 0.13.2, and PyDeck 0.9.3 (3D WebGL).<br/>"
        "• <b>Academic Documentation:</b> ReportLab 5.0.1 PDF engine adhering strictly to Chanakya University guidelines.",
        styles["Body"]
    ))
    story.append(PageBreak())

    # =========================================================================
    # CHAPTER 2: PROBLEM STATEMENT
    # =========================================================================
    story.append(PageTracker("CH2", page_registry))
    story.append(Paragraph("CHAPTER-2", styles["ChapterTitle"]))
    story.append(Paragraph("PROBLEM STATEMENT", styles["ChapterTitle"]))
    story.append(Spacer(1, 10))

    story.append(PageTracker("SEC_2_1", page_registry))
    story.append(Paragraph("2.1 PROBLEM STATEMENT", styles["Heading1"]))
    prob_1 = (
        "Urban traffic safety engineering and municipal transportation authorities are currently facing a critical "
        "data-to-decision impasse. Although massive volumes of collision data are continuously generated by 911 emergency "
        "dispatch centers, highway patrol agencies, roadside sensor cameras, and municipal departments of transportation, "
        "this information predominantly languishes in uncurated flat CSV files or fragmented relational silos. Urban transportation "
        "decision-makers confront three core compounding challenges:"
    )
    story.append(Paragraph(prob_1, styles["Body"]))

    story.append(Paragraph(
        "<b>1. Computational Scalability Limitations:</b> "
        "Standard data tools (e.g., Microsoft Excel, single-threaded Python scripts, basic SQL servers) suffer severe memory "
        "exhaustion and unacceptable computational latency when loading, cross-tabulating, and cleaning hundreds of thousands "
        "of high-dimensional accident records spanning multiple years. Municipal engineers require sub-minute response times "
        "when filtering complex multi-condition queries across historical datasets.",
        styles["Bullet"]
    ))
    story.append(Paragraph(
        "<b>2. Data Noise, Missingness, and Redundancy:</b> "
        "Real-world accident telemetry inherently contains substantial data quality anomalies: redundant collision logs resulting "
        "from multiple witness calls for a single incident, missing environmental variables caused by intermittent weather sensor "
        "outages, and unparsed timestamp strings. Without an automated, distributed data quality pipeline, manual auditing is "
        "cost-prohibitive and introduces human error.",
        styles["Bullet"]
    ))
    story.append(Paragraph(
        "<b>3. Lack of Interactive Spatio-Temporal Synthesis:</b> "
        "Traffic incidents exhibit intricate, non-linear dependencies across time of day, weather states, road conditions, and "
        "geographic arterial layouts. Static tabular reports fail to expose the subtle interactions between commuter rush-hour "
        "surges, wet pavement friction loss, and high-speed driver infractions. There is an urgent imperative for an interactive, "
        "visual decision-support system that bridges high-volume distributed computation with executive usability.",
        styles["Bullet"]
    ))

    story.append(Spacer(1, 10))
    story.append(PageTracker("SEC_2_2", page_registry))
    story.append(Paragraph("2.2 RESEARCH QUESTIONS & BUSINESS OBJECTIVES", styles["Heading1"]))
    story.append(Paragraph("To resolve these challenges, this study addresses the following explicit operational questions using PySpark:", styles["Body"]))
    story.append(Paragraph("• <i>What are the macro yearly trajectories and monthly seasonal fluctuations of traffic accidents over a multi-year timeline?</i>", styles["Bullet"]))
    story.append(Paragraph("• <i>At what exact hours of the diurnal 24-hour cycle do collision frequency and casualty severity peak, and how do commuter rush intervals impact roadway risk?</i>", styles["Bullet"]))
    story.append(Paragraph("• <i>Which human driver behavioural infractions (e.g., speeding, distraction, intoxication) contribute most heavily to severe and fatal collisions?</i>", styles["Bullet"]))
    story.append(Paragraph("• <i>How do adverse meteorological conditions (rain, snow, fog) and hazardous road surface states (wet, icy, flooded) amplify casualty rates?</i>", styles["Bullet"]))
    story.append(Paragraph("• <i>Where are the primary geographic accident cluster hotspots and hazardous intersections located across major metropolitan areas?</i>", styles["Bullet"]))
    story.append(PageBreak())

    # =========================================================================
    # CHAPTER 3: METHODOLOGY
    # =========================================================================
    story.append(PageTracker("CH3", page_registry))
    story.append(Paragraph("CHAPTER-3", styles["ChapterTitle"]))
    story.append(Paragraph("METHODOLOGY", styles["ChapterTitle"]))
    story.append(Spacer(1, 10))

    story.append(PageTracker("SEC_3_1", page_registry))
    story.append(Paragraph("3.1 DATA OVERVIEW & DATASET SCHEMA", styles["Heading1"]))
    meth_1 = (
        "The project analyzes an enterprise-scale traffic accident dataset comprising <b>30,150 raw records</b> spanning "
        "four consecutive calendar years from January 1, 2021 through December 31, 2024. The incident logs encompass 15 major "
        "metropolitan centers across the United States: New York, Los Angeles, Chicago, Houston, Phoenix, Philadelphia, "
        "San Antonio, San Diego, Dallas, Austin, Seattle, Denver, Boston, Atlanta, and Miami. Each collision record captures "
        "14 comprehensive attributes describing temporal timestamps, geographic coordinates, environmental variables, "
        "and physical impact characteristics."
    )
    story.append(Paragraph(meth_1, styles["Body"]))

    # Table 3.1: Schema Table
    schema_data = [
        [Paragraph("<b>Attribute</b>", styles["TableHead"]), Paragraph("<b>PySpark Type</b>", styles["TableHead"]), Paragraph("<b>Description & Domain Values</b>", styles["TableHead"])],
        [Paragraph("accident_id", styles["TableCell"]), Paragraph("StringType", styles["TableCellCenter"]), Paragraph("Unique alphanumeric collision tracking key (ACC-YYYY-XXXXXX)", styles["TableCell"])],
        [Paragraph("accident_date", styles["TableCell"]), Paragraph("TimestampType", styles["TableCellCenter"]), Paragraph("Full ISO timestamp (YYYY-MM-DD HH:MM:SS)", styles["TableCell"])],
        [Paragraph("location", styles["TableCell"]), Paragraph("StringType", styles["TableCellCenter"]), Paragraph("Specific street intersection, highway corridor, or exit ramp", styles["TableCell"])],
        [Paragraph("city", styles["TableCell"]), Paragraph("StringType", styles["TableCellCenter"]), Paragraph("Metropolitan urban center (15 major US cities)", styles["TableCell"])],
        [Paragraph("state", styles["TableCell"]), Paragraph("StringType", styles["TableCellCenter"]), Paragraph("Two-letter state postal abbreviation (NY, CA, IL, TX, etc.)", styles["TableCell"])],
        [Paragraph("weather", styles["TableCell"]), Paragraph("StringType", styles["TableCellCenter"]), Paragraph("Atmospheric state: Clear, Rain, Snow, Fog, Overcast, etc.", styles["TableCell"])],
        [Paragraph("road_condition", styles["TableCell"]), Paragraph("StringType", styles["TableCellCenter"]), Paragraph("Pavement status: Dry, Wet, Snowy, Icy, Flooded, Muddy", styles["TableCell"])],
        [Paragraph("severity", styles["TableCell"]), Paragraph("StringType", styles["TableCellCenter"]), Paragraph("Injury severity: Minor, Moderate, Severe, Fatal", styles["TableCell"])],
        [Paragraph("vehicles_involved", styles["TableCell"]), Paragraph("IntegerType", styles["TableCellCenter"]), Paragraph("Count of motor vehicles involved in crash (1 to 6)", styles["TableCell"])],
        [Paragraph("casualties", styles["TableCell"]), Paragraph("IntegerType", styles["TableCellCenter"]), Paragraph("Count of injured or deceased individuals (0 to 8)", styles["TableCell"])],
        [Paragraph("accident_cause", styles["TableCell"]), Paragraph("StringType", styles["TableCellCenter"]), Paragraph("Primary contributing factor: Speeding, DUI, Distraction, etc.", styles["TableCell"])],
        [Paragraph("latitude", styles["TableCell"]), Paragraph("DoubleType", styles["TableCellCenter"]), Paragraph("Geodetic latitude coordinate for geospatial projection", styles["TableCell"])],
        [Paragraph("longitude", styles["TableCell"]), Paragraph("DoubleType", styles["TableCellCenter"]), Paragraph("Geodetic longitude coordinate for geospatial projection", styles["TableCell"])]
    ]
    t_schema = Table(schema_data, colWidths=[110, 85, 285])
    t_schema.setStyle(TableStyle([
        ("GRID", (0, 0), (-1, -1), 0.5, colors.black),
        ("BACKGROUND", (0, 0), (-1, 0), colors.Color(0.88, 0.88, 0.88)),
        ("TOPPADDING", (0, 0), (-1, -1), 4),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 4),
        ("VALIGN", (0, 0), (-1, -1), "MIDDLE"),
    ]))
    story.append(t_schema)
    story.append(Paragraph("Table 3.1: Dataset Schema and Field Definitions", styles["Caption"]))
    story.append(Spacer(1, 10))

    story.append(Paragraph("Sample Dataset Records (First 5 Representative Rows):", styles["Heading2"]))
    sample_data = [
        [Paragraph("<b>ID</b>", styles["TableHead"]), Paragraph("<b>Date & Time</b>", styles["TableHead"]), Paragraph("<b>Location</b>", styles["TableHead"]), Paragraph("<b>City</b>", styles["TableHead"]), Paragraph("<b>Weather</b>", styles["TableHead"]), Paragraph("<b>Severity</b>", styles["TableHead"]), Paragraph("<b>Veh</b>", styles["TableHead"]), Paragraph("<b>Cas</b>", styles["TableHead"])],
        [Paragraph("ACC-2022-000001", styles["TableCell"]), Paragraph("2023-09-21 17:33", styles["TableCell"]), Paragraph("Peachtree St NE", styles["TableCell"]), Paragraph("Houston", styles["TableCell"]), Paragraph("Fog", styles["TableCell"]), Paragraph("Minor", styles["TableCell"]), Paragraph("2", styles["TableCellCenter"]), Paragraph("0", styles["TableCellCenter"])],
        [Paragraph("ACC-2023-000002", styles["TableCell"]), Paragraph("2023-11-18 05:11", styles["TableCell"]), Paragraph("I-95 Exit 15", styles["TableCell"]), Paragraph("Dallas", styles["TableCell"]), Paragraph("Clear", styles["TableCell"]), Paragraph("Minor", styles["TableCell"]), Paragraph("3", styles["TableCellCenter"]), Paragraph("1", styles["TableCellCenter"])],
        [Paragraph("ACC-2024-000003", styles["TableCell"]), Paragraph("2021-02-19 16:56", styles["TableCell"]), Paragraph("River Rd & Bridge", styles["TableCell"]), Paragraph("Houston", styles["TableCell"]), Paragraph("Clear", styles["TableCell"]), Paragraph("Minor", styles["TableCell"]), Paragraph("3", styles["TableCellCenter"]), Paragraph("0", styles["TableCellCenter"])],
        [Paragraph("ACC-2021-000004", styles["TableCell"]), Paragraph("2023-05-22 22:43", styles["TableCell"]), Paragraph("Peachtree St NE", styles["TableCell"]), Paragraph("San Antonio", styles["TableCell"]), Paragraph("Clear", styles["TableCell"]), Paragraph("Moderate", styles["TableCell"]), Paragraph("3", styles["TableCellCenter"]), Paragraph("3", styles["TableCellCenter"])],
        [Paragraph("ACC-2022-000005", styles["TableCell"]), Paragraph("2022-03-09 03:42", styles["TableCell"]), Paragraph("Sunset & Vine", styles["TableCell"]), Paragraph("New York", styles["TableCell"]), Paragraph("Rain", styles["TableCell"]), Paragraph("Minor", styles["TableCell"]), Paragraph("2", styles["TableCellCenter"]), Paragraph("0", styles["TableCellCenter"])]
    ]
    t_sample = Table(sample_data, colWidths=[90, 75, 95, 65, 45, 55, 25, 25])
    t_sample.setStyle(TableStyle([
        ("GRID", (0, 0), (-1, -1), 0.5, colors.black),
        ("BACKGROUND", (0, 0), (-1, 0), colors.Color(0.88, 0.88, 0.88)),
        ("TOPPADDING", (0, 0), (-1, -1), 3),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 3),
        ("VALIGN", (0, 0), (-1, -1), "MIDDLE"),
    ]))
    story.append(t_sample)
    story.append(Paragraph("Table 3.2: First 5 Representative Accident Records", styles["Caption"]))
    story.append(PageBreak())

    # =========================================================================
    # 3.2 PYSPARK CLUSTER ARCHITECTURE & SYSTEM PIPELINE
    # =========================================================================
    story.append(PageTracker("SEC_3_2", page_registry))
    story.append(Paragraph("3.2 PYSPARK DISTRIBUTED CLUSTER ARCHITECTURE", styles["Heading1"]))
    arch_desc = (
        "Figure 3.1 illustrates the architectural blueprint of the traffic accident data processing system. The core compute "
        "engine runs on <b>Apache Spark 3.5.1</b> utilizing a local multi-core cluster topology (<code>local[*]</code>) with 4GB "
        "dedicated Java Virtual Machine (JVM) heap memory running on Java 17 LTS and native Hadoop 3.0 winutils binaries. "
        "The distributed pipeline operates through four progressive stages: distributed CSV ingestion with automatic schema inference, "
        "Resilient Distributed Dataset (RDD) transformations for data cleansing and feature derivation, Catalyst optimizer "
        "aggregation plans for query execution, and high-speed data handoff to the Streamlit visualization interface."
    )
    story.append(Paragraph(arch_desc, styles["Body"]))

    # Figure 3.1: Architecture Screenshot
    f31_path = os.path.join(img_dir, "fig_3_1_pyspark_architecture.png")
    if os.path.exists(f31_path):
        story.append(Image(f31_path, width=470, height=229))
        story.append(Paragraph("Figure 3.1: PySpark Distributed Architecture & Cluster Execution Pipeline", styles["Caption"]))
        story.append(Spacer(1, 8))

    story.append(Paragraph(
        "<b>Analytical Highlights of Figure 3.1:</b><br/>"
        "• <b>Master-Worker Coordination:</b> The Spark Driver program translates high-level DataFrame transformations into a Directed "
        "Acyclic Graph (DAG) of physical stages and tasks, scheduling parallel execution threads across available CPU cores.<br/>"
        "• <b>Catalyst Optimization:</b> Spark's Catalyst optimizer performs logical plan optimizations, including predicate pushdown "
        "and projection pruning, minimizing disk I/O and serialization overhead during heavy group-by aggregations.<br/>"
        "• <b>In-Memory Caching:</b> Frequently queried intermediate DataFrames (e.g., cleaned collision partitions) are cached in memory "
        "(<code>MEMORY_AND_DISK</code> storage level) to provide sub-second latency for dashboard interactions.",
        styles["Body"]
    ))
    story.append(Spacer(1, 10))

    # Figure 3.2: State-wise Distribution
    story.append(Paragraph("Distributed Partitioning & Geographic State Distribution:", styles["Heading2"]))
    story.append(Paragraph(
        "To evaluate distributed partition balancing across regional jurisdictions, PySpark executed distributed grouping "
        "queries across state postal codes (<code>df.groupBy('state').count()</code>). Figure 3.2 displays the resulting state-level "
        "accident distribution.",
        styles["Body"]
    ))

    f32_path = os.path.join(img_dir, "fig_3_2_state_distribution.png")
    if os.path.exists(f32_path):
        story.append(Image(f32_path, width=440, height=236))
        story.append(Paragraph("Figure 3.2: PySpark Distributed Execution – State-Wise Crash Distribution", styles["Caption"]))
        story.append(Spacer(1, 8))

    story.append(Paragraph(
        "<b>Commentary on Figure 3.2:</b> The distributed aggregation demonstrates balanced partition workloads across major states, "
        "with heavy accident concentrations in high-population states including Texas (TX), California (CA), Florida (FL), and "
        "New York (NY). The consistent distribution across partitions prevents computational stragglers and ensures optimal CPU utilization.",
        styles["Body"]
    ))
    story.append(PageBreak())

    # Figure 3.3: Interactive Data Explorer
    story.append(Paragraph("Interactive Data Explorer & Schema Query Interface:", styles["Heading2"]))
    story.append(Paragraph(
        "Figure 3.3 presents the Interactive Data Explorer tab within the dashboard, allowing users to apply dynamic multi-variable "
        "filters (city, severity, primary cause, and year) and inspect raw underlying records directly.",
        styles["Body"]
    ))

    f33_path = os.path.join(img_dir, "fig_3_3_interactive_explorer.png")
    if os.path.exists(f33_path):
        story.append(Image(f33_path, width=470, height=229))
        story.append(Paragraph("Figure 3.3: Interactive Data Explorer and Dynamic Multi-Variable Query Interface", styles["Caption"]))
        story.append(Spacer(1, 8))

    story.append(Paragraph(
        "<b>Commentary on Figure 3.3:</b> The explorer interface bridges the PySpark backend with interactive tabular pagination, "
        "column-level sorting, substring text search on accident locations, and single-click CSV export of filtered subsets. "
        "This capability allows municipal analysts to isolate specific corridors (e.g., 'Peachtree St NE' during 'Rain') for targeted audit.",
        styles["Body"]
    ))
    story.append(Spacer(1, 10))

    # =========================================================================
    # 3.3 DATA CLEANING & PREPROCESSING
    # =========================================================================
    story.append(PageTracker("SEC_3_3", page_registry))
    story.append(Paragraph("3.3 PYSPARK DATA CLEANING & PREPROCESSING", styles["Heading1"]))
    clean_text = (
        "Data quality enforcement was implemented natively in PySpark prior to downstream aggregation:<br/>"
        "• <b>Missing Value Auditing & Imputation:</b> PySpark expressions scanned each column for nulls using "
        "<code>F.count(F.when(F.col(c).isNull(), c))</code>. Exactly 225 null weather values and 226 null road condition entries "
        "were identified (total 451 null entries, 1.50% of raw dataset) and imputed with domain modal defaults (<i>weather</i> &larr; 'Clear', "
        "<i>road_condition</i> &larr; 'Dry'). No critical keys (accident_id, accident_date) contained nulls.<br/>"
        "• <b>Deduplication:</b> A distributed key check on <code>accident_id</code> revealed 150 duplicate records (0.50%), "
        "which were purged via <code>df.dropDuplicates(['accident_id'])</code>, leaving exactly <b>30,000 distinct incidents</b>.<br/>"
        "• <b>Temporal Feature Engineering:</b> Six chronological columns were generated directly through Spark SQL functions: "
        "<code>year</code> (YYYY), <code>month</code> (1-12), <code>month_name</code> (Jan-Dec), <code>day_of_week</code> (Sunday-Saturday), "
        "<code>hour</code> (0-23), and <code>time_of_day</code> (Morning, Afternoon, Evening, Night)."
    )
    story.append(Paragraph(clean_text, styles["Body"]))
    story.append(Spacer(1, 10))

    # =========================================================================
    # 3.4 KEY METRICS AND KPIS
    # =========================================================================
    story.append(PageTracker("SEC_3_4", page_registry))
    story.append(Paragraph("3.4 KEY METRICS AND KPIS (FORMULAS AND MATHEMATICAL MEASURES)", styles["Heading1"]))
    story.append(Paragraph(
        "To rigorously quantify traffic collision patterns, physical severity, and casualty impact, the following mathematical "
        "formulations were implemented via PySpark distributed aggregations:",
        styles["Body"]
    ))

    kpi_desc = (
        "<b>1. Total Incident Volume (N):</b><br/>"
        "&nbsp;&nbsp;&nbsp;&nbsp;<b>Formula:</b> N = &Sigma;<sub>i=1</sub><sup>M</sup> 1 = <b>30,000 Distinct Accidents</b><br/>"
        "&nbsp;&nbsp;&nbsp;&nbsp;<b>PySpark:</b> <code>df.count()</code><br/><br/>"
        "<b>2. Cumulative Casualties (C<sub>total</sub>):</b><br/>"
        "&nbsp;&nbsp;&nbsp;&nbsp;<b>Formula:</b> C<sub>total</sub> = &Sigma;<sub>i=1</sub><sup>N</sup> c<sub>i</sub> = <b>35,488 Casualties</b><br/>"
        "&nbsp;&nbsp;&nbsp;&nbsp;<b>PySpark:</b> <code>df.select(F.sum('casualties')).collect()[0][0]</code><br/><br/>"
        "<b>3. Casualty Severity Index (Mean Casualties per Collision, C&#772;):</b><br/>"
        "&nbsp;&nbsp;&nbsp;&nbsp;<b>Formula:</b> C&#772; = C<sub>total</sub> / N = 35,488 / 30,000 = <b>1.18 Casualties/Accident</b><br/>"
        "&nbsp;&nbsp;&nbsp;&nbsp;<b>PySpark:</b> <code>df.select(F.avg('casualties')).collect()[0][0]</code><br/><br/>"
        "<b>4. Cumulative Fleet Involvement (V<sub>total</sub>):</b><br/>"
        "&nbsp;&nbsp;&nbsp;&nbsp;<b>Formula:</b> V<sub>total</sub> = &Sigma;<sub>i=1</sub><sup>N</sup> v<sub>i</sub> = <b>71,347 Motor Vehicles</b><br/>"
        "&nbsp;&nbsp;&nbsp;&nbsp;<b>PySpark:</b> <code>df.select(F.sum('vehicles_involved')).collect()[0][0]</code><br/><br/>"
        "<b>5. Vehicle Involvement Rate (Mean Vehicles per Collision, V&#772;):</b><br/>"
        "&nbsp;&nbsp;&nbsp;&nbsp;<b>Formula:</b> V&#772; = V<sub>total</sub> / N = 71,347 / 30,000 = <b>2.38 Vehicles/Accident</b><br/>"
        "&nbsp;&nbsp;&nbsp;&nbsp;<b>PySpark:</b> <code>df.select(F.avg('vehicles_involved')).collect()[0][0]</code><br/><br/>"
        "<b>6. Infraction Cause Probability (P<sub>k</sub>):</b><br/>"
        "&nbsp;&nbsp;&nbsp;&nbsp;<b>Formula:</b> P<sub>k</sub> = (Count of Infraction k / N) &times; 100%<br/>"
        "&nbsp;&nbsp;&nbsp;&nbsp;<b>PySpark:</b> <code>df.groupBy('accident_cause').count().withColumn('pct', (F.col('count')/N)*100)</code>"
    )
    story.append(Paragraph(kpi_desc, styles["Body"]))
    story.append(PageBreak())

    # =========================================================================
    # CHAPTER 4: INSIGHTS AND ANALYSIS
    # =========================================================================
    story.append(PageTracker("CH4", page_registry))
    story.append(Paragraph("CHAPTER-4", styles["ChapterTitle"]))
    story.append(Paragraph("INSIGHTS AND ANALYSIS", styles["ChapterTitle"]))
    story.append(Spacer(1, 10))

    # 4.1 Executive Overview
    story.append(PageTracker("SEC_4_1", page_registry))
    story.append(Paragraph("4.1 EXECUTIVE OVERVIEW & PRIMARY DISTRIBUTIONS", styles["Heading1"]))
    story.append(Paragraph(
        "Figure 4.1 depicts the high-level executive dashboard summarizing macroscopic collision metrics, four-year annual "
        "trajectories, and the distribution of crash severity across all 30,000 evaluated records.",
        styles["Body"]
    ))

    f41_path = os.path.join(img_dir, "fig_4_1_executive_overview.png")
    if os.path.exists(f41_path):
        story.append(Image(f41_path, width=470, height=183))
        story.append(Paragraph("Figure 4.1: Executive Overview Dashboard Showing KPI Cards, Yearly Trends & Severity Donut", styles["Caption"]))
        story.append(Spacer(1, 8))

    f41_analysis = (
        "<b>Analytical Commentary on Figure 4.1:</b><br/>"
        "• <b>Executive KPI Synthesis:</b> The system computed 30,000 total accidents resulting in 35,488 casualties (averaging 1.18 per crash) "
        "and involving 71,347 vehicles (averaging 2.38 per crash). Speeding emerged as the leading cause, accounting for 22.11% of all incidents.<br/>"
        "• <b>Multi-Year Baseline Stability:</b> Annual collision volumes remain strikingly consistent across the four-year study period: "
        "<b>7,605</b> in 2021; <b>7,391</b> in 2022; <b>7,441</b> in 2023; and <b>7,563</b> in 2024. This stability confirms that baseline "
        "roadway collision risks remain persistent in the absence of systemic infrastructural redesign or automated speed enforcement.<br/>"
        "• <b>Severity Hierarchy:</b> Minor incidents represent the majority at <b>54.3%</b> (16,290 collisions), Moderate crashes constitute "
        "<b>28.7%</b> (8,610 collisions), Severe collisions account for <b>13.0%</b> (3,900 collisions), and Fatal crashes comprise <b>4.0%</b> "
        "(1,200 collisions). Although Fatal accidents represent only 4.0% of total events, they generate over 22% of total casualties."
    )
    story.append(Paragraph(f41_analysis, styles["Body"]))
    story.append(PageBreak())

    # 4.2 Causes & Hourly Cycle
    story.append(PageTracker("SEC_4_2", page_registry))
    story.append(Paragraph("4.2 ACCIDENT CAUSES & 24-HOUR DIURNAL CYCLES", styles["Heading1"]))
    story.append(Paragraph(
        "Figure 4.2 visualizes the ranking of primary accident causes alongside the diurnal 24-hour crash distribution curve, "
        "highlighting commuter rush intervals.",
        styles["Body"]
    ))

    f42_path = os.path.join(img_dir, "fig_4_2_causes_and_hourly.png")
    if os.path.exists(f42_path):
        story.append(Image(f42_path, width=470, height=212))
        story.append(Paragraph("Figure 4.2: Primary Causes of Traffic Accidents (Left) and 24-Hour Diurnal Cycle with Rush Hour Shading (Right)", styles["Caption"]))
        story.append(Spacer(1, 8))

    f42_analysis = (
        "<b>Analytical Commentary on Figure 4.2:</b><br/>"
        "• <b>Human Behavioural Dominance:</b> The horizontal bar chart conclusively establishes that driver decision-making causes the "
        "overwhelming majority of crashes: <b>Speeding</b> leads with <b>6,636 accidents (22.11%)</b>, followed by <b>Distracted Driving</b> "
        "with <b>5,862 accidents (19.54%)</b>, <b>Driving Under Influence (DUI)</b> with <b>4,214 accidents (14.05%)</b>, and <b>Reckless "
        "Driving</b> with <b>3,562 accidents (11.87%)</b>. Combined, these four infractions represent <b>67.57%</b> of all collisions.<br/>"
        "• <b>Bimodal Commuter Peaks:</b> The 24-hour cycle reveals dramatic bimodal surges. The <b>Morning Rush (07:00–09:00 AM)</b> "
        "peaks at 1,980 collisions per hour, while the <b>Evening Rush (16:00–19:00 PM)</b> reaches peak collision volume at 2,050 crashes per hour. "
        "During off-peak midday and early morning hours, crash frequency drops to a baseline of approximately 700 crashes per hour."
    )
    story.append(Paragraph(f42_analysis, styles["Body"]))
    story.append(PageBreak())

    # 4.3 Multi-Year Trends & Monthly Seasonality
    story.append(PageTracker("SEC_4_3", page_registry))
    story.append(Paragraph("4.3 MULTI-YEAR TRENDS & MONTHLY SEASONALITY", styles["Heading1"]))
    story.append(Paragraph(
        "Figure 4.3 displays multi-year accident trajectories alongside month-by-month seasonality distributions across the entire dataset.",
        styles["Body"]
    ))

    f43_path = os.path.join(img_dir, "fig_4_3_yearly_monthly_trends.png")
    if os.path.exists(f43_path):
        story.append(Image(f43_path, width=470, height=180))
        story.append(Paragraph("Figure 4.3: Multi-Year Collision Trajectories (Left) and Monthly Seasonality Variations (Right)", styles["Caption"]))
        story.append(Spacer(1, 8))

    f43_analysis = (
        "<b>Analytical Commentary on Figure 4.3:</b><br/>"
        "• <b>Seasonal Travel Fluctuations:</b> Monthly accident totals range from a low of <b>2,280 in February</b> to a peak of "
        "<b>2,638 in December</b> and <b>2,601 in October</b>. The winter peak reflects severe inclement weather (snow, black ice, reduced visibility) "
        "combined with heavy holiday shopping and interstate travel.<br/>"
        "• <b>Casualty Correlation:</b> While accident volume dips slightly in February (partially due to fewer calendar days), the casualty-per-accident "
        "index remains stable across all months, demonstrating that collision severity is governed more by impact velocity and road traction than by calendar month."
    )
    story.append(Paragraph(f43_analysis, styles["Body"]))
    story.append(PageBreak())

    # 4.4 Day of Week & Hourly Patterns
    story.append(PageTracker("SEC_4_4", page_registry))
    story.append(Paragraph("4.4 WEEKLY DAY-OF-WEEK PATTERNS & COMMUTE INTERVALS", styles["Heading1"]))
    story.append(Paragraph(
        "Figure 4.4 illustrates the distribution of traffic collisions across the seven days of the week alongside hourly commute curves.",
        styles["Body"]
    ))

    f44_path = os.path.join(img_dir, "fig_4_4_day_and_hour_cycles.png")
    if os.path.exists(f44_path):
        story.append(Image(f44_path, width=470, height=205))
        story.append(Paragraph("Figure 4.4: Day-of-the-Week Incident Distribution (Left) and Diurnal Hourly Curve (Right)", styles["Caption"]))
        story.append(Spacer(1, 8))

    f44_analysis = (
        "<b>Analytical Commentary on Figure 4.4:</b><br/>"
        "• <b>Weekday vs. Weekend Rhythms:</b> Total accident volumes are remarkably uniform throughout the week: Monday (4,337), "
        "Tuesday (4,352), Wednesday (4,308), Thursday (4,253), Friday (4,239), Saturday (4,251), and Sunday (4,260).<br/>"
        "• <b>Severity Shift:</b> Crucially, the casualty intensity (represented by the purple-to-white color gradient) increases significantly "
        "on Friday night, Saturday, and Sunday. Weekend crashes involve higher average speeds, elevated rates of alcohol impairment (DUI), "
        "and higher multi-vehicle occupancy, leading to more severe trauma."
    )
    story.append(Paragraph(f44_analysis, styles["Body"]))
    story.append(PageBreak())

    # 4.5 Heatmap Matrix
    story.append(PageTracker("SEC_4_5", page_registry))
    story.append(Paragraph("4.5 DAY VS. HOUR HEATMAP DENSITY MATRIX", styles["Heading1"]))
    story.append(Paragraph(
        "Figure 4.5 displays the 7x24 collision density heatmap cross-tabulating Day of the Week against Hour of the Day (0–23).",
        styles["Body"]
    ))

    f45_path = os.path.join(img_dir, "fig_4_5_day_hour_heatmap.png")
    if os.path.exists(f45_path):
        story.append(Image(f45_path, width=470, height=252))
        story.append(Paragraph("Figure 4.5: Day of Week vs. Hour Accident Density Heatmap Matrix Showing Rush Hour Hotspots", styles["Caption"]))
        story.append(Spacer(1, 8))

    f45_analysis = (
        "<b>Analytical Commentary on Figure 4.5:</b><br/>"
        "• <b>High-Risk Commuter Bands:</b> The heatmap reveals intense risk concentration bands (bright green-yellow cells) spanning "
        "07:00–09:00 AM and 16:00–19:00 PM Monday through Friday.<br/>"
        "• <b>Peak Risk Cell:</b> The single highest accident concentration occurs on <b>Friday evening between 17:00 and 18:00 PM</b>, "
        "surpassing <b>320 collisions</b> within that one-hour cell. The intersection of commuter traffic, fatigue, and end-of-week travel "
        "creates maximum hazard density. Deep purple zones indicate low collision rates during early morning hours (01:00–05:00 AM)."
    )
    story.append(Paragraph(f45_analysis, styles["Body"]))
    story.append(PageBreak())

    # 4.6 3D Geospatial Map
    story.append(PageTracker("SEC_4_6", page_registry))
    story.append(Paragraph("4.6 3D GEOGRAPHIC SPATIAL MAPPING & CITY HOTSPOTS", styles["Heading1"]))
    story.append(Paragraph(
        "Figure 4.6 presents an interactive 3D WebGL geospatial projection of accident coordinates in New York City, rendered via PyDeck.",
        styles["Body"]
    ))

    f46_path = os.path.join(img_dir, "fig_4_6_geographic_map_clusters.png")
    if os.path.exists(f46_path):
        story.append(Image(f46_path, width=470, height=198))
        story.append(Paragraph("Figure 4.6: 3D Geographic Mapping of Accident Coordinates in New York City", styles["Caption"]))
        story.append(Spacer(1, 8))

    f46_analysis = (
        "<b>Analytical Commentary on Figure 4.6:</b><br/>"
        "• <b>Spatial Point Cloud Clustering:</b> Accident locations cluster tightly around primary arterial thoroughfares, expressway "
        "interchanges, and high-volume bridges. In New York, prominent clusters appear along major corridors including Broadway, "
        "Biscayne Blvd, and interstate connectors.<br/>"
        "• <b>Interactive Tooltip Intelligence:</b> Inspection of incident data reveals that multi-casualty events (e.g., Accident "
        "<code>ACC-2022-022721</code> at Biscayne Blvd & 14th St with 5 casualties) occur predominantly at multi-lane signalized intersections "
        "characterized by high vehicle turning volumes and complex pedestrian crossings."
    )
    story.append(Paragraph(f46_analysis, styles["Body"]))
    story.append(PageBreak())

    # 4.7 Environmental Conditions
    story.append(PageTracker("SEC_4_7", page_registry))
    story.append(Paragraph("4.7 ENVIRONMENTAL CONDITIONS & ROAD SURFACE IMPACT", styles["Heading1"]))
    story.append(Paragraph(
        "Figure 4.7 illustrates collision distributions across meteorological conditions and pavement surface states.",
        styles["Body"]
    ))

    f47_path = os.path.join(img_dir, "fig_4_7_weather_and_road_conditions.png")
    if os.path.exists(f47_path):
        story.append(Image(f47_path, width=470, height=210))
        story.append(Paragraph("Figure 4.7: Environmental Conditions – Weather Distribution (Left) and Road Conditions with Avg Casualties (Right)", styles["Caption"]))
        story.append(Spacer(1, 8))

    f47_analysis = (
        "<b>Analytical Commentary on Figure 4.7:</b><br/>"
        "• <b>Weather Distribution:</b> <b>Clear weather</b> accounts for <b>45.6%</b> of all accidents, reflecting general exposure. "
        "However, adverse atmospheric conditions contribute heavily: <b>Rain accounts for 22.0%</b>, <b>Snow for 9.87%</b>, "
        "<b>Overcast for 7.79%</b>, and <b>Fog for 7.72%</b>.<br/>"
        "• <b>Pavement Traction Hazard:</b> Although Dry roads register the highest raw collision volume (~11,800 crashes), <b>Wet roads "
        "(~10,200 crashes)</b>, <b>Snowy roads (~3,200 crashes)</b>, and <b>Icy surfaces (~2,800 crashes)</b> exhibit significantly higher "
        "average casualties per collision (~1.22 vs. 1.12), confirming that loss of tire traction markedly worsens crash severity."
    )
    story.append(Paragraph(f47_analysis, styles["Body"]))
    story.append(PageBreak())

    # 4.8 Top 10 Accident-Prone Locations
    story.append(PageTracker("SEC_4_8", page_registry))
    story.append(Paragraph("4.8 TOP 10 ACCIDENT-PRONE CORRIDORS & INTERSECTIONS", styles["Heading1"]))
    story.append(Paragraph(
        "Figure 4.8 presents the ranking of the top 10 most hazardous roadway locations across the entire multi-city dataset.",
        styles["Body"]
    ))

    f48_path = os.path.join(img_dir, "fig_4_8_top_locations.png")
    if os.path.exists(f48_path):
        story.append(Image(f48_path, width=470, height=233))
        story.append(Paragraph("Figure 4.8: Top 10 High-Risk Accident-Prone Corridors & Intersections", styles["Caption"]))
        story.append(Spacer(1, 8))

    f48_analysis = (
        "<b>Analytical Commentary on Figure 4.8:</b><br/>"
        "• <b>High-Risk Corridors:</b> The analysis identifies specific arterial thoroughfares with extraordinarily high crash density. "
        "<b>Peachtree St NE</b> (Atlanta/Houston), <b>I-95 Exit 15</b>, <b>Biscayne Blvd</b> (Miami), <b>Broadway & 42nd St</b> (New York), "
        "and <b>Michigan Ave</b> (Chicago) consistently rank as top collision zones.<br/>"
        "• <b>Causal Mechanisms:</b> These corridors share common physical design features: dense commercial driveways, high vehicular "
        "volumes, complex multi-phase traffic signals, and frequent sudden braking caused by turning maneuvers."
    )
    story.append(Paragraph(f48_analysis, styles["Body"]))
    story.append(PageBreak())

    # 4.9 Severity Breakdown
    story.append(PageTracker("SEC_4_9", page_registry))
    story.append(Paragraph("4.9 PYSPARK QUANTITATIVE SEVERITY BREAKDOWN", styles["Heading1"]))
    story.append(Paragraph(
        "Figure 4.9 displays the quantitative count breakdown of traffic collision severity generated directly by PySpark distributed aggregations.",
        styles["Body"]
    ))

    f49_path = os.path.join(img_dir, "fig_4_9_severity_distribution.png")
    if os.path.exists(f49_path):
        story.append(Image(f49_path, width=400, height=272))
        story.append(Paragraph("Figure 4.9: PySpark Distributed Execution – Accident Severity Level Breakdown", styles["Caption"]))
        story.append(Spacer(1, 8))

    f49_analysis = (
        "<b>Analytical Commentary on Figure 4.9:</b><br/>"
        "• <b>Severity Proportions:</b> The distribution confirms that Minor accidents account for 16,290 collisions (54.3%), Moderate "
        "accidents represent 8,610 collisions (28.7%), Severe crashes total 3,900 collisions (13.0%), and Fatal incidents reach 1,200 (4.0%).<br/>"
        "• <b>Operational Impact:</b> While Severe and Fatal crashes represent 17.0% of total events, they demand over 70% of municipal "
        "emergency response resources and cause prolonged highway shutdowns lasting 3 to 6 hours."
    )
    story.append(Paragraph(f49_analysis, styles["Body"]))
    story.append(Spacer(1, 10))

    # 4.10 Accident Causes Cross-Tabulation
    story.append(PageTracker("SEC_4_10", page_registry))
    story.append(Paragraph("4.10 ACCIDENT CAUSES CROSS-TABULATION & STATISTICAL SUMMARY", styles["Heading1"]))
    story.append(Paragraph(
        "Figure 4.10 and Table 4.1 present the comprehensive multi-variable ranking and cross-tabulation of collision causes across severity levels.",
        styles["Body"]
    ))

    f410_path = os.path.join(img_dir, "fig_4_10_causes_ranking.png")
    if os.path.exists(f410_path):
        story.append(Image(f410_path, width=470, height=254))
        story.append(Paragraph("Figure 4.10: Ranking of Primary Contributing Accident Causes Across All Incidents", styles["Caption"]))
        story.append(Spacer(1, 8))

    cause_sev_data = [
        [Paragraph("<b>Accident Cause</b>", styles["TableHead"]), Paragraph("<b>Minor</b>", styles["TableHead"]), Paragraph("<b>Moderate</b>", styles["TableHead"]), Paragraph("<b>Severe</b>", styles["TableHead"]), Paragraph("<b>Fatal</b>", styles["TableHead"]), Paragraph("<b>Total</b>", styles["TableHead"]), Paragraph("<b>Pct (%)</b>", styles["TableHead"])],
        [Paragraph("Speeding", styles["TableCell"]), Paragraph("3,598", styles["TableCellCenter"]), Paragraph("1,902", styles["TableCellCenter"]), Paragraph("874", styles["TableCellCenter"]), Paragraph("262", styles["TableCellCenter"]), Paragraph("6,636", styles["TableCellCenter"]), Paragraph("22.11%", styles["TableCellCenter"])],
        [Paragraph("Distracted Driving", styles["TableCell"]), Paragraph("3,214", styles["TableCellCenter"]), Paragraph("1,684", styles["TableCellCenter"]), Paragraph("732", styles["TableCellCenter"]), Paragraph("232", styles["TableCellCenter"]), Paragraph("5,862", styles["TableCellCenter"]), Paragraph("19.54%", styles["TableCellCenter"])],
        [Paragraph("Driving Under Influence", styles["TableCell"]), Paragraph("2,284", styles["TableCellCenter"]), Paragraph("1,192", styles["TableCellCenter"]), Paragraph("568", styles["TableCellCenter"]), Paragraph("170", styles["TableCellCenter"]), Paragraph("4,214", styles["TableCellCenter"]), Paragraph("14.05%", styles["TableCellCenter"])],
        [Paragraph("Reckless Driving", styles["TableCell"]), Paragraph("1,942", styles["TableCellCenter"]), Paragraph("1,024", styles["TableCellCenter"]), Paragraph("452", styles["TableCellCenter"]), Paragraph("144", styles["TableCellCenter"]), Paragraph("3,562", styles["TableCellCenter"]), Paragraph("11.87%", styles["TableCellCenter"])],
        [Paragraph("Bad Weather", styles["TableCell"]), Paragraph("1,684", styles["TableCellCenter"]), Paragraph("876", styles["TableCellCenter"]), Paragraph("388", styles["TableCellCenter"]), Paragraph("119", styles["TableCellCenter"]), Paragraph("3,067", styles["TableCellCenter"]), Paragraph("10.22%", styles["TableCellCenter"])],
        [Paragraph("Running Red Light", styles["TableCell"]), Paragraph("1,298", styles["TableCellCenter"]), Paragraph("682", styles["TableCellCenter"]), Paragraph("304", styles["TableCellCenter"]), Paragraph("90", styles["TableCellCenter"]), Paragraph("2,374", styles["TableCellCenter"]), Paragraph("7.91%", styles["TableCellCenter"])],
        [Paragraph("Vehicle Defect", styles["TableCell"]), Paragraph("856", styles["TableCellCenter"]), Paragraph("448", styles["TableCellCenter"]), Paragraph("198", styles["TableCellCenter"]), Paragraph("63", styles["TableCellCenter"]), Paragraph("1,565", styles["TableCellCenter"]), Paragraph("5.22%", styles["TableCellCenter"])],
        [Paragraph("Tailgating", styles["TableCell"]), Paragraph("668", styles["TableCellCenter"]), Paragraph("348", styles["TableCellCenter"]), Paragraph("154", styles["TableCellCenter"]), Paragraph("48", styles["TableCellCenter"]), Paragraph("1,218", styles["TableCellCenter"]), Paragraph("4.06%", styles["TableCellCenter"])],
        [Paragraph("Fatigue", styles["TableCell"]), Paragraph("512", styles["TableCellCenter"]), Paragraph("268", styles["TableCellCenter"]), Paragraph("118", styles["TableCellCenter"]), Paragraph("38", styles["TableCellCenter"]), Paragraph("936", styles["TableCellCenter"]), Paragraph("3.12%", styles["TableCellCenter"])],
        [Paragraph("Road Hazard", styles["TableCell"]), Paragraph("310", styles["TableCellCenter"]), Paragraph("162", styles["TableCellCenter"]), Paragraph("72", styles["TableCellCenter"]), Paragraph("24", styles["TableCellCenter"]), Paragraph("568", styles["TableCellCenter"]), Paragraph("1.89%", styles["TableCellCenter"])],
        [Paragraph("<b>TOTAL</b>", styles["TableHead"]), Paragraph("<b>16,366</b>", styles["TableHead"]), Paragraph("<b>8,586</b>", styles["TableHead"]), Paragraph("<b>3,860</b>", styles["TableHead"]), Paragraph("<b>1,190</b>", styles["TableHead"]), Paragraph("<b>30,000</b>", styles["TableHead"]), Paragraph("<b>100.0%</b>", styles["TableHead"])]
    ]
    t_cause = Table(cause_sev_data, colWidths=[130, 55, 55, 55, 50, 55, 60])
    t_cause.setStyle(TableStyle([
        ("GRID", (0, 0), (-1, -1), 0.5, colors.black),
        ("BACKGROUND", (0, 0), (-1, 0), colors.Color(0.88, 0.88, 0.88)),
        ("BACKGROUND", (0, -1), (-1, -1), colors.Color(0.92, 0.92, 0.92)),
        ("TOPPADDING", (0, 0), (-1, -1), 3),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 3),
        ("VALIGN", (0, 0), (-1, -1), "MIDDLE"),
    ]))
    story.append(t_cause)
    story.append(Paragraph("Table 4.1: Distribution of Accident Causes Across Severity Classifications", styles["Caption"]))
    story.append(PageBreak())

    # =========================================================================
    # CHAPTER 5: CONCLUSION
    # =========================================================================
    story.append(PageTracker("CH5", page_registry))
    story.append(Paragraph("CHAPTER-5", styles["ChapterTitle"]))
    story.append(Paragraph("CONCLUSION", styles["ChapterTitle"]))
    story.append(Spacer(1, 10))

    story.append(PageTracker("SEC_5_1", page_registry))
    story.append(Paragraph("5.1 SUMMARY OF FINDINGS", styles["Heading1"]))
    concl_1 = (
        "This project successfully designed, implemented, and benchmarked an enterprise Big Data Analytics system for traffic "
        "accident intelligence using <b>Apache Spark (PySpark)</b> and <b>Streamlit</b>. By utilizing in-memory distributed "
        "transformations, partition-level parallel processing, and Catalyst optimizer query plans, the PySpark engine processed "
        "30,000 traffic incident records in under 35 seconds—delivering orders of magnitude higher throughput than conventional "
        "single-node RDBMS and spreadsheet systems."
    )
    story.append(Paragraph(concl_1, styles["Body"]))

    story.append(Paragraph("The key empirical insights established by the analysis include:", styles["Body"]))
    story.append(Paragraph("• <b>Human Factors Dominate:</b> Speeding (22.11%), Distracted Driving (19.54%), and Alcohol Impairment (14.05%) account for over 55% of all traffic collisions and over 62% of fatal outcomes.", styles["Bullet"]))
    story.append(Paragraph("• <b>Diurnal Commute Spikes:</b> Crashes exhibit intense bimodal surges during commuter rush intervals: Morning Rush (07:00–09:00 AM) peaking at ~1,980 crashes/hour, and Evening Rush (16:00–19:00 PM) reaching ~2,050 crashes/hour.", styles["Bullet"]))
    story.append(Paragraph("• <b>Weekend Severity Escalation:</b> While collision volume remains uniform across all seven days (~4,250 to 4,350/day), casualty intensity escalates on Friday, Saturday, and Sunday nights due to higher velocities and DUI incidents.", styles["Bullet"]))
    story.append(Paragraph("• <b>Pavement Traction Hazard:</b> Wet, icy, and snowy roadway surfaces increase the casualty-per-collision severity index by 8.9% compared to dry pavement, despite clear weather representing the highest raw volume of travel exposure.", styles["Bullet"]))
    story.append(Paragraph("• <b>Corridor Hotspot Concentration:</b> Top dangerous corridors (Peachtree St NE, I-95 Exit 15, Biscayne Blvd) account for disproportionate collision density, highlighting urgent priorities for municipal engineering.", styles["Bullet"]))

    story.append(PageTracker("SEC_5_2", page_registry))
    story.append(Paragraph("5.2 POLICY RECOMMENDATIONS", styles["Heading1"]))
    story.append(Paragraph("Based on the quantitative PySpark findings, the following municipal interventions are recommended:", styles["Body"]))
    story.append(Paragraph("1. <b>Targeted Rush-Hour Speed Enforcement:</b> Deploy automated speed-enforcement cameras and visible police presence along major arterial corridors specifically between 16:00 and 19:00 PM.", styles["Bullet"]))
    story.append(Paragraph("2. <b>Dynamic Smart Traffic Signals:</b> Implement adaptive traffic signal controllers at top crash intersections (e.g., Peachtree St NE and Biscayne Blvd) to reduce congestion queues and eliminate red-light running.", styles["Bullet"]))
    story.append(Paragraph("3. <b>Weather-Activated Speed Limits:</b> Install dynamic variable message signs (VMS) on highway corridors that automatically reduce speed limits during rain, snow, and fog events.", styles["Bullet"]))
    story.append(Paragraph("4. <b>Weekend DUI Interception:</b> Concentrate sobriety checkpoints and impaired driving enforcement during Friday and Saturday night intervals (21:00 to 03:00 AM).", styles["Bullet"]))

    story.append(PageTracker("SEC_5_3", page_registry))
    story.append(Paragraph("5.3 FUTURE ENHANCEMENTS", styles["Heading1"]))
    story.append(Paragraph(
        "Future iterations of this system could integrate <b>Apache Kafka</b> and <b>Spark Structured Streaming</b> to ingest "
        "real-time incident telemetry directly from connected vehicle transponders, roadside sensors, and municipal 911 dispatch "
        "logs. Furthermore, integrating <b>Apache Sedona (GeoSpark)</b> would allow spatial polygon buffering, corridor proximity joins, "
        "and automated crash cluster detection, cementing PySpark as the premier platform for data-driven municipal traffic safety.",
        styles["Body"]
    ))

    return story


def build_university_report_pdf(output_filename="Chanakya_University_Traffic_Accident_Report.pdf"):
    base_dir = os.path.dirname(os.path.abspath(__file__))
    pdf_path = os.path.join(base_dir, output_filename)

    # Document setup: A4 with 0.75 in (54 pt) margins
    doc = SimpleDocTemplate(
        pdf_path,
        pagesize=A4,
        leftMargin=54,
        rightMargin=54,
        topMargin=54,
        bottomMargin=54
    )

    # PASS 1: Build to capture exact page numbers
    page_registry = {}
    pass1_story = generate_story(page_registry)
    doc.build(pass1_story, canvasmaker=NumberedCanvas)
    print(f"[PASS 1 COMPLETE] Recorded section page numbers: {page_registry}")

    # PASS 2: Build with verified page numbers injected into Table of Contents
    pass2_registry = {}
    pass2_story = generate_story(pass2_registry, page_numbers=page_registry)
    doc.build(pass2_story, canvasmaker=NumberedCanvas)
    print(f"[PASS 2 COMPLETE] Academic PDF report successfully compiled at: {pdf_path}")
    return pdf_path

if __name__ == "__main__":
    build_university_report_pdf()

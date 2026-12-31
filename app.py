
import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go

# --------------------------------------------------
# PAGE CONFIGURATION
# --------------------------------------------------

st.set_page_config(
    page_title="Sales & Revenue Analysis Dashboard",
    page_icon="📊",
    layout="wide",
    initial_sidebar_state="expanded"
)

# --------------------------------------------------
# COLOURS
# --------------------------------------------------

ORANGE = "#ff9900"
BLACK = "#222222"
WHITE = "#ffffff"
BACKGROUND = "#f4f4f4"

ORANGE_COLORS = [
    "#ff9900",
    "#ffad33",
    "#ffc266",
    "#e68a00",
    "#ffd699",
    "#cc7a00",
    "#f5a623"
]

# --------------------------------------------------
# CUSTOM CSS
# --------------------------------------------------

st.markdown("""
<style>

/* Main application background */
.stApp {
    background-color: #f4f4f4 !important;
    color: #222222 !important;
}

/* All general text */
html, body, [class*="css"],
.stApp,
.stApp p,
.stApp label,
.stApp span,
.stApp div {
    color: #222222;
}

/* Main title */
h1, h2, h3, h4, h5, h6 {
    color: #222222 !important;
    font-weight: 700 !important;
}

/* Markdown text */
.stMarkdown,
.stMarkdown p,
.stMarkdown li,
.stMarkdown strong {
    color: #222222 !important;
}

/* Sidebar */
section[data-testid="stSidebar"] {
    background-color: #ffffff !important;
}

section[data-testid="stSidebar"] * {
    color: #222222 !important;
}

/* Sidebar headings */
section[data-testid="stSidebar"] h1,
section[data-testid="stSidebar"] h2,
section[data-testid="stSidebar"] h3 {
    color: #222222 !important;
}

/* File uploader outer area */
[data-testid="stFileUploader"] {
    background-color: #ffffff !important;
    border: 1px solid #dddddd !important;
    border-radius: 10px !important;
    padding: 12px !important;
}

/* File uploader dropzone */
[data-testid="stFileUploaderDropzone"] {
    background-color: #ffffff !important;
    border: 1px dashed #999999 !important;
    color: #222222 !important;
}

/* All uploader text */
[data-testid="stFileUploader"] *,
[data-testid="stFileUploaderDropzone"] * {
    color: #222222 !important;
}

/* Browse files button */
[data-testid="stFileUploader"] button {
    background-color: #ffffff !important;
    color: #222222 !important;
    border: 1px solid #777777 !important;
    border-radius: 6px !important;
}

[data-testid="stFileUploader"] button:hover {
    background-color: #eeeeee !important;
    color: #000000 !important;
    border: 1px solid #222222 !important;
}

/* Input boxes */
.stTextInput input,
.stNumberInput input,
.stDateInput input {
    background-color: #ffffff !important;
    color: #222222 !important;
    border: 1px solid #cccccc !important;
}

/* Select boxes */
.stSelectbox div[data-baseweb="select"] {
    background-color: #ffffff !important;
    color: #222222 !important;
}

.stSelectbox div[data-baseweb="select"] * {
    color: #222222 !important;
}

/* Dropdown menus */
div[data-baseweb="popover"],
div[data-baseweb="menu"],
div[role="listbox"] {
    background-color: #ffffff !important;
}

div[data-baseweb="popover"] *,
div[data-baseweb="menu"] *,
div[role="option"] {
    color: #222222 !important;
}

/* KPI cards */
[data-testid="stMetric"] {
    background-color: #ffffff !important;
    border: 1px solid #eeeeee !important;
    border-left: 5px solid #ff9900 !important;
    border-radius: 10px !important;
    padding: 18px !important;
    box-shadow: 0 2px 6px rgba(0,0,0,0.05);
}

/* KPI labels */
[data-testid="stMetricLabel"],
[data-testid="stMetricLabel"] *,
[data-testid="stMetricValue"],
[data-testid="stMetricValue"] * {
    color: #222222 !important;
}

/* Dataframe */
[data-testid="stDataFrame"] {
    background-color: #ffffff !important;
}

/* Download button */
.stDownloadButton button {
    background-color: #ff9900 !important;
    color: #000000 !important;
    border: none !important;
    border-radius: 7px !important;
    font-weight: bold !important;
}

.stDownloadButton button:hover {
    background-color: #e68a00 !important;
    color: #000000 !important;
}

/* Other normal buttons */
.stButton button {
    background-color: #ff9900 !important;
    color: #000000 !important;
    border: none !important;
}

/* Top header */
[data-testid="stHeader"] {
    background-color: #ffffff !important;
}

/* Toolbar */
[data-testid="stToolbar"] {
    background-color: #ffffff !important;
}

[data-testid="stToolbar"] button,
[data-testid="stHeader"] button {
    background-color: #ffffff !important;
    color: #000000 !important;
}

/* Top-right menu text and icons */
[data-testid="stMainMenu"],
[data-testid="stMainMenu"] *,
[data-testid="stToolbar"] *,
[data-testid="stHeader"] * {
    color: #000000 !important;
}

/* Top-right menu buttons */
[data-testid="stMainMenu"] button,
[data-testid="stToolbar"] button {
    background-color: #ffffff !important;
    color: #000000 !important;
}

/* Menu SVG icons */
[data-testid="stMainMenu"] svg,
[data-testid="stToolbar"] svg,
[data-testid="stHeader"] svg {
    fill: #000000 !important;
    color: #000000 !important;
    stroke: #000000 !important;
}

/* Sidebar expand and collapse buttons */
[data-testid="stSidebarCollapsedControl"] button,
[data-testid="stSidebarCollapseButton"] button,
[data-testid="stSidebarExpandButton"] button,
button[aria-label="Expand sidebar"],
button[aria-label="Collapse sidebar"] {
    background-color: #ffffff !important;
    color: #000000 !important;
}

/* Sidebar arrow icons */
[data-testid="stSidebarCollapsedControl"] svg,
[data-testid="stSidebarCollapseButton"] svg,
[data-testid="stSidebarExpandButton"] svg,
button[aria-label="Expand sidebar"] svg,
button[aria-label="Collapse sidebar"] svg {
    color: #000000 !important;
    fill: #000000 !important;
    stroke: #000000 !important;
}

/* Arrow button hover */
[data-testid="stSidebarCollapsedControl"] button:hover,
[data-testid="stSidebarCollapseButton"] button:hover,
[data-testid="stSidebarExpandButton"] button:hover {
    background-color: #eeeeee !important;
}

/* General borders */
hr {
    border-color: #dddddd !important;
}

</style>
""", unsafe_allow_html=True)


# --------------------------------------------------
# DASHBOARD TITLE
# --------------------------------------------------

st.title("Sales & Revenue Analysis Dashboard")

st.markdown(
    "Analyze sales performance, revenue trends, products and regions."
)

st.markdown("---")


# --------------------------------------------------
# FILE UPLOAD
# --------------------------------------------------

st.subheader("Upload Your Dataset")

uploaded_file = st.file_uploader(
    "Upload CSV or Excel file",
    type=["csv", "xlsx", "xls"]
)


# --------------------------------------------------
# LOAD DATA
# --------------------------------------------------

df = None

if uploaded_file is not None:

    try:
        file_name = uploaded_file.name.lower()

        if file_name.endswith(".csv"):
            df = pd.read_csv(uploaded_file)

        else:
            df = pd.read_excel(uploaded_file)

    except Exception as e:
        st.error(f"Unable to read the uploaded file: {e}")


# --------------------------------------------------
# SAMPLE DATA WHEN NO FILE IS UPLOADED
# --------------------------------------------------

if df is None and uploaded_file is None:

    sample_data = {
        "Order ID": [
            101, 102, 103, 104, 105, 106,
            107, 108, 109, 110, 111, 112
        ],

        "Order Date": [
            "2026-01-05", "2026-01-10",
            "2026-01-15", "2026-02-03",
            "2026-02-12", "2026-02-20",
            "2026-03-05", "2026-03-14",
            "2026-03-22", "2026-03-28",
            "2026-04-04", "2026-04-15"
        ],

        "Product": [
            "Laptop", "Mouse", "Keyboard",
            "Mobile", "Monitor", "Mouse",
            "Laptop", "Keyboard", "Mobile",
            "Monitor", "Mouse", "Laptop"
        ],

        "Category": [
            "Electronics", "Accessories",
            "Accessories", "Electronics",
            "Electronics", "Accessories",
            "Electronics", "Accessories",
            "Electronics", "Electronics",
            "Accessories", "Electronics"
        ],

        "Quantity": [
            2, 5, 3, 4, 2, 8,
            1, 6, 3, 4, 10, 2
        ],

        "Unit Price": [
            45000, 500, 1200, 18000,
            12000, 500, 45000, 1200,
            18000, 12000, 500, 45000
        ],

        "Region": [
            "South", "North", "East",
            "West", "South", "East",
            "North", "West", "South",
            "East", "West", "South"
        ]
    }

    df = pd.DataFrame(sample_data)

    # WHITE BACKGROUND AND BLACK TEXT MESSAGE
    st.markdown(
        """
        <div style="
            background-color: #ffffff;
            color: #000000;
            padding: 12px 16px;
            border: 1px solid #dddddd;
            border-radius: 8px;
            margin: 10px 0;
        ">
            Showing sample data. Upload your own CSV or Excel file to analyze it.
        </div>
        """,
        unsafe_allow_html=True
    )


# --------------------------------------------------
# DATA VALIDATION
# --------------------------------------------------

if df is not None:

    required_columns = [
        "Order Date",
        "Product",
        "Category",
        "Quantity",
        "Unit Price",
        "Region"
    ]

    missing_columns = [
        col for col in required_columns
        if col not in df.columns
    ]

    if missing_columns:

        st.error(
            "Missing required columns: "
            + ", ".join(missing_columns)
        )

        st.stop()

    # --------------------------------------------------
    # DATA CLEANING
    # --------------------------------------------------

    df = df.copy()

    df["Order Date"] = pd.to_datetime(
        df["Order Date"],
        errors="coerce"
    )

    df["Quantity"] = pd.to_numeric(
        df["Quantity"],
        errors="coerce"
    )

    df["Unit Price"] = pd.to_numeric(
        df["Unit Price"],
        errors="coerce"
    )

    df = df.dropna(
        subset=[
            "Order Date",
            "Product",
            "Category",
            "Quantity",
            "Unit Price",
            "Region"
        ]
    )

    df["Revenue"] = (
        df["Quantity"] * df["Unit Price"]
    )

    if df.empty:
        st.warning("No valid records found in this dataset.")
        st.stop()

    # --------------------------------------------------
    # SIDEBAR FILTERS
    # --------------------------------------------------

    st.sidebar.title("Dashboard Filters")

    st.sidebar.markdown("---")

    selected_regions = st.sidebar.multiselect(
        "Select Region",
        options=sorted(df["Region"].dropna().unique()),
        default=sorted(df["Region"].dropna().unique())
    )

    selected_categories = st.sidebar.multiselect(
        "Select Category",
        options=sorted(df["Category"].dropna().unique()),
        default=sorted(df["Category"].dropna().unique())
    )

    min_date = df["Order Date"].min().date()
    max_date = df["Order Date"].max().date()

    selected_dates = st.sidebar.date_input(
        "Select Date Range",
        value=(min_date, max_date),
        min_value=min_date,
        max_value=max_date
    )

    # --------------------------------------------------
    # APPLY FILTERS
    # --------------------------------------------------

    filtered_df = df[
        (df["Region"].isin(selected_regions)) &
        (df["Category"].isin(selected_categories))
    ]

    if isinstance(selected_dates, (tuple, list)) and len(selected_dates) == 2:

        start_date = pd.to_datetime(selected_dates[0])
        end_date = pd.to_datetime(selected_dates[1])

        filtered_df = filtered_df[
            (filtered_df["Order Date"] >= start_date) &
            (filtered_df["Order Date"] <= end_date)
        ]

    elif isinstance(selected_dates, (tuple, list)) and len(selected_dates) == 1:

        start_date = pd.to_datetime(selected_dates[0])

        filtered_df = filtered_df[
            filtered_df["Order Date"] >= start_date
        ]

    # --------------------------------------------------
    # CHECK FILTERED DATA
    # --------------------------------------------------

    if filtered_df.empty:

        st.warning(
            "No data available for the selected filters. "
            "Please change your filters."
        )

        st.stop()

    # --------------------------------------------------
    # KPI CALCULATIONS
    # --------------------------------------------------

    total_revenue = filtered_df["Revenue"].sum()

    total_units = filtered_df["Quantity"].sum()

    if "Order ID" in filtered_df.columns:
        total_orders = filtered_df["Order ID"].nunique()
    else:
        total_orders = len(filtered_df)

    average_order_value = (
        total_revenue / total_orders
        if total_orders > 0 else 0
    )

    # --------------------------------------------------
    # KPI DISPLAY
    # --------------------------------------------------

    st.markdown("---")

    st.subheader("Key Performance Indicators (KPIs)")

    col1, col2, col3, col4 = st.columns(4)

    with col1:
        st.metric(
            "Total Revenue",
            f"₹{total_revenue:,.0f}"
        )

    with col2:
        st.metric(
            "Units Sold",
            f"{total_units:,.0f}"
        )

    with col3:
        st.metric(
            "Total Orders",
            f"{total_orders:,.0f}"
        )

    with col4:
        st.metric(
            "Average Order Value",
            f"₹{average_order_value:,.0f}"
        )

    # --------------------------------------------------
    # COMMON CHART STYLE
    # --------------------------------------------------

    chart_layout = {
        "template": "plotly_white",
        "paper_bgcolor": "white",
        "plot_bgcolor": "white",
        "font": {
            "color": BLACK,
            "family": "Arial"
        },
        "title_font": {
            "color": BLACK,
            "size": 18
        },
        "legend": {
            "font": {
                "color": BLACK
            }
        },
        "xaxis": {
            "title_font": {
                "color": BLACK
            },
            "tickfont": {
                "color": BLACK
            },
            "gridcolor": "#eeeeee"
        },
        "yaxis": {
            "title_font": {
                "color": BLACK
            },
            "tickfont": {
                "color": BLACK
            },
            "gridcolor": "#eeeeee"
        }
    }

    # --------------------------------------------------
    # MONTHLY REVENUE TREND
    # --------------------------------------------------

    st.markdown("---")

    st.subheader("Monthly Revenue Trend")

    monthly_revenue = (
        filtered_df
        .assign(
            Month=filtered_df["Order Date"].dt.to_period("M").astype(str)
        )
        .groupby("Month", as_index=False)["Revenue"]
        .sum()
    )

    monthly_revenue = monthly_revenue.sort_values("Month")

    fig1 = px.line(
        monthly_revenue,
        x="Month",
        y="Revenue",
        markers=True,
        title="Monthly Revenue",
        color_discrete_sequence=[ORANGE]
    )

    fig1.update_traces(
        line=dict(width=3, color=ORANGE),
        marker=dict(size=9, color=ORANGE)
    )

    fig1.update_layout(**chart_layout)

    st.plotly_chart(
        fig1,
        use_container_width=True,
        config={"displayModeBar": False}
    )

    # --------------------------------------------------
    # PRODUCT REVENUE CHART
    # --------------------------------------------------

    st.markdown("---")

    st.subheader("Product Performance")

    product_revenue = (
        filtered_df
        .groupby("Product", as_index=False)["Revenue"]
        .sum()
        .sort_values("Revenue", ascending=False)
    )

    fig2 = px.bar(
        product_revenue,
        x="Product",
        y="Revenue",
        title="Revenue by Product",
        color_discrete_sequence=[ORANGE],
        text_auto=".2s"
    )

    fig2.update_traces(
        marker_color=ORANGE,
        textfont=dict(color=BLACK)
    )

    fig2.update_layout(**chart_layout)

    st.plotly_chart(
        fig2,
        use_container_width=True,
        config={"displayModeBar": False}
    )

    # --------------------------------------------------
    # REGIONAL REVENUE PIE CHART
    # --------------------------------------------------

    st.markdown("---")

    st.subheader("Regional Sales Analysis")

    region_revenue = (
        filtered_df
        .groupby("Region", as_index=False)["Revenue"]
        .sum()
    )

    fig3 = px.pie(
        region_revenue,
        names="Region",
        values="Revenue",
        title="Revenue by Region",
        color_discrete_sequence=ORANGE_COLORS,
        hole=0.35
    )

    fig3.update_traces(
        textinfo="label+percent",
        textposition="outside",
        textfont=dict(
            color=BLACK,
            size=13
        ),
        marker=dict(
            line=dict(
                color=WHITE,
                width=2
            )
        )
    )

    fig3.update_layout(
        **chart_layout,
        showlegend=True
    )

    st.plotly_chart(
        fig3,
        use_container_width=True,
        config={"displayModeBar": False}
    )

    # --------------------------------------------------
    # CATEGORY REVENUE CHART
    # --------------------------------------------------

    st.markdown("---")

    st.subheader("Category Analysis")

    category_revenue = (
        filtered_df
        .groupby("Category", as_index=False)["Revenue"]
        .sum()
    )

    fig4 = px.bar(
        category_revenue,
        x="Category",
        y="Revenue",
        title="Revenue by Category",
        color_discrete_sequence=[ORANGE],
        text_auto=".2s"
    )

    fig4.update_traces(
        marker_color=ORANGE,
        textfont=dict(color=BLACK)
    )

    fig4.update_layout(**chart_layout)

    st.plotly_chart(
        fig4,
        use_container_width=True,
        config={"displayModeBar": False}
    )

    # --------------------------------------------------
    # BUSINESS INSIGHTS
    # --------------------------------------------------

    st.markdown("---")

    st.subheader("Business Insights")

    top_product = (
        product_revenue
        .sort_values("Revenue", ascending=False)
        .iloc[0]
    )

    top_region = (
        region_revenue
        .sort_values("Revenue", ascending=False)
        .iloc[0]
    )

    top_category = (
        category_revenue
        .sort_values("Revenue", ascending=False)
        .iloc[0]
    )

    insight1, insight2, insight3 = st.columns(3)

    with insight1:
        st.markdown("**Top Performing Product**")
        st.markdown(f"### {top_product['Product']}")
        st.write(f"Revenue: ₹{top_product['Revenue']:,.0f}")

    with insight2:
        st.markdown("**Top Performing Region**")
        st.markdown(f"### {top_region['Region']}")
        st.write(f"Revenue: ₹{top_region['Revenue']:,.0f}")

    with insight3:
        st.markdown("**Top Performing Category**")
        st.markdown(f"### {top_category['Category']}")
        st.write(f"Revenue: ₹{top_category['Revenue']:,.0f}")

    # --------------------------------------------------
    # FILTERED DATA TABLE
    # --------------------------------------------------

    st.markdown("---")

    st.subheader("Detailed Sales Records")

    st.dataframe(
        filtered_df,
        use_container_width=True,
        hide_index=True
    )

    # --------------------------------------------------
    # DOWNLOAD FILTERED DATA
    # --------------------------------------------------

    csv_data = filtered_df.to_csv(index=False).encode("utf-8")

    st.download_button(
        label="Download Filtered Data as CSV",
        data=csv_data,
        file_name="filtered_sales_data.csv",
        mime="text/csv"
    )

    # --------------------------------------------------
    # FOOTER
    # --------------------------------------------------

    st.markdown("---")

    st.markdown(
        "<p style='text-align:center; color:#222222;'>"
        "Sales & Revenue Analysis Dashboard"
        "</p>",
        unsafe_allow_html=True
    )

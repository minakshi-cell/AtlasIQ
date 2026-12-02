
import streamlit as st
import pandas as pd
import plotly.express as px
from pathlib import Path
from src.prediction.flood_predictor import estimate_flood_exposure
from src.auth.dashboard_gate import render_dashboard_gate

# --------------------------------------------------
# PAGE CONFIGURATION
# --------------------------------------------------
st.set_page_config(
    page_title="AtlasIQ | Risk Intelligence",
    page_icon="A",
    layout="wide",
    initial_sidebar_state="expanded"
)

# --------------------------------------------------
if not render_dashboard_gate():
    st.stop()

# CUSTOM DESIGN
# --------------------------------------------------
st.markdown("""
<style>
    @import url('https://fonts.googleapis.com/css2?family=DM+Sans:wght@400;500;600;700&family=Playfair+Display:wght@600;700&display=swap');

    .stApp {
        background: linear-gradient(135deg, #0B1422 0%, #101E30 55%, #0B1422 100%);
        color: #E8EEF5;
        font-family: 'DM Sans', sans-serif;
    }

    [data-testid="stSidebar"] {
    background: linear-gradient(180deg, #111F30 0%, #0B1422 100%);
    border-right: 1px solid rgba(87, 199, 181, 0.20);
}

[data-testid="stSidebar"] p,
[data-testid="stSidebar"] label {
    color: #B8C7D6;
}

[data-testid="stSidebar"] h3 {
    color: #F0C987;
}

    [data-testid="stHeader"] {
        background: transparent;
    }

    .block-container {
    padding-top: 2.8rem;
    padding-bottom: 3.5rem;
    max-width: 1500px;
}

    .brand {
        font-family: 'Playfair Display', serif;
        font-size: 42px;
        font-weight: 700;
        color: #F0C987;
        letter-spacing: 1px;
    }

    .subtitle {
        color: #A9B9C9;
        font-size: 16px;
        margin-top: -8px;
    }

    .eyebrow {
        color: #57C7B5;
        font-size: 12px;
        font-weight: 700;
        letter-spacing: 3px;
        text-transform: uppercase;
    }

    .section-title {
    color: #F0C987;
    font-family: 'Playfair Display', serif;
    font-size: 27px;
    font-weight: 700;
    letter-spacing: 0.3px;
    margin-top: 32px;
    margin-bottom: 8px;
    padding-bottom: 10px;
    border-bottom: 1px solid rgba(240, 201, 135, 0.18);
}

    .section-caption {
        color: #91A4B7;
        font-size: 13px;
        margin-bottom: 18px;
    }

    .kpi-card {
    background: linear-gradient(135deg, #192D42 0%, #101E30 100%);
    border: 1px solid rgba(150, 180, 200, 0.16);
    border-radius: 18px;
    padding: 24px;
    min-height: 145px;
    box-shadow: 0 10px 30px rgba(0,0,0,0.25);
    transition: all 0.3s ease;
    position: relative;
    overflow: hidden;
}

.kpi-card:hover {
    transform: translateY(-5px);
    border-color: rgba(87, 199, 181, 0.55);
    box-shadow: 0 14px 35px rgba(0,0,0,0.35);
}

   .kpi-total {
    border-top: 3px solid #57C7B5;
}

.kpi-high {
    border-top: 3px solid #F07878;
}

.kpi-medium {
    border-top: 3px solid #E8B86D;
}

.kpi-low {
    border-top: 3px solid #72BDA0;
}
    .status-pill {
        display: inline-block;
        background: #173D3A;
        color: #78D8C5;
        border: 1px solid #28685D;
        border-radius: 20px;
        padding: 7px 13px;
        font-size: 12px;
        font-weight: 600;
    }

   [data-testid="stDataFrame"] {
    border: 1px solid rgba(87, 199, 181, 0.25);
    border-radius: 16px;
    overflow: hidden;
    box-shadow: 0 10px 28px rgba(0, 0, 0, 0.25);
    background: #122031;
}
    }

    div[data-testid="stMetric"] {
        background: #17283A;
        border: 1px solid #2B4054;
        padding: 15px;
        border-radius: 12px;
    }

    .footer {
        color: #71869A;
        text-align: center;
        font-size: 12px;
        border-top: 1px solid #263B50;
        padding-top: 20px;
        margin-top: 40px;
    }
    /* WAREHOUSE INTELLIGENCE PREMIUM METRICS */

[data-testid="stMetric"] {
    background: linear-gradient(
        145deg,
        #172A3D,
        #102033
    );
    border: 1px solid rgba(87, 199, 181, 0.25);
    border-radius: 14px;
    padding: 18px 20px;
    box-shadow: 0 8px 22px rgba(0, 0, 0, 0.22);
    transition: all 0.25s ease;
}

[data-testid="stMetric"]:hover {
    border-color: #57C7B5;
    transform: translateY(-3px);
    box-shadow: 0 12px 28px rgba(87, 199, 181, 0.12);
}

[data-testid="stMetricLabel"] {
    color: #AABBCD;
    font-size: 13px;
}

[data-testid="stMetricValue"] {
    color: #E8EEF5;
    font-size: 23px;
    font-weight: 700;
}
</style>
""", unsafe_allow_html=True)

# --------------------------------------------------
# PROJECT DATA
# --------------------------------------------------
PROJECT_ROOT = Path(__file__).resolve().parents[1]
DATA_PATH = PROJECT_ROOT / "data" / "warehouse_risk_results.csv"

st.sidebar.markdown(
    '<div class="brand" style="font-size:29px;">AtlasIQ</div>',
    unsafe_allow_html=True
)
st.sidebar.caption("RISK INTELLIGENCE PLATFORM")
st.sidebar.divider()
st.sidebar.markdown("### Dashboard")
st.sidebar.markdown("Warehouse Risk Monitoring")
st.sidebar.markdown("Flood Exposure Analysis")
st.sidebar.divider()
st.sidebar.caption("INDIA | DEMO DATASET")

if not DATA_PATH.exists():
    st.error("Risk data file not found. Run the risk calculator first.")
    st.stop()

df = pd.read_csv(DATA_PATH)
flood_exposure_df = estimate_flood_exposure()

# --------------------------------------------------
# HEADER
# --------------------------------------------------
left, right = st.columns([3, 1])

with left:
    st.markdown(
        '<div class="eyebrow">INTELLIGENCE • RESILIENCE • INSIGHT</div>',
        unsafe_allow_html=True
    )
    st.markdown('<div class="brand">AtlasIQ</div>', unsafe_allow_html=True)
    st.markdown(
        '<div class="subtitle">Flood & Supply Chain Risk Intelligence</div>',
        unsafe_allow_html=True
    )

with right:
    st.markdown(
        '<div style="text-align:right; padding-top:25px;">'
        '<span class="status-pill">â— SYSTEM ONLINE</span></div>',
        unsafe_allow_html=True
    )

st.divider()

st.markdown(
    '<div class="section-title">Warehouse Risk Overview</div>',
    unsafe_allow_html=True
)
st.markdown(
    '<div class="section-caption">'
    'A consolidated view of warehouse exposure and potential risk levels.'
    '</div>',
    unsafe_allow_html=True
)

# --------------------------------------------------
# KPI CALCULATIONS
# --------------------------------------------------
total_warehouses = len(df)
high_risk = (df["risk_level"] == "High").sum()
medium_risk = (df["risk_level"] == "Medium").sum()
low_risk = (df["risk_level"] == "Low").sum()

# --------------------------------------------------
# KPI CARDS
# --------------------------------------------------
col1, col2, col3, col4 = st.columns(4)

kpis = [
    (col1, "TOTAL WAREHOUSES", total_warehouses, "kpi-total"),
    (col2, "HIGH RISK", high_risk, "kpi-high"),
    (col3, "MEDIUM RISK", medium_risk, "kpi-medium"),
    (col4, "LOW RISK", low_risk, "kpi-low")
]

for column, label, value, style in kpis:
    with column:
        st.markdown(
            f'<div class="kpi-card {style}">'
            f'<div class="kpi-label">{label}</div>'
            f'<div class="kpi-value">{value}</div>'
            '</div>',
            unsafe_allow_html=True
        )

# --------------------------------------------------
# WAREHOUSE DETAILS
# --------------------------------------------------
st.markdown(
    '<div class="section-title">Warehouse Risk Details</div>',
    unsafe_allow_html=True
)

st.markdown(
    '<div class="section-caption">'
    'Explore the nearest recorded disaster event and calculated risk score '
    'for each warehouse.'
    '</div>',
    unsafe_allow_html=True
)

display_columns = [
    "warehouse_name",
    "city",
    "nearest_event",
    "nearest_event_city",
    "distance_km",
    "risk_score",
    "risk_level"
]

display_df = df[display_columns].rename(columns={
    "warehouse_name": "Warehouse",
    "city": "City",
    "nearest_event": "Nearest Event",
    "nearest_event_city": "Nearest Event City",
    "distance_km": "Distance (km)",
    "risk_score": "Risk Score",
    "risk_level": "Risk Level"
})

def highlight_risk(value):
    if value == "High":
        return "background-color: #542B35; color: #FF9999; font-weight: bold;"
    elif value == "Medium":
        return "background-color: #51432B; color: #F5CE83; font-weight: bold;"
    elif value == "Low":
        return "background-color: #20483F; color: #82D9B9; font-weight: bold;"
    return ""

styled_df = (
    display_df.style
    .map(highlight_risk, subset=["Risk Level"])
    .format({
        "Distance (km)": "{:.2f} km",
        "Risk Score": "{:.2f}"
    })
)

st.dataframe(
    styled_df,
    width="stretch",
    hide_index=True
)

# --------------------------------------------------
# RISK DISTRIBUTION CHART
# --------------------------------------------------
st.markdown(
    '<div class="section-title">Risk Distribution Analysis</div>',
    unsafe_allow_html=True
)

risk_counts = df["risk_level"].value_counts().reindex(
    ["High", "Medium", "Low"], fill_value=0
)

risk_chart_data = pd.DataFrame({
    "Risk Level": risk_counts.index,
    "Warehouses": risk_counts.values
})

fig = px.bar(
    risk_chart_data,
    x="Risk Level",
    y="Warehouses",
    color="Risk Level",
    color_discrete_map={
        "High": "#E77D7D",
        "Medium": "#E8B86D",
        "Low": "#57C7B5"
    },
    text="Warehouses",
    template="plotly_dark"
)

fig.update_layout(
    paper_bgcolor="#0B1422",
    plot_bgcolor="#17283A",
    font_color="#E8EEF5",
    showlegend=False
)

st.plotly_chart(fig, width="stretch")

# --------------------------------------------------
# INDIA WAREHOUSE RISK MAP DATA
# --------------------------------------------------

warehouse_locations = pd.read_csv(
    Path(__file__).resolve().parents[1] / "data" / "warehouses.csv"
)

# --------------------------------------------------
# INDIA WAREHOUSE RISK MAP
# --------------------------------------------------

st.markdown(
    '<div class="section-title">India Warehouse Risk Map</div>',
    unsafe_allow_html=True
)

st.markdown(
    '<div class="section-caption">'
    'Geographical distribution of warehouse risk across India'
    '</div>',
    unsafe_allow_html=True
)

warehouse_locations = pd.read_csv(
    Path(__file__).resolve().parents[1] / "data" / "warehouses.csv"
)

map_df = df.merge(
    warehouse_locations[
        ["warehouse_name", "latitude", "longitude", "state", "asset_value_inr"]
    ],
    on="warehouse_name",
    how="left"
)

map_colors = {
    "High": "#F07878",
    "Medium": "#E8B86D",
    "Low": "#57C7B5"
}

map_fig = px.scatter_geo(
    map_df,
    lat="latitude",
    lon="longitude",
    color="risk_level",
    color_discrete_map=map_colors,
    hover_name="warehouse_name",
    hover_data={
        "city": True,
        "state": True,
        "risk_score": ":.2f",
        "latitude": False,
        "longitude": False
    },
    scope="asia",
    projection="mercator"
)

map_fig.update_geos(
    showcountries=True,
    countrycolor="#526579",
    showland=True,
    landcolor="#17283A",
    showocean=True,
    oceancolor="#0B1422",
    showcoastlines=True,
    coastlinecolor="#526579",
    center={"lat": 22.5, "lon": 82.0},
    lataxis_range=[5, 38],
    lonaxis_range=[65, 100]
)

map_fig.update_layout(
    paper_bgcolor="#0B1422",
    plot_bgcolor="#0B1422",
    font_color="#E8EEF5",
    height=550,
    margin=dict(l=10, r=10, t=20, b=10),
    legend_title_text="Risk Level"
)

st.plotly_chart(map_fig, width="stretch")

# --------------------------------------------------
# WAREHOUSE INTELLIGENCE PANEL
# --------------------------------------------------

st.markdown(
    '<div class="section-title">Warehouse Intelligence Panel</div>',
    unsafe_allow_html=True
)

st.markdown(
    '<div class="section-caption">'
    'Select a warehouse to explore its detailed risk profile'
    '</div>',
    unsafe_allow_html=True
)

selected_warehouse = st.selectbox(
    "Select Warehouse",
    df["warehouse_name"].tolist()
)

selected_data = df[
    df["warehouse_name"] == selected_warehouse
].iloc[0]

warehouse_asset = map_df[
    map_df["warehouse_name"] == selected_warehouse
].iloc[0]["asset_value_inr"]

st.markdown("---")

col1, col2, col3 = st.columns(3)

with col1:
    st.metric(
        "Warehouse",
        selected_data["warehouse_name"]
    )
    st.metric(
        "City",
        selected_data["city"]
    )

with col2:
    st.metric(
        "Risk Level",
        selected_data["risk_level"]
    )
    st.metric(
        "Risk Score",
        f'{selected_data["risk_score"]:.2f}'
    )

with col3:
    st.metric(
        "Asset Value",
        f'â‚¹{warehouse_asset:,.0f}'
    )
    st.metric(
        "Distance from Event",
        f'{selected_data["distance_km"]:.2f} km'
    )

st.markdown("#### Disaster Event Details")

event_col1, event_col2 = st.columns(2)

with event_col1:
    st.metric(
        "Event Severity",
        selected_data["event_severity"]
    )

with event_col2:
    st.metric(
        "Event Date",
        selected_data["event_date"]
    )

st.info(
    f'Nearest Disaster Event: {selected_data["nearest_event"]} '
    f'in {selected_data["nearest_event_city"]}'
)
# --------------------------------------------------
# CITY-WISE RISK COMPARISON
# --------------------------------------------------
st.markdown(
    '<div class="section-title">City-wise Risk Comparison</div>',
    unsafe_allow_html=True
)

city_risk = df[["city", "risk_score"]].sort_values(
    by="risk_score",
    ascending=False
)

city_fig = px.bar(
    city_risk,
    x="city",
    y="risk_score",
    color="risk_score",
    color_continuous_scale=["#57C7B5", "#E8B86D", "#F07878"],
    text="risk_score",
    template="plotly_dark"
)

city_fig.update_traces(
    texttemplate="%{text:.1f}",
    textposition="outside",
    marker_line_width=0
)

city_fig.update_layout(
    paper_bgcolor="#0B1422",
    plot_bgcolor="#122031",
    font_color="#E8EEF5",
    coloraxis_showscale=False,
    xaxis_title="City",
    yaxis_title="Risk Score",
    margin=dict(l=20, r=20, t=35, b=20)
)

st.plotly_chart(city_fig, width="stretch")

# --------------------------------------------------
# FLOOD EXPOSURE ANALYSIS
# --------------------------------------------------
st.markdown(
    '<div class="section-title">Flood Exposure Analysis</div>',
    unsafe_allow_html=True
)

high_exposure = (flood_exposure_df["exposure_level"] == "High").sum()
medium_exposure = (flood_exposure_df["exposure_level"] == "Medium").sum()
low_exposure = (flood_exposure_df["exposure_level"] == "Low").sum()

exp_col1, exp_col2, exp_col3 = st.columns(3)

exp_col1.metric("High Exposure", int(high_exposure))
exp_col2.metric("Medium Exposure", int(medium_exposure))
exp_col3.metric("Low Exposure", int(low_exposure))

st.markdown("#### Warehouse-wise Flood Exposure")

st.dataframe(
    flood_exposure_df[
        [
            "warehouse_name",
            "city",
            "nearest_flood_event_city",
            "event_severity",
            "distance_km",
            "exposure_score",
            "exposure_level"
        ]
    ],
    width="stretch",
    hide_index=True
)

flood_fig = px.bar(
    flood_exposure_df.sort_values("exposure_score", ascending=False),
    x="warehouse_name",
    y="exposure_score",
    color="exposure_level",
    color_discrete_map={
        "High": "#F07878",
        "Medium": "#E8B86D",
        "Low": "#57C7B5"
    },
    template="plotly_dark"
)

flood_fig.update_layout(
    paper_bgcolor="#0B1422",
    plot_bgcolor="#122031",
    font_color="#E8EEF5",
    xaxis_title="Warehouse",
    yaxis_title="Flood Exposure Score",
    margin=dict(l=20, r=20, t=35, b=20)
)

st.plotly_chart(flood_fig, width="stretch")

st.caption(
    "Note: Flood exposure scores are illustrative, rule-based estimates "
    "and are not validated flood forecasts."
)
# --------------------------------------------------
# FOOTER
# --------------------------------------------------
st.markdown(
    '<div class="footer">'
    'ATLASIQ • FLOOD & SUPPLY CHAIN RISK INTELLIGENCE<br>'
    'Portfolio Demonstration | Illustrative Demo Dataset'
    '</div>',
    unsafe_allow_html=True
)

# # ==========================
# # Import Libraries
# # ==========================

# import pandas as pd

# from sklearn.pipeline import Pipeline
# from sklearn.compose import ColumnTransformer
# from sklearn.impute import SimpleImputer

# # ==========================
# # Load Dataset
# # ==========================

# df = pd.read_csv(
#     "/home/ali/programing/EDA/project/30_yr_market_data.csv"
# )

# print("Original Shape:")
# print(df.shape)

# # ==========================
# # Date Conversion
# # ==========================

# df["Date"] = pd.to_datetime(df["Date"])

# # ==========================
# # Missing Percentage
# # ==========================

# missing_percent = df.isnull().mean() * 100

# print("\nMissing Percentage:")
# print(missing_percent.sort_values(ascending=False))

# ==========================
# Keep Columns Having
# Less Than 50% Missing Values
# ==========================

# cols_to_keep = missing_percent[
#     missing_percent < 50
# ].index

# df = df[cols_to_keep]

# print("\nShape After Removing Columns:")
# print(df.shape)

# # ==========================
# # Separate Date Column
# # ==========================

# date_col = df["Date"]

# df = df.drop(columns=["Date"])

# # ==========================
# # Numeric Columns
# # ==========================

# numeric_cols = df.columns.tolist()

# # ==========================
# # Pipeline
# # Only Median Imputation
# # ==========================

# numeric_pipeline = Pipeline([
#     ("imputer", SimpleImputer(strategy="median"))
# ])

# # ==========================
# # Column Transformer
# # ==========================

# preprocessor = ColumnTransformer([
#     ("num", numeric_pipeline, numeric_cols)
# ])

# # ==========================
# # Fit & Transform
# # ==========================

# data_clean = preprocessor.fit_transform(df)

# # ==========================
# # Convert Back To DataFrame
# # ==========================

# clean_df = pd.DataFrame(
#     data_clean,
#     columns=numeric_cols
# )

# # ==========================
# # Add Date Back
# # ==========================

# clean_df.insert(
#     0,
#     "Date",
#     date_col.values
# )

# # ==========================
# # Final Checks
# # ==========================

# print("\nFinal Shape:")
# print(clean_df.shape)

# print("\nRemaining Missing Values:")
# print(clean_df.isnull().sum().sum())

# print("\nDataset Info:")
# print(clean_df.info())

# print("\nFirst 5 Rows:")
# print(clean_df.head())



# ==========================
# Import Libraries
# ==========================

import pandas as pd
import numpy as np
import streamlit as st
import plotly.graph_objects as go
import plotly.express as px
from plotly.subplots import make_subplots

from sklearn.pipeline import Pipeline
from sklearn.compose import ColumnTransformer
from sklearn.impute import SimpleImputer

# ==========================
# Page Configuration
# ==========================

st.set_page_config(
    page_title="30-Year Market Analytics",
    page_icon=":chart_with_upwards_trend:",
    layout="wide",
    initial_sidebar_state="expanded",
)

# ==========================
# Custom CSS Styling
# ==========================

st.markdown("""
<style>
    @import url('https://fonts.googleapis.com/css2?family=Space+Grotesk:wght@300;400;500;600;700&family=JetBrains+Mono:wght@400;600&display=swap');

    .stApp {
        background: #0a0e1a;
        color: #e2e8f0;
        font-family: 'Space Grotesk', sans-serif;
    }
    [data-testid="stSidebar"] {
        background: #0d1224 !important;
        border-right: 1px solid #1e2a45;
    }
    [data-testid="stSidebar"] * { color: #cbd5e1 !important; }

    .kpi-card {
        background: linear-gradient(135deg, #111827 0%, #1a2744 100%);
        border: 1px solid #1e3a5f;
        border-radius: 16px;
        padding: 24px 28px;
        text-align: center;
        transition: transform 0.2s ease, box-shadow 0.2s ease;
        box-shadow: 0 4px 24px rgba(0,0,0,0.4);
    }
    .kpi-card:hover {
        transform: translateY(-4px);
        box-shadow: 0 8px 32px rgba(56, 189, 248, 0.15);
        border-color: #38bdf8;
    }
    .kpi-label {
        font-size: 12px;
        font-weight: 600;
        letter-spacing: 2px;
        text-transform: uppercase;
        color: #64748b !important;
        margin-bottom: 8px;
    }
    .kpi-value {
        font-size: 32px;
        font-weight: 700;
        font-family: 'JetBrains Mono', monospace;
        color: #38bdf8 !important;
        line-height: 1.1;
    }
    .kpi-sub {
        font-size: 12px;
        color: #475569 !important;
        margin-top: 6px;
    }
    .kpi-positive { color: #4ade80 !important; }
    .kpi-negative { color: #f87171 !important; }
    .kpi-warning  { color: #fbbf24 !important; }

    .section-header {
        font-size: 11px;
        font-weight: 700;
        letter-spacing: 3px;
        text-transform: uppercase;
        color: #334155;
        padding: 8px 0 4px 0;
        border-bottom: 1px solid #1e2a3a;
        margin-bottom: 16px;
    }
    .dashboard-title {
        font-size: 36px;
        font-weight: 700;
        background: linear-gradient(135deg, #38bdf8, #818cf8);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        background-clip: text;
        letter-spacing: -1px;
        line-height: 1.1;
    }
    .dashboard-subtitle {
        font-size: 14px;
        color: #475569;
        margin-top: 4px;
        letter-spacing: 0.5px;
    }
    hr { border: none; border-top: 1px solid #1e2a3a; margin: 24px 0; }

    .stTabs [data-baseweb="tab-list"] {
        background: #111827;
        border-radius: 12px;
        padding: 4px;
        gap: 4px;
        border: 1px solid #1e2a3a;
    }
    .stTabs [data-baseweb="tab"] {
        background: transparent;
        color: #64748b;
        border-radius: 8px;
        font-family: 'Space Grotesk', sans-serif;
        font-weight: 500;
        font-size: 13px;
    }
    .stTabs [aria-selected="true"] {
        background: #1e3a5f !important;
        color: #38bdf8 !important;
    }
    ::-webkit-scrollbar { width: 6px; }
    ::-webkit-scrollbar-track { background: #0a0e1a; }
    ::-webkit-scrollbar-thumb { background: #1e3a5f; border-radius: 3px; }
</style>
""", unsafe_allow_html=True)

# ==========================
# Plotly Base Theme
# NOTE: xaxis/yaxis removed from here to avoid
#       duplicate keyword conflict in update_layout()
# ==========================

PLOTLY_THEME = dict(
    paper_bgcolor="rgba(0,0,0,0)",
    plot_bgcolor="rgba(13,18,36,0.6)",
    font=dict(family="Space Grotesk", color="#94a3b8", size=12),
    title_font=dict(family="Space Grotesk", size=16, color="#e2e8f0"),
    margin=dict(l=16, r=16, t=48, b=16),
    legend=dict(
        bgcolor="rgba(13,18,36,0.8)",
        bordercolor="#1e2a3a",
        borderwidth=1,
        font=dict(size=11),
    ),
)

# Axis styling applied via update_xaxes / update_yaxes
AXIS_STYLE = dict(
    gridcolor="#1e2a3a",
    linecolor="#1e2a3a",
    tickcolor="#334155",
    zerolinecolor="#1e2a3a",
)

COLORS = {
    "primary":   "#38bdf8",
    "secondary": "#818cf8",
    "success":   "#4ade80",
    "danger":    "#f87171",
    "warning":   "#fbbf24",
    "purple":    "#c084fc",
    "teal":      "#2dd4bf",
    "orange":    "#fb923c",
}

def apply_axis_style(fig):
    """Apply axis styling separately to avoid duplicate key errors."""
    fig.update_xaxes(**AXIS_STYLE)
    fig.update_yaxes(**AXIS_STYLE)
    return fig

# ==========================
# Data Loading & Preprocessing
# ==========================

@st.cache_data(show_spinner=False)
def load_and_clean_data(path: str) -> pd.DataFrame:
    df = pd.read_csv(path)
    df["Date"] = pd.to_datetime(df["Date"])

    missing_percent = df.isnull().mean() * 100
    cols_to_keep = missing_percent[missing_percent < 50].index
    df = df[cols_to_keep]

    date_col = df["Date"]
    df_no_date = df.drop(columns=["Date"])
    numeric_cols = df_no_date.columns.tolist()

    pipeline = Pipeline([("imputer", SimpleImputer(strategy="median"))])
    preprocessor = ColumnTransformer([("num", pipeline, numeric_cols)])

    data_clean = preprocessor.fit_transform(df_no_date)
    clean_df = pd.DataFrame(data_clean, columns=numeric_cols)
    clean_df.insert(0, "Date", date_col.values)
    clean_df = clean_df.sort_values("Date").reset_index(drop=True)
    return clean_df

# ==========================
# Sidebar
# ==========================

with st.sidebar:
    st.markdown("""
    <div style='padding: 20px 0 8px 0;'>
        <div style='font-size:20px; font-weight:700; color:#38bdf8;
                    font-family: Space Grotesk, sans-serif;'>
            Market Analytics
        </div>
        <div style='font-size:11px; color:#334155; letter-spacing:2px;
                    text-transform:uppercase; margin-top:2px;'>
            30-Year Historical Data
        </div>
    </div>
    <hr style='border-color:#1e2a3a; margin: 12px 0;'>
    """, unsafe_allow_html=True)

    DATA_PATH = st.text_input(
        "CSV File Path",
        value="/home/ali/programing/EDA/ Market_project/clean_market_data.csv",
        help="Absolute path to your CSV file",
    )

    load_btn = st.button("Load / Refresh Data", use_container_width=True, type="primary")

# ==========================
# Session State & Data Load
# ==========================

if "df" not in st.session_state or load_btn:
    with st.spinner("Loading and cleaning data..."):
        try:
            st.session_state.df = load_and_clean_data(DATA_PATH)
            st.session_state.load_error = None
        except Exception as e:
            st.session_state.load_error = str(e)

if "load_error" in st.session_state and st.session_state.load_error:
    st.error(f"Error loading data: {st.session_state.load_error}")
    st.stop()

if "df" not in st.session_state:
    st.info("Enter your CSV path in the sidebar and click **Load / Refresh Data**.")
    st.stop()

df_full: pd.DataFrame = st.session_state.df.copy()
numeric_cols = [c for c in df_full.columns if c != "Date"]

# ==========================
# Sidebar Filters (continued)
# ==========================

with st.sidebar:
    min_date = df_full["Date"].min().date()
    max_date = df_full["Date"].max().date()

    date_range = st.date_input(
        "Select Range",
        value=(min_date, max_date),
        min_value=min_date,
        max_value=max_date,
    )

    st.markdown("<div class='section-header'>Column Selection</div>", unsafe_allow_html=True)

    default_price = next(
        (c for c in numeric_cols if "close" in c.lower() or "price" in c.lower()),
        numeric_cols[0] if numeric_cols else None,
    )
    default_volume = next(
        (c for c in numeric_cols if "volume" in c.lower() or "vol" in c.lower()),
        numeric_cols[1] if len(numeric_cols) > 1 else numeric_cols[0],
    )

    price_col = st.selectbox(
        "Primary Price Column", numeric_cols,
        index=numeric_cols.index(default_price) if default_price else 0,
    )
    volume_col = st.selectbox(
        "Volume / Secondary Column", numeric_cols,
        index=numeric_cols.index(default_volume) if default_volume else 0,
    )
    chart_cols = st.multiselect(
        "Columns for Multi-Line Chart",
        options=numeric_cols,
        default=numeric_cols[:min(4, len(numeric_cols))],
    )
    rolling_window = st.slider("Rolling Average Window (days)", 7, 365, 30)

    st.markdown("<hr style='border-color:#1e2a3a;'>", unsafe_allow_html=True)
    st.markdown(
        "<div style='font-size:11px; color:#334155; text-align:center;"
        "letter-spacing:1px;'>DATA QUALITY</div>",
        unsafe_allow_html=True,
    )
    quality_pct = (1 - df_full[numeric_cols].isnull().mean().mean()) * 100
    st.progress(int(quality_pct))
    st.markdown(
        f"<div style='font-size:13px; color:#4ade80; text-align:center;"
        f"font-family:JetBrains Mono,monospace;'>{quality_pct:.1f}%</div>",
        unsafe_allow_html=True,
    )

# ==========================
# Apply Date Filter
# ==========================

if len(date_range) == 2:
    start_date = pd.Timestamp(date_range[0])
    end_date   = pd.Timestamp(date_range[1])
else:
    start_date = df_full["Date"].min()
    end_date   = df_full["Date"].max()

df = df_full[
    (df_full["Date"] >= start_date) & (df_full["Date"] <= end_date)
].copy()

# ==========================
# Dashboard Header
# ==========================

col_title, col_badge = st.columns([5, 1])
with col_title:
    st.markdown("""
    <div class='dashboard-title'>30-Year Market Dashboard</div>
    <div class='dashboard-subtitle'>Historical Financial Analytics - Cleaned and Processed</div>
    """, unsafe_allow_html=True)
with col_badge:
    st.markdown(f"""
    <div style='text-align:right; margin-top:8px;'>
        <div style='background:#0d2137; border:1px solid #1e3a5f; border-radius:8px;
                    padding:8px 14px; display:inline-block;'>
            <div style='font-size:10px; color:#475569; letter-spacing:2px;'>RECORDS</div>
            <div style='font-size:22px; font-weight:700; color:#38bdf8;
                        font-family:JetBrains Mono,monospace;'>{len(df):,}</div>
        </div>
    </div>
    """, unsafe_allow_html=True)

st.markdown("<hr>", unsafe_allow_html=True)

# ==========================
# KPI Cards
# ==========================

price_series = df[price_col].dropna()
vol_series   = df[volume_col].dropna()

latest_price   = price_series.iloc[-1]  if len(price_series) > 0 else 0
earliest_price = price_series.iloc[0]   if len(price_series) > 0 else 0
pct_change     = ((latest_price - earliest_price) / earliest_price * 100) if earliest_price != 0 else 0
max_price      = price_series.max()     if len(price_series) > 0 else 0
min_price      = price_series.min()     if len(price_series) > 0 else 0
avg_vol        = vol_series.mean()      if len(vol_series) > 0 else 0
volatility     = price_series.pct_change().std() * 100 if len(price_series) > 1 else 0

kpi_cols = st.columns(5)
kpis = [
    ("LATEST PRICE",     f"{latest_price:,.2f}",  f"{pct_change:+.2f}% total return",
     "kpi-positive" if pct_change >= 0 else "kpi-negative"),
    ("PERIOD HIGH",      f"{max_price:,.2f}",      "All-time in range",          "kpi-positive"),
    ("PERIOD LOW",       f"{min_price:,.2f}",       "All-time in range",          "kpi-negative"),
    ("AVG VOLUME",       f"{avg_vol:,.0f}",         f"Over {len(vol_series):,} sessions", ""),
    ("DAILY VOLATILITY", f"{volatility:.3f}%",      "Std of daily returns",       "kpi-warning"),
]
for col, (label, value, sub, cls) in zip(kpi_cols, kpis):
    with col:
        st.markdown(f"""
        <div class='kpi-card'>
            <div class='kpi-label'>{label}</div>
            <div class='kpi-value {cls}'>{value}</div>
            <div class='kpi-sub'>{sub}</div>
        </div>
        """, unsafe_allow_html=True)

st.markdown("<br>", unsafe_allow_html=True)

# ==========================
# Tabs
# ==========================

tab1, tab2, tab3, tab4, tab5 = st.tabs([
    "  Price Trends  ",
    "  Volume Analysis  ",
    "  Correlation  ",
    "  Distribution  ",
    "  Raw Data  ",
])

# ==========================
# TAB 1 — Price Trends
# ==========================

with tab1:
    st.markdown("<div class='section-header'>Primary Price Trend with Rolling Average</div>",
                unsafe_allow_html=True)

    df["rolling_avg"] = df[price_col].rolling(window=rolling_window, min_periods=1).mean()
    df["rolling_std"] = df[price_col].rolling(window=rolling_window, min_periods=1).std().fillna(0)

    fig1 = go.Figure()
    fig1.add_trace(go.Scatter(
        x=pd.concat([df["Date"], df["Date"][::-1]]),
        y=pd.concat([
            df["rolling_avg"] + 2 * df["rolling_std"],
            (df["rolling_avg"] - 2 * df["rolling_std"])[::-1],
        ]),
        fill="toself",
        fillcolor="rgba(56,189,248,0.06)",
        line=dict(color="rgba(0,0,0,0)"),
        name="2-Sigma Band",
        hoverinfo="skip",
    ))
    fig1.add_trace(go.Scatter(
        x=df["Date"], y=df[price_col],
        line=dict(color=COLORS["primary"], width=1.5),
        name=price_col,
        opacity=0.7,
    ))
    fig1.add_trace(go.Scatter(
        x=df["Date"], y=df["rolling_avg"],
        line=dict(color=COLORS["warning"], width=2.5, dash="dot"),
        name=f"{rolling_window}D Moving Avg",
    ))
    fig1.update_layout(**PLOTLY_THEME, title=f"{price_col} - 30-Year Price History",
                       height=420, hovermode="x unified")
    apply_axis_style(fig1)
    st.plotly_chart(fig1, width="stretch")

    if chart_cols:
        st.markdown("<div class='section-header'>Multi-Column Comparison (Normalized)</div>",
                    unsafe_allow_html=True)
        palette = list(COLORS.values())
        fig2 = go.Figure()
        for i, col in enumerate(chart_cols):
            series = df[col]
            norm_series = (series - series.min()) / (series.max() - series.min() + 1e-9)
            fig2.add_trace(go.Scatter(
                x=df["Date"], y=norm_series,
                name=col,
                line=dict(color=palette[i % len(palette)], width=1.8),
                opacity=0.85,
            ))
        fig2.update_layout(**PLOTLY_THEME, title="Normalized Multi-Column Comparison (0-1 Scale)",
                           height=380, hovermode="x unified")
        apply_axis_style(fig2)
        st.plotly_chart(fig2, width="stretch")

# ==========================
# TAB 2 — Volume Analysis
# ==========================

with tab2:
    col_a, col_b = st.columns([3, 2])

    with col_a:
        st.markdown("<div class='section-header'>Volume Over Time</div>",
                    unsafe_allow_html=True)
        vol_mean = df[volume_col].mean()
        sample_step = max(1, len(df) // 1000)
        df_sample = df.iloc[::sample_step]
        bar_colors_sample = [
            COLORS["success"] if v >= vol_mean else COLORS["danger"]
            for v in df_sample[volume_col]
        ]

        fig3 = go.Figure()
        fig3.add_trace(go.Bar(
            x=df_sample["Date"], y=df_sample[volume_col],
            marker_color=bar_colors_sample,
            name=volume_col, opacity=0.8,
        ))
        fig3.add_hline(
            y=vol_mean, line_dash="dash", line_color=COLORS["warning"],
            annotation_text=f"Mean: {vol_mean:,.0f}",
            annotation_font_color=COLORS["warning"],
        )
        fig3.update_layout(**PLOTLY_THEME, title=f"{volume_col} - Historical Volume",
                           height=380, showlegend=False)
        apply_axis_style(fig3)
        st.plotly_chart(fig3, width="stretch")

    with col_b:
        st.markdown("<div class='section-header'>Volume Distribution</div>",
                    unsafe_allow_html=True)
        fig4 = go.Figure()
        fig4.add_trace(go.Histogram(
            x=df[volume_col], nbinsx=50,
            marker_color=COLORS["secondary"],
            marker_line=dict(color="#0a0e1a", width=0.5),
            opacity=0.85, name="Frequency",
        ))
        fig4.update_layout(**PLOTLY_THEME, title="Volume Histogram", height=380,
                           xaxis_title=volume_col, yaxis_title="Count")
        apply_axis_style(fig4)
        st.plotly_chart(fig4, width="stretch")

    st.markdown("<div class='section-header'>Price vs Volume - Dual Axis</div>",
                unsafe_allow_html=True)
    fig5 = make_subplots(specs=[[{"secondary_y": True}]])
    fig5.add_trace(
        go.Scatter(x=df["Date"], y=df[price_col],
                   line=dict(color=COLORS["primary"], width=2), name=price_col),
        secondary_y=False,
    )
    fig5.add_trace(
        go.Bar(x=df_sample["Date"], y=df_sample[volume_col],
               marker_color=COLORS["secondary"], opacity=0.35, name=volume_col),
        secondary_y=True,
    )
    fig5.update_layout(**PLOTLY_THEME, title=f"{price_col} vs {volume_col}",
                       height=400, hovermode="x unified")
    fig5.update_xaxes(**AXIS_STYLE)
    fig5.update_yaxes(title_text=price_col, secondary_y=False, **AXIS_STYLE)
    fig5.update_yaxes(title_text=volume_col, secondary_y=True,
                      gridcolor="rgba(0,0,0,0)", tickfont=dict(color="#818cf8"))
    st.plotly_chart(fig5, width="stretch")

# ==========================
# TAB 3 — Correlation
# ==========================

with tab3:
    st.markdown("<div class='section-header'>Feature Correlation Heatmap</div>",
                unsafe_allow_html=True)

    max_corr_cols = min(15, len(numeric_cols))
    corr_df = df[numeric_cols[:max_corr_cols]].corr()

    fig6 = go.Figure(data=go.Heatmap(
        z=corr_df.values,
        x=corr_df.columns.tolist(),
        y=corr_df.columns.tolist(),
        colorscale=[
            [0.0, "#f87171"],
            [0.5, "#0d1224"],
            [1.0, "#38bdf8"],
        ],
        zmid=0,
        text=np.round(corr_df.values, 2),
        texttemplate="%{text}",
        textfont=dict(size=10, color="#e2e8f0"),
        hovertemplate="<b>%{x}</b> vs <b>%{y}</b><br>Correlation: %{z:.3f}<extra></extra>",
        colorbar=dict(tickfont=dict(color="#94a3b8"), outlinecolor="#1e2a3a"),
    ))

    # FIX: Do NOT pass xaxis/yaxis inside update_layout
    # Use update_xaxes / update_yaxes separately
    fig6.update_layout(
        **PLOTLY_THEME,
        title="Pearson Correlation Matrix",
        height=560,
    )
    fig6.update_xaxes(tickangle=-45, tickfont=dict(size=10), **AXIS_STYLE)
    fig6.update_yaxes(tickfont=dict(size=10), **AXIS_STYLE)
    st.plotly_chart(fig6, width="stretch")

    st.markdown("<div class='section-header'>Highest Correlated Pair - Scatter</div>",
                unsafe_allow_html=True)

    corr_matrix = corr_df.abs()
    np.fill_diagonal(corr_matrix.values, 0)
    max_idx = np.unravel_index(corr_matrix.values.argmax(), corr_matrix.shape)
    col_x = corr_matrix.columns[max_idx[0]]
    col_y = corr_matrix.columns[max_idx[1]]
    corr_val = corr_df.loc[col_x, col_y]

    scatter_df = df.iloc[::max(1, len(df) // 2000)]
    fig7 = px.scatter(
        scatter_df, x=col_x, y=col_y,
        trendline="lowess",
        trendline_color_override=COLORS["warning"],
        color_discrete_sequence=[COLORS["primary"]],
        opacity=0.5,
        title=f"Scatter: {col_x} vs {col_y}  (r = {corr_val:.3f})",
    )
    fig7.update_layout(**PLOTLY_THEME, height=400)
    apply_axis_style(fig7)
    fig7.update_traces(marker=dict(size=4, line=dict(width=0)), selector=dict(mode="markers"))
    st.plotly_chart(fig7, width="stretch")

# ==========================
# TAB 4 — Distribution
# ==========================

with tab4:
    st.markdown("<div class='section-header'>Column Distribution Explorer</div>",
                unsafe_allow_html=True)

    dist_col = st.selectbox("Select Column", numeric_cols, key="dist_col_select")
    data_dist = df[dist_col].dropna()

    col1, col2 = st.columns(2)
    with col1:
        fig8 = go.Figure()
        fig8.add_trace(go.Histogram(
            x=data_dist, nbinsx=60,
            histnorm="probability density",
            marker_color=COLORS["primary"],
            marker_line=dict(color="#0a0e1a", width=0.5),
            opacity=0.7, name="Density",
        ))
        fig8.update_layout(**PLOTLY_THEME, title=f"{dist_col} - Density Histogram", height=380)
        apply_axis_style(fig8)
        st.plotly_chart(fig8, width="stretch")

    with col2:
        fig9 = go.Figure()
        fig9.add_trace(go.Box(
            y=data_dist, name=dist_col,
            marker_color=COLORS["secondary"],
            line_color=COLORS["secondary"],
            fillcolor="rgba(129,140,248,0.15)",
            boxmean="sd", whiskerwidth=0.8,
        ))
        fig9.update_layout(**PLOTLY_THEME, title=f"{dist_col} - Box Plot", height=380)
        apply_axis_style(fig9)
        st.plotly_chart(fig9, width="stretch")

    st.markdown("<div class='section-header'>Violin Plot - All Selected Columns</div>",
                unsafe_allow_html=True)

    violin_cols = st.multiselect(
        "Select columns for violin",
        options=numeric_cols,
        default=numeric_cols[:min(5, len(numeric_cols))],
        key="violin_select",
    )

    if violin_cols:
        palette = list(COLORS.values())
        fig10 = go.Figure()
        for i, c in enumerate(violin_cols):
            series = df[c].dropna()
            norm_s = (series - series.mean()) / (series.std() + 1e-9)
            hex_color = palette[i % len(palette)].lstrip("#")
            r, g, b = int(hex_color[0:2], 16), int(hex_color[2:4], 16), int(hex_color[4:6], 16)
            fig10.add_trace(go.Violin(
                y=norm_s, name=c,
                box_visible=True,
                meanline_visible=True,
                fillcolor=f"rgba({r},{g},{b},0.3)",
                line_color=palette[i % len(palette)],
                opacity=0.8,
            ))
        fig10.update_layout(**PLOTLY_THEME, title="Normalized Violin Plot (Z-Score)",
                            height=420, violinmode="overlay")
        apply_axis_style(fig10)
        st.plotly_chart(fig10, width="stretch")

    st.markdown("<div class='section-header'>Year-over-Year Returns</div>",
                unsafe_allow_html=True)

    df_yoy = df.copy()
    df_yoy["Year"] = df_yoy["Date"].dt.year
    yoy = df_yoy.groupby("Year")[price_col].last().pct_change() * 100

    fig11 = go.Figure()
    fig11.add_trace(go.Bar(
        x=yoy.index.astype(str), y=yoy.values,
        marker_color=[COLORS["success"] if v >= 0 else COLORS["danger"] for v in yoy.values],
        opacity=0.85, name="Annual Return %",
    ))
    fig11.add_hline(y=0, line_color="#334155", line_width=1)
    fig11.update_layout(**PLOTLY_THEME, title=f"{price_col} - Annual Returns (%)",
                        height=350, xaxis_title="Year", yaxis_title="Return (%)")
    apply_axis_style(fig11)
    st.plotly_chart(fig11, width="stretch")

# ==========================
# TAB 5 — Raw Data
# ==========================

with tab5:
    st.markdown("<div class='section-header'>Descriptive Statistics</div>",
                unsafe_allow_html=True)
    st.dataframe(df[numeric_cols].describe().T.round(4), width="stretch")

    st.markdown("<div class='section-header'>Data Table</div>", unsafe_allow_html=True)

    _, col_rows = st.columns([3, 1])
    with col_rows:
        n_rows = st.selectbox("Show rows", [50, 100, 250, 500, 1000], index=1)

    st.dataframe(df.tail(n_rows).reset_index(drop=True), width="stretch", height=450)

    csv_data = df.to_csv(index=False).encode("utf-8")
    st.download_button(
        label="Download Cleaned CSV",
        data=csv_data,
        file_name="cleaned_market_data.csv",
        mime="text/csv",
        use_container_width=True,
        type="primary",
    )

# ==========================
# Footer
# ==========================

st.markdown("<hr>", unsafe_allow_html=True)
st.markdown(f"""
<div style='text-align:center; color:#1e2a3a; font-size:11px;
            letter-spacing:2px; padding:8px 0;
            font-family: JetBrains Mono, monospace;'>
    30-YEAR MARKET ANALYTICS DASHBOARD
    &nbsp;|&nbsp;
    {len(df):,} RECORDS
    &nbsp;|&nbsp;
    {start_date.strftime('%Y-%m-%d')} to {end_date.strftime('%Y-%m-%d')}
</div>
""", unsafe_allow_html=True)

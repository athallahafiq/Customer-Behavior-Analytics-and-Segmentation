import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
from plotly.subplots import make_subplots
import numpy as np

# PAGE CONFIG

st.set_page_config(
    page_title="RFM Intelligence | Customer Analytics",
    page_icon="📊",
    layout="wide",
    initial_sidebar_state="expanded"
)


# CUSTOM CSS — Corporate Navy & Gold Design

st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Playfair+Display:wght@600;700&family=DM+Sans:wght@300;400;500;600&display=swap');

/* ===== ROOT VARIABLES ===== */
:root {
    --navy:       #0B1F3A;
    --navy-mid:   #0F2847;
    --navy-light: #1A3A5C;
    --navy-card:  #132238;
    --gold:       #C9A84C;
    --gold-light: #E8C97A;
    --text-main:  #E8EDF3;
    --text-sub:   #A8BBC E;
    --success:    #27AE60;
    --danger:     #E74C3C;
    --muted:      #6A8AAA;
    --border:     rgba(201,168,76,0.25);
    --bg-main:    #081628;
    --bg-card:    #0F2440;
    --bg-card2:   #132238;
}

/* ===== GLOBAL ===== */
html, body, [class*="css"] {
    font-family: 'DM Sans', sans-serif;
    color: var(--text-main);
    background-color: var(--bg-main);
}
.main, [data-testid="stAppViewContainer"] {
    background-color: var(--bg-main) !important;
}
.block-container { 
    padding: 2rem 2.5rem 3rem; 
    max-width: 1400px;
    background-color: var(--bg-main) !important;
}

/* ===== SIDEBAR ===== */
[data-testid="stSidebar"] {
    background: #060F1D !important;
    border-right: 2px solid var(--gold);
}
[data-testid="stSidebar"] * { color: var(--text-main) !important; }
[data-testid="stSidebar"] .stMultiSelect [data-baseweb="select"] {
    background: var(--navy-mid);
    border: 1px solid var(--gold);
    border-radius: 8px;
}
[data-testid="stSidebar"] label { color: var(--gold-light) !important; font-weight: 600; }
[data-testid="stSidebar"] h2 { color: var(--gold) !important; letter-spacing: 1px; }

/* ===== HEADER BANNER ===== */
.header-banner {
    background: linear-gradient(135deg, var(--navy) 0%, var(--navy-light) 60%, #1a4a7a 100%);
    border-radius: 16px;
    padding: 36px 44px;
    margin-bottom: 28px;
    position: relative;
    overflow: hidden;
    border: 1px solid var(--border);
    box-shadow: 0 8px 32px rgba(11,31,58,0.18);
}
.header-banner::before {
    content: '';
    position: absolute;
    top: -60px; right: -60px;
    width: 280px; height: 280px;
    background: radial-gradient(circle, rgba(201,168,76,0.12) 0%, transparent 70%);
    border-radius: 50%;
}
.header-banner::after {
    content: '';
    position: absolute;
    bottom: -40px; left: 30%;
    width: 180px; height: 180px;
    background: radial-gradient(circle, rgba(201,168,76,0.07) 0%, transparent 70%);
    border-radius: 50%;
}
.header-title {
    font-family: 'Playfair Display', serif;
    font-size: 2.2rem;
    font-weight: 700;
    color: var(--white);
    margin: 0 0 6px 0;
    line-height: 1.2;
}
.header-subtitle {
    font-size: 0.95rem;
    color: var(--gold-light);
    font-weight: 400;
    letter-spacing: 0.5px;
}
.header-badge {
    display: inline-block;
    background: rgba(201,168,76,0.2);
    border: 1px solid var(--gold);
    color: var(--gold-light);
    padding: 4px 14px;
    border-radius: 20px;
    font-size: 0.75rem;
    font-weight: 600;
    letter-spacing: 1.5px;
    text-transform: uppercase;
    margin-bottom: 10px;
}

/* ===== METRIC CARDS ===== */
.metric-card {
    background: var(--bg-card);
    border-radius: 14px;
    padding: 24px 22px;
    border: 1px solid rgba(201,168,76,0.20);
    border-left: 4px solid var(--gold);
    box-shadow: 0 4px 20px rgba(0,0,0,0.3);
    transition: transform 0.2s, box-shadow 0.2s;
    position: relative;
    overflow: hidden;
}
.metric-card:hover {
    transform: translateY(-2px);
    box-shadow: 0 8px 28px rgba(0,0,0,0.4);
}
.metric-card::after {
    content: '';
    position: absolute;
    top: -20px; right: -20px;
    width: 80px; height: 80px;
    background: radial-gradient(circle, rgba(201,168,76,0.10) 0%, transparent 70%);
    border-radius: 50%;
}
.metric-icon {
    font-size: 1.4rem;
    margin-bottom: 8px;
}
.metric-label {
    font-size: 0.75rem;
    font-weight: 600;
    color: var(--muted);
    letter-spacing: 1.2px;
    text-transform: uppercase;
    margin-bottom: 4px;
}
.metric-value {
    font-family: 'Playfair Display', serif;
    font-size: 2rem;
    font-weight: 700;
    color: var(--text-main);
    line-height: 1;
}
.metric-delta {
    font-size: 0.78rem;
    color: var(--success);
    font-weight: 500;
    margin-top: 6px;
}

/* ===== SECTION HEADERS ===== */
.section-header {
    display: flex;
    align-items: center;
    gap: 12px;
    margin: 36px 0 18px;
}
.section-line {
    height: 2px;
    flex: 1;
    background: linear-gradient(90deg, var(--gold), transparent);
}
.section-title {
    font-family: 'Playfair Display', serif;
    font-size: 1.35rem;
    font-weight: 600;
    color: var(--text-main);
    white-space: nowrap;
}
.section-icon {
    font-size: 1.1rem;
}

/* ===== CHART CONTAINER ===== */
.chart-card {
    background: var(--bg-card);
    border-radius: 14px;
    padding: 24px;
    border: 1px solid rgba(201,168,76,0.15);
    box-shadow: 0 4px 20px rgba(0,0,0,0.25);
    margin-bottom: 20px;
}

/* ===== INSIGHT CARDS ===== */
.insight-card {
    background: var(--bg-card);
    border-radius: 14px;
    padding: 22px 24px;
    border: 1px solid rgba(201,168,76,0.15);
    box-shadow: 0 4px 20px rgba(0,0,0,0.25);
    margin-bottom: 14px;
    border-top: 3px solid var(--gold);
    transition: box-shadow 0.2s;
}
.insight-card:hover { box-shadow: 0 8px 28px rgba(0,0,0,0.35); }
.insight-segment {
    font-family: 'Playfair Display', serif;
    font-size: 1.1rem;
    font-weight: 600;
    color: var(--text-main);
    margin-bottom: 6px;
}
.insight-desc {
    font-size: 0.83rem;
    color: var(--muted);
    margin-bottom: 12px;
    line-height: 1.5;
}
.insight-stats {
    display: flex;
    gap: 16px;
    margin-bottom: 14px;
    flex-wrap: wrap;
}
.insight-stat {
    background: rgba(201,168,76,0.08);
    border-radius: 8px;
    padding: 6px 12px;
    font-size: 0.78rem;
    color: var(--gold-light);
    font-weight: 500;
    border: 1px solid rgba(201,168,76,0.2);
}
.strategy-label {
    font-size: 0.72rem;
    font-weight: 700;
    color: var(--gold);
    letter-spacing: 1.5px;
    text-transform: uppercase;
    margin-bottom: 6px;
}
.strategy-item {
    font-size: 0.83rem;
    color: var(--text-main);
    padding: 5px 0;
    padding-left: 14px;
    position: relative;
    line-height: 1.4;
}
.strategy-item::before {
    content: '→';
    position: absolute;
    left: 0;
    color: var(--gold);
    font-weight: 700;
}

/* ===== DATA TABLE ===== */
.stDataFrame {
    border-radius: 12px !important;
    overflow: hidden;
    border: 1px solid rgba(201,168,76,0.15) !important;
}

/* ===== DOWNLOAD BUTTON ===== */
.stDownloadButton > button {
    background: linear-gradient(135deg, #0B1F3A, #1A3A5C) !important;
    color: var(--gold-light) !important;
    border: 1px solid var(--gold) !important;
    border-radius: 8px !important;
    font-weight: 600 !important;
    letter-spacing: 0.5px !important;
    padding: 10px 24px !important;
    transition: all 0.2s !important;
}
.stDownloadButton > button:hover {
    background: var(--gold) !important;
    color: #0B1F3A !important;
}

/* ===== FOOTER ===== */
.footer {
    text-align: center;
    padding: 24px;
    margin-top: 48px;
    border-top: 1px solid rgba(201,168,76,0.2);
    color: var(--muted);
    font-size: 0.8rem;
}
.footer span { color: var(--gold); font-weight: 600; }

/* ===== EXPANDER ===== */
.streamlit-expanderHeader {
    background: var(--white) !important;
    border-radius: 10px !important;
    font-weight: 600 !important;
}

/* ===== HIDE DEFAULT STREAMLIT ELEMENTS ===== */
#MainMenu { visibility: hidden; }
footer { visibility: hidden; }
header { visibility: hidden; }
</style>
""", unsafe_allow_html=True)



# COLOR PALETTE for Charts

SEGMENT_COLORS = {
    "Enthusiastic Shoppers": "#0B1F3A",
    "Loyal Customers":       "#C9A84C",
    "Deal-Driven Shoppers":  "#2E6DA4",
    "Sporadic Shoppers":     "#5B8DB8",
    "Dissatisfied Customers":"#E8C97A",
}
DEFAULT_COLORS = ["#0B1F3A", "#C9A84C", "#2E6DA4", "#5B8DB8", "#E8C97A"]

PLOTLY_LAYOUT = dict(
    font_family="DM Sans",
    font_color="#E8EDF3",
    paper_bgcolor="rgba(0,0,0,0)",
    plot_bgcolor="rgba(0,0,0,0)",
    margin=dict(l=16, r=16, t=40, b=16),
)



# LOAD DATA

@st.cache_data
def load_data():
    df = pd.read_csv("D:\\Download\\rfm_analysis.csv", index_col=0)
    df = df.reset_index()
    df.rename(columns={'Customer_ID': 'CustomerID'}, inplace=True)
    return df

df = load_data()



# SIDEBAR

with st.sidebar:
    st.markdown("## 🎯 Filter & Kontrol")
    st.markdown("---")

    segment_filter = st.multiselect(
        "Pilih Segmen Customer:",
        options=sorted(df['Segment'].unique()),
        default=list(df['Segment'].unique()),
        help="Filter tampilan dashboard berdasarkan segmen yang dipilih"
    )

    st.markdown("---")
    st.markdown("### 📌 Panduan Segmen")
    st.markdown("""
    <div style='font-size:0.82rem; color:#8A9BB0; line-height:1.7;'>
    🏆 <b style='color:#E8C97A;'>Enthusiastic Shoppers</b><br>Pelanggan paling aktif & bernilai tinggi<br><br>
    💛 <b style='color:#E8C97A;'>Loyal Customers</b><br>Pelanggan setia dengan transaksi rutin<br><br>
    🛍️ <b style='color:#E8C97A;'>Deal-Driven Shoppers</b><br>Aktif saat ada promo & diskon<br><br>
    🔄 <b style='color:#E8C97A;'>Sporadic Shoppers</b><br>Pembelian jarang & tidak teratur<br><br>
    ⚠️ <b style='color:#E8C97A;'>Dissatisfied Customers</b><br>Berisiko churn, perlu perhatian khusus
    </div>
    """, unsafe_allow_html=True)

    st.markdown("---")
    st.markdown("""<div style='font-size:0.75rem; color:#4A6080; text-align:center;'>
    RFM Intelligence Dashboard<br>
    <span style='color:#C9A84C;'>Powered by Advanced Analytics</span>
    </div>""", unsafe_allow_html=True)

df_filtered = df[df['Segment'].isin(segment_filter)] if segment_filter else df.copy()



# HEADER BANNER

st.markdown("""
<div class="header-banner">
    <div class="header-badge">Customer Intelligence Platform</div>
    <div class="header-title">RFM Segmentation Dashboard</div>
    <div class="header-subtitle">
        Analisis mendalam pola perilaku pelanggan berdasarkan Recency · Frequency · Monetary Value
    </div>
</div>
""", unsafe_allow_html=True)



# KEY METRICS

def metric_card(icon, label, value, delta=""):
    delta_html = f'<div class="metric-delta">▲ {delta}</div>' if delta else ""
    return f"""
    <div class="metric-card">
        <div class="metric-icon">{icon}</div>
        <div class="metric-label">{label}</div>
        <div class="metric-value">{value}</div>
        {delta_html}
    </div>
    """

total_cust   = len(df_filtered)
avg_recency  = round(df_filtered['Recency'].mean(), 1) if len(df_filtered) else 0
avg_freq     = round(df_filtered['Frequency'].mean(), 1) if len(df_filtered) else 0
avg_monetary = round(df_filtered['Monetary'].mean(), 1) if len(df_filtered) else 0

st.markdown("""
<div class="section-header">
    <span class="section-icon">📌</span>
    <span class="section-title">Key Performance Metrics</span>
    <div class="section-line"></div>
</div>
""", unsafe_allow_html=True)

c1, c2, c3, c4 = st.columns(4)
with c1:
    st.markdown(metric_card("👥", "Total Customer", f"{total_cust:,}"), unsafe_allow_html=True)
with c2:
    st.markdown(metric_card("📅", "Rata-rata Recency", f"{avg_recency} hr"), unsafe_allow_html=True)
with c3:
    st.markdown(metric_card("🔁", "Rata-rata Frequency", f"{avg_freq}x"), unsafe_allow_html=True)
with c4:
    st.markdown(metric_card("💰", "Rata-rata Monetary", f"${avg_monetary:,.0f}"), unsafe_allow_html=True)


# CHARTS — Row 1: Bar + Pie

st.markdown("""
<div class="section-header">
    <span class="section-icon">📊</span>
    <span class="section-title">Distribusi Segmen Customer</span>
    <div class="section-line"></div>
</div>
""", unsafe_allow_html=True)

segment_count = df_filtered['Segment'].value_counts().reset_index()
segment_count.columns = ['Segment', 'Count']

seg_colors = [SEGMENT_COLORS.get(s, DEFAULT_COLORS[i % len(DEFAULT_COLORS)])
              for i, s in enumerate(segment_count['Segment'])]

col_bar, col_pie = st.columns([3, 2])

with col_bar:
    st.markdown('<div class="chart-card">', unsafe_allow_html=True)
    fig_bar = go.Figure(go.Bar(
        x=segment_count['Segment'],
        y=segment_count['Count'],
        marker=dict(
            color=seg_colors,
            line=dict(color='rgba(255,255,255,0.5)', width=1.5)
        ),
        text=segment_count['Count'],
        textposition='outside',
        textfont=dict(size=13, color='#E8EDF3', family='DM Sans')
    ))
    fig_bar.update_layout(
        **PLOTLY_LAYOUT,
        title=dict(text="Jumlah Customer per Segmen", font=dict(size=15, color='#E8EDF3', family='Playfair Display')),
        xaxis=dict(tickfont=dict(size=11, color='#A8BBCE'), showgrid=False, zeroline=False),
        yaxis=dict(showgrid=True, gridcolor='rgba(201,168,76,0.1)', zeroline=False, tickfont=dict(color='#A8BBCE')),
        showlegend=False, height=340
    )
    st.plotly_chart(fig_bar, use_container_width=True, config={"displayModeBar": False})
    st.markdown('</div>', unsafe_allow_html=True)

with col_pie:
    st.markdown('<div class="chart-card">', unsafe_allow_html=True)
    fig_pie = go.Figure(go.Pie(
        labels=segment_count['Segment'],
        values=segment_count['Count'],
        hole=0.55,
        marker=dict(colors=seg_colors, line=dict(color='#FFFFFF', width=2)),
        textinfo='percent',
        textfont=dict(size=12, family='DM Sans'),
        hovertemplate="<b>%{label}</b><br>%{value} customers<br>%{percent}<extra></extra>"
    ))
    fig_pie.update_layout(
        **PLOTLY_LAYOUT,
        title=dict(text="Proporsi Segmen", font=dict(size=15, color='#E8EDF3', family='Playfair Display')),
        legend=dict(orientation='v', font=dict(size=10, color='#E8EDF3'), x=1.05),
        height=340,
        annotations=[dict(text=f"<b>{total_cust:,}</b><br>Total", x=0.5, y=0.5,
                         font_size=14, showarrow=False, font=dict(color='#E8EDF3'))]
    )
    st.plotly_chart(fig_pie, use_container_width=True, config={"displayModeBar": False})
    st.markdown('</div>', unsafe_allow_html=True)



# CHARTS — Row 2: Scatter + Box

st.markdown("""
<div class="section-header">
    <span class="section-icon">📈</span>
    <span class="section-title">Analisis Perilaku Pembelian</span>
    <div class="section-line"></div>
</div>
""", unsafe_allow_html=True)

col_sc, col_box = st.columns([3, 2])

with col_sc:
    st.markdown('<div class="chart-card">', unsafe_allow_html=True)
    hover_cols = ['CustomerID'] if 'CustomerID' in df_filtered.columns else []
    fig_scatter = px.scatter(
        df_filtered,
        x='Recency', y='Monetary',
        size='Frequency',
        color='Segment',
        color_discrete_map=SEGMENT_COLORS,
        hover_data=hover_cols,
        size_max=30,
        opacity=0.80,
        title="Peta Posisi Customer: Recency vs Nilai Transaksi"
    )
    fig_scatter.update_layout(
        **PLOTLY_LAYOUT,
        title=dict(font=dict(size=15, color='#E8EDF3', family='Playfair Display')),
        xaxis=dict(title="Recency (hari)", showgrid=True, gridcolor='rgba(201,168,76,0.1)', tickfont=dict(color='#A8BBCE')),
        yaxis=dict(title="Monetary Value ($)", showgrid=True, gridcolor='rgba(201,168,76,0.1)', tickfont=dict(color='#A8BBCE')),
        legend=dict(orientation='h', yanchor='bottom', y=-0.25, font=dict(size=10, color='#E8EDF3')),
        height=380
    )
    # Add quadrant lines
    if len(df_filtered) > 0:
        mid_r = df_filtered['Recency'].median()
        mid_m = df_filtered['Monetary'].median()
        fig_scatter.add_vline(x=mid_r, line_dash="dot", line_color="rgba(201,168,76,0.4)", line_width=1.5)
        fig_scatter.add_hline(y=mid_m, line_dash="dot", line_color="rgba(201,168,76,0.4)", line_width=1.5)
    st.plotly_chart(fig_scatter, use_container_width=True, config={"displayModeBar": False})
    st.markdown('</div>', unsafe_allow_html=True)

with col_box:
    st.markdown('<div class="chart-card">', unsafe_allow_html=True)
    fig_box = go.Figure()
    for i, seg in enumerate(segment_count['Segment']):
        subset = df_filtered[df_filtered['Segment'] == seg]
        fig_box.add_trace(go.Box(
            y=subset['Monetary'],
            name=seg,
            marker_color=SEGMENT_COLORS.get(seg, DEFAULT_COLORS[i % len(DEFAULT_COLORS)]),
            line=dict(width=1.5),
            boxmean='sd',
            showlegend=False
        ))
    fig_box.update_layout(
        **PLOTLY_LAYOUT,
        title=dict(text="Distribusi Nilai Transaksi", font=dict(size=15, color='#E8EDF3', family='Playfair Display')),
        xaxis=dict(tickfont=dict(size=9, color='#A8BBCE'), showgrid=False),
        yaxis=dict(title="Monetary ($)", showgrid=True, gridcolor='rgba(201,168,76,0.1)', tickfont=dict(color='#A8BBCE')),
        height=380
    )
    st.plotly_chart(fig_box, use_container_width=True, config={"displayModeBar": False})
    st.markdown('</div>', unsafe_allow_html=True)



# CHARTS — Row 3: RFM Radar

st.markdown("""
<div class="section-header">
    <span class="section-icon">🎯</span>
    <span class="section-title">Profil RFM per Segmen</span>
    <div class="section-line"></div>
</div>
""", unsafe_allow_html=True)

st.markdown('<div class="chart-card">', unsafe_allow_html=True)

if len(df_filtered) > 0:
    rfm_profile = df_filtered.groupby('Segment')[['Recency','Frequency','Monetary']].mean().reset_index()

    # Normalize 0–10 (invert Recency: lower = better)
    for col in ['Frequency', 'Monetary']:
        mn, mx = rfm_profile[col].min(), rfm_profile[col].max()
        rfm_profile[f'{col}_norm'] = ((rfm_profile[col] - mn) / (mx - mn + 1e-9)) * 10

    mn_r, mx_r = rfm_profile['Recency'].min(), rfm_profile['Recency'].max()
    rfm_profile['Recency_norm'] = 10 - ((rfm_profile['Recency'] - mn_r) / (mx_r - mn_r + 1e-9)) * 10

    categories = ['Recency Score', 'Frequency Score', 'Monetary Score']
    fig_radar = go.Figure()

    for i, row in rfm_profile.iterrows():
        vals = [row['Recency_norm'], row['Frequency_norm'], row['Monetary_norm']]
        color = SEGMENT_COLORS.get(row['Segment'], DEFAULT_COLORS[i % len(DEFAULT_COLORS)])
        # Properly convert hex color to rgba string
        hex_clean = color.lstrip('#')
        r_val = int(hex_clean[0:2], 16)
        g_val = int(hex_clean[2:4], 16)
        b_val = int(hex_clean[4:6], 16)
        fill_color = f"rgba({r_val},{g_val},{b_val},0.15)"
        fig_radar.add_trace(go.Scatterpolar(
            r=vals + [vals[0]],
            theta=categories + [categories[0]],
            fill='toself',
            fillcolor=fill_color,
            line=dict(color=color, width=2),
            name=row['Segment'],
            opacity=0.90
        ))

    fig_radar.update_layout(
        **PLOTLY_LAYOUT,
        polar=dict(
            bgcolor="rgba(0,0,0,0)",
            radialaxis=dict(visible=True, range=[0, 10], gridcolor='rgba(201,168,76,0.2)', tickfont=dict(size=9, color='#6A8AAA'), tickcolor='rgba(0,0,0,0)'),
            angularaxis=dict(gridcolor='rgba(201,168,76,0.2)', tickfont=dict(size=11, color='#E8EDF3'))
        ),
        title=dict(text="Radar RFM Score per Segmen (skala 0–10)", font=dict(size=15, color='#E8EDF3', family='Playfair Display')),
        legend=dict(orientation='h', yanchor='bottom', y=-0.2, font=dict(size=10, color='#E8EDF3')),
        height=420
    )
    st.plotly_chart(fig_radar, use_container_width=True, config={"displayModeBar": False})

st.markdown('</div>', unsafe_allow_html=True)



# SEGMENT INSIGHT & STRATEGY

st.markdown("""
<div class="section-header">
    <span class="section-icon">🧠</span>
    <span class="section-title">Segment Insight & Marketing Strategy</span>
    <div class="section-line"></div>
</div>
""", unsafe_allow_html=True)

segment_info = {
    "Enthusiastic Shoppers": {
        "icon": "🏆",
        "desc": "Pelanggan paling aktif dengan frekuensi tinggi dan nilai transaksi tertinggi. Aset terbesar bisnis Anda.",
        "detail": {"Recency": "~1 hari", "Frequency": "~157x", "Monetary": "~$9,116"},
        "strategy": [
            "Berikan dedicated account manager atau layanan VIP eksklusif",
            "Tawarkan rekomendasi produk yang dipersonalisasi berdasarkan riwayat beli",
            "Ajak masuk program beta tester produk baru untuk meningkatkan loyalitas",
            "Prioritaskan di setiap kampanye peluncuran produk premium"
        ]
    },
    "Loyal Customers": {
        "icon": "💛",
        "desc": "Pelanggan setia dengan pembelian rutin. Berpotensi menjadi brand ambassador jika dikelola dengan baik.",
        "detail": {"Recency": "~2 hari", "Frequency": "~103x", "Monetary": "~$5,950"},
        "strategy": [
            "Implementasikan loyalty program dengan tier reward yang menarik",
            "Berikan referral incentive untuk memperluas jangkauan pasar",
            "Kirimkan early access penawaran eksklusif sebelum publik umum",
            "Gunakan sebagai testimoni atau case study untuk materi marketing"
        ]
    },
    "Deal-Driven Shoppers": {
        "icon": "🛍️",
        "desc": "Aktif berbelanja saat ada promosi. Sensitif terhadap harga namun memiliki potensi frekuensi tinggi.",
        "detail": {"Recency": "~5 hari", "Frequency": "~62x", "Monetary": "~$3,597"},
        "strategy": [
            "Rancang flash sale dan limited-time offer secara berkala",
            "Tawarkan bundle produk dengan nilai lebih untuk menaikkan AOV",
            "Gunakan email marketing dengan subject line yang menonjolkan penghematan",
            "Pertimbangkan program cicilan atau buy-now-pay-later"
        ]
    },
    "Sporadic Shoppers": {
        "icon": "🔄",
        "desc": "Pembelian tidak teratur dan jarang. Perlu strategi re-engagement untuk meningkatkan frekuensi transaksi.",
        "detail": {"Recency": "~9 hari", "Frequency": "~34x", "Monetary": "~$1,941"},
        "strategy": [
            "Lakukan customer satisfaction survey untuk memahami hambatan mereka",
            "Gunakan retargeting ads untuk mengingatkan produk yang pernah dilihat",
            "Kirimkan win-back campaign dengan diskon eksklusif",
            "Buat program onboarding ulang dengan panduan produk yang lebih baik"
        ]
    },
    "Dissatisfied Customers": {
        "icon": "⚠️",
        "desc": "Pelanggan dengan tanda-tanda churn. Recency tinggi menunjukkan mereka sudah lama tidak bertransaksi.",
        "detail": {"Recency": "~16 hari", "Frequency": "~20x", "Monetary": "~$1,127"},
        "strategy": [
            "Lakukan proactive outreach untuk memahami keluhan atau masalah",
            "Kirimkan apology offer atau kompensasi sebagai goodwill gesture",
            "Terapkan feedback loop untuk perbaikan layanan secara sistematis",
            "Pertimbangkan pendekatan melalui channel alternatif (telepon, chat langsung)"
        ]
    }
}

for seg in (segment_filter if segment_filter else list(segment_info.keys())):
    if seg in segment_info:
        info = segment_info[seg]
        stats_html = "".join([f'<span class="insight-stat">📍 {k}: {v}</span>' for k, v in info["detail"].items()])
        strats_html = "".join([f'<div class="strategy-item">{s}</div>' for s in info["strategy"]])

        st.markdown(f"""
        <div class="insight-card">
            <div class="insight-segment">{info["icon"]} {seg}</div>
            <div class="insight-desc">{info["desc"]}</div>
            <div class="insight-stats">{stats_html}</div>
            <div class="strategy-label">📋 Rekomendasi Aksi Marketing</div>
            {strats_html}
        </div>
        """, unsafe_allow_html=True)



# DATA TABLE

st.markdown("""
<div class="section-header">
    <span class="section-icon">📋</span>
    <span class="section-title">Detail Data Customer</span>
    <div class="section-line"></div>
</div>
""", unsafe_allow_html=True)

st.markdown(f"Menampilkan <b style='color:#E8C97A;'>{len(df_filtered):,}</b> dari <b style='color:#E8C97A;'>{len(df):,}</b> total customer", unsafe_allow_html=True)

# Style the dataframe
display_df = df_filtered.copy()
if 'Monetary' in display_df.columns:
    display_df['Monetary'] = display_df['Monetary'].apply(lambda x: f"${x:,.0f}")

st.dataframe(
    display_df,
    use_container_width=True,
    height=320,
    hide_index=True
)


# DOWNLOAD

st.markdown("""
<div class="section-header">
    <span class="section-icon">⬇️</span>
    <span class="section-title">Export Data</span>
    <div class="section-line"></div>
</div>
""", unsafe_allow_html=True)

csv = df_filtered.to_csv(index=False).encode('utf-8')
col_dl, col_info = st.columns([1, 3])
with col_dl:
    st.download_button(
        label="⬇️  Download Data CSV",
        data=csv,
        file_name='rfm_customer_segments.csv',
        mime='text/csv'
    )
with col_info:
    st.markdown(f"""
    <div style='padding: 10px 0; font-size: 0.85rem; color: #6A8AAA;'>
    File akan berisi <b style='color:#E8C97A;'>{len(df_filtered):,} baris</b> data customer 
    dari segmen yang dipilih — siap untuk digunakan di Excel atau tools lainnya.
    </div>
    """, unsafe_allow_html=True)



# FOOTER

st.markdown("""
<div class="footer">
    <b>RFM Intelligence Dashboard</b> &nbsp;·&nbsp; 
    <span>Customer Segmentation Analytics</span> &nbsp;·&nbsp; 
    Built with Streamlit & Plotly
</div>
""", unsafe_allow_html=True)

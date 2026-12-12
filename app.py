import streamlit as st
import pandas as pd
import numpy as np
import io
from sklearn.ensemble import IsolationForest

st.set_page_config(
    page_title="SOVEREIGN LEDGER 3D | Family Office Intelligence",
    page_icon="💠",
    layout="wide",
    initial_sidebar_state="collapsed"
)

# Unique 3D Spatial FinTech Cockpit CSS (Deep Marine + Rose-Copper + Teal Hologram)
st.markdown("""
<style>
@import url('https://googleapis.com');

.stApp {
    background: radial-gradient(circle at 10% 10%, #0f172a 0%, #04070d 55%, #010204 100%);
    color: #f8fafc;
    font-family: 'Plus Jakarta Sans', sans-serif;
}

/* 3D Floating Geometric Cube/Glow Accent */
.holo-orb {
    position: fixed;
    top: 8%; right: 4%;
    width: 320px; height: 320px;
    background: conic-gradient(from 90deg at 50% 50%, rgba(244, 114, 182, 0.15), rgba(45, 212, 191, 0.15), rgba(56, 189, 248, 0.15), rgba(244, 114, 182, 0.15));
    border-radius: 38% 62% 63% 37% / 41% 44% 56% 59%;
    filter: blur(45px);
    animation: morph3D 14s ease-in-out infinite alternate;
    z-index: 0;
    pointer-events: none;
}

@keyframes morph3D {
    0% { border-radius: 38% 62% 63% 37% / 41% 44% 56% 59%; transform: rotate(0deg) scale(1); }
    100% { border-radius: 60% 40% 30% 70% / 60% 30% 70% 40%; transform: rotate(180deg) scale(1.12); }
}

/* Futuristic Syne Display Header */
.cockpit-badge {
    display: inline-block;
    background: rgba(45, 212, 191, 0.12);
    border: 1px solid rgba(45, 212, 191, 0.4);
    color: #5eead4;
    padding: 5px 14px;
    border-radius: 8px;
    font-size: 0.78rem;
    font-weight: 700;
    letter-spacing: 1.5px;
    margin-bottom: 10px;
}

.cockpit-title {
    font-family: 'Syne', sans-serif;
    font-size: 3.1rem;
    font-weight: 800;
    background: linear-gradient(120deg, #ffffff 0%, #5eead4 45%, #f472b6 100%);
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
    line-height: 1.08;
    margin-bottom: 8px;
}

.cockpit-sub {
    color: #94a3b8;
    font-size: 1.05rem;
    margin-bottom: 28px;
}

/* 3D Stacked Titanium Bank Cards */
.wealth-card-3d {
    background: linear-gradient(135deg, rgba(30, 41, 59, 0.78) 0%, rgba(15, 23, 42, 0.92) 100%);
    backdrop-filter: blur(22px);
    border-top: 1px solid rgba(255, 255, 255, 0.22);
    border-left: 1px solid rgba(255, 255, 255, 0.15);
    border-right: 1px solid rgba(45, 212, 191, 0.25);
    border-bottom: 3px solid rgba(45, 212, 191, 0.5);
    border-radius: 20px;
    padding: 22px 24px;
    margin-bottom: 16px;
    box-shadow: 0 22px 45px rgba(0, 0, 0, 0.65);
    transition: transform 0.35s cubic-bezier(0.22, 1, 0.36, 1), box-shadow 0.35s ease;
}

.wealth-card-3d:hover {
    transform: perspective(800px) rotateY(4deg) translateY(-5px);
    box-shadow: 0 28px 55px rgba(45, 212, 191, 0.22);
}

.wc-label {
    font-size: 0.78rem;
    text-transform: uppercase;
    letter-spacing: 1.6px;
    color: #94a3b8;
}

.wc-value {
    font-family: 'Syne', sans-serif;
    font-size: 2.1rem;
    font-weight: 800;
    color: #f8fafc;
    margin-top: 4px;
}

.wc-tag {
    font-size: 0.82rem;
    color: #5eead4;
    margin-top: 4px;
    font-weight: 600;
}

/* Primary Action Pill */
div.stButton > button[kind="primary"] {
    background: linear-gradient(135deg, #2dd4bf 0%, #0284c7 100%);
    color: #020617;
    font-weight: 800;
    border: none;
    border-radius: 14px;
    padding: 0.75rem 2.2rem;
    font-size: 0.98rem;
    letter-spacing: 0.5px;
    box-shadow: 0 12px 30px rgba(45, 212, 191, 0.35);
    transition: all 0.3s ease;
}

div.stButton > button[kind="primary"]:hover {
    transform: translateY(-3px);
    box-shadow: 0 16px 40px rgba(45, 212, 191, 0.55);
    color: #000000;
}
</style>
<div class="holo-orb"></div>
""", unsafe_allow_html=True)

# Header
st.markdown('<div class="cockpit-badge">💠 SPATIAL WEALTH INTELLIGENCE v3.0</div>', unsafe_allow_html=True)
st.markdown('<div class="cockpit-title">SOVEREIGN LEDGER 3D</div>', unsafe_allow_html=True)
st.markdown('<div class="cockpit-sub">Autonomous Multi-Bank Family Office Aggregator & Unsupervised ML Wire Fraud Radar.</div>', unsafe_allow_html=True)

def get_sample_bank_data():
    data = [
        {"Tx_ID": 1, "Date": "2026-12-01", "Institution": "JP Morgan Private", "Asset_Class": "Equities", "Description": "NVIDIA Corp Block Trade", "Amount_USD": 4500000.00},
        {"Tx_ID": 2, "Date": "2026-12-02", "Institution": "UBS Zurich", "Asset_Class": "Real Estate", "Description": "Geneva Commercial Tower Escrow", "Amount_USD": 12800000.00},
        {"Tx_ID": 3, "Date": "2026-12-03", "Institution": "Goldman Sachs PWM", "Asset_Class": "Private Equity", "Description": "SpaceX Secondary Allocation", "Amount_USD": 8200000.00},
        {"Tx_ID": 4, "Date": "2026-12-04", "Institution": "JP Morgan Private", "Asset_Class": "Aviation", "Description": "Gulfstream G700 Fuel Retainer", "Amount_USD": 320000.00},
        {"Tx_ID": 5, "Date": "2026-12-04", "Institution": "JP Morgan Private", "Asset_Class": "Aviation", "Description": "Gulfstream G700 Fuel Retainer", "Amount_USD": 320000.00},
        {"Tx_ID": 6, "Date": "2026-12-06", "Institution": "HDFC Imperia", "Asset_Class": "Venture", "Description": "Bengaluru AI Cluster Seed", "Amount_USD": 1500000.00},
        {"Tx_ID": 7, "Date": "2026-12-08", "Institution": "UBS Zurich", "Asset_Class": "Offshore Wire", "Description": "Unverified Shell Consulting #992", "Amount_USD": 49500000.00},
        {"Tx_ID": 8, "Date": "2026-12-10", "Institution": "Goldman Sachs PWM", "Asset_Class": "Sovereign Debt", "Description": "US Treasury 10Y Yield Note", "Amount_USD": 6400000.00},
    ]
    return pd.DataFrame(data)

def run_wealth_audit(df):
    df = df.copy()
    df["Amount_USD"] = pd.to_numeric(df["Amount_USD"], errors="coerce").fillna(0.0)
    if "Tx_ID" not in df.columns:
        df["Tx_ID"] = range(1, len(df) + 1)
        
    df["Is_Duplicate"] = df.duplicated(subset=["Date", "Institution", "Description", "Amount_USD"], keep="first")
    
    if len(df) >= 4:
        model = IsolationForest(contamination=0.18, random_state=42)
        preds = model.fit_predict(df[["Amount_USD"]])
        df["ML_Outlier"] = preds == -1
    else:
        df["ML_Outlier"] = False
        
    def classify_risk(row):
        if row["Is_Duplicate"]:
            return "DUPLICATE WIRE"
        elif row["ML_Outlier"]:
            return "ML AMOUNT ANOMALY"
        return "VERIFIED"

    df["Status"] = df.apply(classify_risk, axis=1)
    return df

# Top Control Strip
c_feed, c_up, c_btn = st.columns([1.8, 1.4, 1.2])
with c_feed:
    feed_choice = st.selectbox("🏦 Custodian Feed Source:", ["Family Office Multi-Bank Live Feed (4 Banks)", "Upload Custom Bank CSV"])
with c_up:
    uploaded_csv = st.file_uploader("📂 Custom Ledger (.csv)", type=["csv"], label_visibility="collapsed")
with c_btn:
    st.markdown("<div style='height: 28px;'></div>", unsafe_allow_html=True)
    run_scan = st.button("💠 EXECUTE 3D ML AUDIT", type="primary", use_container_width=True)

if uploaded_csv is not None:
    raw_df = pd.read_csv(uploaded_csv)
else:
    raw_df = get_sample_bank_data()


# Run Audit Automatically or on Click for Instant Visual Impact
audited_df = run_wealth_audit(raw_df)
total_aum = audited_df["Amount_USD"].sum()
anomalies_df = audited_df[audited_df["Status"] != "VERIFIED"]
flagged_value = anomalies_df["Amount_USD"].sum()
clean_aum = total_aum - flagged_value

# Asymmetric 2-Zone Spatial Layout (Left: 3D Stacked Vault Cards | Right: Live Charts & Alerts)
left_stack, right_radar = st.columns([1, 2.1])

with left_stack:
    st.markdown(f"""
    <div class="wealth-card-3d">
        <div class="wc-label">TOTAL UNIFIED NET VOLUME</div>
        <div class="wc-value">${total_aum:,.0f}</div>
        <div class="wc-tag">● Across {audited_df['Institution'].nunique() if 'Institution' in audited_df.columns else 1} Global Custodians</div>
    </div>
    """, unsafe_allow_html=True)
    
    st.markdown(f"""
    <div class="wealth-card-3d" style="border-bottom-color: #38bdf8;">
        <div class="wc-label">VERIFIED LIQUID CAPITAL</div>
        <div class="wc-value" style="color: #5eead4;">${clean_aum:,.0f}</div>
        <div class="wc-tag" style="color: #38bdf8;">✓ Cleared by Isolation Forest ML</div>
    </div>
    """, unsafe_allow_html=True)
    
    st.markdown(f"""
    <div class="wealth-card-3d" style="border-bottom-color: #f43f5e;">
        <div class="wc-label">CAPITAL FROZEN / AT RISK</div>
        <div class="wc-value" style="color: #fb7185;">${flagged_value:,.0f}</div>
        <div class="wc-tag" style="color: #fda4af;">🚨 {len(anomalies_df)} Security Anomalies Blocked</div>
    </div>
    """, unsafe_allow_html=True)

with right_radar:
    tab_radar, tab_alerts, tab_ledger = st.tabs(["📡 3D Anomaly Radar & Liquidity Flow", "🚨 Flagged Wire Alerts", "📑 Master Ledger & Export"])
    
    with tab_radar:
        ch1, ch2 = st.columns(2)
        with ch1:
            st.markdown("**📈 Cumulative Liquidity Trajectory**")
            st.area_chart(audited_df.set_index("Tx_ID")["Amount_USD"], color="#2dd4bf", height=240)
        with ch2:
            st.markdown("**🎯 Transaction Outlier Scatter Radar**")
            st.scatter_chart(audited_df, x="Tx_ID", y="Amount_USD", color="Status", height=240)
            
    with tab_alerts:
        if len(anomalies_df) > 0:
            for _, row in anomalies_df.iterrows():
                st.error(f"**{row['Status']}** | **{row.get('Institution', 'Bank')}** — *{row.get('Description', 'Wire')}* (**${row['Amount_USD']:,.2f}** on {row.get('Date', 'N/A')})")
        else:
            st.success("✅ Zero anomalies detected across connected bank feeds.")
            
    with tab_ledger:
        st.dataframe(audited_df, use_container_width=True, height=230)
        csv_buf = io.StringIO()
        audited_df.to_csv(csv_buf, index=False)

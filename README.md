# 💠 SOVEREIGN LEDGER 3D — Multi-Bank Wealth Unifier & ML Fraud Radar

[![Live App](https://shields.io🚀_LAUNCH_LIVE_COCKPIT-Streamlit_Cloud-2DD4BF?style=for-the-badge)](https://sovereign-wealth-unifier.streamlit.app)
![Python](https://shields.io)
![Machine Learning](https://shields.io)
![FinTech](https://shields.io)

**Enterprise Family Office Wealth Unification & Anomaly Detection Engine** built with Python, Pandas, Scikit-Learn, and Streamlit. Consolidates multi-custodian bank ledgers (JP Morgan, UBS, Goldman Sachs, HDFC) into a spatial 3D cockpit and uses unsupervised Machine Learning (`Isolation Forest`) to block duplicate wire transfers and suspicious capital outflows in real time.

---

## 🌐 Live Interactive Deployment
👉 **[Click Here to Launch SOVEREIGN LEDGER 3D Live](https://sovereign-wealth-unifier.streamlit.app)**

---

## 🎯 The Problem & Institutional Solution
- **The Challenge:** Ultra-high-net-worth family offices manage capital across 15–30 private banks, each issuing disparate statement formats—creating manual reconciliation bottlenecks where duplicate wire transfers and unauthorized fees go unnoticed.
- **The Solution:** **Sovereign Ledger 3D** automatically standardizes multi-custodian feeds into a unified Net Worth dashboard while running an unsupervised ML anomaly radar to freeze high-risk transfers before settlement.

---

## ⚡ Core Technical Capabilities
- **Multi-Custodian Ledger Unification:** Merges institutional bank CSV feeds into real-time Net Volume, Verified Liquid Capital, and At-Risk metrics.
- **Duplicate Wire Shield:** Identifies identical vendor, aviation, or escrow wire transfers across overlapping statement cycles.
- **Unsupervised ML Anomaly Radar:** Uses `IsolationForest` outlier detection to flag statistical outliers and unverified high-value offshore wires visually on a scatter radar.
- **One-Click Master Export:** Generates an audited, standardized `.csv` master ledger ready for institutional accounting.

---

## 🏗️ System Architecture
```text
┌─────────────────────────────┐      ┌─────────────────────────────┐
│  Multi-Bank CSV Feeds       │      │  Custom Custodian Upload    │
└──────────────┬──────────────┘      └──────────────┬──────────────┘
               └─────────────────┬──────────────────┘
                                 ▼
                  [Pandas Schema Normalizer]
                                 │
                                 ▼
        ┌─────────────────────────────────────────────────┐
        │         DUAL-LAYER AUDIT & ML ENGINE            │
        │  1. Exact Duplicate Wire Detector               │
        │  2. Isolation Forest Outlier Model              │
        └────────────────────────┬────────────────────────┘
                                 ▼
        ┌─────────────────────────────────────────────────┐
        │   3D Spatial Cockpit + Audited CSV Export       │
        └─────────────────────────────────────────────────┘
```

---

## 🚀 Run Locally
```bash
git clone https://github.com
cd sovereign-wealth-unifier
pip install -r requirements.txt
python -m streamlit run app.py
```

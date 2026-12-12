# 💠 SOVEREIGN LEDGER 3D — Multi-Bank Wealth Unifier & ML Fraud Radar

![Python](https://shields.io)
![Machine Learning](https://shields.io)
![FinTech](https://shields.io)

**Enterprise Family Office Wealth Unification & Anomaly Detection Engine** built with Python, Pandas, Scikit-Learn, and Streamlit. Consolidates multi-custodian bank ledgers (JP Morgan, UBS, Goldman Sachs, HDFC) into a spatial 3D cockpit and uses unsupervised Machine Learning (`Isolation Forest`) to block duplicate wire transfers and suspicious capital outflows in real time.

---

## ⚡ Core Technical Capabilities
- **Multi-Custodian Ledger Unification:** Standardizes disparate institutional bank CSV feeds into a unified Net Worth & Liquidity Trajectory dashboard.
- **Duplicate Wire Shield:** Detects accidental or malicious duplicate vendor and aviation wire transfers automatically.
- **Unsupervised ML Anomaly Radar:** Uses `IsolationForest` outlier detection to flag statistical anomalies and unverified high-value offshore wires.

---

## 🏗️ System Architecture
```text
[Multi-Bank CSV Feeds] ──▶ [Pandas Schema Normalizer] ──▶ [Duplicate Check + Isolation Forest ML] ──▶ [3D Spatial Cockpit + Clean Export]
```

## 🚀 Run Locally
```bash
git clone https://github.com
cd sovereign-wealth-unifier
pip install -r requirements.txt
python -m streamlit run app.py
```

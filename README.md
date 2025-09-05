# Currency Exchange Trend Analysis (EGP & KWD vs USD)

A code-first, **VS Code/Jupyter** data analysis project that pulls **live exchange rate data** (EGP/USD, KWD/USD) with `yfinance`, then analyzes:
- Price trends & **30/90-day moving averages**
- **Daily returns**, volatility, and drawdowns
- Rolling correlations between currencies

This project is lightweight and requires only Python packages (no BI tools).

## 🚀 How to run
1. **Create a virtual env** (optional but recommended):
   ```bash
   python3 -m venv .venv && source .venv/bin/activate
   ```
2. **Install deps**:
   ```bash
   pip install -r requirements.txt
   ```
3. **Open in VS Code** → install the **Python** and **Jupyter** extensions.
4. Launch `notebooks/currency_trends.ipynb` and **Run All**.

> If `yfinance` can’t fetch data on your network, you can test with the **mock charts** in `docs/mockups/` and the notebook will gracefully fall back to synthetic data for demo purposes.

## 📈 Screenshots (mockups)
![Prices](docs/mockups/prices.png)
![30D MA](docs/mockups/ma30.png)
![Returns histogram](docs/mockups/returns_hist.png)

## 📊 KPIs & Questions
- How have EGP and KWD moved against USD over the last 1–5 years?
- Are there **trend regimes** detectable via MAs?
- What are the **volatility** levels and **max drawdowns**?
- How correlated are the currencies in rolling windows?

## 🧠 Talking points for interviews
- Collected time-series FX data via **`yfinance`** and analyzed with **pandas**.
- Used **moving averages**, **returns**, **volatility**, **drawdowns**, and **rolling correlations**.
- Visualized results with **matplotlib** (no heavy BI installs).
- Documented a reproducible workflow (requirements, notebook, mock outputs).

## 🧩 Next steps
- Add **ARIMA/Prophet** forecasting comparison.
- Build a **simple alerts** system with n8n (notify when MA crossovers occur).
- Extend to other pairs (EUR/EGP, SAR/EGP, AED/KWD).

**Author:** Your Name • **License:** MIT

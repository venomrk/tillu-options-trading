# 📚 Research Setup — Tillu Options Trading

## Overview

This document covers the research methodology and setup for the Tillu AI options trading system.

## Research Areas

### 1. Market Microstructure
- Order flow analysis
- Bid-ask spread dynamics
- Market maker behavior in Nifty options

### 2. Volatility Modeling
- India VIX analysis and prediction
- Implied vs. realized volatility
- Volatility smile/skew in Nifty options
- Term structure of volatility

### 3. Options Greeks
- Delta/Gamma exposure at key strikes
- Theta decay curves by day-of-week
- Vega sensitivity to VIX changes

### 4. Statistical Edge
- Win rate by day of week (Tue/Wed/Thu vs Mon/Fri)
- Win rate by time of day (10AM–1PM vs others)
- Win rate by VIX regime (<15, 15–18, 18–20, >20)
- Win rate by days to expiry

## Data Sources

| Source | Data Type | Format |
|---|---|---|
| Yahoo Finance (yfinance) | Historical OHLCV | API/CSV |
| NSE India | Live options chain | Web scrape |
| Dhan API | Live quotes, orders | REST API |
| India VIX | Volatility index | NSE/Yahoo |

## Tools & Libraries

- **Python 3.11+** — Core language
- **yfinance** — Market data
- **pandas/numpy** — Data analysis
- **scikit-learn** — ML models
- **matplotlib/seaborn** — Visualization
- **Flask** — API server

## Getting Started

```bash
cd indian-stock-api
pip install -r requirements.txt
pip install -r ml_requirements.txt
python ml_strategy_trainer.py --symbol ^NSEI --period 1y
```

# 🖥️ IDE Prompts — Tillu Options Trading

> Ready-to-use prompts for AI coding assistants (Antigravity, Copilot, Cursor, etc.)

---

## Prompt 1: Build the API Server

```
Build a Flask API server for options trading with these endpoints:

1. GET /stock?symbol=RELIANCE → Returns stock price, change%, volume
2. GET /index?index=NIFTY → Returns Nifty 50 / Bank Nifty data
3. GET /ai/strategy → Returns AI-scored strategy recommendation
4. GET /ai/analyze → Returns detailed market analysis with strategy
5. GET /search?q=QUERY → Search stocks by name

Use yfinance for data. Include CORS support. Return JSON.
Port: 5000
```

---

## Prompt 2: Build AI Strategy Engine

```
Create an AI strategy scoring engine for Nifty options:

Scoring factors (0-100):
- VIX Level (weight 25): <12=100, 12-15=80, 15-18=50, 18-20=30, >20=0
- Day of Week (weight 20): Tue/Wed/Thu=100, Mon=40, Fri=20
- Days to Expiry (weight 20): 2-4=100, 1=60, 5=40, 0=0
- Price Position (weight 20): Near S/R=100, middle=50
- Time of Day (weight 15): 10AM-1PM=100, 1-2:30PM=60, others=20

Output: Score, action (EXCELLENT/GOOD/MARGINAL/POOR), recommended strategy
```

---

## Prompt 3: Build ML Trainer

```
Build a machine learning options strategy trainer:

1. Download 1 year of Nifty data (yfinance, symbol ^NSEI)
2. Calculate indicators: RSI, MACD, Bollinger, ATR, VWAP, OBV
3. Create strategy labels (iron_condor, strangle, bull_put, bear_call, no_trade)
4. Train Random Forest + XGBoost classifiers
5. Generate performance charts (confusion matrix, feature importance)
6. Output: Best 2 strategies with confidence scores

CLI: python ml_strategy_trainer.py --symbol ^NSEI --period 1y
```

---

## Prompt 4: Quick Analysis

```
Build a quick market analyzer that:
1. Fetches current Nifty 50 price
2. Gets VIX level
3. Checks day and time
4. Runs AI scoring
5. Prints recommendation to console

No plots needed. Just clean text output.
CLI: python quick_analyze.py
```

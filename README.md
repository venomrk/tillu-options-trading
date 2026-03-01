# 🤖 Tillu - AI Options Trading Research System

<p align="center">
  <img src="https://img.shields.io/badge/AI-Powered-brightgreen?style=for-the-badge&logo=robot">
  <img src="https://img.shields.io/badge/License-MIT-blue?style=for-the-badge">
  <img src="https://img.shields.io/badge/Python-3.11+-yellow?style=for-the-badge&logo=python">
</p>

## 📋 Overview

Tillu is an AI-powered options trading research system designed for Indian market traders using Dhan broker. It combines AI/ML analysis with options trading strategies to generate optimal trade setups.

## 🎯 Features

- 📊 **Live Market Data** — Real-time Nifty 50, Bank Nifty data fetching
- 🧠 **AI Scoring** — Intelligent market condition analysis (VIX, expiry, timing)
- 📈 **Multiple Strategies** — Short Strangle, Iron Condor, Bull/Bear Spreads
- 🎯 **Auto Recommendation** — Best strategy suggestions based on conditions
- 📝 **Research Prompts** — Ready-to-use prompts for ChatGPT/Claude
- 🔬 **ML Backtesting** — Strategy performance analysis

## 📁 Project Structure

```
tillu-options-trading/
├── agents/
│   └── tillu/
│       ├── research.md              # Research setup
│       ├── strategy-research.md     # Trading strategies
│       ├── nifty-options-dhan.md    # Dhan strategy guide
│       ├── options-prompt.md        # Trading prompts for AI
│       ├── ide-prompt.md            # IDE prompts
│       ├── research-ai-workflow.md  # Full research workflow
│       ├── universal-ai-workflow.md # Universal AI workflow
│       └── antigravity-ai-ml.md     # Antigravity IDE setup
│
└── indian-stock-api/
    ├── app.py                       # Flask API server
    ├── stock_fetcher.py             # Stock data fetcher
    ├── ai_strategy.py               # AI strategy generator
    ├── ml_strategy_trainer.py       # ML training system
    ├── quick_analyze.py             # Quick analysis CLI
    ├── requirements.txt             # API dependencies
    └── ml_requirements.txt          # ML dependencies
```

## 🚀 Quick Start

```bash
cd indian-stock-api
pip install -r requirements.txt
python app.py
```

API starts on `http://localhost:5000`

## 📡 API Endpoints

| Endpoint | Description |
|---|---|
| `/` | API info |
| `/stock?symbol=NAME` | Get stock data |
| `/index?index=NAME` | Get index data |
| `/ai/strategy` | AI strategy recommendation |
| `/ai/analyze` | Detailed AI analysis |
| `/search?q=QUERY` | Search stocks |

## 📊 AI Strategy System

### Scoring Factors (0-100)

| Factor | Weight | Description |
|---|---|---|
| VIX Level | 25 | Lower is better (<15 optimal) |
| Day of Week | 20 | Tue/Wed/Thu best |
| Days to Expiry | 20 | 2-4 days optimal |
| Price Position | 20 | Near support/resistance |
| Time of Day | 15 | 10AM-1PM optimal |

### Action Thresholds

| Score | Action |
|---|---|
| 70+ | ✅ EXCELLENT — Proceed |
| 50-69 | ⚠️ GOOD — Caution |
| 35-49 | ⏸️ MARGINAL — Wait |
| <35 | ❌ POOR — Don't Trade |

## 📊 Supported Markets

| Market | Symbol | Example |
|---|---|---|
| Nifty 50 | `^NSEI` | India |
| Bank Nifty | `^NSEBANK` | India |
| Sensex | `^BSESN` | India |
| Nifty IT | `^CNXIT` | India |
| US Stocks | `AAPL`, `TSLA` | Yahoo |
| Crypto | `BTC-USD`, `ETH-USD` | Yahoo |
| Forex | `EURUSD=X`, `INR=X` | Yahoo |
| Commodities | `GC=F` (Gold) | Yahoo |

## ⚠️ Disclaimer

This is for **educational purposes only**. Options trading involves significant risk. Always do your own research before trading.

## 📄 License

MIT License — Feel free to use and modify!

---

Made with ❤️ for traders

📞 **Support:** rakshith098765@gmail.com | GitHub: [@venomrk](https://github.com/venomrk)

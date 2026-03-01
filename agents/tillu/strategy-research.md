# 📈 Trading Strategies — Research & Documentation

## Strategy Matrix

| # | Strategy | Market View | Risk | Capital |
|---|---|---|---|---|
| 1 | **Iron Condor** | Neutral/Range | Defined | ₹80K–1L |
| 2 | **Short Strangle** | Neutral | Unlimited | ₹50K–70K |
| 3 | **Bull Put Spread** | Bullish | Defined | ₹40K–60K |
| 4 | **Bear Call Spread** | Bearish | Defined | ₹40K–60K |
| 5 | **Short Straddle** | Very Neutral | Unlimited | ₹60K–80K |

---

## Strategy 1: Iron Condor (Primary)

### Logic
Sell OTM call + put spreads. Profit from theta decay if underlying stays within a range.

### Parameters
- **Wings:** ±300 points from ATM
- **Protection:** ±500 points from ATM (buy legs)
- **Width:** 200 points per spread
- **Max Profit:** Net premium received
- **Max Loss:** Width − premium

### Best Conditions
- VIX < 15
- Sideways market
- 2–4 days to expiry
- Tue/Wed/Thu

---

## Strategy 2: Short Strangle

### Logic
Sell OTM call + put without protection. Higher premium but unlimited risk.

### Parameters
- **Sell CE:** ATM + 300
- **Sell PE:** ATM − 300
- **Profit Zone:** 600-point box
- **Max Profit:** Total premium
- **Max Loss:** Unlimited

### Best Conditions
- VIX < 12 (very low volatility)
- Strong support/resistance levels
- Experienced traders only

---

## Strategy 3: Bull Put Spread (Directional)

### Logic
Sell higher-strike put, buy lower-strike put. Bullish bias.

### Best Conditions
- Market near support
- Uptrend confirmed
- Low VIX

---

## Strategy 4: Bear Call Spread (Directional)

### Logic
Sell lower-strike call, buy higher-strike call. Bearish bias.

### Best Conditions
- Market near resistance
- Downtrend confirmed
- Low VIX

---

## Strategy Selection Algorithm

```
IF vix < 15 AND market == "sideways":
    → Iron Condor
ELIF vix < 12 AND market == "very_stable":
    → Short Strangle
ELIF trend == "bullish" AND near_support:
    → Bull Put Spread
ELIF trend == "bearish" AND near_resistance:
    → Bear Call Spread
ELSE:
    → NO TRADE (wait for better conditions)
```

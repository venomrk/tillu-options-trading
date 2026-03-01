# Nifty 50 Options Strategy — For Dhan Strategy Builder

> **Capital:** ₹1,00,000 | **Target:** ₹10–20K/week

---

## Current Nifty 50 Setup (Live Data)

- **Current Price:** ~25,200 (check Dhan for exact)
- **Day Range:** 25,141 – 25,476
- **Change:** -1.25%
- **Expiry:** Weekly (Thursday)
- **Lot Size:** 75

---

## Strategy 1: Iron Condor (RECOMMENDED)

### Why It Works
- Profit from time decay when Nifty stays range-bound
- Low volatility = high probability of profit
- Defined risk maximum

### Setup for Dhan (Current Price ~25,200)

```
BUY  NIFTY 24,800 PE  (OTM Put — Buy)
SELL NIFTY 25,100 PE  (OTM Put — Sell)
SELL NIFTY 25,300 CE  (OTM Call — Sell)
BUY  NIFTY 25,600 CE  (OTM Call — Buy)
```

### Parameters (at 25,200)

| Parameter | Value |
|---|---|
| Strike Width | 300 points each side |
| Premium Expected | ₹4,000–7,000 total |
| Max Loss | ₹15,000–20,000 |
| Profit Target | ₹3,000–5,000 (70% of premium) |
| Stop Loss | Exit if loss > ₹6,000 |

---

## Strategy 2: Short Straddle

### Setup for Dhan (at ~25,200)

```
SELL NIFTY 25,200 CE
SELL NIFTY 25,200 PE
```

| Parameter | Value |
|---|---|
| Premium Expected | ₹4,000–6,000 |
| Max Loss | Unlimited (risky!) |
| Best when | Nifty is very stable, IV is high |

---

## Strategy 3: Bull Put Spread (Directional)

### Setup for Dhan (Bullish view — at ~25,200)

```
BUY  NIFTY 24,800 PE
SELL NIFTY 25,100 PE
```

| Parameter | Value |
|---|---|
| Credit Received | ₹2,500–4,000 |
| Max Loss | ₹20,000 (width − credit) |
| Win if | Nifty stays above 25,100 |

---

## Strategy 4: Bear Call Spread (Bearish)

### Setup for Dhan (Bearish view — at ~25,200)

```
BUY  NIFTY 25,600 CE
SELL NIFTY 25,300 CE
```

---

## Entry Rules Checklist

- [ ] Check Nifty 50 current price
- [ ] Check support/resistance levels
- [ ] Check India VIX (VIX < 15 = safe for Iron Condor)
- [ ] Check upcoming events (FII, RBI, results)
- [ ] Calculate exact premium using Dhan
- [ ] Ensure margin availability (₹80,000–1,00,000)

---

## Exit Rules

### Take Profit
- Close at **70% of premium received**
- Example: If got ₹4,000, exit at ₹1,200 profit (total ₹5,200)

### Stop Loss
- Exit if loss exceeds **₹5,000**
- Or if Nifty breaks either wing significantly

### Before Expiry
- Close positions **1 day before expiry**
- Avoid gamma risk

---

## Risk Management (MUST FOLLOW)

1. Never risk more than **3% per trade** = ₹3,000
2. Use proper position sizing (1 lot max with 1L capital)
3. **Never average losers** — it's a trap!
4. Track everything in journal
5. Start with **paper trading** first

---

## Dhan Strategy Builder Steps (Iron Condor)

1. Open Dhan → Options Trader
2. Click **"Strategy Builder"**
3. Select **"Iron Condor"** or enter legs manually
4. Enter strikes: `24800, 25100, 25300, 25600`
5. Select expiry (weekly)
6. Check premium and margin (~₹90,000)
7. Place order

> **Margin Required:** ₹80,000–1,00,000

---

## Expected Weekly Returns

| Style | Returns | Percentage |
|---|---|---|
| Conservative | ₹2,000–4,000 | 2–4% |
| Moderate | ₹5,000–8,000 | 5–8% |
| Aggressive | ₹10,000+ | Requires perfect conditions |

> **Note:** 10–20K/week is possible but requires experience. Start small.

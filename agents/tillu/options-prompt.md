# Nifty Options Strategy Generator — AI Prompt

> Use this prompt with ChatGPT/Claude whenever you want to execute options trades.

---

## 📋 PROMPT TO SEND

```
I want to execute a Nifty 50 options strategy with the following parameters:

Capital: ₹1,00,000
Broker: Dhan (use their Strategy Builder)
Goal: Weekly income with defined risk

CURRENT MARKET DATA NEEDED:
1. Get current Nifty 50 price (from Dhan or NSE)
2. Get India VIX level
3. Check today's day and time
4. Check days to weekly expiry

STRATEGY: Short Strangle (Box Strategy)

EXECUTION RULES:

1. STRANGLE SETUP (at current Nifty price):
   - Round to nearest 100
   - SELL NIFTY [ATM - 300] PE (300 points below ATM)
   - SELL NIFTY [ATM + 300] CE (300 points above ATM)
   
   Example: If Nifty = 25,200
   - Sell PE: 24,900 (25,200 - 300)
   - Sell CE: 25,500 (25,200 + 300)
   
   Profit Zone: 24,900 - 25,500 (your BOX!)

2. MARKET CONDITIONS CHECK (must meet at least 3 of 5):
   - [ ] Day: Tuesday, Wednesday, or Thursday (not Monday/Friday)
   - [ ] Time: Between 10:15 AM - 2:00 PM
   - [ ] Days to Expiry: 2-4 days
   - [ ] VIX: Below 18
   - [ ] Nifty Position: Near support or resistance

3. ENTRY CONDITIONS:
   - Ensure net PREMIUM is CREDIT (you receive money)
   - If net debit, adjust strikes wider
   - Margin required: ₹50,000-70,000

4. EXIT RULES:
   - Take Profit: Exit when 70% of max profit reached
   - Stop Loss: Exit if loss exceeds ₹5,000
   - Timing: Close 1 day before expiry at latest
```

---

## 📊 CONDITIONS REFERENCE

### ✅ GOOD CONDITIONS (High Win Rate)

| Factor | Good | Bad |
|---|---|---|
| Day | Tue, Wed, Thu | Mon, Fri |
| Time | 10:30 AM – 1:30 PM | 9:15–10 AM, after 2:30 PM |
| VIX | Below 15 | Above 20 |
| Days to Expiry | 2–4 days | 5+ days or 0–1 day |
| Market Trend | Sideways/Chop | Strong trending |

### ⚠️ AVOID TRADING WHEN

1. **Monday** — Weekend gaps can cause volatility
2. **Friday** — Weekend risk, unpredictable
3. **Expiry Day** — High gamma risk
4. **VIX > 20** — High volatility
5. **9:15–10 AM** — Opening volatility settle down
6. **After 2:30 PM** — Closing volatility
7. **FII/RBI Days** — Unpredictable moves
8. **Results Season** — Avoid during heavy results

---

## 🎯 QUICK DECISION TREE

```
Is VIX < 18?
├── YES → Continue
└── NO → ❌ DON'T TRADE

Is Day = Tue/Wed/Thu?
├── YES → Continue
└── NO → ❌ DON'T TRADE

Are Days to Expiry = 2-4?
├── YES → Continue
└── NO → ❌ DON'T TRADE

Is Net Premium = Credit?
├── YES → ✅ PROCEED
└── NO → Adjust strikes → still debit → ❌ DON'T TRADE
```

---

## 💰 MONEY MANAGEMENT

- **Max Risk per Trade:** ₹5,000 (5% of capital)
- **Position Size:** 1 Lot only (with 1L capital)
- **Weekly Target:** ₹2,000–5,000 (2–5%)
- **Monthly Target:** ₹8,000–20,000 (8–20%)

---

## 🚀 ALTERNATIVE: IRON CONDOR (More Protection)

If you want defined max loss:

```
BUY  NIFTY [ATM-500] PE  (protection)
SELL NIFTY [ATM-300] PE
SELL NIFTY [ATM+300] CE
BUY  NIFTY [ATM+500] CE  (protection)
```

- Lower profit potential but **defined max loss**
- Margin: ₹60,000–80,000
- Easier to sleep at night 😴

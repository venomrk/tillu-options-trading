"""
AI Strategy Generator — Tillu Options Trading System
Scores market conditions and recommends optimal options strategies.
"""

from datetime import datetime, timedelta
from stock_fetcher import get_index_data, get_vix


def calculate_vix_score(vix_value):
    """Score VIX level (weight: 25). Lower = better for selling premium."""
    if vix_value is None:
        return 50  # neutral default
    if vix_value < 12:
        return 100
    elif vix_value < 15:
        return 80
    elif vix_value < 18:
        return 50
    elif vix_value < 20:
        return 30
    else:
        return 10


def calculate_day_score():
    """Score day of week (weight: 20). Tue/Wed/Thu best for theta strategies."""
    day = datetime.now().weekday()  # 0=Mon ... 6=Sun
    scores = {
        0: 40,   # Monday — gap risk
        1: 100,  # Tuesday — optimal
        2: 100,  # Wednesday — optimal
        3: 100,  # Thursday — optimal
        4: 20,   # Friday — weekend risk
        5: 0,    # Saturday — market closed
        6: 0,    # Sunday — market closed
    }
    return scores.get(day, 0)


def calculate_expiry_score():
    """Score days to weekly expiry (weight: 20). 2-4 days optimal."""
    now = datetime.now()
    # Weekly expiry is Thursday
    days_ahead = 3 - now.weekday()  # Thursday = 3
    if days_ahead < 0:
        days_ahead += 7
    if days_ahead == 0 and now.hour >= 15:
        days_ahead = 7  # post market on Thursday → next week

    if days_ahead in (2, 3, 4):
        return 100
    elif days_ahead == 1:
        return 60
    elif days_ahead == 5:
        return 40
    elif days_ahead == 0:
        return 10  # expiry day — gamma risk
    else:
        return 30


def calculate_time_score():
    """Score time of day (weight: 15). 10AM-1PM best window."""
    hour = datetime.now().hour
    minute = datetime.now().minute
    time_decimal = hour + minute / 60

    if 10.25 <= time_decimal <= 13.0:
        return 100  # 10:15 AM to 1:00 PM — prime time
    elif 13.0 < time_decimal <= 14.5:
        return 60   # 1:00 PM to 2:30 PM — decent
    elif 9.25 <= time_decimal < 10.25:
        return 30   # 9:15 to 10:15 AM — opening volatility
    elif 14.5 < time_decimal <= 15.5:
        return 20   # 2:30 to 3:30 PM — closing volatility
    else:
        return 0    # market closed


def calculate_price_position_score(current_price):
    """Score price position relative to round levels (weight: 20)."""
    if current_price is None:
        return 50

    # Distance from nearest 100 (support/resistance proxy)
    nearest_100 = round(current_price / 100) * 100
    distance = abs(current_price - nearest_100)
    pct_distance = (distance / current_price) * 100

    if pct_distance < 0.2:
        return 100  # very near a round level (S/R proxy)
    elif pct_distance < 0.5:
        return 70
    elif pct_distance < 1.0:
        return 50
    else:
        return 30


def get_ai_score():
    """Calculate the composite AI score (0-100) for current market conditions."""
    nifty = get_index_data("NIFTY")
    vix_data = get_vix()

    nifty_price = nifty.get("price")
    vix_value = vix_data.get("vix")

    # Individual scores
    vix_score = calculate_vix_score(vix_value)
    day_score = calculate_day_score()
    expiry_score = calculate_expiry_score()
    time_score = calculate_time_score()
    position_score = calculate_price_position_score(nifty_price)

    # Weighted composite
    composite = (
        vix_score * 0.25
        + day_score * 0.20
        + expiry_score * 0.20
        + time_score * 0.15
        + position_score * 0.20
    )

    # Determine action
    if composite >= 70:
        action = "EXCELLENT"
        message = "✅ Conditions are excellent — proceed with strategy"
    elif composite >= 50:
        action = "GOOD"
        message = "⚠️ Conditions are decent — proceed with caution"
    elif composite >= 35:
        action = "MARGINAL"
        message = "⏸️ Conditions are marginal — consider waiting"
    else:
        action = "POOR"
        message = "❌ Conditions are poor — do not trade"

    return {
        "score": round(composite, 1),
        "action": action,
        "message": message,
        "breakdown": {
            "vix": {"score": vix_score, "weight": 25, "value": vix_value, "level": vix_data.get("level")},
            "day_of_week": {"score": day_score, "weight": 20, "day": datetime.now().strftime("%A")},
            "days_to_expiry": {"score": expiry_score, "weight": 20},
            "time_of_day": {"score": time_score, "weight": 15, "time": datetime.now().strftime("%H:%M")},
            "price_position": {"score": position_score, "weight": 20, "nifty_price": nifty_price},
        },
        "nifty": nifty,
        "vix": vix_data,
        "timestamp": datetime.now().isoformat(),
    }


def calculate_strikes(nifty_price, wing_width=300):
    """Calculate option strikes based on current Nifty price."""
    if nifty_price is None:
        return None

    atm = round(nifty_price / 100) * 100  # round to nearest 100

    return {
        "atm": int(atm),
        "sell_pe": int(atm - wing_width),
        "sell_ce": int(atm + wing_width),
        "buy_pe": int(atm - wing_width - 200),  # protection leg
        "buy_ce": int(atm + wing_width + 200),   # protection leg
        "profit_zone": f"{int(atm - wing_width)} – {int(atm + wing_width)}",
    }


def recommend_strategy(score_data):
    """Recommend the best strategy based on AI score and conditions."""
    score = score_data["score"]
    vix = score_data["vix"].get("vix")
    nifty_price = score_data["nifty"].get("price")
    strikes = calculate_strikes(nifty_price)

    strategies = []

    # Strategy selection logic
    if vix is not None and vix < 15 and score >= 60:
        strategies.append({
            "name": "Iron Condor",
            "confidence": "HIGH",
            "reason": "Low VIX + favorable conditions = high probability range-bound play",
            "setup": {
                "buy_pe": f"BUY NIFTY {strikes['buy_pe']} PE",
                "sell_pe": f"SELL NIFTY {strikes['sell_pe']} PE",
                "sell_ce": f"SELL NIFTY {strikes['sell_ce']} CE",
                "buy_ce": f"BUY NIFTY {strikes['buy_ce']} CE",
            } if strikes else None,
            "expected_premium": "₹4,000–7,000",
            "max_loss": "₹15,000–20,000",
            "margin": "₹80,000–1,00,000",
        })

    if vix is not None and vix < 12 and score >= 70:
        strategies.append({
            "name": "Short Strangle",
            "confidence": "MEDIUM",
            "reason": "Very low VIX — theta decay will work fast, but unlimited risk",
            "setup": {
                "sell_pe": f"SELL NIFTY {strikes['sell_pe']} PE",
                "sell_ce": f"SELL NIFTY {strikes['sell_ce']} CE",
            } if strikes else None,
            "expected_premium": "₹4,000–6,000",
            "max_loss": "Unlimited",
            "margin": "₹50,000–70,000",
        })

    if score >= 50:
        strategies.append({
            "name": "Bull Put Spread",
            "confidence": "MEDIUM",
            "reason": "If bullish bias — defined risk directional play",
            "setup": {
                "buy_pe": f"BUY NIFTY {strikes['buy_pe']} PE",
                "sell_pe": f"SELL NIFTY {strikes['sell_pe']} PE",
            } if strikes else None,
            "expected_premium": "₹2,500–4,000",
            "max_loss": "₹20,000",
            "margin": "₹40,000–60,000",
        })

        strategies.append({
            "name": "Bear Call Spread",
            "confidence": "MEDIUM",
            "reason": "If bearish bias — defined risk directional play",
            "setup": {
                "sell_ce": f"SELL NIFTY {strikes['sell_ce']} CE",
                "buy_ce": f"BUY NIFTY {strikes['buy_ce']} CE",
            } if strikes else None,
            "expected_premium": "₹2,500–4,000",
            "max_loss": "₹20,000",
            "margin": "₹40,000–60,000",
        })

    if not strategies:
        strategies.append({
            "name": "NO TRADE",
            "confidence": "N/A",
            "reason": "Market conditions unfavorable — wait for better setup",
            "setup": None,
        })

    return {
        "recommended": strategies[0]["name"],
        "strategies": strategies,
        "strikes": strikes,
    }


def get_full_analysis():
    """Generate a complete AI analysis with score, strategy, and market data."""
    score_data = get_ai_score()
    strategy_data = recommend_strategy(score_data)

    return {
        "ai_score": score_data,
        "strategy": strategy_data,
        "rules": {
            "entry": [
                "Ensure net premium is CREDIT (you receive money)",
                "If net debit, adjust strikes wider",
                "Meet at least 3 of 5 market conditions",
            ],
            "exit": [
                "Take profit at 70% of max premium",
                "Stop loss if loss exceeds ₹5,000",
                "Close 1 day before expiry",
            ],
            "avoid": [
                "Monday (gap risk)",
                "Friday (weekend risk)",
                "Expiry day (gamma risk)",
                "VIX > 20",
                "9:15–10:00 AM (opening volatility)",
                "After 2:30 PM (closing volatility)",
                "FII/RBI announcement days",
            ],
        },
        "money_management": {
            "max_risk_per_trade": "₹5,000 (5% of 1L capital)",
            "position_size": "1 lot (75 qty)",
            "weekly_target": "₹2,000–5,000 (2–5%)",
            "monthly_target": "₹8,000–20,000 (8–20%)",
        },
        "timestamp": datetime.now().isoformat(),
    }

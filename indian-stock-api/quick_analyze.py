"""
Quick Analyze — Tillu Options Trading System
Lightweight CLI for a quick market check without plots.

Usage:
    python quick_analyze.py
"""

from datetime import datetime
from stock_fetcher import get_index_data, get_vix
from ai_strategy import get_ai_score, recommend_strategy, calculate_strikes


def main():
    print("=" * 50)
    print("🤖 TILLU — Quick Market Analysis")
    print(f"📅 {datetime.now().strftime('%A, %d %B %Y — %H:%M IST')}")
    print("=" * 50)

    # Fetch market data
    print("\n📡 Fetching market data...")
    nifty = get_index_data("NIFTY")
    banknifty = get_index_data("BANKNIFTY")
    vix_data = get_vix()

    # Display market data
    print("\n📊 MARKET SNAPSHOT:")
    print(f"   Nifty 50  : {nifty.get('price', 'N/A'):>10}  ({nifty.get('change_pct', 'N/A'):>+.2f}%)")
    print(f"   Bank Nifty: {banknifty.get('price', 'N/A'):>10}  ({banknifty.get('change_pct', 'N/A'):>+.2f}%)")
    print(f"   India VIX : {vix_data.get('vix', 'N/A'):>10}  [{vix_data.get('level', 'N/A')}]")

    # AI scoring
    print("\n🧠 AI SCORING:")
    score_data = get_ai_score()
    bd = score_data["breakdown"]
    print(f"   VIX Score       : {bd['vix']['score']:>3}/100  (VIX = {bd['vix']['value']})")
    print(f"   Day Score       : {bd['day_of_week']['score']:>3}/100  ({bd['day_of_week']['day']})")
    print(f"   Expiry Score    : {bd['days_to_expiry']['score']:>3}/100")
    print(f"   Time Score      : {bd['time_of_day']['score']:>3}/100  ({bd['time_of_day']['time']})")
    print(f"   Price Pos Score : {bd['price_position']['score']:>3}/100")
    print(f"   ─────────────────────────")
    print(f"   COMPOSITE SCORE : {score_data['score']:>5}/100  → {score_data['action']}")
    print(f"   {score_data['message']}")

    # Strategy recommendation
    strategy = recommend_strategy(score_data)
    print(f"\n🎯 RECOMMENDED: {strategy['recommended']}")

    if strategy["strikes"]:
        s = strategy["strikes"]
        print(f"\n📐 STRIKE LEVELS (Nifty ATM = {s['atm']}):")
        print(f"   Sell PE: {s['sell_pe']}    Sell CE: {s['sell_ce']}")
        print(f"   Buy PE: {s['buy_pe']}    Buy CE: {s['buy_ce']}")
        print(f"   Profit Zone: {s['profit_zone']}")

    # Print all strategies
    print(f"\n📋 ALL STRATEGIES:")
    for i, strat in enumerate(strategy["strategies"], 1):
        print(f"   {i}. {strat['name']} [{strat['confidence']}]")
        print(f"      {strat['reason']}")

    print("\n" + "=" * 50)
    print("💡 Tip: Run the Flask API for full JSON output:")
    print("   python app.py  →  http://localhost:5000/ai/strategy")
    print("=" * 50)


if __name__ == "__main__":
    main()

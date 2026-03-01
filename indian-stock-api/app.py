"""
Flask API Server — Tillu Options Trading System
Serves live market data, AI strategy recommendations, and analysis.

Usage:
    python app.py
    Starts on http://localhost:5000
"""

from flask import Flask, request, jsonify
from flask_cors import CORS
from datetime import datetime

from stock_fetcher import get_stock_data, get_index_data, get_historical_data, get_vix, search_stocks
from ai_strategy import get_ai_score, recommend_strategy, get_full_analysis

app = Flask(__name__)
CORS(app)


@app.route("/")
def index():
    """API info endpoint."""
    return jsonify({
        "name": "Tillu — AI Options Trading API",
        "version": "1.0.0",
        "description": "AI-powered options trading research system for Indian markets",
        "endpoints": {
            "/stock?symbol=NAME": "Get stock data (e.g. RELIANCE, TCS, INFY)",
            "/index?index=NAME": "Get index data (NIFTY, BANKNIFTY, SENSEX)",
            "/ai/strategy": "AI strategy recommendation with scoring",
            "/ai/analyze": "Detailed AI analysis with full breakdown",
            "/search?q=QUERY": "Search stocks by name or symbol",
            "/vix": "Current India VIX level",
            "/history?symbol=SYM&period=1mo": "Historical OHLCV data",
        },
        "supported_markets": [
            "Nifty 50 (^NSEI)", "Bank Nifty (^NSEBANK)", "Sensex (^BSESN)",
            "US Stocks (AAPL, TSLA)", "Crypto (BTC-USD)", "Forex (EURUSD=X)",
        ],
        "author": "Tillu Trading System",
        "timestamp": datetime.now().isoformat(),
    })


@app.route("/stock")
def stock():
    """Get stock data."""
    symbol = request.args.get("symbol", "RELIANCE")
    exchange = request.args.get("exchange", "NSE")
    data = get_stock_data(symbol, exchange)
    return jsonify(data)


@app.route("/index")
def index_data():
    """Get index data."""
    index_name = request.args.get("index", "NIFTY")
    data = get_index_data(index_name)
    return jsonify(data)


@app.route("/vix")
def vix():
    """Get India VIX level."""
    data = get_vix()
    return jsonify(data)


@app.route("/history")
def history():
    """Get historical OHLCV data."""
    symbol = request.args.get("symbol", "^NSEI")
    period = request.args.get("period", "1mo")
    interval = request.args.get("interval", "1d")
    data = get_historical_data(symbol, period, interval)
    return jsonify(data)


@app.route("/search")
def search():
    """Search stocks by name or symbol."""
    query = request.args.get("q", "")
    if not query:
        return jsonify({"error": "Please provide a search query: /search?q=RELIANCE"})
    data = search_stocks(query)
    return jsonify(data)


@app.route("/ai/strategy")
def ai_strategy():
    """Get AI strategy recommendation."""
    score_data = get_ai_score()
    strategy = recommend_strategy(score_data)
    return jsonify({
        "score": score_data,
        "strategy": strategy,
    })


@app.route("/ai/analyze")
def ai_analyze():
    """Get detailed AI analysis."""
    analysis = get_full_analysis()
    return jsonify(analysis)


@app.errorhandler(404)
def not_found(e):
    return jsonify({
        "error": "Endpoint not found",
        "available": ["/", "/stock", "/index", "/vix", "/history", "/search", "/ai/strategy", "/ai/analyze"],
    }), 404


@app.errorhandler(500)
def internal_error(e):
    return jsonify({"error": "Internal server error", "details": str(e)}), 500


if __name__ == "__main__":
    print("=" * 50)
    print("🤖 Tillu — AI Options Trading API")
    print("=" * 50)
    print(f"🚀 Starting server on http://localhost:5000")
    print(f"📅 {datetime.now().strftime('%A, %d %B %Y — %H:%M IST')}")
    print("=" * 50)
    app.run(host="0.0.0.0", port=5000, debug=True)

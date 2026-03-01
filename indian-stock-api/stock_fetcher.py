"""
Stock Fetcher — Tillu Options Trading System
Fetches live market data via yfinance for Indian & global markets.
"""

import yfinance as yf
from datetime import datetime, timedelta


# Symbol mappings for Indian indices
INDEX_MAP = {
    "NIFTY": "^NSEI",
    "NIFTY50": "^NSEI",
    "NIFTY 50": "^NSEI",
    "BANKNIFTY": "^NSEBANK",
    "BANK NIFTY": "^NSEBANK",
    "SENSEX": "^BSESN",
    "NIFTYIT": "^CNXIT",
    "NIFTY IT": "^CNXIT",
    "VIX": "^INDIAVIX",
    "INDIA VIX": "^INDIAVIX",
}

# Common Indian stocks exchange suffix
NSE_SUFFIX = ".NS"
BSE_SUFFIX = ".BO"


def get_stock_data(symbol, exchange="NSE"):
    """Fetch stock data for a given symbol."""
    try:
        # Add exchange suffix for Indian stocks if not already present
        ticker_symbol = symbol.upper().strip()
        if not any(ticker_symbol.endswith(s) for s in [".NS", ".BO", "=X", "-USD", "=F"]):
            if "^" not in ticker_symbol:
                suffix = NSE_SUFFIX if exchange.upper() == "NSE" else BSE_SUFFIX
                ticker_symbol = f"{ticker_symbol}{suffix}"

        ticker = yf.Ticker(ticker_symbol)
        info = ticker.info
        hist = ticker.history(period="5d")

        if hist.empty:
            return {"error": f"No data found for {symbol}", "symbol": symbol}

        current_price = hist["Close"].iloc[-1]
        prev_close = hist["Close"].iloc[-2] if len(hist) > 1 else current_price
        change = current_price - prev_close
        change_pct = (change / prev_close) * 100

        return {
            "symbol": symbol.upper(),
            "ticker": ticker_symbol,
            "price": round(float(current_price), 2),
            "change": round(float(change), 2),
            "change_pct": round(float(change_pct), 2),
            "day_high": round(float(hist["High"].iloc[-1]), 2),
            "day_low": round(float(hist["Low"].iloc[-1]), 2),
            "volume": int(hist["Volume"].iloc[-1]),
            "prev_close": round(float(prev_close), 2),
            "name": info.get("longName", info.get("shortName", symbol)),
            "exchange": exchange.upper(),
            "timestamp": datetime.now().isoformat(),
        }
    except Exception as e:
        return {"error": str(e), "symbol": symbol}


def get_index_data(index_name="NIFTY"):
    """Fetch index data (Nifty 50, Bank Nifty, Sensex, etc.)."""
    try:
        index_upper = index_name.upper().strip()
        ticker_symbol = INDEX_MAP.get(index_upper, index_upper)

        # If user passed a raw symbol like ^NSEI, use it directly
        if not ticker_symbol.startswith("^"):
            ticker_symbol = INDEX_MAP.get(index_upper, f"^{index_upper}")

        ticker = yf.Ticker(ticker_symbol)
        hist = ticker.history(period="5d")

        if hist.empty:
            return {"error": f"No data found for {index_name}", "index": index_name}

        current = hist["Close"].iloc[-1]
        prev = hist["Close"].iloc[-2] if len(hist) > 1 else current
        change = current - prev
        change_pct = (change / prev) * 100

        return {
            "index": index_name.upper(),
            "ticker": ticker_symbol,
            "price": round(float(current), 2),
            "change": round(float(change), 2),
            "change_pct": round(float(change_pct), 2),
            "day_high": round(float(hist["High"].iloc[-1]), 2),
            "day_low": round(float(hist["Low"].iloc[-1]), 2),
            "volume": int(hist["Volume"].iloc[-1]),
            "prev_close": round(float(prev), 2),
            "timestamp": datetime.now().isoformat(),
        }
    except Exception as e:
        return {"error": str(e), "index": index_name}


def get_historical_data(symbol="^NSEI", period="1mo", interval="1d"):
    """Fetch historical OHLCV data."""
    try:
        ticker = yf.Ticker(symbol)
        hist = ticker.history(period=period, interval=interval)

        if hist.empty:
            return {"error": f"No historical data for {symbol}"}

        records = []
        for date, row in hist.iterrows():
            records.append({
                "date": date.strftime("%Y-%m-%d"),
                "open": round(float(row["Open"]), 2),
                "high": round(float(row["High"]), 2),
                "low": round(float(row["Low"]), 2),
                "close": round(float(row["Close"]), 2),
                "volume": int(row["Volume"]),
            })

        return {
            "symbol": symbol,
            "period": period,
            "interval": interval,
            "count": len(records),
            "data": records,
        }
    except Exception as e:
        return {"error": str(e), "symbol": symbol}


def get_vix():
    """Fetch India VIX level."""
    try:
        vix = yf.Ticker("^INDIAVIX")
        hist = vix.history(period="5d")
        if hist.empty:
            return {"vix": None, "error": "Could not fetch VIX"}
        current_vix = float(hist["Close"].iloc[-1])
        return {
            "vix": round(current_vix, 2),
            "level": (
                "LOW" if current_vix < 15
                else "MODERATE" if current_vix < 18
                else "HIGH" if current_vix < 20
                else "VERY_HIGH"
            ),
            "timestamp": datetime.now().isoformat(),
        }
    except Exception as e:
        return {"vix": None, "error": str(e)}


def search_stocks(query):
    """Search for stocks by name or partial symbol."""
    popular_stocks = {
        "RELIANCE": "Reliance Industries",
        "TCS": "Tata Consultancy Services",
        "INFY": "Infosys",
        "HDFCBANK": "HDFC Bank",
        "ICICIBANK": "ICICI Bank",
        "HINDUNILVR": "Hindustan Unilever",
        "ITC": "ITC Limited",
        "SBIN": "State Bank of India",
        "BHARTIARTL": "Bharti Airtel",
        "KOTAKBANK": "Kotak Mahindra Bank",
        "LT": "Larsen & Toubro",
        "AXISBANK": "Axis Bank",
        "WIPRO": "Wipro",
        "BAJFINANCE": "Bajaj Finance",
        "MARUTI": "Maruti Suzuki",
        "TATAMOTORS": "Tata Motors",
        "SUNPHARMA": "Sun Pharmaceutical",
        "TITAN": "Titan Company",
        "ONGC": "Oil & Natural Gas Corp",
        "NTPC": "NTPC Limited",
        "TATASTEEL": "Tata Steel",
        "ADANIENT": "Adani Enterprises",
        "ADANIPORTS": "Adani Ports",
        "TECHM": "Tech Mahindra",
        "HCLTECH": "HCL Technologies",
        "ULTRACEMCO": "UltraTech Cement",
        "ASIANPAINT": "Asian Paints",
        "POWERGRID": "Power Grid Corp",
        "JSWSTEEL": "JSW Steel",
        "M&M": "Mahindra & Mahindra",
    }

    query_upper = query.upper().strip()
    results = []
    for symbol, name in popular_stocks.items():
        if query_upper in symbol or query_upper in name.upper():
            results.append({
                "symbol": symbol,
                "name": name,
                "exchange": "NSE",
                "ticker": f"{symbol}.NS",
            })

    return {"query": query, "count": len(results), "results": results}

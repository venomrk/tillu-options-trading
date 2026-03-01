"""
ML Strategy Trainer — Tillu Options Trading System
Downloads historical data, engineers features, trains models,
and identifies the best 2 strategies for current conditions.

Usage:
    python ml_strategy_trainer.py --symbol ^NSEI --period 1y
"""

import argparse
import os
import warnings
from datetime import datetime

import numpy as np
import pandas as pd
import yfinance as yf

warnings.filterwarnings("ignore")

# ---------------------------------------------------------------------------
# 1. DATA DOWNLOAD
# ---------------------------------------------------------------------------

def download_data(symbol="^NSEI", period="1y"):
    """Download historical OHLCV data from Yahoo Finance."""
    print(f"\n📥 Downloading {symbol} data ({period})...")
    ticker = yf.Ticker(symbol)
    df = ticker.history(period=period)
    if df.empty:
        raise ValueError(f"No data returned for {symbol}")
    print(f"   ✅ {len(df)} rows downloaded ({df.index[0].date()} → {df.index[-1].date()})")
    return df


# ---------------------------------------------------------------------------
# 2. FEATURE ENGINEERING  (20+ indicators)
# ---------------------------------------------------------------------------

def add_technical_indicators(df):
    """Add 20+ technical indicators to the dataframe."""
    print("\n🔧 Engineering features (20+ indicators)...")

    # --- Moving Averages ---
    df["SMA_5"] = df["Close"].rolling(5).mean()
    df["SMA_10"] = df["Close"].rolling(10).mean()
    df["SMA_20"] = df["Close"].rolling(20).mean()
    df["SMA_50"] = df["Close"].rolling(50).mean()
    df["EMA_12"] = df["Close"].ewm(span=12, adjust=False).mean()
    df["EMA_26"] = df["Close"].ewm(span=26, adjust=False).mean()

    # --- MACD ---
    df["MACD"] = df["EMA_12"] - df["EMA_26"]
    df["MACD_Signal"] = df["MACD"].ewm(span=9, adjust=False).mean()
    df["MACD_Hist"] = df["MACD"] - df["MACD_Signal"]

    # --- RSI ---
    delta = df["Close"].diff()
    gain = delta.where(delta > 0, 0).rolling(14).mean()
    loss = (-delta.where(delta < 0, 0)).rolling(14).mean()
    rs = gain / loss.replace(0, np.nan)
    df["RSI"] = 100 - (100 / (1 + rs))

    # --- Bollinger Bands ---
    bb_sma = df["Close"].rolling(20).mean()
    bb_std = df["Close"].rolling(20).std()
    df["BB_Upper"] = bb_sma + 2 * bb_std
    df["BB_Lower"] = bb_sma - 2 * bb_std
    df["BB_Width"] = (df["BB_Upper"] - df["BB_Lower"]) / bb_sma
    df["BB_Position"] = (df["Close"] - df["BB_Lower"]) / (df["BB_Upper"] - df["BB_Lower"])

    # --- ATR (Average True Range) ---
    high_low = df["High"] - df["Low"]
    high_close = (df["High"] - df["Close"].shift()).abs()
    low_close = (df["Low"] - df["Close"].shift()).abs()
    true_range = pd.concat([high_low, high_close, low_close], axis=1).max(axis=1)
    df["ATR"] = true_range.rolling(14).mean()
    df["ATR_Pct"] = df["ATR"] / df["Close"] * 100

    # --- Volume indicators ---
    df["Volume_SMA"] = df["Volume"].rolling(20).mean()
    df["Volume_Ratio"] = df["Volume"] / df["Volume_SMA"].replace(0, np.nan)

    # --- OBV (On Balance Volume) ---
    obv = [0]
    for i in range(1, len(df)):
        if df["Close"].iloc[i] > df["Close"].iloc[i - 1]:
            obv.append(obv[-1] + df["Volume"].iloc[i])
        elif df["Close"].iloc[i] < df["Close"].iloc[i - 1]:
            obv.append(obv[-1] - df["Volume"].iloc[i])
        else:
            obv.append(obv[-1])
    df["OBV"] = obv

    # --- Returns & Volatility ---
    df["Return_1d"] = df["Close"].pct_change()
    df["Return_5d"] = df["Close"].pct_change(5)
    df["Volatility_10d"] = df["Return_1d"].rolling(10).std() * np.sqrt(252)
    df["Volatility_20d"] = df["Return_1d"].rolling(20).std() * np.sqrt(252)

    # --- Day of week ---
    df["DayOfWeek"] = df.index.dayofweek

    # --- Price range ---
    df["Range_Pct"] = (df["High"] - df["Low"]) / df["Close"] * 100

    # --- Momentum ---
    df["Momentum_10"] = df["Close"] / df["Close"].shift(10) - 1

    print(f"   ✅ {len([c for c in df.columns if c not in ['Open','High','Low','Close','Volume','Dividends','Stock Splits']])} indicators added")
    return df


# ---------------------------------------------------------------------------
# 3. STRATEGY LABELING
# ---------------------------------------------------------------------------

STRATEGY_CONFIGS = {
    "iron_condor_tight": {"wing": 200, "type": "iron_condor", "label": "Iron Condor (Tight)"},
    "iron_condor_wide": {"wing": 400, "type": "iron_condor", "label": "Iron Condor (Wide)"},
    "iron_condor_std": {"wing": 300, "type": "iron_condor", "label": "Iron Condor (Standard)"},
    "short_strangle_tight": {"wing": 200, "type": "strangle", "label": "Short Strangle (Tight)"},
    "short_strangle_wide": {"wing": 400, "type": "strangle", "label": "Short Strangle (Wide)"},
    "short_strangle_std": {"wing": 300, "type": "strangle", "label": "Short Strangle (Standard)"},
    "bull_put_100": {"width": 100, "type": "bull_put", "label": "Bull Put Spread (100)"},
    "bull_put_200": {"width": 200, "type": "bull_put", "label": "Bull Put Spread (200)"},
    "bull_put_300": {"width": 300, "type": "bull_put", "label": "Bull Put Spread (300)"},
    "bear_call_100": {"width": 100, "type": "bear_call", "label": "Bear Call Spread (100)"},
    "bear_call_200": {"width": 200, "type": "bear_call", "label": "Bear Call Spread (200)"},
    "bear_call_300": {"width": 300, "type": "bear_call", "label": "Bear Call Spread (300)"},
    "short_straddle": {"type": "straddle", "label": "Short Straddle"},
    "no_trade": {"type": "no_trade", "label": "No Trade"},
}


def simulate_strategy_returns(df, config, lookahead=5):
    """
    Simulate strategy performance: check if price stayed within the
    profit zone over the next `lookahead` days.
    Returns a Series of 1 (win) / 0 (loss).
    """
    stype = config["type"]
    results = pd.Series(0, index=df.index)

    for i in range(len(df) - lookahead):
        price = df["Close"].iloc[i]
        future_prices = df["Close"].iloc[i + 1 : i + 1 + lookahead]
        future_high = df["High"].iloc[i + 1 : i + 1 + lookahead].max()
        future_low = df["Low"].iloc[i + 1 : i + 1 + lookahead].min()

        if stype in ("iron_condor", "strangle"):
            wing = config.get("wing", 300)
            upper = price + wing
            lower = price - wing
            if future_high <= upper and future_low >= lower:
                results.iloc[i] = 1

        elif stype == "bull_put":
            width = config.get("width", 200)
            breakeven = price - width
            if future_low >= breakeven:
                results.iloc[i] = 1

        elif stype == "bear_call":
            width = config.get("width", 200)
            breakeven = price + width
            if future_high <= breakeven:
                results.iloc[i] = 1

        elif stype == "straddle":
            move = abs(future_high - price) if (future_high - price) > (price - future_low) else abs(price - future_low)
            if move / price < 0.015:  # <1.5% move
                results.iloc[i] = 1

        elif stype == "no_trade":
            results.iloc[i] = 0  # never "wins"

    return results


# ---------------------------------------------------------------------------
# 4. MODEL TRAINING
# ---------------------------------------------------------------------------

def train_models(df):
    """Train Random Forest and XGBoost classifiers on strategy labels."""
    try:
        from sklearn.ensemble import RandomForestClassifier
        from sklearn.model_selection import cross_val_score
    except ImportError:
        print("   ⚠️ scikit-learn not installed. Skipping model training.")
        return None

    try:
        from xgboost import XGBClassifier
        has_xgb = True
    except ImportError:
        has_xgb = False
        print("   ⚠️ xgboost not installed. Using Random Forest only.")

    feature_cols = [
        "SMA_5", "SMA_10", "SMA_20", "EMA_12", "EMA_26",
        "MACD", "MACD_Signal", "MACD_Hist",
        "RSI", "BB_Width", "BB_Position",
        "ATR", "ATR_Pct", "Volume_Ratio",
        "Return_1d", "Return_5d",
        "Volatility_10d", "Volatility_20d",
        "DayOfWeek", "Range_Pct", "Momentum_10",
    ]

    # Pick best strategy for each row as label
    print("\n🧪 Simulating 14 strategy variations...")
    strategy_wins = {}
    for name, config in STRATEGY_CONFIGS.items():
        if config["type"] == "no_trade":
            continue
        wins = simulate_strategy_returns(df, config)
        strategy_wins[name] = wins
        win_rate = wins.mean() * 100
        print(f"   {config['label']:30s} → Win Rate: {win_rate:.1f}%")

    # Label each row with the best strategy
    wins_df = pd.DataFrame(strategy_wins)
    df["best_strategy"] = wins_df.idxmax(axis=1).fillna("no_trade")

    # Prepare training data
    train_df = df.dropna(subset=feature_cols).copy()
    X = train_df[feature_cols]
    y = train_df["best_strategy"]

    if len(X) < 50:
        print("   ⚠️ Not enough data for training")
        return None

    print(f"\n🤖 Training models on {len(X)} samples...")

    results = {}

    # Random Forest
    rf = RandomForestClassifier(n_estimators=100, random_state=42, n_jobs=-1)
    rf_scores = cross_val_score(rf, X, y, cv=5, scoring="accuracy")
    rf.fit(X, y)
    results["RandomForest"] = {
        "model": rf,
        "accuracy": rf_scores.mean(),
        "std": rf_scores.std(),
    }
    print(f"   Random Forest    → Accuracy: {rf_scores.mean():.3f} ± {rf_scores.std():.3f}")

    # XGBoost
    if has_xgb:
        xgb = XGBClassifier(
            n_estimators=100, max_depth=6, learning_rate=0.1,
            random_state=42, use_label_encoder=False, eval_metric="mlogloss",
        )
        xgb_scores = cross_val_score(xgb, X, y, cv=5, scoring="accuracy")
        xgb.fit(X, y)
        results["XGBoost"] = {
            "model": xgb,
            "accuracy": xgb_scores.mean(),
            "std": xgb_scores.std(),
        }
        print(f"   XGBoost          → Accuracy: {xgb_scores.mean():.3f} ± {xgb_scores.std():.3f}")

    # Feature importance from best model
    best_name = max(results, key=lambda k: results[k]["accuracy"])
    best_model = results[best_name]["model"]
    importances = best_model.feature_importances_
    feat_imp = sorted(zip(feature_cols, importances), key=lambda x: x[1], reverse=True)

    print(f"\n📊 Top 10 Features ({best_name}):")
    for feat, imp in feat_imp[:10]:
        bar = "█" * int(imp * 100)
        print(f"   {feat:20s} {imp:.4f}  {bar}")

    return {
        "models": results,
        "best_model_name": best_name,
        "feature_importance": feat_imp,
        "feature_cols": feature_cols,
        "strategy_wins": {k: v.mean() for k, v in strategy_wins.items()},
    }


# ---------------------------------------------------------------------------
# 5. VISUALIZATION
# ---------------------------------------------------------------------------

def generate_plots(df, training_results, output_dir="results"):
    """Generate strategy performance charts."""
    try:
        import matplotlib
        matplotlib.use("Agg")
        import matplotlib.pyplot as plt
        import seaborn as sns
    except ImportError:
        print("   ⚠️ matplotlib/seaborn not installed. Skipping plots.")
        return

    os.makedirs(output_dir, exist_ok=True)
    sns.set_theme(style="darkgrid")

    # 1. Strategy win rates
    if training_results and "strategy_wins" in training_results:
        wins = training_results["strategy_wins"]
        names = [STRATEGY_CONFIGS[k]["label"] for k in wins.keys()]
        rates = [v * 100 for v in wins.values()]

        fig, ax = plt.subplots(figsize=(12, 6))
        colors = ["#2ecc71" if r >= 60 else "#f39c12" if r >= 40 else "#e74c3c" for r in rates]
        bars = ax.barh(names, rates, color=colors)
        ax.set_xlabel("Win Rate (%)")
        ax.set_title("Strategy Win Rates (Backtest)")
        ax.axvline(x=50, color="white", linestyle="--", alpha=0.5)
        for bar, rate in zip(bars, rates):
            ax.text(bar.get_width() + 0.5, bar.get_y() + bar.get_height() / 2,
                    f"{rate:.1f}%", va="center", fontsize=9)
        plt.tight_layout()
        plt.savefig(os.path.join(output_dir, "strategy_win_rates.png"), dpi=150)
        plt.close()
        print(f"   📊 Saved strategy_win_rates.png")

    # 2. Feature importance
    if training_results and "feature_importance" in training_results:
        feat_imp = training_results["feature_importance"][:15]
        feats, imps = zip(*feat_imp)

        fig, ax = plt.subplots(figsize=(10, 6))
        ax.barh(list(reversed(feats)), list(reversed(imps)), color="#3498db")
        ax.set_xlabel("Importance")
        ax.set_title(f"Feature Importance ({training_results['best_model_name']})")
        plt.tight_layout()
        plt.savefig(os.path.join(output_dir, "feature_importance.png"), dpi=150)
        plt.close()
        print(f"   📊 Saved feature_importance.png")

    # 3. Price + indicators
    fig, axes = plt.subplots(3, 1, figsize=(14, 10), sharex=True)

    axes[0].plot(df.index, df["Close"], label="Close", color="#2ecc71")
    if "SMA_20" in df.columns:
        axes[0].plot(df.index, df["SMA_20"], label="SMA 20", color="#f39c12", alpha=0.7)
    if "SMA_50" in df.columns:
        axes[0].plot(df.index, df["SMA_50"], label="SMA 50", color="#e74c3c", alpha=0.7)
    if "BB_Upper" in df.columns:
        axes[0].fill_between(df.index, df["BB_Lower"], df["BB_Upper"], alpha=0.1, color="#3498db")
    axes[0].legend()
    axes[0].set_title("Price & Moving Averages")

    if "RSI" in df.columns:
        axes[1].plot(df.index, df["RSI"], color="#9b59b6")
        axes[1].axhline(70, color="red", linestyle="--", alpha=0.5)
        axes[1].axhline(30, color="green", linestyle="--", alpha=0.5)
        axes[1].set_title("RSI")
        axes[1].set_ylim(0, 100)

    if "MACD" in df.columns:
        axes[2].plot(df.index, df["MACD"], label="MACD", color="#3498db")
        axes[2].plot(df.index, df["MACD_Signal"], label="Signal", color="#e74c3c")
        axes[2].bar(df.index, df["MACD_Hist"], alpha=0.3, color="#2ecc71")
        axes[2].legend()
        axes[2].set_title("MACD")

    plt.tight_layout()
    plt.savefig(os.path.join(output_dir, "price_indicators.png"), dpi=150)
    plt.close()
    print(f"   📊 Saved price_indicators.png")


# ---------------------------------------------------------------------------
# 6. BEST STRATEGY SELECTION
# ---------------------------------------------------------------------------

def select_best_strategies(training_results, top_n=2):
    """Pick the top N strategies by win rate."""
    if not training_results or "strategy_wins" not in training_results:
        return []

    wins = training_results["strategy_wins"]
    sorted_strategies = sorted(wins.items(), key=lambda x: x[1], reverse=True)

    best = []
    for name, win_rate in sorted_strategies[:top_n]:
        config = STRATEGY_CONFIGS[name]
        best.append({
            "key": name,
            "name": config["label"],
            "type": config["type"],
            "win_rate": round(win_rate * 100, 1),
        })

    return best


# ---------------------------------------------------------------------------
# MAIN
# ---------------------------------------------------------------------------

def main():
    parser = argparse.ArgumentParser(description="Tillu ML Strategy Trainer")
    parser.add_argument("--symbol", default="^NSEI", help="Ticker symbol (default: ^NSEI)")
    parser.add_argument("--period", default="1y", help="Data period (default: 1y)")
    parser.add_argument("--output", default="results", help="Output directory")
    args = parser.parse_args()

    print("=" * 60)
    print("🤖 TILLU ML STRATEGY TRAINER")
    print("=" * 60)

    # Step 1: Download data
    df = download_data(args.symbol, args.period)

    # Step 2: Feature engineering
    df = add_technical_indicators(df)

    # Step 3: Train models
    training_results = train_models(df)

    # Step 4: Generate plots
    print(f"\n📈 Generating visualizations → {args.output}/")
    generate_plots(df, training_results, args.output)

    # Step 5: Best strategies
    best = select_best_strategies(training_results)
    print("\n" + "=" * 60)
    print("🏆 TOP 2 STRATEGIES:")
    print("=" * 60)
    for i, s in enumerate(best, 1):
        print(f"   #{i} {s['name']} — Win Rate: {s['win_rate']}%")

    # Step 6: Save summary
    os.makedirs(args.output, exist_ok=True)
    summary_path = os.path.join(args.output, "ml_summary.txt")
    with open(summary_path, "w") as f:
        f.write(f"Tillu ML Strategy Trainer — {datetime.now().isoformat()}\n")
        f.write(f"Symbol: {args.symbol} | Period: {args.period}\n")
        f.write(f"Data points: {len(df)}\n\n")
        f.write("Top Strategies:\n")
        for i, s in enumerate(best, 1):
            f.write(f"  #{i} {s['name']} — Win Rate: {s['win_rate']}%\n")
        if training_results:
            f.write(f"\nBest Model: {training_results['best_model_name']}\n")
            f.write(f"Accuracy: {training_results['models'][training_results['best_model_name']]['accuracy']:.3f}\n")
    print(f"\n📄 Summary saved to {summary_path}")

    print("\n✅ Done!")
    return best


if __name__ == "__main__":
    main()

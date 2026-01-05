import pandas as pd

def add_indicators(candles):
    df = pd.DataFrame([{
        "open": c.open,
        "high": c.high,
        "low": c.low,
        "close": c.close,
        "volume": c.volume
    } for c in candles])

    # Momentum
    df["ema_fast"] = df["close"].ewm(span=12).mean()
    df["ema_slow"] = df["close"].ewm(span=26).mean()

    # Regime filter
    df["ema_200"] = df["close"].ewm(span=200).mean()
    df["trend"] = df["close"] > df["ema_200"]

    # Volatility
    df["atr"] = (
        (df["high"] - df["low"])
        .rolling(14)
        .mean()
    )

    return df.dropna()

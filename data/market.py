from core.types import Candle
from datetime import datetime
from data.indicators import add_indicators

def normalize_binance_klines(klines):
    candles = []
    for k in klines:
        candles.append(
            Candle(
                timestamp=datetime.fromtimestamp(k[0] / 1000),
                open=float(k[1]),
                high=float(k[2]),
                low=float(k[3]),
                close=float(k[4]),
                volume=float(k[5])
            )
        )
    return candles

def prepare_market_data(candles):
    df = add_indicators(candles)
    return df.dropna()

from strategies.base import Strategy

class MomentumStrategy(Strategy):

    def generate_signal(self, symbol, data):
        row = data.iloc[-1]

        if not row["trend"]:
            return None

        if row["ema_fast"] > row["ema_slow"]:
            return {
                "side": "BUY",
                "entry": row["close"],
                "stop": row["close"] - row["atr"]
            }

        return None

def should_exit(self, position, data):
    row = data.iloc[-1]

    trailing_stop = row["close"] - row["atr"]

    if row["close"] < trailing_stop:
        return True

    return False

from exchange.base import Exchange

class BinanceExchange(Exchange):

    def __init__(self, client):
        self.client = client

    def get_klines(self, symbol, interval, limit=500):
        return self.client.get_klines(
            symbol=symbol,
            interval=interval,
            limit=limit
        )

    def get_balance(self, asset):
        balances = self.client.get_account()["balances"]
        for b in balances:
            if b["asset"] == asset:
                return float(b["free"])
        return 0.0

    def place_order(self, symbol, side, quantity, order_type="MARKET"):
        return self.client.create_order(
            symbol=symbol,
            side=side,
            type=order_type,
            quantity=quantity
        )

    def get_open_positions(self):
        return self.client.get_account()["balances"]

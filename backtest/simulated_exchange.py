from exchange.base import Exchange
from collections import defaultdict

class SimulatedExchange(Exchange):

    def __init__(self, initial_balance, fee_rate=0.001):
        self.cash = initial_balance
        self.fee_rate = fee_rate
        self.positions = defaultdict(float)
        self.trade_log = []

    def get_balance(self, asset):
        if asset == "USDT":
            return self.cash
        return self.positions[asset]

    def place_order(self, symbol, side, quantity, price, timestamp):
        base = symbol.replace("USDT", "")
        cost = quantity * price
        fee = cost * self.fee_rate

        if side == "BUY":
            if self.cash >= cost + fee:
                self.cash -= (cost + fee)
                self.positions[base] += quantity
        else:
            if self.positions[base] >= quantity:
                self.cash += (cost - fee)
                self.positions[base] -= quantity

        self.trade_log.append(
            Trade(symbol, side, price, quantity, timestamp)
        )

    def get_open_positions(self):
        return dict(self.positions)

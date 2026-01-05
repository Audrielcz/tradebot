class RiskManager:

    def __init__(self, max_risk_per_trade=0.01):
        self.max_risk = max_risk_per_trade

    def position_size(self, balance, entry_price, stop_price):
        risk_amount = balance * self.max_risk
        stop_distance = abs(entry_price - stop_price)
        return risk_amount / stop_distance

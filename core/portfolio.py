class Portfolio:

    def __init__(self, initial_cash):
        self.initial_cash = initial_cash
        self.equity_curve = []
        self.drawdowns = []

    def update(self, timestamp, cash, positions_value):
        total_equity = cash + positions_value
        self.equity_curve.append((timestamp, total_equity))

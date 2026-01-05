class TradingEngine:

    def __init__(self, exchange, strategy, risk_manager):
        self.exchange = exchange
        self.strategy = strategy
        self.risk = risk_manager

    def run(self, symbols, interval):
        for symbol in symbols:
            data = self.exchange.get_klines(symbol, interval)
            signal = self.strategy.generate_signal(symbol, data)

            if signal == "BUY":
                # calculate size, place order
                pass

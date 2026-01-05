class BacktestSimulator:

    def __init__(self, exchange, strategy, risk_manager, data):
        self.exchange = exchange
        self.strategy = strategy
        self.risk = risk_manager
        self.data = data  # dict[symbol] -> candles
        self.portfolio = Portfolio(exchange.cash)

    def run(self):
        for i in range(len(next(iter(self.data.values())))):

            for symbol, candles in self.data.items():
                candle = candles[i]
                signal = self.strategy.generate_signal(symbol, candles[:i+1])

                if signal == "BUY":
                    entry = candle.close
                    stop = candle.low
                    size = self.risk.position_size(
                        self.exchange.cash,
                        entry,
                        stop
                    )

                    self.exchange.place_order(
                        symbol,
                        "BUY",
                        size,
                        entry,
                        candle.timestamp
                    )

                elif self.strategy.should_exit(symbol, candles[:i+1]):
                    qty = self.exchange.positions[symbol.replace("USDT","")]
                    self.exchange.place_order(
                        symbol,
                        "SELL",
                        qty,
                        candle.close,
                        candle.timestamp
                    )

            # portfolio update
            positions_value = sum(
                self.exchange.positions[s.replace("USDT","")] * self.data[s][i].close
                for s in self.data
            )

            self.portfolio.update(
                candle.timestamp,
                self.exchange.cash,
                positions_value
            )

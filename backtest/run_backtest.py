from backtest.simulator import BacktestSimulator
from backtest.simulated_exchange import SimulatedExchange
from strategies.momentum import MomentumStrategy
from core.risk import RiskManager
from backtest.metrics import sharpe_ratio, max_drawdown

# load historical data
historical_data = load_data()  # we'll define this in C

exchange = SimulatedExchange(initial_balance=1000)
strategy = MomentumStrategy()
risk = RiskManager()

simulator = BacktestSimulator(
    exchange=exchange,
    strategy=strategy,
    risk_manager=risk,
    data=historical_data
)

simulator.run()

print("Sharpe:", sharpe_ratio(simulator.portfolio.equity_curve))
print("Max DD:", max_drawdown(simulator.portfolio.equity_curve))


raw_klines = load_from_csv("BTCUSDT.csv")
candles = normalize_binance_klines(raw_klines)
market_data = prepare_market_data(candles)

historical_data = {
    "BTCUSDT": market_data
}

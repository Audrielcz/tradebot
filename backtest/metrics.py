import numpy as np

def sharpe_ratio(equity_curve, risk_free_rate=0):
    returns = np.diff([v for _, v in equity_curve])
    return np.mean(returns) / np.std(returns)


def max_drawdown(equity_curve):
    values = [v for _, v in equity_curve]
    peak = values[0]
    max_dd = 0

    for v in values:
        peak = max(peak, v)
        dd = (peak - v) / peak
        max_dd = max(max_dd, dd)

    return max_dd

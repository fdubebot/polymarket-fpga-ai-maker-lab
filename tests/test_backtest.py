from hybrid_mm_lab.backtest.engine import BacktestEngine


def test_backtest_runs_and_produces_metrics():
    r = BacktestEngine(seed=42).run(steps=200)
    assert r.steps == 200
    assert r.fills >= 0
    assert -1000 < r.pnl < 1000

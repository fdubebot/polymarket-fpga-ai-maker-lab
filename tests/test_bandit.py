from hybrid_mm_lab.ai.bandit_router import QuoteBandit


def test_bandit_updates_stats():
    b = QuoteBandit()
    a = b.select(inventory=0.0, volatility=0.1)
    b.update(a, reward=0.5)
    assert sum(s.pulls for s in b.stats.values()) == 1

from __future__ import annotations

from dataclasses import dataclass
import random

from hybrid_mm_lab.ai.bandit_router import QuoteBandit
from hybrid_mm_lab.strategy.market_maker import InventoryAwareMaker, MakerState


@dataclass
class BacktestResult:
    steps: int
    fills: int
    pnl: float
    inventory: float
    avg_edge_bps: float


class SyntheticBinaryMarket:
    def __init__(self, seed: int = 0):
        self.rng = random.Random(seed)
        self.p = 0.5

    def step(self) -> tuple[float, float, float]:
        drift = self.rng.uniform(-0.008, 0.008)
        shock = self.rng.gauss(0.0, 0.01)
        self.p = max(0.02, min(0.98, self.p + drift + shock))
        vol = abs(shock) * 100
        return self.p, vol, drift


class BacktestEngine:
    def __init__(self, seed: int = 0):
        self.market = SyntheticBinaryMarket(seed=seed)
        self.bandit = QuoteBandit()
        self.maker = InventoryAwareMaker()
        self.state = MakerState()

    def run(self, steps: int = 1000) -> BacktestResult:
        fills = 0
        edge_accum = 0.0
        for _ in range(steps):
            fair, vol, _ = self.market.step()
            skew = self.bandit.select(self.state.inventory, vol)
            q = self.maker.quote(fair, skew, self.state)

            # Simple fill model based on quote aggressiveness.
            buy_prob = max(0.01, min(0.6, (fair - q.bid) * 8))
            sell_prob = max(0.01, min(0.6, (q.ask - fair) * 8))

            if self.market.rng.random() < buy_prob:
                self.maker.apply_fill(self.state, "buy", q.bid)
                reward = fair - q.bid
                self.bandit.update(q.skew_bps, reward)
                fills += 1
                edge_accum += reward / max(fair, 1e-6) * 10_000

            if self.market.rng.random() < sell_prob:
                self.maker.apply_fill(self.state, "sell", q.ask)
                reward = q.ask - fair
                self.bandit.update(q.skew_bps, reward)
                fills += 1
                edge_accum += reward / max(fair, 1e-6) * 10_000

        mark = self.market.p * self.state.inventory
        pnl = self.state.cash + mark
        return BacktestResult(
            steps=steps,
            fills=fills,
            pnl=pnl,
            inventory=self.state.inventory,
            avg_edge_bps=(edge_accum / fills if fills else 0.0),
        )

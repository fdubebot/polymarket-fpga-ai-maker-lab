from __future__ import annotations

from dataclasses import dataclass, field
from math import sqrt, log
from typing import Dict, List


@dataclass
class ArmStats:
    pulls: int = 0
    reward_sum: float = 0.0


@dataclass
class QuoteBandit:
    """UCB1 bandit over discrete quote skews (in bps)."""

    arms_bps: List[float] = field(default_factory=lambda: [-6.0, -3.0, 0.0, 3.0, 6.0])
    stats: Dict[float, ArmStats] = field(init=False)
    t: int = 0

    def __post_init__(self) -> None:
        self.stats = {a: ArmStats() for a in self.arms_bps}

    def select(self, inventory: float, volatility: float) -> float:
        self.t += 1
        for arm in self.arms_bps:
            if self.stats[arm].pulls == 0:
                return self._context_adjust(arm, inventory, volatility)

        best_arm = max(self.arms_bps, key=lambda a: self._ucb(a))
        return self._context_adjust(best_arm, inventory, volatility)

    def update(self, chosen_bps: float, reward: float) -> None:
        base = min(self.arms_bps, key=lambda a: abs(a - chosen_bps))
        s = self.stats[base]
        s.pulls += 1
        s.reward_sum += reward

    def _ucb(self, arm: float) -> float:
        s = self.stats[arm]
        mean = s.reward_sum / s.pulls
        bonus = sqrt(2.0 * log(max(self.t, 1)) / s.pulls)
        return mean + bonus

    @staticmethod
    def _context_adjust(arm: float, inventory: float, volatility: float) -> float:
        inv_push = -inventory * 2.0
        vol_push = 1.5 * min(volatility, 5.0)
        return arm + inv_push + vol_push

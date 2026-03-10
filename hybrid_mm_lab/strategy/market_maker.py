from __future__ import annotations

from dataclasses import dataclass


@dataclass
class Quote:
    bid: float
    ask: float
    skew_bps: float


@dataclass
class MakerState:
    inventory: float = 0.0
    cash: float = 0.0


class InventoryAwareMaker:
    def __init__(self, base_spread_bps: float = 20.0, max_inventory: float = 25.0):
        self.base_spread_bps = base_spread_bps
        self.max_inventory = max_inventory

    def quote(self, fair: float, skew_bps: float, state: MakerState) -> Quote:
        inv_penalty = (state.inventory / self.max_inventory) * 8.0
        spread = self.base_spread_bps + abs(inv_penalty)
        mid = fair * (1.0 + (skew_bps + inv_penalty) / 10_000.0)
        half = fair * spread / 20_000.0
        bid = max(0.01, min(0.99, mid - half))
        ask = max(0.01, min(0.99, mid + half))
        return Quote(bid=bid, ask=max(ask, bid + 0.001), skew_bps=skew_bps)

    def apply_fill(self, state: MakerState, side: str, price: float, qty: float = 1.0) -> None:
        if side == "buy":
            state.inventory += qty
            state.cash -= price * qty
        elif side == "sell":
            state.inventory -= qty
            state.cash += price * qty
        else:
            raise ValueError(f"unknown side: {side}")

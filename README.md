# polymarket-fpga-ai-maker-lab

A research-grade prototype for **AI-assisted market making** on event markets, combining:

- **Python** simulation + strategy orchestration
- **SystemVerilog** fair-price core (Verilator-ready)
- **Networking** feed replay over UDP
- **Trading/Polymarket-style** order book + inventory-aware quoting

## Why this exists

Event markets are noisy and regime-shifting. This project explores a hybrid architecture:

1. Fast deterministic signal path in hardware logic (SV module).
2. Adaptive policy layer in software (contextual bandit).
3. End-to-end backtesting harness to compare execution outcomes.

## Quickstart

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -e .[dev]
pytest -q
python -m hybrid_mm_lab.cli run --steps 1500 --seed 7
```

## Repository layout

- `PLAN.md` – execution plan for this iteration
- `hybrid_mm_lab/fpga/sv/fair_price_core.sv` – hardware fair-price module
- `hybrid_mm_lab/fpga/verilator_harness.py` – optional Verilator bridge
- `hybrid_mm_lab/ai/bandit_router.py` – adaptive quote skew selector
- `hybrid_mm_lab/backtest/engine.py` – simulation loop + metrics
- `hybrid_mm_lab/network/udp_replay.py` – UDP snapshot/delta replay
- `hybrid_mm_lab/strategy/market_maker.py` – inventory + spread logic

## Status

Prototype complete with tests; ready for extension toward live adapters and richer microstructure modeling.

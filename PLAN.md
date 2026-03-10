# Daily Build Plan

## Project
Hybrid FPGA + AI market-making lab for Polymarket-style binary/event order books.

## Goals
1. Build an end-to-end simulation platform with realistic market state evolution.
2. Add a hardware-oriented fair price module in SystemVerilog.
3. Integrate adaptive AI policy for quote skew/edge selection.
4. Include networking component to emulate feed transport.
5. Validate with tests and executable CLI workflow.

## Deliverables
- Python package with modular architecture
- SystemVerilog module + Verilator harness
- Backtest engine + metrics
- Unit tests for policy, strategy, and backtest invariants
- Documentation and reproducible run command

## Risks / follow-ups
- Verilator may be absent on host; harness should degrade gracefully.
- Current market simulator is synthetic; next step is historical/replay integration.
- Policy is contextual bandit, not deep RL yet.

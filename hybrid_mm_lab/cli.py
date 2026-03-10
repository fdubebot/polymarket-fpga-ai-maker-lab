from __future__ import annotations

import argparse

from hybrid_mm_lab.backtest.engine import BacktestEngine


def main() -> None:
    p = argparse.ArgumentParser(description="Hybrid MM lab CLI")
    sub = p.add_subparsers(dest="cmd", required=True)

    run = sub.add_parser("run", help="run synthetic backtest")
    run.add_argument("--steps", type=int, default=1000)
    run.add_argument("--seed", type=int, default=0)

    args = p.parse_args()

    if args.cmd == "run":
        res = BacktestEngine(seed=args.seed).run(steps=args.steps)
        print(
            f"steps={res.steps} fills={res.fills} pnl={res.pnl:.4f} "
            f"inventory={res.inventory:.2f} avg_edge_bps={res.avg_edge_bps:.2f}"
        )


if __name__ == "__main__":
    main()

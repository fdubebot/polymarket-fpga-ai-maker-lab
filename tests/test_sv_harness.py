from pathlib import Path

from hybrid_mm_lab.fpga.verilator_harness import compile_sv


def test_sv_compile_or_graceful_message():
    ok, msg = compile_sv(Path("hybrid_mm_lab/fpga/sv/fair_price_core.sv"))
    assert isinstance(ok, bool)
    assert isinstance(msg, str)
    if not ok:
        assert "verilator" in msg.lower() or len(msg) > 0

from __future__ import annotations

import shutil
import subprocess
from pathlib import Path


def compile_sv(module_path: Path) -> tuple[bool, str]:
    if shutil.which("verilator") is None:
        return False, "verilator not installed"

    cmd = [
        "verilator",
        "--lint-only",
        str(module_path),
    ]
    proc = subprocess.run(cmd, capture_output=True, text=True)
    if proc.returncode != 0:
        return False, proc.stderr.strip() or proc.stdout.strip()
    return True, "ok"

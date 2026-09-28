#!/usr/bin/env python3
"""Registered W1 run: the gate harness on seeds 1-5, then the pre-registered analysis (PREREG_W1.md)."""

from __future__ import annotations

import os
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))


def main():
    out = sys.argv[sys.argv.index("--out") + 1] if "--out" in sys.argv else os.path.join(HERE, "artifacts", "w1_registered")
    os.makedirs(out, exist_ok=True)
    py = [sys.executable, "-I", "-B"]
    with open(os.path.join(out, "gate.log"), "w") as log:
        subprocess.run(py + [os.path.join(HERE, "gate_w1.py"), "--seeds", "1", "2", "3", "4", "5", "--workers", "8",
                             "--out", os.path.join(out, "result.json")], check=True, stdout=log, stderr=subprocess.STDOUT)
    subprocess.run(py + [os.path.join(HERE, "analyze_w1.py"), "--result", os.path.join(out, "result.json"),
                         "--out", os.path.join(out, "analysis.json")], check=True)


if __name__ == "__main__":
    main()

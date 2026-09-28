#!/usr/bin/env python3
"""Registered v0.7 two-system run: the harness on seeds 1-5 (all arms), then the pre-registered analysis (PREREG_2S.md)."""

from __future__ import annotations

import os
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))


def main():
    out = sys.argv[sys.argv.index("--out") + 1] if "--out" in sys.argv else os.path.join(HERE, "artifacts", "v07_registered")
    os.makedirs(out, exist_ok=True)
    py = [sys.executable, "-I", "-B"]
    with open(os.path.join(out, "gate.log"), "w") as log:
        subprocess.run(py + [os.path.join(HERE, "gate_2s.py"), "--seeds", "1", "2", "3", "4", "5", "--workers", "8",
                             "--out", os.path.join(out, "result.json")], check=True, stdout=log, stderr=subprocess.STDOUT)
    subprocess.run(py + [os.path.join(HERE, "analyze_2s.py"), "--result", os.path.join(out, "result.json"),
                         "--out", os.path.join(out, "analysis.json")], check=True)


if __name__ == "__main__":
    main()

#!/usr/bin/env python3
"""Registered QC-1 thesis test: replay v0.3 and v0.5 (separate processes), then the pre-registered analysis."""

from __future__ import annotations

import os
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))


def main():
    out = sys.argv[sys.argv.index("--out") + 1] if "--out" in sys.argv else os.path.join(HERE, "artifacts", "qc1_registered")
    os.makedirs(out, exist_ok=True)
    py = [sys.executable, "-I", "-B"]
    for v in ("v03", "v05"):
        with open(os.path.join(out, f"replay_{v}.log"), "w") as log:
            subprocess.run(py + [os.path.join(HERE, f"replay_{v}.py"), "--workers", "8",
                                 "--out", os.path.join(out, f"replay_{v}.json")], check=True, stdout=log, stderr=subprocess.STDOUT)
    subprocess.run(py + [os.path.join(HERE, "analyze.py"), "--v03", os.path.join(out, "replay_v03.json"),
                         "--v05", os.path.join(out, "replay_v05.json"), "--out", os.path.join(out, "analysis.json")],
                   check=True)


if __name__ == "__main__":
    main()

#!/usr/bin/env python3
"""Registered v0.13 run: the harness on fresh seeds 81-85 (all arms), then the pre-registered analysis (PREREG_V013.md)."""
import os, subprocess, sys
HERE = os.path.dirname(os.path.abspath(__file__))
out = sys.argv[sys.argv.index("--out") + 1] if "--out" in sys.argv else os.path.join(HERE, "artifacts", "v013_registered")
os.makedirs(out, exist_ok=True)
py = [sys.executable, "-I", "-B"]
with open(os.path.join(out, "gate.log"), "w") as log:
    subprocess.run(py + [os.path.join(HERE, "gate_v013.py"), "--seeds", "81", "82", "83", "84", "85", "--workers", "8",
                         "--out", os.path.join(out, "result.json")], check=True, stdout=log, stderr=subprocess.STDOUT)
subprocess.run(py + [os.path.join(HERE, "analyze_v013.py"), "--result", os.path.join(out, "result.json"),
                     "--out", os.path.join(out, "analysis.json")], check=True)

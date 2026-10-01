#!/usr/bin/env python3
"""Registered SSC-controls run: the controls replay, then the analysis."""
import os, subprocess, sys
HERE = os.path.dirname(os.path.abspath(__file__))
out = sys.argv[sys.argv.index("--out") + 1]
os.makedirs(out, exist_ok=True)
py = [sys.executable, "-I", "-B"]
with open(os.path.join(out, "controls.log"), "w") as log:
    subprocess.run(py + [os.path.join(HERE, "ssc_controls.py"), "--workers", "8", "--out", os.path.join(out, "controls.json")], check=True, stdout=log, stderr=subprocess.STDOUT)
subprocess.run(py + [os.path.join(HERE, "analyze_controls.py"), "--rows", os.path.join(out, "controls.json"), "--out", os.path.join(out, "analysis.json")], check=True)

#!/usr/bin/env python3
"""Registered SSC run: v0.3 and v0.5 replays (separate processes), then the analysis."""
import os, subprocess, sys
HERE = os.path.dirname(os.path.abspath(__file__))


def main():
    out = sys.argv[sys.argv.index("--out") + 1] if "--out" in sys.argv else os.path.join(HERE, "artifacts", "ssc_registered")
    os.makedirs(out, exist_ok=True)
    py = [sys.executable, "-I", "-B"]
    for v in ("v03", "v05"):
        with open(os.path.join(out, f"replay_{v}.log"), "w") as log:
            subprocess.run(py + [os.path.join(HERE, f"replay_ssc_{v}.py"), "--workers", "8", "--out", os.path.join(out, f"replay_{v}.json")],
                           check=True, stdout=log, stderr=subprocess.STDOUT)
    subprocess.run(py + [os.path.join(HERE, "analyze_ssc.py"), "--v03", os.path.join(out, "replay_v03.json"),
                         "--v05", os.path.join(out, "replay_v05.json"), "--out", os.path.join(out, "analysis.json")], check=True)


if __name__ == "__main__":
    main()

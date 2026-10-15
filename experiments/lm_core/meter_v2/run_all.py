#!/usr/bin/env python3
"""Registered Meter v2 run: certification, then the v0.3 and v0.5 replays (separate processes), then the analysis."""
import os, subprocess, sys

HERE = os.path.dirname(os.path.abspath(__file__))


def main():
    out = sys.argv[sys.argv.index("--out") + 1] if "--out" in sys.argv else os.path.join(HERE, "artifacts", "meter_v2_registered")
    os.makedirs(out, exist_ok=True)
    py = [sys.executable, "-I", "-B"]
    steps = [("certify", [os.path.join(HERE, "certify.py"), "--out", os.path.join(out, "certification.json")]),
             ("replay_v03", [os.path.join(HERE, "replay_v2_v03.py"), "--workers", "8", "--out", os.path.join(out, "replay_v03.json")]),
             ("replay_v05", [os.path.join(HERE, "replay_v2_v05.py"), "--workers", "8", "--out", os.path.join(out, "replay_v05.json")])]
    for name, argv in steps:
        with open(os.path.join(out, f"{name}.log"), "w") as log:
            subprocess.run(py + argv, check=True, stdout=log, stderr=subprocess.STDOUT)
    subprocess.run(py + [os.path.join(HERE, "analyze_v2.py"), "--cert", os.path.join(out, "certification.json"),
                         "--v03", os.path.join(out, "replay_v03.json"), "--v05", os.path.join(out, "replay_v05.json"),
                         "--out", os.path.join(out, "analysis.json")], check=True)


if __name__ == "__main__":
    main()

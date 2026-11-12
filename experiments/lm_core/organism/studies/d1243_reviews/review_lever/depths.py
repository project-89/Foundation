"""Passive: as-built accept-nothing share by stretch and accuracy at each checkpoint, at 16, 24, 32 and 64 back
(the ladder and the 64-back runs) and the K = 32 runs, to choose the confirmation's other depth and set thresholds."""
import glob
import json
import os
import numpy as np

R = "/Users/parzival/workspace/foundation-runs/d1215"


def law(path):
    return {int(c["P"]): c for c in json.load(open(path))["checkpoints"]}


def show(path):
    L = law(path)
    marks = sorted(L)
    prev = {"no_accept": 0, "searches": 0}
    sh = []
    for P in marks:
        st = L[P]["stats"]
        sh.append((st["no_accept"] - prev["no_accept"]) / max(st["searches"] - prev["searches"], 1))
        prev = st
    acc = [L[P]["eval"]["target"] for P in marks]
    el = [L[P].get("elapsed_run") for P in marks]
    name = os.path.basename(path).replace(".json.law.json", "")
    print(f"{name:14s} P {marks}\n   acc   " + " ".join(f"{a:.3f}" for a in acc)
          + "\n   share " + " ".join(f"{s:.4f}" for s in sh)
          + "\n   hours " + " ".join("-" if e is None else f"{e / 3600:.2f}" for e in el)
          + f"\n   in_use {L[marks[-1]]['in_use']}")


for pat in ("runs_ks/L16_*.json.law.json", "runs_ks/L24_*.json.law.json", "runs64_ks/*.json.law.json"):
    for f in sorted(glob.glob(f"{R}/{pat}")):
        show(f)
for f in sorted(glob.glob(f"{R}/runs_pg/*.json")) + sorted(glob.glob(f"{R}/runs_ks/S_K32_*.json")):
    if f.endswith(".law.json") or ".cert" in f or ".pg" in f or ".probe" in f:
        continue
    try:
        r = json.load(open(f))
        st = r.get("stats", {})
        print(os.path.basename(f), "target", r["eval"]["target"], "context", r["eval"]["context"], "in_use", r.get("in_use"),
              "no_accept", st.get("no_accept"), "seconds", round(r.get("seconds", 0) / 3600, 2), "h")
    except Exception as e:
        print(os.path.basename(f), "unread:", e)

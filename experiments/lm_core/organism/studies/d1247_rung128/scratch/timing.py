"""rung128 scratch (2026-11-12): run time of a 128-back run, from the six C64d runs' own records (d1215/runs64_ks:
.law.json elapsed times and checkpoint seconds; .log "trained ... (Ns)" and "cert: ... (Ns)" lines). C64f is listed but
not used for the scaling: a battery pause (17:57-18:34 on 11-10, d1215/power_guard_c.log) fell inside its runs.
Scaling to 128 back: every training trial and every evaluation trial has D + 1 presentations (run_probe.py: context,
D - 1 fillers, target), so both scale by 129/65; the per-presentation cost is taken as depth-free, which the ladder's
timings support (law_test_design.md 2.4: training 45.7, 56.0, 77.0, 162.4 s per P at 16, 24, 32, 64 back, i.e.
0.168, 0.140, 0.146, 0.156 s per presentation).
usage: python3 -B timing.py > timing.out"""
import glob
import json
import os
import re

import numpy as np

R = "/Users/parzival/workspace/foundation-runs/d1215/runs64_ks"
rows = []
for f in sorted(glob.glob(f"{R}/C64*.json.law.json")):
    n = os.path.basename(f).replace(".json.law.json", "")
    law = json.load(open(f))
    ck = {int(c["P"]): c for c in law["checkpoints"]}
    log = open(f"{R}/{n}.log").read()
    trained = float(re.search(r"^trained .*\((\d+)s\)", log, re.M).group(1))
    m = re.search(r"^cert: .*\((\d+)s\)", log, re.M)
    cert = float(m.group(1)) if m else float("nan")
    ck_s = ck[48]["seconds"] + ck[96]["seconds"]
    final_eval = ck[120]["elapsed_run"] - trained
    train = trained - ck_s
    rows.append((n, train, ck[48]["seconds"], ck[96]["seconds"], final_eval, cert, ck[120]["elapsed_run"]))
print("run | training s (120 per combination) | s per P | checkpoint 48 s | checkpoint 96 s | final evaluation s | "
      "certificate s | hours, run + certificate")
for n, tr, c1, c2, fe, ce, el in rows:
    print(f"{n} | {tr:.0f} | {tr / 120:.1f} | {c1:.0f} | {c2:.0f} | {fe:.0f} | {ce:.0f} | {(el + ce) / 3600:.2f}")
dev = [r for r in rows if r[0].startswith("C64d")]
tr = np.array([r[1] for r in dev])
ev = np.array([[r[2], r[3], r[4]] for r in dev])
ce = np.array([r[5] for r in dev])
tot = np.array([r[6] + r[5] for r in dev])
s = 129.0 / 65.0
print(f"\nC64d (6 runs, under the 8-worker load): training {tr.mean():.0f} s (sd {tr.std(ddof=1):.0f}), "
      f"{tr.mean() / 120:.1f} s per P, {tr.mean() / (1920 * 65):.4f} s per training presentation;")
print(f"   one evaluation (normal, shuffled, frozen) {ev.mean():.0f} s (range {ev.min():.0f}-{ev.max():.0f}), "
      f"{ev.mean() / (3 * 384 * 65):.4f} s per evaluation presentation;")
print(f"   certificate {ce.mean():.0f} s (range {ce.min():.0f}-{ce.max():.0f}); run + certificate {tot.mean() / 3600:.2f} h "
      f"(range {tot.min() / 3600:.2f}-{tot.max() / 3600:.2f})")
print(f"\n128 BACK, scaled by 129/65 = {s:.4f} (same per-presentation cost, same load):")
t128 = tr.mean() * s
e128 = ev.mean() * s
c128 = ce.mean() * s
print(f"   training to 120 per combination: {t128:.0f} s = {t128 / 3600:.2f} h ({t128 / 120:.0f} s per P)")
print(f"   each of the three evaluations (48, 96, final): {e128:.0f} s = {e128 / 3600:.2f} h")
print(f"   certificate: {c128:.0f} s = {c128 / 3600:.2f} h")
full = t128 + 3 * e128 + c128
print(f"   one run with checkpoints 48 and 96 and the certificate: {full / 3600:.1f} h "
      f"(range from the six: {tot.min() * s / 3600:.1f}-{tot.max() * s / 3600:.1f} h)")
print(f"   law_test_design's linear fits (training 2.51 D s per P; a checkpoint 92.5 D - 240 s): "
      f"{(2.51 * 128 * 120 + 3 * (92.5 * 128 - 240)) / 3600:.1f} h before the certificate")
sm_train = 2 * tr.mean() / 120 * s
sm_eval = 2 * (ev.mean() * s) / 24.0
sm_cert = c128 / 24.0
print(f"\nTHE SMOKE (128 back, 2 per combination, checkpoint 1, evaluation 1 per combination): training {sm_train:.0f} s, "
      f"two evaluations {sm_eval:.0f} s, certificate about {sm_cert:.0f} s, plus start-up: about "
      f"{(sm_train + sm_eval + sm_cert) / 60 + 3:.0f} min")
print(f"   the same smoke with the full evaluation (24 per combination): about "
      f"{(sm_train + 2 * e128 + c128) / 3600:.1f} h")
s4 = 6 * tr.mean() / 120 * (5 / 65) + ev.mean() * (5 / 65)
print(f"THE SHORT RUNS (4 back, 6 per combination, no checkpoint, no certificate): about {s4 / 60:.0f} min each")
print(f"\nWORKER-HOURS: six as built + two lever = 8 x {full / 3600:.1f} = {8 * full / 3600:.0f}; with the smoke and "
      f"the two short runs about {8 * full / 3600 + 1.5:.0f}")

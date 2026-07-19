#!/usr/bin/env python3
"""
LM-HELLO v3 -- PRE-CHECK A (referee Rec-2a): does a DRIFT-TRACKING readout recover the K-arms?

Prereg: docs/LM_HELLO_V3_PRECHECKA_2026-07-18.md (committed BEFORE any statistic).  Referee:
docs/REFEREE_LM_HELLO_V3_2026-07-18.md (commit 3e92978) -- diagnosed V3-COLLAPSE as READOUT-side
(frozen epoch-0 standardization racing a drifting K) via an oracle-on-drifted-K control
(1.000/1.000/0.993 vs the arms' delta-rule 0.350/0.350/0.350-0.500).  This rig is a NEW file;
lm_hello_v3.py (and v1/v2) are READ-ONLY and imported as a module -- every certified update law
(mouth EP closed form, per-window K contrast, arm semantics, config, seeds, task) is reused verbatim.

THE ONE CHANGE (prereg SS2): lm_hello_v3.train_student freezes the flux-feature standardization
(mu, sd) at epoch 0 (lm_hello_v3.py:638-642) while K drifts underneath it for the remaining epochs.
train_student_track below removes that freeze: (mu, sd) are re-fit from the CURRENT epoch's own
free-pass features EVERY epoch (TRACK-EPOCH), optionally with one additional final re-fit pass at the
trained K (TRACK-FINAL).  This is an affine reparametrization of the SAME certified affine-in-parameter
mouth update (D-V3-11: "the certified algebra is basis-independent"); no gradient formula, learning
rate, epoch count, trust region, seed, bar, or floor is touched.

Also (prereg SS6, cheap, orthogonal): the readout-vs-oracle HEADROOM sweep on frozen_k (zero drift) --
plain v3.train_student, unmodified, larger `mouth_inner` -- checks whether more of the IDENTICAL
delta-rule closes 0.657 (v3 dev) toward the oracle's 0.993.

Run:  ../../../.venv/bin/python lm_hello_v3_precheckA.py --smoke      (fast internal consistency check)
      ../../../.venv/bin/python lm_hello_v3_precheckA.py --dev        (TRACK-EPOCH + TRACK-FINAL, 3 seeds)
      ../../../.venv/bin/python lm_hello_v3_precheckA.py --headroom   (mouth_inner sweep on frozen_k)
      ../../../.venv/bin/python lm_hello_v3_precheckA.py --all
"""

import argparse
import json
import os
import sys
import threading
import time

import numpy as np

_HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, _HERE)
import lm_hello_v3 as v3  # noqa: E402  READ-ONLY reuse: Task, SubstrateV3, EarEmb, free_pass,
# feat_offsets, ep_grad_closed_flat, k_contrast_batch, score_student, reservoir_flux_probe,
# majority_class_rate, linear_probe_pooled, make_config, KSTEP_CAP, NUDGE_FMAX, wrap, init_mouth_flat.

PREREG = "docs/LM_HELLO_V3_PRECHECKA_2026-07-18.md"
ORIG_RESULTS = os.path.join(_HERE, "lm_hello_v3_results_dev.json")
CKPT_DIR = os.path.join(_HERE, "v3_precheckA_ckpt")


def _watchdog():
    """psutil watchdog (mandatory on this box): available < 6 GiB -> os._exit(1)."""
    try:
        import psutil
    except ImportError:
        return
    while True:
        if psutil.virtual_memory().available / 2**30 < 6.0:
            print("[watchdog] available memory < 6 GiB - os._exit(1)", flush=True)
            os._exit(1)
        time.sleep(5)


# ====================================================================================================
# THE ONE CHANGE: drift-tracking standardization.  Everything else is v3.train_student verbatim
# (copied here only because the freeze/re-fit branch point is inside the epoch loop; every function
# it CALLS -- free_pass, ep_grad_closed_flat, k_contrast_batch, wrap, init_mouth_flat -- is v3's own,
# imported, not reimplemented).
# ====================================================================================================
def train_student_track(sub, ear, task, X, y_target, cfg, seed, arm="full", pulse_cfg=None,
                         track="epoch"):
    """v3.train_student (lm_hello_v3.py:610-675) with ONLY the standardization-freeze removed.

    track='epoch' (TRACK-EPOCH, primary/pre-registered): (mu, sd) re-fit from THIS epoch's own
      free-pass features every epoch (never frozen after epoch 0).
    track='final' (TRACK-FINAL, secondary/labeled): as 'epoch' throughout training, PLUS one more
      re-fit pass at the FINAL trained K (fresh free_pass, fresh (mu, sd), `inner` more decoder-only
      delta-rule steps, K held fixed) -- removes the one-epoch staleness inherent to 'epoch'.
    """
    beta, n_iter = cfg["beta"], cfg["settle_iter"]
    A = task.M
    D = v3.feat_offsets(sub, task.seq_len)[1]
    rng = np.random.default_rng(seed + 777)
    K = sub.K_random.copy()
    theta_init = v3.wrap(rng.uniform(-np.pi, np.pi, sub.N))
    W, b = v3.init_mouth_flat(D, A, seed)
    train_k = arm in ("full", "shuffle", "elig", "randk")
    y_nudge = y_target.copy()
    if arm == "shuffle":
        y_nudge = y_target[rng.permutation(len(y_target))]
    rng_drift = np.random.default_rng(seed + 9911)   # randk diagnostic arm's drift stream (v3-identical)
    inner = cfg.get("mouth_inner", 15)
    gs = cfg["lr_mouth"] / beta
    mu = sd = None
    for epoch in range(cfg["epochs"]):
        want_trace = (arm == "elig")
        out = v3.free_pass(sub, K, ear, X, theta_init, n_iter, pulse_cfg, want_trace=want_trace)
        if want_trace:
            F, eqs, e_hat = out
        else:
            (F, eqs), e_hat = out, None
        # DRIFT-TRACKING STANDARDIZATION (the ONE change vs v3.train_student's `if mu is None:` freeze):
        # re-fit (mu, sd) from THIS epoch's own features every epoch -- same dead-feature floor.
        mu, sd = F.mean(0), F.std(0)
        sd = np.where(sd < 1e-3, 1.0, sd)
        Fs = (F - mu) / sd
        for _ in range(inner):
            gW, gb = v3.ep_grad_closed_flat(Fs, W, b, y_target, beta)
            W -= gs * gW; b -= gs * gb
        if train_k:
            if arm == "randk":
                R = rng_drift.normal(0, 1, K.shape)
                upd = 0.5 * (R + R.T) * sub.mask
                np.fill_diagonal(upd, 0.0)
                upd = upd * (np.linalg.norm(sub.K_random) / np.linalg.norm(upd))
            else:
                Wr = W / sd[:, None]
                br = b - (mu / sd) @ W
                est, est_g = v3.k_contrast_batch(sub, K, ear, Wr, br, F, eqs, y_nudge, beta, n_iter,
                                                  e_hat=e_hat)
                upd = est_g if arm == "elig" else est
            step_K = cfg["lr_k"] * upd
            cap = v3.KSTEP_CAP * np.linalg.norm(sub.K_random)
            nrm = np.linalg.norm(step_K)
            if nrm > cap:
                step_K = step_K * (cap / nrm)
            K = K - step_K
            K = 0.5 * (K + K.T) * sub.mask
            np.fill_diagonal(K, 0.0)
    if track == "final":
        # TRACK-FINAL: one more re-fit pass at the FINAL trained K (K held fixed this pass).
        F, eqs = v3.free_pass(sub, K, ear, X, theta_init, n_iter, pulse_cfg, want_trace=False)
        mu, sd = F.mean(0), F.std(0)
        sd = np.where(sd < 1e-3, 1.0, sd)
        Fs = (F - mu) / sd
        for _ in range(inner):
            gW, gb = v3.ep_grad_closed_flat(Fs, W, b, y_target, beta)
            W -= gs * gW; b -= gs * gb
    return K, (W, b, mu, sd), theta_init


# ====================================================================================================
# DRIVERS
# ====================================================================================================
def run_track_variant(track, cfg, task, teacher, sub_builder, ear, Xtr, ytr_teach, Xho, yho, arms,
                       seeds, pulse_builder, quiet=False):
    acc = {a: [] for a in arms}
    diag = {a: [] for a in arms}
    ckdir = os.path.join(CKPT_DIR, f"track_{track}")
    os.makedirs(ckdir, exist_ok=True)
    for s in seeds:
        sub = sub_builder(s)
        pc = pulse_builder(sub)
        for a in arms:
            ck = os.path.join(ckdir, f"{a}_{s}.json")
            if os.path.exists(ck):
                d = json.load(open(ck))
            else:
                t1 = time.time()
                K, mouth, th0 = train_student_track(sub, ear, task, Xtr, ytr_teach, cfg, seed=s, arm=a,
                                                     pulse_cfg=pc, track=track)
                d = v3.score_student(sub, K, ear, task, Xho, yho, mouth, th0, cfg, pc)
                drift = float(np.linalg.norm(K - sub.K_random) / (np.linalg.norm(sub.K_random) + 1e-12))
                d["drift"] = drift
                d["train_s"] = time.time() - t1
                with open(ck, "w") as f:
                    json.dump(d, f)
            acc[a].append(d["acc"]); diag[a].append(d)
            if not quiet:
                print(f"  [track={track}] arm={a} seed={s} acc={d['acc']:.3f} pred_max={d['pred_max']:.2f} "
                      f"drift={d.get('drift', float('nan')):.3f}", flush=True)
    return v3.summarize(acc, diag)


def adjudicate_precheckA(summ, orig_frozen_k_mean):
    """Prereg SS4/SS5 rule.  quantum/margin computed from THIS run's own 3-seed spread (v3 convention)."""
    quantum = max(summ["full"]["std"], summ["frozen_k"]["std"], summ["shuffle"]["std"],
                  summ.get("randk", summ["shuffle"])["std"], 1e-3)
    margin = 2.0 * quantum
    bb = summ["frozen_k"]["mean"]
    recovered = {}
    for a in ("full", "shuffle", "randk"):
        if a not in summ:
            continue
        collapsed = bool(summ[a].get("collapsed", False))
        rec = bool((not collapsed) and (summ[a]["mean"] >= bb - margin))
        recovered[a] = {"recovered": rec, "collapsed": collapsed, "mean": summ[a]["mean"],
                        "bar": bb - margin}
    all_rec = all(v["recovered"] for v in recovered.values())
    any_rec = any(v["recovered"] for v in recovered.values())
    if all_rec:
        token = "REFEREE-CONFIRMED"
    elif any_rec:
        token = "PRECHECKA-PARTIAL"
    else:
        token = "REFEREE-REFUTED"
    existence = None
    if token == "REFEREE-CONFIRMED":
        a_mean = summ["full"]["mean"]
        c_mean = summ["shuffle"]["mean"]
        reopened = bool((a_mean > bb + margin) and (a_mean > c_mean + margin)
                        and not summ["full"].get("collapsed", False))
        existence = "EXISTENCE-REOPENED" if reopened else "EXISTENCE-STILL-CLOSED"
    return {"token": token, "existence": existence, "quantum": quantum, "margin": margin,
            "frozen_k_mean": bb, "per_arm": recovered}


def dev_precheckA(quiet=False):
    t0 = time.time()
    cfg = v3.make_config("dev")
    print("== LM-HELLO v3 PRE-CHECK A: DRIFT-TRACKING readout (dev, 3 seeds) ==", flush=True)
    orig = json.load(open(ORIG_RESULTS))
    task, teacher, sub0, ear, _ = v3.build(cfg, seed=0)
    Xtr, ytr = task.make_batch(cfg["n_train"], seed=100)
    Xho, yho = task.make_batch(cfg["n_heldout"], seed=300)
    ytr_teach = teacher["decide"](Xtr)

    def sub_builder(s):
        return v3.SubstrateV3(cfg["N_E"], cfg["N_R"], cfg["N_H"], seed=s, latch=cfg["latch"])

    def pulse_builder(sub):
        return v3.make_pulse_cfg(teacher["emb"], sub, cfg["kappa_w"], cfg["n_pulse"], seed=0)

    arms = ("full", "frozen_k", "shuffle", "randk")
    results = {}
    for track in ("epoch", "final"):
        print(f"-- TRACK-{track.upper()} --", flush=True)
        summ = run_track_variant(track, cfg, task, teacher, sub_builder, ear, Xtr, ytr_teach, Xho, yho,
                                  arms, cfg["seeds"], pulse_builder, quiet=quiet)
        verdict = adjudicate_precheckA(summ, orig["arms"]["frozen_k"]["mean"])
        results[track] = {"arms": summ, "verdict": verdict}
        print(f"  TRACK-{track.upper()}: full={summ['full']['mean']:.3f} frozen_k={summ['frozen_k']['mean']:.3f} "
              f"shuffle={summ['shuffle']['mean']:.3f} randk={summ['randk']['mean']:.3f}  "
              f"-> {verdict['token']}" + (f" / {verdict['existence']}" if verdict["existence"] else ""),
              flush=True)

    out = {
        "mode": "precheckA_dev", "tier": "DEVELOPMENT",
        "config": {k: v for k, v in cfg.items()},
        "original_v3_dev": {
            "arms": {a: {"mean": orig["arms"][a]["mean"], "vals": orig["arms"][a].get("vals"),
                         "collapsed": orig["arms"][a].get("collapsed")}
                     for a in ("full", "frozen_k", "shuffle")},
            "randk": None,  # v3's randk was a separate non-pre-registered control run; loaded below
            "static_token": orig["static_token"],
            "calibration": orig["calibration"],
        },
        "track_epoch": results["epoch"],
        "track_final": results["final"],
        "elapsed_s": time.time() - t0,
        "note": "DEVELOPMENT tier pre-check (referee Rec-2a / V3-R4): NOT a frozen verdict. No "
                "verdict-gate exists in this rig.",
    }
    randk_ctrl_path = os.path.join(_HERE, "randk_control.json")
    if os.path.exists(randk_ctrl_path):
        rc = json.load(open(randk_ctrl_path))
        vals = [rc[str(s)]["acc"] for s in cfg["seeds"] if str(s) in rc]
        if vals:
            out["original_v3_dev"]["randk"] = {"mean": float(np.mean(vals)), "vals": vals}
    fn = os.path.join(_HERE, "lm_hello_v3_precheckA_results_dev.json")
    with open(fn, "w") as f:
        json.dump(out, f, indent=2)
    print(f"  wrote {fn} ({out['elapsed_s']:.0f}s)", flush=True)
    return out


def headroom_cmd(inner_values=(15, 60, 150, 450), quiet=False):
    """Prereg SS6: mouth_inner sweep on frozen_k, ZERO drift, v3.train_student UNMODIFIED."""
    t0 = time.time()
    print("== LM-HELLO v3 PRE-CHECK A: readout HEADROOM sweep (frozen_k, mouth_inner) ==", flush=True)
    cfg0 = v3.make_config("dev")
    task, teacher, sub0, ear, _ = v3.build(cfg0, seed=0)
    Xtr, ytr = task.make_batch(cfg0["n_train"], seed=100)
    Xho, yho = task.make_batch(cfg0["n_heldout"], seed=300)
    ytr_teach = teacher["decide"](Xtr)
    resv = json.load(open(ORIG_RESULTS))["calibration"]["reservoir_flux"]
    ckdir = os.path.join(CKPT_DIR, "headroom")
    os.makedirs(ckdir, exist_ok=True)
    rows = {}
    for inner in inner_values:
        cfg = dict(cfg0); cfg["mouth_inner"] = inner
        accs = []
        for s in cfg["seeds"]:
            ck = os.path.join(ckdir, f"inner{inner}_seed{s}.json")
            if os.path.exists(ck):
                d = json.load(open(ck))
            else:
                sub = v3.SubstrateV3(cfg["N_E"], cfg["N_R"], cfg["N_H"], seed=s, latch=cfg["latch"])
                pc = v3.make_pulse_cfg(teacher["emb"], sub, cfg["kappa_w"], cfg["n_pulse"], seed=0)
                t1 = time.time()
                K, mouth, th0 = v3.train_student(sub, ear, task, Xtr, ytr_teach, cfg, seed=s,
                                                  arm="frozen_k", pulse_cfg=pc)
                d = v3.score_student(sub, K, ear, task, Xho, yho, mouth, th0, cfg, pc)
                d["train_s"] = time.time() - t1
                with open(ck, "w") as f:
                    json.dump(d, f)
            accs.append(d["acc"])
            if not quiet:
                print(f"  mouth_inner={inner} seed={s} acc={d['acc']:.3f}", flush=True)
        rows[str(inner)] = {"mean": float(np.mean(accs)), "vals": [float(x) for x in accs]}
        print(f"  mouth_inner={inner}: mean={rows[str(inner)]['mean']:.4f}  (oracle={resv:.4f})", flush=True)
    best = max(rows.values(), key=lambda r: r["mean"])
    baseline = rows.get("15", {}).get("mean")
    if best["mean"] >= resv - 0.05:
        token = "HEADROOM-CLOSED"
    elif baseline is not None and best["mean"] > baseline + 0.02:
        token = "HEADROOM-PARTIAL"
    else:
        token = "HEADROOM-FLAT"
    out = {"mode": "precheckA_headroom", "tier": "DEVELOPMENT", "oracle": resv, "sweep": rows,
           "baseline_inner15": baseline, "best": best, "token": token,
           "elapsed_s": time.time() - t0,
           "note": "zero-drift, arm=frozen_k only; v3.train_student UNMODIFIED (only cfg['mouth_inner'] "
                   "varied) -- orthogonal to the drift-tracking rig above."}
    fn = os.path.join(_HERE, "lm_hello_v3_precheckA_headroom.json")
    with open(fn, "w") as f:
        json.dump(out, f, indent=2)
    print(f"  -> {token}  wrote {fn} ({out['elapsed_s']:.0f}s)", flush=True)
    return out


def smoke_cmd():
    """Fast internal-consistency check (NOT a verdict): on the smoke config, TRACK-EPOCH's frozen_k
    arm must reproduce v3.train_student's frozen_k BIT-FOR-BIT (K never moves -> free-pass features are
    identical every epoch -> re-fitting (mu,sd) every epoch re-derives the SAME numbers epoch-0 already
    had).  Also sanity-checks the drift-tracking machinery runs end-to-end on full/shuffle/randk."""
    t0 = time.time()
    print("== LM-HELLO v3 PRE-CHECK A SMOKE (machinery + frozen_k identity check) ==", flush=True)
    cfg = v3.make_config("smoke")
    task, teacher, sub, ear, pulse_cfg = v3.build(cfg, seed=0, quiet=False)
    Xtr, _ = task.make_batch(cfg["n_train"], seed=100)
    ytr_teach = teacher["decide"](Xtr)
    Xho, yho = task.make_batch(cfg["n_heldout"], seed=300)

    K0, mouth0, th00 = v3.train_student(sub, ear, task, Xtr, ytr_teach, cfg, seed=0, arm="frozen_k",
                                        pulse_cfg=pulse_cfg)
    d0 = v3.score_student(sub, K0, ear, task, Xho, yho, mouth0, th00, cfg, pulse_cfg)

    K1, mouth1, th01 = train_student_track(sub, ear, task, Xtr, ytr_teach, cfg, seed=0, arm="frozen_k",
                                           pulse_cfg=pulse_cfg, track="epoch")
    d1 = v3.score_student(sub, K1, ear, task, Xho, yho, mouth1, th01, cfg, pulse_cfg)

    identical = bool(np.isclose(d0["acc"], d1["acc"], atol=1e-9)
                     and np.allclose(mouth0[0], mouth1[0], atol=1e-9)
                     and np.allclose(mouth0[2], mouth1[2], atol=1e-9))
    print(f"  frozen_k identity check: v3.train_student acc={d0['acc']:.6f}  "
          f"track_epoch acc={d1['acc']:.6f}  IDENTICAL={identical}")

    accs = {}
    for arm in ("full", "shuffle", "randk"):
        K, mouth, th0 = train_student_track(sub, ear, task, Xtr, ytr_teach, cfg, seed=0, arm=arm,
                                            pulse_cfg=pulse_cfg, track="epoch")
        d = v3.score_student(sub, K, ear, task, Xho, yho, mouth, th0, cfg, pulse_cfg)
        accs[arm] = d["acc"]
        print(f"  track_epoch smoke arm={arm} acc={d['acc']:.3f} pred_max={d['pred_max']:.2f}")
    out = {"mode": "smoke", "frozen_k_identity_ok": identical, "frozen_k_v3": d0["acc"],
           "frozen_k_track": d1["acc"], "smoke_arms": accs, "elapsed_s": time.time() - t0}
    fn = os.path.join(_HERE, "lm_hello_v3_precheckA_results_smoke.json")
    with open(fn, "w") as f:
        json.dump(out, f, indent=2)
    print(f"  wrote {fn} ({out['elapsed_s']:.0f}s)")
    if not identical:
        print("  *** WARNING: frozen_k identity check FAILED -- drift-tracking machinery diverges from "
              "v3.train_student even with zero drift; investigate before trusting --dev results ***")
    return out


def main():
    threading.Thread(target=_watchdog, daemon=True).start()
    ap = argparse.ArgumentParser()
    ap.add_argument("--smoke", action="store_true")
    ap.add_argument("--dev", action="store_true")
    ap.add_argument("--headroom", action="store_true")
    ap.add_argument("--all", action="store_true")
    a = ap.parse_args()
    if a.smoke or a.all:
        smoke_cmd()
    if a.dev or a.all:
        dev_precheckA()
    if a.headroom or a.all:
        headroom_cmd()
    if not (a.smoke or a.dev or a.headroom or a.all):
        ap.print_help()


if __name__ == "__main__":
    main()

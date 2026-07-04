#!/usr/bin/env python3
"""
ENSEMBLE PROBE of the one unattributable speed-limit screen flag.

speed_limit_check.py's SV4 screen flagged ONE cell as a medium-form violation
beyond its crude half-window noise proxy: arm T=0.001, epoch 14, pattern 2
(single-trajectory window form: LHS 0.10208 vs RHS 0.06467, ratio 1.579).
Per the pre-commitment ("a violation = discretization or derivation error,
investigate before reporting"), this probe runs the DECISIVE test: the theorem
(ADIABATIC_SPEEDLIMIT_2026-07-04.md Theorem B) is a statement about ENSEMBLE
averages; the scoping arms substitute a single trajectory on both sides. So:

  1. Replay the exact frozen T=0.001 arm (seed 1001, bit-exact prefix) to
     epoch 20, harvesting its K schedule and the flagged cell's realization
     quantities.
  2. Run an OPEN-LOOP fresh-noise ensemble (M = 64 clones per pattern) under
     that frozen K schedule and evaluate the bound on true ensemble averages:
     endpoint form per epoch x pattern, and the window form at the flagged
     cell, with ensemble SEs.

Adjudication rule, pre-stated: if the ensemble bound HOLDS at the flagged cell
(and no new ensemble violation beyond 3 SE appears), the flag is a
single-trajectory proxy artifact — one realization can put a fluctuation
excursion on the LHS and a near-zero realization heat on the RHS
simultaneously, which the ensemble statement never claimed to bound. If the
ensemble VIOLATES, it is a discretization/derivation error (T = 0.001 is too
cold for the T*DeltaS_sys escape: rescuing LHS ~ 0.1 against the measured
Q ~ 1e-4 would need DeltaS_sys ~ 1e2 nats over one epoch, impossible for a
14-dim free torus).

Run:  python3 speed_limit_probe_t0001.py    (writes speed_limit_probe_t0001.json)
"""
import json
import os
import sys
import time

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)

import speed_limit_check as slc  # noqa: E402
import sigma_dot_instrument as sdi  # noqa: E402

T = 0.001
E = 20
M = 64
FLAG_E, FLAG_P = 14, 2
OPEN_SEED = 999123


def main():
    t0 = time.time()
    # 1) bit-exact single-trajectory replay, harvest K schedule ---------------
    led, extra, W_list = slc.train_arm_x(T, seed=1001, epochs=E, collect_W=True)
    Q_sp = extra["Q_meas_pat"][FLAG_E - 1] + extra["Q_full_pat"][FLAG_E]
    X_sp = extra["X_meas_pat"][FLAG_E - 1] + extra["X_full_pat"][FLAG_E]
    single = {
        "loss_pat_e13": float(extra["loss_pat"][FLAG_E - 1, FLAG_P]),
        "loss_pat_e14": float(extra["loss_pat"][FLAG_E, FLAG_P]),
        "lhs_window": float(abs(extra["loss_pat"][FLAG_E, FLAG_P]
                                - extra["loss_pat"][FLAG_E - 1, FLAG_P])),
        "Q_span_realization": float(Q_sp[FLAG_P]),
        "X_span_realization": float(X_sp[FLAG_P]),
        "rhs_window": float(np.sqrt(max(Q_sp[FLAG_P], 0.0) * X_sp[FLAG_P])),
    }
    print("single-run flagged cell:", json.dumps(single, indent=2))

    # 2) open-loop ensemble under the frozen schedule -------------------------
    rng = np.random.default_rng(OPEN_SEED)
    theta = np.tile(slc.THETA_INITS, (M, 1))
    theta[:, slc.IN_IDX] = np.tile(slc.INPUTS, (M, 1))
    targets = np.tile(slc.TARGETS, (M, 1))
    n_steps = slc.N_SETTLE + slc.N_MEAS
    P = slc.P

    recs = {k: [] for k in ("C_end", "Q_full", "X_full", "Q_meas", "X_meas",
                            "wloss")}
    for ep in range(E):
        W = W_list[ep]
        seg = slc.langevin_segment_x(theta, lambda t: sdi.net_U(t, W, 0.0, None),
                                     lambda t: sdi.net_gradU(t, W, 0.0, None),
                                     T, slc.DT, n_steps, slc.FREE_MASK, rng,
                                     targets, slc.N_MEAS)
        theta = seg["theta"]
        recs["C_end"].append(seg["C_end"].reshape(M, P))
        recs["Q_full"].append(seg["Q"].reshape(M, P))
        recs["X_full"].append(seg["X_full"].reshape(M, P))
        recs["Q_meas"].append(seg["Q_meas"].reshape(M, P))
        recs["X_meas"].append(seg["X_meas"].reshape(M, P))
        recs["wloss"].append(seg["meas"][:, 0].reshape(M, P))
    recs = {k: np.array(v) for k, v in recs.items()}

    Cm = recs["C_end"].mean(axis=1)
    Cse = recs["C_end"].std(axis=1, ddof=1) / np.sqrt(M)
    n_hold = n_viol = n_na = n_beyond = 0
    na_signal = []
    viols = []
    for ep in range(1, E):
        for pp in range(P):
            lhs = float(abs(Cm[ep, pp] - Cm[ep - 1, pp]))
            se3 = 3.0 * float(np.sqrt(Cse[ep, pp] ** 2 + Cse[ep - 1, pp] ** 2))
            Qbar = float(recs["Q_full"][ep, :, pp].mean())
            Xbar = float(recs["X_full"][ep, :, pp].mean())
            if Qbar <= 0.0:
                n_na += 1
                if lhs > se3:
                    na_signal.append({"epoch": ep, "pattern": pp, "lhs": lhs,
                                      "Qbar": Qbar, "se3": se3})
                continue
            rhs = float(np.sqrt(Qbar * Xbar))
            if lhs <= rhs:
                n_hold += 1
            else:
                n_viol += 1
                beyond = lhs - rhs > se3
                n_beyond += int(beyond)
                viols.append({"epoch": ep, "pattern": pp, "lhs": lhs,
                              "rhs": rhs, "se3": se3,
                              "beyond_3se": bool(beyond)})

    # flagged cell, ensemble WINDOW form (the form the screen used)
    Wm = recs["wloss"].mean(axis=1)
    Wse = recs["wloss"].std(axis=1, ddof=1) / np.sqrt(M)
    lhs_w = float(abs(Wm[FLAG_E, FLAG_P] - Wm[FLAG_E - 1, FLAG_P]))
    Q_spb = float((recs["Q_meas"][FLAG_E - 1, :, FLAG_P]
                   + recs["Q_full"][FLAG_E, :, FLAG_P]).mean())
    X_spb = float((recs["X_meas"][FLAG_E - 1, :, FLAG_P]
                   + recs["X_full"][FLAG_E, :, FLAG_P]).mean())
    rhs_w = float(np.sqrt(max(Q_spb, 0.0) * X_spb))
    d = recs["wloss"][FLAG_E, :, FLAG_P] - recs["wloss"][FLAG_E - 1, :, FLAG_P]
    flagged = {
        "lhs_window_ensemble": lhs_w,
        "rhs_window_ensemble": rhs_w,
        "ratio": lhs_w / rhs_w if rhs_w > 0 else None,
        "Qbar_span_ensemble": Q_spb,
        "X_span_ensemble": X_spb,
        "se3_window": 3.0 * float(np.sqrt(Wse[FLAG_E, FLAG_P] ** 2
                                          + Wse[FLAG_E - 1, FLAG_P] ** 2)),
        "per_clone_diff_mean": float(d.mean()),
        "per_clone_diff_sd": float(d.std(ddof=1)),
        "per_clone_diff_min": float(d.min()),
        "per_clone_diff_max": float(d.max()),
    }
    holds = bool(lhs_w <= rhs_w)
    verdict = {
        "ensemble_bound_holds_at_flagged_cell": holds,
        "ensemble_endpoint_check": {"n_hold": n_hold, "n_viol": n_viol,
                                    "n_beyond_3se": n_beyond, "n_na": n_na,
                                    "na_cells_with_signal": na_signal,
                                    "violations": viols},
        "adjudication": ("PROXY-ARTIFACT: the ensemble bound holds at the "
                         "flagged cell and no ensemble violation beyond 3 SE "
                         "exists; the single-trajectory flag put a ~1-clone-sd "
                         "loss excursion on the LHS against a near-zero "
                         "realization heat on the RHS." if holds and
                         n_beyond == 0 and not na_signal else
                         "INVESTIGATE FURTHER: ensemble-level anomaly."),
    }
    print("\nflagged cell, ensemble window form:", json.dumps(flagged, indent=2))
    print("\nverdict:", verdict["adjudication"])
    print(f"endpoint: {n_hold} hold / {n_viol} viol ({n_beyond} beyond 3SE) / "
          f"{n_na} NA; NA-with-signal: {len(na_signal)}")

    out = {"config": {"T": T, "epochs": E, "M": M, "open_seed": OPEN_SEED,
                      "flagged_cell": {"epoch": FLAG_E, "pattern": FLAG_P},
                      "schedule": "frozen K schedule from bit-exact replay of "
                                  "the stored T=0.001 arm (seed 1001)"},
           "single_run_flagged_cell": single,
           "ensemble_flagged_cell": flagged,
           "verdict": verdict,
           "runtime_seconds": round(time.time() - t0, 1)}
    path = os.path.join(HERE, "speed_limit_probe_t0001.json")
    with open(path, "w") as f:
        json.dump(out, f, indent=2)
    print(f"\nresults written to {path} ({out['runtime_seconds']} s)")
    sys.exit(0 if (holds and n_beyond == 0 and not na_signal) else 1)


if __name__ == "__main__":
    main()

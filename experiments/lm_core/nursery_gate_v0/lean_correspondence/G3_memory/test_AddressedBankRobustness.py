#!/usr/bin/env python3
"""Lean <-> organism correspondence: Foundation/Rung0_Substrate/AddressedBankRobustness.lean

Lean statements (orthonormal cue family, bank = sum_i payload i . cue i, query : V arbitrary):
  addressedBank_query_error_le   : | <bank, query> - payload a |  <=  ||bank|| * ||query - cue a||        (Cauchy-Schwarz Lipschitz bound)
  addressedBank_query_error_zero : <bank, cue a> - payload a = 0                                           (zero-radius endpoint)

Organism object: the dense triadic organ T read by organism_w1.triad_drift, written by organism_w1.triple_moments (see
AddressedBank / AddressedBankInterference tests).  The QUERY is the pair-feature vector of a presentation drawn from the world's
own noise model (world1.World1.present: von Mises kappa=4 on every site, 1/3 of sites masked).
Part 1  hypotheses hold: 8 exactly-orthonormal Fourier pair-feature cues  -> the literal Lean inequality.
Part 2  the organism's real regime: the world's 24 non-orthonormal random-phase cues -> (a) the literal statement (its hypothesis
        fails) and (b) the hypothesis-free form  |<bank,query> - <bank,cue a>| <= ||bank|| ||query-cue a||.
Run:  python test_AddressedBankRobustness.py   (exit 0 whenever the run completes, nonzero on a crash; verdicts are compared by ../run_all.py; last stdout line = JSON row)
"""
import os, sys, json, math, time
for _v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "VECLIB_MAXIMUM_THREADS", "MKL_NUM_THREADS"):
    os.environ.setdefault(_v, "1")
sys.dont_write_bytecode = True
import pathlib  # noqa: E402
SNAP = os.environ.get("NURSERY_SNAPSHOT") or str(pathlib.Path(__file__).resolve().parents[2])   # <repo>/experiments/lm_core/nursery_gate_v0 (this suite lives in <nursery>/lean_correspondence/<group>/)
sys.path[:0] = [SNAP + "/v09", SNAP + "/v08", SNAP + "/two_system", SNAP + "/w1", SNAP]
import numpy as np  # noqa: E402

CHECKS = []


def check(name, ok, observed, predicted, tol, note=""):
    CHECKS.append(dict(name=name, ok=bool(ok), observed=observed, predicted=predicted, tol=tol, note=note))
    print(("PASS " if ok else "FAIL ") + f"{name}  observed={observed}  predicted={predicted}  tol={tol}" + (f"  [{note}]" if note else ""), flush=True)
    return bool(ok)


def fl(x, nd=6):
    x = float(x)
    return float(np.round(x, nd)) if abs(x) > 1e-3 or x == 0 else float(f"{x:.3e}")


import organism_w1 as ow  # noqa: E402
from organism_w1 import IU, JU, P, L, triad_drift, triple_moments  # noqa: E402
from world1 import make_bandit_world  # noqa: E402

N_BODY, NPAIR = 64, 120


def pair_feat(z):
    return z[..., IU] * z[..., JU]


def state(z):
    w = np.zeros(z.shape[:-1] + (N_BODY,), complex)
    w[..., P] = z
    return w


def with_payload(z, y):
    w = state(z)
    w[..., L] = y
    return w


def main():
    t0 = time.time()
    rng = np.random.default_rng(20261017)
    kappa = 4.0
    N_DRAW = 200

    def noisy_queries(clean_phase, n):
        """The world's noise model (world1.World1.present), applied to one cue code."""
        ph = clean_phase[None, :] + rng.vonmises(0.0, kappa, size=(n, 16))
        mk = np.ones((n, 16), bool)
        for j in range(n):
            mk[j, rng.choice(16, 5, replace=False)] = False                  # round(16/3) = 5 masked sites
        return np.where(mk, np.exp(1j * ph), 0.0)

    # ------------------------------------------------------------------ Part 1: orthonormal family, literal Lean inequality
    z8 = np.exp(2j * np.pi * np.outer(np.arange(8), np.arange(16)) / 16)
    c8 = pair_feat(z8) / math.sqrt(NPAIR)
    p8 = rng.uniform(-1, 1, size=(8, 16))
    T8 = triple_moments(with_payload(z8, p8)[None]) * (8.0 / NPAIR)
    # consistency of the realization: organism-side ||bank_i|| = sqrt(120) ||T_i||_2 equals Lean-side sqrt(sum_e payload^2)
    bank_norm_org = math.sqrt(NPAIR) * np.linalg.norm(T8, axis=1)
    bank_norm_lean = np.sqrt((p8 ** 2).sum(0))
    check("R0 bank norm: organism sqrt(120)*||T_i|| == Lean ||sum_e p_e c_e|| = sqrt(sum p^2) (orthonormal cues)",
          np.abs(bank_norm_org - bank_norm_lean).max() < 1e-12, fl(np.abs(bank_norm_org - bank_norm_lean).max()), 0.0, "<1e-12")
    # zero-radius endpoint
    R_exact = np.array([triad_drift(state(z8[a][None]), T8)[0][0] for a in range(8)])
    check("R1 addressedBank_query_error_zero: exact query -> error 0", np.abs(R_exact.real - p8).max() < 1e-12,
          fl(np.abs(R_exact.real - p8).max()), 0.0, "<1e-12")
    viol, ratios, n_tests = 0, [], 0
    for a in range(8):
        zq = noisy_queries(np.angle(z8[a]), N_DRAW)
        Rq = triad_drift(state(zq), T8)[0]                                    # (N_DRAW,16) complex organism readouts
        dist = np.linalg.norm(pair_feat(zq) / math.sqrt(NPAIR) - c8[a][None, :], axis=1)      # ||query - cue a||  (Euclid on C^120 = real norm)
        err = np.abs(Rq.real - p8[a][None, :])                                # |<bank,query> - payload a|, Lean real readout
        bound = bank_norm_lean[None, :] * dist[:, None]
        viol += int((err > bound + 1e-12).sum()); n_tests += err.size
        ratios.append((err / bound).ravel())
    ratios = np.concatenate(ratios)
    check("R2 Part 1 (orthonormal cues): |R(query)-payload a| <= ||bank|| ||query - cue a|| holds on every draw",
          viol == 0, dict(violations=viol, tests=n_tests, median_err_over_bound=fl(np.median(ratios)), max_err_over_bound=fl(ratios.max())), "0 violations",
          "deterministic inequality (Cauchy-Schwarz); 1e-12 slack for float rounding")

    # ------------------------------------------------------------------ Part 2: the organism's real regime (W1's 24 non-orthonormal cues)
    viol_lit_all, viol_free_all, tests_all, free_ratio = 0, 0, 0, []
    lit_ratio_all, gram_dev = [], []
    for seed in (101, 102, 103):
        w = make_bandit_world(seed)
        M = 24
        z = np.exp(1j * w.cue_codes[:M])
        c = pair_feat(z) / math.sqrt(NPAIR)
        gram_dev.append(np.abs(np.conj(c) @ c.T - np.eye(M)).max())
        p = rng.uniform(-1, 1, size=(M, 16))
        T = triple_moments(with_payload(z, p)[None]) * (M / NPAIR)
        # ||bank_i|| from the organism's own T (row norm); real-part functional has norm <= this
        bank_norm = math.sqrt(NPAIR) * np.linalg.norm(T, axis=1)
        R_clean = triad_drift(state(z), T)[0]
        for a in range(M):
            zq = noisy_queries(w.cue_codes[a], N_DRAW)
            Rq = triad_drift(state(zq), T)[0]
            dist = np.linalg.norm(pair_feat(zq) / math.sqrt(NPAIR) - c[a][None, :], axis=1)
            bound = bank_norm[None, :] * dist[:, None]
            lit = np.abs(Rq.real - p[a][None, :])                             # Lean's literal statement: error relative to PAYLOAD a
            free = np.abs(Rq.real - R_clean[a].real[None, :])                  # hypothesis-free: error relative to the noise-free READOUT
            viol_lit_all += int((lit > bound + 1e-12).sum()); viol_free_all += int((free > bound + 1e-12).sum()); tests_all += lit.size
            free_ratio.append((free / bound).ravel()); lit_ratio_all.append((lit / bound).ravel())
    free_ratio, lit_ratio_all = np.concatenate(free_ratio), np.concatenate(lit_ratio_all)
    check("R3 Part 2b (organism's real 24 cues, hypothesis-free form): |R(query) - R(cue a)| <= ||bank|| ||query - cue a|| on every draw",
          viol_free_all == 0, dict(violations=viol_free_all, tests=tests_all, median_ratio=fl(np.median(free_ratio)), max_ratio=fl(free_ratio.max())),
          "0 violations", "deterministic inequality; 1e-12 slack")
    print(f"INFO  Part 2a literal Lean form on NON-orthonormal W1 cues (hypothesis fails; max |Gram - I| = {max(gram_dev):.3f}): "
          f"violations {viol_lit_all}/{tests_all} ({viol_lit_all / tests_all:.3%}); median err/bound {np.median(lit_ratio_all):.3f}, max {lit_ratio_all.max():.3f}")

    n_pass = sum(c["ok"] for c in CHECKS)
    hard_fail = [c["name"] for c in CHECKS if not c["ok"]]
    verdict = "MISMATCH" if hard_fail else "MATCH"
    row = dict(
        lean_module="AddressedBankRobustness",
        lean_decls=["addressedBank_query_error_le", "addressedBank_query_error_zero"],
        organism_symbols=["organism_w1.triad_drift", "organism_w1.triple_moments", "world1.World1.present (kappa=4, 1/3 mask)", "world1.make_bandit_world"],
        check="Dense-organ bank read under the world's own query noise: literal Lean bound on 8 orthonormal pair-feature cues (8 x 200 draws x 16 outputs) "
              "and the hypothesis-free Lipschitz form on the world's 24 non-orthonormal cues (3 seeds x 24 x 200 draws x 16 outputs)",
        verdict=verdict,
        lean_prediction="|<bank,query> - payload a| <= ||bank|| * ||query - cue a|| (orthonormal cues); 0 at query = cue a",
        organism_output=f"Part1: {viol}/{n_tests} violations, median err/bound {fl(np.median(ratios))}; bank norm sqrt120*||T_i|| matches Lean to "
                        f"{fl(np.abs(bank_norm_org - bank_norm_lean).max())}; Part2b (24 real cues): {viol_free_all}/{tests_all} violations, median ratio {fl(np.median(free_ratio))}; "
                        f"Part2a literal-form violations {viol_lit_all}/{tests_all}",
        tolerance="1e-12 absolute slack on a deterministic inequality (float64); 0 violations required",
        test_file=os.path.basename(__file__),
        hypothesis_gaps="The Lean theorem needs an orthonormal cue family; the organism's real cues (24 random-phase cues in the 120-d pair-feature space) have max "
                        f"|complex Gram - I| = {fl(max(gram_dev))}, so <bank,cue a> != payload a and the literal statement is not guaranteed there (observed literal-form violations: "
                        f"{viol_lit_all}/{tests_all}); only the hypothesis-free form is a theorem for them. The bound is a worst-case Lipschitz bound: it is loose "
                        f"(median err/bound {fl(np.median(ratios))} in Part 1) and gives no noise law / accuracy prediction. Real inputs also zero all pair features that touch "
                        "a masked site, so the 'query' moves in norm as well as direction. The organism's answer is a thresholded (phase-only) function of this readout, "
                        "which the bound does not address.",
        notes=f"The organism's drive is exactly the bank-linear functional the theorem bounds (R0: realized bank norm equals Lean's). The inequality is a Cauchy-Schwarz "
              f"identity-level fact, so it cannot fail on a linear read path; its value is confirming that no hidden nonlinearity sits between the world's noisy presentation "
              f"and triad_drift. {n_pass}/{len(CHECKS)} sub-checks pass; runtime {time.time() - t0:.1f}s.",
    )
    with open(os.path.join(os.path.dirname(os.path.abspath(__file__)), f"rows_{row['lean_module']}.json"), "w") as _fh:   # read by ../run_all.py
        json.dump([row], _fh, indent=1)
    print(json.dumps(row))
    return 0


if __name__ == "__main__":
    sys.exit(main())

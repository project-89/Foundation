#!/usr/bin/env python3
"""Lean <-> organism correspondence: Foundation/Rung0_Substrate/ApproximateProtectedRetention.lean

Lean statements (orthonormal protected cues, ideal = regularizedProtectedInnovationUpdate, physical state within norm error epsilon of the ideal):
  abs_priorReadout_sub_le_of_norm_sub_le        : |<physical,q> - <ideal,q>| <= epsilon ||q||
  approximateProtectedRetention(_unit)          : | <physicalAfter, cue a> - <before, cue a> | <= epsilon ||cue a||     (forgetting of a protected readout)
  observedProtectedForgetting_le                : endpoint observation errors add linearly to the forgetting budget
  physicalTargetError_le_regularizedFactor_add  : |target error of the physical write| <= lambda/(||innov||^2+lambda) |error before| + epsilon ||newCue||
  abs_addressedTargetError_sub_le_of_norm_sub_le: the target error moves by at most epsilon ||query||

Organism mapping (CALLED code):
  * FAST STORE (registers): the ideal protected write leaves the protected read path untouched, physical = the learner's real EP register write; with gated engagement
    the effective error epsilon = 0 and forgetting is exactly 0; with quench-only engagement epsilon = ||dC||_F > 0 and the Lean bound |dE| <= (1/2) epsilon ||M|| must hold.
  * DENSE STORE (T): ideal = the Lean ridge-protected-innovation update for the replayed cue; physical = learners_v08._sleep_v08 (the organism's real EP replay write).
    epsilon := ||T_physical - T_ideal(lambda)||, the implementation error of the real write against the closest ridge-protected ideal.
Run:  python test_ApproximateProtectedRetention.py   (exit 0 whenever the run completes, nonzero on a crash; verdicts are compared by ../run_all.py; last stdout line = JSON row)
"""
import os, sys, json, math, time, copy
for _v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "VECLIB_MAXIMUM_THREADS", "MKL_NUM_THREADS"):
    os.environ.setdefault(_v, "1")
sys.dont_write_bytecode = True
import pathlib  # noqa: E402
SNAP = os.environ.get("NURSERY_SNAPSHOT") or str(pathlib.Path(__file__).resolve().parents[2])   # <repo>/experiments/lm_core/nursery_gate_v0 (this suite lives in <nursery>/lean_correspondence/<group>/)
sys.path[:0] = [SNAP + "/v09", SNAP + "/v08", SNAP + "/two_system", SNAP + "/w1", SNAP]
import numpy as np  # noqa: E402

CHECKS = []


def check(name, ok, observed, predicted, tol, note="", soft=False):
    CHECKS.append(dict(name=name, ok=bool(ok), observed=observed, predicted=predicted, tol=tol, note=note, soft=soft))
    print(("PASS " if ok else ("WARN " if soft else "FAIL ")) + f"{name}  observed={observed}  predicted={predicted}  tol={tol}" + (f"  [{note}]" if note else ""), flush=True)
    return bool(ok)


def fl(x, nd=6):
    x = float(x)
    return float(np.round(x, nd)) if abs(x) > 1e-3 or x == 0 else float(f"{x:.3e}")


import organism_w1 as ow  # noqa: E402
from organism_w1 import IU, JU, P, L, triad_drift, triple_moments, project_T, pair_moments  # noqa: E402
import gate_v013 as G13  # noqa: E402
import learners_v010_dev as V  # noqa: E402
import learners_v08 as LV  # noqa: E402
from learners_2s import organ_off  # noqa: E402
from world1 import make_bandit_world  # noqa: E402

v05 = ow.v05
N_BODY, NPAIR = 64, 120


def st(zz, yy=None):
    w = np.zeros(zz.shape[:-1] + (N_BODY,), complex)
    w[..., P] = zz
    if yy is not None:
        w[..., L] = yy
    return w


def feat(cue, mask):
    z = np.where(mask, np.exp(1j * cue), 0.0)
    return z[..., IU] * z[..., JU]


def ip(A, B):
    return float(np.real(np.sum(np.conj(A) * B)))


def main():
    t0 = time.time()
    rng = np.random.default_rng(20261027)
    world = make_bandit_world(101)
    codes = world.action_codes

    # ================================================================== FAST STORE: registers
    org, lr = G13.build(G13.CAND, "native", 101, 0)
    regs = lr._regs(org)
    lr.last_use = np.zeros(len(regs), int)
    Bn = lr.reps
    full = np.ones((1, 16), bool)
    b_ = org.body
    mu_v, g_v, s_v = v05.mu_g_vectors(b_)
    modidx = b_.module_index()

    def mu(w, gated):
        return lr.engage(org, regs, w) if gated else V.V010z4.engage(lr, org, regs, w)

    def cw(w, c, n_writes=3):
        a = int(world.rule[c])
        cb, mb = np.repeat(world.cue_codes[c][None, :], Bn, 0), np.repeat(full, Bn, 0)
        r = np.random.default_rng(10 * w + 1)
        with organ_off(org):
            free, _ = V.langevin(ow.init_state(r, Bn, org.N), org, r, V.STEPS, cb, mb, mu_extra=mu(w, True))
            lr.n_acc[w] = 0
            lr.crm_key(org, free, regs[w], w)
            lr.carved[w] = True
            for k in range(n_writes):
                r2 = np.random.default_rng(100 * w + k)
                free, _ = V.langevin(ow.init_state(r2, Bn, org.N), org, r2, V.STEPS, cb, mb, mu_extra=mu(w, True))
                org.rng = np.random.default_rng(1000 * w + k)
                lr.write(org, free, regs[w], cb, mb, codes[a], +1.0, mu(w, True))

    def read_state(Cmat, w, c, gated):
        saved = org.C
        org.C = Cmat
        try:
            r = np.random.default_rng(777)
            cb, mb = np.repeat(world.cue_codes[c][None, :], Bn, 0), np.repeat(full, Bn, 0)
            with organ_off(org):
                fin, _ = V.langevin(ow.init_state(r, Bn, org.N), org, r, org.phys.query_steps, cb, mb, mu_extra=mu(w, gated))
            return fin
        finally:
            org.C = saved

    cw(0, 0)
    C_after_A = org.C.copy()
    fin_A = read_state(C_after_A, 0, 0, True)
    cw(1, 1)
    C_after_B = org.C.copy()
    dC = C_after_B - C_after_A
    # gated: epsilon (what A's read path sees) is exactly zero, forgetting exactly zero
    def gate_matrix(Cmat, w):                                           # the coupling matrix A's engaged gated read actually uses
        gu = np.concatenate([regs[m] for m in range(len(regs)) if m != w])
        Cg = Cmat.copy(); Cg[gu, :] = 0.0; Cg[:, gu] = 0.0
        return Cg
    eps_gated = np.linalg.norm(gate_matrix(C_after_B, 0) - gate_matrix(C_after_A, 0))
    s0, s1 = read_state(C_after_A, 0, 0, True), read_state(C_after_B, 0, 0, True)
    forget_gated = np.abs(s1 - s0).max()
    check("F1 FAST STORE, gated engagement: epsilon (change of the coupling A's read path sees) = 0, and the protected readout's forgetting is exactly 0 (bound epsilon*||c|| = 0 attained)",
          eps_gated == 0.0 and forget_gated == 0.0, dict(epsilon=fl(eps_gated), max_state_change=fl(forget_gated)), dict(epsilon=0.0, forgetting=0.0), "exact (bit-identical settle)")
    # quench-only: epsilon = ||dC||_F; Lean bound on the energy readout of A's configuration
    Ma = pair_moments(fin_A[None])
    mask_w = org.mask
    def energy(w, Cm):
        return v05.energy(w, Cm, mu_v, g_v, s_v, b_.lam, modidx, b_.modules)
    dE = float(np.mean(energy(fin_A, C_after_B) - energy(fin_A, C_after_A)))
    eps_q = float(np.linalg.norm(dC))
    bound_q = 0.5 * eps_q * float(np.linalg.norm(Ma))                  # |dE| <= (1/2) ||dC||_F ||M(w)||_F   (Cauchy-Schwarz in the coupling space)
    check("F2 FAST STORE, quench-only read (full coupling visible): Lean bound |energy readout change| <= epsilon ||code|| holds with epsilon = ||dC||_F", abs(dE) <= bound_q + 1e-12,
          dict(forgetting=fl(abs(dE)), bound=fl(bound_q), slack_ratio=fl(abs(dE) / bound_q)), "<= bound", "deterministic inequality; the bound is ~%dx loose because the write is support-disjoint from A's code" % int(round(bound_q / max(abs(dE), 1e-12))))

    # ================================================================== DENSE STORE: sleep write vs the closest ridge-protected ideal
    org0, lr0 = G13.build(G13.CAND, "native", 101, 0)
    A = world.cues("A")
    feats = []
    for c in A:
        cn, mk = world.present(c, rng, 24)
        feats.append(st(np.where(mk, np.exp(1j * cn), 0.0), np.exp(1j * codes[world.rule[c]])[None, :]))
    X = triple_moments(np.concatenate(feats)[None])
    org0.T = project_T(0.1 * X / np.abs(X).max(), org0.t_cap, org0.t_scope)
    T_before = org0.T.copy()
    Bc = 6
    cn, mk = world.present(Bc, rng, 8)
    lr0.archive = [{"cue": cn[i].copy(), "mask": mk[i].copy(), "action": int(world.rule[Bc]), "reg": 0} for i in range(8)]
    lr0.s_replay, lr0.commit_tol, lr0.kappa_T = 4, 10.0, 0.0
    org0.rng = np.random.default_rng(31337)
    LV._sleep_v08(lr0, org0, world)
    T_phys = org0.T.copy()

    z = np.exp(1j * world.cue_codes[:24])
    g = np.conj(z[:, IU] * z[:, JU]) / math.sqrt(NPAIR)                  # unit readout functionals
    Qm, _ = np.linalg.qr(g[:6].T)
    e_k = Qm[:, :6].T                                                    # orthonormal protected family (rows)
    gn = g[Bc]
    innov = gn - (np.conj(e_k) @ gn) @ e_k
    E = float(np.vdot(innov, innov).real)
    target = np.exp(1j * codes[world.rule[Bc]]) / math.sqrt(NPAIR)       # target in unit-cue readout units
    r_before = triad_drift(st(z[Bc][None]), T_before)[0][0] / math.sqrt(NPAIR)
    err_before = target - r_before

    def ideal(lam):
        return T_before + (err_before / (E + lam))[:, None] * innov[None, :]

    best = None
    for lam in np.logspace(-4, 3, 36):
        eps_rows = np.linalg.norm(T_phys - ideal(lam), axis=1)         # per output unit (the Lean norm is on one state vector = one T row)
        e_F = float(np.linalg.norm(T_phys - ideal(lam)))
        if best is None or e_F < best[0]:
            best = (e_F, float(lam), eps_rows)
    eps_F, lam_best, eps_rows = best
    dT = T_phys - T_before
    print(f"INFO  dense store: ||physical write||_F = {np.linalg.norm(dT):.3f}; closest ridge-protected ideal at lambda={lam_best:.3g} has epsilon = {eps_F:.3f} "
          f"({eps_F / np.linalg.norm(dT):.2f} of the write); innovation energy E = {E:.3f}")
    # forgetting of each protected readout (orthonormal family e_k and the original unit cue functionals), per output row
    R_unit = lambda Tm, vec: Tm @ np.conj(vec)                          # <vec, t> with vec a protected unit functional: sum_p conj(vec_p) t_p ... (rows t)
    worst_ratio, worst_ratio_orig = 0.0, 0.0
    for i in range(16):
        for k in range(6):
            f_ = abs(np.vdot(e_k[k], T_phys[i] - T_before[i]))
            worst_ratio = max(worst_ratio, f_ / max(eps_rows[i], 1e-300))
        for a in range(6):
            f_ = abs(np.vdot(g[a], T_phys[i] - T_before[i]))
            worst_ratio_orig = max(worst_ratio_orig, f_ / max(eps_rows[i], 1e-300))
    check("F3 approximateProtectedRetention_unit on the organism's real dense write: |forgetting of every protected unit readout| <= epsilon (epsilon = distance to the ridge ideal), all 16 outputs x 6 cues",
          worst_ratio <= 1.0 + 1e-9 and worst_ratio_orig <= 1.0 + 1e-9, dict(max_forgetting_over_epsilon_orthonormal=fl(worst_ratio), max_over_original_cues=fl(worst_ratio_orig)), "<= 1",
          "deterministic inequality (Cauchy-Schwarz); ratio near 1 means the bound is tight for this write")
    # target-error form
    err_phys = target - triad_drift(st(z[Bc][None]), T_phys)[0][0] / math.sqrt(NPAIR)
    factor = lam_best / (E + lam_best)
    lhs = np.abs(err_phys)
    rhs = factor * np.abs(err_before) + eps_rows * 1.0                  # epsilon * ||newCue|| with ||newCue|| = 1 (unit functional)
    check("F4 physicalTargetError_le_regularizedFactor_add: |target error after the physical write| <= lambda/(E+lambda)|error before| + epsilon||newCue||, per output unit",
          bool((lhs <= rhs + 1e-12).all()), dict(max_lhs_over_rhs=fl((lhs / rhs).max()), lambda_=fl(lam_best), factor=fl(factor)), "<= 1", "deterministic inequality")
    print(f"INFO  measured new-cue error after the physical write: mean |err| {lhs.mean():.4f} vs before {np.abs(err_before).mean():.4f}; ridge factor at lambda={lam_best:.3g} is {factor:.3f}; "
          f"epsilon-term mean {eps_rows.mean():.3f}")

    n_pass = sum(c["ok"] for c in CHECKS)
    hard_fail = [c["name"] for c in CHECKS if not c["ok"] and not c.get("soft")]
    verdict = "MISMATCH" if hard_fail else "PARTIAL"   # independent audit: the inequalities are Cauchy-Schwarz facts that hold for any write
    row = dict(
        lean_module="ApproximateProtectedRetention",
        lean_decls=["abs_priorReadout_sub_le_of_norm_sub_le", "approximateProtectedRetention", "approximateProtectedRetention_unit", "observedProtectedForgetting_le",
                    "abs_addressedTargetError_sub_le_of_norm_sub_le", "physicalTargetError_le_regularizedFactor_add", "observedTargetError_le_regularizedFactor_add"],
        organism_symbols=["learners_2s.TwoSystemEP.write + learners_v011_dev.V011d.engage (register store)", "v05.energy / organism_w1.pair_moments", "learners_v08._sleep_v08 (dense-store EP replay write)",
                          "organism_w1.triad_drift / triple_moments"],
        check="Register store: epsilon = 0 under gated engagement (forgetting exactly 0) and the energy-readout bound under quench-only engagement; dense store: epsilon = distance of the organism's "
              "real sleep write to the closest Lean ridge-protected ideal, then |forgetting| <= epsilon for all protected readouts and the target-error bound",
        verdict=verdict,
        lean_prediction="|<physicalAfter,cue a> - <before,cue a>| <= epsilon ||cue a||; |target error after| <= lambda/(E+lambda)|error before| + epsilon ||newCue||",
        organism_output=f"registers/gated: epsilon {fl(eps_gated)}, forgetting {fl(forget_gated)}; quench-only: forgetting {fl(abs(dE))} <= bound {fl(bound_q)}; dense store: epsilon {fl(eps_F)} "
                        f"({eps_F / np.linalg.norm(dT):.2f} of the write, lambda*={lam_best:.3g}), max forgetting/epsilon {fl(worst_ratio)} (<=1), target-error bound ratio {fl((lhs / rhs).max())} (<=1)",
        tolerance="exact 0.0 for gated registers; 1e-9 slack on deterministic Cauchy-Schwarz inequalities",
        test_file=os.path.basename(__file__),
        hypothesis_gaps="The inequalities are Cauchy-Schwarz facts and hold for any state pair, so they cannot fail; what the check adds is the organism's actual epsilon: exactly 0 for the "
                        "segregated store under gated engagement (retention is exact, not merely bounded) and a LARGE epsilon (a sizeable fraction of the write) for the dense store, whose real write is not "
                        "close to any ridge-protected ideal. The theorem requires the protected cues to be orthonormal and the ideal to be the exact ridge update; the organism's protected "
                        "readout is a settled, thresholded answer and its committed memories are noisy masked presentations. observedProtectedForgetting_le (observation errors) is NOT exercised: the "
                        "organism's observable (decoded accuracy over few settles) is not a bounded-error observation of the linear readout.",
        notes=f"The bound is not predictive for the organism: for registers it is loose by orders of magnitude (the exact statement is epsilon = 0), for the dense store epsilon is of the order of the write itself. "
              f"The useful quantity is epsilon: it measures how far the real sleep write is from a protected write ({eps_F / np.linalg.norm(dT):.2f} of its size). "
              "VERDICT NOTE (independent audit): PARTIAL, not MATCH -- the inequality rows rest on Cauchy-Schwarz facts that hold for any write (mutation: random noise in the dense write still passes). "
              f"{n_pass}/{len(CHECKS)} sub-checks pass; runtime {time.time() - t0:.1f}s.",
    )
    with open(os.path.join(os.path.dirname(os.path.abspath(__file__)), f"rows_{row['lean_module']}.json"), "w") as _fh:   # read by ../run_all.py
        json.dump([row], _fh, indent=1)
    print(json.dumps(row))
    return 0


if __name__ == "__main__":
    sys.exit(main())

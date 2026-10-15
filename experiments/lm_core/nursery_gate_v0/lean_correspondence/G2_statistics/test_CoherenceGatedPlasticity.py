#!/usr/bin/env python3
"""Lean <-> organism correspondence check for Foundation/Rung0_Substrate/CoherenceGatedPlasticity.lean.

Lean claims (a coupling that phase-locks to its accumulated drive Z = sum_b w_b u_b, keeps W = sum w_b and V = sum w_b r_b, strength = max(0, |Z| - rho V)):
  projection_le_resultant   sum_b w_b Re(u_b conj v) <= ||sum_b w_b u_b||  for every unit v
  locked_projection         at v = Z/|Z| the projection is exactly |Z| (a phase-locked coupling feels the full resultant)
  drift_pos_iff             0 < |Z| - rho V  <=>  rho (V/W) < |Z|/W : the growth sign IS the consistency criterion C = |Z|/W > rho C_max
  noisy_unanimous_resultant_ge   votes e^{i eps_b} v give a resultant >= sum_b w_b cos eps_b
  (the Lean SCOPE: averaged dynamics only; no statement on which entries carry the rule or on how the body measures the drives.)

Organism code exercised (imported, not re-implemented):
  learners_v092.cgp_organ       rectified-margin coherence-gated plasticity over block drives: Z = sum w U, W = sum w, C = |Z|/W,
                                N_eff = W^2/sum w^2, margin = max(0, C - rho*(N_eff)), phase arg Z, scaled to max |T| = S_T  (V013d: TwoSystemV092.sleep)
  learners_v091.rho_star, S_T
The organism's rule is the V = W (C_max = 1, 'exact rho*') member of the Lean family; the noise-lowered V < W variant was a dev probe (D18) and was rejected.
The Lean-side prediction is computed independently from the Lean formulas (Z, W, V, rho*, margin) on the same synthetic block drives.

Run:  .venv/bin/python test_CoherenceGatedPlasticity.py     (deterministic, ~5 s)
Exit 0 whenever the run completes (verdicts are compared against expected_verdicts.json by ../run_all.py), nonzero on a crash.  Last stdout line is a one-line JSON summary.
"""
import os, sys, json, math, time
for _v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "VECLIB_MAXIMUM_THREADS", "MKL_NUM_THREADS"):
    os.environ.setdefault(_v, "1")
sys.dont_write_bytecode = True
import pathlib  # noqa: E402
SNAP = os.environ.get("NURSERY_SNAPSHOT") or str(pathlib.Path(__file__).resolve().parents[2])   # <repo>/experiments/lm_core/nursery_gate_v0 (this suite lives in <nursery>/lean_correspondence/<group>/)
OUT = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(SNAP, "v09"))          # same pattern as v09/gate_v013.py and v09/probe_*.py
import numpy as np  # noqa: E402
import learners_v091 as L91  # noqa: E402
import learners_v092 as L92  # noqa: E402
import learners_v013_dev as V13  # noqa: E402

MODULE = "CoherenceGatedPlasticity"
TEST_FILE = "test_CoherenceGatedPlasticity.py"
ROWS = []
S_T = L91.S_T


_SYMBOL_FILES = [("organism_w1.v05.energy", "v05/organism.py:energy"), ("organism_w1", "w1/organism_w1.py"),
                 ("learners_v010_dev", "v09/learners_v010_dev.py"), ("learners_v011_dev", "v09/learners_v011_dev.py"),
                 ("learners_v012_dev", "v09/learners_v012_dev.py"), ("learners_v013_dev", "v09/learners_v013_dev.py"),
                 ("learners_v093_dev", "v09/learners_v093_dev.py"), ("learners_v091", "v09/learners_v091.py"),
                 ("learners_v092", "v09/learners_v092.py"), ("learners_v09", "v09/learners_v09.py"),
                 ("learners_v08", "v08/learners_v08.py"), ("learners_w1", "w1/learners_w1.py"), ("learners_2s", "two_system/learners_2s.py"),
                 ("world1", "world1.py"), ("gate_v013", "v09/gate_v013.py"), ("v05.organism", "v05/organism.py")]


def _sym(sym):
    """Render 'module.Class.method (note)' as 'dir/file.py:Class.method (note)' (paths relative to experiments/lm_core/nursery_gate_v0/)."""
    for mod, path in _SYMBOL_FILES:
        if sym == mod or sym.startswith(mod + ".") or sym.startswith(mod + " "):
            rest = sym[len(mod):]
            if mod == "organism_w1.v05.energy":
                return path + rest
            return path + (":" + rest[1:] if rest.startswith(".") else rest)
    return sym


def add(**kw):
    kw.setdefault("lean_module", MODULE)
    kw.setdefault("test_file", TEST_FILE)
    kw["organism_symbols"] = [_sym(x) for x in kw["organism_symbols"]]
    ROWS.append(kw)
    return kw


def rho_lean_arr(Neff):
    """rho*(N_eff) = (1+sqrt((N-1)^2+1)/N)/2 for N_eff >= 2 (ConsistencyThreshold midpoint), 2.0 (never) below."""
    N = np.maximum(Neff, 2.0)
    return np.where(Neff >= 2.0, 0.5 * (1.0 + np.sqrt((N - 1.0) ** 2 + 1.0) / N), 2.0)


def lean_side(X, Wb, V_scale=None):
    """Z, W, V, N_eff, C, margin from the Lean formulas.  V_scale (B,E) gives per-block reliabilities r_b for the general Lean form; None => V = W."""
    X = np.stack(X); Wb = np.stack(Wb)
    U = X / np.abs(X)
    W = Wb.sum(0); Z = (Wb * U).sum(0)
    V = W if V_scale is None else (Wb * np.stack(V_scale)).sum(0)
    Neff = W ** 2 / (Wb ** 2).sum(0)
    rho = rho_lean_arr(Neff)
    margin = np.maximum(0.0, np.abs(Z) - rho * V) / W                  # drift/W (drift = |Z| - rho V)
    return U, Wb, Z, W, V, Neff, rho, margin


def make_drives(rng, B, E, noise_hi=1.2):
    theta = rng.uniform(-np.pi, np.pi, E)
    s = rng.uniform(0.0, noise_hi, E)
    eps = s[None, :] * rng.standard_normal((B, E))
    r = 0.2 + 3.0 * rng.random((B, E))
    X = [r[b] * np.exp(1j * (theta + eps[b])) for b in range(B)]
    Wb = [0.1 + 2.9 * rng.random(E) for _ in range(B)]
    return X, Wb, theta, eps


# ------------------------------------------------------------------------------------------------------------------
def check_locked_projection():
    rng = np.random.default_rng([101, 21])
    X, Wb, _, _ = make_drives(rng, 6, 4000)
    T = L92.cgp_organ(X, Wb)
    U, Wm, Z, W, V, Neff, rho, margin = lean_side(X, Wb)
    kept = margin > 0
    Tpred = np.where(kept, S_T * (margin / margin.max()) * np.exp(1j * np.angle(Z)), 0.0)
    e_T = float(np.max(np.abs(T - Tpred)))
    # locked projection: the organism's own coupling phase gives sum_b w_b Re(u_b conj v) = |Z|
    v_org = np.exp(1j * np.angle(T[kept]))
    proj_org = (Wm[:, kept] * np.real(U[:, kept] * np.conj(v_org)[None, :])).sum(0)
    e_lock = float(np.max(np.abs(proj_org - np.abs(Z[kept]))))
    # projection_le_resultant: random unit directions and a fine phase grid never exceed |Z|; the organism's phase attains the grid maximum
    worst_excess = -1.0
    n_dir = 0
    for _ in range(40):
        v = np.exp(1j * rng.uniform(-np.pi, np.pi, kept.sum()))
        p = (Wm[:, kept] * np.real(U[:, kept] * np.conj(v)[None, :])).sum(0)
        worst_excess = max(worst_excess, float(np.max(p - np.abs(Z[kept])))); n_dir += 1
    grid = np.linspace(-np.pi, np.pi, 3601)
    sub = np.flatnonzero(kept)[:300]
    argmax_gap = 0.0
    for e in sub:
        p = (Wm[:, e][:, None] * np.real(U[:, e][:, None] * np.conj(np.exp(1j * grid))[None, :])).sum(0)
        worst_excess = max(worst_excess, float(p.max() - np.abs(Z[e])))
        argmax_gap = max(argmax_gap, abs(float(np.angle(np.exp(1j * (grid[p.argmax()] - np.angle(T[e])))))))
    ok = e_T < 1e-12 and e_lock < 1e-12 and worst_excess < 1e-12 and argmax_gap < 2 * math.pi / 3600 * 1.01
    add(lean_decls=["projection_le_resultant", "locked_projection"],
        organism_symbols=["learners_v092.cgp_organ", "learners_v091.S_T"],
        check=f"cgp_organ on 6 blocks x 4000 random complex drives with random positive weights ({int(kept.sum())} entries survive the gate): output equals the independent Lean-side "
              "S_T*max(0,|Z|/W-rho*(N_eff))*e^{i arg Z}/max; the organism's coupling phase makes the projected drive exactly |Z|; no phase (40 random v per entry, 3600-point grid on 300 entries) exceeds |Z|.",
        verdict="MATCH" if ok else "MISMATCH",
        lean_prediction="coupling phase = arg Z (locked); projected drive there = |Z| = max over unit v of sum w Re(u conj v)",
        organism_output=f"max|T_org - T_Lean|={e_T:.1e}; max| projection(arg T) - |Z| |={e_lock:.1e}; max excess of any projection over |Z|={worst_excess:.1e}; "
                        f"grid argmax equals arg T within {argmax_gap:.1e} rad (grid step {2 * math.pi / 3600:.1e})",
        tolerance="1e-12 absolute (float64 sums of 6 phasors); grid argmax within one grid step 1.7e-3 rad",
        hypothesis_gaps="Lean: averaged (cycle-mean) dynamics, coupling treated as a phase oscillator entrained by replay. Organism: the closed form is computed once per sleep from "
                        "K_REPLAY-averaged body-measured drives (body_drive) and written as a static T_rule; no per-coupling dynamics run in the registered code. OUTSIDE the "
                        "unanimous/Z4 setting (arbitrary complex drives, random weights) the identities still hold to 1e-12 because they are closed-form.",
        notes="The registered organ takes exactly the Lean locked phase and the rectified-margin magnitude; the output normalisation (max |T| = S_T = 0.1) is a global rescale the Lean "
              "does not model (LocalCGP in learners_v093_dev removes it but is dev-only).")
    return ok


def boundary_delta(N):
    """Angle Delta* at which N equal-weight unit votes with ONE rotated by Delta have C = rho*(N)."""
    rho = float(L91.rho_star(N))
    cosd = (N * N * rho * rho - (N - 1) ** 2 - 1) / (2.0 * (N - 1))
    return math.acos(cosd)


def check_drift_sign():
    rng = np.random.default_rng([101, 22])
    X, Wb, _, eps = make_drives(rng, 6, 6000)
    T = L92.cgp_organ(X, Wb)
    U, Wm, Z, W, V, Neff, rho, margin = lean_side(X, Wb)
    support_org = np.abs(T) > 0
    sign_lean = (np.abs(Z) - rho * V) > 0                               # 0 < |Z| - rho V   with V = W
    c_form = rho * (V / W) < np.abs(Z) / W                                # rho C_max < C     (the equivalent form in drift_pos_iff)
    near = float(np.min(np.abs(np.abs(Z) - rho * V) / W))
    ok_support = bool(np.array_equal(support_org, sign_lean)) and bool(np.array_equal(sign_lean, c_form))
    # boundary flips at the exact angle for N = 2..8 equal-weight votes (one rotated by Delta)
    flips_ok = True
    deltas = {}
    for N in range(2, 9):
        d = boundary_delta(N); deltas[N] = round(math.degrees(d), 3)
        for sgn, expect in ((-1, True), (+1, False)):
            ang = d + sgn * 1e-5
            vot = [np.array([1.0 + 0j])] * (N - 1) + [np.array([np.exp(1j * ang)])]
            ref = [np.array([1.0 + 0j])] * N                                 # a second, unanimous entry sets the normalisation so T != 0 resolves
            Xs = [np.concatenate([vot[b], ref[b]]) for b in range(N)]
            Ws = [np.ones(2) for _ in range(N)]
            T1 = L92.cgp_organ(Xs, Ws)
            flips_ok &= (bool(abs(T1[0]) > 0) is expect) and bool(abs(T1[1]) > 0)
    # N_eff < 2: a unanimous entry is not kept (hypothesis boundary m <= W/2)
    T2 = L92.cgp_organ([np.array([1.0 + 0j, 1.0 + 0j]), np.array([1.0 + 0j, 1.0 + 0j])], [np.array([10.0, 1.0]), np.array([1.0, 1.0])])
    low_neff_abstain = bool(abs(T2[0]) == 0.0) and bool(abs(T2[1]) > 0)         # entry 0: weights (10,1) => N_eff=1.2 abstains; entry 1: (1,1) => kept
    # what the Lean's GENERAL form (V < W) would add for noisy unanimous votes: reliabilities r = E cos eps = exp(-sigma^2/2) (independent Lean-side)
    sigma = 0.5
    N = 6; E = 20000
    eps6 = sigma * rng.standard_normal((N, E)); th = rng.uniform(-np.pi, np.pi, E)
    X6 = [np.exp(1j * (th + eps6[b])) for b in range(N)]; W6 = [np.ones(E) for _ in range(N)]
    T6 = L92.cgp_organ(X6, W6)
    r_b = [np.full(E, math.exp(-sigma ** 2 / 2)) for _ in range(N)]
    _, _, Z6, Wt6, Vgen, Ne6, rho6, margin_gen = lean_side(X6, W6, V_scale=r_b)
    kept_reg = float((np.abs(T6) > 0).mean()); kept_gen = float((margin_gen > 0).mean())
    ok = ok_support and flips_ok and low_neff_abstain
    add(lean_decls=["drift_pos_iff"],
        organism_symbols=["learners_v092.cgp_organ", "learners_v091.rho_star", "learners_v092.site_reliability"],
        check="(a) support of cgp_organ on 6000 random entries equals {|Z| - rho*(N_eff) W > 0} = {rho (V/W) < |Z|/W} with V = W; (b) at the exact boundary angle Delta*(N) "
              "(N=2..8 equal-weight votes, one rotated) the entry is kept at Delta*-1e-5 and dropped at Delta*+1e-5; (c) N_eff<2 abstains; "
              "(d) what the Lean general form (V<W, V = sum w E cos eps) would keep for noisy unanimous votes vs the registered V = W rule.",
        verdict="MATCH" if ok else "MISMATCH",
        lean_prediction="entry grows (nonzero strength) iff C = |Z|/W > rho*(N_eff) C_max; the organism's C_max = 1",
        organism_output=f"support equal in all 6000 entries: {ok_support} (closest entry to the boundary: |C-rho|={near:.1e}); boundary flips exact for N=2..8 at Delta*(deg)={deltas}: {flips_ok}; "
                        f"N_eff<2 abstains while an equal-weight pair is kept: {low_neff_abstain}; noisy unanimous votes (N=6, sigma={sigma} rad): registered V=W keeps {kept_reg:.3f}, "
                        f"Lean general form with V = sum w e^(-sigma^2/2) would keep {kept_gen:.3f}",
        tolerance="support/sign exact (no entry within 1e-9 of the boundary); boundary offset 1e-5 rad",
        hypothesis_gaps="(i) The organism implements ONLY V = W (reliability enters through the vote weights w_b = r_j r_k, not through a separate V integrator). The noise-lowered "
                        "rule |Z| > rho V (V<W) is covered by the Lean theorem but exists only as dev probe D18 and was rejected (spurious entries admitted). "
                        "(ii) Averaged dynamics: no finite-sleep or stochastic-approximation statement, as the Lean says.",
        notes=(f"A derived angular reading, checked at the boundary: with the zero-parameter threshold a LONE dissenting stimulus is tolerated up to Delta* = {deltas[2]:.1f} deg (N=2) ... "
               f"{deltas[8]:.1f} deg (N=8), limit 60 deg as N->inf (cos Delta* -> 1/2), i.e. essentially N-independent: two equal-weight stimuli must agree within {deltas[2]:.1f} deg for an "
               "entry to survive. The exact-rho* decision (V=W) vetoes most noisy unanimous entries that the Lean's V-form would keep (numbers above); that is the design choice recorded in D18, "
               "not a Lean violation."))
    return ok


def check_noisy_unanimous():
    rng = np.random.default_rng([101, 23])
    table = []
    implication_ok = True
    bound_ok = True
    n_suff = n_suff_kept = 0
    slack = []
    E = 20000
    sigmas = (0.0, 0.1, 0.2, 0.3, 0.4, 0.5, 0.7, 1.0)
    for N in (3, 5, 10):
        for equal in (True, False):
            for sg in sigmas:
                w = np.ones(N) if equal else rng.uniform(0.2, 2.0, size=N)
                th = rng.uniform(-np.pi, np.pi, E)
                eps = sg * rng.standard_normal((N, E))
                X = [(0.2 + 3.0 * rng.random(E)) * np.exp(1j * (th + eps[b])) for b in range(N)]
                Wb = [np.full(E, w[b]) for b in range(N)]
                T = L92.cgp_organ(X, Wb)
                Wsum = w.sum(); Neff = Wsum ** 2 / (w ** 2).sum()
                rho = float(rho_lean_arr(np.array(Neff)))
                Lb = (w[:, None] * np.cos(eps)).sum(0) / Wsum                     # Lean lower bound on C  (noisy_unanimous_resultant_ge)
                Cx = np.abs((w[:, None] * np.exp(1j * eps)).sum(0)) / Wsum         # actual C = |Z|/W
                bound_ok &= bool(np.all(Cx >= Lb - 1e-12))
                kept = np.abs(T) > 0
                suff = Lb > rho
                n_suff += int(suff.sum()); n_suff_kept += int((kept & suff).sum())
                implication_ok &= bool(np.all(kept[suff]))
                if sg > 0:
                    slack.append(float(np.mean(Cx - Lb)))
                if equal:
                    table.append(dict(N=N, sigma=sg, kept=round(float(kept.mean()), 3), rho_star=round(rho, 4), mean_C=round(float(Cx.mean()), 4), mean_lean_bound=round(float(Lb.mean()), 4)))
    # tolerance: sigma at which half of the unanimous noisy entries are kept (linear interpolation on the grid), per N
    half = {}
    for N in (3, 5, 10):
        rows = [r for r in table if r["N"] == N]
        half[N] = None
        for a, b in zip(rows[:-1], rows[1:]):
            if a["kept"] >= 0.5 > b["kept"]:
                half[N] = round(a["sigma"] + (a["kept"] - 0.5) / (a["kept"] - b["kept"]) * (b["sigma"] - a["sigma"]), 3)
                break
    ok = bound_ok and implication_ok
    add(lean_decls=["noisy_unanimous_resultant_ge"],
        organism_symbols=["learners_v092.cgp_organ", "learners_v092.site_reliability (the reliability weights w_b = r_j r_k that realise the Lean cos(eps) discount)"],
        check=f"N=3,5,10 blocks (equal and random weights) x sigma in {list(sigmas)} rad: unanimous direction per entry with Gaussian vote-phase errors, {E} entries each. "
              "(a) |Z|/W >= sum w cos eps / W for every entry; (b) every entry whose Lean lower bound exceeds rho*(N_eff) is kept by cgp_organ (sufficient condition); "
              "(c) kept fraction vs sigma (the noise tolerance of the registered rule).",
        verdict="MATCH" if ok else "MISMATCH",
        lean_prediction="C >= sum w cos eps/W; hence cos-bound > rho*(N_eff) guarantees the entry is kept; vetoing begins when the mean cosine falls to rho* (N_eff=10: rho*=0.953, e^(-sigma^2/2)=rho* at sigma=0.31 rad)",
        organism_output=f"bound holds on every entry: {bound_ok}; sufficient-condition entries kept {n_suff_kept}/{n_suff}; mean slack of the Lean bound C - L = {np.mean(slack):.4f}; "
                        f"vote-phase noise sigma (rad) at which half of unanimous entries survive, by N: {half}; kept fraction of unanimous entries at sigma = 0.2/0.3/0.5/0.7 rad: "
                        + "; ".join(f"N={N}: " + "/".join(str(next(r['kept'] for r in table if r['N'] == N and r['sigma'] == sg)) for sg in (0.2, 0.3, 0.5, 0.7)) for N in (3, 5, 10))
                        + " (full table in rows_CoherenceGatedPlasticity.json: detail)",
        detail=table,
        tolerance="1e-12 on the inequality; implication exact",
        hypothesis_gaps="Lean: unanimity with phase noise e^{i eps_b} v, deterministic weights. Organism: vote noise is whatever the body-measured drives carry (not Gaussian, "
                        "correlated across entries sharing sites); the weights w_b = r_j r_k are estimated reliabilities. The bound is a one-sided sufficient certificate (mean slack "
                        "shown), not the organism's decision rule. OUTSIDE the hypotheses (non-unanimous, i.e. real dissent) the Lean bound says nothing and the check is not applicable.",
        notes="Quantifies the 'veto by noise' scope limit of ConsistencyThreshold: the registered rule keeps a noisy unanimous entry only when its resultant ratio beats rho*(N_eff); "
              "Lean's bound turns that into a checkable sufficient condition (mean cos eps > rho*). PROVENANCE: the lemma was added after the organism hit the failure "
              "(DERIVATION_MAP post-hoc seed 34: 'extend ConsistencyThreshold with a noisy-vote bound'), so it formalises and explains the v0.9.2 reliability weighting; it did not "
              "precede it.")
    return ok


def check_local_realisation():
    in_mro = any(getattr(c, "__module__", "") == "learners_v093_dev" for c in V13.V013d.__mro__)
    import learners_v093_dev as D  # dev-only module, imported only to cite its LocalCGP
    local_exists = hasattr(D, "LocalCGP")
    add(lean_decls=["drift_pos_iff", "projection_le_resultant"],
        organism_symbols=["learners_v093_dev.LocalCGP.sleep (persistent integrators _Z, _W; dev)", "learners_v092.TwoSystemV092.sleep (registered: closed-form cgp_organ)"],
        check="static: is the coupling's local integrator dynamics (Z += w u, W += w, strength = rectified margin) present in the REGISTERED candidate V013d's class chain?",
        verdict="NOT_IMPLEMENTED",
        lean_prediction="each organ coupling keeps integrators Z, W (V) across replay and its strength follows the averaged drift |Z| - rho V",
        organism_output=f"learners_v093_dev in V013d.__mro__ modules: {in_mro}; LocalCGP defined in the dev module: {local_exists}; V013d.sleep resolves to TwoSystemV092.sleep, "
                        "which calls cgp_organ once per sleep (closed form over the K_REPLAY-averaged drives of the current prototype table)",
        tolerance="n/a",
        hypothesis_gaps="The Lean 'local rule' is a statement about coupling DYNAMICS; the registered organism computes the same closed form digitally (the Lean node already flags this: "
                        "imports 'the organism computes the organ in closed form digitally').",
        notes="Only the closed-form identity (rows above) is verified. The persistent-integrator variant (LocalCGP) is a dev class not on the V013d path; it also replaces the global max "
              "rescale by S_T*m/(1-rho). Registered empirical claim cited in the Lean header (G2 rule-only 0.928, min 0.903 over 8 seeds) is NOT re-run here (hours of full-budget training).")
    return True


def main():
    t0 = time.time()
    ok = True
    for fn in (check_locked_projection, check_drift_sign, check_noisy_unanimous, check_local_realisation):
        ok &= bool(fn())
    verdicts = [r["verdict"] for r in ROWS]
    worst = "MISMATCH" if "MISMATCH" in verdicts else ("PARTIAL" if "PARTIAL" in verdicts else "MATCH")
    json.dump(ROWS, open(os.path.join(OUT, "rows_CoherenceGatedPlasticity.json"), "w"), indent=1)
    summary = {"module": MODULE, "verdict": worst, "rows": [{"decls": r["lean_decls"], "verdict": r["verdict"]} for r in ROWS],
               "secs": round(time.time() - t0, 1)}
    print(json.dumps(summary, separators=(",", ":")))
    sys.exit(0)


if __name__ == "__main__":
    main()

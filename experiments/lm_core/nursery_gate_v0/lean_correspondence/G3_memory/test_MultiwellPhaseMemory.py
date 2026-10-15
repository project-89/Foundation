#!/usr/bin/env python3
"""Lean <-> organism correspondence: Foundation/Rung0_Substrate/MultiwellPhaseMemory.lean

Lean statements (graph with edges e, stiffness k_e, stored gap tables Delta_a(e), stored set S):
  phaseMemoryFactor a e phi = 1 - cos( (phi_target - phi_source) - Delta_a(e) )                           (one periodic well per memory per edge)
  multiwellEdgePotential = k_e * prod_{a in S} factor a e ;   multiwellPhasePotential = sum_e multiwellEdgePotential        (PRODUCT of wells)
  multiwellPhasePotential_line_hasDerivAt_zero            : every realized stored pattern is stationary for the complete shared potential
  multiwellPhasePotential_insert_preserves_prior_stationarity : inserting another memory factor keeps every prior stored pattern stationary
  multiwellStoredCurvatureWeight_insert                   : insertion multiplies the prior edge curvature by (1 - cos(Delta_prior - Delta_new)) (>= 0, may be 0)
  ..._insert_eq_zero_of_cos_eq_one                        : identical gaps annihilate the prior curvature on that edge

THE ORGANISM DOES NOT IMPLEMENT THIS CARRIER (verdict NOT_IMPLEMENTED).  Its pair energy (v05.energy / organism_w1.fast_drift) is BILINEAR in the Hermitian
coupling C (a SUM over bonds, linear in what is stored), its dense organ adds a term linear in T, and its registers are bond-disjoint.  Memories on a shared carrier therefore
superpose ADDITIVELY.  This script (1) scans the organism's body modules for any product-of-cosines energy, (2) evaluates the Lean multiwell objects on the organism-sized
graph (16 output sites, 120 edges, the world's Z4 action codes) to fix the reference behaviour, and (3) shows with the organism's OWN drift what additive storage does to
stationarity of a stored pattern when an OVERLAPPING memory is inserted -- the failure the multiwell product removes, and the reason the organism relies on orthogonal codes and
segregated registers instead.
Run:  python test_MultiwellPhaseMemory.py   (exit 0 whenever the run completes, nonzero on a crash; verdicts are compared by ../run_all.py; last stdout line = JSON row)
"""
import os, sys, json, math, time, ast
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
from organism_w1 import fast_drift  # noqa: E402
from world1 import make_bandit_world, make_factor_world  # noqa: E402

v05 = ow.v05
N = 16
IU16, JU16 = np.triu_indices(N, 1)


# ---- Lean multiwell objects (translated from the definitions; used as the reference behaviour) -------------------------------------
def gaps(pattern):
    return pattern[JU16] - pattern[IU16]                                     # stored gap per oriented edge (source j -> target k)


def U_multiwell(phi, stored_patterns, stiff=1.0):
    gap = phi[JU16] - phi[IU16]
    prod = np.ones_like(gap)
    for p in stored_patterns:
        prod = prod * (1.0 - np.cos(gap - gaps(p)))
    return float(np.sum(stiff * prod))


def grad_multiwell(phi, stored_patterns, h=1e-6):
    g = np.zeros(N)
    for i in range(N):
        d = np.zeros(N); d[i] = h
        g[i] = (U_multiwell(phi + d, stored_patterns) - U_multiwell(phi - d, stored_patterns)) / (2 * h)
    return g


def curvature_weights(stored_patterns, a):
    w = np.ones(len(IU16))
    for b, p in enumerate(stored_patterns):
        if b != a:
            w = w * (1.0 - np.cos(gaps(stored_patterns[a]) - gaps(p)))
    return w


def main():
    t0 = time.time()
    rng = np.random.default_rng(20261028)
    world = make_bandit_world(101)

    # ------------------------------------------------------------------ (1) is there a product-of-wells carrier in the organism's body code?
    body_files = [SNAP + "/v05/organism.py", SNAP + "/w1/organism_w1.py", SNAP + "/w1/learners_w1.py", SNAP + "/two_system/learners_2s.py", SNAP + "/v08/learners_v08.py",
                  SNAP + "/v09/learners_v092.py", SNAP + "/v09/learners_v013_dev.py", SNAP + "/v09/learners_v010_dev.py"]
    hits = {}
    for path in body_files:
        tree = ast.parse(open(path).read())
        h = []
        for node in ast.walk(tree):
            if isinstance(node, ast.Attribute) and node.attr in ("cos", "prod", "cumprod"):
                h.append((node.attr, node.lineno))
        if h:
            hits[os.path.relpath(path, SNAP)] = h
    print(f"INFO  AST scan of {len(body_files)} organism modules for np.cos / np.prod: {hits or 'none'}")
    # np.cos / np.prod may appear in measurement code; what matters is that none of them builds an ENERGY or DRIFT term
    energy_modules_clean = not any(k in hits for k in ("v05/organism.py", "w1/organism_w1.py"))
    check("M0 no cosine-product term in the organism's energy/drift modules (v05/organism.py, w1/organism_w1.py): the body energy is Landau + bilinear pair coupling + inhibition + triad (linear in T)",
          energy_modules_clean, hits if hits else "none", "none in the two body modules", "AST attribute scan; the energy is -mu/2|w|^2 ... - 1/2 Re sum conj(w) C w + H_inh - Re T conj(w_i) w_j w_k")

    # ------------------------------------------------------------------ (2) the Lean multiwell reference on the organism-sized graph (16 sites, 120 edges, Z4 action codes)
    codes = world.action_codes
    pats = [codes[0], codes[1], codes[2]]
    phi_a = pats[0] + rng.uniform(-1, 1)                                  # a global shift is a gauge: the pattern is realized modulo a constant
    gmax = max(np.abs(grad_multiwell(phi_a, pats[:k])).max() for k in (1, 2, 3))
    check("M1 Lean reference: the stored pattern stays STATIONARY for the multiwell product after inserting memories 2 and 3 (finite-difference gradient)", gmax < 1e-7,
          fl(gmax), 0.0, "<1e-7 (central differences, h=1e-6)")
    # an overlapping memory: a noisy copy of pattern a (gaps mostly equal) -> curvature annihilated where gaps coincide
    near = pats[0] + rng.vonmises(0, 8.0, N)
    w_before = curvature_weights([pats[0]], 0)
    w_after = curvature_weights([pats[0], near], 0)
    fac = 1.0 - np.cos(gaps(pats[0]) - gaps(near))
    ins_err = np.abs(w_after - w_before * fac).max()
    ident = curvature_weights([pats[0], pats[0].copy()], 0)
    check("M2 Lean reference: curvature weight is multiplied by (1 - cos(Delta_prior - Delta_new)) on insertion; an IDENTICAL memory annihilates it on every edge",
          ins_err < 1e-12 and np.abs(ident).max() < 1e-12, dict(insertion_law_dev=fl(ins_err), identical_memory_weight=fl(np.abs(ident).max()), mean_factor_near_copy=fl(fac.mean())),
          dict(insertion_law_dev=0.0, identical_memory_weight=0.0), "<1e-12")

    # ------------------------------------------------------------------ (3) the organism's ADDITIVE carrier under insertion of an overlapping memory (organism_w1.fast_drift)
    mu = np.full(N, 1.0)                                                  # P/L-type supercritical Stuart-Landau units: mu = mu_io = 1, g = -1, s = 0 (Body defaults)
    gg = np.full(N, -1.0)
    ss = np.zeros(N)
    kappa = 0.3

    def hebb(u):
        C = kappa * (np.outer(u, np.conj(u)) - np.eye(N))                # outer-product (Hebbian) coupling of one stored phase pattern
        return C.astype(complex)

    def tangential_force(Cmat, u_a):
        a = math.sqrt(1.0 + kappa * (N - 1))                              # radial fixed point of the isolated memory: a^2 = mu + kappa (N-1)
        w = (a * u_a)[None, :]
        f = fast_drift(w, Cmat, mu, gg, ss, 0.0, np.zeros((N, 1)))[0]    # the organism's own drift (inhibition off: lam = 0)
        return np.imag(np.conj(w[0]) * f)                                  # tangential (phase) component at each site; 0 <=> phase-stationary
    u_a = np.exp(1j * pats[0])
    F1 = np.abs(tangential_force(hebb(u_a), u_a)).max()
    check("M3 organism_w1.fast_drift: a single Hebbian memory is a stationary (fixed-point) pattern of the organism's drift", F1 < 1e-12, fl(F1), 0.0, "<1e-12")
    rows = []
    cases = {"orthogonal Z4 action code": np.exp(1j * codes[1]),
             "noisy copy kappa=8": np.exp(1j * (pats[0] + rng.vonmises(0, 8.0, N))),
             "noisy copy kappa=4": np.exp(1j * (pats[0] + rng.vonmises(0, 4.0, N))),
             "factor-world sibling (overlap 1/2)": None}
    fw = make_factor_world(101, "G1")
    z_fw = np.exp(1j * fw.cue_codes)
    u_fa, u_fb = z_fw[0], z_fw[1]                                          # combos (0,0) and (0,1) share one tier symbol -> overlap exactly 0.5
    for name, u_b in cases.items():
        if u_b is None:
            ua, ub = u_fa, u_fb
        else:
            ua, ub = u_a, u_b
        ov = abs(np.vdot(ub, ua)) / N
        F_add = np.abs(tangential_force(hebb(ua) + hebb(ub), ua))
        # multiwell reference at the same pair of patterns: exact zero
        g_mw = np.abs(grad_multiwell(np.angle(ua), [np.angle(ua), np.angle(ub)])).max()
        rows.append((name, ov, float(F_add.max()), float(np.sqrt((F_add ** 2).mean())), float(g_mw)))
        print(f"INFO  insert memory b into the organism's additive pair carrier: {name:<36s} overlap {ov:.3f}  max tangential force on stored pattern a {F_add.max():.4f} "
              f"(rms {np.sqrt((F_add ** 2).mean()):.4f}); multiwell gradient {g_mw:.1e}")
    orth = rows[0]
    overlapping = rows[1:]
    check("M4 additive storage keeps the stored pattern stationary ONLY for orthogonal memories (Z4 codes): tangential force ~0 at overlap 0 and grows with the overlap",
          orth[2] < 1e-12 and all(r[2] > 1e-3 for r in overlapping) and np.corrcoef([r[1] for r in rows], [r[3] for r in rows])[0, 1] > 0.5,
          dict(orthogonal_force=fl(orth[2]), overlapping_forces=[fl(r[2]) for r in overlapping], corr_overlap_rms_force=fl(np.corrcoef([r[1] for r in rows], [r[3] for r in rows])[0, 1])),
          dict(orthogonal_force=0.0, overlapping="> 0 and increasing with overlap"), "<1e-12 ; >1e-3 ; correlation >0.5")
    check("M5 the multiwell product keeps the same stored pattern stationary for EVERY pair, overlapping or not (Lean insert_preserves_prior_stationarity), at the cost of curvature M2",
          max(r[4] for r in rows) < 1e-7, [fl(r[4]) for r in rows], 0.0, "<1e-7")

    n_pass = sum(c["ok"] for c in CHECKS)
    hard_fail = [c["name"] for c in CHECKS if not c["ok"] and not c.get("soft")]
    verdict = "MISMATCH" if hard_fail else "NOT_IMPLEMENTED"
    row = dict(
        lean_module="MultiwellPhaseMemory",
        lean_decls=["multiwellPhasePotential_line_hasDerivAt_zero", "multiwellPhasePotential_insert_preserves_prior_stationarity", "multiwellStoredCurvatureWeight_insert",
                    "multiwellStoredCurvatureWeight_insert_eq_zero_of_cos_eq_one", "phaseMemoryFactor_eq_zero_of_realizes"],
        organism_symbols=["organism_w1.fast_drift / v05.organism.drift (bilinear pair drift)", "v05.energy", "organism_w1.triad_drift (energy linear in T)", "(none: no product-of-cosines carrier)"],
        check="AST scan for a product-of-wells energy in the body code; Lean multiwell reference behaviour on the organism-sized 16-site/120-edge graph; the organism's additive carrier "
              "(fast_drift) under insertion of orthogonal vs overlapping memories",
        verdict=verdict,
        lean_prediction="multiwell product: every stored pattern stays stationary under insertion of any memory, prior curvature multiplied by (1 - cos(gap difference))",
        organism_output=f"no cos/prod in the energy modules; reference multiwell gradient after insertion {fl(gmax)}; additive carrier tangential force on the prior pattern: orthogonal memory {fl(orth[2])}, "
                        f"overlapping memories {[(r[0], round(float(r[1]), 2), fl(r[2])) for r in overlapping]}",
        tolerance="1e-12 for the organism-drift fixed point and orthogonal control; 1e-7 for finite-difference multiwell gradients",
        test_file=os.path.basename(__file__),
        hypothesis_gaps="Not implemented: the organism has no nonlinear (product) phase carrier. Its memories are additive (pair coupling linear in what is stored, dense organ linear in T) or bond-disjoint "
                        "(registers), so overlap-immune stationarity is obtained, if at all, by orthogonal codes (the Z4 action codes: M4 control) and segregation, never by a multiwell product. The Lean "
                        "file itself disclaims basin stability, addressability and capacity (curvature may vanish; hybrid zero-energy patterns exist), so no capability claim is at stake. Stationarity here is "
                        "the phase-tangential force of the isolated-memory fixed point of the organism's drift (inhibition off); the organism never stores sensory patterns on shared pair bonds.",
        notes=f"Documented contrast: with the organism's own drift, an overlapping second memory destroys phase-stationarity of the first in proportion to the overlap (forces {[fl(r[2]) for r in overlapping]}) "
              f"whereas the multiwell product keeps it exactly (M5) and pays with curvature (M2). This is the same trade as RetentionPlasticity seen from the nonlinear side and explains why the "
              f"organism segregates instead. Potential (unbuilt) lever: a multiwell-type shared carrier would give overlap-immune retention of fixed points but not of basins. "
              f"{n_pass}/{len(CHECKS)} sub-checks pass; runtime {time.time() - t0:.1f}s.",
    )
    with open(os.path.join(os.path.dirname(os.path.abspath(__file__)), f"rows_{row['lean_module']}.json"), "w") as _fh:   # read by ../run_all.py
        json.dump([row], _fh, indent=1)
    print(json.dumps(row))
    return 0


if __name__ == "__main__":
    sys.exit(main())

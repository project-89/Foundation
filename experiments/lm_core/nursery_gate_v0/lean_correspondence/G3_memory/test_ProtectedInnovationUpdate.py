#!/usr/bin/env python3
"""Lean <-> organism correspondence: Foundation/Rung0_Substrate/ProtectedInnovationUpdate.lean

Lean statements (orthonormal protected family `cue`, proposed cue `newCue`, state, gain):
  protectedInnovation cue newCue = newCue - sum_i <newCue,cue i> cue i                     (the part of the new cue outside the protected span)
  protectedInnovation_orthogonal / _orthogonal_projection : <innovation, cue a> = 0 for every protected cue
  protectedInnovation_newCue_readout_eq_norm_sq            : <innovation, newCue> = ||innovation||^2
  protectedInnovationUpdate_preserves_readout              : writing gain . innovation leaves EVERY protected readout exactly unchanged
  protectedInnovation_ne_zero_of_not_mem_span              : newCue outside the span => non-zero innovation
  protectedInnovation_protectedCue_eq_zero / protectedInnovationUpdate_protectedCue_eq : already-protected cue => zero innovation => no-op (saturation control)

THE ORGANISM DOES NOT IMPLEMENT THIS WRITE (verdict NOT_IMPLEMENTED).  v10/DESIGN.md planned "protected-innovation projection of the dense organ's EP
write off committed-cue prototypes" and v08/DESIGN.md (probe A1) tried orthogonalised KEYS and rejected them (self-match 0.73 -> 0.34 at 24 cues in a 16-dim
cue space).  What V013d runs instead for retention is segregation + gated engagement for the fast store (RetentionPlasticity test) and a committed-memory
ACCEPTANCE gate for the shared dense store (RegularizedProtectedInnovation test).  This script therefore (1) scans the inheritance chain for any projected write,
(2) measures HOW FAR the organism's actual shared-carrier write is from a protected-innovation write on its own cue geometry, (3) shows the Lean construction is
exactly realizable on the organism's carrier (so the gap is a choice, not an impossibility), and (4) quantifies the saturation fact: the protected channel has a
rank budget (16 for the key space, 120 for the dense pair-feature space).
Run:  python test_ProtectedInnovationUpdate.py   (exit 0 whenever the run completes, nonzero on a crash; verdicts are compared by ../run_all.py; last stdout line = JSON row)
"""
import os, sys, json, math, time, copy, re, inspect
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
from organism_w1 import IU, JU, P, L, triad_drift, triple_moments, project_T  # noqa: E402
import gate_v013 as G13  # noqa: E402
import learners_v08 as LV  # noqa: E402
from world1 import make_bandit_world  # noqa: E402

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


def gram_schmidt_innovations(vecs):
    """Lean's construction iterated: innovation_k = v_k - sum_{j<k} <e_j,v_k> e_j with e_j the orthonormalised earlier innovations.
    Returns the list of ||innovation_k||^2 / ||v_k||^2 (1 = fully new, 0 = already inside the protected span)."""
    basis, out = [], []
    for v in vecs:
        r = v.copy()
        for e in basis:
            r = r - np.vdot(e, r) * e
        n2, v2 = float(np.vdot(r, r).real), float(np.vdot(v, v).real)
        out.append(n2 / v2)
        if n2 > 1e-18 * v2:
            basis.append(r / math.sqrt(n2))
    return out


def main():
    t0 = time.time()
    rng = np.random.default_rng(20261024)
    world = make_bandit_world(101)
    codes = world.action_codes

    # ------------------------------------------------------------------ (1) is there a projected write anywhere in the chain?
    org, lr = G13.build(G13.CAND, "native", 101, 0)
    mods = {}
    for cls in type(lr).__mro__:
        m = sys.modules.get(cls.__module__)
        if m is not None and getattr(m, "__file__", None):
            mods[m.__file__] = m
    import ast
    pat = re.compile(r"innovation|gram.?schmidt|orthogonali[sz]|null.?space|project_off|lstsq|pinv|^qr$|cholesky|svd", re.I)
    hits = {}
    for path in sorted(mods):
        with open(path) as fh:
            tree = ast.parse(fh.read())
        names = set()
        for node in ast.walk(tree):                                       # identifiers only: docstrings, comments and strings are ignored
            if isinstance(node, ast.Name):
                names.add(node.id)
            elif isinstance(node, ast.Attribute):
                names.add(node.attr)
            elif isinstance(node, (ast.FunctionDef, ast.ClassDef)):
                names.add(node.name)
            elif isinstance(node, ast.arg):
                names.add(node.arg)
        found = sorted(n for n in names if pat.search(n))
        if found:
            hits[os.path.relpath(path, SNAP)] = found
    exec_hits = dict(hits)
    check("N0 no module in V013d's inheritance chain contains an executable projection / orthogonalisation / QR / least-squares step on a write",
          not exec_hits, exec_hits, {}, "AST scan of identifiers (docstrings/comments ignored) in every module defining a class of the V013d MRO")
    print(f"INFO  scanned {len(mods)} modules of the V013d MRO; executable-pattern hits: {exec_hits or 'none'}")

    # ------------------------------------------------------------------ (2) the Lean identities on the organism's own cue geometry (two spaces)
    z = np.exp(1j * world.cue_codes[:24])
    # (2a) dense-organ space: readout functional of cue c on a T row t is r(c) = sum_p t_p phi_c,p = sqrt(120) <g_c, t>, g_c = conj(phi_c)/sqrt(120)
    g = np.conj(z[:, IU] * z[:, JU]) / math.sqrt(NPAIR)
    en_pair = gram_schmidt_innovations(list(g))
    # (2b) register key space: a key is a vector in C^16 (the cue phasor up to phase)
    en_key = gram_schmidt_innovations([np.conj(z[k]) / 4.0 for k in range(24)])
    rank_key = int(sum(1 for e in en_key if e > 1e-12))
    print(f"INFO  innovation energy fractions, cue order 1..24: pair-feature space (120-d) min {min(en_pair):.3f}, at cue 24 {en_pair[-1]:.3f}; key space (16-d): "
          f"{[round(e, 2) for e in en_key[10:20]]} ... cues 17-24: max {max(en_key[16:]):.1e}")
    check("N1 protectedInnovation_ne_zero_of_not_mem_span / _protectedCue_eq_zero on the REGISTER key space: the first 16 cues have non-zero innovation, cues 17-24 have zero "
          "(the protected channel saturates at finrank = 16; the A1-probe failure)", rank_key == 16 and max(en_key[16:]) < 1e-12 and min(en_key[:16]) > 1e-3,
          dict(nonzero_innovations=rank_key, max_innovation_after_16=fl(max(en_key[16:]))), dict(nonzero_innovations=16, after=0.0), "<1e-12 numerical zero")
    check("N2 on the DENSE pair-feature space (120-d) all 24 cues keep non-zero innovation: a protected-innovation write would NOT saturate for 24 cues",
          min(en_pair) > 0.3, dict(min_energy_fraction=fl(min(en_pair)), last=fl(en_pair[-1])), "> 0.3", "geometry fact about the organism's cue codes; v0.10 planned this write for the dense organ")

    # protected family = cues 0..5 (orthonormalised); new cue 6.  Realize the Lean update on the organism's readout path.
    Qm, _ = np.linalg.qr(g[:6].T)
    e_k = Qm[:, :6].T
    new = g[6]
    innov = new - (np.conj(e_k) @ new) @ e_k
    orth = np.abs(np.conj(g[:6]) @ innov).max()                          # <g_a, innov> for every protected cue
    e2 = float(np.vdot(innov, innov).real)
    T0 = triple_moments(st(z[:6], np.exp(1j * codes[[world.rule[c] for c in range(6)]]))[None]) * (6.0 / NPAIR)
    R0 = triad_drift(st(z[:6]), T0)[0]
    gain = 0.37 + 0.2j
    T1 = T0 + gain * np.tile(innov[None, :], (16, 1))                     # protectedInnovationUpdate: state + gain . innovation
    keep = np.abs(triad_drift(st(z[:6]), T1)[0] - R0).max()
    new_gain = (triad_drift(st(z[6][None]), T1)[0][0] - triad_drift(st(z[6][None]), T0)[0][0]) / (gain * math.sqrt(NPAIR))
    check("N3 protectedInnovation_orthogonal + preserves_readout through the organism's triad_drift: innovation write changes NO protected readout and reads gain*||innov||^2 at the new cue",
          orth < 1e-12 and keep < 1e-12 and np.abs(new_gain - e2).max() < 1e-12, dict(orthogonality=fl(orth), protected_change=fl(keep), new_readout_vs_norm_sq=fl(np.abs(new_gain - e2).max()), norm_sq=fl(e2)),
          0.0, "<1e-12")
    # zero-innovation control: propose a protected cue
    prot_innov = g[2] - (np.conj(e_k) @ g[2]) @ e_k
    check("N4 hostile saturation control: proposing an already-protected cue gives zero innovation, so the update is a no-op", np.linalg.norm(prot_innov) < 1e-12,
          fl(np.linalg.norm(prot_innov)), 0.0, "<1e-12")

    # ------------------------------------------------------------------ (3) how far is the ORGANISM'S actual shared-carrier write from this?
    org0, lr0 = G13.build(G13.CAND, "native", 101, 0)
    A = world.cues("A")                                                 # 6 protected cues
    Bc = 6
    feats, ys = [], []
    for c in A:
        cn, mk = world.present(c, rng, 24)
        zz = np.where(mk, np.exp(1j * cn), 0.0)
        w_ = st(zz, np.exp(1j * codes[world.rule[c]])[None, :])
        feats.append(w_)
    X = triple_moments(np.concatenate(feats)[None])
    org0.T = project_T(0.1 * X / np.abs(X).max(), org0.t_cap, org0.t_scope)       # protected memory of A in the dense organ (Hebbian, organism scale)
    T_before = org0.T.copy()
    cn, mk = world.present(Bc, rng, 8)
    lr0.archive = [{"cue": cn[i].copy(), "mask": mk[i].copy(), "action": int(world.rule[Bc]), "reg": 0} for i in range(8)]
    lr0.s_replay, lr0.commit_tol, lr0.kappa_T = 4, 10.0, 0.0              # few replays; accept; prune off -> isolate the replay write
    org0.rng = np.random.default_rng(31337)
    LV._sleep_v08(lr0, org0, world)                                       # the organism's own dense-store sleep write (EP contrast of triple moments)
    dT = org0.T - T_before
    clipped = float((np.abs(T_before + dT) >= org0.t_cap - 1e-12).mean())
    gA = np.conj(z[:6, :][:, IU] * z[:6, :][:, JU])                      # functionals of the clean A cues (6, 120) -- rows conj(phi); reuse z of the same world cues
    Qa, Ra = np.linalg.qr(gA.T)
    Qa = Qa[:, :6]                                                       # orthonormal basis of span{conj(phi_a)} (columns)
    PdT = (dT @ np.conj(Qa)) @ Qa.T                                      # row-wise projection onto the protected span: sum_k <q_k,row> q_k
    leak = np.linalg.norm(PdT) / np.linalg.norm(dT)
    phiA = z[:6, IU] * z[:6, JU]
    dR = dT @ phiA.T                                                     # displacement of each protected cue's readout (16 outputs, 6 cues)
    R_A = T_before @ phiA.T
    rel_disp = np.linalg.norm(dR) / np.linalg.norm(R_A)
    # Lean-geometry prediction of the leak from the cue overlaps alone: the write is (approximately) y_B (x) conj(mean replayed feature)
    fB = np.stack([feat(e["cue"], e["mask"]) for e in lr0.archive])      # features of the replayed presentations
    v = np.conj(fB.mean(0))
    v_proj = (v @ np.conj(Qa)) @ Qa.T
    leak_pred = np.linalg.norm(v_proj) / np.linalg.norm(v)
    print(f"INFO  organism's dense-store write (4 replays of B): ||dT||={np.linalg.norm(dT):.3f} vs ||T||={np.linalg.norm(T_before):.3f}; clipped entries {clipped:.1%}; "
          f"fraction of the write inside the protected span {leak:.3f} (Lean-geometry prediction from cue overlaps: {leak_pred:.3f}); protected readouts displaced by {rel_disp:.3f} of their size")
    check("N5 the organism's actual shared-carrier write is NOT a protected-innovation write: a large fraction of it lies inside the protected span and displaces the protected readouts",
          leak > 0.1 and rel_disp > 1e-3, dict(leak_fraction=fl(leak), relative_readout_displacement=fl(rel_disp), per_replay=fl(rel_disp / 4)), dict(Lean_protected_write=0.0),
          "NOT protected means leak >0.1 of the write inside the span and protected readouts displaced by >1e-3 of their size (a protected write gives <1e-12) after only 4 replays; "
          "a real sleep runs s_replay=288")
    check("N6 ... and that leak is predicted by the cue geometry alone (Lean's innovation decomposition of the replayed features), within 0.15", abs(leak - leak_pred) < 0.15,
          dict(measured=fl(leak), predicted=fl(leak_pred)), "equal +-0.15", "statistical: the replayed P-state is a clamped noisy presentation, masked sites free")
    # the projected counterpart (what V013d would write if it projected): zero displacement, plasticity cost
    dT_proj = dT - PdT
    disp_proj = np.abs(dT_proj @ phiA.T).max()
    phiB = z[6, IU] * z[6, JU]
    gain_full = np.abs(dT @ phiB).mean()
    gain_proj = np.abs(dT_proj @ phiB).mean()
    cost = 1.0 - gain_proj / gain_full
    pred_cost = 1.0 - e2                                                  # ||innov||^2 of the clean new cue (unit cue): plasticity retained by a protected write
    print(f"INFO  projected counterpart: protected readout displacement {disp_proj:.1e}; new-cue readout gain retained {gain_proj / gain_full:.3f} (Lean: ||innov||^2 = {e2:.3f})")
    check("N7 the projected counterpart of the organism's own write preserves all protected readouts exactly and keeps the plasticity fraction ||innovation||^2 predicted by Lean (+-0.15)",
          disp_proj < 1e-12 and abs(gain_proj / gain_full - e2) < 0.15, dict(protected_displacement=fl(disp_proj), plasticity_retained=fl(gain_proj / gain_full), lean=fl(e2)),
          dict(protected_displacement=0.0, plasticity_retained=fl(e2)), "<1e-12 ; +-0.15 (aggregated over a few noisy replays)")

    n_pass = sum(c["ok"] for c in CHECKS)
    hard_fail = [c["name"] for c in CHECKS if not c["ok"] and not c.get("soft")]
    verdict = "MISMATCH" if hard_fail else "NOT_IMPLEMENTED"
    row = dict(
        lean_module="ProtectedInnovationUpdate",
        lean_decls=["protectedInnovation", "protectedInnovation_orthogonal", "protectedInnovation_newCue_readout_eq_norm_sq", "protectedInnovationUpdate_preserves_readout",
                    "protectedInnovation_ne_zero_of_not_mem_span", "protectedInnovation_protectedCue_eq_zero", "protectedInnovationUpdate_protectedCue_eq"],
        organism_symbols=["(none: no projected write in the V013d MRO)", "organism_w1.triad_drift / triple_moments (carrier that could host it)",
                          "learners_v08._sleep_v08 (the dense store's unprojected EP replay write)", "learners_w1.RewardSegEP.key_match (key space of rank 16)"],
        check="static scan for a projected write; innovation energies of the 24 W1 cues in the 16-d key space (saturates at 16) and the 120-d pair-feature space (never saturates); "
              "Lean construction realized exactly on the carrier; measured leak of the organism's real dense-store sleep write into the protected span vs the Lean geometry prediction",
        verdict=verdict,
        lean_prediction="a write along newCue minus its projection on the protected span leaves every protected readout unchanged and reads ||innov||^2 at the new cue; zero innovation once newCue is in the span",
        organism_output=f"no executable projection/QR/lstsq in the chain ({len(mods)} modules scanned); key space: {rank_key} non-zero innovations then ~0 (max after 16 = {fl(max(en_key[16:]))}); "
                        f"pair space min energy fraction {fl(min(en_pair))}; carrier realization: protected change {fl(keep)}, new readout = gain*{fl(e2)}; the organism's actual write: "
                        f"{leak:.3f} of it inside the protected span (geometry predicts {leak_pred:.3f}), protected readouts displaced {rel_disp:.3f}; projected counterpart displacement {disp_proj:.1e}, "
                        f"plasticity retained {gain_proj / gain_full:.3f} (Lean {e2:.3f})",
        tolerance="1e-12 for exact identities; +-0.15 for the statistical leak prediction (noisy clamped presentations)",
        test_file=os.path.basename(__file__),
        hypothesis_gaps="Not implemented in V013d, so there is no organism output to match: the claim is about a write rule it does not run. Where retention exists it comes from segregation "
                        "(registers) + gated engagement + a committed-memory acceptance test, not from projection. The Lean theorem needs an exactly orthonormal protected family and an exact "
                        "innovation; the organism's protected set would be noisy masked presentations (<=8 per committed memory) of a 16-site, 120-feature code, and its replay write is a "
                        "stochastic EP contrast. A1 (v08) showed projection in the 16-d key space is self-defeating (saturation, self-match 0.73 -> 0.34 at 24 cues): the Lean caveat "
                        "'zero when the cue is already in the protected span' binds exactly there (N1). In the 120-d dense space it would not (N2).",
        notes="LEAN->ORGANISM EDGE (negative result, and one open lever): the Lean zero-innovation caveat ('zero when the cue is already in the protected span') is the exact reason projected register "
              "keys cannot work for 17+ cues in 16 dims; v08/DESIGN.md A1 invoked it to interpret the measured failure (self-match 0.73 -> 0.34 at 24 cues), and N1 reproduces the saturation "
              "from the cue geometry alone. OPEN LEVER: the dense organ's 120-d pair-feature space has room for all 24 cues at >=%.0f%% innovation "
              "energy, and the organism's current sleep write puts %.0f%% of its norm inside the protected span (fraction of norm; displacing protected readouts by ~%.1f%% of their size per 4 replays), so an innovation-projected (or ridge-projected) dense write is available at a "
              "plasticity cost of ~%.0f%% for 6 protected cues. The hint that v0.10 'arrived' with this write is not borne out by the code: the realized R4 mechanism was familiar-read + "
              "merge-at-commit + elimination (v10 D46-D49). %d/%d sub-checks pass; runtime %.1fs." % (100 * min(en_pair), 100 * leak, 100 * rel_disp, 100 * cost, n_pass, len(CHECKS), time.time() - t0),
    )
    with open(os.path.join(os.path.dirname(os.path.abspath(__file__)), f"rows_{row['lean_module']}.json"), "w") as _fh:   # read by ../run_all.py
        json.dump([row], _fh, indent=1)
    print(json.dumps(row))
    return 0


if __name__ == "__main__":
    sys.exit(main())

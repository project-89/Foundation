#!/usr/bin/env python3
"""
Tests for coherence_gate.py (the O(E) E1 runtime certificate).

Asserted (task spec):
  (0) convention guard: analytic clamped Hessian == finite-difference Hessian
      of the energy (protects the cross-check itself from a sign/convention bug);
  (i)   planted coherent clamped state PASSES (with τ* margin);
  (ii)  one anti-aligned bond (|Δθ| > π/2 on positive coupling) FAILS, with
        that edge identified in details["negative_edges"];
  (iii) a free component detached from all clamps FAILS grounding;
  (iv)  cross-check vs exact Hessian on 20 random small instances (mixed
        pass/fail): gate-PASS ⇒ clamped Hessian min-eig > 0 (asserted); the
        gate-FAIL-but-PD rate is COUNTED AND REPORTED (sufficient-not-
        necessary conservatism, predicted by E1_DISCHARGE_2026-07-04.md §4);
  (v)   wallclock: O(E) timing table (per-edge time roughly constant).

Run: python3 coherence_gate_test.py
Writes: coherence_gate_test_results.json (same directory).
No dependencies beyond numpy + stdlib. Plain asserts (pytest-compatible).
"""

import json
import os
import time

import numpy as np

from coherence_gate import TAU_STAR, gate

HERE = os.path.dirname(os.path.abspath(__file__))
OUT_JSON = os.path.join(HERE, "coherence_gate_test_results.json")


# -----------------------------------------------------------------------------
# Reference physics (same conventions as ep_toy/ep_vehicle: symmetric K as the
# unordered-edge weight; H = -sum_{i<j} K_ij cos(dtheta) + sum_F a_i(1-cos th_i))
# -----------------------------------------------------------------------------
def energy(theta, K, free, anchor=0.0):
    d = theta[:, None] - theta[None, :]
    e = -0.5 * float(np.sum(K * np.cos(d)))          # each edge counted twice
    a = np.full(theta.size, float(anchor)) * free
    return e + float(np.sum(a * (1.0 - np.cos(theta))))


def grad(theta, K, free, anchor=0.0):
    c, s = np.cos(theta), np.sin(theta)
    g = s * (K @ c) - c * (K @ s)
    g = g + float(anchor) * s * free
    return g * free                                   # clamped coords held


def clamped_hessian(theta, K, free, anchor=0.0):
    d = theta[:, None] - theta[None, :]
    H = -K * np.cos(d)
    np.fill_diagonal(H, np.sum(K * np.cos(d), axis=1)
                     + float(anchor) * np.cos(theta) * free)
    fidx = np.nonzero(free)[0]
    return H[np.ix_(fidx, fidx)]


def settle(theta0, K, free, anchor=0.0, tol=1e-10, max_iter=400_000):
    theta = theta0.copy()
    L = 2.0 * float(np.max(np.sum(np.abs(K), axis=1))) + abs(float(anchor)) + 1e-9
    step = 0.9 / L
    for it in range(max_iter):
        g = grad(theta, K, free, anchor)
        if np.max(np.abs(g)) < tol:
            return theta, True
        theta = theta - step * g
    return theta, False


def random_graph_K(rng, n, p, weights):
    K = np.zeros((n, n))
    for i in range(n):
        for j in range(i + 1, n):
            if rng.random() < p:
                K[i, j] = K[j, i] = weights()
    # spanning chain so the graph is connected (edges keep the family's sign law)
    for i in range(n - 1):
        if K[i, i + 1] == 0.0:
            K[i, i + 1] = K[i + 1, i] = weights()
    return K


# -----------------------------------------------------------------------------
# (0) convention guard: analytic vs finite-difference clamped Hessian
# -----------------------------------------------------------------------------
def test_fd_hessian_convention():
    rng = np.random.default_rng(7)
    n = 8
    K = random_graph_K(rng, n, 0.5, lambda: rng.normal(0, 0.6))
    free = np.ones(n, bool)
    free[:2] = False
    anchor = 0.25
    theta = rng.uniform(-np.pi, np.pi, n)
    Ha = clamped_hessian(theta, K, free, anchor)
    fidx = np.nonzero(free)[0]
    h = 1e-5
    Hfd = np.zeros_like(Ha)
    for a_i, i in enumerate(fidx):
        for b_i, j in enumerate(fidx):
            tpp = theta.copy(); tpp[i] += h; tpp[j] += h
            tpm = theta.copy(); tpm[i] += h; tpm[j] -= h
            tmp = theta.copy(); tmp[i] -= h; tmp[j] += h
            tmm = theta.copy(); tmm[i] -= h; tmm[j] -= h
            Hfd[a_i, b_i] = (energy(tpp, K, free, anchor)
                             - energy(tpm, K, free, anchor)
                             - energy(tmp, K, free, anchor)
                             + energy(tmm, K, free, anchor)) / (4 * h * h)
    err = float(np.max(np.abs(Ha - Hfd)) / max(1.0, np.max(np.abs(Ha))))
    assert err < 1e-5, f"Hessian convention mismatch: rel err {err:.2e}"
    return {"passed": True, "max_rel_err": err}


# -----------------------------------------------------------------------------
# (i) planted coherent clamped state PASSES
# -----------------------------------------------------------------------------
def test_coherent_passes():
    rng = np.random.default_rng(11)
    n = 10
    K = random_graph_K(rng, n, 0.45, lambda: rng.uniform(0.8, 1.2))
    free = np.ones(n, bool)
    free[0] = free[1] = False
    theta0 = rng.normal(0.0, 0.1, n)
    theta0[0], theta0[1] = 0.05, -0.03                # clamps near-aligned
    theta, ok = settle(theta0, K, free)
    assert ok, "coherent instance failed to settle"
    res = gate(theta, K, free)
    assert res["pass"], f"coherent settled state should PASS: {res}"
    assert res["n_negative_edges"] == 0
    assert res["components_grounded"]
    assert res["min_cos"] is not None and res["min_cos"] >= TAU_STAR, \
        f"expected τ*-margin pass, min_cos={res['min_cos']}"
    # PD confirmation at the settled critical point
    ev = float(np.linalg.eigvalsh(clamped_hessian(theta, K, free))[0])
    assert ev > 0
    return {"passed": True, "min_w": res["min_w"], "min_cos": res["min_cos"],
            "tau_star_margin": res["details"]["tau_star_margin"],
            "hessian_min_eig": ev}


# -----------------------------------------------------------------------------
# (ii) one anti-aligned bond FAILS with the edge identified
# -----------------------------------------------------------------------------
def test_antialigned_bond_fails():
    # 0 clamped; edges (0,1),(1,2),(2,3),(0,3), all K=1.
    # theta chosen so ONLY (2,3) is anti-aligned (|Δθ|=2.8 > π/2):
    n = 4
    K = np.zeros((n, n))
    for (i, j) in [(0, 1), (1, 2), (2, 3), (0, 3)]:
        K[i, j] = K[j, i] = 1.0
    free = np.array([False, True, True, True])
    theta = np.array([0.0, 0.7, 1.4, -1.4])
    res = gate(theta, K, free)
    assert not res["pass"], "anti-aligned bond must FAIL the gate"
    assert res["n_negative_edges"] == 1, res
    bad = res["details"]["negative_edges"][0]
    assert (bad[0], bad[1]) == (2, 3), f"wrong edge identified: {bad}"
    assert bad[2] < 0.0
    # grounding itself is fine here (3 reaches clamp 0 via cos(1.4)>0)
    assert res["components_grounded"], res
    assert res["min_w"] == bad[2]
    return {"passed": True, "identified_edge": [bad[0], bad[1]],
            "edge_w": bad[2], "min_w": res["min_w"]}


# -----------------------------------------------------------------------------
# (iii) detached free component FAILS grounding
# -----------------------------------------------------------------------------
def test_detached_component_fails():
    # component A = {0(clamp),1,2,3,4}; component B = {5,6,7,8} free, no
    # edge to A, internally coherent. All bonds aligned (no negative edges).
    n = 9
    K = np.zeros((n, n))
    for (i, j) in [(0, 1), (1, 2), (2, 3), (3, 4), (0, 4)]:
        K[i, j] = K[j, i] = 1.0
    for (i, j) in [(5, 6), (6, 7), (7, 8), (5, 8)]:
        K[i, j] = K[j, i] = 1.0
    free = np.ones(n, bool)
    free[0] = False
    theta = np.full(n, 0.1)
    res = gate(theta, K, free)
    assert not res["pass"], "detached free component must FAIL"
    assert res["n_negative_edges"] == 0
    assert not res["components_grounded"]
    assert res["details"]["n_ungrounded_components"] == 1
    ug = set(res["details"]["ungrounded_example"])
    assert ug == {5, 6, 7, 8}, f"wrong component flagged: {ug}"
    # theorem retrodiction (E1_DISCHARGE §7): the ungrounded uniform mode is
    # a genuine zero mode — the clamped Hessian is NOT PD here.
    ev = float(np.linalg.eigvalsh(clamped_hessian(theta, K, free))[0])
    assert abs(ev) < 1e-9, f"expected zero mode, min-eig {ev}"
    return {"passed": True, "ungrounded_component": sorted(ug),
            "hessian_min_eig": ev}


# -----------------------------------------------------------------------------
# (iv) cross-check vs exact Hessian: 20 random small instances, mixed pass/fail
# -----------------------------------------------------------------------------
def test_hessian_crosscheck(n_instances=20):
    rows = []
    n_pass = n_fail = 0
    fail_but_pd = 0
    for k in range(n_instances):
        rng = np.random.default_rng(1000 + k)
        n = int(rng.integers(8, 15))
        fam = k % 4
        if fam == 0:      # coherent: positive couplings, near-aligned clamps
            K = random_graph_K(rng, n, 0.45, lambda: rng.uniform(0.5, 1.5))
            anchor, family = 0.0, "coherent"
        elif fam == 1:    # frustrated: mixed-sign Gaussian (ep_toy class)
            K = random_graph_K(rng, n, 0.45, lambda: rng.normal(0.0, 0.7))
            anchor, family = 0.0, "frustrated"
        elif fam == 2:    # frustrated + onsite anchor (vehicle class)
            K = random_graph_K(rng, n, 0.45, lambda: rng.normal(0.0, 0.5))
            anchor, family = 0.25, "frustrated+anchor"
        else:             # random NON-critical state (PASS⇒PD holds at any θ
            K = random_graph_K(rng, n, 0.45, lambda: rng.normal(0.0, 0.6))
            anchor, family = 0.0, "random-state"
        free = np.ones(n, bool)
        free[rng.choice(n, size=int(rng.integers(2, 4)), replace=False)] = False

        if family == "coherent":
            theta0 = rng.normal(0.0, 0.15, n)
        else:
            theta0 = rng.uniform(-np.pi, np.pi, n)

        if family == "random-state":
            theta, settled = theta0, False
        else:
            theta, settled = settle(theta0, K, free, anchor)
            assert settled, f"instance {k} failed to settle"

        res = gate(theta, K, free,
                   anchor=(anchor if anchor else None))
        ev = float(np.linalg.eigvalsh(
            clamped_hessian(theta, K, free, anchor))[0])

        # THE THEOREM'S CLAIM, asserted: gate-PASS ⇒ PD (at any θ; the (★)
        # identity is pointwise). Local-min conclusion additionally needs
        # criticality — recorded via `settled`.
        if res["pass"]:
            n_pass += 1
            assert ev > 0.0, \
                f"SOUNDNESS VIOLATION instance {k}: gate PASS but min-eig {ev}"
        else:
            n_fail += 1
            if ev > 0.0:
                fail_but_pd += 1
        rows.append({"instance": k, "family": family, "n": n,
                     "n_clamped": int(n - free.sum()),
                     "settled_critical": bool(settled),
                     "gate_pass": res["pass"],
                     "n_negative_edges": res["n_negative_edges"],
                     "components_grounded": res["components_grounded"],
                     "min_w": res["min_w"], "min_cos": res["min_cos"],
                     "hessian_min_eig": ev})
    assert n_pass >= 3 and n_fail >= 3, \
        f"instance mix not mixed enough (pass {n_pass} / fail {n_fail})"
    conservatism = fail_but_pd / n_fail if n_fail else None
    return {"passed": True, "n_instances": n_instances,
            "n_gate_pass": n_pass, "n_gate_fail": n_fail,
            "soundness_violations": 0,
            "gate_fail_but_hessian_pd": fail_but_pd,
            "conservatism_rate_fail_but_pd": conservatism,
            "note": ("sufficient-not-necessary as predicted "
                     "(E1_DISCHARGE_2026-07-04.md §4): FAIL-but-PD counts "
                     "instances the eigencheck would certify but the O(E) "
                     "sign certificate conservatively skips"),
            "instances": rows}


# -----------------------------------------------------------------------------
# (v) wallclock: O(E) timing table
# -----------------------------------------------------------------------------
def test_timing():
    table = []
    for E_target in (1_000, 10_000, 100_000, 300_000):
        rng = np.random.default_rng(E_target)
        n = max(16, E_target // 8)
        ei = rng.integers(0, n - 1, size=E_target)
        ej = ei + 1 + rng.integers(0, np.maximum(1, n - 1 - ei))
        adj = np.column_stack([ei, ej])
        kw = rng.uniform(0.5, 1.5, size=E_target)     # per-edge K (O(E) path)
        theta = rng.normal(0.0, 0.2, size=n)          # mostly coherent: BFS
        free = np.ones(n, bool)                       # traverses everything
        free[rng.choice(n, size=5, replace=False)] = False
        best = np.inf
        for _ in range(3):
            t0 = time.perf_counter()
            res = gate(theta, kw, free, adjacency=adj)
            best = min(best, time.perf_counter() - t0)
        table.append({"E": E_target, "N": n, "gate_pass": res["pass"],
                      "best_seconds": best,
                      "us_per_edge": best / E_target * 1e6})
    per_edge = [r["us_per_edge"] for r in table]
    ratio = max(per_edge) / min(per_edge)
    # EMPIRICAL linear-scaling evidence, not a proof: per-edge cost must not
    # blow up with E (quadratic would give ratio ~E_max/E_min = 300).
    assert ratio < 25.0, f"per-edge time not ~constant (ratio {ratio:.1f})"
    return {"passed": True, "table": table,
            "per_edge_ratio_max_over_min": ratio}


# -----------------------------------------------------------------------------
def main():
    results = {"tau_star": TAU_STAR}
    t0 = time.time()
    for name, fn in [
        ("0_fd_hessian_convention", test_fd_hessian_convention),
        ("i_coherent_passes", test_coherent_passes),
        ("ii_antialigned_bond_fails", test_antialigned_bond_fails),
        ("iii_detached_component_fails", test_detached_component_fails),
        ("iv_hessian_crosscheck", test_hessian_crosscheck),
        ("v_timing_OE", test_timing),
    ]:
        r = fn()
        results[name] = r
        summary = {k: v for k, v in r.items() if k != "instances"}
        print(f"{name}: PASS  {json.dumps(summary, default=float)[:300]}")
    results["all_passed"] = all(
        results[k]["passed"] for k in results if isinstance(results[k], dict))
    results["runtime_seconds"] = round(time.time() - t0, 2)
    with open(OUT_JSON, "w") as f:
        json.dump(results, f, indent=2, default=float)
    print(f"\nALL TESTS PASS — results written to {OUT_JSON} "
          f"({results['runtime_seconds']} s)")


if __name__ == "__main__":
    main()

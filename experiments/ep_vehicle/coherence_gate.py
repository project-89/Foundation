#!/usr/bin/env python3
"""
THE COHERENCE GATE — O(E) runtime certificate for E1 (the EP precondition).

Implements the sign certificate of `docs/E1_DISCHARGE_2026-07-04.md` §7 (state
half of Gap 3, `EP_GAP_LEDGER_2026-07-03.md` §Gap-3 + Appendix C item 1: the
wire-don't-prove decision). Standalone module: numpy + stdlib only. It is NOT
yet wired into the vehicle — ep_vehicle.py is frozen mid-verdict; see the
WIRING PLAN block at the bottom (prereg amendment for the NEXT run only).

THE CERTIFICATE (theorem behind it: `kuramoto_coherent_critical_strict`,
GroundedLaplacian.lean:377, PROVEN-KERNEL per E1_DISCHARGE §3; the PD ⇒
isolated-nondegenerate-strict-local-min step is PROVEN-PAPER, §5). At a state
theta with free set F and effective weights

    w_ij := K_ij · cos(theta_i − theta_j)          (K the symmetric
                                                    unordered-edge coupling)

the clamped Hessian of H = −Σ_{i<j} K_ij cos(theta_i − theta_j)
[+ Σ_{i∈F} a_i (1 − cos theta_i) if an onsite anchor is present] IS the
grounded weighted Laplacian with edge weights w_ij and grounding weights
a_i·cos(theta_i) — at ANY theta, not only critical points (the quadratic-form
identity (★), E1_DISCHARGE §2, kernel-certified in directional form). Hence:

  (a) every F-incident edge has w_ij ≥ 0 (both-clamped edges exempt), and
      every anchor grounding term a_i·cos(theta_i) ≥ 0, and
  (b) every connected component of the free subgraph reaches a clamped vertex
      (or a strictly positive anchor term) through edges with w > 0

  ⇒ clamped Hessian POSITIVE DEFINITE. If additionally theta is a clamped
  CRITICAL point (a settled state), theta is an isolated nondegenerate strict
  local minimum mod gauge (gauge handled by clamping/grounding) ⇒ the
  FiniteTempEP/EP preconditions (E1) are certified AT THIS MEASUREMENT.

SUFFICIENT, NOT NECESSARY (E1_DISCHARGE §4 honest-converse note): frustrated /
mixed-sign instances can be PD while failing the sign check — the EP toy is
exactly such an instance. The test suite measures this conservatism rate.

MARGIN REPORTING: min_w = min F-incident w_ij (the PD margin's raw material);
min_cos = min F-incident sign(K_ij)·cos(Δθ_ij) = w_ij/|K_ij| (on positive
couplings this is cos Δθ, the quantity the PLM threshold gates). τ* =
R₀(K_BKT) = 0.30320246 (LT03 decalibration; cert-enforced): a τ*-coherent
bond passes with margin cos ≥ 0.3032 > 0, i.e. |Δθ| ≤ 72.35° < 90°.

COST: O(V + E) — one vectorized pass over edges + one BFS. No eigensolve.

Conventions:
  * K as (N,N): must be SYMMETRIC (checked; writer-discipline guard in the
    spirit of EP_GAP_LEDGER Appendix A). K[i,j] is the unordered-edge weight
    of H = −Σ_{i<j} K_ij cos(Δθ) — the ep_vehicle/ep_toy convention (their W).
    If your energy uses the ordered-pair convention H = −Σ_{i,j} K_ij cos
    (Kuramoto.lean:36-37), pass K + K.T.
  * K as 1-D length-E array: per-edge weights aligned with `adjacency` given
    as an (E,2) edge list (the O(E)-pure path; e.g. W[PI_, PJ_] with PAIRS).
  * anchor: None, scalar, or per-vertex array a_i ≥ 0 of onsite pinning
    strengths −a_i cos(theta_i) in H, applied at FREE vertices (ep_vehicle's
    ANCHOR=0.25 pattern, ep_vehicle.py:168,201). Its Hessian contribution
    a_i cos(theta_i) is a grounding weight when positive and a certificate
    VIOLATION when negative (a negative diagonal term breaks the
    sum-of-squares decomposition — conservative FAIL).

Labels: the implication PASS ⇒ PD is PROVEN-KERNEL/PROVEN-PAPER as cited
above; this module is its faithful numerical transcription plus EMPIRICAL
cross-checks (coherence_gate_test.py).
"""

from collections import deque

import numpy as np

# tau* = R0(K_BKT), the decalibrated PLM coherence threshold
# (LT03_DECALIBRATION_2026-06-24.md §1; retrodicted as the PD-certificate
# boundary — EP_GAP_LEDGER Appendix C item 5).
TAU_STAR = 0.30320246


def _edge_arrays(adjacency, n):
    """Normalize adjacency to (ei, ej) int arrays. Accepts an (E,2)
    edge-list (list/array of pairs) or an (N,N) boolean/nonzero matrix."""
    A = np.asarray(adjacency)
    if A.ndim == 2 and A.shape == (n, n) and n != 2:
        iu, ju = np.nonzero(np.triu(A, 1))
        return iu.astype(np.int64), ju.astype(np.int64)
    if A.ndim == 2 and A.shape[1] == 2:
        ei = A[:, 0].astype(np.int64)
        ej = A[:, 1].astype(np.int64)
        if len(ei) and (ei.min() < 0 or ej.min() < 0
                        or ei.max() >= n or ej.max() >= n):
            raise ValueError("adjacency indices out of range")
        return ei, ej
    raise ValueError("adjacency must be an (E,2) edge list or (N,N) matrix")


def gate(theta, K, free_mask, adjacency=None, anchor=None,
         w_tol=0.0, sym_tol=1e-8, max_reported=32):
    """O(E) E1 sign certificate at a (settled) state.

    Parameters
    ----------
    theta : (N,) phases.
    K : (N,N) symmetric coupling matrix, or (E,) per-edge weights aligned
        with `adjacency` (then adjacency is REQUIRED as an (E,2) edge list).
    free_mask : (N,) bool/0-1; True = free, False = clamped.
    adjacency : optional; (E,2) edge list or (N,N) matrix. If None with a
        2-D K, edges are the nonzero upper triangle of K (O(N^2) scan; pass
        an explicit edge list for the O(E)-pure path).
    anchor : None | scalar | (N,) — onsite pinning a_i at FREE vertices.
    w_tol : nonneg float. w < -w_tol counts negative; only w > +w_tol edges
        conduct grounding (edges in [-w_tol, +w_tol] neither fail nor
        ground — conservative both ways).
    sym_tol : relative symmetry tolerance for 2-D K.

    Returns
    -------
    dict: {pass, min_w, min_cos, n_negative_edges, components_grounded,
           details}. PASS ⇒ clamped Hessian PD at theta (theorem); if theta
        is also a clamped critical point, E1 holds at theta.
    """
    theta = np.asarray(theta, dtype=float).ravel()
    n = theta.size
    free = np.asarray(free_mask).astype(bool).ravel()
    if free.size != n:
        raise ValueError("free_mask length mismatch")
    n_free = int(free.sum())
    n_clamped = n - n_free

    # --- couplings and edges -------------------------------------------------
    Karr = np.asarray(K, dtype=float)
    if Karr.ndim == 2:
        if Karr.shape != (n, n):
            raise ValueError("K matrix shape mismatch")
        kmax = float(np.max(np.abs(Karr))) if n else 0.0
        asym = float(np.max(np.abs(Karr - Karr.T))) if n else 0.0
        if asym > sym_tol * max(1.0, kmax):
            raise ValueError(
                f"K not symmetric (max |K-K^T| = {asym:.3e}); the certificate "
                "is stated for the symmetric substrate (Gap-1 decision (b))")
        if adjacency is None:
            iu, ju = np.nonzero(np.triu(Karr, 1))
            ei, ej = iu.astype(np.int64), ju.astype(np.int64)
        else:
            ei, ej = _edge_arrays(adjacency, n)
        kw = Karr[ei, ej]
    elif Karr.ndim == 1:
        if adjacency is None:
            raise ValueError("per-edge K requires an explicit adjacency list")
        ei, ej = _edge_arrays(adjacency, n)
        if Karr.size != ei.size:
            raise ValueError("per-edge K length != number of edges")
        kw = Karr
    else:
        raise ValueError("K must be (N,N) or (E,)")

    # drop zero-coupling entries (not edges)
    nz = kw != 0.0
    ei, ej, kw = ei[nz], ej[nz], kw[nz]

    # --- effective weights on F-incident edges ------------------------------
    cosd = np.cos(theta[ei] - theta[ej])
    w = kw * cosd
    f_inc = free[ei] | free[ej]              # both-clamped edges exempt
    n_f_edges = int(f_inc.sum())

    if n_f_edges:
        min_w = float(np.min(w[f_inc]))
        # signed coherence = w/|K| (= cos Δθ on positive couplings)
        min_cos = float(np.min(np.sign(kw[f_inc]) * cosd[f_inc]))
    else:
        min_w = None
        min_cos = None

    neg = f_inc & (w < -w_tol)
    n_negative = int(neg.sum())
    neg_idx = np.nonzero(neg)[0][:max_reported]
    negative_edges = [(int(ei[k]), int(ej[k]), float(w[k])) for k in neg_idx]

    # --- anchor grounding terms ----------------------------------------------
    anchor_violations = []
    ground_w = np.zeros(n)
    if anchor is not None:
        a = np.asarray(anchor, dtype=float)
        a = np.full(n, float(a)) if a.ndim == 0 else a.ravel()
        if a.size != n:
            raise ValueError("anchor length mismatch")
        ground_w = np.where(free, a * np.cos(theta), 0.0)
        bad = np.nonzero(free & (ground_w < -w_tol))[0]
        anchor_violations = [(int(i), float(ground_w[i]))
                             for i in bad[:max_reported]]
        n_anchor_neg = int((free & (ground_w < -w_tol)).sum())
    else:
        n_anchor_neg = 0

    # --- grounding BFS over the positive-w free subgraph ---------------------
    # seeds: free vertices grounded directly (positive-w edge to a clamp, or
    # positive anchor term); conduction: free-free edges with w > w_tol.
    pos = w > w_tol
    adj_list = [[] for _ in range(n)]
    seed = free & (ground_w > w_tol)
    for k in np.nonzero(pos)[0]:
        i, j = int(ei[k]), int(ej[k])
        fi, fj = free[i], free[j]
        if fi and fj:
            adj_list[i].append(j)
            adj_list[j].append(i)
        elif fi and not fj:
            seed[i] = True
        elif fj and not fi:
            seed[j] = True

    visited = np.zeros(n, dtype=bool)
    n_components = 0
    n_ungrounded = 0
    ungrounded_example = None
    for v0 in np.nonzero(free)[0]:
        if visited[v0]:
            continue
        n_components += 1
        comp, grounded = [], False
        dq = deque([int(v0)])
        visited[v0] = True
        while dq:
            u = dq.popleft()
            comp.append(u)
            if seed[u]:
                grounded = True
            for x in adj_list[u]:
                if not visited[x]:
                    visited[x] = True
                    dq.append(x)
        if not grounded:
            n_ungrounded += 1
            if ungrounded_example is None:
                ungrounded_example = comp[:max_reported]

    components_grounded = (n_ungrounded == 0)     # vacuously True if F empty
    passed = (n_free == 0) or (
        n_negative == 0 and n_anchor_neg == 0 and components_grounded)

    tau_margin = None if min_cos is None else float(min_cos - TAU_STAR)
    details = {
        "tau_star": TAU_STAR,
        "tau_star_margin": tau_margin,                 # min_cos − τ*
        "tau_star_pass": (min_cos is not None and min_cos >= TAU_STAR),
        "n_vertices": n, "n_free": n_free, "n_clamped": n_clamped,
        "n_edges": int(ei.size), "n_f_incident_edges": n_f_edges,
        "negative_edges": negative_edges,              # (i, j, w) — truncated
        "n_anchor_violations": n_anchor_neg,
        "anchor_violations": anchor_violations,        # (i, w_ground)
        "n_free_components": n_components,
        "n_ungrounded_components": n_ungrounded,
        "ungrounded_example": ungrounded_example,
        "w_tol": float(w_tol),
        "vacuous": n_free == 0,
    }
    return {"pass": bool(passed), "min_w": min_w, "min_cos": min_cos,
            "n_negative_edges": n_negative,
            "components_grounded": bool(components_grounded),
            "details": details}


# =============================================================================
# WIRING PLAN (prereg AMENDMENT for the NEXT run — NEVER retroactive on the
# in-flight verdict; ep_vehicle.py stays untouched until that run completes):
#  1. Call site: ep_vehicle.py ep_window(), AFTER th_f = settle_n(W, th, 0.0,
#     None, n) (free settle, line ~278) and BEFORE the ±BETA nudged settles.
#  2. Call: g = gate(th_f, W[PI_, PJ_], FREE_MASK.astype(bool),
#     adjacency=np.column_stack([PI_, PJ_]), anchor=ANCHOR*FREE_MASK)
#     — anchor MUST be passed: the vehicle's free Hessian carries
#     +ANCHOR*cos(theta_i) on free diagonals (ep_vehicle.py:201).
#  3. On FAIL: SKIP-UPDATE-AND-COUNT — return est=None; train_arm treats the
#     window as no-gradient (gacc unchanged, divisor = passed windows only),
#     still carries th_f, still records loss/pred; hist["gate_skips"] += 1.
#  4. On PASS: proceed to nudged settles (E1 certified at th_f; the nudged
#     branches inherit it via the A2 branch-continuation guard, beta=0.003).
#  5. EP arm only (BPTT/zo consume no E1); also log gate margins (min_w,
#     min_cos vs τ*) at certify() windows next to the eig certificate, and
#     report per-epoch skip rate beside the leak-check certificates.
#  6. Vehicle couplings are mixed-sign Gaussian → expect conservative FAILs
#     (E1_DISCHARGE §4); if the skip rate is high, the documented fallback is
#     the O(F^3) eigencheck (also sufficient, exact) at gate-FAIL windows.
#  7. Freeze this skip rule + counters as EP_VEHICLE_PREREG §10 amendment A3,
#     git-committed BEFORE the next launch.
# =============================================================================

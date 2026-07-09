#!/usr/bin/env python3
"""
ATTENTION <-> COUPLING CORRESPONDENCE — numeric sanity probe (EXPLORATORY).

Pre-registered as §4 of ATTENTION_CORRESPONDENCE_PREREG_2026-07-05.md.
This is a PLAUSIBILITY probe, NOT a verdict: it asks whether one attention
layer's update direction is *correlated* with one Kuramoto coupling-relaxation
step under the proposed map M — i.e. whether the map is non-empty — and whether
the correspondence DEGRADES when a generic value projection V is inserted (the
pre-registered break point).

THE MAP M UNDER TEST (native = the circle / torus, matching the CLR substrate):
  - tokens are phases theta_i on the circle; unit-phasor embedding x_i = (cos, sin).
  - softmax affinity A_ij = softmax_j( <Q x_i, K x_j> / sqrt(d) )  (the SAME A for
    both sides — this is the honest common object, not a fitted one).
  - attention update (residual / interacting-particle form, Geshkovski et al.):
        dx_attn_i = sum_j A_ij (V x_j) - x_i
  - Kuramoto relaxation step under the SAME A (Nunley 2026 Lemma 2 form):
        dtheta_i  = sum_j A_ij sin(theta_j - theta_i)
    lifted to the R^2 tangent at x_i:  dx_kur_i = dtheta_i * t_i, t_i=(-sin,cos).

CLAIM PROBED: with V = I, dx_kur is the TANGENTIAL (sphere-projected) part of
dx_attn, so cos(dx_attn, dx_kur) should be HIGH but < 1 (the missing radial /
normalization piece is a stated break point). With V generic (random orthogonal
or random Gaussian), the correspondence should DROP — the value projection has no
lattice analog. A high V=I number + a clear V!=I drop = evidence for the PARTIAL
verdict (affinity+phase map; value-projection does not).

Everything here is EXPLORATORY. No threshold is a verdict. No claim is proven.
"""
import json
import sys
import numpy as np


def softmax_rows(M):
    M = M - M.max(axis=1, keepdims=True)
    E = np.exp(M)
    return E / E.sum(axis=1, keepdims=True)


def cos_flat(a, b):
    a = a.reshape(-1)
    b = b.reshape(-1)
    na = np.linalg.norm(a)
    nb = np.linalg.norm(b)
    if na == 0 or nb == 0:
        return float("nan")
    return float(a @ b / (na * nb))


def per_token_mean_cos(A, B):
    """mean over tokens of cos between row-i update vectors."""
    cs = []
    for i in range(A.shape[0]):
        na = np.linalg.norm(A[i])
        nb = np.linalg.norm(B[i])
        if na > 1e-12 and nb > 1e-12:
            cs.append(A[i] @ B[i] / (na * nb))
    return float(np.mean(cs)), float(np.std(cs))


def circle_probe(n, seed, invtemp, value_mode):
    """One attention layer vs one Kuramoto step on the circle (d=2).
    value_mode in {'identity','orthogonal','gaussian'}."""
    rng = np.random.default_rng(seed)
    theta = rng.uniform(-np.pi, np.pi, size=n)
    x = np.stack([np.cos(theta), np.sin(theta)], axis=1)          # (n,2) on S^1
    t = np.stack([-np.sin(theta), np.cos(theta)], axis=1)         # unit tangents

    # random Q,K projections in R^2 (the "learned coupling" side of the map)
    Wq = rng.normal(size=(2, 2)) / np.sqrt(2)
    Wk = rng.normal(size=(2, 2)) / np.sqrt(2)
    Q = x @ Wq.T
    K = x @ Wk.T
    scores = (Q @ K.T) * invtemp / np.sqrt(2)                     # (n,n)
    A = softmax_rows(scores)                                      # affinity = coupling

    # value matrix
    if value_mode == "identity":
        V = np.eye(2)
    elif value_mode == "orthogonal":
        g = rng.normal(size=(2, 2))
        Vq, _ = np.linalg.qr(g)
        V = Vq
    elif value_mode == "gaussian":
        V = rng.normal(size=(2, 2)) / np.sqrt(2)
    else:
        raise ValueError(value_mode)

    # attention update (residual / particle form)
    dx_attn = A @ (x @ V.T) - x                                   # (n,2)

    # Kuramoto step under the SAME affinity, lifted to the tangent
    # dtheta_i = sum_j A_ij sin(theta_j - theta_i)
    dtheta = (A * np.sin(theta[None, :] - theta[:, None])).sum(axis=1)
    dx_kur = dtheta[:, None] * t                                  # (n,2)

    glob = cos_flat(dx_attn, dx_kur)
    ptok_mean, ptok_std = per_token_mean_cos(dx_attn, dx_kur)

    # decomposition: with V=I, dx_kur should equal the tangential part of dx_attn.
    radial = np.sum(dx_attn * x, axis=1, keepdims=True) * x       # component along x
    tangential = dx_attn - radial
    tang_frac = float(np.linalg.norm(tangential) / (np.linalg.norm(dx_attn) + 1e-15))
    cos_tang_kur = cos_flat(tangential, dx_kur)                   # isolate the map's claim

    return {
        "value_mode": value_mode,
        "global_cos": glob,
        "per_token_cos_mean": ptok_mean,
        "per_token_cos_std": ptok_std,
        "tangential_fraction_of_attn": tang_frac,
        "cos_tangential_vs_kuramoto": cos_tang_kur,
    }


def sphere_probe(n, d, seed, invtemp, value_mode):
    """Same idea on S^{d-1} (Geshkovski's native geometry) for d>2, to show the
    map is not a d=2 artifact. Kuramoto analog = tangential projection of the
    attention pull (the interacting-particle projector P_x)."""
    rng = np.random.default_rng(seed)
    X = rng.normal(size=(n, d))
    X /= np.linalg.norm(X, axis=1, keepdims=True)                 # on S^{d-1}
    Wq = rng.normal(size=(d, d)) / np.sqrt(d)
    Wk = rng.normal(size=(d, d)) / np.sqrt(d)
    scores = (X @ Wq.T) @ (X @ Wk.T).T * invtemp / np.sqrt(d)
    A = softmax_rows(scores)
    if value_mode == "identity":
        V = np.eye(d)
    elif value_mode == "orthogonal":
        Vq, _ = np.linalg.qr(rng.normal(size=(d, d)))
        V = Vq
    else:
        V = rng.normal(size=(d, d)) / np.sqrt(d)
    dx_attn = A @ (X @ V.T) - X
    # sphere-projected (tangential) attention flow = Geshkovski particle update
    radial = np.sum(dx_attn * X, axis=1, keepdims=True) * X
    dx_proj = dx_attn - radial
    glob = cos_flat(dx_attn, dx_proj)
    return {
        "value_mode": value_mode,
        "d": d,
        "cos_attn_vs_sphereprojected": glob,
    }


def run(seeds, n, invtemp):
    out = {"config": {"seeds": seeds, "n": n, "invtemp": invtemp}, "circle": {}, "sphere": {}}
    for vm in ["identity", "orthogonal", "gaussian"]:
        rows = [circle_probe(n, s, invtemp, vm) for s in seeds]
        agg = {}
        for k in ["global_cos", "per_token_cos_mean", "tangential_fraction_of_attn",
                  "cos_tangential_vs_kuramoto"]:
            vals = np.array([r[k] for r in rows], float)
            agg[k] = {"mean": float(np.nanmean(vals)), "std": float(np.nanstd(vals))}
        out["circle"][vm] = agg
    for vm in ["identity", "orthogonal", "gaussian"]:
        rows = [sphere_probe(n, 8, s, invtemp, vm) for s in seeds]
        vals = np.array([r["cos_attn_vs_sphereprojected"] for r in rows], float)
        out["sphere"][vm] = {"d": 8,
                             "cos_attn_vs_sphereprojected": {"mean": float(np.nanmean(vals)),
                                                             "std": float(np.nanstd(vals))}}
    return out


if __name__ == "__main__":
    seeds = list(range(42, 62))          # 20 seeds
    n = 64                               # tokens
    invtemp = 4.0                        # softmax sharpness (content-routing regime)
    res = run(seeds, n, invtemp)
    print(json.dumps(res, indent=2))
    with open(sys.argv[1] if len(sys.argv) > 1 else
              "attention_correspondence_probe_results.json", "w") as f:
        json.dump(res, f, indent=2)

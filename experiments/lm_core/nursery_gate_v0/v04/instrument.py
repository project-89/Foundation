"""Coherence-capital instrument for organism v0.4 (observational; never feeds back into learning).

v0.4 adds hidden_readout(): the canonical NPD computed on the HIDDEN population only (declared adaptation:
the P and L interface layers, which bond to everything, are excluded, as the v0.3 report recommended), plus
the per-module lock radius rho = max_k |wrap(theta_k - psi_m)|, the error term of the proven approximate-lock
quotient bound (ApproximateLockedQuotient.lean). v0.3 docstring follows.

Coherence-capital instrument for organism v0.3.

Uses the canonical functions from canon_metrics.py, a byte-identical vendored copy of
coherence_lattice/metrics/canon_metrics.py (see PROVENANCE.md; smoke_test.py checks the hash):
    C = I_phase * rho,   rho = N_active * K_bar * B_fb * (1 + beta_npd * NPD)      (LT-01 Def 2.1, 1.10)
with tau_PLM* = R0(2/pi) = 0.30320246, tau_PAS = 0.5 and beta_npd = 0.1 (the canon's named free postulate;
every factor is also reported separately so no conclusion rests on beta_npd).

Declared adaptations (the canon instrument is written for nonnegative real couplings):
  * K_bar and B_fb are computed on coupling MAGNITUDES |C_kj| over the structural adjacency.
  * NPD's PLM gate is the canon's in-phase test cos(theta_i - theta_j) >= tau*. For Hermitian bodies a pair
    locked at a nonzero bond offset reads as unlocked; this is the canon object, not a gauge-aware one.
  * Amplitudes are all 1 (phase-only oscillators), so N_active = N * sigma(1) = 0.990 N.
Two state families are measured: cue-driven (A cues clamped, as in a query) and resting (no clamp).
"""

from __future__ import annotations

import importlib.util
import os
import sys

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
_spec = importlib.util.spec_from_file_location("canon_metrics_v04", os.path.join(HERE, "canon_metrics.py"))
canon = importlib.util.module_from_spec(_spec)
sys.modules["canon_metrics_v04"] = canon
_spec.loader.exec_module(canon)

CANON_SHA256 = "ab6c26c1058dd3deef0613da9f112e3f5ab62d24532c462977955180eafde884"
CUE_REPS = 4
REST_REPS = 8


def state_metrics(theta: np.ndarray, Cmag: np.ndarray, adj: np.ndarray) -> dict:
    m = canon.compute_all_canon_metrics(theta, np.ones_like(theta), Cmag, adj)
    return {"C": float(m.C), "I_phase": float(m.I_phase), "rho": float(m.rho), "NPD": int(m.NPD),
            "K_bar": float(m.K_bar), "B_fb": float(m.B_fb), "N_active": float(m.N_active),
            "levels": len(m.npd_hierarchy or []),
            "clusters0": (m.npd_hierarchy[0].n_clusters if m.npd_hierarchy else 1)}


def summarize(rows: list[dict]) -> dict:
    out = {}
    for k in ("C", "I_phase", "rho", "NPD", "K_bar", "B_fb", "levels", "clusters0"):
        v = np.array([r[k] for r in rows], dtype=float)
        out[k] = round(float(v.mean()), 6)
    out["NPD_max"] = int(max(r["NPD"] for r in rows))
    out["NPD_hist"] = np.bincount([r["NPD"] for r in rows]).tolist()
    return out


META_GROUPS = 4


def meta_readout(states: np.ndarray, n_hidden: int) -> dict | None:
    """Meta-oscillator readout (non-canon, declared): split H into META_GROUPS index groups (the modules of a
    modular body; the same index groups in a dense body, as the matched reading). Per state, each group's
    resultant r_g = |mean z| says how locked the group is (a meta-oscillator when near 1), and
    meta_pas = |sum_g r_g e^{i psi_g}| / sum_g r_g says how aligned the meta-oscillators are with each other."""
    if n_hidden == 0:
        return None
    z = np.exp(1j * states[:, 32:32 + n_hidden]).reshape(states.shape[0], META_GROUPS, -1)
    res = z.mean(axis=2)
    r = np.abs(res)
    meta_pas = np.abs(res.sum(axis=1)) / np.maximum(r.sum(axis=1), 1e-12)
    return {"group_lock": round(float(r.mean()), 6), "meta_pas": round(float(meta_pas.mean()), 6)}


def hidden_readout(states: np.ndarray, org) -> dict | None:
    b = org.body
    if b.n_hidden == 0:
        return None
    H = b.hidden
    adj = org.mask[H, H]
    rows, radii = [], []
    size = b.n_hidden // max(b.modules, 1) if b.modules else b.n_hidden
    for th in states:
        h = th[H]
        d, hier = canon.compute_NPD_canon(h, np.ones_like(h), adj, tau_PLM=canon.TAU_PLM_CANON)
        rows.append((d, len(hier), hier[0].n_clusters if hier else 1,
                     float(np.abs(np.mean(np.exp(1j * h))))))
        if b.modules:
            zz = np.exp(1j * h).reshape(b.modules, size)
            psi = np.angle(zz.mean(axis=1))
            radii.append(float(np.max(np.abs(np.angle(zz * np.exp(-1j * psi)[:, None])), axis=1).mean()))
    npd = np.array([r[0] for r in rows])
    out = {"NPD_hidden": round(float(npd.mean()), 6), "NPD_hidden_max": int(npd.max()),
           "NPD_hidden_hist": np.bincount(npd).tolist(),
           "clusters0_hidden": round(float(np.mean([r[2] for r in rows])), 6),
           "PAS_hidden": round(float(np.mean([r[3] for r in rows])), 6)}
    if radii:
        out["lock_radius"] = round(float(np.mean(radii)), 6)
    return out


def measure(org, world, seed: int, tag: int) -> dict:
    """Capital readout at one checkpoint. Uses its own RNG streams, so it never perturbs the organism."""
    Cmag = np.abs(org.C)
    adj = org.mask
    cue_rng = np.random.default_rng([seed, 31, tag])
    dyn = np.random.default_rng([seed, 32, tag])
    cues, masks = [], []
    for c in world.cues("A"):
        n, m = world.present(c, cue_rng, CUE_REPS)
        cues.append(n); masks.append(m)
    states = org.settle(np.concatenate(cues), np.concatenate(masks), rng=dyn)
    rest = org.rest(REST_REPS, np.random.default_rng([seed, 33, tag]))
    cue_rows = [state_metrics(th, Cmag, adj) for th in states]
    rest_rows = [state_metrics(th, Cmag, adj) for th in rest]
    return {"cue": summarize(cue_rows), "rest": summarize(rest_rows),
            "cue_meta": meta_readout(states, org.body.n_hidden), "rest_meta": meta_readout(rest, org.body.n_hidden),
            "cue_hidden": hidden_readout(states, org), "rest_hidden": hidden_readout(rest, org),
            "coupling_absmean": round(float(Cmag[adj].mean()), 6),
            "coupling_absmax": round(float(Cmag.max()), 6)}

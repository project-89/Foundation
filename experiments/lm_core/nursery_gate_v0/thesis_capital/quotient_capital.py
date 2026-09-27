"""Thesis instrument QC-1: coherence capital on the meta-oscillator quotient (observational only).

Every definition is taken from the program's canon; nothing here has a new free parameter.

  canon capital (LT-01)      C = I_phase * rho,  rho = N_active * K_bar * B_fb * (1 + beta_npd * NPD)
                             computed by the vendored, hash-checked canon_metrics.py (v03/canon_metrics.py),
                             dials unchanged: tau_PLM = R0(2/pi) = 0.30320246, tau_PAS = 0.5, beta_npd = 0.1
                             (a named free postulate), activation tau = 0.1.
  quotient (Lean)            WeightedDirectedQuotient.clusterPhasor:  Z_I = sum_{a in I} m_a exp(i theta_a),
                             with mass m_a = sigma(a_a) (LT-01 Def 1.1 soft activation);
                             KuramotoTopologyTransport.pushforwardCoupling:  K_IJ = sum_{a in I, b in J} |C_ab|;
                             quotient adjacency = any structural bond between the blocks (the canon NPD
                             coarse-graining rule, canon_metrics.py compute_NPD_canon).
  energy alignment (Lean)    OscillatoryCoherenceCapitalGrowth.energyReserveAlignment = ceiling - kuramotoEnergy,
                             normalized as canon_metrics.compute_I_H_compat:  I_E = -H / H_max  in [-1, 1], with the
                             Hermitian energy the organism descends,  H = -1/2 Re sum_kj C_kj conj(x_k) x_j,
                             H_max = 1/2 sum_kj |C_kj| |x_k| |x_j|,  x_k = m_k exp(i theta_k).
                             Alignment is abstract in Lean's npdCapital, so C_E = I_E * rho is a canon composite.
  structural depth (engine)  lattice_engine/src/npd.rs: effective_rank = exp(spectral entropy) of the |C|-weighted
                             graph Laplacian, and NPD_spec = 1 + #significant eigengaps (min_factor 10, top_frac 0.3,
                             uncapped: the G3 PUNCH 1 default).

The one construction that is a declared choice is the PARTITION: each hidden module (v0.3 modular) or register
(v0.5) is one block; P and L units are singletons; the v0.3 dense body uses the same 4 index groups as the matched
reading (as v03/instrument.py meta_readout did); flat bodies have no hidden units, so their quotient is the full
graph. A block enters the canon formulas with activation s_I = |Z_I| / |I| in [0, 1] (the realized fraction of the
block's phasor: 1 for a fully engaged, fully locked block, which then acts as one oscillator; less for a quiet or
unlocked block). This is passed to the unmodified canon code through the exact inverse of sigma.
With every block a singleton the quotient panel equals the canon full-graph panel (checked in smoke.py).
"""

from __future__ import annotations

import hashlib
import importlib.util
import os
import sys

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
CANON_PATH = os.path.join(os.path.dirname(HERE), "v03", "canon_metrics.py")
CANON_SHA256 = "ab6c26c1058dd3deef0613da9f112e3f5ab62d24532c462977955180eafde884"
_spec = importlib.util.spec_from_file_location("canon_metrics_qc1", CANON_PATH)
canon = importlib.util.module_from_spec(_spec)
sys.modules["canon_metrics_qc1"] = canon
_spec.loader.exec_module(canon)

SIGMA_TAU = 0.1
TAU_STAR = canon.TAU_PLM_CANON
NPD_SPEC_MIN_FACTOR = 10.0
NPD_SPEC_TOP_FRAC = 0.3
DENSE_GROUPS = 4


def canon_sha256() -> str:
    return hashlib.sha256(open(CANON_PATH, "rb").read()).hexdigest()


def partition(n_total: int, n_hidden: int, modules: int) -> list[np.ndarray]:
    """P and L singletons (units 0..31), then the hidden blocks."""
    blocks = [np.array([k]) for k in range(32)]
    if n_hidden:
        g = modules if modules else DENSE_GROUPS
        size = n_hidden // g
        blocks += [np.arange(32 + m * size, 32 + (m + 1) * size) for m in range(g)]
    assert sum(len(b) for b in blocks) == n_total
    return blocks


def _amp_for_sigma(s: np.ndarray) -> np.ndarray:
    """Exact inverse of canon soft_activation (up to its 1e-12 regularizer): sigma(a) = s."""
    s = np.clip(s, 0.0, 1.0 - 1e-12)
    return SIGMA_TAU * np.sqrt(s / (1.0 - s))


def _canon(theta, amp, K, adj) -> dict:
    m = canon.compute_all_canon_metrics(theta, amp, K, adj)
    return {"C": float(m.C), "I_phase": float(m.I_phase), "rho": float(m.rho), "N_active": float(m.N_active),
            "K_bar": float(m.K_bar), "B_fb": float(m.B_fb), "NPD": int(m.NPD),
            "clusters0": (m.npd_hierarchy[0].n_clusters if m.npd_hierarchy else 1)}


def energy_alignment(theta, weight, C) -> float:
    x = weight * np.exp(1j * theta)
    H = -0.5 * float(np.real(np.conj(x) @ (C @ x)))
    Hmax = 0.5 * float(np.abs(x) @ (np.abs(C) @ np.abs(x)))
    return -H / Hmax if Hmax > 1e-12 else 0.0


def quotient_state(theta, amp, blocks):
    m = canon.soft_activation(amp, SIGMA_TAU)
    Z = np.array([np.sum(m[b] * np.exp(1j * theta[b])) for b in blocks])
    size = np.array([len(b) for b in blocks], dtype=float)
    mass = np.array([m[b].sum() for b in blocks])
    s = np.abs(Z) / size
    lock = np.abs(Z) / np.maximum(mass, 1e-12)
    return np.angle(Z), s, lock


def quotient_coupling(Cmag, mask, blocks):
    Q = len(blocks)
    KQ = np.zeros((Q, Q))
    AQ = np.zeros((Q, Q), dtype=bool)
    for i, bi in enumerate(blocks):
        for j, bj in enumerate(blocks):
            if i != j:
                KQ[i, j] = Cmag[np.ix_(bi, bj)].sum()
                AQ[i, j] = bool(mask[np.ix_(bi, bj)].any())
    return KQ, AQ


def laplacian_spectrum(Cmag, mask) -> dict:
    """npd.rs build_k_laplacian + spectral_entropy/effective_rank + measure_npd_spec_v3 (uncapped)."""
    W = np.where(mask, Cmag, 0.0)
    L = np.diag(W.sum(axis=1)) - W
    eig = np.sort(np.linalg.eigvalsh(0.5 * (L + L.T)))
    pos9 = eig[eig > 1e-9]
    if pos9.size and pos9.sum() > 1e-12:
        p = pos9 / pos9.sum()
        p = p[p > 1e-12]
        H = float(-(p * np.log(p)).sum())
    else:
        H = 0.0
    pos6 = eig[eig > 1e-6]
    if pos6.size < 2:
        spec = int(pos6.size)
    else:
        gaps = np.diff(pos6)
        srt = np.sort(gaps)
        med = max(srt[len(srt) // 2], 1e-9)
        mx = max(srt[-1], 1e-9)
        spec = int(np.sum((gaps > med * NPD_SPEC_MIN_FACTOR) & (gaps > mx * NPD_SPEC_TOP_FRAC))) + 1
    return {"effective_rank": float(np.exp(H)) if H > 0 else 0.0, "NPD_spec": spec}


def state_panel(theta, amp, C, mask, blocks, KQ, AQ) -> dict:
    Cmag = np.abs(C)
    full = _canon(theta, amp, Cmag, mask)
    Th, s, lock = quotient_state(theta, amp, blocks)
    quo = _canon(Th, _amp_for_sigma(s), KQ, AQ)
    m = canon.soft_activation(amp, SIGMA_TAU)
    Cm = np.where(mask, C, 0.0)
    I_E = energy_alignment(theta, m, Cm)
    I_E_amp = energy_alignment(theta, amp, Cm)
    hid = [i for i, b in enumerate(blocks) if len(b) > 1]
    n_locked = int(sum(lock[i] >= TAU_STAR for i in hid))
    out = {f"full_{k}": v for k, v in full.items()}
    out.update({f"Q_{k}": v for k, v in quo.items()})
    out.update({"I_E": I_E, "I_E_amp": I_E_amp,
                "C_EQ": I_E * quo["rho"], "C_E_full": I_E * full["rho"],
                "hidden_block_lock": float(np.mean(lock[hid])) if hid else None,
                "hidden_block_s": float(np.mean(s[hid])) if hid else None,
                "hidden_blocks_locked": n_locked if hid else None,
                "hidden_amp_mean": float(amp[32:].mean()) if amp.size > 32 else None,
                "io_amp_mean": float(amp[:32].mean())})
    return out



def summarize(rows: list[dict]) -> dict:
    out = {}
    for k in rows[0]:
        vals = [r[k] for r in rows if r[k] is not None]
        if not vals:
            out[k] = None
        else:
            out[k] = round(float(np.mean(vals)), 8)
    out["Q_NPD_max"] = int(max(r["Q_NPD"] for r in rows))
    out["full_NPD_max"] = int(max(r["full_NPD"] for r in rows))
    return out


def measure_states(states_theta, states_amp, C, mask, blocks) -> dict:
    KQ, AQ = quotient_coupling(np.abs(C), mask, blocks)
    rows = [state_panel(th, a, C, mask, blocks, KQ, AQ) for th, a in zip(states_theta, states_amp)]
    return summarize(rows)


def structural(C, mask, blocks) -> dict:
    Cmag = np.abs(C)
    KQ, AQ = quotient_coupling(Cmag, mask, blocks)
    out = {f"full_{k}": v for k, v in laplacian_spectrum(Cmag, mask).items()}
    out.update({f"Q_{k}": v for k, v in laplacian_spectrum(KQ, AQ).items()})
    out["coupling_absmean"] = round(float(Cmag[mask].mean()), 8)
    return out

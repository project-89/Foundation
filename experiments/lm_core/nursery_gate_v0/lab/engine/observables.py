"""Observables of the organism, computed from its state and couplings with the canon's own code where the canon has it.

Every function reads; none decides anything the organism does.
- mouth: MOUTH's per-code agreement on L (decode's score before its argmax), global-phase invariant.
- coherence: phase synchrony |mean exp(i theta)| of a group of units (minimal_scaffold.measure_coherence's quantity).
- energy: the organism's energy H (v05.energy) without the drive terms.
- key_matches: the W1 key match of a presentation against every register's key rows C[H_r, P] (_W1Address.key_match).
- bond alignment: c_kj = cos(theta_k - theta_j - arg C_kj), the alignment of each coupled pair; the energy of a bond is
  -|C_kj| a_k a_j c_kj. The CLR's survival line (CLRBondCollapse.lean): a bond keeps its coupling iff its mean alignment
  exceeds 4/r* = 0.578 (r* = 6.92).
- canon panel: thesis_capital.quotient_capital.state_panel (I_phase, N_active, K_bar, B_fb, NPD, rho, C on the full
  graph and on the quotient; I_E). The P-H-L graph is bipartite at birth (B_fb = rho = C = 0 exactly); learned bonds
  within registers close odd cycles, so B_fb stays near 0 (about 0.003 trained): reported as the canon computes them
  (QC-1, meter v2 DOES_NOT_TRACK).
- structural: the |C| Laplacian's effective rank and NPD_spec (npd.rs).
- spectra: the eigenvalues of the Hermitian coupling matrix C.
- jacobian: the relaxation rates (-Re eigenvalues of the deterministic drift's Jacobian in real coordinates) at a state,
  with each mode's weight on P, L and H (check_memory_kernel.spectrum).
"""

from __future__ import annotations

import numpy as np

from . import NG  # noqa: F401  (paths)
from thesis_capital import quotient_capital as Q
from w1 import organism_w1 as ow

N = 64
P, L, H = slice(0, 16), slice(16, 32), slice(32, 64)
R_STAR = 6.92
CLR_LINE = 4.0 / R_STAR
BLOCKS = Q.partition(64, 32, 16)


def registers(n_registers=16):
    size = 32 // n_registers
    return [np.arange(32 + m * size, 32 + (m + 1) * size) for m in range(n_registers)]


REGS = registers()


def mouth(wL: np.ndarray, codes: np.ndarray) -> np.ndarray:
    th = np.angle(wL)
    return np.abs(np.mean(np.exp(1j * (th[None, :] - codes)), axis=1))


def coherence(w: np.ndarray, units) -> float:
    z = w[units]
    return float(np.abs(np.mean(np.exp(1j * np.angle(z)))))


def module_state(w: np.ndarray) -> dict:
    a = np.abs(w)
    return {"coh_P": coherence(w, P), "coh_L": coherence(w, L), "coh_H": coherence(w, H),
            "amp_P": float(a[P].mean()), "amp_L": float(a[L].mean()), "amp_H": float(a[H].mean()),
            "reg_amp": [float(a[u].mean()) for u in REGS],
            "reg_coh": [coherence(w, u) for u in REGS]}


def energy(w: np.ndarray, org, mu_extra=None) -> float:
    b = org.body
    mu, g, s = ow.v05.mu_g_vectors(b)
    if mu_extra is not None:
        mu = mu + mu_extra
    return float(ow.v05.energy(w[None, :], org.C, mu, g, s, b.lam, b.module_index(), b.modules)[0])


def key_matches(C: np.ndarray, cue: np.ndarray, mask: np.ndarray) -> list[float]:
    u = np.where(mask, np.exp(1j * cue), 0.0)
    out = []
    for units in REGS:
        K = C[np.ix_(units, np.arange(16))]
        out.append(float(np.mean(np.abs(K @ u) / (np.linalg.norm(K, axis=1) * np.linalg.norm(u) + 1e-12))))
    return out


def drives(C: np.ndarray, w: np.ndarray) -> list[float]:
    """The input each register receives from the sensory layer, |C[H_r, P] w_P| per unit, averaged over the pair."""
    h = C[H, P] @ w[P]
    return [float(np.abs(h[u - 32]).mean()) for u in REGS]


def bond_alignment(C: np.ndarray, mask: np.ndarray, samples: np.ndarray, tol: float = 1e-3) -> dict:
    """Mean alignment c_kj over samples (S, 64) for every coupled pair k < j with |C_kj| > tol, and the CLR line."""
    iu, ju = np.where(np.triu(mask & (np.abs(C) > tol), 1))
    if len(iu) == 0:
        return {"n": 0}
    th = np.angle(samples)
    c = np.cos(th[:, iu] - th[:, ju] - np.angle(C[iu, ju])[None, :]).mean(axis=0)
    mag = np.abs(C[iu, ju])
    strong = mag >= np.quantile(mag, 0.75)
    per_reg = []
    for units in REGS:
        sel = np.isin(iu, units) | np.isin(ju, units)
        per_reg.append(float(np.mean(c[sel] > CLR_LINE)) if sel.any() else None)
    return {"n": int(len(iu)), "mean": float(c.mean()), "above_line": float(np.mean(c > CLR_LINE)),
            "strong_above_line": float(np.mean(c[strong] > CLR_LINE)), "line": CLR_LINE, "per_register": per_reg,
            "hist": np.histogram(c, bins=20, range=(-1, 1))[0].tolist()}


def canon_panel(w: np.ndarray, C: np.ndarray, mask: np.ndarray) -> dict:
    KQ, AQ = Q.quotient_coupling(np.abs(C), mask, BLOCKS)
    p = Q.state_panel(np.angle(w), np.abs(w), C, mask, BLOCKS, KQ, AQ)
    return {k: (float(v) if isinstance(v, (float, np.floating)) else v) for k, v in p.items()}


def structural(C: np.ndarray, mask: np.ndarray) -> dict:
    return {k: (float(v) if isinstance(v, (float, np.floating)) else int(v) if isinstance(v, (int, np.integer)) else v)
            for k, v in Q.structural(C, mask, BLOCKS).items()}


def spectrum_C(C: np.ndarray) -> list[float]:
    return np.linalg.eigvalsh(0.5 * (C + np.conj(C.T))).astype(float).tolist()


def _drift_real(org, x, cue=None, mask=None, mu_extra=None):
    w = (x[:N] + 1j * x[N:])[None, :]
    b = org.body
    mu, g, s = ow.v05.mu_g_vectors(b)
    if mu_extra is not None:
        mu = mu + mu_extra
    modidx = b.module_index()
    onehot = np.stack([(modidx == m).astype(float) for m in range(b.modules)], axis=1)
    f = ow.fast_drift(w, org.C, mu, g, s, b.lam, onehot)
    if cue is not None:
        f[:, P] += org.phys.clamp_strength * np.where(mask, np.exp(1j * cue), 0.0)
    return np.concatenate([f[0].real, f[0].imag])


def jacobian(org, w: np.ndarray, cue=None, mask=None, mu_extra=None, eps: float = 1e-6) -> dict:
    """Relaxation spectrum at state w: rates = -Re(eig J), freqs = Im(eig J), and each mode's weight on P, L, H."""
    x0 = np.concatenate([w.real, w.imag])
    J = np.zeros((2 * N, 2 * N))
    for k in range(2 * N):
        e = np.zeros(2 * N)
        e[k] = eps
        J[:, k] = (_drift_real(org, x0 + e, cue, mask, mu_extra) - _drift_real(org, x0 - e, cue, mask, mu_extra)) / (2 * eps)
    lam, vec = np.linalg.eig(J)
    wgt = np.abs(vec) ** 2
    tot = wgt.sum(0)
    where = {}
    for name, sl in (("P", P), ("L", L), ("H", H)):
        where[name] = ((wgt[sl].sum(0) + wgt[N + sl.start:N + sl.stop].sum(0)) / tot).tolist()
    order = np.argsort(-lam.real)
    return {"rates": (-lam.real[order]).tolist(), "freqs": lam.imag[order].tolist(),
            "P": [where["P"][i] for i in order], "L": [where["L"][i] for i in order],
            "H": [where["H"][i] for i in order]}


def organism_from_meta(meta: dict, vals: np.ndarray):
    """A stored track's organism at one coupling snapshot (body, physics and the masked couplings; Hermitian)."""
    body = ow.Body(**meta["body"])
    phys = ow.Physics(**meta["phys"])
    mask, _ = ow.v05.build_structure(body, np.random.default_rng(0))      # the mask depends on the body only
    C = np.zeros((body.n, body.n), dtype=np.complex128)
    idx = np.asarray(meta["c_index"])
    C[idx[:, 0], idx[:, 1]] = vals
    C[idx[:, 1], idx[:, 0]] = np.conj(vals)
    return ow.Organism(body=body, phys=phys, C=C, mask=mask, rng=np.random.default_rng(0))


def register_table(sc) -> list[dict]:
    """The controller's records of each register: carved, key count, evidence-gate state, last use, quench."""
    out = []
    eg = getattr(sc, "_eg_state", {})
    last = getattr(sc, "_last_use", None)
    clock = getattr(sc, "_clock", None)
    for m in range(getattr(sc, "n_registers", 16)):
        g = eg.get(m)
        out.append({"carved": bool(sc.carved[m]) if hasattr(sc, "carved") else None,
                    "n_acc": int(sc.n_acc[m]) if hasattr(sc, "n_acc") else None,
                    "eg_S": float(g["S"]) if g else 0.0, "eg_trials": int(g["trials"]) if g else 0,
                    "eg_fails": int(g["fails"]) if g else 0,
                    "idle": (int(clock - last[m]) if (last is not None and clock is not None) else None)})
    return out


def episode_observables(sc, w_read: np.ndarray, samples: np.ndarray | None, cue, mask, codes) -> dict:
    """The per-episode panel the probe stores with every episode."""
    org = sc.organism
    C, msk = org.C, org.mask
    out = {"mouth": mouth(w_read[L], codes).tolist(), **module_state(w_read), "energy": energy(w_read, org),
           "drives": drives(C, w_read)}
    if cue is not None:
        out["key_match"] = key_matches(C, np.asarray(cue), np.asarray(mask, dtype=bool))
    out["canon"] = canon_panel(w_read, C, msk)
    if samples is not None and len(samples):
        out["clr"] = bond_alignment(C, msk, samples)
    return out

"""Meter v2 panel for one organism checkpoint. Uses QC-1's quotient machinery and the hash-checked canon it vendors
(qc.canon); adds NPD_ms (rest ensemble) and B_fb_v2 (full and quotient graph), and the capital composites:
  base = I_phase * N_active * K_bar                       (canon factors, per state)
  C_canon = base * B_fb * (1 + beta NPD_canon)            (== canon C; asserted)
  C_bfb2  = base * B_fb_v2 * (1 + beta NPD_canon)         (B_fb repair only)
  C_npd2  = base * B_fb * (1 + beta NPD_ms)               (NPD repair only)
  C_v2    = base * B_fb_v2 * (1 + beta NPD_ms)            (both; the Meter v2 capital)
on the quotient graph (Q_*, QC-1's primary construction) for cue and rest families, and on the full graph (full_*)
for the cue family. beta = canon BETA_NPD_POSTULATE (0.1, the named free postulate). NPD_ms is a per-checkpoint
structural factor read from S_REST unclamped settles over units with mean soft activation >= 0.5."""
import numpy as np
import quotient_capital as qc
from meter_v2 import npd_ms, compute_B_fb_v2

canon = qc.canon
BETA = canon.BETA_NPD_POSTULATE
S_REST = 256
ACTIVE_SIGMA = 0.5


def _bfb2(K, adj, amp):
    return compute_B_fb_v2(K, adj, amp, tau=qc.SIGMA_TAU, soft_activation=canon.soft_activation)


def _composites(m, bfb2, depth, pre):
    base = m["I_phase"] * m["N_active"] * m["K_bar"]
    c = base * m["B_fb"] * (1 + BETA * m["NPD"])
    assert abs(c - m["C"]) <= 1e-9 * max(1.0, abs(m["C"])), (c, m["C"])
    return {f"{pre}C_canon": m["C"], f"{pre}C_bfb2": base * bfb2 * (1 + BETA * m["NPD"]),
            f"{pre}C_npd2": base * m["B_fb"] * (1 + BETA * depth), f"{pre}C_v2": base * bfb2 * (1 + BETA * depth),
            f"{pre}B_fb": m["B_fb"], f"{pre}B_fb_v2": bfb2, f"{pre}NPD_canon": m["NPD"], f"{pre}I_phase": m["I_phase"]}


def _state(th, a, Cmag, mask, blocks, KQ, AQ, depth, full):
    Th, s, _ = qc.quotient_state(th, a, blocks)
    aq = qc._amp_for_sigma(s)
    out = _composites(qc._canon(Th, aq, KQ, AQ), _bfb2(KQ, AQ, aq), depth, "Q_")
    if full:
        out.update(_composites(qc._canon(th, a, Cmag, mask), _bfb2(Cmag, mask, a), depth, "full_"))
    return out


def _mean(rows):
    return {k: float(np.mean([r[k] for r in rows])) for k in rows[0]}


def panel(cue_th, cue_amp, rest_th, rest_amp, C, mask, blocks):
    Cmag = np.abs(C)
    KQ, AQ = qc.quotient_coupling(Cmag, mask, blocks)
    sig = canon.soft_activation(rest_amp, qc.SIGMA_TAU).mean(axis=0)
    active = sig >= ACTIVE_SIGMA
    depth, levels, maxw = npd_ms(rest_th, active)
    cue = _mean([_state(t, a, Cmag, mask, blocks, KQ, AQ, depth, True) for t, a in zip(cue_th, cue_amp)])
    rest = _mean([_state(t, a, Cmag, mask, blocks, KQ, AQ, depth, False) for t, a in zip(rest_th, rest_amp)])
    struct = {"NPD_ms": depth, "NPD_ms_n_active": int(active.sum()), "NPD_ms_max_width": round(float(maxw), 4)}
    return {"cue": {**cue, "NPD_ms": depth}, "rest": {**rest, "NPD_ms": depth}, "struct": struct,
            "NPD_ms_levels": levels}

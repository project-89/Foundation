#!/usr/bin/env python3
"""QC-1 instrument smoke: canon hash, the singleton-partition identity, energy-alignment and spectrum limits."""

from __future__ import annotations

import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)

import numpy as np  # noqa: E402

import quotient_capital as qc  # noqa: E402


def check(name, ok):
    print(f"{'ok  ' if ok else 'FAIL'} {name}")
    if not ok:
        sys.exit(1)


check("vendored canon_metrics sha256", qc.canon_sha256() == qc.CANON_SHA256)

rng = np.random.default_rng(7)
N = 64
mask = np.ones((N, N), dtype=bool)
np.fill_diagonal(mask, False)
mask[:16, 16:32] = mask[16:32, :16] = False
U = rng.standard_normal((N, N)) + 1j * rng.standard_normal((N, N))
C = np.triu(U, 1)
C = np.where(mask, C + np.conj(C.T), 0.0)
single = [np.array([k]) for k in range(N)]
KQ, AQ = qc.quotient_coupling(np.abs(C), mask, single)
worst = 0.0
for trial in range(6):
    th = rng.uniform(-np.pi, np.pi, N)
    if trial % 2:
        th[:40] = 0.3 + 0.2 * rng.standard_normal(40)
    amp = np.abs(rng.standard_normal(N)) + (0.0 if trial < 3 else 1.0)
    p = qc.state_panel(th, amp, C, mask, single, KQ, AQ)
    for k in ("C", "I_phase", "rho", "N_active", "K_bar", "B_fb", "NPD"):
        a, b = p[f"full_{k}"], p[f"Q_{k}"]
        worst = max(worst, abs(a - b) / max(1.0, abs(a)))
check(f"singleton partition reproduces the canon full-graph panel (worst rel err {worst:.2e})", worst < 1e-8)

th = rng.uniform(-np.pi, np.pi, N)
w = np.ones(N)
Cpos = np.where(mask, np.abs(C), 0.0)
check("I_E = 1 for positive real coupling at a common phase", abs(qc.energy_alignment(np.zeros(N), w, Cpos) - 1) < 1e-12)
Cgauge = np.where(mask, np.abs(C) * np.exp(1j * (th[:, None] - th[None, :])), 0.0)
check("I_E = 1 for Hermitian coupling at its preferred offsets", abs(qc.energy_alignment(th, w, Cgauge) - 1) < 1e-12)
check("I_E = -1 at the anti-aligned configuration", abs(qc.energy_alignment(th, w, -Cgauge) + 1) < 1e-12)

K = np.ones((10, 10)); np.fill_diagonal(K, 0)
s = qc.laplacian_spectrum(K, K > 0)
check(f"complete uniform graph: NPD_spec 1, effective rank N-1 ({s})", s["NPD_spec"] == 1 and abs(s["effective_rank"] - 9) < 1e-9)
K2 = np.zeros((20, 20)); K2[:10, :10] = 1; K2[10:, 10:] = 1; np.fill_diagonal(K2, 0); K2[0, 10] = K2[10, 0] = 1e-3
s2 = qc.laplacian_spectrum(K2, np.ones((20, 20), dtype=bool) & ~np.eye(20, dtype=bool))
check(f"two weakly joined cliques: NPD_spec 2 ({s2})", s2["NPD_spec"] == 2)

blocks = qc.partition(64, 32, 16)
check("v0.5 partition: 32 singletons + 16 registers of 2", len(blocks) == 48 and all(len(b) == 2 for b in blocks[32:]))
blocks = qc.partition(64, 32, 0)
check("v0.3 dense partition: 4 matched index groups of 8", len(blocks) == 36 and all(len(b) == 8 for b in blocks[32:]))
th = np.zeros(64); amp = np.ones(64)
Th, sQ, lock = qc.quotient_state(th, amp, blocks)
check("a fully engaged locked block has activation sigma(1) and lock 1", np.allclose(lock, 1) and np.allclose(sQ[32:], qc.canon.soft_activation(np.ones(1), 0.1)))
print("smoke ok")

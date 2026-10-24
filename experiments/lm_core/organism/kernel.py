"""The compiled step loop (v15 fast_kernel.py, DESIGN 11.52), specialized to what the organism uses: lit-only
inhibition integrated exactly over each step, optional frozen field (EP windows), optional feedforward inhibition
(11.58), active sets, and the L <-> H scale of encoding mode. The noise is drawn in advance from the given generator,
CHUNK steps at a time, in the order v15 draws it.

Removed against v15 (never used here): the body's own inhibition (lam), the explicit-Euler inhibition step, and the
sensory-sensory and output-output coupling blocks (no write ever touches them; v15 skipped them because they are zero).

ACTIVE SETS. With sub.active set (register indices), only the visible layers and those registers are simulated; every
other register is silent: held at zero, no coupling, no inhibition, no noise. States and records come back full size.
"""

from __future__ import annotations

import math

import numpy as np
from numba import njit

from .body import AMP_MAX, CLAMP, DT, TEMP

CHUNK = 512          # steps of noise drawn at a time (bounds memory; the draws keep their order)


@njit(cache=True)
def _window(w, PH, LH, HP, HL, intra, mu, g, s, drive, lam2, theta, field, use_field, dt, noise, scale, amp_max,
            t0, rec_every, rec, n_rec, ffi_gain, ffi_floor, hp_norm):
    B, N = w.shape
    p, l = PH.shape[0], LH.shape[0]
    v = p + l
    H = N - v
    R = intra.shape[0]
    size = intra.shape[1] if R > 0 else 1
    f = np.empty(N, dtype=np.complex128)
    A = np.empty(max(R, 1))
    fld = np.empty(max(H, 1))
    for t in range(noise.shape[0]):
        for b in range(B):
            # Landau drift and drive
            for i in range(N):
                z = w[b, i]
                a2 = z.real * z.real + z.imag * z.imag
                f[i] = (mu[b, i] + g[i] * a2 - s[i] * a2 * a2) * z + drive[b, i]
            # couplings: P <- H, L <- H, H <- P, L and its own register
            for i in range(p):
                acc = 0j
                for k in range(H):
                    acc += PH[i, k] * w[b, v + k]
                f[i] += acc
            for i in range(l):
                acc = 0j
                for k in range(H):
                    acc += LH[i, k] * w[b, v + k]
                f[p + i] += acc
            for k in range(H):
                acc = 0j
                for j in range(p):
                    acc += HP[k, j] * w[b, j]
                for j in range(l):
                    acc += HL[k, j] * w[b, p + j]
                m = k // size
                kk = k - m * size
                for q in range(size):
                    acc += intra[m, kk, q] * w[b, v + m * size + q]
                f[v + k] += acc
            # LIT-ONLY INHIBITION (11.51): each register's power above theta inhibits every other register
            if use_field:
                for k in range(H):
                    fld[k] = field[b, k]
            else:
                tot = 0.0
                for m in range(R):
                    a = 0.0
                    for q in range(size):
                        z = w[b, v + m * size + q]
                        a += z.real * z.real + z.imag * z.imag
                    a = max(a - theta, 0.0)
                    A[m] = a
                    tot += a
                for k in range(H):
                    fld[k] = lam2 * (tot - A[k // size])
            if ffi_gain > 0.0:
                # FEEDFORWARD INHIBITION (11.58): each register's drive from the senses (its key match against the
                # current sensory state), the part above the floor summed over registers, inhibits every hidden unit
                pn = 0.0
                for j in range(p):
                    z = w[b, j]
                    pn += z.real * z.real + z.imag * z.imag
                pn = math.sqrt(pn)
                tot_r = 0.0
                for m in range(R):
                    mm = 0.0
                    for q in range(size):
                        k = m * size + q
                        cur = 0j
                        for j in range(p):
                            cur += HP[k, j] * w[b, j]
                        mm += abs(cur) / (hp_norm[k] * pn + 1e-12)
                    mm = mm / size - ffi_floor
                    if mm > 0.0:
                        tot_r += mm
                for k in range(H):
                    fld[k] += ffi_gain * tot_r
            # Euler step; the inhibition's linear decay integrated exactly over the step
            for i in range(v):
                w[b, i] = w[b, i] + dt * f[i]
            for k in range(H):
                w[b, v + k] = (w[b, v + k] + dt * f[v + k]) * math.exp(-dt * fld[k])
            # thermal noise and the amplitude guard
            for i in range(N):
                z = w[b, i] + scale * (noise[t, 0, b, i] + 1j * noise[t, 1, b, i])
                a = abs(z)
                if a > amp_max:
                    z = z * (amp_max / max(a, 1e-300))
                w[b, i] = z
        if rec_every > 0 and (t0 + t + 1) % rec_every == 0:
            rec[n_rec, :, :] = w[:, :]
            n_rec += 1
    return n_rec


def run(sub, steps, cue=None, cue_mask=None, target=None, nudge=0.0, mu_extra=None, rng=None, record_every=0,
        clamp=None):
    """Advance sub.w by `steps` steps (v15 fast_kernel.run). cue/cue_mask: the clamp drive on P, at strength `clamp`
    (default CLAMP; the routed beat passes per-site strengths); target/nudge: the EP drive on L. Returns the states
    recorded every record_every steps."""
    body = sub.body
    rng = body.rng if rng is None else rng
    B, N = sub.w.shape
    if steps <= 0:
        return np.empty((0, B, N), dtype=np.complex128)
    p = l = body.width
    v, R, size = 2 * p, body.registers, (N - 2 * p) // body.registers
    P, L = slice(0, p), slice(p, v)
    if sub.active is None:
        regs = np.arange(R)
    else:
        regs = np.unique(np.asarray(sub.active, dtype=np.int64))
    Hr = v + regs[:, None] * size + np.arange(size)[None, :]
    H_idx = Hr.ravel()
    units = np.concatenate([np.arange(v), H_idx])
    C = body.C
    assert not (np.any(C[:p, :p]) or np.any(C[p:v, p:v])), "the kernel skips the P-P and L-L blocks"
    PH, LH = np.ascontiguousarray(C[:p][:, H_idx]), np.ascontiguousarray(C[p:v][:, H_idx])
    HP, HL = np.ascontiguousarray(C[H_idx][:, :p]), np.ascontiguousarray(C[H_idx][:, p:v])
    if sub.lh_scale != 1.0:                         # encoding mode without a copy of C
        LH, HL = LH * sub.lh_scale, HL * sub.lh_scale
    intra = np.ascontiguousarray(C[Hr[:, :, None], Hr[:, None, :]]).reshape(len(regs), size, size)
    mu, g, s = body.mu_g_s()
    if mu_extra is not None:
        mu = mu + mu_extra
    mu = np.ascontiguousarray(np.broadcast_to(mu, (B, N))[:, units], dtype=np.float64)
    g = np.ascontiguousarray(g[units], dtype=np.float64)
    s = np.ascontiguousarray(s[units], dtype=np.float64)
    drive = np.zeros((B, N), dtype=np.complex128)
    if cue is not None:
        drive[:, P] = (CLAMP if clamp is None else clamp) * np.where(cue_mask, np.exp(1j * cue), 0.0)
    if target is not None and nudge != 0.0:
        drive[:, L] = (nudge / float(l)) * np.exp(1j * target)
    drive = np.ascontiguousarray(drive[:, units])
    use_field = sub.field is not None
    field = (np.ascontiguousarray(np.broadcast_to(sub.field, (B, N - v))[:, H_idx - v], dtype=np.float64)
             if use_field else np.zeros((B, 1)))
    w = np.ascontiguousarray(sub.w[:, units], dtype=np.complex128)
    hp_norm = np.ascontiguousarray(np.linalg.norm(HP, axis=1)) if sub.ffi_gain > 0.0 else np.ones(1)
    n_total = steps // record_every if record_every else 0
    rec = np.empty((max(n_total, 1), B, len(units)), dtype=np.complex128)
    scale = math.sqrt(2.0 * TEMP * DT)
    n_rec, done = 0, 0
    while done < steps:
        n = min(CHUNK, steps - done)
        noise = rng.standard_normal((n, 2, B, len(units)))
        n_rec = _window(w, PH, LH, HP, HL, intra, mu, g, s, drive, 2.0 * sub.lam_rect, sub.theta, field, use_field,
                        DT, noise, scale, AMP_MAX, done, record_every, rec, n_rec, float(sub.ffi_gain),
                        float(sub.ffi_floor), hp_norm)
        done += n
    if sub.active is None:
        sub.w = w
        return rec[:n_rec] if n_rec else np.empty((0, B, N), dtype=np.complex128)
    full = np.zeros((B, N), dtype=np.complex128)
    full[:, units] = w
    sub.w = full
    if not n_rec:
        return np.empty((0, B, N), dtype=np.complex128)
    out = np.zeros((n_rec, B, N), dtype=np.complex128)
    out[:, :, units] = rec[:n_rec]
    return out

"""The living substrate's step loop, compiled (DESIGN 11.52: the fast large organism). FastSubstrate.run with
kernel=True calls run() here: the same drift, inhibition, noise and clip, in one compiled loop per window, with the
noise drawn in advance from the same generator in the same order (so a run equals FastSubstrate's own up to
floating-point summation order). The zero blocks (sensory-sensory, output-output: no write ever fills them) are
skipped when they are zero.

ACTIVE SETS. With sub.active set (an array of register indices), only the visible layers and those registers are
simulated; every other register is silent: held at zero, no coupling, no inhibition, no noise (a register outside the
active set is not part of the dynamics). The records and the state come back full size, zeros for the silent units.
With sub.active None every register is simulated, as in FastSubstrate."""

from __future__ import annotations

import math

import numpy as np
from numba import njit

from w1 import organism_w1 as ow
from w1.organism_w1 import L, N_L, N_P, P

CHUNK = 512          # steps of noise drawn at a time (bounds memory; the draws keep their order)


@njit(cache=True)
def _window(w, PP, PH, LL, LH, HP, HL, intra, use_pp, use_ll, mu, g, s, drive, inh_on, inh_rect, lam2, theta,
            field, use_field, exp_inh, dt, noise, scale, amp_max, t0, rec_every, rec, n_rec, ffi_gain, ffi_floor,
            hp_norm):
    B, N = w.shape
    p, l = PP.shape[0], LL.shape[0]
    v = p + l
    H = N - v
    R = intra.shape[0]
    size = intra.shape[1] if R > 0 else 1
    f = np.empty(N, dtype=np.complex128)
    A = np.empty(max(R, 1))
    fld = np.empty(max(H, 1))
    for t in range(noise.shape[0]):
        for b in range(B):
            for i in range(N):
                z = w[b, i]
                a2 = z.real * z.real + z.imag * z.imag
                f[i] = (mu[b, i] + g[i] * a2 - s[i] * a2 * a2) * z + drive[b, i]
            for i in range(p):
                acc = 0j
                if use_pp:
                    for j in range(p):
                        acc += PP[i, j] * w[b, j]
                for k in range(H):
                    acc += PH[i, k] * w[b, v + k]
                f[i] += acc
            for i in range(l):
                acc = 0j
                if use_ll:
                    for j in range(l):
                        acc += LL[i, j] * w[b, p + j]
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
            if inh_on:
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
                        if inh_rect:
                            a = max(a - theta, 0.0)
                        A[m] = a
                        tot += a
                    for k in range(H):
                        fld[k] = lam2 * (tot - A[k // size])
                if ffi_gain > 0.0:
                    # FEEDFORWARD INHIBITION: each register's drive from the senses (its key match against the
                    # current sensory state, the familiarity read as a current), the part above the floor summed over
                    # registers, and every hidden unit inhibited by ffi_gain times that sum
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
            for i in range(v):
                w[b, i] = w[b, i] + dt * f[i]
            for k in range(H):
                if not inh_on:
                    w[b, v + k] = w[b, v + k] + dt * f[v + k]
                elif exp_inh:
                    w[b, v + k] = (w[b, v + k] + dt * f[v + k]) * math.exp(-dt * fld[k])
                else:
                    w[b, v + k] = w[b, v + k] + dt * (f[v + k] - fld[k] * w[b, v + k])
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


def run(sub, steps, cue=None, cue_mask=None, target=None, nudge=0.0, mu_extra=None, rng=None, record_every=0):
    """FastSubstrate.run, compiled; sub.active None = every register (see the module docstring)."""
    org = sub.organism
    rng = org.rng if rng is None else rng
    B, N = sub.w.shape
    if steps <= 0:
        return np.empty((0, B, N), dtype=np.complex128)
    b, phys = org.body, org.phys
    assert sub.omega is None and org.T is None and (sub.inh == "body" or b.lam == 0.0)
    v, R, size = sub._geometry()
    if sub.active is None:
        regs = np.arange(R)
    else:
        regs = np.unique(np.asarray(sub.active, dtype=np.int64))
    Hr = v + regs[:, None] * size + np.arange(size)[None, :]
    H_idx = Hr.ravel()
    units = np.concatenate([np.arange(v), H_idx])
    C = org.C
    p, l = N_P, N_L
    PP, LL = np.ascontiguousarray(C[:p, :p]), np.ascontiguousarray(C[p:v, p:v])
    PH, LH = np.ascontiguousarray(C[:p][:, H_idx]), np.ascontiguousarray(C[p:v][:, H_idx])
    HP, HL = np.ascontiguousarray(C[H_idx][:, :p]), np.ascontiguousarray(C[H_idx][:, p:v])
    if sub.lh_scale != 1.0:                         # encoding mode (_RecallWindow's enc_f) without a copy of C
        LH, HL = LH * sub.lh_scale, HL * sub.lh_scale
    intra = np.ascontiguousarray(C[Hr[:, :, None], Hr[:, None, :]]).reshape(len(regs), size, size)
    mu, g, s = ow.v05.mu_g_vectors(b)
    if mu_extra is not None:
        mu = mu + mu_extra
    mu = np.ascontiguousarray(np.broadcast_to(mu, (B, N))[:, units], dtype=np.float64)
    g = np.ascontiguousarray(g[units], dtype=np.float64)
    s = np.ascontiguousarray(s[units], dtype=np.float64)
    drive = np.zeros((B, N), dtype=np.complex128)
    if cue is not None:
        drive[:, P] = phys.clamp_strength * np.where(cue_mask, np.exp(1j * cue), 0.0)
    if target is not None and nudge != 0.0:
        drive[:, L] = (nudge / float(N_L)) * np.exp(1j * target)
    drive = np.ascontiguousarray(drive[:, units])
    inh_rect = sub.inh == "rect"
    inh_on = inh_rect or b.lam != 0.0 or sub.ffi_gain > 0.0
    lam2 = 2.0 * (sub.lam_rect if inh_rect else b.lam)
    use_field = sub.field is not None
    field = (np.ascontiguousarray(np.broadcast_to(sub.field, (B, N - v))[:, H_idx - v], dtype=np.float64)
             if use_field else np.zeros((B, 1)))
    w = np.ascontiguousarray(sub.w[:, units], dtype=np.complex128)
    hp_norm = np.ascontiguousarray(np.linalg.norm(HP, axis=1)) if sub.ffi_gain > 0.0 else np.ones(1)
    n_total = steps // record_every if record_every else 0
    rec = np.empty((max(n_total, 1), B, len(units)), dtype=np.complex128)
    scale = math.sqrt(2.0 * phys.T * phys.dt)
    n_rec, done = 0, 0
    while done < steps:
        n = min(CHUNK, steps - done)
        noise = rng.standard_normal((n, 2, B, len(units)))
        n_rec = _window(w, PP, PH, LL, LH, HP, HL, intra, bool(np.any(PP)), bool(np.any(LL)), mu, g, s, drive,
                        inh_on, inh_rect, lam2, sub.theta, field, use_field, sub.exp_inh, phys.dt, noise, scale,
                        phys.amp_max, done, record_every, rec, n_rec, float(sub.ffi_gain), float(sub.ffi_floor),
                        hp_norm)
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

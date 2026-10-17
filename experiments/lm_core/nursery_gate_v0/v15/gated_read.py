"""Activity-gated organ, exact-gradient form (d158).

substrate_arms.gated_langevin scales the organ's drive by gamma(A) = 1 / (1 + (A / a0)^2), A the strongest register's
power sum_k |w_k|^2, and owes the gradient form. The organ's energy, in the convention of organism_w1 (drift
f = -2 dH / d conj(w)), is
    E_T(w) = -Re sum_i conj(w_L,i) sum_pair T[i, pair] w_P,j w_P,k = -Re <w_L, dL>,
so the gated energy H = H_fast + gamma(A) E_T(w) has the drift
    f = f_fast + gamma (dL, dP) - 2 E_T gamma'(A) dA / d conj(w),   gamma'(A) = -(2 A / a0^2) gamma^2,
and the last term acts only on the winning register's units k: + (4 A gamma^2 / a0^2) E_T w_k. When the gated organ
agrees with the output (E_T < 0) it shrinks the register; when it disagrees (E_T > 0) the register grows and mutes the
organ: store and register arbitrate by which one the output agrees with, in one energy (a Lyapunov function of the
noiseless flow, so the read stays an EP-legal settle). The max over registers makes A a sub-gradient choice; with the
body's winner-take-all competition the winner is unambiguous almost everywhere.

gated_langevin2 also splits the organ: T_gated (muted by register activity: the dense memory store) and T_free (always
on: the rule organ, the generalizer, which d152 showed must not be muted). p sets the gate's steepness,
gamma = 1 / (1 + (A / a0)^p) (default 2, the form above); the gradient term is then + 2 p A^(p-1) gamma^2 / a0^p E_T w_k."""
import os
import sys
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import learner_v015  # noqa: E402,F401  (sets the body paths)
import organism_w1 as ow  # noqa: E402


def gated_langevin2(w0, org, rng, steps, cue, cue_mask, T_gated, T_free, a0, regs, grad=False, p=2.0):
    b, phys, C = org.body, org.phys, org.C
    mu, g, s = ow.v05.mu_g_vectors(b)
    modidx = b.module_index()
    onehot = np.stack([(modidx == m).astype(float) for m in range(b.modules)], axis=1)
    w = np.array(w0, dtype=np.complex128, copy=True)
    B, N = w.shape
    scale = np.sqrt(2.0 * phys.T * phys.dt)
    drive = np.zeros((B, N), dtype=np.complex128)
    drive[:, ow.P] = phys.clamp_strength * np.where(cue_mask, np.exp(1j * cue), 0.0)
    R = np.stack([np.isin(np.arange(N), u).astype(float) for u in regs], axis=1)          # (N, n_regs)
    rows = np.arange(B)
    for _ in range(steps):
        f = ow.fast_drift(w, C, mu, g, s, b.lam, onehot) + drive
        if T_free is not None:
            dL, dP = ow.triad_drift(w, T_free)
            f[:, ow.L] += dL
            f[:, ow.P] += dP
        if T_gated is not None:
            dL, dP = ow.triad_drift(w, T_gated)
            pw = (np.abs(w) ** 2) @ R
            win = pw.argmax(axis=1)
            amax = pw[rows, win]
            gam = 1.0 / (1.0 + (amax / a0) ** p)
            f[:, ow.L] += gam[:, None] * dL
            f[:, ow.P] += gam[:, None] * dP
            if grad:
                e_t = -np.real(np.sum(np.conj(w[:, ow.L]) * dL, axis=1))
                coef = 2.0 * p * amax ** (p - 1.0) * gam ** 2 / a0 ** p * e_t
                f += (coef[:, None] * R[:, win].T) * w
        w = w + phys.dt * f + scale * (rng.standard_normal((B, N)) + 1j * rng.standard_normal((B, N)))
        a = np.abs(w)
        over = a > phys.amp_max
        if over.any():
            w = np.where(over, w * (phys.amp_max / np.maximum(a, 1e-300)), w)
    return w


def two_phase_read(org, lr, C, M, codes, rng, theta, g, r=2.0, lam=3.0, tail=200, stride=10):
    """Exclusive arbitration done by the body (d158c): the canon's two-system read (a familiar cue answered by its
    register with the dense store disengaged; a novel cue by the organs with the registers quenched) with familiarity
    MEASURED physically instead of looked up.
      phase 1  one free settle, dense store off, rule organ on (r T_rule), registers compete through lam; familiarity of
               a presentation = the winning register's module power, averaged over the last `tail` steps and over the
               presentation's replicas (pooling suppresses the thermal noise of a single replica's power, which sits near
               the subcritical register's noise floor)
      phase 2  for presentations whose familiarity is below theta: a broadcast 'registers off' (every register's
               couplings disconnected) and 'store on': one settle with g T + r T_rule
    theta is the novelty sensor's threshold (PhysAddrU3b uses 1.55, the module power at key match 0.5). The two lines
    (store on/off, registers on/off) are broadcast gates, which the substrate vision allows; nothing is chosen or looked
    up. Returns (answers, fraction of presentations sent to phase 2, per-presentation familiarity)."""
    from dataclasses import replace
    import learner_v015 as LV
    Tr = getattr(lr, "T_rule", None)
    Tr = np.zeros_like(org.T) if Tr is None else Tr
    regs = lr._regs(org)
    B, N, n, steps = lr.reps, org.N, C.shape[0], org.phys.query_steps
    R = np.stack([np.isin(np.arange(N), u).astype(float) for u in regs], axis=1)
    o1 = replace(org, T=r * Tr, body=replace(org.body, lam=lam))
    fin, S = LV.settle_raw(LV.init_state(rng, n * B, N), o1, rng, steps, np.repeat(C, B, 0), np.repeat(M, B, 0),
                           burn_in=steps - tail, samples=1, stride=stride)
    pw = np.mean([(np.abs(x) ** 2) @ R for x in S], axis=0)                    # (n B, regs), time-averaged
    fam = pw.max(axis=1).reshape(n, B).mean(axis=1)
    ans = LV.mouth_scores(fin, codes).reshape(n, B, -1).mean(1).argmax(1)
    nov = np.flatnonzero(~known)
    if nov.size:
        h = np.arange(N)[org.body.hidden]
        Cc = np.array(org.C, copy=True); Cc[h, :] = 0.0; Cc[:, h] = 0.0
        o2 = replace(org, C=Cc, T=g * org.T + r * Tr, body=replace(org.body, lam=lam))
        fin2, _ = LV.settle_raw(LV.init_state(rng, nov.size * B, N), o2, rng, steps, np.repeat(C[nov], B, 0),
                                np.repeat(M[nov], B, 0))
        ans[nov] = LV.mouth_scores(fin2, codes).reshape(nov.size, B, -1).mean(1).argmax(1)
    return ans, float(nov.size / max(n, 1)), fam


def register_drive(org, lr, C, M, committed_only=False):
    """Per presentation and register: the normalized input current from the clamped sensory layer into the register's
    units, mean over units of |K_u . u| / (|K_u| |u|), K_u the unit's P -> register coupling row. The key writer keeps
    every row at the same norm (1.2) and every presentation observes the same number of sites (11 of 16), so this is the
    raw current up to one constant: a physical quantity. It equals the learner's prototype key match to two decimals on
    every captured state (d158 diagnostic). Returns (n, n_registers)."""
    regs = lr._regs(org)
    U = np.where(M, np.exp(1j * C), 0.0)
    nu = np.linalg.norm(U, axis=1)[:, None]
    out = np.zeros((C.shape[0], len(regs)))
    use = np.flatnonzero(lr.carved & lr.committed) if committed_only and lr.committed is not None else range(len(regs))
    for w in use:
        K = org.C[np.ix_(regs[w], np.arange(16))]
        out[:, w] = (np.abs(U @ K.T) / (np.linalg.norm(K, axis=1)[None, :] * nu + 1e-12)).mean(axis=1)
    return out


def drive_gated_read(org, lr, C, M, codes, rng, theta, g, r=2.0, lam=3.0, committed_only=False, g_fam=0.0, theta_reg=None):
    """Exclusive arbitration by the body, familiarity from the registers' INPUT drive (d158d). A register is a bistable
    switch, so its settled power is nearly binary: a cue that only partly matches a strongly trained register (key match
    0.44) still flips it on, and half-written registers switch on too (d158c: false familiarity on seed 104). The input
    current is graded and set by the clamped cue, so the gate is fixed before the settle:
      familiar (strongest register drive >= theta, the novelty threshold): one free settle, dense store off, rule organ
               on (r T_rule), registers compete through lam (no register is chosen)
      novel:   one settle with every register disconnected (a broadcast line) and the store on (g T + r T_rule)
    g_fam (default 0, exclusive): the dense store's gain in the familiar branch. d159c: with the store fully off, a cue
    that drives the wrong register above theta (a near-copy's register; an overloaded register) has nothing to correct
    it (capacity 0.802, near-copy A 0.677 vs routed 0.854 / 0.792); a small gain lets the store vote without
    outvoting a revised register.
    theta_reg (optional, one threshold per register): familiar iff some register's drive reaches its own threshold (U3's
    size-aware read rule: theta_join(n_acc[w]), the L1-law midpoint for a register of n observations).
    Returns (answers, fraction novel, familiarity)."""
    from dataclasses import replace
    import learner_v015 as LV
    Tr = getattr(lr, "T_rule", None)
    Tr = np.zeros_like(org.T) if Tr is None else Tr
    B, N, n, steps = lr.reps, org.N, C.shape[0], org.phys.query_steps
    drv = register_drive(org, lr, C, M, committed_only)
    fam = drv.max(axis=1)
    known = (drv >= np.asarray(theta_reg)[None, :]).any(axis=1) if theta_reg is not None else fam >= theta
    ans = np.zeros(n, dtype=int)
    rows = np.flatnonzero(known)
    if rows.size:
        o1 = replace(org, T=g_fam * org.T + r * Tr, body=replace(org.body, lam=lam))
        fin, _ = LV.settle_raw(LV.init_state(rng, rows.size * B, N), o1, rng, steps, np.repeat(C[rows], B, 0),
                               np.repeat(M[rows], B, 0))
        ans[rows] = LV.mouth_scores(fin, codes).reshape(rows.size, B, -1).mean(1).argmax(1)
    nov = np.flatnonzero(~known)
    if nov.size:
        h = np.arange(N)[org.body.hidden]
        Cc = np.array(org.C, copy=True); Cc[h, :] = 0.0; Cc[:, h] = 0.0
        o2 = replace(org, C=Cc, T=g * org.T + r * Tr, body=replace(org.body, lam=lam))
        fin2, _ = LV.settle_raw(LV.init_state(rng, nov.size * B, N), o2, rng, steps, np.repeat(C[nov], B, 0),
                                np.repeat(M[nov], B, 0))
        ans[nov] = LV.mouth_scores(fin2, codes).reshape(nov.size, B, -1).mean(1).argmax(1)
    return ans, float(nov.size / max(n, 1)), fam


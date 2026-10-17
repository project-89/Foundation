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



def index_claims_phys(org, lr, C, M):
    """The slow store's index read through PHYSICAL keys (capture_eval.CaptureU3L records them): each consolidated
    memory's index unit carries the released register's own sensory -> register coupling rows, copied at release, and
    its current is computed exactly as a register's (register_drive: the mean over rows of the normalized current),
    with the bias S(n_acc at release). Memories without a recorded key fall back to the example centroid. The
    near-copy exclusion keys are as in index_claims. Returns (match, excess) per presentation (excess -inf: no claim)."""
    import learner_v015 as LV
    n = C.shape[0]
    m_out, e_out = np.zeros(n), np.full(n, -np.inf)
    cons = getattr(lr, "consol", {}) or {}
    phys = getattr(lr, "index_keys_phys", {}) or {}
    if not cons:
        return m_out, e_out
    U = np.where(M, np.exp(1j * C), 0.0)
    nu = np.linalg.norm(U, axis=1)[:, None]
    Uo = np.stack([LV.unit_obs(C[i], M[i]) for i in range(n)])
    cur, bias, ncs = [], [], []
    for k, d in cons.items():
        if k in phys:
            K, n0 = phys[k]
            cur.append((np.abs(U @ K.T) / (np.linalg.norm(K, axis=1)[None, :] * nu + 1e-12)).mean(axis=1))
            bias.append(LV.S_law(max(int(n0), 1)))
        elif d.get("centroid") is not None:
            cur.append(np.abs(Uo @ np.asarray(d["centroid"]).conj()))
            bias.append(LV.S_law(len(d["ex"])))
        else:
            continue
        ncs.append(d.get("nc", []) or [])
    if not cur:
        return m_out, e_out
    cur = np.stack(cur, axis=1)
    best = cur.argmax(1)
    s_rev = LV.S_law(lr.K_REV)
    for i in range(n):
        k = int(best[i])
        m = float(cur[i, k])
        m_out[i] = m
        if m < lr.theta_new:
            continue
        e = m - bias[k]
        if any(abs(np.vdot(c, Uo[i])) - s_rev > e for c in ncs[k]):
            m_out[i] = 0.0
            continue
        e_out[i] = e
    return m_out, e_out


def index_claims(lr, C, M, with_keys=False):
    """The slow store's INDEX (d163/d166): one key per consolidated memory, the normalized centroid of the memory's
    examples, read as a coupling current exactly like a register key (match |<c, u>| for the normalized cue u), with the
    L1-law bias S(n_ex), the expected self-match of a key built from n_ex observations (an intrinsic threshold set by
    the unit's sample count). The strongest index unit claims the presentation when its match reaches theta_new and no
    near-copy exclusion key of that memory (the centroid of the cues that failed with the memory's action, bias
    S(K_REV)) carries a larger biased current. Mirrors U3's _consol_best (V014n, V014q2 with IDENTITY2).
    Returns (match, excess) per presentation; excess = -inf where nothing claims. With with_keys=True also the
    claiming unit (an index into keys) and the keys themselves."""
    import learner_v015 as LV
    n = C.shape[0]
    m_out, e_out = np.zeros(n), np.full(n, -np.inf)
    cons = getattr(lr, "consol", {}) or {}
    items = [(d["centroid"], len(d["ex"]), d.get("nc", []) or []) for d in cons.values() if d.get("centroid") is not None]
    if not items:
        return (m_out, e_out, np.full(n, -1), None) if with_keys else (m_out, e_out)
    K = np.stack([np.asarray(c) for c, _, _ in items])
    U = np.stack([LV.unit_obs(C[i], M[i]) for i in range(n)])
    cur = np.abs(U @ K.conj().T)
    best = cur.argmax(1)
    s_rev = LV.S_law(lr.K_REV)
    for i in range(n):
        k = int(best[i])
        m = float(cur[i, k])
        m_out[i] = m
        if m < lr.theta_new:
            continue
        e = m - LV.S_law(items[k][1])
        if any(abs(np.vdot(c, U[i])) - s_rev > e for c in items[k][2]):
            m_out[i] = 0.0
            continue
        e_out[i] = e
    if with_keys:
        return m_out, e_out, best, K
    return m_out, e_out


def _settle_rows(org, lr, rng, rows, C, M, codes, T, lam, connected=None):
    """One settle for the given presentations with the dense coupling T; hidden units outside `connected` (a set of
    register indices; None: all registers) are disconnected (their rows and columns of C zeroed)."""
    from dataclasses import replace
    import learner_v015 as LV
    B, N = lr.reps, org.N
    Cc = np.array(org.C, copy=True)
    if connected is not None:
        regs = lr._regs(org)
        keep = set(u for w in connected for u in np.atleast_1d(regs[w]).tolist())
        drop = np.array(sorted(set(np.arange(N)[org.body.hidden].tolist()) - keep), dtype=int)
        if drop.size:
            Cc[drop, :] = 0.0
            Cc[:, drop] = 0.0
    o = replace(org, C=Cc, T=T, body=replace(org.body, lam=lam))
    fin, _ = LV.settle_raw(LV.init_state(rng, len(rows) * B, N), o, rng, org.phys.query_steps, np.repeat(C[rows], B, 0),
                           np.repeat(M[rows], B, 0))
    return LV.mouth_scores(fin, codes).reshape(len(rows), B, -1).mean(1).argmax(1)


def drive_index_read(org, lr, C, M, codes, rng, theta=0.55, g=0.25, r=2.0, r_fam=2.0, lam=3.0, margin=0.02,
                     index=True, authority=False, theta_auth=0.5, theta_other=0.75, committed_only=False, disconnect=False,
                     excess_wta=None, index_veto=None, reg_count="acc", veto_kappa=0.75, index_keys="centroid", hop=None):
    """The drive-gated exclusive read (drive_gated_read) with the slow store's index (index_claims) and, optionally,
    register authority as a per-register input gain. Three branches, each one physical settle:
      store    a presentation the index claims, by a size-aware excess larger than every committed register's
               (drive - S(n_acc)) by `margin`: the dense store alone (registers disconnected and quenched: the
               learner's _settle_store_only, U3's consolidated-memory read)
      register some register qualifies (drive >= theta; with authority: an authority register at theta_auth, another
               committed register at theta_other, i.e. a register outside authority runs at input gain
               theta_auth / theta_other, FamiliarityGate.lean): one free settle, store off, rule organ r_fam T_rule,
               the qualifying registers compete (with authority or `disconnect`, the others are disconnected: a
               register whose input current stays below its threshold takes no part in the settle);
               `committed_only`: only committed registers can qualify; `excess_wta` (eps): of the qualifying
               registers only those whose size-aware excess (drive - S(n_acc), the L1-law bias) is within eps of
               the best take part (a winner-take-all on biased currents: at equal drive the younger memory wins,
               L1Law.excessRead_unbiased)
    index_veto: "auth" - a presentation that drives an authority register (a register the identity controller just
               rewrote: a revision or a split) to its threshold is never claimed by the index (the rewritten register
               inhibits the index pathway; U3's records keep the superseded memory, d165); "auth_key": only an
               authority register whose key overlaps the claiming index unit's key by veto_kappa or more (the
               rewritten register is about that memory's stimulus: 0.80-0.86 on the revision states; other cues'
               registers under capacity pressure overlap by 0.60 or less)
    index_keys: "centroid" (the example centroid U3 records) or "phys" (the released register's own coupling rows,
               index_claims_phys; needs capture_eval.CaptureU3L states)
    reg_count: the count behind a register's L1-law bias, in the index comparison and the biased-current WTA: "acc"
               (n_acc, every accumulated observation) or "own" (its successes since its last rewrite, U3's own_list,
               capped at 32: a just-rewritten register reads as a young memory, so it wins ties)
      novel    registers disconnected, g T + r T_rule
    hop:       the RE-ENTRANT BEAT for novel presentations (reentrant_hop; None: off): "best" (the carved register with
               the strongest input current attached in the first beat), "q" (every carved register at theta), "all"
    Returns (answers, {"store": fraction, "register": fraction, "novel": fraction[, "hop": fraction]})."""
    import learner_v015 as LV
    kw = dict(theta=theta, g=g, r=r, r_fam=r_fam, lam=lam, margin=margin, index=index, authority=authority,
              theta_auth=theta_auth, theta_other=theta_other, committed_only=committed_only, disconnect=disconnect,
              excess_wta=excess_wta, index_veto=index_veto, reg_count=reg_count, veto_kappa=veto_kappa,
              index_keys=index_keys)
    Tr = getattr(lr, "T_rule", None)
    Tr = np.zeros_like(org.T) if Tr is None else Tr
    n = C.shape[0]
    drv = register_drive(org, lr, C, M)
    com = (np.asarray(lr.carved, bool) & np.asarray(lr.committed, bool)) if lr.committed is not None else np.zeros(drv.shape[1], bool)
    if authority:
        auth = np.zeros(drv.shape[1], bool)
        auth[list(getattr(lr, "authority", set()) or [])] = True
        q = (auth[None, :] & (drv >= theta_auth)) | (com[None, :] & ~auth[None, :] & (drv >= theta_other))
    else:
        q = (drv >= theta) & (com[None, :] if committed_only else True)
    known = q.any(1)
    if reg_count == "own":
        own = getattr(lr, "own_list", {}) or {}
        cnt = np.array([len(own.get(w, []) or []) or int(lr.n_acc[w]) for w in range(drv.shape[1])])
    else:
        cnt = np.asarray(lr.n_acc, dtype=int)
    bias = np.array([LV.S_law(max(int(x), 1)) for x in cnt])
    if excess_wta is not None:
        ex = np.where(q, drv - bias[None, :], -np.inf)
        q = q & (ex >= ex.max(1, keepdims=True) - excess_wta)
        disconnect = True
    claim = np.zeros(n, bool)
    if index:
        _, e_c, k_best, Kidx = index_claims(lr, C, M, with_keys=True)
        if index_keys == "phys":
            _, e_c = index_claims_phys(org, lr, C, M)
        e_r = np.where(com[None, :], drv - bias[None, :], -np.inf).max(1) if com.any() else np.full(n, -np.inf)
        claim = np.isfinite(e_c) & (e_c > e_r + margin)
        if index_veto in ("auth", "auth_key"):
            auth_m = np.zeros(drv.shape[1], bool)
            auth_m[list(getattr(lr, "authority", set()) or [])] = True
            driven = (drv >= (theta_auth if authority else theta)) & auth_m[None, :]
            if index_veto == "auth_key" and Kidx is not None:
                regs = lr._regs(org)
                ov = np.zeros((Kidx.shape[0], drv.shape[1]))      # register key vs index key, the coupling's pairing
                for w in np.flatnonzero(auth_m):
                    Kw = org.C[np.ix_(regs[w], np.arange(16))]
                    ov[:, w] = (np.abs(Kidx @ Kw.T) / (np.linalg.norm(Kidx, axis=1)[:, None] * np.linalg.norm(Kw, axis=1)[None, :]
                                                       + 1e-12)).mean(1)
                kb = np.clip(k_best, 0, None)
                driven &= ov[kb] >= veto_kappa
            claim &= ~driven.any(1)
    ans = np.zeros(n, dtype=int)
    rows = np.flatnonzero(claim)
    if rows.size:
        B = lr.reps
        fin, _ = lr._settle_store_only(LV.init_state(rng, rows.size * B, org.N), org, rng, org.phys.query_steps,
                                       np.repeat(C[rows], B, 0), np.repeat(M[rows], B, 0))
        ans[rows] = LV.mouth_scores(fin, codes).reshape(rows.size, B, -1).mean(1).argmax(1)
    rows = np.flatnonzero(known & ~claim)
    if rows.size:
        if authority or disconnect:
            groups = {}
            for i in rows:
                groups.setdefault(tuple(np.flatnonzero(q[i]).tolist()), []).append(i)
            for keep, rr in groups.items():
                rr = np.array(rr)
                ans[rr] = _settle_rows(org, lr, rng, rr, C, M, codes, r_fam * Tr, lam, connected=keep)
        else:
            ans[rows] = _settle_rows(org, lr, rng, rows, C, M, codes, r_fam * Tr, lam)
    rows = np.flatnonzero(~known & ~claim)
    if rows.size:
        ans[rows] = _settle_rows(org, lr, rng, rows, C, M, codes, g * org.T + r * Tr, lam, connected=())
    br = {"store": float(claim.mean()), "register": float((known & ~claim).mean()), "novel": float((~known & ~claim).mean())}
    if hop is not None:
        br["hop"] = 0.0
        if rows.size:
            taken, a2 = reentrant_hop(org, lr, C[rows], M[rows], codes, rng, drv[rows], kw, beat1=hop)
            ans[rows[taken]] = a2
            br["hop"] = float(taken.size / max(n, 1))
    return ans, br


def settle_out_phase(org, lr, rng, C, M, T, lam, connected=None):
    """One settle per presentation (lr.reps replicas) with dense coupling T and only the `connected` registers'
    units attached (None: all); returns each presentation's settled output-layer phase pattern, the circular mean
    over the replicas (U3's hop reads the same quantity)."""
    from dataclasses import replace
    import learner_v015 as LV
    B, N, n = lr.reps, org.N, C.shape[0]
    Cc = np.array(org.C, copy=True)
    if connected is not None:
        regs = lr._regs(org)
        keep = set(u for w in connected for u in np.atleast_1d(regs[w]).tolist())
        drop = np.array(sorted(set(np.arange(N)[org.body.hidden].tolist()) - keep), dtype=int)
        if drop.size:
            Cc[drop, :] = 0.0
            Cc[:, drop] = 0.0
    o = replace(org, C=Cc, T=T, body=replace(org.body, lam=lam))
    fin, _ = LV.settle_raw(LV.init_state(rng, n * B, N), o, rng, org.phys.query_steps, np.repeat(C, B, 0),
                           np.repeat(M, B, 0))
    return np.angle(np.exp(1j * np.angle(fin[:, LV.L])).reshape(n, B, -1).mean(1))


def reentrant_hop(org, lr, C, M, codes, rng, drv, kw, beat1="best"):
    """THE RE-ENTRANT BEAT (d172): the physical form of U3's chaining hop (respond__V010) for presentations the read
    sends to the novel branch. U3: a cue unfamiliar to the dense store's prototypes engages the best-matching carved
    register (the one phase A' wrote by observation, x -> o's pattern on the output layer L) with every other register
    disconnected and the store off, reads L's phase pattern p and, if p is familiar, answers the read of p. Here:
      beat 1   one settle with the dense store off and the carved registers chosen by `beat1` attached ("best": the
               one with the strongest input current, a WTA on currents; "q": every carved register whose current reaches
               kw["theta"]; "all": every carved register); p = the output layer's settled phase pattern
      beat 2   p re-entered on the sensory layer (all 16 sites: an output -> sensory relay) and read by
               drive_index_read with the same settings when p drives a committed register to kw["theta"] (the same
               familiarity as the first read); otherwise the novel answer stands
    drv: the presentations' register drives (register_drive). Returns (indices taken, their answers)."""
    carved = np.asarray(lr.carved, bool)
    com = carved & np.asarray(lr.committed, bool) if lr.committed is not None else np.zeros_like(carved)
    if not carved.any() or not com.any():
        return np.zeros(0, int), np.zeros(0, int)
    groups = {}
    for i in range(C.shape[0]):
        d = np.where(carved, drv[i], -np.inf)
        if beat1 == "best":
            keep = (int(d.argmax()),)
        elif beat1 == "q":
            keep = tuple(np.flatnonzero(d >= kw["theta"]).tolist())
        else:
            keep = tuple(np.flatnonzero(carved).tolist())
        if keep:
            groups.setdefault(keep, []).append(i)
    taken, answers = [], []
    for keep, rows in groups.items():
        rows = np.array(rows)
        p = settle_out_phase(org, lr, rng, C[rows], M[rows], np.zeros_like(org.T), kw.get("lam", 3.0), keep)
        Mp = np.ones(p.shape, dtype=bool)
        dp = np.where(com[None, :], register_drive(org, lr, p, Mp), -np.inf).max(1)
        ok = dp >= kw["theta"]
        if ok.any():
            a2, _ = drive_index_read(org, lr, p[ok], Mp[ok], codes, rng, **kw)
            taken += rows[ok].tolist()
            answers += np.asarray(a2).tolist()
    order = np.argsort(taken)
    return np.asarray(taken, int)[order], np.asarray(answers, int)[order]

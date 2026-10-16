#!/usr/bin/env python3
"""Body legality checks for the nursery organism (2026-10-15).

Question: is the organism's body a legal energy system, so that a settle samples (or descends) one explicit energy and
the EP contrast estimates that energy's gradient? The docstrings of w1/organism_w1.py and v05/organism.py assert this.
These checks test each link numerically on the current dev candidate's body (W1 body, triad organ, clamp 96):

  L1 gradient      the code's drift equals -2 dH/dconj(w) for ONE explicit H, term by term (Landau, Hermitian pairs,
                   inhibition, triad, drives), with and without the controller's mu_extra (engage / quench)
  L2 couplings     after training: C Hermitian, zero diagonal, zero outside the body mask, |C| <= entry_cap; T in cap/scope
  L3 confinement   a rigorous lower bound H >= sum_k min_a f_k(a) (pair term by lambda_max(C), triad by AM-GM, drives by
                   |u|), every f_k coercive -> exp(-H/T) integrable; compared with the deepest minimum found by descent
  L4 clip          amplitude-clip hits and maximum amplitudes in real settles (docstring: "never reached")
  L5 stiffness     eigenvalues of the drift Jacobian at settled states x dt (Euler-Maruyama stable iff -2 < dt*lambda < 0)
  L6 Gibbs bias    a 4-unit body with the same unit types, Hermitian pairs, a triad and the clamp: Euler-Maruyama at the
                   code's dt (and dt/10) against an exact Gibbs reference (Metropolis-adjusted Langevin, MALA)
  L7 settle        replica settles of 856 steps vs the same settles continued for 8000 more: do answers and states move?
  L8 EP estimator  the register write's contrast at nu = 1 (code) vs nu = 0.25, and its seed-to-seed spread at B = 4

The trained organism comes from a short run of the candidate (learners_v014_dev:V014q3k) on the W1 bandit world.
Writes legality/results/body_legality.json and prints one line per check. Single process (CPU cap).
argv: [per_cue (default 24)] [seed (default 101)]"""
import os
for _v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "VECLIB_MAXIMUM_THREADS", "MKL_NUM_THREADS"):
    os.environ.setdefault(_v, "1")
import json, math, sys, time  # noqa: E401,E402
import numpy as np  # noqa: E402
HERE = os.path.dirname(os.path.abspath(__file__))
V09 = os.path.join(os.path.dirname(HERE), "v09")
sys.path.insert(0, V09)
import run_v014_dev as R  # noqa: E402
import gate_v013 as G13  # noqa: E402
import suites_v012 as S12  # noqa: E402
import learners_v014_dev as LV14  # noqa: E402

ow = S12.ow
v05 = ow.v05
P, L = ow.P, ow.L
IU, JU = ow.IU, ow.JU
OUT = {}
T0 = time.time()


def say(name, d):
    OUT[name] = d
    print(json.dumps({"check": name, "secs": round(time.time() - T0, 1),
                      **{k: v for k, v in d.items() if not isinstance(v, (list, dict))}}), flush=True)


# ---------------------------------------------------------------- energy and drift, term by term
def params(org, mu_extra=None):
    b = org.body
    mu, g, s = v05.mu_g_vectors(b)
    if mu_extra is not None:
        mu = mu + mu_extra
    modidx = b.module_index()
    onehot = np.stack([(modidx == m).astype(float) for m in range(b.modules)], axis=1)
    return mu, g, s, b.lam, modidx, onehot


def drive(org, B, cue=None, mask=None, target=None, nudge=0.0):
    u = np.zeros((B, org.N), dtype=np.complex128)
    if cue is not None:
        u[:, P] = org.phys.clamp_strength * np.where(mask, np.exp(1j * cue), 0.0)
    if target is not None and nudge != 0.0:
        u[:, L] = (nudge / 16.0) * np.exp(1j * target)
    return u


def energy_terms(w, org, mu, g, s, lam, modidx, u, T):
    a2 = np.real(w * np.conj(w))
    out = {"landau": np.sum(-(mu / 2) * a2 - (g / 4) * a2 ** 2 + (s / 6) * a2 ** 3, axis=-1),
           "pair": -0.5 * np.real(np.sum(np.conj(w) * (w @ org.C.T), axis=-1)),
           "inh": np.zeros(w.shape[0]), "triad": np.zeros(w.shape[0]),
           "drive": -np.real(np.sum(np.conj(w) * u, axis=-1))}
    if lam:
        A = np.stack([a2[:, modidx == m].sum(axis=-1) for m in range(org.body.modules)], axis=-1)
        out["inh"] = lam * 0.5 * (A.sum(axis=-1) ** 2 - (A ** 2).sum(axis=-1))
    if T is not None:
        pairs = w[:, P][:, IU] * w[:, P][:, JU]
        out["triad"] = -np.real(np.einsum("ip,bi,bp->b", T, np.conj(w[:, L]), pairs))
    return out


def drift_terms(w, org, mu, g, s, lam, onehot, u, T):
    a2 = np.real(w * np.conj(w))
    z = np.zeros_like(w)
    out = {"landau": (mu + g * a2 - s * a2 * a2) * w, "pair": w @ org.C.T,
           "inh": ow.fast_drift(w, np.zeros_like(org.C), 0.0, 0.0, 0.0, lam, onehot) if lam else z.copy(),
           "triad": z.copy(), "drive": u.copy()}
    if T is not None:
        dL, dP = ow.triad_drift(w, T)
        out["triad"][:, L] += dL
        out["triad"][:, P] += dP
    return out


def fd_drift(Hfun, w, h=1e-5):
    """-2 dH/dconj(w) = -(dH/dx + i dH/dy) by central differences, per unit."""
    B, N = w.shape
    f = np.zeros((B, N), dtype=np.complex128)
    for k in range(N):
        e = np.zeros(N, dtype=np.complex128); e[k] = h
        dx = (Hfun(w + e) - Hfun(w - e)) / (2 * h)
        dy = (Hfun(w + 1j * e) - Hfun(w - 1j * e)) / (2 * h)
        f[:, k] = -(dx + 1j * dy)
    return f


def check_gradient(org, label, states, mu_extra, u, T):
    mu, g, s, lam, modidx, onehot = params(org, mu_extra)
    rows = {}
    for term in ("landau", "pair", "inh", "triad", "drive"):
        Hf = lambda x, t=term: energy_terms(x, org, mu, g, s, lam, modidx, u[:x.shape[0]], T)[t]  # noqa: E731
        fd = fd_drift(Hf, states)
        code = drift_terms(states, org, mu, g, s, lam, onehot, u[:states.shape[0]], T)[term]
        scale = max(float(np.abs(code).max()), 1e-12)
        rows[term] = {"max_abs_err": float(np.abs(fd - code).max()), "rel_err": float(np.abs(fd - code).max() / scale),
                      "scale": scale}
    full_code = ow.fast_drift(states, org.C, mu, g, s, lam, onehot) + u[:states.shape[0]]
    if T is not None:
        dL, dP = ow.triad_drift(states, T); full_code[:, L] += dL; full_code[:, P] += dP
    Hfull = lambda x: sum(energy_terms(x, org, mu, g, s, lam, modidx, u[:x.shape[0]], T).values())  # noqa: E731
    fdf = fd_drift(Hfull, states)
    v05d = v05.drift(states, org.C, mu, g, s, lam, modidx, org.body.modules)
    return {"label": label, "terms": rows,
            "full_rel_err": float(np.abs(fdf - full_code).max() / np.abs(full_code).max()),
            "fast_vs_v05_drift_max_abs": float(np.abs(ow.fast_drift(states, org.C, mu, g, s, lam, onehot) - v05d).max())}


# ---------------------------------------------------------------- instrumented integrator (a copy of ow.langevin)
def langevin_instr(w0, org, rng, steps, cue=None, cue_mask=None, target=None, nudge=0.0, mu_extra=None, T=None,
                   samples_from=None, stride=4):
    b, phys = org.body, org.phys
    mu, g, s, lam, modidx, onehot = params(org, mu_extra)
    w = np.array(w0, dtype=np.complex128, copy=True)
    B, N = w.shape
    scale = math.sqrt(2.0 * phys.T * phys.dt)
    u = drive(org, B, cue, cue_mask, target, nudge)
    T = org.T if T is None else T
    st = {"clip_unit_steps": 0, "steps_with_clip": 0, "max_P": 0.0, "max_L": 0.0, "max_H": 0.0}
    out = []
    for step in range(1, steps + 1):
        f = ow.fast_drift(w, org.C, mu, g, s, lam, onehot) + u
        if T is not None:
            dL, dP = ow.triad_drift(w, T); f[:, L] += dL; f[:, P] += dP
        w = w + phys.dt * f + scale * (rng.standard_normal((B, N)) + 1j * rng.standard_normal((B, N)))
        a = np.abs(w)
        st["max_P"] = max(st["max_P"], float(a[:, P].max())); st["max_L"] = max(st["max_L"], float(a[:, L].max()))
        st["max_H"] = max(st["max_H"], float(a[:, 32:].max()))
        over = a > phys.amp_max
        if over.any():
            st["clip_unit_steps"] += int(over.sum()); st["steps_with_clip"] += 1
            w = np.where(over, w * (phys.amp_max / np.maximum(a, 1e-300)), w)
        if samples_from is not None and step > samples_from and (step - samples_from) % stride == 0:
            out.append(w.copy())
    return w, st, (np.asarray(out) if out else None)


def total_H(w, org, mu_extra, u, T=None):
    mu, g, s, lam, modidx, _ = params(org, mu_extra)
    return sum(energy_terms(w, org, mu, g, s, lam, modidx, u, org.T if T is None else T).values())


# ---------------------------------------------------------------- small-body Gibbs reference (L6)
def small_body(clamped, seed=0):
    rng = np.random.default_rng(seed)
    mu = np.array([1.0, 1.0, 1.0, -0.2]); g = np.array([-1.0, -1.0, -1.0, 1.0]); s = np.array([0.0, 0.0, 0.0, 1.0])
    C = np.zeros((4, 4), dtype=np.complex128)
    for (i, j) in ((0, 3), (1, 3), (3, 2)):
        C[i, j] = 1.5 * np.exp(1j * rng.uniform(0, 2 * np.pi)); C[j, i] = np.conj(C[i, j])
    tri = 0.5 * np.exp(1j * rng.uniform(0, 2 * np.pi))       # T for (L = 2; P = 0, 1)
    u = np.zeros(4, dtype=np.complex128)
    if clamped:
        u[0], u[1] = 96.0 * np.exp(0.7j), 96.0 * np.exp(-1.9j)
    return mu, g, s, C, tri, u


def sb_drift(w, mu, g, s, C, tri, u):
    a2 = np.real(w * np.conj(w))
    f = (mu + g * a2 - s * a2 * a2) * w + w @ C.T + u
    f[:, 2] += tri * w[:, 0] * w[:, 1]
    f[:, 0] += np.conj(tri) * w[:, 2] * np.conj(w[:, 1])
    f[:, 1] += np.conj(tri) * w[:, 2] * np.conj(w[:, 0])
    return f


def sb_energy(w, mu, g, s, C, tri, u):
    a2 = np.real(w * np.conj(w))
    H = np.sum(-(mu / 2) * a2 - (g / 4) * a2 ** 2 + (s / 6) * a2 ** 3, axis=-1)
    H -= 0.5 * np.real(np.sum(np.conj(w) * (w @ C.T), axis=-1))
    H -= np.real(tri * np.conj(w[:, 2]) * w[:, 0] * w[:, 1])
    H -= np.real(np.sum(np.conj(w) * u, axis=-1))
    return H


def sb_observables(w, tri):
    return np.stack([np.abs(w[:, 0]) ** 2, np.abs(w[:, 1]) ** 2, np.abs(w[:, 2]) ** 2, np.abs(w[:, 3]) ** 2,
                     np.real(w[:, 0] * np.conj(w[:, 3])), np.real(w[:, 3] * np.conj(w[:, 2])),
                     np.real(w[:, 2] * np.conj(w[:, 0]) * np.conj(w[:, 1]) * np.conj(tri) / abs(tri))], axis=1)


SB_NAMES = ["|w0|^2", "|w1|^2", "|w2|^2 (L)", "|w3|^2 (hidden)", "Re w0 w3*", "Re w3 w2*", "Re triple"]


def sb_run(kind, clamped, dt, t_total, chains=1000, Temp=0.05, amp_max=6.0, seed=1):
    mu, g, s, C, tri, u = small_body(clamped)
    rng = np.random.default_rng([seed, int(clamped), int(1e6 * dt)])
    w = (rng.standard_normal((chains, 4)) + 1j * rng.standard_normal((chains, 4))) * 0.7
    steps = int(round(t_total / dt)); burn = steps // 4; every = max(1, int(round(0.05 / dt)))
    acc_n = acc_d = 0
    sums = np.zeros(7); sq = np.zeros(7); n = 0
    per_chain = np.zeros((chains, 7)); m = 0
    sc = math.sqrt(2.0 * Temp * dt)
    for step in range(1, steps + 1):
        f = sb_drift(w, mu, g, s, C, tri, u)
        prop = w + dt * f + sc * (rng.standard_normal(w.shape) + 1j * rng.standard_normal(w.shape))
        if kind == "em":
            a = np.abs(prop); over = a > amp_max
            w = np.where(over, prop * (amp_max / np.maximum(a, 1e-300)), prop)
        else:                                                   # MALA in real coordinates (x, y): exact Gibbs
            fp = sb_drift(prop, mu, g, s, C, tri, u)
            Hw, Hp = sb_energy(w, mu, g, s, C, tri, u), sb_energy(prop, mu, g, s, C, tri, u)
            lq_fwd = -np.sum(np.abs(prop - w - dt * f) ** 2, axis=1) / (4 * Temp * dt)
            lq_bwd = -np.sum(np.abs(w - prop - dt * fp) ** 2, axis=1) / (4 * Temp * dt)
            la = -(Hp - Hw) / Temp + lq_bwd - lq_fwd
            ok = np.log(rng.random(chains)) < la
            w = np.where(ok[:, None], prop, w); acc_n += int(ok.sum()); acc_d += chains
        if step > burn and (step - burn) % every == 0:
            o = sb_observables(w, tri); per_chain += o; m += 1
    per_chain /= m
    mean = per_chain.mean(axis=0); se = per_chain.std(axis=0, ddof=1) / math.sqrt(chains)
    return {"mean": mean.tolist(), "se": se.tolist(), "accept": (acc_n / acc_d if acc_d else None), "steps": steps}


# ---------------------------------------------------------------- main
def main():
    per_cue = int(sys.argv[1]) if len(sys.argv) > 1 else 24
    seed = int(sys.argv[2]) if len(sys.argv) > 2 else 101
    G = G13.G
    org, lr = R.make_build("learners_v014_dev:V014q3k")(seed)
    regs = lr._regs(org)
    eng_all = [lr.engage(org, regs, w) for w in range(len(regs))]
    mu_ex_max = float(max(float(np.asarray(e).max()) for e in eng_all))
    mu_ex_min = float(min(float(np.asarray(e).min()) for e in eng_all))
    say("setup", {"class": "V014q3k", "seed": seed, "per_cue": per_cue, "N": org.N, "clamp": org.phys.clamp_strength,
                  "T_temp": org.phys.T, "dt": org.phys.dt, "amp_max": org.phys.amp_max, "lam": org.body.lam,
                  "modules": org.body.modules, "mu_extra_range": [mu_ex_min, mu_ex_max], "quench": lr.quench,
                  "nu": lr.nu, "reps": lr.reps})

    # train briefly on the bandit world (A cues) so C and T are trained, then keep the organism
    world = G.make_bandit_world(seed)
    rng, rr = np.random.default_rng([seed, 7]), np.random.default_rng([seed, 8])
    t0 = time.time()
    G.train(lr, org, world, world.cues("A"), per_cue, rng, rr, False)
    G.train(lr, org, world, world.cues("B"), per_cue, rng, rr, False)
    os.makedirs(os.path.join(HERE, "results"), exist_ok=True)
    with open(os.path.join(HERE, "results", f"trained_org_{seed}_{per_cue}.bin"), "wb") as fh:
        fh.write(org.checkpoint_bytes())
    say("train", {"secs": round(time.time() - t0, 1), "committed": int(lr.committed.sum()),
                  "consolidated": len(getattr(lr, "consol", {}) or {}), "C_max": float(np.abs(org.C).max()),
                  "T_max": float(np.abs(org.T).max()) if org.T is not None else None})

    codes = world.action_codes
    cues = list(world.cues("A")) + list(world.cues("B"))
    srng = np.random.default_rng([seed, 99])
    present = []
    for c in cues:
        n, m = world.present(c, srng, 1)
        present.append((int(c), n, m))
    w_ = 0
    eng = lr.engage(org, regs, w_)
    qall = np.zeros(org.N); qall[org.body.hidden] -= lr.quench

    # L2: coupling legality after training
    C = org.C
    outside = np.where(org.mask, 0.0, np.abs(C))
    T = org.T
    say("L2_couplings", {"hermitian_max_err": float(np.abs(C - C.conj().T).max()),
                         "diag_max": float(np.abs(np.diag(C)).max()), "outside_mask_max": float(outside.max()),
                         "C_max": float(np.abs(C).max()), "entry_cap": org.phys.entry_cap,
                         "T_max": float(np.abs(T).max()) if T is not None else None, "t_cap": org.t_cap,
                         "T_scope": org.t_scope})

    # settled states for L1/L5 from real settles (free, clamped with a cue, engaged register)
    B = 4
    st_states, stats_all = [], []
    for (c, n, m) in present[:6]:
        cue_b, mask_b = np.repeat(n, B, 0), np.repeat(m, B, 0)
        for mx in (None, eng, qall):
            wf, st, _ = langevin_instr(ow.init_state(srng, B, org.N), org, srng, LV14._V.STEPS, cue_b, mask_b, mu_extra=mx)
            st_states.append((wf, mx, drive(org, B, cue_b, mask_b))); stats_all.append(st)

    # L1: gradient identity, term by term, random and settled states, with and without mu_extra and drives
    l1 = []
    for scale in (0.3, 1.0, 2.0, 4.0):
        w = scale * (srng.standard_normal((3, org.N)) + 1j * srng.standard_normal((3, org.N))) / math.sqrt(2)
        c, n, m = present[0]
        u = drive(org, 3, np.repeat(n, 3, 0), np.repeat(m, 3, 0), np.repeat(codes[world.rule[c]][None, :], 3, 0), lr.nu)
        l1.append(check_gradient(org, f"random scale {scale}, clamp + nudge, mu_extra=engage", w, eng, u, org.T))
    for (wf, mx, u) in st_states[:3]:
        l1.append(check_gradient(org, "settled state", wf[:2], mx, u, org.T))
    worst = max(r["full_rel_err"] for r in l1)
    worst_term = max(((t, r["terms"][t]["rel_err"]) for r in l1 for t in r["terms"]), key=lambda x: x[1])
    say("L1_gradient", {"worst_full_rel_err": worst, "worst_term": worst_term[0], "worst_term_rel_err": worst_term[1],
                        "fast_vs_v05_drift_max_abs": max(r["fast_vs_v05_drift_max_abs"] for r in l1),
                        "verdict": "PASS" if worst < 1e-5 and worst_term[1] < 1e-5 else "FAIL", "rows": l1})

    # L3: rigorous lower bound on H, per unit, for the worst mu_extra (max over the controller's values) and the clamp
    mu, g, s, lam, modidx, _ = params(org, None)
    mu_w = mu + mu_ex_max
    lam_max_C = float(np.linalg.eigvalsh(org.C).max())
    cub = np.zeros(org.N)
    if T is not None:
        absT = np.abs(T)
        cub[16:32] += absT.sum(axis=1) / 3.0
        pc = absT.sum(axis=0) / 3.0
        np.add.at(cub, IU, pc); np.add.at(cub, JU, pc)
    ulin = np.zeros(org.N); ulin[0:16] = org.phys.clamp_strength; ulin[16:32] = abs(lr.nu) / 16.0
    a = np.linspace(0.0, 30.0, 300001)
    fmins, coercive = [], []
    for k in range(org.N):
        f = (-(mu_w[k] / 2) * a ** 2 - (g[k] / 4) * a ** 4 + (s[k] / 6) * a ** 6 - 0.5 * max(lam_max_C, 0.0) * a ** 2
             - cub[k] * a ** 3 - ulin[k] * a)
        fmins.append(float(f.min()))
        coercive.append(bool(s[k] > 0 or (s[k] == 0 and g[k] < 0)) and bool(f[-1] > f[-2] > f[-3]) and int(f.argmin()) < len(a) - 1)
    H_lb = float(np.sum(fmins))
    # deepest minimum found: zero-temperature descent from many starts, clamped with each cue
    found = []
    for (c, n, m) in present[:6]:
        Bd = 16
        cue_b, mask_b = np.repeat(n, Bd, 0), np.repeat(m, Bd, 0)
        u = drive(org, Bd, cue_b, mask_b)
        w = ow.init_state(srng, Bd, org.N) * 2.0
        mu0, g0, s0, lam0, _, oh = params(org, None)
        for _ in range(3000):
            f = ow.fast_drift(w, org.C, mu0, g0, s0, lam0, oh) + u
            if T is not None:
                dL, dP = ow.triad_drift(w, T); f[:, L] += dL; f[:, P] += dP
            w = w + 0.002 * f
        found.append(float(total_H(w, org, None, u).min()))
    say("L3_confinement", {"H_lower_bound": H_lb, "deepest_min_found": min(found),
                           "bound_below_found": bool(H_lb <= min(found)), "all_units_coercive": bool(all(coercive)),
                           "lambda_max_C": lam_max_C, "worst_mu_extra_used": mu_ex_max,
                           "verdict": "PASS" if all(coercive) and H_lb <= min(found) else "FAIL"})

    # L4: clip hits and amplitudes in real settles (free/engaged/quenched with cue) + nudged EP settles + rest settles
    for (c, n, m) in present[:6]:
        cue_b, mask_b = np.repeat(n, B, 0), np.repeat(m, B, 0)
        tgt = np.repeat(codes[world.rule[c]][None, :], B, 0)
        for nu in (+lr.nu, -lr.nu):
            _, st, _ = langevin_instr(ow.init_state(srng, B, org.N), org, srng, LV14._V.STEPS, cue_b, mask_b, tgt, nu, eng)
            stats_all.append(st)
    for _ in range(4):
        _, st, _ = langevin_instr(ow.init_state(srng, B, org.N), org, srng, LV14._V.STEPS)
        stats_all.append(st)
    say("L4_clip", {"settles": len(stats_all), "settles_with_any_clip": int(sum(st["steps_with_clip"] > 0 for st in stats_all)),
                    "clip_unit_steps_total": int(sum(st["clip_unit_steps"] for st in stats_all)),
                    "max_amp_P": max(st["max_P"] for st in stats_all), "max_amp_L": max(st["max_L"] for st in stats_all),
                    "max_amp_hidden": max(st["max_H"] for st in stats_all), "amp_max": org.phys.amp_max})

    # L5: stiffness at settled states (real Jacobian by central differences)
    l5 = []
    for (wf, mx, u) in st_states[:6]:
        mu1, g1, s1, lam1, _, oh = params(org, mx)
        x0 = wf[0]
        Nn = org.N

        def F(x):
            ww = x[None, :]
            f = ow.fast_drift(ww, org.C, mu1, g1, s1, lam1, oh) + u[:1]
            if T is not None:
                dL, dP = ow.triad_drift(ww, T); f[:, L] += dL; f[:, P] += dP
            return np.concatenate([f[0].real, f[0].imag])
        xr = np.concatenate([x0.real, x0.imag]); J = np.zeros((2 * Nn, 2 * Nn)); h = 1e-6
        for k in range(2 * Nn):
            e = np.zeros(2 * Nn); e[k] = h
            v = xr + e; vm = xr - e
            J[:, k] = (F(v[:Nn] + 1j * v[Nn:]) - F(vm[:Nn] + 1j * vm[Nn:])) / (2 * h)
        ev = np.linalg.eigvals(J)
        l5.append({"min_re_dt": float(ev.real.min() * org.phys.dt), "max_re_dt": float(ev.real.max() * org.phys.dt),
                   "n_dt_lambda_below_minus1": int((ev.real * org.phys.dt < -1).sum()),
                   "n_unstable_EM": int((np.abs(1 + org.phys.dt * ev) > 1.0 + 1e-9).sum())})
    say("L5_stiffness", {"min_re_lambda_dt": min(r["min_re_dt"] for r in l5), "max_re_lambda_dt": max(r["max_re_dt"] for r in l5),
                         "max_n_dt_lambda_below_minus1": max(r["n_dt_lambda_below_minus1"] for r in l5),
                         "verdict": "STABLE" if min(r["min_re_dt"] for r in l5) > -2 else "UNSTABLE", "rows": l5})

    # L6: small-body Gibbs bias (EM at the code's dt and dt/10 vs MALA exact Gibbs)
    l6 = {}
    for clamped in (False, True):
        ref = sb_run("mala", clamped, 0.001 if not clamped else 0.0004, 60.0, chains=1000)
        em = sb_run("em", clamped, 0.01, 60.0, chains=1000)
        em10 = sb_run("em", clamped, 0.001, 60.0, chains=1000)
        rows = []
        for i, nm in enumerate(SB_NAMES):
            r, e1, e2 = ref["mean"][i], em["mean"][i], em10["mean"][i]
            se = math.sqrt(ref["se"][i] ** 2 + em["se"][i] ** 2)
            rows.append({"obs": nm, "gibbs": r, "em_dt01": e1, "em_dt001": e2, "bias_dt01": e1 - r, "bias_dt001": e2 - r,
                         "rel_bias_dt01": (e1 - r) / (abs(r) + 1e-12), "z_dt01": (e1 - r) / (se + 1e-12)})
        l6["clamped" if clamped else "free"] = {"mala_accept": ref["accept"], "rows": rows,
                                                "max_rel_bias_dt01": max(abs(x["rel_bias_dt01"]) for x in rows),
                                                "max_abs_z_dt01": max(abs(x["z_dt01"]) for x in rows)}
    say("L6_gibbs_bias", {"free_max_rel_bias": l6["free"]["max_rel_bias_dt01"], "free_max_z": l6["free"]["max_abs_z_dt01"],
                          "clamped_max_rel_bias": l6["clamped"]["max_rel_bias_dt01"],
                          "clamped_max_z": l6["clamped"]["max_abs_z_dt01"],
                          "mala_accept_free": l6["free"]["mala_accept"], "mala_accept_clamped": l6["clamped"]["mala_accept"],
                          "detail": l6})

    # L7: settle length (replicas of 856 steps, continued 8000 more)
    l7 = []
    for (c, n, m) in present[:6]:
        Br = 16
        cue_b, mask_b = np.repeat(n, Br, 0), np.repeat(m, Br, 0)
        for lab, mx in (("engaged", eng), ("organ_only", qall)):
            w1, _, _ = langevin_instr(ow.init_state(srng, Br, org.N), org, srng, LV14._V.STEPS, cue_b, mask_b, mu_extra=mx)
            d1 = ow.decode(w1[:, L], codes)
            u = drive(org, Br, cue_b, mask_b)
            H1 = total_H(w1, org, mx, u)
            w2, _, _ = langevin_instr(w1, org, srng, 8000, cue_b, mask_b, mu_extra=mx)
            d2 = ow.decode(w2[:, L], codes)
            H2 = total_H(w2, org, mx, u)
            maj1 = np.bincount(d1, minlength=4).max() / Br
            l7.append({"cue": c, "mode": lab, "answer_same_after_8000": float((d1 == d2).mean()),
                       "replica_majority_share_856": float(maj1),
                       "H_856_mean": float(H1.mean()), "H_8856_mean": float(H2.mean()),
                       "H_drop_per_unit_T": float((H1.mean() - H2.mean()) / org.phys.T)})
    say("L7_settle", {"mean_answer_same": float(np.mean([r["answer_same_after_8000"] for r in l7])),
                      "min_answer_same": float(np.min([r["answer_same_after_8000"] for r in l7])),
                      "mean_replica_majority_share": float(np.mean([r["replica_majority_share_856"] for r in l7])),
                      "max_H_drop_over_T": float(np.max([r["H_drop_per_unit_T"] for r in l7])), "rows": l7})

    # L8: EP contrast (register write block) at nu = 1 vs 0.25, and seed spread at B = 4
    c, n, m = present[0]
    units = regs[w_]
    blk = (np.ix_(units, np.arange(0, 32)))
    tgt1 = codes[world.rule[c]][None, :]

    def contrast(nu, Bc, sd):
        r = np.random.default_rng(sd)
        cue_b, mask_b = np.repeat(n, Bc, 0), np.repeat(m, Bc, 0)
        free, _ = ow.langevin(ow.init_state(r, Bc, org.N), org, r, LV14._V.STEPS, cue_b, mask_b, mu_extra=eng)
        ss = int(r.integers(2 ** 63))
        tg = np.repeat(tgt1, Bc, 0); ph = org.phys
        _, s_to = ow.langevin(free, org, np.random.default_rng(ss), LV14._V.STEPS, cue_b, mask_b, tg, +nu,
                              ph.ep_burn_in, ph.ep_samples, ph.ep_stride, mu_extra=eng)
        _, s_aw = ow.langevin(free, org, np.random.default_rng(ss), LV14._V.STEPS, cue_b, mask_b, tg, -nu,
                              ph.ep_burn_in, ph.ep_samples, ph.ep_stride, mu_extra=eng)
        return ((v05.pair_moments(s_to) - v05.pair_moments(s_aw)) / (2.0 * nu))[blk]
    c4 = np.stack([contrast(lr.nu, lr.reps, 1000 + k) for k in range(8)])
    c_ref1 = contrast(lr.nu, 32, 2000)
    c_ref25 = contrast(0.25, 32, 2000)
    mean4 = c4.mean(axis=0)
    spread = float(np.sqrt(np.mean(np.abs(c4 - mean4) ** 2)) / (np.sqrt(np.mean(np.abs(mean4) ** 2)) + 1e-12))
    cos = float(np.abs(np.vdot(c_ref1, c_ref25)) / (np.linalg.norm(c_ref1) * np.linalg.norm(c_ref25) + 1e-12))
    ratio = float(np.linalg.norm(c_ref1) / (np.linalg.norm(c_ref25) + 1e-12))
    say("L8_ep", {"B4_rel_spread": spread, "nu1_vs_nu025_cosine": cos, "nu1_over_nu025_norm": ratio,
                  "note": "within-basin estimate; free state shared by both nudged settles (common random numbers)"})

    path = os.path.join(HERE, "results", f"body_legality_{seed}_{per_cue}.json")
    json.dump(OUT, open(path + ".tmp", "w"), indent=1, default=float); os.replace(path + ".tmp", path)
    print(json.dumps({"done": path, "secs": round(time.time() - T0, 1)}), flush=True)


if __name__ == "__main__":
    main()

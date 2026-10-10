#!/usr/bin/env python3
"""D18 (dev seeds 101-108, G2 and G1, full budget): PHYSICAL CONSISTENCY. Can the rule organ be produced by LOCAL
coupling dynamics driven by drives MEASURED IN THE BODY, instead of the digital pass over the literal archive?

Local rule (coherence-gated plasticity, CGP): during sleep each sleep-time cluster b is replayed as one block; every
organ coupling receives the block drive S_b (sum of its per-replay drives x_e) and keeps three integrators:
  Z = sum_b w_b u_b  (u_b = S_b/|S_b|: the coupling's PHASE locks to its drives),
  W = sum_b w_b,  V = sum_b w_b rbar_b  (rbar_b = reliability of the block-mean phase, from the block's own within-
  block resultant: rs2 = unbiased per-sample resultant^2, rbar = 1 - (1 - rs2)/(2 m_eff rs2), delta method),
and its strength is the rectified margin  a = max(0, |Z|/W - rho*(N_eff) V/W)  (N_eff = W^2 / sum w_b^2), phase arg Z.
Averaged over a sleep this is the drift W (C - rho* C_max): the NOISE-CORRECTED consistency criterion (DERIVATION_MAP,
post-hoc seed 34), computed by each coupling from its own drive history. Weights w_b = effective sample count.

Drives:  LITERAL  x_e = code(a_e) (x) conj(z_j z_k) from the archived cue (unobserved = 0);
         BODY     x_e = (TM(nudge to) - TM(nudge away)) / (2 nu) measured in the body (organ T = 0, registers quenched
                  and disconnected, unobserved sensory units silenced), B = 4 reps, same seed for to/away.
Variants built at the trained state from the SAME archive: V1 registered (literal, hard, C_max = 1; = lr.T_rule);
V2 literal hard noise-corrected; V3 literal soft (CGP); V4 BODY soft (CGP) <- the physical one; V5 BODY hard
noise-corrected. Each scaled to max |T| = S_T and read on held-out cues: rule-only gated read and the arbitrated read."""
import json, os, sys, time
import multiprocessing as mp
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import numpy as np  # noqa: E402
import gate_v091 as GQ  # noqa: E402
import learners_v08 as LV  # noqa: E402
import toy_t3_ideal_organ as T3  # noqa: E402
from organism_w1 import IU, JU, P, init_state, langevin, triple_moments  # noqa: E402
L91, G = GQ.L91, GQ.G
TINY = 1e-12


def literal_drives(group, codes):
    out = []
    for e in group:
        z = np.where(e["mask"], np.exp(1j * e["cue"]), 0.0)
        out.append(np.exp(1j * codes[e["action"]])[:, None] * np.conj(z[IU] * z[JU])[None, :])
    return out


def body_drives(group, codes, org, lr, seed):
    H = np.arange(org.N)[org.body.hidden]
    C0, T0 = org.C, org.T
    C = org.C.copy(); C[H, :] = 0; C[:, H] = 0
    org.C, org.T = C, np.zeros_like(T0)
    ph, B = org.phys, lr.reps
    out = []
    try:
        for k, e in enumerate(group):
            cue = np.repeat(e["cue"][None], B, 0); msk = np.repeat(e["mask"][None], B, 0)
            q = np.zeros((B, org.N)); q[:, H] -= lr.quench; q[:, P] -= 16.0 * (~msk)
            tgt = np.repeat(codes[e["action"]][None], B, 0)
            r0 = np.random.default_rng([seed, 31, k])
            free, _ = langevin(init_state(r0, B, org.N), org, r0, LV._STEPS, cue, msk, mu_extra=q)
            s = int(r0.integers(2**63))
            _, s_to = langevin(free, org, np.random.default_rng(s), LV._STEPS, cue, msk, tgt, +lr.nu, ph.ep_burn_in, ph.ep_samples, ph.ep_stride, mu_extra=q)
            _, s_aw = langevin(free, org, np.random.default_rng(s), LV._STEPS, cue, msk, tgt, -lr.nu, ph.ep_burn_in, ph.ep_samples, ph.ep_stride, mu_extra=q)
            out.append((triple_moments(s_to) - triple_moments(s_aw)) / (2.0 * lr.nu))
    finally:
        org.C, org.T = C0, T0
    return out


def organ_from_blocks(blocks, mode, noise):
    """blocks: list of lists of per-replay drives. mode 'hard' (mean of normalized block sums, masked) or 'soft' (CGP)."""
    S = np.stack([np.sum(b, axis=0) for b in blocks]); A1 = np.stack([np.sum(np.abs(b), axis=0) for b in blocks])
    A2 = np.stack([np.sum(np.abs(b) ** 2, axis=0) for b in blocks])
    obs = A1 > TINY
    w = np.where(obs, A1 ** 2 / np.maximum(A2, TINY), 0.0)                 # effective sample count per block & entry
    U = np.where(obs, S / np.maximum(np.abs(S), TINY), 0)
    W = w.sum(0); Z = (w * U).sum(0)
    C = np.abs(Z) / np.maximum(W, TINY)
    Neff = W ** 2 / np.maximum((w ** 2).sum(0), TINY)
    rho = np.where(Neff >= 2, L91.rho_star(np.maximum(Neff, 2)), 2.0)
    if noise:
        R = np.abs(S) / np.maximum(A1, TINY)
        rs2 = np.clip((w * R ** 2 - 1) / np.maximum(w - 1, TINY), 0, 1) * (w > 1)
        rbar = np.where(rs2 > 0, np.clip(1 - (1 - rs2) / (2 * np.maximum(w, 1) * np.maximum(rs2, TINY)), 0, 1), 0.0)
        Cmax = (w * rbar).sum(0) / np.maximum(W, TINY)
    else:
        Cmax = 1.0
    if mode == "hard":
        mean = (S / np.maximum(np.abs(S).reshape(len(S), -1).max(1), TINY)[:, None, None]).mean(0)
        T = np.where(C > rho * Cmax, mean, 0)
    else:
        T = np.maximum(0.0, C - rho * Cmax) * np.exp(1j * np.angle(Z))
    mx = np.abs(T).max()
    return L91.S_T * T / mx if mx > 0 else T


def reads(lr, org, world, T):
    rng = np.random.default_rng([G.EVAL_SEED, 1]); cues, masks, truth = [], [], []
    for c in world.cues("test"):
        n, m = world.present(c, rng, G.EVAL_REPS); cues.append(n); masks.append(m); truth += [world.rule[c]] * G.EVAL_REPS
    cue, mask, truth = np.concatenate(cues), np.concatenate(masks), np.array(truth)
    T0 = org.T; org.T = T
    try:
        fin = lr._gated_settle(org, np.random.default_rng([G.EVAL_SEED, 2]), init_state(np.random.default_rng(5), cue.shape[0], org.N), cue, mask)
        rule_only = float(np.mean(LV._mouth_scores(fin, world.action_codes).argmax(1) == truth))
    finally:
        org.T = T0
    saved_rule, saved_rng = lr.T_rule, org.rng.bit_generator.state
    lr.T_rule = T
    arb = G.evaluate(lr, org, world, "test", 1)[0]
    lr.T_rule = saved_rule; org.rng.bit_generator.state = saved_rng
    return rule_only, arb


def job(args):
    suite, seed = args
    t0 = time.time()
    world = G.make_factor_world(seed, suite)
    tag = 50 if suite == "G1" else 60
    org, lr = GQ.build(GQ.CAND, "native", seed, tag)
    G.train(lr, org, world, world.cues("train"), G.CFG["per_cue"], np.random.default_rng([seed, 7, tag]), np.random.default_rng([seed, 8, tag]), False)
    codes = world.action_codes
    groups = L91.cluster_buckets(lr.archive)
    lit = [literal_drives(g, codes) for g in groups]
    bod = [body_drives(g, codes, org, lr, seed * 1000 + i) for i, g in enumerate(groups)]
    dump = os.environ.get("D18_DUMP")
    if dump:
        os.makedirs(dump, exist_ok=True)
        np.savez_compressed(os.path.join(dump, f"{suite}_{seed}.npz"), lit=np.array([np.stack(b) for b in lit], dtype=object),
                            bod=np.array([np.stack(b) for b in bod], dtype=object), T_rule=lr.T_rule, T_dense=org.T,
                            sizes=np.array([len(g) for g in groups]), actions=np.array([g[0]["action"] for g in groups]))
    Ti = T3.ideal_T(world, 1.0); sup = np.abs(Ti) > 0
    V = {"V1_registered": lr.T_rule, "V2_lit_hard_noise": organ_from_blocks(lit, "hard", True),
         "V3_lit_soft_noise": organ_from_blocks(lit, "soft", True), "V4_BODY_soft_noise": organ_from_blocks(bod, "soft", True),
         "V5_BODY_hard_noise": organ_from_blocks(bod, "hard", True), "V6_BODY_hard_exact": organ_from_blocks(bod, "hard", False), "V7_BODY_soft_exact": organ_from_blocks(bod, "soft", False), "V8_lit_soft_exact": organ_from_blocks(lit, "soft", False), "V1b_registered_recomputed": organ_from_blocks(lit, "hard", False)}
    out = {"suite": suite, "seed": seed, "clusters": len(groups), "archive": len(lr.archive)}
    for k, T in V.items():
        nz = np.abs(T) > 0
        ro, arb = reads(lr, org, world, T)
        out[k] = {"rule_only": round(ro, 3), "arbitrated": round(arb, 3), "ideal_cov": int((nz & sup).sum()), "spurious": int((nz & ~sup).sum()),
                  "rho_ideal": round(float(abs(np.vdot(Ti, T)) / (np.linalg.norm(Ti) * np.linalg.norm(T) + TINY)), 3)}
    out["secs"] = round(time.time() - t0, 1)
    return out


if __name__ == "__main__":
    seeds = [int(a) for a in sys.argv[1:]] or list(range(101, 109))
    jobs = [(s, seed) for s in ("G2", "G1") for seed in seeds]
    rows = []
    path = os.path.join(HERE, "artifacts", "dev", os.environ.get("D18_OUT", "probe_d18_physical_consistency.json"))
    with mp.get_context("spawn").Pool(int(os.environ.get("POOL", "8"))) as pool:
        for r in pool.imap_unordered(job, jobs):
            rows.append(r); print(json.dumps(r), flush=True)
            json.dump(rows, open(path, "w"), indent=1)

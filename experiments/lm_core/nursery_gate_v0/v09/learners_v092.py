"""v0.9.2 learner: THE PHYSICAL-CONSISTENCY ORGANISM (dev D18-D22; DERIVATION_MAP "PHYSICAL CONSISTENCY").
v0.9.1 (learners_v091.TwoSystemV091: v0.9 body clamp x16 and dense EP memorizer, familiarity arbitration with rule
abstention, gated read) with the rule organ produced PHYSICALLY and guiding behaviour:
  1. ONLINE PROTOTYPES (wake): every rewarded presentation is absorbed into the best same-action prototype at
     |cos| >= THETA_STAR (else a new one, up to N_PROTO_MAX): per-site phasor sums P_ph and observation counts P_cnt
     (a running circular mean -- what a register key is physically). Familiarity (theta_fam) is refreshed from them.
  2. SLEEP: v0.9's EP sleep for the dense organ (unchanged); then every prototype is REPLAYED THROUGH THE BODY K times
     (sensory clamped to its circular-mean phases on observed sites, unobserved sensory units silenced, organ off,
     registers quenched and disconnected, output nudged to/away from the action code with one seed): the drive is the
     EP contrast of triple moments.
  3. LOCAL COHERENCE-GATED PLASTICITY (Lean CoherenceGatedPlasticity): each coupling phase-locks to its drives
     Z = sum_b w_b u_b and keeps the rectified margin max(0, |Z|/W - rho*(N_eff)) (exact threshold, Lean
     ConsistencyThreshold); votes are weighted by the reliability of each prototype's phase estimate
     w_b = r_j r_k (circular-mean reliability from its own counts; one stimulus, one vote). T_rule = S_T * margin/max.
  4. RULE-GUIDED WAKE: v0.9's slow-system proposal for an unfamiliar cue couples T_rule when it holds drive for the cue.
Disclosed hand-set: S_T = 0.1, K_REPLAY = 4 (sampling budget; converged in D19), N_PROTO_MAX, SILENCE = 16, the
memorizer's EP parameters, the W1 constants in THETA_STAR. Learner-side: the prototype table and the familiarity gate."""
import os, sys
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import learners_v091 as L91  # noqa: E402
import learners_v08 as LV  # noqa: E402
from organism_w1 import IU, JU, P, init_state, langevin, triple_moments  # noqa: E402

K_REPLAY = 4
SILENCE = 16.0


def site_reliability(ph, cnt):
    R = np.abs(ph) / np.maximum(cnt, 1)
    rho2 = np.where(cnt >= 2, np.clip((cnt * R ** 2 - 1) / np.maximum(cnt - 1, 1), 0, 1), 0.0)
    return np.where(rho2 > 0, np.clip(1 - (1 - rho2) / (2 * np.maximum(cnt, 1) * np.maximum(rho2, 1e-12)), 0, 1), 0.0)


def cgp_organ(drives, weights):
    """Rectified-margin coherence-gated plasticity over block drives (soft, exact rho*(N_eff))."""
    X = np.stack(drives); Wb = np.stack(weights)
    obs = (np.abs(X) > 1e-9 * np.abs(X).max()) & (Wb > 0)
    U = np.where(obs, X / np.maximum(np.abs(X), 1e-300), 0); w = np.where(obs, Wb, 0)
    W = w.sum(0); Z = (w * U).sum(0)
    C = np.abs(Z) / np.maximum(W, 1e-300)
    Neff = W ** 2 / np.maximum((w ** 2).sum(0), 1e-300)
    rho = np.where(Neff >= 2, L91.rho_star(np.maximum(Neff, 2)), 2.0)
    T = np.maximum(0.0, C - rho) * np.exp(1j * np.angle(Z))
    mx = np.abs(T).max()
    return L91.S_T * T / mx if mx > 0 else T


def body_drive(org, lr, cue, mask, action_code, seed, K):
    """Mean over K replays of the EP contrast of triple moments, measured in the body (organ off, registers quenched
    and disconnected, unobserved sensory units silenced)."""
    H = np.arange(org.N)[org.body.hidden]
    C0, T0 = org.C, org.T
    C = org.C.copy(); C[H, :] = 0; C[:, H] = 0
    org.C, org.T = C, np.zeros_like(T0)
    ph, B = org.phys, lr.reps
    acc = 0.0
    try:
        for k in range(K):
            cue_b = np.repeat(cue[None], B, 0); msk = np.repeat(mask[None], B, 0)
            q = np.zeros((B, org.N)); q[:, H] -= lr.quench; q[:, P] -= SILENCE * (~msk)
            tgt = np.repeat(action_code[None], B, 0)
            r0 = np.random.default_rng([seed, 31, k])
            free, _ = langevin(init_state(r0, B, org.N), org, r0, LV._STEPS, cue_b, msk, mu_extra=q)
            s = int(r0.integers(2**63))
            _, s_to = langevin(free, org, np.random.default_rng(s), LV._STEPS, cue_b, msk, tgt, +lr.nu, ph.ep_burn_in, ph.ep_samples, ph.ep_stride, mu_extra=q)
            _, s_aw = langevin(free, org, np.random.default_rng(s), LV._STEPS, cue_b, msk, tgt, -lr.nu, ph.ep_burn_in, ph.ep_samples, ph.ep_stride, mu_extra=q)
            acc = acc + (triple_moments(s_to) - triple_moments(s_aw)) / (2.0 * lr.nu)
    finally:
        org.C, org.T = C0, T0
    return acc / K


class TwoSystemV092(L91.TwoSystemV091):
    def _init_v092(self, seed_base):
        self._init_v091()
        self.P_ph, self.P_cnt = [], []
        self._seed_base, self._n_sleep = int(seed_base), 0
        self.wake_rule = []

    # ---- wake ---------------------------------------------------------------------------------------------------
    def _proto_update(self, cue, mask, a):
        u = L91.unit_obs(cue, mask); best, bi = -1.0, -1
        for i, (p, pa) in enumerate(zip(self.P_sum, self.P_act)):
            if pa == a:
                s = abs(np.vdot(p / max(np.linalg.norm(p), 1e-12), u))
                if s > best:
                    best, bi = s, i
        ph = np.where(mask, np.exp(1j * cue), 0.0)
        if best < L91.THETA_STAR and len(self.P_sum) < L91.N_PROTO_MAX:
            self.P_sum.append(u.copy()); self.P_act.append(a); self.P_mem.append([u])
            self.P_ph.append(ph.copy()); self.P_cnt.append(mask.astype(int).copy())
        elif bi >= 0:
            self.P_sum[bi] = self.P_sum[bi] + u; self.P_mem[bi].append(u)
            self.P_ph[bi] = self.P_ph[bi] + ph; self.P_cnt[bi] = self.P_cnt[bi] + mask.astype(int)

    def episode(self, org, cue_idx, cue, mask, world, reward_fn):
        Tr = self.T_rule
        use = False
        if Tr is not None and np.abs(Tr).any():
            z = np.where(mask[0], np.exp(1j * cue[0]), 0.0)
            use = bool(np.abs((z[IU] * z[JU]) @ Tr.T).sum() > 1e-12)
        T_dense = org.T
        if use:
            org.T = Tr
        try:
            a, r = L91.TwoSystemV091.episode(self, org, cue_idx, cue, mask, world, reward_fn)
        finally:
            org.T = T_dense
        self.wake_rule.append(int(use))
        if r and not self.frozen:
            self._proto_update(cue[0], mask[0], a)
        return a, r

    # ---- sleep ----------------------------------------------------------------------------------------------------
    def _absorb(self):
        P_ = [p / max(np.linalg.norm(p), 1e-12) for p in self.P_sum]
        self.P_unit = np.stack(P_) if P_ else None
        self.theta_fam = np.inf
        if len(P_) >= 2:
            selfm = np.median([abs(np.vdot(P_[b], u)) for b in range(len(P_)) for u in self.P_mem[b][-64:]])
            X = [abs(np.vdot(P_[a], P_[b])) for a in range(len(P_)) for b in range(a + 1, len(P_)) if self.P_act[a] != self.P_act[b]]
            if X:
                self.theta_fam = 0.5 * (selfm + max(X))

    def sleep(self, org, world):
        if self.frozen or self.replay == "none" or org.T is None or not self.archive:
            return
        LV._sleep_v08(self, org, world)                       # the dense memorizer: v0.9's EP sleep, unchanged
        self._absorb()
        if not self.P_ph:
            return
        self._n_sleep += 1
        codes = world.action_codes
        drives, wts = [], []
        for k, (ph, a, cnt) in enumerate(zip(self.P_ph, self.P_act, self.P_cnt)):
            seen = cnt > 0
            z = np.where(seen, ph / np.maximum(np.abs(ph), 1e-12), 0.0)
            x = body_drive(org, self, np.angle(z), seen, codes[a], 7919 * self._n_sleep + self._seed_base * 1000 + k, K_REPLAY)
            r = site_reliability(ph, cnt)
            drives.append(x); wts.append(np.broadcast_to((r[IU] * r[JU])[None, :], x.shape).copy())
        if self.replay == "random":                            # consolidation control: phase-scrambled drives
            rng = np.random.default_rng([self._seed_base, self._n_sleep, 5])
            drives = [x * np.exp(1j * rng.uniform(0, 2 * np.pi)) for x in drives]
        self.T_rule = cgp_organ(drives, wts)
        self.diag.append({"protos": len(self.P_sum), "rule_nz": int((np.abs(self.T_rule) > 0).sum()), "theta_fam": round(float(self.theta_fam), 4)})

"""Dev learner for v0.11: the registered v0.10 candidate (V010z4, via the dev chain with default-preserving hooks) plus
three fixes for the Review's P2-2 (mature memories degrade to a one-mismatch gate under a non-stationary stimulus mix).
Record: ../v11/DESIGN.md."""
import os, sys
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import learners_v010_dev as V  # noqa: E402
import learners_v092 as L2  # noqa: E402

# Leak multiplier from the Lean liveness condition (EvidenceGatedScaling.leaky_eventually_opens): consecutive own
# presentations at interval iv with decay lam = exp(-iv/tau) still open the gate iff 1 - lam < inc/h. The weakest
# increment of any memory is log 2 (Laplace eps <= 1/2), so tau = C_TAU * iv with C_TAU = 1/(-ln(1 - ln2/ln(1/alpha))).
def c_tau(alpha):
    return 1.0 / (-np.log(1.0 - np.log(2.0) / np.log(1.0 / alpha)))


class V011a(V.V010z4):
    """Three fixes (P2-2):
    (1) LEAKY EVIDENCE: a memory's CUSUM decays with time constant tau_w = C_TAU * iv_w (iv_w = EMA of the interval
        between presentations routed to it while committed). Stale misroute evidence (e.g. 563 episodes old) is gone;
        a genuine change (failures at the memory's own presentation rate) still opens it (Lean liveness condition).
    (2) k >= 2: eps is floored at alpha ** (1/K_MIN), K_MIN = 2. No single observation can reopen a consolidated
        memory.
    (3) OWN-STIMULUS EVIDENCE: a failure (or other-action reward) counts only if the presentation matches the memory at
        its L1-law own/other boundary theta_join(n_acc). The ambiguous band [theta_new, theta_join) is a misroute zone."""
    K_MIN = 2

    def _tau(self, w):
        iv = getattr(self, "iv", {})
        if w in iv:
            return c_tau(self.ALPHA) * iv[w]
        if iv:
            return c_tau(self.ALPHA) * float(np.mean(list(iv.values())))
        return np.inf

    def _decay_cus(self, w):
        if w is None or w < 0 or not hasattr(self, "cus"):
            return
        if not hasattr(self, "cus_t"):
            self.cus_t = {}
        t = self.clock
        S = self.cus.get(w, 0.0)
        if S > 0 and w in self.cus_t:
            tau = self._tau(w)
            if np.isfinite(tau) and tau > 0:
                S *= np.exp(-(t - self.cus_t[w]) / tau)
                if S < 1e-9:
                    S = 0.0
            self.cus[w] = S
        self.cus_t[w] = t

    def _floor_eps(self, eps):
        return max(eps, self.ALPHA ** (1.0 / self.K_MIN))

    def _run_eps(self, w):
        self._decay_cus(w)
        return self._floor_eps(V.V010z4._run_eps(self, w))

    def _id_eps(self, X):
        return self._floor_eps(V.V010z4._id_eps(self, X))

    def _evidence_match_floor(self, w):
        return max(self.theta_new, V.theta_join(int(self.n_acc[w])))

    def episode(self, org, cue_idx, cue, mask, world, reward_fn):
        if self.committed is not None:
            regs = self._regs(org)
            w_pre, _ = L2.TwoSystemV092.address(self, org, cue, mask, regs)
            if w_pre >= 0 and self.committed[w_pre]:
                if not hasattr(self, "iv"):
                    self.iv, self.last_route = {}, {}
                t = self.clock + 1
                if w_pre in self.last_route:
                    dt = t - self.last_route[w_pre]
                    self.iv[w_pre] = dt if w_pre not in self.iv else 0.8 * self.iv[w_pre] + 0.2 * dt
                self.last_route[w_pre] = t
        return V.V010z4.episode(self, org, cue_idx, cue, mask, world, reward_fn)


class V011b(V011a):
    """D56 (dev seed 102): revising c* damaged OTHER stimuli through two identity errors.
    - Cue 0 (0.958 -> 0.333): `_retire_prototypes` removed every prototype with a non-new action matching c* at the GIST
      level (theta* = 0.36), including cue 0's. Unfamiliar, cue 0 fell to the wrong read path.
    - Cue 5 (its register retired): `_retire_stale` retired a committed register with the same OLD action that merely
      CAPTURED c*'s presentation at theta_new.
    Both now decide "same stimulus" at the boundaries already derived elsewhere:
    (a) a prototype is retired only at IDENTITY level: match >= theta_join(n_members) (the L1-law own/other boundary for
        a prototype of n members);
    (b) a committed register is a stale duplicate only if its KEY overlaps the superseding register's key at
        >= theta_merge (the merge-at-commit boundary)."""

    def _retire_prototypes(self, cue, mask, keep_action):
        u = V.L91.unit_obs(cue, mask)
        keep = []
        for i, (p, pa) in enumerate(zip(self.P_sum, self.P_act)):
            s = abs(np.vdot(p / max(np.linalg.norm(p), 1e-12), u))
            keep.append(not (pa != keep_action and s >= V.theta_join(len(self.P_mem[i]))))
        n_before = len(self.P_sum)
        for name in ("P_sum", "P_act", "P_mem", "P_ph", "P_cnt"):
            setattr(self, name, [x for x, k in zip(getattr(self, name), keep) if k])
        self.protos_retired = getattr(self, "protos_retired", 0) + n_before - len(self.P_sum)
        self._absorb()

    def _retire_stale(self, org, cue, mask, w, old_action):
        regs = self._regs(org)
        for v in np.flatnonzero(self.carved):
            v = int(v)
            if (v != w and self.mem_action.get(v) == old_action and self.key_match(org, cue, mask, regs[v]) >= self.theta_new
                    and V._key_overlap(org, regs, w, v) >= self._theta_merge(org, regs, int(self.n_acc[w]), int(self.n_acc[v]))):
                self.carved[v] = False; self.committed[v] = False; self.streak[v] = 0
                self.authority.discard(v); self.auth_action.pop(v, None); self.mem_action.pop(v, None)
                self.retired = getattr(self, "retired", 0) + 1


class V011c(V011b):
    """D58 (seed 110: V011a never revises). The memory is YOUNG: its failure rate is estimated from post-commit trials
    only (eps 1/2, so each failure adds log 2 and k = 7, longer than the 10-episode revision window), and a stale run,
    started by an old misroute and slowly decayed (tau ~ 840 episodes for a rarely routed memory), kept that weak frozen eps.
    (i) Commitment is evidence: the reliability estimate counts the commit_streak rewarded trials that earned the commit
        (eps = (fails + 1)/(trials + commit_streak + 2)); a just-committed memory has eps 1/8, so k = 3.
    (ii) A new run starts when the decayed evidence falls below one failure's worth (log 1/eps), so the frozen eps
         reflects current knowledge."""

    def _run_eps(self, w):
        self._decay_cus(w)
        if not hasattr(self, "eps_run"):
            self.eps_run = {}
        fresh = (self.c_fails.get(w, 0) + 1.0) / (self.c_trials.get(w, 0) + self.commit_streak + 2.0)
        prev = self.eps_run.get(w)
        S = self.cus.get(w, 0.0)
        if prev is None or S == 0.0 or S < np.log(1.0 / self._floor_eps(prev)):
            self.eps_run[w] = fresh
        return self._floor_eps(self.eps_run[w])


# ---- gated engagement (D59d) -------------------------------------------------------------------------------------
import learners_w1 as _LW  # noqa: E402


class GatedMu(np.ndarray):
    """A mu_extra field that also names the hidden units to DISCONNECT for the settle (shunting inhibition)."""
    gate_units = None


def _gated(fn):
    if getattr(fn, "_is_gated", False):
        return fn
    def wrapped(*args, mu_extra=None, **kw):
        gu = getattr(mu_extra, "gate_units", None)
        if gu is None:
            return fn(*args, mu_extra=mu_extra, **kw)
        org = args[1]
        C0 = org.C; C = C0.copy(); C[gu, :] = 0.0; C[:, gu] = 0.0; org.C = C
        try:
            return fn(*args, mu_extra=np.asarray(mu_extra), **kw)
        finally:
            org.C = C0
    wrapped._is_gated = True
    return wrapped


# install once: only settles whose mu_extra carries gate_units are affected (every other class is bit-identical)
V.langevin = _gated(V.langevin)
_LW.langevin = _gated(_LW.langevin)


class V011d(V011c):
    """D59d (seed 109): revising c* changed the answer of an UNTOUCHED memory (cue 1's register 9: same key, same
    couplings) from its own action to c*'s new action. engage() only QUENCHED the other registers (mu -0.2 -> -4.2);
    a quenched oscillator still relays drive linearly, and the heavily rewritten c* register (strong P and L couplings)
    leaked its new answer into the read of a similar cue. The dense-organ read (_gated_settle) already DISCONNECTS
    registers. Engagement now gates the same way: in every engaged settle and write, every other register is
    disconnected (shunting inhibition), not merely damped."""

    def engage(self, org, regs, w):
        q = V.V010z4.engage(self, org, regs, w)
        g = np.asarray(q).view(GatedMu)
        g.gate_units = np.concatenate([np.asarray(u) for m, u in enumerate(regs) if m != w]) if len(regs) > 1 else np.zeros(0, int)
        return g

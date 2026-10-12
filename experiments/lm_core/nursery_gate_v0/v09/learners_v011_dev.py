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

"""Dev learner for v0.12 (record: ../v12/DESIGN.md). Builds on learners_v011_dev.V011d (registered in v0.11)."""
import os, sys
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import learners_v011_dev as V11  # noqa: E402  (installs the v0.11 read/wake gating wrapper)
import learners_2s as _L2S  # noqa: E402


def _gated_writes(fn):
    """Second wrapper, on the two-system learner's settle (the EP WRITE settles): gates only when the mu field carries
    gate_writes=True (v0.11's V011d does not set it, so V011d is unchanged)."""
    if getattr(fn, "_is_gated_writes", False):
        return fn
    def wrapped(*args, mu_extra=None, **kw):
        gu = getattr(mu_extra, "gate_units", None)
        if gu is None or not getattr(mu_extra, "gate_writes", False):
            return fn(*args, mu_extra=mu_extra, **kw)
        org = args[1]
        C0 = org.C; C = C0.copy(); C[gu, :] = 0.0; C[:, gu] = 0.0; org.C = C
        try:
            return fn(*args, mu_extra=np.asarray(mu_extra), **kw)
        finally:
            org.C = C0
    wrapped._is_gated_writes = True
    return wrapped


_L2S.langevin = _gated_writes(_L2S.langevin)


class V012a(V11.V011d):
    """v0.11 Review P2-3: gated engagement did not cover the EP WRITE settles (they run through learners_2s.langevin). Here
    every engaged write settle is gated too: non-engaged registers are disconnected while the EP free/nudged statistics
    of an engaged register's write are measured."""

    def engage(self, org, regs, w):
        g = V11.V011d.engage(self, org, regs, w)
        g.gate_writes = True
        return g


import learners_v010_dev as _V  # noqa: E402
import learners_v092 as _L2  # noqa: E402


class V012b(V012a):
    """D63 (spent seed 61): new B cues 25/26, similar to A cue 3, were routed to cue 3's mature memory (key match
    0.57-0.66, above the own-stimulus floor and typical of its own matches), failed three times in 24 episodes, reopened
    it and superseded it to cue 26's answer: cue 3 lost (1.00 -> 0.17). Single-presentation identity cannot separate
    genuinely similar stimuli; AVERAGES can (key-vs-key: duplicates 0.75-0.88, different similar stimuli 0.59-0.68).
    GROUP-IDENTITY CHECK before any reopen/grant on accumulated evidence: the centroid of the failing presentations of
    the current evidence run must match the centroid of the memory's OWN rewarded presentations at the derived
    same-stimulus boundary: midpoint of the L1-law expectation S(k) S(n) / S(inf)^2 (k failing, n own presentations) and
    the measured different-stimulus tail (the largest overlap between own-centroids of memories with different answers).
    Below it the failures were misroutes of a different stimulus: the memory is protected and the run is cleared."""

    def _centroid_tail(self):
        live = [int(v) for v in np.flatnonzero(self.carved & self.committed) if int(v) in getattr(self, "own_sum", {})
                and int(v) in self.mem_action and self.own_n.get(int(v), 0) >= 2]
        c = {v: self.own_sum[v] / max(np.linalg.norm(self.own_sum[v]), 1e-12) for v in live}
        diff = [abs(np.vdot(c[a], c[b])) for i, a in enumerate(live) for b in live[i + 1:] if self.mem_action[a] != self.mem_action[b]]
        return max(diff) if diff else _V.P95_OTHER

    def _confirm_change(self, w):
        own = getattr(self, "own_sum", {}).get(w)
        n = getattr(self, "own_n", {}).get(w, 0)
        if own is None or n < 2:
            return True                                                 # no own record: cannot test (young memory)
        fail = getattr(self, "run_sum", {}).get(w, 0) + self._cur_u
        k = getattr(self, "run_n", {}).get(w, 0) + 1
        ov = float(abs(np.vdot(fail / max(np.linalg.norm(fail), 1e-12), own / max(np.linalg.norm(own), 1e-12))))
        same = min(1.0, _V.S_law(k) * _V.S_law(n) / (_V._F * _V._R1 ** 2))
        theta = 0.5 * (same + self._centroid_tail())
        self.id_checks = getattr(self, "id_checks", []) + [(int(w), round(ov, 3), round(theta, 3), k, n)]
        if ov >= theta:
            return True
        self.misroute_blocks = getattr(self, "misroute_blocks", 0) + 1
        self.cus[w] = 0.0
        self.run_sum.pop(w, None); self.run_n.pop(w, None)
        return False

    def episode(self, org, cue_idx, cue, mask, world, reward_fn):
        for d in ("own_sum", "own_n", "run_sum", "run_n"):
            if not hasattr(self, d):
                setattr(self, d, {})
        u = _V.L91.unit_obs(cue[0], mask[0]); self._cur_u = u
        w_pre = -1; was_c = False; t = None; cus0 = 0.0
        if self.committed is not None:
            w_pre, _ = _L2.TwoSystemV092.address(self, org, cue, mask, self._regs(org))
            was_c = w_pre >= 0 and bool(self.committed[w_pre])
            t = getattr(self, "mem_action", {}).get(w_pre)
            cus0 = getattr(self, "cus", {}).get(w_pre, 0.0)
        a, r = V012a.episode(self, org, cue_idx, cue, mask, world, reward_fn)
        w = getattr(self, "_last_w", -1)
        if was_c and w == w_pre:
            if r and t is not None and a == t:
                self.own_sum[w] = self.own_sum.get(w, 0) + u; self.own_n[w] = self.own_n.get(w, 0) + 1
            cus1 = self.cus.get(w, 0.0)
            if cus1 == 0.0:
                self.run_sum.pop(w, None); self.run_n.pop(w, None)
            elif cus1 > cus0:
                self.run_sum[w] = self.run_sum.get(w, 0) + u; self.run_n[w] = self.run_n.get(w, 0) + 1
        return a, r

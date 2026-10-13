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


class V012c(V012b):
    """D65 partial: V012b's fixed centroid boundary blocks a GENUINE revision (spent seed 61: new rule 0.0) because with
    k = 2-3 failing presentations the centroid overlap is too noisy. A ONE-SIDED TEST at the gate's alpha instead: the
    failing presentations' mean match to the memory's own centroid must not fall below the own presentations' mean match
    by more than z_alpha * sigma_own / sqrt(k) (sigma_own measured from the memory's own presentations; z_alpha the
    one-sided normal quantile at alpha). Lenient for small k, strict as evidence grows. A failed check DEFERS the reopen
    (evidence keeps accumulating) instead of clearing it; failing presentations older than the memory's evidence time
    constant tau_w leave the window."""
    OWN_KEEP = 32

    def _z(self):
        from statistics import NormalDist
        return NormalDist().inv_cdf(1.0 - self.ALPHA)

    def _confirm_change(self, w):
        own = getattr(self, "own_list", {}).get(w, [])
        if len(own) < 3:
            return True
        c = np.sum(own, axis=0); c = c / max(np.linalg.norm(c), 1e-12)
        m_own = np.array([abs(np.vdot(c, u)) for u in own])
        mu, sd = float(m_own.mean()), float(m_own.std(ddof=1))
        tau = self._tau(w)
        fails = [u for (tt, u) in getattr(self, "run_list", {}).get(w, []) if not np.isfinite(tau) or self.clock - tt <= tau] + [self._cur_u]
        k = len(fails)
        m_f = float(np.mean([abs(np.vdot(c, u)) for u in fails]))
        floor = mu - self._z() * sd / np.sqrt(k)
        self.id_checks = getattr(self, "id_checks", []) + [(int(w), round(m_f, 3), round(floor, 3), k, len(own))]
        if m_f >= floor:
            return True
        self.misroute_defers = getattr(self, "misroute_defers", 0) + 1
        return False                                                   # defer: evidence keeps accumulating

    def episode(self, org, cue_idx, cue, mask, world, reward_fn):
        for d in ("own_list", "run_list"):
            if not hasattr(self, d):
                setattr(self, d, {})
        u = V012b.__dict__  # noqa: F841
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
                self.own_list.setdefault(w, []).append(u); self.own_list[w] = self.own_list[w][-self.OWN_KEEP:]
            cus1 = self.cus.get(w, 0.0)
            if cus1 == 0.0 or not self.committed[w]:
                self.run_list.pop(w, None)
            elif cus1 > cus0:
                self.run_list.setdefault(w, []).append((self.clock, u)); self.run_list[w] = self.run_list[w][-8:]
        return a, r


import learners_v091 as _L91  # noqa: E402


class V012d(V012c):
    """D69 (full budget, dev 101/102): after distractor experience (novel random patterns, random 25% reward), A was
    intact before sleep and lost up to 10% of its gain after the sleeps. Restoring ONLY the prototype/familiarity
    state restored A to 100%; the dense organ's sleep was rejected by its own cold commit. Two defects in the prototype
    table (v0.9.2):
    (i)  FORCED ABSORPTION: once the table is full (N_PROTO_MAX), a rewarded observation that matches no same-action
         prototype at THETA_STAR is still added to the best same-action prototype, at any match (an A prototype too).
    (ii) SINGLE OBSERVATIONS SET FAMILIARITY: every prototype, including one-observation ones, enters P_unit, and
         theta_fam uses the MAX overlap over all different-action pairs. That maximum grows with the number of
         (random) prototypes, so A's cues stop being familiar and lose their register read.
    Fix (the K_MIN rule already used by the evidence gate: no single observation counts):
    (i)  an observation joins a prototype only at match >= THETA_STAR; when the table is full it replaces the oldest
         UNCONFIRMED (one-member) prototype, or is dropped if every prototype is confirmed;
    (ii) only CONFIRMED prototypes (>= K_MIN members) enter familiarity: unconfirmed rows of P_unit are zero and they
         are excluded from theta_fam's statistics. (The rule organ already gives sites with < 2 observations weight 0.)"""

    def _coarse_update(self, cue, mask, a):
        u = _L91.unit_obs(cue, mask); best, bi = -1.0, -1
        for i, (p, pa) in enumerate(zip(self.P_sum, self.P_act)):
            if pa == a:
                s = abs(np.vdot(p / max(np.linalg.norm(p), 1e-12), u))
                if s > best:
                    best, bi = s, i
        ph = np.where(mask, np.exp(1j * cue), 0.0)
        if best >= _L91.THETA_STAR:
            self.P_sum[bi] = self.P_sum[bi] + u; self.P_mem[bi].append(u)
            self.P_ph[bi] = self.P_ph[bi] + ph; self.P_cnt[bi] = self.P_cnt[bi] + mask.astype(int)
            return
        if len(self.P_sum) >= _L91.N_PROTO_MAX:
            single = [i for i, m in enumerate(self.P_mem) if len(m) < self.K_MIN]
            if not single:
                self.proto_dropped = getattr(self, "proto_dropped", 0) + 1
                return
            i = single[0]                                                  # oldest unconfirmed hypothesis
            for L in (self.P_sum, self.P_act, self.P_mem, self.P_ph, self.P_cnt):
                del L[i]
            self.proto_replaced = getattr(self, "proto_replaced", 0) + 1
        self.P_sum.append(u.copy()); self.P_act.append(a); self.P_mem.append([u])
        self.P_ph.append(ph.copy()); self.P_cnt.append(mask.astype(int).copy())

    def _proto_update(self, cue, mask, a):
        self._coarse_update(cue, mask, a)                                # coarse (theta*) table, with (i)
        self._id_update(cue, mask, a)                                    # fine identity table (V010h), unchanged

    def _id_unit(self):
        """V010h's identity table read with (ii): only confirmed identities enter the read and its threshold."""
        if not getattr(self, "I_sum", None):
            return None, np.inf
        P_ = [p / max(np.linalg.norm(p), 1e-12) for p in self.I_sum]
        keep = np.array([len(m) >= self.K_MIN for m in self.I_mem])
        U = np.stack(P_); U[~keep] = 0.0
        idx = [int(i) for i in np.flatnonzero(keep)]
        if len(idx) < 2:
            return U, np.inf
        selfm = np.median([abs(np.vdot(P_[b], u)) for b in idx for u in self.I_mem[b][-64:]])
        X = [abs(np.vdot(P_[a], P_[b])) for i, a in enumerate(idx) for b in idx[i + 1:] if self.I_act[a] != self.I_act[b]]
        return U, (0.5 * (selfm + max(X)) if X else np.inf)

    def _absorb(self):
        P_ = [p / max(np.linalg.norm(p), 1e-12) for p in self.P_sum]
        self.P_unit = None; self.theta_fam = np.inf
        if not P_:
            return
        keep = np.array([len(m) >= self.K_MIN for m in self.P_mem])
        U = np.stack(P_); U[~keep] = 0.0
        self.P_unit = U
        idx = [int(i) for i in np.flatnonzero(keep)]
        if len(idx) >= 2:
            selfm = np.median([abs(np.vdot(P_[b], u)) for b in idx for u in self.P_mem[b][-64:]])
            X = [abs(np.vdot(P_[a], P_[b])) for i, a in enumerate(idx) for b in idx[i + 1:] if self.P_act[a] != self.P_act[b]]
            if X:
                self.theta_fam = 0.5 * (selfm + max(X))


class V012e(V012d):
    """D72 (dev 107, 113): V012c/d blocked GENUINE revisions. The failing window held only the revised cue's own
    presentations, yet their mean match to the own centroid (0.67-0.70) sat ~0.01-0.03 under the floor at every check.
    Cause: IN-SAMPLE bias. Each own presentation is part of the centroid it is scored against (+~1/n: for n = 32 and
    typical overlaps ~0.025), while failing presentations are out-of-sample. Fix: the own statistics (mean, sd) are
    LEAVE-ONE-OUT matches (each own presentation against the centroid of the others), the unbiased comparison."""

    def _confirm_change(self, w):
        own = getattr(self, "own_list", {}).get(w, [])
        if len(own) < 3:
            return True
        O = np.stack(own); tot = O.sum(axis=0)
        loo = []
        for u in O:
            c = tot - u
            loo.append(abs(np.vdot(c / max(np.linalg.norm(c), 1e-12), u)))
        loo = np.array(loo)
        c = tot / max(np.linalg.norm(tot), 1e-12)
        mu, sd = float(loo.mean()), float(loo.std(ddof=1))
        tau = self._tau(w)
        fails = [u for (tt, u) in getattr(self, "run_list", {}).get(w, []) if not np.isfinite(tau) or self.clock - tt <= tau] + [self._cur_u]
        k = len(fails)
        m_f = float(np.mean([abs(np.vdot(c, u)) for u in fails]))
        floor = mu - self._z() * sd / np.sqrt(k)
        self.id_checks = getattr(self, "id_checks", []) + [(int(w), round(m_f, 3), round(floor, 3), k, len(own))]
        if m_f >= floor:
            return True
        self.misroute_defers = getattr(self, "misroute_defers", 0) + 1
        return False

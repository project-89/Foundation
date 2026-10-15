"""Dev learners for v0.14 (record: ../v14/DESIGN.md). Builds on learners_v013_dev.V013d (registered in v0.13,
Decision 1d8dcc19).

PATTERN SEPARATION by a TWO-CLASS identity test with a SPLIT path (D85/D86).
v0.13's similar suite (rho = 0.8) erased an A cue on 5/5 seeds. D85 (probe_d85_identity_power.py) shows why: the
registered one-sided check (failing presentations' mean match to the memory's centroid >= LOO mean - z_a sd / sqrt(k))
accepts a similar NEW stimulus as "the same stimulus, rule changed" with probability 0.32 / 0.23 / 0.12 at k = 2 / 3 / 4
failures (rho = 0.8, n = 32), and it can never conclude "different": it only defers.
- TWO-CLASS TEST (canon: PrototypeCentroidLaw: pairwise statistics carry no in-sample bias). Pool the memory's own
  rewarded presentations O and the failing presentations F; D = (c_OO + c_FF)/2 - c_OF on mean pairwise |<u,v>|. A
  different stimulus is more coherent with itself than with the memory (D > 0); a genuine rule change is not (the pooled
  presentations are exchangeable). The p-value is a permutation p over relabelings (exact under exchangeability:
  P(p <= a) <= a). D85: PROTECT 0.91 / 0.98 at k = 4 / 8 for rho = 0.8, false PROTECT ~0.05 on genuine revisions.
- SPLIT. p <= ALPHA_SPLIT: the failures were a DIFFERENT stimulus. The memory is protected (its evidence run is
  cleared), the failing group's centroid is recorded as a split of the memory, and later presentations that match the
  split centroid better than the memory's own centroid are routed to a FREE register (the new stimulus gets its own
  memory; key argmax separates the two thereafter: single-presentation d' ~ 3-4 at rho = 0.8).
- REVISION needs evidence: p > ALPHA_SPLIT AND k >= K_REV AND the v0.12e one-sided check passes. Below K_REV: defer.
V014a: K_REV = 2 (only adds the split path); V014b: K_REV = 4; V014c: K_REV = 6."""
import os, sys
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import learners_v013_dev as V13  # noqa: E402
import learners_v010_dev as _V  # noqa: E402


def two_class_p(O, F, rng, n_perm=199):
    """Permutation p-value of D = (c_OO + c_FF)/2 - c_OF (mean pairwise |<u,v>|), large D = F is a different stimulus."""
    X = np.concatenate([O, F]); n, k = len(O), len(F)
    P = np.abs(X.conj() @ X.T)
    lab = np.r_[np.zeros(n, bool), np.ones(k, bool)]

    def stat(l):
        a, b = ~l, l
        na, nb = a.sum(), b.sum()
        Paa, Pbb = P[np.ix_(a, a)], P[np.ix_(b, b)]
        caa = (Paa.sum() - np.trace(Paa)) / (na * (na - 1))
        cbb = (Pbb.sum() - np.trace(Pbb)) / (nb * (nb - 1)) if nb > 1 else caa
        return 0.5 * (caa + cbb) - P[np.ix_(a, b)].mean()
    d0 = stat(lab)
    ge = sum(stat(rng.permutation(lab)) >= d0 for _ in range(n_perm))
    return (1 + ge) / (n_perm + 1), float(d0)


class V014a(V13.V013d):
    K_REV = 2
    ALPHA_SPLIT = 0.05

    def _fails(self, w):
        tau = self._tau(w)
        return [u for (tt, u) in getattr(self, "run_list", {}).get(w, []) if not np.isfinite(tau) or self.clock - tt <= tau] + [self._cur_u]

    def _confirm_change(self, w):
        own = getattr(self, "own_list", {}).get(w, [])
        if len(own) < 3:
            return super()._confirm_change(w)
        fails = self._fails(w)
        k = len(fails)
        if k >= 2:
            rng = np.random.default_rng([int(self.clock), int(w), 86])
            p, d = two_class_p(np.stack(own), np.stack(fails), rng)
            self.sep_checks = getattr(self, "sep_checks", []) + [(int(w), k, len(own), round(p, 3), round(d, 4))]
            if p <= self.ALPHA_SPLIT:                                    # a DIFFERENT stimulus: protect + split
                c = np.sum(fails, axis=0); c = c / max(np.linalg.norm(c), 1e-12)
                self.splits = getattr(self, "splits", {}); self.splits.setdefault(int(w), []).append(c)
                self.splits_made = getattr(self, "splits_made", 0) + 1
                self.cus[w] = 0.0
                getattr(self, "run_list", {}).pop(w, None)
                return False
        if k < self.K_REV:                                               # not enough evidence for "same": defer
            self.misroute_defers = getattr(self, "misroute_defers", 0) + 1
            return False
        return super()._confirm_change(w)

    def address(self, org, cue, mask, regs):
        w, fam = super().address(org, cue, mask, regs)
        sp = getattr(self, "splits", {}).get(int(w)) if (fam and w >= 0) else None
        if not sp:
            return w, fam
        own = getattr(self, "own_list", {}).get(int(w), [])
        if not own:
            return w, fam
        u = _V.L91.unit_obs(cue[0], mask[0])
        c = np.sum(own, axis=0); c = c / max(np.linalg.norm(c), 1e-12)
        m_own = abs(np.vdot(c, u))
        ms = [abs(np.vdot(s, u)) for s in sp]
        j = int(np.argmax(ms))
        if ms[j] <= m_own:
            return w, fam
        self.split_reg = getattr(self, "split_reg", {})
        tgt = self.split_reg.get((int(w), j))
        if tgt is not None and self.carved[tgt] and tgt != w:
            self._last_w = tgt
            self.split_routes = getattr(self, "split_routes", 0) + 1
            return int(tgt), True
        free = np.flatnonzero(~self.carved)
        if not free.size:
            return w, fam
        tgt = int(free[0])
        self.split_reg[(int(w), j)] = tgt
        self._last_w = tgt
        self.split_routes = getattr(self, "split_routes", 0) + 1
        return tgt, False


class V014b(V014a):
    K_REV = 4


class V014c(V014a):
    K_REV = 6


# ------------------------------------------------------------------------------------------------------------------
# CAPACITY + MAINTENANCE: complementary-learning consolidation with register RELEASE (D87).
# v09 DESIGN D9 / C1-C4: the dense organ T REPRESENTS 24 cues at ~0.91 (linear LS, stiff clamp), but trained from the
# 128-entry recency archive it reaches ~0.45; 16 registers hold 16 cues; committed registers are never released, so cues
# beyond 16 overflow to an under-trained T (registered v0.13 A24: 0.45-0.72, 7-16 cues near 1.0, the rest ~chance).
# V014r:
# (1) CONSOLIDATED REPLAY: every sleep replays, besides the archive, the exemplars of every CONSOLIDATED memory, one
#     replay bucket per memory (balanced), and the sleep's acceptance (V013a) also validates on them.
# (2) RELEASE: when every register is committed and a NOVEL cue arrives, the least-recently-used committed register
#     whose own exemplars T alone already answers (>= CONSOL_OK of PROT_KEEP) is released: its exemplars and action move
#     to the consolidated set and the register is freed for the new cue. A presentation familiar to a consolidated
#     memory releases nothing (T answers it).
# (3) MAINTENANCE = (1). consol_replay = False disables it: released memories then live in T unprotected, and new
#     learning can overwrite them. This is the R3 control that must fail under capacity pressure.
# ------------------------------------------------------------------------------------------------------------------
from organism_w1 import L as _L, decode as _decode, init_state as _init_state, langevin as _langevin  # noqa: E402


class V014r(V13.V013d):
    CONSOL_OK = 7
    RELEASE_TRIES = 4
    consol_replay = True

    def episode(self, org, cue_idx, cue, mask, world, reward_fn):
        self._codes = world.action_codes
        return super().episode(org, cue_idx, cue, mask, world, reward_fn)

    def _organ_answers(self, org, ex):
        q = np.zeros(org.N); q[org.body.hidden] -= self.quench
        cue = np.stack([e[0] for e in ex]); mask = np.stack([e[1] for e in ex])
        rng = np.random.default_rng([778, len(ex), int(self.clock)])
        w_, _ = _langevin(_init_state(rng, len(ex), org.N), org, rng, org.phys.query_steps, cue, mask, mu_extra=q)
        return _decode(w_[:, _L], self._codes)

    def _consol_match(self, cue, mask):
        cons = getattr(self, "consol", {})
        if not cons:
            return 0.0
        u = _V.L91.unit_obs(cue[0], mask[0])
        best = 0.0
        for d in cons.values():
            c = d.get("centroid")
            if c is not None:
                best = max(best, abs(np.vdot(c, u)))
        return best

    def _release(self, org, regs, v, ex, t):
        self.consol = getattr(self, "consol", {})
        k = len(self.consol)
        U = np.stack([_V.L91.unit_obs(e[0], e[1]) for e in ex]); c = U.sum(axis=0); c = c / max(np.linalg.norm(c), 1e-12)
        self.consol[k] = {"ex": [(e[0].copy(), e[1].copy(), int(e[2])) for e in ex], "action": int(t), "from_reg": int(v),
                          "centroid": c, "clock": int(self.clock)}
        self.carved[v] = False; self.committed[v] = False; self.streak[v] = 0
        if hasattr(self, "n_acc"):
            self.n_acc[v] = 0
        for d in ("mem_action", "own_list", "own_raw", "run_list", "auth_action"):
            dd = getattr(self, d, None)
            if isinstance(dd, dict):
                dd.pop(v, None)
        if isinstance(getattr(self, "cus", None), dict):
            self.cus[v] = 0.0
        if isinstance(getattr(self, "authority", None), set):
            self.authority.discard(v)
        C = org.C.copy()
        C[np.ix_(regs[v], np.arange(16, 32))] = 0.0
        C[np.ix_(np.arange(16, 32), regs[v])] = 0.0
        org.C = C
        self.released = getattr(self, "released", 0) + 1

    def _try_release(self, org, regs):
        cands = sorted((int(v) for v in np.flatnonzero(self.carved & self.committed)), key=lambda v: self.last_use[v])
        for v in cands[: self.RELEASE_TRIES]:
            t = getattr(self, "mem_action", {}).get(v)
            ex = [e for e in getattr(self, "own_raw", {}).get(v, []) if e[2] == t]
            if t is None or len(ex) < self.PROT_KEEP:
                continue
            if int((self._organ_answers(org, ex) == t).sum()) >= self.CONSOL_OK:
                self._release(org, regs, v, ex, t)
                return v
        self.release_refused = getattr(self, "release_refused", 0) + 1
        return None

    def address(self, org, cue, mask, regs):
        """Before the base address would recycle a still-learning (uncommitted) register or overflow, a NOVEL cue takes
        the register of a CONSOLIDATED committed memory (T verified on its exemplars); a cue familiar to a consolidated
        memory takes no register at all (T answers it)."""
        if self.committed is not None and getattr(self, "_codes", None) is not None and not (~self.carved).any():
            carved = np.flatnonzero(self.carved)
            m = max((self.key_match(org, cue, mask, regs[w]) for w in carved), default=0.0)
            if m < self.theta_new:
                if self._consol_match(cue, mask) >= self.theta_new:
                    self.consol_hits = getattr(self, "consol_hits", 0) + 1
                    self._last_match, self._matches, self._last_w = float(m), {}, -1
                    return -1, False
                v = self._try_release(org, regs)
                if v is not None:
                    self._last_match, self._matches, self._last_w = float(m), {}, v
                    return v, False
        return super().address(org, cue, mask, regs)

    def _protected_set(self):
        out = super()._protected_set()
        if self.consol_replay:
            out = out + [e for d in getattr(self, "consol", {}).values() for e in d["ex"]]
        return out

    def sleep(self, org, world):
        cons = getattr(self, "consol", {})
        if not (self.consol_replay and cons):
            return super().sleep(org, world)
        extra = [{"cue": c.copy(), "mask": m.copy(), "action": int(a), "reg": -100 - k}
                 for k, d in cons.items() for (c, m, a) in d["ex"]]
        saved = self.archive
        self.archive = list(saved) + extra
        try:
            return super().sleep(org, world)
        finally:
            self.archive = saved

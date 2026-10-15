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


class V014s(V014r):
    """V014r + the full CLS loop (D88):
    (a) REGISTERS REPLAY THEIR CONTENTS INTO T (v09 DESIGN D9's design consequence; D6/D7: overflow and late memories were
        starved of replay): every sleep replays each committed register's own exemplars (own_raw, PROT_KEEP) in that
        register's bucket, besides the archive and the consolidated set; disabled with consol_replay = False.
    (b) EVICTION GUARD (CyclicLRUThrash.lean: LRU eviction of a cyclic working set larger than the bank gets ZERO hits;
        refusing eviction is optimal): a novel cue may evict an UNCOMMITTED register only if that register is STALE,
        idle for >= 2 x the median observed recurrence interval of carved registers' cues (measured online, floor 8);
        otherwise it takes no register (the slow system answers; rewarded answers are archived).
    Release-after-consolidation (V014r) runs first."""
    STALE_FLOOR = 8

    def _note_recurrence(self, w):
        if w >= 0 and self.last_use is not None and self.last_use[w] > 0:
            self._rec = getattr(self, "_rec", []) + [int(self.clock - self.last_use[w])]
            self._rec = self._rec[-256:]

    def _stale_k(self):
        rec = getattr(self, "_rec", [])
        return max(self.STALE_FLOOR, int(2 * np.median(rec))) if len(rec) >= 8 else 10 ** 9

    def address(self, org, cue, mask, regs):
        if self.committed is not None and getattr(self, "_codes", None) is not None and not (~self.carved).any():
            carved = np.flatnonzero(self.carved)
            ms = [self.key_match(org, cue, mask, regs[w]) for w in carved]
            m = max(ms, default=0.0)
            if m >= self.theta_new:
                self._note_recurrence(int(carved[int(np.argmax(ms))]))
            else:
                if self._consol_match(cue, mask) >= self.theta_new:
                    self.consol_hits = getattr(self, "consol_hits", 0) + 1
                    self._last_match, self._matches, self._last_w = float(m), {}, -1
                    return -1, False
                v = self._try_release(org, regs)
                if v is not None:
                    self._last_match, self._matches, self._last_w = float(m), {}, v
                    return v, False
                unc = np.flatnonzero(~self.committed)
                stale = unc[(self.clock - self.last_use[unc]) >= self._stale_k()] if unc.size else unc
                if not stale.size:                               # refuse eviction: no register for this presentation
                    self.refused_evict = getattr(self, "refused_evict", 0) + 1
                    self._last_match, self._matches, self._last_w = float(m), {}, -1
                    return -1, False
        return V13.V013d.address(self, org, cue, mask, regs)

    def sleep(self, org, world):
        if not self.consol_replay:
            return V13.V013d.sleep(self, org, world) if not getattr(self, "consol", {}) else V014r.sleep(self, org, world)
        extra = []
        if self.committed is not None:
            for w in np.flatnonzero(self.carved & self.committed):
                w = int(w); t = getattr(self, "mem_action", {}).get(w)
                if t is None:
                    continue
                extra += [{"cue": c.copy(), "mask": m.copy(), "action": int(a), "reg": w}
                          for (c, m, a) in getattr(self, "own_raw", {}).get(w, []) if a == t]
        for k, d in getattr(self, "consol", {}).items():
            extra += [{"cue": c.copy(), "mask": m.copy(), "action": int(a), "reg": -100 - k} for (c, m, a) in d["ex"]]
        if not extra:
            return V13.V013d.sleep(self, org, world)
        saved = self.archive
        self.archive = list(saved) + extra
        try:
            return V13.V013d.sleep(self, org, world)
        finally:
            self.archive = saved


class V014d(V014a):
    """SPLIT FIRST, REVISE ON PERSISTENCE (D89). V014a (D86) revised at the first conflict when the two-class test could
    not reject "same" at k = 2-3 failures, and near-copies (realized code overlap 0.82-0.91) were superseded (seeds
    101/102/103: 1/5/3 A cues lost). Overwriting is irreversible; a split is not. So the FIRST evidence-gate reopen of a
    committed memory never revises: it splits (the memory is protected and the failing group's centroid starts a
    provisional memory that later matching presentations are routed to). REVISION needs PERSISTENCE: after a split the
    memory's own stimulus keeps failing (a second evidence run on the SAME register), and the two-class test cannot
    tell the new failures from the memory's own presentations. A second run that IS different (p <= alpha) adds a
    further split."""

    def _confirm_change(self, w):
        own = getattr(self, "own_list", {}).get(w, [])
        if len(own) < 3:
            return V13.V013d._confirm_change(self, w)
        fails = self._fails(w)
        k = len(fails)
        p, d = 1.0, 0.0
        if k >= 2:
            rng = np.random.default_rng([int(self.clock), int(w), 89])
            p, d = two_class_p(np.stack(own), np.stack(fails), rng)
        first = int(w) not in getattr(self, "splits", {})
        self.sep_checks = getattr(self, "sep_checks", []) + [(int(w), k, len(own), round(p, 3), round(d, 4), bool(first))]
        if p <= self.ALPHA_SPLIT or first:
            c = np.sum(fails, axis=0); c = c / max(np.linalg.norm(c), 1e-12)
            self.splits = getattr(self, "splits", {}); self.splits.setdefault(int(w), []).append(c)
            self.splits_made = getattr(self, "splits_made", 0) + 1
            if p > self.ALPHA_SPLIT:
                self.ambiguous_splits = getattr(self, "ambiguous_splits", 0) + 1
            self.cus[w] = 0.0
            getattr(self, "run_list", {}).pop(w, None)
            return False
        self.persistence_revisions = getattr(self, "persistence_revisions", 0) + 1
        return V13.V013d._confirm_change(self, w)


from organism_w1 import project_T as _project_T  # noqa: E402
_IU, _JU = np.triu_indices(16, 1)


class V014t(V014s):
    """V014s + LEAST-SQUARES CONSOLIDATION of the slow store (D90). v09 C1: the triadic organ T REPRESENTS 24 cues at
    ~0.91 (ridge LS over the 120 pairwise sensory products); C2/C4: an LS T implanted into a real organism at the stiff
    clamp (x16, the current body) reaches ~0.91 through the actual settle; EP sleep replay reaches only ~0.5 (D84:
    slow store alone 0.25-0.54 at A24). After each EP sleep, the sleep solves the ridge LS T on every stored memory's
    exemplars (archive + committed + consolidated; the latter two only with maintenance on), scaled to the cap, and
    keeps it iff the slow store's answers on the protected set do not get worse (V013a's acceptance). This is a DIGITAL
    consolidation scaffold (the EP replay's converged target), labelled as such; its intended replacement is EP replay
    run to convergence. Release checks are cached per sleep epoch (T changes only at sleep)."""
    LS_LAMBDA = 1.0

    def _ls_items(self):
        items = [(e["cue"], e["mask"], int(e["action"])) for e in (self.archive or [])]
        if self.consol_replay:
            if self.committed is not None:
                for w in np.flatnonzero(self.carved & self.committed):
                    w = int(w); t = getattr(self, "mem_action", {}).get(w)
                    items += [(c, m, a) for (c, m, a) in getattr(self, "own_raw", {}).get(w, []) if t is not None and a == t]
            for d in getattr(self, "consol", {}).values():
                items += [(c, m, a) for (c, m, a) in d["ex"]]
        return items

    def _ls_T(self, org, items, codes):
        W = np.stack([np.where(m, np.exp(1j * c), 0.0) for (c, m, _a) in items])
        X = W[:, _IU] * W[:, _JU]
        Y = np.exp(1j * codes[np.array([a for (_c, _m, a) in items])])
        T = np.linalg.solve(X.conj().T @ X + self.LS_LAMBDA * np.eye(X.shape[1]), X.conj().T @ Y).T
        T = T * (org.t_cap / max(np.abs(T).max(), 1e-12))
        return _project_T(T, org.t_cap, org.t_scope)

    def sleep(self, org, world):
        r = super().sleep(org, world)
        self._sleep_epoch = getattr(self, "_sleep_epoch", 0) + 1
        if self.frozen or org.T is None:
            return r
        items = self._ls_items()
        if len(items) < 8:
            return r
        codes = world.action_codes
        before = self.slow_accuracy(org, codes)
        T0 = org.T.copy()
        org.T = self._ls_T(org, items, codes)
        after = self.slow_accuracy(org, codes)
        ok = after >= before
        if not ok:
            org.T = T0
        self.ls_log = getattr(self, "ls_log", []) + [(bool(ok), round(float(before), 3), round(float(after), 3), len(items))]
        return r

    def _try_release(self, org, regs):
        ep = getattr(self, "_sleep_epoch", 0)
        cache = getattr(self, "_rel_cache", {})
        cands = sorted((int(v) for v in np.flatnonzero(self.carved & self.committed)), key=lambda v: self.last_use[v])
        tried = 0
        for v in cands:
            if tried >= self.RELEASE_TRIES:
                break
            if cache.get(v) == ep:                                    # already failed this epoch: T has not changed
                continue
            t = getattr(self, "mem_action", {}).get(v)
            ex = [e for e in getattr(self, "own_raw", {}).get(v, []) if e[2] == t]
            if t is None or len(ex) < self.PROT_KEEP:
                continue
            tried += 1
            if int((self._organ_answers(org, ex) == t).sum()) >= self.CONSOL_OK:
                self._release(org, regs, v, ex, t)
                return v
            cache[v] = ep
        self._rel_cache = cache
        self.release_refused = getattr(self, "release_refused", 0) + 1
        return None


class V014e(V014d):
    """V014d + CONTESTED-REGION AUTHORITY (D91). D89 (V014b, seed 101): splits protect the A memory's REGISTER, yet A
    cues still drop (0.29-0.53) with no supersede, as they do in V013d (cues 3, 5: 0.35, 0.23). Familiar cues are
    answered by the dense organ T (v0.9 design: only SUPERSEDING registers have authority, V010b), and T, a linear
    map over pairwise sensory products, interferes between near-copies with different answers once S is consolidated.
    Where the organism has DETECTED a contest (a split: a similar stimulus with a different answer), generalization is
    unreliable, so the separated registers answer their own cues: the split memory and the register the split routes
    to both receive authority (the episodic store overrides the generalizer inside a contested region, as hippocampal
    pattern separation overrides cortical generalization for similar items)."""

    def _confirm_change(self, w):
        n0 = getattr(self, "splits_made", 0)
        out = super()._confirm_change(w)
        if getattr(self, "splits_made", 0) > n0:
            self.authority = getattr(self, "authority", set()) | {int(w)}
        return out

    def address(self, org, cue, mask, regs):
        w, fam = super().address(org, cue, mask, regs)
        sr = getattr(self, "split_reg", {})
        if sr and w >= 0 and int(w) in set(sr.values()):
            self.authority = getattr(self, "authority", set()) | {int(w)}
        return w, fam

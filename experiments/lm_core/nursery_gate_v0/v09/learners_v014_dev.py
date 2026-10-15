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


# ------------------------------------------------------------------------------------------------------------------
# D92: the registered lineage (V012c onward) PEEKS the address at the start of every episode with an explicit
# `TwoSystemV092.address(self, ...)` call (bookkeeping of w_pre). That call runs TwoSystemV09.address in full, including
# its least-recently-used RECYCLE side effect, so a learner-level `address` override never sees a novel presentation
# with every register carved: V014r/V014s's release and eviction guard were inert (D88: recycled 805, released 0,
# refused 0). (TwoSystemV09 is NOT in the candidate chain; the recycle lives in learners_2s.TwoSystemEP.address, which
# TwoSystemV08.address calls.) A transparent wrapper on TwoSystemEP.address consults an instance EVICTION GATE when one
# is set (only V014u sets it); every other class is unchanged. The gate runs identically in the peek and the real call.
# ------------------------------------------------------------------------------------------------------------------
import learners_2s as _L2S_  # noqa: E402   (TwoSystemEP: the recycle lives in its address; V08.address calls it)

if not getattr(_L2S_.TwoSystemEP.address, "_evict_gated", False):
    _orig_ep_address = _L2S_.TwoSystemEP.address

    def _ep_address_gated(self, org, cue, mask, regs):
        if getattr(self, "_evict_gate_on", False):
            r = type(self)._evict_gate(self, org, cue, mask, regs)
            if r is not None:
                return r
        return _orig_ep_address(self, org, cue, mask, regs)
    _ep_address_gated._evict_gated = True
    _L2S_.TwoSystemEP.address = _ep_address_gated


class V014u(V014t):
    """V014t (LS consolidation + committed replay + release) with a WORKING eviction gate (D92): when a presentation is
    NOVEL (no carved, alive register matches at theta_new) and no register is free, then
      (1) familiar to a consolidated memory -> no register (T answers it);
      (2) else release the least-recently-used committed register whose exemplars T answers (>= CONSOL_OK of PROT_KEEP)
          -> the freed register serves the new cue;
      (3) else evict an uncommitted register only if it is STALE (idle >= 2 x the median observed recurrence); otherwise
          no register (CyclicLRUThrash: refusing eviction is optimal for a cyclic working set larger than the bank)."""

    def episode(self, org, cue_idx, cue, mask, world, reward_fn):
        self._evict_gate_on = True
        return super().episode(org, cue_idx, cue, mask, world, reward_fn)

    def address(self, org, cue, mask, regs):
        return V13.V013d.address(self, org, cue, mask, regs)          # the gate lives in TwoSystemEP.address

    def _evict_gate(self, org, cue, mask, regs):
        if self.committed is None or getattr(self, "_codes", None) is None:
            return None
        alive = getattr(self, "alive", None)
        al = np.ones(len(self.carved), bool) if alive is None else alive
        if (~self.carved & al).any():
            return None
        carved = np.flatnonzero(self.carved & al)
        ms = [self.key_match(org, cue, mask, regs[w]) for w in carved]
        m = max(ms, default=0.0)
        if m >= self.theta_new:
            self._note_recurrence(int(carved[int(np.argmax(ms))]))
            return None
        self._last_match, self._matches = float(m), {}
        if self._consol_match(cue, mask) >= self.theta_new:
            self.consol_hits = getattr(self, "consol_hits", 0) + 1
            return -1, False
        v = self._try_release(org, regs)
        if v is not None:
            return v, False
        unc = np.flatnonzero(~self.committed & al)
        stale = unc[(self.clock - self.last_use[unc]) >= self._stale_k()] if unc.size else unc
        if not stale.size:
            self.refused_evict = getattr(self, "refused_evict", 0) + 1
            return -1, False
        return None


class V014v(V014u):
    """V014u + a better-conditioned LS consolidation (D93). D90 (V014t, seed 101): the LS T was accepted at the first
    sleep (protected accuracy 0.78 -> 1.00 on 128 items) and REJECTED at every later sleep (e.g. 0.78 -> 0.63 on 160-192
    items): about 190 noisy masked presentations against 120 complex pair features over-fits. The LS fit now also uses
    every committed register's OWN presentations (own_list: up to 32 unit-normalized rewarded presentations per register,
    labelled with its remembered action), roughly tripling the sample, and the ridge scales with the sample
    (lambda = LS_LAMBDA * n / 128)."""

    def _ls_T(self, org, items, codes):
        W = [np.where(m, np.exp(1j * c), 0.0) for (c, m, _a) in items]
        W = [w / max(np.linalg.norm(w), 1e-12) for w in W]
        acts = [a for (_c, _m, a) in items]
        if self.consol_replay and self.committed is not None:
            for w in np.flatnonzero(self.carved & self.committed):
                w = int(w); t = getattr(self, "mem_action", {}).get(w)
                if t is None:
                    continue
                for u in getattr(self, "own_list", {}).get(w, []):
                    W.append(np.asarray(u)); acts.append(int(t))
        W = np.stack(W)
        X = W[:, _IU] * W[:, _JU]
        Y = np.exp(1j * codes[np.array(acts)])
        lam = self.LS_LAMBDA * max(1.0, len(acts) / 128.0)
        T = np.linalg.solve(X.conj().T @ X + lam * np.eye(X.shape[1]), X.conj().T @ Y).T
        T = T * (org.t_cap / max(np.abs(T).max(), 1e-12))
        self.ls_n = getattr(self, "ls_n", []) + [len(acts)]
        return _project_T(T, org.t_cap, org.t_scope)


class V014f(V014e):
    """V014e + ADAPTIVE SPLITS (D94). D91 (V014e, seed 102): A after S 0.163 (V014b 0.393). After a split the S presentations
    kept routing to A's register: the split centroid was frozen at the k = 3 presentations that made it, so it could
    not out-match A's 32-presentation centroid for near-copies; the next conflict then looked like PERSISTENCE and the
    rule revised A. Two fixes:
    (1) every presentation routed to a split register UPDATES that split's centroid (a running sum), so the split
        memory's key sharpens as fast as A's did;
    (2) a later conflict on a split memory first asks WHICH stimulus the failures resemble: if their mean match to a
        split centroid is at least their mean match to the memory's own centroid, they are more presentations of the
        split stimulus (protect; add them to that split); otherwise the two-class test decides between a NEW split
        (p <= alpha) and a genuine rule change (revision)."""

    def _split_add(self, w, j, vecs):
        self.split_sum = getattr(self, "split_sum", {})
        key = (int(w), int(j))
        tot = self.split_sum.get(key)
        if tot is None:
            tot = np.asarray(self.splits[int(w)][j]).copy() * 0.0
        tot = tot + np.sum(vecs, axis=0)
        self.split_sum[key] = tot
        self.splits[int(w)][j] = tot / max(np.linalg.norm(tot), 1e-12)

    def _confirm_change(self, w):
        own = getattr(self, "own_list", {}).get(w, [])
        sp = getattr(self, "splits", {}).get(int(w))
        if len(own) < 3 or not sp:
            n0 = len(sp) if sp else 0
            out = super()._confirm_change(w)
            sp2 = getattr(self, "splits", {}).get(int(w))
            if sp2 and len(sp2) > n0:                                    # a new split: seed its running sum
                self._split_add(w, len(sp2) - 1, self._fails_cache)
            return out
        fails = self._fails(w)
        c = np.sum(own, axis=0); c = c / max(np.linalg.norm(c), 1e-12)
        m_own = float(np.mean([abs(np.vdot(c, u)) for u in fails]))
        ms = [float(np.mean([abs(np.vdot(s_, u)) for u in fails])) for s_ in sp]
        j = int(np.argmax(ms))
        self.sep_checks = getattr(self, "sep_checks", []) + [(int(w), len(fails), len(own), round(m_own, 3), round(ms[j], 3), "resemble")]
        if ms[j] >= m_own:                                              # more of the split stimulus: protect, sharpen
            self._split_add(w, j, fails)
            self.cus[w] = 0.0
            getattr(self, "run_list", {}).pop(w, None)
            self.split_absorbs = getattr(self, "split_absorbs", 0) + 1
            return False
        n0 = len(sp)
        out = super()._confirm_change(w)
        sp2 = getattr(self, "splits", {}).get(int(w))
        if sp2 and len(sp2) > n0:
            self._split_add(w, len(sp2) - 1, fails)
        return out

    def _fails(self, w):
        f = super()._fails(w)
        self._fails_cache = f
        return f

    def address(self, org, cue, mask, regs):
        n0 = getattr(self, "split_routes", 0)
        w, fam = super().address(org, cue, mask, regs)
        if getattr(self, "split_routes", 0) > n0:                        # this presentation was routed to a split register
            sr = getattr(self, "split_reg", {})
            u = _V.L91.unit_obs(cue[0], mask[0])
            for (w0, j), tgt in sr.items():
                if tgt == w:
                    self._split_add(w0, j, [u])
                    break
        return w, fam


class V014g(V014c):
    """V014c (two-class split + revision only at k >= 6) + CONTESTED-REGION AUTHORITY (D95). D89 (V014c, seed 101): zero
    supersedes, six splits, yet A after S 0.588: with revisions fixed, the remaining loss is the READ path (familiar
    cues are answered by the dense organ T, which mixes near-copies). Inside a contested region (a memory with a split,
    and every register a split routes to) the separated registers answer their own cues (V014e's authority rule)."""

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


class V014w(V014v):
    """V014v + SLOW-PATH ELIMINATION (D97). D93 (V014v, dev 101/103/104): with the working eviction gate, presentations
    refused a register are answered by the body with every register quenched (the slow store T alone), and a rewarded
    answer is the ONLY way such a cue enters the archive, hence the LS consolidation. When T is confidently WRONG for an
    unregistered cue, the same wrong action is produced every time: the cue is never rewarded, never archived, never
    learned (5-6 cues per seed at accuracy < 0.15, refused 1266-2018 presentations, 1-2 registers committed at the end).
    Fix: the slow path keeps NEGATIVE prototypes (failure centroids with the actions that failed there; FIFO NEG_KEEP);
    an unregistered presentation matching one (|<c,u>| >= theta_new, V014r's consolidated-match scale) is answered by the
    body's own mouth scores with those actions excluded (the elimination the register path already uses while revising).
    Under a deterministic rule this finds the rewarded action within |A| - 1 failures; the rewarded presentation is
    archived (as before) and LS consolidation learns it at the next sleep. The excluded set resets when every action has
    failed (a rule change). CONTROLLER bookkeeping (digital exploration policy), labelled as such: the answer itself is
    always the body's readout, and evaluation (respond) is unchanged.
    Also: the noreg decision is made ONCE per episode (the lineage's three address peeks are skipped for refused
    presentations, so refused_evict counts each refusal once; V014u/V014v counted each refusal up to 4 times)."""
    NEG_KEEP = 64

    def episode(self, org, cue_idx, cue, mask, world, reward_fn):
        self._evict_gate_on = True
        self._codes = world.action_codes
        if not self.frozen and self.committed is not None and self.last_use is not None:
            r0 = self._evict_gate(org, cue, mask, self._regs(org))
            if r0 is not None and r0[0] < 0:
                return self._noreg_episode(org, cue_idx, cue, mask, world, reward_fn)
        return super().episode(org, cue_idx, cue, mask, world, reward_fn)

    def _neg_find(self, u):
        best, bi = -1.0, None
        for i, (c, _f) in enumerate(getattr(self, "neg", [])):
            m = abs(np.vdot(c / max(np.linalg.norm(c), 1e-12), u))
            if m > best:
                best, bi = m, i
        return bi if best >= self.theta_new else None

    def _noreg_episode(self, org, cue_idx, cue, mask, world, reward_fn):
        self.clock += 1
        self._last_w = -1
        self._instrument(cue_idx, -1, False, cue, mask)
        codes = world.action_codes; B = self.reps
        cue_b, mask_b = np.repeat(cue, B, axis=0), np.repeat(mask, B, axis=0)
        q = np.zeros(org.N); q[org.body.hidden] -= self.quench
        free, _ = _langevin(_init_state(org.rng, B, org.N), org, org.rng, _V.STEPS, cue_b, mask_b, mu_extra=q)
        u = _V.L91.unit_obs(cue[0], mask[0])
        self.neg = getattr(self, "neg", [])
        i = self._neg_find(u)
        elim = self.neg[i][1] if i is not None else set()
        if elim:
            scores = _V.LV._mouth_scores(free, codes).mean(axis=0)
            for f in elim:
                scores[f] = -np.inf
            a = int(np.argmax(scores))
            self.slow_elims = getattr(self, "slow_elims", 0) + 1
        else:
            a = int(np.bincount(_decode(free[:, _L], codes), minlength=4).argmax())
        r = bool(reward_fn(a))
        if r:
            self._archive(cue, mask, a, -1); self._proto_update(cue[0], mask[0], a)
        elif i is None:
            self.neg.append([u.copy(), {a}])
            self.neg = self.neg[-self.NEG_KEEP:]
        else:
            c, f = self.neg[i]
            f = {a} if len(f | {a}) >= len(codes) else (f | {a})
            self.neg[i] = [c + u, f]
        self.log.append((int(cue_idx), a, int(r), -1, int(self.committed.sum())))
        return a, r


class V014x(V014w, V014g):
    """COMPOSITE (D98): V014w's complementary-learning loop (committed-register replay into T, LS consolidation with
    acceptance, consolidate-then-release, working eviction gate, slow-path elimination) + V014g's pattern separation
    (two-class split test, revision only at k >= K_REV = 6, contested-region authority). D89/D95: with revisions nearly
    fixed (V014c: 0-1 supersedes per seed), A cues still drop through the READ path because T, trained mostly on S's
    recent exemplars, answers A's near-copies with S's answers; committed-register replay and LS consolidation train T
    on A's and S's exemplars INTERLEAVED (the CLS remedy), and authority covers what T still mixes.
    Composition: address = V014g's split routing over the gated base address (the gate lives in TwoSystemEP.address);
    a released register also drops its splits and split routes (they described the released memory)."""

    def address(self, org, cue, mask, regs):
        return V014g.address(self, org, cue, mask, regs)

    def _release(self, org, regs, v, ex, t):
        super()._release(org, regs, v, ex, t)
        getattr(self, "splits", {}).pop(int(v), None)
        sr = getattr(self, "split_reg", {})
        for key in [k for k, tgt in sr.items() if k[0] == int(v) or tgt == int(v)]:
            sr.pop(key, None)


class V014y(V014u, V014g):
    """COMPOSITE on the better capacity base (D99): V014u (LS consolidation with V013a acceptance, committed replay,
    consolidate-then-release, working eviction gate; A24 0.743 vs V014v's 0.565, whose always-accepted LS starved
    registers) + V014g's pattern separation (two-class split, K_REV = 6, contested-region authority). Same composition
    as V014x: address = V014g's split routing over the gated base address; a released register drops its splits."""

    def address(self, org, cue, mask, regs):
        return V014g.address(self, org, cue, mask, regs)

    def _release(self, org, regs, v, ex, t):
        super()._release(org, regs, v, ex, t)
        getattr(self, "splits", {}).pop(int(v), None)
        sr = getattr(self, "split_reg", {})
        for key in [k for k, tgt in sr.items() if k[0] == int(v) or tgt == int(v)]:
            sr.pop(key, None)


from learners_2s import organ_off as _organ_off  # noqa: E402


class _EncodeKeys:
    """ENCODING-MODE KEYS (D101). D96 traces (seed 104): V014v's lost cues were presented as NOVEL again and again
    (cue 4: 60 'novel, T proposes' presentations at reward 0.017; cue 18: 40 at 0.0; V014u: 0-19 per cue). A novel
    presentation's register key is carved (crm_key) from the settle in which the slow organ T PROPOSED the answer; a
    confident T exerts back-action on the sensory phases (v09 C4: ReciprocalBackAction), so the carved key encodes T's
    completion, not the stimulus: the cue never matches its own register (key_match < theta_new), stays novel, and T
    proposes the same wrong answer forever. Encoding must be stimulus-driven: when this episode's settle had the slow
    organ engaged, the key is carved from a second settle with the organ OFF (the answer is still T's proposal).
    Hippocampal analogy: acetylcholine-gated encoding suppresses recurrent (cortical) feedback while new patterns are
    stored (Hasselmo); here the gate is the organ switch the learner already has."""

    def episode(self, org, cue_idx, cue, mask, world, reward_fn):
        self._enc = (cue, mask, int(getattr(self, "proposed", 0) or 0))
        try:
            return super().episode(org, cue_idx, cue, mask, world, reward_fn)
        finally:
            self._enc = None

    def crm_key(self, org, free, units, m):
        enc = getattr(self, "_enc", None)
        if enc is not None and int(getattr(self, "proposed", 0) or 0) > enc[2] and org.T is not None:
            cue, mask, _ = enc
            B = self.reps
            cue_b, mask_b = np.repeat(cue, B, axis=0), np.repeat(mask, B, axis=0)
            with _organ_off(org):
                free, _ = _langevin(_init_state(org.rng, B, org.N), org, org.rng, _V.STEPS, cue_b, mask_b,
                                    mu_extra=self.engage(org, self._regs(org), m))
            self.encode_resettles = getattr(self, "encode_resettles", 0) + 1
            self._enc = (cue, mask, int(getattr(self, "proposed", 0) or 0))      # once per proposal
        return super().crm_key(org, free, units, m)


class V014z(_EncodeKeys, V014y):
    """V014y (V014u CLS loop + V014g pattern separation) + encoding-mode keys (D101)."""


class V014z2(_EncodeKeys, V014x):
    """V014x (V014w CLS loop with always-accepted LS + slow-path elimination + V014g) + encoding-mode keys (D101)."""


class V014uk(_EncodeKeys, V014u):
    """V014u + encoding-mode keys only (one-factor control for D101)."""


class V014h(V014y):
    """V014y with an ALPHA-SPENT identity decision (D102). V014g/V014y run the two-class permutation test at EVERY failure
    k >= 2 of an evidence run and split on p <= 0.05; each look is valid at alpha (PermutationTest.perm_pvalue_le_alpha)
    but the FAMILY of looks is not: on genuine rule changes 9.6-16.9 % of runs were split falsely (D102), the run
    restarted, and the Gate's 10-episode R5 budget ran out (dev seed 102: no flip in 10). Here the looks share one
    budget (union bound, PermutationTest.perm_family_le_sum): k < K_REV split only on p <= ALPHA_EARLY = 0.002; at
    k >= K_REV one look at ALPHA_LATE = 0.05 - 3 * 0.002 = 0.044 decides SPLIT (p <= ALPHA_LATE) or REVISE (p > ALPHA_LATE).
    The registered one-sided V012e check is no longer applied at revision: its guarantee does not transfer (the
    correspondence suite measures 2.4-15 % false blocks against its 1 % design alpha) and the two-class test replaces it.
    D102 (W1 presentations, 384 runs per rule): genuine revision by episode 8: 0.896 -> 0.974; any false split 0.096 ->
    0.026; near-copy revised at the first decision 0.026 -> 0.039."""
    K_REV = 6
    ALPHA_EARLY = 0.002
    ALPHA_LATE = 0.05 - 3 * 0.002

    def _confirm_change(self, w):
        own = getattr(self, "own_list", {}).get(w, [])
        if len(own) < 3:
            return True
        fails = self._fails(w)
        k = len(fails)
        late = k >= self.K_REV
        a = self.ALPHA_LATE if late else self.ALPHA_EARLY
        rng = np.random.default_rng([int(self.clock), int(w), 102])
        p, d = two_class_p(np.stack(own), np.stack(fails), rng)
        self.sep_checks = getattr(self, "sep_checks", []) + [(int(w), k, len(own), round(p, 3), round(d, 4), bool(late))]
        if p <= a:                                                      # a different stimulus: protect + split
            c = np.sum(fails, axis=0); c = c / max(np.linalg.norm(c), 1e-12)
            self.splits = getattr(self, "splits", {}); self.splits.setdefault(int(w), []).append(c)
            self.splits_made = getattr(self, "splits_made", 0) + 1
            self.cus[w] = 0.0
            getattr(self, "run_list", {}).pop(w, None)
            self.authority = getattr(self, "authority", set()) | {int(w)}     # V014g's contested-region authority
            return False
        if not late:                                                    # not enough evidence for "same": defer
            self.misroute_defers = getattr(self, "misroute_defers", 0) + 1
            return False
        return True                                                     # same stimulus, rule changed: revise


class V014hk(_EncodeKeys, V014h):
    """V014h + encoding-mode keys (D101)."""


class V014i(V014h):
    """V014h + NO RELEASE OF CONTESTED MEMORIES (D104). V014y (V014u's CLS loop + V014g's separation) kept only 0.42 of A
    under similar cues on dev seed 101 (V014g alone: 0.71) with ZERO supersedes: the loss is the read path. Splits take
    registers, the bank fills, and the eviction gate RELEASES consolidated A memories into the slow store T, which cannot
    separate near-copies with different answers (the classic interference case of complementary learning systems:
    McClelland, McNaughton & O'Reilly 1995). A memory in a CONTESTED region (it has a split, it is a split's register,
    or it holds authority because it superseded or separated) is never released: it stays pattern-separated in the
    fast system. The same rule keeps a REVISED memory out of T, which still holds the old answer (no resurrection)."""

    def _contested(self):
        return (set(int(v) for v in getattr(self, "authority", set()))
                | set(int(w) for w in getattr(self, "splits", {}))
                | set(int(t) for t in getattr(self, "split_reg", {}).values()))

    def _try_release(self, org, regs):
        ep = getattr(self, "_sleep_epoch", 0)
        cache = getattr(self, "_rel_cache", {})
        contested = self._contested()
        cands = sorted((int(v) for v in np.flatnonzero(self.carved & self.committed) if int(v) not in contested),
                       key=lambda v: self.last_use[v])
        tried = 0
        for v in cands:
            if tried >= self.RELEASE_TRIES:
                break
            if cache.get(v) == ep:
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
        self.contested_kept = getattr(self, "contested_kept", 0) + int(bool(contested))
        return None


class V014ik(_EncodeKeys, V014i):
    """V014i + encoding-mode keys (D101)."""


class V014j(V014i):
    """V014i + CONFLICT-DETECTED CONTEST (D105). D104 input: V014y lost ALL six A cues under similar cues on dev seed 104
    (kept -0.05) with only 2 splits: the read path answers a familiar cue from the best-matching COMMITTED register
    (V010z FAMILIAR_READ), so once an A memory is RELEASED into T its cue is read by the S near-copy's register (key
    match 0.80 > theta_new 0.5: the Gram-law misroute the correspondence suite measured) and gets S's answer. V014i only
    shields memories that already have a split. Here a committed memory is also CONTESTED when another committed memory's
    stimulus centroid overlaps its own (|<c_v, c_w>| >= theta_new on unit presentations) with a DIFFERENT remembered
    action: a near-copy with a conflicting answer exists, so T cannot hold both and neither may be released."""

    def _contested(self):
        out = V014i._contested(self)
        own = getattr(self, "own_list", {}) or {}
        act = getattr(self, "mem_action", {}) or {}
        cents = {}
        for v in np.flatnonzero(self.carved & self.committed):
            v = int(v); L_ = own.get(v)
            if L_ and act.get(v) is not None:
                c = np.sum(L_, axis=0); n = np.linalg.norm(c)
                if n > 1e-12:
                    cents[v] = c / n
        ks = list(cents)
        for i, v in enumerate(ks):
            for w in ks[i + 1:]:
                if act[v] != act[w] and abs(np.vdot(cents[v], cents[w])) >= self.theta_new:
                    out.add(v); out.add(w)
        return out


class V014jk(_EncodeKeys, V014j):
    """V014j + encoding-mode keys (D101)."""


class V014n(V014j):
    """STALE-FIRST GATE + RECONSOLIDATION (D106). The D106 read-path probe (similar14, seed 104) located the V014y loss:
    A full 0.194, registers alone 0.101, slow store alone 0.421; the 7 committed registers at the end ALL hold S cues;
    7 releases, 7 consolidated memories, 66 consolidated-familiar presentations. V014g on the same seed: A 0.881 from its
    registers (0.882), 0 releases. The eviction gate RELEASED the A memories into T while their near-copies were still
    arriving (bank full of still-learning S registers), and T cannot keep near-copies apart. The same channel defeats R5
    when the revised cue's memory was released: its presentations go to T, T answers the old rule, and T changes only at
    sleep, so no revision can happen inside the 10-episode budget.
    Two rules:
    (1) STALE FIRST. When no register is free, a stale still-learning (uncommitted) register is evicted before any
        committed memory is released; release (moving a memory into T) is the last resort before refusal.
    (2) RECONSOLIDATION. A presentation answered by T because it is familiar to a CONSOLIDATED memory carries that
        memory's index; if T's answer fails K_RECON times without a success in between, the memory is revoked (removed
        from the consolidated set, so it is no longer replayed with the old answer) and the stimulus competes for a
        register again (prediction error re-engages the fast system). T-path answers exclude actions that already
        failed for that stimulus (V014w's slow-path elimination)."""
    K_RECON = 2
    NEG_KEEP = 64

    def _consol_best(self, cue, mask):
        cons = getattr(self, "consol", {}) or {}
        if not cons:
            return 0.0, None
        u = _V.L91.unit_obs(cue[0], mask[0])
        best, bk = 0.0, None
        for k, d in cons.items():
            c = d.get("centroid")
            if c is not None:
                m = abs(np.vdot(c, u))
                if m > best:
                    best, bk = m, k
        return best, bk

    def _evict_gate(self, org, cue, mask, regs):
        self._gate_reason, self._gate_cons = None, None
        if self.committed is None or getattr(self, "_codes", None) is None:
            return None
        alive = getattr(self, "alive", None)
        al = np.ones(len(self.carved), bool) if alive is None else alive
        if (~self.carved & al).any():
            return None
        carved = np.flatnonzero(self.carved & al)
        ms = [self.key_match(org, cue, mask, regs[w]) for w in carved]
        m = max(ms, default=0.0)
        if m >= self.theta_new:
            self._note_recurrence(int(carved[int(np.argmax(ms))]))
            return None
        self._last_match, self._matches = float(m), {}
        cm, ck = self._consol_best(cue, mask)
        if cm >= self.theta_new:
            self.consol_hits = getattr(self, "consol_hits", 0) + 1
            self._gate_reason, self._gate_cons = "consol", ck
            return -1, False
        unc = np.flatnonzero(~self.committed & al)
        stale = unc[(self.clock - self.last_use[unc]) >= self._stale_k()] if unc.size else unc
        if stale.size:
            return None                                   # the base address recycles the least-recently-used one
        v = self._try_release(org, regs)
        if v is not None:
            return v, False
        self.refused_evict = getattr(self, "refused_evict", 0) + 1
        self._gate_reason = "refused"
        return -1, False

    def episode(self, org, cue_idx, cue, mask, world, reward_fn):
        self._evict_gate_on = True
        self._codes = world.action_codes
        if not self.frozen and self.committed is not None and self.last_use is not None:
            r0 = self._evict_gate(org, cue, mask, self._regs(org))
            if r0 is not None and r0[0] < 0:
                return self._noreg_episode(org, cue_idx, cue, mask, world, reward_fn)
        return super().episode(org, cue_idx, cue, mask, world, reward_fn)

    def _neg_find(self, u):
        best, bi = -1.0, None
        for i, (c, _f) in enumerate(getattr(self, "neg", [])):
            m = abs(np.vdot(c / max(np.linalg.norm(c), 1e-12), u))
            if m > best:
                best, bi = m, i
        return bi if best >= self.theta_new else None

    def _noreg_episode(self, org, cue_idx, cue, mask, world, reward_fn):
        reason, ck = getattr(self, "_gate_reason", None), getattr(self, "_gate_cons", None)
        self.clock += 1
        self._last_w = -1
        self._instrument(cue_idx, -1, False, cue, mask)
        codes = world.action_codes; B = self.reps
        cue_b, mask_b = np.repeat(cue, B, axis=0), np.repeat(mask, B, axis=0)
        q = np.zeros(org.N); q[org.body.hidden] -= self.quench
        free, _ = _langevin(_init_state(org.rng, B, org.N), org, org.rng, _V.STEPS, cue_b, mask_b, mu_extra=q)
        u = _V.L91.unit_obs(cue[0], mask[0])
        self.neg = getattr(self, "neg", [])
        i = self._neg_find(u)
        elim = self.neg[i][1] if i is not None else set()
        if elim:
            scores = _V.LV._mouth_scores(free, codes).mean(axis=0)
            for f in elim:
                scores[f] = -np.inf
            a = int(np.argmax(scores))
        else:
            a = int(np.bincount(_decode(free[:, _L], codes), minlength=4).argmax())
        r = bool(reward_fn(a))
        cons = getattr(self, "consol", {}) or {}
        if r:
            self._archive(cue, mask, a, -1); self._proto_update(cue[0], mask[0], a)
            if reason == "consol" and ck in cons:
                cons[ck]["fails"] = 0
        else:
            if i is None:
                self.neg.append([u.copy(), {a}]); self.neg = self.neg[-self.NEG_KEEP:]
            else:
                c, f = self.neg[i]
                f = {a} if len(f | {a}) >= len(codes) else (f | {a})
                self.neg[i] = [c + u, f]
            if reason == "consol" and ck in cons:
                cons[ck]["fails"] = int(cons[ck].get("fails", 0)) + 1
                if cons[ck]["fails"] >= self.K_RECON:            # prediction error: revoke, re-engage the fast system
                    del cons[ck]
                    self.reconsolidated = getattr(self, "reconsolidated", 0) + 1
        self.log.append((int(cue_idx), a, int(r), -1, int(self.committed.sum())))
        return a, r


class V014nk(_EncodeKeys, V014n):
    """V014n + encoding-mode keys (D101)."""


class V014o(V014n):
    """V014n + RECONSOLIDATION INTO A REVISING REGISTER (D109). D107 (decision trace, V014hk bandit seed 104): 5
    releases in a 12-cue suite, the revised cue's memory among them; its 10 revision presentations were answered by T
    (old rule), so no CUSUM opened (0 reopens, no identity checks) and no revision happened. V014n revokes such a memory
    after K_RECON failures, but a fresh register needs commit_streak = 6 consecutive successes before the read path
    uses it, which does not fit the 10-episode budget. Here the register that next takes a revoked stimulus starts in
    REVISING mode (V010's supersede path): the actions that already failed for that stimulus are excluded, and its
    first success commits it with authority (exactly what a genuine revision of a committed memory gets)."""

    def _noreg_episode(self, org, cue_idx, cue, mask, world, reward_fn):
        n0 = getattr(self, "reconsolidated", 0)
        reason, ck = getattr(self, "_gate_reason", None), getattr(self, "_gate_cons", None)
        cons_before = dict(getattr(self, "consol", {}) or {})
        a, r = super()._noreg_episode(org, cue_idx, cue, mask, world, reward_fn)
        if getattr(self, "reconsolidated", 0) > n0 and ck in cons_before:
            u = _V.L91.unit_obs(cue[0], mask[0])
            i = self._neg_find(u)
            failed = set(self.neg[i][1]) if i is not None else {int(a)}
            c = cons_before[ck].get("centroid")
            self.revoked = getattr(self, "revoked", []) + [(c if c is not None else u, failed | {int(a)})]
        return a, r

    def _instrument(self, cue_idx, w, familiar, cue, mask):
        rv = getattr(self, "revoked", None)
        if rv and w is not None and w >= 0 and not familiar:
            u = _V.L91.unit_obs(cue[0], mask[0])
            for j, (c, failed) in enumerate(rv):
                if abs(np.vdot(c, u)) >= self.theta_new:
                    if not hasattr(self, "revising"):
                        self.revising = {}
                    self.revising[int(w)] = set(int(f) for f in failed)
                    rv.pop(j)
                    self.recon_registers = getattr(self, "recon_registers", 0) + 1
                    break
        return super()._instrument(cue_idx, w, familiar, cue, mask)


class V014ok(_EncodeKeys, V014o):
    """V014o + encoding-mode keys (D101)."""


class V014p(V014o):
    """RELEASE-FIRST GATE WITH NEAR-COPY CONTEST + EVIDENCE-GATED RECONSOLIDATION (D110). D108: V014nk's stale-first gate
    and K_RECON = 2 cost capacity (A24 101 / 104: 0.522 / 0.596 vs 0.756 / 0.699 for V014z; 671 recycles; 7 releases
    left 1 consolidated memory): slow-store answers on consolidated cues are only 0.6-0.9 correct, so two failures in a
    row revoke memories that never changed (thrash). The two suites want opposite things from release: 24 distinct
    cues need it, near-copies must not trigger it. The discriminating event is a NEAR-COPY ARRIVAL: a NOVEL
    presentation (no register key matches at theta_new) whose stimulus overlaps a committed memory's centroid at
    >= theta_new (unit-presentation scale). So:
    (1) the gate is V014u's (release before stale eviction), but a committed memory that has seen a near-copy arrival
        (or has a split, authority, or a committed conflicting near-copy: V014i/V014j) is never released;
    (2) a consolidated memory is revoked only on EVIDENCE of a changed rule, with the same reset-CUSUM arithmetic as the
        register gate (EvidenceGatedRevision.opens_iff_run): a run of k failures since its last success, with
        eps_hat^k <= ALPHA_RECON, eps_hat = (T-path failures + 1) / (T-path answers + 2). A well-held memory revokes
        after about 2 failures; a poorly held one practically never by chance;
    (3) a revoked stimulus re-enters a register in revising mode (V014o)."""
    ALPHA_RECON = 0.01

    NEAR_THETA = 0.55

    def _near_seen_update(self, cue, mask):
        """Record, per committed memory, the clock of the latest NEAR-COPY ARRIVAL (a novel presentation whose stimulus
        overlaps the memory's centroid at >= NEAR_THETA). The contest is RECENT, not permanent: chance overlaps among
        24 distinct cues (about 1 % of presentations at this threshold) would otherwise mark every memory over a run."""
        own = getattr(self, "own_list", {}) or {}
        u = _V.L91.unit_obs(cue[0], mask[0])
        ns = getattr(self, "near_seen", {})
        if not isinstance(ns, dict):
            ns = {}
        for v in np.flatnonzero(self.carved & self.committed):
            v = int(v); L_ = own.get(v)
            if not L_:
                continue
            c = np.sum(L_, axis=0); n = np.linalg.norm(c)
            if n > 1e-12 and abs(np.vdot(c / n, u)) >= self.NEAR_THETA:
                ns[v] = int(self.clock)
        self.near_seen = ns

    def _contested(self):
        ns = getattr(self, "near_seen", {}) or {}
        win = 2 * self._stale_k() if len(getattr(self, "_rec", [])) >= 8 else 10 ** 9
        recent = {int(v) for v, t in ns.items() if self.clock - t <= win}
        return V014j._contested(self) | recent

    def _evict_gate(self, org, cue, mask, regs):
        self._gate_reason, self._gate_cons = None, None
        if self.committed is None or getattr(self, "_codes", None) is None:
            return None
        alive = getattr(self, "alive", None)
        al = np.ones(len(self.carved), bool) if alive is None else alive
        carved = np.flatnonzero(self.carved & al)
        ms = [self.key_match(org, cue, mask, regs[w]) for w in carved]
        m = max(ms, default=0.0)
        if m >= self.theta_new:
            self._note_recurrence(int(carved[int(np.argmax(ms))]))
            return None
        self._near_seen_update(cue, mask)                    # a novel presentation: record near-copy arrivals
        if (~self.carved & al).any():
            return None
        self._last_match, self._matches = float(m), {}
        cm, ck = self._consol_best(cue, mask)
        if cm >= self.theta_new:
            self.consol_hits = getattr(self, "consol_hits", 0) + 1
            self._gate_reason, self._gate_cons = "consol", ck
            return -1, False
        v = self._try_release(org, regs)                     # release first (capacity throughput), contested excluded
        if v is not None:
            return v, False
        unc = np.flatnonzero(~self.committed & al)
        stale = unc[(self.clock - self.last_use[unc]) >= self._stale_k()] if unc.size else unc
        if stale.size:
            return None
        self.refused_evict = getattr(self, "refused_evict", 0) + 1
        self._gate_reason = "refused"
        return -1, False

    def _noreg_episode(self, org, cue_idx, cue, mask, world, reward_fn):
        reason, ck = getattr(self, "_gate_reason", None), getattr(self, "_gate_cons", None)
        cons = getattr(self, "consol", {}) or {}
        if reason == "consol" and ck in cons:
            d = cons[ck]
            d.setdefault("t_n", 0); d.setdefault("t_f", 0); d.setdefault("run", 0)
            saved_k = self.K_RECON
            eps = (d["t_f"] + 1.0) / (d["t_n"] + 2.0)
            k_need = int(np.ceil(np.log(1.0 / self.ALPHA_RECON) / np.log(1.0 / min(max(eps, 1e-6), 0.999))))
            self.K_RECON = max(2, k_need)                    # V014n revokes when 'fails' reaches K_RECON
            d["fails"] = d["run"]
            try:
                a, r = super()._noreg_episode(org, cue_idx, cue, mask, world, reward_fn)
            finally:
                self.K_RECON = saved_k
            if ck in cons:                                   # not revoked: update the T-path record
                d["t_n"] += 1
                if r:
                    d["run"] = 0
                else:
                    d["t_f"] += 1; d["run"] += 1
            return a, r
        return super()._noreg_episode(org, cue_idx, cue, mask, world, reward_fn)


class V014pk(_EncodeKeys, V014p):
    """V014p + encoding-mode keys (D101)."""


class V014q(V014p):
    """STALE-FIRST GATE + EVIDENCE-GATED RECONSOLIDATION (D111). D110: V014pk's release-first gate with a near-copy
    contest reproduced V014jk exactly on similar14 seeds 101/102 (kept 0.52 / 0.34): a rho = 0.8 near-copy MATCHES the A
    memory's register key (0.80 > theta_new), so it is never a novel presentation and the near-copy arrival is never
    recorded. V014nk's stale-first gate kept 0.68 / 0.50, but its capacity fell (A24 0.52-0.65) because K_RECON = 2
    revoked consolidated memories that never changed (0-3 consolidated at the end vs 11-15 for V014u). This class takes
    V014n's gate (stale still-learning registers are evicted before any committed memory is released) with V014p's
    evidence-gated revocation (eps_hat^k <= 0.01) and V014o's revising re-entry."""

    def _evict_gate(self, org, cue, mask, regs):
        return V014n._evict_gate(self, org, cue, mask, regs)


class V014qk(_EncodeKeys, V014q):
    """V014q + encoding-mode keys (D101)."""


class V014q2(V014q):
    """V014q with IDENTITY-TESTED RECONSOLIDATION (D112). D110 capacity: V014pk kept 1 / 4 consolidated memories on seeds
    101 / 104 (A24 0.655 / 0.711): eps_hat^k <= 0.01 still revoked unchanged memories, because T-path answers are noisy
    (T answers a consolidated cue correctly only 0.6-0.9 of the time) and a failure of a DIFFERENT action than the
    memory's says nothing about the memory. W1's reward is deterministic (reward iff action == rule[cue]), so:
      - EVIDENCE about a consolidated memory is a T-path failure in which T gave the memory's own remembered action t;
        a success with t clears the evidence run; an answer other than t is neither;
      - a run of such failures means either the rule changed or the presentations are a different stimulus (a
        near-copy). The same alpha-spent two-class decision as for registers (V014h: looks at k = 3, 4, 5 at 0.002,
        at k = 6 at 0.044; PermutationTest.organism_split_schedule_le) compares the failing presentations with the
        memory's consolidated exemplars:
          p <= alpha  -> a near-copy: the memory is KEPT; the near-copy's centroid is recorded, and presentations closer
                         to it than to the memory are no longer consolidated-familiar (they go to the registers);
          p > alpha at k = 6 -> the rule changed: the memory is revoked and its stimulus re-enters a register in revising
                         mode with the failed actions excluded (V014o)."""

    def _consol_best(self, cue, mask):
        m, k = V014n._consol_best(self, cue, mask)
        if k is None or m < self.theta_new:
            return m, k
        u = _V.L91.unit_obs(cue[0], mask[0])
        for c in self.consol[k].get("nc", []):
            if abs(np.vdot(c, u)) > m:
                return 0.0, None
        return m, k

    def _cons_decide(self, d, rng):
        own = np.stack([_V.L91.unit_obs(e[0], e[1]) for e in d["ex"]])
        F = np.stack(d["fail_u"]); k = len(F)
        if k < 3:
            return None
        late = k >= self.K_REV
        p, _ = two_class_p(own, F, rng)
        self.cons_checks = getattr(self, "cons_checks", []) + [(k, round(p, 3), bool(late))]
        if p <= (self.ALPHA_LATE if late else self.ALPHA_EARLY):
            return "near"
        return "changed" if late else None

    def _noreg_episode(self, org, cue_idx, cue, mask, world, reward_fn):
        reason, ck = getattr(self, "_gate_reason", None), getattr(self, "_gate_cons", None)
        cons = getattr(self, "consol", {}) or {}
        self.clock += 1
        self._last_w = -1
        self._instrument(cue_idx, -1, False, cue, mask)
        codes = world.action_codes; B = self.reps
        cue_b, mask_b = np.repeat(cue, B, axis=0), np.repeat(mask, B, axis=0)
        q = np.zeros(org.N); q[org.body.hidden] -= self.quench
        free, _ = _langevin(_init_state(org.rng, B, org.N), org, org.rng, _V.STEPS, cue_b, mask_b, mu_extra=q)
        u = _V.L91.unit_obs(cue[0], mask[0])
        self.neg = getattr(self, "neg", [])
        i = self._neg_find(u)
        elim = self.neg[i][1] if i is not None else set()
        if elim:
            scores = _V.LV._mouth_scores(free, codes).mean(axis=0)
            for f in elim:
                scores[f] = -np.inf
            a = int(np.argmax(scores))
        else:
            a = int(np.bincount(_decode(free[:, _L], codes), minlength=4).argmax())
        r = bool(reward_fn(a))
        if r:
            self._archive(cue, mask, a, -1); self._proto_update(cue[0], mask[0], a)
        else:
            if i is None:
                self.neg.append([u.copy(), {a}]); self.neg = self.neg[-self.NEG_KEEP:]
            else:
                c, f = self.neg[i]
                f = {a} if len(f | {a}) >= len(codes) else (f | {a})
                self.neg[i] = [c + u, f]
        if reason == "consol" and ck in cons:
            d = cons[ck]; t = int(d["action"])
            d.setdefault("fail_u", [])
            if a == t and r:
                d["fail_u"] = []
            elif a == t and not r:
                d["fail_u"].append(u.copy())
                verdict = self._cons_decide(d, np.random.default_rng([int(self.clock), int(ck), 112]))
                if verdict == "near":
                    c = np.sum(d["fail_u"], axis=0); c = c / max(np.linalg.norm(c), 1e-12)
                    d.setdefault("nc", []).append(c); d["fail_u"] = []
                    self.cons_near = getattr(self, "cons_near", 0) + 1
                elif verdict == "changed":
                    failed = {t} | (set(self.neg[i][1]) if i is not None and i < len(self.neg) else set())
                    self.revoked = getattr(self, "revoked", []) + [(d["centroid"], failed)]
                    del cons[ck]
                    self.reconsolidated = getattr(self, "reconsolidated", 0) + 1
        self.log.append((int(cue_idx), a, int(r), -1, int(self.committed.sum())))
        return a, r


class V014q2k(_EncodeKeys, V014q2):
    """V014q2 + encoding-mode keys (D101)."""


class V014q3(V014q2):
    """V014q2 + DECISIVE SUCCESS EVIDENCE + NEAREST-MEMORY READ ACROSS STORES (D113).
    (1) Evidence. With slow-path elimination, after the memory's action t fails once T no longer offers t for that
        stimulus, so V014q2's run of t-failures stalls at k = 1 (V014pk R5 seed 104: no flip, 5 releases, 0 reopens).
        W1's reward is deterministic, so a SUCCESS with an action a != t is equally decisive evidence that the
        presentation's answer is not t; it joins the evidence run. Failures of other actions stay uninformative.
    (2) Read. D106: once A is consolidated, the read path answers A's cue from the near-copy S's register (its key
        matches A's cue at 0.80 > theta_new) and never consults the consolidated memory. Recall now competes by
        similarity across both stores on the same scale (unit presentations): a cue whose overlap with a consolidated
        memory's centroid exceeds its overlap with every committed register's own-presentation centroid by more than
        READ_MARGIN is answered by the slow store alone (hidden units quenched, the same settle as the training T path).
        READ_MARGIN = 0.05 is hand-set (centroid sampling noise at n >= 8 presentations); its derivation is owed."""
    READ_MARGIN = 0.05

    def _noreg_episode(self, org, cue_idx, cue, mask, world, reward_fn):
        reason, ck = getattr(self, "_gate_reason", None), getattr(self, "_gate_cons", None)
        cons = getattr(self, "consol", {}) or {}
        d = cons.get(ck) if reason == "consol" else None
        a, r = super()._noreg_episode(org, cue_idx, cue, mask, world, reward_fn)
        if d is not None and ck in cons and r and a != int(d["action"]):
            u = _V.L91.unit_obs(cue[0], mask[0])
            d.setdefault("fail_u", []).append(u.copy())
            verdict = self._cons_decide(d, np.random.default_rng([int(self.clock), int(ck), 113]))
            if verdict == "near":
                c = np.sum(d["fail_u"], axis=0); c = c / max(np.linalg.norm(c), 1e-12)
                d.setdefault("nc", []).append(c); d["fail_u"] = []
                self.cons_near = getattr(self, "cons_near", 0) + 1
            elif verdict == "changed":
                self.revoked = getattr(self, "revoked", []) + [(d["centroid"], {int(d["action"])})]
                del cons[ck]
                self.reconsolidated = getattr(self, "reconsolidated", 0) + 1
        return a, r

    def respond(self, org, cue_idx, cue, mask, world, reps=1, rng=None):
        base = super().respond(org, cue_idx, cue, mask, world, reps=reps, rng=rng)
        cons = getattr(self, "consol", {}) or {}
        if not cons or self.committed is None:
            return base
        rng = org.rng if rng is None else rng
        C, M = np.repeat(np.atleast_2d(cue), reps, 0), np.repeat(np.atleast_2d(mask), reps, 0)
        own = getattr(self, "own_list", {}) or {}
        rc = []
        for w in np.flatnonzero(self.carved & self.committed):
            L_ = own.get(int(w))
            if L_:
                c = np.sum(L_, axis=0); n = np.linalg.norm(c)
                if n > 1e-12:
                    rc.append(c / n)
        codes = world.action_codes; B = self.reps
        q = np.zeros(org.N); q[org.body.hidden] -= self.quench
        for i in range(C.shape[0]):
            m_c, k = self._consol_best(C[i:i + 1], M[i:i + 1])
            if k is None or m_c < self.theta_new:
                continue
            u = _V.L91.unit_obs(C[i], M[i])
            m_r = max((abs(np.vdot(c, u)) for c in rc), default=0.0)
            if m_c > m_r + self.READ_MARGIN:
                fin, _ = _langevin(_init_state(rng, B, org.N), org, rng, org.phys.query_steps, np.repeat(C[i:i + 1], B, 0),
                                   np.repeat(M[i:i + 1], B, 0), mu_extra=q)
                base[i] = int(_V.LV._mouth_scores(fin, codes).mean(0).argmax())
                self.cons_reads = getattr(self, "cons_reads", 0) + 1
        return base


class V014q3k(_EncodeKeys, V014q3):
    """V014q3 + encoding-mode keys (D101)."""

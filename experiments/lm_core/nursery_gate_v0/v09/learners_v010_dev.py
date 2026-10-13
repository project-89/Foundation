"""Dev learner for the next leg (v0.10): R5 SUPERSEDE revision + R6 guarded re-addressing hop, on v0.9.2.
R5 (canon: parent REVISION_2026-07-22 'supersede'; SH05 mismatch-gated writes):
  - a committed register that FAILS on a strongly matching cue reopens (as v0.8) and is marked REVISING with the failed
    action; while revising, the organism takes the best-scoring action NOT yet failed for it (elimination);
  - the FIRST reward while revising commits the new action at once (authority), writes the register toward it, and
    RETIRES the stale evidence: the register's archive entries with other actions and the cue's prototype(s) with the
    old action (so sleep cannot resurrect the old rule).
READ: a familiar cue whose best-matching register is COMMITTED (match >= theta_protect) is answered by that register
  (the fast system, organ off); an UNFAMILIAR cue may HOP: settle on it with its best register engaged, take the output
  pattern p, and if p is familiar as a cue, answer with the read of p (R6); otherwise the v0.9.2 read."""
import os, sys
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import learners_v091 as L91  # noqa: E402
import learners_v092 as L2  # noqa: E402
import learners_v08 as LV  # noqa: E402
from learners_2s import organ_off  # noqa: E402
from learners_w1 import STEPS  # noqa: E402
from organism_w1 import L, decode, init_state, langevin  # noqa: E402


class V010(L2.TwoSystemV092):
    hop_enabled = True
    supersede_enabled = True
    fam_register_read = True

    # ------------------------------------------------------------------ wake
    def episode(self, org, cue_idx, cue, mask, world, reward_fn):
        if not hasattr(self, "revising"):
            self.revising = {}
        regs = self._regs(org)
        if self.last_use is None:
            self.last_use = np.zeros(len(regs), dtype=int)
        self.clock += 1
        codes = world.action_codes
        B = self.reps
        cue_b, mask_b = np.repeat(cue, B, axis=0), np.repeat(mask, B, axis=0)
        if self.frozen:
            a = int(np.bincount(self.respond(org, cue_idx, cue_b, mask_b, world, rng=org.rng), minlength=4).argmax())
            r = bool(reward_fn(a)); self.log.append((int(cue_idx), a, int(r), -3, 0))
            return a, r
        w, familiar = self.address(org, cue, mask, regs)
        self._instrument(cue_idx, w, familiar, cue, mask)
        if w < 0:
            q = np.zeros(org.N); q[org.body.hidden] -= self.quench
            free, _ = langevin(init_state(org.rng, B, org.N), org, org.rng, STEPS, cue_b, mask_b, mu_extra=q)
            a = int(np.bincount(decode(free[:, L], codes), minlength=4).argmax())
            r = bool(reward_fn(a))
            if r:
                self._archive(cue, mask, a, -1); self._proto_update(cue[0], mask[0], a)
            self.log.append((int(cue_idx), a, int(r), -1, int(self.committed.sum())))
            return a, r
        self.last_use[w] = self.clock
        mu_extra = self.engage(org, regs, w)
        if familiar or not self.arbitrate or org.T is None:
            ctx = organ_off(org) if (familiar and self.arbitrate) else __import__("contextlib").nullcontext()
            with ctx:
                free, _ = langevin(init_state(org.rng, B, org.N), org, org.rng, STEPS, cue_b, mask_b, mu_extra=mu_extra)
        else:
            free, _ = langevin(init_state(org.rng, B, org.N), org, org.rng, STEPS, cue_b, mask_b, mu_extra=mu_extra)
            th = np.angle(free[:, L])
            conf = float(np.abs(np.mean(np.exp(1j * (th[:, None, :] - codes[None, :, :])), axis=2)).max(axis=1).mean())
            if conf < self.tau_conf:
                with organ_off(org):
                    free, _ = langevin(init_state(org.rng, B, org.N), org, org.rng, STEPS, cue_b, mask_b, mu_extra=mu_extra)
                self.explored += 1
            else:
                self.proposed += 1
        scores = LV._mouth_scores(free, codes).mean(axis=0)
        if self.supersede_enabled and w in self.revising:               # elimination: never retry a failed action
            for f in self.revising[w]:
                scores[f] = -np.inf
            a = int(np.argmax(scores))
        elif self._eliminated(w):                                       # hook (default: none)
            for f in self._eliminated(w):
                scores[f] = -np.inf
            a = int(np.argmax(scores))
        else:
            a = int(np.bincount(decode(free[:, L], codes), minlength=4).argmax())
        r = bool(reward_fn(a))
        if r and self.use_proto:
            self._proto_write(w, cue, mask, init=False)
        was_committed = bool(self.committed[w])
        if not was_committed:
            self.crm_key(org, free, regs[w], w)
            self.carved[w] = True
        if r:
            if self.supersede_enabled and w in self.revising:           # SUPERSEDE: authority on the first success
                old = self.revising.pop(w)
                self.archive = [e for e in self.archive if not (e["reg"] == w and e["action"] != a)]
                self._archive(cue, mask, a, w)
                self.committed[w] = True; self.streak[w] = self.commit_streak
                with organ_off(org):
                    self.write(org, free, regs[w], cue_b, mask_b, codes[a], +1.0, mu_extra)
                self._retire_prototypes(cue[0], mask[0], keep_action=a)
                self.superseded = getattr(self, "superseded", 0) + 1
            elif not was_committed:
                self._archive(cue, mask, a, w)
                self.streak[w] += 1
                if self.streak[w] >= self.commit_streak:
                    self.committed[w] = True
                else:
                    with organ_off(org):
                        self.write(org, free, regs[w], cue_b, mask_b, codes[a], +1.0, mu_extra)
            self._proto_update(cue[0], mask[0], a)
        else:
            decision = self._reopen_decision(org, w, a, cue, mask, was_committed, codes)
            if was_committed and decision == "protect":
                self.protected_failures += 1
                self.log.append((int(cue_idx), a, int(r), 2, int(self.committed.sum())))
                return a, r
            if was_committed and decision == "reinforce":
                self.log.append((int(cue_idx), a, int(r), 4, int(self.committed.sum())))
                return a, r
            if was_committed:
                self.archive = [e for e in self.archive
                                if not (e["reg"] == w and self._cue_cos(e["cue"], e["mask"], cue[0], mask[0]) >= self.theta_new)]
                if self.supersede_enabled:
                    self.revising[w] = {a}
            elif self.supersede_enabled and w in self.revising:
                self.revising[w].add(a)
            self.committed[w] = False
            self.streak[w] = 0
            self.depress(org, regs[w], free)
        self.log.append((int(cue_idx), a, int(r), 0 if familiar else 1, int(self.committed.sum())))
        return a, r

    def _eliminated(self, w):
        """Actions excluded for register w outside revision (default: none -> the v0.8 majority decode)."""
        return None

    def _reopen_decision(self, org, w, a, cue, mask, was_committed, codes):
        """Default (v0.8): an ambiguous failure (match < theta_protect) is protected, otherwise the register reopens."""
        return "protect" if self._last_match < self.theta_protect else "reopen"

    def _retire_prototypes(self, cue, mask, keep_action):
        u = L91.unit_obs(cue, mask)
        keep = []
        for i, (p, pa) in enumerate(zip(self.P_sum, self.P_act)):
            s = abs(np.vdot(p / max(np.linalg.norm(p), 1e-12), u))
            keep.append(not (pa != keep_action and s >= L91.THETA_STAR))
        for name in ("P_sum", "P_act", "P_mem", "P_ph", "P_cnt"):
            setattr(self, name, [x for x, k in zip(getattr(self, name), keep) if k])
        self._absorb()

    # ------------------------------------------------------------------ read
    def respond(self, org, cue_idx, cue, mask, world, reps=1, rng=None):
        base_read = lambda c, m: L2.TwoSystemV092.respond(self, org, cue_idx, c, m, world, reps=1, rng=rng)
        rng = org.rng if rng is None else rng
        C, M = np.atleast_2d(cue), np.atleast_2d(mask)
        C = np.repeat(C, reps, axis=0); M = np.repeat(M, reps, axis=0)
        if self.committed is None or self.P_unit is None:
            return base_read(C, M)
        regs = self._regs(org); carved = np.flatnonzero(self.carved); codes = world.action_codes
        out = []
        for i in range(C.shape[0]):
            c1, m1 = C[i:i + 1], M[i:i + 1]
            cue_fam = float(np.abs(self.P_unit.conj() @ L91.unit_obs(c1[0], m1[0])).max()) >= self.theta_fam
            km = np.array([self.key_match(org, c1, m1, regs[w]) for w in carved]) if carved.size else np.zeros(0)
            w = int(carved[int(km.argmax())]) if carved.size else -1
            ans = None
            if self.fam_register_read and cue_fam and w >= 0 and self.committed[w] and km.max() >= self.theta_protect:
                with organ_off(org):
                    fin, _ = langevin(init_state(rng, 1, org.N), org, rng, org.phys.query_steps, c1, m1, mu_extra=self.engage(org, regs, w))
                ans = int(LV._mouth_scores(fin, codes).argmax(1)[0])
            elif self.hop_enabled and not cue_fam and w >= 0:
                with organ_off(org):
                    fin, _ = langevin(init_state(rng, 4, org.N), org, rng, org.phys.query_steps, np.repeat(c1, 4, 0), np.repeat(m1, 4, 0), mu_extra=self.engage(org, regs, w))
                p = np.angle(np.exp(1j * np.angle(fin[:, L])).mean(0))
                if float(np.abs(self.P_unit.conj() @ L91.unit_obs(p, np.ones(16, bool))).max()) >= self.theta_fam:
                    ans = int(base_read(p[None], np.ones((1, 16), bool))[0])
                    self.hops = getattr(self, "hops", 0) + 1
            if ans is None:
                ans = int(base_read(c1, m1)[0])
            out.append(ans)
        return np.array(out)


class V010b(V010):
    """D35 fixes. (1) WRITE-UNTIL-VERIFIED supersede (canon budget: flip time ~ prior strength / per-write progress;
    SH05 bounded writes): on the first success while revising, repeat the register write toward the new action until the
    register's own settle on the cue decodes it (at most SUPERSEDE_BUDGET writes). (2) AUTHORITY read: only registers
    that SUPERSEDED answer their cue (a higher-authority entry outranks the slow store); every other cue keeps the v0.9.2
    read (+ guarded hop)."""
    SUPERSEDE_BUDGET = 8

    def _register_says(self, org, cue_b, mask_b, regs, w, codes):
        with organ_off(org):
            fin, _ = langevin(init_state(org.rng, cue_b.shape[0], org.N), org, org.rng, org.phys.query_steps, cue_b, mask_b,
                              mu_extra=self.engage(org, regs, w))
        return int(np.bincount(LV._mouth_scores(fin, codes).argmax(1), minlength=4).argmax())

    def episode(self, org, cue_idx, cue, mask, world, reward_fn):
        before = getattr(self, "superseded", 0)
        a, r = V010.episode(self, org, cue_idx, cue, mask, world, reward_fn)
        if getattr(self, "superseded", 0) > before:                    # a supersede happened in this episode
            regs = self._regs(org); codes = world.action_codes
            w = self._last_w
            B = self.reps; cue_b, mask_b = np.repeat(cue, B, 0), np.repeat(mask, B, 0)
            n = 0
            self._sup_target = a
            while n < self.SUPERSEDE_BUDGET and self._register_says(org, cue_b, mask_b, regs, w, codes) != a:
                with organ_off(org):
                    free, _ = langevin(init_state(org.rng, B, org.N), org, org.rng, STEPS, cue_b, mask_b, mu_extra=self.engage(org, regs, w))
                    self.write(org, free, regs[w], cue_b, mask_b, codes[a], +1.0, self.engage(org, regs, w))
                n += 1
            self.authority = getattr(self, "authority", set()) | {w}
            self.supersede_writes = getattr(self, "supersede_writes", []) + [n]
        return a, r

    def address(self, org, cue, mask, regs):
        w, fam = V010.address(self, org, cue, mask, regs)
        self._last_w = w
        return w, fam

    def respond(self, org, cue_idx, cue, mask, world, reps=1, rng=None):
        saved = self.fam_register_read
        self.fam_register_read = False
        try:
            base = V010.respond(self, org, cue_idx, cue, mask, world, reps=reps, rng=rng)
        finally:
            self.fam_register_read = saved
        auth = getattr(self, "authority", set())
        if not auth or self.committed is None:
            return base
        rng = org.rng if rng is None else rng
        C, M = np.repeat(np.atleast_2d(cue), reps, 0), np.repeat(np.atleast_2d(mask), reps, 0)
        regs = self._regs(org); carved = np.flatnonzero(self.carved); codes = world.action_codes
        for i in range(C.shape[0]):
            km = np.array([self.key_match(org, C[i:i + 1], M[i:i + 1], regs[w]) for w in carved])
            w = int(carved[int(km.argmax())])
            if w in auth and self.committed[w] and km.max() >= self.theta_protect:
                with organ_off(org):
                    fin, _ = langevin(init_state(rng, 1, org.N), org, rng, org.phys.query_steps, C[i:i + 1], M[i:i + 1], mu_extra=self.engage(org, regs, w))
                base[i] = int(LV._mouth_scores(fin, codes).argmax(1)[0])
        return base


class V010c(V010b):
    """D35c fixes (traces of seeds 102/104).
    (3) RECALL ERROR vs RULE CHANGE for a superseding (authority) register with remembered action t: a failure with
        a != t is a RECALL error -> reinforce t (verified writes, no reopen); a failure with a == t is a genuine rule change
        -> reopen as before (and the authority lapses until the next supersede).
    (4) EVIDENCE ACCUMULATION at the reconsolidation gate: one ambiguous failure (match < theta_protect) is ignored as in
        v0.8, but TWO CONSECUTIVE ambiguous failures on the same register are treated as a real failure (reopen)."""
    CONFIRM = 2

    def episode(self, org, cue_idx, cue, mask, world, reward_fn):
        if not hasattr(self, "auth_action"):
            self.auth_action, self.amb_fail = {}, {}
        regs = self._regs(org)
        w_pre, fam_pre = L2.TwoSystemV092.address(self, org, cue, mask, regs)   # peek (address is deterministic)
        committed_pre = bool(self.committed[w_pre]) if w_pre >= 0 else False
        match_pre = self._last_match
        theta_saved = self.theta_protect
        if w_pre >= 0 and committed_pre and match_pre < self.theta_protect and self.amb_fail.get(w_pre, 0) + 1 >= self.CONFIRM:
            self.theta_protect = -1.0                                   # confirmed: let this failure reopen
        auth_t = self.auth_action.get(w_pre) if (w_pre >= 0 and w_pre in getattr(self, "authority", set()) and committed_pre) else None
        n_sup = getattr(self, "superseded", 0)
        try:
            if auth_t is not None:
                a, r = self._authority_episode(org, cue_idx, cue, mask, world, reward_fn, w_pre, auth_t)
            else:
                a, r = V010b.episode(self, org, cue_idx, cue, mask, world, reward_fn)
        finally:
            self.theta_protect = theta_saved
        if w_pre >= 0:
            amb = (not r) and committed_pre and match_pre < theta_saved
            self.amb_fail[w_pre] = self.amb_fail.get(w_pre, 0) + 1 if amb else 0
        if getattr(self, "superseded", 0) > n_sup:
            self.auth_action[self._last_w] = a
        return a, r

    def _authority_episode(self, org, cue_idx, cue, mask, world, reward_fn, w, t):
        regs = self._regs(org); codes = world.action_codes; B = self.reps
        cue_b, mask_b = np.repeat(cue, B, 0), np.repeat(mask, B, 0)
        self.clock += 1; self.last_use[w] = self.clock
        mu = self.engage(org, regs, w)
        with organ_off(org):
            free, _ = langevin(init_state(org.rng, B, org.N), org, org.rng, STEPS, cue_b, mask_b, mu_extra=mu)
        a = int(np.bincount(decode(free[:, L], codes), minlength=4).argmax())
        r = bool(reward_fn(a))
        if r:
            self._proto_update(cue[0], mask[0], a)
        elif a != t:                                                    # recall error: reinforce the remembered action
            n = 0
            self._sup_target = t
            while n < self.SUPERSEDE_BUDGET and self._register_says(org, cue_b, mask_b, regs, w, codes) != t:
                with organ_off(org):
                    f2, _ = langevin(init_state(org.rng, B, org.N), org, org.rng, STEPS, cue_b, mask_b, mu_extra=mu)
                    self.write(org, f2, regs[w], cue_b, mask_b, codes[t], +1.0, mu)
                n += 1
            self.recall_fixes = getattr(self, "recall_fixes", 0) + 1
        else:                                                           # the remembered action itself failed: rule change
            self.archive = [e for e in self.archive if not (e["reg"] == w and e["action"] == t)]
            self.committed[w] = False; self.streak[w] = 0; self.revising[w] = {a}
            self.authority.discard(w); self.auth_action.pop(w, None)
            self.depress(org, regs[w], free)
        self._last_w = w
        self.log.append((int(cue_idx), a, int(r), 3, int(self.committed.sum())))
        return a, r


class V010d(V010c):
    """D35d fixes.
    (5) AUTHORITY read at the ADDRESSING threshold theta_new (whatever wake would route to the superseding register is
        read from it), not theta_protect.
    (6) RETIRE DUPLICATES at supersede: other carved registers whose key matches the cue >= theta_protect (the same
        stimulus) are released (uncarved, uncommitted), so a stale duplicate cannot answer.
    (7) SAME-STIMULUS confirmation: two ambiguous failures on a register confirm a reopen only if the two failing
        presentations match each other at >= theta_new (the same stimulus failing twice), not two different misroutes."""

    def episode(self, org, cue_idx, cue, mask, world, reward_fn):
        if not hasattr(self, "amb_last"):
            self.amb_last = {}
        regs = self._regs(org)
        w_pre, _ = L2.TwoSystemV092.address(self, org, cue, mask, regs)
        if w_pre >= 0 and w_pre in self.amb_last:                       # same-stimulus check for the pending confirmation
            pc, pm = self.amb_last[w_pre]
            if self._cue_cos(pc, pm, cue[0], mask[0]) < self.theta_new:
                self.amb_fail[w_pre] = 0
        n_sup = getattr(self, "superseded", 0)
        a, r = V010c.episode(self, org, cue_idx, cue, mask, world, reward_fn)
        if w_pre >= 0:
            if self.amb_fail.get(w_pre, 0) > 0:
                self.amb_last[w_pre] = (cue[0].copy(), mask[0].copy())
            else:
                self.amb_last.pop(w_pre, None)
        if getattr(self, "superseded", 0) > n_sup:                     # retire duplicates of this stimulus
            w = self._last_w
            for v in np.flatnonzero(self.carved):
                if v != w and self.key_match(org, cue, mask, regs[v]) >= self.theta_protect:
                    self.carved[v] = False; self.committed[v] = False; self.streak[v] = 0
                    self.authority.discard(int(v)); self.auth_action.pop(int(v), None)
                    self.retired = getattr(self, "retired", 0) + 1
        return a, r

    def respond(self, org, cue_idx, cue, mask, world, reps=1, rng=None):
        saved = self.theta_protect
        self.theta_protect = self.theta_new                             # authority read at the addressing threshold
        try:
            base = V010b.respond(self, org, cue_idx, cue, mask, world, reps=reps, rng=rng)
        finally:
            self.theta_protect = saved
        return base


class V010e(V010d):
    """D35e fixes.
    (8) STIMULUS-IDENTITY gate (replaces the failure-count confirmation): an ambiguous failure on a committed register
        reopens it iff the failing presentation's best prototype (noise-averaged stimulus memory, match >= theta_fam) is
        the register's OWN stimulus (the prototype that best matches the register's archived presentations): a genuine
        rule change of that stimulus; a different or unknown stimulus is a misroute and leaves the memory intact.
    (9) ROBUST supersede: write until the register decodes the new action on BOTH the current presentation and the
        stimulus prototype (circular-mean pattern over observed sites)."""
    CONFIRM = 10 ** 9                                                   # disable count confirmation (replaced by (8))

    def _proto_of(self, cue, mask):
        if self.P_unit is None or not len(self.P_sum):
            return None
        s = np.abs(self.P_unit.conj() @ L91.unit_obs(cue, mask))
        i = int(s.argmax())
        return i if s[i] >= self.theta_fam else None

    def _coarse_proto_of(self, cue, mask):
        if self.P_unit is None or not len(self.P_sum):
            return None
        s = np.abs(self.P_unit.conj() @ L91.unit_obs(cue, mask))
        i = int(s.argmax())
        return i if s[i] >= self.theta_fam else None

    def _register_stimulus(self, w):
        ents = [e for e in self.archive if e["reg"] == w]
        if not ents or self.P_unit is None:
            return None
        votes = [self._proto_of(e["cue"], e["mask"]) for e in ents]
        votes = [v for v in votes if v is not None]
        return int(np.bincount(votes).argmax()) if votes else None

    def episode(self, org, cue_idx, cue, mask, world, reward_fn):
        regs = self._regs(org)
        w_pre, _ = L2.TwoSystemV092.address(self, org, cue, mask, regs)
        theta_saved = self.theta_protect
        if w_pre >= 0 and self.committed is not None and self.committed[w_pre] and self._last_match < theta_saved:
            pid, rid = self._proto_of(cue[0], mask[0]), self._register_stimulus(w_pre)
            if pid is not None and pid == rid:
                self.theta_protect = -1.0                               # own stimulus failing: let it reopen
                self.identity_reopens = getattr(self, "identity_reopens", 0) + 1
        try:
            return V010d.episode(self, org, cue_idx, cue, mask, world, reward_fn)
        finally:
            self.theta_protect = theta_saved

    def _register_says(self, org, cue_b, mask_b, regs, w, codes):
        a1 = V010d._register_says(self, org, cue_b, mask_b, regs, w, codes)
        pid = self._coarse_proto_of(cue_b[0], mask_b[0])                # verification uses the COARSE pattern table
        if pid is None:
            return a1
        ph, cnt = self.P_ph[pid], self.P_cnt[pid]
        seen = cnt > 0
        pc = np.repeat(np.angle(ph)[None], cue_b.shape[0], 0); pm = np.repeat(seen[None], cue_b.shape[0], 0)
        a2 = V010d._register_says(self, org, pc, pm, regs, w, codes)
        target = getattr(self, "_sup_target", None)
        return a1 if (target is None or a1 != target) else a2          # verified only when both decode the target


class V010f(V010e):
    """(10) Register stimulus identity from its KEY (the permanent physical record of its stimulus; the cue up to a global
    phase, to which prototype matching is invariant), falling back from archive entries that age out of the 128-entry
    archive. The register's stimulus = the prototype best matching the key pattern conj(K) (>= theta_fam)."""

    def _register_stimulus(self, w):
        if self.P_unit is None or not len(self.P_sum) or self._org_ref is None:
            return None
        org = self._org_ref
        K = org.C[np.ix_(self._regs(org)[w], np.arange(16))]
        u = np.conj(K[0]) / max(np.linalg.norm(K[0]), 1e-12)
        s = np.abs(self.P_unit.conj() @ u)
        i = int(s.argmax())
        return i if s[i] >= self.theta_fam else V010e._register_stimulus(self, w)

    def episode(self, org, cue_idx, cue, mask, world, reward_fn):
        self._org_ref = org
        return V010e.episode(self, org, cue_idx, cue, mask, world, reward_fn)


from scipy_free_bessel import iv_ratio as _ivr  # noqa: E402
_F, _R1, _D = L91.F_OBS, _ivr(1, L91.KAPPA_WORLD), L91.D_SITES
P95_OTHER = float(np.sqrt(np.log(20.0) / _D))                         # L1 law: other-cue match tail (Rayleigh, sigma^2 = 1/2d)


def theta_join(n):
    """L1-law size-aware prototype join threshold: midpoint of the other-cue tail and the expected self-match S(n) of a
    prototype with n members (S(n) = f R0^2 / sqrt(1/n + (1 - 1/n) f R0^2))."""
    n = max(int(n), 1)
    S = _F * _R1 ** 2 / np.sqrt(1.0 / n + (1.0 - 1.0 / n) * _F * _R1 ** 2)
    return 0.5 * (P95_OTHER + S)


class V010g(V010f):
    """(11) SIZE-AWARE prototype joining (theta_join(n), L1 law) instead of the fixed theta* = 0.36, which merges distinct
    same-action stimuli in worlds of random cues (D35h: 24 bandit cues -> 7 prototypes; identity fails)."""

    def _proto_update(self, cue, mask, a):
        u = L91.unit_obs(cue, mask); best, bi = -1.0, -1
        for i, (p, pa) in enumerate(zip(self.P_sum, self.P_act)):
            if pa == a:
                s = abs(np.vdot(p / max(np.linalg.norm(p), 1e-12), u)) - theta_join(len(self.P_mem[i]))
                if s > best:
                    best, bi = s, i
        ph = np.where(mask, np.exp(1j * cue), 0.0)
        if (bi < 0 or best < 0) and len(self.P_sum) < L91.N_PROTO_MAX:
            self.P_sum.append(u.copy()); self.P_act.append(a); self.P_mem.append([u])
            self.P_ph.append(ph.copy()); self.P_cnt.append(mask.astype(int).copy())
        elif bi >= 0:
            self.P_sum[bi] = self.P_sum[bi] + u; self.P_mem[bi].append(u)
            self.P_ph[bi] = self.P_ph[bi] + ph; self.P_cnt[bi] = self.P_cnt[bi] + mask.astype(int)


class V010h(V010f):
    """(12) TWO GRANULARITIES (D35i: size-aware joining helps revision but breaks the rule organ): the coarse theta*
    prototypes keep feeding the rule organ and familiarity (as v0.9.2); a SEPARATE fine IDENTITY table (size-aware
    theta_join(n), L1 law) is used only by the revision identity gate."""

    def _id_update(self, cue, mask, a):
        if not hasattr(self, "I_sum"):
            self.I_sum, self.I_act, self.I_mem = [], [], []
        u = L91.unit_obs(cue, mask); best, bi = -1.0, -1
        for i, (p, pa) in enumerate(zip(self.I_sum, self.I_act)):
            if pa == a:
                s = abs(np.vdot(p / max(np.linalg.norm(p), 1e-12), u)) - theta_join(len(self.I_mem[i]))
                if s > best:
                    best, bi = s, i
        if bi < 0 or best < 0:
            self.I_sum.append(u.copy()); self.I_act.append(a); self.I_mem.append([u])
        else:
            self.I_sum[bi] = self.I_sum[bi] + u; self.I_mem[bi].append(u)

    def _proto_update(self, cue, mask, a):
        V010f._proto_update(self, cue, mask, a)                         # coarse (theta*) as v0.9.2
        self._id_update(cue, mask, a)

    def _id_unit(self):
        if not getattr(self, "I_sum", None):
            return None, np.inf
        P_ = [p / max(np.linalg.norm(p), 1e-12) for p in self.I_sum]
        if len(P_) < 2:
            return np.stack(P_), np.inf
        selfm = np.median([abs(np.vdot(P_[b], u)) for b in range(len(P_)) for u in self.I_mem[b][-64:]])
        X = [abs(np.vdot(P_[a], P_[b])) for a in range(len(P_)) for b in range(a + 1, len(P_)) if self.I_act[a] != self.I_act[b]]
        return np.stack(P_), (0.5 * (selfm + max(X)) if X else np.inf)

    def _proto_of(self, cue, mask):
        U, th = self._id_unit()
        if U is None:
            return None
        s = np.abs(U.conj() @ L91.unit_obs(cue, mask)); i = int(s.argmax())
        return i if s[i] >= th else None

    def _register_stimulus(self, w):
        U, th = self._id_unit()
        if U is None or self._org_ref is None:
            return None
        org = self._org_ref
        K = org.C[np.ix_(self._regs(org)[w], np.arange(16))]
        u = np.conj(K[0]) / max(np.linalg.norm(K[0]), 1e-12)
        s = np.abs(U.conj() @ u); i = int(s.argmax())
        return i if s[i] >= th else None

    def _retire_prototypes(self, cue, mask, keep_action):
        V010f._retire_prototypes(self, cue, mask, keep_action)
        if getattr(self, "I_sum", None):
            u = L91.unit_obs(cue, mask)
            keep = [not (pa != keep_action and abs(np.vdot(p / max(np.linalg.norm(p), 1e-12), u)) >= theta_join(len(m)))
                    for p, pa, m in zip(self.I_sum, self.I_act, self.I_mem)]
            self.I_sum = [x for x, k in zip(self.I_sum, keep) if k]; self.I_act = [x for x, k in zip(self.I_act, keep) if k]
            self.I_mem = [x for x, k in zip(self.I_mem, keep) if k]


class V010i(V010h):
    """(13) IDENTITY-ROUTED authority read: at supersede the stimulus's fine identity is bound to the superseding register;
    at read, a presentation whose identity (best fine prototype >= its threshold) is bound to an authority register is
    answered by that register, whatever its key match (D35j: key-match routing leaks noisy presentations to the dense
    organ's stale answer)."""

    def episode(self, org, cue_idx, cue, mask, world, reward_fn):
        n_sup = getattr(self, "superseded", 0)
        a, r = V010h.episode(self, org, cue_idx, cue, mask, world, reward_fn)
        if getattr(self, "superseded", 0) > n_sup:
            self._id_update(cue[0], mask[0], a)                         # make sure the new identity exists
            pid = self._proto_of(cue[0], mask[0])
            if pid is not None:
                self.id_bind = getattr(self, "id_bind", {})
                U, _ = self._id_unit()
                self.id_bind_vec = getattr(self, "id_bind_vec", [])
                self.id_bind_vec.append((U[pid].copy(), int(self._last_w)))
        return a, r

    def respond(self, org, cue_idx, cue, mask, world, reps=1, rng=None):
        base = V010h.respond(self, org, cue_idx, cue, mask, world, reps=reps, rng=rng)
        binds = getattr(self, "id_bind_vec", [])
        if not binds:
            return base
        U, th = self._id_unit()
        rng = org.rng if rng is None else rng
        C, M = np.repeat(np.atleast_2d(cue), reps, 0), np.repeat(np.atleast_2d(mask), reps, 0)
        regs = self._regs(org); codes = world.action_codes
        for i in range(C.shape[0]):
            u = L91.unit_obs(C[i], M[i])
            sims = [abs(np.vdot(v, u)) for v, w in binds]
            j = int(np.argmax(sims)); v, w = binds[j]
            if sims[j] >= th and w in getattr(self, "authority", set()) and self.committed[w]:
                # the presentation IS the superseded stimulus: is it closer to the bound identity than to any other identity?
                if U is not None and float(np.abs(U.conj() @ u).max()) <= sims[j] + 1e-9:
                    with organ_off(org):
                        fin, _ = langevin(init_state(rng, 1, org.N), org, rng, org.phys.query_steps, C[i:i + 1], M[i:i + 1], mu_extra=self.engage(org, regs, w))
                    base[i] = int(LV._mouth_scores(fin, codes).argmax(1)[0])
        return base


class V010j(V010i):
    """(14) CLEAR-AND-REWRITE supersede (D35l: a forced superseding register answers the new action on only 33-54% of
    noisy presentations -- the old association remains in its output couplings and verified writes only blend over it):
    a register is the memory of ONE stimulus, so superseding its answer REPLACES its output map: the register's hidden<->
    output couplings are cleared (full depression) before the verified writes toward the new action."""

    def _clear_outputs(self, org, w):
        regs = self._regs(org); u = regs[w]; Lx = np.arange(org.N)[L]
        C = org.C.copy(); C[np.ix_(u, Lx)] = 0.0; C[np.ix_(Lx, u)] = 0.0; org.C = C

    def write(self, org, free, units, cue_b, mask_b, target, s, mu_extra):
        if getattr(self, "_clear_next", None) is not None:
            self._clear_outputs(org, self._clear_next); self._clear_next = None
        return V010i.write(self, org, free, units, cue_b, mask_b, target, s, mu_extra)

    def episode(self, org, cue_idx, cue, mask, world, reward_fn):
        # mark a pending clear for the register that is about to supersede (revising + rewarded): the first write of the
        # supersede path then clears its output map; V010b's verified loop writes the new action afterwards
        regs = self._regs(org)
        w_pre, _ = V.L2.TwoSystemV092.address(self, org, cue, mask, regs) if False else L2.TwoSystemV092.address(self, org, cue, mask, regs)
        self._clear_next = w_pre if (w_pre >= 0 and w_pre in getattr(self, "revising", {})) else None
        try:
            return V010i.episode(self, org, cue_idx, cue, mask, world, reward_fn)
        finally:
            self._clear_next = None



class V010k(V010j):
    """(15) MISMATCH-GATED revision for EVERY committed memory (D36: the identity gate reopens committed registers ~106x
    per G2 run in a world whose rules never change -> churn, G2 0.90 -> 0.83). A committed register remembers the action it
    committed with (mem_action). On a failure:
      - the register produced its REMEMBERED action -> the rule changed -> the v0.10 path (identity gate / reopen);
      - it produced a DIFFERENT action -> a RECALL error -> reinforce the remembered action (verified writes), no reopen
        (canon SH05: a correct own-prediction opens no write; only a mismatch of the memory's own answer revises)."""

    def _remember(self, w, a):
        if not hasattr(self, "mem_action"):
            self.mem_action = {}
        self.mem_action[int(w)] = int(a)

    def episode(self, org, cue_idx, cue, mask, world, reward_fn):
        committed_before = None if self.committed is None else self.committed.copy()
        a, r = V010j.episode(self, org, cue_idx, cue, mask, world, reward_fn)
        w = getattr(self, "_last_w", -1)
        if r and w >= 0 and self.committed is not None and self.committed[w] and (committed_before is None or not committed_before[w] or w in getattr(self, "auth_action", {})):
            self._remember(w, a)                                       # newly committed (or superseded): remember the answer
        return a, r

    def _reopen_decision(self, org, w, a, cue, mask, was_committed, codes):
        t = getattr(self, "mem_action", {}).get(int(w))
        if was_committed and t is not None and a != t:
            regs = self._regs(org); B = self.reps
            cue_b, mask_b = np.repeat(cue, B, 0), np.repeat(mask, B, 0)
            mu = self.engage(org, regs, w); n = 0
            self._sup_target = t
            while n < self.SUPERSEDE_BUDGET and self._register_says(org, cue_b, mask_b, regs, w, codes) != t:
                with organ_off(org):
                    f2, _ = langevin(init_state(org.rng, B, org.N), org, org.rng, STEPS, cue_b, mask_b, mu_extra=mu)
                    V010i.write(self, org, f2, regs[w], cue_b, mask_b, codes[t], +1.0, mu)
                n += 1
            self.recall_fixes = getattr(self, "recall_fixes", 0) + 1
            return "reinforce"
        return V010j._reopen_decision(self, org, w, a, cue, mask, was_committed, codes)


class V010m(V010j):
    """(16) DERIVED reconsolidation gate, no identity gate (D36/D37: the identity gate churns factor worlds -- a new
    sibling has no identity prototype yet and is identified as the register's own stimulus). The hand-set
    theta_protect = 0.70 sat at the MEAN own-cue match, so half of a register's own noisy presentations were 'ambiguous'
    and revision was blocked. Here an ambiguous failure is protected iff the match is below theta_join(n_acc) -- the L1-law
    boundary between own and other presentations for a key with n_acc updates ((p95_other + S(n))/2; 0.465 young ->
    0.569 mature). Keeps supersede, verified clear-and-rewrite, recall-vs-rule (authority), duplicate retirement."""

    def _proto_of(self, cue, mask):                                    # disables V010e's identity override
        return None

    def _reopen_decision(self, org, w, a, cue, mask, was_committed, codes):
        return "protect" if self._last_match < theta_join(int(self.n_acc[w])) else "reopen"


class V010s(V010j):
    """(17) SEQUENTIAL CHANGE DETECTION (CUSUM / Wald SPRT) for reopening a committed memory (D36-D38: no single match
    threshold separates a revised cue from misrouted siblings in a structured world; evidence over time does).
    For each committed register w: its remembered action t (the action it committed / superseded with) and its own
    stable failure-rate estimate eps_w = (fails + 1)/(trials + 2) over presentations routed to it while committed.
    On a routed presentation with match >= theta_new: a FAILURE of the remembered action adds log(1/eps_w) to the
    CUSUM statistic S_w (a stable memory fails at eps_w; a changed rule fails always); a SUCCESS resets S_w = 0. The
    memory reopens when S_w >= h = log(1/alpha), alpha = 0.01 (tolerated false-reopen rate, a convention). Failures of a
    DIFFERENT action (recall errors) and sub-threshold failures are protected. No identity gate."""
    ALPHA = 0.01

    def _proto_of(self, cue, mask):                                    # disables V010e's identity override
        return None

    def episode(self, org, cue_idx, cue, mask, world, reward_fn):
        if not hasattr(self, "cus"):
            self.cus, self.c_trials, self.c_fails, self.mem_action = {}, {}, {}, {}
        regs = self._regs(org)
        w_pre, _ = L2.TwoSystemV092.address(self, org, cue, mask, regs)
        was_c = w_pre >= 0 and self.committed is not None and bool(self.committed[w_pre])
        a, r = V010j.episode(self, org, cue_idx, cue, mask, world, reward_fn)
        w = getattr(self, "_last_w", -1)
        if w >= 0 and self.committed is not None:
            if self.committed[w] and (not was_c or w in getattr(self, "auth_action", {})) and r:
                self.mem_action[w] = a                                  # newly committed / superseded
            if was_c and w == w_pre:
                self.c_trials[w] = self.c_trials.get(w, 0) + 1
                self.c_fails[w] = self.c_fails.get(w, 0) + int(not r)
                if r:
                    self.cus[w] = 0.0                                   # a success resets the change statistic
        return a, r

    def _confirm_change(self, w):
        """Final check before a reopen/grant on accumulated evidence (default: always confirmed)."""
        return True

    def _evidence_match_floor(self, w):
        """Minimum key match for a presentation to count as evidence about memory w (default: the addressing threshold)."""
        return self.theta_new

    def _decay_cus(self, w):
        """Evidence decay before reading/adding (default: none)."""
        return None

    def _floor_eps(self, eps):
        """Floor on the failure-rate estimate (default: none)."""
        return eps

    def _run_eps(self, w):
        """Failure-rate estimate for the CUSUM increment (default: the current Laplace estimate)."""
        return (self.c_fails.get(w, 0) + 1.0) / (self.c_trials.get(w, 0) + 2.0)

    def _reopen_decision(self, org, w, a, cue, mask, was_committed, codes):
        t = getattr(self, "mem_action", {}).get(int(w))
        if not was_committed:
            return "reopen"
        if t is None or a != t or self._last_match < self._evidence_match_floor(w):
            return "protect"                                           # recall error / unknown / not routed: no evidence
        eps = self._run_eps(w)
        self.cus[w] = self.cus.get(w, 0.0) + np.log(1.0 / max(eps, 1e-6))
        if self.cus[w] >= np.log(1.0 / self.ALPHA) and self._confirm_change(w):
            self.cus[w] = 0.0
            self.cusum_reopens = getattr(self, "cusum_reopens", 0) + 1
            return "reopen"
        return "protect"


def _cusum_reset_on_success(self, w, r, a):
    pass


class V010t(V010s):
    """(18) Two R5 leaks (D39b traces).
    (a) STALE DUPLICATES: at supersede, retire every other register that would capture this cue in addressing
        (key match >= theta_new) AND holds the OLD answer (its remembered action == the superseded one).
    (b) SURPRISE-DRIVEN SUPERSEDE: a reward at an UNCOMMITTED register that contradicts CONSOLIDATED knowledge -- the
        presentation's coarse prototype is familiar, has >= commit_streak members, and holds a different action -- commits
        the new answer at once with authority (clear-and-rewrite, verified), retiring the stale prototype/archive and
        stale duplicates; it does not wait for the commit streak (the cue's memory lived in the dense organ)."""

    def _surprise_source(self, cue, mask):
        """The consolidated knowledge a reward can contradict: the coarse prototype (action, member count)."""
        pid = self._coarse_proto_of(cue[0], mask[0]) if self.P_unit is not None else None
        return (self.P_act[pid], len(self.P_mem[pid])) if pid is not None else (None, 0)

    def _retire_stale(self, org, cue, mask, w, old_action):
        regs = self._regs(org)
        for v in np.flatnonzero(self.carved):
            v = int(v)
            if v != w and self.mem_action.get(v) == old_action and self.key_match(org, cue, mask, regs[v]) >= self.theta_new:
                self.carved[v] = False; self.committed[v] = False; self.streak[v] = 0
                self.authority.discard(v); self.auth_action.pop(v, None); self.mem_action.pop(v, None)
                self.retired = getattr(self, "retired", 0) + 1

    def episode(self, org, cue_idx, cue, mask, world, reward_fn):
        if not hasattr(self, "mem_action"):
            self.cus, self.c_trials, self.c_fails, self.mem_action = {}, {}, {}, {}
        regs = self._regs(org)
        w_pre, _ = L2.TwoSystemV092.address(self, org, cue, mask, regs)
        old_mem = self.mem_action.get(w_pre) if w_pre >= 0 else None
        proto_act, proto_n = self._surprise_source(cue, mask)
        was_c = w_pre >= 0 and self.committed is not None and bool(self.committed[w_pre])
        n_sup = getattr(self, "superseded", 0)
        a, r = V010s.episode(self, org, cue_idx, cue, mask, world, reward_fn)
        w = getattr(self, "_last_w", -1)
        if w < 0:
            return a, r
        if getattr(self, "superseded", 0) > n_sup and old_mem is not None and old_mem != a:      # (a) after a supersede
            self._retire_stale(org, cue, mask, w, old_mem)
        elif (r and not was_c and not self.committed[w] and proto_act is not None and proto_act != a
              and proto_n >= self.commit_streak):                                               # (b) surprise
            self._surprise_grant(org, w, a, cue, mask, world, proto_act)
        return a, r

    def _surprise_grant(self, org, w, a, cue, mask, world, proto_act):
        regs = self._regs(org)
        if True:
            B = self.reps; cue_b, mask_b = np.repeat(cue, B, 0), np.repeat(mask, B, 0)
            codes = world.action_codes; mu = self.engage(org, regs, w)
            self._clear_outputs(org, w)
            self._sup_target = a; n = 0
            while n < self.SUPERSEDE_BUDGET and self._register_says(org, cue_b, mask_b, regs, w, codes) != a:
                with organ_off(org):
                    f2, _ = langevin(init_state(org.rng, B, org.N), org, org.rng, STEPS, cue_b, mask_b, mu_extra=mu)
                    V010i.write(self, org, f2, regs[w], cue_b, mask_b, codes[a], +1.0, mu)
                n += 1
            self.committed[w] = True; self.streak[w] = self.commit_streak
            self.authority = getattr(self, "authority", set()) | {w}; self.auth_action[w] = a; self.mem_action[w] = a
            self.archive = [e for e in self.archive if not (e["reg"] == w and e["action"] != a)]
            self._retire_prototypes(cue[0], mask[0], keep_action=a)
            self._retire_stale(org, cue, mask, w, proto_act)
            self.surprise_supersedes = getattr(self, "surprise_supersedes", 0) + 1


class V010u(V010t):
    """(19) WIRING FIX (D40 audit): V010s/V010t disabled the identity REOPEN gate by blanking `_proto_of`, which also blanked
    the identity BINDING that routes authority reads (V010i) -- superseded stimuli fell back to the dense organ's stale
    answer on presentations whose key match missed the authority register. Here the fine-identity lookup is restored and
    only the gate is disabled (no register owns a stimulus for the gate: `_register_stimulus` -> None). Surprise supersedes
    (V010t (b)) bind the stimulus identity to the superseding register exactly as ordinary supersedes do."""

    _proto_of = V010h._proto_of

    def _register_stimulus(self, w):                                   # identity reopen gate off (CUSUM decides)
        return None

    def episode(self, org, cue_idx, cue, mask, world, reward_fn):
        n_surp = getattr(self, "surprise_supersedes", 0)
        a, r = V010t.episode(self, org, cue_idx, cue, mask, world, reward_fn)
        if getattr(self, "surprise_supersedes", 0) > n_surp:
            self._id_update(cue[0], mask[0], a)
            pid = self._proto_of(cue[0], mask[0])
            if pid is not None:
                U, _ = self._id_unit()
                self.id_bind_vec = getattr(self, "id_bind_vec", [])
                self.id_bind_vec.append((U[pid].copy(), int(self._last_w)))
        return a, r


class V010v(V010u):
    """(20) D41b read-path traces: (i) seeds 102/103 -- the authority register captures every test presentation but answers
    the new action on only ~79% / ~42% of noisy settles: 'verified' meant a MAJORITY of 4 settles on ONE presentation;
    (ii) seed 107 -- the revised stimulus split over two young registers (a one-presentation key matches its own
    stimulus at mean S(1) ~ 0.50 = theta_new) and the uncommitted duplicate captured the test presentations.
    Fixes:
    (a) RELIABLE REWRITE after any authority grant: the evidence set E = the current presentation + up to 3 remembered
        presentations of the same stimulus (its fine identity, any action). Write on a presentation where not ALL B settles
        decode the new action (unanimity: a register with per-settle reliability p passes a check with prob p^B), and
        refresh the register key from that settle (crm_key), so the superseding memory inherits the stimulus's
        accumulated evidence. Budget REWRITE_BUDGET writes (recorded).
    (b) ONE STIMULUS, ONE MEMORY: at the grant, every other carved register that captures the cue (key match >= theta_new)
        is retired.
    (c) The authority read routes among COMMITTED registers only (a register in formation is not yet a memory)."""
    REWRITE_BUDGET = 8
    RETIRE_COMMITTED = True

    def _all_say(self, org, c1, m1, regs, w, codes, t):
        B = self.reps
        with organ_off(org):
            fin, _ = langevin(init_state(org.rng, B, org.N), org, org.rng, org.phys.query_steps, np.repeat(c1, B, 0),
                              np.repeat(m1, B, 0), mu_extra=self.engage(org, regs, w))
        return bool((LV._mouth_scores(fin, codes).argmax(1) == t).all())

    def _evidence(self, cue, mask):
        E = [(cue, mask)]
        if getattr(self, "I_sum", None):
            u = L91.unit_obs(cue[0], mask[0])
            sims = [abs(np.vdot(p / max(np.linalg.norm(p), 1e-12), u)) for p in self.I_sum]
            i = int(np.argmax(sims))
            if sims[i] >= theta_join(len(self.I_mem[i])):
                mem = self.I_mem[i][-3:]
                for v in mem:
                    m = np.abs(v) > 0
                    E.append((np.angle(v)[None], m[None]))
        return E

    def _reliable_rewrite(self, org, w, t, cue, mask, codes):
        regs = self._regs(org); E = self._evidence(cue, mask); n = 0
        mu = self.engage(org, regs, w)
        while n < self.REWRITE_BUDGET:
            bad = [(c, m) for c, m in E if not self._all_say(org, c, m, regs, w, codes, t)]
            if not bad:
                break
            c, m = bad[0]; B = self.reps
            cb, mb = np.repeat(c, B, 0), np.repeat(m, B, 0)
            with organ_off(org):
                free, _ = langevin(init_state(org.rng, B, org.N), org, org.rng, STEPS, cb, mb, mu_extra=mu)
                V010i.write(self, org, free, regs[w], cb, mb, codes[t], +1.0, mu)
            self.crm_key(org, free, regs[w], w)
            n += 1
        self.rewrite_writes = getattr(self, "rewrite_writes", []) + [n]
        self.rewrite_capped = getattr(self, "rewrite_capped", 0) + int(n >= self.REWRITE_BUDGET)
        for v in np.flatnonzero(self.carved):                           # (b) one stimulus, one memory
            v = int(v)
            if v != w and (self.RETIRE_COMMITTED or not self.committed[v]) and self.key_match(org, cue, mask, regs[v]) >= self.theta_new:
                self.carved[v] = False; self.committed[v] = False; self.streak[v] = 0; self.n_acc[v] = 0
                self.authority.discard(v); self.auth_action.pop(v, None); self.mem_action.pop(v, None)
                self.retired = getattr(self, "retired", 0) + 1

    def episode(self, org, cue_idx, cue, mask, world, reward_fn):
        n_sup, n_surp = getattr(self, "superseded", 0), getattr(self, "surprise_supersedes", 0)
        a, r = V010u.episode(self, org, cue_idx, cue, mask, world, reward_fn)
        w = getattr(self, "_last_w", -1)
        if w >= 0 and (getattr(self, "superseded", 0) > n_sup or getattr(self, "surprise_supersedes", 0) > n_surp):
            self._reliable_rewrite(org, w, a, cue, mask, world.action_codes)
        return a, r

    def respond(self, org, cue_idx, cue, mask, world, reps=1, rng=None):
        auth = getattr(self, "authority", set())
        if not auth or self.committed is None:
            return V010u.respond(self, org, cue_idx, cue, mask, world, reps=reps, rng=rng)
        self.authority = set()
        try:
            base = V010u.respond(self, org, cue_idx, cue, mask, world, reps=reps, rng=rng)
        finally:
            self.authority = auth
        rng = org.rng if rng is None else rng
        C, M = np.repeat(np.atleast_2d(cue), reps, 0), np.repeat(np.atleast_2d(mask), reps, 0)
        regs = self._regs(org); codes = world.action_codes
        live = np.flatnonzero(self.carved & self.committed)
        if not live.size:
            return base
        for i in range(C.shape[0]):
            km = np.array([self.key_match(org, C[i:i + 1], M[i:i + 1], regs[w]) for w in live])
            w = int(live[int(km.argmax())])
            if w in auth and km.max() >= self.theta_new:
                with organ_off(org):
                    fin, _ = langevin(init_state(rng, 1, org.N), org, rng, org.phys.query_steps, C[i:i + 1], M[i:i + 1], mu_extra=self.engage(org, regs, w))
                base[i] = int(LV._mouth_scores(fin, codes).argmax(1)[0])
        return base



class V010w(V010v):
    """(21) D42 side effects (G2 seed 104: 8 grants + 18 retirements in a stable world; bandit 108 retention 0.75):
    (a) CUSUM governs EVERY reopen: V010c's authority episode reopened an authority memory on ONE failure of its
        remembered action -- misrouted siblings cascaded. Now that failure adds log(1/eps_w) to the register's CUSUM
        and reopens only at log(1/alpha).
    (b) One-stimulus-one-memory retires only UNCOMMITTED duplicates (committed stale duplicates: V010t).
    (c) Surprise supersede requires the stimulus's own FINE identity (best identity >= its size-aware boundary
        theta_join(n), a different action, >= commit_streak members) -- not the coarse theta* gist, which a new stimulus
        can share with an old one.
    (d) KEY INHERITANCE at every grant: the register key is refreshed from a settle on each remembered presentation of
        the stimulus (crm_key), whether or not rewrites were needed."""
    RETIRE_COMMITTED = False

    def _surprise_source(self, cue, mask):
        if not getattr(self, "I_sum", None):
            return None, 0
        u = L91.unit_obs(cue[0], mask[0])
        sims = [abs(np.vdot(p / max(np.linalg.norm(p), 1e-12), u)) for p in self.I_sum]
        i = int(np.argmax(sims))
        if sims[i] >= theta_join(len(self.I_mem[i])):
            return self.I_act[i], len(self.I_mem[i])
        return None, 0

    def _reliable_rewrite(self, org, w, t, cue, mask, codes):
        regs = self._regs(org); mu = self.engage(org, regs, w); B = self.reps
        for c, m in self._evidence(cue, mask)[1:]:                       # (d) key inheritance
            with organ_off(org):
                free, _ = langevin(init_state(org.rng, B, org.N), org, org.rng, STEPS, np.repeat(c, B, 0), np.repeat(m, B, 0), mu_extra=mu)
            self.crm_key(org, free, regs[w], w)
        return V010v._reliable_rewrite(self, org, w, t, cue, mask, codes)

    def _authority_episode(self, org, cue_idx, cue, mask, world, reward_fn, w, t):
        regs = self._regs(org); codes = world.action_codes; B = self.reps
        cue_b, mask_b = np.repeat(cue, B, 0), np.repeat(mask, B, 0)
        self.clock += 1; self.last_use[w] = self.clock
        mu = self.engage(org, regs, w)
        with organ_off(org):
            free, _ = langevin(init_state(org.rng, B, org.N), org, org.rng, STEPS, cue_b, mask_b, mu_extra=mu)
        a = int(np.bincount(decode(free[:, L], codes), minlength=4).argmax())
        r = bool(reward_fn(a))
        if r:
            self._proto_update(cue[0], mask[0], a)
        elif a != t:                                                    # recall error: reinforce (as V010c)
            n = 0; self._sup_target = t
            while n < self.SUPERSEDE_BUDGET and self._register_says(org, cue_b, mask_b, regs, w, codes) != t:
                with organ_off(org):
                    f2, _ = langevin(init_state(org.rng, B, org.N), org, org.rng, STEPS, cue_b, mask_b, mu_extra=mu)
                    self.write(org, f2, regs[w], cue_b, mask_b, codes[t], +1.0, mu)
                n += 1
            self.recall_fixes = getattr(self, "recall_fixes", 0) + 1
        elif self._last_match < self._evidence_match_floor(w):          # not identified as its own stimulus
            self.protected_failures += 1
        else:                                                           # remembered action failed: CUSUM evidence
            eps = self._run_eps(w)
            self.cus[w] = self.cus.get(w, 0.0) + np.log(1.0 / max(eps, 1e-6))
            if self.cus[w] >= np.log(1.0 / self.ALPHA) and self._confirm_change(w):
                self.cus[w] = 0.0; self.cusum_reopens = getattr(self, "cusum_reopens", 0) + 1
                self.archive = [e for e in self.archive if not (e["reg"] == w and e["action"] == t)]
                self.committed[w] = False; self.streak[w] = 0; self.revising[w] = {a}
                self.authority.discard(w); self.auth_action.pop(w, None)
                self.depress(org, regs[w], free)
            else:
                self.protected_failures += 1
        self._last_w = w
        self.log.append((int(cue_idx), a, int(r), 3, int(self.committed.sum())))
        return a, r



class V010x(V010w):
    """(22) D43: the single-observation surprise path fires on sibling confusions in the factor world (G2 0.876). Surprise
    becomes SEQUENTIAL EVIDENCE per stimulus identity (CUSUM, as the reopen path): for the best fine identity X of a
    rewarded presentation (match >= theta_join(n_X)), a reward with X's action resets S_X; a reward with a different action
    adds log(1/eps_X), eps_X = (contradictions + 1)/(rewarded matches + 2). At S_X >= log(1/alpha) the current uncommitted
    register receives the surprise grant and X is retired from further surprise evidence."""

    def _surprise_source(self, cue, mask):                              # single-observation path off
        return None, 0

    def _id_eps(self, X):
        """Contradiction-rate estimate for identity X (default: current Laplace estimate incl. this contradiction)."""
        return (self.id_fail[X] + 1.0) / (self.id_tr[X] + 2.0)

    def _best_identity(self, cue, mask):
        if not getattr(self, "I_sum", None):
            return None
        u = L91.unit_obs(cue[0], mask[0])
        sims = [abs(np.vdot(p / max(np.linalg.norm(p), 1e-12), u)) for p in self.I_sum]
        i = int(np.argmax(sims))
        return i if sims[i] >= theta_join(len(self.I_mem[i])) else None

    def episode(self, org, cue_idx, cue, mask, world, reward_fn):
        if not hasattr(self, "id_cus"):
            self.id_cus, self.id_tr, self.id_fail, self.id_done = {}, {}, {}, set()
        X = self._best_identity(cue, mask)
        Xact = self.I_act[X] if X is not None else None
        regs = self._regs(org)
        a, r = V010w.episode(self, org, cue_idx, cue, mask, world, reward_fn)
        w = getattr(self, "_last_w", -1)
        if r and X is not None and X not in self.id_done:
            self.id_tr[X] = self.id_tr.get(X, 0) + 1
            if a == Xact:
                self.id_cus[X] = 0.0
            else:
                self.id_fail[X] = self.id_fail.get(X, 0) + 1
                eps = self._id_eps(X)
                self.id_cus[X] = self.id_cus.get(X, 0.0) + np.log(1.0 / max(eps, 1e-6))
                if (self.id_cus[X] >= np.log(1.0 / self.ALPHA) and w >= 0 and not self.committed[w]
                        and len(self.I_mem[X]) >= self.commit_streak):
                    n_s = getattr(self, "surprise_supersedes", 0)
                    self._surprise_grant(org, w, a, cue, mask, world, Xact)
                    self.id_done.add(X); self.id_cus[X] = 0.0
                    if getattr(self, "surprise_supersedes", 0) > n_s:
                        self._reliable_rewrite(org, w, a, cue, mask, world.action_codes)
                        self._id_update(cue[0], mask[0], a)
                        pid = self._proto_of(cue[0], mask[0])
                        if pid is not None:
                            U, _ = self._id_unit()
                            self.id_bind_vec = getattr(self, "id_bind_vec", []) + [(U[pid].copy(), int(w))]
        return a, r


class V010y(V010x):
    """(23) D44b traces (seeds 107/108): the authority register now captures the revised stimulus's test presentations,
    but a SINGLE settle recalls the new answer on only ~60% / ~75%. The rewrite was VERIFIED on B = reps settles, and the
    organism ACTS by integrating B settles in every wake episode, but the read used one settle. The authority read now
    integrates the same B settles (mean mouth score; physically, a longer readout integration window), so the
    verification and the read are the same measurement."""

    def respond(self, org, cue_idx, cue, mask, world, reps=1, rng=None):
        auth = getattr(self, "authority", set())
        if not auth or self.committed is None:
            return V010x.respond(self, org, cue_idx, cue, mask, world, reps=reps, rng=rng)
        self.authority = set()
        try:
            base = V010u.respond(self, org, cue_idx, cue, mask, world, reps=reps, rng=rng)
        finally:
            self.authority = auth
        rng = org.rng if rng is None else rng
        C, M = np.repeat(np.atleast_2d(cue), reps, 0), np.repeat(np.atleast_2d(mask), reps, 0)
        regs = self._regs(org); codes = world.action_codes; B = self.reps
        live = np.flatnonzero(self.carved & self.committed)
        if not live.size:
            return base
        for i in range(C.shape[0]):
            km = np.array([self.key_match(org, C[i:i + 1], M[i:i + 1], regs[w]) for w in live])
            w = int(live[int(km.argmax())])
            if w in auth and km.max() >= self.theta_new:
                with organ_off(org):
                    fin, _ = langevin(init_state(rng, B, org.N), org, rng, org.phys.query_steps, np.repeat(C[i:i + 1], B, 0),
                                      np.repeat(M[i:i + 1], B, 0), mu_extra=self.engage(org, regs, w))
                base[i] = int(LV._mouth_scores(fin, codes).mean(0).argmax())
        return base


def _key_overlap(org, regs, w, v):
    """Phase-invariant overlap of two registers' sensory keys (mean over unit rows): a key row is ~ e^{i theta_h} conj(u)
    for the stimulus pattern u it averaged, so this is the stimulus similarity of the two memories."""
    P = np.arange(0, 16)
    Kw, Kv = org.C[np.ix_(regs[w], P)], org.C[np.ix_(regs[v], P)]
    s = [abs(np.vdot(a, b)) / (np.linalg.norm(a) * np.linalg.norm(b) + 1e-12) for a, b in zip(Kw, Kv)]
    return float(np.mean(s))


class V010z(V010y):
    """(24) R4 (D46 diagnosis, seeds 106/105). B fails for two reasons.
    (i) The fast memory is right but not read: a committed register answers its B cue 24/24 (integrated read), but
        familiar cues are read from the dense organ, which has not consolidated B (12/24).
    (ii) No capacity: committed DUPLICATES (13 committed memories for 9 learned stimuli) exhaust the 16 registers, and
        the remaining B cues thrash the LRU recycling of registers in formation.
    (c) FAMILIAR READ: a familiar presentation captured by a committed register at its own/other boundary
        theta_join(n_acc) (L1 law) gets that register's B-settle integrated answer. This is the CLS reading: the fast
        system answers its own stimuli. Unfamiliar (novel G2 test) presentations keep the rule-organ read.
    (a) ONE STIMULUS, ONE MEMORY AT COMMIT: a newly committed register retires every other committed register with the
        same remembered action whose key overlaps it at >= theta_join(min n); the duplicate's output couplings are cleared
        (as recycling does), returning it to the free pool."""
    MERGE_AT_COMMIT = True
    FAMILIAR_READ = True

    def _free_register(self, org, v):
        regs = self._regs(org)
        self.carved[v] = False; self.committed[v] = False; self.streak[v] = 0; self.n_acc[v] = 0
        getattr(self, "authority", set()).discard(v)
        for d in ("auth_action", "mem_action", "cus", "c_trials", "c_fails"):
            if hasattr(self, d):
                getattr(self, d).pop(v, None)
        C = org.C.copy(); C[np.ix_(regs[v], np.arange(16, 32))] = 0.0; C[np.ix_(np.arange(16, 32), regs[v])] = 0.0; org.C = C

    def episode(self, org, cue_idx, cue, mask, world, reward_fn):
        before = None if self.committed is None else self.committed.copy()
        a, r = V010y.episode(self, org, cue_idx, cue, mask, world, reward_fn)
        w = getattr(self, "_last_w", -1)
        if (self.MERGE_AT_COMMIT and w >= 0 and before is not None and self.committed[w] and not before[w]
                and w not in getattr(self, "authority", set())):
            regs = self._regs(org); t = self.mem_action.get(w, a)
            for v in np.flatnonzero(self.carved & self.committed):
                v = int(v)
                if v != w and self.mem_action.get(v) == t and v not in getattr(self, "authority", set()):
                    if _key_overlap(org, regs, w, v) >= theta_join(int(min(self.n_acc[w], self.n_acc[v]))):
                        self._free_register(org, v); self.merged = getattr(self, "merged", 0) + 1
        return a, r

    def respond(self, org, cue_idx, cue, mask, world, reps=1, rng=None):
        base = V010y.respond(self, org, cue_idx, cue, mask, world, reps=reps, rng=rng)
        if not self.FAMILIAR_READ or self.committed is None or self.P_unit is None:
            return base
        rng = org.rng if rng is None else rng
        C, M = np.repeat(np.atleast_2d(cue), reps, 0), np.repeat(np.atleast_2d(mask), reps, 0)
        regs = self._regs(org); codes = world.action_codes; B = self.reps
        live = np.flatnonzero(self.carved & self.committed); auth = getattr(self, "authority", set())
        if not live.size:
            return base
        for i in range(C.shape[0]):
            u = L91.unit_obs(C[i], M[i])
            if float(np.abs(self.P_unit.conj() @ u).max()) < self.theta_fam:
                continue
            km = np.array([self.key_match(org, C[i:i + 1], M[i:i + 1], regs[w]) for w in live])
            w = int(live[int(km.argmax())])
            if w in auth or km.max() < theta_join(int(self.n_acc[w])):
                continue
            with organ_off(org):
                fin, _ = langevin(init_state(rng, B, org.N), org, rng, org.phys.query_steps, np.repeat(C[i:i + 1], B, 0),
                                  np.repeat(M[i:i + 1], B, 0), mu_extra=self.engage(org, regs, w))
            base[i] = int(LV._mouth_scores(fin, codes).mean(0).argmax())
        return base


class V010zr(V010z):
    """Attribution arm: (c) familiar read only, no merge at commit."""
    MERGE_AT_COMMIT = False


def S_law(n):
    n = max(int(n), 1)
    return _F * _R1 ** 2 / np.sqrt(1.0 / n + (1.0 - 1.0 / n) * _F * _R1 ** 2)


class V010z2(V010z):
    """(25) D47b: merges at commit used theta_join (a presentation-vs-key boundary), and B stimuli 26/28 (same action,
    genuinely similar codes, key overlap 0.59-0.68) were merged repeatedly. True duplicates overlapped at 0.75-0.88.
    A KEY-vs-KEY boundary, built as theta_fam is (the organism's own evidence):
    - same-stimulus expectation from the L1 law: two keys averaging n1, n2 presentations of one stimulus overlap at
      ~ S(n1) S(n2) / S(inf)^2 (each correlates S(n)/S(inf) with the stimulus's limit direction);
    - the different-stimulus tail is measured: the largest key overlap between committed registers with DIFFERENT
      remembered actions (certainly different stimuli; P95_OTHER before any exists);
    - theta_merge = their midpoint."""

    def _theta_merge(self, org, regs, n1, n2):
        live = [int(v) for v in np.flatnonzero(self.carved & self.committed) if int(v) in self.mem_action]
        diff = [_key_overlap(org, regs, a, b) for i, a in enumerate(live) for b in live[i + 1:]
                if self.mem_action[a] != self.mem_action[b]]
        tail = max(diff) if diff else P95_OTHER
        same = S_law(n1) * S_law(n2) / (_F * _R1 ** 2)
        return 0.5 * (min(same, 1.0) + tail)

    def episode(self, org, cue_idx, cue, mask, world, reward_fn):
        before = None if self.committed is None else self.committed.copy()
        a, r = V010y.episode(self, org, cue_idx, cue, mask, world, reward_fn)
        w = getattr(self, "_last_w", -1)
        if (self.MERGE_AT_COMMIT and w >= 0 and before is not None and self.committed[w] and not before[w]
                and w not in getattr(self, "authority", set())):
            regs = self._regs(org); t = self.mem_action.get(w, a)
            for v in np.flatnonzero(self.carved & self.committed):
                v = int(v)
                if v != w and self.mem_action.get(v) == t and v not in getattr(self, "authority", set()):
                    th = self._theta_merge(org, regs, int(self.n_acc[w]), int(self.n_acc[v]))
                    if _key_overlap(org, regs, w, v) >= th:
                        self._free_register(org, v); self.merged = getattr(self, "merged", 0) + 1
        return a, r



class V010z3(V010z2):
    """(26) D48d (seed 106, B cues 26/28/29): each cue has its OWN register in formation (~95% of its presentations), but
    the register answers the same wrong actions for all 96 presentations (reward rate 2-8%; cue 28, rule 0, answered 1 on
    80/96). Failure depresses the register, yet the output stays pulled to a similar A cue's action. Canon ELIMINATION
    (REVISION_2026-07-22: never retry a failed action) applied only to revising registers. It now applies to every
    register IN FORMATION: the actions that failed since its last success are excluded from its choice. A success or a
    recycle clears the set, and a full set (all actions failed) restarts it."""

    def _eliminated(self, w):
        t = getattr(self, "tried", {}).get(int(w))
        return t if t else None

    def episode(self, org, cue_idx, cue, mask, world, reward_fn):
        if not hasattr(self, "tried"):
            self.tried = {}
        regs = self._regs(org)
        w_pre, _ = L2.TwoSystemV092.address(self, org, cue, mask, regs)
        if w_pre >= 0 and not self.carved[w_pre]:
            self.tried.pop(int(w_pre), None)                            # fresh / recycled register: nothing tried yet
        forming = w_pre >= 0 and not self.committed[w_pre] and w_pre not in getattr(self, "revising", {})
        a, r = V010z2.episode(self, org, cue_idx, cue, mask, world, reward_fn)
        w = getattr(self, "_last_w", -1)
        if forming and w == w_pre:
            if r or self.committed[w]:
                self.tried.pop(int(w), None)
            else:
                t = self.tried.setdefault(int(w), set()); t.add(int(a))
                if len(t) >= len(world.action_codes):
                    self.tried[int(w)] = set()
                self.eliminations = getattr(self, "eliminations", 0) + 1
        return a, r



class V010z4(V010z3):
    """(27) D50b (untuned seed 110 never revised). Register 5 holds the old answer; its CUSUM went 1.10, 1.79, 2.30, 2.71,
    3.04 and then reset to 0 when it was rewarded for the NEW action. Two departures from the gate that
    EvidenceGatedRevision proves:
    (a) the increment log(1/eps) was re-estimated INSIDE the failure run, so each failure raised eps and shrank the next
        increment. The theorem's increment is constant: eps is now FROZEN at the start of each run (pre-run counts),
        for the reopen, authority and identity-surprise statistics;
    (b) a reward for a DIFFERENT action reset the statistic. With one rewarded action per cue, that reward is evidence the
        remembered action would have failed: it now ADDS the increment, and at log(1/alpha) the register supersedes
        to the rewarded action directly (verified clear-and-rewrite, authority, identity bind)."""

    def _run_eps(self, w):
        if not hasattr(self, "eps_run"):
            self.eps_run = {}
        if self.cus.get(w, 0.0) == 0.0 or w not in self.eps_run:
            self.eps_run[w] = (self.c_fails.get(w, 0) + 1.0) / (self.c_trials.get(w, 0) + 2.0)
        return self.eps_run[w]

    def _id_eps(self, X):
        if not hasattr(self, "id_eps_run"):
            self.id_eps_run = {}
        if self.id_cus.get(X, 0.0) == 0.0 or X not in self.id_eps_run:      # pre-run counts (this contradiction excluded)
            self.id_eps_run[X] = (self.id_fail[X] - 1 + 1.0) / (self.id_tr[X] - 1 + 2.0)
        return self.id_eps_run[X]

    def episode(self, org, cue_idx, cue, mask, world, reward_fn):
        if not hasattr(self, "mem_action"):
            self.cus, self.c_trials, self.c_fails, self.mem_action = {}, {}, {}, {}
        regs = self._regs(org)
        w_pre, _ = L2.TwoSystemV092.address(self, org, cue, mask, regs)
        km_pre = self._last_match
        was_c = w_pre >= 0 and self.committed is not None and bool(self.committed[w_pre])
        t = self.mem_action.get(w_pre) if w_pre >= 0 else None
        if w_pre >= 0:
            self._decay_cus(w_pre)
        cus_before = self.cus.get(w_pre, 0.0) if w_pre >= 0 else 0.0
        eps_before = getattr(self, "eps_run", {}).get(w_pre) if cus_before > 0 else None
        a, r = V010z3.episode(self, org, cue_idx, cue, mask, world, reward_fn)
        w = getattr(self, "_last_w", -1)
        if was_c and w == w_pre and r and t is not None and a != t and self.committed[w] and km_pre >= self._evidence_match_floor(w):
            eps = eps_before if eps_before is not None else (self.c_fails.get(w, 0) + 1.0) / (self.c_trials.get(w, 0) - 1 + 2.0)
            eps = self._floor_eps(eps)
            self.cus[w] = cus_before + np.log(1.0 / max(eps, 1e-6))
            if not hasattr(self, "eps_run"):
                self.eps_run = {}
            self.eps_run[w] = eps
            if self.cus[w] >= np.log(1.0 / self.ALPHA) and self._confirm_change(w):
                self.cus[w] = 0.0
                n_s = getattr(self, "surprise_supersedes", 0)
                self._surprise_grant(org, w, a, cue, mask, world, t)
                if getattr(self, "surprise_supersedes", 0) > n_s:
                    self._reliable_rewrite(org, w, a, cue, mask, world.action_codes)
                    self._id_update(cue[0], mask[0], a)
                    pid = self._proto_of(cue[0], mask[0])
                    if pid is not None:
                        U, _ = self._id_unit()
                        self.id_bind_vec = getattr(self, "id_bind_vec", []) + [(U[pid].copy(), int(w))]
                self.other_success_grants = getattr(self, "other_success_grants", 0) + 1
        return a, r

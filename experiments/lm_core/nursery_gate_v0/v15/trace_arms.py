"""d204: register life-cycle trace for the near-copy suite. Wraps any V4-read arm (training and answers unchanged: the
wrapper only observes) and records
  * per TRAINING episode: clock, the presented cue's identity (nearest cue code), the routed register, the answer and
    reward, and every register-state change it caused (carve, commit, uncommit, action change, free) plus counter
    increments (demoted, released, strong_changes, superseded, merged, ...);
  * per EVALUATION presentation (respond with every cue at once): the identity, answer, truth, read branch (store /
    register / novel), the drive-argmax register with its commit state and memory action (as diag_arms, d199).
Output: JSON at $TRACE_OUT, rewritten at each evaluation call. `trace_report.py` classifies each lost A cue."""
import json
import os
import sys
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import gated_read as GR2  # noqa: E402
from commit_arms import phys_committed  # noqa: E402
from index_value_arms import store_claims  # noqa: E402

_COUNTERS = ("demoted", "released", "strong_changes", "superseded", "surprise_supersedes", "merged", "cusum_reopens",
             "retired", "iv_units", "dup_freed", "recycled", "split_room_recycles", "split_room_releases",
             "untested_protects", "protected_failures", "early_demotes", "commit_rekeys")


def _ident(world, cue, mask):
    codes = np.asarray(world.cue_codes)
    u = np.where(mask, np.exp(1j * cue), 0.0)
    return int(np.abs(np.exp(-1j * codes) @ u).argmax())


class LifecycleTraceMixin:
    def _trace_state(self):
        ma = dict(getattr(self, 'mem_action', {}) or {})
        cnt = {k: int(getattr(self, k, 0) or 0) for k in _COUNTERS}
        return (np.asarray(self.carved, bool).copy(), np.asarray(self.committed, bool).copy(), ma, cnt,
                {int(k): len(v) for k, v in (getattr(self, 'splits', {}) or {}).items()},
                dict(getattr(self, 'split_reg', {}) or {}))

    def episode(self, org, cue_idx, cue, mask, world, reward_fn):
        if self.frozen or self.committed is None:
            return super().episode(org, cue_idx, cue, mask, world, reward_fn)
        before = self._trace_state()
        a, r = super().episode(org, cue_idx, cue, mask, world, reward_fn)
        try:
            after = self._trace_state()
            ev = []
            c0, k0, m0, n0, s0, sr0 = before
            c1, k1, m1, n1, s1, sr1 = after
            for v in np.flatnonzero((c0 != c1) | (k0 != k1)):
                v = int(v)
                if c1[v] and not c0[v]:
                    ev.append(["carve", v])
                if c0[v] and not c1[v]:
                    ev.append(["free", v])
                if k1[v] and not k0[v]:
                    ev.append(["commit", v, m1.get(v)])
                if k0[v] and not k1[v] and c1[v]:
                    ev.append(["uncommit", v])
            for v in set(m0) | set(m1):
                if m0.get(v) != m1.get(v):
                    ev.append(["act", int(v), m0.get(v), m1.get(v)])
            for k in _COUNTERS:
                if n1[k] != n0[k]:
                    ev.append(["n", k, n1[k] - n0[k]])
            for v, ln in s1.items():
                if ln != s0.get(v, 0):
                    ev.append(["split", int(v), ln])
            for key, tgt in sr1.items():
                if sr0.get(key) != tgt:
                    ev.append(["split_tgt", int(key[0]), int(key[1]), int(tgt)])
            rec = getattr(self, '_trace_ep', None)
            if rec is None:
                rec = self._trace_ep = []
            w = int(getattr(self, '_last_w', -1) if getattr(self, '_last_w', None) is not None else -1)
            rec.append([int(self.clock), _ident(world, cue[0], mask[0]), w, int(a), int(bool(r)), ev])
        except Exception as e:  # observing must never change the run
            self._trace_err = repr(e)
        return (a, r)

    def respond(self, org, cue_idx, cue, mask, world, reps=1, rng=None):
        out = super().respond(org, cue_idx, cue, mask, world, reps=reps, rng=rng)
        path = os.environ.get("TRACE_OUT")
        try:
            C, M = np.repeat(np.atleast_2d(cue), reps, 0), np.repeat(np.atleast_2d(mask), reps, 0)
            if C.shape[0] < 12:
                return out
            bit = self.committed
            phys = phys_committed(org, self, world.action_codes, self.COMMIT_ACT)
            drv = GR2.register_drive(org, self, C, M)
            try:
                self.committed = phys
                claim, _ = store_claims(org, self, C, M, self.DI_KW)
            finally:
                self.committed = bit
            com = np.asarray(self.carved, bool) & phys
            q = (drv >= self.DI_KW["theta"]) & com[None, :]
            known = q.any(1)
            codes = np.asarray(world.cue_codes)
            U = np.where(M, np.exp(1j * C), 0.0)
            ident = np.abs(U @ np.exp(-1j * codes).T).argmax(1)
            ma = getattr(self, 'mem_action', {}) or {}
            rows = []
            for i in range(C.shape[0]):
                b = int(np.argmax(drv[i]))
                rows.append([int(ident[i]), int(np.atleast_1d(out)[i]), int(world.rule[int(ident[i])]),
                             "store" if claim[i] else ("register" if known[i] else "novel"), b,
                             round(float(drv[i, b]), 3), bool(phys[b]), ma.get(b), int(q[i].sum())])
            ev = getattr(self, '_trace_eval', [])
            ev.append({"clock": int(self.clock), "rows": rows,
                       "regs": {int(v): [bool(self.carved[v]), bool(self.committed[v]), ma.get(int(v)),
                                         int(self.n_acc[v])] for v in range(len(self.carved))}})
            self._trace_eval = ev
            if path:
                blob = {"episodes": getattr(self, '_trace_ep', []), "evals": ev,
                        "sets": {k: [int(x) for x in v] for k, v in world.sets.items()},
                        "rule": {int(k): int(v) for k, v in world.rule.items()},
                        "err": getattr(self, '_trace_err', None)}
                with open(path + ".tmp", "w") as fh:
                    json.dump(blob, fh)
                os.replace(path + ".tmp", path)
        except Exception as e:  # observing must never change the run
            if path:
                with open(path + ".err", "w") as fh:
                    fh.write(repr(e))
        return out


from combined_arms import EvidenceLeversU3  # noqa: E402
from address_arms import ExcessAddressEvidenceLeversU3  # noqa: E402
from separation_arms import NearGuardIndexValueU3  # noqa: E402


class TraceEvidenceLeversU3(LifecycleTraceMixin, EvidenceLeversU3):
    """d196 traced."""


class TraceExcessAddressU3(LifecycleTraceMixin, ExcessAddressEvidenceLeversU3):
    """d203 traced."""


class TraceNearGuardU3(LifecycleTraceMixin, NearGuardIndexValueU3):
    """d192 traced."""


from combined_arms import DupFreeEvidenceLeversU3  # noqa: E402


class TraceDupFreeU3(LifecycleTraceMixin, DupFreeEvidenceLeversU3):
    """d202 traced."""



class IdentityTraceMixin:
    """d207: what does the identity test see? At every _two_class_p call, record the register, the look, the nearest
    cue code of each OWN observation and each counted FAILURE (identity by |sum u conj(e^{i code})|), their matches to
    the true code of the register's majority cue, and the returned (p, D). Output: JSON at $TRACE_OUT (rewritten at
    each call). Observes only (the statistic is computed by the arm as before)."""

    def episode(self, org, cue_idx, cue, mask, world, reward_fn):
        self._id_world = world
        return super().episode(org, cue_idx, cue, mask, world, reward_fn)

    def _two_class_p(self, own, fails, rng):
        p, d = super()._two_class_p(own, fails, rng)
        try:
            world = getattr(self, '_id_world', None)
            if world is not None:
                codes = np.exp(-1j * np.asarray(world.cue_codes))          # (n_cues, 16)
                def ident(U):
                    M = np.abs(np.asarray(U) @ codes.T)                   # unit_obs rows are masked phasors
                    return M.argmax(1).tolist(), np.round(M.max(1) / np.maximum((np.abs(np.asarray(U)) > 0).sum(1), 1), 3).tolist()
                io, mo = ident(own)
                jf, mf = ident(fails)
                rec = getattr(self, '_id_trace', [])
                rec.append({"clock": int(self.clock), "w": int(getattr(self, '_id_w', -1)), "n_own": len(io), "k": len(jf),
                            "own_cues": io, "own_match": mo, "fail_cues": jf, "fail_match": mf,
                            "p": round(float(p), 4), "D": round(float(d), 4)})
                self._id_trace = rec
                path = os.environ.get("TRACE_OUT")
                if path:
                    with open(path + ".tmp", "w") as fh:
                        json.dump(rec, fh)
                    os.replace(path + ".tmp", path)
        except Exception as e:  # observing must never change the run
            self._id_trace_err = repr(e)
        return p, d

    def _confirm_change(self, w):
        self._id_w = int(w)
        return super()._confirm_change(w)


class TraceIdDupFreeU3(IdentityTraceMixin, DupFreeEvidenceLeversU3):
    """d202 with the identity-test observer."""



from address_arms import ContinuousIdentityU3  # noqa: E402


class CIDiagMixin(IdentityTraceMixin):
    """d218: diagnosis of d217 (continuous identity) on the revision suite. Records (i) every identity test with the
    cue identities of own observations and failures (IdentityTraceMixin), (ii) every purity split with the cue
    identities of the majority and the minority, and (iii) at each evaluation a register census: commit state, action,
    n_acc, own-observation cue identities, and for every committed same-action pair the key overlap against the merge
    tier. Writes everything to $TRACE_OUT at each evaluation. Observes only."""

    def _ci_ident(self, U):
        world = getattr(self, '_id_world', None)
        if world is None or not len(U):
            return []
        codes = np.exp(-1j * np.asarray(world.cue_codes))
        return np.abs(np.asarray(U) @ codes.T).argmax(1).tolist()

    def _ci_purity_split(self, w):
        own_before = list(getattr(self, 'own_list', {}).get(w) or [])
        before = int(getattr(self, 'ci_purity_splits', 0) or 0)
        super()._ci_purity_split(w)
        if int(getattr(self, 'ci_purity_splits', 0) or 0) > before:
            after = list(getattr(self, 'own_list', {}).get(w) or [])
            keep_ids = set(id(o) for o in after)
            maj = [o for o in own_before if id(o) in keep_ids]
            mino = [o for o in own_before if id(o) not in keep_ids]
            rec = getattr(self, '_ci_split_log', [])
            rec.append({"clock": int(self.clock), "w": int(w), "n": len(own_before),
                        "majority_cues": self._ci_ident(maj), "minority_cues": self._ci_ident(mino)})
            self._ci_split_log = rec

    def respond(self, org, cue_idx, cue, mask, world, reps=1, rng=None):
        out = super().respond(org, cue_idx, cue, mask, world, reps=reps, rng=rng)
        path = os.environ.get("TRACE_OUT")
        try:
            if path and np.atleast_2d(cue).shape[0] * reps >= 12:
                regs = self._regs(org)
                ma = getattr(self, 'mem_action', {}) or {}
                own = getattr(self, 'own_list', {}) or {}
                census = {}
                for v in range(len(self.carved)):
                    if not bool(self.carved[v]):
                        continue
                    census[v] = {"committed": bool(self.committed[v]), "action": ma.get(v), "n_acc": int(self.n_acc[v]),
                                 "own_cues": self._ci_ident(own.get(v, []) or [])}
                pairs = []
                com = [v for v in census if census[v]["committed"]]
                for i, a in enumerate(com):
                    for b in com[i + 1:]:
                        if ma.get(a) is not None and ma.get(a) == ma.get(b):
                            pairs.append([a, b, round(float(LV.key_overlap(org, regs, a, b)), 4),
                                          round(float(self._ci_theta(org, regs, int(self.n_acc[a]), int(self.n_acc[b]))), 4)])
                ev = getattr(self, '_ci_census', [])
                ev.append({"clock": int(self.clock), "census": census, "same_action_pairs": pairs})
                self._ci_census = ev
                blob = {"identity_tests": getattr(self, '_id_trace', []), "purity_splits": getattr(self, '_ci_split_log', []),
                        "census": ev}
                with open(path + ".tmp", "w") as fh:
                    json.dump(blob, fh)
                os.replace(path + ".tmp", path)
        except Exception as e:
            if path:
                with open(path + ".err", "w") as fh:
                    fh.write(repr(e))
        return out


import learner_v015 as LV  # noqa: E402


class CIDiagU3(CIDiagMixin, ContinuousIdentityU3):
    """d217 with the d218 diagnosis."""

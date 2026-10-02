"""TwoSystemV08: v0.7's two-system learner with the v0.8 ADDRESSING changes (dev; see ../v08/DESIGN.md).

Only two behaviours differ from learners_2s.TwoSystemEP (the episode below is v0.7's, copied, with the two marked edits):
  1. theta_new is a constructor argument calibrated on dev seeds 101-108 (probe A2: 0.60, not v0.7's 0.50).
  2. RECONSOLIDATION GATE: a committed register is reopened (uncommitted, output bonds depressed, archive entries
     invalidated) only when the failing presentation matched it with confidence >= theta_protect. A failure on an
     ambiguous match (theta_new <= match < theta_protect) is logged and writes nothing: a possible misroute may not
     damage another cue's memory (Lean: a collision cannot be repaired downstream, so it must not be written).
Instrumentation (never used for decisions): the true cue that carved each register, and per-presentation
(cue, register, match, familiar, owner) records, so misroutes can be counted directly.
"""

from __future__ import annotations

import contextlib
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path[:0] = [os.path.join(os.path.dirname(HERE), "two_system"), os.path.join(os.path.dirname(HERE), "w1"),
                os.path.dirname(HERE)]

import numpy as np  # noqa: E402

from learners_2s import TwoSystemEP, organ_off  # noqa: E402
from learners_w1 import STEPS  # noqa: E402
from organism_w1 import L, decode, init_state, langevin  # noqa: E402


class TwoSystemV08(TwoSystemEP):
    def __init__(self, theta_protect=0.70, proto=False, proto_cap=32, **kw):
        super().__init__(**kw)
        self.theta_protect = theta_protect
        self.use_proto, self.proto_cap = proto, proto_cap   # v0.8: LITERAL prototype keys for the address decision
        self.proto = np.zeros((16, 16), dtype=np.complex128)   # register -> running mean of observed masked cue phasors
        self.proto_n = np.zeros(16, dtype=int)
        self.protected_failures = 0
        self._last_match = 0.0
        self.owner = {}                       # register -> cue that carved it (instrumentation only)
        self.addr_log = []                    # (cue, register, match, familiar, owner)
        self.match_log = []                   # (cue, match to its own register(s) or None, best match to others)
        self._matches = {}

    def address(self, org, cue, mask, regs):
        carved = np.flatnonzero(self.carved)
        self._last_match = 0.0
        self._matches = {}
        if carved.size:
            m = np.array([self.key_match(org, cue, mask, regs[w]) for w in carved])
            self._last_match = float(m.max())
            self._matches = {int(w): float(x) for w, x in zip(carved, m)}
        return super().address(org, cue, mask, regs)

    def key_match(self, org, cue, mask, units):
        if not self.use_proto:
            return super().key_match(org, cue, mask, units)
        m = (int(units[0]) - 32) // len(units)
        u = np.where(mask[0], np.exp(1j * cue[0]), 0.0)
        p = self.proto[m]
        return float(np.abs(np.vdot(p, u)) / (np.linalg.norm(p) * np.linalg.norm(u) + 1e-12))

    def _proto_write(self, w, cue, mask, init):
        u = np.where(mask[0], np.exp(1j * cue[0]), 0.0)
        if init:
            self.proto[w], self.proto_n[w] = u, 1
        else:
            n = min(self.proto_n[w], self.proto_cap - 1)
            self.proto[w] = (n * self.proto[w] + u) / (n + 1)
            self.proto_n[w] += 1

    def _instrument(self, cue_idx, w, familiar, cue=None, mask=None):
        if w >= 0 and not familiar and not self.carved[w]:
            self.owner[w] = int(cue_idx)
            if self.use_proto and cue is not None:
                self._proto_write(w, cue, mask, init=True)
        self.addr_log.append((int(cue_idx), int(w), round(self._last_match, 4), bool(familiar), self.owner.get(w, -1)))
        own = [r for r, c in self.owner.items() if c == int(cue_idx) and r in self._matches]
        self.match_log.append((int(cue_idx), max((self._matches[r] for r in own), default=None),
                               max((x for r, x in self._matches.items() if r not in own), default=None)))

    def addressing_summary(self):
        fam = [e for e in self.addr_log if e[3]]
        mis = [e for e in fam if e[4] != e[0]]
        return {"presentations": len(self.addr_log), "familiar": len(fam), "misroutes": len(mis),
                "misroute_rate": round(len(mis) / max(1, len(fam)), 4), "protected_failures": self.protected_failures,
                "registers_carved": int(self.carved.sum()), "recycled": int(self.recycled)}

    def episode(self, org, cue_idx, cue, mask, world, reward_fn):
        regs = self._regs(org)
        if self.last_use is None:
            self.last_use = np.zeros(len(regs), dtype=int)
        self.clock += 1
        codes = world.action_codes
        B = self.reps
        cue_b, mask_b = np.repeat(cue, B, axis=0), np.repeat(mask, B, axis=0)
        if self.frozen:
            a = int(np.bincount(self.respond(org, cue_idx, cue_b, mask_b, world, rng=org.rng), minlength=4).argmax())
            r = bool(reward_fn(a))
            self.log.append((int(cue_idx), a, int(r), -3, 0))
            return a, r
        w, familiar = self.address(org, cue, mask, regs)
        self._instrument(cue_idx, w, familiar, cue, mask)
        if w < 0:                                               # every register committed and the cue is novel
            q = np.zeros(org.N)
            q[org.body.hidden] -= self.quench
            free, _ = langevin(init_state(org.rng, B, org.N), org, org.rng, STEPS, cue_b, mask_b, mu_extra=q)
            a = int(np.bincount(decode(free[:, L], codes), minlength=4).argmax())
            r = bool(reward_fn(a))
            if r:
                self._archive(cue, mask, a, -1)
            self.log.append((int(cue_idx), a, int(r), -1, int(self.committed.sum())))
            return a, r
        self.last_use[w] = self.clock
        mu_extra = self.engage(org, regs, w)
        if familiar or not self.arbitrate or org.T is None:
            ctx = organ_off(org) if (familiar and self.arbitrate) else contextlib.nullcontext()
            with ctx:
                free, _ = langevin(init_state(org.rng, B, org.N), org, org.rng, STEPS, cue_b, mask_b, mu_extra=mu_extra)
        else:                                                   # novel: the slow system proposes (w is fresh, silent) ...
            free, _ = langevin(init_state(org.rng, B, org.N), org, org.rng, STEPS, cue_b, mask_b, mu_extra=mu_extra)
            th = np.angle(free[:, L])
            conf = float(np.abs(np.mean(np.exp(1j * (th[:, None, :] - codes[None, :, :])), axis=2)).max(axis=1).mean())
            if conf < self.tau_conf:                            # ... only when it is confident; otherwise explore
                with organ_off(org):                            # (dev probe 4: organ confidence on trained cues has
                    free, _ = langevin(init_state(org.rng, B, org.N), org, org.rng, STEPS, cue_b, mask_b,
                                       mu_extra=mu_extra)       #  median 0.96, on novel random cues 0.72-0.74)
                self.explored += 1
            else:
                self.proposed += 1
        a = int(np.bincount(decode(free[:, L], codes), minlength=4).argmax())
        r = bool(reward_fn(a))
        if r and self.use_proto:                                 # v0.8: prototypes learn only from rewarded answers
            self._proto_write(w, cue, mask, init=False)
        was_committed = bool(self.committed[w])
        if not was_committed:
            self.crm_key(org, free, regs[w], w)
            self.carved[w] = True
        if r:
            if not was_committed:
                self._archive(cue, mask, a, w)
                self.streak[w] += 1
                if self.streak[w] >= self.commit_streak:
                    self.committed[w] = True
                else:
                    with organ_off(org):
                        self.write(org, free, regs[w], cue_b, mask_b, codes[a], +1.0, mu_extra)
        else:
            if was_committed and self._last_match < self.theta_protect:
                self.protected_failures += 1                     # v0.8: an AMBIGUOUS match may not reconsolidate a
                self.log.append((int(cue_idx), a, int(r), 2, int(self.committed.sum())))   # committed register
                return a, r
            if was_committed:                                    # an established rule failed: reconsolidation boundary
                self.archive = [e for e in self.archive
                                if not (e["reg"] == w and self._cue_cos(e["cue"], e["mask"], cue[0], mask[0]) >= self.theta_new)]
            self.committed[w] = False
            self.streak[w] = 0
            self.depress(org, regs[w], free)
        self.log.append((int(cue_idx), a, int(r), 0 if familiar else 1, int(self.committed.sum())))
        return a, r



# ---- v0.8 read policies (arbitration dev, probe B1) -------------------------------------------------------------
# Every policy reads the SAME stored state; none merges storage. exclusive = v0.7; none = every pathway active in one
# settle (v0.7's no-arbitration ablation); vote and graded settle the two pathways SEPARATELY (register-only for the
# best-matching register with the organ off; organ-only with the registers quenched) and combine their decoded scores.

def _mouth_scores(fin, codes):
    th = np.angle(fin[:, L])
    return np.abs(np.mean(np.exp(1j * (th[:, None, :] - codes[None, :, :])), axis=2))


def _respond_policy(self, org, cue_idx, cue, mask, world, reps=1, rng=None):
    pol = getattr(self, "read_policy", "exclusive")
    if pol == "exclusive" or self.committed is None or not self.arbitrate:
        return TwoSystemEP.respond(self, org, cue_idx, cue, mask, world, reps=reps, rng=rng)
    codes = world.action_codes
    rng = org.rng if rng is None else rng
    cue_r = np.repeat(np.atleast_2d(cue), reps, axis=0)
    mask_r = np.repeat(np.atleast_2d(mask), reps, axis=0)
    if pol == "none":
        return decode(org.settle(cue_r, mask_r, rng=rng)[:, L], codes)
    regs = self._regs(org)
    carved = np.flatnonzero(self.carved)
    n = cue_r.shape[0]
    best, mbest = np.full(n, -1), np.zeros(n)
    if carved.size:
        for i in range(n):
            m = np.array([self.key_match(org, cue_r[i:i + 1], mask_r[i:i + 1], regs[w]) for w in carved])
            best[i], mbest[i] = carved[int(m.argmax())], m.max()
    w0 = init_state(rng, n, org.N)
    q = np.zeros(org.N)
    q[org.body.hidden] -= self.quench
    fin_o, _ = langevin(w0, org, rng, org.phys.query_steps, cue_r, mask_r, mu_extra=q)
    s_o = _mouth_scores(fin_o, codes)
    s_r = np.zeros_like(s_o)
    has = best >= 0
    for w in np.unique(best[has]):
        rows = np.flatnonzero(best == w)
        with organ_off(org):
            fin_r, _ = langevin(w0[rows], org, rng, org.phys.query_steps, cue_r[rows], mask_r[rows],
                                mu_extra=self.engage(org, regs, w))
        s_r[rows] = _mouth_scores(fin_r, codes)
    if pol == "vote":                                   # the more confident pathway answers (per presentation)
        use_r = has & (s_r.max(axis=1) > s_o.max(axis=1))
        return np.where(use_r, s_r.argmax(axis=1), s_o.argmax(axis=1))
    if pol == "vote_fam":                               # a strongly familiar register answers; otherwise vote
        strong = has & (mbest >= getattr(self, "theta_protect", 0.70))
        use_r = strong | (has & (s_r.max(axis=1) > s_o.max(axis=1)))
        return np.where(use_r, s_r.argmax(axis=1), s_o.argmax(axis=1))
    if pol == "graded":                                 # familiarity-weighted blend of the two decoded score vectors
        lo, hi = getattr(self, "graded_lo", 0.35), getattr(self, "graded_hi", 0.65)
        g = np.clip((mbest - lo) / (hi - lo), 0.0, 1.0) * has
        return np.argmax(g[:, None] * s_r + (1.0 - g)[:, None] * s_o, axis=1)
    raise ValueError(pol)


TwoSystemV08.respond = _respond_policy


# ---- v0.8 sleep options (G2 dev, probe C2) -----------------------------------------------------------------------
# replay_balance: "register" (v0.7) or "cluster": archived LITERAL cues (observed sites only) are grouped offline by
#   average-linkage similarity >= cluster_theta, and replay is balanced over clusters (sleep-time pattern separation; it
#   uses only the organism's own archive, never cue identity).
# renoise_kappa: None (v0.7: replay the stored sample) or a von Mises concentration: each replay jitters the stored phases
#   at the OBSERVED sites and drops a further fraction renoise_drop of them (masked sites are never used).
# commit_tol: the cold commit accepts a sleep when archive accuracy falls by at most commit_tol (v0.7: 0.0).
from learners_2s import STEPS as _STEPS  # noqa: E402
from organism_w1 import project_T, triple_moments  # noqa: E402


def _clusters(archive, theta):
    U = np.stack([np.where(e["mask"], np.exp(1j * e["cue"]), 0.0) for e in archive])
    U = U / np.maximum(np.linalg.norm(U, axis=1, keepdims=True), 1e-12)
    S = np.abs(U.conj() @ U.T)
    groups = [[i] for i in range(len(archive))]
    while len(groups) > 1:
        best, pair = -1.0, None
        for a in range(len(groups)):
            for b in range(a + 1, len(groups)):
                v = S[np.ix_(groups[a], groups[b])].mean()
                if v > best:
                    best, pair = v, (a, b)
        if best < theta:
            break
        a, b = pair
        groups[a] = groups[a] + groups[b]
        del groups[b]
    return groups


def _sleep_clusters(self):
    """Offline sleep-time clusters of the archive. With cluster_by_action, entries with different rewarded actions are
    never merged: every archived entry was rewarded, so different rewarded actions mean different stimuli."""
    th = getattr(self, "cluster_theta", 0.42)
    if getattr(self, "cluster_by_action", False):
        out = []
        for a in sorted({e["action"] for e in self.archive}):
            grp = [e for e in self.archive if e["action"] == a]
            out += [[grp[i] for i in g] for g in _clusters(grp, th)]
        return out
    return [[self.archive[i] for i in g] for g in _clusters(self.archive, th)]


def _sleep_v08(self, org, world):
    if self.frozen or self.replay == "none" or org.T is None or not self.archive:
        return
    codes = world.action_codes
    before = self.slow_accuracy(org, codes)
    T0 = org.T.copy()
    srng = np.random.default_rng(int(org.rng.integers(2**63)))
    q = np.zeros(org.N)
    q[org.body.hidden] -= self.quench
    phys, B = org.phys, self.reps
    if getattr(self, "replay_balance", "register") in ("cluster", "prototype"):
        buckets = _sleep_clusters(self)
        n_min = getattr(self, "n_min", 1)                     # v0.9 D4: consolidate only well-sampled clusters
        if n_min > 1:
            buckets = [g for g in buckets if len(g) >= n_min]
            self.n_eligible_log = getattr(self, "n_eligible_log", []) + [len(buckets)]
            if not buckets:
                self.sleep_log.append((False, None, None, len(self.archive)))
                return
        if self.replay_balance == "prototype":               # GENERATIVE replay: one consolidated literal prototype per
            protos = []                                      # cluster (mean phasor over its observed sites), replayed
            for g in buckets:                                # with fresh world-like noise and masking below
                U = np.stack([np.where(e["mask"], np.exp(1j * e["cue"]), 0.0) for e in g])
                seen = np.stack([e["mask"] for e in g]).any(axis=0)
                acts = np.bincount([e["action"] for e in g], minlength=4)
                protos.append([{"cue": np.angle(U.sum(axis=0)), "mask": seen, "action": int(acts.argmax()),
                                "reg": -2, "proto": True}])
            buckets = protos
    else:
        by_reg = {}
        for e in self.archive:
            by_reg.setdefault(e["reg"], []).append(e)
        buckets = [by_reg[k] for k in sorted(by_reg)]
    kap, drop = getattr(self, "renoise_kappa", None), getattr(self, "renoise_drop", 0.25)
    self.n_buckets_log = getattr(self, "n_buckets_log", []) + [len(buckets)]
    for _ in range(self.s_replay):
        bucket = buckets[int(srng.integers(len(buckets)))]
        e = bucket[int(srng.integers(len(bucket)))]
        act = e["action"] if self.replay == "own" else int(srng.integers(4))
        cue, mask = e["cue"].copy(), e["mask"].copy()
        if e.get("proto"):                                   # prototype replay: world-like fresh noise (kappa 4) and a
            cue = (cue + srng.vonmises(0.0, getattr(self, "proto_kappa", 4.0), size=cue.shape) + np.pi) % (2 * np.pi) - np.pi
            obs = np.flatnonzero(mask)                         # fresh 1/3 mask over the sites the organism has observed
            k = int(round(obs.size / 3))
            if k and obs.size - k >= 2:
                mask[srng.choice(obs, size=k, replace=False)] = False
        elif kap is not None:
            cue = (cue + srng.vonmises(0.0, kap, size=cue.shape) + np.pi) % (2 * np.pi) - np.pi
            obs = np.flatnonzero(mask)
            k = int(round(drop * obs.size))
            if k and obs.size - k >= 2:
                mask[srng.choice(obs, size=k, replace=False)] = False
        cue_b, mask_b = np.repeat(cue[None, :], B, axis=0), np.repeat(mask[None, :], B, axis=0)
        tgt = np.repeat(codes[act][None, :], B, axis=0)
        free, _ = langevin(init_state(srng, B, org.N), org, srng, _STEPS, cue_b, mask_b, mu_extra=q)
        seed = int(srng.integers(2**63))
        _, s_to = langevin(free, org, np.random.default_rng(seed), _STEPS, cue_b, mask_b, tgt, +self.nu,
                           phys.ep_burn_in, phys.ep_samples, phys.ep_stride, mu_extra=q)
        _, s_aw = langevin(free, org, np.random.default_rng(seed), _STEPS, cue_b, mask_b, tgt, -self.nu,
                           phys.ep_burn_in, phys.ep_samples, phys.ep_stride, mu_extra=q)
        dT = (triple_moments(s_to) - triple_moments(s_aw)) / (2.0 * self.nu)
        Tn = org.T + self.eta_T * dT
        thr = self.kappa_T * np.abs(org.T).mean(axis=1, keepdims=True)
        mag = np.abs(Tn)
        Tn = np.where(mag > thr, Tn * (1.0 - thr / np.maximum(mag, 1e-300)), 0.0)
        org.T = project_T(Tn, org.t_cap, org.t_scope)
    after = self.slow_accuracy(org, codes)
    accepted = after >= before - getattr(self, "commit_tol", 0.0)
    if not accepted:
        org.T = T0
    self.sleep_log.append((bool(accepted), before, after, len(self.archive)))


TwoSystemV08.sleep = _sleep_v08

"""Nursery organism learner v0.15: the v0.14 dev candidate (V014q3k) as ONE flat class, with five fixes.

Built by v15/make_v015.py from learner_v015_exact.py, which v15/make_readable.py built from learner_flat.py, which
v15/flatten.py generated from learners_v014_dev.V014q3k.
- There is no learner inheritance. Each method `<name>__<Layer>` is one legacy layer; the layer names match
  v14/MECHANISMS_V014q3k.md.
- With every fix flag off (class NurseryV015Legacy) the learner replays V014q3k EXACTLY, step by step, on recorded
  bandit, similar14 and capacity runs (v15/equivalence/).

Fixes (each a class flag on NurseryV015; v14/DESIGN.md "Mechanism inventory and verified bugs", "Body legality"):
  FIX_RECURRENCE   a register's recurrence interval is logged ONCE per episode, at the core address, with the true
                   interval. The legacy eviction gate ran about 12x per episode (wrapper peeks) and logged repeats and
                   zeros, which halved the stale threshold.
  FIX_CONSOL_KEYS  consolidated memories are keyed by a running counter. The legacy `len(consol)` key collided with a
                   live memory after any revocation.
  FIX_ALPHA_LOOKS  the identity decision looks only at failures 3, 4, 5 (alpha 0.002 each) and 6 (0.044), so an
                   evidence run spends exactly 0.05 (PermutationTest.organism_split_schedule_le). The legacy rule
                   could also look at k = 2.
  T_ROW_CAP        every write to the triad organ T (sleep EP replay, least-squares refit, rule organ T_rule) caps
                   each output unit's sum |T_i,:| at 1.10. Derivation: the clamp drives |w_P| to a_P with
                   a_P^3 - a_P = 96 (a_P = 4.68); keeping |w_L| <= a* = amp_max / 2 = 3 against a triad drive
                   rowsum * a_P^2 requires rowsum <= (a*^3 - a*) / a_P^2 = 1.10. The legacy refit drove the row sum
                   to about 21, and the amplitude clip then bound in every settle (legality/body_legality.py, L4).
  FIX_DISCONNECT   a settle that should be the slow store alone DISCONNECTS all hidden units, as the read path
                   always did: the T path, the release test, sleep acceptance, the nearest-memory read and the EP
                   replay into T. Before, these only quenched them, and quenched registers leak (D59d). The
                   encoding-mode key settle is gated like every other engaged settle.

Integration flags (off on NurseryV015, on in NurseryV015R; v15/DESIGN.md section 4):
  REENGAGE_CONSOL  prediction error re-engages the fast system at once; the identity decision only settles the slow
                   store. A register newly engaged for a stimulus that a consolidated memory claims is LINKED to it.
                   When the memory's own action fails (on the slow store or on a linked register), the stimulus is due
                   a register: the eviction gate offers it a stale one or a release instead of the slow store, and
                   the register runs in revising mode with every failed action excluded (first success commits). A
                   linked register's episodes are evidence for the memory's k = 6 identity decision (successes with
                   another action and own-action failures add evidence, own-action successes reset it): 'changed'
                   revokes the consolidated memory, 'near' keeps it with the near-copy centroid. A linked register
                   is not released while the decision is pending, and the nearest-memory read sees its centroid.
  SPLIT_INHERIT    a split register starts with the split memory's failed action eliminated and keeps it eliminated
                   until it commits; reads route through splits as episodes do (address__V014a).
  LINK_REVOKES     (default True) a linked register's 'changed' verdict revokes the consolidated memory. False: the
                   verdict ends the link and KEEPS the memory, because the register already answers the stimulus and
                   the read margin arbitrates (d116: the default 'changed' revoked a near-copy's original, similar14
                   seed 102). Linked evidence can then only add a near-copy centroid.
  READ_EXCESS      the nearest-memory read compares each memory's match to the stimulus MINUS the L1-law expected
                   match of a fresh member to a centroid of that memory's size, S(n) = f R^2 / sqrt(1/n + (1 - 1/n)
                   f R^2) (S_law; theta_join is built on it). The slow store answers only if its excess beats every
                   register's by READ_MARGIN. Without it a consolidated centroid of 8 examples (S = 0.664) beats a
                   young register's centroid of 3 (S = 0.610) by more than the 0.05 margin for the SAME stimulus
                   (d117 seed 104: register right, reads from T wrong).
  PERM_N           relabelings of the identity test (two_class_p). Legacy 199 makes the smallest p 0.005, above the
                   early looks' 0.002: those looks can never split (PermutationTest.organism_early_looks_dead). 1999
                   puts the floor at 0.0005 (organism_schedule_attainable_1999). Same statistic, vectorised.
  SPLIT_EXCESS     episode routing through a split compares m - S(n) of the register's own centroid (n = its own
                   successes) and of the split centroid (n = the failures that formed it), as READ_EXCESS does for
                   reads. Raw matches favour the larger own list (S(32) = 0.694 vs S(6) = 0.65), so splits rarely
                   routed (per_cue 16 smoke: 0 routes after a split).
  IDENTITY2        the two-sided identity decision (v15/DESIGN.md section 5). A destructive "same stimulus, rule
                   changed" call (overwrite a register in place, revoke a consolidated memory, retire prototypes and
                   registers near the stimulus) needs POSITIVE evidence: the L1 statistic (mean match of the failures
                   to the memory's own centroid) must be implausibly high for a near-copy of overlap <= 0.9
                   (results/l1_near_tables.npz, identity_tables.py), at the same per-look levels as the split side.
                   Split when the permutation test rejects "same"; otherwise UNDECIDED: at the register's last look the
                   old memory is DEMOTED to the slow store (its examples, action and centroid become a consolidated
                   memory, linked to the register, which re-keys and revises), and the decision continues on the linked
                   evidence up to 16 failures (looks 3, 4, 5, 6, 9, 12, 16; levels 0.002 x 3, 0.011 x 4 on each side),
                   ending in 'keep' if still undecided. Retiring prototypes or registers near a stimulus happens only
                   after a positive 'changed' (single-event surprise grants and undecided revisions retire nothing).
                   Near-copy exclusion in _consol_best is size-aware. d119 traces: every lost similar14 A cue died by
                   one of these single-event or default-'changed' paths.
  IDENTITY2_FULL   (with IDENTITY2) also gates the prototype retirement of a revising register's first success (missed
                   in d119: a re-engaged near-copy register still retired the original's prototypes, similar14 102).
  FIX_REPURPOSE    a register handed to a new stimulus (recycled, released, retired, merged, or a new split target)
                   starts clean: own successes, own examples, failure run, CUSUM and trial counts, recurrence interval,
                   ambiguity record, revising set, splits and links of its previous owner are dropped. Legacy kept them
                   (only release cleared the own lists), so a recycled register's read centroid, identity test and
                   CUSUM mixed two stimuli (d119 trace, similar14 102: A cue 2 read through S cue 34's register).
  REPURPOSE_V2     FIX_REPURPOSE without its d121 bug: a register that has just been allocated as a split target keeps
                   the split mapping pointing at it. d121 erased that mapping on allocation, so split routing never
                   stuck (similar14 101: 10 splits, 3 routes).
  UNDECIDED_SPLIT  (with IDENTITY2) an undecided register-path decision at the last look SPLITS (the original keeps its
                   register, the failing stimulus gets a split register) instead of demoting the original to the slow
                   store: the d122 traces show T answering near-copy originals with the near-copy's action (a smooth
                   triad map blurs overlap-0.8 stimuli), while registers keep them apart. Cost: an undecided genuine
                   change is split, not revised.
  NEAR_RELEASE_GUARD  the eviction gate never releases, to make room for a stimulus, a memory whose stimulus that
                   newcomer is a near-copy of (own centroid match >= theta_new). The release test checks that T answers
                   the memory NOW; once the near-copy is learned next to it, T (a smooth triad map) blurs the two
                   (d124 trace, similar14 102: A cue 2 released for S cue 32, then answered with S cue 32's action).
  REENGAGE_PROVISIONAL  (d117, rejected) the re-engaged register commits with read authority but none of the
                   supersede machinery. It also skips the supersede writes, so weakly written registers answer reads
                   (capacity registers-only 0.43-0.53)."""
import os, sys
_V09 = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'v09')
sys.path.insert(0, _V09)
import suites_v013  # noqa: F401,E402  (path setup for the W1 body modules)
import numpy as np  # noqa: E402
import math  # noqa: E402
import organism_w1  # noqa: E402

settle_raw = organism_w1.langevin


def settle_gated(*args, mu_extra=None, **kw):
    """The v0.11 gated-engagement settle: when mu_extra names gate_units, those hidden units are DISCONNECTED
    (their coupling rows and columns zeroed) for this settle and restored afterwards; otherwise settle_raw."""
    gu = getattr(mu_extra, 'gate_units', None)
    if gu is None:
        return settle_raw(*args, mu_extra=mu_extra, **kw)
    org = args[1]
    C0 = org.C; C = C0.copy(); C[gu, :] = 0.0; C[:, gu] = 0.0; org.C = C
    try:
        return settle_raw(*args, mu_extra=np.asarray(mu_extra), **kw)
    finally:
        org.C = C0

from learners_2s import L, STEPS, decode, init_state, pair_moments, project  # noqa: E402
from learners_v010_dev import P95_OTHER, _R1 as R1, _key_overlap as key_overlap, organ_off  # noqa: E402
from learners_v011_dev import GatedMu, c_tau  # noqa: E402
from learners_v012_dev import V012b  # noqa: E402
import learners_v012_dev as _b_learners_v012_dev  # noqa: E402
_m__l91 = _b_learners_v012_dev._L91
N_PROTO_MAX = _m__l91.N_PROTO_MAX
# The L1 law's observed-site overlap f follows Lean (Foundation/Rung0_Substrate/MaskOverlap.lean, w1_overlap_fraction):
# a fresh W1 observation sees on average exactly 11/16 of a presentation's 11 observed sites. Runs up to commit
# 03b92a4e3 used the earlier estimate f = 2/3 (learners_v091.F_OBS); to reproduce them set F_SITE = 2 / 3 and
# THETA_STAR = learners_v091.THETA_STAR (S_law and theta_join read F_SITE when called).
F_SITE = 11.0 / 16.0
THETA_STAR = 0.5 * (np.sqrt(np.pi / (4 * _m__l91.D_SITES)) + F_SITE * R1 ** 2)


def S_law(n):
    """L1 law: the expected match of a fresh observation to the normalized sum of n observations of its stimulus,
    S(n) = f R^2 / sqrt(1/n + (1 - 1/n) f R^2)."""
    n = max(int(n), 1)
    return F_SITE * R1 ** 2 / np.sqrt(1.0 / n + (1.0 - 1.0 / n) * F_SITE * R1 ** 2)


def theta_join(n):
    """L1-law size-aware join threshold: the midpoint of the other-cue tail and S(n)."""
    return 0.5 * (P95_OTHER + S_law(n))
from learners_v013_dev import _coherent_units as coherent_units  # noqa: E402
from learners_v014_dev import _IU as IU, _JU as JU, _project_T as project_T, two_class_p  # noqa: E402
from learners_v091 import unit_obs  # noqa: E402
import learners_v091 as _b_learners_v091  # noqa: E402
_m_lv = _b_learners_v091.LV
mouth_scores = _m_lv._mouth_scores
from learners_v092 import K_REPLAY, body_drive, cgp_organ, site_reliability  # noqa: E402
import learners_v092 as _b_learners_v092  # noqa: E402
_m_lv = _b_learners_v092.LV
_sleep_v08 = _m_lv._sleep_v08
from learners_w1 import triple_moments  # noqa: E402

_NEAR = {}


def _near_tables():
    """L1 statistic under the near-copy hypothesis (overlap 0.9), per (own n, failures k); identity_tables.py."""
    if not _NEAR:
        z = np.load(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'results', 'l1_near_tables.npz'))
        _NEAR.update({key: z[key] for key in z.files})
    return _NEAR


class NurseryV015:
    """The v0.15 learner; see the module docstring. NurseryV015Legacy (all fixes off) equals V014q3k exactly."""
    FIX_RECURRENCE = True
    FIX_CONSOL_KEYS = True
    FIX_ALPHA_LOOKS = True
    T_ROW_CAP = 1.10
    FIX_DISCONNECT = True
    REENGAGE_CONSOL = False
    SPLIT_INHERIT = False
    REENGAGE_PROVISIONAL = False
    LINK_REVOKES = True
    READ_EXCESS = False
    PERM_N = None
    SPLIT_EXCESS = False
    IDENTITY2 = False
    IDENTITY2_FULL = False
    FIX_REPURPOSE = False
    REPURPOSE_V2 = False
    UNDECIDED_SPLIT = False
    NEAR_RELEASE_GUARD = False

    def _reset_register_state(self, w):
        """FIX_REPURPOSE: drop every per-register record of register w's previous stimulus."""
        w = int(w)
        for dd in ('own_list', 'own_raw', 'run_list', 'cus', 'cus_t', 'c_trials', 'c_fails', 'eps_run', 'iv', 'last_route',
                   'amb_fail', 'amb_last', 'revising', 'tried', 'splits', 'split_n', 'cons_link', 'link_u', 'split_inherit'):
            dct = getattr(self, dd, None)
            if isinstance(dct, dict):
                dct.pop(w, None)
        sr = getattr(self, 'split_reg', None)
        fresh = self.REPURPOSE_V2 and getattr(self, '_fresh_split_tgt', None) == w
        if isinstance(sr, dict):                         # REPURPOSE_V2: keep the mapping that just made w a split target
            for key in [k for k, t in sr.items() if k[0] == w or (t == w and not fresh)]:
                sr.pop(key, None)
        self._fresh_split_tgt = None
        self.repurposed = getattr(self, 'repurposed', 0) + 1
    CONS_LOOKS = {3: 0.002, 4: 0.002, 5: 0.002, 6: 0.011, 9: 0.011, 12: 0.011, 16: 0.011}

    def _l1_stat(self, own, fails):
        """L1 identity statistic: mean match of the failures to the normalised own centroid (L1Law)."""
        c = np.sum(own, axis=0)
        c = c / max(np.linalg.norm(c), 1e-12)
        return float(np.mean(np.abs(np.stack(fails) @ c.conj())))

    def _near_p(self, n, k, t):
        """P(T >= t) for failures from a near-copy of overlap 0.9 (upper tail; tables from identity_tables.py)."""
        tab = _near_tables()
        x = tab[f"n{min(max(int(n), 3), 32)}_k{min(max(int(k), 3), 16)}"]
        return float((1 + len(x) - np.searchsorted(x, t, side='left')) / (len(x) + 1))

    def _may_retire(self, w):
        """IDENTITY2: retirements near a stimulus only after a positive 'changed' decision for register w."""
        return (not self.IDENTITY2) or int(w) in getattr(self, 'strong_rev', set())

    def _maybe_demote(self, org, w):
        if self.IDENTITY2 and getattr(self, '_reopen_demote', None) == int(w):
            self._reopen_demote = None
            self._demote(org, w)

    def _demote(self, org, w):
        """IDENTITY2, undecided at the register's last look: before register w is overwritten, its memory moves to the
        slow store as a consolidated memory (own examples, action, centroid; the own observations and the failures so
        far are kept for the identity decision, which continues on the linked register's evidence). The register
        re-keys (n_acc = 0) and revises for the failing stimulus."""
        w = int(w)
        t = getattr(self, 'mem_action', {}).get(w)
        ex = [e for e in getattr(self, 'own_raw', {}).get(w, []) if t is not None and e[2] == t]
        own = list(getattr(self, 'own_list', {}).get(w, []))
        if t is None or len(ex) < 3 or len(own) < 3:
            return
        self.consol = getattr(self, 'consol', {})
        k = getattr(self, '_consol_next', max(self.consol, default=-1) + 1)
        self._consol_next = k + 1
        c = np.sum(own, axis=0)
        c = c / max(np.linalg.norm(c), 1e-12)
        self.consol[k] = {'ex': [(e[0].copy(), e[1].copy(), int(e[2])) for e in ex], 'action': int(t), 'from_reg': w,
                          'centroid': c, 'clock': int(self.clock), 'own_u': [u.copy() for u in own],
                          'fail_u': [u.copy() for u in self._fails(w)], 'demoted': True}
        for dd in ('own_list', 'own_raw', 'run_list'):
            getattr(self, dd, {}).pop(w, None)
        self.n_acc[w] = 0
        if self.REENGAGE_CONSOL:
            self.cons_link = getattr(self, 'cons_link', {})
            self.link_u = getattr(self, 'link_u', {})
            self.cons_link[w] = k
            self.link_u[w] = []
            self._cons_fail_add(k, t)
        self.demoted = getattr(self, 'demoted', 0) + 1

    def _two_class_p(self, O, F, rng):
        """The identity test: two_class_p's statistic and Monte Carlo p-value; PERM_N relabelings (None: legacy 199,
        the original implementation)."""
        if self.PERM_N is None:
            return two_class_p(O, F, rng)
        X = np.concatenate([O, F])
        P = np.abs(X.conj() @ X.T)
        lab = np.r_[np.zeros(len(O), bool), np.ones(len(F), bool)]
        L = np.stack([lab] + [rng.permutation(lab) for _ in range(self.PERM_N)])
        A, Bm = ((~L).astype(float), L.astype(float))
        na, nb = (A.sum(1), Bm.sum(1))
        caa = (np.einsum('bi,ij,bj->b', A, P, A) - na) / (na * (na - 1))
        cbb = np.where(nb > 1, (np.einsum('bi,ij,bj->b', Bm, P, Bm) - nb) / np.maximum(nb * (nb - 1), 1), caa)
        stat = 0.5 * (caa + cbb) - np.einsum('bi,ij,bj->b', A, P, Bm) / (na * nb)
        return (float((1 + np.sum(stat[1:] >= stat[0])) / (self.PERM_N + 1)), float(stat[0]))

    def _read_centroids(self):
        """READ_EXCESS: (centroid, sample count) of every committed register: its own successes and, for a linked
        register, every stimulus it was engaged for."""
        own = getattr(self, 'own_list', {}) or {}
        link = getattr(self, 'link_u', {}) if self.REENGAGE_CONSOL else {}
        out = []
        for w in np.flatnonzero(self.carved & self.committed):
            for U in (own.get(int(w)), link.get(int(w))):
                if U:
                    c = np.sum(U, axis=0)
                    n = np.linalg.norm(c)
                    if n > 1e-12:
                        out.append((c / n, len(U)))
        return out

    # ---- v0.15 integration: prediction error re-engages the fast system ----------------------------------------
    def _link_register(self, w, cue, mask):
        """REENGAGE_CONSOL: a register newly engaged (not familiar) for a stimulus that a consolidated memory claims is
        linked to that memory. If the memory's own action has already failed, the register revises from the start."""
        self.cons_link = getattr(self, 'cons_link', {})
        self.link_u = getattr(self, 'link_u', {})
        m, ck = self._consol_best(cue, mask)
        if ck is None or m < self.theta_new:
            self.cons_link.pop(int(w), None)
            self.link_u.pop(int(w), None)
            return
        self.cons_link[int(w)] = ck
        self.link_u[int(w)] = []
        failed = getattr(self, 'cons_fail', {}).get(ck)
        if self.REENGAGE_PROVISIONAL:
            getattr(self, 'provisional', set()).discard(int(w))
        if failed:
            self.revising[int(w)] = set(self.revising.get(int(w), set())) | set(failed)
            self.reengaged = getattr(self, 'reengaged', 0) + 1
            if self.REENGAGE_PROVISIONAL:
                self.provisional = getattr(self, 'provisional', set()) | {int(w)}

    def _cons_fail_add(self, ck, a):
        """Action a failed on consolidated memory ck's stimulus (once every action has failed, start over)."""
        self.cons_fail = getattr(self, 'cons_fail', {})
        f = self.cons_fail.setdefault(ck, set())
        f.add(int(a))
        if len(f) >= len(self._codes):
            self.cons_fail[ck] = {int(a)}

    def _cons_resolved(self, ck):
        """The identity decision on consolidated memory ck is taken: drop its failures and links. True when a live
        register was linked to it (that register now holds the stimulus, so no `revoked` entry is needed)."""
        getattr(self, 'cons_fail', {}).pop(ck, None)
        link = getattr(self, 'cons_link', {})
        ws = [w for w, k in link.items() if k == ck]
        for w in ws:
            link.pop(w, None)
            getattr(self, 'link_u', {}).pop(w, None)
        return any(bool(self.carved[w]) for w in ws)

    def _pending_links(self):
        """Registers linked to a consolidated memory whose identity decision is pending (not released meanwhile)."""
        cons, fail = (getattr(self, 'consol', {}) or {}, getattr(self, 'cons_fail', {}))
        return {int(w) for w, ck in getattr(self, 'cons_link', {}).items() if ck in cons and ck in fail}

    def _link_centroids(self):
        """Read-path centroids of committed linked registers: the mean of every stimulus they were engaged for."""
        out = []
        for w, U in getattr(self, 'link_u', {}).items():
            if U and self.carved[w] and self.committed[w]:
                c = np.sum(U, axis=0)
                n = np.linalg.norm(c)
                if n > 1e-12:
                    out.append(c / n)
        return out

    def _link_evidence(self, cue, mask, w, a, r):
        """REENGAGE_CONSOL: a linked register's episode is evidence for its consolidated memory's identity decision,
        exactly as the slow-store episode's is (_noreg_episode): another action succeeding or the memory's own action
        failing adds the stimulus to fail_u; the own action succeeding resets it. The first own-action failure turns
        a forming register into a revising one."""
        link = getattr(self, 'cons_link', {})
        if w not in link:
            return
        ck = link[w]
        cons = getattr(self, 'consol', {}) or {}
        if ck not in cons or not self.carved[w]:
            link.pop(w, None)
            self.link_u.pop(w, None)
            return
        d = cons[ck]
        t = int(d['action'])
        u = unit_obs(cue[0], mask[0])
        self.link_u[w] = (self.link_u.get(w, []) + [u.copy()])[-self.OWN_KEEP:]
        d.setdefault('fail_u', [])
        if a == t and r:
            d['fail_u'] = []
            return
        if not r:
            if a == t or ck in getattr(self, 'cons_fail', {}):
                self._cons_fail_add(ck, a)
            if a != t:
                return
            if not self.committed[w] and w not in self.revising:
                self.revising[w] = set(self.tried.pop(w, set())) | set(self.cons_fail[ck])
                self.reengaged = getattr(self, 'reengaged', 0) + 1
                if self.REENGAGE_PROVISIONAL:
                    self.provisional = getattr(self, 'provisional', set()) | {int(w)}
        d['fail_u'].append(u.copy())
        verdict = self._cons_decide(d, np.random.default_rng([int(self.clock), int(ck), 115]))
        if verdict == 'near':
            c = np.sum(d['fail_u'], axis=0)
            d.setdefault('nc', []).append(c / max(np.linalg.norm(c), 1e-12))
            d['fail_u'] = []
            self.cons_near = getattr(self, 'cons_near', 0) + 1
            self._cons_resolved(ck)
        elif verdict == 'keep':
            self.cons_kept = getattr(self, 'cons_kept', 0) + 1
            self._cons_resolved(ck)
        elif verdict == 'changed':
            if self.REENGAGE_PROVISIONAL or not self.LINK_REVOKES:
                d['fail_u'] = []
                self.cons_kept = getattr(self, 'cons_kept', 0) + 1
            else:
                del cons[ck]
                self.reconsolidated = getattr(self, 'reconsolidated', 0) + 1
            self._cons_resolved(ck)

    def _after_core(self, org, cue, mask, a, r):
        """After a register episode: split-register elimination (SPLIT_INHERIT), linked-register evidence
        (REENGAGE_CONSOL)."""
        w = getattr(self, '_last_w', -1)
        routed = getattr(self, '_split_routed', None)
        self._split_routed = None
        if w < 0:
            return
        inh = getattr(self, 'split_inherit', {})
        if self.SPLIT_INHERIT and w in inh:
            if self.committed[w] or not self.carved[w]:
                inh.pop(w, None)
            elif w not in self.revising:
                t = set(self.tried.get(w, set()))
                if routed == w:                                    # V010z3 keyed this episode on the pre-route register
                    t = set() if r else t | {int(a)}
                t |= inh[w]
                self.tried[w] = t if len(t) < len(self._codes) else set(inh[w])
        if self.REENGAGE_CONSOL:
            self._link_evidence(cue, mask, w, a, r)

    def _split_reads(self, org, cue, mask, world, reps, rng, base):
        """SPLIT_INHERIT: a read routes through a split as an episode does (address__V014a): when the nearest register
        has split centroids and the cue matches one better than the register's own centroid, the committed split
        register answers."""
        sp_all, sr = (getattr(self, 'splits', {}) or {}, getattr(self, 'split_reg', {}) or {})
        carved = np.flatnonzero(self.carved) if self.committed is not None else np.zeros(0, int)
        if not sp_all or not sr or not carved.size:
            return base
        rng = org.rng if rng is None else rng
        C, M = (np.repeat(np.atleast_2d(cue), reps, 0), np.repeat(np.atleast_2d(mask), reps, 0))
        regs = self._regs(org)
        codes = world.action_codes
        own = getattr(self, 'own_list', {}) or {}
        B = self.reps
        for i in range(C.shape[0]):
            km = [self.key_match(org, C[i:i + 1], M[i:i + 1], regs[v]) for v in carved]
            w = int(carved[int(np.argmax(km))])
            if max(km) < self.theta_new or not sp_all.get(w) or not own.get(w):
                continue
            u = unit_obs(C[i], M[i])
            c = np.sum(own[w], axis=0)
            c = c / max(np.linalg.norm(c), 1e-12)
            ms = [abs(np.vdot(s, u)) for s in sp_all[w]]
            j = int(np.argmax(ms))
            tgt = sr.get((w, j))
            if ms[j] <= abs(np.vdot(c, u)) or tgt is None or tgt == w or not (self.carved[tgt] and self.committed[tgt]):
                continue
            with organ_off(org):
                fin, _ = settle_gated(init_state(rng, B, org.N), org, rng, org.phys.query_steps, np.repeat(C[i:i + 1], B, 0), np.repeat(M[i:i + 1], B, 0), mu_extra=self.engage(org, regs, tgt))
            base[i] = int(mouth_scores(fin, codes).mean(0).argmax())
            self.split_reads = getattr(self, 'split_reads', 0) + 1
        return base

    # ---- v0.15 helpers -----------------------------------------------------------------------------------------
    def _cap_T_rows(self, T):
        """Scale down each output row of a triad tensor whose sum |T_i,:| exceeds T_ROW_CAP (see FIX notes)."""
        if T is None or self.T_ROW_CAP is None:
            return T
        rs = np.abs(T).sum(axis=1, keepdims=True)
        return np.where(rs > self.T_ROW_CAP, T * (self.T_ROW_CAP / np.maximum(rs, 1e-300)), T)

    def _settle_store_only(self, w0, org, rng, steps, cue, mask, *a, **kw):
        """The slow store answering alone. FIX_DISCONNECT: all hidden units disconnected (and quenched), as the read
        path does; legacy: hidden units only quenched."""
        q = np.zeros(org.N); q[org.body.hidden] -= self.quench
        if not self.FIX_DISCONNECT:
            return settle_raw(w0, org, rng, steps, cue, mask, *a, mu_extra=q, **kw)
        H = np.arange(org.N)[org.body.hidden]
        C0 = org.C; C = C0.copy(); C[H, :] = 0; C[:, H] = 0; org.C = C
        try:
            return settle_raw(w0, org, rng, steps, cue, mask, *a, mu_extra=q, **kw)
        finally:
            org.C = C0

    def _sleep_ep_replay(self, org, world):
        """The sleep EP replay into T (legacy learners_v08._sleep_v08, register-balanced branch; the cluster,
        prototype and renoise options are unset for this learner), with T_ROW_CAP and FIX_DISCONNECT applied."""
        if self.frozen or self.replay == 'none' or org.T is None or (not self.archive):
            return
        assert getattr(self, 'replay_balance', 'register') not in ('cluster', 'prototype') and getattr(self, 'renoise_kappa', None) is None
        codes = world.action_codes
        before = self.slow_accuracy(org, codes)
        T0 = org.T.copy()
        srng = np.random.default_rng(int(org.rng.integers(2 ** 63)))
        phys, B = (org.phys, self.reps)
        by_reg = {}
        for e in self.archive:
            by_reg.setdefault(e['reg'], []).append(e)
        buckets = [by_reg[k] for k in sorted(by_reg)]
        self.n_buckets_log = getattr(self, 'n_buckets_log', []) + [len(buckets)]
        for _ in range(self.s_replay):
            bucket = buckets[int(srng.integers(len(buckets)))]
            e = bucket[int(srng.integers(len(bucket)))]
            act = e['action'] if self.replay == 'own' else int(srng.integers(4))
            cue, mask = (e['cue'].copy(), e['mask'].copy())
            cue_b, mask_b = (np.repeat(cue[None, :], B, axis=0), np.repeat(mask[None, :], B, axis=0))
            tgt = np.repeat(codes[act][None, :], B, axis=0)
            free, _ = self._settle_store_only(init_state(srng, B, org.N), org, srng, STEPS, cue_b, mask_b)
            seed = int(srng.integers(2 ** 63))
            _, s_to = self._settle_store_only(free, org, np.random.default_rng(seed), STEPS, cue_b, mask_b, tgt, +self.nu,
                                              phys.ep_burn_in, phys.ep_samples, phys.ep_stride)
            _, s_aw = self._settle_store_only(free, org, np.random.default_rng(seed), STEPS, cue_b, mask_b, tgt, -self.nu,
                                              phys.ep_burn_in, phys.ep_samples, phys.ep_stride)
            dT = (triple_moments(s_to) - triple_moments(s_aw)) / (2.0 * self.nu)
            Tn = org.T + self.eta_T * dT
            thr = self.kappa_T * np.abs(org.T).mean(axis=1, keepdims=True)
            mag = np.abs(Tn)
            Tn = np.where(mag > thr, Tn * (1.0 - thr / np.maximum(mag, 1e-300)), 0.0)
            org.T = self._cap_T_rows(project_T(Tn, org.t_cap, org.t_scope))
        after = self.slow_accuracy(org, codes)
        accepted = after >= before - getattr(self, 'commit_tol', 0.0)
        if not accepted:
            org.T = T0
        self.sleep_log.append((bool(accepted), before, after, len(self.archive)))

    """Flattened V014q3k: 123 method versions; MRO had 56 classes."""

    # _absorb: version of V013d [v09/learners_v013_dev.py:152]
    def _absorb__V013d(self):
        self.P_unit, self.theta_fam = coherent_units(self.P_sum, self.P_mem, self.P_act, self.K_MIN)

    # _all_say: version of V010v [v09/learners_v010_dev.py:819]
    def _all_say__V010v(self, org, c1, m1, regs, w, codes, t):
        B = self.reps
        with organ_off(org):
            fin, _ = settle_gated(init_state(org.rng, B, org.N), org, org.rng, org.phys.query_steps, np.repeat(c1, B, 0), np.repeat(m1, B, 0), mu_extra=self.engage(org, regs, w))
        return bool((mouth_scores(fin, codes).argmax(1) == t).all())

    # _archive: version of TwoSystemEP [two_system/learners_2s.py:180]
    def _archive__TwoSystemEP(self, cue, mask, a, w):
        self.archive.append({'cue': cue[0].copy(), 'mask': mask[0].copy(), 'action': int(a), 'reg': int(w)})
        if len(self.archive) > self.n_arch:
            self.archive.pop(0)

    # _authority_episode: version of V010w [v09/learners_v010_dev.py:927]
    def _authority_episode__V010w(self, org, cue_idx, cue, mask, world, reward_fn, w, t):
        regs = self._regs(org)
        codes = world.action_codes
        B = self.reps
        cue_b, mask_b = (np.repeat(cue, B, 0), np.repeat(mask, B, 0))
        self.clock += 1
        self.last_use[w] = self.clock
        mu = self.engage(org, regs, w)
        with organ_off(org):
            free, _ = settle_gated(init_state(org.rng, B, org.N), org, org.rng, STEPS, cue_b, mask_b, mu_extra=mu)
        a = int(np.bincount(decode(free[:, L], codes), minlength=4).argmax())
        r = bool(reward_fn(a))
        if r:
            self._proto_update(cue[0], mask[0], a)
        elif a != t:
            n = 0
            self._sup_target = t
            while n < self.SUPERSEDE_BUDGET and self._register_says(org, cue_b, mask_b, regs, w, codes) != t:
                with organ_off(org):
                    f2, _ = settle_gated(init_state(org.rng, B, org.N), org, org.rng, STEPS, cue_b, mask_b, mu_extra=mu)
                    self.write(org, f2, regs[w], cue_b, mask_b, codes[t], +1.0, mu)
                n += 1
            self.recall_fixes = getattr(self, 'recall_fixes', 0) + 1
        elif self._last_match < self._evidence_match_floor(w):
            self.protected_failures += 1
        else:
            eps = self._run_eps(w)
            self.cus[w] = self.cus.get(w, 0.0) + np.log(1.0 / max(eps, 1e-06))
            if self.cus[w] >= np.log(1.0 / self.ALPHA) and self._confirm_change(w):
                self.cus[w] = 0.0
                self.cusum_reopens = getattr(self, 'cusum_reopens', 0) + 1
                self._maybe_demote(org, w)
                self.archive = [e for e in self.archive if not (e['reg'] == w and e['action'] == t)]
                self.committed[w] = False
                self.streak[w] = 0
                self.revising[w] = {a}
                self.authority.discard(w)
                self.auth_action.pop(w, None)
                self.depress(org, regs[w], free)
            else:
                self.protected_failures += 1
        self._last_w = w
        self.log.append((int(cue_idx), a, int(r), 3, int(self.committed.sum())))
        return (a, r)

    # _best_identity: version of V010x [v09/learners_v010_dev.py:979]
    def _best_identity__V010x(self, cue, mask):
        if not getattr(self, 'I_sum', None):
            return None
        u = unit_obs(cue[0], mask[0])
        sims = [abs(np.vdot(p / max(np.linalg.norm(p), 1e-12), u)) for p in self.I_sum]
        i = int(np.argmax(sims))
        return i if sims[i] >= theta_join(len(self.I_mem[i])) else None

    # _clear_outputs: version of V010j [v09/learners_v010_dev.py:568]
    def _clear_outputs__V010j(self, org, w):
        regs = self._regs(org)
        u = regs[w]
        Lx = np.arange(org.N)[L]
        C = org.C.copy()
        C[np.ix_(u, Lx)] = 0.0
        C[np.ix_(Lx, u)] = 0.0
        org.C = C

    # _coarse_proto_of: version of V010e [v09/learners_v010_dev.py:366]
    def _coarse_proto_of__V010e(self, cue, mask):
        if self.P_unit is None or not len(self.P_sum):
            return None
        s = np.abs(self.P_unit.conj() @ unit_obs(cue, mask))
        i = int(s.argmax())
        return i if s[i] >= self.theta_fam else None

    # _coarse_update: version of V012d [v09/learners_v012_dev.py:183]
    def _coarse_update__V012d(self, cue, mask, a):
        u = unit_obs(cue, mask)
        best, bi = (-1.0, -1)
        for i, (p, pa) in enumerate(zip(self.P_sum, self.P_act)):
            if pa == a:
                s = abs(np.vdot(p / max(np.linalg.norm(p), 1e-12), u))
                if s > best:
                    best, bi = (s, i)
        ph = np.where(mask, np.exp(1j * cue), 0.0)
        if best >= THETA_STAR:
            self.P_sum[bi] = self.P_sum[bi] + u
            self.P_mem[bi].append(u)
            self.P_ph[bi] = self.P_ph[bi] + ph
            self.P_cnt[bi] = self.P_cnt[bi] + mask.astype(int)
            return
        if len(self.P_sum) >= N_PROTO_MAX:
            single = [i for i, m in enumerate(self.P_mem) if len(m) < self.K_MIN]
            if not single:
                self.proto_dropped = getattr(self, 'proto_dropped', 0) + 1
                return
            i = single[0]
            for L in (self.P_sum, self.P_act, self.P_mem, self.P_ph, self.P_cnt):
                del L[i]
            self.proto_replaced = getattr(self, 'proto_replaced', 0) + 1
        self.P_sum.append(u.copy())
        self.P_act.append(a)
        self.P_mem.append([u])
        self.P_ph.append(ph.copy())
        self.P_cnt.append(mask.astype(int).copy())

    # _confirm_change: version of V014h [v09/learners_v014_dev.py:795]
    def _confirm_change__V014h(self, w):
        own = getattr(self, 'own_list', {}).get(w, [])
        if len(own) < 3:
            return True
        fails = self._fails(w)
        k = len(fails)
        if self.FIX_ALPHA_LOOKS and k < 3:                   # no look before failure 3: 3 x 0.002 + 0.044 = 0.05
            self.misroute_defers = getattr(self, 'misroute_defers', 0) + 1
            return False
        late = k >= self.K_REV
        a = self.ALPHA_LATE if late else self.ALPHA_EARLY
        rng = np.random.default_rng([int(self.clock), int(w), 102])
        p, d = self._two_class_p(np.stack(own), np.stack(fails), rng)
        self.sep_checks = getattr(self, 'sep_checks', []) + [(int(w), k, len(own), round(p, 3), round(d, 4), bool(late))]
        if p <= a:
            c = np.sum(fails, axis=0)
            c = c / max(np.linalg.norm(c), 1e-12)
            self.splits = getattr(self, 'splits', {})
            self.splits.setdefault(int(w), []).append(c)
            if self.SPLIT_EXCESS:
                self.split_n = getattr(self, 'split_n', {})
                self.split_n.setdefault(int(w), []).append(len(fails))
            self.splits_made = getattr(self, 'splits_made', 0) + 1
            self.cus[w] = 0.0
            getattr(self, 'run_list', {}).pop(w, None)
            self.authority = getattr(self, 'authority', set()) | {int(w)}
            return False
        if self.IDENTITY2:                                   # two-sided: positive evidence of the same stimulus
            pn = self._near_p(len(own), k, self._l1_stat(own, fails))
            self.near_checks = getattr(self, 'near_checks', []) + [(int(w), k, len(own), round(pn, 4), bool(late))]
            if pn <= a:
                self.strong_rev = getattr(self, 'strong_rev', set()) | {int(w)}
                self.strong_changes = getattr(self, 'strong_changes', 0) + 1
                return True
            if not late:
                self.misroute_defers = getattr(self, 'misroute_defers', 0) + 1
                return False
            if self.UNDECIDED_SPLIT:                         # undecided: keep the original in its register; the failing
                c = np.sum(fails, axis=0)                    # stimulus gets a split register (T blurs near-copies)
                c = c / max(np.linalg.norm(c), 1e-12)
                self.splits = getattr(self, 'splits', {})
                self.splits.setdefault(int(w), []).append(c)
                if self.SPLIT_EXCESS:
                    self.split_n = getattr(self, 'split_n', {})
                    self.split_n.setdefault(int(w), []).append(len(fails))
                self.splits_made = getattr(self, 'splits_made', 0) + 1
                self.undecided_splits = getattr(self, 'undecided_splits', 0) + 1
                self.cus[w] = 0.0
                getattr(self, 'run_list', {}).pop(w, None)
                self.authority = getattr(self, 'authority', set()) | {int(w)}
                return False
            self._reopen_demote = int(w)                     # undecided: revise, demoting the old memory first
            return True
        if not late:
            self.misroute_defers = getattr(self, 'misroute_defers', 0) + 1
            return False
        return True

    # _cons_decide: version of V014q2 [v09/learners_v014_dev.py:1216]
    def _cons_decide__V014q2(self, d, rng):
        own = np.stack([unit_obs(e[0], e[1]) for e in d['ex']])
        F = np.stack(d['fail_u'])
        k = len(F)
        if k < 3:
            return None
        if self.IDENTITY2:                                   # two-sided, longer horizon (CONS_LOOKS)
            own = np.stack(d['own_u']) if d.get('own_u') else own
            lv = self.CONS_LOOKS.get(k)
            if k > max(self.CONS_LOOKS):
                d['fail_u'] = []
                return 'keep'
            if lv is None:
                return None
            p, _ = self._two_class_p(own, F, rng)
            pn = self._near_p(len(own), k, self._l1_stat(own, F))
            self.cons_checks = getattr(self, 'cons_checks', []) + [(k, round(p, 4), round(pn, 4))]
            if p <= lv:
                return 'near'
            if pn <= lv:
                return 'changed'
            if k == max(self.CONS_LOOKS):
                d['fail_u'] = []
                return 'keep'
            return None
        late = k >= self.K_REV
        p, _ = self._two_class_p(own, F, rng)
        self.cons_checks = getattr(self, 'cons_checks', []) + [(k, round(p, 3), bool(late))]
        if p <= (self.ALPHA_LATE if late else self.ALPHA_EARLY):
            return 'near'
        return 'changed' if late else None

    # _consol_best: version of V014q2 [v09/learners_v014_dev.py:1206]
    def _consol_best__V014q2(self, cue, mask):
        m, k = self._consol_best__V014n(cue, mask)
        if k is None or m < self.theta_new:
            return (m, k)
        u = unit_obs(cue[0], mask[0])
        if self.IDENTITY2:                                   # size-aware: a near-copy centroid of k failures vs 8 examples
            mc = m - S_law(len(self.consol[k]['ex']))
            for c in self.consol[k].get('nc', []):
                if abs(np.vdot(c, u)) - S_law(self.K_REV) > mc:
                    return (0.0, None)
            return (m, k)
        for c in self.consol[k].get('nc', []):
            if abs(np.vdot(c, u)) > m:
                return (0.0, None)
        return (m, k)

    # _consol_best: version of V014n [v09/learners_v014_dev.py:920]
    def _consol_best__V014n(self, cue, mask):
        cons = getattr(self, 'consol', {}) or {}
        if not cons:
            return (0.0, None)
        u = unit_obs(cue[0], mask[0])
        best, bk = (0.0, None)
        for k, d in cons.items():
            c = d.get('centroid')
            if c is not None:
                m = abs(np.vdot(c, u))
                if m > best:
                    best, bk = (m, k)
        return (best, bk)

    # _contested: version of V014p [v09/learners_v014_dev.py:1106]
    def _contested__V014p(self):
        ns = getattr(self, 'near_seen', {}) or {}
        win = 2 * self._stale_k() if len(getattr(self, '_rec', [])) >= 8 else 10 ** 9
        recent = {int(v) for v, t in ns.items() if self.clock - t <= win}
        out = self._contested__V014j() | recent
        if self.REENGAGE_CONSOL:
            out |= self._pending_links()
        return out

    # _contested: version of V014j [v09/learners_v014_dev.py:878]
    def _contested__V014j(self):
        out = self._contested__V014i()
        own = getattr(self, 'own_list', {}) or {}
        act = getattr(self, 'mem_action', {}) or {}
        cents = {}
        for v in np.flatnonzero(self.carved & self.committed):
            v = int(v)
            L_ = own.get(v)
            if L_ and act.get(v) is not None:
                c = np.sum(L_, axis=0)
                n = np.linalg.norm(c)
                if n > 1e-12:
                    cents[v] = c / n
        ks = list(cents)
        for i, v in enumerate(ks):
            for w in ks[i + 1:]:
                if act[v] != act[w] and abs(np.vdot(cents[v], cents[w])) >= self.theta_new:
                    out.add(v)
                    out.add(w)
        return out

    # _contested: version of V014i [v09/learners_v014_dev.py:833]
    def _contested__V014i(self):
        return set((int(v) for v in getattr(self, 'authority', set()))) | set((int(w) for w in getattr(self, 'splits', {}))) | set((int(t) for t in getattr(self, 'split_reg', {}).values()))

    # _cue_cos: version of TwoSystemEP [two_system/learners_2s.py:78]
    def _cue_cos__TwoSystemEP(self, a_cue, a_mask, b_cue, b_mask):
        u = np.where(a_mask, np.exp(1j * a_cue), 0.0)
        v = np.where(b_mask, np.exp(1j * b_cue), 0.0)
        return float(np.abs(np.vdot(u, v)) / (np.linalg.norm(u) * np.linalg.norm(v) + 1e-12))

    # _decay_cus: version of V011a [v09/learners_v011_dev.py:37]
    def _decay_cus__V011a(self, w):
        if w is None or w < 0 or (not hasattr(self, 'cus')):
            return
        if not hasattr(self, 'cus_t'):
            self.cus_t = {}
        t = self.clock
        S = self.cus.get(w, 0.0)
        if S > 0 and w in self.cus_t:
            tau = self._tau(w)
            if np.isfinite(tau) and tau > 0:
                S *= np.exp(-(t - self.cus_t[w]) / tau)
                if S < 1e-09:
                    S = 0.0
            self.cus[w] = S
        self.cus_t[w] = t

    # _eliminated: version of V010z3 [v09/learners_v010_dev.py:1176]
    def _eliminated__V010z3(self, w):
        t = getattr(self, 'tried', {}).get(int(w))
        return t if t else None

    # _evict_gate: version of V014q [v09/learners_v014_dev.py:1182]
    def _evict_gate__V014q(self, org, cue, mask, regs):
        return self._evict_gate__V014n(org, cue, mask, regs)

    # _evict_gate: version of V014n [v09/learners_v014_dev.py:934]
    def _evict_gate__V014n(self, org, cue, mask, regs):
        self._gate_reason, self._gate_cons = (None, None)
        if self.committed is None or getattr(self, '_codes', None) is None:
            return None
        alive = getattr(self, 'alive', None)
        al = np.ones(len(self.carved), bool) if alive is None else alive
        if (~self.carved & al).any():
            return None
        carved = np.flatnonzero(self.carved & al)
        ms = [self.key_match(org, cue, mask, regs[w]) for w in carved]
        m = max(ms, default=0.0)
        if m >= self.theta_new:
            if not self.FIX_RECURRENCE:
                self._note_recurrence(int(carved[int(np.argmax(ms))]))
            return None
        self._last_match, self._matches = (float(m), {})
        cm, ck = self._consol_best(cue, mask)
        pending = None
        if cm >= self.theta_new:
            if self.REENGAGE_CONSOL and ck in getattr(self, 'cons_fail', {}):
                pending = ck                                 # its own action failed: due a register (stale, release)
            else:
                self.consol_hits = getattr(self, 'consol_hits', 0) + 1
                self._gate_reason, self._gate_cons = ('consol', ck)
                return (-1, False)
        unc = np.flatnonzero(~self.committed & al)
        stale = unc[self.clock - self.last_use[unc] >= self._stale_k()] if unc.size else unc
        if stale.size:
            return None
        if self.NEAR_RELEASE_GUARD:
            self._gate_u = unit_obs(cue[0], mask[0])
        v = self._try_release(org, regs)
        if v is not None:
            return (v, False)
        if pending is not None:                              # no register to be had: the slow store answers
            self.consol_hits = getattr(self, 'consol_hits', 0) + 1
            self.reengage_refused = getattr(self, 'reengage_refused', 0) + 1
            self._gate_reason, self._gate_cons = ('consol', pending)
            return (-1, False)
        self.refused_evict = getattr(self, 'refused_evict', 0) + 1
        self._gate_reason = 'refused'
        return (-1, False)

    # _evidence: version of V010v [v09/learners_v010_dev.py:826]
    def _evidence__V010v(self, cue, mask):
        E = [(cue, mask)]
        if getattr(self, 'I_sum', None):
            u = unit_obs(cue[0], mask[0])
            sims = [abs(np.vdot(p / max(np.linalg.norm(p), 1e-12), u)) for p in self.I_sum]
            i = int(np.argmax(sims))
            if sims[i] >= theta_join(len(self.I_mem[i])):
                mem = self.I_mem[i][-3:]
                for v in mem:
                    m = np.abs(v) > 0
                    E.append((np.angle(v)[None], m[None]))
        return E

    # _evidence_match_floor: version of V011a [v09/learners_v011_dev.py:63]
    def _evidence_match_floor__V011a(self, w):
        return max(self.theta_new, theta_join(int(self.n_acc[w])))

    # _fails: version of V014a [v09/learners_v014_dev.py:50]
    def _fails__V014a(self, w):
        tau = self._tau(w)
        return [u for tt, u in getattr(self, 'run_list', {}).get(w, []) if not np.isfinite(tau) or self.clock - tt <= tau] + [self._cur_u]

    # _floor_eps: version of V011a [v09/learners_v011_dev.py:53]
    def _floor_eps__V011a(self, eps):
        return max(eps, self.ALPHA ** (1.0 / self.K_MIN))

    # _free_register: version of V010z [v09/learners_v010_dev.py:1075]
    def _free_register__V010z(self, org, v):
        regs = self._regs(org)
        self.carved[v] = False
        self.committed[v] = False
        self.streak[v] = 0
        self.n_acc[v] = 0
        getattr(self, 'authority', set()).discard(v)
        for d in ('auth_action', 'mem_action', 'cus', 'c_trials', 'c_fails'):
            if hasattr(self, d):
                getattr(self, d).pop(v, None)
        C = org.C.copy()
        C[np.ix_(regs[v], np.arange(16, 32))] = 0.0
        C[np.ix_(np.arange(16, 32), regs[v])] = 0.0
        org.C = C

    # _gated_settle: version of TwoSystemV091 [v09/learners_v091.py:86]
    def _gated_settle__TwoSystemV091(self, org, rng, w0, cue_r, mask_r):
        H = np.arange(org.N)[org.body.hidden]
        q = np.zeros(org.N)
        q[H] -= self.quench
        C0 = org.C
        C = org.C.copy()
        C[H, :] = 0
        C[:, H] = 0
        org.C = C
        try:
            fin, _ = settle_raw(w0, org, rng, org.phys.query_steps, cue_r, mask_r, mu_extra=q)
        finally:
            org.C = C0
        return fin

    # _id_eps: version of V011a [v09/learners_v011_dev.py:60]
    def _id_eps__V011a(self, X):
        return self._floor_eps(self._id_eps__V010z4(X))

    # _id_eps: version of V010z4 [v09/learners_v010_dev.py:1220]
    def _id_eps__V010z4(self, X):
        if not hasattr(self, 'id_eps_run'):
            self.id_eps_run = {}
        if self.id_cus.get(X, 0.0) == 0.0 or X not in self.id_eps_run:
            self.id_eps_run[X] = (self.id_fail[X] - 1 + 1.0) / (self.id_tr[X] - 1 + 2.0)
        return self.id_eps_run[X]

    # _id_unit: version of V013d [v09/learners_v013_dev.py:155]
    def _id_unit__V013d(self):
        if not getattr(self, 'I_sum', None):
            return (None, np.inf)
        return coherent_units(self.I_sum, self.I_mem, self.I_act, self.K_MIN)

    # _id_update: version of V010h [v09/learners_v010_dev.py:466]
    def _id_update__V010h(self, cue, mask, a):
        if not hasattr(self, 'I_sum'):
            self.I_sum, self.I_act, self.I_mem = ([], [], [])
        u = unit_obs(cue, mask)
        best, bi = (-1.0, -1)
        for i, (p, pa) in enumerate(zip(self.I_sum, self.I_act)):
            if pa == a:
                s = abs(np.vdot(p / max(np.linalg.norm(p), 1e-12), u)) - theta_join(len(self.I_mem[i]))
                if s > best:
                    best, bi = (s, i)
        if bi < 0 or best < 0:
            self.I_sum.append(u.copy())
            self.I_act.append(a)
            self.I_mem.append([u])
        else:
            self.I_sum[bi] = self.I_sum[bi] + u
            self.I_mem[bi].append(u)

    # _instrument: version of V014o [v09/learners_v014_dev.py:1050]
    def _instrument__V014o(self, cue_idx, w, familiar, cue, mask):
        if self.FIX_REPURPOSE and w is not None and w >= 0 and not familiar and not self.carved[w]:
            self._reset_register_state(w)                    # a new owner: nothing of the previous stimulus carries over
        rv = getattr(self, 'revoked', None)
        if rv and w is not None and (w >= 0) and (not familiar):
            u = unit_obs(cue[0], mask[0])
            for j, (c, failed) in enumerate(rv):
                if abs(np.vdot(c, u)) >= self.theta_new:
                    if not hasattr(self, 'revising'):
                        self.revising = {}
                    self.revising[int(w)] = set((int(f) for f in failed))
                    rv.pop(j)
                    self.recon_registers = getattr(self, 'recon_registers', 0) + 1
                    break
        if self.REENGAGE_CONSOL and w is not None and w >= 0 and not familiar:
            self._link_register(w, cue, mask)
        return self._instrument__TwoSystemV08(cue_idx, w, familiar, cue, mask)

    # _instrument: version of TwoSystemV08 [v08/learners_v08.py:71]
    def _instrument__TwoSystemV08(self, cue_idx, w, familiar, cue=None, mask=None):
        if w >= 0 and (not familiar) and (not self.carved[w]):
            self.owner[w] = int(cue_idx)
            if self.use_proto and cue is not None:
                self._proto_write(w, cue, mask, init=True)
        self.addr_log.append((int(cue_idx), int(w), round(self._last_match, 4), bool(familiar), self.owner.get(w, -1)))
        own = [r for r, c in self.owner.items() if c == int(cue_idx) and r in self._matches]
        self.match_log.append((int(cue_idx), max((self._matches[r] for r in own), default=None), max((x for r, x in self._matches.items() if r not in own), default=None)))

    # _ls_T: version of V014t [v09/learners_v014_dev.py:364]
    def _ls_T__V014t(self, org, items, codes):
        W = np.stack([np.where(m, np.exp(1j * c), 0.0) for c, m, _a in items])
        X = W[:, IU] * W[:, JU]
        Y = np.exp(1j * codes[np.array([a for _c, _m, a in items])])
        T = np.linalg.solve(X.conj().T @ X + self.LS_LAMBDA * np.eye(X.shape[1]), X.conj().T @ Y).T
        T = T * (org.t_cap / max(np.abs(T).max(), 1e-12))
        return self._cap_T_rows(project_T(T, org.t_cap, org.t_scope))

    # _ls_items: version of V014t [v09/learners_v014_dev.py:353]
    def _ls_items__V014t(self):
        items = [(e['cue'], e['mask'], int(e['action'])) for e in self.archive or []]
        if self.consol_replay:
            if self.committed is not None:
                for w in np.flatnonzero(self.carved & self.committed):
                    w = int(w)
                    t = getattr(self, 'mem_action', {}).get(w)
                    items += [(c, m, a) for c, m, a in getattr(self, 'own_raw', {}).get(w, []) if t is not None and a == t]
            for d in getattr(self, 'consol', {}).values():
                items += [(c, m, a) for c, m, a in d['ex']]
        return items

    # _neg_find: version of V014n [v09/learners_v014_dev.py:974]
    def _neg_find__V014n(self, u):
        best, bi = (-1.0, None)
        for i, (c, _f) in enumerate(getattr(self, 'neg', [])):
            m = abs(np.vdot(c / max(np.linalg.norm(c), 1e-12), u))
            if m > best:
                best, bi = (m, i)
        return bi if best >= self.theta_new else None

    # _noreg_episode: version of V014q3 [v09/learners_v014_dev.py:1298]
    def _noreg_episode__V014q3(self, org, cue_idx, cue, mask, world, reward_fn):
        reason, ck = (getattr(self, '_gate_reason', None), getattr(self, '_gate_cons', None))
        cons = getattr(self, 'consol', {}) or {}
        d = cons.get(ck) if reason == 'consol' else None
        a, r = self._noreg_episode__V014q2(org, cue_idx, cue, mask, world, reward_fn)
        if d is not None and ck in cons and r and (a != int(d['action'])):
            u = unit_obs(cue[0], mask[0])
            d.setdefault('fail_u', []).append(u.copy())
            verdict = self._cons_decide(d, np.random.default_rng([int(self.clock), int(ck), 113]))
            if verdict == 'near':
                c = np.sum(d['fail_u'], axis=0)
                c = c / max(np.linalg.norm(c), 1e-12)
                d.setdefault('nc', []).append(c)
                d['fail_u'] = []
                self.cons_near = getattr(self, 'cons_near', 0) + 1
                if self.REENGAGE_CONSOL:
                    self._cons_resolved(ck)
            elif verdict == 'changed':
                if not (self.REENGAGE_CONSOL and self._cons_resolved(ck)):
                    self.revoked = getattr(self, 'revoked', []) + [(d['centroid'], {int(d['action'])})]
                del cons[ck]
                self.reconsolidated = getattr(self, 'reconsolidated', 0) + 1
        return (a, r)

    # _noreg_episode: version of V014q2 [v09/learners_v014_dev.py:1228]
    def _noreg_episode__V014q2(self, org, cue_idx, cue, mask, world, reward_fn):
        reason, ck = (getattr(self, '_gate_reason', None), getattr(self, '_gate_cons', None))
        cons = getattr(self, 'consol', {}) or {}
        self.clock += 1
        self._last_w = -1
        self._instrument(cue_idx, -1, False, cue, mask)
        codes = world.action_codes
        B = self.reps
        cue_b, mask_b = (np.repeat(cue, B, axis=0), np.repeat(mask, B, axis=0))
        free, _ = self._settle_store_only(init_state(org.rng, B, org.N), org, org.rng, STEPS, cue_b, mask_b)
        u = unit_obs(cue[0], mask[0])
        self.neg = getattr(self, 'neg', [])
        i = self._neg_find(u)
        elim = self.neg[i][1] if i is not None else set()
        if elim:
            scores = mouth_scores(free, codes).mean(axis=0)
            for f in elim:
                scores[f] = -np.inf
            a = int(np.argmax(scores))
        else:
            a = int(np.bincount(decode(free[:, L], codes), minlength=4).argmax())
        r = bool(reward_fn(a))
        if r:
            self._archive(cue, mask, a, -1)
            self._proto_update(cue[0], mask[0], a)
        elif i is None:
            self.neg.append([u.copy(), {a}])
            self.neg = self.neg[-self.NEG_KEEP:]
        else:
            c, f = self.neg[i]
            f = {a} if len(f | {a}) >= len(codes) else f | {a}
            self.neg[i] = [c + u, f]
        if self.REENGAGE_CONSOL and reason == 'consol' and ck in cons and not r and (a == int(cons[ck]['action']) or ck in getattr(self, 'cons_fail', {})):
            self._cons_fail_add(ck, a)
        if reason == 'consol' and ck in cons:
            d = cons[ck]
            t = int(d['action'])
            d.setdefault('fail_u', [])
            if a == t and r:
                d['fail_u'] = []
            elif a == t and (not r):
                d['fail_u'].append(u.copy())
                verdict = self._cons_decide(d, np.random.default_rng([int(self.clock), int(ck), 112]))
                if verdict == 'near':
                    c = np.sum(d['fail_u'], axis=0)
                    c = c / max(np.linalg.norm(c), 1e-12)
                    d.setdefault('nc', []).append(c)
                    d['fail_u'] = []
                    self.cons_near = getattr(self, 'cons_near', 0) + 1
                    if self.REENGAGE_CONSOL:
                        self._cons_resolved(ck)
                elif verdict == 'changed':
                    failed = {t} | (set(self.neg[i][1]) if i is not None and i < len(self.neg) else set())
                    if not (self.REENGAGE_CONSOL and self._cons_resolved(ck)):
                        self.revoked = getattr(self, 'revoked', []) + [(d['centroid'], failed)]
                    del cons[ck]
                    self.reconsolidated = getattr(self, 'reconsolidated', 0) + 1
        self.log.append((int(cue_idx), a, int(r), -1, int(self.committed.sum())))
        return (a, r)

    # _note_recurrence: version of V014s [v09/learners_v014_dev.py:247]
    def _note_recurrence__V014s(self, w):
        if w >= 0 and self.last_use is not None and (self.last_use[w] > 0):
            self._rec = getattr(self, '_rec', []) + [int(self.clock - self.last_use[w])]
            self._rec = self._rec[-256:]

    # _organ_answers: version of V014r [v09/learners_v014_dev.py:142]
    def _organ_answers__V014r(self, org, ex):
        cue = np.stack([e[0] for e in ex])
        mask = np.stack([e[1] for e in ex])
        rng = np.random.default_rng([778, len(ex), int(self.clock)])
        w_, _ = self._settle_store_only(init_state(rng, len(ex), org.N), org, rng, org.phys.query_steps, cue, mask)
        return decode(w_[:, L], self._codes)

    # _protected_set: version of V014r [v09/learners_v014_dev.py:215]
    def _protected_set__V014r(self):
        out = self._protected_set__V013a()
        if self.consol_replay:
            out = out + [e for d in getattr(self, 'consol', {}).values() for e in d['ex']]
        return out

    # _protected_set: version of V013a [v09/learners_v013_dev.py:39]
    def _protected_set__V013a(self):
        if self.committed is None or not getattr(self, 'own_raw', None):
            return []
        out = []
        for w in np.flatnonzero(self.carved & self.committed):
            w = int(w)
            t = getattr(self, 'mem_action', {}).get(w)
            if t is None:
                continue
            out += [e for e in self.own_raw.get(w, []) if e[2] == t]
        return out

    # _proto_of: version of V010u [v09/learners_v010_dev.py:494]
    def _proto_of__V010u(self, cue, mask):
        U, th = self._id_unit()
        if U is None:
            return None
        s = np.abs(U.conj() @ unit_obs(cue, mask))
        i = int(s.argmax())
        return i if s[i] >= th else None

    # _proto_update: version of V012d [v09/learners_v012_dev.py:207]
    def _proto_update__V012d(self, cue, mask, a):
        self._coarse_update(cue, mask, a)
        self._id_update(cue, mask, a)

    # _proto_write: version of TwoSystemV08 [v08/learners_v08.py:62]
    def _proto_write__TwoSystemV08(self, w, cue, mask, init):
        u = np.where(mask[0], np.exp(1j * cue[0]), 0.0)
        if init:
            self.proto[w], self.proto_n[w] = (u, 1)
        else:
            n = min(self.proto_n[w], self.proto_cap - 1)
            self.proto[w] = (n * self.proto[w] + u) / (n + 1)
            self.proto_n[w] += 1

    # _register_says: version of V010e [v09/learners_v010_dev.py:395]
    def _register_says__V010e(self, org, cue_b, mask_b, regs, w, codes):
        a1 = self._register_says__V010b(org, cue_b, mask_b, regs, w, codes)
        pid = self._coarse_proto_of(cue_b[0], mask_b[0])
        if pid is None:
            return a1
        ph, cnt = (self.P_ph[pid], self.P_cnt[pid])
        seen = cnt > 0
        pc = np.repeat(np.angle(ph)[None], cue_b.shape[0], 0)
        pm = np.repeat(seen[None], cue_b.shape[0], 0)
        a2 = self._register_says__V010b(org, pc, pm, regs, w, codes)
        target = getattr(self, '_sup_target', None)
        return a1 if target is None or a1 != target else a2

    # _register_says: version of V010b [v09/learners_v010_dev.py:188]
    def _register_says__V010b(self, org, cue_b, mask_b, regs, w, codes):
        with organ_off(org):
            fin, _ = settle_gated(init_state(org.rng, cue_b.shape[0], org.N), org, org.rng, org.phys.query_steps, cue_b, mask_b, mu_extra=self.engage(org, regs, w))
        return int(np.bincount(mouth_scores(fin, codes).argmax(1), minlength=4).argmax())

    # _register_stimulus: version of V010u [v09/learners_v010_dev.py:786]
    def _register_stimulus__V010u(self, w):
        return None

    # _regs: version of RewardSegEP [w1/learners_w1.py:64]
    def _regs__RewardSegEP(self, org):
        b = org.body
        size = b.n_hidden // b.modules
        if self.committed is None:
            self.committed = np.zeros(b.modules, dtype=bool)
            self.carved = np.zeros(b.modules, dtype=bool)
            self.streak = np.zeros(b.modules, dtype=int)
            self.n_acc = np.zeros(b.modules, dtype=int)
        return [np.arange(32 + m * size, 32 + (m + 1) * size) for m in range(b.modules)]

    # _release: version of V014y [v09/learners_v014_dev.py:725]
    def _release__V014y(self, org, regs, v, ex, t):
        self._release__V014r(org, regs, v, ex, t)
        getattr(self, 'splits', {}).pop(int(v), None)
        if self.SPLIT_EXCESS:
            getattr(self, 'split_n', {}).pop(int(v), None)
        sr = getattr(self, 'split_reg', {})
        for key in [k for k, tgt in sr.items() if k[0] == int(v) or tgt == int(v)]:
            sr.pop(key, None)

    # _release: version of V014r [v09/learners_v014_dev.py:161]
    def _release__V014r(self, org, regs, v, ex, t):
        self.consol = getattr(self, 'consol', {})
        if self.FIX_CONSOL_KEYS:
            k = getattr(self, '_consol_next', max(self.consol, default=-1) + 1)
            self._consol_next = k + 1
        else:
            k = len(self.consol)
        U = np.stack([unit_obs(e[0], e[1]) for e in ex])
        c = U.sum(axis=0)
        c = c / max(np.linalg.norm(c), 1e-12)
        self.consol[k] = {'ex': [(e[0].copy(), e[1].copy(), int(e[2])) for e in ex], 'action': int(t), 'from_reg': int(v), 'centroid': c, 'clock': int(self.clock)}
        self.carved[v] = False
        self.committed[v] = False
        self.streak[v] = 0
        if hasattr(self, 'n_acc'):
            self.n_acc[v] = 0
        for d in ('mem_action', 'own_list', 'own_raw', 'run_list', 'auth_action'):
            dd = getattr(self, d, None)
            if isinstance(dd, dict):
                dd.pop(v, None)
        if isinstance(getattr(self, 'cus', None), dict):
            self.cus[v] = 0.0
        if isinstance(getattr(self, 'authority', None), set):
            self.authority.discard(v)
        C = org.C.copy()
        C[np.ix_(regs[v], np.arange(16, 32))] = 0.0
        C[np.ix_(np.arange(16, 32), regs[v])] = 0.0
        org.C = C
        self.released = getattr(self, 'released', 0) + 1

    # _reliable_rewrite: version of V010w [v09/learners_v010_dev.py:919]
    def _reliable_rewrite__V010w(self, org, w, t, cue, mask, codes):
        regs = self._regs(org)
        mu = self.engage(org, regs, w)
        B = self.reps
        for c, m in self._evidence(cue, mask)[1:]:
            with organ_off(org):
                free, _ = settle_gated(init_state(org.rng, B, org.N), org, org.rng, STEPS, np.repeat(c, B, 0), np.repeat(m, B, 0), mu_extra=mu)
            self.crm_key(org, free, regs[w], w)
        return self._reliable_rewrite__V010v(org, w, t, cue, mask, codes)

    # _reliable_rewrite: version of V010v [v09/learners_v010_dev.py:839]
    def _reliable_rewrite__V010v(self, org, w, t, cue, mask, codes):
        regs = self._regs(org)
        E = self._evidence(cue, mask)
        n = 0
        mu = self.engage(org, regs, w)
        while n < self.REWRITE_BUDGET:
            bad = [(c, m) for c, m in E if not self._all_say(org, c, m, regs, w, codes, t)]
            if not bad:
                break
            c, m = bad[0]
            B = self.reps
            cb, mb = (np.repeat(c, B, 0), np.repeat(m, B, 0))
            with organ_off(org):
                free, _ = settle_gated(init_state(org.rng, B, org.N), org, org.rng, STEPS, cb, mb, mu_extra=mu)
                self.write__TwoSystemEP(org, free, regs[w], cb, mb, codes[t], +1.0, mu)
            self.crm_key(org, free, regs[w], w)
            n += 1
        self.rewrite_writes = getattr(self, 'rewrite_writes', []) + [n]
        self.rewrite_capped = getattr(self, 'rewrite_capped', 0) + int(n >= self.REWRITE_BUDGET)
        for v in np.flatnonzero(self.carved):
            v = int(v)
            if v != w and (self.RETIRE_COMMITTED or not self.committed[v]) and (self.key_match(org, cue, mask, regs[v]) >= self.theta_new) and not (self.IDENTITY2_FULL and not self._may_retire(w)):
                self.carved[v] = False
                self.committed[v] = False
                self.streak[v] = 0
                self.n_acc[v] = 0
                self.authority.discard(v)
                self.auth_action.pop(v, None)
                self.mem_action.pop(v, None)
                self.retired = getattr(self, 'retired', 0) + 1

    # _reopen_decision: version of V010s [v09/learners_v010_dev.py:695]
    def _reopen_decision__V010s(self, org, w, a, cue, mask, was_committed, codes):
        t = getattr(self, 'mem_action', {}).get(int(w))
        if not was_committed:
            return 'reopen'
        if t is None or a != t or self._last_match < self._evidence_match_floor(w):
            return 'protect'
        eps = self._run_eps(w)
        self.cus[w] = self.cus.get(w, 0.0) + np.log(1.0 / max(eps, 1e-06))
        if self.cus[w] >= np.log(1.0 / self.ALPHA) and self._confirm_change(w):
            self.cus[w] = 0.0
            self.cusum_reopens = getattr(self, 'cusum_reopens', 0) + 1
            return 'reopen'
        return 'protect'

    # _retire_prototypes: version of V011b [v09/learners_v011_dev.py:93]
    def _retire_prototypes__V011b(self, cue, mask, keep_action):
        u = unit_obs(cue, mask)
        keep = []
        for i, (p, pa) in enumerate(zip(self.P_sum, self.P_act)):
            s = abs(np.vdot(p / max(np.linalg.norm(p), 1e-12), u))
            keep.append(not (pa != keep_action and s >= theta_join(len(self.P_mem[i]))))
        n_before = len(self.P_sum)
        for name in ('P_sum', 'P_act', 'P_mem', 'P_ph', 'P_cnt'):
            setattr(self, name, [x for x, k in zip(getattr(self, name), keep) if k])
        self.protos_retired = getattr(self, 'protos_retired', 0) + n_before - len(self.P_sum)
        self._absorb()

    # _retire_stale: version of V011b [v09/learners_v011_dev.py:105]
    def _retire_stale__V011b(self, org, cue, mask, w, old_action):
        regs = self._regs(org)
        for v in np.flatnonzero(self.carved):
            v = int(v)
            if v != w and self.mem_action.get(v) == old_action and (self.key_match(org, cue, mask, regs[v]) >= self.theta_new) and (key_overlap(org, regs, w, v) >= self._theta_merge(org, regs, int(self.n_acc[w]), int(self.n_acc[v]))):
                self.carved[v] = False
                self.committed[v] = False
                self.streak[v] = 0
                self.authority.discard(v)
                self.auth_action.pop(v, None)
                self.mem_action.pop(v, None)
                self.retired = getattr(self, 'retired', 0) + 1

    # _run_eps: version of V011c [v09/learners_v011_dev.py:125]
    def _run_eps__V011c(self, w):
        self._decay_cus(w)
        if not hasattr(self, 'eps_run'):
            self.eps_run = {}
        fresh = (self.c_fails.get(w, 0) + 1.0) / (self.c_trials.get(w, 0) + self.commit_streak + 2.0)
        prev = self.eps_run.get(w)
        S = self.cus.get(w, 0.0)
        if prev is None or S == 0.0 or S < np.log(1.0 / self._floor_eps(prev)):
            self.eps_run[w] = fresh
        return self._floor_eps(self.eps_run[w])

    # _stale_k: version of V014s [v09/learners_v014_dev.py:252]
    def _stale_k__V014s(self):
        rec = getattr(self, '_rec', [])
        return max(self.STALE_FLOOR, int(2 * np.median(rec))) if len(rec) >= 8 else 10 ** 9

    # _surprise_grant: version of V010t [v09/learners_v010_dev.py:757]
    def _surprise_grant__V010t(self, org, w, a, cue, mask, world, proto_act):
        regs = self._regs(org)
        if True:
            B = self.reps
            cue_b, mask_b = (np.repeat(cue, B, 0), np.repeat(mask, B, 0))
            codes = world.action_codes
            mu = self.engage(org, regs, w)
            self._clear_outputs(org, w)
            self._sup_target = a
            n = 0
            while n < self.SUPERSEDE_BUDGET and self._register_says(org, cue_b, mask_b, regs, w, codes) != a:
                with organ_off(org):
                    f2, _ = settle_gated(init_state(org.rng, B, org.N), org, org.rng, STEPS, cue_b, mask_b, mu_extra=mu)
                    self.write__TwoSystemEP(org, f2, regs[w], cue_b, mask_b, codes[a], +1.0, mu)
                n += 1
            self.committed[w] = True
            self.streak[w] = self.commit_streak
            self.authority = getattr(self, 'authority', set()) | {w}
            self.auth_action[w] = a
            self.mem_action[w] = a
            self.archive = [e for e in self.archive if not (e['reg'] == w and e['action'] != a)]
            if self._may_retire(w):
                self._retire_prototypes(cue[0], mask[0], keep_action=a)
                self._retire_stale(org, cue, mask, w, proto_act)
            self.surprise_supersedes = getattr(self, 'surprise_supersedes', 0) + 1

    # _surprise_source: version of V010x [v09/learners_v010_dev.py:972]
    def _surprise_source__V010x(self, cue, mask):
        return (None, 0)

    # _tau: version of V011a [v09/learners_v011_dev.py:29]
    def _tau__V011a(self, w):
        iv = getattr(self, 'iv', {})
        if w in iv:
            return c_tau(self.ALPHA) * iv[w]
        if iv:
            return c_tau(self.ALPHA) * float(np.mean(list(iv.values())))
        return np.inf

    # _theta_merge: version of V010z2 [v09/learners_v010_dev.py:1143]
    def _theta_merge__V010z2(self, org, regs, n1, n2):
        live = [int(v) for v in np.flatnonzero(self.carved & self.committed) if int(v) in self.mem_action]
        diff = [key_overlap(org, regs, a, b) for i, a in enumerate(live) for b in live[i + 1:] if self.mem_action[a] != self.mem_action[b]]
        tail = max(diff) if diff else P95_OTHER
        same = S_law(n1) * S_law(n2) / (F_SITE * R1 ** 2)
        return 0.5 * (min(same, 1.0) + tail)

    # _try_release: version of V014i [v09/learners_v014_dev.py:838]
    def _try_release__V014i(self, org, regs):
        ep = getattr(self, '_sleep_epoch', 0)
        cache = getattr(self, '_rel_cache', {})
        contested = self._contested()
        cands = sorted((int(v) for v in np.flatnonzero(self.carved & self.committed) if int(v) not in contested), key=lambda v: self.last_use[v])
        tried = 0
        for v in cands:
            if tried >= self.RELEASE_TRIES:
                break
            if cache.get(v) == ep:
                continue
            t = getattr(self, 'mem_action', {}).get(v)
            ex = [e for e in getattr(self, 'own_raw', {}).get(v, []) if e[2] == t]
            if t is None or len(ex) < self.PROT_KEEP:
                continue
            gu = getattr(self, '_gate_u', None) if self.NEAR_RELEASE_GUARD else None
            own_v = getattr(self, 'own_list', {}).get(v)
            if gu is not None and own_v:
                cv = np.sum(own_v, axis=0)
                if abs(np.vdot(cv / max(np.linalg.norm(cv), 1e-12), gu)) >= self.theta_new:
                    self.near_release_guarded = getattr(self, 'near_release_guarded', 0) + 1
                    continue                                 # the newcomer is this memory's near-copy: keep it a register
            tried += 1
            if int((self._organ_answers(org, ex) == t).sum()) >= self.CONSOL_OK:
                self._release(org, regs, v, ex, t)
                return v
            cache[v] = ep
        self._rel_cache = cache
        self.release_refused = getattr(self, 'release_refused', 0) + 1
        self.contested_kept = getattr(self, 'contested_kept', 0) + int(bool(contested))
        return None

    # _winner: version of RewardSegEP [w1/learners_w1.py:74]
    def _winner__RewardSegEP(self, org, free):
        b = org.body
        return int(np.argmax(np.abs(free[:, b.hidden]).reshape(free.shape[0], b.modules, -1).mean(axis=(0, 2))))

    # address: version of V014y [v09/learners_v014_dev.py:722]
    def address__V014y(self, org, cue, mask, regs):
        return self.address__V014g(org, cue, mask, regs)

    # address: version of V014g [v09/learners_v014_dev.py:619]
    def address__V014g(self, org, cue, mask, regs):
        w, fam = self.address__V014a(org, cue, mask, regs)
        sr = getattr(self, 'split_reg', {})
        if sr and w >= 0 and (int(w) in set(sr.values())):
            self.authority = getattr(self, 'authority', set()) | {int(w)}
        return (w, fam)

    # address: version of V014a [v09/learners_v014_dev.py:76]
    def address__V014a(self, org, cue, mask, regs):
        w, fam = self.address__V010b(org, cue, mask, regs)
        sp = getattr(self, 'splits', {}).get(int(w)) if fam and w >= 0 else None
        if not sp:
            return (w, fam)
        own = getattr(self, 'own_list', {}).get(int(w), [])
        if not own:
            return (w, fam)
        u = unit_obs(cue[0], mask[0])
        c = np.sum(own, axis=0)
        c = c / max(np.linalg.norm(c), 1e-12)
        m_own = abs(np.vdot(c, u))
        ms = [abs(np.vdot(s, u)) for s in sp]
        if self.SPLIT_EXCESS:                                # size-aware: m - S(n) for both centroids (L1Law)
            sn = getattr(self, 'split_n', {}).get(int(w), [])
            m_own = m_own - S_law(len(own))
            ms = [m - S_law(sn[i] if i < len(sn) else self.K_REV) for i, m in enumerate(ms)]
        j = int(np.argmax(ms))
        if ms[j] <= m_own:
            return (w, fam)
        self.split_reg = getattr(self, 'split_reg', {})
        tgt = self.split_reg.get((int(w), j))
        if tgt is not None and self.carved[tgt] and (tgt != w):
            if self.SPLIT_INHERIT:
                self._split_routed = int(tgt)
            self._last_w = tgt
            self.split_routes = getattr(self, 'split_routes', 0) + 1
            return (int(tgt), True)
        free = np.flatnonzero(~self.carved)
        if not free.size:
            return (w, fam)
        tgt = int(free[0])
        self.split_reg[int(w), j] = tgt
        if self.REPURPOSE_V2:
            self._fresh_split_tgt = tgt
        if self.SPLIT_INHERIT and getattr(self, 'mem_action', {}).get(int(w)) is not None:
            self.split_inherit = getattr(self, 'split_inherit', {})
            self.split_inherit[tgt] = {int(self.mem_action[int(w)])}
            self.tried = getattr(self, 'tried', {})
            self.tried[tgt] = set(self.split_inherit[tgt])
            self._split_routed = tgt
            self.split_inherits = getattr(self, 'split_inherits', 0) + 1
        self._last_w = tgt
        self.split_routes = getattr(self, 'split_routes', 0) + 1
        return (tgt, False)

    # address: version of V010b [v09/learners_v010_dev.py:212]
    def address__V010b(self, org, cue, mask, regs):
        w, fam = self.address__TwoSystemV08(org, cue, mask, regs)
        self._last_w = w
        return (w, fam)

    # address: version of TwoSystemV08 [v08/learners_v08.py:44]
    def address__TwoSystemV08(self, org, cue, mask, regs):
        carved = np.flatnonzero(self.carved)
        self._last_match = 0.0
        self._matches = {}
        if carved.size:
            m = np.array([self.key_match(org, cue, mask, regs[w]) for w in carved])
            self._last_match = float(m.max())
            self._matches = {int(w): float(x) for w, x in zip(carved, m)}
        return self.address__TwoSystemEP(org, cue, mask, regs)

    # address: version of TwoSystemEP [v09/learners_v014_dev.py:454]
    def address__TwoSystemEP(self, org, cue, mask, regs):
        if getattr(self, '_evict_gate_on', False):
            r = self._evict_gate(org, cue, mask, regs)
            if r is not None:
                return r
        return self.fn__learners_2s__address(org, cue, mask, regs)

    # crm_key: version of _EncodeKeys [v09/learners_v014_dev.py:754]
    def crm_key___EncodeKeys(self, org, free, units, m):
        enc = getattr(self, '_enc', None)
        if enc is not None and int(getattr(self, 'proposed', 0) or 0) > enc[2] and (org.T is not None):
            cue, mask, _ = enc
            B = self.reps
            cue_b, mask_b = (np.repeat(cue, B, axis=0), np.repeat(mask, B, axis=0))
            with organ_off(org):
                settle = settle_gated if self.FIX_DISCONNECT else settle_raw
                free, _ = settle(init_state(org.rng, B, org.N), org, org.rng, STEPS, cue_b, mask_b, mu_extra=self.engage(org, self._regs(org), m))
            self.encode_resettles = getattr(self, 'encode_resettles', 0) + 1
            self._enc = (cue, mask, int(getattr(self, 'proposed', 0) or 0))
        return self.crm_key__RewardSegEP(org, free, units, m)

    # crm_key: version of RewardSegEP [w1/learners_w1.py:83]
    def crm_key__RewardSegEP(self, org, free, units, m):
        target = 4.0 * org.body.init_ph
        wh, wp = (free[:, units], free[:, 0:16])
        sample = wh.T @ np.conj(wp) / free.shape[0]
        sample = sample * (target / np.maximum(np.linalg.norm(sample, axis=1, keepdims=True), 1e-12))
        n = self.n_acc[m]
        rows = org.C[np.ix_(units, np.arange(0, 16))]
        new = sample if n == 0 else (n * rows + sample) / (n + 1)
        new = new * (target / np.maximum(np.linalg.norm(new, axis=1, keepdims=True), 1e-12))
        C = org.C.copy()
        C[np.ix_(units, np.arange(0, 16))] = new
        C[np.ix_(np.arange(0, 16), units)] = np.conj(new).T
        org.C = project(C, org.mask, org.body.hermitian, org.phys.entry_cap)
        self.n_acc[m] = n + 1

    # depress: version of RewardSegEP [w1/learners_w1.py:115]
    def depress__RewardSegEP(self, org, units, free):
        C = org.C.copy()
        C[np.ix_(units, np.arange(16, 32))] *= 1.0 - self.rho
        C[np.ix_(np.arange(16, 32), units)] *= 1.0 - self.rho
        org.C = C
        if org.T is not None and self.rho_T:
            X = triple_moments(free)
            Xh = X / np.maximum(np.abs(X), 1e-12)
            support = np.maximum(0.0, np.real(org.T * np.conj(Xh)))
            org.T = org.T - self.rho_T * support * Xh

    # engage: version of V012a [v09/learners_v012_dev.py:37]
    def engage__V012a(self, org, regs, w):
        g = self.engage__V011d(org, regs, w)
        g.gate_writes = True
        return g

    # engage: version of V011d [v09/learners_v011_dev.py:176]
    def engage__V011d(self, org, regs, w):
        q = self.engage__TwoSystemEP(org, regs, w)
        g = np.asarray(q).view(GatedMu)
        g.gate_units = np.concatenate([np.asarray(u) for m, u in enumerate(regs) if m != w]) if len(regs) > 1 else np.zeros(0, int)
        return g

    # engage: version of TwoSystemEP [two_system/learners_2s.py:106]
    def engage__TwoSystemEP(self, org, regs, w):
        q = np.zeros(org.N)
        for m, units in enumerate(regs):
            if m != w:
                q[units] -= self.quench
        return q

    # episode: version of _EncodeKeys [v09/learners_v014_dev.py:747]
    def episode___EncodeKeys(self, org, cue_idx, cue, mask, world, reward_fn):
        self._enc = (cue, mask, int(getattr(self, 'proposed', 0) or 0))
        try:
            return self.episode__V014n(org, cue_idx, cue, mask, world, reward_fn)
        finally:
            self._enc = None

    # episode: version of V014n [v09/learners_v014_dev.py:965]
    def episode__V014n(self, org, cue_idx, cue, mask, world, reward_fn):
        self._evict_gate_on = True
        self._codes = world.action_codes
        if not self.frozen and self.committed is not None and (self.last_use is not None):
            r0 = self._evict_gate(org, cue, mask, self._regs(org))
            if r0 is not None and r0[0] < 0:
                return self._noreg_episode(org, cue_idx, cue, mask, world, reward_fn)
        a, r = self.episode__V014u(org, cue_idx, cue, mask, world, reward_fn)
        if (self.REENGAGE_CONSOL or self.SPLIT_INHERIT) and not self.frozen:
            self._after_core(org, cue, mask, a, r)
        if self.IDENTITY2:
            sr = getattr(self, 'strong_rev', set())
            for v in [v for v in sr if self.committed[v] or not self.carved[v]]:
                sr.discard(v)                                # a positive revision is consumed once committed
        return (a, r)

    # episode: version of V014u [v09/learners_v014_dev.py:473]
    def episode__V014u(self, org, cue_idx, cue, mask, world, reward_fn):
        self._evict_gate_on = True
        return self.episode__V014r(org, cue_idx, cue, mask, world, reward_fn)

    # episode: version of V014r [v09/learners_v014_dev.py:138]
    def episode__V014r(self, org, cue_idx, cue, mask, world, reward_fn):
        self._codes = world.action_codes
        return self.episode__V013a(org, cue_idx, cue, mask, world, reward_fn)

    # episode: version of V013a [v09/learners_v013_dev.py:28]
    def episode__V013a(self, org, cue_idx, cue, mask, world, reward_fn):
        if not hasattr(self, 'own_raw'):
            self.own_raw = {}
        a, r = self.episode__V012c(org, cue_idx, cue, mask, world, reward_fn)
        w = getattr(self, '_last_w', -1)
        L_ = getattr(self, 'own_list', {}).get(w)
        if L_ and L_[-1] is self._cur_u:
            self.own_raw.setdefault(w, []).append((cue[0].copy(), mask[0].copy(), int(a)))
            self.own_raw[w] = self.own_raw[w][-self.PROT_KEEP:]
        return (a, r)

    # episode: version of V012c [v09/learners_v012_dev.py:139]
    def episode__V012c(self, org, cue_idx, cue, mask, world, reward_fn):
        for d in ('own_list', 'run_list'):
            if not hasattr(self, d):
                setattr(self, d, {})
        u = V012b.__dict__
        u = unit_obs(cue[0], mask[0])
        self._cur_u = u
        w_pre = -1
        was_c = False
        t = None
        cus0 = 0.0
        if self.committed is not None:
            w_pre, _ = self.address__TwoSystemV08(org, cue, mask, self._regs(org))
            was_c = w_pre >= 0 and bool(self.committed[w_pre])
            t = getattr(self, 'mem_action', {}).get(w_pre)
            cus0 = getattr(self, 'cus', {}).get(w_pre, 0.0)
        a, r = self.episode__V011a(org, cue_idx, cue, mask, world, reward_fn)
        w = getattr(self, '_last_w', -1)
        if was_c and w == w_pre:
            if r and t is not None and (a == t):
                self.own_list.setdefault(w, []).append(u)
                self.own_list[w] = self.own_list[w][-self.OWN_KEEP:]
            cus1 = self.cus.get(w, 0.0)
            if cus1 == 0.0 or not self.committed[w]:
                self.run_list.pop(w, None)
            elif cus1 > cus0:
                self.run_list.setdefault(w, []).append((self.clock, u))
                self.run_list[w] = self.run_list[w][-8:]
        return (a, r)

    # episode: version of V011a [v09/learners_v011_dev.py:66]
    def episode__V011a(self, org, cue_idx, cue, mask, world, reward_fn):
        if self.committed is not None:
            regs = self._regs(org)
            w_pre, _ = self.address__TwoSystemV08(org, cue, mask, regs)
            if w_pre >= 0 and self.committed[w_pre]:
                if not hasattr(self, 'iv'):
                    self.iv, self.last_route = ({}, {})
                t = self.clock + 1
                if w_pre in self.last_route:
                    dt = t - self.last_route[w_pre]
                    self.iv[w_pre] = dt if w_pre not in self.iv else 0.8 * self.iv[w_pre] + 0.2 * dt
                self.last_route[w_pre] = t
        return self.episode__V010z4(org, cue_idx, cue, mask, world, reward_fn)

    # episode: version of V010z4 [v09/learners_v010_dev.py:1227]
    def episode__V010z4(self, org, cue_idx, cue, mask, world, reward_fn):
        if not hasattr(self, 'mem_action'):
            self.cus, self.c_trials, self.c_fails, self.mem_action = ({}, {}, {}, {})
        regs = self._regs(org)
        w_pre, _ = self.address__TwoSystemV08(org, cue, mask, regs)
        km_pre = self._last_match
        was_c = w_pre >= 0 and self.committed is not None and bool(self.committed[w_pre])
        t = self.mem_action.get(w_pre) if w_pre >= 0 else None
        if w_pre >= 0:
            self._decay_cus(w_pre)
        cus_before = self.cus.get(w_pre, 0.0) if w_pre >= 0 else 0.0
        eps_before = getattr(self, 'eps_run', {}).get(w_pre) if cus_before > 0 else None
        a, r = self.episode__V010z3(org, cue_idx, cue, mask, world, reward_fn)
        w = getattr(self, '_last_w', -1)
        if was_c and w == w_pre and r and (t is not None) and (a != t) and self.committed[w] and (km_pre >= self._evidence_match_floor(w)):
            eps = eps_before if eps_before is not None else (self.c_fails.get(w, 0) + 1.0) / (self.c_trials.get(w, 0) - 1 + 2.0)
            eps = self._floor_eps(eps)
            self.cus[w] = cus_before + np.log(1.0 / max(eps, 1e-06))
            if not hasattr(self, 'eps_run'):
                self.eps_run = {}
            self.eps_run[w] = eps
            if self.cus[w] >= np.log(1.0 / self.ALPHA) and self._confirm_change(w):
                self.cus[w] = 0.0
                self._maybe_demote(org, w)
                n_s = getattr(self, 'surprise_supersedes', 0)
                self._surprise_grant(org, w, a, cue, mask, world, t)
                if getattr(self, 'surprise_supersedes', 0) > n_s:
                    self._reliable_rewrite(org, w, a, cue, mask, world.action_codes)
                    self._id_update(cue[0], mask[0], a)
                    pid = self._proto_of(cue[0], mask[0])
                    if pid is not None:
                        U, _ = self._id_unit()
                        self.id_bind_vec = getattr(self, 'id_bind_vec', []) + [(U[pid].copy(), int(w))]
                self.other_success_grants = getattr(self, 'other_success_grants', 0) + 1
        return (a, r)

    # episode: version of V010z3 [v09/learners_v010_dev.py:1180]
    def episode__V010z3(self, org, cue_idx, cue, mask, world, reward_fn):
        if not hasattr(self, 'tried'):
            self.tried = {}
        regs = self._regs(org)
        w_pre, _ = self.address__TwoSystemV08(org, cue, mask, regs)
        if w_pre >= 0 and (not self.carved[w_pre]):
            self.tried.pop(int(w_pre), None)
        forming = w_pre >= 0 and (not self.committed[w_pre]) and (w_pre not in getattr(self, 'revising', {}))
        a, r = self.episode__V010z2(org, cue_idx, cue, mask, world, reward_fn)
        w = getattr(self, '_last_w', -1)
        if forming and w == w_pre:
            if r or self.committed[w]:
                self.tried.pop(int(w), None)
            else:
                t = self.tried.setdefault(int(w), set())
                t.add(int(a))
                if len(t) >= len(world.action_codes):
                    self.tried[int(w)] = set()
                self.eliminations = getattr(self, 'eliminations', 0) + 1
        return (a, r)

    # episode: version of V010z2 [v09/learners_v010_dev.py:1151]
    def episode__V010z2(self, org, cue_idx, cue, mask, world, reward_fn):
        before = None if self.committed is None else self.committed.copy()
        a, r = self.episode__V010x(org, cue_idx, cue, mask, world, reward_fn)
        w = getattr(self, '_last_w', -1)
        if self.MERGE_AT_COMMIT and w >= 0 and (before is not None) and self.committed[w] and (not before[w]) and (w not in getattr(self, 'authority', set())):
            regs = self._regs(org)
            t = self.mem_action.get(w, a)
            for v in np.flatnonzero(self.carved & self.committed):
                v = int(v)
                if v != w and self.mem_action.get(v) == t and (v not in getattr(self, 'authority', set())):
                    th = self._theta_merge(org, regs, int(self.n_acc[w]), int(self.n_acc[v]))
                    if key_overlap(org, regs, w, v) >= th:
                        self._free_register(org, v)
                        self.merged = getattr(self, 'merged', 0) + 1
        return (a, r)

    # episode: version of V010x [v09/learners_v010_dev.py:987]
    def episode__V010x(self, org, cue_idx, cue, mask, world, reward_fn):
        if not hasattr(self, 'id_cus'):
            self.id_cus, self.id_tr, self.id_fail, self.id_done = ({}, {}, {}, set())
        X = self._best_identity(cue, mask)
        Xact = self.I_act[X] if X is not None else None
        regs = self._regs(org)
        a, r = self.episode__V010v(org, cue_idx, cue, mask, world, reward_fn)
        w = getattr(self, '_last_w', -1)
        if r and X is not None and (X not in self.id_done):
            self.id_tr[X] = self.id_tr.get(X, 0) + 1
            if a == Xact:
                self.id_cus[X] = 0.0
            else:
                self.id_fail[X] = self.id_fail.get(X, 0) + 1
                eps = self._id_eps(X)
                self.id_cus[X] = self.id_cus.get(X, 0.0) + np.log(1.0 / max(eps, 1e-06))
                if self.id_cus[X] >= np.log(1.0 / self.ALPHA) and w >= 0 and (not self.committed[w]) and (len(self.I_mem[X]) >= self.commit_streak):
                    n_s = getattr(self, 'surprise_supersedes', 0)
                    self._surprise_grant(org, w, a, cue, mask, world, Xact)
                    self.id_done.add(X)
                    self.id_cus[X] = 0.0
                    if getattr(self, 'surprise_supersedes', 0) > n_s:
                        self._reliable_rewrite(org, w, a, cue, mask, world.action_codes)
                        self._id_update(cue[0], mask[0], a)
                        pid = self._proto_of(cue[0], mask[0])
                        if pid is not None:
                            U, _ = self._id_unit()
                            self.id_bind_vec = getattr(self, 'id_bind_vec', []) + [(U[pid].copy(), int(w))]
        return (a, r)

    # episode: version of V010v [v09/learners_v010_dev.py:862]
    def episode__V010v(self, org, cue_idx, cue, mask, world, reward_fn):
        n_sup, n_surp = (getattr(self, 'superseded', 0), getattr(self, 'surprise_supersedes', 0))
        a, r = self.episode__V010u(org, cue_idx, cue, mask, world, reward_fn)
        w = getattr(self, '_last_w', -1)
        if w >= 0 and (getattr(self, 'superseded', 0) > n_sup or getattr(self, 'surprise_supersedes', 0) > n_surp):
            self._reliable_rewrite(org, w, a, cue, mask, world.action_codes)
        return (a, r)

    # episode: version of V010u [v09/learners_v010_dev.py:789]
    def episode__V010u(self, org, cue_idx, cue, mask, world, reward_fn):
        n_surp = getattr(self, 'surprise_supersedes', 0)
        a, r = self.episode__V010t(org, cue_idx, cue, mask, world, reward_fn)
        if getattr(self, 'surprise_supersedes', 0) > n_surp:
            self._id_update(cue[0], mask[0], a)
            pid = self._proto_of(cue[0], mask[0])
            if pid is not None:
                U, _ = self._id_unit()
                self.id_bind_vec = getattr(self, 'id_bind_vec', [])
                self.id_bind_vec.append((U[pid].copy(), int(self._last_w)))
        return (a, r)

    # episode: version of V010t [v09/learners_v010_dev.py:737]
    def episode__V010t(self, org, cue_idx, cue, mask, world, reward_fn):
        if not hasattr(self, 'mem_action'):
            self.cus, self.c_trials, self.c_fails, self.mem_action = ({}, {}, {}, {})
        regs = self._regs(org)
        w_pre, _ = self.address__TwoSystemV08(org, cue, mask, regs)
        old_mem = self.mem_action.get(w_pre) if w_pre >= 0 else None
        proto_act, proto_n = self._surprise_source(cue, mask)
        was_c = w_pre >= 0 and self.committed is not None and bool(self.committed[w_pre])
        n_sup = getattr(self, 'superseded', 0)
        a, r = self.episode__V010s(org, cue_idx, cue, mask, world, reward_fn)
        w = getattr(self, '_last_w', -1)
        if w < 0:
            return (a, r)
        if getattr(self, 'superseded', 0) > n_sup and old_mem is not None and (old_mem != a):
            if self._may_retire(w):
                self._retire_stale(org, cue, mask, w, old_mem)
        elif r and (not was_c) and (not self.committed[w]) and (proto_act is not None) and (proto_act != a) and (proto_n >= self.commit_streak):
            self._surprise_grant(org, w, a, cue, mask, world, proto_act)
        return (a, r)

    # episode: version of V010s [v09/learners_v010_dev.py:657]
    def episode__V010s(self, org, cue_idx, cue, mask, world, reward_fn):
        if not hasattr(self, 'cus'):
            self.cus, self.c_trials, self.c_fails, self.mem_action = ({}, {}, {}, {})
        regs = self._regs(org)
        w_pre, _ = self.address__TwoSystemV08(org, cue, mask, regs)
        was_c = w_pre >= 0 and self.committed is not None and bool(self.committed[w_pre])
        a, r = self.episode__V010j(org, cue_idx, cue, mask, world, reward_fn)
        w = getattr(self, '_last_w', -1)
        if w >= 0 and self.committed is not None:
            if self.committed[w] and (not was_c or w in getattr(self, 'auth_action', {})) and r:
                self.mem_action[w] = a
            if was_c and w == w_pre:
                self.c_trials[w] = self.c_trials.get(w, 0) + 1
                self.c_fails[w] = self.c_fails.get(w, 0) + int(not r)
                if r:
                    self.cus[w] = 0.0
        return (a, r)

    # episode: version of V010j [v09/learners_v010_dev.py:577]
    def episode__V010j(self, org, cue_idx, cue, mask, world, reward_fn):
        regs = self._regs(org)
        w_pre, _ = V.L2.TwoSystemV092.address(self, org, cue, mask, regs) if False else self.address__TwoSystemV08(org, cue, mask, regs)
        self._clear_next = w_pre if w_pre >= 0 and w_pre in getattr(self, 'revising', {}) else None
        try:
            return self.episode__V010i(org, cue_idx, cue, mask, world, reward_fn)
        finally:
            self._clear_next = None

    # episode: version of V010i [v09/learners_v010_dev.py:527]
    def episode__V010i(self, org, cue_idx, cue, mask, world, reward_fn):
        n_sup = getattr(self, 'superseded', 0)
        a, r = self.episode__V010f(org, cue_idx, cue, mask, world, reward_fn)
        if getattr(self, 'superseded', 0) > n_sup:
            self._id_update(cue[0], mask[0], a)
            pid = self._proto_of(cue[0], mask[0])
            if pid is not None:
                self.id_bind = getattr(self, 'id_bind', {})
                U, _ = self._id_unit()
                self.id_bind_vec = getattr(self, 'id_bind_vec', [])
                self.id_bind_vec.append((U[pid].copy(), int(self._last_w)))
        return (a, r)

    # episode: version of V010f [v09/learners_v010_dev.py:423]
    def episode__V010f(self, org, cue_idx, cue, mask, world, reward_fn):
        self._org_ref = org
        return self.episode__V010e(org, cue_idx, cue, mask, world, reward_fn)

    # episode: version of V010e [v09/learners_v010_dev.py:381]
    def episode__V010e(self, org, cue_idx, cue, mask, world, reward_fn):
        regs = self._regs(org)
        w_pre, _ = self.address__TwoSystemV08(org, cue, mask, regs)
        theta_saved = self.theta_protect
        if w_pre >= 0 and self.committed is not None and self.committed[w_pre] and (self._last_match < theta_saved):
            pid, rid = (self._proto_of(cue[0], mask[0]), self._register_stimulus(w_pre))
            if pid is not None and pid == rid:
                self.theta_protect = -1.0
                self.identity_reopens = getattr(self, 'identity_reopens', 0) + 1
        try:
            return self.episode__V010d(org, cue_idx, cue, mask, world, reward_fn)
        finally:
            self.theta_protect = theta_saved

    # episode: version of V010d [v09/learners_v010_dev.py:314]
    def episode__V010d(self, org, cue_idx, cue, mask, world, reward_fn):
        if not hasattr(self, 'amb_last'):
            self.amb_last = {}
        regs = self._regs(org)
        w_pre, _ = self.address__TwoSystemV08(org, cue, mask, regs)
        if w_pre >= 0 and w_pre in self.amb_last:
            pc, pm = self.amb_last[w_pre]
            if self._cue_cos(pc, pm, cue[0], mask[0]) < self.theta_new:
                self.amb_fail[w_pre] = 0
        n_sup = getattr(self, 'superseded', 0)
        a, r = self.episode__V010c(org, cue_idx, cue, mask, world, reward_fn)
        if w_pre >= 0:
            if self.amb_fail.get(w_pre, 0) > 0:
                self.amb_last[w_pre] = (cue[0].copy(), mask[0].copy())
            else:
                self.amb_last.pop(w_pre, None)
        if getattr(self, 'superseded', 0) > n_sup and self._may_retire(self._last_w):
            w = self._last_w
            for v in np.flatnonzero(self.carved):
                if v != w and self.key_match(org, cue, mask, regs[v]) >= self.theta_protect:
                    self.carved[v] = False
                    self.committed[v] = False
                    self.streak[v] = 0
                    self.authority.discard(int(v))
                    self.auth_action.pop(int(v), None)
                    self.retired = getattr(self, 'retired', 0) + 1
        return (a, r)

    # episode: version of V010c [v09/learners_v010_dev.py:249]
    def episode__V010c(self, org, cue_idx, cue, mask, world, reward_fn):
        if not hasattr(self, 'auth_action'):
            self.auth_action, self.amb_fail = ({}, {})
        regs = self._regs(org)
        w_pre, fam_pre = self.address__TwoSystemV08(org, cue, mask, regs)
        committed_pre = bool(self.committed[w_pre]) if w_pre >= 0 else False
        match_pre = self._last_match
        theta_saved = self.theta_protect
        if w_pre >= 0 and committed_pre and (match_pre < self.theta_protect) and (self.amb_fail.get(w_pre, 0) + 1 >= self.CONFIRM):
            self.theta_protect = -1.0
        auth_t = self.auth_action.get(w_pre) if w_pre >= 0 and w_pre in getattr(self, 'authority', set()) and committed_pre else None
        n_sup = getattr(self, 'superseded', 0)
        try:
            if auth_t is not None:
                a, r = self._authority_episode(org, cue_idx, cue, mask, world, reward_fn, w_pre, auth_t)
            else:
                a, r = self.episode__V010b(org, cue_idx, cue, mask, world, reward_fn)
        finally:
            self.theta_protect = theta_saved
        if w_pre >= 0:
            amb = not r and committed_pre and (match_pre < theta_saved)
            self.amb_fail[w_pre] = self.amb_fail.get(w_pre, 0) + 1 if amb else 0
        if getattr(self, 'superseded', 0) > n_sup:
            self.auth_action[self._last_w] = a
        return (a, r)

    # episode: version of V010b [v09/learners_v010_dev.py:194]
    def episode__V010b(self, org, cue_idx, cue, mask, world, reward_fn):
        before = getattr(self, 'superseded', 0)
        a, r = self.episode__V010(org, cue_idx, cue, mask, world, reward_fn)
        if getattr(self, 'superseded', 0) > before:
            regs = self._regs(org)
            codes = world.action_codes
            w = self._last_w
            B = self.reps
            cue_b, mask_b = (np.repeat(cue, B, 0), np.repeat(mask, B, 0))
            n = 0
            self._sup_target = a
            while n < self.SUPERSEDE_BUDGET and self._register_says(org, cue_b, mask_b, regs, w, codes) != a:
                with organ_off(org):
                    free, _ = settle_gated(init_state(org.rng, B, org.N), org, org.rng, STEPS, cue_b, mask_b, mu_extra=self.engage(org, regs, w))
                    self.write(org, free, regs[w], cue_b, mask_b, codes[a], +1.0, self.engage(org, regs, w))
                n += 1
            self.authority = getattr(self, 'authority', set()) | {w}
            self.supersede_writes = getattr(self, 'supersede_writes', []) + [n]
        return (a, r)

    # episode: version of V010 [v09/learners_v010_dev.py:29]
    def episode__V010(self, org, cue_idx, cue, mask, world, reward_fn):
        if not hasattr(self, 'revising'):
            self.revising = {}
        regs = self._regs(org)
        if self.last_use is None:
            self.last_use = np.zeros(len(regs), dtype=int)
        self.clock += 1
        codes = world.action_codes
        B = self.reps
        cue_b, mask_b = (np.repeat(cue, B, axis=0), np.repeat(mask, B, axis=0))
        if self.frozen:
            a = int(np.bincount(self.respond(org, cue_idx, cue_b, mask_b, world, rng=org.rng), minlength=4).argmax())
            r = bool(reward_fn(a))
            self.log.append((int(cue_idx), a, int(r), -3, 0))
            return (a, r)
        full_before = self.committed is not None and not (~self.carved).any()
        w, familiar = self.address(org, cue, mask, regs)
        if self.FIX_RECURRENCE and full_before and familiar and w >= 0:
            self._note_recurrence(int(w))                    # once per episode, true interval (clock already advanced)
        self._instrument(cue_idx, w, familiar, cue, mask)
        if w < 0:
            q = np.zeros(org.N)
            q[org.body.hidden] -= self.quench
            free, _ = settle_gated(init_state(org.rng, B, org.N), org, org.rng, STEPS, cue_b, mask_b, mu_extra=q)
            a = int(np.bincount(decode(free[:, L], codes), minlength=4).argmax())
            r = bool(reward_fn(a))
            if r:
                self._archive(cue, mask, a, -1)
                self._proto_update(cue[0], mask[0], a)
            self.log.append((int(cue_idx), a, int(r), -1, int(self.committed.sum())))
            return (a, r)
        self.last_use[w] = self.clock
        mu_extra = self.engage(org, regs, w)
        if familiar or not self.arbitrate or org.T is None:
            ctx = organ_off(org) if familiar and self.arbitrate else __import__('contextlib').nullcontext()
            with ctx:
                free, _ = settle_gated(init_state(org.rng, B, org.N), org, org.rng, STEPS, cue_b, mask_b, mu_extra=mu_extra)
        else:
            free, _ = settle_gated(init_state(org.rng, B, org.N), org, org.rng, STEPS, cue_b, mask_b, mu_extra=mu_extra)
            th = np.angle(free[:, L])
            conf = float(np.abs(np.mean(np.exp(1j * (th[:, None, :] - codes[None, :, :])), axis=2)).max(axis=1).mean())
            if conf < self.tau_conf:
                with organ_off(org):
                    free, _ = settle_gated(init_state(org.rng, B, org.N), org, org.rng, STEPS, cue_b, mask_b, mu_extra=mu_extra)
                self.explored += 1
            else:
                self.proposed += 1
        scores = mouth_scores(free, codes).mean(axis=0)
        if self.supersede_enabled and w in self.revising:
            for f in self.revising[w]:
                scores[f] = -np.inf
            a = int(np.argmax(scores))
        elif self._eliminated(w):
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
            if self.supersede_enabled and w in self.revising:
                old = self.revising.pop(w)
                self.archive = [e for e in self.archive if not (e['reg'] == w and e['action'] != a)]
                self._archive(cue, mask, a, w)
                self.committed[w] = True
                self.streak[w] = self.commit_streak
                with organ_off(org):
                    self.write(org, free, regs[w], cue_b, mask_b, codes[a], +1.0, mu_extra)
                if self.REENGAGE_PROVISIONAL and w in getattr(self, 'provisional', set()):
                    self.provisional.discard(w)              # commit with read authority, no supersede clean-up
                    self.authority = getattr(self, 'authority', set()) | {w}
                    self.provisional_commits = getattr(self, 'provisional_commits', 0) + 1
                else:
                    if not (self.IDENTITY2_FULL and not self._may_retire(w)):
                        self._retire_prototypes(cue[0], mask[0], keep_action=a)
                    self.superseded = getattr(self, 'superseded', 0) + 1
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
            if was_committed and decision == 'protect':
                self.protected_failures += 1
                self.log.append((int(cue_idx), a, int(r), 2, int(self.committed.sum())))
                return (a, r)
            if was_committed and decision == 'reinforce':
                self.log.append((int(cue_idx), a, int(r), 4, int(self.committed.sum())))
                return (a, r)
            if was_committed:
                self._maybe_demote(org, w)
                self.archive = [e for e in self.archive if not (e['reg'] == w and self._cue_cos(e['cue'], e['mask'], cue[0], mask[0]) >= self.theta_new)]
                if self.supersede_enabled:
                    self.revising[w] = {a}
            elif self.supersede_enabled and w in self.revising:
                self.revising[w].add(a)
            self.committed[w] = False
            self.streak[w] = 0
            self.depress(org, regs[w], free)
        self.log.append((int(cue_idx), a, int(r), 0 if familiar else 1, int(self.committed.sum())))
        return (a, r)

    # key_match: version of TwoSystemV08 [v08/learners_v08.py:54]
    def key_match__TwoSystemV08(self, org, cue, mask, units):
        if not self.use_proto:
            return self.key_match__RewardSegEP(org, cue, mask, units)
        m = (int(units[0]) - 32) // len(units)
        u = np.where(mask[0], np.exp(1j * cue[0]), 0.0)
        p = self.proto[m]
        return float(np.abs(np.vdot(p, u)) / (np.linalg.norm(p) * np.linalg.norm(u) + 1e-12))

    # key_match: version of RewardSegEP [w1/learners_w1.py:78]
    def key_match__RewardSegEP(self, org, cue, mask, units):
        u = np.where(mask[0], np.exp(1j * cue[0]), 0.0)
        K = org.C[np.ix_(units, np.arange(0, 16))]
        return float(np.mean(np.abs(K @ u) / (np.linalg.norm(K, axis=1) * np.linalg.norm(u) + 1e-12)))

    # observe: version of TwoSystemEP [two_system/learners_2s.py:185]
    def observe__TwoSystemEP(self, org, cue_idx, cue, mask, consequence, world):
        with organ_off(org):
            self.observe__RewardSegEP(org, cue_idx, cue, mask, consequence, world)

    # observe: version of RewardSegEP [w1/learners_w1.py:186]
    def observe__RewardSegEP(self, org, cue_idx, cue, mask, consequence, world):
        """R6 phase A': the revealed consequence pattern is clamped on L as the EP target (W0's write)."""
        if self.frozen:
            return
        regs = self._regs(org)
        free, w, mu_extra, resets, cue_b, mask_b = self.search(org, cue, mask, regs)
        if mu_extra is None:
            return
        if not self.committed[w]:
            self.crm_key(org, free, regs[w], w)
            self.carved[w] = True
        self.write(org, free, regs[w], cue_b, mask_b, consequence, +1.0, mu_extra)
        self.log.append((int(cue_idx), -1, -1, resets, int(self.committed.sum())))

    # respond: version of V014q3 [v09/learners_v014_dev.py:1317]
    def respond__V014q3(self, org, cue_idx, cue, mask, world, reps=1, rng=None):
        base = self.respond__V010z(org, cue_idx, cue, mask, world, reps=reps, rng=rng)
        if self.SPLIT_INHERIT:
            base = self._split_reads(org, cue, mask, world, reps, rng, base)
        cons = getattr(self, 'consol', {}) or {}
        if not cons or self.committed is None:
            return base
        rng = org.rng if rng is None else rng
        C, M = (np.repeat(np.atleast_2d(cue), reps, 0), np.repeat(np.atleast_2d(mask), reps, 0))
        own = getattr(self, 'own_list', {}) or {}
        rc = []
        for w in np.flatnonzero(self.carved & self.committed):
            L_ = own.get(int(w))
            if L_:
                c = np.sum(L_, axis=0)
                n = np.linalg.norm(c)
                if n > 1e-12:
                    rc.append(c / n)
        if self.REENGAGE_CONSOL:
            rc += self._link_centroids()
        codes = world.action_codes
        B = self.reps
        q = np.zeros(org.N)
        q[org.body.hidden] -= self.quench
        for i in range(C.shape[0]):
            m_c, k = self._consol_best(C[i:i + 1], M[i:i + 1])
            if k is None or m_c < self.theta_new:
                continue
            u = unit_obs(C[i], M[i])
            if self.READ_EXCESS:
                x_r = max((abs(np.vdot(c, u)) - S_law(n) for c, n in self._read_centroids()), default=-1.0)
                t_read = m_c - S_law(len(cons[k]['ex'])) > x_r + self.READ_MARGIN
            else:
                m_r = max((abs(np.vdot(c, u)) for c in rc), default=0.0)
                t_read = m_c > m_r + self.READ_MARGIN
            if t_read:
                fin, _ = self._settle_store_only(init_state(rng, B, org.N), org, rng, org.phys.query_steps, np.repeat(C[i:i + 1], B, 0), np.repeat(M[i:i + 1], B, 0))
                base[i] = int(mouth_scores(fin, codes).mean(0).argmax())
                self.cons_reads = getattr(self, 'cons_reads', 0) + 1
        return base

    # respond: version of V010z [v09/learners_v010_dev.py:1098]
    def respond__V010z(self, org, cue_idx, cue, mask, world, reps=1, rng=None):
        base = self.respond__V010y(org, cue_idx, cue, mask, world, reps=reps, rng=rng)
        if not self.FAMILIAR_READ or self.committed is None or self.P_unit is None:
            return base
        rng = org.rng if rng is None else rng
        C, M = (np.repeat(np.atleast_2d(cue), reps, 0), np.repeat(np.atleast_2d(mask), reps, 0))
        regs = self._regs(org)
        codes = world.action_codes
        B = self.reps
        live = np.flatnonzero(self.carved & self.committed)
        auth = getattr(self, 'authority', set())
        if not live.size:
            return base
        for i in range(C.shape[0]):
            u = unit_obs(C[i], M[i])
            if float(np.abs(self.P_unit.conj() @ u).max()) < self.theta_fam:
                continue
            km = np.array([self.key_match(org, C[i:i + 1], M[i:i + 1], regs[w]) for w in live])
            w = int(live[int(km.argmax())])
            if w in auth or km.max() < theta_join(int(self.n_acc[w])):
                continue
            with organ_off(org):
                fin, _ = settle_gated(init_state(rng, B, org.N), org, rng, org.phys.query_steps, np.repeat(C[i:i + 1], B, 0), np.repeat(M[i:i + 1], B, 0), mu_extra=self.engage(org, regs, w))
            base[i] = int(mouth_scores(fin, codes).mean(0).argmax())
        return base

    # respond: version of V010y [v09/learners_v010_dev.py:1025]
    def respond__V010y(self, org, cue_idx, cue, mask, world, reps=1, rng=None):
        auth = getattr(self, 'authority', set())
        if not auth or self.committed is None:
            return self.respond__V010v(org, cue_idx, cue, mask, world, reps=reps, rng=rng)
        self.authority = set()
        try:
            base = self.respond__V010i(org, cue_idx, cue, mask, world, reps=reps, rng=rng)
        finally:
            self.authority = auth
        rng = org.rng if rng is None else rng
        C, M = (np.repeat(np.atleast_2d(cue), reps, 0), np.repeat(np.atleast_2d(mask), reps, 0))
        regs = self._regs(org)
        codes = world.action_codes
        B = self.reps
        live = np.flatnonzero(self.carved & self.committed)
        if not live.size:
            return base
        for i in range(C.shape[0]):
            km = np.array([self.key_match(org, C[i:i + 1], M[i:i + 1], regs[w]) for w in live])
            w = int(live[int(km.argmax())])
            if w in auth and km.max() >= self.theta_new:
                with organ_off(org):
                    fin, _ = settle_gated(init_state(rng, B, org.N), org, rng, org.phys.query_steps, np.repeat(C[i:i + 1], B, 0), np.repeat(M[i:i + 1], B, 0), mu_extra=self.engage(org, regs, w))
                base[i] = int(mouth_scores(fin, codes).mean(0).argmax())
        return base

    # respond: version of V010v [v09/learners_v010_dev.py:870]
    def respond__V010v(self, org, cue_idx, cue, mask, world, reps=1, rng=None):
        auth = getattr(self, 'authority', set())
        if not auth or self.committed is None:
            return self.respond__V010i(org, cue_idx, cue, mask, world, reps=reps, rng=rng)
        self.authority = set()
        try:
            base = self.respond__V010i(org, cue_idx, cue, mask, world, reps=reps, rng=rng)
        finally:
            self.authority = auth
        rng = org.rng if rng is None else rng
        C, M = (np.repeat(np.atleast_2d(cue), reps, 0), np.repeat(np.atleast_2d(mask), reps, 0))
        regs = self._regs(org)
        codes = world.action_codes
        live = np.flatnonzero(self.carved & self.committed)
        if not live.size:
            return base
        for i in range(C.shape[0]):
            km = np.array([self.key_match(org, C[i:i + 1], M[i:i + 1], regs[w]) for w in live])
            w = int(live[int(km.argmax())])
            if w in auth and km.max() >= self.theta_new:
                with organ_off(org):
                    fin, _ = settle_gated(init_state(rng, 1, org.N), org, rng, org.phys.query_steps, C[i:i + 1], M[i:i + 1], mu_extra=self.engage(org, regs, w))
                base[i] = int(mouth_scores(fin, codes).argmax(1)[0])
        return base

    # respond: version of V010i [v09/learners_v010_dev.py:540]
    def respond__V010i(self, org, cue_idx, cue, mask, world, reps=1, rng=None):
        base = self.respond__V010d(org, cue_idx, cue, mask, world, reps=reps, rng=rng)
        binds = getattr(self, 'id_bind_vec', [])
        if not binds:
            return base
        U, th = self._id_unit()
        rng = org.rng if rng is None else rng
        C, M = (np.repeat(np.atleast_2d(cue), reps, 0), np.repeat(np.atleast_2d(mask), reps, 0))
        regs = self._regs(org)
        codes = world.action_codes
        for i in range(C.shape[0]):
            u = unit_obs(C[i], M[i])
            sims = [abs(np.vdot(v, u)) for v, w in binds]
            j = int(np.argmax(sims))
            v, w = binds[j]
            if sims[j] >= th and w in getattr(self, 'authority', set()) and self.committed[w]:
                if U is not None and float(np.abs(U.conj() @ u).max()) <= sims[j] + 1e-09:
                    with organ_off(org):
                        fin, _ = settle_gated(init_state(rng, 1, org.N), org, rng, org.phys.query_steps, C[i:i + 1], M[i:i + 1], mu_extra=self.engage(org, regs, w))
                    base[i] = int(mouth_scores(fin, codes).argmax(1)[0])
        return base

    # respond: version of V010d [v09/learners_v010_dev.py:339]
    def respond__V010d(self, org, cue_idx, cue, mask, world, reps=1, rng=None):
        saved = self.theta_protect
        self.theta_protect = self.theta_new
        try:
            base = self.respond__V010b(org, cue_idx, cue, mask, world, reps=reps, rng=rng)
        finally:
            self.theta_protect = saved
        return base

    # respond: version of V010b [v09/learners_v010_dev.py:217]
    def respond__V010b(self, org, cue_idx, cue, mask, world, reps=1, rng=None):
        saved = self.fam_register_read
        self.fam_register_read = False
        try:
            base = self.respond__V010(org, cue_idx, cue, mask, world, reps=reps, rng=rng)
        finally:
            self.fam_register_read = saved
        auth = getattr(self, 'authority', set())
        if not auth or self.committed is None:
            return base
        rng = org.rng if rng is None else rng
        C, M = (np.repeat(np.atleast_2d(cue), reps, 0), np.repeat(np.atleast_2d(mask), reps, 0))
        regs = self._regs(org)
        carved = np.flatnonzero(self.carved)
        codes = world.action_codes
        for i in range(C.shape[0]):
            km = np.array([self.key_match(org, C[i:i + 1], M[i:i + 1], regs[w]) for w in carved])
            w = int(carved[int(km.argmax())])
            if w in auth and self.committed[w] and (km.max() >= self.theta_protect):
                with organ_off(org):
                    fin, _ = settle_gated(init_state(rng, 1, org.N), org, rng, org.phys.query_steps, C[i:i + 1], M[i:i + 1], mu_extra=self.engage(org, regs, w))
                base[i] = int(mouth_scores(fin, codes).argmax(1)[0])
        return base

    # respond: version of V010 [v09/learners_v010_dev.py:148]
    def respond__V010(self, org, cue_idx, cue, mask, world, reps=1, rng=None):
        base_read = lambda c, m: self.respond__TwoSystemV091(org, cue_idx, c, m, world, reps=1, rng=rng)
        rng = org.rng if rng is None else rng
        C, M = (np.atleast_2d(cue), np.atleast_2d(mask))
        C = np.repeat(C, reps, axis=0)
        M = np.repeat(M, reps, axis=0)
        if self.committed is None or self.P_unit is None:
            return base_read(C, M)
        regs = self._regs(org)
        carved = np.flatnonzero(self.carved)
        codes = world.action_codes
        out = []
        for i in range(C.shape[0]):
            c1, m1 = (C[i:i + 1], M[i:i + 1])
            cue_fam = float(np.abs(self.P_unit.conj() @ unit_obs(c1[0], m1[0])).max()) >= self.theta_fam
            km = np.array([self.key_match(org, c1, m1, regs[w]) for w in carved]) if carved.size else np.zeros(0)
            w = int(carved[int(km.argmax())]) if carved.size else -1
            ans = None
            if self.fam_register_read and cue_fam and (w >= 0) and self.committed[w] and (km.max() >= self.theta_protect):
                with organ_off(org):
                    fin, _ = settle_gated(init_state(rng, 1, org.N), org, rng, org.phys.query_steps, c1, m1, mu_extra=self.engage(org, regs, w))
                ans = int(mouth_scores(fin, codes).argmax(1)[0])
            elif self.hop_enabled and (not cue_fam) and (w >= 0):
                with organ_off(org):
                    fin, _ = settle_gated(init_state(rng, 4, org.N), org, rng, org.phys.query_steps, np.repeat(c1, 4, 0), np.repeat(m1, 4, 0), mu_extra=self.engage(org, regs, w))
                p = np.angle(np.exp(1j * np.angle(fin[:, L])).mean(0))
                if float(np.abs(self.P_unit.conj() @ unit_obs(p, np.ones(16, bool))).max()) >= self.theta_fam:
                    ans = int(base_read(p[None], np.ones((1, 16), bool))[0])
                    self.hops = getattr(self, 'hops', 0) + 1
            if ans is None:
                ans = int(base_read(c1, m1)[0])
            out.append(ans)
        return np.array(out)

    # respond: version of TwoSystemV091 [v09/learners_v091.py:192]
    def respond__TwoSystemV091(self, org, cue_idx, cue, mask, world, reps=1, rng=None):
        codes = world.action_codes
        rng = org.rng if rng is None else rng
        cue_r = np.repeat(np.atleast_2d(cue), reps, axis=0)
        mask_r = np.repeat(np.atleast_2d(mask), reps, axis=0)
        n = cue_r.shape[0]
        w0 = init_state(rng, n, org.N)
        fam = np.zeros(n, bool)
        if self.P_unit is not None:
            U = np.stack([unit_obs(cue_r[i], mask_r[i]) for i in range(n)])
            fam = np.abs(U @ self.P_unit.conj().T).max(axis=1) >= self.theta_fam
        T_rule = self.T_rule
        if T_rule is None or not np.abs(T_rule).any():
            fam[:] = True
        else:
            Z = np.where(mask_r, np.exp(1j * cue_r), 0.0)
            fam |= np.abs(Z[:, IU] * Z[:, JU] @ T_rule.T).sum(axis=1) <= 1e-12
        out = np.zeros(n, int)
        T_dense = org.T
        try:
            for sel, T in ((fam, T_dense), (~fam, T_rule)):
                rows = np.flatnonzero(sel)
                if rows.size:
                    org.T = T
                    out[rows] = mouth_scores(self._gated_settle(org, rng, w0[rows], cue_r[rows], mask_r[rows]), codes).argmax(axis=1)
        finally:
            org.T = T_dense
        self.fam_log.append(float(fam.mean()))
        return out

    # search: version of RewardSegEP [w1/learners_w1.py:98]
    def search__RewardSegEP(self, org, cue, mask, regs):
        B = self.reps
        cue_b, mask_b = (np.repeat(cue, B, axis=0), np.repeat(mask, B, axis=0))
        mu_extra = np.zeros(org.N)
        resets = 0
        free, _ = settle_gated(init_state(org.rng, B, org.N), org, org.rng, STEPS, cue_b, mask_b)
        while True:
            w = self._winner(org, free)
            if not self.carved[w] or self.key_match(org, cue, mask, regs[w]) >= self.vigilance:
                return (free, w, mu_extra, resets, cue_b, mask_b)
            if resets >= self.max_resets:
                return (free, w, None, resets, cue_b, mask_b)
            mu_extra[regs[w]] -= self.quench
            resets += 1
            free, _ = settle_gated(init_state(org.rng, B, org.N), org, org.rng, STEPS, cue_b, mask_b, mu_extra=mu_extra)

    # sleep: version of V014t [v09/learners_v014_dev.py:372]
    def sleep__V014t(self, org, world):
        r = self.sleep__V014s(org, world)
        self._sleep_epoch = getattr(self, '_sleep_epoch', 0) + 1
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
        self.ls_log = getattr(self, 'ls_log', []) + [(bool(ok), round(float(before), 3), round(float(after), 3), len(items))]
        return r

    # sleep: version of V014s [v09/learners_v014_dev.py:280]
    def sleep__V014s(self, org, world):
        if not self.consol_replay:
            return self.sleep__TwoSystemV092(org, world) if not getattr(self, 'consol', {}) else self.sleep__V014r(org, world)
        extra = []
        if self.committed is not None:
            for w in np.flatnonzero(self.carved & self.committed):
                w = int(w)
                t = getattr(self, 'mem_action', {}).get(w)
                if t is None:
                    continue
                extra += [{'cue': c.copy(), 'mask': m.copy(), 'action': int(a), 'reg': w} for c, m, a in getattr(self, 'own_raw', {}).get(w, []) if a == t]
        for k, d in getattr(self, 'consol', {}).items():
            extra += [{'cue': c.copy(), 'mask': m.copy(), 'action': int(a), 'reg': -100 - k} for c, m, a in d['ex']]
        if not extra:
            return self.sleep__TwoSystemV092(org, world)
        saved = self.archive
        self.archive = list(saved) + extra
        try:
            return self.sleep__TwoSystemV092(org, world)
        finally:
            self.archive = saved

    # sleep: version of V014r [v09/learners_v014_dev.py:221]
    def sleep__V014r(self, org, world):
        cons = getattr(self, 'consol', {})
        if not (self.consol_replay and cons):
            return self.sleep__TwoSystemV092(org, world)
        extra = [{'cue': c.copy(), 'mask': m.copy(), 'action': int(a), 'reg': -100 - k} for k, d in cons.items() for c, m, a in d['ex']]
        saved = self.archive
        self.archive = list(saved) + extra
        try:
            return self.sleep__TwoSystemV092(org, world)
        finally:
            self.archive = saved

    # sleep: version of TwoSystemV092 [v09/learners_v092.py:127]
    def sleep__TwoSystemV092(self, org, world):
        if self.frozen or self.replay == 'none' or org.T is None or (not self.archive):
            return
        self._sleep_ep_replay(org, world)
        self._absorb()
        if not self.P_ph:
            return
        self._n_sleep += 1
        codes = world.action_codes
        drives, wts = ([], [])
        for k, (ph, a, cnt) in enumerate(zip(self.P_ph, self.P_act, self.P_cnt)):
            seen = cnt > 0
            z = np.where(seen, ph / np.maximum(np.abs(ph), 1e-12), 0.0)
            x = body_drive(org, self, np.angle(z), seen, codes[a], 7919 * self._n_sleep + self._seed_base * 1000 + k, K_REPLAY)
            r = site_reliability(ph, cnt)
            drives.append(x)
            wts.append(np.broadcast_to((r[IU] * r[JU])[None, :], x.shape).copy())
        if self.replay == 'random':
            rng = np.random.default_rng([self._seed_base, self._n_sleep, 5])
            drives = [x * np.exp(1j * rng.uniform(0, 2 * np.pi)) for x in drives]
        self.T_rule = self._cap_T_rows(cgp_organ(drives, wts))
        self.diag.append({'protos': len(self.P_sum), 'rule_nz': int((np.abs(self.T_rule) > 0).sum()), 'theta_fam': round(float(self.theta_fam), 4)})

    # slow_accuracy: version of V013a [v09/learners_v013_dev.py:50]
    def slow_accuracy__V013a(self, org, codes):
        prot = self._protected_set()
        if not prot or org.T is None:
            self.sleep_validation = getattr(self, 'sleep_validation', []) + ['archive']
            return self.slow_accuracy__TwoSystemEP(org, codes)
        self.sleep_validation = getattr(self, 'sleep_validation', []) + ['committed']
        cue = np.stack([e[0] for e in prot])
        mask = np.stack([e[1] for e in prot])
        rng = np.random.default_rng([777, len(prot)])
        w_, _ = self._settle_store_only(init_state(rng, len(prot), org.N), org, rng, org.phys.query_steps, cue, mask)
        return float(np.mean(decode(w_[:, L], codes) == np.array([e[2] for e in prot])))

    # slow_accuracy: version of TwoSystemEP [two_system/learners_2s.py:222]
    def slow_accuracy__TwoSystemEP(self, org, codes):
        if not self.archive or org.T is None:
            return 0.0
        if len(self.archive) <= self.held:
            sample = self.archive
        else:
            idx = np.random.default_rng([778, len(self.archive)]).choice(len(self.archive), self.held, replace=False)
            sample = [self.archive[i] for i in sorted(idx)]
        cue = np.stack([e['cue'] for e in sample])
        mask = np.stack([e['mask'] for e in sample])
        rng = np.random.default_rng([777, len(sample)])
        w, _ = self._settle_store_only(init_state(rng, len(sample), org.N), org, rng, org.phys.query_steps, cue, mask)
        return float(np.mean(decode(w[:, L], codes) == np.array([e['action'] for e in sample])))

    # state: version of TwoSystemEP [two_system/learners_2s.py:278]
    def state__TwoSystemEP(self):
        s = self.state__RewardSegEP()
        s.update({'archive': len(self.archive), 'sleeps': len(self.sleep_log), 'recycled': self.recycled, 'proposed': self.proposed, 'explored': self.explored, 'sleep_accepted': int(sum((x[0] for x in self.sleep_log)))})
        return s

    # state: version of RewardSegEP [w1/learners_w1.py:203]
    def state__RewardSegEP(self):
        f = lambda a: None if a is None else [int(x) for x in a]
        return {'committed': f(self.committed), 'carved': f(self.carved), 'streak': f(self.streak), 'n_acc': f(self.n_acc)}

    # write: version of V010j [v09/learners_v010_dev.py:572]
    def write__V010j(self, org, free, units, cue_b, mask_b, target, s, mu_extra):
        if getattr(self, '_clear_next', None) is not None:
            self._clear_outputs(org, self._clear_next)
            self._clear_next = None
        return self.write__TwoSystemEP(org, free, units, cue_b, mask_b, target, s, mu_extra)

    # write: version of TwoSystemEP [two_system/learners_2s.py:62]
    def write__TwoSystemEP(self, org, free, units, cue_b, mask_b, target, s, mu_extra):
        phys = org.phys
        tgt = np.repeat(target[None, :], cue_b.shape[0], axis=0)
        seed = int(org.rng.integers(2 ** 63))
        _, s_to = settle_gated(free, org, np.random.default_rng(seed), STEPS, cue_b, mask_b, tgt, +self.nu, phys.ep_burn_in, phys.ep_samples, phys.ep_stride, mu_extra=mu_extra)
        _, s_aw = settle_gated(free, org, np.random.default_rng(seed), STEPS, cue_b, mask_b, tgt, -self.nu, phys.ep_burn_in, phys.ep_samples, phys.ep_stride, mu_extra=mu_extra)
        contrast = (pair_moments(s_to) - pair_moments(s_aw)) / (2.0 * self.nu)
        W = np.zeros((org.N, org.N), dtype=bool)
        W[np.ix_(units, np.arange(0, 32))] = True
        W[np.ix_(np.arange(0, 32), units)] = True
        W[np.ix_(units, units)] = True
        org.C = project(np.where(W, org.C + s * self.eta * contrast, org.C), org.mask, org.body.hermitian, phys.entry_cap)

    # function learners_2s.address [two_system/learners_2s.py:84]
    def fn__learners_2s__address(self, org, cue, mask, regs):
        """(register, familiar) for one presentation; register -1 when nothing may be engaged."""
        carved = np.flatnonzero(self.carved)
        if carved.size:
            m = np.array([self.key_match(org, cue, mask, regs[w]) for w in carved])
            if m.max() >= self.theta_new:
                return (int(carved[int(m.argmax())]), True)
        free = np.flatnonzero(~self.carved)
        if free.size:
            return (int(free[0]), False)
        unc = np.flatnonzero(~self.committed)
        if not unc.size:
            return (-1, False)
        w = int(unc[np.argmin(self.last_use[unc])])
        self.carved[w], self.streak[w], self.n_acc[w] = (False, 0, 0)
        C = org.C.copy()
        C[np.ix_(regs[w], np.arange(16, 32))] = 0.0
        C[np.ix_(np.arange(16, 32), regs[w])] = 0.0
        org.C = C
        self.recycled += 1
        return (w, False)

    _absorb = _absorb__V013d
    _all_say = _all_say__V010v
    _archive = _archive__TwoSystemEP
    _authority_episode = _authority_episode__V010w
    _best_identity = _best_identity__V010x
    _clear_outputs = _clear_outputs__V010j
    _coarse_proto_of = _coarse_proto_of__V010e
    _coarse_update = _coarse_update__V012d
    _confirm_change = _confirm_change__V014h
    _cons_decide = _cons_decide__V014q2
    _consol_best = _consol_best__V014q2
    _contested = _contested__V014p
    _cue_cos = _cue_cos__TwoSystemEP
    _decay_cus = _decay_cus__V011a
    _eliminated = _eliminated__V010z3
    _evict_gate = _evict_gate__V014q
    _evidence = _evidence__V010v
    _evidence_match_floor = _evidence_match_floor__V011a
    _fails = _fails__V014a
    _floor_eps = _floor_eps__V011a
    _free_register = _free_register__V010z
    _gated_settle = _gated_settle__TwoSystemV091
    _id_eps = _id_eps__V011a
    _id_unit = _id_unit__V013d
    _id_update = _id_update__V010h
    _instrument = _instrument__V014o
    _ls_T = _ls_T__V014t
    _ls_items = _ls_items__V014t
    _neg_find = _neg_find__V014n
    _noreg_episode = _noreg_episode__V014q3
    _note_recurrence = _note_recurrence__V014s
    _organ_answers = _organ_answers__V014r
    _protected_set = _protected_set__V014r
    _proto_of = _proto_of__V010u
    _proto_update = _proto_update__V012d
    _proto_write = _proto_write__TwoSystemV08
    _register_says = _register_says__V010e
    _register_stimulus = _register_stimulus__V010u
    _regs = _regs__RewardSegEP
    _release = _release__V014y
    _reliable_rewrite = _reliable_rewrite__V010w
    _reopen_decision = _reopen_decision__V010s
    _retire_prototypes = _retire_prototypes__V011b
    _retire_stale = _retire_stale__V011b
    _run_eps = _run_eps__V011c
    _stale_k = _stale_k__V014s
    _surprise_grant = _surprise_grant__V010t
    _surprise_source = _surprise_source__V010x
    _tau = _tau__V011a
    _theta_merge = _theta_merge__V010z2
    _try_release = _try_release__V014i
    _winner = _winner__RewardSegEP
    address = address__V014y
    crm_key = crm_key___EncodeKeys
    depress = depress__RewardSegEP
    engage = engage__V012a
    episode = episode___EncodeKeys
    key_match = key_match__TwoSystemV08
    observe = observe__TwoSystemEP
    respond = respond__V014q3
    search = search__RewardSegEP
    sleep = sleep__V014t
    slow_accuracy = slow_accuracy__V013a
    state = state__TwoSystemEP
    write = write__V010j


# class attributes: the live constants and flags of the legacy class, copied exactly
import learners_v014_dev as _LEGACY  # noqa: E402
for _n in dir(_LEGACY.V014q3k):
    if _n.startswith('__'):
        continue
    _v = getattr(_LEGACY.V014q3k, _n)
    if not callable(_v) and not hasattr(NurseryV015, _n):
        setattr(NurseryV015, _n, _v)


class NurseryV015Legacy(NurseryV015):
    """Every v0.15 fix off: replays learners_v014_dev.V014q3k exactly (v15/equivalence)."""
    FIX_RECURRENCE = False
    FIX_CONSOL_KEYS = False
    FIX_ALPHA_LOOKS = False
    T_ROW_CAP = None
    FIX_DISCONNECT = False


class NurseryV015NoDisconnect(NurseryV015):
    """v0.15 with FIX_DISCONNECT off (one-factor ablation of the largest behavioural change)."""
    FIX_DISCONNECT = False


class NurseryV015R(NurseryV015):
    """v0.15 with both integration flags: prediction error re-engages the fast system (DESIGN.md section 4)."""
    REENGAGE_CONSOL = True
    SPLIT_INHERIT = True


class NurseryV015RConsol(NurseryV015):
    """One-factor: REENGAGE_CONSOL only."""
    REENGAGE_CONSOL = True


class NurseryV015R2(NurseryV015):
    """REENGAGE_CONSOL with the provisional register (d117; rejected, DESIGN.md section 4). SPLIT_INHERIT off."""
    REENGAGE_CONSOL = True
    REENGAGE_PROVISIONAL = True


class NurseryV015R3(NurseryV015):
    """REENGAGE_CONSOL, full revising mode, linked evidence never revokes (defined; not measured)."""
    REENGAGE_CONSOL = True
    LINK_REVOKES = False


class NurseryV015U(NurseryV015):
    """The unified identity candidate (d119): re-engagement, two-sided identity decision with demotion, size-aware
    reads, near-copy exclusion and split routing, attainable permutation test. DESIGN.md section 5."""
    REENGAGE_CONSOL = True
    READ_EXCESS = True
    PERM_N = 1999
    SPLIT_EXCESS = True
    IDENTITY2 = True


class NurseryV015U2(NurseryV015U):
    """NurseryV015U with the missed revising-retirement gate (IDENTITY2_FULL) and clean repurposing (FIX_REPURPOSE)."""
    IDENTITY2_FULL = True
    FIX_REPURPOSE = True


class NurseryV015U3(NurseryV015U2):
    """NurseryV015U2 with the split-target fix of FIX_REPURPOSE (REPURPOSE_V2)."""
    REPURPOSE_V2 = True


class NurseryV015U4(NurseryV015U3):
    """NurseryV015U3, but an undecided identity decision splits instead of demoting (UNDECIDED_SPLIT)."""
    UNDECIDED_SPLIT = True


class NurseryV015U5(NurseryV015U4):
    """NurseryV015U4 with the near-copy release guard (NEAR_RELEASE_GUARD)."""
    NEAR_RELEASE_GUARD = True


class NurseryV015R4(NurseryV015):
    """REENGAGE_CONSOL, full revising mode, linked evidence never revokes, size-aware read (d118; DESIGN.md s. 4)."""
    REENGAGE_CONSOL = True
    LINK_REVOKES = False
    READ_EXCESS = True

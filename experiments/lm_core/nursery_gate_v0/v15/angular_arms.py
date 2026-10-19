"""Proposal P1 (research_night/separation, 2026-10-19): the identity decision with the ANGULAR statistic.

AngularIdentityU3 = d187b (alloc_arms.TopUpWeakestRecycleU3) with ONLY the identity decision's statistics replaced:
  split side       _two_class_p  (U3: two_class_p, a 1999-relabeling permutation test on stored observations)
  'changed' side   _l1_stat / _near_p  (U3: the L1 statistic against v15/results/l1_near_tables.npz)
Every caller is unchanged and still decides: _confirm_change__V014h (learner_v015.py:634-691: split if p <= alpha, then
'changed' if p_near <= alpha, else defer / demote at the late look) and _cons_decide__V014q2 (693-724, CONS_LOOKS).
sep_checks / near_checks / cons_checks keep their tuple formats: (w, k, n_own, round(p, 3), round(D, 4), late),
(w, k, n_own, round(p_near, 4), late), (k, round(p, 4), round(p_near, 4)); the logged statistic is now D.
_confirm_change is NOT overridden: the derivation needs no change to the decision logic, only to its statistics.

THE STATISTIC. Let R_O and R_F be per-site sums of unit phasors over the register's own observations (own_list[w],
the success key) and its counted failures (_fails(w)); masked sites contribute 0. Then
    D = sum_j (kappa |R_F,j| - kappa0)_+ * (1 - cos(arg R_F,j - arg R_O,j))     over sites seen by both sums.
Derivation: the Bayes log-likelihood ratio of "the failures are the register's own stimulus A" against "a near copy
S = A + VM(0, kappa0)" is, per site with A known,
    kappa Re(R e^{-iA}) - log I0(|kappa R + kappa0 e^{iA}|) + log I0(kappa0)
  = -(kappa |R| - kappa0)(1 - cos phi) + O(log |R|)     for |kappa R| >> kappa0, phi = arg R - A,
so D is its large-|R| limit with A replaced by the own key's phase (small D: same stimulus -> 'changed'; large D:
another stimulus -> split). The amplitude fluctuations of the resultants cancel (the L1 statistic keeps them, which is
why it confirms genuine changes only ~60% of the time by failure 6).
  kappa  = A1^{-1}(R1) = 4.0: R1 = learner_v015.R1 = I1/I0(KAPPA_WORLD) = 0.8635 is the L1 law's per-site resultant
           length, the resultant a register's key accumulates per observed site; the self-test also re-estimates kappa
           from captured registers' own lists.
  kappa0 = A1^{-1}(rho0) = 5.3047 for rho0 = 0.9, the protected near-copy overlap of the existing two-sided decision
           (v15/identity_tables.py, DESIGN 5.5).
  p-values from per-(n, k) tables (identity_tables_angular.py) simulated from the W1 world model (kappa 4, 11 of 16
           sites seen, near copies as suites_v013.similar_world) WITH the learner's evidence floor on counted failures
           (max(theta_new, theta_join(n_acc)), learner_v015.py:884-886, 1289-1302), which the L1 tables omit:
           p_split = P_same(D >= d), p_changed = P_near rho0(D <= d). No tuned constant.

VALIDATION (toys, no organism; own 32, looks 3-5 at 0.002 and 6 at 0.044, outcomes by failure 6):
  research toys (identity_physical.py / identity_selected.py; tables in the same regime as the data):
    same stimulus  'changed' 0.938 (L1 0.639; exact Bayes LLR 0.949), undecided 0.015 (L1 0.314)
    rho 0.8 copy   split 0.997 (L1 0.966), undecided 0.001 (L1 0.031);  rho 0.9 copy split 0.950 (L1 0.753)
    with the evidence floor, L1 tables built without it give false 'changed' 0.076 on rho 0.9 copies (nominal 0.044)
  the shipped tables (identity_tables_angular.py --validate, along the learner's (n_acc, floor) diagonal):
    same stimulus 'changed' 0.904-0.928 (n 32), 0.73-0.76 (n 10); false split <= 0.043 per test
    rho 0.8 copies split 0.990-0.993, undecided <= 0.6%;  false 'changed' on rho0 copies <= 0.047 per test (budget 0.05)

TABLE PATH: angular_tables.npz next to this module (else ./results/angular_tables.npz); loaded once per process into a
module cache (nothing is stored on the learner, so learners still pickle). The table's rho0 and kappa are checked.

UNCHANGED (deliberately; the arm is a clean statistic swap): every other path of d187b, including the untested reopen
when a register has fewer than 3 own observations (_confirm_change__V014h returns True there, learner_v015.py:636-637;
research proposal P5) and the per-look levels. The statistic draws no random numbers: the local rng that
_confirm_change creates is ignored, so no other random stream moves. Decisions differ from d187b from the first
identity test on, so training diverges: compare against d187b with noise replicates (near-copy A kept SD ~0.10/seed)."""
import json
import math
import os
import sys

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import learner_v015 as LV  # noqa: E402
from alloc_arms import TopUpWeakestRecycleU3  # noqa: E402

TABLE_FILE = "angular_tables.npz"
_TABLES = {}


# Bessel ratio I_{k}/I_0 by Gauss's continued fraction (v09/scipy_free_bessel.py, verbatim; the runtime has no scipy)
def _ratio_next(n, x, depth=None):
    if x == 0.0:
        return 0.0
    depth = depth or int(60 + 4 * x)
    t = 2.0 * (n + depth)
    for m in range(depth - 1, 0, -1):
        t = 2.0 * (n + m) + x * x / t
    return x / t


def iv_ratio(k, x):
    r = 1.0
    for n in range(k):
        r *= _ratio_next(n, x)
    return r


def a1_inv(r):
    """kappa with I1/I0(kappa) = r."""
    lo, hi = 1e-6, 1e4
    for _ in range(200):
        mid = math.sqrt(lo * hi)
        lo, hi = (mid, hi) if iv_ratio(1, mid) < r else (lo, mid)
    return math.sqrt(lo * hi)


KAPPA = a1_inv(float(LV.R1))          # 4.0: the world's noise concentration, from the L1 law's resultant R1


def phasor_sum(U):
    """Per-site sum of unit phasors of observation rows U (m, 16) (unit_obs rows rescaled to modulus-1 entries)."""
    U = np.atleast_2d(np.asarray(U, dtype=complex))
    mag = np.abs(U)
    return np.where(mag > 0, U / np.maximum(mag, 1e-300), 0.0).sum(axis=0)


def angular_D(own, fails, kappa, kappa0):
    """The angular statistic D for own observations and failures (lists or arrays of unit_obs rows)."""
    RO, RF = phasor_sum(own), phasor_sum(fails)
    aO, aF = np.abs(RO), np.abs(RF)
    both = (aO > 0) & (aF > 0)
    cosd = np.where(both, np.real(RF * np.conj(RO)) / np.maximum(aO * aF, 1e-300), 1.0)
    w = np.maximum(kappa * aF - kappa0, 0.0)
    return float(np.sum(np.where(both, w * (1.0 - cosd), 0.0)))


def load_table(fname=TABLE_FILE):
    if fname in _TABLES:
        return _TABLES[fname]
    for d in (HERE, os.path.join(HERE, "results")):
        path = os.path.join(d, fname)
        if os.path.exists(path):
            break
    else:
        raise FileNotFoundError(f"{fname} not found next to {__file__} or in its results/ directory "
                                "(build it with identity_tables_angular.py)")
    with np.load(path) as z:
        tab = {"levels": z["levels"], "same_q": z["same_q"], "near_q": z["near_q"], "n_values": z["n_values"],
               "k_values": z["k_values"], "meta": json.loads(str(z["meta"])), "path": path}
    _TABLES[fname] = tab
    return tab


class AngularIdentityU3(TopUpWeakestRecycleU3):
    """d187b with the identity decision's statistics replaced by the angular statistic D (module docstring)."""
    ANGULAR_RHO0 = 0.9
    ANGULAR_TABLE = TABLE_FILE

    def _angular_table(self):
        tab = load_table(self.ANGULAR_TABLE)
        m = tab["meta"]
        if abs(float(m["rho0"]) - self.ANGULAR_RHO0) > 1e-9 or abs(float(m["kappa"]) - KAPPA) > 1e-6:
            raise ValueError(f"{tab['path']}: rho0 {m['rho0']} / kappa {m['kappa']} do not match the arm "
                             f"({self.ANGULAR_RHO0} / {KAPPA})")
        return tab

    @staticmethod
    def _angular_cell(tab, n, k):
        """Table indices for (n own, k failures), clamped to the tabulated range (n 3-32, k 3-16) as _near_p clamps."""
        nv, kv = tab["n_values"], tab["k_values"]
        ni = min(max(int(n), int(nv[0])), int(nv[-1])) - int(nv[0])
        ki = min(max(int(k), int(kv[0])), int(kv[-1])) - int(kv[0])
        return ni, ki

    def _angular_D(self, own, fails):
        return angular_D(own, fails, KAPPA, float(self._angular_table()["meta"]["kappa0"]))

    def _two_class_p(self, O, F, rng):
        """Split side: p = P_same(D >= d) for n = len(O) own observations and k = len(F) failures; returns (p, D) as
        two_class_p returns (p, statistic). rng is not used."""
        tab = self._angular_table()
        d = self._angular_D(O, F)
        ni, ki = self._angular_cell(tab, len(O), len(F))
        p = 1.0 - float(np.interp(d, tab["same_q"][ni, ki], tab["levels"]))
        self.angular_tests = getattr(self, 'angular_tests', 0) + 1
        return p, d

    def _l1_stat(self, own, fails):
        """'Changed' side statistic: D itself (callers pass it straight to _near_p)."""
        return self._angular_D(own, fails)

    def _near_p(self, n, k, t):
        """p_changed = P(D <= t | near copy at overlap rho0): small when the failures are implausibly well aligned with
        the own key for a near copy (positive evidence of the same stimulus)."""
        tab = self._angular_table()
        ni, ki = self._angular_cell(tab, n, k)
        return float(np.interp(float(t), tab["near_q"][ni, ki], tab["levels"]))


class AngularIdentityRho95U3(AngularIdentityU3):
    """OPTIONAL variant: protected overlap rho0 = 0.95 (table angular_tables_rho095.npz). Protects 0.9-0.95 copies
    (false 'changed' on rho 0.9 copies ~0.01) but confirms genuine changes by failure 6 only ~0.50 of the time at
    n = 32 (identity_tables_angular.py --rho0 0.95 --validate): expect R5 to suffer. For the R4/R5 trade-off only."""
    ANGULAR_RHO0 = 0.95
    ANGULAR_TABLE = "angular_tables_rho095.npz"

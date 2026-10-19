"""d186: the recycling choice. When no carved register matches a presentation and no register is free, the learner
recycles the LEAST RECENTLY USED uncommitted register (learner_v015.fn__learners_2s__address). In the capacity suite
24 cues share 16 registers; with a working set larger than the pool, LRU evicts exactly the register whose cue is most
overdue, i.e. about to return (LRU thrashing; RegisterRecycling.lean). Recycling then interrupts the six-success streaks
a commit needs, and a run that has not committed about 7 registers by the end of day 2 keeps churning (~100 recycles a
day) and ends with fewer committed registers (DESIGN 8.9, d185 churn traces).
- StreakProtectV4 (d186): V4 (gated_arms.DriveIndexHopTwinU3) recycling the uncommitted register with the SHORTEST
  streak, least recently used among ties, so registers close to committing are kept.
- WeakestRecycleV4 (d186b): the physical form. Each streak write raises a register's output current along its code by
  about 0.1 (EPWriteGrowth), so the register with the WEAKEST output bonds (smallest along-code current
  |c_a^H C[L, units]| / 4 over the action codes) is recycled, least recently used among ties: the choice is read from
  the couplings, not from the streak counter.
- TopUpWeakestRecycleU3 (d187b): d180 with d186b's recycling choice (the commit bit and the recycling choice both
  read from the couplings).
Everything else (the eviction gate, release, the read) is V4's."""
import os
import sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np  # noqa: E402
from gated_arms import DriveIndexHopTwinU3  # noqa: E402
from commit_arms import PhysCommitTopUpU3  # noqa: E402

LIDX = np.arange(16, 32)


class StreakProtectMixin:
    """The recycling choice of d186 (shortest streak, then least recently used), for any NurseryV015U3 arm."""

    def _recycle_order(self, org, regs, unc):
        return np.lexsort((self.last_use[unc], self.streak[unc]))      # shortest streak first, then least recently used

    def fn__learners_2s__address(self, org, cue, mask, regs):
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
        order = self._recycle_order(org, regs, unc)
        w = int(unc[order[0]])
        if int(self.streak[w]) > 0:
            self.recycled_streaking = getattr(self, 'recycled_streaking', 0) + 1
        self.carved[w], self.streak[w], self.n_acc[w] = (False, 0, 0)
        C = org.C.copy()
        C[np.ix_(regs[w], np.arange(16, 32))] = 0.0
        C[np.ix_(np.arange(16, 32), regs[w])] = 0.0
        org.C = C
        self.recycled += 1
        return (w, False)


class StreakProtectV4(StreakProtectMixin, DriveIndexHopTwinU3):
    pass


class TopUpStreakProtectU3(StreakProtectMixin, PhysCommitTopUpU3):
    """d187: d180 (the physical commit read and the output-only top-up after a supersede episode) with d186's
    recycling choice. The two touch disjoint steps: d180 the read and the end of supersede episodes, d186 the choice
    of the register to recycle."""
    pass


class WeakestRecycleV4(StreakProtectV4):
    def _recycle_order(self, org, regs, unc):
        codes = getattr(self, '_codes', None)
        cexp = np.exp(1j * np.asarray(codes))
        act = np.array([(np.linalg.norm(np.conj(cexp) @ org.C[np.ix_(LIDX, np.atleast_1d(regs[int(w)]))], axis=1) / 4.0).max()
                        for w in unc])
        return np.lexsort((self.last_use[unc], np.round(act, 6)))      # weakest output current first, then LRU


class WeakestRecycleMixin(StreakProtectMixin):
    """The recycling choice of d186b (weakest output bonds, then least recently used), for any NurseryV015U3 arm."""
    _recycle_order = WeakestRecycleV4._recycle_order


class TopUpWeakestRecycleU3(WeakestRecycleMixin, PhysCommitTopUpU3):
    """d187b: d180 (the physical commit read and the output-only top-up after a supersede episode) with d186b's
    recycling choice, so both the commit bit and the recycling choice are read from the couplings."""
    pass

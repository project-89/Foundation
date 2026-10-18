"""d186: the recycling choice. When no carved register matches a presentation and no register is free, the learner
recycles the LEAST RECENTLY USED uncommitted register (learner_v015.fn__learners_2s__address). In the capacity suite
24 cues share 16 registers; with a working set larger than the pool, LRU evicts exactly the register whose cue is most
overdue, i.e. about to return (LRU thrashing). Recycling then interrupts the six-success streaks a commit needs, and a
run that has not committed about 7 registers by the end of day 2 keeps churning (~100 recycles a day) and ends with
fewer committed registers (DESIGN 8.9, d185 churn traces). StreakProtectV4 is V4 (gated_arms.DriveIndexHopTwinU3)
with one change: the recycled register is the uncommitted one with the SHORTEST streak, least recently used among
ties, so registers close to committing are kept. Everything else (the eviction gate, release, the read) is V4's."""
import os
import sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np  # noqa: E402
from gated_arms import DriveIndexHopTwinU3  # noqa: E402


class StreakProtectV4(DriveIndexHopTwinU3):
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
        order = np.lexsort((self.last_use[unc], self.streak[unc]))      # shortest streak first, then least recently used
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

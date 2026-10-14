"""v0.13 dev learners. Inputs: v0.12 Decision 49644a30 / Review 4ef1dcb5 (PRIMARY failed on R3: seed 73 kept 0.836 of A
under interference). The Review's diagnosis: distractor experience flushes the 128-entry FIFO archive; at the following
sleeps (i) the dense organ's cold commit validates against that archive -- now noise -- and accepts a sleep that moves T
away from A, and (ii) theta_fam rises, so A's cues stop being familiar. Restoring dense T -> 0.975, the prototype /
familiarity state -> 0.972, both -> 1.0.

V013a  COMMITTED-MEMORY SLEEP ACCEPTANCE (canon: RegularizedProtectedInnovation.lean, protected addressed readouts are
       preserved; RetentionPlasticity.lean, overlapping writes trade retention for plasticity). A sleep is accepted only
       if the slow store's answers on what the organism has COMMITTED TO do not get worse: the validation set is the
       committed memories' own rewarded presentations (the presentations that built each commitment, with its
       remembered action), not the recent-experience archive. With no committed memory yet, the archive is used as
       before.
V013b  V013a + PER-PROTOTYPE FAMILIARITY. A presentation is familiar iff it matches a CONFIRMED prototype (>= K_MIN
       members) at that prototype's own derived same-stimulus boundary theta_join(n_b) (the L1 law, as the registers'
       familiar read already uses). The global theta_fam = (median self-match + MAX different-action pair overlap)/2
       grows with the number of prototypes (a maximum over pairs); per-prototype boundaries do not. Implemented by
       scaling each confirmed prototype row by 1 / theta_join(n_b) and comparing against 1 (every reader compares
       max |P_unit . u| against theta_fam); the same for the fine identity table."""
import numpy as np
import learners_v010_dev as V
import learners_v012_dev as V12
from organism_w1 import L, decode, init_state, langevin


class V013a(V12.V012e):
    PROT_KEEP = 8                                   # per committed memory: its most recent own presentations (sampling budget)

    def episode(self, org, cue_idx, cue, mask, world, reward_fn):
        if not hasattr(self, "own_raw"):
            self.own_raw = {}
        a, r = V12.V012e.episode(self, org, cue_idx, cue, mask, world, reward_fn)
        w = getattr(self, "_last_w", -1)
        L_ = getattr(self, "own_list", {}).get(w)
        if L_ and L_[-1] is self._cur_u:                                  # this presentation joined w's own record
            self.own_raw.setdefault(w, []).append((cue[0].copy(), mask[0].copy(), int(a)))
            self.own_raw[w] = self.own_raw[w][-self.PROT_KEEP:]
        return a, r

    def _protected_set(self):
        if self.committed is None or not getattr(self, "own_raw", None):
            return []
        out = []
        for w in np.flatnonzero(self.carved & self.committed):
            w = int(w); t = getattr(self, "mem_action", {}).get(w)
            if t is None:
                continue
            out += [e for e in self.own_raw.get(w, []) if e[2] == t]
        return out

    def slow_accuracy(self, org, codes):
        prot = self._protected_set()
        if not prot or org.T is None:
            self.sleep_validation = getattr(self, "sleep_validation", []) + ["archive"]
            return super().slow_accuracy(org, codes)
        self.sleep_validation = getattr(self, "sleep_validation", []) + ["committed"]
        q = np.zeros(org.N); q[org.body.hidden] -= self.quench
        cue = np.stack([e[0] for e in prot]); mask = np.stack([e[1] for e in prot])
        rng = np.random.default_rng([777, len(prot)])
        w_, _ = langevin(init_state(rng, len(prot), org.N), org, rng, org.phys.query_steps, cue, mask, mu_extra=q)
        return float(np.mean(decode(w_[:, L], codes) == np.array([e[2] for e in prot])))


def _scaled_units(sums, mems, k_min):
    P_ = [p / max(np.linalg.norm(p), 1e-12) for p in sums]
    if not P_:
        return None, np.inf
    keep = np.array([len(m) >= k_min for m in mems])
    U = np.stack(P_) * np.array([1.0 / V.theta_join(len(m)) for m in mems])[:, None]
    U[~keep] = 0.0
    return U, (1.0 if keep.any() else np.inf)


class V013b(V013a):
    def _absorb(self):
        self.P_unit, self.theta_fam = _scaled_units(self.P_sum, self.P_mem, self.K_MIN)

    def _id_unit(self):
        if not getattr(self, "I_sum", None):
            return None, np.inf
        return _scaled_units(self.I_sum, self.I_mem, self.K_MIN)

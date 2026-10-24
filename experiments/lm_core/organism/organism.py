"""The organism: one class, flattened from v15's physical_filing.py arms so that results are bit-for-bit v15's.

    selection="screen", beat=True    = v15 lv-resC-cal-L4-MV583-FEMSGIWSR3, the unified organism (DESIGN 11.54-11.57)
    selection="screen", beat=False   = v15 lv-resC-cal-L4-MV583-FEMSGIWS (and FEMSGIWSR3off), screen then race (11.52)
    selection="physical"             = v15 lv-resC-cal-L4-MV583-FEMSGIWF, physical selection (11.58)

A presentation (present) is: a free gap with the between-item clear, then the SEARCH, a competition among registers
under the cue clamp (screen: only the screen_k registers the cue drives hardest race; physical: every register races,
under feedforward inhibition), re-run without each rejected winner until a register passes vigilance; then a RECALL
window (full couplings, the search's quench), whose output phases MOUTH reads as the action; then, with the beat, the
routed re-entrant beat. Learning is reward-gated equilibrium propagation on the routed register's bonds (reward), the
failure rule (depress), and the filing records: keys (CRM), maturity, duplicate merging, stale eviction and the
evidence gate (after_trial).

Every operation, random draw and rng stream is kept in v15's order. The search, the recall window, the EP windows and
the substrate's own runs all draw from the body's generator, except evaluation, whose presentations pass their own rng.
v15 method of origin is named in each docstring (the first class in the arm's MRO that defines it); super() chains are
written out in MRO order.
"""

from __future__ import annotations

from collections import Counter

import numpy as np

from .body import INIT_PH, UNITS, Body, decode, init_state, pair_moments, project, project_rows
from .substrate import Substrate

# --- calibrated constants (values exactly as in v15) ------------------------------------------------------------------
VIGILANCE = 0.401        # young-key acceptance bar: own-cue p05 (1 presentation) / other-cue p99 (16) midpoint (11.19)
V_OWN = 0.583            # mature-key acceptance bar (v_write): own-cue p05 for 16-presentation keys (11.24)
N_MATURE = 8             # presentations after which a key is mature (11.23)
MAX_RESETS = 8           # rejected winners a search may pass over (W1)
SEARCH_QUENCH = 4.0      # physical selection: excitability removed from a rejected winner (W1)
BRANCH_QUENCH = 10.0     # physical selection: two-level filing's quench of the other branch (11.30)
THETA_MERGE = 0.80       # key overlap at which two same-answer registers are one memory (11.31)
OWN_P50 = ((1, 0.492), (2, 0.580), (4, 0.647), (8, 0.678), (16, 0.700))   # own-cue median key match by age (11.31)
ALPHA_REVISE = 0.01      # the evidence gate's false-reopen budget (11.32; EvidenceGatedRevision.lean)
STALE_FLOOR = 8          # stale eviction's minimum idle window (11.31; the canon's V014s rule)
CLEAR_Q = {"screen": 4.0, "physical": 8.0}   # between-item clear depth (11.36 derived 4; 11.52 section 2 needs 8)
SCREEN_K = 2             # contestants per screened race (11.53)
FFI_GAIN = 0.6           # feedforward inhibition gain (11.58, d277b grid)
FFI_FLOOR = 0.2          # ... and the drive floor it counts from
ENC_F = 0.0              # encoding mode: L <-> H couplings scaled to 0 while a competition picks the register (11.28)
RELAY_GAIN = 8.0         # the routed beat's drive gain (11.46-11.49)
ETA = 0.05               # EP learning rate
NU = 1.0                 # EP nudge strength (the estimator is normalized by it)
FAIL_SCALE = 0.7         # learning-rate factor for a write after a failed trial
RHO = 0.5                # output-bond depression on a failed read (the W1 failure rule)
WINDOW = 800             # steps per clamp window
RECORD = 200             # recorded steps at the end of a window ...
RECORD_EVERY = 4         # ... every 4 steps (50 samples)
GAP = 100                # free steps before each presentation


class Organism:
    """registers: memory registers (2 hidden oscillators each); width: sites per sensory / output layer;
    selection: "screen" (scaffold ranking, 11.52) or "physical" (feedforward inhibition, 11.58); beat: the routed
    re-entrant beat (11.49, 11.54; screen only); screen_k: contestants per screened race; ffi_gain / ffi_floor:
    feedforward inhibition (physical only); clear_q: between-item clear depth (default 4 screen, 8 physical).
    The body grows from seed exactly as v15's test_minimal_scaffold.make: couplings from [seed, 101], dynamics rng
    [seed, 202, tag]; or pass a grown Body."""

    def __init__(self, codes, seed=None, tag=0, *, registers=16, width=16, selection="screen", beat=False,
                 screen_k=SCREEN_K, ffi_gain=FFI_GAIN, ffi_floor=FFI_FLOOR, clear_q=None, body=None):
        if selection not in ("screen", "physical"):
            raise ValueError(f"selection must be 'screen' or 'physical', not {selection!r}")
        if beat and selection != "screen":
            raise ValueError("the routed beat is screened (11.54); physical selection with the beat has no v15 twin")
        if body is None:
            if seed is None:
                raise ValueError("give a seed (or a grown Body)")
            body = Body.grow(width, registers, [seed, 101], [seed, 202, tag])
        self.codes = np.asarray(codes)
        if self.codes.shape[1] != body.width:
            raise ValueError(f"action codes have {self.codes.shape[1]} sites, the body {body.width}")
        self.selection, self.beat, self.screen_k = selection, bool(beat), screen_k
        self.clear_q = CLEAR_Q[selection] if clear_q is None else clear_q
        self.ffi_gain, self.ffi_floor = ffi_gain, ffi_floor
        self.organism = body                     # the harnesses' name for the body
        W = body.width
        self._P, self._L, self._VIS = slice(0, W), slice(W, 2 * W), 2 * W
        self._PU, self._LU, self._SQ = np.arange(W), np.arange(W, 2 * W), float(np.sqrt(W))
        self.n_registers = R = body.registers
        self._regs = [np.arange(2 * W + m * UNITS, 2 * W + (m + 1) * UNITS) for m in range(R)]
        # bookkeeping read by the harnesses (v15 MinimalScaffold.__post_init__; no prototype table here)
        self.next_register, self.recycled, self.protos, self.engaged = 0, 0, [], Counter()
        self.C0 = body.C.copy()                  # birth couplings: what a freed register returns to
        self._current_register, self._evaluating = 0, False
        self.leak_sums = {"eval": [0.0, 0.0, 0], "train": [0.0, 0.0, 0]}
        self.last_coherence = self.last_response = self.last_bonds = None
        # the living substrate: one trajectory from a random start drawn from the body's rng (LivingScaffold)
        self.sub = Substrate(body, init_state(body.rng, 1, body.N))
        if selection == "physical":
            self.sub.ffi_gain, self.sub.ffi_floor = ffi_gain, ffi_floor
        # filing records (v15 _W1Address._setup_address, _StaleEviction._stale_init, _EvidenceGate)
        self.carved = np.zeros(R, dtype=bool)
        self.n_acc = np.zeros(R, dtype=int)
        self._mu_search = np.zeros(body.N)
        self._accepted = True
        self._search_out = None
        self.addr_stats = {"searches": 0, "resets": 0, "no_accept": 0, "carved_events": 0}
        self._race_set, self._exclude = None, ()
        self._eg_state, self._eg_snap = {}, None
        self._clock, self._last_use, self._rec = 0, np.zeros(R, dtype=int), []
        self._trial_target = self._true_cue = None        # set by the harnesses; read by no rule here

    # ================================================================================================ interface
    def present(self, cue, cue_mask, register=None, learn=True, rng=None):
        """Route (or use `register`), read the action. Returns (w, action, register). v15: _W1Address.present."""
        cue, cue_mask = np.atleast_2d(cue), np.atleast_2d(cue_mask)
        self._evaluating = not learn
        if register is None:
            reg = self.find_or_assign_register(cue[0], cue_mask[0], learn, rng)
            self._current_register = reg
            w_final, samples = self._search_out
        else:
            reg = register
            self._current_register = reg
            w_final, samples = self._settle(reg, cue, cue_mask, rng=rng)
        self._observe(w_final, samples)
        return w_final, int(decode(w_final[:, self._L], self.codes)[0]), reg

    def find_or_assign_register(self, cue, mask, learn=True, rng=None):
        """The whole presentation up to the read. v15 chain (FEMSGIWSR3's MRO): _SelfMoving > _StaleEviction >
        _DuplicateMerge > _EvidenceGate > _RecallWindow > _ScreenFiling (or _FamiliarityFiling), written out."""
        if learn:
            self._consolidate()                                         # 11.31: merge duplicates, in the gap
            for m in [m for m in self._eg_state if not self.carved[m]]:
                del self._eg_state[m]                                   # 11.32: a freed register's evidence goes
            self._eg_snap = (self.organism.C.copy(), self.n_acc.copy(), self.carved.copy())
        win = self._search(cue, mask, learn, rng)
        # 11.28 route, then recall: a further clamp window of the same trajectory, full couplings, the search's quench
        c2, m2 = np.atleast_2d(cue), np.atleast_2d(mask)
        mu = self._mu_search
        self.sub.run(WINDOW - RECORD, c2, m2, mu_extra=mu, rng=rng)
        rec = self.sub.run(RECORD, c2, m2, mu_extra=mu, rng=rng, record_every=RECORD_EVERY)
        self._search_out = (self.sub.w.copy(), rec)
        if learn:                                                       # 11.31: stale eviction's clock
            self._clock += 1
            if self._accepted:
                if self._last_use[win] > 0:
                    self._rec = (self._rec + [int(self._clock - self._last_use[win])])[-256:]
                self._last_use[win] = self._clock
        if self.beat:
            self._beat(learn, win, rng)
        return win

    def after_trial(self, reg, cue, mask, success):
        """EVIDENCE-GATED REVISION (11.32; EvidenceGatedRevision.lean). A register mature before the trial that reads
        the wrong answer is not rewritten at once. Below its own-cue median match (OWN_P50) the presentation is a
        COLLISION: the trial's key update is undone and it is refiled by a search that may not use this register. At
        or above it, it is EVIDENCE: a reset-CUSUM adds min(log 1/eps, log(1/alpha)/2) and opens at log(1/alpha) (then
        the register is revised in place); below that the key update is undone and nothing is written (held).
        Returns the register that takes the correction. v15: _EvidenceGate.after_trial."""
        snap, self._eg_snap = self._eg_snap, None
        if snap is None or not self._accepted:
            return reg
        C0, n0, carved0 = snap
        if not carved0[reg] or n0[reg] < N_MATURE:
            return reg
        g, st = self._eg(reg), self.addr_stats
        if success:
            g["S"], g["trials"] = 0.0, g["trials"] + 1
            return reg
        c, mk = np.asarray(cue).ravel(), np.asarray(mask, dtype=bool).ravel()
        u = np.where(mk, np.exp(1j * c), 0.0)
        K = C0[np.ix_(self._regs[reg], self._PU)]
        match = float(np.mean(np.abs(K @ u) / (np.linalg.norm(K, axis=1) * np.linalg.norm(u) + 1e-12)))
        p50 = max(v for n, v in OWN_P50 if n <= max(int(n0[reg]), 1))
        if match >= p50:
            eps = (g["fails"] + 1.0) / (g["trials"] + 2.0)
            g["S"] += min(np.log(1.0 / eps), 0.5 * np.log(1.0 / ALPHA_REVISE))
            g["trials"], g["fails"] = g["trials"] + 1, g["fails"] + 1
            if g["S"] >= np.log(1.0 / ALPHA_REVISE) - 1e-9:
                g["S"] = 0.0
                st["eg_opened"] = st.get("eg_opened", 0) + 1
                return reg
            self._eg_undo(C0, n0, carved0)
            self._accepted = False
            st["eg_held"] = st.get("eg_held", 0) + 1
            return reg
        self._eg_undo(C0, n0, carved0)
        st["eg_refiled"] = st.get("eg_refiled", 0) + 1
        self._exclude = {int(reg)}
        try:
            new = self._search(cue, mask, True, None)          # the search alone: no recall window, no beat
        finally:
            self._exclude = ()
        if not self._accepted:
            st["eg_refile_none"] = st.get("eg_refile_none", 0) + 1
            return reg
        self._last_use[new] = self._clock
        return new

    def reward(self, cue, cue_mask, target, success):
        """EP write toward `target` on the current register (after a failure at FAIL_SCALE of the rate); nothing when
        no register accepted the presentation. v15: _W1Address.reward > MinimalScaffold.reward."""
        if not self._accepted:
            return
        cue, cue_mask, target = np.atleast_2d(cue), np.atleast_2d(cue_mask), np.atleast_2d(target)
        dM = self._contrast(cue, cue_mask, target, self._current_register)
        rate = ETA * (1.0 if success else FAIL_SCALE)
        self._write(self._current_register, dM * rate)

    def depress(self):
        """The W1 failure rule: shrink the current register's output bonds C[u, L] by RHO (none if nothing accepted).
        v15: _LocalBook.depress."""
        if not self._accepted:
            return
        C, u = self.organism.C, self._regs[self._current_register]
        C[np.ix_(u, self._LU)] *= (1.0 - RHO)
        C[np.ix_(self._LU, u)] *= (1.0 - RHO)

    def extra_routing(self) -> dict:
        """The filing statistics. v15: _W1Address.extra_routing."""
        st = dict(self.addr_stats)
        st["carved"] = int(self.carved.sum())
        st["mean_resets"] = st["resets"] / max(st["searches"], 1)
        st["no_accept_rate"] = st["no_accept"] / max(st["searches"], 1)
        return st

    def leak_summary(self) -> dict:
        """v15: MinimalScaffold.leak_summary."""
        out = {}
        for k, (o, r, n) in self.leak_sums.items():
            out[k] = {"own_mean": o / max(n, 1), "other_mean": r / max(n, 1), "leak": (r / o) if o > 1e-12 else None,
                      "reads": n}
        return out

    def report(self) -> dict:
        """The last read's observations (minimal_scaffold.episode returns them). v15: MinimalScaffold.report."""
        strongest = -1 if self.last_response is None else int(np.argmax(self.last_response))
        coherent = ([] if self.last_coherence is None else
                    [m for m in range(self.n_registers) if self.last_coherence[m] >= 0.7])
        return {"coherence": None if self.last_coherence is None else self.last_coherence.tolist(),
                "response": None if self.last_response is None else self.last_response.tolist(),
                "bonds": None if self.last_bonds is None else self.last_bonds.tolist(),
                "strongest": strongest, "coherent": coherent}

    def _registers(self) -> list:
        """Each register's hidden unit indices."""
        return self._regs

    def _gap_mu(self):
        """BETWEEN-ITEM CLEAR (11.36): during the free gap before every presentation, every sensory and hidden unit's
        excitability is lowered by clear_q (one broadcast signal; L untouched). v15: _BetweenItemClear._gap_mu."""
        mu = np.zeros(self.organism.N)
        mu[self._P] -= self.clear_q
        mu[self._VIS:] -= self.clear_q
        return mu

    # ================================================================================================ the search
    def _search(self, cue, mask, learn, rng):
        if self.selection == "screen":
            return self._screen_search(cue, mask, learn, rng)
        return self._physical_search(cue, mask, learn, rng)

    def _screen_search(self, cue, mask, learn, rng):
        """SCREEN, THEN RACE (11.52) with two-level filing (11.30). Every competition is run by the screen_k eligible
        registers the cue drives hardest, ranked by key match (FamiliarityGate.lean); every other register is silent
        (the kernel's active set). Eligible: a familiar cue's carved registers (familiar: some carved register passes
        its vigilance), a new cue's spares, every register in evaluation. A rejected winner leaves the race and the
        next-ranked joins it. A new cue with no spare frees a stale young register first (_make_room).
        v15: _ScreenFiling.find_or_assign_register."""
        cue, mask = np.asarray(cue).ravel(), np.asarray(mask, dtype=bool).ravel()
        cue2, mask2 = cue[None, :], mask[None, :]
        mu = np.zeros(self.organism.N)
        M = self._matches(cue, mask)
        if not learn:
            self._race_set = self._rank(np.arange(self.n_registers), M)[:self.screen_k]
            w, rec = self._compete(cue2, mask2, mu, rng, first=True)
            self._mu_search, self._accepted, self._search_out = mu, True, (w, rec)
            return self._winner(rec)
        excl = set(int(m) for m in self._exclude)
        carved = [m for m in np.flatnonzero(self.carved) if m not in excl]
        familiar = any(M[m] >= self._vig(m) for m in carved)
        if not familiar and not self._spares(excl):
            self._make_room()
            M = self._matches(cue, mask)                    # a freed register's key is back at its birth value
        spares = self._spares(excl)
        open_branch = familiar or bool(spares)
        if open_branch:
            pool = carved if familiar else spares
        else:                                               # nowhere to file it: the best-driven registers race, unfiled
            pool = [m for m in np.arange(self.n_registers) if m not in excl]
        ranked = self._rank(pool, M)
        rejected, resets, ok = set(), 0, False
        self._race_set = ranked[:self.screen_k]
        w, rec = self._compete(cue2, mask2, mu, rng, first=True)
        win = self._winner(rec)
        while open_branch:
            if win in excl:
                ok = False
            elif familiar:
                ok = bool(self.carved[win]) and M[win] >= self._vig(win)
            else:
                ok = not self.carved[win]
            if ok or resets >= MAX_RESETS:
                break
            rejected.add(win)
            resets += 1
            self._race_set = [m for m in ranked if m not in rejected][:self.screen_k]
            if not self._race_set:
                break
            w, rec = self._compete(cue2, mask2, mu, rng, first=False)
            win = self._winner(rec)
        return self._accept(win, ok, mu, w, rec, resets, familiar)

    def _physical_search(self, cue, mask, learn, rng):
        """PHYSICAL SELECTION (11.58) with two-level filing (11.30): every register races, under feedforward
        inhibition. Evaluation is one competition. Learning: a familiar cue's competitions run with every spare
        quenched by BRANCH_QUENCH and only a carved register passing vigilance is accepted; a new cue's run with every
        carved register quenched and a spare winner is accepted. A rejected winner is quenched by SEARCH_QUENCH and the
        competition runs again. v15: _FamiliarityFiling.find_or_assign_register (evaluation: _W1Address's)."""
        cue, mask = np.asarray(cue).ravel(), np.asarray(mask, dtype=bool).ravel()
        cue2, mask2 = cue[None, :], mask[None, :]
        regs = self._regs
        if not learn:
            mu = np.zeros(self.organism.N)
            w, rec = self._compete(cue2, mask2, mu, rng, first=True)
            win = self._winner(rec)
            self._mu_search, self._accepted, self._search_out = mu, True, (w, rec)
            return win
        excl = self._exclude
        familiar = any(self.carved[m] and m not in excl and self.key_match(cue, mask, regs[m]) >= self._vig(m)
                       for m in range(self.n_registers))
        if not familiar and self.carved.all():
            self._make_room()
        open_branch = familiar or not self.carved.all()
        branch = np.zeros(self.organism.N)
        if open_branch:
            for m, units in enumerate(regs):
                if bool(self.carved[m]) != familiar or m in excl:   # familiar: quench the spares; new: the carved
                    branch[units] -= BRANCH_QUENCH
        mu = np.zeros(self.organism.N)
        resets = 0
        ok = False
        w, rec = self._compete(cue2, mask2, mu + branch, rng, first=True)
        win = self._winner(rec)
        while open_branch:
            if win in excl:
                ok = False
            elif familiar:
                ok = bool(self.carved[win]) and self.key_match(cue, mask, regs[win]) >= self._vig(win)
            else:
                ok = not self.carved[win]
            if ok or resets >= MAX_RESETS:
                break
            mu = mu.copy()
            mu[regs[win]] -= SEARCH_QUENCH
            resets += 1
            w, rec = self._compete(cue2, mask2, mu + branch, rng, first=False)
            win = self._winner(rec)
        return self._accept(win, ok, mu, w, rec, resets, familiar)

    def _accept(self, win, ok, mu, w, rec, resets, familiar):
        """A learning search's end: its records, and on acceptance the winner's key update (CRM) and carving."""
        self._mu_search, self._accepted, self._search_out = mu, ok, (w, rec)
        st = self.addr_stats
        st["searches"] += 1
        st["familiar"] = st.get("familiar", 0) + int(familiar)
        st["resets"] += resets
        st["no_accept"] += int(not ok)
        if ok:
            st["carved_events"] += int(not self.carved[win])
            self._crm(rec, self._regs[win], win)
            self.carved[win] = True
            self.next_register = int(self.carved.sum())
        return win

    def _compete(self, cue, mask, mu, rng, first):
        """One competition: (after the free gap, if first) a clamp window in ENCODING MODE (the L <-> H couplings at
        ENC_F, 11.28), recording its last RECORD steps. Screen: the race set is the active set.
        v15: _LocalBook._compete > _ScreenFiling._compete > LVAddress._compete."""
        sub = self.sub
        sub.lh_scale = ENC_F
        try:
            if self.selection == "screen":
                sub.active = None if self._race_set is None else np.asarray(self._race_set, dtype=np.int64)
            if first:
                sub.run(GAP, mu_extra=self._gap_mu(), rng=rng)
            sub.run(WINDOW - RECORD, cue, mask, mu_extra=mu, rng=rng)
            rec = sub.run(RECORD, cue, mask, mu_extra=mu, rng=rng, record_every=RECORD_EVERY)
            return sub.w.copy(), rec
        finally:
            sub.lh_scale = 1.0

    def _matches(self, cue, mask):
        """key_match for every register at once (screen)."""
        u = np.where(mask, np.exp(1j * cue), 0.0)
        K = self.organism.C[self._VIS:, :self._P.stop]
        r = np.abs(K @ u) / (np.linalg.norm(K, axis=1) * np.linalg.norm(u) + 1e-12)
        return r.reshape(self.n_registers, -1).mean(axis=1)

    def key_match(self, cue, mask, units):
        """The current a register's units receive from the cue, normalized (FamiliarityGate.lean; physical)."""
        u = np.where(mask, np.exp(1j * cue), 0.0)
        K = self.organism.C[np.ix_(units, self._PU)]
        return float(np.mean(np.abs(K @ u) / (np.linalg.norm(K, axis=1) * np.linalg.norm(u) + 1e-12)))

    def _vig(self, m):
        """MATURITY VIGILANCE (11.24): VIGILANCE while young, V_OWN once mature."""
        return V_OWN if self.n_acc[m] >= N_MATURE else VIGILANCE

    def _spares(self, excl):
        return [m for m in np.flatnonzero(~self.carved) if m not in excl]

    @staticmethod
    def _rank(pool, M):
        return sorted(pool, key=lambda m: (-M[m], m))

    def _winner(self, rec):
        """The register with the largest mean hidden amplitude over the recorded samples (W1)."""
        amp = np.abs(rec[..., self._VIS:]).reshape(-1, self.n_registers, (self.organism.N - self._VIS) // self.n_registers)
        return int(np.argmax(amp.mean(axis=(0, 2))))

    def _window(self, cue, mask, target=None, nudge=0.0, rng=None):
        """A clamp (and nudge) window from the current state with the search's quench, recording its last RECORD
        steps. v15: LivingScaffold._window (engage = the search's quench: isolation by competition)."""
        mu = self._mu_search.copy()
        self.sub.run(WINDOW - RECORD, cue, mask, target, nudge, mu_extra=mu, rng=rng)
        rec = self.sub.run(RECORD, cue, mask, target, nudge, mu_extra=mu, rng=rng, record_every=RECORD_EVERY)
        return self.sub.w.copy(), rec

    def _settle(self, reg, cue, mask, rng=None):
        """A read on a given register (the supervised supersede loop). v15: LVAddress._settle."""
        self.engaged[reg] += 1
        return self._window(cue, mask, rng=rng)

    # ================================================================================================ the beat
    def _beat(self, learn, win, rng):
        """THE ROUTED BEAT'S GATE (11.49, _output_own_strict). It fires iff the routed register is MATURE and L drives
        it back through its answer couplings at its own-cue median (OWN_P50), and the re-entering residual (L's pattern
        minus the issued command, _reentry_residual) drives a mature register OTHER than the routed one at V_OWN.
        Every check is logged in _beat_log: (learning?, fired?, own match, best re-entry match elsewhere).
        v15: _SelfMoving.find_or_assign_register's tail with FEMSGR3's settings."""
        regs, C, SQ = self._regs, self.organism.C, self._SQ
        d = np.exp(1j * np.angle(self.sub.w[0, self._L]))
        A = C[np.ix_(regs[win], self._LU)]
        own = float(np.mean(np.abs(A @ d) / (np.linalg.norm(A, axis=1) * SQ + 1e-12)))
        r = self._reentry_residual()
        best = 0.0
        for m in range(self.n_registers):
            if m != win and self.carved[m] and self.n_acc[m] >= N_MATURE:
                K = C[np.ix_(regs[m], self._PU)]
                best = max(best, float(np.mean(np.abs(K @ r) / (np.linalg.norm(K, axis=1) * SQ + 1e-12))))
        n = int(self.n_acc[win])
        bar = max(v for k, v in OWN_P50 if k <= max(n, 1))
        fired = bool(self.carved[win]) and n >= N_MATURE and own >= bar and best >= V_OWN
        self.__dict__.setdefault("_beat_log", []).append((bool(learn), bool(fired), round(own, 4), round(best, 4)))
        if fired:
            self._routed_beat(r, rng)

    def _reentry_residual(self):
        """L's pattern (unit phasors) minus the component along the command MOUTH reads (the nearest action code, any
        global rotation of it): the efference copy of the issued command (11.49 cancel_one)."""
        d = np.exp(1j * np.angle(self.sub.w[0, self._L]))
        c = np.exp(1j * np.asarray(self.codes))
        ck = c[int(np.argmax(np.abs(np.conj(c) @ d)))]
        return d - (np.vdot(ck, d) / np.vdot(ck, ck)) * ck

    def _routed_beat(self, r, rng):
        """THE ROUTED BEAT (11.49, screened 11.54). The cue clamp is released and the residual at RELAY_GAIN drives P
        like a cue: the screen_k registers it drives hardest race through a competition window in encoding mode, then
        a recall window with full couplings; the read is L after it. The presentation's race set is restored, so the
        EP windows run with the routed register active. v15: _ScreenedBeat._routed_beat."""
        sub = self.sub
        d = RELAY_GAIN * r
        drive, full = np.angle(d)[None, :], np.ones((1, self._P.stop), dtype=bool)
        clamp = np.abs(d)[None, :]
        race0 = self._race_set
        self._race_set = self._rank(np.arange(self.n_registers), self._beat_matches(d))[:self.screen_k]
        sub.active = np.asarray(self._race_set, dtype=np.int64)
        try:
            sub.lh_scale = ENC_F
            try:
                sub.run(WINDOW, drive, full, mu_extra=self._mu_search, rng=rng, clamp=clamp)
            finally:
                sub.lh_scale = 1.0
            sub.run(WINDOW - RECORD, drive, full, mu_extra=self._mu_search, rng=rng, clamp=clamp)
            rec = sub.run(RECORD, drive, full, mu_extra=self._mu_search, rng=rng, record_every=RECORD_EVERY,
                          clamp=clamp)
        finally:
            self._race_set = race0
            sub.active = None if race0 is None else np.asarray(race0, dtype=np.int64)
        self._search_out = (sub.w.copy(), rec)

    def _beat_matches(self, r):
        """key_match of a complex drive r on every sensory site, for every register."""
        K = self.organism.C[self._VIS:, :self._P.stop]
        m = np.abs(K @ r) / (np.linalg.norm(K, axis=1) * np.linalg.norm(r) + 1e-12)
        return m.reshape(self.n_registers, -1).mean(axis=1)

    # ================================================================================================ writes
    def _contrast(self, cue, mask, target, reg):
        """Sequential centered EP: two further clamp windows of the same trajectory with the L nudge +NU then -NU,
        the inhibition field held at its value when they start (lit-only, plus the feedforward field for physical
        selection), pair moments over the visible units and the routed register.
        v15: (_FFInhibition >) _RectInhibition > _LocalBook._contrast."""
        sub = self.sub
        physical = self.selection == "physical"
        if physical:
            extra = sub.ffi_field(sub.w)
            gain = sub.ffi_gain
            sub.ffi_gain = 0.0
            sub.field = sub.inh_field(sub.w) + extra
        else:
            sub.field = sub.inh_field(sub.w)
        try:
            _, s_to = self._window(cue, mask, target, +NU)
            _, s_aw = self._window(cue, mask, target, -NU)
        finally:
            sub.field = None
            if physical:
                sub.ffi_gain = gain
        units = np.concatenate([np.arange(self._VIS), self._regs[reg]])
        return (pair_moments(s_to, units) - pair_moments(s_aw, units)) / (2.0 * NU)

    def _write(self, reg, dM):
        """Add a local contrast to the register's bonds with the visible layers and itself, then project those rows
        and columns. v15: _LocalBook._write."""
        C = self.organism.C
        u = self._regs[reg]
        v, pu = np.arange(self._VIS), np.arange(self._VIS, self._VIS + len(u))
        C[np.ix_(u, v)] += dM[np.ix_(pu, v)]
        C[np.ix_(v, u)] += dM[np.ix_(v, pu)]
        C[np.ix_(u, u)] += dM[np.ix_(pu, pu)]
        project_rows(C, u, self.organism.mask)

    def _crm(self, samples, units, m):
        """The KEY UPDATE (W1 crm_key): the register's P -> H rows become the normalized running mean of the settled
        hidden-sensory correlation, at row norm sqrt(width) INIT_PH. v15: _LocalBook._crm."""
        body = self.organism
        target = self._SQ * INIT_PH
        free = samples.reshape(-1, body.N)
        wh, wp = free[:, units], free[:, self._P]
        sample = (wh.T @ np.conj(wp)) / free.shape[0]
        sample = sample * (target / np.maximum(np.linalg.norm(sample, axis=1, keepdims=True), 1e-12))
        n = self.n_acc[m]
        rows = body.C[np.ix_(units, self._PU)]
        new = sample if n == 0 else (n * rows + sample) / (n + 1)
        new = new * (target / np.maximum(np.linalg.norm(new, axis=1, keepdims=True), 1e-12))
        C = body.C
        C[np.ix_(units, self._PU)] = new
        C[np.ix_(self._PU, units)] = np.conj(new).T
        project_rows(C, units, body.mask)
        self.n_acc[m] = n + 1

    # ================================================================================================ filing records
    def _consolidate(self):
        """DUPLICATE MERGING (11.31): before each learning search, carved registers whose keys overlap at THETA_MERGE
        or more and whose output bonds read the same answer are merged, the largest overlap first, until no pair
        qualifies. v15: _LocalBook._consolidate."""
        regs, VIS, W = self._regs, self._VIS, self._P.stop
        while True:
            carved = np.flatnonzero(self.carved)
            if len(carved) < 2:
                return
            C = self.organism.C
            ans = np.array([self._bond_answer(C, regs[m]) for m in carved])
            size = len(regs[0])
            K = C[VIS:, :W].reshape(self.n_registers, size, -1)[carved].reshape(len(carved) * size, -1)
            nrm = np.linalg.norm(K, axis=1)
            G = np.abs(K @ np.conj(K).T) / (nrm[:, None] * nrm[None, :] + 1e-12)
            ov = G.reshape(len(carved), size, len(carved), size).mean(axis=(1, 3))
            ok = np.triu((ans[:, None] == ans[None, :]) & (ov >= THETA_MERGE), k=1)
            if not ok.any():
                return
            i, j = np.unravel_index(int(np.argmax(np.where(ok, ov, -np.inf))), ov.shape)
            v, w = int(carved[i]), int(carved[j])
            s, d = (v, w) if self.n_acc[v] >= self.n_acc[w] else (w, v)
            self._merge_pair(s, d)

    def _bond_answer(self, C, units):
        """MOUTH's reading of a register's output bonds C[L, u] (the unit with the larger output row)."""
        rows = C[np.ix_(self._LU, units)].T
        return int(decode(rows[int(np.argmax(np.linalg.norm(rows, axis=1)))][None, :], self.codes)[0])

    def _merge_pair(self, s, d):
        """Merge register d into s: s's key rows become the presentation-weighted mean of its own unit-norm rows and
        d's rows phase-aligned to them, at the CRM row norm; s keeps its output bonds and the later use; d returns to
        its birth couplings, uncarved. v15: _StaleEviction._merge_pair > _DuplicateMerge._merge_pair."""
        last = max(self._last_use[s], self._last_use[d])
        body, regs = self.organism, self._regs
        target = self._SQ * INIT_PH
        us, ud, P = regs[s], regs[d], self._PU
        Ks, Kd = body.C[np.ix_(us, P)], body.C[np.ix_(ud, P)]
        ns, nd = int(self.n_acc[s]), int(self.n_acc[d])
        new = np.empty_like(Ks)
        for i, r in enumerate(Ks):
            al = [k * np.exp(1j * np.angle(np.vdot(k, r))) for k in Kd]      # each freed row, phase-aligned to r
            kd = np.mean(al, axis=0)
            m = (ns * r / max(np.linalg.norm(r), 1e-12) + nd * kd / max(np.linalg.norm(kd), 1e-12)) / max(ns + nd, 1)
            new[i] = m * (target / max(np.linalg.norm(m), 1e-12))
        C = body.C.copy()
        C[np.ix_(us, P)] = new
        C[np.ix_(P, us)] = np.conj(new).T
        C[ud, :] = self.C0[ud, :]
        C[:, ud] = self.C0[:, ud]
        body.C = project(C, body.mask)
        self.n_acc[s] = ns + nd
        self.n_acc[d] = 0
        self.carved[d] = False
        self.next_register = int(self.carved.sum())
        self.addr_stats["merges"] = self.addr_stats.get("merges", 0) + 1
        self._last_use[s], self._last_use[d] = last, 0

    def _free(self, v):
        """A register back to its birth couplings, uncarved. v15: _StaleEviction._free."""
        u = self._regs[v]
        C = self.organism.C.copy()
        C[u, :] = self.C0[u, :]
        C[:, u] = self.C0[:, u]
        self.organism.C = C
        self.carved[v] = False
        self.n_acc[v] = 0
        self._last_use[v] = 0
        self.next_register = int(self.carved.sum())

    def _make_room(self):
        """STALE EVICTION ON DEMAND (11.31; the canon's V014s rule): a new cue with no spare register frees the
        stalest YOUNG register unused for at least max(STALE_FLOOR, 2 x the median recurrence interval), once 8
        intervals are logged. v15: _StaleEviction._make_room."""
        if len(self._rec) < 8:
            return
        k = max(STALE_FLOOR, int(2 * np.median(self._rec)))
        young = [m for m in range(self.n_registers)
                 if self.carved[m] and self.n_acc[m] < N_MATURE and self._clock - self._last_use[m] >= k]
        if young:
            v = max(young, key=lambda m: (self._clock - self._last_use[m], -int(self.n_acc[m])))
            self.addr_stats["evictions"] = self.addr_stats.get("evictions", 0) + 1
            self._free(v)

    def _eg(self, m) -> dict:
        return self._eg_state.setdefault(m, {"S": 0.0, "trials": 0, "fails": 0})

    def _eg_undo(self, C0, n0, carved0):
        self.organism.C, self.n_acc, self.carved = C0.copy(), n0.copy(), carved0.copy()
        self.next_register = int(self.carved.sum())

    # ================================================================================================ observation
    def _observe(self, w_final, samples):
        """Per-register coherence, response and bond strength of the last read (report), and the LEAK.
        v15: _LocalBook._observe."""
        N, R, VIS = self.organism.N, self.n_registers, self._VIS
        size = (N - VIS) // R
        z = np.exp(1j * np.angle(samples.reshape(-1, N)[:, VIS:]))
        self.last_coherence = np.abs(z.reshape(-1, R, size).mean(axis=2)).mean(axis=0)
        self.last_response = np.abs(np.atleast_2d(w_final)[:, VIS:]).reshape(-1, R, size).mean(axis=(0, 2))
        idx = VIS + np.arange(R)[:, None] * size + np.arange(size)[None, :]
        self.last_bonds = np.abs(self.organism.C[idx[:, :, None], idx[:, None, :]]).sum(axis=(1, 2))
        self._measure_leak(samples)

    def _measure_leak(self, samples):
        """LEAK (11.19; a measurement): the output drive on L from the routed register, |C[L, reg] w_reg|, against
        every other register's together, time-averaged over the read's samples, summed over reads (eval and train
        apart). v15: MinimalScaffold._measure_leak."""
        C, N = self.organism.C, self.organism.N
        s = samples.reshape(-1, N)
        Lu, hid = self._LU, np.arange(self._VIS, N)
        u = self._regs[self._current_register]
        own = s[:, u] @ C[np.ix_(Lu, u)].T
        rest = s[:, hid] @ C[np.ix_(Lu, hid)].T - own
        acc = self.leak_sums["eval" if self._evaluating else "train"]
        acc[0] += float(np.linalg.norm(own, axis=1).mean())
        acc[1] += float(np.linalg.norm(rest, axis=1).mean())
        acc[2] += 1

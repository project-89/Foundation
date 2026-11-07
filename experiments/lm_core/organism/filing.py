"""
FILING: the bookkeeping that keeps memories in the right registers
==================================================================

The physics alone (a cue drives the registers, they compete, the winner answers) does most of the work of recalling
a memory. But on its own it makes filing mistakes: a new cue lands in a register that already holds an old memory and
overwrites it; one cue gets split across two registers; registers fill up with half-learned noise; a single unlucky
trial rewrites a memory that was right. The design record traces each of these failures (sections 11.19 to 11.32),
and this file holds the rules that prevent them.

These rules are BOOKKEEPING: numbers the organism's computer keeps about each register and decisions it computes from
them. They are not physics. LEDGER.md lists each one with the physical mechanism planned to replace it. Keeping them
in their own file keeps that boundary visible.


THE RECORDS KEPT FOR EACH REGISTER
----------------------------------

in_use[m]           has register m been given a memory? A register not in use is a SPARE. (The design record says
                    "carved": a register is carved when it is first accepted for a cue.)
presentations[m]    how many presentations register m has accepted. It measures how established the memory is.
                    A register with MATURE_AFTER or more is MATURE. (Accepted, not answered correctly: the count
                    goes up when the search accepts the register, before the outcome is known.)
last_used[m]        the clock reading (below) the last time register m accepted a presentation (0 = never).
evidence[m]         for a mature register: the running evidence that its answer has stopped being right (the
                    evidence gate, below).

and, for the organism as a whole:

clock               counts learning presentations
recent_intervals    the last 256 gaps between two uses of the same register: how long, typically, before a memory
                    comes up again (stale eviction uses it)
birth_couplings     a copy of the couplings at birth: what a freed register is returned to
stats               counters for the reports (their names are fixed by the reports the frozen test harnesses write)


THE RULES, IN THE ORDER THEY ACT DURING ONE LEARNING TRIAL
---------------------------------------------------------

1. BEFORE THE SEARCH: merge duplicates (merge_duplicates), forget the evidence of freed registers, and take a snapshot
   so this trial can be undone (begin_learning_presentation).
2. DURING THE SEARCH (organism.py runs it): is the cue familiar? If so, does the winner pass its acceptance bar
   (acceptance_bar)? (A new cue has no bar: whichever spare wins gets it.) If the cue is new and there is no spare,
   free a stale young register (make_room).
3. ON ACCEPTANCE: the winner's key update (keys.py) and maturity count (count_acceptance), its use recorded
   (note_use).
4. AFTER THE OUTCOME: the evidence gate decides whether a wrong answer from a mature register is written, held back,
   or refiled elsewhere (evidence_gate).
"""

from __future__ import annotations

from dataclasses import dataclass

import numpy as np

from .body import INIT_PH, enforce_coupling_rules, read_mouth
from .keys import birth_trace, key_match

# ---------------------------------------------------------------------------------------------------------------------
# ACCEPTANCE BARS ("vigilance" in the design record, after Grossberg's adaptive resonance theory).
#
# When a FAMILIAR cue's competition is won, the winner is only accepted if its key match with the cue (keys.py)
# reaches a bar. Without this test any winner would be accepted, and a cue that merely resembles an old memory would
# overwrite it. The design record found that this is how memories were being forgotten: by collisions (11.19-11.24).
# A NEW cue faces no bar: it competes only among spares, whose keys are still random, so there is nothing yet to test
# the match against, and whichever spare wins is given the cue.
#
# The bars are not tuned; each was read off measured distributions of key matches:
#   ACCEPT_BAR_YOUNG = 0.401: halfway between how LOW a register's match with its own cue goes after one
#       presentation (5th percentile) and how HIGH a mature register's match with a different cue goes (99th
#       percentile) (11.19).
#   ACCEPT_BAR_MATURE = 0.583: how low a mature register's match with its own cue goes (5th percentile, keys with 16
#       presentations) (11.24). A mature memory is protected by a stricter bar: only a cue that really looks like
#       its own gets in.
# ---------------------------------------------------------------------------------------------------------------------
ACCEPT_BAR_YOUNG = 0.401
ACCEPT_BAR_MATURE = 0.583
MATURE_AFTER = 8                 # presentations after which a register is mature (11.23)

# MATURITY FROM THE TRACE (maturity="trace", 2026-10-25, DESIGN 11.64). With keys learned by the Hebbian trace
# (keys.py), each accepted presentation adds one hearing to the register's trace, so the trace's size counts them
# (TraceMaturity.lean). Measured on the four d283 development bodies: trace size and presentation count correlate at
# 1.000 and a hearing adds a median of 146 (p10 144). A register's EFFECTIVE COUNT is (trace size - birth size) /
# HEARING_SIZE, and it is mature when that reaches MATURE_AFTER: the separating threshold of 11.64 (young at most
# 1,142, mature at least 1,233; 8 hearings = 1,170).
HEARING_SIZE = 146.0
MATURITIES = ("count", "trace")

# An ESTABLISHED answer (gate_protects="established", DESIGN 11.73): the strongest of the register's answer rows (its
# couplings to the mouth) has length at least this. Measured on a d282 body: well-learned answers 1.6-2.2 (median 1.46
# over registers in use), worn-down ones 0.34-0.80, never-rewarded ones 0.
ANSWER_ESTABLISHED = 1.0

# The typical (median) match a register has with ITS OWN cue, by how many presentations it has accepted (11.31). The
# evidence gate (below) and the routed beat (organism.py) use it to ask "does this cue look like this register's own
# cue?". For a register with n presentations, the code takes the largest median among the ages not above n; the
# medians rise with age, so that is the entry for the oldest such age.
OWN_CUE_MEDIAN_MATCH = ((1, 0.492), (2, 0.580), (4, 0.647), (8, 0.678), (16, 0.700))

# Duplicate merging: two registers whose keys overlap this much and that give the same answer hold one memory (11.31).
MERGE_OVERLAP = 0.80
MERGE_CONTEXT_OVERLAP = 0.80     # with a context (11.98): two memories are duplicates only if their contexts match too

# The evidence gate's budget for false revisions (11.32): the probability that a memory which is still right opens its
# gate by bad luck. What EvidenceGatedRevision.lean proves is narrower than "ever": a stable memory, failing at a KNOWN
# base rate, opens a given stretch between two resets with probability at most this. The code uses an estimate of the
# base rate (see evidence_gate), so the bound holds only approximately.
FALSE_REVISION_BUDGET = 0.01

# Stale eviction never frees a register unused for fewer than this many learning presentations (11.31) ...
STALE_FLOOR = 8
# ... and does nothing until this many gaps between uses have been seen (there is no basis for "typical" before).
INTERVALS_BEFORE_EVICTION = 8


def own_cue_median_match(presentations):
    """OWN_CUE_MEDIAN_MATCH for a register with this many presentations (0 is treated as 1)."""
    return max(v for n, v in OWN_CUE_MEDIAN_MATCH if n <= max(int(presentations), 1))


@dataclass
class EvidenceRecord:
    """A mature register's running evidence that its answer has stopped being right (see evidence_gate).

    surprise   the accumulated evidence (a log-likelihood ratio, in nats); the gate opens when it reaches
               log(1 / FALSE_REVISION_BUDGET)
    trials     outcomes seen while mature
    failures   wrong answers among them"""
    surprise: float = 0.0
    open: bool = False      # gate_rule="open_until_success": opened and not yet rewarded since
    trials: int = 0
    failures: int = 0


# What the evidence gate can decide about a wrong answer.
KEEP = "keep"        # nothing to decide (a young register, a success, or the gate opened): learn on this register
HOLD = "hold"        # not enough evidence yet: undo this trial and write nothing
REFILE = "refile"    # the cue was probably never this register's: undo, and file the cue elsewhere


class Filing:
    """The filing records of one organism, and the rules that use them (see the top of this file)."""

    maturity = "count"          # "count": maturity from the presentation count (v15); "trace": from the Hebbian trace
    gate_rule = "cusum"         # "cusum" (v15): every opening needs the surprise rebuilt; "open_until_success": once
    #                             open, the gate stays open (failures are learned) until the register is rewarded
    #                             again: one decision per change of the world (DESIGN 11.70)
    gate_protects = "mature"    # "mature" (v15): the evidence gate protects every mature register; "established": only one
    #                             whose answer is established (strongest answer row >= ANSWER_ESTABLISHED), so a register
    #                             that matured without learning its answer keeps learning (DESIGN 11.73)
    confidence = None           # evidence="physical" (organism.py): each register's leaky reward average, and ...
    surprise = None             # ... its surprise (DESIGN 11.74); reset when the register is freed or merged away
    collision_test = "median"   # "median" (v15): refile a mature register's failure if the cue's match is below the
    #                             register's MEDIAN own-cue match (about half of its own cue); "accept": only if below the
    #                             register's acceptance bar, i.e. a cue it would not have accepted (DESIGN 11.69)

    def __init__(self, body, action_codes):
        self.body = body
        self.action_codes = action_codes
        R = body.registers
        self.in_use = np.zeros(R, dtype=bool)
        self.presentations = np.zeros(R, dtype=int)
        self.last_used = np.zeros(R, dtype=int)
        self.evidence = {}                      # register -> EvidenceRecord (mature registers only)
        self.clock = 0
        self.recent_intervals = []
        self.birth_couplings = body.C.copy()
        self.snapshot = None                    # (C, presentations, in_use) at the start of the current trial
        self.stats = {"searches": 0, "resets": 0, "no_accept": 0, "carved_events": 0}

    # =================================================================================================================
    # Simple questions
    # =================================================================================================================
    def effective_count(self, m, presentations=None, key_weight=None):
        """How established register m is: its presentation count, or with maturity="trace" the number of hearings its
        trace holds, (trace size - birth size) / HEARING_SIZE. `presentations` / `key_weight`: read these records
        instead of the current ones (the evidence gate reads the snapshot from before the trial)."""
        if self.maturity == "trace":
            weights = self.body.key_weight if key_weight is None else key_weight
            units = self.body.register_units(m) - self.body.first_hidden
            return max(float(np.mean(weights[units])) - birth_trace(self.body.width), 0.0) / HEARING_SIZE
        return int((self.presentations if presentations is None else presentations)[m])

    def acceptance_bar(self, m):
        """The key match register m's winner must reach to be accepted: the young bar, or the mature one."""
        if self.maturity == "trace":
            return ACCEPT_BAR_MATURE if self.is_mature(m) else ACCEPT_BAR_YOUNG
        return ACCEPT_BAR_MATURE if self.presentations[m] >= MATURE_AFTER else ACCEPT_BAR_YOUNG

    def spares(self, excluded):
        """The registers not in use, minus any excluded."""
        return [m for m in np.flatnonzero(~self.in_use) if m not in excluded]

    def is_mature(self, m):
        if self.maturity == "trace":
            return self.effective_count(m) >= MATURE_AFTER
        return self.presentations[m] >= MATURE_AFTER

    def count_event(self, name):
        """Add 1 to a counter that only appears in the stats once its event has happened. (The order in which the
        counters first appear is part of the reports, which is why they are not all created up front.)"""
        self.stats[name] = self.stats.get(name, 0) + 1

    # =================================================================================================================
    # 1. Before the search
    # =================================================================================================================
    def begin_learning_presentation(self):
        """Run before every LEARNING search: merge duplicates, drop the evidence of registers that are no longer in
        use (a freed register starts its next memory with a clean record), and snapshot the couplings and records so
        that the evidence gate can undo this trial."""
        if getattr(self, "merge_enabled", True):
            self.merge_duplicates()
        for m in [m for m in self.evidence if not self.in_use[m]]:
            del self.evidence[m]
        self.snapshot = (self.body.C.copy(), self.presentations.copy(), self.in_use.copy())
        self.snapshot_key_weight = None if self.body.key_weight is None else self.body.key_weight.copy()

    def merge_duplicates(self):
        """DUPLICATE MERGING (11.31).

        Why: deciding "familiar or new" (organism.py) prevents a new cue from overwriting an old memory, but it has a
        side effect. When a cue's first few presentations happen to fail the acceptance bar of the register they
        started in, the cue is treated as new and gets a second register. Then one memory lives in two places,
        wasting a register and splitting every later lesson between them.

        The rule: among the registers in use, find every pair whose keys overlap by MERGE_OVERLAP or more AND whose
        answer couplings give the same answer. Merge the pair with the largest overlap, then look again, until no
        pair qualifies.

        The overlap of two registers is the average, over their unit pairs, of |key row a . key row b| / (|a| |b|):
        the key match (keys.py) of one key against the other.

        KNOWN WEAKNESS (found 2026-10-23, kept for bit-identity): "the same answer" is read from each register's
        answer couplings (stored_answer). A register that was given a key but never rewarded, for instance one that
        received a cue by refiling (see evidence_gate), has all-zero answer couplings, and reading zeros as an answer
        gives a fixed, meaningless action. Two such registers, or one such register and a real memory with that
        action, can then be merged on a false match of answers."""
        body = self.body
        width, first_hidden = body.width, body.first_hidden
        while True:
            in_use = np.flatnonzero(self.in_use)
            if len(in_use) < 2:
                return
            C = body.C
            answers = np.array([self.stored_answer(C, body.register_units(m)) for m in in_use])
            per_register = len(body.register_units(0))
            keys = C[first_hidden:, :width].reshape(body.registers, per_register, -1)[in_use].reshape(
                len(in_use) * per_register, -1)
            lengths = np.linalg.norm(keys, axis=1)
            unit_overlap = np.abs(keys @ np.conj(keys).T) / (lengths[:, None] * lengths[None, :] + 1e-12)
            overlap = unit_overlap.reshape(len(in_use), per_register, len(in_use), per_register).mean(axis=(1, 3))
            qualifies = np.triu((answers[:, None] == answers[None, :]) & (overlap >= MERGE_OVERLAP), k=1)
            context_in = getattr(body, "context_in", None)
            if context_in is not None and qualifies.any() and getattr(self, "merge_context", True):
                # stage 2 (11.98): duplicates match in cue AND context; siblings of a split differ in context. A memory
                # with no context record yet (or none to compare) counts as matching.
                rows = context_in.reshape(body.registers, per_register, -1)[in_use].reshape(
                    len(in_use) * per_register, -1)
                norms = np.linalg.norm(rows, axis=1)
                unit_ctx = np.abs(rows @ np.conj(rows).T) / (norms[:, None] * norms[None, :] + 1e-12)
                ctx = unit_ctx.reshape(len(in_use), per_register, len(in_use), per_register).mean(axis=(1, 3))
                empty = norms.reshape(len(in_use), per_register).max(axis=1) == 0
                same_context = (ctx >= MERGE_CONTEXT_OVERLAP) | empty[:, None] | empty[None, :]
                qualifies = qualifies & same_context
            if not qualifies.any():
                return
            i, j = np.unravel_index(int(np.argmax(np.where(qualifies, overlap, -np.inf))), overlap.shape)
            a, b = int(in_use[i]), int(in_use[j])
            # the register with more presentations survives; the other is merged into it
            survivor, merged = (a, b) if self.effective_count(a) >= self.effective_count(b) else (b, a)
            self._merge(survivor, merged)

    def stored_answer(self, C, register_units):
        """The answer a register's couplings would put on the mouth: its answer couplings (mouth <- register), read
        with read_mouth (body.py) as if they were a mouth state. Of the register's two units, the one with the
        stronger answer couplings is read."""
        mouth = np.arange(self.body.width, 2 * self.body.width)
        answer_rows = C[np.ix_(mouth, register_units)].T
        strongest = int(np.argmax(np.linalg.norm(answer_rows, axis=1)))
        return int(read_mouth(answer_rows[strongest][None, :], self.action_codes)[0])

    def _merge(self, survivor, merged):
        """Merge register `merged` into register `survivor`.

        The survivor's key becomes a weighted average of both keys, each register weighted by its presentations,
        so the merged memory's key reflects all the experience both registers had. Before averaging, each of the
        merged register's key rows is rotated to the same overall phase as the survivor's row (keys only matter up
        to a common phase, keys.py, so two keys for the same cue can differ by a rotation, and averaging them
        unrotated could cancel them out). The result is rescaled to the standard key length (keys.py).

        The survivor keeps its own answer couplings and the more recent of the two last-use times, and its
        presentation count becomes the SUM of both. That can make the survivor mature at once, which switches it to
        the stricter acceptance bar. The merged register goes back to its birth couplings and becomes a spare."""
        body = self.body
        last = max(self.last_used[survivor], self.last_used[merged])
        key_length = float(np.sqrt(body.width)) * INIT_PH
        units_s, units_m = body.register_units(survivor), body.register_units(merged)
        sensory = np.arange(body.width)
        keys_s, keys_m = body.C[np.ix_(units_s, sensory)], body.C[np.ix_(units_m, sensory)]
        if self.maturity == "trace":
            n_s, n_m = self.effective_count(survivor), self.effective_count(merged)
        else:
            n_s, n_m = int(self.presentations[survivor]), int(self.presentations[merged])
        new = np.empty_like(keys_s)
        for i, row in enumerate(keys_s):
            # each of the merged register's rows, rotated to line up with this row of the survivor's key
            aligned = [k * np.exp(1j * np.angle(np.vdot(k, row))) for k in keys_m]
            merged_row = np.mean(aligned, axis=0)
            mean = ((n_s * row / max(np.linalg.norm(row), 1e-12)
                     + n_m * merged_row / max(np.linalg.norm(merged_row), 1e-12)) / max(n_s + n_m, 1))
            new[i] = mean * (key_length / max(np.linalg.norm(mean), 1e-12))
        C = body.C.copy()
        C[np.ix_(units_s, sensory)] = new
        C[np.ix_(sensory, units_s)] = np.conj(new).T
        C[units_m, :] = self.birth_couplings[units_m, :]
        C[:, units_m] = self.birth_couplings[:, units_m]
        body.C = enforce_coupling_rules(C, body.allowed_bonds)
        if body.key_weight is not None:
            # the Hebbian trace (keys.py): the survivor's trace takes in the merged register's; the merged one is newborn
            first = body.first_hidden
            body.key_weight[units_s - first] += body.key_weight[units_m - first].mean()
            body.key_weight[units_m - first] = birth_trace(body.width)
        if getattr(body, "context_in", None) is not None:      # stage 2: the merged register's context is cleared
            body.context_in[units_m - body.first_hidden] = 0.0
            body.context_trace[units_m - body.first_hidden] = 0.0
            body.context_success[merged] = 0.0
            body.context_failure[merged] = 0.0
            body.context_usual[merged] = 0.0
            body.context_success_n[merged] = 0
            if getattr(body, "reward_trace", None) is not None:
                body.reward_trace[merged] = 0.0
            if getattr(body, "succ", None) is not None:                # organism.py, write_gate
                body.succ[merged, :], body.succ[:, merged] = 0.0, 0.0
            if getattr(body, "sup", None) is not None:                 # organism.py, write_gate "bells"
                body.sup[merged, :], body.sup[:, merged] = 0.0, 0.0
            if getattr(body, "place_proto", None) is not None:         # organism.py, place_judge
                body.place_proto[merged] = 0.0
                body.place_n[merged] = body.place_mean[merged] = body.place_var[merged] = 0.0
            if getattr(body, "row_writes", None) is not None:          # organism.py, row_average
                body.row_writes[merged] = 0.0
            if getattr(body, "cue_period", None) is not None:          # organism.py, recency_period
                body.cue_period[merged], body.cue_heard_t[merged] = body.cue_period_init, np.nan
            if getattr(body, "ctx_w", None) is not None:
                if getattr(self, "merge_rows", "keep") == "sum":      # a fold (organism.py, MERGED ROWS)
                    body.ctx_w[survivor] = body.ctx_w[survivor] + body.ctx_w[merged]
                body.ctx_w[merged] = 0.0
                body.ctx_usual[merged] = 0.0
            if getattr(body, "bias_w", None) is not None:              # organism.py, bias_line (11.203)
                body.bias_w[merged] = 0.0
        self.presentations[survivor] = int(self.presentations[survivor]) + int(self.presentations[merged])
        self.presentations[merged] = 0
        if self.confidence is not None:
            self.confidence[merged], self.surprise[merged] = 0.0, 0.0
        self.in_use[merged] = False
        self.count_event("merges")
        self.last_used[survivor], self.last_used[merged] = last, 0

    # =================================================================================================================
    # 2. During the search
    # =================================================================================================================
    def make_room(self):
        """STALE EVICTION ON DEMAND (11.31; the older code calls it the V014s rule).

        Called when a NEW cue arrives and every register is in use. Without it, the new cue would have nowhere to go.
        Overwriting an established memory is exactly what the filing rules exist to prevent, so instead we look for a
        register that is unlikely to be holding anything worth keeping: a YOUNG register (fewer than MATURE_AFTER
        presentations) that has gone unused for a long time. Such a register most likely caught a stray, noisy
        presentation once and has not been needed since.

        "A long time" is measured against how often memories typically come back: at least twice the median gap
        between two uses of the same register (recent_intervals), and never less than STALE_FLOOR. Until 8 gaps have
        been seen there is no basis for judging, and nothing is freed. Among the qualifying registers, the one unused
        longest is freed (ties: the one with fewer presentations). If none qualifies, nothing is freed."""
        if len(self.recent_intervals) < INTERVALS_BEFORE_EVICTION:
            return
        stale_after = max(STALE_FLOOR, int(2 * np.median(self.recent_intervals)))
        candidates = [m for m in range(self.body.registers)
                      if self.in_use[m] and not self.is_mature(m)
                      and self.clock - self.last_used[m] >= stale_after]
        if candidates:
            stalest = max(candidates, key=lambda m: (self.clock - self.last_used[m], -self.effective_count(m)))
            self.count_event("evictions")
            self.free(stalest)

    def free(self, m):
        """Return register m to its birth couplings (its key random again, its answer silent) and make it a spare."""
        units = self.body.register_units(m)
        C = self.body.C.copy()
        C[units, :] = self.birth_couplings[units, :]
        C[:, units] = self.birth_couplings[:, units]
        self.body.C = C
        if self.body.key_weight is not None:
            self.body.key_weight[units - self.body.first_hidden] = birth_trace(self.body.width)
        if getattr(self.body, "context_in", None) is not None:  # stage 2: a freed register has no context
            self.body.context_in[units - self.body.first_hidden] = 0.0
            self.body.context_trace[units - self.body.first_hidden] = 0.0
            self.body.context_success[m] = 0.0
            self.body.context_failure[m] = 0.0
            self.body.context_usual[m] = 0.0
            self.body.context_success_n[m] = 0
            if getattr(self.body, "reward_trace", None) is not None:
                self.body.reward_trace[m] = 0.0
            if getattr(self.body, "succ", None) is not None:           # organism.py, write_gate: no successors yet
                self.body.succ[m, :], self.body.succ[:, m] = 0.0, 0.0
            if getattr(self.body, "sup", None) is not None:            # organism.py, write_gate "bells": no couplings yet
                self.body.sup[m, :], self.body.sup[:, m] = 0.0, 0.0
            if getattr(self.body, "place_proto", None) is not None:    # organism.py, place_judge: no place yet
                self.body.place_proto[m] = 0.0
                self.body.place_n[m] = self.body.place_mean[m] = self.body.place_var[m] = 0.0
            if getattr(self.body, "row_writes", None) is not None:     # organism.py, row_average: a new row
                self.body.row_writes[m] = 0.0
            if getattr(self.body, "cue_period", None) is not None:     # organism.py, recency_period: a new cue's gap
                self.body.cue_period[m], self.body.cue_heard_t[m] = self.body.cue_period_init, np.nan
            if getattr(self.body, "ctx_w", None) is not None:
                self.body.ctx_w[m] = 0.0
                self.body.ctx_usual[m] = 0.0
            if getattr(self.body, "bias_w", None) is not None:         # organism.py, bias_line (11.203)
                self.body.bias_w[m] = 0.0
        self.in_use[m] = False
        self.presentations[m] = 0
        self.last_used[m] = 0
        if self.confidence is not None:
            self.confidence[m], self.surprise[m] = 0.0, 0.0

    # =================================================================================================================
    # 3. On acceptance
    # =================================================================================================================
    def count_acceptance(self, m):
        """Register m has accepted a presentation: it is in use, and one presentation older. (Called right after its
        key update, which needs the count from before.)"""
        self.presentations[m] = self.presentations[m] + 1
        self.in_use[m] = True

    def note_use(self, winner, accepted):
        """Advance the clock by one learning presentation. If the presentation was accepted, record the gap since the
        winner was last used (if it had been used before) and stamp its last use."""
        self.clock += 1
        if accepted:
            if self.last_used[winner] > 0:
                self.recent_intervals = (self.recent_intervals + [int(self.clock - self.last_used[winner])])[-256:]
            self.last_used[winner] = self.clock

    # =================================================================================================================
    # 4. After the outcome: the evidence gate
    # =================================================================================================================
    def evidence_gate(self, register, cue, mask, rewarded, accepted):
        """EVIDENCE-GATED REVISION (11.32; EvidenceGatedRevision.lean). Decides what to do with this trial's outcome.
        Returns KEEP, HOLD or REFILE (defined above).

        THE PROBLEM. A mature register (one that has accepted at least MATURE_AFTER presentations) answers this cue
        wrong. Two very different things could be going on:
          (a) THE CUE WAS NEVER THIS REGISTER'S. A different cue that happens to resemble this register's own cue was
              filed here by mistake (a collision). The right response is to leave this memory alone and file the cue
              somewhere else.
          (b) THE WORLD CHANGED. This is this register's own cue, and the correct answer to it is now different. The
              right response is to revise the memory, but only once the evidence is solid: a world with noise
              produces occasional failures even when nothing has changed, and rewriting a good memory after one
              unlucky trial would be a mistake.

        TELLING THEM APART. Look at how well the cue matches the register's key AS IT WAS BEFORE THIS TRIAL (the
        snapshot; this trial's own key update must not count). If the match is below the register's typical match
        with its own cue (OWN_CUE_MEDIAN_MATCH for its age), the cue is treated as case (a): REFILE. At or above it,
        as case (b): weigh the evidence. (The design record's reason, 11.32: a mature memory had been reopened by a
        single misrouted failure from a NEW cue; matching against the memory's own cue was the proposed protection.)

        KNOWN WEAKNESS (found 2026-10-23, kept for bit-identity): the bar is a MEDIAN, so by definition about half
        of a register's presentations of its own cue fall below it. In a world where nothing changes, the refiles
        are then mostly a register's own cue being sent away, not collisions: in the README example (seed 241), all
        15 refiles were of the register's own most-filed cue. LEDGER.md records this.

        WEIGHING THE EVIDENCE. Each wrong answer is evidence that the world changed. How much evidence depends on how
        often this register failed before: if it almost never fails (estimated failure rate eps small), a failure is
        surprising and counts heavily; if it fails often anyway, a failure says little. In numbers, a failure adds

            log(1 / eps)          eps = (failures + 1) / (trials + 2)   (the usual estimate that never gives 0 or 1)

        to the register's running surprise, but never more than half the threshold, so that no single failure can
        open the gate alone (at least two failures in a row are always needed). A success resets the surprise to 0.
        When the surprise reaches log(1 / FALSE_REVISION_BUDGET), the gate OPENS: the evidence is strong enough,
        and the trial is learned on this register as usual (KEEP; with reward-only learning that means its answer
        is weakened, and a better answer can then be found and rewarded). This is a CUSUM test, the classic way to
        detect a change in a stream of noisy outcomes; FALSE_REVISION_BUDGET above says what its proven bound covers.
        Below the threshold: HOLD (undo this trial, write nothing, wait for more evidence).

        Young registers, successes, and trials where no register accepted the cue are not the gate's business: KEEP.
        """
        snapshot, self.snapshot = self.snapshot, None
        if snapshot is None or not accepted:
            return KEEP
        C_before, presentations_before, in_use_before = snapshot
        n_before = self.effective_count(register, presentations_before, getattr(self, "snapshot_key_weight", None))
        if not in_use_before[register] or n_before < MATURE_AFTER:
            return KEEP                                                     # not mature before this trial
        if self.gate_protects == "established":
            mouth = np.arange(self.body.width, 2 * self.body.width)
            rows = C_before[np.ix_(mouth, self.body.register_units(register))]
            if float(np.linalg.norm(rows, axis=0).max()) < ANSWER_ESTABLISHED:
                self.count_event("eg_unestablished")
                return KEEP                                                 # no working answer yet: nothing to protect
        record = self.evidence.setdefault(register, EvidenceRecord())
        if rewarded:
            record.surprise, record.trials = 0.0, record.trials + 1
            record.open = False
            return KEEP
        if self.gate_rule == "open_until_success" and getattr(record, "open", False):
            record.trials, record.failures = record.trials + 1, record.failures + 1
            self.count_event("eg_kept_open")
            return KEEP
        cue, mask = np.asarray(cue).ravel(), np.asarray(mask, dtype=bool).ravel()
        match = key_match(C_before, self.body.register_units(register), self.body.width, cue, mask)
        collision_bar = (own_cue_median_match(n_before) if self.collision_test == "median"
                         else (ACCEPT_BAR_MATURE if n_before >= MATURE_AFTER else ACCEPT_BAR_YOUNG))
        if match >= collision_bar:
            # (b): this looks like the register's own cue. Weigh the evidence.
            eps = (record.failures + 1.0) / (record.trials + 2.0)
            record.surprise += min(np.log(1.0 / eps), 0.5 * np.log(1.0 / FALSE_REVISION_BUDGET))
            record.trials, record.failures = record.trials + 1, record.failures + 1
            if record.surprise >= np.log(1.0 / FALSE_REVISION_BUDGET) - 1e-9:
                record.surprise = 0.0
                record.open = True
                self.count_event("eg_opened")
                return KEEP
            self.undo_trial(snapshot)
            self.count_event("eg_held")
            return HOLD
        # (a): a collision. Undo, and let the organism file the cue elsewhere.
        self.undo_trial(snapshot)
        self.count_event("eg_refiled")
        return REFILE

    def undo_trial(self, snapshot):
        """Put the couplings, the presentation counts and the in-use flags back as they were at the start of the
        trial. KEPT FROM V15: nothing else is rewound. The clock, the winner's last-use time, the gaps between uses
        and the evidence records keep this trial's updates."""
        C_before, presentations_before, in_use_before = snapshot
        self.body.C = C_before.copy()
        self.presentations, self.in_use = presentations_before.copy(), in_use_before.copy()
        if self.body.key_weight is not None and getattr(self, "snapshot_key_weight", None) is not None:
            self.body.key_weight = self.snapshot_key_weight.copy()

"""Patch organism.py with `keep_recall` and the control `measure_first` "peek" (DESIGN 11.353; both off as built).
usage: patch_keep_recall.py ORGANISM_PY     Every replacement must match exactly once; nothing is written unless all do."""
import sys

path = sys.argv[1]
src = open(path).read()
EDITS = []


def edit(old, new):
    EDITS.append((old, new))


# 1. class defaults
edit("""    one_turn = False
    measure_first = False
""", """    one_turn = False
    measure_first = False
    keep_recall = False
    _kept = None
""")

# 2. the constructor's signature
edit("clear_form=None, one_turn=False, measure_first=False):",
     "clear_form=None, one_turn=False, measure_first=False,\n                 keep_recall=False):")

# 3. the constructor's body
edit("""        self.measure_first = bool(measure_first)
""", """        # `measure_first` "peek" (11.353): a CONTROL, NOT PHYSICS. The world's answer is looked at before the learning
        # runs: an item that will be rewarded is measured as with `measure_first`, an item that will fail gets its two
        # runs without the nudge (the idle runs as built), before the outcome. It shows what the changed order does
        # without the rehearsal of a wrong answer. It asks the world twice, so the world's answer must be a pure function.
        self.measure_first = "peek" if measure_first == "peek" else bool(measure_first)
        # `keep_recall` (11.353, step K0; off as built): at the recall's end the organism keeps each home's power and the
        # time. Until something other than the learning runs of `measure_first` moves the state (a search, an idle run),
        # the outcome's bookkeeping reads which homes are lit from what was kept (_home_power), and it reads the time as
        # the recall's end plus whatever has run since those learning runs (_outcome_now). As built nothing runs between
        # the action and the outcome, so alone the option changes nothing; with `measure_first` the outcome no longer
        # reads the state and the time that the learning runs leave.
        self.keep_recall = bool(keep_recall)
        self._kept = None
""")

# 4. learn_from_reward: keep at the recall's end; the control; a passive count of how often the lit set moved
edit("""        measured = None
        if getattr(self, "measure_first", False):           # `measure_first` above (11.350): before the outcome
            measured = self._measure_toward(cue, mask, self.action_codes[action])
""", """        self._kept = None
        if getattr(self, "keep_recall", False):             # `keep_recall` above (11.353): the recall's end
            t_recall = float(self.substrate.elapsed)
            self._kept = (self._home_power().copy(), t_recall, t_recall)
        measured = None
        first = getattr(self, "measure_first", False)
        if first:                                           # `measure_first` above (11.350): before the outcome
            if first == "peek" and not bool(is_rewarded(action)):      # the control (11.353): not physics
                if self.last_search_accepted and (self.write_target != "lit" or self._lit_now()):
                    self._idle_learn(cue, mask)             # where _measure_toward would have made its runs
                    self._item_ep = True
            else:
                measured = self._measure_toward(cue, mask, self.action_codes[action])
            if self._kept is not None and self._item_ep:
                # the runs do not end what was kept; a passive count of how often the lit set moved across them
                power, t_recall, _ = self._kept
                before = [int(m) for m in np.flatnonzero(power > self.substrate.lit_threshold)]
                self._kept = None
                after = self._lit_now()                     # the state now
                self._kept = (power, t_recall, float(self.substrate.elapsed))
                if after != before:
                    self.filing.count_event("address_moved")
                    self.filing.count_event("address_moved_none" if not after else
                                            "address_moved_multi" if len(after) > 1 else "address_moved_other")
""")

# 5. the failure's shares (failure_credit "race"): the same power
edit("""                first, per = self.body.first_hidden, len(self.body.register_units(0))
                power = (np.abs(self.substrate.state[0, first:]) ** 2).reshape(-1, per).sum(axis=1)
                total = float(sum(power[m] for m in slots)) or 1.0
""", """                power = self._home_power()
                total = float(sum(power[m] for m in slots)) or 1.0
""")

# 6. the reward's stamp
edit("""                        self.body.reward_trace[m], self.body.reward_trace_t[m] = 1.0, self.substrate.elapsed
""", """                        self.body.reward_trace[m], self.body.reward_trace_t[m] = 1.0, self._outcome_now()
""")

# 7. the end of learn_from_reward
edit("""        if getattr(self, "claim_bells", 0.0) > 0.0:
            self._claim_strike()                          # `claim_bells` (11.123): the end of a presentation
        return action, rewarded
""", """        if getattr(self, "claim_bells", 0.0) > 0.0:
            self._claim_strike()                          # `claim_bells` (11.123): the end of a presentation
        self._kept = None                                   # `keep_recall` above (11.353): kept for this item only
        return action, rewarded
""")

# 8. the reward trace's age
edit("""        age = self.substrate.elapsed - float(self.body.reward_trace_t[m])
        return""", """        age = self._outcome_now() - float(self.body.reward_trace_t[m])
        return""")

# 9. the cue's clock
edit("""        f, body, now = self.filing, self.body, float(self.substrate.elapsed)
""", """        f, body, now = self.filing, self.body, float(self._outcome_now())
""")

# 10. the surprise's clock
edit("""                self._surprise_t = np.full(self.body.registers, float(self.substrate.elapsed))
            dt = float(self.substrate.elapsed) - float(self._surprise_t[m])
""", """                self._surprise_t = np.full(self.body.registers, float(self._outcome_now()))
            dt = float(self._outcome_now()) - float(self._surprise_t[m])
""")
edit("""            self._surprise_t[m] = float(self.substrate.elapsed)
""", """            self._surprise_t[m] = float(self._outcome_now())
""")

# 11. first_sure's age
edit("""                age = self.substrate.elapsed - float(self.body.reward_trace_t[m])
                rho""", """                age = self._outcome_now() - float(self.body.reward_trace_t[m])
                rho""")

# 12. _lit_now and the two helpers
edit('''    def _lit_now(self):
        """The slots lit right now (power above LIT_THRESHOLD), read without counting."""
        first, per = self.body.first_hidden, len(self.body.register_units(0))
        power = (np.abs(self.substrate.state[0, first:]) ** 2).reshape(-1, per).sum(axis=1)
        return [int(m) for m in np.flatnonzero(power > self.substrate.lit_threshold)]
''', '''    def _home_power(self):
        """Each home's power. `keep_recall` (11.353): what was kept at the recall's end, for as long as the substrate's
        age is the age at which it was kept or re-stamped (every run of the dynamics advances the age, so a search or
        an idle run ends it; the learning runs of `measure_first` re-stamp it). Otherwise the state's now."""
        kept = getattr(self, "_kept", None)
        if kept is not None and kept[2] == float(self.substrate.elapsed):
            return kept[0]
        first, per = self.body.first_hidden, len(self.body.register_units(0))
        return (np.abs(self.substrate.state[0, first:]) ** 2).reshape(-1, per).sum(axis=1)

    def _outcome_now(self):
        """The time the outcome's bookkeeping reads. `keep_recall` (11.353) with learning runs made before the outcome:
        the recall's end plus whatever has run since those runs (nothing on a rewarded item, a search after a failure).
        Otherwise the substrate's age now."""
        kept = getattr(self, "_kept", None)
        if kept is None or kept[2] == kept[1]:
            return self.substrate.elapsed
        return kept[1] + (float(self.substrate.elapsed) - kept[2])

    def _lit_now(self):
        """The slots lit right now (power above LIT_THRESHOLD), read without counting."""
        power = self._home_power()
        return [int(m) for m in np.flatnonzero(power > self.substrate.lit_threshold)]
''')

# 13. _lit_registers
edit('''        """The registers lit right now (power above LIT_THRESHOLD), counted in the filing counters (write_target="lit")."""
        first, per = self.body.first_hidden, len(self.body.register_units(0))
        power = (np.abs(self.substrate.state[0, first:]) ** 2).reshape(-1, per).sum(axis=1)
        lit = [int(m) for m in np.flatnonzero(power > self.substrate.lit_threshold)]
''', '''        """The registers lit right now (power above LIT_THRESHOLD), counted in the filing counters (write_target="lit")."""
        power = self._home_power()
        lit = [int(m) for m in np.flatnonzero(power > self.substrate.lit_threshold)]
''')

for old, new in EDITS:
    n = src.count(old)
    if n != 1:
        sys.exit(f"an edit matches {n} times, not once; nothing written:\\n{old[:160]}")
for old, new in EDITS:
    src = src.replace(old, new)
open(path, "w").write(src)
print(f"{len(EDITS)} edits applied to {path}")

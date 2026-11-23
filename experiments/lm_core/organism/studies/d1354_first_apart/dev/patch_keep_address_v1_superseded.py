"""Patch organism.py with `keep_address` (DESIGN 11.353, step K0; off as built). usage: patch_keep_address.py ORGANISM_PY
Every replacement must match exactly once; nothing is written unless all do."""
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
    keep_address = False
    _kept_power = None
    _kept_at = None
""")

# 2. the constructor's signature
edit("clear_form=None, one_turn=False, measure_first=False):",
     "clear_form=None, one_turn=False, measure_first=False,\n                 keep_address=False):")

# 3. the constructor's body
edit("""        self.measure_first = bool(measure_first)
""", """        self.measure_first = bool(measure_first)
        # `keep_address` (11.353, step K0; off as built): at the recall's end the organism keeps each home's power, and
        # the outcome's bookkeeping reads which homes are lit from what was kept for as long as nothing but the
        # learning runs of `measure_first` has moved the state since (a search or an idle run ends it: _home_power).
        # As built nothing runs between the action and the outcome, so alone the option changes nothing; with
        # `measure_first` the outcome no longer reads the state that the learning runs leave.
        self.keep_address = bool(keep_address)
        self._kept_power, self._kept_at = None, None
""")

# 4. learn_from_reward: keep at the recall's end; count, passively, whether the lit set moved across the learning runs
edit("""        measured = None
        if getattr(self, "measure_first", False):           # `measure_first` above (11.350): before the outcome
            measured = self._measure_toward(cue, mask, self.action_codes[action])
""", """        self._kept_power, self._kept_at = None, None
        if getattr(self, "keep_address", False):            # `keep_address` above (11.353): the recall's end
            self._kept_power, self._kept_at = self._home_power().copy(), float(self.substrate.elapsed)
        measured = None
        if getattr(self, "measure_first", False):           # `measure_first` above (11.350): before the outcome
            measured = self._measure_toward(cue, mask, self.action_codes[action])
            if self._kept_power is not None and self._item_ep:
                # the learning runs do not end what was kept; a passive count of how often the lit set moved across them
                before = [int(m) for m in np.flatnonzero(self._kept_power > self.substrate.lit_threshold)]
                self._kept_at = None
                after = self._lit_now()                     # the state now (nothing is kept while _kept_at is None)
                self._kept_at = float(self.substrate.elapsed)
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

# 6. the end of learn_from_reward
edit("""        if getattr(self, "claim_bells", 0.0) > 0.0:
            self._claim_strike()                          # `claim_bells` (11.123): the end of a presentation
        return action, rewarded
""", """        if getattr(self, "claim_bells", 0.0) > 0.0:
            self._claim_strike()                          # `claim_bells` (11.123): the end of a presentation
        self._kept_power, self._kept_at = None, None        # `keep_address` above (11.353): kept for this item only
        return action, rewarded
""")

# 7. _lit_now and the helper
edit('''    def _lit_now(self):
        """The slots lit right now (power above LIT_THRESHOLD), read without counting."""
        first, per = self.body.first_hidden, len(self.body.register_units(0))
        power = (np.abs(self.substrate.state[0, first:]) ** 2).reshape(-1, per).sum(axis=1)
        return [int(m) for m in np.flatnonzero(power > self.substrate.lit_threshold)]
''', '''    def _home_power(self):
        """Each home's power. `keep_address` (11.353): what was kept at the recall's end, for as long as the substrate's
        age is the age at which it was kept or re-stamped (every run of the dynamics advances the age, so a search or
        an idle run ends it; the learning runs of `measure_first` re-stamp it). Otherwise the state's now."""
        kept = getattr(self, "_kept_power", None)
        if kept is not None and getattr(self, "_kept_at", None) == float(self.substrate.elapsed):
            return kept
        first, per = self.body.first_hidden, len(self.body.register_units(0))
        return (np.abs(self.substrate.state[0, first:]) ** 2).reshape(-1, per).sum(axis=1)

    def _lit_now(self):
        """The slots lit right now (power above LIT_THRESHOLD), read without counting."""
        power = self._home_power()
        return [int(m) for m in np.flatnonzero(power > self.substrate.lit_threshold)]
''')

# 8. _lit_registers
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
        sys.exit(f"an edit matches {n} times, not once; nothing written:\n{old[:160]}")
for old, new in EDITS:
    src = src.replace(old, new)
open(path, "w").write(src)
print(f"{len(EDITS)} edits applied to {path}")

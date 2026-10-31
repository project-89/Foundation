"""11.160 patch: `failure_credit` (None as built): on a failure only the routed winner is charged; with "race" the other
lit slots' rows move TOWARD the reading by their power shares (REINFORCE for the race: a loser's departure from the
outcome is -p_i, times a negative reward); and place_judge "relative": the winner is spared when another answerer's
place prototype matches the reading better by PLACE_MARGIN. Off by default (bit-identical)."""
import sys

ROOT = sys.argv[1]


def patch(path, pairs):
    s = open(path).read()
    for a, b in pairs:
        c = s.count(a)
        if c != 1:
            raise SystemExit(f"{path}: expected 1 of {a[:90]!r}, found {c}")
        s = s.replace(a, b)
    open(path, "w").write(s)
    print("patched", path)


DOC = '''# `failure_credit` (11.160; None as built; evidence_address "lit", row_rule "delta"): WHO A FAILURE CHARGES. As built a
#   failure reaches every slot lit at the outcome: each one's confidence and surprise, the answer cut (write_target
#   "lit"), and with row_rule "delta" each sure, recently rewarded slot's row is driven toward -1 on the trial's reading.
#   The race's runner-up is often still lit, and when another home stole its trial that reading is its own place: one
#   step at row_rate 0.5 takes a row match of +0.8 to about -0.1, so the owner loses its next own trial twice as often
#   (11.156 (c): losses beget losses). "winner": a failure charges only the routed winner (its slow units, its row, its
#   answer); the other lit slots are left as they were. "race": also each other lit slot m moves toward +1 on the
#   reading by its share p_m of the lit slots' power, W_m <- W_m + row_rate p_m (1 - W_m.a) a: the race's own credit
#   rule (REINFORCE: the log-probability gradient of the chosen slot is 1[m won] - p_m, times a negative reward), so a
#   stolen trial repairs the victim instead of wounding it. Rewards are as built. Physics: the reward broadcast acts on
#   each slot's eligibility, its share of the race at the outcome.
# place_judge "relative" (11.160): at the winner's failure, spared (h_place 0) when a judged slot of the cue's family
#   matches the reading better than the winner by PLACE_MARGIN (cosines to the place prototypes): someone else's place,
#   by comparison rather than by the winner's own spread; otherwise charged as built.
'''

patch(f"{ROOT}/organism.py", [
    ('PLACE_JUDGES = (None, "answer", "all")\n',
     'PLACE_JUDGES = (None, "answer", "all", "relative")\n'
     'FAILURE_CREDITS = (None, "winner", "race")\n'
     'PLACE_MARGIN = 0.10       # place_judge "relative" (11.160): how much better another answerer\'s place must match\n'),
    ("    write_gate = None\n    place_judge = None\n    gate_sharpness = None\n",
     "    write_gate = None\n    place_judge = None\n    gate_sharpness = None\n    failure_credit = None\n"),
    ("write_floor=0.0, place_judge=None, gate_sharpness=None,",
     "write_floor=0.0, place_judge=None, gate_sharpness=None, failure_credit=None,"),
    ("        self.gate_sharpness = None if gate_sharpness is None else float(gate_sharpness)\n",
     "        self.gate_sharpness = None if gate_sharpness is None else float(gate_sharpness)\n"
     "        if failure_credit not in FAILURE_CREDITS or (failure_credit is not None and evidence_address != \"lit\"):\n"
     "            raise ValueError(f\"failure_credit must be one of {FAILURE_CREDITS} (needs evidence_address 'lit')\")\n"
     "        self.failure_credit = failure_credit\n"),
    ("# `place_judge` (11.156; None as built; needs context_mode \"gain\" and evidence \"physical\"): THE FAILURE'S PLACE, JUDGED\n",
     DOC + "# `place_judge` (11.156; None as built; needs context_mode \"gain\" and evidence \"physical\"): THE FAILURE'S PLACE, JUDGED\n"),
    # who the outcome reaches: on a failure with failure_credit, the winner only (losers kept for the race's repair)
    ("        slots = self._outcome_address(int(register)) if accepted else []\n        self._outcome_slots = slots\n",
     "        slots = self._outcome_address(int(register)) if accepted else []\n"
     "        losers, shares = [], {}\n"
     "        if getattr(self, \"failure_credit\", None) is not None and accepted and not rewarded:   # (11.160)\n"
     "            losers = [m for m in slots if m != int(register)]\n"
     "            if self.failure_credit == \"race\" and losers:\n"
     "                first, per = self.body.first_hidden, len(self.body.register_units(0))\n"
     "                power = (np.abs(self.substrate.state[0, first:]) ** 2).reshape(-1, per).sum(axis=1)\n"
     "                total = float(sum(power[m] for m in slots)) or 1.0\n"
     "                shares = {m: float(power[m]) / total for m in losers}\n"
     "            slots = [int(register)]\n"
     "        self._outcome_slots = slots\n"),
    # after the failure's row writes: the losers' repair
    ("        if getattr(self, \"recency_break\", None) == \"clip\" and self._recency_pending:   # `recency_break` above (11.152)\n",
     "        if shares:                                          # `failure_credit` \"race\" above (11.160)\n"
     "            for m in losers:\n"
     "                self._gain_write(m, 1.0, rate_scale=shares[m])\n"
     "                self.filing.count_event(\"loser_repairs\")\n"
     "        if getattr(self, \"recency_break\", None) == \"clip\" and self._recency_pending:   # `recency_break` above (11.152)\n"),
    # the row write's rate scale
    ("    def _gain_write(self, m, scale=1.0, birth=False):\n",
     "    def _gain_write(self, m, scale=1.0, birth=False, rate_scale=1.0):\n"),
    ("            body.ctx_w[m] = W + rate * (target - float(W @ a)) * a\n            return\n",
     "            if rate_scale != 1.0:                         # `failure_credit` \"race\" (11.160): the loser's share\n"
     "                rate = rate * rate_scale\n"
     "            body.ctx_w[m] = W + rate * (target - float(W @ a)) * a\n            return\n"),
    # the answer cut: the winner only
    ("        targets = self._lit_registers() if self.write_target == \"lit\" else [self.current_register]\n        cut = ANSWER_WEAKENING\n",
     "        targets = self._lit_registers() if self.write_target == \"lit\" else [self.current_register]\n"
     "        if getattr(self, \"failure_credit\", None) is not None:      # `failure_credit` above (11.160): the winner only\n"
     "            targets = [self.current_register]\n"
     "        cut = ANSWER_WEAKENING\n"),
    # the relative judge
    ("        judged = body.place_n >= PLACE_MIN\n        if c is None or not judged[m] or float(np.linalg.norm(a)) == 0.0:\n            return 1.0\n",
     "        judged = body.place_n >= PLACE_MIN\n        if c is None or not judged[m] or float(np.linalg.norm(a)) == 0.0:\n            return 1.0\n"
     "        if self.place_judge == \"relative\":               # (11.160): spared when another answerer's place fits better\n"
     "            others = judged.copy()\n"
     "            others[m] = False\n"
     "            if cue is not None:\n"
     "                k = keys.all_key_matches(body.C, body, keys.cue_pattern(np.ravel(cue), np.ravel(mask).astype(bool)))\n"
     "                others &= np.array([bool(self.filing.in_use[j]) and k[j] >= self.filing.acceptance_bar(j)\n"
     "                                    for j in range(body.registers)])\n"
     "            if others.any() and float(cos[others].max()) > c + PLACE_MARGIN:\n"
     "                self.filing.count_event(\"place_foreign\")\n"
     "                return 0.0\n"
     "            return 1.0\n"),
])

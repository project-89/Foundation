"""11.156 patch (apply after the 11.155 twin suite): `place_judge`, the failure's place judged by the slots' success
prototypes of the pooled reading, independent of the row that chose the slot. Off by default (bit-identical)."""
import sys

ROOT = sys.argv[1]   # .../experiments/lm_core/organism


def patch(path, pairs):
    s = open(path).read()
    for a, b in pairs:
        c = s.count(a)
        if c != 1:
            raise SystemExit(f"{path}: expected 1 of {a[:90]!r}, found {c}")
        s = s.replace(a, b)
    open(path, "w").write(s)
    print("patched", path)


DOC = '''# `place_judge` (11.156; None as built; needs context_mode "gain" and evidence "physical"): THE FAILURE'S PLACE, JUDGED
#   APART FROM THE ROW. 11.114's home-gated failure judges whether a failure happened at the slot's home by the same row
#   that chose the slot, so a fooled row (the slot won another class's trial because its row matched there) is judged at
#   home and the innocent slot's confidence and answer are cut: at DEPTH 16 such stolen wins triple the slot's next own-
#   class failures and drive the long run's dips (11.155). Here each slot also keeps a PLACE PROTOTYPE: a slow trace
#   (PLACE_RATE) of the onset reading (what the rows read) at its own successes as the trial's winner, with its usual
#   cosine to that trace (a leaky mean and variance). At a failure every judged slot's departure from its usual place is
#   read, z_j = (mean_j - c_j) / max(sd_j, PLACE_SD_FLOOR), c_j the reading's cosine to slot j's prototype; the failure
#   is charged to the failing slot m only as far as the place is its own: h_place = 1 - f_m r, with f_m = clip(z_m - 1,
#   0, 1) (the reading within one spread of m's usual place: 0; two or more out: 1) and r = max over the other judged
#   slots of clip(2 - z_j, 0, 1) (the reading is someone else's usual place). A reading that is no slot's place (after a
#   long break, or a new context) charges m as built, so a changed rule is still revised. Judged slots: PLACE_MIN
#   successes or more. The failure's confidence drop and answer cut use min(h_home, h_place). "answer": as said; "all":
#   the surprise's growth (and so the splits that file strays) is scaled by h_place too. The row is still depressed as
#   built (it did err). Physics: each prototype is a Hebbian trace of the bells' pattern held by its slot; the verdict
#   is a resonance test against each slot's own fluctuation (a departure from equilibrium) and a comparison across
#   slots (a broadcast); the gating is the failure signal's eligibility.
'''

PLACE_H = '''    def _place_h(self, m, rewarded):
        """`place_judge` (11.156): slot m's share of this outcome's blame, 1 (its own place, or nobody's) to 0 (someone
        else's place). A success of the trial's winner moves its usual cosine and its prototype toward this onset
        reading (and returns 1)."""
        a = getattr(self, "_onset_a", None)
        if a is None:
            return 1.0
        body = self.body
        if getattr(body, "place_proto", None) is None or body.place_proto.shape[1] != a.size:
            body.place_proto = np.zeros((body.registers, a.size))
            body.place_mean, body.place_var = np.zeros(body.registers), np.zeros(body.registers)
            body.place_n = np.zeros(body.registers)
        P = body.place_proto
        norms = np.linalg.norm(P, axis=1)
        cos = np.where(norms > 0.0, (P @ a) / np.where(norms > 0.0, norms, 1.0), 0.0)
        c = float(cos[m]) if norms[m] > 0.0 else None
        if rewarded:
            if m == int(self.current_register):
                n = float(body.place_n[m])
                if c is not None and n == 1.0:
                    body.place_mean[m], body.place_var[m] = c, 0.0
                elif c is not None and n >= 2.0:
                    d = c - float(body.place_mean[m])
                    body.place_mean[m] += PLACE_RATE * d
                    body.place_var[m] += PLACE_RATE * (d * d - float(body.place_var[m]))
                body.place_proto[m] = a.copy() if c is None else (1.0 - PLACE_RATE) * P[m] + PLACE_RATE * a
                body.place_n[m] = n + 1.0
            return 1.0
        judged = body.place_n >= PLACE_MIN
        if c is None or not judged[m] or float(np.linalg.norm(a)) == 0.0:
            return 1.0
        sd = np.maximum(np.sqrt(np.maximum(body.place_var, 0.0)), PLACE_SD_FLOOR)
        z = (body.place_mean - cos) / sd                   # each slot's departure from its usual place, in spreads
        foreign = min(1.0, max(0.0, float(z[m]) - 1.0))
        others = judged.copy()
        others[m] = False
        recognized = float(np.clip(2.0 - z[others], 0.0, 1.0).max()) if others.any() else 0.0
        hp = 1.0 - foreign * recognized
        if hp < 1.0:
            self.filing.count_event("place_foreign" if hp == 0.0 else "place_partial")
        return hp

'''

patch(f"{ROOT}/organism.py", [
    ('WRITE_GATES = (None, "successor", "successor_distinct", "bells")\n',
     'WRITE_GATES = (None, "successor", "successor_distinct", "bells")\n'
     'PLACE_JUDGES = (None, "answer", "all")\n'
     'PLACE_RATE = 0.1          # `place_judge` (11.156): the place prototype\'s and usual cosine\'s step per success\n'
     'PLACE_MIN = 8             # ... successes before a slot is judged (and can recognize a place)\n'
     'PLACE_SD_FLOOR = 0.05     # ... the smallest spread of the usual cosine it divides by\n'),
    ('# `bank_copies` n (11.146; None as built = 1; bank_source "slots"): MORE BELLS AT THE SAME RATES. Each slot keeps n\n',
     DOC + '# `bank_copies` n (11.146; None as built = 1; bank_source "slots"): MORE BELLS AT THE SAME RATES. Each slot keeps n\n'),
    ('    write_gate = None\n',
     '    write_gate = None\n    place_judge = None\n'),
    ('                 recency_period=None, row_average=None, write_gate=None, succ_rate=0.2, write_floor=0.0,',
     '                 recency_period=None, row_average=None, write_gate=None, succ_rate=0.2, write_floor=0.0, place_judge=None,'),
    ('        if not read_exponent >= 0.0:\n',
     '        if place_judge not in PLACE_JUDGES or (place_judge is not None and (context_mode != "gain"\n'
     '                                                                         or evidence != "physical")):\n'
     '            raise ValueError(f"place_judge must be one of {PLACE_JUDGES} (needs context_mode \'gain\', evidence \'physical\')")\n'
     '        self.place_judge = place_judge\n'
     '        if not read_exponent >= 0.0:\n'),
    ('        self._gain_match = match\n        g = self.context_gain\n',
     '        self._gain_match = match\n'
     '        if getattr(self, "place_judge", None) is not None:      # `place_judge` above (11.156): the trial\'s place\n'
     '            self._onset_a = np.array(a, dtype=float)\n'
     '        g = self.context_gain\n'),
    ('        h = self._home(m)\n        if rewarded:\n            rate = CONF_RATE\n',
     '        h = self._home(m)\n'
     '        hp = self._place_h(m, rewarded) if getattr(self, "place_judge", None) is not None else 1.0\n'
     '        h = min(h, hp)                                     # `place_judge` above (11.156)\n'
     '        if rewarded:\n            rate = CONF_RATE\n'),
    ('            c_new, s_new = (1.0 - CONF_RATE * h) * c, SURPRISE_LEAK * s + c\n',
     '            c_new, s_new = (1.0 - CONF_RATE * h) * c, SURPRISE_LEAK * s + c * (hp if self.place_judge == "all" else 1.0)\n'),
    ('    def _sibling_failure(self, m):\n',
     PLACE_H + '    def _sibling_failure(self, m):\n'),
])

patch(f"{ROOT}/filing.py", [
    ('            if getattr(body, "sup", None) is not None:                 # organism.py, write_gate "bells"\n'
     '                body.sup[merged, :], body.sup[:, merged] = 0.0, 0.0\n',
     '            if getattr(body, "sup", None) is not None:                 # organism.py, write_gate "bells"\n'
     '                body.sup[merged, :], body.sup[:, merged] = 0.0, 0.0\n'
     '            if getattr(body, "place_proto", None) is not None:         # organism.py, place_judge\n'
     '                body.place_proto[merged] = 0.0\n'
     '                body.place_n[merged] = body.place_mean[merged] = body.place_var[merged] = 0.0\n'),
    ('            if getattr(self.body, "sup", None) is not None:            # organism.py, write_gate "bells": no couplings yet\n'
     '                self.body.sup[m, :], self.body.sup[:, m] = 0.0, 0.0\n',
     '            if getattr(self.body, "sup", None) is not None:            # organism.py, write_gate "bells": no couplings yet\n'
     '                self.body.sup[m, :], self.body.sup[:, m] = 0.0, 0.0\n'
     '            if getattr(self.body, "place_proto", None) is not None:    # organism.py, place_judge: no place yet\n'
     '                self.body.place_proto[m] = 0.0\n'
     '                self.body.place_n[m] = self.body.place_mean[m] = self.body.place_var[m] = 0.0\n'),
])

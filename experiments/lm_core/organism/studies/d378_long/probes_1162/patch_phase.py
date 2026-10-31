"""11.162 patch: rotating bells (`bell_omega`) and the phase-told gate (`gate_phase`). Off by default (bit-identical)."""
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


patch(f"{ROOT}/dynamics.py", [
    ("_NO_OPEN = np.zeros(1)\n",
     "_NO_OPEN = np.zeros(1)\n"
     "# ROTATION (organism.py, bell_omega; 11.162): the step loop's default when the bells do not rotate\n"
     "_NO_ROT = np.ones(1, dtype=np.complex128)\n"),
    ("           bank_open=_NO_OPEN, use_open=False):\n",
     "           bank_open=_NO_OPEN, use_open=False, bank_rot=_NO_ROT, use_rot=False):\n"),
    ("    only its other bells (the write gate's fast bell is the sensory echo of what just struck: always open).\n",
     "    only its other bells (the write gate's fast bell is the sensory echo of what just struck: always open).\n"
     "    ROTATION (only with use_rot; organism.py, bell_omega, 11.162): after each step bell q turns by bank_rot[q] =\n"
     "    e^{i omega_q dt} (an exact rotation: the bell is an underdamped oscillator, its phase a clock of the time since it\n"
     "    was struck; the amplitude, which the reading uses, is untouched).\n"),
    ("                    zq = (zq + dt * (g * (target - zq) - bank_rate[q] * zq)\n"
     "                          + sd * (bank_noise[t, 0, b, q] + 1j * bank_noise[t, 1, b, q]))\n",
     "                    zq = (zq + dt * (g * (target - zq) - bank_rate[q] * zq)\n"
     "                          + sd * (bank_noise[t, 0, b, q] + 1j * bank_noise[t, 1, b, q]))\n"
     "                    if use_rot:                              # ROTATION (docstring)\n"
     "                        zq = zq * bank_rot[q]\n"),
    ("                    zq = (bank_state[b, q] + dt * (acc - bank_rate[q] * bank_state[b, q])\n"
     "                          + bank_sd[q] * (bank_noise[t, 0, b, q] + 1j * bank_noise[t, 1, b, q]))\n",
     "                    zq = (bank_state[b, q] + dt * (acc - bank_rate[q] * bank_state[b, q])\n"
     "                          + bank_sd[q] * (bank_noise[t, 0, b, q] + 1j * bank_noise[t, 1, b, q]))\n"
     "                    if use_rot:                              # ROTATION (docstring)\n"
     "                        zq = zq * bank_rot[q]\n"),
    ("    bank_open = np.ascontiguousarray(np.asarray(open_bells, dtype=np.float64)) if use_open else _NO_OPEN\n",
     "    bank_open = np.ascontiguousarray(np.asarray(open_bells, dtype=np.float64)) if use_open else _NO_OPEN\n"
     "    omega = getattr(substrate, \"bank_omega\", None) if use_bank else None   # ROTATION (_steps)\n"
     "    use_rot = bool(omega is not None and np.any(np.asarray(omega) != 0.0))\n"
     "    bank_rot = (np.ascontiguousarray(np.exp(1j * np.asarray(omega, dtype=np.float64) * DT)) if use_rot\n"
     "                else _NO_ROT)\n"
     "    rot_all = bank_rot\n"),
    ("            if use_open:\n                bank_open = np.ascontiguousarray(bank_open[loud_bells])\n",
     "            if use_open:\n                bank_open = np.ascontiguousarray(bank_open[loud_bells])\n"
     "            if use_rot:\n                bank_rot = np.ascontiguousarray(bank_rot[loud_bells])\n"),
    ("                               getattr(substrate, \"drift_step\", \"euler\") == \"rate\", bank_open, use_open)\n",
     "                               getattr(substrate, \"drift_step\", \"euler\") == \"rate\", bank_open, use_open,\n"
     "                               bank_rot, use_rot)\n"),
    ("            draw = substrate.bank_rng.standard_normal((2, len(quiet_bells)))\n",
     "            draw = substrate.bank_rng.standard_normal((2, len(quiet_bells)))\n"
     "            if use_rot:                              # ROTATION: the deterministic part turns; the noise is isotropic\n"
     "                all_bells[0, quiet_bells] = all_bells[0, quiet_bells] * rot_all[quiet_bells] ** steps\n"),
])

DOC = '''# `bell_omega` (11.162; None as built; bank_source "slots"): BELLS THAT RING. One angular frequency per rate band (radians
#   per time unit): each bell turns by e^{i omega_b dt} every step it runs (dynamics, ROTATION), an underdamped oscillator
#   whose phase is a clock of the time since it was struck; held with the bank in the EP windows; the reading (|z|) is
#   unchanged. Two bells of one slot are struck toward the same phase, so afterwards they drift apart as
#   (omega_0 - omega_1) tau: every slot carries its own clock, with no external reference.
# `gate_phase` (11.162; False as built; write_gate "bells", bell_omega, one bank copy): THE PHASE-TOLD GATE. The
#   expectation's features are complex, q_i = f_i e^{i(arg z_0,i - arg z_1,i)} (the fastest bell's excess turned by the
#   slot's own clock), p = q / sum f; slot m's slower bells conduct max(write_floor, 1 - clip(Re(p S)_m, 0, 1)); the
#   coupling S is complex and learns by the delta rule on the real prediction, S <- S + succ_rate conj(p) (e_home -
#   Re(p S)). With a quarter turn per presentation of free time between the two bands, the last item's echo and the one
#   before arrive in quadrature, so one coupling row no longer has to predict two different items (11.155's B5).
'''

patch(f"{ROOT}/organism.py", [
    ("    write_gate = None\n    place_judge = None\n    gate_sharpness = None\n    failure_credit = None\n",
     "    write_gate = None\n    place_judge = None\n    gate_sharpness = None\n    failure_credit = None\n"
     "    bell_omega = None\n    gate_phase = False\n"),
    ("write_floor=0.0, place_judge=None, gate_sharpness=None, failure_credit=None,",
     "write_floor=0.0, place_judge=None, gate_sharpness=None, failure_credit=None, bell_omega=None, gate_phase=False,"),
    ("        self.bank_copies = None if bank_copies is None else int(bank_copies)   # `bank_copies` above (11.146)\n",
     "        self.bank_copies = None if bank_copies is None else int(bank_copies)   # `bank_copies` above (11.146)\n"
     "        if bell_omega is not None and (bank_source != \"slots\" or len(bell_omega) != len(self.bank_rates)):\n"
     "            raise ValueError(\"bell_omega needs bank_source 'slots' and one frequency per rate band\")\n"
     "        self.bell_omega = None if bell_omega is None else tuple(float(w) for w in bell_omega)   # (11.162)\n"),
    ("        sub.bank_rate = np.repeat(np.asarray(rates, float), n_units // len(rates)) / PRESENTATION_TU\n",
     "        sub.bank_rate = np.repeat(np.asarray(rates, float), n_units // len(rates)) / PRESENTATION_TU\n"
     "        if getattr(self, \"bell_omega\", None) is not None:      # `bell_omega` above (11.162): bells that ring\n"
     "            sub.bank_omega = np.repeat(np.asarray(self.bell_omega, float), n_units // len(rates))\n"),
    ("        self.failure_credit = failure_credit\n",
     "        self.failure_credit = failure_credit\n"
     "        if gate_phase and (write_gate != \"bells\" or bell_omega is None or (bank_copies or 1) != 1):\n"
     "            raise ValueError(\"gate_phase needs write_gate 'bells', bell_omega and one bank copy\")\n"
     "        self.gate_phase = bool(gate_phase)\n"),
    ("# `failure_credit` (11.160; None as built; evidence_address \"lit\", row_rule \"delta\"): WHO A FAILURE CHARGES. As built a\n",
     DOC + "# `failure_credit` (11.160; None as built; evidence_address \"lit\", row_rule \"delta\"): WHO A FAILURE CHARGES. As built a\n"),
    # the phase-told features and the complex expectation
    ("            total = float(f.sum())\n"
     "            self._gate_p = f / total if total > 0.0 else None\n"
     "            S = getattr(self.body, \"sup\", None)\n"
     "            if S is None or self._gate_p is None:\n"
     "                sub.bank_resource = None\n"
     "            else:\n"
     "                expect = np.clip(self._gate_p @ S, 0.0, 1.0)\n",
     "            total = float(f.sum())\n"
     "            self._gate_p = f / total if total > 0.0 else None\n"
     "            if getattr(self, \"gate_phase\", False) and self._gate_p is not None:   # `gate_phase` above (11.162)\n"
     "                z = np.asarray(sub.bank_state[0])\n"
     "                R = self.body.registers\n"
     "                clock = np.angle(z[:R]) - np.angle(z[R:2 * R])     # the slot's own phase clock (bands 0 and 1)\n"
     "                self._gate_p = self._gate_p * np.exp(1j * clock)\n"
     "            S = getattr(self.body, \"sup\", None)\n"
     "            if S is None or self._gate_p is None:\n"
     "                sub.bank_resource = None\n"
     "            else:\n"
     "                expect = np.clip(np.real(self._gate_p @ S), 0.0, 1.0)\n"),
    # the complex coupling and its delta rule
    ("            if getattr(self.body, \"sup\", None) is None:\n"
     "                self.body.sup = np.zeros((self.body.registers, self.body.registers))\n",
     "            if getattr(self.body, \"sup\", None) is None:\n"
     "                self.body.sup = np.zeros((self.body.registers, self.body.registers),\n"
     "                                         dtype=np.complex128 if getattr(self, \"gate_phase\", False) else np.float64)\n"),
    ("                err = -(p @ S)\n"
     "                err[home] += 1.0\n"
     "                S += self.succ_rate * np.outer(p, err)\n",
     "                err = -np.real(p @ S)\n"
     "                err[home] += 1.0\n"
     "                S += self.succ_rate * np.outer(np.conj(p), err)\n"),
])

"""
MEASUREMENTS: what we record about each read, for the reports
=============================================================

Nothing in this file affects what the organism does. These are instruments: after every read (every time the mouth
is read for an answer), they record a few numbers that the experiment reports print. They live in their own file so
that organism.py contains only what the organism does.

THE LEAK. When a register is routed a cue and lit, its answer couplings push its answer onto the mouth. But every
other register's answer couplings also push on the mouth, in proportion to how active that register is. Ideally the
other registers are silent and contribute nothing. The leak measures how far from ideal a read was:

    own    = size of the push on the mouth from the routed register's units      |C[mouth, own units] . w_own|
    other  = size of the push from all other hidden units together              |C[mouth, other units] . w_other|
    leak   = other / own        (averaged over the read's recorded samples, summed over reads)

A leak of 0.1 means the other memories together speak a tenth as loudly as the right one. The design record uses it
to judge how well a competition isolated the winner (11.19, 11.20). Evaluation reads and learning reads are summed
separately.

PER-REGISTER SNAPSHOTS of the last read (the "report"): each register's phase coherence (how well its two units held
a common phase during the read: 1 = perfectly, ~0 = not at all), its response (mean amplitude at the end of the read),
and the total size of the couplings inside it.

KNOWN ARTIFACT (kept for bit-identity; the report is part of the v15 protocol's output): a silent register (screen
mode, dynamics.py) is exactly zero, and the phase of zero is taken as 0 for both its units, so it scores a PERFECT
coherence of 1. The report's list of "coherent" registers therefore includes every silent register, and can miss the
lit winner (whose two units are not exactly in phase). Read coherence only for registers that were simulated.
"""

from __future__ import annotations

import numpy as np


class Measurements:
    def __init__(self):
        # "eval" and "train" reads: [sum of own push, sum of other push, number of reads]
        self.leak_totals = {"eval": [0.0, 0.0, 0], "train": [0.0, 0.0, 0]}
        self.last_coherence = self.last_response = self.last_bonds = None

    def record_read(self, body, routed_register, final_state, samples, evaluating):
        """Record the per-register snapshots and the leak of one read. `samples`: the read's recorded states, shape
        (time, copies, n_units); `final_state`: the state at its end."""
        n_units, n_registers, first_hidden = body.n_units, body.registers, body.first_hidden
        per_register = (n_units - first_hidden) // n_registers
        # Coherence: at each recorded moment, average the unit phasors (exp(i * phase), length 1) of each register's
        # units. If they point the same way the average has length 1; if they point in unrelated directions it is
        # short. Then average that length over time.
        hidden_phasors = np.exp(1j * np.angle(samples.reshape(-1, n_units)[:, first_hidden:]))
        self.last_coherence = np.abs(hidden_phasors.reshape(-1, n_registers, per_register).mean(axis=2)).mean(axis=0)
        # Response: each register's mean amplitude at the end of the read (about 1.7 for a winner under a cue, near 0
        # if quiet).
        self.last_response = np.abs(np.atleast_2d(final_state)[:, first_hidden:]).reshape(
            -1, n_registers, per_register).mean(axis=(0, 2))
        # Bonds: the summed size of the couplings among each register's own units.
        units = first_hidden + np.arange(n_registers)[:, None] * per_register + np.arange(per_register)[None, :]
        self.last_bonds = np.abs(body.C[units[:, :, None], units[:, None, :]]).sum(axis=(1, 2))
        self._record_leak(body, routed_register, samples, evaluating)

    def _record_leak(self, body, routed_register, samples, evaluating):
        C, n_units = body.C, body.n_units
        recorded = samples.reshape(-1, n_units)
        mouth, hidden = np.arange(body.width, 2 * body.width), np.arange(body.first_hidden, n_units)
        own_units = body.register_units(routed_register)
        # At each recorded moment: the push on every mouth unit from the routed register's units ...
        own = recorded[:, own_units] @ C[np.ix_(mouth, own_units)].T
        # ... and from every other hidden unit (all hidden units' push, minus the routed register's)
        other = recorded[:, hidden] @ C[np.ix_(mouth, hidden)].T - own
        # Each push's size is its length across the mouth units, averaged over the recorded moments.
        totals = self.leak_totals["eval" if evaluating else "train"]
        totals[0] += float(np.linalg.norm(own, axis=1).mean())
        totals[1] += float(np.linalg.norm(other, axis=1).mean())
        totals[2] += 1

    def leak_summary(self) -> dict:
        """Mean own push, mean other push, their ratio (the leak) and the number of reads, for eval and train."""
        out = {}
        for kind, (own, other, n) in self.leak_totals.items():
            out[kind] = {"own_mean": own / max(n, 1), "other_mean": other / max(n, 1),
                         "leak": (other / own) if own > 1e-12 else None, "reads": n}
        return out

    def report(self, n_registers) -> dict:
        """The last read's per-register snapshots, the most responsive register, and the registers that held a
        common phase (coherence 0.7 or more; silent registers included, see KNOWN ARTIFACT above)."""
        strongest = -1 if self.last_response is None else int(np.argmax(self.last_response))
        coherent = ([] if self.last_coherence is None else
                    [m for m in range(n_registers) if self.last_coherence[m] >= 0.7])
        return {"coherence": None if self.last_coherence is None else self.last_coherence.tolist(),
                "response": None if self.last_response is None else self.last_response.tolist(),
                "bonds": None if self.last_bonds is None else self.last_bonds.tolist(),
                "strongest": strongest, "coherent": coherent}

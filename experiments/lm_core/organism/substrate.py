"""
THE LIVING SUBSTRATE
====================

The substrate is the body in motion: the body (body.py) together with its current state, which the dynamics
(dynamics.py) carry forward in time.

The most important fact about it: IT IS NEVER RESET. From the moment the organism is born in a random state, there is
one continuous trajectory. Showing a cue does not restart anything. It switches the cue's clamp on for a while, and
the body moves on from wherever it was. When the clamp is released, the sensory units run free again, and the body
carries on from there. Everything that happened before is still present in the state, faintly or strongly. (Splitting
a run into pieces gives exactly the same trajectory as one long run; design record 11.11.)

Two qualifications, so that "never reset" is not read as more than it is:
  - With selection="screen", registers left out of a run are set to zero at its end (dynamics.py, ACTIVE REGISTERS).
    The sensory units, the mouth and the simulated registers carry on; the silent registers' state does not.
  - The couplings (the long-term memory) can be rewound or reset by the filing rules: a trial can be undone, and a
    register can be returned to its birth couplings (filing.py). That changes the memory, not the trajectory.

Besides the state, the substrate holds the switches the organism flips to shape a run:

    active_registers      which registers are simulated (None = all); the others are silent (dynamics.py)
    mouth_hidden_scale    1 normally; 0 in "encoding mode", when the mouth <-> register couplings are switched off
                          while registers compete for a cue (organism.py explains why)
    sensory_hidden_scale  1 normally; 0 while a DECOUPLED GAP runs (organism.py, gap="decoupled"): the sensory <->
                          register couplings switched off, so that every unit fades on its own during the gap
    sensory_feedback_scale  1 normally; with encoding_feedback < 1 (organism.py), the register -> sensory half of the
                          coupling (the registers' push back onto the senses) is scaled down while registers compete,
                          and the sensory -> register half (the cue's drive) is left alone
    frozen_inhibition     None normally; during the learning rule's measurement windows, the inhibition held fixed
    feedforward_gain      0 = no feedforward inhibition (selection="screen"); above 0 with selection="physical"
    feedforward_floor     the key match below which a register adds nothing to the feedforward inhibition
    plasticity            0 normally (the keys stay as they are during a run); above 0 while the organism lets its
                          keys learn by the Hebbian trace (organism.py, tuning="hebbian"; keys.py, THE HEBBIAN TRACE):
                          the trace's rate
    last_tuned            after a run with plasticity on: the hidden units whose keys changed

and the two methods that compute the inhibition fields the dynamics apply, so that organism.py can freeze them.
"""

from __future__ import annotations

import math
from dataclasses import dataclass

import numpy as np

from . import dynamics
from .body import DT, INIT_PH, Body

# The strength of lateral inhibition. It was chosen by a rule declared in advance, on held-out seeds 201-208, with no
# learning outcome looked at (design record 11.20, derive_filing_switch.py; experiment d238 then tested it): the
# smallest strength at which the losing registers' answers leak into the mouth at most 0.15 as much as the winner's,
# while routing stays as good as at strength 1, and that keeps the simulation step stable. Stronger is not better: at
# 5 the leak rose again, and at 6 the old (non-exact) step failed.
# Caveat: that derivation used the earlier inhibition law, in which every register's activity counted. When lit-only
# inhibition replaced it (11.51), the strength was kept at 4, not derived again.
LATERAL_STRENGTH = 4.0

# A register's power (the sum of |w|^2 over its two units) when both units sit exactly at the switching threshold,
# amplitude 0.526 (body.py). Above this a register is "lit" and inhibits the others; below it, it adds nothing.
LIT_THRESHOLD = 2 * 0.526 ** 2


@dataclass
class Substrate:
    body: Body
    state: np.ndarray                          # the current state: shape (1, n_units), complex
    active_registers: np.ndarray | None = None
    mouth_hidden_scale: float = 1.0
    sensory_hidden_scale: float = 1.0
    sensory_feedback_scale: float = 1.0
    frozen_inhibition: np.ndarray | None = None
    feedforward_gain: float = 0.0
    feedforward_floor: float = 0.2
    lateral_strength: float = LATERAL_STRENGTH
    lit_threshold: float = LIT_THRESHOLD
    plasticity: float = 0.0
    last_tuned: np.ndarray | None = None
    temperature_scale: float = 1.0             # the body's temperature, in units of TEMP (organism.py, temperature)
    mouth_temperature_scale: float = 1.0       # the mouth's temperature, in units of TEMP (organism.py, explore_heat)
    mouth_coupling: np.ndarray | None = None   # a transient mouth <-> mouth coupling, (width, width) Hermitian, or None
    #                                            (organism.py, mouth_avoid: the failed actions' modes damped)
    bank_state: np.ndarray | None = None       # the slow bank's state, (copies, K) complex, or None (organism.py, bank)
    bank_in: np.ndarray | None = None          # (K, width) or (K, n_hidden): how the senses (or registers) drive it
    bank_reads_hidden: bool = False            # the bank listens to the hidden units (what was recognized), not the senses
    bank_rate: np.ndarray | None = None        # (K,): each bank unit's fading rate, per time unit
    bank_cap: float = 16.0                     # the bank units' amplitude cap (the headroom budget)
    bank_temperature: float = 0.05             # the bank's temperature (heavy units: stationary variance T)
    bank_rng: np.random.Generator | None = None    # the bank's own noise (so the body's noise stream is unchanged)
    bank_channel: float = 0.0                  # > 0: the bank reads each memory slot through a LIT-GATED CHANNEL
    #                                            (organism.py, bank_source "slots"): conductance per unit of the slot's
    #                                            power above the lit threshold; 0: the additive read-in (bank_in)
    bank_slot: np.ndarray | None = None        # (K,) int: the register each bank unit's channel connects to
    bank_scale: float = 0.0                    # the channel's target amplitude (the ceiling), at the slot's phase
    input_gain: np.ndarray | None = None       # context_mode "gain": each unit's gain on what it hears from the senses,
    #                                            held from the cue's onset (organism.py, CONTEXT AS A GAIN)
    amp_mean: np.ndarray | None = None         # context_mode "gain": each bell's slow average amplitude (adaptation)
    bank_resource: np.ndarray | None = None    # STRIKE DEPRESSION (organism.py, strike_depression; 11.142): each memory
    #                                            slot's resource (registers,), which scales its bells' channel and is
    #                                            used up by its strikes (dynamics.py); None = off
    resource_use: float = 0.0                  # ... used per unit of (slot power - lit threshold) x time
    bank_omega: np.ndarray | None = None       # ROTATION (organism.py, bell_omega; 11.162): (K,) each bell's angular
    #                                            frequency per time unit (dynamics.py); None = the bells do not rotate
    bank_open: np.ndarray | None = None        # OPEN BANDS (organism.py, write_gate "bells"; 11.155): (K,) > 0 for the
    #                                            bells the slot's resource does not gate (dynamics.py); None = all gated
    resource_tau: float = math.inf             # ... its recovery time toward 1, in time units
    elapsed: float = 0.0                       # the trajectory's age in time units (every run adds steps x DT; read by
    #                                            slow units that leak in time, organism.py split_recency="unit")
    kernel: str | None = None                  # which step loop runs: None = dynamics.KERNEL ("exact" unless the
    #                                            environment sets ORGANISM_KERNEL); "fast" is NOT bit-identical
    #                                            (dynamics.py, KERNEL)
    sparse: bool | None = None                 # active-set runs (dynamics.py, ACTIVE-SET RUNS; NOT bit-identical):
    #                                            None = dynamics.SPARSE (off unless ORGANISM_SPARSE=1)
    sparse_top: int = 8                        # ... the active set: the registers with the most power, this many,
    sparse_power: float = 0.25                 # every register with power above this x lit_threshold,
    sparse_match: float = 0.18                 # every unquenched register whose key matches the senses this well,
    sparse_answered: bool = False              # every register with an answer (if True),
    sparse_keep: np.ndarray | None = None      # and these registers
    sparse_segment: int = 16                   # steps per piece while a competition is undecided (all simulated)
    sparse_mean_field: bool = True             # the quiet registers' push on the senses as a mean field
    sparse_noise: str | None = None            # None = dynamics.SPARSE_NOISE; "aligned": every unit's noise drawn
    #                                            (streams as the plain run); "reduced": fewer draws, quiet bells in
    #                                            closed form (dynamics.py, ACTIVE-SET RUNS)
    sparse_log: list | None = None             # after an active-set run: (step, registers simulated) per piece
    sparse_recheck: int = 0                    # THE ACTIVE-SET CHECK (dynamics.py; 11.145): once lit, pieces of this
    #                                            many steps, the active set chosen afresh and the quiet approximation
    #                                            checked at each; 0 = off (one piece, as before)
    sparse_gram: bool = False                  # THE QUIET FIELD, CACHED (dynamics.py; 11.196): with sparse_recheck, the
    #                                            check's quiet field once a piece, from a Gram matrix kept for the run,
    #                                            and the quiet registers' exchange with the mouth
    sparse_recheck_max: int = 0                # PIECES THAT LENGTHEN (dynamics.py; 11.196): with sparse_gram, pieces
    #                                            double while no register joins, up to this many steps (0: fixed)
    sparse_mouth_push: bool | str = False      # THE QUIET UNITS AND THE MOUTH (dynamics.py; 11.196): with sparse_gram, the
    #                                            quiet units' push on the mouth per piece (True; it hurt: 11.196 (b)),
    #                                            or "live" (THE LIVE MOUTH LOOP: E_mm at every step; 11.196 (d))
    drift_step: str = "euler"                  # THE RATE STEP (dynamics.py; 11.145): "rate" applies the hidden units'
    #                                            own drift as a factor exp(dt g); "euler" = the explicit step (as before)
    bank_target: str = "monopole"              # bell slot_target law ("monopole" | "unit0_phasor" | "power_ceiling")

    def __post_init__(self):
        dynamics.resolve_bank_target(self.bank_target)

    @property
    def key_length(self) -> float:
        """The standard length of a key row (keys.py): sqrt(width) * INIT_PH."""
        return math.sqrt(self.body.width) * INIT_PH

    def run(self, steps: int, cue=None, cue_mask=None, target=None, nudge=0.0, excitability_offset=None, rng=None,
            record_every: int = 0, clamp=None) -> np.ndarray:
        """Carry the trajectory forward by `steps` steps from wherever it is now, and return the states recorded
        every `record_every` steps. The arguments are explained in dynamics.run."""
        self.elapsed += steps * DT
        return dynamics.run(self, steps, cue, cue_mask, target, nudge, excitability_offset, rng, record_every,
                            clamp)

    # --- the inhibition fields, computed the same way the step loop computes them ------------------------------
    def _register_layout(self):
        body = self.body
        return body.first_hidden, body.registers, (body.n_units - body.first_hidden) // body.registers

    def lateral_inhibition(self, state):
        """The lit-only lateral inhibition every hidden unit would receive at `state`: 2 * lateral_strength * (the
        lit power of every register except its own). Shape (copies, hidden units). See dynamics.py."""
        first_hidden, n_registers, per_register = self._register_layout()
        power = np.real(state[:, first_hidden:] * np.conj(state[:, first_hidden:])).reshape(
            state.shape[0], n_registers, per_register).sum(axis=2)
        lit_power = np.maximum(power - self.lit_threshold, 0.0)
        return np.repeat(2.0 * self.lateral_strength * (lit_power.sum(axis=1, keepdims=True) - lit_power),
                         per_register, axis=1)

    def feedforward_inhibition(self, state):
        """The feedforward inhibition every hidden unit would receive at `state`: feedforward_gain * (the sum over
        registers of their key match with the sensory state, above feedforward_floor). The same for every hidden
        unit. Shape (copies, hidden units). See dynamics.py."""
        first_hidden, n_registers, per_register = self._register_layout()
        width = self.body.width
        keys = self.body.C[first_hidden:, :width]
        sensory_state = state[:, :width]
        match = np.abs(sensory_state @ keys.T) / (np.linalg.norm(keys, axis=1)[None, :]
                                                  * np.linalg.norm(sensory_state, axis=1, keepdims=True) + 1e-12)
        register_match = match.reshape(state.shape[0], n_registers, per_register).mean(axis=2)
        total = np.maximum(register_match - self.feedforward_floor, 0.0).sum(axis=1, keepdims=True)
        return np.repeat(self.feedforward_gain * total, n_registers * per_register, axis=1)

    # --- the name the frozen v15 test harnesses use for the state ---------------------------------------------
    @property
    def w(self):
        return self.state

    @w.setter
    def w(self, value):
        self.state = value

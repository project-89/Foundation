"""
THE BODY
========

This file describes the physical network the organism is made of: what its parts are, how they are wired at birth,
and the few rules every wiring change must obey. Nothing here learns or decides anything. Learning lives in
organism.py and filing.py. Motion in time (the physics of one step) lives in dynamics.py.


WHAT AN OSCILLATOR IS HERE
--------------------------

Every part of the body is an OSCILLATOR: something that swings back and forth, like a pendulum or a vibrating
string. We describe each oscillator by one complex number w:

    w = r * exp(i * theta)

    r      the AMPLITUDE: how strongly it is swinging (0 = silent)
    theta  the PHASE: where it is in its swing, an angle from -pi to pi

All oscillators swing at the same underlying frequency. We simulate them in a frame of reference that rotates along
with that frequency. In that frame an undisturbed oscillator has a fixed phase, and only DIFFERENCES between phases
can change. That is the point: information in this body is carried by phase relationships (which units swing in step,
which are half a cycle apart), never by any absolute phase. Absolute phase has no meaning, so every readout in this
package is built to ignore it ("global-phase invariant").


THE THREE LAYERS
----------------

The units are stored in one long list, always in this order:

    [ sensory layer | mouth layer | register 0 | register 1 | ... | register R-1 ]
      width units     width units   2 units      2 units            2 units

SENSORY LAYER ("P" in the design record). Where the world touches the organism. A cue is a pattern of phases, one
    per sensory unit; showing the organism a cue means pushing hard on these units so their phases follow the cue
    (the "clamp"). Left to themselves, sensory units swing at amplitude 1; under a cue's clamp they swing harder
    (amplitude about 2); the quiet gap between items (organism.py) damps them toward 0. Only their phases carry
    information.

MOUTH LAYER ("L"). Where the organism answers. After it has thought about a cue, we read the pattern of phases on
    the mouth and ask which of the world's possible actions it looks most like (read_mouth below). Mouth units swing
    at amplitude about 1 at all times, a little more while a lit register pushes its answer onto them (about 1.2 at
    a read); nothing in this package quiets them.

REGISTERS ("H", the hidden units). Where memories live. A register is a memory slot: a pair of hidden oscillators.
    Unlike the sensory and mouth units, a hidden unit left to itself is BISTABLE: it rests either quiet (amplitude 0)
    or lit (amplitude 0.85), and only a push past a threshold switches it on. A register whose units are lit is
    "lit", meaning: this memory is active right now.
    Under a cue, though, the picture changes. The cue pushes every register through its key, far harder than the
    threshold needs, so the threshold does not decide who lights. Inhibition between registers does (dynamics.py): in
    a trained organism the winning register runs at amplitude about 1.7 and the others are held down near 0.1
    (measured on the README example; the design record's words, 11.20: "filing is not a latch race").

`width` (16 or 64 in our experiments) is the number of units in the sensory layer and, equally, in the mouth. More
width means each cue and each answer is spelled out over more oscillators, so two different cues look less alike by
accident: width is signal fidelity. `registers` is the number of memory slots.


WHERE MEMORIES ARE KEPT: THE COUPLINGS
--------------------------------------

Oscillators influence each other through COUPLINGS. The coupling C[k, j] is a complex number: its size says how
strongly unit j pushes unit k, and its angle says at what phase offset (C[k, j] = 0.5 * exp(i * pi/2) means: push k
to lead j by a quarter cycle, with strength 0.5). All couplings together form the matrix C.

C is the long-term memory. When the organism learns, it is C that changes. Two blocks of C matter most:

    THE KEY of register m:    the couplings sensory -> register m. They decide how strongly a given cue pattern
                              drives register m. A register "recognizes" a cue when its key lines up with the cue's
                              phases.
    THE ANSWER of register m: the couplings register m -> mouth. When register m is lit, these push the mouth into a
                              particular phase pattern: the register's stored answer.

So one memory, "this cue means that action", is a register whose key matches the cue and whose answer couplings
spell out the action.


THE RULES EVERY COUPLING MATRIX OBEYS
-------------------------------------

1. HERMITIAN SYMMETRY: C[j, k] = conj(C[k, j]). If j pushes k at some strength and phase offset, k pushes j back at
   the same strength and the opposite offset. With this symmetry the whole network always rolls downhill on one
   energy landscape (like a ball in a bowl, jostled by noise). The learning rule in organism.py (equilibrium
   propagation) is only exact for networks like that, so every change to C is followed by re-imposing the symmetry.

2. ALLOWED BONDS (the mask). Only some pairs of units may be coupled at all:
       sensory <-> registers    allowed (the keys)
       mouth   <-> registers    allowed (the answers)
       inside one register      allowed (its two units may couple to each other)
       sensory <-> mouth        FORBIDDEN: a cue can never push the mouth directly; every answer must pass through
                                a memory register
       register <-> register    FORBIDDEN: memory slots do not talk to each other directly
       sensory <-> sensory,
       mouth <-> mouth          zero (no learning rule ever writes them)
   Self-couplings C[k, k] are always zero.

3. A CAP: no coupling may exceed ENTRY_CAP in size. It keeps the dynamics bounded no matter what learning does.

enforce_coupling_rules() re-imposes all three after a change.


BIRTH
-----

At birth only the keys are nonzero: random, small (spread INIT_PH). Every answer coupling starts at exactly zero.
The random keys break the symmetry between registers (for any cue, some registers happen to respond a little more
than others, so a first competition has a winner), and the zero answers mean a register says nothing at all until it
has learned something.
"""

from __future__ import annotations

import math
from dataclasses import dataclass

import numpy as np

# ---------------------------------------------------------------------------------------------------------------------
# THE BODY'S CONSTANTS
#
# Each unit's motion has a "drift" (how it moves on its own, before any coupling or noise):
#
#     drift(w) = (excitability + cubic * |w|^2 - quintic * |w|^4) * w
#
# Writing r = |w|, the amplitude grows when the bracket is positive and shrinks when it is negative.
#
# Sensory and mouth units: excitability 1, cubic -1, quintic 0. The bracket is 1 - r^2: positive below r = 1 and
#     negative above it, so left to themselves they settle at amplitude 1. They are "always on" in the sense that
#     they have no quiet state of their own: they keep swinging, and what carries information is their phase. (A
#     cue's clamp pushes sensory units to amplitude about 2: (1 - r^2) r + CLAMP = 0 at r = 2. The quiet gap between
#     items lowers their excitability below zero for a moment, which damps them.)
#
# Hidden (register) units: excitability -0.2, cubic +1, quintic 1. The bracket is -0.2 + r^2 - r^4. It is zero at
#     r = 0, at r = 0.526 and at r = 0.851 (the roots of r^4 - r^2 + 0.2 = 0). Between 0 and 0.526 the bracket is
#     negative, so the amplitude falls back to 0: QUIET is stable. Between 0.526 and 0.851 it is positive, so the
#     amplitude climbs to 0.851: LIT is stable. A hidden unit is a switch with a threshold at amplitude 0.526. It stays
#     quiet until its inputs push it past the threshold, then it stays lit until something pulls it back below.
#     These are the resting states of a unit WITHOUT input. Driven by a cue a lit unit swings harder (about 1.7 for a
#     winning register), and inhibition, not the threshold, is what keeps the losers quiet (see REGISTERS above).
#     (The design record calls these coefficients "quartic" and "sextic", the powers they have in the energy rather
#     than in the drift.)
# ---------------------------------------------------------------------------------------------------------------------
UNITS_PER_REGISTER = 2      # two hidden oscillators per memory slot (the W1 body of the design record: 16 registers)
EXCITABILITY_IO = 1.0       # sensory and mouth units: always on (see above)
EXCITABILITY_HIDDEN = -0.2  # hidden units: quiet unless pushed past the threshold
CUBIC_HIDDEN = 1.0          # hidden units' cubic coefficient (together with QUINTIC_HIDDEN: bistable)
QUINTIC_HIDDEN = 1.0        # hidden units' saturation: keeps a lit unit from growing without bound
INIT_PH = 0.3               # spread of the random keys at birth (the name is the design record's: P <-> H)
DT = 0.01                   # one simulation step, in the model's time units
TEMP = 0.05                 # temperature: every step adds random noise to every unit, with standard deviation
#                             sqrt(2 * TEMP * DT) in each of its real and imaginary parts.
#                             Noise is not a nuisance here. It is part of the physics: it lets competitions break
#                             ties, and it is what makes the learning rule's statistics well defined.
CLAMP = 6.0                 # how hard a cue pushes the sensory units toward its phases (6 times a coupling of 1)
ENTRY_CAP = 6.0             # rule 3 above: the largest any single coupling may be
AMP_MAX = 6.0               # a numerical safety rail: any amplitude above 6 is clipped. Normal operation stays well
#                             below it (clamped sensory units about 2, a winning register about 1.7, the mouth about 1.2).


@dataclass
class Body:
    """The grown body: its size, its couplings, which bonds are allowed, and its random number generator.

    width          units in the sensory layer, and equally in the mouth layer
    registers      number of memory slots (each UNITS_PER_REGISTER hidden units)
    C              the coupling matrix: the long-term memory (see the top of this file). Complex, n_units x n_units.
    allowed_bonds  True where a coupling may be nonzero (rule 2 above). Same shape as C.
    rng            the body's own random number generator. It drives the thermal noise of every step that is not
                   given a generator of its own (learning presentations use it; evaluations pass their own).
    key_weight     None, unless the keys learn by the physical Hebbian trace (organism.py, tuning="hebbian"; keys.py,
                   THE HEBBIAN TRACE). Then one number per hidden unit: the size of the trace its key couplings have
                   accumulated, of which the key is the direction. Shape (hidden units,).
    """
    width: int
    registers: int
    C: np.ndarray
    allowed_bonds: np.ndarray
    rng: np.random.Generator
    key_weight: np.ndarray | None = None

    # --- the layout of the unit list: [ sensory | mouth | register 0 | register 1 | ... ] -----------------------
    @property
    def n_units(self) -> int:
        """Total number of oscillators."""
        return 2 * self.width + UNITS_PER_REGISTER * self.registers

    @property
    def N(self) -> int:
        """The same as n_units. (The frozen v15 test harnesses read `.N`.)"""
        return self.n_units

    @property
    def sensory(self) -> slice:
        """Positions of the sensory units in the unit list."""
        return slice(0, self.width)

    @property
    def mouth(self) -> slice:
        """Positions of the mouth units in the unit list."""
        return slice(self.width, 2 * self.width)

    @property
    def first_hidden(self) -> int:
        """Position of the first hidden unit (register 0's first unit). Every unit from here on is hidden."""
        return 2 * self.width

    def register_units(self, m: int) -> np.ndarray:
        """Positions of register m's hidden units."""
        start = self.first_hidden + m * UNITS_PER_REGISTER
        return np.arange(start, start + UNITS_PER_REGISTER)

    # --- growing a body ---------------------------------------------------------------------------------------
    @staticmethod
    def grow(width: int, registers: int, structure_seed, noise_seed) -> "Body":
        """Grow a newborn body.

        structure_seed decides the random keys. noise_seed starts the generator that will drive the body's thermal
        noise for the rest of its life. Two bodies grown from the same seeds are identical, down to the last bit.

        (This reproduces exactly how the v15 code built its W1 body, including the ORDER of its random draws, so
        that a body grown here is bit-for-bit the body v15 grew from the same seeds.)
        """
        rng = np.random.default_rng(structure_seed)
        first_hidden = 2 * width
        n_units = first_hidden + UNITS_PER_REGISTER * registers
        sensory, mouth, hidden = slice(0, width), slice(width, first_hidden), slice(first_hidden, n_units)

        # Which bonds are allowed (rule 2 at the top of this file). Start from "every pair except self-bonds",
        # then forbid hidden bonds between different registers, and forbid sensory <-> mouth.
        allowed = np.ones((n_units, n_units), dtype=bool)
        np.fill_diagonal(allowed, False)
        register_of_hidden_unit = np.arange(UNITS_PER_REGISTER * registers) // UNITS_PER_REGISTER
        allowed[hidden, hidden] &= register_of_hidden_unit[:, None] == register_of_hidden_unit[None, :]
        allowed[sensory, mouth] = False
        allowed[mouth, sensory] = False

        # A random Hermitian matrix with entries of typical size 1: random complex numbers above the diagonal,
        # mirrored (conjugated) below it, so rule 1 holds from the start.
        real_part = rng.standard_normal((n_units, n_units))
        imaginary_part = rng.standard_normal((n_units, n_units))
        U = (real_part + 1j * imaginary_part) / math.sqrt(2.0)
        U = np.triu(U, 1)
        U = U + np.conj(U.T)

        # Keep only the keys (sensory <-> hidden), scaled down to spread INIT_PH. The answers (mouth <-> hidden) and
        # the bonds inside each register are allowed but start at exactly zero.
        scale = np.zeros((n_units, n_units))
        touches_hidden = np.zeros((n_units, n_units), dtype=bool)
        touches_hidden[hidden, :] = True
        touches_hidden[:, hidden] = True
        scale[sensory, hidden] = INIT_PH
        scale[hidden, sensory] = INIT_PH
        C = np.where(allowed & touches_hidden, scale * U, 0.0).astype(np.complex128)

        return Body(width=width, registers=registers, C=C, allowed_bonds=allowed,
                    rng=np.random.default_rng(noise_seed))

    def drift_coefficients(self):
        """Every unit's (excitability, cubic, quintic) drift coefficients, as three arrays (see the constants above):
        sensory and mouth units always on, hidden units bistable."""
        n, first_hidden = self.n_units, self.first_hidden
        excitability = np.full(n, EXCITABILITY_IO)
        cubic = np.full(n, -1.0)
        quintic = np.zeros(n)
        excitability[first_hidden:] = EXCITABILITY_HIDDEN
        cubic[first_hidden:] = CUBIC_HIDDEN
        quintic[first_hidden:] = QUINTIC_HIDDEN
        return excitability, cubic, quintic


# =====================================================================================================================
# Helpers used throughout the package
# =====================================================================================================================
def random_start_state(rng, n_copies, n_units):
    """A random starting state: every unit gets a random complex number of typical size 0.5. The organism is born
    in a state like this and never reset afterwards. (n_copies is always 1 in this package; the state array keeps a
    leading axis of that length because the dynamics can run several copies side by side.)"""
    return 0.5 * (rng.standard_normal((n_copies, n_units)) + 1j * rng.standard_normal((n_copies, n_units)))


def enforce_coupling_rules(C, allowed_bonds, cap=ENTRY_CAP):
    """Return a copy of C that obeys the three rules at the top of this file: forbidden bonds zeroed, Hermitian
    symmetry (C becomes the average of itself and its mirror image), no entry larger than `cap` (oversized entries
    are shrunk to the cap, keeping their phase), and zero self-couplings."""
    C = np.where(allowed_bonds, C, 0.0)
    C = 0.5 * (C + np.conj(C.T))
    size = np.abs(C)
    too_big = size > cap
    if np.any(too_big):
        C = np.where(too_big, C * (cap / np.maximum(size, 1e-300)), C)
    np.fill_diagonal(C, 0.0)
    return C


def enforce_coupling_rules_on(C, units, allowed_bonds, cap=ENTRY_CAP):
    """The same rules, applied IN PLACE to only the rows and columns of `units`.

    Learning changes one register at a time, so only that register's rows and columns of C are new. Re-checking only
    them is much faster on a large body, and gives the same matrix as enforce_coupling_rules() on the whole of C, with
    one tiny exception: an entry elsewhere that was capped before is not re-capped (a difference in the last bit at
    most). The v15 code did exactly this, and we keep it so results stay bit-for-bit equal."""
    units = np.asarray(units)
    rows = np.where(allowed_bonds[units, :], C[units, :], 0.0)
    columns = np.where(allowed_bonds[:, units], C[:, units], 0.0)
    new = 0.5 * (rows + np.conj(columns.T))
    size = np.abs(new)
    too_big = size > cap
    if np.any(too_big):
        new = np.where(too_big, new * (cap / np.maximum(size, 1e-300)), new)
    C[units, :] = new
    C[:, units] = np.conj(new.T)
    C[units, units] = 0.0


def read_mouth(mouth_state, action_codes):
    """READ THE MOUTH: which action does the mouth's phase pattern look most like?

    mouth_state: the mouth units' complex states, shape (copies, width). action_codes: one phase pattern per action
    the world allows, shape (actions, width). For each action we compute

        score = | mean over mouth units of exp(i * (mouth phase - action phase)) |

    which is 1 when the mouth matches the action pattern exactly, AND ALSO when it matches it shifted by any constant
    phase: the absolute value throws away a common rotation (the global-phase invariance described at the top of this
    file). Patterns unrelated to the action score near 1/sqrt(width). Returns the best-scoring action index for each
    copy. Only phases are compared; the mouth units' amplitudes are ignored."""
    phases = np.angle(mouth_state)
    scores = np.abs(np.mean(np.exp(1j * (phases[:, None, :] - action_codes[None, :, :])), axis=2))
    return np.argmax(scores, axis=1)


def pair_correlations(samples, units):
    """M[k, j] = the average over time of w_k * conj(w_j), for the chosen units only, from a recorded stretch of the
    trajectory (samples: shape (time, copies, n_units)). It measures how strongly, and at what phase offset, two
    units swung together. The diagonal is set to zero (a unit's correlation with itself is not used). This is the
    quantity the learning rule (equilibrium propagation, organism.py) compares between two runs."""
    w = samples.reshape(-1, samples.shape[-1])[:, units]
    M = (w.T @ np.conj(w)) / w.shape[0]
    np.fill_diagonal(M, 0.0)
    return M

"""
THE DYNAMICS: how the body moves in time
========================================

This file advances the body's state through time, one small step (DT) after another. It is the only place where the
physics happens. Everything the organism does (recognize a cue, compete, answer, learn) comes down to running these
steps with different inputs switched on and off.

The body itself (its units, its couplings C, the constants) is described in body.py. Read that first.


THE EQUATION OF MOTION
----------------------

Every unit k has a complex state w_k (amplitude and phase; body.py explains). In each step, every unit feels a
"push": the rate at which its state wants to change:

    push_k =  (excitability_k + cubic_k * |w_k|^2 - quintic_k * |w_k|^4) * w_k      its own drift (body.py)
            + sum over j of C[k, j] * w_j                                         what the other units do to it
            + drive_k                                                             what comes from outside

and the step is

    sensory and mouth units:   w_k  <-  w_k + DT * push_k
    hidden units:              w_k  <-  (w_k + DT * push_k) * exp(-DT * inhibition_k)
    then every unit:           w_k  <-  w_k + noise   (a fresh random complex number: standard deviation
                                                       sqrt(2 * TEMP * DT) in each of its real and imaginary parts;
                                                       the mouth's is scaled by sqrt(substrate.mouth_temperature_scale),
                                                       1 except in a heated recall: organism.py, explore_heat)
    (and, only when substrate.mouth_coupling is set, the mouth units also feel sum_j M_kj w_j from a transient
     Hermitian coupling M among themselves: organism.py, mouth_avoid)
    and the safety rail:       any |w_k| above AMP_MAX is shrunk back to AMP_MAX

This is the standard way to simulate a noisy physical system (the Euler-Maruyama method). Because the couplings C are
Hermitian (body.py, rule 1), the drift and the couplings together roll the state downhill on an energy landscape while
thermal noise jostles it: left alone with a fixed input, the body settles into a fluctuating equilibrium. The learning
rule depends on that. One caveat: the inhibition below is NOT part of that energy when it changes with the state (the
design record says so outright: lit-only inhibition is not a gradient term). That is why the learning rule holds it
fixed while it measures (A FROZEN INHIBITION FIELD, below).


THE RATE STEP (opt-in: substrate.drift_step = "rate"; 11.145; "euler" = the step above). The hidden units' own drift
g(|w|^2) w, g = excitability + cubic |w|^2 - quintic |w|^4, is applied as a factor, w <- w exp(DT g) (g at the step's
start), with the couplings and the drive added as before and the inhibition's exact shrinking after. The explicit
form w + DT g w overshoots once DT |g| > 2: for a hidden unit (cubic 1, quintic 1) above |w| = 3.83 at DT = 0.01, each
step then flips the unit's phase and grows it, and the rail (AMP_MAX 6) holds it there for good: a numerical trap the
continuous dynamics do not have (11.144: one register held at the rail won every race for the rest of a run). The
factor never changes sign, so a unit pushed that high falls back. At ordinary amplitudes (|DT g| below about 0.01)
the two steps differ by about (DT g)^2 / 2 per step.


THE TWO KINDS OF DRIVE FROM OUTSIDE
-----------------------------------

THE CUE CLAMP (on the sensory units). To show the organism a cue, every sensory unit that carries the cue is pushed
    toward the cue's phase:  drive_k = CLAMP * exp(i * cue_phase_k).  A strength of 6 is strong enough that the sensory
    phases follow the cue closely whatever the rest of the body is doing. The cue's MASK says which sensory units carry
    the cue; units outside it get no drive (a noisy world may leave some sites blank).

THE NUDGE (on the mouth units, during learning only). The learning rule needs the mouth pushed gently toward (or
    away from) the correct answer:  drive_k = (nudge / width) * exp(i * target_phase_k).  See organism.py.


THE TWO KINDS OF INHIBITION (hidden units only)
-----------------------------------------------

Inhibition makes a hidden unit's state shrink: each step it is multiplied by exp(-DT * inhibition), a number a little
below 1. Its job is to make registers COMPETE, so that one memory wins and answers instead of all of them speaking at
once.

LATERAL INHIBITION, "lit-only" (always on). Every register that is lit inhibits every OTHER register. A register's
    power A is the sum of |w|^2 over its two units. Register m's units receive

        inhibition = 2 * LATERAL_STRENGTH * (sum over registers m' other than m of  max(A_m' - LIT_THRESHOLD, 0))

    LIT_THRESHOLD is the power a register has when both its units sit exactly at the switching threshold (amplitude
    0.526, body.py). So only registers that are actually lit count. Why only lit ones: an earlier version let every
    register's activity count. On a large body the many quiet registers' small, noisy activity added up to enough
    inhibition to silence everyone, the right register included. Counting only lit registers makes the competition
    work the same way at 16 registers or 448 (design record 11.51).

FEEDFORWARD INHIBITION (only with selection="physical"). Every hidden unit receives

        inhibition += FEEDFORWARD_GAIN * (sum over registers m of  max(match_m - FEEDFORWARD_FLOOR, 0))

    where match_m is how well register m's key matches what the sensory units are doing right now (a number from 0 to
    1: the key match of keys.py, but computed here from the live sensory state, amplitudes included, rather than from
    the cue's pattern). This inhibition is driven by the INPUT, not by who is lit: the more registers a cue
    excites, the more everyone is held back, so only a register that matches the cue far better than the crowd can
    light. It lets the physics itself pick out the right memory among many, a job the "screen" otherwise does by
    computer (organism.py). The window of gains in which exactly the matching register gets through is proven in
    FeedforwardScreen.lean (design record 11.58).

WHY "exp(-DT * inhibition)" AND NOT JUST "- DT * inhibition * w": inhibition is pure shrinking, and shrinking over a
    step of length DT has the exact solution "multiply by exp(-DT * inhibition)". The simpler Euler form multiplies by
    (1 - DT * inhibition) instead, which turns negative, flipping the unit's state, whenever DT * inhibition > 1. With
    many lit registers that happened. The exact form never overshoots (design record 11.51).

A FROZEN INHIBITION FIELD. While the learning rule runs its two measurement windows (organism.py), the inhibition must
    not change with the state: the rule needs the body to be a fixed energy landscape during those windows, and
    state-dependent inhibition would make the landscape shift under it. So in those windows the inhibition each
    hidden unit receives is held fixed at its value from the start of the windows (design record 11.15).
    Note on the code: the step loop below replaces only the LATERAL inhibition by the frozen field; it would still add
    the feedforward term on top. So the organism, before freezing, folds the feedforward inhibition into the frozen
    field and sets the feedforward gain to 0 for those windows (organism.py, _equilibrium_propagation).


ACTIVE REGISTERS
----------------

The substrate can be told to simulate only some registers (substrate.active_registers). Then the sensory units, the
mouth units and those registers are simulated, and every other register is SILENT for the run: it is left out of the
computation entirely (it pushes nothing, receives nothing, adds nothing to the live inhibition, gets no noise), and
at the end of the run its state is SET TO ZERO.

With selection="screen", this is how the screen works: only the few registers the screen picked take part in a
competition. Note what that means: a register outside the race is not quieted by any physics; it is switched off
by bookkeeping, and zeroing it is the main way the screen clears the body between items. It is also why the cost of
the step loop does not grow with the number of registers (the filing bookkeeping does grow): a 1,024-oscillator
organism took 16 ms per learning presentation (design record 11.52).

One more consequence: a frozen inhibition field (above) is computed from the full state, so a register that was lit
when the field was frozen still counts in it, even if it is silent while the field is in use.


THE HEBBIAN TRACE (only while substrate.plasticity > 0; keys.py explains the law and why)
-----------------------------------------------------------------------------------------

With plasticity switched on, the keys move during the run. After each step, every hidden unit k of a LIT register
(power above LIT_THRESHOLD, the same test lateral inhibition uses) adds to the trace on each of its key couplings what
its two ends are doing together right now:

    trace_kj  <-  trace_kj + DT * plasticity * w_k * conj(w_j)          (j: every sensory unit)

and its key becomes the trace's direction at the standard key length:  key_k = KEY_LENGTH * trace_k / |trace_k|. The
trace itself is stored as the key (its direction) and body.key_weight[k] (its size). The mirror coupling, sensory unit
j <- hidden unit k, is the conjugate (Hermitian symmetry), scaled by the encoding feedback gate while that is on.
Units of registers that are not lit learn nothing. (The test is per register, not per unit, so that a register's two
key rows learn together and stay proportional, as they do under the computed rule: EPWriteGrowth.crm_keeps_proportional.) One copy only (one body, one set of couplings), and never
in a decoupled gap (there the keys are switched off).

At the end of the run the changed keys are written back into C.


SPEED
-----

The step loop below is compiled to machine code by numba, which is why it is written as plain loops over numbers
instead of matrix operations. Random noise is drawn in advance, CHUNK steps at a time, from the generator given. The
order of the draws is exactly the order the v15 code used, so that results are bit-for-bit v15's.

ACTIVE-SET RUNS (opt-in: substrate.sparse, or ORGANISM_SPARSE=1; off by default; NOT bit-identical; 2026-10-28)
---------------------------------------------------------------------------------------------------------------
In a presentation only a few registers are lit, yet every register is simulated every step, so the cost grows with
the number of registers. An active-set run simulates every register only until a competition is decided, and then
only an ACTIVE SET of registers:
  - runs without a cue, or with the senses decoupled (the gaps), simulate every register, as the plain run does: they
    are short, and they reset the registers' states the way the plain path does;
  - a run with a cue simulates every register, substrate.sparse_segment steps at a time, for as long as no register
    is lit; from the first moment one is lit (at once, in recalls and learning runs, which begin with the winner
    lit), it simulates only the active set for the rest of the run:
        every register with power above sparse_power x LIT_THRESHOLD,
        the sparse_top registers with the most power,
        every register whose key matches the present sensory state at least sparse_match (the key match the
          feedforward inhibition uses; its floor is 0.2, so registers outside the set add (almost) no feedforward
          inhibition), unless quenched (excitability offset <= SPARSE_QUENCHED),
        with sparse_answered, every register with an answer (nonzero couplings to the mouth),
        the registers in substrate.sparse_keep, if given.
Registers outside the set are QUIET. They are not simulated, cannot light (if one would have won, the run differs: a
MISSED WINNER), add no feedforward inhibition (registers below the match floor add none anyway) and do not push the
mouth (a quiet register with an answer would leak a little onto it; sparse_answered keeps such registers simulated);
their bells see a closed channel (g = 0), which is what an unlit slot sees anyway. Their push on the senses is kept,
as a MEAN FIELD (_quiet_field; sparse_mean_field, on by default): it is many small pushes that add up, and the senses
a cue leaves blank take their phases from it. Each quiet unit is taken to sit at the fixed point of its own linear
step under its key's drive, the senses feel the sum of those units' pushes (a fixed width x width matrix per piece),
and at the end of the piece the quiet units are set to those fixed points (otherwise they keep their state: they are
not zeroed). The noise of every unit is still drawn (and the quiet units' draws discarded), so the generators'
streams are the same as in the plain path: an active-set run differs from the plain run only by these
approximations.
With substrate.sparse_noise = "reduced" the run also draws less: only the simulated units' noise, no bank noise while
the bank is held (the learning rule's measurement runs), and the bells of quiet slots are advanced in closed form, once
per piece (z <- a^n z + noise of the summed variance, a = 1 - dt rate: exact in distribution, since they see g = 0).
And the gaps (decoupled runs) simulate only the registers with power: every other register is on its own there, and is
redrawn at the gap's end from a lone unit's stationary distribution (_thermalize).
The generators' streams then differ from the plain path's: such a run can only agree with it statistically.
THE ACTIVE-SET CHECK (opt-in: substrate.sparse_recheck = N > 0; 11.145; 0 = as above). Once a register is lit, the
run goes on in pieces of N steps instead of one, the active set chosen afresh at the start of each (so a register
whose key comes to match the clamped senses joins), and the quiet approximation is checked: a quiet register with a
unit whose linear fixed point, or whose state, leaves the small-amplitude range (|h|^2 or |w|^2 > QUIET_SMALL) is
simulated too, and at the end of a piece a unit whose fixed point leaves that range keeps its state instead of being
set there. Why (11.144): without it, a register outside the set came to match the senses at 0.90 during a 600-step
run, was set at |h| = 5.16 (the physical lit amplitude is about 1), and the explicit step then held it at the rail.
THE QUIET FIELD, CACHED (opt-in: substrate.sparse_gram with sparse_recheck > 0; 11.196). The check as built cost more
than it saved (11.145: 1.06 of the exact path's time): each piece computed the quiet field three times, two of them
thrown away, at O(quiet units x width^2) each. Measured on trained FCXP0 organisms (11.196), the joins were not the cost
(0.6 registers a piece). The cached check (_run_sparse_cached) computes, once per run, the keys' gain-weighted Gram
matrix, and once per piece the quiet units' fixed points (_fixed_points: one evaluation serves the piece's end and the
next piece's check) and the mean field E from the Gram matrix (_cached_mean_field). The quiet units' fixed points hear
the mouth; their push back on the mouth (_quiet_mouth_push; 12-16% of the mouth's coupling push in those organisms,
applied as a push per piece) is OFF by default: 11.196 (b) found it costs the fast path about 0.24 at 32 back (seed 741:
0.60 with it, 0.84 without, exact 0.90); substrate.sparse_mouth_push = True restores it. With
sparse_recheck_max the pieces double while no register joins (PIECES THAT LENGTHEN). Measured on 36 and 35 dumped calls
(32 back, 128 registers; 64 back, 256 registers): 0.30 and 0.26 of the exact path's time per step (no noise thread);
end to end, training presentations at 66 and 86 ms against 184 and 263 ms (exact with its noise thread).

The loop's sums are organized for speed without changing a bit of their arithmetic (_steps, HOW THE SUMS ARE
ORGANIZED; 2026-10-27: about 2.2 times faster per learning trial of the F2 context world, the same results bit for
bit). Two switches, both off by default: KERNEL = "fast" (a reassociating build of the same loop, NOT bit-identical)
and NOISE_THREAD (the same noise, drawn ahead on a helper thread: bit-identical, uses a second core).
"""

from __future__ import annotations

import math
import os
import types
from collections import deque
from concurrent.futures import ThreadPoolExecutor

import numpy as np
from numba import njit

from .body import AMP_MAX, CLAMP, DT, EXCITABILITY_HIDDEN, TEMP

CHUNK = 512          # steps of noise drawn at once: bounds the memory used, without changing the order of the draws

# Which step loop runs (SPEED above). "exact", the default: bit for bit the reference results. "fast": the same step
# loop compiled with floating-point reassociation and fused multiply-adds allowed (numba fastmath, without the
# no-NaN / no-infinity assumptions). It solves the same equations with the same noise draws but rounds differently, so
# its results are NOT bit for bit the reference results. Measured 2026-10-27 (F2 context world, K = 2 and 8, seeds
# 105-106, 96 training pairs each): the state difference stayed between 1e-16 and 1e-12, and every action, reward and
# routed register matched; a near tie could still flip an outcome. Its gain over "exact" was small: 5-10% of the step
# loop's time. A substrate's own `kernel` attribute, when set, overrides this.
KERNEL = os.environ.get("ORGANISM_KERNEL", "exact")
FAST_MATH = {"contract", "reassoc", "nsz", "arcp"}

# Draw each run's noise on a helper thread, NOISE_THREAD_CHUNK steps at a time, while the step loop runs. The draws
# are the same numbers in the same order (a generator's stream does not depend on how it is cut into chunks), so the
# results and the generators' final states are exactly the same; it only uses a second core. Off by default.
NOISE_THREAD = os.environ.get("ORGANISM_NOISE_THREAD", "0") == "1"
NOISE_THREAD_CHUNK = 64

# THE NOISE'S PRECISION (opt-in, ORGANISM_NOISE=float32; NOT bit-identical; DESIGN 11.194): each run's Gaussian noise
# drawn as 32-bit floats from the same generators (a different stream of values, the same law to float precision):
# half the memory traffic and a faster draw. Measured (11.194): only about 8% faster wall time on 8 trials at 32
# back (5.5 against 6.8 ns per sample): not adopted. The profile: drawing noise is 35% of a presentation's time.
NOISE_F32 = os.environ.get("ORGANISM_NOISE", "exact") == "float32"

# Active-set runs (ACTIVE-SET RUNS above): the defaults for substrates whose `sparse` / `sparse_noise` are None. Off by
# default; ORGANISM_SPARSE=1 (or "aligned") switches them on, ORGANISM_SPARSE=reduced on with sparse_noise "reduced".
SPARSE = os.environ.get("ORGANISM_SPARSE", "0") in ("1", "aligned", "reduced")
SPARSE_NOISE = "reduced" if os.environ.get("ORGANISM_SPARSE", "0") == "reduced" else "aligned"
QUIET_RELAX = 0.05         # the quiet registers' mean field counts only units that settle within about 20 steps
QUIET_SMALL = 0.05         # THE ACTIVE-SET CHECK (substrate.sparse_recheck > 0; 11.145): a quiet unit's linear fixed point
#                            h is trusted only while |h|^2 <= this (the cubic term then under a quarter of the linear
#                            one); a register with a unit above it is simulated instead
SPARSE_QUENCHED = -4.0     # an excitability offset at or below this (a rejected or branch-quenched register) cannot
#                            light: the key-match rule does not add such a register to the active set

# STRIKE DEPRESSION (organism.py, strike_depression; 11.142; off unless substrate.bank_resource is set). The step loop's
# default for the slots' resources when the caller passes none (callers from before 11.142 pass none: unchanged).
_NO_RESOURCE = np.ones(1)
# OPEN BANDS (organism.py, write_gate "bells"; 11.155): the step loop's default when no bell is exempt from the resource
_NO_OPEN = np.zeros(1)
# ROTATION (organism.py, bell_omega; 11.162): the step loop's default when the bells do not rotate
_NO_ROT = np.ones(1, dtype=np.complex128)

# BELL TARGET LAW (Part B mute-home readout fix; E1/E2/E3): passed as a REQUIRED positional integer
# into both _steps and _steps_fast (no default value, no module global inside njit).
BANK_TARGET_MONOPOLE = 0
BANK_TARGET_UNIT0 = 1
BANK_TARGET_POWER = 2
BANK_TARGETS = {
    "monopole": BANK_TARGET_MONOPOLE,
    "unit0_phasor": BANK_TARGET_UNIT0,
    "power_ceiling": BANK_TARGET_POWER,
}
BANK_TARGET_NAMES = {v: k for k, v in BANK_TARGETS.items()}


def resolve_bank_target(name: str) -> int:
    """Validate and resolve a bell slot_target law name to its required kernel integer code."""
    if not isinstance(name, str) or name not in BANK_TARGETS:
        raise ValueError(f"bank_target must be one of {tuple(BANK_TARGETS)}, not {name!r}")
    return BANK_TARGETS[name]


def substrate_bank_target(substrate, *, allow_legacy_default: bool = False) -> int:
    """Read and validate substrate.bank_target (E2/E5). Rejects pickles missing explicit bank_target
    unless allow_legacy_default=True (or substrate._allow_legacy_bank_target=True for legacy loads)."""
    if "bank_target" not in getattr(substrate, "__dict__", {}):
        if allow_legacy_default or getattr(substrate, "_allow_legacy_bank_target", False):
            return BANK_TARGET_MONOPOLE
        raise AttributeError(
            "Substrate is missing explicit 'bank_target' attribute (E5); "
            "pass allow_legacy_default=True only when loading pre-Part-B archived pickles"
        )
    return resolve_bank_target(substrate.__dict__["bank_target"])


def compute_slot_target(w0: complex, w1: complex, bank_scale: float, bank_target_code: int) -> complex:
    """Pure 2-unit-per-register reference implementation of the three bell slot_target laws (for unit tests).
    Matches `_steps` when per_register == 2 (note: `_steps` sums all `per_register` units for monopole)."""
    if bank_target_code == BANK_TARGET_MONOPOLE:
        target = complex(w0) + complex(w1)
        return bank_scale * target / max(abs(target), 1e-300)
    if bank_target_code == BANK_TARGET_UNIT0:
        w0c = complex(w0)
        return bank_scale * w0c / max(abs(w0c), 1e-300)
    if bank_target_code == BANK_TARGET_POWER:
        return complex(float(bank_scale), 0.0)
    raise ValueError(f"Unknown bank_target_code {bank_target_code!r}")


def env_bool(name: str, default: bool = False) -> bool:
    """Parse boolean environment flags strictly ('0'/'false'/'no'/'off'/'' -> False; '1'/'true'/'yes'/'on' -> True)."""
    raw = os.environ.get(name)
    if raw is None or raw.strip() == "":
        return default
    v = raw.strip().lower()
    if v in ("1", "true", "yes", "on"):
        return True
    if v in ("0", "false", "no", "off"):
        return False
    raise ValueError(f"Invalid boolean env var {name}={raw!r}")


def enforce_exact_kernel_if_required(substrate=None) -> None:
    """E7 hard-abort when PROBE_REQUIRE_EXACT_KERNEL or ORGANISM_REQUIRE_EXACT_KERNEL is enabled."""
    if not (env_bool("PROBE_REQUIRE_EXACT_KERNEL", False) or env_bool("ORGANISM_REQUIRE_EXACT_KERNEL", False)):
        return
    if KERNEL != "exact":
        raise RuntimeError(f"E7 exact-kernel lock violated: dynamics.KERNEL={KERNEL!r}")
    if SPARSE:
        raise RuntimeError(f"E7 exact-kernel lock violated: dynamics.SPARSE={SPARSE!r}")
    if NOISE_THREAD:
        raise RuntimeError(f"E7 exact-kernel lock violated: dynamics.NOISE_THREAD={NOISE_THREAD!r}")
    if substrate is not None:
        if substrate.kernel not in (None, "exact"):
            raise RuntimeError(f"E7 exact-kernel lock violated: substrate.kernel={substrate.kernel!r}")
        if substrate.sparse:
            raise RuntimeError(f"E7 exact-kernel lock violated: substrate.sparse={substrate.sparse!r}")


@njit(cache=True, nogil=True)
def _steps(state, sensory_from_hidden, mouth_from_hidden, hidden_from_sensory, hidden_from_mouth, within_register,
           excitability, cubic, quintic, drive, lateral_rate, lit_threshold, frozen_field, field_is_frozen, dt,
           noise, noise_size, amp_max, steps_before, record_every, records, n_recorded, feedforward_gain,
           feedforward_floor, key_row_norms, plasticity, key_length, key_weight, feedback_scale, tuned,
           use_sensory_from_hidden, use_mouth_from_hidden, use_hidden_from_sensory, use_hidden_from_mouth,
           mouth_from_mouth, use_mouth_from_mouth,
           bank_state, bank_in, bank_rate, bank_sd, bank_cap, bank_noise, use_bank, bank_reads_hidden,
           bank_channel, bank_reg, bank_scale, bank_heat, bank_hold, use_context, hidden_from_bank, context_read,
           context_trace, context_length, context_plastic, bank_mean,
           sensory_from_hidden_t, mouth_from_hidden_t, hidden_from_sensory_t, hidden_from_mouth_t, mouth_from_mouth_t,
           answer_columns, answer_rows, sensory_from_sensory_t, use_sensory_from_sensory, bank_target,
           bank_resource=_NO_RESOURCE, use_resource=False, resource_use=0.0, drift_rate=False,
           bank_open=_NO_OPEN, use_open=False, bank_rot=_NO_ROT, use_rot=False, bank_add=False):
    """Advance `state` in place by one step per row of `noise` (the equation of motion at the top of this file).
    drift_rate (THE RATE STEP, substrate.drift_step "rate"; 11.145): the hidden units' own drift is applied as a rate,
    w <- w exp(dt g) with g = excitability + cubic |w|^2 - quintic |w|^4 at the step's start, instead of w + dt g w.

    Only the simulated units are passed in, in the order [sensory | mouth | simulated hidden units], and the coupling
    matrix is passed in blocks:
        sensory_from_hidden[i, k]   how hidden unit k pushes sensory unit i   (C[sensory, hidden])
        mouth_from_hidden[i, k]     how hidden unit k pushes mouth unit i     (C[mouth, hidden]: the answers)
        hidden_from_sensory[k, j]   how sensory unit j pushes hidden unit k   (C[hidden, sensory]: the keys)
        hidden_from_mouth[k, j]     how mouth unit j pushes hidden unit k     (C[hidden, mouth])
        within_register[m, a, b]    how unit b of simulated register m pushes its unit a
    The sensory <-> sensory and mouth <-> mouth blocks of C are always zero (body.py) and are skipped. One exception
    lives outside C: mouth_from_mouth, a transient coupling among the mouth units (organism.py, mouth_avoid), used
    only when use_mouth_from_mouth is set.

    With use_bank, the slow bank (organism.py, THE SLOW BANK) advances each step too, driven by the sensory units:
        bank_q <- bank_q + dt (-bank_rate_q bank_q + sum_j bank_in[q, j] w_j) + bank_sd_q (noise), clipped at bank_cap.
    j runs over the sensory units, or (bank_reads_hidden) over the simulated hidden units. It pushes nothing back
    (until keys are given bank columns).
    With bank_channel > 0 (organism.py, bank_source "slots") each bank unit q is instead joined to ONE memory slot m
    (bank_reg[q], its position among the simulated registers; -1: not simulated) by a LIT-GATED CHANNEL:
        bank_q <- bank_q + dt (-bank_rate_q bank_q + g (bank_scale x phase(sum_u w_(m,u)) - bank_q)) + noise,
        g = bank_channel x max(A_m - lit_threshold, 0),   A_m = the slot's power (the lit test inhibition uses),
    and noise of variance bank_sd_q^2 + bank_heat x g (bank_heat = 2 T dt: fluctuation-dissipation for the channel's
    extra damping). Quiet slots (A_m below the threshold) do not reach the bank at all; while lit, the bell relaxes
    toward the slot's phase at the ceiling's amplitude (bank_scale), so a strike moves it a fixed fraction of the way
    there and no bell grows past the ceiling (Lean: SoftCeilingBank). No cap is needed (bank_cap is infinite).
    STRIKES THAT ADD (only with bank_add; organism.py bank_strike "add", 11.193): while lit the bell is driven without
    the pull toward the target, dz = (g x bank_scale x phase(sum_u w_(m,u)) - bank_rate_q z) dt, with only its own
    noise (no extra damping, so no fluctuation-dissipation term): strikes superpose instead of blending, and the strike's
    phase is the slot's (PhasorSuperposition, PhaseRead). Decay alone bounds the bell.
    STRIKE DEPRESSION (only with use_resource; organism.py, strike_depression, 11.142): each simulated slot m also has
    a resource x_m in (0, 1] (bank_resource, indexed like the slots), and its channel conducts g x_m instead of g. While
    the channel is open the resource is used up, x_m <- x_m exp(-dt resource_use (A_m - lit_threshold)) after the slot's
    gate is read, so a slot that strikes often strikes softer. It recovers toward 1 with time (run, in closed form over
    each run: not here). One copy only.
    OPEN BANDS (only with use_open and use_resource; organism.py, write_gate "bells", 11.155): a bell q with
    bank_open[q] > 0 hears its slot through the channel before the resource (g, not g x_m): the slot's resource gates
    only its other bells (the write gate's fast bell is the sensory echo of what just struck: always open).
    ROTATION (only with use_rot; organism.py, bell_omega, 11.162): after each step bell q turns by bank_rot[q] =
    e^{i omega_q dt} (an exact rotation: the bell is an underdamped oscillator, its phase a clock of the time since it
    was struck; the amplitude, which the reading uses, is untouched).
    With bank_hold the bank does not move this run (the learning rule's measurement runs, under a context: 11.97).
    With use_context (stage 2, 11.97) each simulated hidden unit k of slot m also hears the bells of every OTHER slot's
    row through its context columns: push_k += sum over q with bank_reg[q] != m of hidden_from_bank[k, q] context_read[q]
    bank_q. Never its own row (it would learn its own ringing and prime itself). context_read[q] reads each bell through
    its loss channel (its normalized trace: fast bells loud, slow bells soft; organism.py, CONTEXT_SCALE). The Hebbian
    trace (step 6) tunes these columns with the sensory key, each unit's context row kept at context_length, its size
    in context_trace, but only with context_plastic: a newborn memory's first tuning window (a memory is born into its
    context; after that its context is written only on rewarded trials, organism.py).

    Every `record_every` steps (counted from the start of the run, `steps_before` steps ago) the state is copied into
    `records`. Returns the number of records written so far.

    With plasticity > 0 (THE HEBBIAN TRACE above), lit hidden units' key rows (hidden_from_sensory) and their mirror
    columns (sensory_from_hidden, times feedback_scale) are changed in place after each step, key_weight holds the
    trace sizes, and tuned[k] is set for every hidden unit whose key changed.

    The four use_* flags say which coupling blocks are switched on in this run. A block switched off (scaled by 0:
    encoding mode, the encoding feedback gate, a decoupled gap) is all zeros, and its sums are skipped: adding zeros
    changes nothing, so the result is the same, only faster.

    HOW THE SUMS ARE ORGANIZED (speed, 2026-10-27; the arithmetic is unchanged, bit for bit). The four big coupling
    blocks are also passed TRANSPOSED, with real and imaginary parts split (the *_t arguments, built by run):
        sensory_from_hidden_t[0 or 1, k, i]   the real or imaginary part of sensory_from_hidden[i, k]
        mouth_from_hidden_t[0 or 1, c, i]     ... of mouth_from_hidden[i, answer_columns[c]]
        hidden_from_sensory_t[0 or 1, j, k]   ... of hidden_from_sensory[k, j]
        hidden_from_mouth_t[0 or 1, j, r]     ... of hidden_from_mouth[answer_rows[r], j]
        mouth_from_mouth_t[0 or 1, j, i]      ... of mouth_from_mouth[i, j]
    With use_sensory_from_sensory (active-set runs only: run, ACTIVE-SET RUNS) the sensory units also feel
    sum_j E[i, j] w_j, E the quiet registers' mean field (sensory_from_sensory_t[0 or 1, j, i]: E[i, j]'s parts).
    The two answer blocks keep only the hidden units whose answer couplings are not all zero (answer_columns: the
    columns of mouth_from_hidden, answer_rows: the rows of hidden_from_mouth). A register has no answer until it has
    learned one (body.py, BIRTH), and an exact zero coupling adds an exact zero to a sum, which never changes it (a
    sum started at +0 is never -0, and a sum of doubles never rounds to zero), so leaving those terms out gives the
    same sums.
    Each unit's coupling sum is still accumulated term by term in the same order, starting from 0, with the same
    complex products (re = a c - b d, im = a d + b c), so every sum is the same number as before. What changes is
    which loop is inside: the inner loop now runs over the RECEIVING units, whose sums are independent of each other,
    instead of along one unit's sum, where each addition had to wait for the previous one. (The plastic step keeps
    the transposed copies equal to the blocks it changes.) Three other savings that cannot change a result:
      - the feedforward match reuses each hidden unit's sensory sum (it is the same sum, computed the same way);
      - the bank channel's gate and target depend only on the slot, so they are computed once per slot per step,
        not once per bell;
      - the safety rail and the bell cap first compare |w|^2 (computed in floating point) with a bound safely below
        the rail; only when that test cannot rule a clip out is |w| computed exactly and compared as before (an
        infinite bell cap is never compared at all: nothing exceeds it)."""
    n_copies, n_units = state.shape
    n_sensory, n_mouth = sensory_from_hidden.shape[0], mouth_from_hidden.shape[0]
    first_hidden = n_sensory + n_mouth
    n_hidden = n_units - first_hidden
    n_registers = within_register.shape[0]
    per_register = within_register.shape[1] if n_registers > 0 else 1
    n_bank = bank_state.shape[1]
    trace = np.empty(n_sensory, dtype=np.complex128)      # one key row's trace, while it is updated
    ctx_trace = np.empty(n_bank, dtype=np.complex128)     # one context row's trace (stage 2)
    push = np.empty(n_units, dtype=np.complex128)
    power_above = np.empty(max(n_registers, 1))           # each register's power above the lit threshold
    inhibition = np.empty(max(n_hidden, 1))               # each hidden unit's inhibition this step
    sum_re = np.empty(max(n_hidden, n_sensory, 1))        # coupling sums being accumulated (real, imaginary parts)
    sum_im = np.empty(max(n_hidden, n_sensory, 1))
    key_re = np.empty(max(n_hidden, 1))                   # each hidden unit's sensory sum (its key's current)
    key_im = np.empty(max(n_hidden, 1))
    row_re = np.empty(max(answer_rows.shape[0], 1))       # the answer rows' sums, while the mouth's terms are added
    row_im = np.empty(max(answer_rows.shape[0], 1))
    slot_g = np.empty(max(n_registers, 1))                # the bank channel's conductance per slot, this step
    slot_g_open = np.empty(max(n_registers, 1))           # ... before the slot's resource (OPEN BANDS)
    slot_target = np.empty(max(n_registers, 1), dtype=np.complex128)   # and its target
    feedforward = feedforward_gain > 0.0
    need_key_sums = use_hidden_from_sensory or feedforward
    # |w|^2 at or below this cannot be clipped by the rail: fl(re^2 + im^2) <= (amp_max (1 - 1e-9))^2 implies |w| (and
    # its computed value) is below amp_max, whatever the rounding (relative errors of a few 1e-16)
    rail_safe = (amp_max * (1.0 - 1e-9)) ** 2
    cap_finite = bank_cap < math.inf
    cap_safe = (bank_cap * (1.0 - 1e-9)) ** 2 if cap_finite else 0.0
    quiet_sd = np.empty(n_bank)                          # a bell's noise size while its slot is quiet (g = 0)
    if use_bank and bank_channel > 0.0:
        for q in range(n_bank):
            quiet_sd[q] = math.sqrt(bank_sd[q] * bank_sd[q] + bank_heat * 0.0)
    for t in range(noise.shape[0]):
        for b in range(n_copies):
            # ---- 0. the slow bank (only with a bank): additive input, heavy noise, an amplitude cap ---------------
            if use_bank and bank_channel > 0.0 and not bank_hold:
                # the lit-gated channel (docstring above): one memory slot per bank unit. The gate g and the target
                # depend only on the slot: computed once per slot
                for m in range(n_registers):
                    power = 0.0
                    target = 0j
                    w0 = 0j
                    for u in range(per_register):
                        w = state[b, first_hidden + m * per_register + u]
                        if u == 0:
                            w0 = w
                        power += w.real * w.real + w.imag * w.imag
                        target += w
                    g = 0.0
                    slot_g_open[m] = 0.0
                    if power > lit_threshold:
                        g = bank_channel * (power - lit_threshold)
                        slot_g_open[m] = g
                        if use_resource:                     # STRIKE DEPRESSION (docstring): the slot's resource
                            g = g * bank_resource[m]
                            bank_resource[m] = bank_resource[m] * math.exp(-dt * resource_use
                                                                           * (power - lit_threshold))
                    slot_g[m] = g
                    if bank_target == 0:
                        slot_target[m] = bank_scale * target / max(abs(target), 1e-300)   # monopole (slot sum phase)
                    elif bank_target == 1:
                        slot_target[m] = bank_scale * w0 / max(abs(w0), 1e-300)           # unit0_phasor (unit-0 phase)
                    elif bank_target == 2:
                        slot_target[m] = complex(bank_scale, 0.0)                         # power_ceiling (phase 0)
                    else:
                        raise ValueError("unknown bank_target code")
                for q in range(n_bank):
                    m = bank_reg[q]
                    g = 0.0
                    target = 0j
                    if m >= 0:
                        if use_open and bank_open[q] > 0.0:      # OPEN BANDS (docstring)
                            g = slot_g_open[m]
                        else:
                            g = slot_g[m]
                        target = slot_target[m]
                    zq = bank_state[b, q]
                    if g == 0.0 or bank_add:
                        sd = quiet_sd[q]                                 # the same number, computed once
                    else:
                        sd = math.sqrt(bank_sd[q] * bank_sd[q] + bank_heat * g)
                    if bank_add:                             # STRIKES THAT ADD (docstring): dz = g target dt, no pull
                        zq = (zq + dt * (g * target - bank_rate[q] * zq)
                              + sd * (bank_noise[t, 0, b, q] + 1j * bank_noise[t, 1, b, q]))
                    else:
                        zq = (zq + dt * (g * (target - zq) - bank_rate[q] * zq)
                              + sd * (bank_noise[t, 0, b, q] + 1j * bank_noise[t, 1, b, q]))
                    if use_rot:                              # ROTATION (docstring)
                        zq = zq * bank_rot[q]
                    if cap_finite and not (zq.real * zq.real + zq.imag * zq.imag <= cap_safe):
                        aq = abs(zq)
                        if aq > bank_cap:
                            zq = zq * (bank_cap / max(aq, 1e-300))
                    bank_state[b, q] = zq
            elif use_bank and not bank_hold:
                for q in range(n_bank):
                    acc = 0j
                    if bank_reads_hidden:
                        for j in range(n_hidden):
                            acc += bank_in[q, j] * state[b, first_hidden + j]
                    else:
                        for j in range(n_sensory):
                            acc += bank_in[q, j] * state[b, j]
                    zq = (bank_state[b, q] + dt * (acc - bank_rate[q] * bank_state[b, q])
                          + bank_sd[q] * (bank_noise[t, 0, b, q] + 1j * bank_noise[t, 1, b, q]))
                    if use_rot:                              # ROTATION (docstring)
                        zq = zq * bank_rot[q]
                    if cap_finite and not (zq.real * zq.real + zq.imag * zq.imag <= cap_safe):
                        aq = abs(zq)
                        if aq > bank_cap:
                            zq = zq * (bank_cap / max(aq, 1e-300))
                    bank_state[b, q] = zq

            # ---- 1. each unit's own drift, plus the drive from outside --------------------------------------------
            for i in range(n_units):
                z = state[b, i]
                a2 = z.real * z.real + z.imag * z.imag                          # |w|^2
                push[i] = (excitability[b, i] + cubic[i] * a2 - quintic[i] * a2 * a2) * z + drive[b, i]

            # ---- 2. the couplings: what the other units do to each unit -------------------------------------------
            if use_sensory_from_hidden:                                          # hidden -> sensory
                for i in range(n_sensory):
                    sum_re[i] = 0.0
                    sum_im[i] = 0.0
                for k in range(n_hidden):
                    hr = state[b, first_hidden + k].real
                    hi = state[b, first_hidden + k].imag
                    for i in range(n_sensory):
                        cr = sensory_from_hidden_t[0, k, i]
                        ci = sensory_from_hidden_t[1, k, i]
                        sum_re[i] += cr * hr - ci * hi
                        sum_im[i] += cr * hi + ci * hr
                for i in range(n_sensory):
                    push[i] += complex(sum_re[i], sum_im[i])
            if use_sensory_from_sensory:                                         # quiet registers' mean field
                for i in range(n_sensory):
                    sum_re[i] = 0.0
                    sum_im[i] = 0.0
                for j in range(n_sensory):
                    sr = state[b, j].real
                    si = state[b, j].imag
                    for i in range(n_sensory):
                        cr = sensory_from_sensory_t[0, j, i]
                        ci = sensory_from_sensory_t[1, j, i]
                        sum_re[i] += cr * sr - ci * si
                        sum_im[i] += cr * si + ci * sr
                for i in range(n_sensory):
                    push[i] += complex(sum_re[i], sum_im[i])
            if use_mouth_from_hidden:                                            # hidden -> mouth (the answers)
                for i in range(n_mouth):
                    sum_re[i] = 0.0
                    sum_im[i] = 0.0
                for c in range(answer_columns.shape[0]):                     # only units with an answer
                    k = answer_columns[c]
                    hr = state[b, first_hidden + k].real
                    hi = state[b, first_hidden + k].imag
                    for i in range(n_mouth):
                        cr = mouth_from_hidden_t[0, c, i]
                        ci = mouth_from_hidden_t[1, c, i]
                        sum_re[i] += cr * hr - ci * hi
                        sum_im[i] += cr * hi + ci * hr
                for i in range(n_mouth):
                    push[n_sensory + i] += complex(sum_re[i], sum_im[i])
            if use_mouth_from_mouth:                                             # mouth -> mouth (transient)
                for i in range(n_mouth):
                    sum_re[i] = 0.0
                    sum_im[i] = 0.0
                for j in range(n_mouth):
                    mr = state[b, n_sensory + j].real
                    mi = state[b, n_sensory + j].imag
                    for i in range(n_mouth):
                        cr = mouth_from_mouth_t[0, j, i]
                        ci = mouth_from_mouth_t[1, j, i]
                        sum_re[i] += cr * mr - ci * mi
                        sum_im[i] += cr * mi + ci * mr
                for i in range(n_mouth):
                    push[n_sensory + i] += complex(sum_re[i], sum_im[i])
            # sensory, mouth and own register -> hidden unit k
            for k in range(n_hidden):
                sum_re[k] = 0.0
                sum_im[k] = 0.0
            if need_key_sums:
                # the keys' sums (also what the feedforward inhibition reads in step 3)
                for j in range(n_sensory):
                    sr = state[b, j].real
                    si = state[b, j].imag
                    for k in range(n_hidden):
                        cr = hidden_from_sensory_t[0, j, k]
                        ci = hidden_from_sensory_t[1, j, k]
                        sum_re[k] += cr * sr - ci * si
                        sum_im[k] += cr * si + ci * sr
                if feedforward:
                    for k in range(n_hidden):
                        key_re[k] = sum_re[k]
                        key_im[k] = sum_im[k]
                if not use_hidden_from_sensory:
                    for k in range(n_hidden):
                        sum_re[k] = 0.0
                        sum_im[k] = 0.0
            if use_hidden_from_mouth and answer_rows.shape[0] > 0:             # only units with an answer
                n_rows = answer_rows.shape[0]
                for r in range(n_rows):
                    row_re[r] = sum_re[answer_rows[r]]
                    row_im[r] = sum_im[answer_rows[r]]
                for j in range(n_mouth):
                    mr = state[b, n_sensory + j].real
                    mi = state[b, n_sensory + j].imag
                    for r in range(n_rows):
                        cr = hidden_from_mouth_t[0, j, r]
                        ci = hidden_from_mouth_t[1, j, r]
                        row_re[r] += cr * mr - ci * mi
                        row_im[r] += cr * mi + ci * mr
                for r in range(n_rows):
                    sum_re[answer_rows[r]] = row_re[r]
                    sum_im[answer_rows[r]] = row_im[r]
            for k in range(n_hidden):
                acc = complex(sum_re[k], sum_im[k])
                m = k // per_register                                            # k's register (among the simulated)
                a = k - m * per_register                                         # k's position inside it
                for q in range(per_register):
                    acc += within_register[m, a, q] * state[b, first_hidden + m * per_register + q]
                if use_context:                                                  # the bells of the other rows
                    ctx = 0j
                    for q in range(n_bank):
                        if bank_reg[q] != m:
                            ctx += hidden_from_bank[k, q] * context_read[q] * (bank_state[b, q] - bank_mean[q])
                    acc += ctx
                push[first_hidden + k] += acc

            # ---- 3. the inhibition each hidden unit receives this step -------------------------------------------
            if field_is_frozen:
                # during the learning rule's measurement windows: held at the value given
                for k in range(n_hidden):
                    inhibition[k] = frozen_field[b, k]
            else:
                # lateral, lit-only: every lit register inhibits every other register
                total = 0.0
                for m in range(n_registers):
                    power = 0.0
                    for q in range(per_register):
                        z = state[b, first_hidden + m * per_register + q]
                        power += z.real * z.real + z.imag * z.imag
                    power = max(power - lit_threshold, 0.0)
                    power_above[m] = power
                    total += power
                for k in range(n_hidden):
                    # everyone's lit power except the unit's own register's
                    inhibition[k] = lateral_rate * (total - power_above[k // per_register])
            if feedforward:
                # feedforward: driven by how well each register's key matches the present sensory state. match_m is
                # the mean over m's units of |key row . sensory state| / (|key row| |sensory state|).
                sensory_size = 0.0
                for j in range(n_sensory):
                    z = state[b, j]
                    sensory_size += z.real * z.real + z.imag * z.imag
                sensory_size = math.sqrt(sensory_size)
                total_match = 0.0
                for m in range(n_registers):
                    match = 0.0
                    for q in range(per_register):
                        k = m * per_register + q
                        current = complex(key_re[k], key_im[k])
                        match += abs(current) / (key_row_norms[k] * sensory_size + 1e-12)
                    match = match / per_register - feedforward_floor
                    if match > 0.0:
                        total_match += match
                for k in range(n_hidden):
                    inhibition[k] += feedforward_gain * total_match

            # ---- 4. the step itself (inhibition applied exactly, as a shrinking factor) ---------------------------
            for i in range(first_hidden):
                state[b, i] = state[b, i] + dt * push[i]
            last_inhibition = math.nan
            shrink = 1.0
            for k in range(n_hidden):
                if not (inhibition[k] == last_inhibition):                       # a register's units share it
                    last_inhibition = inhibition[k]
                    shrink = math.exp(-dt * last_inhibition)
                if drift_rate:
                    # THE RATE STEP: the own drift as a growth or decay factor (never below zero, so no overshoot);
                    # the rest of the push (couplings and drive) as before. push was built from this same state.
                    z = state[b, first_hidden + k]
                    a2 = z.real * z.real + z.imag * z.imag
                    i = first_hidden + k
                    g = excitability[b, i] + cubic[i] * a2 - quintic[i] * a2 * a2
                    state[b, i] = (z * math.exp(dt * g) + dt * (push[i] - g * z)) * shrink
                else:
                    state[b, first_hidden + k] = (state[b, first_hidden + k] + dt * push[first_hidden + k]) * shrink

            # ---- 5. thermal noise, then the safety rail ------------------------------------------------------------
            for i in range(n_units):
                z = state[b, i] + noise_size * (noise[t, 0, b, i] + 1j * noise[t, 1, b, i])
                if not (z.real * z.real + z.imag * z.imag <= rail_safe):
                    a = abs(z)
                    if a > amp_max:
                        z = z * (amp_max / max(a, 1e-300))
                state[b, i] = z

            # ---- 6. the Hebbian trace (only with plasticity on): lit units' keys follow what they hear -------------
            if plasticity > 0.0:
                for k in range(n_hidden):
                    m = k // per_register
                    power = 0.0
                    for q in range(per_register):
                        z = state[b, first_hidden + m * per_register + q]
                        power += z.real * z.real + z.imag * z.imag
                    if power <= lit_threshold:
                        continue                                                 # register not lit: learns nothing
                    zk = state[b, first_hidden + k]
                    row = 0.0
                    for j in range(n_sensory):
                        c = hidden_from_sensory[k, j]
                        row += c.real * c.real + c.imag * c.imag
                    to_trace = key_weight[k] / max(math.sqrt(row), 1e-300)       # key (direction) -> trace
                    size = 0.0
                    for j in range(n_sensory):
                        v = hidden_from_sensory[k, j] * to_trace + dt * plasticity * zk * state[b, j].conjugate()
                        trace[j] = v
                        size += v.real * v.real + v.imag * v.imag
                    size = math.sqrt(size)
                    key_weight[k] = size
                    to_key = key_length / max(size, 1e-300)                      # trace -> key (direction)
                    for j in range(n_sensory):
                        c = trace[j] * to_key
                        hidden_from_sensory[k, j] = c
                        mirror = c.conjugate() * feedback_scale
                        sensory_from_hidden[j, k] = mirror
                        if need_key_sums:                                        # keep the transposed copies equal
                            hidden_from_sensory_t[0, j, k] = c.real
                            hidden_from_sensory_t[1, j, k] = c.imag
                        if use_sensory_from_hidden:
                            sensory_from_hidden_t[0, k, j] = mirror.real
                            sensory_from_hidden_t[1, k, j] = mirror.imag
                    if key_row_norms.shape[0] == n_hidden:
                        key_row_norms[k] = key_length
                    if use_context and context_plastic:                          # its context columns (11.97)
                        row = 0.0
                        for q in range(n_bank):
                            c = hidden_from_bank[k, q]
                            row += c.real * c.real + c.imag * c.imag
                        to_trace = context_trace[k] / math.sqrt(row) if row > 0.0 else 0.0
                        size = 0.0
                        for q in range(n_bank):
                            if bank_reg[q] == m:
                                ctx_trace[q] = 0j                                # never its own row
                                continue
                            v = (hidden_from_bank[k, q] * to_trace
                                 + dt * plasticity * zk * (context_read[q] * (bank_state[b, q] - bank_mean[q])).conjugate())
                            ctx_trace[q] = v
                            size += v.real * v.real + v.imag * v.imag
                        size = math.sqrt(size)
                        context_trace[k] = size
                        to_key = context_length / max(size, 1e-300)
                        for q in range(n_bank):
                            hidden_from_bank[k, q] = ctx_trace[q] * to_key
                    tuned[k] = True
        if record_every > 0 and (steps_before + t + 1) % record_every == 0:
            records[n_recorded, :, :] = state[:, :]
            n_recorded += 1
    return n_recorded


def _fast_variant(dispatcher):
    """The same step loop compiled with FAST_MATH. It gets its own name, because numba's on-disk cache files are named
    after the function (a second dispatcher of the same function would share, and could load, the exact one's code)."""
    py_func = dispatcher.py_func
    fast = types.FunctionType(py_func.__code__, py_func.__globals__, py_func.__name__ + "_fast",
                              py_func.__defaults__, py_func.__closure__)
    fast.__qualname__ = py_func.__qualname__ + "_fast"
    return njit(cache=True, nogil=True, fastmath=FAST_MATH)(fast)


_steps_fast = _fast_variant(_steps)        # compiled on first use only
STEP_LOOPS = {"exact": _steps, "fast": _steps_fast}


_noise_pool = None


def _noise_worker():
    """The helper thread that draws noise ahead (NOISE_THREAD): one, so that chunks are drawn in order."""
    global _noise_pool
    if _noise_pool is None:
        _noise_pool = ThreadPoolExecutor(max_workers=1, thread_name_prefix="organism-noise")
    return _noise_pool


def _draw_noise(rng, bank_rng, n, n_copies, n_units, n_bank, mouth, mouth_scale, columns=None):
    """n steps of the run's noise, drawn exactly as the run's loop draws them (see run). With `columns`, the noise of
    n_units units is drawn and only those columns are kept (_run, draw_all)."""
    kw = {"dtype": np.float32} if NOISE_F32 else {}          # THE NOISE'S PRECISION above (opt-in; 11.194)
    noise = rng.standard_normal((n, 2, n_copies, n_units), **kw)
    bank_noise = bank_rng.standard_normal((n, 2, n_copies, n_bank), **kw) if bank_rng is not None else None
    if mouth_scale != 1.0:
        noise[:, :, :, mouth] *= mouth_scale
    if columns is not None:
        noise = np.ascontiguousarray(noise[:, :, :, columns])
    return noise, bank_noise


def _adapt_bank_mean(substrate, steps, adapt):
    """The bells' slow averages after a run of `steps` steps (stage 2's adaptation, 11.98)."""
    alpha = 1.0 - math.exp(-steps * DT * float(substrate.bank_adapt_rate))
    substrate.bank_mean = adapt + alpha * (substrate.bank_state[0] - adapt)


def _sparse_on(substrate):
    flag = getattr(substrate, "sparse", None)
    return SPARSE if flag is None else bool(flag)


def _register_power(substrate):
    """Each register's power (the sum of |w|^2 over its units), from the substrate's state (first copy)."""
    body = substrate.body
    hidden = substrate.state[0, body.first_hidden:]
    return (hidden.real ** 2 + hidden.imag ** 2).reshape(body.registers, -1).sum(axis=1)


def _active_set(substrate, excitability_offset, cue_drive=True, norms=None):
    """The registers an active-set run simulates from now on (ACTIVE-SET RUNS above), sorted. `norms`: the key rows'
    norms if already known (the cached check's), else computed here."""
    body = substrate.body
    n_registers, first_hidden, width = body.registers, body.first_hidden, body.width
    per_register = (body.n_units - first_hidden) // n_registers
    power = _register_power(substrate)
    active = power > float(getattr(substrate, "sparse_power", 0.25)) * substrate.lit_threshold
    top = int(getattr(substrate, "sparse_top", 8))
    if top > 0:
        active[np.argsort(-power, kind="stable")[:top]] = True
    floor = float(getattr(substrate, "sparse_match", 0.18))
    if cue_drive and substrate.sensory_hidden_scale != 0.0 and floor < 1.0:
        senses = substrate.state[0, :width]
        keys = body.C[first_hidden:, :width]
        norms = np.linalg.norm(keys, axis=1) if norms is None else norms
        match = (np.abs(keys @ senses) / (norms * np.linalg.norm(senses) + 1e-12)).reshape(
            n_registers, per_register).mean(axis=1)
        quenched = (np.zeros(n_registers, dtype=bool) if excitability_offset is None else
                    np.asarray(excitability_offset)[first_hidden::per_register][:n_registers] <= SPARSE_QUENCHED)
        active |= (match >= floor) & ~quenched
    if getattr(substrate, "sparse_answered", False):
        answers = body.C[width:first_hidden, first_hidden:]
        active |= np.any(answers != 0, axis=0).reshape(n_registers, per_register).any(axis=1)
    keep = getattr(substrate, "sparse_keep", None)
    if keep is not None:
        active[np.asarray(keep, dtype=np.int64)] = True
    return np.flatnonzero(active)


def _thermalize(substrate, simulated, excitability_offset, steps, rng):
    """After a decoupled run (a gap) in a reduced active-set run: each hidden unit of a register that was not simulated
    is redrawn from the stationary distribution of a lone unit at its excitability (the linear part of its drift):
    a complex normal with variance T / kappa in each part, kappa = -(EXCITABILITY_HIDDEN + offset), if the run was
    long enough to forget where it started (kappa x duration >= 4: e^-4 of the old state left); otherwise the unit
    keeps its state. (Left out: the cubic and quintic terms, |w|^2 of order T / kappa, and any coupling inside the
    register.) Draws from `rng` (the stream differs from the plain run's anyway in reduced runs)."""
    body = substrate.body
    first_hidden, n_registers = body.first_hidden, body.registers
    per_register = (body.n_units - first_hidden) // n_registers
    quiet = np.ones(n_registers, dtype=bool)
    quiet[np.asarray(simulated, dtype=np.int64)] = False
    units = (first_hidden + np.flatnonzero(quiet)[:, None] * per_register + np.arange(per_register)[None, :]).ravel()
    if units.size == 0:
        return
    offset = np.zeros(units.size) if excitability_offset is None else np.asarray(excitability_offset)[units]
    kappa = -(EXCITABILITY_HIDDEN + offset)
    forgets = kappa * steps * DT >= 4.0
    units, kappa = units[forgets], kappa[forgets]
    temperature = TEMP * float(getattr(substrate, "temperature_scale", 1.0))
    draw = rng.standard_normal((2, units.size))
    state = substrate.state.copy()
    state[0, units] = np.sqrt(temperature / kappa) * (draw[0] + 1j * draw[1])
    substrate.state = state


def _quiet_field(substrate, simulated, excitability_offset):
    """THE QUIET REGISTERS' MEAN FIELD (active-set runs; ACTIVE-SET RUNS above). A quiet register's units are strongly
    inhibited once a register is lit (dt x inhibition of order 0.4: they settle within a few steps), so each sits near
    the fixed point of its own linear step, driven by its key:
        h_k = c_k (key_k . senses),   c_k = dt q / (1 - (1 + dt a_k) q),   q = exp(-dt inh_k)
    (a_k: its excitability with this run's offset; inh_k: the frozen field if one is set, otherwise the lateral and
    feedforward inhibition at the present state; the cubic and quintic terms, of order |h|^2 ~ 0.01, the noise and the
    within-register bonds are left out; so are the mouth's terms: a quiet register with an answer pushes the mouth,
    which is left out unless sparse_answered keeps such registers simulated). Only units that settle fast count: a unit
    whose step shrinks it by less than QUIET_RELAX (1 - (1 + dt a) q < QUIET_RELAX: a time constant above about 20
    steps, as when the first winner has only just lit and inhibits little) is left out of E and keeps its state.
    Returns (E, units, coefficient, keys) for the quiet units that settle fast, from the present state: E = sum over
    them of (their push on the senses) c_k (their key), the (width, width) matrix the step loop adds to the senses'
    push (None without feedback), and what is needed to set them at their fixed points."""
    body = substrate.body
    n_registers, first_hidden, width = body.registers, body.first_hidden, body.width
    per_register = (body.n_units - first_hidden) // n_registers
    quiet = np.ones(n_registers, dtype=bool)
    quiet[np.asarray(simulated, dtype=np.int64)] = False
    units = (first_hidden + np.flatnonzero(quiet)[:, None] * per_register + np.arange(per_register)[None, :]).ravel()
    if units.size == 0:
        return None, units, None, None
    state = substrate.state
    if substrate.frozen_inhibition is not None:
        inhibition = np.broadcast_to(substrate.frozen_inhibition, (1, body.n_units - first_hidden))[0]
    else:
        inhibition = substrate.lateral_inhibition(state)[0]
        if substrate.feedforward_gain > 0.0:
            inhibition = inhibition + substrate.feedforward_inhibition(state)[0]
    inhibition = inhibition[units - first_hidden]
    offset = np.zeros(units.size) if excitability_offset is None else np.asarray(excitability_offset)[units]
    a = EXCITABILITY_HIDDEN + offset
    q = np.exp(-DT * inhibition)
    relax = 1.0 - (1.0 + DT * a) * q
    fast = relax >= QUIET_RELAX
    units, q, relax = units[fast], q[fast], relax[fast]
    if units.size == 0:
        return None, units, None, None
    coefficient = DT * q / relax
    keys = body.C[units, :width] * substrate.sensory_hidden_scale
    gain = getattr(substrate, "input_gain", None)
    if gain is not None and float(substrate.plasticity) == 0.0:
        keys = keys * np.asarray(gain)[units][:, None]
    feedback = substrate.sensory_hidden_scale * substrate.sensory_feedback_scale
    E = None
    if feedback != 0.0:
        E = (body.C[:width, units] * (feedback * coefficient)[None, :]) @ keys
    return E, units, coefficient, keys


def _join_unsettled(substrate, simulated, excitability_offset):
    """THE ACTIVE-SET CHECK (substrate.sparse_recheck > 0; 11.145). The active set `simulated`, plus every quiet
    register for which the quiet approximation does not hold: one of its units has a linear fixed point outside the
    small-amplitude range under the present senses and inhibition (|h|^2 > QUIET_SMALL; the cubic and quintic terms the
    fixed point leaves out are no longer small), or already sits outside it (|w|^2 > QUIET_SMALL). Such a register is
    simulated instead. Sorted. (d374 trace, 11.144: a register outside the active set came to match the clamped senses
    at 0.90 during a 600-step run and was set at |h| = 5.16, where the explicit step overshoots into the rail.)"""
    body = substrate.body
    first_hidden = body.first_hidden
    per_register = (body.n_units - first_hidden) // body.registers
    join = set()
    _, units, coefficient, keys = _quiet_field(substrate, simulated, excitability_offset)
    if coefficient is not None and units.size:
        h = coefficient * (keys @ substrate.state[0, :body.width])
        big = (h.real ** 2 + h.imag ** 2) > QUIET_SMALL
        join.update(((units[big] - first_hidden) // per_register).tolist())
    quiet = np.ones(body.registers, dtype=bool)
    quiet[np.asarray(simulated, dtype=np.int64)] = False
    hidden = substrate.state[0, first_hidden:].reshape(body.registers, per_register)
    loud = quiet & ((hidden.real ** 2 + hidden.imag ** 2).max(axis=1) > QUIET_SMALL)
    join.update(np.flatnonzero(loud).tolist())
    if not join:
        return simulated
    return np.union1d(np.asarray(simulated, dtype=np.int64), np.array(sorted(join), dtype=np.int64))


def _quiet_cache(substrate, excitability_offset):
    """THE QUIET FIELD, CACHED (opt-in: substrate.sparse_gram, with the active-set check; 11.196). What _quiet_field and
    _join_unsettled compute afresh up to three times a piece, computed once per run (one call of _run_sparse):
      - keys: every hidden unit's sensory couplings, unscaled (a view of body.C, so a plastic run's writes show at
        once), their norms (recomputed after each piece of a plastic run), each unit's excitability with this run's
        offset, and its input gain as the step loop applies it (only when plasticity is 0; otherwise 1);
      - gram: the gain-weighted Gram matrix of all the keys, G = sum_k g_k conj(K_k)^T K_k (width x width). The
        couplings are Hermitian (C[:width, k] = conj(K_k)), so the quiet units' mean field of _quiet_field is
            E = feedback x s x sum over the quiet units that settle fast of c_k g_k conj(K_k)^T K_k,
        and when they share one coefficient c (one excitability and one inhibition: the lit-only lateral inhibition,
        the feedforward total and the frozen field are the same for every unit that is not lit), E = feedback x s x
        (c (G - the terms of the units left out: simulated or slow) + the terms of the few whose c differs, times
        their difference). Not built in plastic runs (the tuning windows, where the feedback is off anyway): there E,
        if needed, is summed directly;
      - answers: every hidden unit's mouth couplings (a view of body.C) and the rows that have one. A quiet unit with an
        answer also hears the mouth, and pushes it (_quiet_mouth_push)."""
    body = substrate.body
    first_hidden, width = body.first_hidden, body.width
    n_hidden = body.n_units - first_hidden
    keys = body.C[first_hidden:, :width]
    offset = np.zeros(n_hidden) if excitability_offset is None else np.asarray(excitability_offset)[first_hidden:]
    plastic = float(substrate.plasticity) > 0.0
    gain = getattr(substrate, "input_gain", None)
    gain = np.asarray(gain, dtype=float)[first_hidden:] if (gain is not None and not plastic) else np.ones(n_hidden)
    feedback = substrate.sensory_hidden_scale * substrate.sensory_feedback_scale
    gram = keys.conj().T @ (gain[:, None] * keys) if (feedback != 0.0 and not plastic) else None
    answers = body.C[first_hidden:, width:first_hidden]
    return types.SimpleNamespace(keys=keys, norms=np.linalg.norm(keys, axis=1), a=EXCITABILITY_HIDDEN + offset,
                                 gain=gain, plastic=plastic, feedback=feedback, scale=substrate.sensory_hidden_scale,
                                 gram=gram, answers=answers, mouth_scale=substrate.mouth_hidden_scale,
                                 answered=np.any(answers != 0, axis=1))


def _fixed_points(substrate, cache):
    """THE QUIET FIELD, CACHED (_quiet_cache): at the present state, for EVERY hidden unit, whether it settles fast
    (QUIET_RELAX), its fixed-point coefficient c and its linear fixed point h = c (key . senses), the key scaled as the
    step loop scales it: the quantities _quiet_field computes for the quiet units (the inhibition: the frozen field if
    set, else the lit-only lateral inhibition plus the feedforward inhibition, computed as
    Substrate.feedforward_inhibition computes it, with the cached key norms). A unit with an answer also hears the
    mouth (THE QUIET UNITS AND THE MOUTH, _quiet_mouth_push): h = c (s g key . senses + m answer . mouth), m the mouth's
    coupling scale (0 in encoding mode). Setting quiet units at their fixed points changes none of these (the lateral
    inhibition counts only lit power, the feedforward match only the senses, and the mouth is not touched), so one
    evaluation at a piece's end serves both that piece's setting and the next piece's check.
    Returns (fast, coefficient, h, h_mouth), each over all hidden units (coefficient 0 where a unit is slow)."""
    body = substrate.body
    first_hidden, width = body.first_hidden, body.width
    n_hidden = body.n_units - first_hidden
    per_register = n_hidden // body.registers
    senses = substrate.state[0, :width]
    currents = cache.keys @ senses                    # every key's current (the feedforward match reads it too)
    if substrate.frozen_inhibition is not None:
        inhibition = np.broadcast_to(substrate.frozen_inhibition, (1, n_hidden))[0]
    else:
        inhibition = substrate.lateral_inhibition(substrate.state)[0]
        if substrate.feedforward_gain > 0.0:
            match = np.abs(currents) / (cache.norms * np.linalg.norm(senses) + 1e-12)
            total = np.maximum(match.reshape(body.registers, per_register).mean(axis=1)
                               - substrate.feedforward_floor, 0.0).sum()
            inhibition = inhibition + substrate.feedforward_gain * total
    q = np.exp(-DT * inhibition)
    relax = 1.0 - (1.0 + DT * cache.a) * q
    fast = relax >= QUIET_RELAX
    coefficient = np.where(fast, DT * q / np.where(fast, relax, 1.0), 0.0)
    h = coefficient * cache.scale * cache.gain * currents
    h_mouth = np.zeros(n_hidden, dtype=np.complex128)
    if cache.mouth_scale != 0.0:
        heard = np.flatnonzero(cache.answered & fast)
        if heard.size:
            h_mouth[heard] = (coefficient[heard] * cache.mouth_scale
                              * (cache.answers[heard] @ substrate.state[0, width:first_hidden]))
            h = h + h_mouth
    return fast, coefficient, h, h_mouth


def _quiet_select(points, simulated, per_register):
    """The quiet units of _fixed_points' evaluation for a simulated set: (quiet, fast, units, coefficient, h, h_mouth),
    quiet over all hidden units, fast = quiet and settling fast, units its positions among the hidden units."""
    fast_all, coefficient, h, h_mouth = points
    quiet = np.ones(fast_all.size, dtype=bool)
    quiet[(np.asarray(simulated, dtype=np.int64)[:, None] * per_register
           + np.arange(per_register)[None, :]).ravel()] = False
    fast = quiet & fast_all
    units = np.flatnonzero(fast)
    return quiet, fast, units, coefficient[units], h[units], h_mouth[units]


def _quiet_terms(substrate, simulated, cache):
    """_fixed_points and _quiet_select together (one evaluation for one simulated set)."""
    body = substrate.body
    return _quiet_select(_fixed_points(substrate, cache), simulated,
                         (body.n_units - body.first_hidden) // body.registers)


def _quiet_mouth_push(substrate, cache, units, h, h_mouth):
    """THE QUIET UNITS AND THE MOUTH (the cached check; 11.196; OFF unless substrate.sparse_mouth_push: 11.196 (b) found
    that, applied this way, it costs the fast path about 0.24 at 32 back on seed 741 (0.60 with it, 0.84 without, exact
    0.90); the quiet units' fixed points still hear the mouth). A quiet register with an answer pushes the mouth through
    its answer couplings, and hears it back; the 11.145 active set left both out (a quiet register does not push the
    mouth). Measured on trained FCXP0 organisms (11.196): the quiet registers' push is 12-16% of the mouth's whole
    coupling push on average (up to 60%), and varies by 1-2% within a window. So it is kept, as a constant push for each
    piece, from the quiet units' fixed points at the piece's start (h, the senses' and the mouth's parts together):
        on the mouth   m x sum over quiet units of C[mouth, k] h_k,
        on the senses  s x feedback x sum over quiet units of C[senses, k] h_mouth_k
    (the senses' part driven by the senses is the step loop's mean field E, felt at every step). The couplings are
    Hermitian, so C[mouth, k] = conj(answer_k) and C[senses, k] = conj(key_k): the sums run over the rows of the
    cached views, and only units with an answer push the mouth or carry a mouth-driven part. Returns the (2 x width)
    push on the sensory and mouth units, or None when the mouth is switched off (encoding mode)."""
    if cache.mouth_scale == 0.0 or units.size == 0:
        return None
    heard = np.flatnonzero(cache.answered[units])
    if heard.size == 0:
        return None
    width = substrate.body.width
    k = units[heard]
    push = np.zeros(2 * width, dtype=np.complex128)
    push[width:] = cache.mouth_scale * (cache.answers[k].conj().T @ h[heard])
    if cache.feedback != 0.0:
        push[:width] = cache.feedback * (cache.keys[k].conj().T @ h_mouth[heard])
    return push


def _quiet_mouth_live(substrate, cache, units, coefficient, h, h_mouth):
    """THE LIVE MOUTH LOOP (opt-in: substrate.sparse_mouth_push = "live"; 11.196 (d)). The quiet units' exchange with the
    mouth, split by what drives it. The part the mouth drives is a loop, mouth -> quiet answered units -> mouth: at the
    quiet units' fixed points it is the mouth <- mouth matrix
        E_mm = m^2 x sum over quiet fast units with an answer of c_k conj(A_k)^T A_k     (A_k: unit k's answer row),
    felt at every step through the step loop's mouth coupling (with the avoidance coupling, if any). 11.196 (b)'s
    per-piece push froze this loop at each piece's start: a positive feedback toward where the mouth was, which pulls
    against the lit register's answer. The part the senses drive (m x sum conj(A_k) h_senses_k) changes only as the
    senses do (clamped by the cue) and stays a push for the piece. The quiet units' push on the senses through their
    mouth-driven part (2-3% of the senses' coupling push) is left out. Returns (push, E_mm), either None when the mouth
    is off or no quiet unit has an answer."""
    if cache.mouth_scale == 0.0 or units.size == 0:
        return None, None
    heard = np.flatnonzero(cache.answered[units])
    if heard.size == 0:
        return None, None
    width = substrate.body.width
    k = units[heard]
    A = cache.answers[k]
    m = cache.mouth_scale
    loop = (m * m) * (A.conj().T @ (coefficient[heard][:, None] * A))
    push = np.zeros(2 * width, dtype=np.complex128)
    push[width:] = m * (A.conj().T @ (h[heard] - h_mouth[heard]))
    return push, loop


def _cached_mean_field(cache, fast, units, coefficient):
    """THE QUIET FIELD, CACHED: _quiet_field's E for the quiet units that settle fast (`units`, positions among the
    hidden units, with their coefficients), from the cached Gram matrix when that is cheaper than the direct sum.
    None without feedback or without such units (as _quiet_field)."""
    if cache.feedback == 0.0 or units.size == 0:
        return None
    K, g = cache.keys, cache.gain
    if cache.gram is not None:
        c0 = float(np.median(coefficient))
        differ = np.flatnonzero(coefficient != c0)
        left_out = np.flatnonzero(~fast)
        if left_out.size + differ.size < units.size:
            out_terms = K[left_out].conj().T @ (g[left_out, None] * K[left_out])
            E = c0 * (cache.gram - out_terms)
            if differ.size:
                k = units[differ]
                E = E + K[k].conj().T @ (((coefficient[differ] - c0) * g[k])[:, None] * K[k])
            return (cache.feedback * cache.scale) * E
    return (cache.feedback * cache.scale) * (K[units].conj().T @ ((coefficient * g[units])[:, None] * K[units]))


def _run_sparse(substrate, steps, cue, cue_mask, target, nudge, excitability_offset, rng, record_every, clamp):
    """An ACTIVE-SET RUN (above). Same arguments and result as run."""
    body = substrate.body
    n_copies, n_units = substrate.state.shape
    rng = body.rng if rng is None else rng
    args = (cue, cue_mask, target, nudge, excitability_offset, rng, record_every, clamp)
    mode = getattr(substrate, "sparse_noise", None) or SPARSE_NOISE
    if mode not in ("aligned", "reduced"):
        raise ValueError(f"sparse_noise must be 'aligned' or 'reduced', not {mode!r}")
    reduced = mode == "reduced"
    decoupled = substrate.sensory_hidden_scale == 0.0 and substrate.mouth_hidden_scale == 0.0
    if reduced and decoupled and cue is None and n_copies == 1 and steps > 0:
        # a gap (reduced only): the registers with power are simulated; every other register is on its own (no
        # coupling reaches it), so at the end it is redrawn from its stationary distribution (_thermalize)
        simulated = _active_set(substrate, excitability_offset, cue_drive=False)
        records = _run(substrate, steps, *args, simulated=simulated, hold_silent=True, step_offset=0, reduced=True)
        _thermalize(substrate, simulated, excitability_offset, steps, rng)
        substrate.sparse_log = [(0, len(simulated))]
        return records
    if steps <= 0 or cue is None or substrate.sensory_hidden_scale == 0.0 or n_copies != 1:
        return _run(substrate, steps, *args)              # gaps and free runs: every register, as the plain run
    adapt = getattr(substrate, "bank_mean", None)
    everyone = np.arange(body.registers)
    segment = max(int(getattr(substrate, "sparse_segment", 16)), 1)
    mean_field = bool(getattr(substrate, "sparse_mean_field", True))
    recheck = int(getattr(substrate, "sparse_recheck", 0))     # THE ACTIVE-SET CHECK (11.145); 0 = off (as before)
    if recheck > 0 and bool(getattr(substrate, "sparse_gram", False)):
        return _run_sparse_cached(substrate, steps, args, adapt, everyone, segment, mean_field, recheck, reduced)
    pieces, tuned, done, sets = [], [], 0, []
    while done < steps:
        field = None
        if np.any(_register_power(substrate) > substrate.lit_threshold):
            n, simulated = steps - done, _active_set(substrate, excitability_offset)
            if recheck > 0:
                n = min(recheck, steps - done)
                simulated = _join_unsettled(substrate, simulated, excitability_offset)
            if mean_field:
                field = _quiet_field(substrate, simulated, excitability_offset)
        else:
            n, simulated = min(segment, steps - done), everyone    # undecided: every register, a segment at a time
        sets.append((done, len(simulated)))
        pieces.append(_run(substrate, n, *args, simulated=simulated, hold_silent=True, draw_all=not reduced,
                           step_offset=done, adapt_bank_mean=False, reduced=reduced,
                           effective_sensory=None if field is None else field[0]))
        tuned.append(substrate.last_tuned)
        if field is not None:
            # the quiet units that settle fast end the piece at their fixed points, under the inhibition and the
            # senses as they are now
            _, units, coefficient, keys = _quiet_field(substrate, simulated, excitability_offset)
            if units.size:
                state = substrate.state.copy()
                h = coefficient * (keys @ state[0, :body.width])
                if recheck > 0:
                    # THE ACTIVE-SET CHECK: a fixed point outside the small-amplitude range is not trusted; the
                    # unit keeps its state, and its register is simulated in the next piece (_join_unsettled)
                    small = (h.real ** 2 + h.imag ** 2) <= QUIET_SMALL
                    units, h = units[small], h[small]
                state[0, units] = h
                substrate.state = state
        done += n
    substrate.last_tuned = np.concatenate(tuned)
    substrate.sparse_log = sets                           # (step, registers simulated) of each piece (diagnostics)
    use_context = (float(getattr(substrate, "bank_channel", 0.0)) > 0.0
                   and getattr(body, "context_in", None) is not None
                   and float(getattr(substrate, "context_length", 0.0)) > 0.0)
    if (getattr(substrate, "bank_state", None) is not None and use_context and adapt is not None
            and not bool(getattr(substrate, "bank_hold", False))):
        _adapt_bank_mean(substrate, steps, adapt)          # once, for the whole run (as the plain run does)
    records = [p for p in pieces if p.shape[0]]
    return np.concatenate(records) if records else np.empty((0, n_copies, n_units), dtype=np.complex128)


def _run_sparse_cached(substrate, steps, args, adapt, everyone, segment, mean_field, recheck, reduced):
    """THE QUIET FIELD, CACHED (substrate.sparse_gram with sparse_recheck > 0; 11.196): _run_sparse's loop with the
    active-set check, each piece's quiet field computed once from the run's cache (_quiet_cache, _quiet_terms,
    _cached_mean_field) instead of three times afresh (the check's own field and the piece end's were thrown away),
    and (with substrate.sparse_mouth_push only; off by default since 11.196 (b)) the quiet units' exchange with the
    mouth kept as a push for each piece (_quiet_mouth_push).
    The rules are the check's: the active set chosen afresh at each piece, a quiet register joining when one of its
    units has a fixed point or a state outside the small-amplitude range (|h|^2 or |w|^2 > QUIET_SMALL), the fast quiet
    units set at their fixed points at each piece's end when those are small. Not bit-identical to the check without
    the cache (the sums are reassociated); the same quantities.
    PIECES THAT LENGTHEN (substrate.sparse_recheck_max > sparse_recheck): while the check finds every quiet register
    inside the small-amplitude range (no register joins), each piece is twice as long as the one before, up to
    sparse_recheck_max steps; a join brings the length back to sparse_recheck. (The active-set rule's own changes from
    piece to piece, mostly low-power registers trading places among the sparse_top, do not shorten it: they are not a
    failure of the quiet approximation.) Default: every piece sparse_recheck steps (as the check)."""
    body = substrate.body
    n_copies, n_units = substrate.state.shape
    first_hidden = body.first_hidden
    per_register = (n_units - first_hidden) // body.registers
    excitability_offset = args[4]
    recheck_max = max(int(getattr(substrate, "sparse_recheck_max", 0) or 0), recheck)
    pieces, tuned, done, sets = [], [], 0, []
    cache, length, previous, points = None, recheck, None, None
    while done < steps:
        lit = np.any(_register_power(substrate) > substrate.lit_threshold)
        E = push = loop = None
        if lit:
            if cache is None:
                cache = _quiet_cache(substrate, excitability_offset)
            simulated = _active_set(substrate, excitability_offset, norms=cache.norms)
            if points is None:
                points = _fixed_points(substrate, cache)
            quiet, fast, units, coefficient, h, h_mouth = _quiet_select(points, simulated, per_register)
            join = set((units[(h.real ** 2 + h.imag ** 2) > QUIET_SMALL] // per_register).tolist())
            hidden = substrate.state[0, first_hidden:].reshape(body.registers, per_register)
            loud = quiet.reshape(body.registers, per_register)[:, 0] & (
                (hidden.real ** 2 + hidden.imag ** 2).max(axis=1) > QUIET_SMALL)
            join.update(np.flatnonzero(loud).tolist())
            if join:
                joined = np.array(sorted(join), dtype=np.int64)
                simulated = np.union1d(np.asarray(simulated, dtype=np.int64), joined)
                keep = ~np.isin(units // per_register, joined)
                fast = fast.copy()
                fast[units[~keep]] = False
                units, coefficient, h, h_mouth = units[keep], coefficient[keep], h[keep], h_mouth[keep]
            length = min(2 * length, recheck_max) if (previous is not None and not join) else recheck
            previous = simulated
            n = min(length, steps - done)
            if mean_field:
                E = _cached_mean_field(cache, fast, units, coefficient)
                mode = getattr(substrate, "sparse_mouth_push", False)
                if mode == "live":                    # THE LIVE MOUTH LOOP (opt-in; 11.196 (d))
                    push, loop = _quiet_mouth_live(substrate, cache, units, coefficient, h, h_mouth)
                elif mode:                            # the per-piece push (opt-in; it hurt: 11.196 (b))
                    push = _quiet_mouth_push(substrate, cache, units, h, h_mouth)
        else:
            n, simulated = min(segment, steps - done), everyone    # undecided: every register, a segment at a time
        sets.append((done, len(simulated)))
        pieces.append(_run(substrate, n, *args, simulated=simulated, hold_silent=True, draw_all=not reduced,
                           step_offset=done, adapt_bank_mean=False, reduced=reduced, effective_sensory=E,
                           noise_thread=False, extra_drive=push, extra_mouth=loop))
        tuned.append(substrate.last_tuned)
        if lit:
            if cache.plastic:                                 # the keys changed: their norms with them
                cache.norms = np.linalg.norm(cache.keys, axis=1)
            points = _fixed_points(substrate, cache)          # at the piece's end; also the next piece's check
            if mean_field:
                # the quiet units that settle fast end the piece at their fixed points, under the inhibition and the
                # senses as they are now, unless a fixed point is outside the small-amplitude range (the check)
                _, _, units, _, h, _ = _quiet_select(points, simulated, per_register)
                small = (h.real ** 2 + h.imag ** 2) <= QUIET_SMALL
                if np.any(small):
                    state = substrate.state.copy()
                    state[0, first_hidden + units[small]] = h[small]
                    substrate.state = state
        else:
            points = None                                     # a full segment moved everything: evaluate afresh
        done += n
    substrate.last_tuned = np.concatenate(tuned)
    substrate.sparse_log = sets                           # (step, registers simulated) of each piece (diagnostics)
    use_context = (float(getattr(substrate, "bank_channel", 0.0)) > 0.0
                   and getattr(body, "context_in", None) is not None
                   and float(getattr(substrate, "context_length", 0.0)) > 0.0)
    if (getattr(substrate, "bank_state", None) is not None and use_context and adapt is not None
            and not bool(getattr(substrate, "bank_hold", False))):
        _adapt_bank_mean(substrate, steps, adapt)          # once, for the whole run (as the plain run does)
    records = [p for p in pieces if p.shape[0]]
    return np.concatenate(records) if records else np.empty((0, n_copies, n_units), dtype=np.complex128)


def _split_transposed(block):
    """block.T with its real and imaginary parts split: out[0] = block.real.T, out[1] = block.imag.T (exact copies),
    contiguous. The layout the step loop's sums read (_steps, HOW THE SUMS ARE ORGANIZED)."""
    out = np.empty((2, block.shape[1], block.shape[0]))
    out[0] = block.real.T
    out[1] = block.imag.T
    return out


def run(substrate, steps, cue=None, cue_mask=None, target=None, nudge=0.0, excitability_offset=None, rng=None,
        record_every=0, clamp=None):
    """Advance the substrate's state by `steps` steps. Returns the states recorded along the way.

    cue, cue_mask     the cue's phases on the sensory units, and which units carry it (None: no cue, the sensory
                      units run free)
    clamp             the cue's push strength: CLAMP by default, or one strength per sensory unit (the routed beat
                      in organism.py re-enters a pattern of varying strength)
    target, nudge     the learning rule's push on the mouth toward the target phases (nudge > 0) or away (< 0)
    excitability_offset   a number added to each unit's excitability for this run (one entry per unit): this is how
                      the organism quiets units for a while (the gap between items, a rejected register)
    rng               the generator for the noise (None: the body's own)
    record_every      copy the state into the returned record every this many steps (0: record nothing)

    What the run also reads from the substrate: which registers are active, whether the mouth <-> register couplings
    are scaled down (encoding mode, organism.py), whether the sensory <-> register couplings are (a decoupled gap),
    the frozen inhibition field if one is set, the feedforward gain.

    Returned: an array (records, copies, n_units). Units that were not simulated (silent registers) appear as zeros.

    With substrate.sparse (opt-in; ACTIVE-SET RUNS below) only an active set of registers is simulated once a
    competition is decided. Off by default, and then this is exactly the reference path.
    """
    if substrate.active_registers is None and _sparse_on(substrate):
        out = _run_sparse(substrate, steps, cue, cue_mask, target, nudge, excitability_offset, rng, record_every,
                          clamp)
    else:
        out = _run(substrate, steps, cue, cue_mask, target, nudge, excitability_offset, rng, record_every, clamp)
    _recover_resource(substrate, steps)
    return out


def _recover_resource(substrate, steps):
    """STRIKE DEPRESSION (_steps; organism.py, strike_depression): after a run of `steps` steps, every slot's resource
    recovers toward 1 with time constant substrate.resource_tau (time units), in closed form over the whole run:
    x <- 1 - (1 - x) exp(-steps dt / tau). The strikes inside the run used it up first (the step loop); taking the
    recovery after them is an operator split, off by at most the recovery over one run (about 2% at tau = 50
    presentations). Nothing happens when substrate.bank_resource is None (off)."""
    x = getattr(substrate, "bank_resource", None)
    if x is None or steps <= 0:
        return
    substrate.bank_resource = 1.0 - (1.0 - x) * math.exp(-steps * DT / float(substrate.resource_tau))


def _run(substrate, steps, cue, cue_mask, target, nudge, excitability_offset, rng, record_every, clamp,
         simulated=None, hold_silent=False, draw_all=False, step_offset=0, adapt_bank_mean=True, reduced=False,
         effective_sensory=None, noise_thread=None, extra_drive=None, extra_mouth=None):
    """run's body. The keyword options are for active-set runs (_run_sparse); their defaults are the plain run:
        simulated        the registers to simulate (None: substrate.active_registers, or all)
        hold_silent      registers not simulated keep their state (False: set to zero at the end, as with the screen)
        draw_all         draw the noise of every unit and use the simulated units' (the generator's stream is then
                         the same as when every register is simulated)
        step_offset      this call continues a run that is step_offset steps old (the records' timing)
        adapt_bank_mean  apply the bells' slow-average adaptation at the end (the caller does it once otherwise)
        reduced          (sparse_noise="reduced") the bells of slots not simulated are left out of the step loop and
                         advanced in closed form at the end (they see g = 0 throughout: z <- a^n z + sd_n (normal),
                         a = 1 - dt rate, exact in distribution), and no bank noise is drawn while the bank is held.
                         Fewer numbers are drawn from the bank's generator: its stream differs from the plain run's
        effective_sensory  a (width, width) matrix E: the sensory units also feel E @ (sensory state) (the quiet
                         registers' mean field, _quiet_field)
        noise_thread     draw the noise on the helper thread (None: NOISE_THREAD). The cached active-set check
                         passes False: its pieces draw little noise, and the hand-offs cost more than they save
        extra_drive      a constant push added to the drive of the sensory and mouth units (2 x width; the cached
                         check's mouth terms, _quiet_mouth_push)
        extra_mouth      a (width, width) mouth <- mouth matrix added to substrate.mouth_coupling for this run (the
                         cached check's live mouth loop, sparse_mouth_push "live")"""
    body = substrate.body
    rng = body.rng if rng is None else rng
    n_copies, n_units = substrate.state.shape
    if steps <= 0:
        return np.empty((0, n_copies, n_units), dtype=np.complex128)
    n_sensory = n_mouth = body.width
    first_hidden, n_registers = 2 * n_sensory, body.registers
    per_register = (n_units - 2 * n_sensory) // body.registers
    sensory, mouth = slice(0, n_sensory), slice(n_sensory, first_hidden)

    # Which registers take part in this run, and the positions of their hidden units.
    if simulated is not None:
        simulated = np.unique(np.asarray(simulated, dtype=np.int64))
    elif substrate.active_registers is None:
        simulated = np.arange(n_registers)
    else:
        simulated = np.unique(np.asarray(substrate.active_registers, dtype=np.int64))
    everyone = len(simulated) == n_registers
    hidden_by_register = first_hidden + simulated[:, None] * per_register + np.arange(per_register)[None, :]
    hidden = hidden_by_register.ravel()
    units = np.concatenate([np.arange(first_hidden), hidden])

    # The coupling blocks the step loop needs (only those among simulated units). With every register simulated the
    # hidden units are one contiguous stretch, and a slice copies only the block itself.
    C = body.C
    assert not (np.any(C[:n_sensory, :n_sensory]) or np.any(C[n_sensory:first_hidden, n_sensory:first_hidden])), \
        "the step loop skips the sensory-sensory and mouth-mouth blocks, so they must be zero"
    columns = slice(first_hidden, n_units) if everyone else hidden
    # A block scaled by exactly 0 (switched off: encoding mode, a decoupled gap, the encoding feedback gate) is all
    # zeros: it is made as zeros, without copying C. (The step loop skips its sums; the keys' zeros still feed the
    # feedforward match in a gap, where every |key row . sensory state| is exactly 0 either way.)
    mouth_on = substrate.mouth_hidden_scale != 0.0
    sensory_on = substrate.sensory_hidden_scale != 0.0
    feedback_on = sensory_on and substrate.sensory_feedback_scale != 0.0
    n_simulated = len(hidden)
    if mouth_on:
        mouth_from_hidden = np.ascontiguousarray(C[n_sensory:first_hidden, columns])
        hidden_from_mouth = np.ascontiguousarray(C[columns, n_sensory:first_hidden])
        if substrate.mouth_hidden_scale != 1.0:      # encoding mode: the mouth <-> register couplings scaled down
            mouth_from_hidden = mouth_from_hidden * substrate.mouth_hidden_scale
            hidden_from_mouth = hidden_from_mouth * substrate.mouth_hidden_scale
    else:
        mouth_from_hidden = np.zeros((n_mouth, n_simulated), dtype=np.complex128)
        hidden_from_mouth = np.zeros((n_simulated, n_mouth), dtype=np.complex128)
    if sensory_on:
        hidden_from_sensory = np.ascontiguousarray(C[columns, :n_sensory])
        if substrate.sensory_hidden_scale != 1.0:    # a decoupled gap: the sensory <-> register couplings scaled down
            hidden_from_sensory = hidden_from_sensory * substrate.sensory_hidden_scale
        input_gain = getattr(substrate, "input_gain", None)
        if input_gain is not None and float(substrate.plasticity) == 0.0:
            # stage 2 at scale (organism.py, context_mode "gain"): the context held from the cue's onset scales what
            # each slot hears from the senses (its key's input), never what it hears from anything else, and not while
            # keys learn (a tuning window hears the cue at unit gain, so the trace writes the key, not the gain)
            hidden_from_sensory = hidden_from_sensory * np.asarray(input_gain)[hidden][:, None]
    else:
        hidden_from_sensory = np.zeros((n_simulated, n_sensory), dtype=np.complex128)
    if feedback_on:
        sensory_from_hidden = np.ascontiguousarray(C[:n_sensory, columns])
        if substrate.sensory_hidden_scale != 1.0:
            sensory_from_hidden = sensory_from_hidden * substrate.sensory_hidden_scale
        if substrate.sensory_feedback_scale != 1.0:  # encoding feedback gate: only the register -> sensory half
            sensory_from_hidden = sensory_from_hidden * substrate.sensory_feedback_scale
    else:
        sensory_from_hidden = np.zeros((n_sensory, n_simulated), dtype=np.complex128)
    within_register = np.ascontiguousarray(C[hidden_by_register[:, :, None], hidden_by_register[:, None, :]]).reshape(
        len(simulated), per_register, per_register)

    # Each unit's drift coefficients, with this run's excitability offset added.
    excitability, cubic, quintic = body.drift_coefficients()
    if excitability_offset is not None:
        excitability = excitability + excitability_offset
    excitability = np.ascontiguousarray(np.broadcast_to(excitability, (n_copies, n_units))[:, units],
                                        dtype=np.float64)
    cubic = np.ascontiguousarray(cubic[units], dtype=np.float64)
    quintic = np.ascontiguousarray(quintic[units], dtype=np.float64)

    # The drive from outside: the cue clamp on the sensory units, the learning nudge on the mouth.
    drive = np.zeros((n_copies, n_units), dtype=np.complex128)
    if cue is not None:
        drive[:, sensory] = (CLAMP if clamp is None else clamp) * np.where(cue_mask, np.exp(1j * cue), 0.0)
    if target is not None and nudge != 0.0:
        drive[:, mouth] = (nudge / float(n_mouth)) * np.exp(1j * target)
    if extra_drive is not None:
        drive[:, :first_hidden] += np.asarray(extra_drive, dtype=np.complex128)[None, :]
    drive = np.ascontiguousarray(drive[:, units])

    # The frozen inhibition field, if the learning rule has set one.
    field_is_frozen = substrate.frozen_inhibition is not None
    frozen_field = (np.ascontiguousarray(np.broadcast_to(substrate.frozen_inhibition,
                                                         (n_copies, n_units - first_hidden))[:, hidden - first_hidden],
                                         dtype=np.float64)
                    if field_is_frozen else np.zeros((n_copies, 1)))

    state = np.ascontiguousarray(substrate.state[:, units], dtype=np.complex128)
    key_row_norms = (np.ascontiguousarray(np.linalg.norm(hidden_from_sensory, axis=1))
                     if substrate.feedforward_gain > 0.0 else np.ones(1))

    # The Hebbian trace (THE HEBBIAN TRACE above), if plasticity is on.
    plasticity = float(substrate.plasticity)
    tuned = np.zeros(len(hidden), dtype=np.bool_)
    if plasticity > 0.0:
        assert n_copies == 1, "plasticity changes the one body's couplings: run one copy"
        assert substrate.sensory_hidden_scale == 1.0, "no plasticity while the keys are switched off"
        assert body.key_weight is not None, "plasticity needs body.key_weight (organism.py, tuning)"
        key_weight = np.ascontiguousarray(body.key_weight[hidden - first_hidden], dtype=np.float64)
    else:
        key_weight = np.ones(1)
    n_records = (step_offset + steps) // record_every - step_offset // record_every if record_every else 0
    records = np.empty((max(n_records, 1), n_copies, len(units)), dtype=np.complex128)
    noise_size = math.sqrt(2.0 * TEMP * DT * float(getattr(substrate, "temperature_scale", 1.0)))
    mouth_heat = float(getattr(substrate, "mouth_temperature_scale", 1.0))
    mouth_coupling = getattr(substrate, "mouth_coupling", None)
    if extra_mouth is not None:
        mouth_coupling = extra_mouth if mouth_coupling is None else np.asarray(mouth_coupling) + extra_mouth
    use_mouth_from_mouth = mouth_coupling is not None
    mouth_from_mouth = (np.ascontiguousarray(mouth_coupling, dtype=np.complex128) if use_mouth_from_mouth
                        else np.zeros((1, 1), dtype=np.complex128))
    use_bank = getattr(substrate, "bank_state", None) is not None
    if use_bank:                                     # the slow bank (organism.py, THE SLOW BANK)
        bank_state = np.ascontiguousarray(substrate.bank_state, dtype=np.complex128).copy()
        bank_reads_hidden = bool(getattr(substrate, "bank_reads_hidden", False))
        if float(getattr(substrate, "bank_channel", 0.0)) > 0.0:
            bank_in = np.zeros((1, 1), dtype=np.complex128)     # the lit-gated channel does not read it (_steps)
        else:
            bank_in = substrate.bank_in[:, hidden - first_hidden] if bank_reads_hidden else substrate.bank_in
            bank_in = np.ascontiguousarray(bank_in, dtype=np.complex128)
        bank_rate = np.ascontiguousarray(substrate.bank_rate, dtype=np.float64)
        bank_sd = np.sqrt(2.0 * float(substrate.bank_temperature) * bank_rate * DT)   # heavy: stationary variance T
        bank_cap = float(substrate.bank_cap)
        bank_temperature = float(substrate.bank_temperature)
    else:
        bank_state = np.zeros((1, 1), dtype=np.complex128)
        bank_in = np.zeros((1, 1), dtype=np.complex128)
        bank_rate = bank_sd = np.zeros(1)
        bank_cap = 1.0
        bank_reads_hidden = False
        bank_temperature = 0.0
    bank_channel = float(getattr(substrate, "bank_channel", 0.0)) if use_bank else 0.0
    if bank_channel > 0.0:                           # the lit-gated channel: each bank unit's slot, among the simulated
        position = np.full(n_registers, -1, dtype=np.int64)
        position[simulated] = np.arange(len(simulated))
        bank_reg = np.ascontiguousarray(position[np.asarray(substrate.bank_slot, dtype=np.int64)])
    else:
        bank_reg = np.zeros(1, dtype=np.int64)
    bank_scale = float(getattr(substrate, "bank_scale", 0.0))
    bank_target = substrate_bank_target(substrate, allow_legacy_default=not (use_bank and bank_channel > 0.0))
    bank_heat = 2.0 * bank_temperature * DT
    bank_hold = bool(getattr(substrate, "bank_hold", False))
    bank_add = bool(use_bank and getattr(substrate, "bank_add", False))   # STRIKES THAT ADD (_steps; organism 11.193)
    resource = getattr(substrate, "bank_resource", None)    # STRIKE DEPRESSION (_steps): the simulated slots' resources
    use_resource = bool(bank_channel > 0.0 and resource is not None)
    if use_resource:
        if n_copies != 1:
            raise ValueError("strike depression (substrate.bank_resource) needs a single copy")
        resource_sim = np.ascontiguousarray(np.asarray(resource, dtype=np.float64)[simulated])
    else:
        resource_sim = _NO_RESOURCE
    resource_use = float(getattr(substrate, "resource_use", 0.0))
    open_bells = getattr(substrate, "bank_open", None)  # OPEN BANDS (_steps): bells the slot's resource does not gate
    use_open = bool(use_resource and open_bells is not None)
    bank_open = np.ascontiguousarray(np.asarray(open_bells, dtype=np.float64)) if use_open else _NO_OPEN
    omega = getattr(substrate, "bank_omega", None) if use_bank else None   # ROTATION (_steps)
    use_rot = bool(omega is not None and np.any(np.asarray(omega) != 0.0))
    bank_rot = (np.ascontiguousarray(np.exp(1j * np.asarray(omega, dtype=np.float64) * DT)) if use_rot
                else _NO_ROT)
    rot_all = bank_rot
    context_in = getattr(body, "context_in", None)          # stage 2 (11.97): the context columns, on the body
    context_length = float(getattr(substrate, "context_length", 0.0))
    use_context = bool(bank_channel > 0.0 and context_in is not None and context_length > 0.0)
    if use_context:
        hidden_from_bank = np.ascontiguousarray(context_in[hidden - first_hidden], dtype=np.complex128)
        power = float(getattr(substrate, "context_consistency", 0.0))
        success = getattr(body, "context_success", None)
        if power > 0.0 and success is not None:
            # context counts as much as it has predicted (organism.py, context_consistency): |S|^power per register,
            # S its success-context record (a leaky mean of unit vectors); a register with no success yet: 1
            # bias-corrected: a leaky mean started at zero, after n successes, has length (1 - (1 - rate)^n) even
            # when every sample agrees; dividing by that keeps a young memory's consistency honest (11.98)
            n = getattr(body, "context_success_n", np.zeros(len(success)))
            rate = float(getattr(substrate, "context_outcome_rate", 0.3))
            size = np.linalg.norm(success, axis=1) / np.maximum(1.0 - (1.0 - rate) ** n, 1e-12)
            consistency = np.where(n > 0, np.minimum(size, 1.0), 1.0) ** power
            per_unit = np.repeat(consistency, per_register)[hidden - first_hidden]
            hidden_from_bank = np.ascontiguousarray(hidden_from_bank * per_unit[:, None])
        context_trace = np.ascontiguousarray(body.context_trace[hidden - first_hidden], dtype=np.float64)
        # the bells reach the slots through the same broadcast gate as the senses (off in a decoupled gap)
        context_read = np.ascontiguousarray(substrate.context_read * float(substrate.sensory_hidden_scale),
                                            dtype=np.float64)
    else:
        hidden_from_bank = np.zeros((1, 1), dtype=np.complex128)
        context_trace = np.zeros(1)
        context_read = np.zeros(1)
    # the context is read relative to each bell's own slow average (adaptation, 11.98: what is different now)
    adapt = getattr(substrate, "bank_mean", None)
    bank_mean = (np.ascontiguousarray(adapt, dtype=np.complex128) if (use_context and adapt is not None)
                 else np.zeros(max(bank_state.shape[1], 1), dtype=np.complex128))
    no_bank_noise = np.zeros((1, 2, 1, 1))
    bank_rng = substrate.bank_rng if use_bank else None
    quiet_bells = None
    if reduced and use_bank and bank_channel > 0.0 and not use_context:
        if bank_hold:
            bank_rng = None                          # a held bank does not move: its noise is not drawn
        elif not np.all(bank_reg >= 0):
            loud_bells, quiet_bells = np.flatnonzero(bank_reg >= 0), np.flatnonzero(bank_reg < 0)
            all_bells, all_rates, all_sd = bank_state, bank_rate, bank_sd
            bank_state = np.ascontiguousarray(all_bells[:, loud_bells])
            bank_rate, bank_sd = all_rates[loud_bells], all_sd[loud_bells]
            bank_reg = np.ascontiguousarray(bank_reg[loud_bells])
            if use_open:
                bank_open = np.ascontiguousarray(bank_open[loud_bells])
            if use_rot:
                bank_rot = np.ascontiguousarray(bank_rot[loud_bells])

    # The blocks the step loop sums over, transposed and split into real and imaginary parts (_steps, HOW THE SUMS ARE
    # ORGANIZED); only those switched on in this run
    use_sensory_from_hidden, use_mouth_hidden = bool(feedback_on), bool(mouth_on)
    use_hidden_from_sensory = bool(sensory_on)
    unused = np.zeros((2, 1, 1))
    sensory_from_hidden_t = _split_transposed(sensory_from_hidden) if use_sensory_from_hidden else unused
    if use_mouth_hidden:                             # only the hidden units with an answer (_steps)
        answer_columns = np.flatnonzero(np.any(mouth_from_hidden != 0, axis=0))
        answer_rows = np.flatnonzero(np.any(hidden_from_mouth != 0, axis=1))
        mouth_from_hidden_t = _split_transposed(mouth_from_hidden[:, answer_columns])
        hidden_from_mouth_t = _split_transposed(hidden_from_mouth[answer_rows])
    else:
        answer_columns = answer_rows = np.empty(0, dtype=np.int64)
        mouth_from_hidden_t = hidden_from_mouth_t = unused
    hidden_from_sensory_t = (_split_transposed(hidden_from_sensory)
                             if use_hidden_from_sensory or float(substrate.feedforward_gain) > 0.0 else unused)
    mouth_from_mouth_t = _split_transposed(mouth_from_mouth) if use_mouth_from_mouth else unused
    use_sensory_from_sensory = effective_sensory is not None
    sensory_from_sensory_t = (_split_transposed(np.asarray(effective_sensory, dtype=np.complex128))
                              if use_sensory_from_sensory else unused)

    # Run, CHUNK steps of pre-drawn noise at a time (NOISE_THREAD: drawn ahead on a helper thread, in smaller chunks).
    kernel = getattr(substrate, "kernel", None) or KERNEL
    if kernel not in STEP_LOOPS:
        raise ValueError(f"kernel must be one of {sorted(STEP_LOOPS)}, not {kernel!r}")
    step_loop = STEP_LOOPS[kernel]
    threaded = NOISE_THREAD if noise_thread is None else bool(noise_thread)
    chunk = NOISE_THREAD_CHUNK if threaded else CHUNK
    sizes = [min(chunk, steps - done) for done in range(0, steps, chunk)]
    mouth_scale = math.sqrt(mouth_heat) if mouth_heat != 1.0 else 1.0     # the mouth runs hotter (explore_heat)
    draw_args = (rng, bank_rng, n_copies, n_units if draw_all else len(units),
                 bank_state.shape[1], slice(n_sensory, first_hidden), mouth_scale,
                 units if (draw_all and not everyone) else None)
    ahead = deque()
    if threaded and len(sizes) > 1:
        # one worker: the chunks are drawn one after another, in order, from each generator
        ahead.extend(_noise_worker().submit(_draw_noise, draw_args[0], draw_args[1], n, *draw_args[2:])
                     for n in sizes)
    n_recorded, done = 0, 0
    for n in sizes:
        noise, bank_noise = ahead.popleft().result() if ahead else _draw_noise(draw_args[0], draw_args[1], n,
                                                                                *draw_args[2:])
        if bank_noise is None:
            bank_noise = no_bank_noise
        n_recorded = step_loop(state, sensory_from_hidden, mouth_from_hidden, hidden_from_sensory, hidden_from_mouth,
                               within_register, excitability, cubic, quintic, drive,
                               2.0 * substrate.lateral_strength, substrate.lit_threshold, frozen_field, field_is_frozen,
                               DT, noise, noise_size, AMP_MAX, step_offset + done, record_every, records, n_recorded,
                               float(substrate.feedforward_gain), float(substrate.feedforward_floor), key_row_norms,
                               plasticity, float(substrate.key_length),
                               key_weight, float(substrate.sensory_feedback_scale), tuned,
                               use_sensory_from_hidden, use_mouth_hidden, use_hidden_from_sensory, use_mouth_hidden,
                               mouth_from_mouth, use_mouth_from_mouth,
                               bank_state, bank_in, bank_rate, bank_sd, bank_cap, bank_noise, use_bank,
                               bank_reads_hidden, bank_channel, bank_reg, bank_scale, bank_heat, bank_hold,
                               use_context, hidden_from_bank, context_read, context_trace, context_length,
                               bool(getattr(substrate, "context_plastic", False)), bank_mean,
                               sensory_from_hidden_t, mouth_from_hidden_t, hidden_from_sensory_t, hidden_from_mouth_t,
                               mouth_from_mouth_t, answer_columns, answer_rows, sensory_from_sensory_t,
                               use_sensory_from_sensory, bank_target, resource_sim, use_resource, resource_use,
                               getattr(substrate, "drift_step", "euler") == "rate", bank_open, use_open,
                               bank_rot, use_rot, bank_add)
        done += n
    if use_resource:                                 # the simulated slots' resources, used up by their strikes
        substrate.bank_resource[simulated] = resource_sim
    if use_bank:
        if quiet_bells is not None:                  # reduced: the quiet slots' bells, in closed form
            all_bells[:, loud_bells] = bank_state
            a = 1.0 - DT * all_rates[quiet_bells]
            a_n = a ** steps
            spread = np.where(np.abs(1.0 - a * a) > 1e-15, (1.0 - a_n * a_n) / np.where(a * a == 1.0, 1.0, 1.0 - a * a),
                              float(steps))
            draw = substrate.bank_rng.standard_normal((2, len(quiet_bells)))
            if use_rot:                              # ROTATION: the deterministic part turns; the noise is isotropic
                all_bells[0, quiet_bells] = all_bells[0, quiet_bells] * rot_all[quiet_bells] ** steps
            all_bells[0, quiet_bells] = (a_n * all_bells[0, quiet_bells]
                                         + all_sd[quiet_bells] * np.sqrt(spread) * (draw[0] + 1j * draw[1]))
            if math.isfinite(bank_cap):
                size = np.abs(all_bells[0, quiet_bells])
                all_bells[0, quiet_bells] *= np.minimum(1.0, bank_cap / np.maximum(size, 1e-300))
            bank_state = all_bells
        substrate.bank_state = bank_state
        if adapt_bank_mean and use_context and adapt is not None and not bank_hold:
            _adapt_bank_mean(substrate, steps, adapt)

    # Write the keys the trace changed back into the couplings (both halves: the mirror is the true conjugate, not the
    # gated copy the step loop used), and the trace sizes into the body.
    substrate.last_tuned = hidden[tuned] if plasticity > 0.0 else np.empty(0, dtype=np.int64)
    if plasticity > 0.0 and tuned.any():
        rows = hidden[tuned]
        new_keys = hidden_from_sensory[tuned]
        C[np.ix_(rows, np.arange(n_sensory))] = new_keys
        C[np.ix_(np.arange(n_sensory), rows)] = np.conj(new_keys).T
        body.key_weight[rows - first_hidden] = key_weight[tuned]
        if use_context and bool(getattr(substrate, "context_plastic", False)):
            # the context columns learned with the keys (11.97). Only when they were plastic: otherwise the step loop's
            # rows are the body's rows times the consistency factor, and writing them back shrank every lit memory's
            # context by that factor on every presentation, a failure leaving it shrunk (found 2026-10-26, 11.100)
            body.context_in[rows - first_hidden] = hidden_from_bank[tuned]
            body.context_trace[rows - first_hidden] = context_trace[tuned]

    # Write the new state back (silent registers end the run at zero, or keep their state with hold_silent) and
    # return the records at full size.
    if everyone:
        substrate.state = state
        return records[:n_recorded] if n_recorded else np.empty((0, n_copies, n_units), dtype=np.complex128)
    full = substrate.state.copy() if hold_silent else np.zeros((n_copies, n_units), dtype=np.complex128)
    full[:, units] = state
    substrate.state = full
    if not n_recorded:
        return np.empty((0, n_copies, n_units), dtype=np.complex128)
    out = np.zeros((n_recorded, n_copies, n_units), dtype=np.complex128)
    out[:, :, units] = records[:n_recorded]
    return out

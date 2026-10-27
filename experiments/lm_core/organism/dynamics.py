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
"""

from __future__ import annotations

import math

import numpy as np
from numba import njit

from .body import AMP_MAX, CLAMP, DT, TEMP

CHUNK = 512          # steps of noise drawn at once: bounds the memory used, without changing the order of the draws


@njit(cache=True)
def _steps(state, sensory_from_hidden, mouth_from_hidden, hidden_from_sensory, hidden_from_mouth, within_register,
           excitability, cubic, quintic, drive, lateral_rate, lit_threshold, frozen_field, field_is_frozen, dt,
           noise, noise_size, amp_max, steps_before, record_every, records, n_recorded, feedforward_gain,
           feedforward_floor, key_row_norms, plasticity, key_length, key_weight, feedback_scale, tuned,
           use_sensory_from_hidden, use_mouth_from_hidden, use_hidden_from_sensory, use_hidden_from_mouth,
           mouth_from_mouth, use_mouth_from_mouth,
           bank_state, bank_in, bank_rate, bank_sd, bank_cap, bank_noise, use_bank, bank_reads_hidden,
           bank_channel, bank_reg, bank_scale, bank_heat, bank_hold, use_context, hidden_from_bank, context_read,
           context_trace, context_length, context_plastic, bank_mean):
    """Advance `state` in place by one step per row of `noise` (the equation of motion at the top of this file).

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
    changes nothing, so the result is the same, only faster."""
    n_copies, n_units = state.shape
    n_sensory, n_mouth = sensory_from_hidden.shape[0], mouth_from_hidden.shape[0]
    first_hidden = n_sensory + n_mouth
    n_hidden = n_units - first_hidden
    n_registers = within_register.shape[0]
    per_register = within_register.shape[1] if n_registers > 0 else 1
    trace = np.empty(n_sensory, dtype=np.complex128)      # one key row's trace, while it is updated
    ctx_trace = np.empty(bank_state.shape[1], dtype=np.complex128)   # one context row's trace (stage 2)
    push = np.empty(n_units, dtype=np.complex128)
    power_above = np.empty(max(n_registers, 1))           # each register's power above the lit threshold
    inhibition = np.empty(max(n_hidden, 1))               # each hidden unit's inhibition this step
    for t in range(noise.shape[0]):
        for b in range(n_copies):
            # ---- 0. the slow bank (only with a bank): additive input, heavy noise, an amplitude cap ---------------
            if use_bank and bank_channel > 0.0 and not bank_hold:
                # the lit-gated channel (docstring above): one memory slot per bank unit
                for q in range(bank_state.shape[1]):
                    m = bank_reg[q]
                    g = 0.0
                    target = 0j
                    if m >= 0:
                        power = 0.0
                        for u in range(per_register):
                            w = state[b, first_hidden + m * per_register + u]
                            power += w.real * w.real + w.imag * w.imag
                            target += w
                        if power > lit_threshold:
                            g = bank_channel * (power - lit_threshold)
                        target = bank_scale * target / max(abs(target), 1e-300)     # the slot's phase, at the ceiling
                    zq = bank_state[b, q]
                    sd = math.sqrt(bank_sd[q] * bank_sd[q] + bank_heat * g)
                    zq = (zq + dt * (g * (target - zq) - bank_rate[q] * zq)
                          + sd * (bank_noise[t, 0, b, q] + 1j * bank_noise[t, 1, b, q]))
                    aq = abs(zq)
                    if aq > bank_cap:
                        zq = zq * (bank_cap / max(aq, 1e-300))
                    bank_state[b, q] = zq
            elif use_bank and not bank_hold:
                for q in range(bank_state.shape[1]):
                    acc = 0j
                    if bank_reads_hidden:
                        for j in range(n_hidden):
                            acc += bank_in[q, j] * state[b, first_hidden + j]
                    else:
                        for j in range(n_sensory):
                            acc += bank_in[q, j] * state[b, j]
                    zq = (bank_state[b, q] + dt * (acc - bank_rate[q] * bank_state[b, q])
                          + bank_sd[q] * (bank_noise[t, 0, b, q] + 1j * bank_noise[t, 1, b, q]))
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
            if use_sensory_from_hidden:
                for i in range(n_sensory):                                       # hidden -> sensory
                    acc = 0j
                    for k in range(n_hidden):
                        acc += sensory_from_hidden[i, k] * state[b, first_hidden + k]
                    push[i] += acc
            if use_mouth_from_hidden:
                for i in range(n_mouth):                                         # hidden -> mouth (the answers)
                    acc = 0j
                    for k in range(n_hidden):
                        acc += mouth_from_hidden[i, k] * state[b, first_hidden + k]
                    push[n_sensory + i] += acc
            if use_mouth_from_mouth:
                for i in range(n_mouth):                                         # mouth -> mouth (transient)
                    acc = 0j
                    for j in range(n_mouth):
                        acc += mouth_from_mouth[i, j] * state[b, n_sensory + j]
                    push[n_sensory + i] += acc
            for k in range(n_hidden):                                            # sensory, mouth and own register
                acc = 0j                                                         #   -> hidden unit k
                if use_hidden_from_sensory:
                    for j in range(n_sensory):
                        acc += hidden_from_sensory[k, j] * state[b, j]
                if use_hidden_from_mouth:
                    for j in range(n_mouth):
                        acc += hidden_from_mouth[k, j] * state[b, n_sensory + j]
                m = k // per_register                                            # k's register (among the simulated)
                a = k - m * per_register                                         # k's position inside it
                for q in range(per_register):
                    acc += within_register[m, a, q] * state[b, first_hidden + m * per_register + q]
                if use_context:                                                  # the bells of the other rows
                    ctx = 0j
                    for q in range(bank_state.shape[1]):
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
            if feedforward_gain > 0.0:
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
                        current = 0j
                        for j in range(n_sensory):
                            current += hidden_from_sensory[k, j] * state[b, j]
                        match += abs(current) / (key_row_norms[k] * sensory_size + 1e-12)
                    match = match / per_register - feedforward_floor
                    if match > 0.0:
                        total_match += match
                for k in range(n_hidden):
                    inhibition[k] += feedforward_gain * total_match

            # ---- 4. the step itself (inhibition applied exactly, as a shrinking factor) ---------------------------
            for i in range(first_hidden):
                state[b, i] = state[b, i] + dt * push[i]
            for k in range(n_hidden):
                state[b, first_hidden + k] = ((state[b, first_hidden + k] + dt * push[first_hidden + k])
                                              * math.exp(-dt * inhibition[k]))

            # ---- 5. thermal noise, then the safety rail ------------------------------------------------------------
            for i in range(n_units):
                z = state[b, i] + noise_size * (noise[t, 0, b, i] + 1j * noise[t, 1, b, i])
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
                        sensory_from_hidden[j, k] = c.conjugate() * feedback_scale
                    if key_row_norms.shape[0] == n_hidden:
                        key_row_norms[k] = key_length
                    if use_context and context_plastic:                          # its context columns (11.97)
                        row = 0.0
                        for q in range(bank_state.shape[1]):
                            c = hidden_from_bank[k, q]
                            row += c.real * c.real + c.imag * c.imag
                        to_trace = context_trace[k] / math.sqrt(row) if row > 0.0 else 0.0
                        size = 0.0
                        for q in range(bank_state.shape[1]):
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
                        for q in range(bank_state.shape[1]):
                            hidden_from_bank[k, q] = ctx_trace[q] * to_key
                    tuned[k] = True
        if record_every > 0 and (steps_before + t + 1) % record_every == 0:
            records[n_recorded, :, :] = state[:, :]
            n_recorded += 1
    return n_recorded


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
    """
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
    if substrate.active_registers is None:
        simulated = np.arange(n_registers)
    else:
        simulated = np.unique(np.asarray(substrate.active_registers, dtype=np.int64))
    hidden_by_register = first_hidden + simulated[:, None] * per_register + np.arange(per_register)[None, :]
    hidden = hidden_by_register.ravel()
    units = np.concatenate([np.arange(first_hidden), hidden])

    # The coupling blocks the step loop needs (only those among simulated units).
    C = body.C
    assert not (np.any(C[:n_sensory, :n_sensory]) or np.any(C[n_sensory:first_hidden, n_sensory:first_hidden])), \
        "the step loop skips the sensory-sensory and mouth-mouth blocks, so they must be zero"
    sensory_from_hidden = np.ascontiguousarray(C[:n_sensory][:, hidden])
    mouth_from_hidden = np.ascontiguousarray(C[n_sensory:first_hidden][:, hidden])
    hidden_from_sensory = np.ascontiguousarray(C[hidden][:, :n_sensory])
    hidden_from_mouth = np.ascontiguousarray(C[hidden][:, n_sensory:first_hidden])
    if substrate.mouth_hidden_scale != 1.0:          # encoding mode: the mouth <-> register couplings scaled down
        mouth_from_hidden = mouth_from_hidden * substrate.mouth_hidden_scale
        hidden_from_mouth = hidden_from_mouth * substrate.mouth_hidden_scale
    if substrate.sensory_hidden_scale != 1.0:        # a decoupled gap: the sensory <-> register couplings scaled down
        sensory_from_hidden = sensory_from_hidden * substrate.sensory_hidden_scale
        hidden_from_sensory = hidden_from_sensory * substrate.sensory_hidden_scale
    input_gain = getattr(substrate, "input_gain", None)
    if input_gain is not None and float(substrate.plasticity) == 0.0:
        # stage 2 at scale (organism.py, context_mode "gain"): the context held from the cue's onset scales what each
        # slot hears from the senses (its key's input), never what it hears from anything else, and not while keys
        # learn (a tuning window hears the cue at unit gain, so the trace writes the key, not the gain)
        hidden_from_sensory = hidden_from_sensory * np.asarray(input_gain)[hidden][:, None]
    if substrate.sensory_feedback_scale != 1.0:      # encoding feedback gate: only the register -> sensory half
        sensory_from_hidden = sensory_from_hidden * substrate.sensory_feedback_scale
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
    n_records = steps // record_every if record_every else 0
    records = np.empty((max(n_records, 1), n_copies, len(units)), dtype=np.complex128)
    noise_size = math.sqrt(2.0 * TEMP * DT * float(getattr(substrate, "temperature_scale", 1.0)))
    mouth_heat = float(getattr(substrate, "mouth_temperature_scale", 1.0))
    mouth_coupling = getattr(substrate, "mouth_coupling", None)
    use_mouth_from_mouth = mouth_coupling is not None
    mouth_from_mouth = (np.ascontiguousarray(mouth_coupling, dtype=np.complex128) if use_mouth_from_mouth
                        else np.zeros((1, 1), dtype=np.complex128))
    use_bank = getattr(substrate, "bank_state", None) is not None
    if use_bank:                                     # the slow bank (organism.py, THE SLOW BANK)
        bank_state = np.ascontiguousarray(substrate.bank_state, dtype=np.complex128).copy()
        bank_reads_hidden = bool(getattr(substrate, "bank_reads_hidden", False))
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
    bank_heat = 2.0 * bank_temperature * DT
    bank_hold = bool(getattr(substrate, "bank_hold", False))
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

    # Run, CHUNK steps of pre-drawn noise at a time.
    n_recorded, done = 0, 0
    while done < steps:
        n = min(CHUNK, steps - done)
        noise = rng.standard_normal((n, 2, n_copies, len(units)))
        bank_noise = (substrate.bank_rng.standard_normal((n, 2, n_copies, bank_state.shape[1])) if use_bank
                      else no_bank_noise)
        if mouth_heat != 1.0:                        # the mouth runs hotter (organism.py, explore_heat)
            noise[:, :, :, n_sensory:first_hidden] *= math.sqrt(mouth_heat)
        n_recorded = _steps(state, sensory_from_hidden, mouth_from_hidden, hidden_from_sensory, hidden_from_mouth,
                            within_register, excitability, cubic, quintic, drive,
                            2.0 * substrate.lateral_strength, substrate.lit_threshold, frozen_field, field_is_frozen,
                            DT, noise, noise_size, AMP_MAX, done, record_every, records, n_recorded,
                            float(substrate.feedforward_gain), float(substrate.feedforward_floor), key_row_norms,
                            plasticity, float(substrate.key_length),
                            key_weight, float(substrate.sensory_feedback_scale), tuned,
                            bool(substrate.sensory_hidden_scale != 0.0 and substrate.sensory_feedback_scale != 0.0),
                            bool(substrate.mouth_hidden_scale != 0.0), bool(substrate.sensory_hidden_scale != 0.0),
                            bool(substrate.mouth_hidden_scale != 0.0), mouth_from_mouth, use_mouth_from_mouth,
                            bank_state, bank_in, bank_rate, bank_sd, bank_cap, bank_noise, use_bank,
                            bank_reads_hidden, bank_channel, bank_reg, bank_scale, bank_heat, bank_hold,
                            use_context, hidden_from_bank, context_read, context_trace, context_length,
                            bool(getattr(substrate, "context_plastic", False)), bank_mean)
        done += n
    if use_bank:
        substrate.bank_state = bank_state
        if use_context and adapt is not None and not bank_hold:
            alpha = 1.0 - math.exp(-steps * DT * float(substrate.bank_adapt_rate))
            substrate.bank_mean = adapt + alpha * (bank_state[0] - adapt)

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

    # Write the new state back (silent registers end the run at zero) and return the records at full size.
    if substrate.active_registers is None:
        substrate.state = state
        return records[:n_recorded] if n_recorded else np.empty((0, n_copies, n_units), dtype=np.complex128)
    full = np.zeros((n_copies, n_units), dtype=np.complex128)
    full[:, units] = state
    substrate.state = full
    if not n_recorded:
        return np.empty((0, n_copies, n_units), dtype=np.complex128)
    out = np.zeros((n_recorded, n_copies, n_units), dtype=np.complex128)
    out[:, :, units] = records[:n_recorded]
    return out

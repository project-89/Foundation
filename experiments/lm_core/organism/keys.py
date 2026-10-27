"""
KEYS: how a register recognizes a cue, and how its key learns
=============================================================

Every register has a KEY: its couplings from the sensory units (body.py, "where memories are kept"). For each of the
register's two hidden units, the key is one row of the coupling matrix C: a list of `width` complex numbers, one per
sensory unit.

When the sensory units are doing something (a cue is clamped on them), each hidden unit receives a current from them:

    current = sum over sensory units j of  key[j] * sensory_state[j]

If the key's phases line up with the sensory phases, all these terms point the same way and add up to a big current.
If they don't, the terms point every which way and mostly cancel. The KEY MATCH measures exactly this, scaled to run
from 0 to 1:

    match = | key . pattern | / ( |key| * |pattern| )          (per hidden unit; then averaged over the register's two)

    1    the key is the pattern (up to one common phase rotation: the absolute value throws that away, so the match is
         global-phase invariant, like every readout in this package)
    ~1/sqrt(width)   the key is unrelated to the pattern (random overlap; smaller on a wider body, which is why width is
         signal fidelity)

The match is a property of the couplings alone, computed by arithmetic: it is what the cue's current into the register
WOULD be, normalized, not a measurement of the running dynamics. It is the organism's main computed signal, used in:
    the screen's ranking of registers (organism.py, selection="screen")
    the "familiar or new?" decision (organism.py, both selections)
    the acceptance test for a familiar cue's winner (filing.py)
    the evidence gate's collision test (filing.py)
    the overlap test for merging duplicates (filing.py; there one key is matched against another)
    the beat's recognition tests (organism.py)
and, as a physical quantity, in the feedforward inhibition (dynamics.py, which computes it from the live sensory state,
amplitudes included).

The second half of this file is the KEY UPDATE: how a register's key moves toward the cues it is used for.
"""

from __future__ import annotations

import numpy as np

from .body import INIT_PH, enforce_coupling_rules_on


def cue_pattern(cue, mask):
    """A cue as a pattern of unit phasors: exp(i * phase) on the sensory units that carry the cue, 0 on the rest."""
    return np.where(mask, np.exp(1j * cue), 0.0)


def key_match(C, register_units, width, cue, mask):
    """The key match of ONE register (its hidden unit positions in `register_units`) with a cue, from the coupling
    matrix C. Returns a number from 0 to 1."""
    pattern = cue_pattern(cue, mask)
    keys = C[np.ix_(register_units, np.arange(width))]
    return float(np.mean(np.abs(keys @ pattern) / (np.linalg.norm(keys, axis=1) * np.linalg.norm(pattern) + 1e-12)))


def context_match(rows, bank, other):
    """Stage 2 (11.97): how well a register's context columns (`rows`: its units x bank units) line up with the bells
    now, counting only the bells of OTHER registers' rows (`other`: a boolean per bank unit). From 0 to 1."""
    b = np.where(other, bank, 0.0)
    norms = np.linalg.norm(rows, axis=1) * np.linalg.norm(b) + 1e-12
    return float(np.mean(np.abs(rows @ b) / norms))


def all_key_matches(C, body, pattern):
    """The key match of EVERY register with a complex pattern on the sensory units (a cue_pattern, or any drive).
    Returns one number per register."""
    keys = C[body.first_hidden:, :body.width]
    per_unit = np.abs(keys @ pattern) / (np.linalg.norm(keys, axis=1) * np.linalg.norm(pattern) + 1e-12)
    return per_unit.reshape(body.registers, -1).mean(axis=1)


# =====================================================================================================================
# THE KEY UPDATE
#
# When a register wins a cue and is accepted (filing.py), its key is pulled toward what the cue looked like FROM THE
# REGISTER'S POINT OF VIEW during the competition. The measurement is the correlation between each of the register's
# hidden units and each sensory unit over the recorded end of the competition:
#
#     sample[k, j] = average over time of  w_k * conj(w_j)        (k: the register's units, j: the sensory units)
#
# While the register is lit and the cue clamps the sensory units, this correlation has the cue's phase pattern (seen
# through the register's own phase), so it is a picture of the cue. The new key is the running average of these
# pictures over every presentation the register has accepted:
#
#     key after n+1 presentations = (n * key after n + new sample) / (n + 1)
#
# so a register that has filed one cue many times has a sharp, stable key for it, and one odd presentation moves it
# only by 1/(n+1). The very first sample REPLACES the random birth key outright.
#
# Each key row is rescaled to the same length before and after averaging: sqrt(width) * INIT_PH, the length a random
# birth key has on average. Every key keeps the same total strength for its whole life, so a register can never win
# a competition because its key has grown LARGER, only because it is better ALIGNED with the cue.
#
# This is a rule computed by the organism's bookkeeping, not a physical process (LEDGER.md lists it among the
# mechanisms owed to the physics). The older code calls it crm_key.
#
# THE KEY HAS TWO WRITERS. This update runs when a register is accepted for a presentation, which is BEFORE the world
# says whether the answer was right (and the evidence gate may undo it afterwards, filing.py). The learning rule
# (organism.py, equilibrium propagation) also writes a rewarded register's key rows, along with its answer. That second
# write is small for the key (it changed the key's length by under 1% in a measured run), and the next update below
# folds the key as it then is, nudge included, into its running average and rescales it. In practice the key is set by
# this update and the answer by the learning rule.
# =====================================================================================================================
def update_key(body, register_units, samples, presentations_so_far):
    """Pull a register's key toward the cue it just won (the running average above), in place in body.C.

    samples: the states recorded at the end of the competition, shape (time, copies, n_units).
    presentations_so_far: how many presentations this register had accepted before this one. The caller adds 1."""
    width = body.width
    sensory = np.arange(width)
    key_length = float(np.sqrt(width)) * INIT_PH
    recorded = samples.reshape(-1, body.n_units)
    hidden_states, sensory_states = recorded[:, register_units], recorded[:, body.sensory]
    sample = (hidden_states.T @ np.conj(sensory_states)) / recorded.shape[0]
    sample = sample * (key_length / np.maximum(np.linalg.norm(sample, axis=1, keepdims=True), 1e-12))
    n = presentations_so_far
    old_key = body.C[np.ix_(register_units, sensory)]
    new_key = sample if n == 0 else (n * old_key + sample) / (n + 1)
    new_key = new_key * (key_length / np.maximum(np.linalg.norm(new_key, axis=1, keepdims=True), 1e-12))
    C = body.C
    C[np.ix_(register_units, sensory)] = new_key
    C[np.ix_(sensory, register_units)] = np.conj(new_key).T          # the mirror entries (Hermitian symmetry)
    enforce_coupling_rules_on(C, register_units, body.allowed_bonds)


# =====================================================================================================================
# THE HEBBIAN TRACE: the key learned by physics (organism.py, tuning="hebbian"; the step is in dynamics.py)
#
# The computed update above records what the register heard (the correlations w_k conj(w_j) between its units and the
# sensory units) and writes their running average into the key. The physical law does the same thing without recording
# anything. Each key coupling carries a TRACE that grows by what its two ends do together, while the register is lit:
#
#     d trace_kj / dt  =  TRACE_RATE * w_k * conj(w_j)            (only while k's register is lit and plasticity is on)
#
# and the hidden unit divides its key couplings by their total, so the key is the trace's direction at the standard
# length:
#
#     key_k  =  KEY_LENGTH * trace_k / |trace_k|
#
# WHY THIS IS THE RUNNING AVERAGE. After n hearings the trace is the birth key plus the sum of what each hearing added,
# so its direction is the average of the hearings (each weighted by its size), and the next hearing moves it by about
# 1/(n+1) of the way: the 1/(n+1) schedule of the computed rule, with no counter anywhere. The register's plasticity
# falls as its trace grows. (The canon's stated physical counterpart of the computed rule is "Hebbian P-H plasticity at
# rate 1/(n+1) with norm homeostasis", v14 MECHANISMS_V014q3k.md L03; here the rate comes from the accumulation.)
#
# WHAT DIFFERS FROM THE COMPUTED RULE.
#   - Each hearing is weighted by its size, |integral of w_k conj(w_j)|: the register's amplitude, the sensory
#     amplitudes, the time it was lit, and how steadily it held its phase to the senses. A hearing during which the
#     register's phase wandered writes less (the size of an average is at most the average of the sizes, equal only
#     when phase-locked). The computed rule gives every hearing the same weight.
#   - The birth key is not thrown away at the first hearing; it keeps the weight of its own length, about 2% after the
#     first tuning window at width 64 (organism.py, TRACE_RATE).
#   - The key changes DURING the window, step by step, so the register hears the cue through a key that is already
#     turning toward it.
#
# WHAT IS LOCAL. Each coupling's trace needs only its own two units. The normalization needs one number per hidden unit:
# the size of its own trace (heterosynaptic scaling: a unit's total key strength is held fixed, so a register can only
# win by being better aligned, never by being louder, exactly as with the computed rule). Which registers learn is
# decided by the lit test (power above LIT_THRESHOLD), per register, so a register's two key rows learn together and
# stay proportional (EPWriteGrowth.crm_keeps_proportional). The plasticity switch is a broadcast.
#
# WHAT IS STILL BOOKKEEPING AROUND IT. The filing rules that rewrite keys directly (merging duplicates, freeing a stale
# register, undoing a trial) set the trace sizes to match (filing.py).
# =====================================================================================================================
def birth_trace(width):
    """The trace size a newborn key starts with: the standard key length, sqrt(width) * INIT_PH."""
    return float(np.sqrt(width)) * INIT_PH

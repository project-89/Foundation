"""
EVENT-DRIVEN PRESENTATIONS: a presentation whose cost does not grow with the number of quiet oscillators
=======================================================================================================

In a presentation only a handful of registers ever light. Simulating all R registers for every one of ~3,300 steps
costs O(steps x R x W). This file runs the same presentation with the physics of dynamics.py, but simulates only an
ACTIVE SET, and treats everything else in closed form:

  THE ONSET READING (context_mode "gain"; organism._gain_onset). Every bell is brought up to date in closed form (they
      are LAZY: a bell whose slot is not simulated sees a closed channel, g = 0, so z <- a^n z + noise of the summed
      variance, a = 1 - dt rate, is exact in distribution; dynamics.py does the same per run in reduced mode); then the
      reading a = context_read (|z| - amp_mean), the slow averages, |a| = 1, every slot's row match W.a (rows SPARSE:
      only slots with a context row), and the held input gains (the "bar" rule). O(bank) once per presentation.
  THE GAP (decoupled, every excitability lowered by the clear depth). The registers with power are simulated; every
      other register is on its own and forgets (kappa x duration >= 4), so it is redrawn from a lone unit's
      stationary distribution (dynamics._thermalize). O(R) draws.
  THE RACE. One key-match pass of the CUE over all registers (a matrix-vector product of the keys with the cue, the
      only O(R x W) work of the race); the candidates are the active-set rule's: the top sparse_top registers by match,
      every register whose match is at least the floor, every register with power. Only they are simulated. During the
      race the feedback is off (encoding_feedback 0) and the mouth is disconnected, so a quiet register cannot touch the
      simulated ones: it cannot light (a register outside the set that would have won is a MISSED WINNER, measured
      statistically against the dense run), and with the floor at or below the feedforward floor it adds no feedforward
      inhibition. The race is exact up to missed winners.
  THE RECALL AND THE LEARNING WINDOWS. At every run's start one key-current pass over all registers with the live
      senses (O(R x W)) gives: the previous run's quiet units' fixed points (they are set there, as dynamics._run_sparse
      does), every register's live match (the active-set rule and the feedforward total), and the inhibition the quiet
      units feel. The quiet registers' push on the senses is the MEAN FIELD of dynamics._quiet_field,
          E = feedback x c x sum over quiet units of g_k conj(K_k)^T K_k,
      with c the fixed-point coefficient (the same for every quiet unit: same excitability, same inhibition). The sum is
      a GRAM MATRIX: kept for all units (G_all = K^H K, W x W, updated only when keys change), corrected for the few
      units whose gain is not the neutral gain, minus the simulated units' own terms: O(|active| x W^2) per run, not
      O(R x W^2).
  THE LEARNING WINDOWS' extras: the tuning window's Hebbian trace (only lit registers learn: they are simulated; G_all
      follows their key change), the frozen field (lateral from the lit registers, feedforward from the live match of
      every register), the held bank (the lazy bells' clock stops).
The active set is simulated by dynamics._steps itself (the organism's compiled loop), so its physics is the organism's.

DENSE MODE runs the very same presentation with every register and every bell simulated every step (the reference).

What is O(R) per presentation and cannot be avoided this way: the key-match passes (one per run, R x W complex
multiply-adds each; on the GPU with backend="mps"), the onset reading over all bells (O(bank)), the gap's
thermalization (O(R) draws), a few O(R) vector operations (powers, top-k). What is O(1) in R: the stepping.

The presentation (organism timing, d369 organism; learn=False is an evaluation):
    onset reading -> gap 100 -> race 600 + 200 recorded (winner) -> [tune 200, plastic] -> recall 600 + 200 recorded
    (action read from the mouth) -> [two learning windows of 800 (600 + 200 recorded), nudged + then -, frozen field,
    held bank]                                     (learn=True: 3,500 steps; evaluation: 1,700 steps)
Nothing is written to the couplings by this file except the tuning window's Hebbian trace (no filing, no equilibrium-
propagation write): it is the physics of a presentation, at any size.

usage: python3 -m lm_core.organism.scale.event agree OUT.json      the statistical check against dense, small R
       python3 -m lm_core.organism.scale.event time OUT.jsonl [--R ...] [--backend cpu,mps]   ms per presentation
       python3 -m lm_core.organism.scale.event physics OUT.jsonl [--R ...]   the physics at scale (senses, E, winners)
"""
from __future__ import annotations

import argparse
import copy
import inspect
import json
import math
import os
import sys
import time
from dataclasses import dataclass, field

for _v in ("OMP_NUM_THREADS", "MKL_NUM_THREADS", "VECLIB_MAXIMUM_THREADS", "NUMBA_NUM_THREADS", "OPENBLAS_NUM_THREADS"):
    os.environ.setdefault(_v, "1")

import numpy as np                                            # noqa: E402

HERE = os.path.dirname(os.path.abspath(__file__))
EXPERIMENTS = os.path.abspath(os.path.join(HERE, "..", "..", ".."))
if EXPERIMENTS not in sys.path:
    sys.path.insert(0, EXPERIMENTS)

from lm_core.organism import dynamics                         # noqa: E402
from lm_core.organism.body import (AMP_MAX, CLAMP, CUBIC_HIDDEN, DT, EXCITABILITY_HIDDEN, EXCITABILITY_IO,  # noqa
                                   INIT_PH, QUINTIC_HIDDEN, TEMP, read_mouth)
from lm_core.organism.scale import kernel as K                # noqa: E402

# organism.py's constants for the d369 organism (selection "physical", gap "decoupled", mouth_gap "gap",
# encoding_feedback 0, tuning "hebbian", context_mode "gain" with gain_rule "bar")
GAP, WINDOW, RECORD, RECORD_EVERY, TUNE = 100, 800, 200, 4, 200
CLEAR_DEPTH = 8.0
TRACE_RATE = 4.0
NUDGE = 4.0
LATERAL_RATE = 2.0 * K.LATERAL_STRENGTH
LIT = K.LIT_THRESHOLD
FF_GAIN, FF_FLOOR = K.FEEDFORWARD_GAIN, K.FEEDFORWARD_FLOOR
DRIFT_RATE = False      # THE RATE STEP (dynamics.py; DESIGN 11.145): the hidden units' own drift as a factor;
#                        False = the explicit step every earlier run used (--drift-rate sets it)
SPARSE_TOP, SPARSE_POWER, SPARSE_MATCH = 8, 0.25, 0.18
QUIET_RELAX = 0.05
CONTEXT_ADAPT = 100.0
GAIN_BAR, GAIN_RAMP, GAIN_NEUTRAL, GAIN_UP, CONTEXT_GAIN = 0.15, 0.15, 0.85, 0.4, 0.4
NOISE_SIZE = math.sqrt(2.0 * TEMP * DT)
CHUNK = 512
STEPS_PARAMS = inspect.signature(dynamics._steps.py_func).parameters


# =====================================================================================================================
# The organism in the scalable layout, with its moving state
# =====================================================================================================================
@dataclass
class EventOrganism:
    W: int
    R: int
    P: int
    keys: np.ndarray            # (H, W) complex: C[hidden, senses]
    key_weight: np.ndarray      # (H,) the Hebbian traces' sizes
    ans_units: np.ndarray       # (A,) hidden units with an answer
    answers: np.ndarray         # (W, A) complex: C[mouth, ans_units]
    within: np.ndarray          # (R, P, P) complex
    ctx_ptr: np.ndarray         # CSR rows of ctx_w (registers x bank): row m is cols[ptr[m]:ptr[m+1]]
    ctx_cols: np.ndarray
    ctx_vals: np.ndarray
    bells: np.ndarray           # (Q,) complex, bell q = rate k x R + slot m
    bell_clock: np.ndarray      # (Q,) int: the bank clock at each bell's last update
    bank_rate: np.ndarray       # (Q,) per time unit
    amp_mean: np.ndarray        # (Q,) the bells' slow average amplitudes
    context_read: np.ndarray    # (Q,)
    state: np.ndarray           # (n,) complex: [senses | mouth | hidden]
    action_codes: np.ndarray    # (actions, W)
    rng: np.random.Generator
    bank_rng: np.random.Generator
    bank_clock: int = 0
    G_all: np.ndarray | None = None   # (W, W) sum_k conj(K_k)^T K_k
    key_norm: np.ndarray | None = None
    backend: str = "cpu"
    _keys_dev: object = None
    stats: dict = field(default_factory=dict)
    bank_target: str | None = None

    @property
    def H(self):
        return self.R * self.P

    @property
    def Q(self):
        return self.bells.shape[0]

    @property
    def n(self):
        return 2 * self.W + self.H

    @property
    def n_oscillators(self):
        return self.n + self.Q

    def refresh_gram(self):
        self.G_all = self.keys.conj().T @ self.keys
        self.key_norm = np.linalg.norm(self.keys, axis=1)
        self._keys_dev = None

    def copy(self, seed, share_keys=False):
        """An independent copy with its own noise streams. share_keys: the keys (H x W, the big block) are shared, not
        copied (timing at large R: a tuning window then moves a few rows of the shared keys)."""
        other = copy.copy(self)
        for k in ("key_weight", "bells", "bell_clock", "amp_mean", "state", "G_all", "key_norm", "within"):
            setattr(other, k, getattr(self, k).copy())
        if not share_keys:
            other.keys = self.keys.copy()
        other.rng = np.random.default_rng([seed, 1])
        other.bank_rng = np.random.default_rng([seed, 2])
        other.stats = {}
        other._keys_dev = self._keys_dev
        return other


def from_organism(org):
    """The scalable layout of a real organism (built by gate.make_organism, context_mode "gain")."""
    body, sub = org.body, org.substrate
    W, R, f = body.width, body.registers, body.first_hidden
    P = (body.n_units - f) // R
    C = body.C
    answers = C[W:f, f:]
    ans_units = np.flatnonzero(np.any(answers != 0, axis=0))
    hid = np.arange(f, body.n_units).reshape(R, P)
    within = C[hid[:, :, None], hid[:, None, :]]
    ctx = np.asarray(body.ctx_w)[:, :sub.bank_state.shape[1]]
    ptr, cols, vals = [0], [], []
    for m in range(R):
        nz = np.flatnonzero(ctx[m])
        cols.extend(nz.tolist())
        vals.extend(ctx[m, nz].tolist())
        ptr.append(len(cols))
    Q = sub.bank_state.shape[1]
    assert np.array_equal(np.asarray(sub.bank_slot), np.tile(np.arange(R), Q // R)), "tiled bank layout expected"
    bt = dynamics.BANK_TARGET_NAMES[dynamics.substrate_bank_target(sub)]
    if bt != "monopole":
        raise ValueError(f"scale/event.py supports only bank_target='monopole', got {bt!r}")
    eo = EventOrganism(W=W, R=R, P=P, keys=C[f:, :W].copy(), key_weight=np.asarray(body.key_weight, float).copy(),
                       ans_units=ans_units, answers=answers[:, ans_units].copy(), within=within.copy(),
                       ctx_ptr=np.asarray(ptr), ctx_cols=np.asarray(cols, dtype=np.int64),
                       ctx_vals=np.asarray(vals, float), bells=sub.bank_state[0].copy(),
                       bell_clock=np.zeros(Q, dtype=np.int64), bank_rate=np.asarray(sub.bank_rate, float).copy(),
                       amp_mean=np.asarray(sub.amp_mean, float).copy(),
                       context_read=np.asarray(sub.context_read, float).copy(), state=sub.state[0].copy(),
                       action_codes=np.asarray(org.action_codes), rng=np.random.default_rng(0),
                       bank_rng=np.random.default_rng(1), bank_target=bt)
    eo.refresh_gram()
    return eo


def from_organ(organ: K.Organ, ctx_fanin=16, seed=0):
    """The scalable layout of a synthetic organism (kernel.synthetic_organ): memories have context rows of ctx_fanin
    bells of other slots (unit length), answers toward their action patterns."""
    rng = np.random.default_rng([seed, 77])
    W, R, P = organ.W, organ.R, organ.P
    Q = organ.Q
    ptr, cols, vals = [0], [], []
    mem = set(int(m) for m in organ.memories)
    for m in range(R):
        if m in mem and ctx_fanin:
            c = rng.choice(Q, size=ctx_fanin, replace=False)
            c = c[c % R != m]
            v = rng.standard_normal(c.size)
            v /= np.linalg.norm(v)
            cols.extend(c.tolist())
            vals.extend(v.tolist())
        ptr.append(len(cols))
    codes = organ.codes
    read = K.CONTEXT_SCALE * (1.0 - np.exp(-np.repeat(K.BANK_RATES[:Q // R], R))) / (1.0 - np.exp(-1.0))
    # born quiet: senses and mouth at random phases (amplitude ~1), every hidden unit near rest (a lone unit's thermal
    # spread under the gap's depth), so that the first presentation starts like any later one
    state = 0.5 * (rng.standard_normal(2 * W + organ.H) + 1j * rng.standard_normal(2 * W + organ.H))
    state[2 * W:] *= math.sqrt(TEMP / (CLEAR_DEPTH - EXCITABILITY_HIDDEN)) / 0.5
    eo = EventOrganism(W=W, R=R, P=P, keys=organ.keys, key_weight=np.full(organ.H, math.sqrt(W) * INIT_PH),
                       ans_units=organ.ans_units.copy(), answers=organ.answers.copy(), within=organ.within.copy(),
                       ctx_ptr=np.asarray(ptr), ctx_cols=np.asarray(cols, dtype=np.int64),
                       ctx_vals=np.asarray(vals, float), bells=organ.bells.copy(),
                       bell_clock=np.zeros(Q, dtype=np.int64), bank_rate=organ.bank_rate.copy(),
                       amp_mean=np.abs(organ.bells) * 0.9, context_read=read, state=state, action_codes=codes,
                       rng=np.random.default_rng(seed), bank_rng=np.random.default_rng(seed + 1),
                       bank_target="monopole")
    eo.refresh_gram()
    return eo


# =====================================================================================================================
# The O(R) passes (CPU numpy, or the GPU through torch)
# =====================================================================================================================
def key_currents(eo, senses):
    """K s for every hidden unit: (H,) complex. On MPS: float32, one matrix-vector product on the GPU."""
    if eo.backend == "mps":
        import torch
        if eo._keys_dev is None:                                # upload in pieces (no full float64 host copy)
            dev = torch.empty((eo.H, 2 * eo.W), dtype=torch.float32, device="mps")
            step = 1 << 18
            for i in range(0, eo.H, step):
                dev[i:i + step] = K._cat_block(eo.keys[i:i + step], torch.device("mps"), torch.float32)
            eo._keys_dev = dev
        s = torch.as_tensor(np.concatenate([senses.real, senses.imag]), dtype=torch.float32, device="mps")
        X = torch.stack([torch.cat([s[:eo.W], -s[eo.W:]]), torch.cat([s[eo.W:], s[:eo.W]])])
        Y = (X @ eo._keys_dev.T).cpu().numpy().astype(np.float64)
        return Y[0] + 1j * Y[1]
    return eo.keys @ senses


def register_match(eo, cur, senses):
    """Each register's key match with `senses`: the mean over its units of |K s| / (|K| |s|)."""
    size = np.linalg.norm(senses)
    return (np.abs(cur) / (eo.key_norm * size + 1e-12)).reshape(eo.R, eo.P).mean(axis=1)


def register_power(eo):
    h = eo.state[2 * eo.W:]
    return (h.real ** 2 + h.imag ** 2).reshape(eo.R, eo.P).sum(axis=1)


def bring_bells(eo, ids=None):
    """Advance bells in closed form to the bank clock (their slots were quiet: g = 0)."""
    ids = np.arange(eo.Q) if ids is None else ids
    n = eo.bank_clock - eo.bell_clock[ids]
    stale = n > 0
    if not np.any(stale):
        return
    ids, n = ids[stale], n[stale]
    a = 1.0 - DT * eo.bank_rate[ids]
    a_n = a ** n
    spread = np.where(np.abs(1.0 - a * a) > 1e-15, (1.0 - a_n * a_n) / np.where(a * a == 1.0, 1.0, 1.0 - a * a), n)
    sd = np.sqrt(2.0 * TEMP * eo.bank_rate[ids] * DT)
    draw = eo.bank_rng.standard_normal((2, ids.size))
    eo.bells[ids] = a_n * eo.bells[ids] + sd * np.sqrt(spread) * (draw[0] + 1j * draw[1])
    eo.bell_clock[ids] = eo.bank_clock


def onset_gains(eo, read_floor=None):
    """organism._gain_onset, gain_rule "bar": every slot's held input gain from the bells at the cue's onset. Returns the
    per-unit gains (H,) and the slots whose gain is not neutral. read_floor (None: as built): an option of
    thresholds.py, a (Q,) floor in reading units; each bell's reading is soft-thresholded at it before the
    normalization (a bell within its floor reads exactly 0)."""
    bring_bells(eo)                                            # O(bank): every bell up to date
    amp = np.abs(eo.bells)
    a = eo.context_read * (amp - eo.amp_mean)
    eo.amp_mean = eo.amp_mean + (amp - eo.amp_mean) / CONTEXT_ADAPT
    if read_floor is not None:                                 # thresholds.py, option (c)
        a = np.sign(a) * np.maximum(np.abs(a) - read_floor, 0.0)
    norm = float(np.linalg.norm(a))
    a = a / norm if norm > 0.0 else a
    match = np.zeros(eo.R)
    rows = np.flatnonzero(np.diff(eo.ctx_ptr))
    for m in rows:                                             # sparse rows: only slots with a context row
        s, e = eo.ctx_ptr[m], eo.ctx_ptr[m + 1]
        match[m] = float(eo.ctx_vals[s:e] @ a[eo.ctx_cols[s:e]])
    lift = np.clip((match - GAIN_BAR) / GAIN_RAMP, 0.0, 1.0)
    drop = np.clip((-match - GAIN_BAR) / GAIN_RAMP, 0.0, 1.0)
    slot_gain = GAIN_NEUTRAL + (1.0 + GAIN_UP - GAIN_NEUTRAL) * lift - (GAIN_NEUTRAL - (1.0 - CONTEXT_GAIN)) * drop
    deviating = np.flatnonzero(slot_gain != GAIN_NEUTRAL)
    return np.repeat(slot_gain, eo.P), deviating


# =====================================================================================================================
# One run of the step loop on a set of registers (dynamics._steps)
# =====================================================================================================================
@dataclass
class Phase:
    keys: bool = True             # sensory_hidden_scale 1 (0: the decoupled gap)
    mouth: bool = True            # mouth_hidden_scale 1 (0: encoding mode)
    feedback: float = 1.0         # sensory_feedback_scale (encoding_feedback 0 in races and tuning)
    offset: float = 0.0           # excitability offset on senses, mouth and hidden units (the gap: -CLEAR_DEPTH)
    cue: bool = True
    plasticity: float = 0.0
    hold: bool = False            # the bank held (the learning windows)
    nudge: float = 0.0            # the mouth nudged toward the target (+) or away (-)


GAP_PHASE = Phase(keys=False, mouth=False, feedback=0.0, offset=-CLEAR_DEPTH, cue=False)   # _compete: encoding mode
RACE_PHASE = Phase(keys=True, mouth=False, feedback=0.0)
TUNE_PHASE = Phase(keys=True, mouth=False, feedback=0.0, plasticity=TRACE_RATE)
RECALL_PHASE = Phase()


def run(eo, regs, steps, ph: Phase, gains, cue=None, mask=None, target=None, E=None, frozen=None, ff_gain=FF_GAIN,
        record_every=0, steps_before=0, ff_floor=FF_FLOOR, stepper=None):
    """Run `steps` steps of the step loop on registers `regs` (sorted), every other register and its bells untouched.
    Returns the records (records, n_units of the run) and the tuned hidden units (global indices). stepper (None:
    dynamics._steps): a callable with _steps' keyword arguments and result (thresholds.py's gated feedback)."""
    W, P, R = eo.W, eo.P, eo.R
    regs = np.asarray(regs, dtype=np.int64)
    Rs = regs.size
    units = (regs[:, None] * P + np.arange(P)[None, :]).ravel()
    Hs = units.size
    n_s = 2 * W + Hs
    sim = np.concatenate([np.arange(2 * W), 2 * W + units])
    keys = eo.keys[units]
    if ph.keys:
        hfs = keys * gains[units][:, None] if ph.plasticity == 0.0 else keys.copy()
    else:
        hfs = np.zeros((Hs, W), dtype=np.complex128)
    fb = ph.feedback if ph.keys else 0.0
    sfh = (np.conj(keys).T * fb) if fb != 0.0 else np.zeros((W, Hs), dtype=np.complex128)
    pos = np.full(eo.H, -1, dtype=np.int64)
    pos[units] = np.arange(Hs)
    a_pos = pos[eo.ans_units]
    a_keep = a_pos >= 0
    ans_cols = a_pos[a_keep] if ph.mouth else np.zeros(0, dtype=np.int64)
    MH = eo.answers[:, a_keep] if ph.mouth else np.zeros((W, 0), dtype=np.complex128)
    exc = np.full(n_s, EXCITABILITY_IO)
    exc[2 * W:] = EXCITABILITY_HIDDEN
    exc += ph.offset                                           # the gap: senses, mouth (mouth_gap "gap"), hidden
    cubic = np.full(n_s, -1.0)
    cubic[2 * W:] = CUBIC_HIDDEN
    quintic = np.zeros(n_s)
    quintic[2 * W:] = QUINTIC_HIDDEN
    drive = np.zeros((1, n_s), dtype=np.complex128)
    if ph.cue and cue is not None:
        drive[0, :W] = CLAMP * np.where(mask, np.exp(1j * cue), 0.0)
    if ph.nudge != 0.0 and target is not None:
        drive[0, W:2 * W] = (ph.nudge / float(W)) * np.exp(1j * target)
    ff = ff_gain if frozen is None else 0.0
    bpr = eo.Q // R
    bell_ids = (np.arange(bpr)[:, None] * R + regs[None, :]).ravel()
    bring_bells(eo, bell_ids)
    rate = eo.bank_rate[bell_ids]
    n_rec = (steps_before + steps) // record_every - steps_before // record_every if record_every else 0
    records = np.empty((max(n_rec, 1), 1, n_s), dtype=np.complex128)
    tuned = np.zeros(Hs, dtype=np.bool_)
    if getattr(eo, "bank_target", None) is None:
        raise AttributeError("scale/event.py requires explicit eo.bank_target (N2: no silent monopole fallback)")
    bt_name = eo.bank_target
    bt_code = dynamics.resolve_bank_target(bt_name)
    if bt_code != dynamics.BANK_TARGET_MONOPOLE:
        raise ValueError(f"scale/event.py supports only bank_target='monopole', got {bt_name!r}")
    key_weight = eo.key_weight[units].copy() if ph.plasticity > 0.0 else np.ones(1)
    split = dynamics._split_transposed
    a = dict(state=np.ascontiguousarray(eo.state[sim][None, :]), sensory_from_hidden=np.ascontiguousarray(sfh),
             mouth_from_hidden=np.ascontiguousarray(MH if MH.size else np.zeros((W, 1), np.complex128)),
             hidden_from_sensory=np.ascontiguousarray(hfs),
             hidden_from_mouth=np.zeros((1, W), dtype=np.complex128),
             within_register=np.ascontiguousarray(eo.within[regs]),
             excitability=exc[None, :], cubic=cubic, quintic=quintic, drive=drive,
             lateral_rate=LATERAL_RATE, lit_threshold=LIT,
             frozen_field=(np.ascontiguousarray(frozen[units][None, :]) if frozen is not None else np.zeros((1, 1))),
             field_is_frozen=frozen is not None, dt=DT, noise=None, noise_size=NOISE_SIZE, amp_max=AMP_MAX,
             drift_rate=DRIFT_RATE, steps_before=steps_before, record_every=record_every, records=records, n_recorded=0,
             feedforward_gain=ff, feedforward_floor=ff_floor,
             key_row_norms=np.linalg.norm(hfs, axis=1) if ff > 0.0 else np.ones(1),
             plasticity=float(ph.plasticity), key_length=math.sqrt(W) * INIT_PH, key_weight=key_weight,
             feedback_scale=float(fb), tuned=tuned,
             use_sensory_from_hidden=fb != 0.0, use_mouth_from_hidden=bool(ans_cols.size),
             use_hidden_from_sensory=bool(ph.keys), use_hidden_from_mouth=bool(ans_cols.size),
             mouth_from_mouth=np.zeros((1, 1), dtype=np.complex128), use_mouth_from_mouth=False,
             bank_state=np.ascontiguousarray(eo.bells[bell_ids][None, :]), bank_in=np.zeros((1, 1), np.complex128),
             bank_rate=rate, bank_sd=np.sqrt(2.0 * TEMP * rate * DT), bank_cap=math.inf, bank_noise=None,
             use_bank=True, bank_reads_hidden=True, bank_channel=K.BANK_CHANNEL,
             bank_reg=np.tile(np.arange(Rs), bpr).astype(np.int64), bank_scale=K.BANK_CEILING,
             bank_heat=2.0 * TEMP * DT, bank_hold=bool(ph.hold),
             use_context=False, hidden_from_bank=np.zeros((1, 1), np.complex128), context_read=np.zeros(1),
             context_trace=np.zeros(1), context_length=0.0, context_plastic=False,
             bank_mean=np.zeros(1, np.complex128),
             sensory_from_hidden_t=split(sfh) if fb != 0.0 else np.zeros((2, 1, 1)),
             mouth_from_hidden_t=split(MH) if ans_cols.size else np.zeros((2, 1, 1)),
             hidden_from_sensory_t=split(hfs) if (ph.keys or ff > 0.0) else np.zeros((2, 1, 1)),
             hidden_from_mouth_t=split(np.conj(MH).T) if ans_cols.size else np.zeros((2, 1, 1)),
             mouth_from_mouth_t=np.zeros((2, 1, 1)), answer_columns=ans_cols.astype(np.int64),
             answer_rows=ans_cols.astype(np.int64),
             sensory_from_sensory_t=split(E) if E is not None else np.zeros((2, 1, 1)),
             use_sensory_from_sensory=E is not None,
             bank_target=bt_code)
    a = {k: v for k, v in a.items() if k in STEPS_PARAMS}
    done, n_recorded = 0, 0
    Qs = bell_ids.size
    chunk = max(1, min(CHUNK, int(2.5e8 // (32 * (n_s + Qs)))))  # the noise arrays stay under ~250 MB
    while done < steps:
        c = min(chunk, steps - done)
        a["noise"] = eo.rng.standard_normal((c, 2, 1, n_s))
        a["bank_noise"] = (eo.bank_rng.standard_normal((c, 2, 1, Qs)) if not ph.hold else np.zeros((1, 2, 1, 1)))
        a["steps_before"], a["n_recorded"] = steps_before + done, n_recorded
        n_recorded = (dynamics._steps if stepper is None else stepper)(**a)
        done += c
    eo.state[sim] = a["state"][0]
    if not ph.hold:
        eo.bank_clock += steps
        eo.bells[bell_ids] = a["bank_state"][0]
        eo.bell_clock[bell_ids] = eo.bank_clock
    changed = units[tuned]
    if changed.size:                                           # the trace moved these keys: keep G_all with them
        old = eo.keys[changed]
        new = a["hidden_from_sensory"][tuned]
        eo.G_all += new.conj().T @ new - old.conj().T @ old
        eo.keys[changed] = new
        eo.key_weight[changed] = key_weight[tuned]
        eo.key_norm[changed] = np.linalg.norm(new, axis=1)
        if eo._keys_dev is not None:                           # the GPU copy: only the changed rows
            import torch
            eo._keys_dev[torch.as_tensor(changed, device="mps")] = K._cat_block(new, torch.device("mps"),
                                                                                torch.float32)
    return records[:n_recorded], sim, changed


# =====================================================================================================================
# Every register on the GPU (kernel_mps.Fused): the dense reference at sizes the CPU cannot reach
# =====================================================================================================================
def gpu_dense_window(eo, steps, ph, gains, cue, mask, target, record_every, frozen, ff_floor):
    """One window with every register and every bell simulated by the fused Metal kernels (float32, in-kernel noise).
    Returns (each register's mean amplitude over the records, None, all registers). No plasticity (tuning windows) and
    no quiet mean field (nothing is quiet here)."""
    import torch
    from . import kernel_mps
    assert ph.plasticity == 0.0, "the fused kernels have no Hebbian trace"
    dev = torch.device("mps")
    W, P, R, H = eo.W, eo.P, eo.R, eo.H
    bring_bells(eo)
    if eo._keys_dev is None:
        backend, eo.backend = eo.backend, "mps"
        key_currents(eo, eo.state[:W])                         # uploads the keys once
        eo.backend = backend
    f32 = dict(device=dev, dtype=torch.float32)
    n = 2 * W + H
    exc = np.full(n, EXCITABILITY_IO, dtype=np.float32)
    exc[2 * W:] = EXCITABILITY_HIDDEN
    exc += ph.offset
    drive = np.zeros(2 * W, dtype=np.complex128)
    if ph.cue and cue is not None:
        drive[:W] = CLAMP * np.where(mask, np.exp(1j * cue), 0.0)
    if ph.nudge != 0.0 and target is not None:
        drive[W:] = (ph.nudge / float(W)) * np.exp(1j * target)
    T = lambda x: torch.as_tensor(np.ascontiguousarray(x), dtype=torch.float32).to(dev)
    keys_on = bool(ph.keys)
    mh = eo.answers.T                                          # (A, W) rows MH[:, c]
    ans = torch.as_tensor(eo.ans_units, device=dev) if (ph.mouth and eo.ans_units.size) else None
    rate = eo.bank_rate
    bank = K.Bank(rate=T(rate), sd=T(np.sqrt(2.0 * TEMP * rate * DT)), slot=None, channel=K.BANK_CHANNEL,
                  scale=K.BANK_CEILING, heat=2.0 * TEMP * DT, hold=bool(ph.hold))
    g = gains if keys_on else np.ones(H)
    key_norm = eo.key_norm * np.abs(g)
    net = K.Net(W=W, R=R, P=P, B=1, device=dev, dtype=torch.float32, exc=T(exc[None, :]),
                cubic=torch.zeros(n, **f32), quintic=torch.zeros(n, **f32),
                drive_r=T(drive.real[None, :]), drive_i=T(drive.imag[None, :]),
                key_cat=eo._keys_dev if keys_on else None, key_on=keys_on, key_gain=T(g) if keys_on else None,
                key_norm=T(key_norm), fb_mode="mirror" if (keys_on and ph.feedback != 0.0) else "off", fb_cat=None,
                fb_scale=float(ph.feedback),
                ans_cols=ans, mh_cat=K._cat_block(mh, dev, torch.float32) if ans is not None else None,
                ans_rows=ans, hm_cat=K._cat_block(np.conj(mh), dev, torch.float32) if ans is not None else None,
                win_r=T(eo.within.real), win_i=T(eo.within.imag), E_cat=None, MM_cat=None,
                lateral_rate=LATERAL_RATE, lit=LIT, frozen=T(frozen[None, :]) if frozen is not None else None,
                ff_gain=FF_GAIN if (keys_on and frozen is None) else 0.0, ff_floor=ff_floor, noise_size=NOISE_SIZE,
                mouth_noise_scale=1.0, amp_max=AMP_MAX, dt=DT, bank=bank, ctx=None, drift_rate=DRIFT_RATE)
    st = K.State(ur=T(eo.state.real[None, :]), ui=T(eo.state.imag[None, :]), zr=T(eo.bells.real[None, :]),
                 zi=T(eo.bells.imag[None, :]))
    fused = kernel_mps.Fused(net, st, seed=int(eo.rng.integers(1 << 31)))
    amp = torch.zeros(R, **f32)
    n_rec = 0
    for t in range(steps):
        fused.step()
        if record_every and (t + 1) % record_every == 0:
            h = fused.U[fused.cur_buf][2 * W:]
            amp += torch.sqrt((h * h).sum(-1)).view(R, P).mean(-1)
            n_rec += 1
    u, z = fused.state()
    eo.state[:] = u
    if not ph.hold:
        eo.bank_clock += steps
        eo.bells[:] = z
        eo.bell_clock[:] = eo.bank_clock
    recs = (amp / max(n_rec, 1)).cpu().numpy() if n_rec else None
    return recs, None, np.arange(R)


def gpu_compare(out_path, R_list=(4096, 125000), seeds=4, variants=("scaled_floor", "scaled_floor_no_mf")):
    """Dense on the GPU (every register, fused kernels) against event-driven (CPU), the same organism, cue and starting
    state, independent noise: the winner, the action, the senses' amplitude in the recall, the time per presentation.
    The dense run of variant "scaled_floor_no_mf" is the same dense physics as "scaled_floor" (nothing is quiet in a
    dense run); the variant changes only the event run's treatment of the quiet registers."""
    for R in R_list:
        organ = K.synthetic_organ(R, memories=min(64, R), seed=1)
        fl = scaled_floor(R, organ.W)
        born = from_organ(organ, seed=1)
        mem, right = int(organ.memories[0]), int(organ.actions[0])
        del organ
        rng = np.random.default_rng(3)
        mask = rng.random(born.W) > 1 / 3
        cue = -np.angle(born.keys[mem * born.P]) + rng.vonmises(0.0, 4.0, born.W)
        base = settle(born, "event", floor=fl, ff_floor=max(FF_FLOOR, fl), mean_field=False)
        for s in range(seeds):
            for mode, vname in [("gpu", "dense")] + [("event", v) for v in variants]:
                eo = base.copy(seed=500 + s, share_keys=True)
                v = VARIANTS.get(vname, dict(mean_field=True))
                pr = Presenter(eo, mode, floor=fl, ff_floor=max(FF_FLOOR, fl), mean_field=v["mean_field"], probe=True)
                t0 = time.perf_counter()
                res = pr.present(cue, mask)
                if mode == "gpu":
                    import torch
                    torch.mps.synchronize()
                sec = time.perf_counter() - t0
                rec = pr.probe_log[-1]
                row = {"R": R, "oscillators": base.n_oscillators, "seed": s, "mode": mode, "variant": vname,
                       "winner_is_memory": res["winner"] == mem, "action_right": res["action"] == right,
                       "seconds": sec, "steps": res["steps"], "recall_senses_mean": rec["senses_mean"],
                       "recall_powered": rec["powered"], "recall_lit": rec["lit"], "active": res["active"]}
                print(json.dumps(row), flush=True)
                with open(out_path, "a") as f:
                    f.write(json.dumps(row) + "\n")


# =====================================================================================================================
# The presentation
# =====================================================================================================================
def cue_pattern(cue, mask):
    return np.where(mask, np.exp(1j * cue), 0.0)


class Presenter:
    """One presentation, dense (every register simulated) or event-driven. floor: the active-set match floor
    (SPARSE_MATCH by default; at large R a scale-aware floor keeps chance matches out, see REPORT.md)."""

    def __init__(self, eo: EventOrganism, mode="event", floor=SPARSE_MATCH, top=SPARSE_TOP, ff_floor=FF_FLOOR,
                 mean_field=True, probe=False, stepper=None, read_floor=None):
        self.eo, self.mode, self.floor, self.top, self.ff_floor = eo, mode, floor, top, ff_floor
        self.mean_field = mean_field          # False: the quiet registers do not push the senses (sparse_mean_field)
        self.probe = probe                    # record the senses' amplitude, E and the powered count per window
        self.stepper = stepper                # thresholds.py's options (None, None: as built): the step loop called
        self.read_floor = read_floor          # by run, and the onset reading's per-bell floor (onset_gains)
        self.probe_log = []
        self.log = []
        self.timers = {}

    def _t(self, key, t0):
        self.timers[key] = self.timers.get(key, 0.0) + time.perf_counter() - t0

    # ---- the active-set rule and the quiet registers ----------------------------------------------------------------
    def _pass(self):
        """One key-current pass with the live senses (O(R x W)): currents, register matches."""
        t0 = time.perf_counter()
        eo = self.eo
        s = eo.state[:eo.W]
        cur = key_currents(eo, s)
        match = register_match(eo, cur, s)
        self._t("passes", t0)
        self.n_passes = getattr(self, "n_passes", 0) + 1
        return cur, match

    def _inhibition(self, match, frozen):
        """The inhibition a quiet unit feels: the frozen field, or lateral from the lit registers plus feedforward from
        every register's live match."""
        if frozen is not None:
            return frozen
        eo = self.eo
        above = np.maximum(register_power(eo) - LIT, 0.0)
        ff = FF_GAIN * float(np.maximum(match - self.ff_floor, 0.0).sum())
        return np.repeat(LATERAL_RATE * (above.sum() - above), eo.P) + ff

    def _settle_quiet(self, prev_quiet_units, cur, gains, inh):
        """Set the previous run's quiet units that settle fast to their fixed points under the present senses and
        inhibition (dynamics._run_sparse at a piece's end)."""
        if prev_quiet_units is None or prev_quiet_units.size == 0:
            return
        eo = self.eo
        q = np.exp(-DT * inh[prev_quiet_units])
        relax = 1.0 - (1.0 + DT * EXCITABILITY_HIDDEN) * q
        fast = relax >= QUIET_RELAX
        u = prev_quiet_units[fast]
        eo.state[2 * eo.W + u] = (DT * q[fast] / relax[fast]) * (gains[u] * cur[u])

    def _mean_field(self, sim_units, gains, deviating_units, inh, fb):
        """E = fb x c x (sum over quiet units of g_k conj(K_k)^T K_k), by the Gram matrix (O(|active| W^2))."""
        eo = self.eo
        if fb == 0.0:
            return None
        quiet = np.ones(eo.H, dtype=bool)
        quiet[sim_units] = False
        # every quiet unit has the same excitability and (being unlit) the same inhibition: one coefficient
        some = int(np.flatnonzero(quiet)[0]) if quiet.any() else None
        if some is None:
            return None
        q = math.exp(-DT * float(inh[some]))
        relax = 1.0 - (1.0 + DT * EXCITABILITY_HIDDEN) * q
        if relax < QUIET_RELAX:
            return None
        c = DT * q / relax
        # sum over quiet units of g_k conj(K_k)^T K_k = g_neutral (G_all - simulated units' Gram)
        #                                              + the quiet units whose gain is not neutral, corrected
        Ks = eo.keys[sim_units]
        G = GAIN_NEUTRAL * (eo.G_all - Ks.conj().T @ Ks)
        dev = deviating_units[quiet[deviating_units]] if deviating_units.size else deviating_units
        if dev.size:
            Kd = eo.keys[dev]
            G = G + (Kd.conj().T * (gains[dev] - GAIN_NEUTRAL)) @ Kd
        return fb * c * G

    def _thermalize(self, simulated_regs, steps):
        """After the gap: every register not simulated forgot, and is redrawn from a lone unit's stationary
        distribution (variance T / kappa per part, kappa = -(EXCITABILITY_HIDDEN - CLEAR_DEPTH))."""
        eo = self.eo
        kappa = -(EXCITABILITY_HIDDEN - CLEAR_DEPTH)
        if kappa * steps * DT < 4.0:
            return
        quiet = np.ones(eo.R, dtype=bool)
        quiet[simulated_regs] = False
        u = (np.flatnonzero(quiet)[:, None] * eo.P + np.arange(eo.P)[None, :]).ravel()
        draw = eo.rng.standard_normal((2, u.size))
        eo.state[2 * eo.W + u] = math.sqrt(TEMP / kappa) * (draw[0] + 1j * draw[1])

    def _active(self, match, extra=None):
        eo = self.eo
        power = register_power(eo)
        act = power > SPARSE_POWER * LIT
        act[np.argpartition(-power, min(self.top, eo.R - 1))[:self.top]] = True
        if match is not None:
            act |= match >= self.floor
        if extra is not None:
            act[extra] = True
        return np.flatnonzero(act)

    def _units(self, regs):
        return (np.asarray(regs)[:, None] * self.eo.P + np.arange(self.eo.P)[None, :]).ravel()

    # ---- one run, either mode -------------------------------------------------------------------------------------
    def window(self, steps, ph, gains, deviating, cue, mask, target=None, record_every=0, frozen=None):
        eo = self.eo
        t0 = time.perf_counter()
        if self.mode == "gpu":
            recs, sim, regs = gpu_dense_window(eo, steps, ph, gains, cue, mask, target, record_every, frozen,
                                               self.ff_floor)
            self._t("stepping", t0)
            self.log.append((steps, eo.R))
            if self.probe:
                s_amp = np.abs(eo.state[:eo.W])
                pw = register_power(eo)
                self.probe_log.append({"steps": steps, "keys": ph.keys, "feedback": ph.feedback,
                                       "senses_mean": float(s_amp.mean()), "senses_max": float(s_amp.max()),
                                       "E_diag": 0.0, "powered": int((pw > SPARSE_POWER * LIT).sum()),
                                       "lit": int((pw > LIT).sum()), "simulated": eo.R})
            return recs, sim, regs
        if self.mode == "dense":
            regs = np.arange(eo.R)
            recs, sim, changed = run(eo, regs, steps, ph, gains, cue, mask, target, frozen=frozen,
                                     record_every=record_every, ff_floor=self.ff_floor, stepper=self.stepper)
            self._t("stepping", t0)
            self.log.append((steps, eo.R))
            if self.probe:
                s_amp = np.abs(eo.state[:eo.W])
                pw = register_power(eo)
                self.probe_log.append({"steps": steps, "keys": ph.keys, "feedback": ph.feedback,
                                       "senses_mean": float(s_amp.mean()), "senses_max": float(s_amp.max()),
                                       "E_diag": 0.0, "powered": int((pw > SPARSE_POWER * LIT).sum()),
                                       "lit": int((pw > LIT).sum()), "simulated": eo.R})
            return recs, sim, regs
        E = None
        if not ph.keys:                                        # the decoupled gap: registers with power only
            regs = self._active(None)
            t1 = time.perf_counter()
            recs, sim, changed = run(eo, regs, steps, ph, gains, cue, mask, target, frozen=frozen,
                                     record_every=record_every, ff_floor=self.ff_floor, stepper=self.stepper)
            self._t("stepping", t1)
            self._thermalize(regs, steps)
            self.prev_quiet = None
        else:
            cur, match = self._pass()
            inh = self._inhibition(match, frozen)
            t1 = time.perf_counter()
            self._settle_quiet(getattr(self, "prev_quiet", None), cur, gains, inh)
            if getattr(self, "race_start", False):
                # the race opens on a cleared body: the candidates come from the CUE's match (the senses are still
                # settling onto it), as well as from the live rule
                pat = cue_pattern(cue, mask)
                cmatch = register_match(eo, key_currents(eo, pat), pat)
                self.n_passes += 1
                regs = self._active(np.maximum(match, cmatch))
                self.race_start = False
            else:
                regs = self._active(match)
            units = self._units(regs)
            fb = ph.feedback if ph.keys else 0.0
            E = self._mean_field(units, gains, self._units(deviating), inh, fb) if self.mean_field else None
            self._t("quiet", t1)
            t1 = time.perf_counter()
            recs, sim, changed = run(eo, regs, steps, ph, gains, cue, mask, target, E=E, frozen=frozen,
                                     record_every=record_every, ff_floor=self.ff_floor, stepper=self.stepper)
            self._t("stepping", t1)
            quiet = np.ones(eo.H, dtype=bool)
            quiet[units] = False
            self.prev_quiet = np.flatnonzero(quiet)
        self.log.append((steps, int(regs.size)))
        self._t("windows", t0)
        if self.probe:
            s_amp = np.abs(eo.state[:eo.W])
            pw = register_power(eo)
            self.probe_log.append({"steps": steps, "keys": ph.keys, "feedback": ph.feedback,
                                   "senses_mean": float(s_amp.mean()), "senses_max": float(s_amp.max()),
                                   "E_diag": float(np.real(np.trace(E)) / eo.W) if E is not None else 0.0,
                                   "powered": int((pw > SPARSE_POWER * LIT).sum()), "lit": int((pw > LIT).sum()),
                                   "simulated": int(regs.size)})
        return recs, sim, regs

    def winner(self, recs, sim):
        eo = self.eo
        W, P = eo.W, eo.P
        if self.mode == "gpu":                                 # recs: every register's mean recorded amplitude
            return int(np.argmax(recs))
        amp = np.abs(recs[:, 0, 2 * W:]).reshape(recs.shape[0], -1, P).mean(axis=(0, 2))
        regs = (sim[2 * W::P] - 2 * W) // P
        best = int(np.argmax(amp))
        if self.mode == "event":                               # a quiet register louder than the winner?
            quiet_amp = np.abs(eo.state[2 * W:]).reshape(eo.R, P).mean(axis=1)
            quiet_amp[regs] = -1.0
            if quiet_amp.max() > amp[best]:
                eo.stats["quiet_louder"] = eo.stats.get("quiet_louder", 0) + 1
        return int(regs[best])

    def present(self, cue, mask, learn=False, target=None):
        """One presentation. Returns a dict: winner, action, steps, the active-set sizes, the timings."""
        eo = self.eo
        t0 = time.perf_counter()
        self.timers = {}
        self.log = []
        self.n_passes = 0
        self.prev_quiet = None
        t1 = time.perf_counter()
        gains, deviating = onset_gains(eo, read_floor=self.read_floor)
        self._t("onset", t1)
        self.window(GAP, GAP_PHASE, gains, deviating, None, None)
        self.race_start = True
        self.window(WINDOW - RECORD, RACE_PHASE, gains, deviating, cue, mask)
        recs, sim, _ = self.window(RECORD, RACE_PHASE, gains, deviating, cue, mask, record_every=RECORD_EVERY,
                                   )
        winner = self.winner(recs, sim)
        if learn:
            self.window(TUNE, TUNE_PHASE, gains, deviating, cue, mask)
        self.window(WINDOW - RECORD, RECALL_PHASE, gains, deviating, cue, mask)
        self.window(RECORD, RECALL_PHASE, gains, deviating, cue, mask, record_every=RECORD_EVERY)
        action = int(read_mouth(eo.state[None, eo.W:2 * eo.W], eo.action_codes)[0])
        if learn:
            # the learning rule's two windows: frozen field (lateral + feedforward, read now), held bank, nudge +/-
            if self.mode == "event":
                cur, match = self._pass()
            else:
                s = eo.state[:eo.W]
                match = register_match(eo, key_currents(eo, s), s)
            above = np.maximum(register_power(eo) - LIT, 0.0)
            frozen = (np.repeat(LATERAL_RATE * (above.sum() - above), eo.P)
                      + FF_GAIN * float(np.maximum(match - self.ff_floor, 0.0).sum()))
            tgt = eo.action_codes[action] if target is None else target
            for sign in (1.0, -1.0):
                ph = Phase(hold=True, nudge=sign * NUDGE)
                self.window(WINDOW - RECORD, ph, gains, deviating, cue, mask, tgt, frozen=frozen)
                self.window(RECORD, ph, gains, deviating, cue, mask, tgt, record_every=RECORD_EVERY, frozen=frozen)
        self.timers["total"] = time.perf_counter() - t0
        steps = sum(s for s, _ in self.log)
        return {"winner": winner, "action": action, "steps": steps, "active": [r for _, r in self.log],
                "passes": self.n_passes, "timers": dict(self.timers)}


# =====================================================================================================================
# The statistical check (small R) and the timing (any R)
# =====================================================================================================================
def settle(eo, mode="dense", seed=0, **kw):
    """One presentation of a random cue, so that a synthetic organism (born in a random state) starts where a living
    one would: after a presentation (the previous winner lit, the rest quiet)."""
    rng = np.random.default_rng([seed, 4242])
    cue = rng.uniform(-np.pi, np.pi, eo.W)
    mask = rng.random(eo.W) > 1 / 3
    Presenter(eo, mode, **kw).present(cue, mask)
    return eo


def _real_organism(seed=105, pairs=48):
    from lm_core.organism.scale import validate as V
    org, world, rng = V.grow_and_learn(V.d369_config(), seed=seed, pairs=pairs)
    return org, world


def agree(out_path, seeds=12, R_list=(256, 1024)):
    """Event vs dense, on the trained R = 64 d369 organism and on synthetic organisms with 32 implanted memories:
    for each cue and seed, the same starting state, one evaluation presentation in each mode (independent noise).
    Compares: the winner (the memory's register?), the action (the memory's?), the winner/action agreement between
    the modes against the agreement between two dense runs (the noise floor), and every bell's amplitude after the
    presentation (mean, spread, a two-sample KS distance)."""
    from scipy.stats import ks_2samp                           # noqa (scipy ships with the environment)
    out = {}
    cases = []
    org, world = _real_organism()
    eo = from_organism(org)
    cues = []
    rng = np.random.default_rng(5)
    for c in range(10):                                        # d326's world: 8 contexts + 2 targets
        noisy, mask = world.present(c, rng, 1)
        cues.append((noisy[0], mask[0], None))           # (the d369 world's rule decides the right action)
    cases.append(("d369_R64", eo, cues))
    for R in R_list:
        organ = K.synthetic_organ(R, memories=32, seed=R)
        eo_s = settle(from_organ(organ, seed=R), "dense")
        rng = np.random.default_rng(R)
        cues = []
        for i in range(10):
            mask = rng.random(organ.W) > 1 / 3
            noisy = organ.cues[i] + rng.vonmises(0.0, 4.0, organ.W)
            cues.append((noisy, mask, (int(organ.memories[i]), int(organ.actions[i]))))
        cases.append((f"synthetic_R{R}", eo_s, cues))
    for name, base, cues in cases:
        rows = []
        bells = {"dense": [], "event": [], "dense2": []}
        t_mode = {"dense": 0.0, "event": 0.0}
        for i, (cue, mask, mem) in enumerate(cues):
            for s in range(seeds):
                r = {}
                for mode, tag in (("dense", "dense"), ("event", "event"), ("dense", "dense2")):
                    eo_i = base.copy(seed=1000 * i + 10 * s + {"dense": 1, "event": 2, "dense2": 3}[tag])
                    t0 = time.perf_counter()
                    res = Presenter(eo_i, mode).present(cue, mask)
                    if tag != "dense2":
                        t_mode[mode] += time.perf_counter() - t0
                    bring_bells(eo_i)
                    bells[tag].append(np.abs(eo_i.bells))
                    r[tag] = res
                rows.append({"cue": i, "seed": s, "memory": mem,
                             "winner": [r[t]["winner"] for t in ("dense", "event", "dense2")],
                             "action": [r[t]["action"] for t in ("dense", "event", "dense2")],
                             "event_active": r["event"]["active"]})
        n = len(rows)
        same_w = sum(int(x["winner"][0] == x["winner"][1]) for x in rows) / n
        same_w_dd = sum(int(x["winner"][0] == x["winner"][2]) for x in rows) / n
        same_a = sum(int(x["action"][0] == x["action"][1]) for x in rows) / n
        same_a_dd = sum(int(x["action"][0] == x["action"][2]) for x in rows) / n
        mem_rows = [x for x in rows if x["memory"] is not None]
        if mem_rows:
            summary_actions = {t: sum(int(x["action"][j] == x["memory"][1]) for x in mem_rows) / len(mem_rows)
                               for j, t in enumerate(("dense", "event", "dense2"))}
        b = {k: np.array(v) for k, v in bells.items()}
        ks_de = float(np.mean([ks_2samp(b["dense"][:, q], b["event"][:, q]).statistic for q in range(b["dense"].shape[1])]))
        ks_dd = float(np.mean([ks_2samp(b["dense"][:, q], b["dense2"][:, q]).statistic
                               for q in range(b["dense"].shape[1])]))
        summary = {"presentations_per_mode": n, "same_winner_event_vs_dense": same_w,
                   "same_winner_dense_vs_dense": same_w_dd, "same_action_event_vs_dense": same_a,
                   "same_action_dense_vs_dense": same_a_dd,
                   "bell_amp_mean": {k: float(v.mean()) for k, v in b.items()},
                   "bell_amp_sd": {k: float(v.std()) for k, v in b.items()},
                   "bell_mean_abs_diff_per_bell": {
                       "event_vs_dense": float(np.abs(b["event"].mean(0) - b["dense"].mean(0)).mean()),
                       "dense2_vs_dense": float(np.abs(b["dense2"].mean(0) - b["dense"].mean(0)).mean())},
                   "ks_per_bell_mean": {"event_vs_dense": ks_de, "dense2_vs_dense": ks_dd},
                   "seconds_per_presentation": {k: v / n for k, v in t_mode.items()},
                   "event_active_sizes": sorted({a for x in rows for a in x["event_active"]})}
        if mem_rows:
            summary["memory_wins"] = {t: sum(int(x["winner"][j] == x["memory"][0]) for x in mem_rows) / len(mem_rows)
                                      for j, t in enumerate(("dense", "event", "dense2"))}
            summary["memory_action_right"] = summary_actions
        out[name] = {"summary": summary, "rows": rows}
        print(name, json.dumps(summary), flush=True)
    with open(out_path, "w") as f:
        json.dump(out, f, indent=1)
    return out


VARIANTS = {"organism": dict(scaled=False, mean_field=True),            # the physics as built (floors 0.18 / 0.2)
            "scaled_floor": dict(scaled=True, mean_field=True),         # both floors scaled with R
            "scaled_floor_no_mf": dict(scaled=True, mean_field=False)}  # and no quiet push on the senses


def time_presentations(out_path, R_list, backends, learn_list=(False, True), variants=tuple(VARIANTS), reps=3,
                       dense_max_R=4096, organism_floor_max_R=16384):
    """ms per presentation vs R. The synthetic organism (64 memories with answers and context rows), one memory's cue.
    Variants (VARIANTS): "organism" keeps the active-set floor 0.18 and the feedforward floor 0.2 (the active set then
    grows as ~12% of R: shown up to organism_floor_max_R); "scaled_floor" raises both so that the expected number of
    chance matches stays about constant as R grows (scaled_floor()); "scaled_floor_no_mf" also drops the quiet
    registers' push on the senses (REPORT.md, the physics at scale)."""
    for R in R_list:
        t0 = time.time()
        organ = K.synthetic_organ(R, memories=min(64, R), seed=1)
        fl = scaled_floor(R, organ.W)
        born = from_organ(organ, seed=1)
        del organ
        build = time.time() - t0
        rng = np.random.default_rng(3)
        mask = rng.random(born.W) > 1 / 3
        mem = int(np.flatnonzero(np.diff(born.ctx_ptr) > 0)[0])           # the first memory (it has a context row)
        cue = -np.angle(born.keys[mem * born.P]) + rng.vonmises(0.0, 4.0, born.W)   # its cue, up to a global phase
        for vname in variants:
            v = VARIANTS[vname]
            if not v["scaled"] and R > organism_floor_max_R:
                continue
            floor = fl if v["scaled"] else SPARSE_MATCH
            ff_floor = max(FF_FLOOR, fl) if v["scaled"] else FF_FLOOR
            # every variant lives one presentation under its own physics before it is timed
            base = settle(born.copy(seed=9, share_keys=R > 16384), "event", floor=floor, ff_floor=ff_floor,
                          mean_field=v["mean_field"])
            for backend in backends:
                for learn in learn_list:
                    modes = ["event"] + (["dense"] if (R <= dense_max_R and backend == "cpu" and v["mean_field"])
                                         else [])
                    for mode in modes:
                        times, res = [], None
                        for rep in range(reps if mode == "event" else 1):
                            if backend == "mps" and base._keys_dev is None:
                                base.backend = "mps"
                                key_currents(base, base.state[:base.W])    # the keys on the GPU (once per organism)
                                base.backend = "cpu"
                            eo = base.copy(seed=100 + rep, share_keys=R > 16384)
                            eo.backend = backend
                            if backend == "mps" and R <= 16384:
                                eo._keys_dev = base._keys_dev.clone()       # its own GPU copy (keys not shared)
                            elif backend != "mps":
                                eo._keys_dev = None
                            pr = Presenter(eo, mode, floor=floor, ff_floor=ff_floor, mean_field=v["mean_field"])
                            t1 = time.perf_counter()
                            res = pr.present(cue, mask, learn=learn)
                            times.append(time.perf_counter() - t1)
                        row = {"R": R, "oscillators": base.n_oscillators, "backend": backend, "mode": mode,
                               "learn": learn, "variant": vname, "active_floor": floor, "ff_floor": ff_floor,
                               "ms": 1e3 * min(times), "ms_all": [1e3 * t for t in times], "steps": res["steps"],
                               "active": res["active"], "passes": res["passes"],
                               "timers_ms": {k: 1e3 * v for k, v in res["timers"].items()},
                               "winner_is_memory": res["winner"] == mem, "build_s": build}
                        print(json.dumps({k: v for k, v in row.items() if k != "ms_all"}), flush=True)
                        with open(out_path, "a") as f:
                            f.write(json.dumps(row) + "\n")


def physics_probe(out_path, R_list, dense_max_R=16384, presentations=2):
    """THE PHYSICS AT SCALE. The synthetic organism (64 memories) at growing R, one memory's cue, presented twice (the
    first settles it): per window, the senses' amplitude, the quiet registers' mean field (its diagonal: the gain the
    senses feel from all quiet registers through the keys and their mirror), the number of registers with power and
    lit; whether the memory wins and its action is read. Variants: "organism" (floors 0.18 / 0.2, mean field on: the
    physics as built), "scaled_floor" (both floors scaled with R), "scaled_floor_no_mf" (and no quiet push on the senses,
    as if the feedback were lit-gated). Event mode at every R, dense mode up to dense_max_R."""
    variants = {"organism": dict(scaled=False, mean_field=True), "scaled_floor": dict(scaled=True, mean_field=True),
                "scaled_floor_no_mf": dict(scaled=True, mean_field=False)}
    for R in R_list:
        organ = K.synthetic_organ(R, memories=min(64, R), seed=1)
        fl = scaled_floor(R, organ.W)
        base = from_organ(organ, seed=1)
        mem = int(organ.memories[0])
        right = int(organ.actions[0])
        del organ
        rng = np.random.default_rng(3)
        mask = rng.random(base.W) > 1 / 3
        cue = -np.angle(base.keys[mem * base.P]) + rng.vonmises(0.0, 4.0, base.W)
        for vname, v in variants.items():
            floor = fl if v["scaled"] else SPARSE_MATCH
            ff_floor = max(FF_FLOOR, fl) if v["scaled"] else FF_FLOOR
            for mode in ("event", "dense"):
                if mode == "dense" and (R > dense_max_R or not v["mean_field"]):
                    continue
                if mode == "event" and not v["scaled"] and R > 16384:
                    continue                                   # the active set is ~12% of R: too slow to show
                eo = base.copy(seed=7, share_keys=R > 16384)
                pr = Presenter(eo, mode, floor=floor, ff_floor=ff_floor, mean_field=v["mean_field"], probe=True)
                t0 = time.time()
                results = [pr.present(cue, mask) for _ in range(presentations)]
                row = {"R": R, "oscillators": base.n_oscillators, "variant": vname, "mode": mode, "floor": floor,
                       "ff_floor": ff_floor, "seconds": time.time() - t0,
                       "winner_is_memory": [r["winner"] == mem for r in results],
                       "action_right": [r["action"] == right for r in results],
                       "windows": pr.probe_log[-5:], "active": results[-1]["active"]}
                print(json.dumps({k: row[k] for k in ("R", "variant", "mode", "winner_is_memory", "action_right",
                                                      "active", "seconds")}),
                      "| recall:", {k: round(row["windows"][-1][k], 3) for k in
                                    ("senses_mean", "senses_max", "E_diag", "powered", "lit")}, flush=True)
                with open(out_path, "a") as f:
                    f.write(json.dumps(row) + "\n")


def scaled_floor(R, W, expected=4.0, P=2, samples=200000, seed=0):
    """The match floor above which about `expected` of R random (unlearned) registers would sit by chance: the
    (1 - expected / R) quantile of a random register's match (the mean over its P units of |k . p| / (|k| |p|), k
    complex normal, p a unit-modulus pattern on 2/3 of the width). Never below the organism's floor."""
    rng = np.random.default_rng(seed)
    n = min(samples, 200000)
    p = np.where(rng.random(W) > 1 / 3, np.exp(1j * rng.uniform(-np.pi, np.pi, W)), 0.0)
    parts = []
    for i in range(0, n, 25000):                                # in pieces: a few tens of MB at a time
        c = min(25000, n - i)
        k = rng.standard_normal((c * P, W)) + 1j * rng.standard_normal((c * P, W))
        parts.append((np.abs(k @ p) / (np.linalg.norm(k, axis=1) * np.linalg.norm(p))).reshape(c, P).mean(axis=1))
    m = np.concatenate(parts)
    q = 1.0 - expected / max(R, 1)
    if q <= 0.0:
        return SPARSE_MATCH
    # beyond the sampled range: extrapolate the tail (exponential in m^2, as the Beta tail of a single unit)
    if q < 1.0 - 1.0 / n:
        return max(SPARSE_MATCH, float(np.quantile(m, q)))
    top = np.sort(m)[-200:]
    slope = (np.log(200 / n) - np.log(1 / n)) / (top[-1] ** 2 - top[0] ** 2)
    return max(SPARSE_MATCH, float(math.sqrt(top[-1] ** 2 + math.log((1.0 - q) * n) / slope)))


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("what", choices=["agree", "time", "physics", "gpu"])
    ap.add_argument("out")
    ap.add_argument("--R", default="64,512,4096,16384,65536,125000")
    ap.add_argument("--backend", default="cpu,mps")
    ap.add_argument("--seeds", type=int, default=12)
    ap.add_argument("--learn", default="0,1")
    ap.add_argument("--variants", default=",".join(VARIANTS))
    ap.add_argument("--reps", type=int, default=3)
    ap.add_argument("--dense-max-R", type=int, default=4096)
    ap.add_argument("--drift-rate", action="store_true", help="THE RATE STEP (DESIGN 11.145)")
    args = ap.parse_args()
    global DRIFT_RATE
    DRIFT_RATE = bool(args.drift_rate)
    if args.what == "agree":
        agree(args.out, seeds=args.seeds)
    elif args.what == "gpu":
        gpu_compare(args.out, [int(r) for r in args.R.split(",")], seeds=args.seeds)
    elif args.what == "physics":
        physics_probe(args.out, [int(r) for r in args.R.split(",")], dense_max_R=args.dense_max_R)
    else:
        time_presentations(args.out, [int(r) for r in args.R.split(",")], args.backend.split(","),
                           learn_list=[bool(int(x)) for x in args.learn.split(",")],
                           variants=args.variants.split(","), reps=args.reps, dense_max_R=args.dense_max_R)


if __name__ == "__main__":
    main()

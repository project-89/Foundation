"""
THRESHOLDS THAT SCALE: one rule for the three terms that grow with the number of memories R
==========================================================================================

REPORT.md found three terms of the organism's physics that grow with the number of memories R:
  1. the fixed match floors (the feedforward floor 0.2, the candidates' 0.18): chance key matches above a fixed floor
     grow in proportion to R, so the race's candidate set and the feedforward inhibition's total grow with R;
  2. the quiet registers' summed feedback onto the senses (E) grows with R (the senses reach the AMP_MAX rail from
     R ~ 65k);
  3. the onset reading of the bell bank is normalized over every bell, so the thermal noise of quiet bells takes a
     growing share of it.

THE PRINCIPLE. A term that sums over N things, each crossing a fixed threshold by chance with probability p, grows as
N p. A threshold at the (1 - c/N) quantile of the null distribution (what a thing that does not belong looks like)
keeps the expected number of chance crossings at c whatever N. For a Gaussian null that quantile is close to
mu + sigma sqrt(2 ln N) (the "universal threshold"). Both nulls here are amplitudes of complex Gaussian sums (a random
key's match; a quiet bell's amplitude), whose tails fall as exp(-x^2 / 2 s^2) with s the noise PER COMPONENT, which is
larger than the amplitude's own spread sigma: in the amplitude's own sigma the Gaussian formula sits too low, and its
chance crossings grow as a power of N. The exact quantile does not. This file measures both.

THE THREE OPTIONS (prototype only; event.py's hooks, every default unchanged):
 (a) SCALE-AWARE MATCH FLOORS. The chance match of a register with birth keys against any fixed sensory pattern has an
     exact law (MatchNull): each unit's |k.p|^2 / (|k|^2 |p|^2) ~ Beta(1, W - 1), the register's match is the mean of
     its P units. floor_R = the (1 - c/R) quantile. "univ": c = 1 for both floors; "anch": c calibrated so that the
     floors are the organism's at R = 64 (0.18 and 0.2: c = 64 P(match > floor)), so today's organism is unchanged by
     construction; "gauss": mu + sigma sqrt(2 ln R) (for comparison).
 (b) LIT-GATED FEEDBACK. Each register pushes the senses through a rectifier on its power above the lit threshold:
     feedback x s_m, s_m = clip((A_m - LIT) / ramp, 0, 1) (ramp = LIT: a register at twice the lit power and above
     feeds back as built; ramp 0: a hard step). Quiet registers then push nothing, so the mean field E is exactly 0;
     the gate is computed from the state at the start of every step, inside the organism's own step loop
     (GatedFeedback calls dynamics._steps one step at a time with the gated feedback block).
 (c) THRESHOLDED ONSET READING. Each bell's reading context_read x (|z| - amp_mean) is soft-thresholded at
     k sigma_read(rate) before the normalization; sigma_read from the quiet bells (quiet_bells: closed-form quiet bells
     read at onsets, the slow averages adapting as organism._gain_onset), k = sqrt(2 ln N_bells) by default.

THE HOOKS (event.py, all off by default; with them off event.py's results are bit-identical to the file before them,
checked on its own physics probe at R = 64 and 512): run(..., stepper=None) and Presenter(..., stepper=None) (the step
loop called: dynamics._steps), onset_gains(eo, read_floor=None) and Presenter(..., read_floor=None) (the per-bell floor
of the onset reading). GatedFeedback with an all-ones gate and a zero read floor reproduce as built exactly (0.0).

RESULTS (results/): thresholds_null.json (a), thresholds_bank.json (c's read noise), thresholds_d369.json (R = 64, the
trained organism, every option against as built with the same noise), thresholds_d371.json (c on d371's traces and
extended), thresholds_scale.jsonl (synthetic, event-driven at R = 64, 4,096, 125,000, and dense at 4,096),
thresholds_context.jsonl (synthetic sibling memories at R = 64 to 125,000). THRESHOLDS.md reads them.

usage (from experiments/; one CPU thread; ORGANISM_SPARSE=reduced):
  python3 -m lm_core.organism.scale.thresholds null OUT.json             (a) the null, the floors, the chance totals
  python3 -m lm_core.organism.scale.thresholds bank OUT.json             (c) quiet bells' read noise per rate
  python3 -m lm_core.organism.scale.thresholds build369 PICKLE           the trained d369 organism (grown once, saved)
  python3 -m lm_core.organism.scale.thresholds d369 OUT.json PICKLE      R = 64: every option against as built, dense,
                                                                          the same noise
  python3 -m lm_core.organism.scale.thresholds d371 OUT.json             (c) on d371's traces, and extended to large R
  python3 -m lm_core.organism.scale.thresholds scale OUT.jsonl --R ...   synthetic organisms, every option (--mode dense:
                                                                          every register simulated; --variants a,b,...)
  python3 -m lm_core.organism.scale.thresholds context OUT.jsonl --R ... synthetic sibling memories told apart by context
  python3 -m lm_core.organism.scale.thresholds summary [RESULTS_DIR]      the tables of the two .jsonl files
"""
from __future__ import annotations

import argparse
import glob
import json
import math
import os
import pickle
import re
import sys
import time

for _v in ("OMP_NUM_THREADS", "MKL_NUM_THREADS", "VECLIB_MAXIMUM_THREADS", "NUMBA_NUM_THREADS", "OPENBLAS_NUM_THREADS",
           "TORCHINDUCTOR_COMPILE_THREADS"):
    os.environ.setdefault(_v, "1")
os.environ.setdefault("ORGANISM_SPARSE", "reduced")

import numpy as np                                            # noqa: E402

HERE = os.path.dirname(os.path.abspath(__file__))
EXPERIMENTS = os.path.abspath(os.path.join(HERE, "..", "..", ".."))
if EXPERIMENTS not in sys.path:
    sys.path.insert(0, EXPERIMENTS)

from lm_core.organism import dynamics                         # noqa: E402
from lm_core.organism.body import DT, TEMP, read_mouth        # noqa: E402
from lm_core.organism.scale import event as E                 # noqa: E402
from lm_core.organism.scale import kernel as K                # noqa: E402

try:
    import torch                                              # noqa: E402  (imported by kernel.py anyway)
    torch.set_num_threads(1)
except ImportError:                                           # pragma: no cover
    torch = None

LIT = E.LIT
FF_GAIN, FF_FLOOR, SPARSE_MATCH = E.FF_GAIN, E.FF_FLOOR, E.SPARSE_MATCH
STRIKE = 0.25                 # a strike moves a bell this fraction of the way to the ceiling (organism.BANK_CHANNEL)
EVAL_STEPS = 1700             # the bank's advance per evaluation presentation (gap 100 + race 800 + recall 800)
RESULTS = os.path.join(HERE, "results")
D371 = "/Users/parzival/workspace/foundation-runs/trace-archive/d371"
GROUPS = ("now", "other ctx", "fillers", "targets", "rest")


def jsonable(x):
    if isinstance(x, dict):
        return {str(k): jsonable(v) for k, v in x.items()}
    if isinstance(x, (list, tuple)):
        return [jsonable(v) for v in x]
    if isinstance(x, np.ndarray):
        return jsonable(x.tolist())
    if isinstance(x, (np.integer,)):
        return int(x)
    if isinstance(x, (np.floating,)):
        return float(x)
    if isinstance(x, (np.bool_,)):
        return bool(x)
    return x


# =====================================================================================================================
# (a) The chance key match: its exact law, the floors that scale
# =====================================================================================================================
class MatchNull:
    """The chance key match of a register of P units with birth keys (complex normal rows) against ANY fixed sensory
    pattern p: a unit's x = |k.p| / (|k| |p|) has x^2 ~ Beta(1, W - 1) (the squared projection of an isotropic complex
    vector on a fixed direction), so P(x > m) = (1 - m^2)^(W - 1), density 2 (W - 1) m (1 - m^2)^(W - 2); the register's
    match is the mean of its P independent units (P = 1 or 2; the organism has 2). Survival by numerical integration on
    a fine grid; quantiles by bisection."""

    def __init__(self, W=64, P=2, grid=200001):
        assert P in (1, 2)
        self.W, self.P = int(W), int(P)
        self.x = np.linspace(0.0, 1.0, grid)
        n = self.W - 1
        self.f = 2.0 * n * self.x * np.clip(1.0 - self.x ** 2, 0.0, None) ** (n - 1)      # unit density
        self.unit_mean = float(np.trapezoid(self.unit_sf(self.x), self.x))
        self.unit_var = 1.0 / self.W - self.unit_mean ** 2                                  # E x^2 = 1/W
        self.mean = self.unit_mean
        self.sd = math.sqrt(self.unit_var / self.P)

    def unit_sf(self, m):
        m = np.asarray(m, float)
        return np.where(m <= 0.0, 1.0, np.where(m >= 1.0, 0.0, np.clip(1.0 - m ** 2, 0.0, None) ** (self.W - 1)))

    def sf(self, m):
        """P(register match > m)."""
        if self.P == 1:
            return float(self.unit_sf(m))
        return float(np.trapezoid(self.f * self.unit_sf(2.0 * m - self.x), self.x))

    def quantile_sf(self, p):
        """m with P(match > m) = p (bisection)."""
        lo, hi = 0.0, 1.0
        for _ in range(80):
            mid = 0.5 * (lo + hi)
            if self.sf(mid) > p:
                lo = mid
            else:
                hi = mid
        return 0.5 * (lo + hi)

    def mean_excess(self, floor):
        """E[(match - floor)+] = integral of the survival above the floor (it is below 1e-15 0.4 past any floor used)."""
        m = np.linspace(floor, min(1.0, floor + 0.4), 801)
        return float(np.trapezoid([self.sf(v) for v in m], m))

    def gauss_floor(self, N):
        return self.mean + self.sd * math.sqrt(2.0 * math.log(N))


def floors(rule, R, null):
    """(candidate floor, feedforward floor) at R under a rule: "built" (0.18, 0.2), "univ" (both at the 1 - 1/R
    quantile), "anch" (the (1 - c/R) quantiles with c calibrated to the organism's floors at R = 64), "gauss"."""
    if rule == "built":
        return SPARSE_MATCH, FF_FLOOR
    if rule == "univ":
        f = null.quantile_sf(1.0 / R)
        return f, f
    if rule == "anch":
        c_cand, c_ff = 64.0 * null.sf(SPARSE_MATCH), 64.0 * null.sf(FF_FLOOR)
        return null.quantile_sf(min(1.0, c_cand / R)), null.quantile_sf(min(1.0, c_ff / R))
    if rule == "gauss":
        f = null.gauss_floor(R)
        return f, f
    raise ValueError(rule)


def sample_matches(n, W=64, P=2, kind="birth", target="cue", seed=0, chunk=20000):
    """n random registers' matches against random sensory patterns. kind "birth": complex normal key rows (body.Body.grow);
    "learned": unit-modulus rows of random phases (a memory learned for some other cue: kernel.synthetic_organ's
    memories). target "cue": a unit-modulus pattern on a random 2/3 of the sites (the cue clamp's pattern); "senses":
    a complex normal vector (any other fixed vector)."""
    rng = np.random.default_rng(seed)
    out = []
    done = 0
    while done < n:
        c = min(chunk, n - done)
        if kind == "birth":
            k = rng.standard_normal((c * P, W)) + 1j * rng.standard_normal((c * P, W))
        else:
            k = np.exp(1j * rng.uniform(-np.pi, np.pi, (c * P, W)))
        if target == "cue":
            p = np.where(rng.random(W) > 1 / 3, np.exp(1j * rng.uniform(-np.pi, np.pi, W)), 0.0)
        else:
            p = rng.standard_normal(W) + 1j * rng.standard_normal(W)
        out.append((np.abs(k @ p) / (np.linalg.norm(k, axis=1) * np.linalg.norm(p))).reshape(c, P).mean(axis=1))
        done += c
    return np.concatenate(out)


# =====================================================================================================================
# (b) The lit-gated feedback: a step loop for event.run (the organism's own, called one step at a time)
# =====================================================================================================================
class GatedFeedback:
    """A stepper for event.run (its `stepper` hook): dynamics._steps with every simulated register's push on the senses
    multiplied by s_m = clip((A_m - threshold) / ramp, 0, 1) (ramp 0: the step 1[A_m > threshold]), A_m the register's
    power at the start of the step (the lit test the inhibition and the bank's channel use). It calls _steps one step
    at a time (about 33 us per call at R = 64) with the feedback block's rows gated, so the gate is exact per step and
    the physics is otherwise the organism's compiled loop. Runs without feedback are passed through unchanged."""

    def __init__(self, ramp=LIT, threshold=LIT):
        self.ramp, self.threshold = float(ramp), float(threshold)
        self.steps_gated = 0

    def gate(self, power):
        if self.ramp <= 0.0:
            return (power > self.threshold).astype(float)
        return np.clip((power - self.threshold) / self.ramp, 0.0, 1.0)

    def __call__(self, **a):
        if not a["use_sensory_from_hidden"]:
            return dynamics._steps(**a)
        if float(a["plasticity"]) > 0.0:
            raise NotImplementedError("a plastic run with feedback on: the trace would write ungated mirror rows")
        sfh_t = a["sensory_from_hidden_t"]                    # (2, H_s, W): hidden unit k's push on the senses
        full = sfh_t.copy()
        state = a["state"]
        W = a["sensory_from_hidden"].shape[0]
        Rs, P = a["within_register"].shape[0], a["within_register"].shape[1]
        noise, bank_noise = a["noise"], a["bank_noise"]
        held = bool(a["bank_hold"]) or bank_noise.shape[0] < noise.shape[0]
        before, n_rec = int(a["steps_before"]), int(a["n_recorded"])
        last = np.full(Rs, -1.0)
        try:
            for t in range(noise.shape[0]):
                h = state[0, 2 * W:]
                s = self.gate((h.real ** 2 + h.imag ** 2).reshape(Rs, P).sum(axis=1))
                changed = np.flatnonzero(s != last)
                if changed.size:                               # only the registers whose gate moved
                    rows = (changed[:, None] * P + np.arange(P)[None, :]).ravel()
                    sfh_t[:, rows, :] = full[:, rows, :] * np.repeat(s[changed], P)[None, :, None]
                    last = s
                a["noise"] = noise[t:t + 1]
                if not held:
                    a["bank_noise"] = bank_noise[t:t + 1]
                a["steps_before"], a["n_recorded"] = before + t, n_rec
                n_rec = dynamics._steps(**a)
            self.steps_gated += noise.shape[0]
        finally:                                               # event.run reuses the dict for its next chunk
            sfh_t[...] = full
            a["noise"], a["bank_noise"], a["steps_before"] = noise, bank_noise, before
        return n_rec


# =====================================================================================================================
# (c) The quiet bells' read noise, and the thresholded reading
# =====================================================================================================================
def context_read_of(rates_per_presentation):
    r = np.asarray(rates_per_presentation, float)
    return K.CONTEXT_SCALE * (1.0 - np.exp(-r)) / (1.0 - np.exp(-1.0))


def quiet_bells(rates_tu, n_bells, steps=EVAL_STEPS, onsets=1500, keep_last=0, seed=0):
    """Quiet bells (their slot never lit: g = 0) in closed form, read at onsets `steps` steps apart, the slow averages
    adapting at every onset as organism._gain_onset does (amp_mean += (|z| - amp_mean) / CONTEXT_ADAPT, after the
    reading). Starts at the stationary state (z complex normal, variance TEMP per part; amp_mean at E|z|) and runs
    `onsets` onsets so that the pair (z, amp_mean) is stationary too. Returns per rate: z (n_bells,), amp_mean
    (n_bells,), and the deviations |z| - amp_mean at the last `keep_last` onsets (keep_last, n_bells)."""
    rng = np.random.default_rng(seed)
    out = []
    for r in np.asarray(rates_tu, float):
        a = 1.0 - DT * r
        a_n = a ** steps
        sd = math.sqrt(2.0 * TEMP * r * DT) * math.sqrt((1.0 - a_n * a_n) / (1.0 - a * a))
        z = math.sqrt(TEMP) * (rng.standard_normal(n_bells) + 1j * rng.standard_normal(n_bells))
        m = np.full(n_bells, math.sqrt(math.pi * TEMP / 2.0))
        devs = []
        for t in range(onsets):
            z = a_n * z + sd * (rng.standard_normal(n_bells) + 1j * rng.standard_normal(n_bells))
            amp = np.abs(z)
            if t >= onsets - keep_last:
                devs.append(amp - m)
            m += (amp - m) / E.CONTEXT_ADAPT
        out.append({"z": z, "amp_mean": m, "devs": np.array(devs) if devs else None})
    return out


def soft(x, floor):
    return np.sign(x) * np.maximum(np.abs(x) - floor, 0.0)


def read_floor_for(eo, sigma_dev_by_rate, k=None):
    """The per-bell floor of option (c) in reading units: k x context_read_q x sigma_dev(rate of q); k = sqrt(2 ln Q)
    by default. sigma_dev_by_rate: {rate per time unit: sd of |z| - amp_mean of quiet bells}."""
    Q = eo.Q
    k = math.sqrt(2.0 * math.log(Q)) if k is None else float(k)
    rates = np.asarray(eo.bank_rate, float)
    keys = np.array(sorted(sigma_dev_by_rate))
    idx = np.abs(rates[:, None] - keys[None, :]).argmin(axis=1)
    sig = np.array([sigma_dev_by_rate[keys[i]] for i in idx])
    return k * np.asarray(eo.context_read, float) * sig


def sigma_dev_table(rates_tu, steps=EVAL_STEPS, n_bells=20000, onsets=1500, seed=0):
    """sd of |z| - amp_mean of quiet bells, per rate (quiet_bells: the last 200 onsets of n_bells bells)."""
    qb = quiet_bells(rates_tu, n_bells, steps=steps, onsets=onsets, keep_last=200, seed=seed)
    return {float(r): float(np.std(q["devs"])) for r, q in zip(rates_tu, qb)}


# =====================================================================================================================
# A presenter that also measures what the three options act on
# =====================================================================================================================
class ProbePresenter(E.Presenter):
    """event.Presenter, and per window: the race's candidates (by the floor), the feedforward total read on the live
    senses over EVERY register (gain x sum of max(match - ff_floor, 0)), the memory's own excess, the senses'
    amplitude (mean over the recorded samples when the window records), the winner's power, the quiet push on the
    senses (Re s^H F_unlit h_unlit / |s|^2, F the feedback through the gate if one is set; in event mode plus the mean
    field's E), and the learning windows' records (the equilibrium-propagation signal)."""

    def __init__(self, eo, mode="event", memory=None, gate=None, **kw):
        super().__init__(eo, mode, **kw)
        self.memory = memory
        self.gate_fn = gate                     # GatedFeedback or None (for the quiet push measure)
        self.cand = []
        self.wins = []
        self.learn_recs = {}
        self.gains = None
        self.E_diag = []

    def _active(self, match, extra=None):
        regs = super()._active(match, extra)
        if match is not None:
            self.cand.append({"by_floor": int((match >= self.floor).sum()), "simulated": int(regs.size)})
        return regs

    def _mean_field(self, sim_units, gains, deviating_units, inh, fb):
        Em = super()._mean_field(sim_units, gains, deviating_units, inh, fb)
        self.E_diag.append(0.0 if Em is None else float(np.real(np.trace(Em))) / self.eo.W)
        self.last_E = Em
        return Em

    def _phase_name(self, ph, record_every):
        if not ph.keys:
            return "gap"
        if ph.plasticity > 0.0:
            return "tune"
        if ph.nudge != 0.0:
            return "learn+" if ph.nudge > 0 else "learn-"
        if not ph.mouth:
            return "race"
        return "recall"

    def window(self, steps, ph, gains, deviating, cue, mask, target=None, record_every=0, frozen=None):
        self.gains = gains
        recs, sim, regs = super().window(steps, ph, gains, deviating, cue, mask, target, record_every, frozen)
        name = self._phase_name(ph, record_every)
        if name == "gap" or not record_every:                 # probe only the recorded ends of windows
            return recs, sim, regs
        eo = self.eo
        W, P = eo.W, eo.P
        s = eo.state[:W]
        cur = E.key_currents(eo, s)
        match = E.register_match(eo, cur, s)
        excess = np.maximum(match - self.ff_floor, 0.0)
        power = E.register_power(eo)
        row = {"phase": name, "ff_total": FF_GAIN * float(excess.sum()),
               "n_above_ff": int((match > self.ff_floor).sum()), "n_above_floor": int((match >= self.floor).sum()),
               "lit": int((power > LIT).sum()), "powered": int((power > E.SPARSE_POWER * LIT).sum()),
               "top_power": float(power.max())}
        if self.memory is not None:
            row["memory_excess"] = float(excess[self.memory])
            row["memory_match"] = float(match[self.memory])
            row["memory_power"] = float(power[self.memory])
        if self.mode == "gpu" or recs is None or not len(recs):
            row["senses_mean"] = float(np.abs(s).mean())
        else:
            row["senses_mean"] = float(np.abs(recs[:, 0, :W]).mean())
        if ph.feedback != 0.0:
            # the push the senses FEEL from every unlit register, as a gain on them (Re s^H push / |s|^2): the simulated
            # unlit units through the gate (if any), plus, in event mode, the quiet units' mean field E s when it is on
            h = eo.state[2 * W:]
            unlit = np.repeat(power <= LIT, P)
            if self.mode == "event":
                simulated = np.zeros(eo.H, bool)
                simulated[np.asarray(sim[2 * W:]) - 2 * W] = True
                unlit &= simulated
            sg = np.ones(eo.R) if self.gate_fn is None else self.gate_fn.gate(power)
            hu = np.where(unlit, h * np.repeat(sg, P), 0.0)
            push = np.conj(eo.keys).T @ hu * ph.feedback
            if self.mode == "event" and self.mean_field and getattr(self, "last_E", None) is not None:
                push = push + self.last_E @ s
            row["quiet_push_gain"] = float(np.real(np.vdot(s, push)) / max(np.vdot(s, s).real, 1e-12))
            row["E_diag"] = self.E_diag[-1] if (self.mode == "event" and self.E_diag) else 0.0
        if name.startswith("learn"):
            self.learn_recs[name] = (recs, sim)
        self.wins.append(row)
        return recs, sim, regs


def ep_answer_signal(pr, winner):
    """The learning rule's measurement for the winner's answer couplings (mouth <- its units): the mean of
    m_i conj(h_k) over the nudged-plus window's records minus the nudged-minus window's (organism.py's
    equilibrium propagation reads these correlations). Dense records only."""
    eo = pr.eo
    W, P = eo.W, eo.P
    out = []
    for name in ("learn+", "learn-"):
        recs, sim = pr.learn_recs[name]
        pos = {int(u): i for i, u in enumerate(sim)}
        cols = [pos[2 * W + winner * P + q] for q in range(P)]
        m = recs[:, 0, W:2 * W]
        h = recs[:, 0, cols]
        out.append(np.einsum("ti,tk->ik", m, np.conj(h)) / len(recs))
    return out[0] - out[1]


# =====================================================================================================================
# Variants of the physics
# =====================================================================================================================
VARIANTS = {
    #           floors   gate     quiet mean field   thresholded reading
    "built":  ("built", None,    True,  False),        # the physics as built (floors 0.18 / 0.2)
    "a":      ("anch",  None,    True,  False),        # (a) floors at the (1 - c/R) quantile, c from the R = 64 floors
    "au":     ("univ",  None,    True,  False),        # (a) floors at the (1 - 1/R) quantile
    "nomf":   ("anch",  None,    False, False),        # REPORT's "no mean field": quiet push dropped, nothing gated
    "b":      ("built", "ramp",  False, False),        # (b) lit-gated feedback, ramp = LIT
    "b_step": ("built", "step",  False, False),        # (b) a hard step at LIT
    "ab":     ("anch",  "ramp",  False, False),
    "c":      ("built", None,    True,  True),         # (c) the thresholded onset reading
    "abc":    ("anch",  "ramp",  False, True),         # all three
    "aubc":   ("univ",  "ramp",  False, True),
}


def presenter_kwargs(name, R, null, eo=None, sigma_dev=None, k_read=None):
    """(Presenter keyword arguments, the gate or None) for a named variant at R."""
    rule, gate, mf, read = VARIANTS[name]
    cand, ff = floors(rule, R, null)
    kw = dict(floor=cand, ff_floor=ff, mean_field=mf)
    g = None
    if gate is not None:
        g = GatedFeedback(ramp=LIT if gate == "ramp" else 0.0)
        kw["stepper"] = g
    if read:
        kw["read_floor"] = read_floor_for(eo, sigma_dev, k_read)
    return kw, g


def bank_rates_tu(eo):
    """The bank's distinct rates per time unit, fastest first."""
    return sorted(set(np.round(np.asarray(eo.bank_rate, float), 15).tolist()), reverse=True)


# =====================================================================================================================
# null: (a)'s statistics (no organism needed)
# =====================================================================================================================
R_GRID = (64, 512, 4096, 16384, 65536, 125000, 1000000, 10000000)


def cmd_null(out_path, samples=2000000):
    t0 = time.time()
    null = MatchNull(64, 2)
    rep = {"W": 64, "P": 2, "exact": {"mean": null.mean, "sd": null.sd, "unit_mean": null.unit_mean,
                                      "unit_sd": math.sqrt(null.unit_var)}}
    # the law against samples: birth keys vs a cue's pattern (the race's candidates) and vs any vector (the live
    # senses); unit-modulus keys (memories learned for other cues) vs a cue's pattern
    ms = (0.10, 0.15, 0.18, 0.20, 0.22, 0.25, 0.28, 0.30, 0.33)
    emp = {}
    for kind, target, n in (("birth", "cue", samples), ("birth", "senses", samples // 4), ("learned", "cue", samples // 2)):
        m = sample_matches(n, kind=kind, target=target, seed=hash((kind, target)) % 1000)
        emp[f"{kind}_vs_{target}"] = {"n": n, "mean": float(m.mean()), "sd": float(m.std()),
                                      "sf": {f"{v:.2f}": float((m > v).mean()) for v in ms}}
        print(kind, target, emp[f"{kind}_vs_{target}"]["mean"], emp[f"{kind}_vs_{target}"]["sd"], flush=True)
    rep["sf_exact"] = {f"{v:.2f}": null.sf(v) for v in ms}
    rep["sampled"] = emp
    # the floors at each R, the expected chance crossings and the feedforward total from chance registers
    rows = []
    c_cand, c_ff = 64.0 * null.sf(SPARSE_MATCH), 64.0 * null.sf(FF_FLOOR)
    rep["anchored_c"] = {"candidates": c_cand, "feedforward": c_ff}
    for R in R_GRID:
        row = {"R": R}
        for rule in ("built", "anch", "univ", "gauss"):
            cand, ff = floors(rule, R, null)
            row[rule] = {"candidate_floor": cand, "ff_floor": ff,
                         "chance_candidates": R * null.sf(cand), "chance_above_ff": R * null.sf(ff),
                         "chance_ff_total": FF_GAIN * R * null.mean_excess(ff)}
        rows.append(row)
        print(R, {k: (round(row[k]["ff_floor"], 4), round(row[k]["chance_above_ff"], 2),
                      round(row[k]["chance_ff_total"], 4)) for k in ("built", "anch", "univ", "gauss")}, flush=True)
    rep["floors"] = rows
    # the tail is not Gaussian: the tail scale of the register's match, from the exact law (-d ln sf / d m = m / s^2)
    tail = []
    for m in (0.2, 0.25, 0.3, 0.35):
        h = 1e-4
        slope = -(math.log(null.sf(m + h)) - math.log(null.sf(m - h))) / (2 * h)
        tail.append({"m": m, "tail_s": math.sqrt(m / slope)})
    rep["tail_scale"] = {"sd": null.sd, "s_at": tail, "s_component": 1.0 / math.sqrt(2.0 * 2 * (64 - 1)),
                         "note": "a Gaussian tail in the match's own sd would have s = sd"}
    rep["seconds"] = time.time() - t0
    with open(out_path, "w") as f:
        json.dump(jsonable(rep), f, indent=1)
    return rep


# =====================================================================================================================
# bank: (c)'s read noise of quiet bells, by rate (closed form) and in d371's traces
# =====================================================================================================================
D369_RATES_TU = [r / K.PRESENTATION_TU for r in K.BANK_RATES]


def roles(z):
    """analyze_d371.roles: per trial, the role of each bank unit's slot (an index into GROUPS)."""
    ctx, ctx_reg, slot = z["ctx"], z["ctx_reg"], z["bank_slot"]
    ctx_slots = {int(c): set(int(m) for m in ctx_reg[ctx == c]) for c in np.unique(ctx)}
    all_ctx = set().union(*ctx_slots.values())
    fill = set(int(m) for m in z["fill_reg"].ravel())
    tgt = set(int(m) for m in z["reg"])
    base = np.full(slot.shape, 4)
    for g, s in ((3, tgt), (2, fill), (1, all_ctx)):
        base[np.isin(slot, list(s))] = g
    per_trial = np.repeat(base[None, :], len(ctx), axis=0)
    for i, c in enumerate(ctx):
        per_trial[i, np.isin(slot, list(ctx_slots[int(c)]))] = 0
    return per_trial, base


def cmd_bank(out_path):
    t0 = time.time()
    rep = {"TEMP": TEMP, "rayleigh_sd": math.sqrt((4.0 - math.pi) / 2.0 * TEMP),
           "rayleigh_mean": math.sqrt(math.pi * TEMP / 2.0), "context_read": context_read_of(K.BANK_RATES).tolist()}
    # closed-form quiet bells at three onset spacings (evaluation 1,700 steps; learning 1,900; a nominal presentation
    # 3,300): sd of the deviation, its tail, the soft-thresholded power, the expected crossings among N bells
    model = {}
    for steps in (1700, 1900, 3300):
        qb = quiet_bells(D369_RATES_TU, 20000, steps=steps, onsets=1500, keep_last=100, seed=steps)
        model[steps] = []
        for r, rp, q in zip(D369_RATES_TU, K.BANK_RATES, qb):
            d = q["devs"].ravel()
            sd = float(d.std())
            row = {"rate_per_presentation": rp, "sd_dev": sd, "mean_dev": float(d.mean()),
                   "sd_read": sd * float(context_read_of([rp])[0]), "n": int(d.size)}
            for N in (384, 6 * 4096, 6 * 125000):
                k = math.sqrt(2.0 * math.log(N))
                p = float((np.abs(d) > k * sd).mean())
                row[f"N{N}"] = {"k": k, "p_cross": p, "expected_crossings_if_all_this_rate": p * N,
                                "soft_power_per_bell": float(np.mean(soft(d, k * sd) ** 2)) / sd ** 2}
            model[steps].append(row)
        print(steps, [(round(r["sd_dev"], 4), round(r["sd_read"], 5)) for r in model[steps]], flush=True)
    rep["model"] = model
    # the tail of a fast quiet bell's deviation, against the Gaussian rule: chance crossings among N bells at
    # k = sqrt(2 ln N) (in the deviation's own sd) and at the exact (1 - 1/N) quantile (a large sample)
    big = quiet_bells([D369_RATES_TU[0]], 400000, steps=EVAL_STEPS, onsets=400, keep_last=10, seed=11)[0]["devs"].ravel()
    sd = float(big.std())
    tail = []
    for N in (384, 4096, 24576, 98304, 750000):
        k = math.sqrt(2.0 * math.log(N))
        p = float((np.abs(big) > k * sd).mean())
        tail.append({"N": N, "k": k, "p_cross_gauss_rule": p, "expected_crossings": p * N,
                     "exact_quantile_in_sd": float(np.quantile(np.abs(big), 1.0 - 1.0 / N) / sd)
                     if N <= big.size / 20 else None})
    rep["fast_tail"] = {"n": int(big.size), "sd": sd, "rows": tail}
    print("fast tail", [(t["N"], round(t["expected_crossings"], 2)) for t in tail], flush=True)
    # d371's traces: the quiet ("rest") bells' read noise per rate, and their mean
    traces = []
    for path in sorted(glob.glob(os.path.join(D371, "T_d*_*.npz"))):
        z = np.load(path)
        raw, read, rates = z["raw"], z["context_read"], z["bank_rates"]
        _, base = roles(z)
        rate_set = sorted(set(rates.tolist()), reverse=True)
        dev = raw / read[None, :]
        row = {"trace": os.path.basename(path), "quiet_slots": int(len(set(z["bank_slot"][base == 4].tolist()))),
               "trials": int(raw.shape[0])}
        for k, r in enumerate(rate_set):
            sel = (base == 4) & (rates == r)
            d = dev[:, sel].ravel()
            row[f"rate{k}"] = {"sd_dev": float(d.std()), "mean_dev": float(d.mean()), "rms_dev": float(np.sqrt((d ** 2).mean())),
                               "sd_read": float(d.std() * read[sel][0])}
        traces.append(row)
        print(row["trace"], [round(row[f"rate{k}"]["sd_read"], 5) for k in range(len(rate_set))], flush=True)
    rep["d371_quiet"] = traces
    rep["seconds"] = time.time() - t0
    with open(out_path, "w") as f:
        json.dump(jsonable(rep), f, indent=1)
    return rep


# =====================================================================================================================
# build369: the trained d369 organism of the prototype (validate.grow_and_learn), grown once and saved
# =====================================================================================================================
def cmd_build369(path):
    from lm_core.organism.scale import validate as V
    t0 = time.time()
    org, world, _ = V.grow_and_learn(V.d369_config(), seed=105, pairs=48)
    eo = E.from_organism(org)
    rng = np.random.default_rng(5)
    cues = []
    for c in range(10):                                        # agree()'s cues: 8 contexts + 2 targets
        noisy, mask = world.present(c, rng, 1)
        cues.append((np.array(noisy[0]), np.array(mask[0], bool)))
    reward = [[float(world.reward(c, a)) for a in range(len(org.action_codes))] for c in range(8)]
    meta = {"slots_in_use": int(org.filing.in_use.sum()), "in_use": np.asarray(org.filing.in_use, bool),
            "answered_units": int(np.sum(np.any(org.body.C[64:128, 128:] != 0, axis=0))),
            "bank_rates": np.asarray(org.bank_rates, float), "gain_bar": float(org.gain_bar),
            "seconds": time.time() - t0}
    with open(path, "wb") as f:
        pickle.dump({"eo": eo, "cues": cues, "reward": reward, "meta": meta}, f)
    print(f"d369 organism: {meta['slots_in_use']} slots in use, {meta['answered_units']} answered units, "
          f"{meta['seconds']:.0f}s -> {path}", flush=True)


# =====================================================================================================================
# d369: R = 64, dense (every register), each option against as built with THE SAME noise
# =====================================================================================================================
def run_presentation(base, seed, cue, mask, learn, variant, null, sigma_dev, mode="dense", memory=None,
                     share_keys=False):
    eo = base.copy(seed=seed, share_keys=share_keys)
    kw, gate = presenter_kwargs(variant, eo.R, null, eo, sigma_dev)
    pr = ProbePresenter(eo, mode, memory=memory, gate=gate, **kw)
    res = pr.present(cue, mask, learn=learn)
    E.bring_bells(eo)
    out = {"winner": res["winner"], "action": res["action"], "active": res["active"], "probes": pr.wins,
           "gains": pr.gains[::eo.P].copy(), "state": eo.state.copy(), "bells": eo.bells.copy(), "cand": pr.cand,
           "E_diag": pr.E_diag, "kw": {k: (float(v) if isinstance(v, (float, int)) else type(v).__name__)
                                        for k, v in kw.items()}}
    if learn and mode == "dense":
        out["ep"] = ep_answer_signal(pr, res["winner"])
    return out


def _phase(probes, name):
    rows = [p for p in probes if p["phase"] == name]
    return rows[-1] if rows else None


def compare_runs(ref, other, W=64):
    """How far `other` is from `ref` (same organism, cue and, for same-noise arms, the same noise)."""
    d = {"same_winner": ref["winner"] == other["winner"], "same_action": ref["action"] == other["action"],
         "max_units": float(np.max(np.abs(ref["state"] - other["state"]))),
         "max_senses": float(np.max(np.abs(ref["state"][:W] - other["state"][:W]))),
         "max_bells": float(np.max(np.abs(ref["bells"] - other["bells"]))),
         "gain_changed_slots": int(np.sum(np.abs(ref["gains"] - other["gains"]) > 1e-12)),
         "max_gain_change": float(np.max(np.abs(ref["gains"] - other["gains"])))}
    for ph in ("race", "recall"):
        a, b = _phase(ref["probes"], ph), _phase(other["probes"], ph)
        if a and b:
            d[f"{ph}_senses"] = (a["senses_mean"], b["senses_mean"])
            d[f"{ph}_ff_total"] = (a["ff_total"], b["ff_total"])
            d[f"{ph}_top_power"] = (a["top_power"], b["top_power"])
            if "quiet_push_gain" in a:
                d[f"{ph}_quiet_push"] = (a["quiet_push_gain"], b.get("quiet_push_gain"))
    if "ep" in ref and "ep" in other and ref["winner"] == other["winner"]:
        n = float(np.linalg.norm(ref["ep"]))
        d["ep_rel_diff"] = float(np.linalg.norm(other["ep"] - ref["ep"])) / max(n, 1e-300)
        d["ep_norm"] = (n, float(np.linalg.norm(other["ep"])))
    return d


def slot_gains(match):
    """organism._gain_onset's "bar" rule (event.onset_gains): every slot's held input gain from its row match."""
    lift = np.clip((match - E.GAIN_BAR) / E.GAIN_RAMP, 0.0, 1.0)
    drop = np.clip((-match - E.GAIN_BAR) / E.GAIN_RAMP, 0.0, 1.0)
    return E.GAIN_NEUTRAL + (1.0 + E.GAIN_UP - E.GAIN_NEUTRAL) * lift - (E.GAIN_NEUTRAL - (1.0 - E.CONTEXT_GAIN)) * drop


def row_matches(eo, a):
    match = np.zeros(eo.R)
    for m in np.flatnonzero(np.diff(eo.ctx_ptr)):
        s, e = eo.ctx_ptr[m], eo.ctx_ptr[m + 1]
        match[m] = float(eo.ctx_vals[s:e] @ a[eo.ctx_cols[s:e]])
    return match


def reading_composition(eo, in_use, read_floor):
    """The onset reading of an organism's bank as it stands (without moving it): the share of its power on the bells of
    slots in use and of quiet slots, the rows' matches and the slot gains, as built and soft-thresholded."""
    amp = np.abs(eo.bells)
    a = eo.context_read * (amp - eo.amp_mean)
    slot = np.arange(eo.Q) % eo.R
    quiet = ~np.asarray(in_use, bool)[slot]
    out = {}
    for name, x in (("built", a), ("thresholded", soft(a, read_floor))):
        p = x ** 2
        tot = float(p.sum())
        u = x / math.sqrt(tot) if tot > 0 else x
        match = row_matches(eo, u)
        g = slot_gains(match)
        out[name] = {"quiet_share": float(p[quiet].sum()) / tot if tot > 0 else 0.0,
                     "quiet_bells_nonzero": int(np.sum((x != 0) & quiet)), "quiet_bells": int(quiet.sum()),
                     "match": match, "gain": g}
    out["max_match_change"] = float(np.max(np.abs(out["built"]["match"] - out["thresholded"]["match"])))
    out["gain_changed_slots"] = int(np.sum(np.abs(out["built"]["gain"] - out["thresholded"]["gain"]) > 1e-12))
    out["max_gain_change"] = float(np.max(np.abs(out["built"]["gain"] - out["thresholded"]["gain"])))
    return out


def cmd_d369(out_path, pkl, seeds=8, learn_seeds=4, arms=("built2", "au", "b", "b_step", "c", "abc", "aubc")):
    t0 = time.time()
    with open(pkl, "rb") as f:
        d = pickle.load(f)
    base, cues, reward = d["eo"], d["cues"], d["reward"]
    null = MatchNull(base.W, base.P)
    rates = bank_rates_tu(base)
    sigma_dev = sigma_dev_table(rates)
    rep = {"meta": d["meta"], "sigma_dev": sigma_dev, "arms": list(arms),
           "floors_R64": {r: floors(r, 64, null) for r in ("built", "anch", "univ")},
           "read_floor_k": math.sqrt(2.0 * math.log(base.Q))}
    # the organism's own key matches against its cues (in use vs not), against the null's floors
    in_use = np.asarray(d["meta"]["in_use"], bool)
    km = []
    for cue, mask in cues:
        pat = E.cue_pattern(cue, mask)
        m = E.register_match(base, E.key_currents(base, pat), pat)
        km.append({"best": float(m.max()), "best_in_use": bool(in_use[int(np.argmax(m))]),
                   "unused_above": {f"{v:.3f}": int(np.sum(m[~in_use] >= v)) for v in
                                    (SPARSE_MATCH, FF_FLOOR, floors("univ", 64, null)[1])},
                   "in_use_above": {f"{v:.3f}": int(np.sum(m[in_use] >= v)) for v in
                                    (SPARSE_MATCH, FF_FLOOR, floors("univ", 64, null)[1])},
                   "unused_mean": float(m[~in_use].mean()), "unused_sd": float(m[~in_use].std())})
    rep["key_matches"] = km
    rep["reading"] = reading_composition(base, in_use, read_floor_for(base, sigma_dev))
    print("onset reading:", json.dumps(jsonable(rep["reading"])), flush=True)
    rows = []
    for learn in (False, True):
        for i, (cue, mask) in enumerate(cues):
            for s in range(learn_seeds if learn else seeds):
                seed = 1000 * i + 10 * s + (7 if learn else 1)
                ref = run_presentation(base, seed, cue, mask, learn, "built", null, sigma_dev)
                right = (reward[i][ref["action"]] > 0) if i < 8 else None
                for arm in arms:
                    if arm == "built2":                      # the noise floor: as built, other noise
                        other = run_presentation(base, seed + 5, cue, mask, learn, "built", null, sigma_dev)
                    else:
                        other = run_presentation(base, seed, cue, mask, learn, arm, null, sigma_dev)
                    c = compare_runs(ref, other)
                    c.update({"arm": arm, "cue": i, "seed": s, "learn": learn, "winner": [ref["winner"], other["winner"]],
                              "action": [ref["action"], other["action"]], "right": right,
                              "right_other": (reward[i][other["action"]] > 0) if i < 8 else None})
                    rows.append(c)
            print(f"learn={learn} cue {i}: " + ", ".join(
                f"{a} w{np.mean([r['same_winner'] for r in rows if r['arm'] == a and r['learn'] == learn]):.2f}"
                f" a{np.mean([r['same_action'] for r in rows if r['arm'] == a and r['learn'] == learn]):.2f}"
                for a in arms), f"({time.time() - t0:.0f}s)", flush=True)
    summary = {}
    for learn in (False, True):
        for arm in arms:
            rr = [r for r in rows if r["arm"] == arm and r["learn"] == learn]
            sm = {"n": len(rr), "same_winner": float(np.mean([r["same_winner"] for r in rr])),
                  "same_action": float(np.mean([r["same_action"] for r in rr])),
                  "median_max_units": float(np.median([r["max_units"] for r in rr])),
                  "median_max_bells": float(np.median([r["max_bells"] for r in rr])),
                  "gain_changed_slots_mean": float(np.mean([r["gain_changed_slots"] for r in rr]))}
            for key in ("recall_senses", "race_ff_total", "recall_quiet_push", "recall_top_power"):
                v = [r[key] for r in rr if key in r and r[key][1] is not None]
                if v:
                    v = np.array(v, float)
                    sm[key] = {"built": float(v[:, 0].mean()), "arm": float(v[:, 1].mean()),
                               "mean_abs_diff": float(np.abs(v[:, 1] - v[:, 0]).mean())}
            rt = [r for r in rr if r["right"] is not None]
            if rt:
                sm["right_built"] = float(np.mean([r["right"] for r in rt]))
                sm["right_arm"] = float(np.mean([r["right_other"] for r in rt]))
            ep = [r["ep_rel_diff"] for r in rr if "ep_rel_diff" in r]
            if ep:
                sm["ep_rel_diff_median"] = float(np.median(ep))
                sm["ep_rel_diff_max"] = float(np.max(ep))
            summary[f"{'learn' if learn else 'eval'}:{arm}"] = sm
            print(f"{'learn' if learn else 'eval'}:{arm}", json.dumps(jsonable(sm)), flush=True)
    rep["summary"] = summary
    rep["rows"] = rows
    rep["seconds"] = time.time() - t0
    with open(out_path, "w") as f:
        json.dump(jsonable(rep), f, indent=1)
    return rep


# =====================================================================================================================
# d371: (c) on the trained organisms' onset readings (d371's traces), at R = 64 and extended to large R
# =====================================================================================================================
def _class_share(U, y):
    """d371's B: the between-class variance of the unit readings (post_offline_bands.B_of)."""
    mu = np.array([U[y == k].mean(axis=0) for k in range(4)])
    m = U.mean(axis=0)
    return float(np.mean([np.sum((mu[k] - m) ** 2) for k in range(4)]))


def _decisions(z, match):
    """post_ties.py's reading of the matches: per trial, the target's slots (slots that answered this target at
    evaluation) fully lifted (match >= bar + ramp); a right-action slot among them; a wrong-action slot among them."""
    reg, act, right, tgt, cls = z["reg"], z["act"], z["right"], z["tgt"], z["cls"]
    full = float(z["gain_bar"]) + float(z["gain_ramp"])
    slot_act, good = {}, {}
    for m in np.unique(reg):
        for t in np.unique(tgt):
            sel = (reg == m) & (tgt == t)
            if sel.any():
                slot_act[(m, t)] = np.bincount(act[sel]).argmax()
    for t in np.unique(tgt):
        for k in range(4):
            sel = (tgt == t) & (cls == k) & (right > 0)
            if sel.any():
                good[(t, k)] = np.bincount(act[sel]).argmax()
    rl, wl, dec, lifted_sets = [], [], [], []
    for i in range(len(reg)):
        t, k = tgt[i], cls[i]
        slots = [m for (m, tt) in slot_act if tt == t]
        lifted = [m for m in slots if match[i, m] >= full]
        ok = [m for m in lifted if (t, k) in good and slot_act[(m, t)] == good[(t, k)]]
        bad = [m for m in lifted if not ((t, k) in good and slot_act[(m, t)] == good[(t, k)])]
        rl.append(bool(ok))
        wl.append(bool(bad))
        dec.append(bool(ok) and not bad)
        lifted_sets.append(tuple(sorted(lifted)))
    ans_full = match[np.arange(len(reg)), reg] >= full
    return {"right_lifted": float(np.mean(rl)), "wrong_lifted": float(np.mean(wl)), "decisive": float(np.mean(dec)),
            "answering_slot_full_lift": float(np.mean(ans_full))}, lifted_sets


def cmd_d371(out_path, R_ext=(64, 256, 1024, 4096, 16384, 125000)):
    t0 = time.time()
    # the quiet bells' deviation per rate (steady state, evaluation spacing): sd for the floors, and a large sample for
    # the extension's added quiet slots (their mean square, and their mean square after the soft threshold)
    qb = quiet_bells(D369_RATES_TU, 100000, steps=EVAL_STEPS, onsets=1500, keep_last=20, seed=371)
    dev_pool = [q["devs"].ravel() for q in qb]
    sig = np.array([d.std() for d in dev_pool])
    read6 = context_read_of(K.BANK_RATES)
    rep = {"sigma_dev": sig, "R_ext": list(R_ext), "traces": []}
    for path in sorted(glob.glob(os.path.join(D371, "T_d*_*.npz")),
                       key=lambda p: tuple(int(v) for v in re.findall(r"T_d(\d+)_(\d+)", p)[0])):
        z = np.load(path)
        raw, read, rates, slot = z["raw"], z["context_read"], z["bank_rates"], z["bank_slot"]
        Q = raw.shape[1]
        Wr = z["ctx_w"][:, :Q]
        rate_set = sorted(set(rates.tolist()), reverse=True)
        qidx = np.array([rate_set.index(r) for r in rates])
        role, base = roles(z)
        y = z["cls"]
        U0 = raw / np.linalg.norm(raw, axis=1, keepdims=True)
        stored = float(np.max(np.abs(U0 @ Wr.T - z["match"])))   # the organism's own matches, reproduced?
        dec_built64, sets_built64 = _decisions(z, U0 @ Wr.T)
        tr = {"trace": os.path.basename(path), "trials": int(raw.shape[0]), "targets_right": float(z["right"].mean()),
              "match_reproduced_max_err": stored, "rows": []}
        for R in R_ext:
            n_extra = max(R - 64, 0)
            Qn = 6 * R
            k_R = math.sqrt(2.0 * math.log(Qn))
            row = {"R": R, "k": k_R, "added_quiet_bells": 6 * n_extra}
            msq = np.array([np.mean(d ** 2) for d in dev_pool])
            readings = {"built": (raw, n_extra * float(np.sum(read6 ** 2 * msq)), 0.0)}
            # soft (the option), hard (keep a bell whole above its floor), and soft at a FIXED k = 2 (no growth with N)
            # the tail-correct floor: per rate, the exact (1 - 1/(6R)) quantile of a quiet bell's |deviation| (in sd units)
            k_exact = np.array([np.quantile(np.abs(d), 1.0 - 1.0 / Qn) / sd_ for d, sd_ in zip(dev_pool, sig)])
            row["k_exact_by_rate"] = k_exact
            for name, kk, hard in (("thresholded", np.full(6, k_R), False), ("hard", np.full(6, k_R), True),
                                   ("soft_k2", np.full(6, 2.0), False), ("hard_exact", k_exact, True)):
                floor = kk[qidx] * read * sig[qidx]
                X = np.where(np.abs(raw) > floor, raw, 0.0) if hard else soft(raw, floor)
                if hard:
                    em = [np.mean(np.where(np.abs(d) > k_ * sd_, d, 0.0) ** 2) for d, sd_, k_ in zip(dev_pool, sig, kk)]
                else:
                    em = [np.mean(soft(d, k_ * sd_) ** 2) for d, sd_, k_ in zip(dev_pool, sig, kk)]
                cross = n_extra * float(np.sum([np.mean(np.abs(d) > k_ * sd_) for d, sd_, k_ in zip(dev_pool, sig, kk)]))
                readings[name] = (X, n_extra * float(np.sum(read6 ** 2 * np.array(em))), cross)
            for name, (X, extra, cross_extra) in readings.items():
                p = X ** 2
                tot = p.sum(axis=1) + extra
                share = {GROUPS[g]: float(np.mean((p * (role == g)).sum(axis=1) / tot)) for g in range(len(GROUPS))}
                share["rest"] = float(np.mean(((p * (role == 4)).sum(axis=1) + extra) / tot))
                U = X / np.sqrt(tot)[:, None]
                match = U @ Wr.T
                dec, sets = _decisions(z, match)
                r = {"share": share, "class_share_B": _class_share(U, y), **dec,
                     "lifted_set_changed_vs_built64": float(np.mean([a != b for a, b in zip(sets, sets_built64)])),
                     "mean_abs_match_change_vs_built64": float(np.mean(np.abs(match - U0 @ Wr.T)[:, np.unique(z["reg"])])),
                     "norm_ratio_vs_built64": float(np.mean(np.sqrt(tot) / np.linalg.norm(raw, axis=1)))}
                if name != "built":
                    r["quiet_bells_crossing_per_trial"] = float(np.mean(((X != 0) & (role == 4)).sum(axis=1))) + cross_extra
                    r["signal_bells_zeroed_per_trial"] = float(np.mean(((X == 0) & (raw != 0) & (role != 4)).sum(axis=1)))
                    r["signal_bells_per_trial"] = float(np.mean(((raw != 0) & (role != 4)).sum(axis=1)))
                row[name] = r
            tr["rows"].append(row)
            print(tr["trace"], R, " | ".join("%s: rest %.4f now %.3f right %.2f wrong %.2f decisive %.2f changed %.2f" % (
                n, row[n]["share"]["rest"], row[n]["share"]["now"], row[n]["right_lifted"], row[n]["wrong_lifted"],
                row[n]["decisive"], row[n]["lifted_set_changed_vs_built64"]) for n in readings), flush=True)
        rep["traces"].append(tr)
    rep["seconds"] = time.time() - t0
    with open(out_path, "w") as f:
        json.dump(jsonable(rep), f, indent=1)
    return rep


# =====================================================================================================================
# scale: synthetic organisms (REPORT's: 64 memories with answers and random context rows), event-driven, every option
# =====================================================================================================================
def _row_out(pr, res, R, variant, kw, mem, right, sec, extra=None):
    race, recall = _phase(pr.wins, "race"), _phase(pr.wins, "recall")
    row = {"R": R, "variant": variant, "winner_is_memory": res["winner"] == mem, "action_right": res["action"] == right,
           "candidates_by_floor": pr.cand[0]["by_floor"] if pr.cand else None,
           "race_simulated": pr.cand[0]["simulated"] if pr.cand else None, "active": res["active"],
           "floor": kw["floor"], "ff_floor": kw["ff_floor"], "seconds": sec,
           "race_ff_total": race["ff_total"] if race else None, "race_n_above_ff": race["n_above_ff"] if race else None,
           "race_memory_excess": race.get("memory_excess") if race else None,
           "recall_senses": recall["senses_mean"] if recall else None,
           "recall_E_diag": max(pr.E_diag) if pr.E_diag else 0.0,
           "recall_quiet_push": recall.get("quiet_push_gain") if recall else None,
           "recall_lit": recall["lit"] if recall else None, "recall_powered": recall["powered"] if recall else None,
           "recall_ff_total": recall["ff_total"] if recall else None}
    if extra:
        row.update(extra)
    return row


def cmd_scale(out_path, R_list, cues=8, seeds=2, variants=("built", "a", "au", "nomf", "b", "ab", "abc"), mode="event"):
    null = MatchNull(64, 2)
    for R in R_list:
        t0 = time.time()
        organ = K.synthetic_organ(R, memories=min(64, R), seed=1)
        born = E.from_organ(organ, seed=1)
        W = organ.W
        rng = np.random.default_rng(3)
        cue_list = []
        for i in range(cues):
            mask = rng.random(W) > 1 / 3
            cue_list.append((organ.cues[i] + rng.vonmises(0.0, 4.0, W), mask, int(organ.memories[i]),
                             int(organ.actions[i])))
        del organ
        sigma_dev = sigma_dev_table(bank_rates_tu(born), n_bells=5000)
        share = R > 16384
        print(f"R={R}: built in {time.time() - t0:.0f}s", flush=True)
        for v in variants:
            nc, ns = cues, seeds
            if VARIANTS[v][0] == "built" and R > 16384:      # the organism's floors: ~7-12% of R simulated, slow
                nc, ns = min(cues, 4), 1
            kw, gate = presenter_kwargs(v, R, null, born, sigma_dev)
            t1 = time.time()
            base = E.settle(born.copy(seed=9, share_keys=share), mode, **kw)
            settle_s = time.time() - t1
            for i in range(nc):
                cue, mask, mem, right = cue_list[i]
                for s in range(ns):
                    eo = base.copy(seed=100 + 10 * i + s, share_keys=share)
                    kw, gate = presenter_kwargs(v, R, null, eo, sigma_dev)
                    pr = ProbePresenter(eo, mode, memory=mem, gate=gate, **kw)
                    t1 = time.perf_counter()
                    res = pr.present(cue, mask)
                    sec = time.perf_counter() - t1
                    row = _row_out(pr, res, R, v, kw, mem, right, sec, {"cue": i, "seed": s, "settle_s": settle_s,
                                                                        "oscillators": born.n_oscillators, "mode": mode})
                    with open(out_path, "a") as f:
                        f.write(json.dumps(jsonable(row)) + "\n")
                    print(json.dumps(jsonable({k: (round(x, 3) if isinstance(x, float) else x) for k, x in row.items()
                                               if k not in ("active", "settle_s", "oscillators")})), flush=True)


# =====================================================================================================================
# context: sibling memories (the same key, different answers) told apart only by the onset reading
# =====================================================================================================================
def _strike(eo, slot, rng):
    bpr = eo.Q // eo.R
    ids = np.arange(bpr) * eo.R + int(slot)
    E.bring_bells(eo, ids)
    phase = np.exp(1j * rng.uniform(-np.pi, np.pi))
    eo.bells[ids] = eo.bells[ids] + STRIKE * (K.BANK_CEILING * phase - eo.bells[ids])


def context_organism(R, pairs=4, seed=0, row_length=3.0, history=300, steps=EVAL_STEPS):
    """A synthetic organism of R registers with `pairs` pairs of sibling memories: both siblings of a pair have the same
    key (one cue) and different answers; sibling x of pair j is right in context x, which is the slot ctx[j, x] (a
    register outside the memories) having been lit (its bells struck) in the presentation before the cue. Sibling x's
    context row points at ctx[j, x]'s bells: its direction is the mean reading of those bells at the target onsets of
    a closed-form history (`history` (context, target) pairs: the context's slot struck, then the right sibling struck
    by its win; the slow averages moving at every onset). Every bell starts at the stationary state of a quiet bell
    (z, amp_mean jointly: quiet_bells), so the quiet bells' read noise is the physics', at every R."""
    organ = K.synthetic_organ(R, memories=2 * pairs, seed=seed)
    P = organ.P
    mem = organ.memories.copy()
    for j in range(pairs):
        a, b = mem[2 * j], mem[2 * j + 1]
        organ.keys[b * P:(b + 1) * P] = organ.keys[a * P:(a + 1) * P]
        organ.cues[2 * j + 1] = organ.cues[2 * j]
    eo = E.from_organ(organ, ctx_fanin=0, seed=seed)
    rng = np.random.default_rng([seed, 31])
    others = np.setdiff1d(np.arange(R), mem)
    ctx = rng.choice(others, size=2 * pairs, replace=False).reshape(pairs, 2)
    bpr = eo.Q // R
    qb = quiet_bells([float(eo.bank_rate[k * R]) for k in range(bpr)], R, steps=steps, onsets=1500, seed=seed + 5)
    for k in range(bpr):
        eo.bells[k * R:(k + 1) * R] = qb[k]["z"]
        eo.amp_mean[k * R:(k + 1) * R] = qb[k]["amp_mean"]
    eo.bell_clock[:] = eo.bank_clock
    hot = np.unique(np.concatenate([mem, ctx.ravel()]))
    hb = (np.arange(bpr)[:, None] * R + hot[None, :]).ravel()
    prof = {(j, x): [] for j in range(pairs) for x in range(2)}

    def onset(ids):
        E.bring_bells(eo, ids)
        amp = np.abs(eo.bells[ids])
        reading = eo.context_read[ids] * (amp - eo.amp_mean[ids])
        eo.amp_mean[ids] = eo.amp_mean[ids] + (amp - eo.amp_mean[ids]) / E.CONTEXT_ADAPT
        return reading

    for t in range(history):
        j, x = int(rng.integers(pairs)), int(rng.integers(2))
        onset(hb)                                              # the context's presentation
        _strike(eo, ctx[j, x], rng)
        eo.bank_clock += steps
        reading = onset(hb)                                    # the target's presentation
        ids = np.arange(bpr) * R + ctx[j, x]
        pos = {int(q): n for n, q in enumerate(hb)}
        prof[(j, x)].append(reading[[pos[int(q)] for q in ids]])
        _strike(eo, mem[2 * j + x], rng)
        eo.bank_clock += steps
    E.bring_bells(eo, hb)
    quiet = np.ones(eo.Q, bool)
    quiet[hb] = False
    eo.bell_clock[quiet] = eo.bank_clock                       # the quiet bells: stationary, now
    ptr, cols, vals = [0], [], []
    rows = {}
    for j in range(pairs):
        for x in range(2):
            p_ = np.mean(prof[(j, x)], axis=0) if prof[(j, x)] else np.ones(bpr)
            rows[int(mem[2 * j + x])] = (np.arange(bpr) * R + ctx[j, x], row_length * p_ / np.linalg.norm(p_))
    for m in range(R):
        if m in rows:
            cols.extend(rows[m][0].tolist())
            vals.extend(rows[m][1].tolist())
        ptr.append(len(cols))
    eo.ctx_ptr, eo.ctx_cols, eo.ctx_vals = np.asarray(ptr), np.asarray(cols, dtype=np.int64), np.asarray(vals, float)
    info = {"mem": mem, "ctx": ctx, "actions": organ.actions.copy(), "cues": organ.cues.copy(), "hot_bells": hb}
    return eo, info


def onset_probe(eo, info, j, x, read_floor):
    """The onset reading as onset_gains will read it (without moving anything): the deciding slot's share of its power,
    the quiet bells' share, the right and wrong siblings' row matches and gains; as built and thresholded."""
    E.bring_bells(eo)
    amp = np.abs(eo.bells)
    a = eo.context_read * (amp - eo.amp_mean)
    R = eo.R
    bpr = eo.Q // R
    deciding = np.arange(bpr) * R + info["ctx"][j, x]
    quiet = np.ones(eo.Q, bool)
    quiet[info["hot_bells"]] = False
    right, wrong = int(info["mem"][2 * j + x]), int(info["mem"][2 * j + 1 - x])
    out = {}
    for name, X in (("built", a), ("thr", soft(a, read_floor))):
        p = X ** 2
        tot = float(p.sum())
        u = X / math.sqrt(tot)
        m = row_matches(eo, u)
        g = slot_gains(m)
        out[name] = {"deciding_share": float(p[deciding].sum()) / tot, "quiet_share": float(p[quiet].sum()) / tot,
                     "match_right": float(m[right]), "match_wrong": float(m[wrong]), "gain_right": float(g[right]),
                     "gain_wrong": float(g[wrong])}
    return out


def cmd_context(out_path, R_list, pairs=4, trials=24, variants=("built", "c", "ab", "abc"), slow_trials=8):
    null = MatchNull(64, 2)
    for R in R_list:
        t0 = time.time()
        org, info = context_organism(R, pairs=pairs, seed=1)
        sigma_dev = sigma_dev_table(bank_rates_tu(org), n_bells=5000)
        rf = read_floor_for(org, sigma_dev)
        rng = np.random.default_rng([R, 5])
        seq = []
        for t in range(trials):
            j, x = int(rng.integers(pairs)), int(rng.integers(2))
            mask = rng.random(org.W) > 1 / 3
            seq.append((j, x, info["cues"][2 * j] + rng.vonmises(0.0, 4.0, org.W), mask))
        share = R > 16384
        print(f"R={R}: context organism in {time.time() - t0:.0f}s", flush=True)
        for v in variants:
            n = trials if not (VARIANTS[v][0] == "built" and R > 16384) else min(trials, slow_trials)
            eo = org.copy(seed=77, share_keys=share)
            for t in range(n):
                j, x, cue, mask = seq[t]
                E.bring_bells(eo)                              # the context's presentation (closed form, every bell)
                amp = np.abs(eo.bells)
                eo.amp_mean = eo.amp_mean + (amp - eo.amp_mean) / E.CONTEXT_ADAPT
                _strike(eo, info["ctx"][j, x], np.random.default_rng([R, t, 9]))
                eo.bank_clock += EVAL_STEPS
                probe = onset_probe(eo, info, j, x, rf)
                kw, gate = presenter_kwargs(v, R, null, eo, sigma_dev)
                mem, right = int(info["mem"][2 * j + x]), int(info["actions"][2 * j + x])
                pr = ProbePresenter(eo, "event", memory=mem, gate=gate, **kw)
                t1 = time.perf_counter()
                res = pr.present(cue, mask)
                sec = time.perf_counter() - t1
                row = _row_out(pr, res, R, v, kw, mem, right, sec,
                               {"trial": t, "pair": j, "context": x, "sibling_won": res["winner"] == int(info["mem"][2 * j + 1 - x]),
                                "onset": probe})
                with open(out_path, "a") as f:
                    f.write(json.dumps(jsonable(row)) + "\n")
                print(f"R={R} {v} t{t}: right {row['winner_is_memory']} action {row['action_right']} sibling "
                      f"{row['sibling_won']} | built: decide {probe['built']['deciding_share']:.3f} quiet "
                      f"{probe['built']['quiet_share']:.3f} m {probe['built']['match_right']:.2f}/"
                      f"{probe['built']['match_wrong']:.2f} | thr: decide {probe['thr']['deciding_share']:.3f} quiet "
                      f"{probe['thr']['quiet_share']:.4f} m {probe['thr']['match_right']:.2f}/{probe['thr']['match_wrong']:.2f}"
                      f" | {sec:.1f}s", flush=True)


# =====================================================================================================================
# summary: the tables of THRESHOLDS.md from the result files
# =====================================================================================================================
def cmd_summary(results=RESULTS):
    def load(name):
        path = os.path.join(results, name)
        return [json.loads(l) for l in open(path)] if os.path.exists(path) else []

    def mean(v):
        v = [x for x in v if x is not None]
        return float(np.mean(v)) if v else float("nan")

    order = list(VARIANTS)
    g = {}
    for r in load("thresholds_scale.jsonl"):
        g.setdefault((r.get("mode", "event"), r["R"], r["variant"]), []).append(r)
    print("| mode | R | variant | winner | action | floors cand/ff | race candidates | race ff total | above ff | memory "
          "excess | recall senses | E diag | quiet push felt | recall powered (max) | s/pres |")
    print("|---|---:|---|---:|---:|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|")
    for k in sorted(g, key=lambda k: (k[0] != "event", k[1], order.index(k[2]))):
        v = g[k]
        f = lambda key: mean([x[key] for x in v])
        print(f"| {k[0]} | {k[1]:,} | {k[2]} | {sum(x['winner_is_memory'] for x in v)}/{len(v)} | "
              f"{sum(x['action_right'] for x in v)}/{len(v)} | {v[0]['floor']:.3f}/{v[0]['ff_floor']:.3f} | "
              f"{f('candidates_by_floor'):.1f} | {f('race_ff_total'):.3f} | {f('race_n_above_ff'):.1f} | "
              f"{f('race_memory_excess'):.3f} | {f('recall_senses'):.3f} | {f('recall_E_diag'):.2f} | "
              f"{f('recall_quiet_push'):.2f} | {f('recall_powered'):.0f} ({max(x['recall_powered'] for x in v)}) | "
              f"{f('seconds'):.2f} |")
    g = {}
    for r in load("thresholds_context.jsonl"):
        g.setdefault((r["R"], r["variant"]), []).append(r)
    print()
    print("| R | variant | right sibling won | action right | deciding share built / thr | quiet share built / thr | "
          "right sibling's match built / thr | its gain built / thr | recall senses |")
    print("|---:|---|---:|---:|---|---|---|---|---:|")
    for k in sorted(g, key=lambda k: (k[0], order.index(k[1]))):
        v = g[k]
        o = lambda a, b: mean([x["onset"][a][b] for x in v])
        print(f"| {k[0]:,} | {k[1]} | {sum(x['winner_is_memory'] for x in v)}/{len(v)} | "
              f"{sum(x['action_right'] for x in v)}/{len(v)} | {o('built', 'deciding_share'):.4f} / "
              f"{o('thr', 'deciding_share'):.3f} | {o('built', 'quiet_share'):.3f} / {o('thr', 'quiet_share'):.4f} | "
              f"{o('built', 'match_right'):.3f} / {o('thr', 'match_right'):.3f} | {o('built', 'gain_right'):.2f} / "
              f"{o('thr', 'gain_right'):.2f} | {mean([x['recall_senses'] for x in v]):.2f} |")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("what", choices=["null", "bank", "build369", "d369", "d371", "scale", "context", "summary"])
    ap.add_argument("out", nargs="?", default=None)
    ap.add_argument("pickle", nargs="?", default=None)
    ap.add_argument("--R", default="64,4096,125000")
    ap.add_argument("--seeds", type=int, default=8)
    ap.add_argument("--learn-seeds", type=int, default=4)
    ap.add_argument("--cues", type=int, default=8)
    ap.add_argument("--scale-seeds", type=int, default=2)
    ap.add_argument("--trials", type=int, default=24)
    ap.add_argument("--variants", default="")
    ap.add_argument("--mode", default="event", choices=["event", "dense"])
    args = ap.parse_args()
    if args.what == "summary":
        cmd_summary(args.out or RESULTS)
    elif args.what == "null":
        cmd_null(args.out)
    elif args.what == "bank":
        cmd_bank(args.out)
    elif args.what == "build369":
        cmd_build369(args.out)
    elif args.what == "d369":
        cmd_d369(args.out, args.pickle, seeds=args.seeds, learn_seeds=args.learn_seeds)
    elif args.what == "d371":
        cmd_d371(args.out)
    elif args.what == "scale":
        cmd_scale(args.out, [int(r) for r in args.R.split(",")], cues=args.cues, seeds=args.scale_seeds,
                  variants=tuple(args.variants.split(",")) if args.variants else
                  ("built", "a", "au", "nomf", "b", "ab", "abc"), mode=args.mode)
    elif args.what == "context":
        cmd_context(args.out, [int(r) for r in args.R.split(",")], trials=args.trials,
                    variants=tuple(args.variants.split(",")) if args.variants else ("built", "c", "ab", "abc"))


if __name__ == "__main__":
    main()

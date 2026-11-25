"""
Track 1 (v2.1): Physical-Time Complex 2x2 Directed STDP Trajectory Surfing
==========================================================================

Repairs and falsification follow-up to Opus 5.5's adversarial audit of v2.

Key changes from v2 (`directed_seq_v2`):
1. M1 / Sharpest Falsifier — UNFREEZE THE CLOCK (`bell_hold = False` EVERYWHERE):
   Fast complex traces `fast_vec[m]` and slow context bells `slow_bell[m]` evolve continuously
   in physical time across every gap, race, carving re-race, tune, recall, EP+, EP-, and
   free-roll window (zero trace freezing).
2. M2 — Fix latent gate fallback bug & instrument EVERY window:
   When `pm_active == False`, `g_roll = 0.0` ALWAYS (never `1.0`). Per-step `max_gate_seen`
   is tracked inside the Numba kernel across every single step of every window (including
   gaps and carving re-races), and carving branch triggers are counted explicitly.
3. M3 — Honest Pacemaker scope & leaky-gate sweep (`pm_gate_floor`):
   The 64-oscillator Pacemaker gates `g_roll(t)` (which scales `W_seq` push and fatigue
   dynamics during active windows). Protocol-level framing (phase reset at window onset,
   sensory decoupling, mouth reciprocity off, mouth_free_gain, plasticity enables) is
   documented explicitly as protocol-level, not pacemaker-derived. Adds `pm_gate_floor`
   for leaky-gate testing in Test 1.
4. M4 — True post-release boundedness & rail hits:
   Separates cue-clamped release snapshot (`init_clamped_*`) from post-release free-roll
   peaks (`post_release_peak_unit_amp`, `post_release_peak_reg_l2_norm`) tracked at EVERY
   single step inside the Numba kernel, plus exact `rail_hits` counts against `AMP_MAX`.
5. SF4, SF8, SF9 — Matched `pm_rng`, accurate mechanism naming, and per-hop `W_seq` push logging:
   - Explicit `pm_rng` threaded through every window so conditions share identical pacemaker
     noise draws as well as body noise draws.
   - Mechanism accurately named "fatigue-gated release / homeostatic exhaustion"
     (presynaptic dwell-release gate + mild local inhibitory-transmitter depression;
     NO postsynaptic refractoriness).
   - Exact per-bin integrated `W_seq` push `integral ||push_seq(j)|| dt` and presynaptic
     fatigue `a_m` recorded for hop attribution and effective-drive calculation (M5).
"""

from __future__ import annotations

import math
import os
import sys
from dataclasses import dataclass

# Enforce read-only imports (no __pycache__ or numba cache writes into source repos)
sys.dont_write_bytecode = True
os.environ.setdefault("PYTHONDONTWRITEBYTECODE", "1")
os.environ.setdefault(
    "NUMBA_CACHE_DIR",
    "/Users/parzival/workspace/foundation-scratch/directed_seq_v2_1/.numba_cache",
)
os.environ.setdefault("OMP_NUM_THREADS", "1")
os.environ.setdefault("OPENBLAS_NUM_THREADS", "1")
os.environ.setdefault("MKL_NUM_THREADS", "1")
os.environ.setdefault("NUMBA_NUM_THREADS", "1")

import numpy as np
from numba import njit

# Strictly read-only import of the real Resonant Organism primitives & Pacemaker
_ORGANISM_ROOT = "/Users/parzival/workspace/foundation-lean-integrate2/experiments"
if _ORGANISM_ROOT not in sys.path:
    sys.path.insert(0, _ORGANISM_ROOT)

from lm_core.organism import keys as org_keys
from lm_core.organism.body import (
    AMP_MAX,
    CLAMP,
    CUBIC_HIDDEN,
    DT,
    ENTRY_CAP,
    EXCITABILITY_HIDDEN,
    EXCITABILITY_IO,
    INIT_PH,
    QUINTIC_HIDDEN,
    TEMP,
    UNITS_PER_REGISTER,
    Body,
    enforce_coupling_rules_on,
    pair_correlations,
    random_start_state,
    read_mouth,
)
from lm_core.organism.pacemaker import (
    COUPLING as PM_COUPLING,
    MU as PM_MU,
    UNITS as PM_UNITS,
    Pacemaker,
)
from lm_core.organism.substrate import LATERAL_STRENGTH, LIT_THRESHOLD


@dataclass
class _PMTiming:
    """Minimal Timing struct compatible with `lm_core.organism.pacemaker.Pacemaker`."""
    gap: int
    race: int
    tune: int
    recall: int
    learn: int
    record: int
    record_every: int


@njit(cache=True, nogil=True)
def _seq_steps_v2_1(
    state,
    sensory_from_hidden,
    mouth_from_hidden,
    hidden_from_sensory,
    hidden_from_mouth,
    within_register,
    excitability,
    cubic,
    quintic,
    drive,
    lateral_rate,
    lit_threshold,
    frozen_field,
    field_is_frozen,
    dt,
    noise,
    noise_size,
    amp_max,
    feedforward_gain,
    feedforward_floor,
    key_row_norms,
    key_plasticity,
    key_length,
    key_weight,
    feedback_scale,
    use_sensory_from_hidden,
    use_mouth_from_hidden,
    use_hidden_from_mouth,
    use_hidden_from_sensory,
    # Complex unit-level fast trace (R, 2) and scalar slow bell (R,)
    fast_vec,
    slow_bell,
    fast_charge,
    fast_decay,
    slow_charge,
    slow_decay,
    bell_hold,
    # Fatigue-gated release / homeostatic exhaustion variable (R,)
    fatigue,
    fat_charge,
    fat_decay,
    fat_inh,
    fat_rel_thresh,
    # Directed sequential couplings (complex 2x2 blocks + scalar real ablation) & context
    W_seq_c,
    W_seq_r,
    W_ctx,
    use_complex_seq,
    seq_scale,
    ctx_gain,
    ctx_baseline,
    ctx_min,
    ctx_max,
    seq_plasticity,
    ctx_plasticity,
    fast_floor,
    slow_floor,
    decay_seq,
    decay_ctx,
    w_seq_max,
    w_ctx_max,
    # Real 64-oscillator Pacemaker state & physical order-parameter phase gate
    pm_zr,
    pm_zi,
    pm_phase,
    pm_omega,
    pm_mu,
    pm_coupling,
    pm_noise,
    pm_noise_size,
    pm_noisy,
    pm_active,
    pm_gate_mode,      # 0 = constant gate 1.0 when pm_active (broken phase-sep ablation), 1 = physical -Im(Z_pm) gate
    pm_gate_thresh,
    pm_gate_width,
    pm_gate_floor,     # leaky gate floor epsilon >= 0.0 (0.0 = exact deadband clip)
    # Recording
    record_every,
    records,
    power_records,
    mouth_records,
    gate_records,
    seq_push_records,
    fatigue_records,
    power_every,
):
    """Advance oscillator state, bells, fatigue-gated release, STDP, and 64-unit Pacemaker in place.

    IMPLEMENTATION INVARIANT (when pm_gate_floor == 0.0):
    Whenever `g_roll == 0.0` (which holds whenever `pm_active == False`, OR `pm_gate_mode == 1`
    with `-Im(mean(Z_pm)) <= pm_gate_thresh` and `pm_gate_floor == 0.0`) and
    `seq_plasticity == 0.0` and `ctx_plasticity == 0.0`, neither `W_seq_c`, `W_seq_r`,
    `W_ctx`, nor `fatigue` alters any oscillator push or coupling, so the step is bit-exact
    identical to `W_seq = 0`.
    """
    n_units = state.shape[0]
    n_sensory = sensory_from_hidden.shape[0]
    n_mouth = mouth_from_hidden.shape[0]
    first_hidden = n_sensory + n_mouth
    n_hidden = n_units - first_hidden
    n_registers = within_register.shape[0]
    per_reg = within_register.shape[1]
    pm_n = pm_zr.shape[0]

    push = np.empty(n_units, dtype=np.complex128)
    power_reg = np.empty(n_registers, dtype=np.float64)
    power_above = np.empty(n_registers, dtype=np.float64)
    inhibition = np.empty(n_hidden, dtype=np.float64)
    key_re = np.empty(n_hidden, dtype=np.float64)
    key_im = np.empty(n_hidden, dtype=np.float64)
    trace = np.empty(n_sensory, dtype=np.complex128)
    ctx_mod = np.empty(n_registers, dtype=np.float64)
    seq_push_acc = np.zeros(n_registers, dtype=np.float64)

    feedforward = feedforward_gain > 0.0
    need_key_sums = use_hidden_from_sensory or feedforward
    rail_safe = (amp_max * (1.0 - 1e-9)) ** 2
    n_steps = noise.shape[0]
    n_rec = 0
    n_pow = 0

    step_max_gate = 0.0
    step_max_hidden_unit_amp = 0.0
    step_max_all_unit_amp = 0.0
    step_max_reg_l2 = 0.0
    rail_hits_all = 0
    rail_hits_hidden = 0

    for t in range(n_steps):
        # 0a. Read live Pacemaker mean field Z_pm = mean_r + i * mean_i -> physical gate g_roll(t)
        # M2 FIX: When pm_active is False, g_roll is ALWAYS 0.0 (never 1.0).
        pm_mr = 0.0
        pm_mi = 0.0
        if pm_active:
            for j in range(pm_n):
                pm_mr += pm_zr[j]
                pm_mi += pm_zi[j]
            pm_mr /= pm_n
            pm_mi /= pm_n

            if pm_gate_mode == 1:
                raw_g = (-pm_mi - pm_gate_thresh) / pm_gate_width
                if raw_g <= 0.0:
                    g_roll = pm_gate_floor
                elif raw_g >= 1.0:
                    g_roll = 1.0
                else:
                    g_roll = pm_gate_floor + (1.0 - pm_gate_floor) * raw_g
            else:
                g_roll = 1.0 if seq_scale > 0.0 else 0.0
        else:
            g_roll = 0.0

        if g_roll > step_max_gate:
            step_max_gate = g_roll

        eff_seq_scale = seq_scale * g_roll

        # 0b. Precompute register powers
        total_above = 0.0
        for m in range(n_registers):
            p = 0.0
            base = first_hidden + m * per_reg
            for u in range(per_reg):
                z = state[base + u]
                p += z.real * z.real + z.imag * z.imag
            power_reg[m] = p
            pa = p - lit_threshold if p > lit_threshold else 0.0
            power_above[m] = pa
            total_above += pa

        # 0c. Local pre-before-post STDP on W_seq_c (complex 2x2), W_seq_r (scalar), and W_ctx
        if seq_plasticity > 0.0 or ctx_plasticity > 0.0:
            for j in range(n_registers):
                lit_j = power_above[j]
                if lit_j <= 0.0:
                    continue
                if seq_plasticity > 0.0:
                    eta_l = dt * seq_plasticity * lit_j
                    inv_nj = 1.0 / math.sqrt(power_reg[j] + 1e-18)
                    base_j = first_hidden + j * per_reg
                    wj0 = state[base_j] * inv_nj
                    wj1 = state[base_j + 1] * inv_nj
                    for i in range(n_registers):
                        if i == j:
                            W_seq_r[j, i] = 0.0
                            for u in range(per_reg):
                                for v in range(per_reg):
                                    W_seq_c[j, u, i, v] = 0j
                            continue
                        fi0 = fast_vec[i, 0]
                        fi1 = fast_vec[i, 1]
                        f_norm = math.sqrt(
                            fi0.real * fi0.real + fi0.imag * fi0.imag
                            + fi1.real * fi1.real + fi1.imag * fi1.imag
                        )
                        pre = f_norm - fast_floor
                        if pre < 0.0:
                            pre = 0.0

                        # Scalar real W_seq_r update (exact v1 rule for direct ablation)
                        wr = W_seq_r[j, i]
                        wr += eta_l * (pre * (w_seq_max - wr) - decay_seq * wr)
                        if wr < 0.0:
                            wr = 0.0
                        elif wr > w_seq_max:
                            wr = w_seq_max
                        W_seq_r[j, i] = wr

                        # Complex 2x2 block W_seq_c update: rank-1 target w_hat_j @ f_hat_i^H
                        if pre > 0.0 and f_norm > 1e-12:
                            inv_fi = 1.0 / f_norm
                            fh0 = fi0.conjugate() * inv_fi
                            fh1 = fi1.conjugate() * inv_fi

                            t00 = w_seq_max * wj0 * fh0
                            c00 = W_seq_c[j, 0, i, 0]
                            c00 += eta_l * (pre * (t00 - c00) - decay_seq * c00)

                            t01 = w_seq_max * wj0 * fh1
                            c01 = W_seq_c[j, 0, i, 1]
                            c01 += eta_l * (pre * (t01 - c01) - decay_seq * c01)

                            t10 = w_seq_max * wj1 * fh0
                            c10 = W_seq_c[j, 1, i, 0]
                            c10 += eta_l * (pre * (t10 - c10) - decay_seq * c10)

                            t11 = w_seq_max * wj1 * fh1
                            c11 = W_seq_c[j, 1, i, 1]
                            c11 += eta_l * (pre * (t11 - c11) - decay_seq * c11)

                            # Local block Frobenius homeostasis rail <= w_seq_max
                            bnorm2 = (
                                c00.real * c00.real + c00.imag * c00.imag
                                + c01.real * c01.real + c01.imag * c01.imag
                                + c10.real * c10.real + c10.imag * c10.imag
                                + c11.real * c11.real + c11.imag * c11.imag
                            )
                            if bnorm2 > w_seq_max * w_seq_max:
                                sc = w_seq_max / math.sqrt(bnorm2)
                                c00 *= sc
                                c01 *= sc
                                c10 *= sc
                                c11 *= sc
                            W_seq_c[j, 0, i, 0] = c00
                            W_seq_c[j, 0, i, 1] = c01
                            W_seq_c[j, 1, i, 0] = c10
                            W_seq_c[j, 1, i, 1] = c11
                        else:
                            fac = 1.0 - eta_l * decay_seq
                            if fac < 0.0:
                                fac = 0.0
                            W_seq_c[j, 0, i, 0] *= fac
                            W_seq_c[j, 0, i, 1] *= fac
                            W_seq_c[j, 1, i, 0] *= fac
                            W_seq_c[j, 1, i, 1] *= fac

                if ctx_plasticity > 0.0:
                    eta_c = dt * ctx_plasticity * lit_j
                    for i in range(n_registers):
                        if i == j:
                            W_ctx[j, i] = 0.0
                            continue
                        pre_s = slow_bell[i] - slow_floor
                        if pre_s < 0.0:
                            pre_s = 0.0
                        w_ji = W_ctx[j, i]
                        dw = eta_c * (pre_s * (w_ctx_max - w_ji) - decay_ctx * w_ji)
                        w_ji += dw
                        if w_ji < 0.0:
                            w_ji = 0.0
                        elif w_ji > w_ctx_max:
                            w_ji = w_ctx_max
                        W_ctx[j, i] = w_ji

        # 0d. Advance complex fast traces & scalar slow bells continuously in physical time
        # (bell_hold is False everywhere in v2.1)
        if not bell_hold:
            for m in range(n_registers):
                pa = power_above[m]
                if pa > 0.0:
                    inv_nm = 1.0 / math.sqrt(power_reg[m] + 1e-18)
                    base = first_hidden + m * per_reg
                    for u in range(per_reg):
                        wu_hat = state[base + u] * inv_nm
                        fv = fast_vec[m, u]
                        fv = fv + dt * (fast_charge * pa * (wu_hat - fv) - fast_decay * fv)
                        fast_vec[m, u] = fv
                    fn2 = (
                        fast_vec[m, 0].real ** 2 + fast_vec[m, 0].imag ** 2
                        + fast_vec[m, 1].real ** 2 + fast_vec[m, 1].imag ** 2
                    )
                    if fn2 > 1.0:
                        sc = 1.0 / math.sqrt(fn2)
                        fast_vec[m, 0] *= sc
                        fast_vec[m, 1] *= sc
                else:
                    dec = 1.0 - dt * fast_decay
                    if dec < 0.0:
                        dec = 0.0
                    fast_vec[m, 0] *= dec
                    fast_vec[m, 1] *= dec

                sb = slow_bell[m]
                sb = sb + dt * (slow_charge * pa * (1.0 - sb) - slow_decay * sb)
                if sb < 0.0:
                    sb = 0.0
                elif sb > 1.0:
                    sb = 1.0
                slow_bell[m] = sb

        # 0e. Local fatigue-gated release / homeostatic exhaustion update
        # Charges while register m is lit when g_roll > 0; recovers exponentially when quiet or g_roll == 0.
        # Note: No postsynaptic refractoriness; release phi_rel(a_m) rises with a_m.
        if g_roll > 0.0 and fat_charge > 0.0:
            for m in range(n_registers):
                pa = power_above[m]
                lit_ind = pa / (pa + 0.25) if pa > 0.0 else 0.0
                am = fatigue[m]
                am = am + dt * (fat_charge * lit_ind * (1.0 - am) - fat_decay * am)
                if am < 0.0:
                    am = 0.0
                elif am > 1.0:
                    am = 1.0
                fatigue[m] = am
        elif fat_decay > 0.0:
            dec_f = 1.0 - dt * fat_decay
            if dec_f < 0.0:
                dec_f = 0.0
            for m in range(n_registers):
                fatigue[m] *= dec_f

        # 1. Own Stuart-Landau drift + external drive
        for i in range(n_units):
            z = state[i]
            a2 = z.real * z.real + z.imag * z.imag
            push[i] = (excitability[i] + cubic[i] * a2 - quintic[i] * a2 * a2) * z + drive[i]

        # 2. Hermitian couplings: senses <-> hidden, mouth <-> hidden, within-register
        if use_sensory_from_hidden:
            for i in range(n_sensory):
                acc = 0j
                for k in range(n_hidden):
                    acc += sensory_from_hidden[i, k] * state[first_hidden + k]
                push[i] += acc

        if use_mouth_from_hidden:
            for i in range(n_mouth):
                acc = 0j
                for k in range(n_hidden):
                    acc += mouth_from_hidden[i, k] * state[first_hidden + k]
                push[n_sensory + i] += acc

        if need_key_sums:
            for k in range(n_hidden):
                acc = 0j
                for j in range(n_sensory):
                    acc += hidden_from_sensory[k, j] * state[j]
                key_re[k] = acc.real
                key_im[k] = acc.imag
                if use_hidden_from_sensory:
                    push[first_hidden + k] += acc

        if use_hidden_from_mouth:
            for k in range(n_hidden):
                acc = 0j
                for j in range(n_mouth):
                    acc += hidden_from_mouth[k, j] * state[n_sensory + j]
                push[first_hidden + k] += acc

        for m in range(n_registers):
            base = first_hidden + m * per_reg
            for a in range(per_reg):
                acc = 0j
                for b in range(per_reg):
                    acc += within_register[m, a, b] * state[base + b]
                push[base + a] += acc

        # 2b. Pacemaker-gated directed sequential coupling (STRICTLY ZERO when eff_seq_scale == 0.0)
        if eff_seq_scale > 0.0:
            for j in range(n_registers):
                if ctx_gain > 0.0:
                    cscore = 0.0
                    for k in range(n_registers):
                        if k != j:
                            cscore += W_ctx[j, k] * slow_bell[k]
                    mval = 1.0 + ctx_gain * (cscore - ctx_baseline)
                    if mval < ctx_min:
                        mval = ctx_min
                    elif mval > ctx_max:
                        mval = ctx_max
                    ctx_mod[j] = mval
                else:
                    ctx_mod[j] = 1.0

            for j in range(n_registers):
                scale_j = eff_seq_scale * ctx_mod[j]
                if scale_j <= 0.0:
                    continue
                base_j = first_hidden + j * per_reg
                sp_norm2 = 0.0
                if use_complex_seq:
                    for u in range(per_reg):
                        acc = 0j
                        for i in range(n_registers):
                            if i == j:
                                continue
                            # Local presynaptic dwell-release gate: register i must accumulate
                            # exhaustion a_i > fat_rel_thresh before transmitting to successor j.
                            if fat_rel_thresh > 0.0:
                                rel_i = (fatigue[i] - fat_rel_thresh) / (1.0 - fat_rel_thresh)
                                if rel_i <= 0.0:
                                    continue
                                if rel_i > 1.0:
                                    rel_i = 1.0
                            else:
                                rel_i = 1.0
                            base_i = first_hidden + i * per_reg
                            for v in range(per_reg):
                                w_juv = W_seq_c[j, u, i, v]
                                if w_juv.real != 0.0 or w_juv.imag != 0.0:
                                    acc += (rel_i * w_juv) * state[base_i + v]
                        dp = scale_j * acc
                        push[base_j + u] += dp
                        sp_norm2 += dp.real * dp.real + dp.imag * dp.imag
                else:
                    for u in range(per_reg):
                        acc = 0j
                        for i in range(n_registers):
                            if i == j:
                                continue
                            if fat_rel_thresh > 0.0:
                                rel_i = (fatigue[i] - fat_rel_thresh) / (1.0 - fat_rel_thresh)
                                if rel_i <= 0.0:
                                    continue
                                if rel_i > 1.0:
                                    rel_i = 1.0
                            else:
                                rel_i = 1.0
                            wij = W_seq_r[j, i]
                            if wij != 0.0:
                                acc += (rel_i * wij) * state[first_hidden + i * per_reg + u]
                        dp = scale_j * acc
                        push[base_j + u] += dp
                        sp_norm2 += dp.real * dp.real + dp.imag * dp.imag
                seq_push_acc[j] += math.sqrt(sp_norm2) * dt

        # 3. Inhibition (frozen field during EP, else live lit-only lateral + feedforward)
        # During g_roll > 0, register m's outgoing lateral inhibition depresses locally
        # by (1 - fat_inh * g_roll * fatigue[m]).
        if field_is_frozen:
            for k in range(n_hidden):
                inhibition[k] = frozen_field[k]
        elif g_roll > 0.0 and fat_inh > 0.0:
            fi_scale = fat_inh * g_roll
            eff_total = 0.0
            for m in range(n_registers):
                eff_total += power_above[m] * (1.0 - fi_scale * fatigue[m])
            for m in range(n_registers):
                own_eff = power_above[m] * (1.0 - fi_scale * fatigue[m])
                inh_m = lateral_rate * (eff_total - own_eff)
                if inh_m < 0.0:
                    inh_m = 0.0
                base = m * per_reg
                for u in range(per_reg):
                    inhibition[base + u] = inh_m
        else:
            for m in range(n_registers):
                inh_m = lateral_rate * (total_above - power_above[m])
                base = m * per_reg
                for u in range(per_reg):
                    inhibition[base + u] = inh_m

        if feedforward:
            s_norm = 0.0
            for j in range(n_sensory):
                z = state[j]
                s_norm += z.real * z.real + z.imag * z.imag
            s_norm = math.sqrt(s_norm)
            total_match = 0.0
            for m in range(n_registers):
                match = 0.0
                for u in range(per_reg):
                    k = m * per_reg + u
                    cur = math.sqrt(key_re[k] * key_re[k] + key_im[k] * key_im[k])
                    match += cur / (key_row_norms[k] * s_norm + 1e-12)
                match = match / per_reg - feedforward_floor
                if match > 0.0:
                    total_match += match
            ff_inh = feedforward_gain * total_match
            for k in range(n_hidden):
                inhibition[k] += ff_inh

        # 4. State step (exact exponential shrinking for hidden inhibition)
        for i in range(first_hidden):
            state[i] = state[i] + dt * push[i]
        for m in range(n_registers):
            base = first_hidden + m * per_reg
            shrink = math.exp(-dt * inhibition[m * per_reg])
            for u in range(per_reg):
                state[base + u] = (state[base + u] + dt * push[base + u]) * shrink

        # 5. Thermal noise + safety rail (with exact per-step peak & rail-hit instrumentation)
        for i in range(n_units):
            z = state[i] + noise_size * (noise[t, 0, i] + 1j * noise[t, 1, i])
            a2 = z.real * z.real + z.imag * z.imag
            if not (a2 <= rail_safe):
                a = abs(z)
                if a > amp_max:
                    rail_hits_all += 1
                    if i >= first_hidden:
                        rail_hits_hidden += 1
                    z = z * (amp_max / max(a, 1e-300))
                    a = amp_max
            else:
                a = math.sqrt(a2)
            state[i] = z
            if a > step_max_all_unit_amp:
                step_max_all_unit_amp = a
            if i >= first_hidden and a > step_max_hidden_unit_amp:
                step_max_hidden_unit_amp = a

        for m in range(n_registers):
            p = 0.0
            base = first_hidden + m * per_reg
            for u in range(per_reg):
                z = state[base + u]
                p += z.real * z.real + z.imag * z.imag
            rl2 = math.sqrt(p)
            if rl2 > step_max_reg_l2:
                step_max_reg_l2 = rl2

        # 6. Physical Hebbian key trace (when key_plasticity > 0)
        if key_plasticity > 0.0:
            for m in range(n_registers):
                p = 0.0
                base = first_hidden + m * per_reg
                for u in range(per_reg):
                    z = state[base + u]
                    p += z.real * z.real + z.imag * z.imag
                if p <= lit_threshold:
                    continue
                for u in range(per_reg):
                    k = m * per_reg + u
                    zk = state[first_hidden + k]
                    row_n2 = 0.0
                    for j in range(n_sensory):
                        c = hidden_from_sensory[k, j]
                        row_n2 += c.real * c.real + c.imag * c.imag
                    to_trace = key_weight[k] / max(math.sqrt(row_n2), 1e-300)
                    size2 = 0.0
                    for j in range(n_sensory):
                        v = hidden_from_sensory[k, j] * to_trace + dt * key_plasticity * zk * state[j].conjugate()
                        trace[j] = v
                        size2 += v.real * v.real + v.imag * v.imag
                    size = math.sqrt(size2)
                    key_weight[k] = size
                    to_key = key_length / max(size, 1e-300)
                    for j in range(n_sensory):
                        c = trace[j] * to_key
                        hidden_from_sensory[k, j] = c
                        sensory_from_hidden[j, k] = c.conjugate() * feedback_scale
                    key_row_norms[k] = key_length

        # 7. Step the real 64-oscillator Pacemaker cluster (exact pacemaker.py Euler-Maruyama)
        if pm_active:
            new_r = 0.0
            new_i = 0.0
            for j in range(pm_n):
                a = pm_zr[j]
                b = pm_zi[j]
                growth = pm_mu - (a * a + b * b)
                da = growth * a - pm_omega * b + pm_coupling * (pm_mr - a)
                db = growth * b + pm_omega * a + pm_coupling * (pm_mi - b)
                a += dt * da
                b += dt * db
                if pm_noisy:
                    a += pm_noise_size * pm_noise[t, 0, j]
                    b += pm_noise_size * pm_noise[t, 1, j]
                pm_zr[j] = a
                pm_zi[j] = b
                new_r += a
                new_i += b
            new_r /= pm_n
            new_i /= pm_n
            pm_phase[0] += math.atan2(
                new_i * pm_mr - new_r * pm_mi,
                new_r * pm_mr + new_i * pm_mi,
            )

        # 8. Recording
        if record_every > 0 and (t + 1) % record_every == 0:
            records[n_rec, :] = state[:]
            n_rec += 1
        if power_every > 0 and (t + 1) % power_every == 0:
            for m in range(n_registers):
                p = 0.0
                base = first_hidden + m * per_reg
                for u in range(per_reg):
                    z = state[base + u]
                    p += z.real * z.real + z.imag * z.imag
                power_records[n_pow, m] = p
                seq_push_records[n_pow, m] = seq_push_acc[m]
                seq_push_acc[m] = 0.0
                fatigue_records[n_pow, m] = fatigue[m]
            for l in range(n_mouth):
                mouth_records[n_pow, l] = state[n_sensory + l]
            gate_records[n_pow, 0] = g_roll
            gate_records[n_pow, 1] = math.sqrt(pm_mr * pm_mr + pm_mi * pm_mi) if pm_active else 0.0
            gate_records[n_pow, 2] = pm_phase[0]
            n_pow += 1

    return (
        n_rec,
        n_pow,
        step_max_gate,
        step_max_hidden_unit_amp,
        step_max_all_unit_amp,
        step_max_reg_l2,
        rail_hits_all,
        rail_hits_hidden,
    )


@dataclass
class SeqConfigV21:
    """Parameters for Track 1 v2.1 (physical-time traces with bell_hold=False everywhere)."""
    width: int = 16
    registers: int = 16
    # Physical selection & carving
    feedforward_gain: float = 0.6
    feedforward_floor: float = 0.2
    clear_depth: float = 8.0
    accept_bar: float = 0.50
    key_plasticity: float = 2.0
    # Timing (in DT = 0.01 steps)
    gap_steps: int = 60
    race_steps: int = 250
    tune_steps: int = 150
    recall_steps: int = 250
    ep_steps: int = 400
    record_tail: int = 160
    record_every: int = 4
    iti_tu: float = 55.0           # quiet inter-episode interval (tu); decays slow_bell below slow_floor
    # EP parameters
    ep_nudge: float = 4.0
    ep_lr: float = 0.90
    # Physical-time complex fast trace & scalar slow bell (bell_hold = False EVERYWHERE!)
    bell_hold: bool = False        # NEVER freeze bells during race, recall, EP, or gap
    fast_charge: float = 3.0
    fast_decay: float = 0.13       # inside Opus's derived physical-time band (0.070, 0.147) /tu
    slow_charge: float = 1.5
    slow_decay: float = 0.075      # strictly < Opus's 0.097 /tu bound
    # Local pre-before-post STDP
    seq_plasticity: float = 0.35
    ctx_plasticity: float = 0.45
    fast_floor: float = 0.12
    slow_floor: float = 0.05
    decay_seq: float = 0.08
    decay_ctx: float = 0.08
    w_seq_max: float = 1.0
    w_ctx_max: float = 1.0
    # Local fatigue-gated release / homeostatic exhaustion (a_m in [0, 1]; no postsynaptic refractoriness)
    fat_charge: float = 1.50
    fat_decay: float = 0.55
    fat_inh: float = 0.0           # pure presynaptic dwell-release gate; lateral inhibition untouched
    fat_rel_thresh: float = 0.42   # local presynaptic dwell-release threshold
    # Autonomous free-roll broadcasts
    seq_scale: float = 26.0
    mouth_free_gain: float = 2.4
    ctx_gain: float = 0.90
    ctx_baseline: float = 0.90
    ctx_min: float = 0.45
    ctx_max: float = 1.45
    # Real 64-oscillator Pacemaker phase-gating
    pm_units: int = PM_UNITS       # 64 oscillators
    pm_noise: bool = True
    pm_half_cycle_steps: int = 2000  # full cycle = 4000 steps (20 tu encode/EP + 20 tu free-roll)
    pm_gate_thresh: float = 0.16   # ~9.2 deg deadband past pi
    pm_gate_width: float = 0.14    # smooth ramp to 1.0 over ~8 deg
    pm_gate_floor: float = 0.0     # leaky gate floor epsilon (0.0 = exact clip)


class SeqOrganismV21:
    """Resonant Organism v2.1: physical-time complex 2x2 W_seq, fatigue-gated release, and 64-unit Pacemaker."""

    def __init__(self, action_codes: np.ndarray, seed: int = 101, cfg: SeqConfigV21 | None = None):
        self.cfg = cfg or SeqConfigV21()
        self.seed = seed
        self.action_codes = np.asarray(action_codes, dtype=np.float64)
        assert self.action_codes.shape[1] == self.cfg.width

        self.body = Body.grow(
            width=self.cfg.width,
            registers=self.cfg.registers,
            structure_seed=seed,
            noise_seed=seed + 10000,
        )
        n_hidden = UNITS_PER_REGISTER * self.cfg.registers
        self.body.key_weight = np.full(n_hidden, self.key_length, dtype=np.float64)

        init_rng = np.random.default_rng(seed + 20000)
        self.state = random_start_state(init_rng, 1, self.body.n_units)[0].astype(np.complex128)

        self.in_use = np.zeros(self.cfg.registers, dtype=bool)
        self.presentations = np.zeros(self.cfg.registers, dtype=np.int64)

        # Complex unit-level fast trace (R, 2) and scalar slow bell (R,)
        self.fast_vec = np.zeros((self.cfg.registers, UNITS_PER_REGISTER), dtype=np.complex128)
        self.slow_bell = np.zeros(self.cfg.registers, dtype=np.float64)
        # Local fatigue-gated release variable per register (R,)
        self.fatigue = np.zeros(self.cfg.registers, dtype=np.float64)

        # Directed sequential couplings: complex 2x2 blocks + scalar real mirror
        self.W_seq_c = np.zeros(
            (self.cfg.registers, UNITS_PER_REGISTER, self.cfg.registers, UNITS_PER_REGISTER),
            dtype=np.complex128,
        )
        self.W_seq_r = np.zeros((self.cfg.registers, self.cfg.registers), dtype=np.float64)
        self.W_ctx = np.zeros((self.cfg.registers, self.cfg.registers), dtype=np.float64)

        # Instrumentation counters (M2 audit compliance)
        self.carving_stats = {
            "carved_new_count": 0,
            "rerace_match_retry_count": 0,
            "rerace_unused_search_count": 0,
            "max_gate_during_carving_rerace": 0.0,
            "max_gate_across_all_present_cue_windows": 0.0,
        }

        # Real 64-oscillator Pacemaker from foundation-lean-integrate2
        half = self.cfg.pm_half_cycle_steps
        learn_pad = max(
            100,
            (2 * half - (self.cfg.gap_steps + self.cfg.race_steps + self.cfg.tune_steps + self.cfg.recall_steps)) // 2,
        )
        pm_timing = _PMTiming(
            gap=self.cfg.gap_steps,
            race=self.cfg.race_steps,
            tune=self.cfg.tune_steps,
            recall=self.cfg.recall_steps,
            learn=learn_pad,
            record=self.cfg.record_tail,
            record_every=self.cfg.record_every,
        )
        self.pacemaker = Pacemaker(
            pm_timing,
            seed=seed,
            tag=0,
            units=self.cfg.pm_units,
            noise=self.cfg.pm_noise,
        )
        self._pm_phase_arr = np.array([self.pacemaker.phase], dtype=np.float64)

    @property
    def key_length(self) -> float:
        return math.sqrt(self.cfg.width) * INIT_PH

    def set_pacemaker_phase(self, angle_rad: float):
        """Place the 64-oscillator pacemaker cluster coherently at `angle_rad` (preserving radius r0)."""
        turn = 2.0 * math.pi / self.pacemaker.cycle_steps
        r0 = math.sqrt(PM_MU + (1.0 - math.cos(turn)) / DT)
        self.pacemaker.zr[:] = r0 * math.cos(angle_rad)
        self.pacemaker.zi[:] = r0 * math.sin(angle_rad)
        self.pacemaker.phase = float(angle_rad)
        self._pm_phase_arr[0] = float(angle_rad)

    def pacemaker_mean_field(self) -> complex:
        return complex(float(np.mean(self.pacemaker.zr)), float(np.mean(self.pacemaker.zi)))

    def pacemaker_gate_value(self, pm_gate_floor: float | None = None) -> float:
        floor = self.cfg.pm_gate_floor if pm_gate_floor is None else pm_gate_floor
        z = self.pacemaker_mean_field()
        raw = (-z.imag - self.cfg.pm_gate_thresh) / self.cfg.pm_gate_width
        if raw <= 0.0:
            return float(floor)
        if raw >= 1.0:
            return 1.0
        return float(floor + (1.0 - floor) * raw)

    def clone(self) -> "SeqOrganismV21":
        """Deep copy preserving exact state, couplings, bells, fatigue, pacemaker, stats, and RNG bit-states."""
        other = SeqOrganismV21.__new__(SeqOrganismV21)
        other.cfg = self.cfg
        other.seed = self.seed
        other.action_codes = self.action_codes.copy()
        rng_copy = np.random.default_rng()
        rng_copy.bit_generator.state = self.body.rng.bit_generator.state
        other.body = Body(
            width=self.body.width,
            registers=self.body.registers,
            C=self.body.C.copy(),
            allowed_bonds=self.body.allowed_bonds.copy(),
            rng=rng_copy,
            key_weight=self.body.key_weight.copy(),
        )
        other.state = self.state.copy()
        other.in_use = self.in_use.copy()
        other.presentations = self.presentations.copy()
        other.fast_vec = self.fast_vec.copy()
        other.slow_bell = self.slow_bell.copy()
        other.fatigue = self.fatigue.copy()
        other.W_seq_c = self.W_seq_c.copy()
        other.W_seq_r = self.W_seq_r.copy()
        other.W_ctx = self.W_ctx.copy()
        other.carving_stats = dict(self.carving_stats)

        pm = Pacemaker.__new__(Pacemaker)
        pm.__dict__.update(self.pacemaker.__dict__)
        pm.zr = self.pacemaker.zr.copy()
        pm.zi = self.pacemaker.zi.copy()
        pm._rows = self.pacemaker._rows.copy()
        pm_rng_copy = np.random.default_rng()
        pm_rng_copy.bit_generator.state = self.pacemaker._rng.bit_generator.state
        pm._rng = pm_rng_copy
        pm.held = dict(self.pacemaker.held)
        pm._lengths = {k: list(v) for k, v in self.pacemaker._lengths.items()}
        other.pacemaker = pm
        other._pm_phase_arr = self._pm_phase_arr.copy()
        return other

    def register_powers(self) -> np.ndarray:
        h = self.state[self.body.first_hidden:]
        return (h.real ** 2 + h.imag ** 2).reshape(self.cfg.registers, UNITS_PER_REGISTER).sum(axis=1)

    def lateral_inhibition(self) -> np.ndarray:
        power = self.register_powers()
        pa = np.maximum(power - LIT_THRESHOLD, 0.0)
        inh_reg = 2.0 * LATERAL_STRENGTH * (pa.sum() - pa)
        return np.repeat(inh_reg, UNITS_PER_REGISTER)

    def feedforward_inhibition(self) -> np.ndarray:
        w = self.cfg.width
        s = self.state[:w]
        keys = self.body.C[self.body.first_hidden:, :w]
        norms = np.linalg.norm(keys, axis=1)
        s_norm = np.linalg.norm(s)
        match = (np.abs(keys @ s) / (norms * s_norm + 1e-12)).reshape(
            self.cfg.registers, UNITS_PER_REGISTER
        ).mean(axis=1)
        total = np.maximum(match - self.cfg.feedforward_floor, 0.0).sum()
        return np.full(UNITS_PER_REGISTER * self.cfg.registers, self.cfg.feedforward_gain * total)

    def run_window(
        self,
        steps: int,
        *,
        cue: np.ndarray | None = None,
        cue_mask: np.ndarray | None = None,
        target: np.ndarray | None = None,
        nudge: float = 0.0,
        excitability_offset: np.ndarray | None = None,
        sensory_hidden_scale: float = 1.0,
        sensory_feedback_scale: float = 1.0,
        mouth_from_hidden_scale: float = 1.0,
        hidden_from_mouth_scale: float = 1.0,
        feedforward_gain: float = 0.0,
        frozen_inhibition: np.ndarray | None = None,
        key_plasticity: float = 0.0,
        seq_scale: float = 0.0,
        ctx_gain: float = 0.0,
        seq_plasticity: float = 0.0,
        ctx_plasticity: float = 0.0,
        bell_hold: bool | None = None,
        use_complex_seq: bool = True,
        W_seq_c_override: np.ndarray | None = None,
        W_seq_r_override: np.ndarray | None = None,
        W_ctx_override: np.ndarray | None = None,
        fat_charge: float | None = None,
        fat_decay: float | None = None,
        fat_inh: float | None = None,
        fat_rel_thresh: float | None = None,
        pm_active: bool = True,
        pm_gate_mode: int = 1,
        pm_gate_floor: float | None = None,
        record_every: int = 0,
        power_every: int = 0,
        rng: np.random.Generator | None = None,
        pm_rng: np.random.Generator | None = None,
    ) -> dict:
        """Run one continuous physical window with live 64-oscillator Pacemaker and full per-step metrics."""
        body = self.body
        cfg = self.cfg
        rng = body.rng if rng is None else rng
        pm_rng = self.pacemaker._rng if pm_rng is None else pm_rng
        use_bell_hold = cfg.bell_hold if bell_hold is None else bell_hold
        gate_floor = cfg.pm_gate_floor if pm_gate_floor is None else pm_gate_floor

        n_s = body.width
        n_m = body.width
        fh = body.first_hidden
        n_u = body.n_units
        n_h = n_u - fh
        R = body.registers

        C = body.C
        use_h_from_s = sensory_hidden_scale != 0.0
        use_s_from_h = use_h_from_s and sensory_feedback_scale != 0.0
        use_m_from_h = mouth_from_hidden_scale != 0.0
        use_h_from_m = hidden_from_mouth_scale != 0.0

        if use_h_from_s or feedforward_gain > 0.0:
            h_from_s = np.ascontiguousarray(C[fh:, :n_s] * sensory_hidden_scale, dtype=np.complex128)
        else:
            h_from_s = np.zeros((n_h, n_s), dtype=np.complex128)

        if use_s_from_h:
            s_from_h = np.ascontiguousarray(
                C[:n_s, fh:] * (sensory_hidden_scale * sensory_feedback_scale), dtype=np.complex128
            )
        else:
            s_from_h = np.zeros((n_s, n_h), dtype=np.complex128)

        if use_m_from_h:
            m_from_h = np.ascontiguousarray(C[n_s:fh, fh:] * mouth_from_hidden_scale, dtype=np.complex128)
        else:
            m_from_h = np.zeros((n_m, n_h), dtype=np.complex128)

        if use_h_from_m:
            h_from_m = np.ascontiguousarray(C[fh:, n_s:fh] * hidden_from_mouth_scale, dtype=np.complex128)
        else:
            h_from_m = np.zeros((n_h, n_m), dtype=np.complex128)

        within = np.zeros((R, UNITS_PER_REGISTER, UNITS_PER_REGISTER), dtype=np.complex128)
        for m in range(R):
            b = fh + m * UNITS_PER_REGISTER
            within[m] = C[b : b + UNITS_PER_REGISTER, b : b + UNITS_PER_REGISTER]

        exc, cubic, quintic = body.drift_coefficients()
        if excitability_offset is not None:
            exc = exc + excitability_offset
        exc = np.ascontiguousarray(exc, dtype=np.float64)
        cubic = np.ascontiguousarray(cubic, dtype=np.float64)
        quintic = np.ascontiguousarray(quintic, dtype=np.float64)

        drive = np.zeros(n_u, dtype=np.complex128)
        if cue is not None:
            mask = np.ones(n_s, dtype=bool) if cue_mask is None else np.asarray(cue_mask, dtype=bool)
            drive[:n_s] = CLAMP * np.where(mask, np.exp(1j * cue), 0.0)
        if target is not None and nudge != 0.0:
            drive[n_s:fh] = (nudge / float(n_m)) * np.exp(1j * target)

        field_is_frozen = frozen_inhibition is not None
        frozen_field = (
            np.ascontiguousarray(frozen_inhibition, dtype=np.float64)
            if field_is_frozen
            else np.zeros(n_h, dtype=np.float64)
        )
        key_row_norms = (
            np.ascontiguousarray(np.linalg.norm(h_from_s, axis=1), dtype=np.float64)
            if (feedforward_gain > 0.0 or key_plasticity > 0.0)
            else np.ones(n_h, dtype=np.float64)
        )

        noise = rng.standard_normal((steps, 2, n_u))
        noise_size = math.sqrt(2.0 * TEMP * DT)

        if pm_active and self.pacemaker.noise:
            pm_noise = pm_rng.standard_normal((steps, 2, self.pacemaker.units))
        else:
            pm_noise = np.zeros((steps, 2, self.pacemaker.units), dtype=np.float64)

        n_rec = steps // record_every if record_every > 0 else 0
        records = np.empty((max(n_rec, 1), n_u), dtype=np.complex128)
        n_pow = steps // power_every if power_every > 0 else 0
        power_records = np.empty((max(n_pow, 1), R), dtype=np.float64)
        mouth_records = np.empty((max(n_pow, 1), n_m), dtype=np.complex128)
        gate_records = np.empty((max(n_pow, 1), 3), dtype=np.float64)
        seq_push_records = np.empty((max(n_pow, 1), R), dtype=np.float64)
        fatigue_records = np.empty((max(n_pow, 1), R), dtype=np.float64)

        W_seq_c_arr = (
            self.W_seq_c if W_seq_c_override is None
            else np.ascontiguousarray(W_seq_c_override, dtype=np.complex128)
        )
        W_seq_r_arr = (
            self.W_seq_r if W_seq_r_override is None
            else np.ascontiguousarray(W_seq_r_override, dtype=np.float64)
        )
        W_ctx_arr = (
            self.W_ctx if W_ctx_override is None
            else np.ascontiguousarray(W_ctx_override, dtype=np.float64)
        )

        self._pm_phase_arr[0] = self.pacemaker.phase

        (
            got_rec,
            got_pow,
            step_max_gate,
            step_max_hidden_unit_amp,
            step_max_all_unit_amp,
            step_max_reg_l2,
            rail_hits_all,
            rail_hits_hidden,
        ) = _seq_steps_v2_1(
            self.state,
            s_from_h,
            m_from_h,
            h_from_s,
            h_from_m,
            within,
            exc,
            cubic,
            quintic,
            drive,
            2.0 * LATERAL_STRENGTH,
            LIT_THRESHOLD,
            frozen_field,
            field_is_frozen,
            DT,
            noise,
            noise_size,
            AMP_MAX,
            float(feedforward_gain),
            float(cfg.feedforward_floor),
            key_row_norms,
            float(key_plasticity),
            float(self.key_length),
            body.key_weight,
            float(sensory_feedback_scale),
            use_s_from_h,
            use_m_from_h,
            use_h_from_m,
            use_h_from_s,
            self.fast_vec,
            self.slow_bell,
            float(cfg.fast_charge),
            float(cfg.fast_decay),
            float(cfg.slow_charge),
            float(cfg.slow_decay),
            bool(use_bell_hold),
            self.fatigue,
            float(cfg.fat_charge if fat_charge is None else fat_charge),
            float(cfg.fat_decay if fat_decay is None else fat_decay),
            float(cfg.fat_inh if fat_inh is None else fat_inh),
            float(cfg.fat_rel_thresh if fat_rel_thresh is None else fat_rel_thresh),
            W_seq_c_arr,
            W_seq_r_arr,
            W_ctx_arr,
            bool(use_complex_seq),
            float(seq_scale),
            float(ctx_gain),
            float(cfg.ctx_baseline),
            float(cfg.ctx_min),
            float(cfg.ctx_max),
            float(seq_plasticity),
            float(ctx_plasticity),
            float(cfg.fast_floor),
            float(cfg.slow_floor),
            float(cfg.decay_seq),
            float(cfg.decay_ctx),
            float(cfg.w_seq_max),
            float(cfg.w_ctx_max),
            self.pacemaker.zr,
            self.pacemaker.zi,
            self._pm_phase_arr,
            float(self.pacemaker.omega),
            float(PM_MU),
            float(PM_COUPLING),
            pm_noise,
            float(self.pacemaker._noise_size),
            bool(self.pacemaker.noise),
            bool(pm_active),
            int(pm_gate_mode),
            float(cfg.pm_gate_thresh),
            float(cfg.pm_gate_width),
            float(gate_floor),
            int(record_every),
            records,
            power_records,
            mouth_records,
            gate_records,
            seq_push_records,
            fatigue_records,
            int(power_every),
        )

        self.pacemaker.phase = float(self._pm_phase_arr[0])

        if key_plasticity > 0.0 and use_h_from_s:
            C[fh:, :n_s] = h_from_s
            C[:n_s, fh:] = np.conj(h_from_s).T

        return {
            "records": records[:got_rec] if record_every > 0 else np.empty((0, n_u), dtype=np.complex128),
            "power": power_records[:got_pow] if power_every > 0 else np.empty((0, R), dtype=np.float64),
            "mouth": mouth_records[:got_pow] if power_every > 0 else np.empty((0, n_m), dtype=np.complex128),
            "gate": gate_records[:got_pow] if power_every > 0 else np.empty((0, 3), dtype=np.float64),
            "seq_push": seq_push_records[:got_pow] if power_every > 0 else np.empty((0, R), dtype=np.float64),
            "fatigue": fatigue_records[:got_pow] if power_every > 0 else np.empty((0, R), dtype=np.float64),
            "max_gate": float(step_max_gate),
            "max_hidden_unit_amp": float(step_max_hidden_unit_amp),
            "max_all_unit_amp": float(step_max_all_unit_amp),
            "max_reg_l2_norm": float(step_max_reg_l2),
            "rail_hits_all": int(rail_hits_all),
            "rail_hits_hidden": int(rail_hits_hidden),
        }

    def run_gap(
        self,
        steps: int | None = None,
        rng: np.random.Generator | None = None,
        pm_rng: np.random.Generator | None = None,
        pm_active: bool = True,
        pm_gate_mode: int = 1,
        pm_gate_floor: float | None = None,
    ) -> float:
        """Decoupled quiet gap: clears lit registers while bells decay continuously in physical time."""
        steps = self.cfg.gap_steps if steps is None else steps
        offset = np.zeros(self.body.n_units, dtype=np.float64)
        offset[: self.body.width] = -self.cfg.clear_depth
        offset[self.body.first_hidden :] = -self.cfg.clear_depth
        w = self.run_window(
            steps,
            excitability_offset=offset,
            sensory_hidden_scale=0.0,
            sensory_feedback_scale=0.0,
            mouth_from_hidden_scale=0.0,
            hidden_from_mouth_scale=0.0,
            feedforward_gain=0.0,
            seq_scale=0.0,
            bell_hold=self.cfg.bell_hold,
            pm_active=pm_active,
            pm_gate_mode=pm_gate_mode,
            pm_gate_floor=pm_gate_floor,
            rng=rng,
            pm_rng=pm_rng,
        )
        return w["max_gate"]

    def clear_bells_and_fatigue(self):
        self.fast_vec[:] = 0j
        self.slow_bell[:] = 0.0
        self.fatigue[:] = 0.0

    def run_iti(
        self,
        iti_tu: float | None = None,
        rng: np.random.Generator | None = None,
        pm_rng: np.random.Generator | None = None,
    ):
        """Physical inter-episode quiet interval (gap until quiet, then exact exponential decay)."""
        iti_tu = self.cfg.iti_tu if iti_tu is None else iti_tu
        self.set_pacemaker_phase(0.05)
        self.run_gap(steps=max(self.cfg.gap_steps, 80), rng=rng, pm_rng=pm_rng, pm_active=False)
        self.fast_vec *= math.exp(-self.cfg.fast_decay * iti_tu)
        self.slow_bell *= math.exp(-self.cfg.slow_decay * iti_tu)
        self.fatigue *= math.exp(-self.cfg.fat_decay * iti_tu)

    def present_cue(
        self,
        cue: np.ndarray,
        cue_mask: np.ndarray | None = None,
        *,
        learn_keys: bool = True,
        learn_seq: bool = True,
        learn_ctx: bool = True,
        target_action: int | None = None,
        run_ep: bool = False,
        seq_scale_broadcast: float | None = None,
        pm_gate_mode: int = 1,
        pm_gate_floor: float | None = None,
        rng: np.random.Generator | None = None,
        pm_rng: np.random.Generator | None = None,
    ) -> dict:
        """Present one sensory cue during the encode/EP protocol cycle.

        M1/M2/M3 notes:
        - `bell_hold` is `cfg.bell_hold` (False everywhere in v2.1): fast & slow traces evolve
          continuously in physical time across gap, race, carving re-race, tune, recall, and EP.
        - `max_gate_seen` is tracked at EVERY single step of EVERY window (gap, race, carving
          re-race, tune, recall, EP+, EP-). When `pm_active=False`, `g_roll = 0.0` ALWAYS.
        - Protocol-level framing (explicitly disclosed, M3): `set_pacemaker_phase(0.05)` aligns
          the cluster at presentation onset, and plasticity/coupling modes are per-window arguments.
        """
        cfg = self.cfg
        mask = np.ones(cfg.width, dtype=bool) if cue_mask is None else np.asarray(cue_mask, dtype=bool)
        s_scale = cfg.seq_scale if seq_scale_broadcast is None else seq_scale_broadcast

        self.set_pacemaker_phase(0.05)
        max_gate_seen = 0.0
        carving_rerace_here = 0

        # 1. Decoupled gap
        g_gap = self.run_gap(
            rng=rng, pm_rng=pm_rng, pm_active=True, pm_gate_mode=pm_gate_mode, pm_gate_floor=pm_gate_floor
        )
        max_gate_seen = max(max_gate_seen, g_gap)

        # 2. Physical race (bell_hold=cfg.bell_hold -> False in v2.1!)
        w_race = self.run_window(
            cfg.race_steps,
            cue=cue,
            cue_mask=mask,
            sensory_hidden_scale=1.0,
            sensory_feedback_scale=0.0,
            mouth_from_hidden_scale=0.0,
            hidden_from_mouth_scale=0.0,
            feedforward_gain=cfg.feedforward_gain,
            seq_scale=s_scale,
            pm_active=True,
            pm_gate_mode=pm_gate_mode,
            pm_gate_floor=pm_gate_floor,
            bell_hold=cfg.bell_hold,
            rng=rng,
            pm_rng=pm_rng,
        )
        max_gate_seen = max(max_gate_seen, w_race["max_gate"])

        powers = self.register_powers()
        winner = int(np.argmax(powers))
        match = org_keys.key_match(self.body.C, self.body.register_units(winner), cfg.width, cue, mask)

        carved_new = False
        if learn_keys and not (self.in_use[winner] and match >= cfg.accept_bar):
            matches_all = org_keys.all_key_matches(self.body.C, self.body, org_keys.cue_pattern(cue, mask))
            in_use_matches = np.where(self.in_use, matches_all, -1.0)
            best_used = int(np.argmax(in_use_matches))
            if self.in_use.any() and in_use_matches[best_used] >= cfg.accept_bar:
                carving_rerace_here += 1
                self.carving_stats["rerace_match_retry_count"] += 1
                g_cg = self.run_gap(
                    rng=rng, pm_rng=pm_rng, pm_active=False, pm_gate_mode=pm_gate_mode, pm_gate_floor=pm_gate_floor
                )
                q_off = np.zeros(self.body.n_units, dtype=np.float64)
                q_off[self.body.register_units(winner)] = -10.0
                w_cr = self.run_window(
                    cfg.race_steps,
                    cue=cue,
                    cue_mask=mask,
                    excitability_offset=q_off,
                    sensory_hidden_scale=1.0,
                    sensory_feedback_scale=0.0,
                    mouth_from_hidden_scale=0.0,
                    hidden_from_mouth_scale=0.0,
                    feedforward_gain=cfg.feedforward_gain,
                    seq_scale=s_scale,
                    pm_active=False,
                    pm_gate_mode=pm_gate_mode,
                    pm_gate_floor=pm_gate_floor,
                    bell_hold=cfg.bell_hold,
                    rng=rng,
                    pm_rng=pm_rng,
                )
                max_gate_seen = max(max_gate_seen, g_cg, w_cr["max_gate"])
                self.carving_stats["max_gate_during_carving_rerace"] = max(
                    self.carving_stats["max_gate_during_carving_rerace"], g_cg, w_cr["max_gate"]
                )
                winner = int(np.argmax(self.register_powers()))
            else:
                if self.in_use.any() and not self.in_use.all():
                    carving_rerace_here += 1
                    self.carving_stats["rerace_unused_search_count"] += 1
                    g_cg = self.run_gap(
                        rng=rng, pm_rng=pm_rng, pm_active=False, pm_gate_mode=pm_gate_mode, pm_gate_floor=pm_gate_floor
                    )
                    q_off = np.zeros(self.body.n_units, dtype=np.float64)
                    for m in range(cfg.registers):
                        if self.in_use[m]:
                            q_off[self.body.register_units(m)] = -10.0
                    w_cr = self.run_window(
                        cfg.race_steps,
                        cue=cue,
                        cue_mask=mask,
                        excitability_offset=q_off,
                        sensory_hidden_scale=1.0,
                        sensory_feedback_scale=0.0,
                        mouth_from_hidden_scale=0.0,
                        hidden_from_mouth_scale=0.0,
                        feedforward_gain=cfg.feedforward_gain,
                        seq_scale=s_scale,
                        pm_active=False,
                        pm_gate_mode=pm_gate_mode,
                        pm_gate_floor=pm_gate_floor,
                        bell_hold=cfg.bell_hold,
                        rng=rng,
                        pm_rng=pm_rng,
                    )
                    max_gate_seen = max(max_gate_seen, g_cg, w_cr["max_gate"])
                    self.carving_stats["max_gate_during_carving_rerace"] = max(
                        self.carving_stats["max_gate_during_carving_rerace"], g_cg, w_cr["max_gate"]
                    )
                    winner = int(np.argmax(self.register_powers()))
                carved_new = True
                self.in_use[winner] = True
                self.carving_stats["carved_new_count"] += 1

        # 3. Settled sensory window: Hebbian key tuning + local STDP on W_seq/W_ctx + bell charging
        if learn_keys:
            self.presentations[winner] += 1
        w_tune = self.run_window(
            cfg.tune_steps,
            cue=cue,
            cue_mask=mask,
            sensory_hidden_scale=1.0,
            sensory_feedback_scale=0.0,
            mouth_from_hidden_scale=0.0,
            hidden_from_mouth_scale=0.0,
            feedforward_gain=cfg.feedforward_gain,
            key_plasticity=cfg.key_plasticity if learn_keys else 0.0,
            seq_scale=s_scale,
            seq_plasticity=cfg.seq_plasticity if learn_seq else 0.0,
            ctx_plasticity=cfg.ctx_plasticity if learn_ctx else 0.0,
            pm_active=True,
            pm_gate_mode=pm_gate_mode,
            pm_gate_floor=pm_gate_floor,
            bell_hold=cfg.bell_hold,
            rng=rng,
            pm_rng=pm_rng,
        )
        max_gate_seen = max(max_gate_seen, w_tune["max_gate"])

        # 4. Recall window (mouth reconnected, Hermitian C, bell_hold=cfg.bell_hold -> False)
        w_rec = self.run_window(
            cfg.recall_steps,
            cue=cue,
            cue_mask=mask,
            sensory_hidden_scale=1.0,
            sensory_feedback_scale=1.0,
            mouth_from_hidden_scale=1.0,
            hidden_from_mouth_scale=1.0,
            feedforward_gain=cfg.feedforward_gain,
            seq_scale=s_scale,
            pm_active=True,
            pm_gate_mode=pm_gate_mode,
            pm_gate_floor=pm_gate_floor,
            bell_hold=cfg.bell_hold,
            rng=rng,
            pm_rng=pm_rng,
        )
        max_gate_seen = max(max_gate_seen, w_rec["max_gate"])
        mouth_state = self.state[self.body.mouth][None, :]
        action = int(read_mouth(mouth_state, self.action_codes)[0])

        ep_grad = None
        if run_ep and target_action is not None:
            ep_grad, ep_max_g = self.ep_measure_and_write(
                cue=cue,
                cue_mask=mask,
                target_code=self.action_codes[target_action],
                register=winner,
                seq_scale_broadcast=s_scale,
                pm_gate_mode=pm_gate_mode,
                pm_gate_floor=pm_gate_floor,
                rng=rng,
                pm_rng=pm_rng,
            )
            max_gate_seen = max(max_gate_seen, ep_max_g)

        self.carving_stats["max_gate_across_all_present_cue_windows"] = max(
            self.carving_stats["max_gate_across_all_present_cue_windows"], max_gate_seen
        )

        return {
            "winner": winner,
            "carved_new": carved_new,
            "carving_rerace_triggers": carving_rerace_here,
            "action": action,
            "power": float(self.register_powers()[winner]),
            "ep_grad": ep_grad,
            "max_gate_during_encode_ep": max_gate_seen,
            "pm_end_phase": float(self.pacemaker.phase),
        }

    def ep_measure(
        self,
        cue: np.ndarray,
        cue_mask: np.ndarray,
        target_code: np.ndarray,
        register: int,
        *,
        seq_scale_broadcast: float | None = None,
        pm_gate_mode: int = 1,
        pm_gate_floor: float | None = None,
        rng: np.random.Generator | None = None,
        pm_rng: np.random.Generator | None = None,
    ) -> tuple[np.ndarray, float]:
        """Exact Hermitian Equilibrium Propagation measurement (two nudged windows, frozen inhibition)."""
        cfg = self.cfg
        s_scale = cfg.seq_scale if seq_scale_broadcast is None else seq_scale_broadcast
        units = np.concatenate([np.arange(self.body.first_hidden), self.body.register_units(register)])
        frozen = self.lateral_inhibition() + self.feedforward_inhibition()
        nudge = float(cfg.ep_nudge)
        tail_records = cfg.record_tail // cfg.record_every

        wp = self.run_window(
            cfg.ep_steps,
            cue=cue,
            cue_mask=cue_mask,
            target=target_code,
            nudge=+nudge,
            sensory_hidden_scale=1.0,
            sensory_feedback_scale=1.0,
            mouth_from_hidden_scale=1.0,
            hidden_from_mouth_scale=1.0,
            feedforward_gain=0.0,
            frozen_inhibition=frozen,
            seq_scale=s_scale,
            pm_active=True,
            pm_gate_mode=pm_gate_mode,
            pm_gate_floor=pm_gate_floor,
            bell_hold=cfg.bell_hold,
            record_every=cfg.record_every,
            rng=rng,
            pm_rng=pm_rng,
        )
        wm = self.run_window(
            cfg.ep_steps,
            cue=cue,
            cue_mask=cue_mask,
            target=target_code,
            nudge=-nudge,
            sensory_hidden_scale=1.0,
            sensory_feedback_scale=1.0,
            mouth_from_hidden_scale=1.0,
            hidden_from_mouth_scale=1.0,
            feedforward_gain=0.0,
            frozen_inhibition=frozen,
            seq_scale=s_scale,
            pm_active=True,
            pm_gate_mode=pm_gate_mode,
            pm_gate_floor=pm_gate_floor,
            bell_hold=cfg.bell_hold,
            record_every=cfg.record_every,
            rng=rng,
            pm_rng=pm_rng,
        )
        max_g = max(wp["max_gate"], wm["max_gate"])
        s_plus = wp["records"][-tail_records:, None, :]
        s_minus = wm["records"][-tail_records:, None, :]
        grad = (pair_correlations(s_plus, units) - pair_correlations(s_minus, units)) / (2.0 * nudge)
        return grad, max_g

    def ep_write(self, register: int, grad: np.ndarray, lr: float | None = None):
        lr = self.cfg.ep_lr if lr is None else lr
        change = lr * grad
        C = self.body.C
        units = self.body.register_units(register)
        visible = np.arange(self.body.first_hidden)
        own = np.arange(self.body.first_hidden, self.body.first_hidden + len(units))
        C[np.ix_(units, visible)] += change[np.ix_(own, visible)]
        C[np.ix_(visible, units)] += change[np.ix_(visible, own)]
        C[np.ix_(units, units)] += change[np.ix_(own, own)]
        enforce_coupling_rules_on(C, units, self.body.allowed_bonds)

    def ep_measure_and_write(
        self,
        cue: np.ndarray,
        cue_mask: np.ndarray,
        target_code: np.ndarray,
        register: int,
        *,
        seq_scale_broadcast: float | None = None,
        pm_gate_mode: int = 1,
        pm_gate_floor: float | None = None,
        rng: np.random.Generator | None = None,
        pm_rng: np.random.Generator | None = None,
    ) -> tuple[np.ndarray, float]:
        grad, max_g = self.ep_measure(
            cue, cue_mask, target_code, register,
            seq_scale_broadcast=seq_scale_broadcast,
            pm_gate_mode=pm_gate_mode,
            pm_gate_floor=pm_gate_floor,
            rng=rng,
            pm_rng=pm_rng,
        )
        self.ep_write(register, grad)
        return grad, max_g

    def free_roll(
        self,
        cue: np.ndarray,
        *,
        cue_steps: int = 180,
        roll_steps: int = 1200,
        seq_scale: float | None = None,
        ctx_gain: float | None = None,
        use_complex_seq: bool = True,
        mouth_from_hidden_scale: float = 1.0,
        hidden_from_mouth_scale: float = 0.0,
        W_seq_c_override: np.ndarray | None = None,
        W_seq_r_override: np.ndarray | None = None,
        W_ctx_override: np.ndarray | None = None,
        fat_charge: float | None = None,
        fat_decay: float | None = None,
        fat_inh: float | None = None,
        fat_rel_thresh: float | None = None,
        pm_gate_mode: int = 1,
        pm_gate_floor: float | None = None,
        power_every: int = 2,
        mouth_coherence_thresh: float = 0.68,
        rng: np.random.Generator | None = None,
        pm_rng: np.random.Generator | None = None,
    ) -> dict:
        """Autonomous free-roll WITH live spoken mouth readout, true post-release peaks, and per-hop push logs."""
        cfg = self.cfg
        seq_scale = cfg.seq_scale if seq_scale is None else seq_scale
        ctx_gain = cfg.ctx_gain if ctx_gain is None else ctx_gain
        eff_rel_thresh = cfg.fat_rel_thresh if fat_rel_thresh is None else fat_rel_thresh
        mask = np.ones(cfg.width, dtype=bool)

        # Fresh quiet start
        self.run_gap(steps=100, rng=rng, pm_rng=pm_rng, pm_active=False)
        self.clear_bells_and_fatigue()

        # Protocol-level alignment: place pacemaker just before pi so cue_steps finishes right near pi
        turn = 2.0 * math.pi / self.pacemaker.cycle_steps
        start_angle = math.pi - (cue_steps + 15) * turn
        self.set_pacemaker_phase(start_angle)

        # Brief sensory cue clamp (g_roll == 0.0 during clamp when pm_gate_floor == 0)
        w_cue = self.run_window(
            cue_steps,
            cue=cue,
            cue_mask=mask,
            sensory_hidden_scale=1.0,
            sensory_feedback_scale=0.0,
            mouth_from_hidden_scale=mouth_from_hidden_scale,
            hidden_from_mouth_scale=0.0,
            feedforward_gain=cfg.feedforward_gain,
            seq_scale=seq_scale,
            ctx_gain=ctx_gain,
            use_complex_seq=use_complex_seq,
            W_seq_c_override=W_seq_c_override,
            W_seq_r_override=W_seq_r_override,
            W_ctx_override=W_ctx_override,
            fat_charge=0.0,
            fat_decay=cfg.fat_decay,
            fat_inh=0.0,
            fat_rel_thresh=0.0,
            pm_active=True,
            pm_gate_mode=pm_gate_mode,
            pm_gate_floor=pm_gate_floor,
            bell_hold=cfg.bell_hold,
            power_every=power_every,
            rng=rng,
            pm_rng=pm_rng,
        )
        init_powers = self.register_powers()
        init_reg = int(np.argmax(init_powers))
        init_mouth = self.state[self.body.mouth].copy()
        init_fatigue = self.fatigue.copy()
        init_hidden_amps = np.abs(self.state[self.body.first_hidden :])
        init_clamped_peak_unit_amp = float(np.max(init_hidden_amps))
        init_clamped_reg_l2_norm = float(np.sqrt(np.max(init_powers)))

        # Autonomous free-roll: senses DECOUPLED, passive/ablation mouth readout, Pacemaker drives g_roll(t)
        w_roll = self.run_window(
            roll_steps,
            cue=None,
            sensory_hidden_scale=0.0,
            sensory_feedback_scale=0.0,
            mouth_from_hidden_scale=mouth_from_hidden_scale,
            hidden_from_mouth_scale=hidden_from_mouth_scale,
            feedforward_gain=0.0,
            seq_scale=seq_scale,
            ctx_gain=ctx_gain,
            use_complex_seq=use_complex_seq,
            W_seq_c_override=W_seq_c_override,
            W_seq_r_override=W_seq_r_override,
            W_ctx_override=W_ctx_override,
            fat_charge=fat_charge,
            fat_decay=fat_decay,
            fat_inh=fat_inh,
            fat_rel_thresh=fat_rel_thresh,
            pm_active=True,
            pm_gate_mode=pm_gate_mode,
            pm_gate_floor=pm_gate_floor,
            bell_hold=cfg.bell_hold,
            power_every=power_every,
            rng=rng,
            pm_rng=pm_rng,
        )

        # Prepend release snapshot (t = 0) with exact 1-to-1 alignment
        full_pow = np.vstack([init_powers[None, :], w_roll["power"]])
        full_mouth = np.vstack([init_mouth[None, :], w_roll["mouth"]])
        full_seq_push = np.vstack([np.zeros((1, cfg.registers), dtype=np.float64), w_roll["seq_push"]])
        full_fatigue = np.vstack([init_fatigue[None, :], w_roll["fatigue"]])
        gate_traj = w_roll["gate"]

        dt_samp = power_every * DT
        reg_seq, reg_dwells, reg_spans = extract_lit_sequence_with_spans(
            full_pow, min_dwell_samples=3, dt_per_sample=dt_samp
        )
        mouth_actions, mouth_scores = score_mouth_trajectory(full_mouth, self.action_codes)
        mouth_seq, mouth_dwells = extract_spoken_action_sequence(
            mouth_actions,
            mouth_scores,
            coherence_thresh=mouth_coherence_thresh,
            min_dwell_samples=4,
            dt_per_sample=dt_samp,
        )
        dwell_spoken_actions, dwell_spoken_coherences = extract_dwell_aligned_mouth(
            mouth_actions, mouth_scores, reg_spans
        )

        # SF9: Compute integrated W_seq push onto each hop target (0.50 tu pre-onset window)
        # AND presynaptic fatigue / release-gate factor at hop onset (for M5 effective-drive reporting)
        win_samps = max(1, int(round(0.50 / dt_samp)))
        hop_logs = []
        for idx_h in range(1, len(reg_spans)):
            r_prev, _, _ = reg_spans[idx_h - 1]
            r_next, s_next, _ = reg_spans[idx_h]
            lo = max(0, s_next - win_samps)
            hi = min(len(full_seq_push), s_next + 1)
            push_next = float(np.sum(full_seq_push[lo:hi, r_next]))
            # Max integrated push onto any OTHER register (excluding r_prev and r_next)
            other_pushes = np.sum(full_seq_push[lo:hi, :], axis=0)
            other_pushes[r_prev] = -1.0
            other_pushes[r_next] = -1.0
            push_other_max = float(np.max(other_pushes)) if len(other_pushes) > 2 else 0.0
            a_prev = float(full_fatigue[max(0, s_next - 1), r_prev])
            if eff_rel_thresh > 0.0:
                rel_prev = max(0.0, min(1.0, (a_prev - eff_rel_thresh) / (1.0 - eff_rel_thresh)))
            else:
                rel_prev = 1.0
            hop_logs.append({
                "from": int(r_prev),
                "to": int(r_next),
                "onset_tu": round(s_next * dt_samp, 3),
                "int_seq_push_to": round(push_next, 4),
                "int_seq_push_other_max": round(max(0.0, push_other_max), 4),
                "prev_fatigue_at_hop": round(a_prev, 4),
                "prev_rel_gate_at_hop": round(rel_prev, 4),
            })

        return {
            "init_reg": init_reg,
            "init_power": float(init_powers[init_reg]),
            "power_traj": full_pow,
            "mouth_traj": full_mouth,
            "mouth_actions": mouth_actions,
            "mouth_scores": mouth_scores,
            "gate_traj": gate_traj,
            "seq_push_traj": full_seq_push,
            "fatigue_traj": full_fatigue,
            "cue_max_gate": float(w_cue["max_gate"]),
            "roll_max_gate": float(w_roll["max_gate"]),
            "roll_end_phase_rad": float(self.pacemaker.phase),
            "roll_mean_pm_R": float(np.mean(gate_traj[:, 1])) if len(gate_traj) else 0.0,
            "sequence": reg_seq,
            "dwells_tu": reg_dwells,
            "reg_spans": reg_spans,
            "mouth_sequence": mouth_seq,
            "mouth_dwells_tu": mouth_dwells,
            "dwell_spoken_actions": dwell_spoken_actions,
            "dwell_spoken_coherences": dwell_spoken_coherences,
            "hop_logs": hop_logs,
            # M4: strictly separated release-clamped vs true post-release peaks & rail hits
            "init_clamped_peak_unit_amp": init_clamped_peak_unit_amp,
            "init_clamped_reg_l2_norm": init_clamped_reg_l2_norm,
            "post_release_peak_unit_amp": float(w_roll["max_hidden_unit_amp"]),
            "post_release_peak_all_unit_amp": float(w_roll["max_all_unit_amp"]),
            "post_release_peak_reg_l2_norm": float(w_roll["max_reg_l2_norm"]),
            "post_release_rail_hits_all": int(w_roll["rail_hits_all"]),
            "post_release_rail_hits_hidden": int(w_roll["rail_hits_hidden"]),
        }


def score_mouth_trajectory(mouth_traj: np.ndarray, action_codes: np.ndarray) -> tuple[np.ndarray, np.ndarray]:
    """Compute live spoken action index and phase-coherence score in [0, 1] at every sample."""
    phases = np.angle(mouth_traj)  # (T, width)
    scores = np.abs(np.mean(np.exp(1j * (phases[:, None, :] - action_codes[None, :, :])), axis=2))
    best_act = np.argmax(scores, axis=1)
    best_coh = scores[np.arange(len(scores)), best_act]
    return best_act, best_coh


def extract_lit_sequence_with_spans(
    power_traj: np.ndarray,
    lit_threshold: float = LIT_THRESHOLD,
    min_dwell_samples: int = 3,
    dt_per_sample: float = 0.02,
) -> tuple[list[int], list[float], list[tuple[int, int, int]]]:
    """Extract ordered sequence of dominant lit registers, dwell durations, and (reg, t_start, t_end) spans."""
    raw_runs: list[tuple[int, int, int]] = []
    for t in range(power_traj.shape[0]):
        row = power_traj[t]
        best = int(np.argmax(row))
        if row[best] > lit_threshold:
            if raw_runs and raw_runs[-1][0] == best and raw_runs[-1][2] == t:
                raw_runs[-1] = (best, raw_runs[-1][1], t + 1)
            else:
                raw_runs.append((best, t, t + 1))

    filtered: list[tuple[int, int, int]] = []
    for reg, s, e in raw_runs:
        if (e - s) < min_dwell_samples:
            continue
        if filtered and filtered[-1][0] == reg:
            filtered[-1] = (reg, filtered[-1][1], e)
        else:
            filtered.append((reg, s, e))

    seq = [r for r, _, _ in filtered]
    dwells = [(e - s) * dt_per_sample for _, s, e in filtered]
    return seq, dwells, filtered


def extract_spoken_action_sequence(
    mouth_actions: np.ndarray,
    mouth_scores: np.ndarray,
    coherence_thresh: float = 0.68,
    min_dwell_samples: int = 4,
    dt_per_sample: float = 0.02,
) -> tuple[list[int], list[float]]:
    """Extract spoken action sequence PURELY from the live mouth oscillators (no hidden-register peeking)."""
    raw_runs: list[tuple[int, int]] = []
    for t in range(len(mouth_actions)):
        if mouth_scores[t] >= coherence_thresh:
            act = int(mouth_actions[t])
            if raw_runs and raw_runs[-1][0] == act:
                raw_runs[-1] = (act, raw_runs[-1][1] + 1)
            else:
                raw_runs.append((act, 1))

    filtered: list[tuple[int, int]] = []
    for act, count in raw_runs:
        if count < min_dwell_samples:
            continue
        if filtered and filtered[-1][0] == act:
            filtered[-1] = (act, filtered[-1][1] + count)
        else:
            filtered.append((act, count))

    return [a for a, _ in filtered], [c * dt_per_sample for _, c in filtered]


def extract_dwell_aligned_mouth(
    mouth_actions: np.ndarray,
    mouth_scores: np.ndarray,
    reg_spans: list[tuple[int, int, int]],
) -> tuple[list[int], list[float]]:
    """For each hidden register dwell span, read majority spoken action in the second half of the dwell."""
    spoken_acts = []
    spoken_cohs = []
    for _, s, e in reg_spans:
        mid = s + (e - s) // 2
        sl_a = mouth_actions[mid:e]
        sl_c = mouth_scores[mid:e]
        if len(sl_a) == 0:
            sl_a = mouth_actions[s:e]
            sl_c = mouth_scores[s:e]
        vals, counts = np.unique(sl_a, return_counts=True)
        best_a = int(vals[np.argmax(counts)])
        mean_c = float(np.mean(sl_c[sl_a == best_a]))
        spoken_acts.append(best_a)
        spoken_cohs.append(mean_c)
    return spoken_acts, spoken_cohs


def hermitian_symmetrize_blocks(W_c: np.ndarray, mode: str = "norm") -> np.ndarray:
    """Hermitian symmetrization of complex 2x2 block matrix W_c[j, u, i, v].

    Modes:
    - "half": 0.5 * (W + W^H)
    - "norm": 0.5 * (W + W^H) rescaled to match global Frobenius norm ||W||_F
    - "edge": W + W^H (preserves exact per-edge forward magnitude on non-reciprocal edges!)
    """
    W_H = np.conj(np.transpose(W_c, (2, 3, 0, 1)))
    if mode == "edge":
        W_sym = W_c + W_H
    elif mode in ("half", "norm"):
        W_sym = 0.5 * (W_c + W_H)
    else:
        raise ValueError(f"Unknown mode: {mode}")
    R = W_c.shape[0]
    for m in range(R):
        W_sym[m, :, m, :] = 0j
    if mode == "norm":
        n_orig = float(np.linalg.norm(W_c))
        n_sym = float(np.linalg.norm(W_sym))
        if n_sym > 1e-12:
            W_sym = W_sym * (n_orig / n_sym)
    return np.ascontiguousarray(W_sym, dtype=np.complex128)


def symmetrize_ctx(W_ctx: np.ndarray, mode: str = "norm") -> np.ndarray:
    """Symmetrize scalar slow-context matrix W_ctx (for Test 3 `sym_both` controls)."""
    if mode == "edge":
        W_sym = W_ctx + W_ctx.T
    elif mode in ("half", "norm"):
        W_sym = 0.5 * (W_ctx + W_ctx.T)
    else:
        raise ValueError(f"Unknown mode: {mode}")
    np.fill_diagonal(W_sym, 0.0)
    if mode == "norm":
        n_orig = float(np.linalg.norm(W_ctx))
        n_sym = float(np.linalg.norm(W_sym))
        if n_sym > 1e-12:
            W_sym = W_sym * (n_orig / n_sym)
    return np.ascontiguousarray(W_sym, dtype=np.float64)


def complex_asymmetry_index(W_c: np.ndarray) -> float:
    """||W - W^H||_F / (||W + W^H||_F + 1e-12); 1.0 = purely nonreciprocal, 0.0 = Hermitian."""
    W_H = np.conj(np.transpose(W_c, (2, 3, 0, 1)))
    num = float(np.linalg.norm(W_c - W_H))
    den = float(np.linalg.norm(W_c + W_H))
    return num / (den + 1e-12)


def make_cues_and_actions(seed: int, n_cues: int, n_actions: int = 4, width: int = 16):
    """Generate distinct phase patterns for cues and actions."""
    rng = np.random.default_rng(seed + 50000)
    cues = rng.uniform(-math.pi, math.pi, size=(n_cues, width))
    actions = rng.uniform(-math.pi, math.pi, size=(n_actions, width))
    return cues, actions

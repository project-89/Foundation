"""
Wave 4 Track 4D (v2.3 / d405_wseq_autonomous_clock): Autonomous Continuous-Clock W_seq Substrate
================================================================================================

Built cleanly inside `/Users/parzival/workspace/foundation-scratch/wseq_autonomous_clock/`.
Imports v1 `lm_core.organism` strictly read-only from `/Users/parzival/workspace/foundation-lean-integrate2`.
Does NOT modify any git repository or prior scratch directory.

Physics additions over d399 (`seq_organism_v2_2.py`):
1. Pacemaker tangential-velocity scaling (`pm_mu`, `pm_units`) and optional gate hysteresis
   (`pm_gate_hyst`) to isolate and solve d399's C2b -23 pp post-gate deficit on the 200-tu clock:
   - On a noisy N-unit Stuart-Landau pacemaker of radius r = sqrt(pm_mu) and angular frequency omega,
     the imaginary-axis crossing velocity is v_perp = r * omega, while thermal noise variance along
     the crossing direction is 2*TEMP*dt / N (independent of r and omega).
   - Holding v_perp = r * omega (or r^2 * N * omega^2) invariant across clock periods preserves
     opening latency, ramp duration, timing jitter, and gate Peclet number simultaneously.
2. Intrinsic substrate refractory / homeostatic clearing (`refrac` field, ZERO external -8 ITI clamp,
   ZERO pacemaker-phase or episode-boundary oracle):
   - `refrac_mode = 0`: disabled (d399 baseline).
   - `refrac_mode = 1`: purely local per-register metabolic depletion / refractory field h_m(t):
         dh_m/dt = refrac_charge * lit_m * (1 - h_m) - refrac_decay * (1 - lit_m) * h_m
     applying local self-inhibition -refrac_strength * relu((h_m - refrac_thresh) / (1 - refrac_thresh))
     to register m's excitability.
   - `refrac_mode = 2`: local leaky adaptation:
         dh_m/dt = refrac_charge * lit_m * (1 - h_m) - refrac_decay * h_m
   - `refrac_mode = 3`: global activity-driven inhibitory homeostat H(t) driven by total lit indicator.
3. Exact machine-counted external clamp accounting (`clamp_stats`) separating:
   - ITI `-clear_depth` steps
   - Pre-cue gap `-clear_depth` steps
   - Carving re-race `-clear_depth` gap steps & `-10.0` filing suppression steps
   - Free-roll `-clear_depth` gap/wait steps
   Plus support for `precue_gap_suppressed=False`, `precue_gap_steps`, and `freeroll_suppressed=False`
   to stress-test removal of ALL external `-8` clamps (Family A4).
"""

from __future__ import annotations

import math
import os
import sys
from dataclasses import dataclass

sys.dont_write_bytecode = True
os.environ.setdefault("PYTHONDONTWRITEBYTECODE", "1")
os.environ.setdefault(
    "NUMBA_CACHE_DIR",
    "/Users/parzival/workspace/foundation-scratch/wseq_autonomous_clock/.numba_cache",
)
os.environ.setdefault("OMP_NUM_THREADS", "1")
os.environ.setdefault("OPENBLAS_NUM_THREADS", "1")
os.environ.setdefault("MKL_NUM_THREADS", "1")
os.environ.setdefault("NUMBA_NUM_THREADS", "1")
os.environ.setdefault("ORGANISM_SPARSE", "0")
os.environ.setdefault("ORGANISM_NOISE_THREAD", "0")

import numpy as np
from numba import njit

# Strictly read-only import of the real Resonant Organism v1 primitives & Pacemaker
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
    gap: int
    race: int
    tune: int
    recall: int
    learn: int
    record: int
    record_every: int


@njit(cache=True, nogil=True)
def _seq_steps_v2_3(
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
    # Complex unit-level fast trace (R, 2), scalar slow bell (R,), local postsynaptic template (R, 2)
    fast_vec,
    slow_bell,
    post_vec,
    fast_charge,
    fast_decay,
    slow_charge,
    slow_decay,
    bell_hold,
    # Activity-dependent presynaptic release facilitation (R,)
    fatigue,
    fat_charge,
    fat_decay,
    fat_inh,
    fat_rel_thresh,
    # Intrinsic substrate refractory / homeostatic clearing field (R,)
    refrac,
    refrac_mode,       # 0=off, 1=local dep/rec, 2=local leaky, 3=global 1-ODE, 4=FHN global, 5=sensory-arousal FHN UP/DOWN global homeostat
    refrac_charge,
    refrac_decay,
    refrac_strength,
    refrac_thresh,
    refrac_off_thresh,
    refrac_tau_v,
    refrac_arousal_gain,
    refrac_freeze,
    # Directed sequential couplings (complex 2x2 blocks + scalar real) & context
    W_seq_c,
    W_seq_r,
    W_ctx,
    seq_mode,          # 0 = directed_complex, 1 = scalar_real_naive, 2 = scalar_phase_preserving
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
    # Real N-oscillator Pacemaker state & physical order-parameter phase gate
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
    pm_gate_mode,
    pm_gate_thresh,
    pm_gate_width,
    pm_gate_floor,
    pm_gate_hyst,
    pm_gate_state,     # length-1 float64 array storing previous g_roll for optional hysteresis
    # Optional pacemaker-gated quiet-window tonic inhibition (for d399 C4 comparison only)
    pm_quiet_inh_strength,
    pm_quiet_phase_lo,
    pm_quiet_phase_hi,
    # Recording
    record_every,
    records,
    power_records,
    mouth_records,
    gate_records,
    seq_push_records,
    fatigue_records,
    refrac_records,
    power_every,
):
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
    step_max_refrac = 0.0
    step_max_refrac_inh = 0.0
    step_max_hidden_unit_amp = 0.0
    step_max_all_unit_amp = 0.0
    step_max_reg_l2 = 0.0
    step_max_hidden_unit_amp_gated = 0.0
    step_max_reg_l2_gated = 0.0
    rail_hits_all = 0
    rail_hits_hidden = 0

    two_pi = 2.0 * math.pi

    for t in range(n_steps):
        # 0a. Read live Pacemaker mean field Z_pm -> physical gate g_roll(t)
        pm_mr = 0.0
        pm_mi = 0.0
        pm_ang = 0.0
        if pm_active:
            for j in range(pm_n):
                pm_mr += pm_zr[j]
                pm_mi += pm_zi[j]
            pm_mr /= pm_n
            pm_mi /= pm_n
            pm_ang = math.atan2(pm_mi, pm_mr)
            if pm_ang < 0.0:
                pm_ang += two_pi

            if pm_gate_mode == 1:
                eff_thresh = pm_gate_thresh
                if pm_gate_hyst > 0.0 and pm_gate_state[0] >= 0.5:
                    eff_thresh -= pm_gate_hyst
                raw_g = (-pm_mi - eff_thresh) / pm_gate_width
                if raw_g <= 0.0:
                    g_roll = pm_gate_floor
                elif raw_g >= 1.0:
                    g_roll = 1.0
                else:
                    g_roll = pm_gate_floor + (1.0 - pm_gate_floor) * raw_g
            else:
                g_roll = 1.0 if seq_scale > 0.0 else 0.0
            pm_gate_state[0] = g_roll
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

        # 0c. Local pre-before-post STDP on W_seq_c (complex 2x2), W_seq_r (scalar), post_vec (w_hat_j), and W_ctx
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

                    # Update register j's purely local postsynaptic unit template post_vec[j] (w_hat_j)
                    pv0 = post_vec[j, 0]
                    pv1 = post_vec[j, 1]
                    pv_n2 = pv0.real * pv0.real + pv0.imag * pv0.imag + pv1.real * pv1.real + pv1.imag * pv1.imag
                    if pv_n2 < 1e-18:
                        post_vec[j, 0] = wj0
                        post_vec[j, 1] = wj1
                    else:
                        dot = pv0.conjugate() * wj0 + pv1.conjugate() * wj1
                        dot_abs = math.sqrt(dot.real * dot.real + dot.imag * dot.imag)
                        if dot_abs > 1e-12:
                            rot = dot.conjugate() / dot_abs
                            wj0_a = wj0 * rot
                            wj1_a = wj1 * rot
                        else:
                            wj0_a = wj0
                            wj1_a = wj1
                        alpha_pv = eta_l if eta_l < 1.0 else 1.0
                        nv0 = (1.0 - alpha_pv) * pv0 + alpha_pv * wj0_a
                        nv1 = (1.0 - alpha_pv) * pv1 + alpha_pv * wj1_a
                        nv_n = math.sqrt(
                            nv0.real * nv0.real + nv0.imag * nv0.imag
                            + nv1.real * nv1.real + nv1.imag * nv1.imag
                        )
                        if nv_n > 1e-12:
                            post_vec[j, 0] = nv0 / nv_n
                            post_vec[j, 1] = nv1 / nv_n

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

                        # Scalar real W_seq_r update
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

        # 0e. Activity-dependent presynaptic release facilitation (dwell timer)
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

        # 0f. Intrinsic substrate refractory / homeostatic clearing field
        if refrac_mode > 0 and not refrac_freeze:
            if refrac_mode == 1:
                # Purely local metabolic depletion while lit, recovery while silent
                for m in range(n_registers):
                    pa = power_above[m]
                    lit_ind = pa / (pa + 0.25) if pa > 0.0 else 0.0
                    hm = refrac[m]
                    hm = hm + dt * (refrac_charge * lit_ind * (1.0 - hm) - refrac_decay * (1.0 - lit_ind) * hm)
                    if hm < 0.0:
                        hm = 0.0
                    elif hm > 1.0:
                        hm = 1.0
                    refrac[m] = hm
                    if hm > step_max_refrac:
                        step_max_refrac = hm
            elif refrac_mode == 2:
                # Purely local leaky adaptation
                for m in range(n_registers):
                    pa = power_above[m]
                    lit_ind = pa / (pa + 0.25) if pa > 0.0 else 0.0
                    hm = refrac[m]
                    hm = hm + dt * (refrac_charge * lit_ind * (1.0 - hm) - refrac_decay * hm)
                    if hm < 0.0:
                        hm = 0.0
                    elif hm > 1.0:
                        hm = 1.0
                    refrac[m] = hm
                    if hm > step_max_refrac:
                        step_max_refrac = hm
            elif refrac_mode == 3:
                # Global activity-driven inhibitory homeostat (stored in refrac[0])
                tot_ind = total_above / (total_above + 0.25) if total_above > 0.0 else 0.0
                hg = refrac[0]
                hg = hg + dt * (refrac_charge * tot_ind * (1.0 - hg) - refrac_decay * (1.0 - tot_ind) * hg)
                if hg < 0.0:
                    hg = 0.0
                elif hg > 1.0:
                    hg = 1.0
                refrac[0] = hg
                if hg > step_max_refrac:
                    step_max_refrac = hg
            elif refrac_mode == 4:
                # Smooth 2-ODE FitzHugh-Nagumo global inhibitory homeostat (u = refrac[0], v = refrac[1])
                tot_ind = total_above / (total_above + 0.25) if total_above > 0.0 else 0.0
                u_val = refrac[0]
                v_val = refrac[1]
                # Non-latching UP/DOWN coupling: u charges during UP-state activity (v < 0.5),
                # and recovers cleanly during DOWN-state quiescence (v >= 0.5) or silence
                v_down = 0.0 if v_val <= 0.0 else (1.0 if v_val >= 1.0 else v_val)
                up_act = tot_ind * (1.0 - v_down)
                u_val = u_val + dt * (refrac_charge * up_act * (1.0 - u_val) - refrac_decay * (1.0 - up_act) * u_val)
                if u_val < 0.0:
                    u_val = 0.0
                elif u_val > 1.0:
                    u_val = 1.0
                u_mid = 0.5 * (refrac_thresh + refrac_off_thresh)
                du_half = 0.5 * (refrac_thresh - refrac_off_thresh)
                if du_half < 1e-4:
                    du_half = 1e-4
                gamma_v = 0.04811252243246881 / du_half
                dv = (v_val * (1.0 - v_val) * (v_val - 0.5) + gamma_v * (u_val - u_mid)) / refrac_tau_v
                v_val = v_val + dt * dv
                if v_val < -0.5:
                    v_val = -0.5
                elif v_val > 1.5:
                    v_val = 1.5
                refrac[0] = u_val
                refrac[1] = v_val
                if u_val > step_max_refrac:
                    step_max_refrac = u_val
            elif refrac_mode == 5:
                # Sensory-arousal-coupled smooth 2-ODE FHN UP/DOWN global inhibitory homeostat
                # Purely intrinsic state observables: total_above (hidden) and mean(|s_j|^2) (sensory)
                tot_ind = total_above / (total_above + 0.25) if total_above > 0.0 else 0.0
                s_pow = 0.0
                for j in range(n_sensory):
                    zs = state[j]
                    s_pow += zs.real * zs.real + zs.imag * zs.imag
                e_sens = (s_pow / n_sensory) - 1.5
                if e_sens < 0.0:
                    e_sens = 0.0
                u_val = refrac[0]
                v_val = refrac[1]
                v_down = 0.0 if v_val <= 0.0 else (1.0 if v_val >= 1.0 else v_val)
                up_act = tot_ind * (1.0 - v_down)
                du = (
                    refrac_charge * up_act * (1.0 - u_val)
                    - (refrac_decay * (1.0 - up_act) + refrac_arousal_gain * e_sens) * u_val
                )
                u_val = u_val + dt * du
                if u_val < 0.0:
                    u_val = 0.0
                elif u_val > 1.0:
                    u_val = 1.0
                u_mid = 0.5 * (refrac_thresh + refrac_off_thresh)
                du_half = 0.5 * (refrac_thresh - refrac_off_thresh)
                if du_half < 1e-4:
                    du_half = 1e-4
                gamma_v = 0.04811252243246881 / du_half
                dv = (v_val * (1.0 - v_val) * (v_val - 0.5) + gamma_v * (u_val - u_mid)) / refrac_tau_v
                v_val = v_val + dt * dv
                if v_val < -0.5:
                    v_val = -0.5
                elif v_val > 1.5:
                    v_val = 1.5
                refrac[0] = u_val
                refrac[1] = v_val
                if u_val > step_max_refrac:
                    step_max_refrac = u_val

        # 1. Own Stuart-Landau drift + external drive (+ intrinsic refractory homeostasis / optional d399 C4 trough)
        for i in range(n_units):
            z = state[i]
            a2 = z.real * z.real + z.imag * z.imag
            exc_i = excitability[i]
            if i >= first_hidden:
                if refrac_mode > 0 and refrac_strength > 0.0 and not refrac_freeze:
                    if refrac_mode >= 4:
                        v_cur = refrac[1]
                        if v_cur > 0.5:
                            r_inh = refrac_strength * ((v_cur - 0.5) / 0.5)
                            if r_inh > refrac_strength * 1.5:
                                r_inh = refrac_strength * 1.5
                            exc_i -= r_inh
                            if r_inh > step_max_refrac_inh:
                                step_max_refrac_inh = r_inh
                    else:
                        if refrac_mode == 3:
                            hm = refrac[0]
                        else:
                            m_idx = (i - first_hidden) // per_reg
                            hm = refrac[m_idx]
                        if hm > refrac_thresh:
                            r_inh = refrac_strength * ((hm - refrac_thresh) / (1.0 - refrac_thresh))
                            exc_i -= r_inh
                            if r_inh > step_max_refrac_inh:
                                step_max_refrac_inh = r_inh
                if pm_quiet_inh_strength > 0.0 and pm_active:
                    if pm_ang >= pm_quiet_phase_lo and pm_ang <= pm_quiet_phase_hi:
                        exc_i -= pm_quiet_inh_strength
            push[i] = (exc_i + cubic[i] * a2 - quintic[i] * a2 * a2) * z + drive[i]

        # 2. Hermitian couplings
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
                if seq_mode == 0:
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
                            base_i = first_hidden + i * per_reg
                            for v in range(per_reg):
                                w_juv = W_seq_c[j, u, i, v]
                                if w_juv.real != 0.0 or w_juv.imag != 0.0:
                                    acc += (rel_i * w_juv) * state[base_i + v]
                        dp = scale_j * acc
                        push[base_j + u] += dp
                        sp_norm2 += dp.real * dp.real + dp.imag * dp.imag
                elif seq_mode == 1:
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
                else:
                    scalar_acc = 0.0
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
                            scalar_acc += rel_i * wij * math.sqrt(power_reg[i])
                    if scalar_acc != 0.0:
                        for u in range(per_reg):
                            dp = (scale_j * scalar_acc) * post_vec[j, u]
                            push[base_j + u] += dp
                            sp_norm2 += dp.real * dp.real + dp.imag * dp.imag
                seq_push_acc[j] += math.sqrt(sp_norm2) * dt

        # 3. Inhibition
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

        # 4. State step
        for i in range(first_hidden):
            state[i] = state[i] + dt * push[i]
        for m in range(n_registers):
            base = first_hidden + m * per_reg
            shrink = math.exp(-dt * inhibition[m * per_reg])
            for u in range(per_reg):
                state[base + u] = (state[base + u] + dt * push[base + u]) * shrink

        # 5. Thermal noise + safety rail + per-step peak instrumentation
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
            if i >= first_hidden:
                if a > step_max_hidden_unit_amp:
                    step_max_hidden_unit_amp = a
                if g_roll > 0.0 and a > step_max_hidden_unit_amp_gated:
                    step_max_hidden_unit_amp_gated = a

        for m in range(n_registers):
            p = 0.0
            base = first_hidden + m * per_reg
            for u in range(per_reg):
                z = state[base + u]
                p += z.real * z.real + z.imag * z.imag
            rl2 = math.sqrt(p)
            if rl2 > step_max_reg_l2:
                step_max_reg_l2 = rl2
            if g_roll > 0.0 and rl2 > step_max_reg_l2_gated:
                step_max_reg_l2_gated = rl2

        # 6. Physical Hebbian key trace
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

        # 7. Step the real N-oscillator Pacemaker cluster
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
                refrac_records[n_pow, m] = refrac[0] if refrac_mode >= 3 else refrac[m]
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
        step_max_refrac,
        step_max_refrac_inh,
        step_max_hidden_unit_amp,
        step_max_all_unit_amp,
        step_max_reg_l2,
        step_max_hidden_unit_amp_gated,
        step_max_reg_l2_gated,
        rail_hits_all,
        rail_hits_hidden,
    )


@dataclass
class SeqConfigV23:
    """Parameters for Wave 4 Track 4D (v2.3 / d405_wseq_autonomous_clock)."""
    width: int = 16
    registers: int = 16
    feedforward_gain: float = 0.6
    feedforward_floor: float = 0.2
    clear_depth: float = 8.0
    accept_bar: float = 0.65
    key_plasticity: float = 2.0
    # Timing (in DT = 0.01 steps)
    gap_steps: int = 60
    race_steps: int = 250
    tune_steps: int = 150
    recall_steps: int = 250
    ep_steps: int = 400
    record_tail: int = 160
    record_every: int = 4
    iti_tu: float = 55.0
    # EP parameters
    ep_nudge: float = 4.0
    ep_lr: float = 0.90
    # Physical-time traces (bell_hold = False EVERYWHERE)
    bell_hold: bool = False
    fast_charge: float = 3.0
    fast_decay: float = 0.13
    slow_charge: float = 1.5
    slow_decay: float = 0.075
    # Local pre-before-post STDP
    seq_plasticity: float = 0.35
    ctx_plasticity: float = 0.45
    fast_floor: float = 0.12
    slow_floor: float = 0.05
    decay_seq: float = 0.08
    decay_ctx: float = 0.08
    w_seq_max: float = 1.0
    w_ctx_max: float = 1.0
    # Activity-dependent presynaptic release facilitation (dwell timer; fat_inh=0.0)
    fat_charge: float = 1.50
    fat_decay: float = 0.55
    fat_inh: float = 0.0
    fat_rel_thresh: float = 0.42
    # Intrinsic substrate refractory / homeostatic clearing field
    refrac_mode: int = 0            # 0=off, 1=local depletion/recovery, 2=local leaky, 3=global homeostat, 4=FHN bistable global homeostat
    refrac_charge: float = 0.0
    refrac_decay: float = 0.0
    refrac_strength: float = 0.0
    refrac_thresh: float = 0.62
    refrac_off_thresh: float = 0.12
    refrac_tau_v: float = 0.10
    refrac_arousal_gain: float = 4.0
    refrac_freeze_in_ep: bool = False
    # Optional pacemaker-gated quiet-window tonic inhibition (for d399 C4 comparison only)
    pm_quiet_inh_strength: float = 0.0
    pm_quiet_phase_lo: float = 4.20
    pm_quiet_phase_hi: float = 6.26
    # Autonomous free-roll broadcasts
    seq_scale: float = 26.0
    mouth_free_gain: float = 2.4
    ctx_gain: float = 0.90
    ctx_baseline: float = 0.90
    ctx_min: float = 0.45
    ctx_max: float = 1.45
    # Real N-oscillator Pacemaker phase-gating
    pm_units: int = PM_UNITS
    pm_mu: float = PM_MU
    pm_noise: bool = True
    pm_half_cycle_steps: int = 2000
    pm_gate_thresh: float = 0.16
    pm_gate_width: float = 0.14
    pm_gate_floor: float = 0.0
    pm_gate_hyst: float = 0.0
    # External -8 clamp switches (default True matches d399; set False for A4 stress tests)
    precue_gap_suppressed: bool = True
    rerace_gap_suppressed: bool = True
    freeroll_suppressed: bool = True
    allow_rerace_match_retry: bool = True
    clear_mouth_in_gap: bool = False
    fix_rerace_match_retry: bool = True


class SeqOrganismV23:
    """Resonant Organism v2.3 with autonomous continuous-clock physics & intrinsic refractory clearing."""

    def __init__(self, action_codes: np.ndarray, seed: int = 101, cfg: SeqConfigV23 | None = None):
        self.cfg = cfg or SeqConfigV23()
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

        self.fast_vec = np.zeros((self.cfg.registers, UNITS_PER_REGISTER), dtype=np.complex128)
        self.slow_bell = np.zeros(self.cfg.registers, dtype=np.float64)
        self.post_vec = np.zeros((self.cfg.registers, UNITS_PER_REGISTER), dtype=np.complex128)
        self.fatigue = np.zeros(self.cfg.registers, dtype=np.float64)
        self.refrac = np.zeros(self.cfg.registers, dtype=np.float64)

        self.W_seq_c = np.zeros(
            (self.cfg.registers, UNITS_PER_REGISTER, self.cfg.registers, UNITS_PER_REGISTER),
            dtype=np.complex128,
        )
        self.W_seq_r = np.zeros((self.cfg.registers, self.cfg.registers), dtype=np.float64)
        self.W_ctx = np.zeros((self.cfg.registers, self.cfg.registers), dtype=np.float64)

        self.carving_stats = {
            "carved_new_count": 0,
            "rerace_match_retry_count": 0,
            "rerace_match_retry_fallback_unused_count": 0,
            "rerace_unused_search_count": 0,
            "max_gate_during_carving_rerace": 0.0,
            "max_gate_across_all_present_cue_windows": 0.0,
            "max_refrac_during_present_cue": 0.0,
            "max_refrac_inh_during_present_cue": 0.0,
            "max_refrac_inh_during_ep": 0.0,
            "phase_teleports": 0,
        }
        self.clamp_stats = {
            "ext_clamp_steps_iti": 0,
            "ext_clamp_steps_precue": 0,
            "ext_clamp_steps_rerace": 0,
            "ext_clamp_steps_freeroll": 0,
            "ext_filing_suppress_steps": 0,
        }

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
        # Initialize pacemaker cluster at exact Euler fixed radius for pm_mu
        turn = 2.0 * math.pi / self.pacemaker.cycle_steps
        r0 = math.sqrt(self.cfg.pm_mu + (1.0 - math.cos(turn)) / DT)
        self.pacemaker.zr[:] = r0
        self.pacemaker.zi[:] = 0.0
        self._pm_phase_arr = np.array([self.pacemaker.phase], dtype=np.float64)
        self._pm_gate_state = np.array([0.0], dtype=np.float64)

    @property
    def key_length(self) -> float:
        return math.sqrt(self.cfg.width) * INIT_PH

    def set_pacemaker_phase(self, angle_rad: float):
        """Protocol-level phase teleportation (counted explicitly in carving_stats['phase_teleports'])."""
        turn = 2.0 * math.pi / self.pacemaker.cycle_steps
        r0 = math.sqrt(self.cfg.pm_mu + (1.0 - math.cos(turn)) / DT)
        self.pacemaker.zr[:] = r0 * math.cos(angle_rad)
        self.pacemaker.zi[:] = r0 * math.sin(angle_rad)
        self.pacemaker.phase = float(angle_rad)
        self._pm_phase_arr[0] = float(angle_rad)
        self._pm_gate_state[0] = 0.0
        self.carving_stats["phase_teleports"] += 1

    def pacemaker_mean_field(self) -> complex:
        return complex(float(np.mean(self.pacemaker.zr)), float(np.mean(self.pacemaker.zi)))

    def pacemaker_angle_mod2pi(self) -> float:
        z = self.pacemaker_mean_field()
        ang = math.atan2(z.imag, z.real)
        if ang < 0.0:
            ang += 2.0 * math.pi
        return ang

    def clone(self) -> "SeqOrganismV23":
        other = SeqOrganismV23.__new__(SeqOrganismV23)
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
        other.post_vec = self.post_vec.copy()
        other.fatigue = self.fatigue.copy()
        other.refrac = self.refrac.copy()
        other.W_seq_c = self.W_seq_c.copy()
        other.W_seq_r = self.W_seq_r.copy()
        other.W_ctx = self.W_ctx.copy()
        other.carving_stats = dict(self.carving_stats)
        other.clamp_stats = dict(self.clamp_stats)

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
        other._pm_gate_state = self._pm_gate_state.copy()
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
        seq_mode: int = 0,
        W_seq_c_override: np.ndarray | None = None,
        W_seq_r_override: np.ndarray | None = None,
        W_ctx_override: np.ndarray | None = None,
        post_vec_override: np.ndarray | None = None,
        fat_charge: float | None = None,
        fat_decay: float | None = None,
        fat_inh: float | None = None,
        fat_rel_thresh: float | None = None,
        refrac_freeze: bool = False,
        pm_active: bool = True,
        pm_gate_mode: int = 1,
        pm_gate_floor: float | None = None,
        record_every: int = 0,
        power_every: int = 0,
        rng: np.random.Generator | None = None,
        pm_rng: np.random.Generator | None = None,
    ) -> dict:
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
        refrac_records = np.empty((max(n_pow, 1), R), dtype=np.float64)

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
        post_vec_arr = (
            self.post_vec if post_vec_override is None
            else np.ascontiguousarray(post_vec_override, dtype=np.complex128)
        )

        self._pm_phase_arr[0] = self.pacemaker.phase

        (
            got_rec,
            got_pow,
            step_max_gate,
            step_max_refrac,
            step_max_refrac_inh,
            step_max_hidden_unit_amp,
            step_max_all_unit_amp,
            step_max_reg_l2,
            step_max_hidden_unit_amp_gated,
            step_max_reg_l2_gated,
            rail_hits_all,
            rail_hits_hidden,
        ) = _seq_steps_v2_3(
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
            post_vec_arr,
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
            self.refrac,
            int(cfg.refrac_mode),
            float(cfg.refrac_charge),
            float(cfg.refrac_decay),
            float(cfg.refrac_strength),
            float(cfg.refrac_thresh),
            float(cfg.refrac_off_thresh),
            float(cfg.refrac_tau_v),
            float(cfg.refrac_arousal_gain),
            bool(refrac_freeze),
            W_seq_c_arr,
            W_seq_r_arr,
            W_ctx_arr,
            int(seq_mode),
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
            float(cfg.pm_mu),
            float(PM_COUPLING),
            pm_noise,
            float(self.pacemaker._noise_size),
            bool(self.pacemaker.noise),
            bool(pm_active),
            int(pm_gate_mode),
            float(cfg.pm_gate_thresh),
            float(cfg.pm_gate_width),
            float(gate_floor),
            float(cfg.pm_gate_hyst),
            self._pm_gate_state,
            float(cfg.pm_quiet_inh_strength),
            float(cfg.pm_quiet_phase_lo),
            float(cfg.pm_quiet_phase_hi),
            int(record_every),
            records,
            power_records,
            mouth_records,
            gate_records,
            seq_push_records,
            fatigue_records,
            refrac_records,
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
            "refrac": refrac_records[:got_pow] if power_every > 0 else np.empty((0, R), dtype=np.float64),
            "max_gate": float(step_max_gate),
            "max_refrac": float(step_max_refrac),
            "max_refrac_inh": float(step_max_refrac_inh),
            "max_hidden_unit_amp": float(step_max_hidden_unit_amp),
            "max_all_unit_amp": float(step_max_all_unit_amp),
            "max_reg_l2_norm": float(step_max_reg_l2),
            "max_hidden_unit_amp_gated": float(step_max_hidden_unit_amp_gated),
            "max_reg_l2_norm_gated": float(step_max_reg_l2_gated),
            "rail_hits_all": int(rail_hits_all),
            "rail_hits_hidden": int(rail_hits_hidden),
        }

    def _gap_offset(self, clear_mouth: bool | None = None) -> np.ndarray:
        cm = self.cfg.clear_mouth_in_gap if clear_mouth is None else clear_mouth
        offset = np.zeros(self.body.n_units, dtype=np.float64)
        offset[: self.body.width] = -self.cfg.clear_depth
        if cm:
            offset[self.body.mouth] = -self.cfg.clear_depth
        offset[self.body.first_hidden :] = -self.cfg.clear_depth
        return offset

    def run_gap(
        self,
        steps: int | None = None,
        *,
        suppressed: bool = True,
        clamp_source: str = "precue",
        rng: np.random.Generator | None = None,
        pm_rng: np.random.Generator | None = None,
        pm_active: bool = True,
        pm_gate_mode: int = 1,
        pm_gate_floor: float | None = None,
        clear_mouth: bool | None = None,
    ) -> float:
        steps = self.cfg.gap_steps if steps is None else steps
        if steps <= 0:
            return 0.0
        offset = self._gap_offset(clear_mouth=clear_mouth) if suppressed else None
        if suppressed:
            key = f"ext_clamp_steps_{clamp_source}"
            if key in self.clamp_stats:
                self.clamp_stats[key] += int(steps)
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
        """d394/d399 scaffold ITI: phase teleport + gap + analytic exp(-gamma * iti_tu)."""
        iti_tu = self.cfg.iti_tu if iti_tu is None else iti_tu
        self.set_pacemaker_phase(0.05)
        self.run_gap(
            steps=max(self.cfg.gap_steps, 80),
            suppressed=True,
            clamp_source="iti",
            rng=rng,
            pm_rng=pm_rng,
            pm_active=False,
        )
        self.fast_vec *= math.exp(-self.cfg.fast_decay * iti_tu)
        self.slow_bell *= math.exp(-self.cfg.slow_decay * iti_tu)
        self.fatigue *= math.exp(-self.cfg.fat_decay * iti_tu)
        if self.cfg.refrac_mode > 0 and self.cfg.refrac_decay > 0.0:
            self.refrac *= math.exp(-self.cfg.refrac_decay * iti_tu)

    def wait_for_pacemaker_window(
        self,
        phase_lo: float,
        phase_hi: float,
        *,
        suppressed: bool = True,
        clamp_source: str = "iti",
        seq_scale: float = 0.0,
        chunk_steps: int = 10,
        max_steps: int | None = None,
        rng: np.random.Generator | None = None,
        pm_rng: np.random.Generator | None = None,
    ) -> dict:
        """Continuously step body + N-unit Pacemaker until mean-field angle mod 2pi enters [phase_lo, phase_hi]."""
        max_s = 2 * self.pacemaker.cycle_steps if max_steps is None else max_steps
        offset = self._gap_offset() if suppressed else None
        steps_waited = 0
        lit_samples = 0
        total_samples = 0
        max_pow = 0.0
        while steps_waited < max_s:
            ang = self.pacemaker_angle_mod2pi()
            if phase_lo <= ang <= phase_hi:
                break
            if suppressed:
                key = f"ext_clamp_steps_{clamp_source}"
                if key in self.clamp_stats:
                    self.clamp_stats[key] += int(chunk_steps)
            w = self.run_window(
                chunk_steps,
                excitability_offset=offset,
                sensory_hidden_scale=0.0,
                sensory_feedback_scale=0.0,
                mouth_from_hidden_scale=0.0,
                hidden_from_mouth_scale=0.0,
                feedforward_gain=0.0,
                seq_scale=seq_scale,
                bell_hold=self.cfg.bell_hold,
                pm_active=True,
                pm_gate_mode=1,
                power_every=chunk_steps,
                rng=rng,
                pm_rng=pm_rng,
            )
            steps_waited += chunk_steps
            if len(w["power"]) > 0:
                p_max = float(np.max(w["power"]))
                max_pow = max(max_pow, p_max)
                lit_samples += int(np.sum(np.max(w["power"], axis=1) > LIT_THRESHOLD))
                total_samples += len(w["power"])
        return {
            "steps_waited": steps_waited,
            "tu_waited": steps_waited * DT,
            "end_angle": self.pacemaker_angle_mod2pi(),
            "lit_samples": lit_samples,
            "total_samples": total_samples,
            "max_reg_power": max_pow,
        }

    def run_iti_continuous(
        self,
        iti_tu: float | None = None,
        *,
        suppressed: bool = True,
        wait_encode_window: bool = True,
        encode_phase_lo: float = 0.0,
        encode_phase_hi: float = 0.20,
        seq_scale: float = 0.0,
        rng: np.random.Generator | None = None,
        pm_rng: np.random.Generator | None = None,
    ) -> dict:
        """True continuous ODE stepping across ITI with ZERO phase teleportation and ZERO analytic jumps."""
        iti_tu = self.cfg.iti_tu if iti_tu is None else iti_tu
        iti_steps = int(round(iti_tu / DT))
        offset = self._gap_offset() if suppressed else None
        if suppressed:
            self.clamp_stats["ext_clamp_steps_iti"] += int(iti_steps)

        w = self.run_window(
            iti_steps,
            excitability_offset=offset,
            sensory_hidden_scale=0.0,
            sensory_feedback_scale=0.0,
            mouth_from_hidden_scale=0.0,
            hidden_from_mouth_scale=0.0,
            feedforward_gain=0.0,
            seq_scale=seq_scale,
            bell_hold=self.cfg.bell_hold,
            pm_active=True,
            pm_gate_mode=1,
            power_every=10,
            rng=rng,
            pm_rng=pm_rng,
        )
        lit_samps = int(np.sum(np.max(w["power"], axis=1) > LIT_THRESHOLD)) if len(w["power"]) else 0
        tot_samps = len(w["power"])
        max_pow = float(w["max_reg_l2_norm"]) ** 2
        # Measure time-to-quench within base ITI
        quench_tu = -1.0
        if len(w["power"]):
            max_p_t = np.max(w["power"], axis=1)
            quiet_idx = np.where(max_p_t <= LIT_THRESHOLD)[0]
            if len(quiet_idx) > 0:
                quench_tu = float((quiet_idx[0] + 1) * 10 * DT)

        wait_info = {"steps_waited": 0, "tu_waited": 0.0, "end_angle": self.pacemaker_angle_mod2pi()}
        if wait_encode_window:
            wait_info = self.wait_for_pacemaker_window(
                encode_phase_lo,
                encode_phase_hi,
                suppressed=suppressed,
                clamp_source="iti",
                seq_scale=seq_scale,
                chunk_steps=10,
                rng=rng,
                pm_rng=pm_rng,
            )
            lit_samps += wait_info["lit_samples"]
            tot_samps += wait_info["total_samples"]
            max_pow = max(max_pow, wait_info["max_reg_power"])

        return {
            "iti_base_steps": iti_steps,
            "wait_steps": wait_info["steps_waited"],
            "total_iti_tu": (iti_steps + wait_info["steps_waited"]) * DT,
            "end_angle": wait_info["end_angle"],
            "lit_frac": (lit_samps / tot_samps) if tot_samps > 0 else 0.0,
            "quench_tu": quench_tu,
            "max_reg_power": max_pow,
            "max_fast_after": float(np.max(np.linalg.norm(self.fast_vec, axis=1))),
            "max_slow_after": float(np.max(self.slow_bell)),
            "max_refrac_after": float(np.max(self.refrac)),
        }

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
        continuous_clock: bool = False,
        rng: np.random.Generator | None = None,
        pm_rng: np.random.Generator | None = None,
    ) -> dict:
        cfg = self.cfg
        mask = np.ones(cfg.width, dtype=bool) if cue_mask is None else np.asarray(cue_mask, dtype=bool)
        s_scale = cfg.seq_scale if seq_scale_broadcast is None else seq_scale_broadcast

        if not continuous_clock:
            self.set_pacemaker_phase(0.05)

        pm_during_rerace = True if continuous_clock else False
        max_gate_seen = 0.0
        max_refrac_seen = 0.0
        max_refrac_inh_seen = 0.0
        carving_rerace_here = 0

        # 1. Pre-cue decoupled gap (suppressed or unforced per cfg.precue_gap_suppressed)
        g_gap = self.run_gap(
            suppressed=cfg.precue_gap_suppressed,
            clamp_source="precue",
            rng=rng,
            pm_rng=pm_rng,
            pm_active=True,
            pm_gate_mode=pm_gate_mode,
            pm_gate_floor=pm_gate_floor,
        )
        max_gate_seen = max(max_gate_seen, g_gap)

        # 2. Physical race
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
        max_refrac_seen = max(max_refrac_seen, w_race["max_refrac"])
        max_refrac_inh_seen = max(max_refrac_inh_seen, w_race["max_refrac_inh"])

        powers = self.register_powers()
        winner = int(np.argmax(powers))
        match = org_keys.key_match(self.body.C, self.body.register_units(winner), cfg.width, cue, mask)

        carved_new = False
        if learn_keys and not (self.in_use[winner] and match >= cfg.accept_bar):
            matches_all = org_keys.all_key_matches(self.body.C, self.body, org_keys.cue_pattern(cue, mask))
            in_use_matches = np.where(self.in_use, matches_all, -1.0)
            best_used = int(np.argmax(in_use_matches))
            if self.in_use.any() and in_use_matches[best_used] >= cfg.accept_bar:
                if cfg.allow_rerace_match_retry:
                    carving_rerace_here += 1
                    self.carving_stats["rerace_match_retry_count"] += 1
                    g_cg = self.run_gap(
                        suppressed=cfg.rerace_gap_suppressed,
                        clamp_source="rerace",
                        rng=rng,
                        pm_rng=pm_rng,
                        pm_active=pm_during_rerace,
                        pm_gate_mode=pm_gate_mode,
                        pm_gate_floor=pm_gate_floor,
                    )
                    q_off = np.zeros(self.body.n_units, dtype=np.float64)
                    if cfg.fix_rerace_match_retry:
                        for m in range(cfg.registers):
                            if not (self.in_use[m] and in_use_matches[m] >= cfg.accept_bar):
                                q_off[self.body.register_units(m)] = -10.0
                    else:
                        q_off[self.body.register_units(winner)] = -10.0
                    self.clamp_stats["ext_filing_suppress_steps"] += int(cfg.race_steps)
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
                        pm_active=pm_during_rerace,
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
                    if cfg.fix_rerace_match_retry:
                        new_match = org_keys.key_match(self.body.C, self.body.register_units(winner), cfg.width, cue, mask)
                        if not (self.in_use[winner] and new_match >= cfg.accept_bar):
                            self.carving_stats["rerace_match_retry_fallback_unused_count"] += 1
                            if not self.in_use.all():
                                g_cg2 = self.run_gap(
                                    suppressed=cfg.rerace_gap_suppressed,
                                    clamp_source="rerace",
                                    rng=rng,
                                    pm_rng=pm_rng,
                                    pm_active=pm_during_rerace,
                                    pm_gate_mode=pm_gate_mode,
                                    pm_gate_floor=pm_gate_floor,
                                )
                                q_off2 = np.zeros(self.body.n_units, dtype=np.float64)
                                for m in range(cfg.registers):
                                    if self.in_use[m]:
                                        q_off2[self.body.register_units(m)] = -10.0
                                self.clamp_stats["ext_filing_suppress_steps"] += int(cfg.race_steps)
                                w_cr2 = self.run_window(
                                    cfg.race_steps,
                                    cue=cue,
                                    cue_mask=mask,
                                    excitability_offset=q_off2,
                                    sensory_hidden_scale=1.0,
                                    sensory_feedback_scale=0.0,
                                    mouth_from_hidden_scale=0.0,
                                    hidden_from_mouth_scale=0.0,
                                    feedforward_gain=cfg.feedforward_gain,
                                    seq_scale=s_scale,
                                    pm_active=pm_during_rerace,
                                    pm_gate_mode=pm_gate_mode,
                                    pm_gate_floor=pm_gate_floor,
                                    bell_hold=cfg.bell_hold,
                                    rng=rng,
                                    pm_rng=pm_rng,
                                )
                                max_gate_seen = max(max_gate_seen, g_cg2, w_cr2["max_gate"])
                                p_un = np.where(~self.in_use, self.register_powers(), -1.0)
                                winner = int(np.argmax(p_un))
                                carved_new = True
                                self.in_use[winner] = True
                                self.carving_stats["carved_new_count"] += 1
            else:
                if self.in_use.any() and not self.in_use.all():
                    carving_rerace_here += 1
                    self.carving_stats["rerace_unused_search_count"] += 1
                    g_cg = self.run_gap(
                        suppressed=cfg.rerace_gap_suppressed,
                        clamp_source="rerace",
                        rng=rng,
                        pm_rng=pm_rng,
                        pm_active=pm_during_rerace,
                        pm_gate_mode=pm_gate_mode,
                        pm_gate_floor=pm_gate_floor,
                    )
                    q_off = np.zeros(self.body.n_units, dtype=np.float64)
                    for m in range(cfg.registers):
                        if self.in_use[m]:
                            q_off[self.body.register_units(m)] = -10.0
                    self.clamp_stats["ext_filing_suppress_steps"] += int(cfg.race_steps)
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
                        pm_active=pm_during_rerace,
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
                    p_un = np.where(~self.in_use, self.register_powers(), -1.0)
                    winner = int(np.argmax(p_un))
                carved_new = True
                self.in_use[winner] = True
                self.carving_stats["carved_new_count"] += 1

        # 3. Settled sensory window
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
        max_refrac_seen = max(max_refrac_seen, w_tune["max_refrac"])
        max_refrac_inh_seen = max(max_refrac_inh_seen, w_tune["max_refrac_inh"])

        # 4. Recall window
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
        max_refrac_seen = max(max_refrac_seen, w_rec["max_refrac"])
        max_refrac_inh_seen = max(max_refrac_inh_seen, w_rec["max_refrac_inh"])
        mouth_state = self.state[self.body.mouth][None, :]
        action = int(read_mouth(mouth_state, self.action_codes)[0])

        ep_grad = None
        if run_ep and target_action is not None:
            ep_grad, ep_max_g, ep_max_r_inh = self.ep_measure_and_write(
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
            max_refrac_inh_seen = max(max_refrac_inh_seen, ep_max_r_inh)
            self.carving_stats["max_refrac_inh_during_ep"] = max(
                self.carving_stats["max_refrac_inh_during_ep"], ep_max_r_inh
            )

        self.carving_stats["max_gate_across_all_present_cue_windows"] = max(
            self.carving_stats["max_gate_across_all_present_cue_windows"], max_gate_seen
        )
        self.carving_stats["max_refrac_during_present_cue"] = max(
            self.carving_stats["max_refrac_during_present_cue"], max_refrac_seen
        )
        self.carving_stats["max_refrac_inh_during_present_cue"] = max(
            self.carving_stats["max_refrac_inh_during_present_cue"], max_refrac_inh_seen
        )

        return {
            "winner": winner,
            "carved_new": carved_new,
            "carving_rerace_triggers": carving_rerace_here,
            "action": action,
            "power": float(self.register_powers()[winner]),
            "ep_grad": ep_grad,
            "max_gate_during_encode_ep": max_gate_seen,
            "max_refrac_inh_during_cue": max_refrac_inh_seen,
            "pm_end_phase": float(self.pacemaker.phase),
            "pm_end_angle_mod2pi": self.pacemaker_angle_mod2pi(),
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
        refrac_freeze_override: bool | None = None,
        rng: np.random.Generator | None = None,
        pm_rng: np.random.Generator | None = None,
    ) -> tuple[np.ndarray, float, float]:
        cfg = self.cfg
        s_scale = cfg.seq_scale if seq_scale_broadcast is None else seq_scale_broadcast
        rfz = cfg.refrac_freeze_in_ep if refrac_freeze_override is None else refrac_freeze_override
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
            refrac_freeze=rfz,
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
            refrac_freeze=rfz,
            pm_active=True,
            pm_gate_mode=pm_gate_mode,
            pm_gate_floor=pm_gate_floor,
            bell_hold=cfg.bell_hold,
            record_every=cfg.record_every,
            rng=rng,
            pm_rng=pm_rng,
        )
        max_g = max(wp["max_gate"], wm["max_gate"])
        max_r_inh = max(wp["max_refrac_inh"], wm["max_refrac_inh"])
        s_plus = wp["records"][-tail_records:, None, :]
        s_minus = wm["records"][-tail_records:, None, :]
        grad = (pair_correlations(s_plus, units) - pair_correlations(s_minus, units)) / (2.0 * nudge)
        return grad, max_g, max_r_inh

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
        refrac_freeze_override: bool | None = None,
        rng: np.random.Generator | None = None,
        pm_rng: np.random.Generator | None = None,
    ) -> tuple[np.ndarray, float, float]:
        grad, max_g, max_r_inh = self.ep_measure(
            cue, cue_mask, target_code, register,
            seq_scale_broadcast=seq_scale_broadcast,
            pm_gate_mode=pm_gate_mode,
            pm_gate_floor=pm_gate_floor,
            refrac_freeze_override=refrac_freeze_override,
            rng=rng,
            pm_rng=pm_rng,
        )
        self.ep_write(register, grad)
        return grad, max_g, max_r_inh

    def free_roll(
        self,
        cue: np.ndarray,
        *,
        cue_steps: int = 180,
        roll_steps: int = 1200,
        seq_scale: float | None = None,
        ctx_gain: float | None = None,
        seq_mode: int = 0,
        mouth_from_hidden_scale: float = 1.0,
        hidden_from_mouth_scale: float = 0.0,
        W_seq_c_override: np.ndarray | None = None,
        W_seq_r_override: np.ndarray | None = None,
        W_ctx_override: np.ndarray | None = None,
        post_vec_override: np.ndarray | None = None,
        fat_charge: float | None = None,
        fat_decay: float | None = None,
        fat_inh: float | None = None,
        fat_rel_thresh: float | None = None,
        pm_gate_mode: int = 1,
        pm_gate_floor: float | None = None,
        power_every: int = 2,
        mouth_coherence_thresh: float = 0.68,
        clear_state: bool = True,
        continuous_clock: bool = False,
        freeroll_suppressed: bool | None = None,
        rng: np.random.Generator | None = None,
        pm_rng: np.random.Generator | None = None,
    ) -> dict:
        cfg = self.cfg
        seq_scale = cfg.seq_scale if seq_scale is None else seq_scale
        ctx_gain = cfg.ctx_gain if ctx_gain is None else ctx_gain
        eff_rel_thresh = cfg.fat_rel_thresh if fat_rel_thresh is None else fat_rel_thresh
        fr_sup = cfg.freeroll_suppressed if freeroll_suppressed is None else freeroll_suppressed
        mask = np.ones(cfg.width, dtype=bool)

        turn = 2.0 * math.pi / self.pacemaker.cycle_steps
        start_angle = math.pi - (cue_steps + 15) * turn

        if continuous_clock:
            self.run_gap(
                steps=100,
                suppressed=fr_sup,
                clamp_source="freeroll",
                rng=rng,
                pm_rng=pm_rng,
                pm_active=True,
            )
            win_half = min(0.02, 40.0 * turn)
            self.wait_for_pacemaker_window(
                max(0.0, start_angle - win_half),
                start_angle + win_half,
                suppressed=fr_sup,
                clamp_source="freeroll",
                seq_scale=0.0,
                chunk_steps=5,
                rng=rng,
                pm_rng=pm_rng,
            )
        else:
            self.run_gap(
                steps=100,
                suppressed=fr_sup,
                clamp_source="freeroll",
                rng=rng,
                pm_rng=pm_rng,
                pm_active=False,
            )
            if clear_state:
                self.clear_bells_and_fatigue()
            self.set_pacemaker_phase(start_angle)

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
            seq_mode=seq_mode,
            W_seq_c_override=W_seq_c_override,
            W_seq_r_override=W_seq_r_override,
            W_ctx_override=W_ctx_override,
            post_vec_override=post_vec_override,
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
            seq_mode=seq_mode,
            W_seq_c_override=W_seq_c_override,
            W_seq_r_override=W_seq_r_override,
            W_ctx_override=W_ctx_override,
            post_vec_override=post_vec_override,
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

        win_samps = max(1, int(round(0.50 / dt_samp)))
        hop_logs = []
        for idx_h in range(1, len(reg_spans)):
            r_prev, _, _ = reg_spans[idx_h - 1]
            r_next, s_next, _ = reg_spans[idx_h]
            lo = max(0, s_next - win_samps)
            hi = min(len(full_seq_push), s_next + 1)
            push_next = float(np.sum(full_seq_push[lo:hi, r_next]))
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

        gate_open_idx = np.where(gate_traj[:, 0] >= 0.5)[0] if len(gate_traj) else np.array([], dtype=np.int64)
        first_gate_open_sample = int(gate_open_idx[0] + 1) if len(gate_open_idx) > 0 else -1
        first_gate_open_tu = float(first_gate_open_sample * dt_samp) if first_gate_open_sample >= 0 else -1.0
        g_above = (gate_traj[:, 0] >= 0.5).astype(np.int32) if len(gate_traj) else np.array([], dtype=np.int32)
        gate_crossings = int(np.sum(np.abs(np.diff(g_above)))) if len(g_above) > 1 else 0

        return {
            "init_reg": init_reg,
            "init_power": float(init_powers[init_reg]),
            "power_traj": full_pow,
            "mouth_traj": full_mouth,
            "mouth_actions": mouth_actions,
            "mouth_scores": mouth_scores,
            "gate_traj": gate_traj,
            "first_gate_open_sample": first_gate_open_sample,
            "first_gate_open_tu": first_gate_open_tu,
            "gate_crossings": gate_crossings,
            "seq_push_traj": full_seq_push,
            "fatigue_traj": full_fatigue,
            "cue_max_gate": float(w_cue["max_gate"]),
            "roll_max_gate": float(w_roll["max_gate"]),
            "roll_max_refrac": float(w_roll["max_refrac"]),
            "roll_max_refrac_inh": float(w_roll["max_refrac_inh"]),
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
            "init_clamped_peak_unit_amp": init_clamped_peak_unit_amp,
            "init_clamped_reg_l2_norm": init_clamped_reg_l2_norm,
            "post_release_peak_unit_amp": float(w_roll["max_hidden_unit_amp"]),
            "post_release_peak_all_unit_amp": float(w_roll["max_all_unit_amp"]),
            "post_release_peak_reg_l2_norm": float(w_roll["max_reg_l2_norm"]),
            "gated_peak_unit_amp": float(w_roll["max_hidden_unit_amp_gated"]),
            "gated_peak_reg_l2_norm": float(w_roll["max_reg_l2_norm_gated"]),
            "post_release_rail_hits_all": int(w_roll["rail_hits_all"]),
            "post_release_rail_hits_hidden": int(w_roll["rail_hits_hidden"]),
        }


def score_mouth_trajectory(mouth_traj: np.ndarray, action_codes: np.ndarray) -> tuple[np.ndarray, np.ndarray]:
    phases = np.angle(mouth_traj)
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


def make_cues_and_actions(seed: int, n_cues: int, n_actions: int = 4, width: int = 16):
    rng = np.random.default_rng(seed + 50000)
    cues = rng.uniform(-math.pi, math.pi, size=(n_cues, width))
    actions = rng.uniform(-math.pi, math.pi, size=(n_actions, width))
    return cues, actions

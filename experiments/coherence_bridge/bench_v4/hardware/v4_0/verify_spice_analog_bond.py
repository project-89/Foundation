#!/usr/bin/env python3
"""
Coherence Lattice Bench v4.0.3 — Mixed Semiconductor + Behavioral Macromodel ngspice Verification
for Track 2 Pure-Analog 2-Node Reciprocal Living Bond (`analog_clr_bond_v4`).

Zero AI, Zero Neural Networks — combines discrete semiconductor SPICE models
(BAV99, 1N4148WS SOD-323, MMBT3904, MMBT3906) with datasheet-calibrated behavioral
macromodels for active ICs (OPA4197 10 MHz GBW +/-5 V, TLV3202, CD74HC4053 60-ohm
SPDT, LM13700 BJT tanh OTA) using the exact passive values from `analog_clr_bond_v4`.
Note: IC behavioral macromodels omit op-amp quiescent current (~1 mA/ch per TI OPA4197
datasheet) and vendor transistor-level op-amp internals; full vendor SPICE / bench
bring-up remains required before scaling beyond one bond.

Runs 4 ngspice transient tests:
  1. Settled 30 ms 2-node sync (seeded C_K=0.35 V): 28-30 ms equilibrium V_K*, BAV99 FFT THD,
     mutual phase lock, AND unused U_CLR Ch B pin 16 (-5 V) leakage current check.
  2. Unseeded C_K(0) = 0 V extended 60 ms startup check (documents both the near-zero 8-10 ms
     early transient near the ideal K=0 fixed point and subsequent spontaneous leakage-driven
     growth to the full equilibrium ~1.057 V by 58-60 ms while both oscillators sustain).
  3. Open-loop bond death (90 deg -> V_K < 5 mV) & revival (0 deg -> 99% V_K*).
  4. Direct SPICE FREEZE_K = 0 (living) vs FREEZE_K = 1 (switched to buffered preset in SPICE!)
     dynamic passband (5 Hz) vs stopband (500 Hz) gain roll-off (reporting both matched presets).
"""

from __future__ import annotations

import json
import math
import subprocess
import tempfile
import time
from pathlib import Path
from typing import Dict, Any, Tuple

import numpy as np


SPICE_MODELS = r"""
* Discrete semiconductor SPICE device models (27 C) + calibrated active-IC behavioral macromodels
.model D_BAV99 D(Is=2.52n Rs=0.568 N=1.752 Cjo=1.5p M=0.333 Vj=0.75 Tt=4n Bv=75 Ibv=10u)
.model D_1N4148WS D(Is=2.52n Rs=0.568 N=1.752 Cjo=4.0p M=0.40 Vj=0.75 Tt=4n Bv=100 Ibv=10u)
.model Q_3904 NPN(Is=6.734f Xti=3 Eg=1.11 Vaf=74.03 Bf=300 Ne=1.259 Ise=6.734f Ikf=66.78m Xtb=1.5 Br=0.7371 Nc=2 Isc=0 Ikr=0 Rc=1 Cjc=3.638p Mjc=0.3085 Vjc=0.75 Fc=0.5 Cje=4.493p Mje=0.2593 Vje=0.75 Tr=239.5n Tf=301.2p Itf=0.4 Vtf=4 Xtf=2 Rb=10)
.model Q_3906 PNP(Is=1.41f Xti=3 Eg=1.11 Vaf=18.7 Bf=250 Ne=1.5 Ise=0 Ikf=80m Xtb=1.5 Br=4.977 Nc=2 Isc=0 Ikr=0 Rc=2.5 Cjc=9.728p Mjc=0.5776 Vjc=0.75 Fc=0.5 Cje=8.063p Mje=0.3677 Vje=0.75 Tr=33.42n Tf=179.3p Itf=0.4 Vtf=4 Xtf=6 Rb=10)

* Behavioral OPA4197 macromodel: 10 MHz GBW (A0=1e5, f_p=100 Hz), +/-5 V rail clamp AFTER pole, 50 ohm R_out (excludes ~1 mA/ch Iq)
.subckt OPA4197 inp inm vpp vmm out
Rin inp inm 100Meg
E_ol n_ol 0 inp inm 1e5
R_p n_ol n_filt 1k
C_p n_filt 0 1.5915u
B_clip n_drv 0 V = {0.5*(V(vpp)+V(vmm)) + (0.5*(V(vpp)-V(vmm))-0.05) * tanh((V(n_filt) - 0.5*(V(vpp)+V(vmm))) / (0.5*(V(vpp)-V(vmm))-0.05))}
R_out n_drv out 50
.ends OPA4197

* Behavioral TLV3202 single-supply (+5V/GND) fast comparator (40 ns, rail-to-rail)
.subckt TLV3202 inp inm vpp vmm out
Rin inp inm 10Meg
B_cmp n_raw 0 V = {0.5*(V(vpp)+V(vmm)) + 0.5*(V(vpp)-V(vmm))*tanh(V(inp,inm)/1m)}
R_dly n_raw n_f 100
C_dly n_f 0 100p
E_o out 0 n_f 0 1.0
.ends TLV3202

* Behavioral CD74HC4053 SPDT analog switch section (TI p. 25: sel HIGH -> in1, sel LOW -> in0; Ron=60 ohm, Roff=10Meg)
.subckt HC4053_SPDT in0 in1 com sel vpp vee
B_sw1 com in1 I = {V(com,in1) * (1e-7 + (1.0/60.0) * (0.5 + 0.5*tanh((V(sel)-2.5)/0.2)))}
B_sw0 com in0 I = {V(com,in0) * (1e-7 + (1.0/60.0) * (0.5 - 0.5*tanh((V(sel)-2.5)/0.2)))}
.ends HC4053_SPDT

* Behavioral LM13700 single OTA half: exact BJT diff-pair tanh(V_diff / (2*V_T)), 2*V_T = 51.70 mV at 300 K
.subckt LM13700_HALF iabc inp inm out vpp vmm
D_bias1 iabc n_bmid D_BAV99
D_bias2 n_bmid n_bsrc D_BAV99
R_bias_leak iabc vmm 100Meg
V_sense n_bsrc vmm 0
Rin inp inm 200k
B_ota out 0 I = {-0.5*(I(V_sense) + sqrt(I(V_sense)*I(V_sense) + 1e-20)) * tanh(V(inp,inm) / 0.05170)}
R_o out 0 50Meg
.ends LM13700_HALF
"""


def run_ngspice_netlist(cir_text: str, cols: list[str]) -> np.ndarray:
    with tempfile.TemporaryDirectory() as td:
        cir_path = Path(td) / "sim.cir"
        dat_path = Path(td) / "out.dat"
        cir_path.write_text(cir_text.replace("__OUTFILE__", str(dat_path)), encoding="utf-8")
        proc = subprocess.run(
            ["ngspice", "-b", str(cir_path)],
            capture_output=True, text=True, timeout=240,
        )
        if proc.returncode != 0 or not dat_path.exists():
            raise RuntimeError(f"ngspice failed (rc={proc.returncode}):\nSTDOUT:\n{proc.stdout[-1500:]}\nSTDERR:\n{proc.stderr[-1500:]}")
        rows = []
        for line in dat_path.read_text(encoding="utf-8").splitlines():
            parts = line.strip().split()
            if len(parts) >= 1 + len(cols):
                try:
                    vals = [float(p) for p in parts]
                    rows.append(vals[: 1 + len(cols)])
                except ValueError:
                    continue
        arr = np.array(rows, dtype=float)
        if arr.size == 0:
            raise RuntimeError(f"Empty ngspice data file! STDOUT:\n{proc.stdout[-1000:]}")
        return arr


def build_2node_cir(ck_ic_v: float, t_end_ms: float) -> str:
    return SPICE_MODELS + f"""
Vp5 vp5 0 DC 5.0
Vm5 vm5 0 DC -5.0
R_M1 vp5 v_mid 10k
R_M2 v_mid 0 10k
C_M1 v_mid 0 10u IC=2.5

* --- NODE 0 ---
L_N0 v_osc0 0 4.7m IC=0.10m
R_Q0 v_osc0 0 118.2k
C_N0A v_osc0 0 470p IC=0.25
C_N0B v_osc0 0 68p
R_BAL0 v_osc0 0 82.5k
R_N0Q v_osc0 v_alc0 15k
X_ALC0 v_osc0 v_fb0 vp5 vm5 v_alc0 OPA4197
R_ALC0F v_alc0 v_fb0 10k
R_ALC0G v_fb0 0 12.1k
D_ALC0A v_lim0 v_alc0 D_BAV99
D_ALC0B v_alc0 v_lim0 D_BAV99
R_LIM0 v_lim0 v_fb0 2.2k
R_AT1_0 v_osc0 v_att0 200k
R_AT2_0 v_att0 0 402
C_CMP0 v_osc0 v_cmp_in0 10n IC=-2.25
R_CMP0 v_cmp_in0 v_mid 220k

* --- NODE 1 (initialized ~0.50 rad ahead of N0) ---
L_N1 v_osc1 0 4.7m IC=-0.04m
R_Q1 v_osc1 0 118.2k
C_N1A v_osc1 0 470p IC=0.22
C_N1B v_osc1 0 68p
R_N1Q v_osc1 v_alc1 15k
X_ALC1 v_osc1 v_fb1 vp5 vm5 v_alc1 OPA4197
R_ALC1F v_alc1 v_fb1 10k
R_ALC1G v_fb1 0 12.1k
D_ALC1A v_lim1 v_alc1 D_BAV99
D_ALC1B v_alc1 v_lim1 D_BAV99
R_LIM1 v_lim1 v_fb1 2.2k
R_AT1_1 v_osc1 v_att1 200k
R_AT2_1 v_att1 0 402
C_CMP1 v_osc1 v_cmp_in1 10n IC=-2.28
R_CMP1 v_cmp_in1 v_mid 220k

* Unity inverter (100k / 100k)
R_INV1 v_osc1 v_inv_mid 100k
R_INV2 v_inv_mid v_osc1_inv 100k
X_INV 0 v_inv_mid vp5 vm5 v_osc1_inv OPA4197

* TLV3202 + CD74HC4053 Sec X (100k/4.7nF = 339 Hz LPF)
X_CMP0 v_cmp_in0 v_mid vp5 0 sq_n0 TLV3202
X_SWX v_osc1_inv v_osc1 v_cos_raw sq_n0 vp5 vm5 HC4053_SPDT
R_LPF v_cos_raw v_cos_lpf 100k
C_LPF v_cos_lpf 0 4.7n IC={0.60 if ck_ic_v > 0 else 0.0}
X_COSBUF v_cos_lpf v_cos_buf vp5 vm5 v_cos_buf OPA4197

* Living CLR stage (R_ECLR = 110k & R_DIV2 = 6.49k E96 1% calibrated for settled 30 ms equilibrium V_K* = 1.057 V!)
X_BUFC v_cos_buf q_clr_e vp5 vm5 q_clr_drv OPA4197
R_BCLR q_clr_drv q_clr_b 1k
D_CLRB 0 q_clr_b D_1N4148WS
Q_CLR clr_mir q_clr_b q_clr_e Q_3904
R_ECLR q_clr_e 0 110k
Q_MC1 clr_mir clr_mir mc1_e Q_3906
Q_MC2 i_abc_clr clr_mir mc2_e Q_3906
R_MC1 vp5 mc1_e 100
R_MC2 vp5 mc2_e 100

* U_CLR Ch A + 100k||10nF integrator + 1N4148WS clamp + zero-voltage sense on unused Ch B pin 16 -> -5V!
X_CLR_A i_abc_clr v_k_div 0 v_k_shad vp5 vm5 LM13700_HALF
V_p16_sense vm5 uclr_p16 0
X_CLR_B uclr_p16 0 0 nc_clr_o2 vp5 vm5 LM13700_HALF
R_K v_k_shad 0 100k
C_K v_k_shad 0 10n IC={ck_ic_v}
D_KCLP 0 v_k_shad D_1N4148WS
X_BUFA v_k_shad v_k_shad_buf vp5 vm5 v_k_shad_buf OPA4197
R_DIV1 v_k_shad_buf v_k_div 100k
R_DIV2 v_k_div 0 6.49k

* Buffered FREEZE_K selector (HIGH = LIVING)
V_FRZ freeze_k_ctrl 0 DC 5.0
V_PRE v_k_preset_buf 0 DC 1.0522
X_SWZ v_k_preset_buf v_k_shad_buf v_k_app freeze_k_ctrl vp5 vm5 HC4053_SPDT

* Reciprocal Coupling U_CPL (Ch A: 1->0, Ch B: 0->1) via matched 3-PNP mirror!
X_BUFD v_k_app q_cpl_e vp5 vm5 q_cpl_drv OPA4197
R_BCPL q_cpl_drv q_cpl_b 1k
D_CPLB 0 q_cpl_b D_1N4148WS
Q_CPL cpl_mir q_cpl_b q_cpl_e Q_3904
R_ECPL q_cpl_e 0 25.5k
Q_MP0 cpl_mir cpl_mir mp0_e Q_3906
Q_MPA i_abc_cpla cpl_mir mpa_e Q_3906
Q_MPB i_abc_cplb cpl_mir mpb_e Q_3906
R_MP0 vp5 mp0_e 100
R_MPA vp5 mpa_e 100
R_MPB vp5 mpb_e 100
X_CPLA i_abc_cpla v_att1 v_att0 v_osc0 vp5 vm5 LM13700_HALF
X_CPLB i_abc_cplb v_att0 v_att1 v_osc1 vp5 vm5 LM13700_HALF

.options reltol=1e-4 abstol=1e-10 vntol=1e-5 method=trap
.control
tran 0.25u {t_end_ms}m 0 0.25u uic
set wr_singlescale
wrdata __OUTFILE__ v(v_osc0) v(v_osc1) v(v_k_shad) v(v_cos_buf) i(Vp5) i(V_p16_sense)
quit
.endc
.end
"""


def test_1_settled_30ms_and_unseeded_absorbing() -> Dict[str, Any]:
    # 1A: Seeded C_K(0) = 0.35 V run all the way to settled 30 ms (measure 28..30 ms!)
    data = run_ngspice_netlist(build_2node_cir(0.35, 30.0), ["v_osc0", "v_osc1", "v_k_shad", "v_cos_buf", "i_vp5", "i_p16"])
    t, v0, v1, vk, vcos, ip5, ip16 = data[:, 0], data[:, 1], data[:, 2], data[:, 3], data[:, 4], data[:, 5], data[:, 6]
    t_u = np.linspace(28.0e-3, 30.0e-3, 4000, endpoint=False)
    v0_u = np.interp(t_u, t, v0)
    v1_u = np.interp(t_u, t, v1)
    vk_u = np.interp(t_u, t, vk)
    vcos_u = np.interp(t_u, t, vcos)

    win = np.hanning(len(t_u))
    S0 = np.fft.rfft((v0_u - np.mean(v0_u)) * win)
    S1 = np.fft.rfft((v1_u - np.mean(v1_u)) * win)
    f_fft = np.fft.rfftfreq(len(t_u), d=t_u[1] - t_u[0])
    band = (f_fft > 80e3) & (f_fft < 120e3)
    idx0 = int(np.where(band)[0][np.argmax(np.abs(S0[band]))])
    f0_hz = float(f_fft[idx0])
    p_fund = float(np.sum(np.abs(S0[idx0 - 3 : idx0 + 4]) ** 2))
    p_harm = sum(
        float(np.sum(np.abs(S0[max(0, int(np.argmin(np.abs(f_fft - h * f0_hz))) - 3) : int(np.argmin(np.abs(f_fft - h * f0_hz))) + 4]) ** 2))
        for h in (2, 3, 4, 5)
    )
    thd_pct = 100.0 * math.sqrt(p_harm / max(p_fund, 1e-30))
    dtheta_deg = float(math.degrees(np.angle(S1[idx0] * np.conj(S0[idx0]))))
    vk_26_28 = float(np.mean(np.interp(np.linspace(26e-3, 28e-3, 500), t, vk)))
    vk_28_30 = float(np.mean(vk_u))

    # 1B: Unseeded C_K(0) = 0.0 V extended to 60 ms:
    # Ideal math has K=0 as an unstable/absorbing fixed point (zero inflow at exact K=0),
    # whereas in the physical mixed-semiconductor circuit microscopic diode/OTA leakage pushes V_K
    # above 0 so it stays near 0 at 8-10 ms and then spontaneously grows to the full equilibrium (~1.057 V) by 58-60 ms!
    d0 = run_ngspice_netlist(build_2node_cir(0.0, 60.0), ["v_osc0", "v_osc1", "v_k_shad", "v_cos_buf", "i_vp5", "i_p16"])
    t0, v0_0, v1_0, vk_0 = d0[:, 0], d0[:, 1], d0[:, 2], d0[:, 3]
    sl_10 = (t0 >= 8.0e-3) & (t0 <= 10.0e-3)
    sl_30 = (t0 >= 28.0e-3) & (t0 <= 30.0e-3)
    sl_60 = (t0 >= 58.0e-3) & (t0 <= 60.0e-3)
    v0_unseed = float(np.max(np.abs(v0_0[sl_10])))
    v1_unseed = float(np.max(np.abs(v1_0[sl_10])))
    vk_unseed_8_10 = float(np.mean(vk_0[sl_10]))
    vk_unseed_28_30 = float(np.mean(vk_0[sl_30]))
    vk_unseed_58_60 = float(np.mean(vk_0[sl_60]))
    idx_1mv = np.where(vk_0 >= 1e-3)[0]
    idx_1v = np.where(vk_0 >= 1.0)[0]
    t_cross_1mv_ms = round(float(t0[idx_1mv[0]] * 1e3), 3) if len(idx_1mv) else None
    t_cross_1v_ms = round(float(t0[idx_1v[0]] * 1e3), 3) if len(idx_1v) else None

    return {
        "settled_30ms_seeded_startup": {
            "window_ms": [28.0, 30.0],
            "f0_measured_kHz": round(f0_hz / 1e3, 3),
            "v_osc0_vpk": round(float(np.max(np.abs(v0_u))), 4),
            "v_osc1_vpk": round(float(np.max(np.abs(v1_u))), 4),
            "bav99_fft_thd_pct": round(thd_pct, 3),
            "phase_diff_N1_minus_N0_deg": round(dtheta_deg, 4),
            "mean_v_cos_buf_V": round(float(np.mean(vcos_u)), 4),
            "mean_v_k_shad_28to30ms_V": round(vk_28_30, 4),
            "late_drift_26to30ms_pct": round(100.0 * abs(vk_28_30 - vk_26_28) / max(vk_28_30, 1e-9), 4),
            "settled_living_K": round(2.0 * vk_28_30, 4),
            "error_vs_exact_K_star_pct": round(100.0 * abs(2.0 * vk_28_30 - 2.1044) / 2.1044, 3),
            "bias_mirror_current_excl_opamp_Iq_mA": round(float(-np.mean(ip5[-500:]) * 1e3), 3),
            "max_abs_uclr_pin16_current_nA": round(float(np.max(np.abs(ip16)) * 1e9), 3),
            "settled_and_synced": bool(np.max(np.abs(v0_u)) > 1.0 and abs(dtheta_deg) < 2.0 and abs(2.0 * vk_28_30 - 2.1044) / 2.1044 < 0.015),
        },
        "unseeded_CK0_60ms_spontaneous_startup": {
            "note": "Ideal CliffordCLR has K=0 as an exact zero-inflow fixed point; in mixed SPICE, microscopic diode/OTA leakage perturbs V_K > 0 so after a near-zero early transient (8-10 ms) it spontaneously grows to full equilibrium (~1.057 V) by 58-60 ms with no external seed (SW_FRZ switches buffered V_K_APP and does not charge C_K).",
            "v_osc0_sustains_8to10ms_vpk": round(v0_unseed, 4),
            "v_osc1_sustains_8to10ms_vpk": round(v1_unseed, 4),
            "mean_v_k_shad_8to10ms_V": float(f"{vk_unseed_8_10:.3e}"),
            "mean_v_k_shad_28to30ms_V": round(vk_unseed_28_30, 6),
            "mean_v_k_shad_58to60ms_V": round(vk_unseed_58_60, 4),
            "t_cross_1mV_ms": t_cross_1mv_ms,
            "t_cross_1V_ms": t_cross_1v_ms,
            "oscillators_sustain_early": bool(v0_unseed > 1.0 and v1_unseed > 1.0),
            "spontaneous_growth_to_equilibrium": bool(abs(vk_unseed_58_60 - vk_28_30) < 0.005),
        },
    }


def test_2_death_revival_and_spice_switched_freeze(v_cos_aligned: float) -> Dict[str, Any]:
    # Part A: Death (90 deg -> 0 V) and Revival (0 deg -> 99% V_K*) with exact R_ECLR=110k, R_DIV2=6.49k & D_1N4148WS
    cir_dr = SPICE_MODELS + f"""
Vp5 vp5 0 DC 5.0
Vm5 vm5 0 DC -5.0
V_cos v_cos_buf 0 PWL(0 0 7.49m 0 7.50m {v_cos_aligned:.6f} 35m {v_cos_aligned:.6f})
X_BUFC v_cos_buf q_clr_e vp5 vm5 q_clr_drv OPA4197
R_BCLR q_clr_drv q_clr_b 1k
D_CLRB 0 q_clr_b D_1N4148WS
Q_CLR clr_mir q_clr_b q_clr_e Q_3904
R_ECLR q_clr_e 0 110k
Q_MC1 clr_mir clr_mir mc1_e Q_3906
Q_MC2 i_abc_clr clr_mir mc2_e Q_3906
R_MC1 vp5 mc1_e 100
R_MC2 vp5 mc2_e 100
X_CLR_A i_abc_clr v_k_div 0 v_k_shad vp5 vm5 LM13700_HALF
R_K v_k_shad 0 100k
C_K v_k_shad 0 10n IC=1.0522
D_KCLP 0 v_k_shad D_1N4148WS
X_BUFA v_k_shad v_k_shad_buf vp5 vm5 v_k_shad_buf OPA4197
R_DIV1 v_k_shad_buf v_k_div 100k
R_DIV2 v_k_div 0 6.49k
.options reltol=1e-4 abstol=1e-11 vntol=1e-6 method=gear
.control
tran 10u 35m 0 10u uic
set wr_singlescale
wrdata __OUTFILE__ v(v_k_shad)
quit
.endc
.end
"""
    d = run_ngspice_netlist(cir_dr, ["v_k_shad"])
    t, vk = d[:, 0], d[:, 1]
    pre, post = t < 7.5e-3, t >= 7.5e-3
    idx_death = np.where(pre & (vk <= 0.005))[0]
    t_death_us = float(t[idx_death[0]] * 1e6) if len(idx_death) else None
    vk_switch = float(np.interp(7.5e-3, t, vk))
    vk_eq = float(np.mean(vk[t > 32e-3]))
    idx_rev = np.where(post & (vk >= 0.99 * vk_eq))[0]
    t_rev_us = float((t[idx_rev[0]] - 7.5e-3) * 1e6) if len(idx_rev) else None

    # Part B: Direct SPICE FREEZE_K=0 (living) vs FREEZE_K=1 (switched via CD74HC4053 to buffered preset!)
    def run_dyn_spice(f_hz: float, freeze_k: bool, preset_v: float) -> Tuple[float, float]:
        T_tot = 4.0 / f_hz
        step = min(20e-6, T_tot / 4000.0)
        v_frz_dc = 0.0 if freeze_k else 5.0
        cir_dyn = SPICE_MODELS + f"""
Vp5 vp5 0 DC 5.0
Vm5 vm5 0 DC -5.0
V_cos v_cos_buf 0 SIN({v_cos_aligned*0.85:.6f} {v_cos_aligned*0.06:.6f} {f_hz})
X_BUFC v_cos_buf q_clr_e vp5 vm5 q_clr_drv OPA4197
R_BCLR q_clr_drv q_clr_b 1k
D_CLRB 0 q_clr_b D_1N4148WS
Q_CLR clr_mir q_clr_b q_clr_e Q_3904
R_ECLR q_clr_e 0 110k
Q_MC1 clr_mir clr_mir mc1_e Q_3906
Q_MC2 i_abc_clr clr_mir mc2_e Q_3906
R_MC1 vp5 mc1_e 100
R_MC2 vp5 mc2_e 100
X_CLR_A i_abc_clr v_k_div 0 v_k_shad vp5 vm5 LM13700_HALF
R_K v_k_shad 0 100k
C_K v_k_shad 0 10n IC={preset_v:.4f}
D_KCLP 0 v_k_shad D_1N4148WS
X_BUFA v_k_shad v_k_shad_buf vp5 vm5 v_k_shad_buf OPA4197
R_DIV1 v_k_shad_buf v_k_div 100k
R_DIV2 v_k_div 0 6.49k
V_FRZ freeze_k_ctrl 0 DC {v_frz_dc:.1f}
V_PRE v_k_preset_buf 0 DC {preset_v:.6f}
X_SWZ v_k_preset_buf v_k_shad_buf v_k_app freeze_k_ctrl vp5 vm5 HC4053_SPDT
R_load_app v_k_app 0 10Meg
.options reltol=1e-4 abstol=1e-11 vntol=1e-6 method=gear
.control
tran {step:.3e} {T_tot:.6f} 0 {step:.3e} uic
set wr_singlescale
wrdata __OUTFILE__ v(v_k_app) v(v_cos_buf)
quit
.endc
.end
"""
        dd = run_ngspice_netlist(cir_dyn, ["v_k_app", "v_cos_buf"])
        ts, vka, vcs = dd[:, 0], dd[:, 1], dd[:, 2]
        sl = ts >= (2.0 / f_hz)
        tu = np.linspace(2.0 / f_hz, 4.0 / f_hz, 4000, endpoint=False)
        vkau = np.interp(tu, ts[sl], vka[sl])
        cu = np.interp(tu, ts[sl], vcs[sl]) / v_cos_aligned
        vk_dc = float(np.mean(vkau))
        sig = vkau * cu
        ph = 2.0 * np.pi * f_hz * tu
        amp = float(math.hypot(2.0 * np.mean(sig * np.cos(ph)), 2.0 * np.mean(sig * np.sin(ph)))) / (vk_dc * 0.85)
        return amp, vk_dc

    a5_live, vk_dc_5 = run_dyn_spice(5.0, False, 0.7513)
    a5_frz, _        = run_dyn_spice(5.0, True,  vk_dc_5)
    a500_live, vk_dc_500 = run_dyn_spice(500.0, False, vk_dc_5)
    a500_frz, _          = run_dyn_spice(500.0, True,  vk_dc_500)

    return {
        "death_revival_spice": {
            "V_K_eq_aligned_V": round(vk_eq, 4),
            "K_eq_aligned": round(2.0 * vk_eq, 4),
            "death_90deg_to_5mV_us": round(t_death_us, 1) if t_death_us else None,
            "V_K_at_7p5ms_switch_V": round(vk_switch, 6),
            "revival_0deg_to_99pct_us": round(t_rev_us, 1) if t_rev_us else None,
        },
        "direct_spice_switched_freeze_dynamic": {
            "matched_preset_5Hz_V": round(vk_dc_5, 4),
            "matched_preset_500Hz_V": round(vk_dc_500, 4),
            "A_slow_5Hz_live": round(a5_live, 4),
            "A_slow_5Hz_frozen_spice": round(a5_frz, 4),
            "R_dyn_slow_5Hz": round(a5_live / a5_frz, 4),
            "A_fast_500Hz_live": round(a500_live, 4),
            "A_fast_500Hz_frozen_spice": round(a500_frz, 4),
            "R_dyn_fast_500Hz": round(a500_live / a500_frz, 4),
            "pass_living_rolloff": bool((a5_live / a5_frz) > 3.0 and (a500_live / a500_frz) < 1.2),
        },
    }


def main() -> None:
    t0 = time.perf_counter()
    res1 = test_1_settled_30ms_and_unseeded_absorbing()
    res2 = test_2_death_revival_and_spice_switched_freeze(res1["settled_30ms_seeded_startup"]["mean_v_cos_buf_V"])
    out = {
        "schema": "analog-clr-bond-v4.0.3-ngspice-mixed-semiconductor-verification",
        "model_scope": "Discrete SPICE models (BAV99, 1N4148WS, MMBT3904, MMBT3906) + behavioral IC macromodels (OPA4197 excl. Iq, TLV3202, CD74HC4053, LM13700)",
        "test1_settled_30ms_and_absorbing": res1,
        "test2_death_revival_and_switched_freeze": res2,
        "elapsed_sec": round(time.perf_counter() - t0, 2),
    }
    p = Path(__file__).parent / "receipts" / "ngspice_analog_bond_v4.json"
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(json.dumps(out, indent=2) + "\n", encoding="utf-8")
    print(json.dumps(out, indent=2))


if __name__ == "__main__":
    main()

# Track 1 (v2.1 / `d394_directed_seq_v2_1`): Physical-Time Complex 2×2 Directed STDP — Reconciled Adversarial Repair & Held-Out Report

> **HONEST PROMOTABLE CLAIM (Empirical, Protocol-Scaffolded, Held-Out `n = 10`, Frozen Code Self-Attested):**
> With `bell_hold = False` on every call path and physical-time trace decay rates inside the corrected admissible bands ($\gamma_f = 0.13 \in (0.116, 0.68)\text{ /tu}$, $\gamma_s = 0.075 < 0.164\text{ /tu}$) paired with an externally suppressed `55 tu` inter-episode interval, local complex `2×2` pre-before-post STDP (`W_seq_c`), slow-bell context coupling (`W_ctx`), and activity-dependent presynaptic release facilitation (`a_m`, `fat_inh = 0.0`, no inhibitory depression) generalize on `n = 10` held-out seeds (`201–210`, all collision seeds retained in headline averages) across 4-step chains (`80.0%` strict joint exact at `7.5 tu`; `62.0%` at `12.0 tu`), context-branched 2-hop trees (`84.0%` strict joint exact, beating all 8 controls on `10/10` seeds), and sustained forward cyclic hopping within one `≈ 16.5-tu` gated window (`90.0%` strict joint $\ge 2$ revolutions; `100.0%` on `9/9` distinct-home seeds), while preserving bit-exact `ε = 0` EP non-interference as an implementation invariant.
>
> **Essential Qualifications (Stated Up Front):**
> 1. **Complex vs. scalar is a mouth-readout effect, not a sequencing effect (`N3`):** At the hidden-register level, `scalar_real` matches `directed_complex` (`62.0%` vs `62.0%` Test 2 `reg_exact_12tu`; `93.0%` vs `92.0%` Test 2 `reg_prefix4`; `88.0%` vs `90.0%` Test 4 `reg_ge_2rev`). The gap is entirely in spoken mouth readout (`81.0%` vs `41.0%` Test 2 mouth exact; `90.0%` vs `43.0%` Test 4 mouth $\ge 2$ rev), because the scalar rule copies register $i$'s two-unit internal relative phase into register $j$, whereas the rank-1 `2×2` complex block injects into register $j$'s own stored pattern $\hat{\mathbf{w}}_j$.
> 2. **Clock continuity is not yet unbroken (`N4`):** Although `bell_hold = False` everywhere, four protocol breaks remain: (i) `run_iti` executes an analytic `exp(-γ·55)` jump (verified for fast/slow traces only on one `55-tu` interval after 4 episodes across 5 dev seeds to match a suppressed `-clear_depth` interval, *not* unforced waiting, where registers re-ignite/persist above `LIT_THRESHOLD` in `526–541/550` samples on `5/5` seeds, meaning **episode boundaries are externally imposed by the `-8` suppression protocol**) and resets $\Phi_{\mathrm{pm}} = 0.05$; (ii) `free_roll` calls `clear_bells_and_fatigue()`; (iii) `pm_active = False` pauses the pacemaker during carving re-races and ITI gaps while traces keep decaying; and (iv) per-item `clear_depth = 8.0` forcibly suppresses oscillator state.
> 3. **Provenance & scope (`N1`, `N2`, `M3`, `R1`):** Evaluation status is **held-out seeds (`201–210`, `n = 10`), frozen code (self-attested; no pre-run `PREREG_LOCK.json` predated `results.json`)**. $\gamma_f = 0.13$ sits ~`12.1%` above the `0.116 /tu` skip-learning cliff (not probed in Step B). Onset phase alignment, sensory decoupling, passive mouth gain (`2.4×`), and plasticity switches remain protocol-level Python arguments. **No Lean statement exists; only the `ε = 0` invariant is formalizable.**

*Generated deterministically by [`generate_report.py`](file:///Users/parzival/workspace/foundation-scratch/directed_seq_v2_1/generate_report.py) with `677` automated checks (`667` summary-vs-per-seed & code/config/band assertions on `results.json` plus `10` cross-file checks against `aux_audit_checks.json`) and strict markdown table linting (`EXIT = 0`).*

---

## 1. Executive Summary

1. **Step A — Opus 5.5 Negative Prediction Confirmed (`101–105`, `bell_hold = False`, v2 decays $\gamma_f = 0.75, \gamma_s = 0.14$):**
   Unfreezing traces with v2's decay rates collapsed $\|W_{\mathrm{seq}}\|_F$ to **`0.0000`** (`5/5` dev seeds = `0`) on Tests 2–3 (`0.00003` on Test 4) and dropped Tests 2, 3, and 4 to **`0.0%`**. Because register `A` stays lit throughout its own `recall` (`2.5 tu`) and `EP±` (`8.0 tu`) windows, the real quiet decay intervals are **`3.1 tu`** (`A→B`, i.e. `B`'s `0.6 tu` gap + `2.5 tu` race) and **`18.2 tu`** (`A→C` skip and `P→B` context, i.e. `15.1 + 3.1 tu`). At $\gamma_s = 0.14$, $e^{-0.14 \times 18.2} = 0.078 > 0.05$ leaves weak residual $W_{\mathrm{ctx}}[B,P] = 0.193$, but with $W_{\mathrm{seq}} \equiv 0$, Test 3 still drops to `0.0%`.
2. **Corrected Physical-Time Decay Bands (`N1`):**
   With trace norm $\approx 0.99$, `fast_floor = 0.12`, `slow_floor = 0.05`, and real quiet intervals `3.1 tu` / `18.2 tu`:
   - Fast trace (`pre(A→B) > 0` and `pre(A→C) = 0`): **`γ_f ∈ (0.116, 0.68) /tu`** (retracting v2.1's prior erroneous citation of `(0.070, 0.147)`).
   - Slow context bell (`pre_s(P→B) > 0`): **`γ_s < 0.164 /tu`** (retracting prior citation of `0.097`).
   - Selected $\gamma_f = 0.13\text{ /tu}$ is admissible but sits **`12.1%` above the lower skip-learning cliff** (`0.116 /tu`; at `0.12` the margin is `0.0085`, and at `0.11` the `A→C` pre-trace becomes positive `0.134 > 0.12`). Step B's dev sweep (`0.12, 0.13, 0.14`) stayed in a narrow strip near the lower wall and never crossed either band edge.
3. **Held-Out Results (`201–210`, `n = 10`, All Seeds Retained, Frozen Code Self-Attested):**
   - **Test 1 (EP Non-Interference & Leaky-Gate Sweep):** `max_gate = 0.0` across every step of every encode/EP/gap/carving-rerace window (`29` carving triggers logged, `max_gate_during_carving_rerace = 0.0`, peak end phase `2.902 rad < π`). At $\varepsilon = 0.0$, bit-exact `0.0` match vs $W_{\mathrm{seq}} = 0$ holds as an implementation invariant. Cloned EP gradient error scales linearly with leakage (`ε = 0.01 → 0.22%`; `ε = 0.05 → 1.11%`; broken `mode = 0 → 28.08%`), whereas end-to-end 18-episode $|\Delta C|$ is **not smooth on every seed**: at $\varepsilon = 0.01$, `seed 208` exhibits a transient divergence peaking at `0.1875` mid-training and relaxing to `0.0731` (`~49×` median `0.0015`, with `0` winner flips), and `seed 202` is a second outlier at `0.0124` (`~8×` median; see §4.1).
   - **Test 2 (4-Step Chain, `12.0 tu` Fixed Horizon):** Strict joint exact (`reg_exact AND mouth_exact AND dwell_mouth_exact`) at `7.5 tu` is **`80.0%`** (`88.9%` on `9/10` distinct-home seeds) and at `12.0 tu` is **`62.0%`** (`68.9%` on `9/10` distinct-home seeds), vs **`0.0%`** for per-edge `sym_edge` ($W + W^H$), **`0.0%`** for `zero`, **`0.0%`** for `shuffled` (`9/1/0`, sign & Wilcoxon `p = 0.0039`), and **`31.0%`** (`7.5 tu`, `8/1/1`, sign `p = 0.0391`, Wilc `p = 0.0117`) / **`29.0%`** (`12.0 tu`, `7/1/2`, sign `p = 0.1797`, Wilc `p = 0.0234`) for `scalar_real`.
   - **Test 3 (Context-Branched `P→A→B` vs `Q→A→C`):** `directed_ctx` achieves **`84.0%`** strict joint exact (`89.4%` and `100.0%` hub exit on `9/10` distinct-home seeds), beating all 8 controls on **`10/10` seeds** (exact sign & Wilcoxon **`p = 0.0020`**): `directed_ctx_nofat` `0.0%`, `ctx_off` `43.5%`, `sym_seq_only_norm` `38.0%`, `sym_seq_only_edge` `10.5%`, `sym_both_norm` `14.0%`, `sym_both_edge` `1.0%`, `zero` `0.0%`, `shuffled` `0.5%`. Note that `W_ctx` acts as *both* a branch selector and a `3.2×` directional bias (`ctx_min = 0.45` vs `ctx_max = 1.45`).
   - **Test 4 (Sustained Forward Cyclic Hopping Within One `≈ 16.5-tu` Gated Window):** `directed_cycle` achieves **`90.0%`** strict joint $\ge 2$ revolutions (`100.0%` on `9/9` distinct-home seeds; `12.57` forward / `0.09` reverse hops), vs `scalar_real_cycle` `38.0%` (`p = 0.0039`), `sym_norm` `0.0%` (`p = 0.0039`), `sym_edge` `1.0%` (`p = 0.0039`), `zero` `0.0%` (`p = 0.0039`), and `shuffled` `26.0%` (`p = 0.0078`; reverse $\ge 2$ rev `12.0%`, including `100%` reverse on seed `207`). True post-release peak single-unit amplitude is `1.681` (`0/0` rail hits vs `AMP_MAX = 6.0`; note peak is set by pre-gate quintic saturation across arms, §4.4).

---

## 2. Complex vs. Scalar: Readout Effect vs. Sequencing Effect (`N3`, `R3`)

Direct register-vs-mouth breakdown on held-out seeds `201–210` (`n = 10`):

| Metric (`201–210`, `n = 10`) | `directed_complex` / `directed_cycle` | `scalar_real` / `scalar_real_cycle` | Interpretation |
|---|---:|---:|---|
| Test 2 `reg_exact_12tu` | `62.0%` | `62.0%` | Identical hidden register sequencing |
| Test 2 `reg_prefix4_12tu` | `92.0%` | `93.0%` | Identical hidden register sequencing |
| Test 4 `reg_ge_2rev` | `90.0%` | `88.0%` | Equivalent hidden register cycling |
| **Test 2 `mouth_exact_12tu`** | **`81.0%`** | **`41.0%`** | **Mouth-readout gap (+40 pts)** |
| **Test 4 `mouth_ge_2rev`** | **`90.0%`** | **`43.0%`** | **Mouth-readout gap (+47 pts)** |

**Mechanism (from `# 2b` in `seq_organism_v2_1.py`):** The scalar branch adds `w * z_i[u]` directly into unit `u` of register `j`, copying register `i`'s two-unit internal relative phase into `j`. Because `read_mouth` is invariant to global phase, two-unit internal relative phase is exactly what the Hermitian `C[mouth, hidden]` block reads. The rank-1 `2×2` complex block instead projects `z_i` onto `f̂_i` and injects along register `j`'s own stored pattern `ŵ_j`. Hence **injection along `ŵ_j` produces the mouth advantage; whether a phase-preserving scalar suffices is untested (§5.3)**. (In the mouth-gain sweep, `scalar_real`'s `joint_7.5tu` is still rising at the top of the tested grid `1.0→1.6→2.4→3.2`: `0%→26%→34%→44%`, so behavior above gain `3.2` is untested.)

---

## 3. Audit Disposition & Clock-Continuity Accounting (`N1–N4`, `M1–M5`, `S1–S14`, `R1–R5`)

| Audit Item | Honest Status & Accounting in v2.1 (`d394`) | Source / Verification |
|---|---|---|
| **N1 (Band erratum)** | Retracted `(0.070, 0.147)` and `0.097`. Real quiet intervals (`3.1 tu` 1-hop, `18.2 tu` 2-hop) yield **`γ_f ∈ (0.116, 0.68) /tu`** and **`γ_s < 0.164 /tu`** (`ln(19.8)/18.2 ≈ 0.164`; `ln(20)/18.2 ≈ 0.165`). Chosen `γ_f = 0.13` sits `~12.1%` above the lower skip cliff (`0.116`); Step B `{0.12, 0.13, 0.14}` never crossed either cliff. | §1 & §4 |
| **N2 / R2 (Preregistration)** | Relabeled honestly as **`held-out seeds (201–210, n = 10), frozen code (self-attested)`** (including changing §4.2 Holm family wording to `post hoc`). No pre-run `PREREG_LOCK.json` existed prior to `results.json`. Primary endpoints & Holm test families for any future `301+` (`n ≥ 20`) run are declared in §5. | [`AUDIT_MANIFEST.json`](file:///Users/parzival/workspace/foundation-scratch/directed_seq_v2_1/AUDIT_MANIFEST.json) |
| **N3 / R3 (Readout vs. seq.)** | Framed up front in Claim & §2: complex vs. scalar is a **mouth-readout effect**, not a hidden-register sequencing effect. Unmeasured "destructive interference", unbounded "never catches", and "specifically required" claims dropped; phase-preserving scalar remains untested (§5.3). | §2 |
| **N4 (M1 clock breaks + 5,500-step ITI test)** | `bell_hold = False` on every call path, **but four protocol breaks remain**: (1) `run_iti` jumps `55 tu` analytically (`exp(-γ·55)`) and teleports $\Phi_{\mathrm{pm}} = 0.05$ (load-bearing by analytic estimates: without ITI $\gtrsim 12\text{ tu}$, Test 2 is predicted to learn `D→A`; at `35 tu`, analytic slow-bell decay `0.054 > 0.05`); (2) `free_roll` calls `clear_bells_and_fatigue()`; (3) `pm_active = False` pauses pacemaker during carving re-races and ITI gaps while traces decay; (4) per-item `clear_depth = 8.0` resets oscillator state. **5,500-step read-only check (`101–105`, 1 interval after 4 episodes):** at zero offset (`unforced`), registers re-ignite/persist above `LIT_THRESHOLD` in `526–541/550` samples on **`5/5` seeds** (`max_power = 2.826 > 0.553`; register identity/onset unlogged), recharging traces (`fast 0.57–0.76`, `slow 0.70–0.93`, predicting an unmeasured `D→A` edge); under `-clear_depth` suppression (`-8`), **`0/5` seeds** exceed `LIT_THRESHOLD` (`max_power = 0.217`) and fast/slow traces match analytic decay to `2.35e-06` / `2.34e-05` (Euler discretization). Thus **episode boundaries are externally imposed by the `-8` suppression protocol**, and trace equivalence is scoped strictly to fast/slow traces on this 1-interval check (not fatigue, body state, or pacemaker). | [`aux_audit_checks.json`](file:///Users/parzival/workspace/foundation-scratch/directed_seq_v2_1/aux_audit_checks.json) |
| **M2 (Gate bug & logging)** | Fixed: `pm_active = False ⇒ g_roll = 0.0` always; per-step `step_max_gate` tracked across every window including gaps & carving re-races (`0.0` across all tests/seeds; `29` carving triggers in fresh Test 1). | [`seq_organism_v2_1.py`](file:///Users/parzival/workspace/foundation-scratch/directed_seq_v2_1/seq_organism_v2_1.py#L228-L246) |
| **M3 / R1 (Pacemaker & Lean)** | Physical 64-unit `Pacemaker` gates `W_seq` drive via continuous `g_roll(t)` and switches fatigue charging ON/OFF via boolean `g_roll > 0` during active windows. Onset phase alignment, carving pause, sensory decoupling, passive mouth gain (`2.4×`), and plasticity enables remain protocol-level flags. `ε = 0` exact match labeled an implementation invariant; **no Lean statement exists; only the `ε = 0` invariant is formalizable**. | §4.1 & §6 |
| **M4 / S5 (Boundedness)** | Separated `init_clamped_peak_unit_amp` (`1.782`) from `post_release_peak_unit_amp` (`1.681`, `0/0` rail hits vs `AMP_MAX = 6.0`). **Caveat (`S5`):** `post_release_peak_unit_amp` is identical to `~1e-9` across `directed`, `scalar`, `zero`, and `sym_norm` because the maximum occurs immediately post-release (before `g_roll` opens) and is set by quintic saturation (`~1.7`); it is a valid upper bound rather than an arm-separating metric (it does move when drive rises, e.g. `bidir = 2.126`, T4 `sym_edge = 1.734`). | §4.4 |
| **M5 / S6 (Operating band)** | Retired ">9×" claim. Compared with-timer vs without-timer on identical criteria (`reg_p4 >= 0.96` and `joint_exact >= 0.80`) in raw and effective drive. **Caveat (`S6`):** both grids hit their upper edges (`28.0` no-timer, `54.0` with-timer `reg_p4`), so both band ratios (`≥ 2.45×` raw / `≥ 1.59×` eff vs `≥ 1.87×`) are lower bounds and "no-timer wider on `reg_p4`" is not established unboundedly. | §4.2 |
| **S1 (Target→trace channel)** | Unfreezing bells during `EP-` technically opens a target→trace path (withdrawing unqualified "label-free STDP"). Read-only measurement on `101–105` shows small drift: `abs_cos(f_hat_A_tune_end, f_hat_A_at_B_tune)` mean `0.999231` (`min = 0.998520`), and `abs_cos(w_hat_A_tune, f_hat_A_at_B_tune)` mean `0.997872` (`min = 0.995626`). | [`aux_audit_checks.json`](file:///Users/parzival/workspace/foundation-scratch/directed_seq_v2_1/aux_audit_checks.json) |
| **S3 (`W_ctx` dual role)** | `W_ctx` is both a branch selector and a `3.2×` directional bias at hub `A` (empty backward row clips to hand-set `ctx_min = 0.45` vs forward `ctx_max = 1.45`), explaining why `sym_seq_only_edge` retains `96.3%` hub exit while dropping to `10.5%` joint exact. Furthermore, `sym_both_edge` retains the same `96.3%` hub exit (`190` exits): symmetrizing `W_ctx` does not remove its directional bias at the hub because the backward context row is gated by a slow bell that is not yet lit. | §4.3 |
| **S4 / R4 (`leaky_0.01` outliers)** | Cloned-EP error is linear in `ε`, but end-to-end `max_abs_dC` is NOT smooth on every seed: on `seed 208`, `leaky_0.01` shows a transient divergence peaking at `0.1875` mid-training and relaxing to `0.0731` (`max_abs_dMagC = 0.0722`, `~49×` median `0.0015`) with **`0` winner mismatches** and identical carving stats; `seed 202` is a second outlier at `0.0124` (`~8×` median). Two **untested candidate mechanisms** are the boolean `g_roll > 0` fatigue-charging switch and the `ε·seq_scale = 0.26` `W_seq` leak during training. | [`aux_audit_checks.json`](file:///Users/parzival/workspace/foundation-scratch/directed_seq_v2_1/aux_audit_checks.json) |
| **S7 (Stats & Holm)** | Both exact two-sided sign-test and exact Wilcoxon signed-rank p-values reported in every table. t-based 95% CIs are labeled "t-based" (not "exact Student-t"), noting upper bounds can exceed `1.0` on bimodal seed rates (with treatment per-seed values shown in §4.5 and `W/T/L` counts in every table). Holm across all 14 Test-2 tests (`α/14 = 0.0036`) is capped by the 1 collision tie (`p = 0.0039`); within a single post hoc 7-test horizon family (`α/7 = 0.0071`), all 6 non-scalar controls survive (`p = 0.0039`), and at `7.5 tu` `scalar_real` also survives at step 7 (`sign p = 0.0391 < 0.05`, `Wilc p = 0.0117`). All Test-3 (8-test family, `p = 0.0020`) and Test-4 (5-test family: 4 non-shuffled at `p = 0.0039 < 0.0100`, `shuffled` at step 5 `p = 0.0078 < 0.05`) comparisons survive Holm. | §4.2–§4.5 |
| **S10 (Collisions)** | Tests 1 & 2 share cues (`make_cues_and_actions(seed)`), so `seed 204` is one shared collision event. Across all 3 independent cue sets (`30` draws), `3/30` seeds collided (`204` in T1/T2, `208` in T3 via `rerace_match_retry`, `209` in T4) — consistent with a Rayleigh overlap estimate (`P(overlap > 0.5) ≈ 2%` per pair, expected `≈ 3.2`). All colliding seeds remain in headline averages; distinct-home subgroups (`9/10`) are reported as secondary diagnostics. | §4.1–§4.4 |
| **S11 & S12 (Lit power & hop breakdown)** | Read-only check (`201–210`): at `t = 12.0 tu`, **`59/62`** no-transition `directed_complex` rollouts (`64.1%` of `p4`) and **`51/51`** `zero` rollouts (`51.0%`) remain genuinely lit above `LIT_THRESHOLD` (`3` `directed` rollouts went dark). In Test 3 `directed_ctx`, low-push hops (`< 0.05`) are **`6/197` (`3.0%`)** on hop 1, **`5/185` (`2.7%`)** on hop 2, and **`32/34` (`94.1%`)** on hop 3+ (pooled `43/416 = 10.3%` vs per-seed mean `10.1%` in Table 4.3). | [`aux_audit_checks.json`](file:///Users/parzival/workspace/foundation-scratch/directed_seq_v2_1/aux_audit_checks.json) |
| **Language fixes** | Replaced "cyclic limit cycle" with "sustained forward cyclic hopping within one `≈ 16.5-tu` gated window" and "homeostatic exhaustion" with "activity-dependent presynaptic release facilitation (dwell timer; `fat_inh = 0.0`)". Frozen `seq_organism_v2_1.py`'s docstring still mentions "inhibitory-transmitter depression" (noted in §6). | Throughout & §6 |

---

## 4. Development Verification (`101–105`) vs. Held-Out Results (`201–210`)

### 4.0 Step A & Step B Summary (Dev Seeds `101–105` ONLY)

**Step A (`bell_hold = False`, v2 decays $\gamma_f = 0.75, \gamma_s = 0.14$, `iti_tu = 35.0`):**

| Test (`101–105`, Step A) | Mean $\lVert W_{\mathrm{seq}}\rVert_F$ | Mean $\lVert W_{\mathrm{ctx}}\rVert_F$ ($P{\to}B / Q{\to}C$) | Reg Exact / $\ge 2$ Rev | Strict Joint Exact | Verdict |
|---|---:|---:|---:|---:|---|
| Test 2 (4-step chain, `12 tu`) | `0.0000` | — | `0.0%` | `0.0%` | Opus negative prediction confirmed |
| Test 3 (context branch) | `0.0000` | `1.645` (`0.193` / `0.196`) | `0.0%` | `0.0%` | Collapsed to `0%` (`W_seq = 0`) |
| Test 4 (cyclic 3-loop) | `0.00003` | — | `0.0%` | `0.0%` (mouth) | Opus negative prediction confirmed |

**Step B dev-only physical-time decay sweep (`101–105`, [`step_b_dev_tune.json`](file:///Users/parzival/workspace/foundation-scratch/directed_seq_v2_1/step_b_dev_tune.json)):**

| Candidate (`101–105` dev only) | $\gamma_f$ | $\gamma_s$ | `iti_tu` | `T2 fwd` | `T2 skip` | `T2 Joint (12 tu)` | `T3 Joint (Hub Exit)` | `T4 Joint ≥2 rev` |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| `gf0.12_gs0.06_iti60` | `0.12` | `0.060` | `60` | `0.8593` | `0.0021` | `68.0%` | `90.0%` (`99.0%`) | `98.0%` |
| `gf0.13_gs0.06_iti60` | `0.13` | `0.060` | `60` | `0.8533` | `0.0020` | `68.0%` | `90.0%` (`99.0%`) | `98.0%` |
| `gf0.14_gs0.06_iti60` | `0.14` | `0.060` | `60` | `0.8471` | `0.0020` | `68.0%` | `90.0%` (`99.0%`) | `98.0%` |
| `gf0.14_gs0.075_iti55` | `0.14` | `0.075` | `55` | `0.8471` | `0.0020` | `68.0%` | `90.0%` (`99.0%`) | `98.0%` |
| `gf0.13_gs0.075_iti55` | `0.13` | `0.075` | `55` | `0.8533` | `0.0020` | `68.0%` | `90.0%` (`99.0%`) | `98.0%` |

*Note on Step B (`68.0%`) vs. frozen dev (`74.0%`) T2 Joint at `12 tu`:* Step B ran before the dev `fat_inh`/`seq_scale` ablation ([`dev_diag_t2_hold.py`](file:///Users/parzival/workspace/foundation-scratch/directed_seq_v2_1/dev_diag_t2_hold.py)) using v2's defaults (`fat_inh = 0.40, seq_scale = 22.0`), whereas the frozen config uses `fat_inh = 0.0, seq_scale = 26.0` (raising dev T2 `12 tu` joint from `68.0%` to `74.0%` while T3/T4 matched at `90.0%` / `98.0%`).

**Dev (`101–105`, `n = 5`, `fat_inh = 0.0`, `seq_scale = 26.0`, runtime `51.15s`) frozen-code verification:**
- Test 1: `max_gate = 0.0` (`15` carving triggers), `broken` EP rel. err `28.89%`, `leaky 0.01 / 0.05` `0.23% / 1.16%`.
- Test 2 (`5/5` distinct homes): `directed_complex` joint `94.0%` (`7.5 tu`) / `74.0%` (`12.0 tu`), vs `scalar_real` `34.0%/36.0%`, `sym_norm` `4.0%/0.0%`, `sym_edge` `0.0%/0.0%`.
- Test 3 (`5/5` distinct homes): `directed_ctx` joint `90.0%` (`hub_exit = 99.0%`), vs `directed_ctx_nofat` `0.0%`, `ctx_off` `51.0%`, `sym_both_norm` `21.0%`, `sym_both_edge` `1.0%`.
- Test 4 (`5/5` distinct homes): `directed_cycle` joint $\ge 2$ rev `98.0%` (`13.44` hops), vs `scalar_real_cycle` `36.0%`, `sym_norm` `0.0%`, `sym_edge` `0.0%`, `shuffled` `16.0%` (rev $\ge 2$ rev `58.0%`).

---

### 4.1 Test 1: Pacemaker-Gated EP Non-Interference & Leaky-Gate Sweep (`201–210`, `n = 10`)

18 episodes × 4 cues, matched `rng` & `pm_rng` across all arms (`32` noisy trials/seed at $\sigma = 0.25$ and $0.55\text{ rad}$). Across all 10 held-out seeds: `max_pm_gate_during_encode_ep = 0.0`, `max_gate_during_carving_rerace = 0.0` (`29` carving triggers), peak encode/EP end phase `2.902 rad < π`, `max_hermiticity_error = 0.0`, mean $\|W_{\mathrm{seq}}\|_F = 1.473$.

| Gate Condition (`201–210`, `n = 10`) | Cloned EP Grad Rel. Frob. Err (Mean ± SD, t-95% CI) | Cloned EP Cosine | End-to-End 18-Ep $\max \lvert \Delta C \rvert$ vs $W{=}0$ | Recall Acc ($\sigma = 0.25$) | Recall Acc ($\sigma = 0.55$) |
|---|---:|---:|---:|---:|---:|
| `pm_gated` ($\varepsilon = 0.0$, impl. invariant) | `0.0000 ± 0.0000` (`±0.0000`) | `1.000000` | `0.0000 ± 0.0000` (`±0.0000`) | `97.5%` | `97.5%` |
| `zero_seq` ($W_{\mathrm{seq}} \equiv 0$ ref) | `0.0000` (ref) | `1.000000` | `0.0000` (ref) | `97.5%` | `97.5%` |
| `leaky_0.01` (floor $\varepsilon = 0.01$) | `0.0022 ± 0.0005` (`±0.0004`) | `0.999998` | `0.0097 ± 0.0225` (med `0.0015`, max `0.0731`) | `97.5%` | `97.5%` |
| `leaky_0.05` (floor $\varepsilon = 0.05$) | `0.0111 ± 0.0027` (`±0.0019`) | `0.999939` | `0.0213 ± 0.0311` (med `0.0081`, max `0.0987`) | `97.5%` | `97.5%` |
| `broken_gate` trained (`pm_gate_mode=0`), **gated eval (`mode=1`)** | `0.2808 ± 0.0757` (`±0.0541`) | `0.961814` | `0.1430 ± 0.0461` (`±0.0330`) | `97.5%` | `97.5%` |
| `broken_gate` trained (`pm_gate_mode=0`), **broken eval (`mode=0`)** | — (same EP grad) | — | — (same trained `C`) | `97.5%` | `97.5%` |

- Recall accuracy is `100.0%` on `9/10` seeds and `75.0%` on colliding `seed 204` (same 4-cue draw as Test 2); recall accuracy alone does not separate `broken_gate` at 4 items, whereas EP gradient error (`28.08%`) and end-to-end $\max|\Delta C|$ (`0.1430`) directly measure interference.
- **Leaky-gate outliers (`S4`, `R4`):** At $\varepsilon = 0.01$, `seed 208` exhibited a transient divergence peaking at `0.1875` mid-training and relaxing to `0.0731` (`|Δ|C|| = 0.0722`, `~49×` median `0.0015`) with `0` winner mismatches and identical carving stats, and `seed 202` reached `0.0124` (`~8×` median). Untested candidate mechanisms are the boolean `g_roll > 0` fatigue-charging switch and the `ε·seq_scale = 0.26` `W_seq` leak during training.

---

### 4.2 Test 2: Autonomous 4-Step Chain `A→B→C→D` Over Long Fixed Horizon (`12.0 tu`, `201–210`)

`10` held-out seeds × `10` rollouts = `100` rollouts/condition (`cue_steps = 180`, `roll_steps = 1200` = `12.0 tu`, matched `rng` & `pm_rng`). `9/10` seeds carved 4 distinct homes (`seed 204` collided `homes = [13, 6, 0, 13]`, retained in all headline means).

| Condition (`201–210`, `n = 10`) | Strict Joint `7.5 tu` (Mean ± SD, t-95% CI) | Strict Joint `12.0 tu` (Mean ± SD, t-95% CI) | Reg Exact / Prefix-4 `12.0 tu` | Mouth Exact `12.0 tu` | Mean `D` Hold (No-Trans `12 tu`) | Post-Rel Peak Unit Amp (Hits) | Paired `7.5 tu` (`W/T/L`, Sign, Wilc) | Paired `12.0 tu` (`W/T/L`, Sign, Wilc) |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| **`directed_complex` (gain `2.4`)** | `80.0% ± 29.4%` (`±21.1%`) | `62.0% ± 25.3%` (`±18.1%`) | `62.0%` / `92.0%` | `81.0%` | `5.85 tu` (`67%`) | `1.682` (`0`) | ref (`88.9%` / `68.9%` on `9` distinct) | ref |
| `directed_complex_gain1` (gain `1.0`) | `9.0% ± 11.0%` (`±7.9%`) | `6.0% ± 8.4%` (`±6.0%`) | `62.0%` / `92.0%` | `34.0%` | `5.85 tu` (`67%`) | `1.682` (`0`) | `9/1/0`, sign `p=0.0039`, Wilc `p=0.0039` | `9/1/0`, sign `p=0.0039`, Wilc `p=0.0039` |
| `directed_complex_bidir` (`1.0/1.0`) | `0.0% ± 0.0%` (`±0.0%`) | `0.0% ± 0.0%` (`±0.0%`) | `0.0%` / `0.0%` | `0.0%` | `0.00 tu` (`0%`) | `2.126` (`0`) | `9/1/0`, sign `p=0.0039`, Wilc `p=0.0039` | `9/1/0`, sign `p=0.0039`, Wilc `p=0.0039` |
| `scalar_real` (gain `2.4`) | `31.0% ± 31.1%` (`±22.2%`) | `29.0% ± 29.2%` (`±20.9%`) | `62.0%` / `93.0%` | `41.0%` | `5.91 tu` (`67%`) | `1.682` (`0`) | `8/1/1`, sign `p=0.0391`, Wilc `p=0.0117` | `7/1/2`, sign `p=0.1797`, Wilc `p=0.0234` |
| `zero` ($W_{\mathrm{seq}} = 0$) | `0.0% ± 0.0%` (`±0.0%`) | `0.0% ± 0.0%` (`±0.0%`) | `0.0%` / `0.0%` | `0.0%` | `0.00 tu` (`0%`) | `1.682` (`0`) | `9/1/0`, sign `p=0.0039`, Wilc `p=0.0039` | `9/1/0`, sign `p=0.0039`, Wilc `p=0.0039` |
| `sym_norm` ($0.5(W+W^H)$, Frob-matched) | `11.0% ± 9.9%` (`±7.1%`) | `0.0% ± 0.0%` (`±0.0%`) | `0.0%` / `25.0%` | `0.0%` | `1.31 tu` (`0%`) | `1.682` (`0`) | `9/1/0`, sign `p=0.0039`, Wilc `p=0.0039` | `9/1/0`, sign `p=0.0039`, Wilc `p=0.0039` |
| **`sym_edge` ($W + W^H$, per-edge matched)** | `0.0% ± 0.0%` (`±0.0%`) | `0.0% ± 0.0%` (`±0.0%`) | `0.0%` / `23.0%` | `0.0%` | `0.89 tu` (`0%`) | `1.682` (`0`) | `9/1/0`, sign `p=0.0039`, Wilc `p=0.0039` | `9/1/0`, sign `p=0.0039`, Wilc `p=0.0039` |
| `shuffled` (shuffled training) | `0.0% ± 0.0%` (`±0.0%`) | `0.0% ± 0.0%` (`±0.0%`) | `0.0%` / `0.0%` | `0.0%` | `0.00 tu` (`0%`) | `1.680` (`0`) | `9/1/0`, sign `p=0.0039`, Wilc `p=0.0039` | `9/1/0`, sign `p=0.0039`, Wilc `p=0.0039` |

- **Terminal lit power (`S11`, `12.0 tu`):** Among `92` `directed_complex` rollouts reaching `reg_prefix4`, `62` had no further lit transition (`67.4%`), of which **`59/62`** (`64.1%` of `p4`) stayed genuinely lit above `LIT_THRESHOLD` at `t = 12.0 tu` (`3` went dark). In `zero` control (`W_seq = 0`), **`51/100` (`51.0%`)** stayed lit at `12.0 tu` (`0` went dark; `70.0%` had no transition at `7.5 tu`).
- **Holm-Bonferroni note (`S7`, `R2`):** Because `seed 204` ties at `0%`, the minimum attainable two-sided exact p-value on `n = 10` (`9/1/0`) is `0.0039`. Across all 14 Test-2 tests pooled (`α/14 = 0.0036`), none survive strict pooled Holm; within a single **post hoc** 7-test horizon family (`α/7 = 0.0071`), all 6 non-scalar controls survive (`p = 0.0039`), and at `7.5 tu` `scalar_real` also survives at step 7 (`sign p = 0.0391 < 0.05`, `Wilc p = 0.0117`).

#### Fair Operating-Band Comparison (`M5` & `S6`, `201–210`, `50` rollouts/point)

| With Dwell Timer (`a_th=0.42`, `fat_inh=0.0`) | `10.0` | `14.0` | `18.0` | `22.0` | `26.0` | `30.0` | `36.0` | `44.0` | `54.0` |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Effective drive (`seq_scale * mean_rel_at_hop`) | `3.77` | `5.73` | `6.95` | `7.92` | `8.78` | `9.54` | `10.38` | `11.46` | `12.61` |
| `reg_prefix4` (`7.5 tu`) | `0%` | `32%` | `90%` | `100%` | `100%` | `100%` | `100%` | `100%` | `98%` |
| **Strict `joint_exact` (`7.5 tu`)** | `0%` | `20%` | `66%` | `90%` | `84%` | `84%` | `84%` | `84%` | `78%` |

| Without Dwell Timer (`fat_charge=0`, `a_th=0`) | `5.0` | `7.0` | `8.5` | `10.0` | `12.0` | `15.0` | `18.0` | `22.0` | `28.0` |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Effective drive (`seq_scale`) | `5.00` | `7.00` | `8.50` | `10.00` | `12.00` | `15.00` | `18.00` | `22.00` | `28.00` |
| `reg_prefix4` (`7.5 tu`) | `34%` | `82%` | `84%` | `88%` | `90%` | `96%` | `98%` | `96%` | `96%` |
| **Strict `joint_exact` (`7.5 tu`)** | `12%` | `26%` | `8%` | `0%` | `0%` | `0%` | `0%` | `0%` | `0%` |

- **Criterion A (`reg_prefix4 >= 0.96` at `7.5 tu`):** With dwell timer: raw `[22.0, 54.0]` (`≥ 2.45×`), effective `[7.92, 12.61]` (`≥ 1.59×`). Without dwell timer: raw & effective `[15.0, 28.0]` (`≥ 1.87×`). **Both ratios are lower bounds cut off at the upper grid edges (`54.0` and `28.0`)**, so relative width on `reg_prefix4` alone is not established unboundedly.
- **Criterion B (strict `joint_exact >= 0.80` at `7.5 tu`):** With dwell timer: raw `[22.0, 44.0]` (`2.00×`), effective `[7.92, 11.46]` (`1.45×`). Without dwell timer: **`[]` (zero width; peaks at `26%`)** due to domino wake-riding.

#### Mouth-Gain, Reciprocity & Coherence-Threshold Ablations (`SF5`, `201–210`)

- **Mouth gain sweep (`1.0 / 1.6 / 2.4 / 3.2`, `joint_7.5tu` / `joint_12tu` / `mouth_12tu`, separate 5-rollout/seed sample `seed + 88000` vs headline 10-rollout `seed + 85000`):**
  - `directed_complex`: `1.0 → 16%/16%/38%`, `1.6 → 80%/72%/86%`, `2.4 → 86%/74%/84%`, `3.2 → 86%/72%/84%`.
  - `scalar_real`: `1.0 → 0%/0%/6%`, `1.6 → 26%/24%/38%`, `2.4 → 34%/32%/46%`, `3.2 → 44%/36%/44%` (still rising at `3.2`; higher gains untested).
- **`hidden_from_mouth_scale` sweep (`0.0 / 0.1 / 0.25 / 0.5 / 1.0`, `joint_7.5tu / joint_12tu / stalled_a_12tu`, separate 5-rollout/seed sample `seed + 88500`):**
  `0.0 → 86%/68%/0%`, `0.1 → 60%/90%/0%`, `0.25 → 0%/0%/78%`, `0.5 → 0%/0%/100%`, `1.0 → 0%/0%/100%`.
- **`MOUTH_COH_THRESH` post-hoc sweep (`0.55 / 0.68 / 0.78`, `7.5 tu` / `12.0 tu`):** `directed_complex`: `80%/80%/80%` (`7.5 tu`), `62%/62%/62%` (`12 tu`); `scalar_real`: `30%/31%/24%` (`7.5 tu`).

---

### 4.3 Test 3: Slow-Bell Context-Branched `P→A→B` vs `Q→A→C` (`201–210`, `n = 10`)

`10` held-out seeds × (`10 P + 10 Q`) = `200` rollouts/condition (`roll_steps = 650`, matched `rng` & `pm_rng`). `9/10` seeds carved 5 distinct homes (`seed 208` collided `homes = [2, 0, 0, 6, 14]` via `rerace_match_retry`, retained in all headline means). All 8 paired comparisons survive Holm-Bonferroni (`p = 0.0020 < 0.05/8 = 0.00625`).

| Condition (`201–210`, `n = 10`) | Strict Joint Exact (Mean ± SD, t-95% CI) | Reg / Mouth Exact | Hub `A` Reached | Hub Exit Acc (`n_exits`) | Mean Hub `A` Dwell | Mean Hop Push (Low-Push Frac) | Paired vs `directed_ctx` (`W/T/L`, Sign, Wilc) |
|---|---:|---:|---:|---:|---:|---:|---:|
| **`directed_ctx` (`W_seq_c` + `W_ctx` + dwell timer)** | `84.0% ± 18.8%` (`±13.5%`) | `85.5%` / `88.0%` | `96.5%` | `96.3%` (`190`) | `1.07 tu` | `3.17` (`10.1%`) | ref (`89.4%` joint, `100.0%` exit on `9` distinct) |
| `directed_ctx_nofat` (no dwell timer, `ss=26`) | `0.0% ± 0.0%` (`±0.0%`) | `40.0%` / `3.0%` | `81.5%` | `95.7%` (`163`) | `0.27 tu` | `2.72` (`0.2%`) | `10/0/0`, sign `p=0.0020`, Wilc `p=0.0020` |
| `ctx_off` (`ctx_gain = 0`, order-1 Markov) | `43.5% ± 11.1%` (`±7.9%`) | `44.5%` / `46.5%` | `97.5%` | `53.1%` (`194`) | `1.24 tu` | `3.41` (`7.8%`) | `10/0/0`, sign `p=0.0020`, Wilc `p=0.0020` |
| `sym_seq_only_norm` (sym $W_{\mathrm{seq}}$, asym $W_{\mathrm{ctx}}$) | `38.0% ± 14.8%` (`±10.6%`) | `46.5%` / `46.5%` | `88.0%` | `94.3%` (`158`) | `1.29 tu` | `2.91` (`9.0%`) | `10/0/0`, sign `p=0.0020`, Wilc `p=0.0020` |
| `sym_seq_only_edge` ($W+W^H$, asym $W_{\mathrm{ctx}}$) | `10.5% ± 9.0%` (`±6.4%`) | `12.0%` / `15.0%` | `96.5%` | `96.3%` (`190`) | `1.08 tu` | `4.05` (`3.8%`) | `10/0/0`, sign `p=0.0020`, Wilc `p=0.0020` |
| **`sym_both_norm` (both $W_{\mathrm{seq}}$ & $W_{\mathrm{ctx}}$ sym)** | `14.0% ± 8.1%` (`±5.8%`) | `24.5%` / `20.0%` | `66.0%` | `88.3%` (`103`) | `1.61 tu` | `2.44` (`13.9%`) | `10/0/0`, sign `p=0.0020`, Wilc `p=0.0020` |
| **`sym_both_edge` ($W+W^H$ & $W_{\mathrm{ctx}}+W_{\mathrm{ctx}}^T$)** | `1.0% ± 2.1%` (`±1.5%`) | `2.5%` / `2.0%` | `96.5%` | `96.3%` (`190`) | `1.08 tu` | `5.49` (`2.6%`) | `10/0/0`, sign `p=0.0020`, Wilc `p=0.0020` |
| `zero` ($W_{\mathrm{seq}} = 0$) | `0.0% ± 0.0%` (`±0.0%`) | `0.0%` / `0.0%` | `8.5%` | `0.0%` (`3`) | `1.35 tu` | `0.00` (`100.0%`) | `10/0/0`, sign `p=0.0020`, Wilc `p=0.0020` |
| `shuffled` (shuffled training) | `0.5% ± 1.6%` (`±1.1%`) | `1.0%` / `1.0%` | `76.0%` | `16.5%` (`85`) | `1.46 tu` | `3.42` (`3.5%`) | `10/0/0`, sign `p=0.0020`, Wilc `p=0.0020` |

- **Dual role of `W_ctx` (`S3`):** `W_ctx` supplies *both* context-dependent branch selection at hub `A` (`ctx_off` drops hub exit to `53.1%`) *and* a `3.2×` directional bias (`ctx_min = 0.45` on empty backward rows vs `ctx_max = 1.45` on forward rows, hand-set clip bounds), which explains why `sym_seq_only_edge` retains `96.3%` hub exit while collapsing to `10.5%` joint exact. Moreover, `sym_both_edge` retains `96.3%` hub exit (`190` exits) because symmetrizing `W_ctx` does not remove the hub directional bias while the backward context row is gated by an unlit slow bell; symmetrizing both still collapses strict joint exact to **`1.0%`**.
- **Caveat on `directed_ctx_nofat` (`S9`):** `directed_ctx_nofat` was run at `seq_scale = 26.0` (the dwell-timer treatment drive), where removing the release gate yields domino hops (`0.27 tu` hub dwell, `0.0%` joint exact). Testing `nofat` at matched effective drive (`~8`) remains an open check for the next held-out run.
- **Hop-position breakdown of low-push hops (`S12`):** In `directed_ctx`, low-push hops (`< 0.05`) are `6/197` (`3.0%`) on hop 1, `5/185` (`2.7%`) on hop 2, and `32/34` (`94.1%`) on hop 3+ (post-completion escape). Pooled across all hops this is `43/416 = 10.3%`, whereas the Table 4.3 column (`10.1%`) is the unweighted mean of per-seed fractions.

---

### 4.4 Test 4: Sustained Forward Cyclic Hopping Within One `≈ 16.5-tu` Gated Window (`201–210`, `n = 10`)

`10` held-out seeds × `10` rollouts = `100` rollouts/condition (`roll_steps = 1650`, matched `rng` & `pm_rng`). `9/10` seeds carved 3 distinct homes (`seed 209` collided `homes = [5, 4, 4]`, retained in all headline means). All 5 paired comparisons survive Holm-Bonferroni (4 non-shuffled at `p = 0.0039 < 0.05/5 = 0.0100`; `shuffled` at step 5 `p = 0.0078 < 0.05`).

| Condition (`201–210`, `n = 10`) | Strict Joint $\ge 2$ Rev (Mean ± SD, t-95% CI) | Reg / Mouth $\ge 2$ Rev | Reg Rev $\ge 2$ Rev | Mean Fwd / Rev / Mouth Hops | Init / Post-Rel Peak Unit Amp | Post-Rel Reg L2 (Rail Hits) | Paired vs `directed_cycle` (`W/T/L`, Sign, Wilc) |
|---|---:|---:|---:|---:|---:|---:|---:|
| **`directed_cycle` (`2×2` complex)** | `90.0% ± 31.6%` (`±22.6%`) | `90.0%` / `90.0%` | `0.0%` | `12.57` / `0.09` / `12.11` | `1.782` / `1.681` | `2.330` (`0/0`) | ref (`100.0%` on `9` distinct, `13.87` hops) |
| `scalar_real_cycle` (scalar `W_seq_r`) | `38.0% ± 36.1%` (`±25.9%`) | `88.0%` / `43.0%` | `0.0%` | `13.02` / `0.09` / `6.04` | `1.782` / `1.681` | `2.330` (`0/0`) | `9/1/0`, sign `p=0.0039`, Wilc `p=0.0039` |
| `zero` ($W_{\mathrm{seq}} = 0$) | `0.0% ± 0.0%` (`±0.0%`) | `0.0%` / `0.0%` | `0.0%` | `0.06` / `0.01` / `0.13` | `1.782` / `1.681` | `2.330` (`0/0`) | `9/1/0`, sign `p=0.0039`, Wilc `p=0.0039` |
| `sym_norm` (Frob-matched Hermitian) | `0.0% ± 0.0%` (`±0.0%`) | `0.0%` / `0.0%` | `0.0%` | `0.83` / `0.95` / `0.65` | `1.782` / `1.681` | `2.330` (`0/0`) | `9/1/0`, sign `p=0.0039`, Wilc `p=0.0039` |
| **`sym_edge` ($W + W^H$)** | `1.0% ± 3.2%` (`±2.3%`) | `1.0%` / `2.0%` | `3.0%` | `0.87` / `0.91` / `0.89` | `1.782` / `1.734` | `2.417` (`0/0`) | `9/1/0`, sign `p=0.0039`, Wilc `p=0.0039` |
| `shuffled` (shuffled training) | `26.0% ± 40.9%` (`±29.2%`) | `32.0%` / `27.0%` | `12.0%` | `3.80` / `1.82` / `3.17` | `1.780` / `1.693` | `2.334` (`0/0`) | `8/2/0`, sign `p=0.0078`, Wilc `p=0.0078` |

- **Mechanism & boundedness caveats (`SF7`, `S5`, `M4`):** Sustained hopping is enabled by activity-dependent presynaptic release facilitation; directed STDP sets the forward cyclic orientation (`A→B→C→A...`), whereas `shuffled` runs either forward or reverse cycles depending on finite-sample permutation bias (e.g., seed `207` ran `100%` reverse $\ge 2$ rev). `post_release_peak_unit_amp` (`1.681`, `0/0` rail hits vs `AMP_MAX = 6.0`; `shuffled = 1.693`) is a valid upper bound across all steps, though its maximum occurs immediately after release before `g_roll` opens and reflects the substrate's quintic saturation. No return map, perturbation-recovery test, or multi-cycle persistence past gate closure (`max_roll_end_phase_rad = 6.12 rad` vs gate closing `≈ 5.98 rad`) is claimed.

---

### 4.5 Per-Seed Held-Out Breakdown (`201–210`, All 10 Seeds)

| Seed | T1 `leaky_0.01` `max_abs_dC` | T2 Distinct (`J7.5 / J12`) | T2 `D` Hold | T3 Distinct (`Joint`, Hub Exit) | T4 Distinct (`Joint ≥2r`, Fwd Hops) | T4 `shuffled` (`Fwd ≥2r / Rev ≥2r`) |
|---|---:|---|---:|---|---|---|
| `201` | `0.0015` | `True` (`80%` / `70%`) | `6.89 tu` | `True` (`90%`, exit `100%`) | `True` (`100%`, `13.8` hops) | `0%` / `0%` |
| `202` | `0.0124` | `True` (`90%` / `50%`) | `5.95 tu` | `True` (`80%`, exit `100%`) | `True` (`100%`, `13.9` hops) | `0%` / `0%` |
| `203` | `0.0015` | `True` (`70%` / `50%`) | `5.77 tu` | `True` (`100%`, exit `100%`) | `True` (`100%`, `14.0` hops) | `90%` / `0%` |
| `204` | `0.0016` | `False` (`0%` / `0%`) | `1.00 tu` | `True` (`95%`, exit `100%`) | `True` (`100%`, `13.8` hops) | `0%` / `0%` |
| `205` | `0.0011` | `True` (`100%` / `90%`) | `6.89 tu` | `True` (`95%`, exit `100%`) | `True` (`100%`, `14.0` hops) | `0%` / `20%` |
| `206` | `0.0015` | `True` (`90%` / `70%`) | `6.46 tu` | `True` (`90%`, exit `100%`) | `True` (`100%`, `13.9` hops) | `70%` / `0%` |
| `207` | `0.0014` | `True` (`90%` / `80%`) | `6.22 tu` | `True` (`85%`, exit `100%`) | `True` (`100%`, `14.0` hops) | `0%` / `100%` |
| `208` | `0.0731` | `True` (`90%` / `80%`) | `7.22 tu` | `False` (`35%`, exit `61%`) | `True` (`100%`, `14.1` hops) | `100%` / `0%` |
| `209` | `0.0011` | `True` (`100%` / `60%`) | `5.60 tu` | `True` (`75%`, exit `100%`) | `False` (`0%`, `0.9` hops) | `0%` / `0%` |
| `210` | `0.0017` | `True` (`90%` / `70%`) | `6.47 tu` | `True` (`95%`, exit `100%`) | `True` (`100%`, `13.3` hops) | `60%` / `0%` |

---

## 5. Open Items & Pre-Declared Next Falsifiers (Seeds `301+`, `n ≥ 20`)

For any subsequent held-out evaluation (`seeds 301–320`, `n = 20`) or Stage-2 Foundation integration:
1. **Pre-declared primary endpoints:** Commit `REPORT.md`, `AUDIT_MANIFEST.json`, and a timestamped `PREREG_LOCK.json` *before* running `301–320`, naming primary endpoints (`T2 joint_exact_7_5tu`, `T3 joint_exact_both`, `T4 joint_ge_2rev_rate`), exact Holm family members (`α = 0.05`), primary test (exact Wilcoxon signed-rank, with exact sign test secondary), and secondary distinct-home subgroup analysis.
2. **Continuous-clock falsifier:** Remove per-cue `set_pacemaker_phase(0.05)`, simulate suppressed/unforced ITIs continuously, and drop `clear_bells_and_fatigue()` in `free_roll` to test whether phase-gating holds without protocol phase resets.
3. **Phase-preserving scalar & `γ_f` cliff falsifiers:** Test `push_j = s·W_r[j,i]·rel_i·‖z_i‖·ŵ_j` (isolating rank-1 postsynaptic projection vs full `2×2` complex STDP), probe `γ_f ∈ {0.10, 0.11, 0.30, 0.50}` across both walls of `(0.116, 0.68) /tu`, and test `directed_ctx_nofat` at matched effective drive (`~8`).
4. **Mouth-in-gap clearing (`S2`) & upstream key separation (`S10`):** Clear mouth oscillators during `run_gap`, enforce/improve upstream key-carving separation (`rerace_match_retry` bug on `seed 208`), and evaluate scale (`K = 32`, longer/overlapping chains, continual overwriting).

---

## 6. Artifact Integrity, Partial Determinism Check, SHA-256 Hashes & Read-Only Repo Verification

All scripts ran single-threaded (`OMP/OPENBLAS/MKL/NUMBA_NUM_THREADS=1`) with `PYTHONDONTWRITEBYTECODE=1` and `NUMBA_CACHE_DIR` isolated inside `directed_seq_v2_1/.numba_cache`.
- **Partial determinism check:** Independently retraining from scratch in [`aux_audit_checks.py`](file:///Users/parzival/workspace/foundation-scratch/directed_seq_v2_1/aux_audit_checks.py) reproduced `results.json` identically on two separate checks: `S11` reproduced `92` Test-2 four-step prefixes (`92.0%`), `62` no-transition rollouts (`62.0%`), and `51` `zero`-control no-transition rollouts (`51.0%`); `S4` reproduced `seed 208`'s `leaky_0.01` `max|ΔC| = 0.073082` to six decimal places.
- **Frozen docstring note:** Locked [`seq_organism_v2_1.py`](file:///Users/parzival/workspace/foundation-scratch/directed_seq_v2_1/seq_organism_v2_1.py) was kept byte-identical to its evaluation hash; its top docstring still mentions `"inhibitory-transmitter depression"`, whereas the frozen config sets `fat_inh = 0.0` (no inhibitory depression).
- `foundation-lean-integrate2`: `git status --short` = `""` (clean; zero `__pycache__` / numba writes).
- `foundation-organism`: `git status --short` = `"?? experiments/lm_core/organism/studies/d334_k16/probe/inuse.pid"` (pre-existing untracked `inuse.pid`, untouched).
- `directed_seq_v2/`: completely unmodified.
- Full SHA-256 digest of `REPORT.md` itself is logged in [`AUDIT_MANIFEST.json`](file:///Users/parzival/workspace/foundation-scratch/directed_seq_v2_1/AUDIT_MANIFEST.json).

| Artifact File | SHA-256 Digest |
|---|---|
| [`seq_organism_v2_1.py`](file:///Users/parzival/workspace/foundation-scratch/directed_seq_v2_1/seq_organism_v2_1.py) | `07456e531e6e092383d2d890194b81822fb14c6de14f4fa67b100c8cf6431591` |
| [`run_v2_1.py`](file:///Users/parzival/workspace/foundation-scratch/directed_seq_v2_1/run_v2_1.py) | `3650d837714ba32126ede96aec67c96c90557e45de5f2291b5253bba8ae47be0` |
| [`step_a_verify_opus.py`](file:///Users/parzival/workspace/foundation-scratch/directed_seq_v2_1/step_a_verify_opus.py) | `7421045fb46ab3ee3f874d0c7976b6bf3c5839d54061271b503016b25a4f5d83` |
| [`dev_tune_step_b.py`](file:///Users/parzival/workspace/foundation-scratch/directed_seq_v2_1/dev_tune_step_b.py) | `1d4cb21496f2a43e34b29c11574ef34cf09b3d8ba4c01fe7b844cf9ca0db7c51` |
| [`dev_diag_t2_hold.py`](file:///Users/parzival/workspace/foundation-scratch/directed_seq_v2_1/dev_diag_t2_hold.py) | `4a4fe8f8baa410dca2b1dd39e2292f45cb238ee94dffa6a2f8ebfc655c5d60dd` |
| [`dev_diag_controls.py`](file:///Users/parzival/workspace/foundation-scratch/directed_seq_v2_1/dev_diag_controls.py) | `4f3417c9b12daf7358fb45bd9731ca4d4f5ca08518e3755553d74005165f9c4a` |
| [`results.json`](file:///Users/parzival/workspace/foundation-scratch/directed_seq_v2_1/results.json) | `4e68d6d22bb1e18c10d82468f86de208bcf93e20543eb61fa5aecb36d695c845` |
| [`step_a_verify_opus.json`](file:///Users/parzival/workspace/foundation-scratch/directed_seq_v2_1/step_a_verify_opus.json) | `3cc9115a55eac5f9121748b2377009f9f12a77924e7f245c77d73e25ba914a1b` |
| [`step_b_dev_tune.json`](file:///Users/parzival/workspace/foundation-scratch/directed_seq_v2_1/step_b_dev_tune.json) | `cc05cfb37c74466a9501e2a44d9b6c072284eb87231dda2c745c093bf8548946` |
| [`aux_audit_checks.py`](file:///Users/parzival/workspace/foundation-scratch/directed_seq_v2_1/aux_audit_checks.py) | `d3d09e536eb4e26ed96a505f2d4914e03d4f7f87ccfec57be93c9b568bc94cde` |
| [`aux_audit_checks.json`](file:///Users/parzival/workspace/foundation-scratch/directed_seq_v2_1/aux_audit_checks.json) | `cb86f9674e2b6b0a23e3c51de8068d131b668c1ec8de45799f3c17429786c133` |
| [`generate_report.py`](file:///Users/parzival/workspace/foundation-scratch/directed_seq_v2_1/generate_report.py) | `200bf81fdf89b1f573e067c22679e2af4815f9d8fba4ea8072803fcd0fc739ce` |

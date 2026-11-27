# Wave 4 Track 4D (`d405_wseq_autonomous_clock`): Autonomous Continuous-Clock & Intrinsic Homeostatic Clearing Report

> ## Promotable Claim (preregistered; self-attested local lock; independently audited)
> **`d405_wseq_autonomous_clock` (W_seq v2.3).** Continuous-time coupled-oscillator simulation; fresh seeds `321–340` (`n = 20`, disjoint from the 35 seeds in 27 prior W_seq JSON files); frozen code `1b073127…`/`7d3b2944…`; local lock `a1dcc46f…` (`2026-11-26T17:16:33Z`, self-attested until committed). 22 preregistered paired tests in 4 Holm families; primary exact two-sided Wilcoxon signed-rank (zero differences dropped), secondary exact sign test; all 20 seeds in every mean. Directions and equivalence margins were not preregistered; non-significant contrasts are reported as 95% CIs, not equivalence.
>
> **A1 — Gate latency and pacemaker noise account for the 200-tu clock deficit (all 4 improvement tests Holm-significant; both C0 contrasts ns).** With gate thresholds fixed in absolute units at `μ = 1` (`C2b`), the gate opens `5.73 tu` into the roll and T2 `J12 = 57.0%`. Rescaling threshold and width to a fixed phase angle (`thresh/r = 0.032`, `width/r = 0.028`) equalizes the deterministic latency (all three such arms open at `2.0–2.2 tu`). At `r√N = 8` (`μ = 1, N = 64`, `C2b_scaled_N64`, encode window `[0.25, 0.40]`, cue-window gate opened on `19/20` seeds): within-seed opening SD `1.94 tu`, `6.80` gate crossings/rollout, `J7.5 = 53.0%`. At `r√N = 40` (`μ = 25, N = 64`, `C2c`, encode window `[0.05, 0.18]`, `0/20` cue-window openings): SD `0.46 tu`, `1.79` crossings, `J7.5 = 93.0%` (`+40.0 pp`, `20/0/0`, Holm `p = 1.1e-5`); note that this `+40.0 pp` contrast changes two factors at once (encode window `[0.25, 0.40]` vs `[0.05, 0.18]` and `r√N = 8 → 40`). Versus `C2b`, `μ = 25` (`C2c`) raised `J12` to `75.0%` (`+18.0 pp`, CI `[+8.4, +27.6]`, Holm `p = 0.0039`) and gate-aligned `Jpg7.5` to `85.0%` (`+18.5 pp`, Holm `p = 0.0030`). The clean equal-`r√N` comparison is `C2c` vs a second `r√N = 40` arm at lower radius and speed on the same `[0.05, 0.18]` encode window (`μ = 9, N = 178`, `C2d`), which gave `J12 = 74.5%` (`+17.5 pp` vs `C2b`, Holm `p = 0.0046`; sign-test Holm `p = 0.058`), opening SD `0.43 tu`. Versus the teleported 40-tu scaffold `C0`: `J12 −0.5 pp` (CI `[−10.3, +9.3]`), `Jpg7.5 −6.5 pp` (CI `[−13.5, +0.5]`). One clock frequency, two `r√N` levels: the `r²N` combination is supported only at fixed `ω`; "`C2b_scaled` on the `C2c` encode window", `ω`-scaling, and "`N = 1600` at `μ = 1`" are untested.
>
> **A2 — A stimulus-gated intrinsic homeostat clears unforced ITIs (5/6 Holm-significant; test 6 duplicates test 1).** A global two-variable hysteretic (FHN-type) inhibitory switch (`refrac_mode = 5`) whose update reads only body state — summed supra-threshold hidden power and sensory energy `E_sens = max(0, mean|s_j|² − 1.5)` — with no cue labels, pacemaker phase, episode index or external `−8` ITI clamp, acts as a no-sensory-input timeout: sustained hidden activity without sensory drive latches a global DOWN state that only sensory drive releases (`refrac_decay = 0`); unforced rollouts self-quench at `29.5 ± 2.2 tu`. On unforced ITIs it cut ITI lit fraction `96.7% → 24.3%` (Holm `p = 1.1e-5`), set cross-episode `D→A` to exactly `0` on `20/20` seeds (unforced `C3b`: `0.191`, nonzero on `17/20`; Holm `p = 7.6e-5`), and raised T2 `J12` `53.0% → 73.0%` (`+20.0 pp`, CI `[+4.6, +35.4]`, Holm `p = 0.033`) and `Jpg7.5` `66.5% → 85.5%` (Holm `p = 0.018`); neither accuracy contrast is significant on the secondary sign test (Holm `p = 0.105`). The gain comes from the six seeds on which `C3b` collapsed (`J12 ≤ 20%`), which are exactly the six with the largest `C3b` `D→A`. Versus this study's phase-trough clamp `C4` — which, unlike d399's, leaked (`D→A = 0.157`, nonzero on `17/20`) — `J12 +6.0 pp` (CI `[−0.7, +12.7]`, ns). During the post-training EP probe the switch stays on its inactive branch, so the homeostat contributes exactly zero inhibition and the EP gradient is bit-identical to the frozen one (`20/20`). Leaving `seq_scale = 26` on during the ITI changed no reported outcome (max `|ΔC| = 1.5e-10`). On a 260-tu clock (`μ` rescaled to `42.25`, homeostat unchanged, free-roll clamps also removed): `D→A = 0`, `J12 = 76.0%` (descriptive; untested, no 260-tu control).
>
> **A3 — T3 generalization; T4 non-harm only (2/5 Holm-significant; the three C0 contrasts ns).** T3 cross-episode leak `0.1931 → 0.0007` (Holm `p = 9.5e-6`); strict joint accuracy `72.0% → 88.0%` (`+16.0 pp`, CI `[+8.4, +23.6]`, Holm `p = 7.3e-4`); versus `C0` `−3.0 pp` (CI `[−7.0, +1.0]`). T4 does not discriminate the homeostat (unforced `C3b 97.5%`, `C5 95.5%`, `C0 97.0%`; `C5 − C0 = −1.5 pp`, CI `[−5.6, +2.6]`).
>
> **A4 — Clamp-removal boundary (2/5 Holm-significant).** Removing the free-roll `−8` pre-phase (training identical to `C5` by construction) left per-seed outcomes unchanged on `18/20` (T2; `+1.0 pp`, CI `[−0.4, +2.4]`), `20/20` (T3) and `20/20` (T4) seeds. Also removing the within-episode pre-cue and rerace `−8` gaps (zero `−8` steps) kept T2 `J12 = 71.5%` only by triggering `14.05` `−10` match-retry reraces per seed (vs `0`; Holm `p = 1.5e-4`; `−10` filing steps `750 → 4262.5`). With retry disabled, `J12 = 17.0%` (`−57.0 pp`, CI `[−73.8, −40.2]`, Holm `p = 1.5e-4`). The 16 seeds that needed retries are exactly the 16 that failed without them.
>
> **Required qualifications.**
> - Lock and timestamps are self-attested until committed; shard-time module provenance rests on clean git state, identical lock-vs-live `lm_core` module hashes (`12/12`), plus bit-exact re-execution across `3` runs on `2` seeds: shard-0 seed `321` (`python3` & `python3 -O`) and shard-1 seed `322` (`python3`).
> - `E_sens` carries no labels but is stimulus-driven: it exceeds threshold only under cue drive, and stays at zero in ITIs partly because the protocol switches sensory↔hidden coupling off outside cue windows. Sensory energy levels were not logged.
> - The homeostat is a timeout (`≥ 21.7 tu` of lit activity to fire at `α_u = 0.04`). It works here because ITIs, lengthened by the phase-locked wait (measured mean `143.1 tu/ITI` across the `16` ITIs on suppressed `C2c`), far exceed it; it cannot clear 0.6-tu within-episode transitions, and it cuts off any autonomous rollout after about 30 tu. The bare 55-tu ITI and the lit-while-gate-open regime are untested.
> - EP dormancy is verified in one probe window per seed (plus `max_refrac_inh_during_ep = 0.0` across all training EP windows in all `10` homeostat arms, and `max_refrac_inh_during_roll = 0.0` across all scored T2 rollouts in all `6` T2 homeostat arms; T3/T4 arms and the 40-tu T4 persistence probe do not log rollout inhibition); `ΔC = 0` tests `W_seq` isolation, not the homeostat.
> - Remaining protocol scaffold: pre-cue `−8` gaps (or `−10` retries); `−10` carving suppression (750–1000 steps/seed); phase-locked episode and rollout onset; per-window externally switched coupling gains; argmax/key-match filing controller; EP nudging with a frozen inhibition field; free-roll `−8` pre-phase in `C5`.
> - Not established in this study (dev-only hypotheses): failure of local single-register adaptation, Kramers barrier values, lateral-inhibition magnitude, homeostatic quench time inside the ITI.

*Generated deterministically by [`generate_report.py`](file:///Users/parzival/workspace/foundation-scratch/wseq_autonomous_clock/generate_report.py) with zero direct statistical imports from `run_v2_3.py` or `seq_organism_v2_3.py` (both frozen modules are imported solely inside an isolated `P2` subprocess to record live `lm_core` module paths). Itemized verification (explicit `RuntimeError` checks immune to `python3 -O`): `22` exact Wilcoxon DP + `22` brute-force `2^m` exact sign-flip enumerations (`scipy.stats.rankdata`) + `4` tie-free `scipy.stats.wilcoxon` checks + `22` `scipy.stats.binomtest` checks + `20` shard-vs-merged record checks + `3` bit-exact re-execution runs on `2` seeds (shard-0 seed `321` `python3`/`python3 -O` & shard-1 seed `322` `python3`, `MATCH = YES`) + `0` markdown table lint errors.*

---

## 1. Provenance (`P1`, `P2`), Dev-Code Integrity (`P-c`), Timestamp Monotonicity & Deterministic Re-Execution (`321–340`, `n = 20`)

- **Preregistration lock (self-attested local lock):** [`PREREG_LOCK.json`](file:///Users/parzival/workspace/foundation-scratch/wseq_autonomous_clock/PREREG_LOCK.json) (`locked_at_utc = 2026-11-26T17:16:33.139549+00:00`, SHA-256 `a1dcc46fa95658ba481b8028a6b737f2f497a5536a7c1c9eec30883534a7447c`) was created with `fresh_files_present_at_lock = []` and strictly precedes shard `0/2` (`2026-11-26T17:16:48.694312+00:00` → `2026-11-26T17:39:28.284641+00:00`), shard `1/2` (`2026-11-26T17:39:29.392990+00:00` → `2026-11-26T18:02:18.034669+00:00`), and merged `results_fresh.json` (`2026-11-26T17:16:48.694312+00:00` → `2026-11-26T18:02:18.034669+00:00`). Both shard files and `results_fresh.json` embed `prereg_lock_sha256` and match their Round-1 SHA-256 digests (`R4` verified `3/3`).
- **Dev-code provenance (`P-c` / `G3`):** `results_dev.json["code_sha256"]` matches `PREREG_LOCK.json["frozen_code_sha256"]` byte-for-byte (`dev_code_sha256_matches_frozen_lock = True`), confirming dev seeds `101–105` ran on the exact frozen v2.3 code.
- **`P1` seed freshness:** Structured scan of `27` prior `W_seq` JSON files (`14` unique contents across `d394`, `d399`, `directed_seq_v2`, `directed_seq_v2_1`, `wseq_continuous_clock`) found `0` overlapping seeds with `321–340` (prior `W_seq` seeds: `101–105`, `201–210`, `301–320`).
- **`P2` runtime import trace & `v1` integrity:** Isolated subprocess import trace from `OUT_DIR` loaded `10` `lm_core` files strictly from `foundation-lean-integrate2` (`all_loaded_lm_core_from_integrate2 = True`, lock-time vs live `loaded_modules` hash equality = `True`, `HEAD = 12e1fb544f565b57dac39b457bf78bc2e23fc0e2`, `git log --since=<lock> -- experiments/lm_core/organism` = `''`, live `git status -- experiments/lm_core/organism` = `''`, all `lm_core/organism` files byte-identical to `foundation-organism` = `True`).
- **Deterministic re-execution across both shards (`P-b`, `P-d`):** Re-execution of frozen `run_v2_3.py` matched bit-exact across all `21` arms (excluding wall-clock `seed_runtime_seconds`) on **shard-0 seed `321`** (`determinism_py.json` `optimize=0` & `determinism_pyO.json` `optimize=1` vs `results_fresh_shard_0_of_2.json`: `True` / `True`) AND on **shard-1 seed `322`** (`determinism_s322_py.json` vs `results_fresh_shard_1_of_2.json`: `True`; `3` runs on `2` seeds, overall `MATCH = YES`).
- **Separated `W_seq`-isolation bounds (`G1`):** Across all `12` `iti_seq_scale = 0` arms (`12` arms × `20` seeds), `max e2e |ΔC| = 0.0` (bit-exact zero). Across all `9` `live-ITI` (`seq_scale = 26.0`) arms (`9` arms × `20` seeds; note `C5_sa_fhn_260tu_invariance` has `0.0`), `max e2e |ΔC| = 1.466e-10`. Total hidden rail hits against `AMP_MAX = 6.0`: `0`.

---

## 2. Family A1: 200-tu Pacemaker Gate Latency & `r√N` Noise Scaling (`T2`, `321–340`, `n = 20`)

**Physics & design disclosures:** All `200-tu` arms share one angular frequency (`ω = 2π/200 = 0.0314 rad/tu`), while `C0` uses `40 tu` (`PM_UNITS = 64`, `μ = 1.0`, `thresh = 0.16`, `width = 0.14`, teleported). Expressed as phase angles (`thresh/r`, `width/r`), `C2b_scaled_N64`, `C2c_vperp_mu25`, and `C2d_vperp_mu9_N178` share identical angular gate settings (`0.032`, `0.028`) and open at `2.00–2.18 tu`; they differ in pacemaker noise scale `1/(r√N)` (`r√N = 8` vs `40`). Note that `C2d` (`μ = 9, N = 178`, `v_⊥ = rω = 0.094`, `0.6×` of `C2c`'s `0.157`) does **not** conserve `v_⊥` yet matches `C2c` in opening SD (`0.43` vs `0.46 tu`) and accuracy — showing that angular threshold sets deterministic latency (`thresh/(rω)`) and `r√N` sets gate noise at fixed `ω`. The `r²N` combination is supported at fixed `ω` (two `r√N` levels); `C2b_scaled` on the `C2c` encode window, `ω`-scaling, and `N = 1600` at `μ = 1` are untested. Arm differences beyond `(μ, N)`: encode windows differ (`C2b`: `[0.00, 0.12]`, `C2b_scaled_N64`: `[0.25, 0.40]`, `C2c`/`C2d`: `[0.05, 0.18]`), so `C2c` vs `C2b_scaled_N64` (`+40.0 pp` `J7.5`) changes two factors at once; raw `width` also differs (`0.03` in `C2b` vs `0.14` in `C2c`). Measured mean ITI duration on suppressed `C2c`: `143.1 tu/ITI` (`16` ITIs, one before each episode).

| Arm (`321–340`, `n = 20`) | `thresh/r`, `width/r`, `r√N` | Distinct | Teleports | `max e2e ΔC` | `Jpg7.5` (Mean ± Across-Seed SD) | `J12` (Mean ± Across-Seed SD) | `J7.5` | Gate Open (`tu`, Mean ± Mean Within-Seed SD) | Crossings | Cue Gate Max (`Seeds > 0`) |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| `C0_40tu_scaffold` | `0.160, 0.140, 8` | `20/20` | `1800` | `0.0` | `91.5% ± 9.3%` | `75.5% ± 14.3%` | `96.5%` | `1.69 ± 0.48` | `1.68` | `0.000` (`0/20`) |
| `C2b_200tu_d399_unscaled` | `0.160, 0.030, 8` | `20/20` | `0` | `0.0` | `66.5% ± 11.8%` | `57.0% ± 16.3%` | `19.0%` | `5.73 ± 2.86` | `7.07` | `0.448` (`1/20`) |
| `C2b_200tu_scaled_N64` | `0.032, 0.028, 8` | `20/20` | `0` | `0.0` | `74.0% ± 13.9%` | `66.0% ± 11.0%` | `53.0%` | `2.18 ± 1.94` | `6.80` | `1.000` (`19/20`) |
| `C2c_200tu_vperp_mu25` | `0.032, 0.028, 40` | `20/20` | `0` | `0.0` | `85.0% ± 10.5%` | `75.0% ± 10.5%` | `93.0%` | `2.00 ± 0.46` | `1.79` | `0.000` (`0/20`) |
| `C2d_200tu_vperp_mu9_N178` | `0.032, 0.028, 40.0` | `20/20` | `0` | `0.0` | `86.5% ± 9.9%` | `74.5% ± 9.4%` | `91.0%` | `2.07 ± 0.43` | `1.82` | `0.000` (`0/20`) |

*Note on cue-window gate openings:* `max_cue_gate` is logged as the per-seed maximum across `10` rollouts (individual rollout counts are not logged separately); `C2b_unscaled` had `cue_gate > 0` on `1/20` seeds (`max = 0.448`), `C2b_scaled_N64` on `19/20` seeds (`max = 1.000`), and `C2c`/`C2d`/`C0` on `0/20` seeds.

**Family A1 Holm summary:** 4/6 Holm-sig (4/4 improvement/boundary sig; 0/2 comparator contrasts sig) (note directions and equivalence margins were not preregistered).
- **`A1_clock::T2_J12::C2c_vperp_vs_C2b_unscaled`** (improvement): diff `+18.00 pp` (95% CI `[+8.44, +27.56] pp`), `13/5/2`, Wilc raw `0.000977` (Holm `0.003906`, SIG), Sign raw `0.007385` (Holm `0.029541`, SIG)
- **`A1_clock::T2_Jpg7_5::C2c_vperp_vs_C2b_unscaled`** (improvement): diff `+18.50 pp` (95% CI `[+10.15, +26.85] pp`), `17/1/2`, Wilc raw `0.000603` (Holm `0.003014`, SIG), Sign raw `0.000729` (Holm `0.003643`, SIG)
- **`A1_clock::T2_J7_5::C2c_vperp_vs_C2b_scaled_N64`** (improvement): diff `+40.00 pp` (95% CI `[+32.56, +47.44] pp`), `20/0/0`, Wilc raw `0.000002` (Holm `0.000011`, SIG), Sign raw `0.000002` (Holm `0.000011`, SIG)
- **`A1_clock::T2_J12::C2c_vperp_vs_C0`** (no-diff contrast vs C0): diff `-0.50 pp` (95% CI `[-10.28, +9.28] pp`), `8/2/10`, Wilc raw `0.867004` (Holm `0.867004`, ns), Sign raw `0.814529` (Holm `0.814529`, ns)
- **`A1_clock::T2_Jpg7_5::C2c_vperp_vs_C0`** (no-diff contrast vs C0): diff `-6.50 pp` (95% CI `[-13.50, +0.50] pp`), `4/7/9`, Wilc raw `0.076172` (Holm `0.152344`, ns), Sign raw `0.266846` (Holm `0.533691`, ns)
- **`A1_clock::T2_J12::C2d_mu9N178_vs_C2b_unscaled`** (improvement): diff `+17.50 pp` (95% CI `[+7.79, +27.21] pp`), `15/1/4`, Wilc raw `0.001534` (Holm `0.004601`, SIG), Sign raw `0.019211` (Holm `0.057632`, ns)

---

## 3. Family A2: Stimulus-Gated Intrinsic FHN Homeostatic ITI Clearing (`T2`, `321–340`, `n = 20`)

**Mechanism & metric notes:** `refrac_mode = 5` is a 2-variable hysteretic (FHN-type) global inhibitory switch (`u, v`) reading only body state (`total_above` and `E_sens = max(0, mean|s_j|² − 1.5)`), with `refrac_decay = 0` so the DOWN state is absorbing until sensory drive releases it. From rest (`u ≈ 0`), firing requires `≥ ln(1/(1-0.58))/0.04 = 21.7 tu` of fully lit activity. The raw JSON field `mean_quench_tu` records only the first transient dip `≤ LIT_THRESHOLD` inside the 55-tu base window (`C3b = 11.1 tu`, `C4 = 11.1 tu`, `C5 = 10.8 tu`) and is therefore a transient-dip artifact, not the homeostatic timeout; it is omitted from the table below. In the post-training EP probe (`E_sens > 0 ⇒ u ≈ 0 ⇒ v ≈ -0.12 < 0.5`), the switch stays on its inactive branch so inhibition is identically `0.0` (verified across all training EP windows in all `10` homeostat arms `max_refrac_inh_during_ep = 0.0` and all scored T2 rollouts in all `6` T2 homeostat arms `max_refrac_inh_during_roll = 0.0`; T3/T4 arms and the 40-tu T4 persistence probe do not log rollout inhibition); `max e2e ΔC` tests `W_seq` isolation (both twins run the homeostat), not the homeostat itself, and `C3b`/`C4` have no homeostat (`EP Grad Rel Err = N/A`). **`C4` comparator caveat:** `C4_d399_trough_200tu` leaked here (`D→A = 0.1569`, nonzero on `17/20` fresh seeds; dev `0.0219`) and does **not** reproduce `d399`'s `0/20` (config-computed post-trough gap before `enc_lo = 0.05` is `2.33 tu` vs `0.74 tu` at `enc_lo = 0.00`, an untested hypothesis for the leak). **`260-tu` arm:** `C5_sa_fhn_260tu_invariance` is descriptive only (no preregistered test, no `260-tu` control; additionally sets `pm_mu = 42.25` and `freeroll_suppressed = False`).

| Arm (`321–340`, `n = 20`) | Distinct | Ext `-8` Steps (`ITI / Pre / Re / FR`) | `max e2e ΔC` | `max rEP / rRoll` | `max EP Grad Rel Err` | ITI Lit Frac | Cross-Ep `D→A` (`Seeds == 0`) | `J7.5` / `J12` / `Jpg7.5` (Mean ± Across-Seed SD on `J12`) |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| `C3b_unforced_200tu` | `20/20` | `0 / 3840 / 180 / 167154` | `0.0` | `N/A` | `N/A` | `96.7%` | `0.1914` (`3/20`) | `81.0%` / `53.0% ± 32.9%` / `66.5%` |
| `C4_d399_trough_200tu` | `20/20` | `0 / 3840 / 180 / 167154` | `0.0` | `N/A` | `N/A` | `51.8%` | `0.1569` (`3/20`) | `89.5%` / `67.0% ± 22.7%` / `80.0%` |
| `C5_sa_fhn_200tu` | `20/20` | `0 / 3840 / 180 / 167154` | `0.0` | `0.0 / 0.0` | `0.0` | `24.3%` | `0.0000` (`20/20`) | `91.5%` / `73.0% ± 15.3%` / `85.5%` |
| `C5_sa_fhn_liveITI_200tu` | `20/20` | `0 / 3840 / 180 / 167154` | `1.466e-10` | `0.0 / 0.0` | `0.0` | `24.3%` | `0.0000` (`20/20`) | `91.5%` / `73.0% ± 15.3%` / `85.5%` |
| `C5_sa_fhn_260tu_invariance` | `20/20` | `0 / 3840 / 180 / 0` | `0.0` | `0.0 / 0.0` | `0.0` | `17.2%` | `0.0000` (`20/20`) | `92.5%` / `76.0% ± 12.7%` / `86.5%` |

**Family A2 Holm summary:** 5/6 Holm-sig (5/5 improvement/boundary sig; 0/1 comparator contrasts sig) (test 6 duplicates test 1 because both `C5` `D→A` vectors are identically zero; secondary sign-test Holm disagrees on `J12` and `Jpg7.5` at `p = 0.105469`).
- **`A2_iti::D_to_A::C5_sa_fhn_vs_C3b_unforced`** (improvement): diff `-0.1914` (95% CI `[-0.2810, -0.1019]`), `0/3/17`, Wilc raw `0.000015` (Holm `0.000076`, SIG), Sign raw `0.000015` (Holm `0.000076`, SIG)
- **`A2_iti::iti_lit_frac::C5_sa_fhn_vs_C3b_unforced`** (improvement): diff `-72.35 pp` (95% CI `[-72.61, -72.09] pp`), `0/0/20`, Wilc raw `0.000002` (Holm `0.000011`, SIG), Sign raw `0.000002` (Holm `0.000011`, SIG)
- **`A2_iti::T2_J12::C5_sa_fhn_vs_C3b_unforced`** (improvement): diff `+20.00 pp` (95% CI `[+4.59, +35.41] pp`), `10/8/2`, Wilc raw `0.016602` (Holm `0.033203`, SIG), Sign raw `0.038574` (Holm `0.105469`, ns)
- **`A2_iti::T2_Jpg7_5::C5_sa_fhn_vs_C3b_unforced`** (improvement): diff `+19.00 pp` (95% CI `[+5.34, +32.66] pp`), `12/5/3`, Wilc raw `0.005981` (Holm `0.017944`, SIG), Sign raw `0.035156` (Holm `0.105469`, ns)
- **`A2_iti::T2_J12::C5_sa_fhn_vs_C4_trough`** (comparator contrast vs leaky C4): diff `+6.00 pp` (95% CI `[-0.69, +12.69] pp`), `8/10/2`, Wilc raw `0.099609` (Holm `0.099609`, ns), Sign raw `0.109375` (Holm `0.109375`, ns)
- **`A2_iti::D_to_A::C5_liveITI_vs_C3b_unforced`** (improvement): diff `-0.1914` (95% CI `[-0.2810, -0.1019]`), `0/3/17`, Wilc raw `0.000015` (Holm `0.000076`, SIG), Sign raw `0.000015` (Holm `0.000076`, SIG) — duplicates test 1 (identical all-zero C5 D→A vector)
- **Post-hoc supporting finding (`C3b` collapse mechanism):** The exact `6` `C3b` seeds with `J12 ≤ 20%` (`[323, 329, 332, 333, 336, 337]`) are the exact `6` seeds with the largest `C3b` cross-episode `D→A` norms (`0.295–0.680`), whereas the `3` `C3b` seeds scoring `90%` (`[321, 326, 338]`) have `D→A ∈ [0.000, 0.001]`.

---

## 4. Family A3: Generalization to T3 Branching (`accept_bar = 0.65`) & T4 Non-Harm (`321–340`, `n = 20`)

### 4.1 Test 3 (Shared-Hub Context Branching `P→A→B` vs `Q→A→C`)

| Arm (`321–340`, `n = 20`) | Distinct | Teleports | `max e2e ΔC` | `max rEP` | ITI Lit Frac | Cross-Ep Leak | Strict Joint Both (Mean ± Across-Seed SD) | Hub Exit Acc | Hub Dwell (`tu`) |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| `T3_C0_40tu_scaffold` | `20/20` | `2960` | `0.0` | `N/A` | `0.0%` | `0.0004` | `91.00% ± 7.88%` | `98.4%` | `0.971` |
| `T3_C3b_unforced_200tu` | `20/20` | `0` | `0.0` | `N/A` | `96.7%` | `0.1931` | `72.00% ± 17.50%` | `99.0%` | `0.977` |
| `T3_C5_sa_fhn_liveITI_200tu` | `20/20` | `0` | `0.0` | `0.0` | `22.2%` | `0.0007` | `88.00% ± 6.57%` | `98.7%` | `0.974` |

### 4.2 Test 4 (Cyclic Hopping `A→B→C→A` & `40-tu` Autonomous Persistence Horizon)

*Note:* T4 does **not** discriminate the homeostat — unforced `T4_C3b_unforced_200tu` scores `97.5%`, vs `T4_C5_sa_fhn_liveITI_200tu` `95.5%` and `T4_C0_40tu_scaffold` `97.0%`. T4 therefore tests non-harm and measures the autonomous rollout self-quench horizon (`29.54 ± 2.16 tu`; rollout inhibition is not logged in T3/T4 or the 40-tu probe).

| Arm (`321–340`, `n = 20`) | Distinct | Teleports | `max e2e ΔC` | `max rEP` | ITI Lit Frac | Strict Joint ≥ 2 Rev (Mean ± Across-Seed SD) | Mean Fwd / Mouth Hops | `40-tu` Last Lit (`tu`, Mean ± Across-Seed SD; States) |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| `T4_C0_40tu_scaffold` | `20/20` | `2000` | `0.0` | `N/A` | `0.0%` | `97.0% ± 5.7%` | `13.50` / `13.15` | n/a |
| `T4_C3b_unforced_200tu` | `20/20` | `0` | `0.0` | `N/A` | `96.8%` | `97.5% ± 4.4%` | `13.21` / `12.84` | n/a |
| `T4_C5_sa_fhn_liveITI_200tu` | `20/20` | `0` | `3.179e-11` | `0.0` | `24.1%` | `95.5% ± 6.0%` | `12.97` / `12.66` | `29.54 ± 2.16` (`26.9`) |

**Family A3 Holm summary:** 2/5 Holm-sig (2/2 improvement/boundary sig; 0/3 comparator contrasts sig).
- **`A3_gen::T3_xEp_leak::C5_liveITI_vs_C3b_unforced`** (improvement vs C3b): diff `-0.1924` (95% CI `[-0.2325, -0.1523]`), `0/0/20`, Wilc raw `0.000002` (Holm `0.000010`, SIG), Sign raw `0.000002` (Holm `0.000010`, SIG)
- **`A3_gen::T3_joint::C5_liveITI_vs_C3b_unforced`** (improvement vs C3b): diff `+16.00 pp` (95% CI `[+8.39, +23.61] pp`), `14/5/1`, Wilc raw `0.000183` (Holm `0.000732`, SIG), Sign raw `0.000977` (Holm `0.003906`, SIG)
- **`A3_gen::T3_joint::C5_liveITI_vs_C0`** (no-diff contrast vs C0): diff `-3.00 pp` (95% CI `[-7.05, +1.05] pp`), `8/1/11`, Wilc raw `0.123051` (Holm `0.369152`, ns), Sign raw `0.647606` (Holm `1.000000`, ns)
- **`A3_gen::T3_hub_dwell::C5_liveITI_vs_C0`** (no-diff contrast vs C0): diff `+0.0036` (95% CI `[-0.0165, +0.0237]`), `10/0/10`, Wilc raw `0.891022` (Holm `1.000000`, ns), Sign raw `1.000000` (Holm `1.000000`, ns)
- **`A3_gen::T4_2rev::C5_liveITI_vs_C0`** (no-diff contrast vs C0): diff `-1.50 pp` (95% CI `[-5.60, +2.60] pp`), `3/11/6`, Wilc raw `0.613281` (Holm `1.000000`, ns), Sign raw `0.507812` (Holm `1.000000`, ns)

---

## 5. Family A4: Clamp-Removal Boundary & Honest Failure Analysis (`321–340`, `n = 20`)

**Mechanistic disclosures:** (1) `A4a_noITI_noFR` has training **identical to `C5_liveITI` by construction** (`freeroll_suppressed = False` affects evaluation only, so `0.00` match retries and `0` ITI `-8` steps are guaranteed by construction rather than newly discovered). (2) `A4b_zero_ext8_with_retry_T2` vs `A4a` on accuracy was not preregistered; the preregistered test measures the `-10` `rerace_match_retry` spike (`0.00 → 14.05` retries/seed; `-10` filing steps `750 → 4262.5`). (3) `A4c_zero_ext8_no_retry_T2` disables match-retry reraces, so `present_cue` continues key/EP updates on the raced winner even when it is the wrong in-use register (and triggered `2` extra unused-register carvings across `20` seeds: `775` vs `750` filing steps) — thus its `-57.0 pp` drop conflates race failure with key/EP overwriting and filing breakdown. (4) **Exact `16/16` seed correspondence:** the `16` seeds with `retries > 0` in `A4b` (`[321, 322, 323, 324, 325, 326, 329, 330, 331, 332, 333, 334, 335, 338, 339, 340]`) are identically the `16` seeds whose `J12` dropped in `A4c`, while the `4` zero-retry seeds (`[327, 328, 336, 337]`) kept `J12 = 70–80%`.

| Arm (`321–340`, `n = 20`) | Distinct | `max e2e ΔC` | `max rEP / rRoll` | Ext `-8` Steps (`ITI / Pre / Re / FR`) | `-10` Filing Steps | Match Retries / Seed | Headline Accuracy (Mean ± Across-Seed SD) |
|---|---:|---:|---:|---:|---:|---:|---:|
| `A4a_noITI_noFR_T2` | `20/20` | `1.466e-10` | `0.0 / 0.0` | `0 / 3840 / 180 / 0` | `750.0` | `0.00` | T2 `J12 = 74.0% ± 15.7%` (`J7.5 92.0%`, `Jpg 86.5%`) |
| `A4a_noITI_noFR_T3` | `20/20` | `0.0` | `0.0 / n/a` | `0 / 5760 / 240 / 0` | `1000.0` | `0.00` | T3 `Joint = 88.00% ± 6.57%` (`hub = 0.976 tu`) |
| `A4a_noITI_noFR_T4` | `20/20` | `3.179e-11` | `0.0 / n/a` | `0 / 4320 / 120 / 0` | `500.0` | `0.00` | T4 `Joint ≥ 2r = 95.5% ± 6.0%` (`hops = 12.96`) |
| `A4b_zero_ext8_with_retry_T2` | `20/20` | `6.846e-11` | `0.0 / 0.0` | `0 / 0 / 0 / 0` | `4262.5` | `14.05` | T2 `J12 = 71.5% ± 14.6%` (`J7.5 91.5%`, `Jpg 84.0%`) |
| `A4c_zero_ext8_no_retry_T2` | `19/20` | `8.585e-11` | `0.0 / 0.0` | `0 / 0 / 0 / 0` | `775.0` | `0.00` | T2 `J12 = 17.0% ± 30.6%` (`J7.5 21.0%`, `Jpg 18.5%`) |

**Family A4 Holm summary:** 2/5 Holm-sig (2/2 improvement/boundary sig; 0/3 comparator contrasts sig).
- **`A4_clamps::T2_J12::A4a_noITI_noFR_vs_C5`** (no-diff contrast vs C5): diff `+1.00 pp` (95% CI `[-0.44, +2.44] pp`), `2/18/0`, Wilc raw `0.500000` (Holm `1.000000`, ns), Sign raw `0.500000` (Holm `1.000000`, ns)
- **`A4_clamps::T3_joint::A4a_noITI_noFR_vs_C5`** (no-diff contrast vs C5): diff `+0.00 pp` (95% CI `[+0.00, +0.00] pp`), `0/20/0`, Wilc raw `1.000000` (Holm `1.000000`, ns), Sign raw `1.000000` (Holm `1.000000`, ns)
- **`A4_clamps::T4_2rev::A4a_noITI_noFR_vs_C5`** (no-diff contrast vs C5): diff `+0.00 pp` (95% CI `[+0.00, +0.00] pp`), `0/20/0`, Wilc raw `1.000000` (Holm `1.000000`, ns), Sign raw `1.000000` (Holm `1.000000`, ns)
- **`A4_clamps::T2_retries::A4b_zero8_vs_A4a_noITI_noFR`** (boundary/falsifier): diff `+14.0500` (95% CI `[+9.0959, +19.0041]`), `16/4/0`, Wilc raw `0.000031` (Holm `0.000153`, SIG), Sign raw `0.000031` (Holm `0.000153`, SIG)
- **`A4_clamps::T2_J12::A4c_no_retry_vs_A4a_noITI_noFR`** (boundary/falsifier): diff `-57.00 pp` (95% CI `[-73.78, -40.22] pp`), `2/2/16`, Wilc raw `0.000031` (Holm `0.000153`, SIG), Sign raw `0.001312` (Holm `0.005249`, SIG)

### 5.1 Dev-Only Hypotheses (Not Tested on Fresh Seeds `321–340`)

The following mechanistic interpretations were motivated by dev-seed (`101–105`) diagnostics (`dev_diag_c2b.py`, `dev_diag_c5_and_clock.py`, `dev_test_fhn_*.py`) and analytical calculations, and were **not** directly measured or tested on fresh seeds `321–340`:
- Failure of purely local single-register adaptation (`refrac_mode = 1, 2`) due to thermal re-ignition of other registers (analytical Kramers barrier `ΔV/T ≈ 0.24` unused / `0.066` at `within_register λ_max ≈ +0.09`).
- Spontaneous thermal escape of register `A` during `C2b`'s `5.73 tu` closed-gate wait (observed on dev seed traces; not separately instrumented on fresh seeds).
- `C4` leak mechanism: leaving `2.33 tu` of uninhibited time between `pm_quiet_phase_hi = 6.26` and `enc_lo = 0.05` (vs `0.74 tu` at `enc_lo = 0.00`) allowing re-ignition before cue `A`.
- Actual homeostatic quench time inside the ITI (`lit_frac × measured ITI ≈ 34.8 tu` on `200 tu`; last-lit timestamp inside ITI was not logged), resting vs cue-clamped `E_sens` magnitudes (`~1.0` vs `~4.0`, not logged), incumbent lateral-inhibition magnitude (`≈ 7.2`, not logged), and sub-threshold thermal-noise push as the source of `max e2e |ΔC| = 1.466e-10` in live-ITI arms.
- Pacemaker `ω`-scaling (`r² N ω²`) across frequencies, `C2b_scaled` on the `C2c` encode window, and `N = 1600` at `μ = 1` (fresh A1 tested a single `ω = 2π/200`).

---

## 6. Per-Seed Fresh Breakdown (`321–340`, All `20` Seeds)

*Note (`G5`):* `A2` columns display `C5_sa_fhn_200tu` (`C5`), the exact arm used in `A2` paired tests; per-seed `J12` and `D→A` are identical between `C5_sa_fhn_200tu` and `C5_sa_fhn_liveITI_200tu` on all `20/20` seeds.

| Seed | `A1 J12` (`C0 / C2b / C2c / C2d`) | `A2 D→A` (`C3b / C4 / C5`) | `A2 J12` (`C3b / C5`) | `A3 T3` (`C0 / C3b / C5l`) | `A3 T4` (`C0 / C5l`) | `A4 J12` (`a / b / c`, `ret_b`) |
|---|---:|---:|---:|---:|---:|---:|
| `321` | `50% / 40% / 90% / 70%` | `0.000 / 0.080 / 0.000` | `90% / 100%` | `100% / 90% / 90%` | `100% / 90%` | `100% / 70% / 0%` (`28`) |
| `322` | `100% / 60% / 70% / 80%` | `0.102 / 0.161 / 0.000` | `70% / 60%` | `80% / 70% / 85%` | `100% / 100%` | `60% / 80% / 0%` (`25`) |
| `323` | `80% / 40% / 90% / 90%` | `0.346 / 0.008 / 0.000` | `0% / 100%` | `95% / 30% / 85%` | `100% / 90%` | `100% / 90% / 0%` (`11`) |
| `324` | `80% / 50% / 70% / 70%` | `0.190 / 0.344 / 0.000` | `60% / 60%` | `90% / 75% / 85%` | `90% / 100%` | `70% / 60% / 0%` (`2`) |
| `325` | `70% / 80% / 70% / 70%` | `0.007 / 0.345 / 0.000` | `70% / 70%` | `95% / 70% / 90%` | `100% / 90%` | `70% / 80% / 0%` (`12`) |
| `326` | `50% / 70% / 90% / 80%` | `0.001 / 0.000 / 0.000` | `90% / 90%` | `95% / 90% / 95%` | `100% / 90%` | `100% / 100% / 0%` (`18`) |
| `327` | `90% / 70% / 70% / 80%` | `0.172 / 0.274 / 0.000` | `70% / 70%` | `100% / 75% / 75%` | `100% / 90%` | `70% / 70% / 70%` (`0`) |
| `328` | `60% / 90% / 80% / 70%` | `0.142 / 0.045 / 0.000` | `70% / 80%` | `95% / 90% / 100%` | `100% / 100%` | `80% / 80% / 80%` (`0`) |
| `329` | `90% / 30% / 80% / 80%` | `0.457 / 0.118 / 0.000` | `0% / 80%` | `85% / 70% / 90%` | `100% / 100%` | `80% / 60% / 0%` (`16`) |
| `330` | `80% / 70% / 70% / 70%` | `0.063 / 0.623 / 0.000` | `70% / 50%` | `100% / 95% / 90%` | `90% / 90%` | `50% / 70% / 0%` (`26`) |
| `331` | `70% / 70% / 80% / 90%` | `0.235 / 0.243 / 0.000` | `70% / 80%` | `90% / 40% / 80%` | `100% / 100%` | `80% / 80% / 0%` (`22`) |
| `332` | `80% / 70% / 70% / 60%` | `0.295 / 0.000 / 0.000` | `20% / 70%` | `85% / 70% / 90%` | `100% / 80%` | `70% / 40% / 0%` (`30`) |
| `333` | `70% / 50% / 70% / 70%` | `0.457 / 0.163 / 0.000` | `10% / 50%` | `90% / 85% / 85%` | `90% / 90%` | `50% / 60% / 0%` (`12`) |
| `334` | `70% / 40% / 80% / 60%` | `0.070 / 0.028 / 0.000` | `80% / 80%` | `90% / 60% / 80%` | `80% / 100%` | `80% / 80% / 30%` (`16`) |
| `335` | `60% / 70% / 70% / 60%` | `0.089 / 0.000 / 0.000` | `60% / 70%` | `80% / 85% / 85%` | `100% / 100%` | `70% / 80% / 10%` (`2`) |
| `336` | `80% / 60% / 70% / 70%` | `0.395 / 0.093 / 0.000` | `10% / 70%` | `90% / 75% / 95%` | `100% / 100%` | `70% / 80% / 80%` (`0`) |
| `337` | `70% / 40% / 60% / 80%` | `0.680 / 0.134 / 0.000` | `0% / 60%` | `100% / 50% / 90%` | `100% / 100%` | `60% / 70% / 70%` (`0`) |
| `338` | `70% / 50% / 90% / 80%` | `0.000 / 0.074 / 0.000` | `90% / 90%` | `70% / 80% / 80%` | `100% / 100%` | `90% / 50% / 0%` (`17`) |
| `339` | `90% / 50% / 50% / 70%` | `0.129 / 0.398 / 0.000` | `50% / 50%` | `95% / 55% / 90%` | `90% / 100%` | `50% / 50% / 0%` (`15`) |
| `340` | `100% / 40% / 80% / 90%` | `0.000 / 0.006 / 0.000` | `80% / 80%` | `95% / 85% / 100%` | `100% / 100%` | `80% / 80% / 0%` (`29`) |

---

## 7. Dev Summary (`101–105`), Loaded Modules (`P2`) & SHA-256 Artifact Manifest

- **Dev verification (`101–105`, `n = 5`, runtime `713.3s`, `code_sha256` matches frozen lock = `True`):** `A1 J12` `C0/C2b/C2c/C2d = 68.0% / 58.0% / 74.0% / 70.0%`; `A2 D→A` `C3b/C4/C5 = 0.1789 / 0.0219 / 0.0000`; `A3 T3/T4 C5l = 90.0% / 96.0%`; `A4 J12 a/b/c = 68.0% / 80.0% / 16.0%`.

| Loaded Module (`P2`) | Resolved Path | SHA-256 Digest |
|---|---|---|
| `lm_core` | `/Users/parzival/workspace/foundation-lean-integrate2/experiments/lm_core/__init__.py` | `a49d7db2037ef85a9304be338b00d2ea3ea0d6861b461770570ecbcd1fa48a34` |
| `lm_core.organism` | `/Users/parzival/workspace/foundation-lean-integrate2/experiments/lm_core/organism/__init__.py` | `2f69dabe7c9bd47f19b273667b4a65e0520ffd73b7f513fc0ff192a2b65ed794` |
| `lm_core.organism.body` | `/Users/parzival/workspace/foundation-lean-integrate2/experiments/lm_core/organism/body.py` | `ae0541455bec6f3d2e8f958760b6172baf2c6e7a2b60be1868539ffaeb90ef0e` |
| `lm_core.organism.dynamics` | `/Users/parzival/workspace/foundation-lean-integrate2/experiments/lm_core/organism/dynamics.py` | `dd8b211624f1e8e4b63679350319ffdeb2063e153fb505b2ffa942bdd96485ca` |
| `lm_core.organism.filing` | `/Users/parzival/workspace/foundation-lean-integrate2/experiments/lm_core/organism/filing.py` | `9db799b959fb8c740eca87969b3a60055779ed48ddfe5e87dfd02804abea0f09` |
| `lm_core.organism.keys` | `/Users/parzival/workspace/foundation-lean-integrate2/experiments/lm_core/organism/keys.py` | `d0793fd3ac1e5d033279e0b7fc4c05459afeb642e2b088540649bb863a8b2b12` |
| `lm_core.organism.measurements` | `/Users/parzival/workspace/foundation-lean-integrate2/experiments/lm_core/organism/measurements.py` | `bc9861d364c931fc12120ef2aadb2447f90eb517b36d654558ae752e9ed20743` |
| `lm_core.organism.organism` | `/Users/parzival/workspace/foundation-lean-integrate2/experiments/lm_core/organism/organism.py` | `eb5c0dfbb11e8895d9afb8e4653e29ae79abcfe87bac6d06132282d9f8216b59` |
| `lm_core.organism.pacemaker` | `/Users/parzival/workspace/foundation-lean-integrate2/experiments/lm_core/organism/pacemaker.py` | `b19ed768ba7790518b9ce939e60580764911289fb05c7c923eed0d014426421f` |
| `lm_core.organism.substrate` | `/Users/parzival/workspace/foundation-lean-integrate2/experiments/lm_core/organism/substrate.py` | `da5b5746e8f50d43bb70c08dc1795b7c18f0c12dd6258357a1257418e715a8f2` |
| `run_v2_3` | `/Users/parzival/workspace/foundation-scratch/wseq_autonomous_clock/run_v2_3.py` | `7d3b2944a456329dd012fd6b69da6b7d8a80897b9001de510127b3a78196f7fa` |
| `seq_organism_v2_3` | `/Users/parzival/workspace/foundation-scratch/wseq_autonomous_clock/seq_organism_v2_3.py` | `1b073127a687fbd228ba6c57635979e0dd30d47d6ff6c7a8c256f2571ca2287a` |

| Workspace Artifact | SHA-256 Digest |
|---|---|
| [`seq_organism_v2_3.py`](file:///Users/parzival/workspace/foundation-scratch/wseq_autonomous_clock/seq_organism_v2_3.py) | `1b073127a687fbd228ba6c57635979e0dd30d47d6ff6c7a8c256f2571ca2287a` |
| [`run_v2_3.py`](file:///Users/parzival/workspace/foundation-scratch/wseq_autonomous_clock/run_v2_3.py) | `7d3b2944a456329dd012fd6b69da6b7d8a80897b9001de510127b3a78196f7fa` |
| [`PREREG_LOCK.json`](file:///Users/parzival/workspace/foundation-scratch/wseq_autonomous_clock/PREREG_LOCK.json) | `a1dcc46fa95658ba481b8028a6b737f2f497a5536a7c1c9eec30883534a7447c` |
| [`dev_diag_c2b.py`](file:///Users/parzival/workspace/foundation-scratch/wseq_autonomous_clock/dev_diag_c2b.py) | `7db3b973bd76fb51cbc92eb02a8a222e31d8ab7afc060bdaaed496f1e6613633` |
| [`dev_diag_c5_and_clock.py`](file:///Users/parzival/workspace/foundation-scratch/wseq_autonomous_clock/dev_diag_c5_and_clock.py) | `0a30b76934ea53d29d73fb6f2891b2e10d76313d584c6964e6e5a7cfc6be9b0f` |
| [`dev_test_fhn_homeostat.py`](file:///Users/parzival/workspace/foundation-scratch/wseq_autonomous_clock/dev_test_fhn_homeostat.py) | `5bd29ccc65874c384d86e0a62e029f11a29799be9510c59873fed4c60087ff35` |
| [`dev_test_homeo_mechanisms.py`](file:///Users/parzival/workspace/foundation-scratch/wseq_autonomous_clock/dev_test_homeo_mechanisms.py) | `d814577b41295c26b6266c2ec39eed8bf34b8c1ac1ba3316a5064521e1a0bc4f` |
| [`dev_test_fhn_v2.py`](file:///Users/parzival/workspace/foundation-scratch/wseq_autonomous_clock/dev_test_fhn_v2.py) | `d143ac70c6af34e3c133ad546fba7f4feddbd9af48b0626b6c661e7d84c0533a` |
| [`dev_test_fhn_arousal.py`](file:///Users/parzival/workspace/foundation-scratch/wseq_autonomous_clock/dev_test_fhn_arousal.py) | `2734be6d1324c3de9cec9fcd455537e8f8a05c8e3c1caaffbf38104c511e0c2b` |
| [`results_dev.json`](file:///Users/parzival/workspace/foundation-scratch/wseq_autonomous_clock/results_dev.json) | `93b192c1ade81d1f82acd5a57e3d94a291dcd687107a4c8997b252fc39879b26` |
| [`results_fresh_shard_0_of_2.json`](file:///Users/parzival/workspace/foundation-scratch/wseq_autonomous_clock/results_fresh_shard_0_of_2.json) | `f1cffce246a531c0d991f1f8a764ebb5f7355dc83fef521872d4b4ab1bbb067d` |
| [`results_fresh_shard_1_of_2.json`](file:///Users/parzival/workspace/foundation-scratch/wseq_autonomous_clock/results_fresh_shard_1_of_2.json) | `31bc95a7e3f7fc63f89f6edb1d2828232d8244e093ad4b9b5540db28eff17581` |
| [`results_fresh.json`](file:///Users/parzival/workspace/foundation-scratch/wseq_autonomous_clock/results_fresh.json) | `62bdf9cddd96b16098a457c0052acd261866649e71eebb11ef945addd5d94318` |
| [`determinism_py.json`](file:///Users/parzival/workspace/foundation-scratch/wseq_autonomous_clock/determinism_py.json) | `591628f99cc3b702172d356065b4429ee4afcb7d38d85b9bbb8af2b98eb60539` |
| [`determinism_pyO.json`](file:///Users/parzival/workspace/foundation-scratch/wseq_autonomous_clock/determinism_pyO.json) | `9befe3d292d6b6e59c226ef41cae52c92f405e22a2689be63eae77ab7754d256` |
| [`determinism_s322_py.json`](file:///Users/parzival/workspace/foundation-scratch/wseq_autonomous_clock/determinism_s322_py.json) | `1b587f61caf8352f5dc2166a9a69f0084ce9880435b330b7890fa28d8a8d65c7` |
| [`generate_report.py`](file:///Users/parzival/workspace/foundation-scratch/wseq_autonomous_clock/generate_report.py) | `6676f59e160cae8b7b7347eaec4b2c1d7a60d75792eab73f0ab6da74124f0c65` |
| [`audit_crosscheck_extract.json`](file:///Users/parzival/workspace/foundation-scratch/wseq_autonomous_clock/audit_crosscheck_extract.json) | `b4f1cca495901789103cb5448622c0046ad68e02d622228e03c9f4a00e10cd7f` |

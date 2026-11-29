# Stage 4 Post-Lock Audit & Calibration Addendum (`d418_living_amoeba_learning`)

> **Provenance & Immutability Notice:** All `7` locked execution/reporting scripts (`__init__.py`, `d418_engine.py`, `d418_world.py`, `d418_tasks.py`, `check_seed_disjointness.py`, `run_d418.py`, `generate_report.py`), `2` locked dev artifacts (`artifacts/results_dev.json`, `artifacts/seed_disjointness.json`), `PREREG_LOCK.json`, and raw fresh results (`results_d418.json`) remain **100% untouched** (`9/9` live SHA-256 matches verified in `reviews/r1_audit_diagnostics.json`). Because `generate_report.py` is cryptographically locked, `REPORT.md` contains pre-confirmatory template prose that does not adapt to the `4/5` outcome or the Round 1 `claude-opus-5-5` audit findings. **This addendum supersedes all overbroad prose in `REPORT.md` and documents every code defect, relabeled invariant, narrowed claim, exploratory diagnostic, and repository-state reconciliation discovered during independent auditing.**

---

## 1. Exact Preregistered Confirmatory Verdict: **PARTIAL — 4/5 CONFIRMED, 1/5 NOT_CONFIRMED**

Across `n = 20` fresh seeds (`41811..41830`, `m = 5` Holm-Bonferroni `α = 0.05`, exact `2^20` DP Wilcoxon):

| Rung | Preregistered Contrast | Mean Diff ± SD | Wins/Ties/Losses | Exact DP Wilcoxon `p` | Holm Adj `p` | Verdict |
|---|---|---:|---:|---:|---:|---|
| `L1a` | `Intact_Plastic - Frozen_Init` (vs random-walk baseline) | `+5.3955 ± 1.6538` | `20/0/0` | `1.910e-6` | `9.550e-6` | **CONFIRMED** |
| `L1b` | `Intact_Plastic - Shuffled_Outcome` | `+4.9630 ± 2.6575` | `19/0/1` | `3.810e-6` | `1.143e-5` | **CONFIRMED** |
| `L2` | `Intact_Plastic - NoRimNoCurl` (net viability) | `-0.1025 ± 1.6498` | `9/1/10` | `0.574188` | `0.574188` | **NOT_CONFIRMED** |
| `L3` | `Intact_Plastic - Frozen_PostFlip` (zero oracle reset) | `+6.5510 ± 3.3787` | `20/0/0` | `1.910e-6` | `9.550e-6` | **CONFIRMED** |
| `L4` | `Intact_Homeostatic - NoHomeostasis` (`T=2000`, see §2) | `+6.5545 ± 4.2319` | `17/0/3` | `2.670e-5` | `5.340e-5` | **CONFIRMED** |

---

## 2. Locked-Code Defect Disclosure & Exploratory Resolution (Round 1 Blocking Finding #1)

### 2.1 Sign Error in `_nb_bessel_log_i0_and_ratio` (`κ > 18` Asymptotic Branch)
In locked `d418_engine.py` line 605, the Abramowitz & Stegun 9.7.1 asymptotic series for $I_1(\kappa)$ computes the term ratio as `(4.0 - odd2 * odd2) * inv_8k / float(m)`. The correct A&S 9.7.1 ratio (with $\mu = 4\nu^2 = 4$) is `((2m-1)^2 - 4) / (8κm) = (odd2 * odd2 - 4.0) * inv_8k / float(m)`. Every odd-order asymptotic term of $I_1$ therefore has the wrong sign for $\kappa > 18$:

- **Retraction of docstring accuracy claim:** The docstring claim `"~1e-15 accuracy for all kappa >= 0"` is false. Against `scipy.special.i0e`/`i1e` (`reviews/r1_audit_diagnostics.json`):
  - For $\kappa \le 18.0$: locked and fixed formulas are identical and exact to machine precision (`max |ratio err| = 3.33e-16`).
  - For $\kappa > 18.0$: locked `I_1/I_0` jumps discontinuously to `1.0132` at $\kappa = 18.001$ (err `4.14e-2`) and returns `1.0120` vs true `0.9747` at $\kappa = 20.0$ (err `3.73e-2`) — physically impossible ($>1$), flipping the sign of the radial von Mises nudge when aligned.
  - With the 1-line fix `(odd2 * odd2 - 4.0)`, the 9-term series achieves `8.93e-11` error at $\kappa = 18.001$, `2.99e-11` at $\kappa = 20.0$, `4.67e-13` at $\kappa = 30.0$, and `7.55e-15` at $\kappa = 45.0$.

### 2.2 Exact Runtime Exposure & Exploratory Patched-Bessel `L4` Replay (`n = 20` Fresh Seeds)
Executed strictly via standalone exploratory harness `reviews/run_r1_diagnostics.py` (`reviews/r1_audit_diagnostics.json`), leaving locked code and `results_d418.json` untouched (locked `L4` replay matched `results_d418.json` bit-for-bit on `20/20` seeds):

| Arm (`n = 20` Fresh Seeds `41811..41830`) | Max `κ` Observed | Calls with `κ > 18` | Max EP Relax Residual | Unconverged Calls (`res > 1e-6`) | Late Net Viability | Mean `max\|E\|` |
|---|---:|---:|---:|---:|---:|---:|
| `L1 Intact_Plastic` (12,000 EP calls) | `6.3207` | **`0` (0.00%)** | `9.9997e-7` | **`0` (0.00%)** | `+1.9960` | — |
| `L4 Intact_Homeostatic` Locked (40,000 EP calls) | `6.8849` | **`0` (0.00%)** | `1.0000e-6` | **`0` (0.00%)** | `+3.2350` | `28.04` |
| `L4 Intact_Homeostatic` Patched Bessel | `6.8849` | **`0` (0.00%)** | `1.0000e-6` | **`0` (0.00%)** | **`+3.2350` (20/20 bit-exact)** | **`28.04`** |
| `L4 NoHomeostasis` Locked (Buggy `κ > 18`) | `171.4286` | `94.36%` | `113.598` | `94.62%` (rail-clipped) | `-3.3195` | `3416.81` |
| `L4 NoHomeostasis` Patched Bessel (Exploratory) | `171.4286` | `94.34%` | `94.749` | `94.60%` (rail-clipped) | **`-2.7515`** | **`3385.28`** (min `951.55`) |

- **Exploratory Patched-Bessel `L4` Contrast (`Intact_Patched - NoHomeostasis_Patched`, `n = 20`):** Mean diff = **`+5.9865 ± 4.9557`**, median `+6.7900`, Student-t 95% CI `[+3.6672, +8.3058]`, Bootstrap 95% CI `[+3.7705, +7.9841]`, **`18/0/2` wins**, exact `2^20` DP Wilcoxon **`p = 0.00020981` (`220/1048576`)**, exact sign `p = 0.000402`, exact `2^20` perm `p = 0.000107`, LOO `[+5.4942, +6.7026]`.
- **Conclusion:** Homeostatic arms (`L1–L3` and `L4 Intact`) never approach $\kappa = 18$ (`max κ = 6.88`) and converge to `tol = 1e-6` on `100.00%` of production EP calls (`0/52,000` unconverged). The `L4 NoHomeostasis` arm IS exposed to the bug (`94.36%` of calls) once unprojected couplings drive motor oscillators onto the `rail_z = 6.0` rail (`κ = 4 * 6 / 0.14 = 171.43`), where EP relaxation cannot reach an interior fixed point even with the fixed Bessel sign (`94.60%` unconverged). Fixing the sign in exploratory replay leaves `L4 Intact` bit-exact (`20/20`) and yields an even higher win rate (`18/20` vs `17/20`, `p = 2.10e-4`), confirming the defect did not artificially manufacture the `L4` collapse. The 1-line A&S 9.7.1 sign fix is queued for `d419`.

---

## 3. Relabeling Vacuous, Hardcoded, and Unused-Path Invariants (Round 1 Blocking Finding #2)

The following invariant fields in `REPORT.md` §2 and `audit_extract.json` must be interpreted strictly as follows rather than as independent runtime measurements:

1. **`color_permutation_max_prob_diff = 0.0` and `uniform_init_max_err = 0.0` (`verify_tabula_rasa_symmetry`):** Because `motor_hidden_init_max_abs = 0.0` leaves motor oscillators completely uncoupled from sensory/hidden nodes at $t = 0$, relaxing from $z = 0$ yields $z_{\text{motor}} \equiv 0$ and $\text{softmax}(0) = [0.25, 0.25, 0.25, 0.25]$ tautologically for any sensory input. The actual tabula-rasa property at $t = 0$ holds structurally because `body_C[motor, hidden] == 0 + 0j` and the sensory-to-hidden relay coefficients (`0.55, 0.25, 0.20`) are identical across all 4 banks (`entity_bank_sh_symmetry_err = 0.0`).
2. **`audit_c1_ep_invariance` & `ep_measure_contrast` C1 fields:** `max_c4_delta_during_ep` and the four C1 zeros returned by `ep_measure_contrast` are literal `0.0` constants. Furthermore, `audit_c1_ep_invariance()` exercises `_amoeba_substeps_nb(in_c1_ep=True)`, a branch production never executes (production calls `_run_body_window(..., in_c1_ep=False)` for dynamics and `_nb_relax_body_ep_phase()` for EP). The true C1 purity guarantee in production is **structural**: `_nb_relax_body_ep_phase()` contains zero FHN, onset, C2 (`W_seq_c`), `W_ctx`, noise, or C4 terms, and C4 is display-only.
3. **`ep_grad_rel_err = 0.0` in `c1_invariants`:** This key is mislabeled; it measures the ODE state norm difference between active-homeostat and frozen-homeostat windows during the unused `in_c1_ep=True` audit, NOT an EP gradient error. The actual EP-vs-central-finite-difference relative errors on `Seed 41811` (`96` real parameters, `eps = 1e-6`) are `3.565e-3` (`β = 0.004`), `8.942e-4` (`β = 0.002`), and `2.238e-4` (`β = 0.001`).
4. **`fresh_files_present_at_lock: []`:** Hardcoded empty list in `write_prereg_lock()`. The actual pre-lock guard is `_require(not results_d418.json.exists())` (plus full-repo disjointness scan excluding the study directory).
5. **`max_hermiticity_error = 0.0`:** Enforced by construction via `0.5 * (C + C^H)` inside `_enforce_body_coupling_rules()` immediately prior to measuring it. Independently, the curl update (`dC_mh * e^{+iθ}`, `dC_hm * e^{-iθ}`) is Hermitian-preserving by algebraic identity.

---

## 4. Narrowed Claims & Honest Mechanistic Qualifications (Round 1 Blocking Finding #3 + Notes N1–N12)

1. **Scope of Learned vs. Hand-Engineered Steering (superseding `REPORT.md` §1.2, §7.1):**
   - Retract `"100% learned online via local ±β EP"` and `"strictly driven by learned valences"`. Local `±β` von Mises Boltzmann EP genuinely learns all `512` motor↔hidden couplings in `body_C` (and hence all directional attraction/repulsion and bank valence scalars from exact `0.0` at birth), while `Intact` steering combines that learned motor vector with engineered control components: forward SR thrust (`M_sr`/`w_r`), `E_plan` Lie planning fed by world-computed `bank_sectors` and nearest-entity displacement vectors `bank_vecs` (note: `bank_vecs[0]` equals `world.goal_vector()` under an unlabeled bank index, which the name-based `verify_non_linguistic_invariant` does not block), hand-set hazard attenuation (`0.72`/`0.55`/`0.45`), exploration burst threshold (`comb_mag < 0.025`), starvation-agitation thresholds (`0.55`/`0.72`/`0.78`), pre-wired routing of wall nociception to Bank 3, and fixed curl angle `0.42 rad`.
   - **Matched `EP_Only` Exploratory Control (`N5`, `reviews/r1_audit_diagnostics.json`, `n = 20`):** Disabling SR and `E_plan` thrust (`EP_Only_NoSR`, leaving `W_ctx` gain modulation enabled while motor drive comes strictly from `body_C`) vs. matched `EP_Only_NoSR_Shuffled` (also without SR/`E_plan` thrust) yields **`+4.0145 ± 2.0420`** net viability (`19/0/1` wins, exact DP Wilcoxon `p = 3.810e-6`) and **`+0.2711 ± 0.2496`** precision (`15/3/2`, `p = 0.000290`). Thus, local `body_C` motor↔hidden EP learning is necessary and drives substantial outcome-contingent adaptation (`EP_Only_NoSR` late precision `96.01%` vs `Intact` `93.38%`), while SR + `E_plan` supply ~`+0.95` additional viability in `Intact`.
2. **Broken Color-Permutation Equivariance in Production ODE (`W_seq_c` Ring):**
   - `W_seq_c` is initialized as a fixed, non-plastic cyclic ring (`0.02` linking consecutive hidden registers `3→4, 7→8, 11→12, 15→0`, i.e., `Gold→Green→Red→Rim→Gold`, effective gain up to `0.08` during production ODE integration). It is identical across all arms (so paired contrasts are unbiased), but production dynamics are **not** strictly color-permutation-equivariant.
3. **Accurate Framing of `L4` (`use_homeostasis` Bundle):**
   - Narrow `REPORT.md` §1.4 to **"reward-baseline centering plus hard norm projections versus the d414-like uncentered/unprojected regime."** Setting `use_homeostasis = False` toggles 8 coupled mechanisms simultaneously: Huber-clipped reward baseline centering (`r_baseline_ema`), per-bank `C_mh` Frobenius cap (`0.68`), `C_sh`/`C_within` homeostatic restoration pulls, `elig_ep` cap (`4.5`), `gamma_e` (`0.90 -> 0.965`), post-capture trace retention (`0.15 -> 0.85`), `W_ctx` decay (`0.0015 -> 0.0`), and `w_r` clip/baseline init.
   - Boundedness in `Intact` relies directly on hard norm projections (`max ||elig_ep||_F = 4.050` with SD `0.0` = `0.9 * 4.5` pinned on `20/20` seeds; `max ||body_C||_F = 4.150 ± 0.018` at cap). Conversely, `NoHomeostasis` is still rail-bounded (`entry_cap = 6.0`, `rail_z = 6.0`), not literally unbounded.
4. **Honest Qualification of `L3` Polarity Reversal:**
   - Valence inversion is partial seed-by-seed: mean post-flip Green valence inverts `+0.0843 -> -0.0378` and Red inverts `-0.0512 -> +0.0297 ± 0.056` (min `-0.050`); Green-vs-Red precision is `0.6398 ± 0.3163` (`min = 0.0` on seeds `41811` and `41815`); `Intact` post-flip net viability remains negative (`-1.1000 ± 2.7555`); "overall precision" (`0.7822`) includes unflipped Gold; and `Frozen_PostFlip` actively pursues newly toxic Green, inflating `Δ`.
5. **Honest Accounting of `L2` (`NOT_CONFIRMED`) & Exact Capture Ledger:**
   - Primary `L2_MoveGoal_vs_NoRimNoCurl` net viability is **NOT_CONFIRMED** (`-0.1025 ± 1.6498`, `9/1/10`, `p = 0.574188`).
   - Exact capture decomposition (`results_d418.json` / `reviews/r1_audit_diagnostics.json`):
     - `Gold` (`+0.40`): `Intact = 4.05 ± 3.38` vs `NoRimNoCurl = 3.30 ± 2.23` (`ΔGold = +0.75`, `S5` `p = 0.553`, NS → `+0.3000`).
     - `Red` (`-0.35`): `Intact = 2.70 ± 1.59` vs `NoRimNoCurl = 1.55 ± 1.32` (`ΔRed = +1.15` → `-0.4025`).
     - Net arithmetic: `+0.3000 - 0.4025 = -0.1025` (exact because every tick is an act tick, costing `400 × 0.012 = 4.80` in both arms; see note on think/act gate below).
   - **Secondary / exploratory metrics (BH-FDR `q <= 0.05` post primary failure — NOT "confirmed"):**
     - `S6_L2_WallStuckReduction`: `Intact` mean `0.01275` (median `0.0075`) vs `NoRimNoCurl` mean `0.058875` (median `0.0500`), unrounded ratio **`4.62×`**, `17/0/3`, `p = 4.387e-5`, BH `q = 7.493e-5`.
     - `S7_L2_CosGoal`: `Intact` mean `+0.1051` (median `+0.1061`, ~84°) vs `NoRimNoCurl` mean `-0.0198` (median `+0.0363`; negative mean driven by rim-confined seeds `41812, 41821, 41822, 41823, 41828`), `16/0/4`, `p = 0.001986`, BH `q = 0.002184`.
     - `S8_L2_vs_FrozenInit`: `+1.9750 ± 2.1372`, `17/0/3`, `p = 0.000608`, BH `q = 0.000744`.
   - **No untested causal attribution:** `NoRimNoCurl` ablates rim proprioception, Bank-3 nociception, and chiral curl jointly. Higher Red hits in `Intact` (`2.70` vs `1.55`) cannot be uniquely attributed to curl geometry; an organism escaping rim confinement (note `NoRimNoCurl` had `3/20` zero-total-capture seeds `[41822, 41823, 41828]` with `wall_stuck_frac = 0.0675, 0.1025, 0.1575` — confined near the rim region rather than literally motionless — whereas `Intact` had `0/20` zero-total-capture seeds, as seed `41811` recorded `G = 0, R = 1`) simply spends more time traversing the `6`-toxin interior. Moreover, because `r_baseline_ema` rises above `-0.012` after positive captures, `δ < 0` on routine empty ticks, so the `0.42 rad` curl rotates small routine updates too, not exclusively toxin hits.
   - **Complete `L2` Per-Seed Gold & Red Capture Ledger (`results_d418.json`):**

| Seed | Intact `(G, R)` | Intact Stuck | Intact `cos` | NoRim `(G, R)` | NoRim Stuck | NoRim `cos` |
|---:|---|---:|---:|---|---:|---:|
| `41811` | `(0, 1)` | `0.0400` | `-0.040` | `(3, 2)` | `0.0300` | `+0.073` |
| `41812` | `(1, 3)` | `0.0075` | `-0.027` | `(4, 1)` | `0.1275` | `-0.126` |
| `41813` | `(7, 2)` | `0.0075` | `+0.201` | `(4, 0)` | `0.0275` | `+0.057` |
| `41814` | `(3, 1)` | `0.0050` | `+0.130` | `(4, 3)` | `0.0550` | `+0.064` |
| `41815` | `(2, 5)` | `0.0075` | `+0.026` | `(5, 1)` | `0.0400` | `+0.083` |
| `41816` | `(7, 2)` | `0.0075` | `+0.174` | `(5, 0)` | `0.0750` | `-0.055` |
| `41817` | `(2, 1)` | `0.0275` | `+0.013` | `(2, 1)` | `0.0200` | `-0.015` |
| `41818` | `(1, 4)` | `0.0200` | `-0.087` | `(4, 2)` | `0.0650` | `+0.018` |
| `41819` | `(10, 1)` | `0.0150` | `+0.274` | `(8, 3)` | `0.0350` | `+0.141` |
| `41820` | `(2, 2)` | `0.0175` | `+0.082` | `(1, 2)` | `0.0450` | `+0.006` |
| `41821` | `(1, 4)` | `0.0150` | `-0.013` | `(1, 0)` | `0.1175` | `-0.372` |
| `41822` | `(4, 6)` | `0.0000` | `+0.178` | `(0, 0)` | `0.0675` | `-0.201` |
| `41823` | `(1, 4)` | `0.0375` | `-0.115` | `(0, 0)` | `0.1025` | `-0.247` |
| `41824` | `(7, 2)` | `0.0000` | `+0.277` | `(5, 4)` | `0.0250` | `+0.057` |
| `41825` | `(2, 4)` | `0.0100` | `+0.035` | `(4, 3)` | `0.0650` | `-0.040` |
| `41826` | `(10, 2)` | `0.0000` | `+0.335` | `(4, 3)` | `0.0050` | `+0.198` |
| `41827` | `(6, 4)` | `0.0050` | `+0.209` | `(2, 1)` | `0.0375` | `+0.055` |
| `41828` | `(10, 0)` | `0.0025` | `+0.246` | `(0, 0)` | `0.1575` | `-0.315` |
| `41829` | `(1, 2)` | `0.0075` | `+0.028` | `(3, 3)` | `0.0600` | `+0.067` |
| `41830` | `(4, 4)` | `0.0225` | `+0.176` | `(7, 2)` | `0.0200` | `+0.158` |

6. **Additional Mechanistic & Experimental Precision Notes:**
   - **Inactive Think/Act Gate (`N1`):** Because `plan_substeps_per_tick (200) == plan_n_steps (180) + plan_n_polish (20)`, `plan_ready` triggers on the first think tick, making every macro tick an `act` tick (`think_wait_cost` is never paid, world think-mode physics does not execute, and the Observatory `"THINK"` indicator is cosmetic in `d418`).
   - **Surrogate EP Policy Score (`N3`):** `ep_measure_contrast` computes the exact score of the noise-free von Mises equilibrium readout at the executed heading, whereas execution adds ODE noise, SR, `E_plan`, and exploration bursts; thus the three-factor rule is reward-modulated alignment rather than an unbiased policy gradient.
   - **By-Construction Locality & Untested Tumbling (§7.2, §7.3):** Bank-3 wall-nociception locality is enforced by construction (`body_C[motor, hidden 24:32]`), not empirically demonstrated; starvation tumbling runs symmetrically across all arms without a dedicated ablation arm.
   - **Window Normalization (`N7`) & Stream Pairing (`N8`):** `L1` windows have unequal durations (`150, 200, 250, 300` ticks, with `late` overlapping `mature`); per-tick net viability rates confirm monotonic learning (`-0.0060 -> +0.0053 -> +0.0064 -> +0.0067` per tick). Arms share identical initial layouts and body/pacemaker/planner noise streams; respawn RNG and action RNG diverge once trajectories diverge.
   - **Self-Attested Pre-Commit Provenance (`N11`):** Until the parent agent commits `d418_living_amoeba_learning/` to git, lock-before-run ordering is attested by internal UTC timestamps (`PREREG_LOCK.json` + `seed_disjointness.json` at `00:37:21Z`, confirmatory + parity completion at `00:45:19Z`) and live `9/9` SHA-256 verification.

---

## 5. Reconciliation of `../d414_resonant_amoeba_observatory/` Repository State & Observatory Hardening (Round 1 Blocking Finding #4 + N12)

1. **Exact `d414` Git Reconciliation:** `d418` made **zero edits** to `d414_resonant_amoeba_observatory/`. However, the unqualified claim in `REPORT.md` §6 and our initial addendum that `d414` has "zero modified files" was contradicted by pre-existing/parallel working-tree modifications in the repository outside `d418`:
   - `M ../d414_resonant_amoeba_observatory/web/css/observatory.css` (`+2` lines `.stream-row` flex sizing, mtime `Nov 28 16:45:46`)
   - `M ../d414_resonant_amoeba_observatory/web/js/app.js` (`+2/-1` lines `this._streamState` reset fix, mtime `Nov 28 16:23:54`, prior to `d418` creation at `16:42:03`)
   - `?? ../observatory_darkfield_ui/` (untracked parallel UI work)
2. **Committed-`HEAD` Schema Validation:** `d414_resonant_amoeba_observatory/observatory_adapter.py` has **zero diff against committed `HEAD`** (`sha256: 78fac3ed559af674c3bf56cc59ec51a54faa9c4585418f33bf9401873661aa9d`, mtime `Nov 28 08:06:28`). All `120` frames of `artifacts/d418_learning_replay.jsonl` (explicitly labeled as an **illustrative post-unblinding demonstration** on `seed = 41816`, `stride = 8`, `move_goal` at `t = 392`, `flip_all_green_red` at `t = 512`, final `t = 952`) and live `d418_server.py` snapshots were re-validated directly against committed `HEAD` `observatory_adapter.py::normalize_frame_record` (`d414_head_schema_valid_120_frames = true`).
3. **Post-Round-1 Hardening of Non-Locked Observatory Code (`d418_observatory.py`, `d418_server.py`):** Added `MAX_SEED = 2_147_483_647`, `MAX_JSON_BODY_BYTES = 10 MB`, `MAX_WS_MSG_BYTES = 10 MB`, `RecursionError` handlers on HTTP/WS JSON parsing, `Sec-Fetch-Site` (`same-origin`/`none`) guard and `steps = 20` cap on `GET /api/replay/export`, and corrected `generate_learning_replay` event-tick docstrings (`t = 392`, `t = 512`). Re-verified live on `127.0.0.1:18418` (`http_ok = true`, `ws_ok = true`, `cross_site_export = 403`, `deep_recursion_json = 400`, `oversized_seed = 400`, `port_released = true`, `0` bare `ast.Assert`s across all `10` `.py` files including `reviews/run_r1_diagnostics.py`).

---

## 6. Round 2 Audit Errata, Precision Tightening & Timestamp Receipts (`opus_r2_review.md`: `PASS_WITH_MINOR_NOTES`, 0 Blocking)

Following Round 2 `claude-opus-5-5` review (`PASS_WITH_MINOR_NOTES`, all 4/4 Round 1 blocking findings `RESOLVED`), the following minor precisions are placed permanently on record (preserving §1–§5 verbatim above for revision transparency):

1. **Scope & Cause of EP Non-Convergence (Note 1):**
   - Runtime `κ` and `max_ep_res` were directly measured in `L1 Intact` (`max κ = 6.32`, `0/12,000` unconverged) and `L4 Intact` (`max κ = 6.88`, `0/40,000` unconverged). Clean behavior in `L2`, `L3`, and other homeostatic arms is **inferred** from the identical `c_bank_fro_target = 0.68` per-bank cap rather than directly logged. The `+1.9960` `L1 Intact` viability in §2.2 is taken from `results_d418.json` (only `L4` locked replay and `EP_Only` were cross-checked directly against `results_d418.json` inside `run_r1_diagnostics.py`).
   - Non-convergence (`~94.6%`) in `L4 NoHomeostasis` is **not** solely attributed to rail clipping; `run_r1_diagnostics.py` did not log rail-hit counts or step counts, and several seeds stall near `res ≈ 0.3–0.4` (`41811, 41814, 41822, 41826`), which is equally consistent with exhausting the `160`-step budget under `inv_diag ≈ 0.5 / (3.3 + ||C||_F) ≈ 0.01` at `||C||_F ≈ 50` or local non-convexity.
2. **`Intact` vs. `EP_Only_NoSR` Gap Is Exploratory & Non-Significant (Note 2):**
   - Replace `"SR + E_plan supply ~+0.95 additional viability"` with: `Intact` exceeds `EP_Only_NoSR` by `+0.946` on average (`12/20` seeds; exploratory and not statistically significant, `p ≈ 0.10`).
3. **Balanced Summary of Exploratory Patched-Bessel `L4` Replay (Note 3):**
   - Under the fixed Bessel kernel, the `L4` direction survives (`+5.9865 ± 4.9557`, `18/0/2`, `p = 2.10e-4`), while the mean decreased (`6.55 -> 5.99`), SD increased (`4.23 -> 4.96`), `p` rose ~8× (`2.67e-5 -> 2.10e-4`), and individual comparator seeds swung sharply (`41815: +11.76 -> -0.05`; `41822: -0.83 -> -7.62`), reflecting chaotic comparator dynamics. Explicitly: `~94.6%` of `NoHomeostasis` EP calls are unconverged under *either* kernel, so `L4` compares well-posed converged EP plasticity against an ill-posed unprojected regime.
4. **Exact `use_homeostasis` Toggle Inventory (Note 4):**
   - Corrections to §4.3: `W_ctx` decay is `elig_w_decay` (`0.018 -> 0.0`, NOT `0.0015 -> 0.0`); `use_homeostasis` additionally gates the `e_ctx` Frobenius cap (`2.5`, non-binding in `Intact` where max is `0.482`) and per-tick `w_r`/`M_sr` homeostatic decay (`sr_homeo_decay = 0.003`); and the `gamma_e` change (`0.90 -> 0.965`) applies at credit decay (accumulation decays by `0.90` in both arms, giving effective per-tick trace decay `0.81` vs `0.87`).
5. **Exact `W_seq_c` Ring Specification (Note 5):**
   - `W_seq_c` has `16` fixed cyclic links (`m -> (m + 1) % 16`, amplitude `0.02`, of which `4` cross bank boundaries `3->4, 7->8, 11->12, 15->0`), with effective gain `0.02 * 4 * g_roll * ctx_mod` reaching `0.124` at the `ctx_mod = 1.55` cap (`0.08` only at `ctx_mod = 1.0`).
6. **Narrowed Motor-Channel & `W_ctx` Attribution in §4.1 (Note 6):**
   - Scope `"all directional attraction/repulsion"` strictly to the **`body_C` motor channel** (since `Intact` also blends world-supplied `E_plan` directions). In the matched `EP_Only_NoSR` vs `EP_Only_NoSR_Shuffled` control, `W_ctx` plasticity remains active in both arms, so the control demonstrates joint `body_C + W_ctx` EP-coupled adaptation rather than separating `body_C` from `W_ctx` alone.
7. **`d414` Attribution, Live Frontend Serving & Host Timezone Receipts (Note 7):**
   - Attribution of the two uncommitted `../d414_resonant_amoeba_observatory/web/` edits (`observatory.css +2`, `app.js +2/-1`) is not cryptographically established from filesystem metadata alone; both edits are display-only frontend code outside the `observatory_adapter.py` schema path. Note that `d418_server.py` serves the working-tree `../d414_resonant_amoeba_observatory/web/` directory, so the live browser UI includes both uncommitted web edits, while the committed-`HEAD` verification covers `observatory_adapter.py`.
   - Host timezone confirmed via `date +%z`: **`-0700` (MST)** (NOT PST `-0800`). Exact filesystem birth/mtime receipts (`stat -f "%SB | %Sm | %N" -t "%Y-%m-%dT%H:%M:%S%z"`):
     - `__init__.py`: `2026-11-28T16:42:03-0700` (`23:42:03Z`, 55 min before lock)
     - `artifacts/results_dev.json`: `2026-11-28T17:35:06-0700` (`00:35:06Z`, 2 min before lock)
     - `PREREG_LOCK.json`: `2026-11-28T17:37:21-0700` (`00:37:21Z`)
     - `artifacts/seed_disjointness.json`: birth `17:33:55-0700`, mtime `17:37:21-0700` (`00:37:21Z`)
     - `results_d418.json` & `artifacts/py_pyo_parity.json`: `2026-11-28T17:45:19-0700` (`00:45:19Z`, 7m58s after lock)
     - `../d414_resonant_amoeba_observatory/web/css/observatory.css`: birth `2026-11-27T22:48:02-0700`, mtime `2026-11-28T16:45:46-0700`
     - `../d414_resonant_amoeba_observatory/web/js/app.js`: birth `2026-11-27T22:49:54-0700`, mtime `2026-11-28T16:23:54-0700`
8. **Artifact Sync, `L2` Exactness & `d419` Test Plan (Notes 8–10):**
   - `L2`: Explicitly retract `REPORT.md` §1.2's `"eliminate d414's radial Wall-vs-Toxin local-minimum trap"` (rim proprioception + curl reduced `wall_stuck_frac` by `4.62×` in exploratory secondary `S6`, but did not improve primary net viability). Both explanations for the higher Red capture rate (`2.70` vs `1.55`) — more interior traversal vs curl geometry — remain untested. The exact decomposition `ΔV = 0.40·ΔG - 0.35·ΔR = -0.1025` holds because `n_nutrients = 0` and every tick pays `act_thrust_cost = 0.012` (`400 × 0.012 = 4.80`).
   - "Bit-exact" in §2.2 refers to exact equality across the compared rounded summary metrics (`late_netV`, `max_abs_energy`, `max_body_c_norm` to 5–6 decimals on `20/20` seeds), not a full internal state hash.
   - `d418_server.py` now checks `Content-Length` before reading request bodies (`_parse_json_body`, returning `413` on oversized `Content-Length`), `D418ObservatoryAdapter` documents its organism-only `set_manifold_mode` contract, all `10` WebSocket commands + `4` N12 probes (`403`/`400`/`400`/`413`) were re-verified cleanly in a single fresh pass (`artifacts/observatory_verification.json`), and `audit_extract.json` was refreshed via locked `generate_report.py` (`9/9` SHA-256 matches intact). Note: `MAX_SEED` bounds seed values but does not cap `.numba_cache` file count (LRU cache cap queued alongside future Bessel fix, `κ ∈ [0, 200]` unit test vs `scipy.special.i0e`/`i1e`, and `κ > 18` gradcheck).

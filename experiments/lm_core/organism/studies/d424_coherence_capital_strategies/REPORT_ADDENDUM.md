# Stage 7 Post-Audit Addendum & Read-Only Diagnostics (`d424_coherence_capital_strategies`)

This addendum records the verbatim outcome of the independent zero-truncation **`claude-fable-5-2`** Round-1 adversarial audit ([`reviews/fable_r1_review.md`](reviews/fable_r1_review.md), raw JSON receipt `/Users/parzival/.gemini/antigravity/brain/dd0aceef-5284-4719-b3b6-f9bce135a51d/scratch/d424_fable_audit.json`, `97,838` thinking tokens, `$7.796294` USD) and the **13 strictly read-only post-audit diagnostics** ([`reviews/fable_r1_diagnostics.json`](reviews/fable_r1_diagnostics.json)) requested by Fable.

**Immutability Guarantee:** ZERO locked code files (`__init__.py`, `d424_world.py`, `d424_engine.py`, `d424_tasks.py`, `check_seed_disjointness.py`, `run_d424.py`, `generate_report.py`), ZERO locked dev artifacts, `PREREG_LOCK.json`, `results_d424.json`, `audit_extract.json`, and `REPORT.md` were edited after the pre-fresh lock commit (`348be83882a29cfaad0f995caa738d63c9c5ee95`). All `10/10` locked SHA-256 hashes remain `ALL MATCH`. None of the exploratory diagnostics below alters the preregistered confirmatory verdict (**`PARTIAL / FAIL — 3/6 CONFIRMED`**).

---

## 1. Transparent Seed-Block & Provenance Disclosure (`D1`, `D2`, `N6`)

- **Pre-Fresh Lock Timeline (`D1`):** `PREREG_LOCK.json` (`67472a7d9fe079006c8f1f55e0ff67bd09902eb58dbb3d4d77a78478fd8e3b15`, `fresh_files_present_at_lock = []`) was written at `2026-11-30T00:18:29Z` and git-committed at `348be83882a29cfaad0f995caa738d63c9c5ee95` (`2026-11-29T17:18:49-07:00`) strictly **before** any fresh seed executed. The 20-seed confirmatory cohort (`--workers 2`) ran in `425.469s` (`7m05s`), followed immediately by the two fresh `py` vs `pyO` parity runs on seed `42441` (`~1m58s`), matching the `00:27:32Z` parity receipt (`9m03s` total) to the second.
- **Seed Re-Range Disclosure (`42411..42430` -> `42441..42460`, `D2`):** Before locking `PREREG_LOCK.json`, the repository-wide disjointness audit detected pre-existing integer collisions inside `42411..42430`:
  - `42412, 42415, 42416, 42424` appear as RNG seed/tag literals inside pre-existing `d395_nonabelian_rank_control/group_tasks.py`, `d400_frobenius_schur_control/fs_group_tasks.py`, `d400_frobenius_schur_control/d395_replay_lib.py`, and `d406_octahedral_2T_vs_S4/oct24_group_tasks.py` (dated `2026-11-25/26`).
  - `42411..42429` also appear inside pre-existing `d418`/`d419`/`d401` JSON/JSONL telemetry files.
  - **Zero** hits come from any prior `d424` run (`d424_prior_runs_found = false`). The fresh block was therefore set to `42441..42460` (`0` overlaps across `17,950` external JSON and `2,055` external Python files) strictly prior to writing and committing `PREREG_LOCK.json`. We accept Fable's `N6` note that `REPORT.md` should have disclosed this adjustment explicitly (now disclosed here) and that `results_dev.json` should record the code SHA-256 that produced it in future stages.

---

## 2. Point-by-Point Disposition of Fable's Critical Issues (`C1–C3`)

### `C1` — `CC7-2` Confound Audit (Decisive Read-Only Probes `D9` & `D10`)

Fable identified a genuine implementation asymmetry in `d424_engine.py`: the direct positive-scent steering blend (`if pos_s_mag > 0.14: ... alpha_mb = max(s_mb, s_scent)`) resides only inside the `snr_free_energy` (`else:`) branch and not inside `unconditional_wseq`, while `open_side_doorway_with_closer_goal()` sets `scent_range_override = 0.33` (yielding centerline scent `0.164–0.187`, between `0.14` and the `0.22` mapping threshold). Fable proposed two decisive probes (`D9`, `D10`), which we ran read-only on fresh seeds `42441..42448`:

| Exploratory Probe (`n = 8` fresh seeds `42441..42448`) | `snr_free_energy` Eff (Side Hits / 24) | `unconditional_wseq` Eff (Side Hits / 24) | Mean Diff |
|---|---:|---:|---:|
| **Locked `CC7-2` (`W_seq` ON, `scent_range = 0.33`, 20-seed ref)** | `15.3362` (`60/60`) | `6.4776` (`8/60`) | `+8.8586` |
| **`D9`: `w_seq_capital_mode = "off"` on BOTH arms (`scent = 0.33`)** | **`14.8661` (`24/24`)** | **`13.6179` (`21/24`)** | **`+1.2482`** |
| **`D10a`: `W_seq` ON, `scent_range = 0.28` (default world range)** | **`15.0739`** | **`6.1418`** | **`+8.9321`** |
| **`D10b`: `W_seq` ON, `scent_range = 0.40` (above `0.22` map thresh)** | **`15.0739` (`24/24`)** | **`6.1418` (`3/24`)** | **`+8.9321`** |

**Honest Interpretation:**
1. **Confound Confirmed (`~14%` of gap):** With `W_seq` turned completely off (`D9`), `snr_free_energy` retains a real `+1.2482` (`24/24` vs `21/24` side captures) advantage purely from the asymmetric direct-scent blend in `step()`. Thus `CC7-2` is **NOT** purely single-factor as locked.
2. **Primary Habit-Arbitration Effect Also Real (`~86%` of gap):** Turning `W_seq` off restores `unconditional_wseq` from `6.14` (`3/24` side captures) up to **`13.62` (`21/24` side captures)** — proving `unconditional_wseq` is *not* blind to the doorway without `W_seq`! Moreover, shifting `scent_range` either down to `0.28` or up to `0.40` (far above the `0.22` mapping threshold) leaves the `W_seq`-on gap unchanged at **`+8.9321`** (`24/24` vs `3/24`).
3. **Updated Claim Status for `CC7-2`:** Downgraded from *"clean single-factor confirmed"* to **"statistically confirmed (`20/0/0`, Holm `p = 1.14e-5`) with ~86% attributable to `W_seq` habit blinding vs SNR arbitration and ~14% (`+1.25`) attributable to an asymmetric direct-scent steering blend; requires symmetric direct-scent routing in Stage 8 (`d425`) for pure single-factor attribution."**

---

### `C2` — Thermodynamic Ledger Gate Retraction (`D3`)

**Full Concession:** Diagnostic `D3` backs out `Delta_C` across all `280` fresh arm records (`min = 0.0`, `median = 217.015`, `max = 29,179.94`):
- At the code constant `scale = 0.001` (which disagrees with the comment's `0.01`), `min(W + sum I_t - 0.001 * Delta_C) = +27.400` (non-binding / vacuous).
- At the commented constant `scale = 0.01`, **`69/280` arm records turn negative** (min `-235.219`; empirical binding scale `min = 0.00194`, `median = 0.03725`).
- Furthermore, `W`, `sum I_t`, and `Delta_C = max(0, -last_plan_energy)` have incommensurable units, `Delta_C` is a single-tick energy rather than a tracked cumulative delta, and `W` resets across `R3` restarts while `sum I_t` carries over.
- **Retraction:** We **completely retract** any empirical/evidential claim from `min_thermo_ledger_margin_all >= 0`. What remains mathematically valid is strictly the **exact algebraic Sherman–Morrison Matrix Determinant Lemma implementation check** (`max |log det S_T - log det S_0 - sum I_t| = 3.794e-12 < 1e-10` across `225,312` ticks, while noting `I_t = log(1 + q_t)` is `2x` the standard Gaussian mutual information `0.5 * log(1 + q_t)` per `N10`).

---

### `C3` — Secondary Controls `S1`, `S2`, `S4`, `S5`, `S6` (`D4`, `D5`, `D7`, `D13`)

We explicitly accept Fable's `C3` boundary: **no secondary contrast rescues any unconfirmed primary**, and each secondary carries strict scope qualifications:
- **`S4` (`CC7-4` Open Arena, `D4`) — Conceded:** Comparing `Intact` open score (`3.6885 ± 2.5770`) against the fair non-handicapped **`SymmetricWhisker`** arm (`4.2390 ± 2.3829`) yields `mean_diff = -0.5506` (`7/2/11`, exact Wilcoxon `p = 0.4171`, `NOT SIGNIFICANT`). Thus `S4` (`+2.6505` vs `FixedWallHug`, `1.0380 ± 1.9683`) only verifies that `Intact` avoids locking onto the outer perimeter like a hand-coded fixed wall-follower; it does **not** show adaptive chiral modes beat symmetric whiskers in open arenas.
- **`S5` (`CC7-5` Reallocation Ratio, `D5`) — Qualified:** `IsolatedPerBankClips` receives `shock == 0` on obsolete scented decoys and has no decay/unlearning path, pinning its `S5` ratio at the arithmetic ceiling `0.5 * (1/2 + 1/3) = 5/12 = 0.4167` (`observed = 0.4164`). `S5` (`0.827 vs 0.416`, `20/0/0`) is therefore best viewed as a **mechanism verification readout** confirming global `BudgetRule` capital transfer (`[A=0.0018, B=0.0090, D=0.0480, Tox=0.0013]` vs Isolated `[0.015, 0.015, 0.015, 0.0128]`), not an independent performance claim. Crucially, `D5` confirms that despite draining the toxin bank down to `0.0013` (`[0.0, 0.0085]`), **`Intact` suffered `0` post-switch toxin hits (`25` total across all lives) vs `Isolated`'s `2` post-switch (`40` total across all lives)** — showing shared-pool drainage did not break toxin avoidance.
- **`S6` (`CC7-6` Phase Resonator vs Raw Unfiltered, `D13`) — Refined:** We concede `UnfilteredRawNoisy` is pinned at `0.0000` (`20/20`, `6.00/6` noise floors), contradicting the unqualified executive-summary phrase *"ZERO controls pinned at the `0.0000` idle floor"* (which holds strictly for all **6 primary controls**, not secondary `S6`, per `N9`). Importantly, read-only probe **`D13`** (`regime_resonator_alpha = 1.0` on 6 fresh seeds `42441..42446`, keeping coherence gate, carve dwell, switch hysteresis, prototype refinement, and latched pose trace all ON!) collapses to **`0.0000` (`6/6` saturated noise floors on `6/6` seeds)** — proving that the **continuous low-pass resonant filter (`alpha = 0.18`) is singularly necessary** and the other 5 bundled features alone cannot survive the noise regime.
- **`S1` (`CC7-1` Path Length, `D7`) — Clarified:** Contrary to the concern that stalled lives might look "short", `D7` shows `Intact` actually captured **far more** post-relocation goals (`70/80` vs FlatAdditive `41/80`), and restricting strictly to the `n = 17` seeds where **both** arms captured `>= 1` goal still yields a `+3.3948 ± 4.7665` shorter path for `Intact` (`13/0/4`, exact Wilcoxon `p = 0.0150`, perm `p = 0.0074`; `handedness parity 0` eff diff `+0.8845`, `parity 1` eff diff `+2.3764`). Still, `CC7-1` remains **`NOT_CONFIRMED`** under preregistered Holm `m = 6` (`p = 0.1054`, Holm `0.3162`).
- **`S2` (`CC7-2` Side-Doorway Rate):** Directly inherits `C1`'s `~14%` scent-blend confound on the same evaluation lives as `CC7-2`.

---

## 3. Cleanest Confirmed Result (`CC7-6`, `D6`) & Validated Real Effect (`CC7-5`, `D5`)

- **`CC7-6` (`NoisyRegimeChain_Coupled_vs_NoPortalSymRestart`): CLEAN SINGLE-FACTOR CONFIRMATION (`+1.3087 ± 1.8349`, `14/4/2`, Exact DP Wilcoxon `p = 0.001678`, Holm `p = 0.006714`, Pratt-zero `p = 0.0013`, dropping speed-only wins `p = 0.0024`).**
  - Both arms share identical `max_floors = 6`, identical phase-lock resonator, identical noisy/intermittent `regime_sig` (`sigma = 0.58`, `25%` dropout), and identical symmetric `R3` zero-pickle byte kill-and-restart (`0.0` error across all 17 persisted arrays × 60 arm runs). Only effective portal conductance differs (`full` vs `none`).
  - `D6` shows `Intact` captured **`38/60` eval goals vs `26/60`** for `NoPortal` and cut wrong-order dead-ends from **`31/60` -> `20/60`** (comparable discovery goals `20/40` vs `19/40`). All 4 exact ties are transparent: 3 seeds (`42443, 42448, 42452`) had `0` discovery goals on both arms (nothing to chain), and 1 seed (`42442`) had `0/3` vs `0/3` eval captures.
  - Successfully resolves both `d423 N2` (noisy/intermittent partial-observability regime sensing) and `d423 N3` (symmetric `R3` byte restart and matched floor capacity).
- **`CC7-5` (`CrossBankCapital_SharedPool_vs_IsolatedClips`): CONFIRMED (`+4.4239 ± 3.1304`, `19/0/1`, Exact DP Wilcoxon `p = 1.3351e-05`, Holm `p = 6.6757e-05`, `12.91 vs 8.49`, decoys `27 vs 99`).**
  - Clean single-factor toggle of capital-budget pooling scope (`shared_pool` vs `isolated_per_bank` at matched total cap `0.06`), resolving `d421 C6`.
  - Honest `N1` scope note: the confirmed gain specifically tests *shared-pool norm reallocation vs isolated per-bank clips when obsolete banks yield zero shock (no explicit negative unlearning)* under a binding budget (`0.06`, `ep_lr = 44`, `16` substeps).

---

## 4. Honest Summary of `N2–N10` & `O1–O3` Concessions + Stage 8 (`d425`) Design Roadmap

We accept every remaining audit note honestly:
- **`N2` & `N3` (Bundled flags & BudgetRule geometry):** `CC7-1`, `CC7-3`, and `CC7-4` toggled multi-factor bundles; on `CC7-3`, `D11` confirms realised exposure (`1.757 vs 1.550`, `+13.3%`) and fatigue (`1.259 vs 1.000`, `+25.9%`) were not identically matched (yet still yielded a genuine null `11/0/9`, `p = 0.898`). On `BudgetRule`, tangential projection + sphere retraction is directionally equivalent to additive + renormalisation with a rescaled effective step when `g` is scaled; the meaningful physical distinction in `CC7-5` is **global cross-bank coupling vs isolated per-bank normalization**, and in `CC7-1` it is the **efficiency multiplier + metabolic drag** (which require separate single-factor ablations).
- **`N4` (ChiralRing causal coupling & hand-coded wall-glide):** `cpg_drive` saturated at `1.0` (`I_chiral >= 0.824 > 0.50`), leaving `ChiralRing` causally weak (`±30%` curiosity amplitude mostly cancelled by `log`-gradient), and the chiral modes were geometric boundary-tangent heuristics rather than emergent ring-driven kinematics (`D12` shows `b_dens > 0.22` on `54.1%` of labyrinth ticks, yet median terminal chiral capital still fell to `0.043`).
- **`N5`, `N7`, `N8`, `N9`, `O1–O3`:**
  - *Lexical vs conceptual honesty:* `d424_engine.py` uses zero ML libraries, zero backprop, zero discrete graph search, zero GPS, zero pickle, and zero bare `assert`s — while conceptually implementing continuous-time equilibrium propagation (a local physical policy-gradient analogue), exact recursive least squares (Sherman–Morrison), and screened-Poisson soft value diffusion. Unused helpers (`_FIXED_SM_LM_PROJ`, `alpha_cur`) should be removed in Stage 8.
  - *Unified organism parameters (`N7`):* Stage 7 varied `wave_kappa0`, `grad_eps_log`, `capital_budget_sq`, and `ep_lr` across 3 rungs (`CC7-1`, `CC7-2`, `CC7-5`); Stage 8 should evaluate a **single unified default parameter vector** across all rungs (or explicitly declare distinct environmental regimes rather than calling them one organism).
  - *Dev sample size (`D8`):* All 4 dev-cohort means fell in the `41st–75th` percentiles of the 20-seed fresh distribution — illustrating that `n = 4` dev seeds has wide tuning variance (minimum exact two-sided `p = 0.125`), and future dev cohorts should use `n >= 8` disjoint seeds.
  - *Efficiency metric ceiling (`O2`):* `max(0.04, energy)` caps efficiency at `0.65 / 0.04 = 16.25` when captures occur in `<= 10` ticks.

### Concrete Stage 8 (`d425`) Actionable Targets
1. **De-confound `CC7-2` (`C1`):** Move direct positive-scent steering outside the `if inject_wp_psi:` branch so BOTH arms share identical local scent perception; re-test habit arbitration cleanly.
2. **Real thermodynamic ledger (`C2`):** Replace the arbitrary-scale `0.001 * Delta_C` check with a dimensionally consistent, cumulative physical free-energy / dissipation bound (`Delta F_plan` vs `beta W + 0.5 * sum log(1 + q_t)`) that can genuinely fail if violated.
3. **Directional epistemic `I_t` (`CC7-3`):** Replace scalar local exposure modulation with a directional epistemic gradient (`∇_x I(x)` / frontier subspace novelty) + forgetting factor `gamma_f < 1` so Sherman–Morrison actively steers toward unvisited rooms.
4. **Truly emergent chiral motor coupling (`CC7-4` / `N4`):** Couple `ChiralRing` phase/current directly into motor turning torque below saturation (so `I_chiral` is genuinely causal, not clamped at `cpg_drive = 1.0`) and evaluate against an unhandicapped symmetric baseline in both dense and open arenas.
5. **Single-factor `CC7-1` + `n >= 30` power:** Separate efficiency scaling (`reward / Delta_E`) from metabolic drag into clean single-factor ablations and add explicit negative/neutral unlearning baseline to `CC7-5` (`N1`).

---

## 5. Final Sealed Ledger (`d424_coherence_capital_strategies`)

- **Pre-Fresh Lock Commit:** `348be83882a29cfaad0f995caa738d63c9c5ee95` (`PREREG_LOCK.json` SHA-256 `67472a7d9fe079006c8f1f55e0ff67bd09902eb58dbb3d4d77a78478fd8e3b15`)
- **Locked Code & Dev Artifact Integrity:** **`ALL MATCH (10/10)`**
- **Preregistered Confirmatory Verdict (`n = 20`, `42441..42460`, Holm `m = 6`):** **`PARTIAL / FAIL (3/6 CONFIRMED)`**
  - **Clean Single-Factor Confirmed:** `CC7-6` (`+1.309`, Holm `p = 0.0067`, `14/4/2`; resolves `d423 N2 & N3`).
  - **Confirmed with Scope Qualification (`N1`):** `CC7-5` (`+4.424`, Holm `p = 6.68e-5`, `19/0/1`; resolves `d421 C6`, `0` post-switch toxins).
  - **Confirmed Statistically, Partially Confounded (`C1`, `D9/D10`):** `CC7-2` (`+8.859`, Holm `p = 1.14e-5`, `20/0/0`; `~86%` habit-arbitration effect + `~14%` scent-blend confound).
  - **Not Confirmed on Primary:** `CC7-1` (`+1.854`, Holm `p = 0.316`, `13/0/7`; `S1` capture-conditioned path reduction `p = 0.015`), `CC7-4` (`+0.204`, Holm `p = 0.461`, `14/0/6`; `S4` concedes to `SymmetricWhisker` `p = 0.417`), `CC7-3` (`-0.149`, Holm `p = 0.898`, `11/0/9` — true null).
- **Deterministic Runtime & Mathematical Invariants (`225,312` ticks, `7,220,570` PDE substeps):** `0` wall crossings (`209,389` legs), `0` Lyapunov violations (`1,546,156` strictly multi-floor substeps), `0` EP unconverged (`max_res = 1.000e-08`, `herm_err = 0.0`), `±β` EP gradcheck `cos = 1.0000000000` (`O(β²) = 3.9993x / 4.0005x`), 15-term Bessel err `2.303e-16` / `5.551e-16`, SM `logdet` err `3.794e-12 < 1e-10`, `R3` 17-array byte round-trip err `0.0` (`60/60`), bit-exact `python3` vs `python3 -O` parity (`ab0f1335de207e1065b6e952c9e8ea42363839983c037ae557cae38274934768`).

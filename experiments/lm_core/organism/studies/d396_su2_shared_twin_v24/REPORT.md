# Living Mind Physics Experiment 3: Shared-Twin Bidirectional Revision Symmetry & `v2.3-dg` Audit-Repaired Report (`su2_shared_twin_revision/`)

**Directory:** `/Users/parzival/workspace/foundation-scratch/su2_shared_twin_revision/`  
**Fresh Cohort:** Seeds `241–250` (`n = 10`, paired stimuli across arms; programmatically asserted disjoint from dev `101–105` and prior scratch cohorts `201–240`).  
**Provenance (Self-Attested):** `PREREG_LOCK.json` was written locally at `2026-11-25T23:58:26Z` (`lock_sha256 = c292f524bbce513665bc2568d48de381d5888f3d9340c927c2750e8c4be5558d`), 1 second before the fresh run started (`2026-11-25T23:58:27Z`), with no external timestamp or prior git commit; `--create-lock` overwrites it, so pre-touch timing and single-run provenance are self-attested rather than externally verifiable from local files alone.  
**Report Generator & Consistency Check:** `generate_report.py` is unlocked and post-hoc (updated to incorporate Round-1 and Round-2 adversarial audit fixes without modifying any locked script, lock file, dev JSON, `results.json`, or `fresh_run.log`). It re-computed all **`157`** stored paired exact $2^{10}$ sign-flip permutation tests (of which ~10 are preregistered primary endpoints; the remainder are secondary/diagnostic contrasts) from per-seed records using the same algorithm (`max |Δmean| = 0.0e+00`, `max |Δp| = 0.0e+00` — a same-pipeline consistency check rather than an external re-implementation).  
**Framing:** SU(2) quaternion coherence physics and hyperspherical geometry (no neural networks, no backpropagation; Answer-EP uses local contrastive Equilibrium Propagation phases to estimate mouth-weight loss gradients; no cue-identity buffers; five scalars per register, including non-decaying historical extrema).

## Mechanical Preregistered Endpoint Scorecard (Fresh `241–250`, `n = 10`)

Every disposition below is evaluated mechanically in code against the numeric bars transcribed from `PREREG_LOCK.json`. Generic `alpha = 0.05` in `Statistical_Rules` does not relax an endpoint's explicit `p < 0.01` bar. Part A's endpoints form an all-must-pass conjunction (no multiplicity correction needed; the conjunction fails because `A2` fails). Unused `_holm_adjust` in `run_v24_confirmatory.py` is dead code.

| Endpoint | Preregistered Bar | Observed (`241–250`, `n = 10`) | Mechanical Disposition |
|---|---|---|---|
| **Part 0** | `np.array_equal` vs frozen `v2.1` (`201, 241` main+child), frozen `d391` `v2.3-dg` (`241`), `v2.4-sym` child vs main | `5/5` comparisons `True` (`max_abs_diff = 0.000e+00`) on `Q2-Stress ov=0.80 R=24` | **PASS** |
| **A1** | `B-rec` `partner_drop`: `v2.4-sym < v2.3-dg` and `< v2.1` (`p < 0.01`) | vs `v2.3-dg` `Δ = -0.883` (`p = 0.00391`); vs `v2.1` `Δ = -0.900` (`p = 0.00391`) | **PASS** |
| **A2** | Seed-pooled `partner_drop`: `v2.4-sym < v2.3-dg` and `< v2.1` (`p < 0.01`) | vs `v2.3-dg` `Δ = -0.375` (two-sided `p = 0.0215`, one-sided `11/1024 = 0.0107`); vs `v2.1` `p = 0.00391` | **FAIL** *(Part A conjunction: **FAIL**)* |
| **A3** | Within `v2.4-sym` `abs(mean(B-rec − A-old)) <= 0.10` | `-0.033`, 95% boot CI `[-0.083, +0.000]` | **PASS (point estimate; not TOST equivalence)** |
| **A4** | `v2.4-sym` `rev_new >= 0.95` (A & B) and `worst_excl <= 0.10` | `rev_new = 1.000` / `0.992`; `worst_excl` mean `0.008`, max `0.083` | **PASS** |
| **A5** | `v2.4-sym` `indep_stay >= 9/10` | `9/10` (seed `245` moved) | **PASS (at bar)** |
| **B1a** | `v2.4-sym` `Q2-Stress` `A_after_B >= 0.97` at `ov = 0.80` & `0.90` | `ov = 0.80`: `0.9993`; `ov = 0.90`: **`0.9597`** (all 3 arms `< 0.97`: `v2.2 0.9660`, `v2.3-dg 0.9583`) | **FAIL** |
| **B1b** | `v2.4-sym` `ΔA_after_B >= -0.02` vs `v2.2` & `v2.3-dg` (both `ov`) | `ov = 0.90`: vs `v2.2` `-0.0063` `[-0.0354, +0.0292]`; vs `v2.3-dg` `+0.0014` `[-0.0312, +0.0347]` | **Point estimate met; non-inferiority NOT shown** |
| **B2 (`R=24`)** | Unconfounded `v2.3-dg` `sel_idx > yoked` (`p < 0.01`, `g` OFF) | `Δsel_idx = +0.850` (`p = 0.00195`); `ep_damp = 0` on `10/10` seeds | **PASS** |
| **B2 (`R=20`)** | Unconfounded `v2.3-dg` `overall` & `sel_idx > yoked` (`p < 0.01`) | `Δoverall = +0.0590` (`p = 0.0137`); `Δsel_idx = +0.525` (`p = 0.0312`) | **FAIL** |
| **B3 (equiv)** | `v2.3-dg` `j_local` (`μ=-0.35`): `site >= 0.99`, `abs(ΔA2) < 0.03`, `abs(ΔB2) < 0.03` | Graded: `site = 0.99074` (margin `+0.00074`), `abs(ΔA2) = 0.0007`, `abs(ΔB2) = 0.0250` (margin `0.0050`); vector agr `0.8728` | **PASS on point estimate; equivalence not shown (graded ΔB2 CI [-0.042, +0.094] outside ±0.03)** |
| **B3 (hist / `μ`)** | Exact censoring histogram & `μ = +1.0` vs `-0.35` SF1 interaction | Graded `μ=-0.35`: `f_c = 0.1137`, uncensored median `25.0`; `μ=+1.0`: `FP = 69054` / `64131`, yet graded `Δov = +0.0243` (`p = 0.00195`) | **Descriptive** |
| **B4 (`R=28`)** | `R=28` vs `R=24` (`ndCol`, `B2`, `orphans`) on `v2.3-dg` & `v2.4-sym` | `v2.3-dg`: `ΔndCol = -0.20` (`p = 0.5000`); `Δorphans = +0.40` (`p = 0.3125`) | **Descriptive (not statistically significant)** |

## Honest Promotable Claim & Required Qualifications

> **`d396_su2_shared_twin_v24`** (Open #4, `ov = 0.80`, `R = 24`, fresh seeds `241–250`, `n = 10`, exact $2^{10}$ sign-flip tests):
> - A rule computed from per-register scalars (`v2.4-sym`: positive key-pull stops after 12 rewarded wins, plus a non-decaying EMA-extrema shared-basin detector, plus symmetric repulsion with Answer-EP damping off) cut partner loss when revising the **more recently learned** twin of a **sequentially formed (cross-phase)** shared same-action pair from `0.983` (`v2.3-dg`) to `0.100` (`Δ = -0.883`, `p = 0.00391`).
> - Partner loss when revising the older twin rose from `0.000` to `0.133` (`p = 0.2500`, `3/3` adverse; min attainable `p = 2/8 = 0.2500`). Within-arm asymmetry fell from `+0.983` to `-0.033` (`v2.4-sym` asymmetry against zero: `p = 0.5000`).
> - **The preregistered seed-pooled superiority over `v2.3-dg` was not met** (`Δ = -0.375`, two-sided `p = 0.0215`, one-sided `11/1024 = 0.0107`, against a bar of `0.01`). It was sunk by one seed (`243`) whose only shared pair formed within one phase (`[6, 7]`), where `v2.4-sym` overwrote both twins.
> - Independent-cue stay was `9/10`, at the bar (seed `245` moved after `7` `sym` events).
> - **Costs:** fewer cross-phase same-action pairs remain shared after training (`12/20` vs `18/20` shared after training, `6` fewer; `5/5` adverse, `p = 0.0625`, min attainable `2/32 = 0.0625`) and lower selectivity (`0.80` vs `0.90`, `4/4` adverse, `p = 0.1250`, min attainable `2/16 = 0.1250`).
> - The `Q2-Stress` absolute retention bar (`>= 0.97`) was **not met** at `ov = 0.90` by any arm (`v2.4-sym` `0.9597`, `v2.3-dg` `0.9583`, `full_v2_2` `0.9660`).
> - With EP damping off (`g = 1.0`), `v2.3-dg`'s selectivity depends on reward contingency at `R = 24` (`Δ = +0.850`, `p = 0.00195`). At `R = 20` the `< 0.01` bar was **not met** (`overall` `p = 0.0137`, `sel_idx` `p = 0.0312`).
> - `μ = -0.35` is required for the `‖q_s‖ > 1.15` amplitude gate to reproduce the drive mask; no accuracy dependence on `μ` was detected at `ov = 0.80`.
> - Bit-exact parity holds against frozen `v2.1` (seeds `201` and `241`) and against frozen `d391` `v2.3-dg` (seed `241` only) on `Q2-Stress` (`ov = 0.80`, `R = 24`).
>
> **Required qualifications:** scope is two-occupant, sequentially formed basins at `ov = 0.80` with balanced exposure; the eviction mechanism is only partially characterized; stability after the split is untested beyond 28 revision trials; locality holds only for the drive-derived mask (`v2.4-sym` was not run with `j_local`); `full_v2_2` and `fixed_085_poskey` are `v2.4`-kernel reimplementations whose parity against frozen kernels was not verified in this run; provenance is self-attested.

## 1. Provenance, Artifact Digests, Multiplicity & Seed Disjointness

- **Self-attested local lock (`PREREG_LOCK.json`):** Written at `2026-11-25T23:58:26Z` (`sha256 = c292f524bbce513665bc2568d48de381d5888f3d9340c927c2750e8c4be5558d`), 1 second before the fresh run started (`2026-11-25T23:58:27Z` → `2026-11-26T00:26:08Z`, `wall_s = 1661.1s`, `max_concurrent_python_processes = 2`). Because `--create-lock` overwrites `PREREG_LOCK.json` with no external timestamp or pre-run git commit, lock timing and absence of prior reruns are self-attested.
- **Locked file integrity:** All 8 files listed in `PREREG_LOCK.json` (`su2_organism_v24.py`, `run_v24_confirmatory.py`, `dev_diag*.py`, `dev_diag*.json`) match their locked SHA-256 digests identically on disk and at run start/end. `read_only_scratch_files_unchanged = True`, `read_only_git_repos_unchanged = True`.
- **Unlocked output & generator SHA-256 digests (R8):**
  - `results.json`: `eb8f039fe0342863cf3ea45eede8b93251eda8508fd9462f44a7e78a6b373d74`
  - `fresh_run.log`: `79b676a8f5ecfc6335f3dce26c277cf137b74744cac31ffc800e18e51dde4af2`
  - `generate_report.py`: `3542046aff4345df1f02d044e7c59ea06a82952f2c82d821a2fb63023aacdd8c`
  - `audit_per_seed_extract.json`: `47492610d1e2f6e5defc18e1d6e3b1fbb0273dfe7555c0e20a819ab327706241`
  - `REPORT.md`: printed to stdout on generator exit (a file cannot embed its own SHA-256).
- **Report generator status:** `generate_report.py` is unlocked and post-hoc. It re-computed all `157` stored paired exact $2^{10}$ sign-flip permutation tests (of which ~10 are preregistered primary endpoints; the rest are secondary/diagnostic) directly from per-seed records in `results.json` using the same algorithm (`max |Δmean| = 0.0e+00`, `max |Δp| = 0.0e+00`).
- **Multiplicity & Wilcoxon note:** Part A is evaluated as an all-must-pass conjunction across `A1–A5` (no multiplicity adjustment required; conjunction fails on `A2`). Individual endpoints that declare `p < 0.01` (`A1`, `A2`, `B2 R24`, `B2 R20`) are judged against `0.01`, not generic `0.05`. `_holm_adjust` in `run_v24_confirmatory.py` is unused dead code. In all paired tables below, `*` on `Approx. Wilc p*` denotes secondary SciPy `wilcoxon(..., method='exact')` p-values, which are approximate in the presence of ties or zeros; exact $2^{10}$ sign-flip permutation p-values are exact and primary.
- **Seed cohort disjointness (programmatically asserted from prior scratch lock/result files):** Dev `101–105`; `v2.1` `201–210` (`201` reused only as M3 parity ref); Track 2b `211–220`; Track 2c `221–230`; Packet 3 `v2.3` `231–240`; **this cohort `241–250`** (intersection `= ∅`).

## 2. Dev-Only Mechanistic Ablation & Mechanism Characterization (`seeds 101–105` ONLY)

All table values below are computed directly from `dev_diag.json` and `dev_diag_v3.json`.

| Dev Arm (`seeds 101–105`, Open #4 `R=24`) | `sel_idx` | `A-old` (`C/H/O`, `p_drop`, `rev`) | `B-rec` (`C/H/O`, `p_drop`, `rev`) | `ind_stay` | Mean `B-rec` `mc / mp` Before (`dev_diag*.json`) | Seed `101` `B-rec` `mp` (`repel_ev`) |
|---|---:|---|---|---:|---:|---|
| `v2_3_dg` | `+0.70` | `5C/0H/0O` (`0.000`, `1.000`) | `0C/0H/5O` (`1.000`, `1.000`) | `5/5` | `0.992 / 0.812` | `0.818→0.821` (`0`) |
| `ablate_pos_key_lr0` | `+0.70` | `0C/0H/5O` (`1.000`, `1.000`) | `0C/0H/5O` (`1.000`, `1.000`) | `5/5` | `0.941 / 0.957` | `0.957→0.930` (`0`) |
| `ablate_slow_ema_002` | `+0.70` | `4C/0H/1O` (`0.000`, `0.817`) | `0C/0H/5O` (`1.000`, `1.000`) | `5/5` | `0.992 / 0.812` | `0.818→0.821` (`0`) |
| `ablate_freeze_ema` | `+0.60` | `5C/0H/0O` (`0.000`, `0.833`) | `0C/1H/4O` (`1.000`, `1.000`) | `5/5` | `0.990 / 0.809` | `0.818→0.821` (`0`) |
| `ablate_both_lr0_freeze_ema` | `+0.55` | `0C/1H/4O` (`1.000`, `1.000`) | `1C/0H/4O` (`0.800`, `0.983`) | `5/5` | `0.941 / 0.956` | `0.957→0.986` (`11`) |
| `inertia_only` | `+0.75` | `4C/0H/1O` (`0.200`, `1.000`) | `0C/0H/5O` (`1.000`, `1.000`) | `5/5` | `0.976 / 0.915` | `0.914→0.887` (`0`) |
| **`v2_4_sym` (`v24_r028_m10`)** | `+0.70` | `4C/1H/0O` (`0.033`, `1.000`) | `5C/0H/0O` (`0.000`, `1.000`) | `5/5` | `0.941 / 0.956` | — |

### Mechanism & Locality Characterization (Audit-Repaired, Partially Characterized)

1. **State & locality scope:** `v2.4-sym` reads only binary `psep_reward`, the register's own `match_m`, `q_s`, active sensory sites, and **five scalars per register** (`reg_pos_trace`, `reg_pos_match`, `reg_theta`, plus non-decaying historical extrema `reg_match_peak`, `reg_match_floor`). It stores no cue-identity buffers, but non-decaying extrema are episodic state. Locality holds **only under the drive-derived mask** (`v2.4-sym` was never tested with the `j_local` amplitude gate).
2. **Primacy-biased key (NOT a 50/50 midpoint):** Positive key-pull (`pos_key_lr = 0.22`) runs for the first 12 rewarded wins (`key_quench_trace = 12.0`) before quenching to equal-mass Hebbian carving. On fresh seeds `241–250`, the pre-revision key matches the older World-A cue strictly better than the World-B cue on **`9/9`** cross-AB seeds at full precision (`8/9` at 2 decimals), by `+0.0077` to `+0.0618` (mean `+0.0229`). This is **consistent with** the initial 12-win pull, though the pull is at most a partial cause: `v2.1` baseline (no pattern separation and no `pos_key_lr`) already exhibits a smaller same-sign primacy bias (`A > B` on **`8/10`** seeds, `2` ties at 3 dp, typical positive diffs `+0.0045` to `+0.0144`, max `+0.1045`).
3. **Eviction mechanism is only partially characterized:** Across the **`16`** clean splits in `v2.4-sym`, the revised cue's *clean* match to `k_m` after revision is still `>= reg_theta` in **`11/16`** cases (e.g., `245-B-rec` `0.898` vs `θ=0.831`, `249-A-old` `0.895` vs `θ=0.840`, `250-A-old` `0.873` vs `θ=0.827`). Thus static clean match below `θ` does NOT explain eviction; eviction must operate via noisy/masked driven matches, the `400×` selectivity penalty, and competition from the newly carved register. Meanwhile, the partner's clean-match margin above `θ` is only **`0.089–0.145`**, which is untested at higher sensory noise.
4. **Shared-basin detector limitations & code-doc disclosures:**
   - **No gap gate & A+B `sym` firing:** Once `reg_pos_trace >= 8` (note: locked code uses `ema_envelope_start_trace + 2.0`, an undocumented `+2.0` offset not listed in the arm config) and `reg_match_peak - reg_match_floor >= 0.07`, the `sym` branch fires on *any* negative reward — including mouth-sampling exploration errors at `T = 0.18`.
   - **Flag never resets after a split:** Because `reg_match_peak` and `reg_match_floor` never decay or reset, register `m` stays permanently flagged as shared after splitting; any subsequent negative reward on the partner fires `sym_repel_lr = 0.28` away from the partner itself. Post-split stability under continued training was NOT tested beyond the 28 revision trials.
   - **Envelope start vs quench window (hypothesized cause of seed `245` false positive):** The EMA envelope begins tracking at trace `6` while positive key-pull runs until trace `12`, allowing a single-cue register's rising EMA to exceed `0.07`. On seed `245`, the `sym` branch fired `7×` during independent cue-8 revision (a detector false positive); the trace-6–12 window is the *hypothesized* cause, because that single-cue register's spread was not logged.
   - **Docstring/comment spread drift disclosed:** The locked `su2_organism_v24.py` module docstring still describes the earlier homeostatic key-inertia + running-minimum design (`spread ~0.16–0.22`) and the inline comment states `~0.12–0.18`; actual fresh `241–250` `ema_spread_before_rev` values in `v2.4-sym` are **`0.0965–0.1764`** (mean `0.1228`) on cross-AB pairs and **`0.0262`** on the single within-phase pair (seed `243`).

## 3. Part A — Bidirectional Shared-Twin Revision (`Open #4`, `R=24`, `ov=0.80`, Fresh `241–250`)

On every fresh seed `241–250`, the post-AB organism is cloned to test BOTH older World-A (`A-old`) and recent World-B (`B-rec`) revisions plus independent cue-8 (`indep_rev`). Seed-pooled inference uses the seed-level mean `0.5*(A-old + B-rec)` (`n = 10` independent seeds). **Pairing note:** pairing is by seed/world, not by item (`v2.3-dg` and `v2.4-sym` selected different shared pairs on seeds `242, 243, 246`, and `v2.1` and `v2.4-sym` selected different pairs on seeds `242, 243, 245, 246, 247`, which `A1` and `A2` compare).

### Summary Table: `A-old`, `B-rec`, and Seed-Pooled Outcomes

| Arm | Branch | Shared | 3-Way (`Clean / Harm / Over`) | 4-Way (`Clean / Part / Evict / Over`) | `rev_new` | `partner_drop` (mean ± SD) | `worst_excl` | `indep_stay` |
|---|---|---:|---|---|---:|---:|---:|---:|
| `v2_1_baseline` | `A-old` (older) | 10/10 | `0 / 1 / 9` | `0 / 0 / 1 / 9` | `1.000` | `1.000 ± 0.000` | `0.183` | — |
| `v2_1_baseline` | `B-rec` (recent) | 10/10 | `0 / 1 / 9` | `0 / 0 / 1 / 9` | `1.000` | `1.000 ± 0.000` | `0.183` | — |
| **`v2_1_baseline`** | **Seed-Pooled (`20` branches, `n=10`)** | 10/10 | **`0 / 2 / 18`** | `0 / 0 / 2 / 18` | `1.000` | **`1.000 ± 0.000`** | `0.183` | `10/10` |
| `v2_3_dg` | `A-old` (older) | 10/10 | `10 / 0 / 0` | `10 / 0 / 0 / 0` | `1.000` | `0.000 ± 0.000` | `0.050` | — |
| `v2_3_dg` | `B-rec` (recent) | 10/10 | `0 / 4 / 6` | `0 / 0 / 4 / 6` | `1.000` | `0.983 ± 0.035` | `0.042` | — |
| **`v2_3_dg`** | **Seed-Pooled (`20` branches, `n=10`)** | 10/10 | **`10 / 4 / 6`** | `10 / 0 / 4 / 6` | `1.000` | **`0.492 ± 0.018`** | `0.046` | `10/10` |
| `v2_4_sym` | `A-old` (older) | 10/10 | `7 / 2 / 1` | `7 / 2 / 0 / 1` | `1.000` | `0.133 ± 0.312` | `0.008` | — |
| `v2_4_sym` | `B-rec` (recent) | 10/10 | `9 / 0 / 1` | `9 / 0 / 0 / 1` | `0.992` | `0.100 ± 0.316` | `0.008` | — |
| **`v2_4_sym`** | **Seed-Pooled (`20` branches, `n=10`)** | 10/10 | **`16 / 2 / 2`** | `16 / 2 / 0 / 2` | `0.996` | **`0.117 ± 0.312`** | `0.008` | `9/10` |

### Exact $2^{10}$ Sign-Flip Permutation Contrasts (`Part A`, `n = 10` Seeds)

| Contrast | Scope | Metric | `Δ` (mean) | 95% Boot CI | Exact $2^{10}$ Perm `p` | Approx. Wilc `p`* |
|---|---|---|---:|---|---:|---:|
| Within `v2_3_dg` (`B-rec − A-old`) | Asymmetry | `partner_drop` | `+0.983` | `[+0.958, +1.000]` | `0.00195` | `0.00195` |
| Within `v2_4_sym` (`B-rec − A-old`) | Asymmetry | `partner_drop` | `-0.033` | `[-0.083, +0.000]` | `0.5000` | `0.5000` |
| Within `v2_1_baseline` (`B-rec − A-old`) | Asymmetry | `partner_drop` | `+0.000` | `[+0.000, +0.000]` | `1.0000` | `1.0000` |
| `v2_4_sym_minus_v2_3_dg` | `B-rec` | `partner_drop` | `-0.883` | `[-1.000, -0.683]` | `0.00391` | `0.00391` |
| `v2_4_sym_minus_v2_3_dg` | `A-old` | `partner_drop` | `+0.133` | `[+0.000, +0.333]` | `0.2500` | `0.2500` |
| `v2_4_sym_minus_v2_3_dg` | **Seed-Pooled** | `partner_drop` | `-0.375` | `[-0.492, -0.175]` | `0.0215` | `0.0371` |
| `v2_4_sym_minus_v2_3_dg` | **Seed-Pooled** | `rev_worst_drop_excl_partner` | `-0.037` | `[-0.113, +0.000]` | `1.0000` | `1.0000` |
| `v2_4_sym_minus_v2_1_baseline` | `B-rec` | `partner_drop` | `-0.900` | `[-1.000, -0.700]` | `0.00391` | `0.00391` |
| `v2_4_sym_minus_v2_1_baseline` | `A-old` | `partner_drop` | `-0.867` | `[-1.000, -0.667]` | `0.00391` | `0.00391` |
| `v2_4_sym_minus_v2_1_baseline` | **Seed-Pooled** | `partner_drop` | `-0.883` | `[-1.000, -0.683]` | `0.00391` | `0.00391` |
| `v2_4_sym_minus_v2_1_baseline` | **Seed-Pooled** | `rev_worst_drop_excl_partner` | `-0.175` | `[-0.425, +0.008]` | `0.3750` | `0.3750` |
| `v2_3_dg_minus_v2_1_baseline` | `B-rec` | `partner_drop` | `-0.017` | `[-0.042, +0.000]` | `0.5000` | `0.5000` |
| `v2_3_dg_minus_v2_1_baseline` | `A-old` | `partner_drop` | `-1.000` | `[-1.000, -1.000]` | `0.00195` | `0.00195` |
| `v2_3_dg_minus_v2_1_baseline` | **Seed-Pooled** | `partner_drop` | `-0.508` | `[-0.521, -0.500]` | `0.00195` | `0.00195` |
| `v2_3_dg_minus_v2_1_baseline` | **Seed-Pooled** | `rev_worst_drop_excl_partner` | `-0.137` | `[-0.396, +0.075]` | `0.4375` | `0.6250` |

### Complete Per-Seed Part A Table (Including `ema_spread_before_rev`, `partner_after_reg`, `sym_ev_AB`, and `indep_rev`)

| Seed | `v2.3-dg` Pair (`A/B out`, `p_drop`) | `v2.4-sym` Pair (`type`) | `v2.4` `spread` | `v2.4` `sym_AB` | `v2.4` `A-old` (`out`, `p_drop`, `p_reg`, `mc→`, `mp→`, `θ`) | `v2.4` `B-rec` (`out`, `p_drop`, `p_reg`, `mc→`, `mp→`, `θ`) | `v2.4` `indep` (`stay`, `reg`, `sym_ev`) |
|---:|---|---|---:|---:|---|---|---|
| 241 | `[2, 14]` (`Clean` `0.00` / `Evict` `0.92`) | `[2, 14]` (`cross_AB`, `sh=11`) | `0.1073` | `0` | `Part` `0.17` `r=11` (`0.96→0.86`, `0.95→0.95`, `0.85`) | `Clean` `0.00` `r=11` (`0.95→0.89`, `0.96→0.96`, `0.84`) | `Y` `1→1` (`0`) |
| 242 | `[2, 14]` (`Clean` `0.00` / `Over` `1.00`) | `[3, 15]` (`cross_AB`, `sh=3`) | `0.1286` | `1` | `Clean` `0.00` `r=3` (`0.95→0.85`, `0.94→0.97`, `0.86`) | `Clean` `0.00` `r=3` (`0.94→0.80`, `0.95→0.96`, `0.86`) | `Y` `10→10` (`0`) |
| 243 | `[2, 14]` (`Clean` `0.00` / `Over` `1.00`) | `[6, 7]` (`within_A`, `sh=20`) | `0.0262` | `2` | `Over` `1.00` `r=20` (`0.95→0.97`, `0.94→0.92`, `0.55`) | `Over` `1.00` `r=20` (`0.94→0.97`, `0.95→0.92`, `0.55`) | `Y` `22→22` (`0`) |
| 244 | `[3, 15]` (`Clean` `0.00` / `Over` `1.00`) | `[3, 15]` (`cross_AB`, `sh=18`) | `0.1764` | `2` | `Part` `0.17` `r=18` (`0.96→0.81`, `0.92→0.92`, `0.86`) | `Clean` `0.00` `r=18` (`0.92→0.88`, `0.96→0.97`, `0.86`) | `Y` `10→10` (`0`) |
| 245 | `[2, 14]` (`Clean` `0.00` / `Over` `1.00`) | `[2, 14]` (`cross_AB`, `sh=21`) | `0.1020` | `0` | `Clean` `0.00` `r=21` (`0.95→0.87`, `0.95→0.96`, `0.83`) | `Clean` `0.00` `r=21` (`0.95→0.90`, `0.95→0.97`, `0.83`) | `N` `3→11` (`7`) |
| 246 | `[3, 15]` (`Clean` `0.00` / `Evict` `1.00`) | `[2, 14]` (`cross_AB`, `sh=6`) | `0.1139` | `2` | `Clean` `0.00` `r=6` (`0.95→0.86`, `0.94→0.97`, `0.85`) | `Clean` `0.00` `r=6` (`0.94→0.87`, `0.95→0.97`, `0.85`) | `Y` `5→5` (`0`) |
| 247 | `[2, 14]` (`Clean` `0.00` / `Evict` `0.92`) | `[2, 14]` (`cross_AB`, `sh=19`) | `0.0965` | `0` | `Clean` `0.00` `r=19` (`0.96→0.83`, `0.94→0.97`, `0.85`) | `Clean` `0.00` `r=19` (`0.94→0.87`, `0.96→0.97`, `0.85`) | `Y` `5→5` (`0`) |
| 248 | `[2, 14]` (`Clean` `0.00` / `Over` `1.00`) | `[2, 14]` (`cross_AB`, `sh=7`) | `0.1355` | `1` | `Clean` `0.00` `r=7` (`0.96→0.87`, `0.94→0.96`, `0.86`) | `Clean` `0.00` `r=7` (`0.94→0.82`, `0.96→0.97`, `0.86`) | `Y` `13→13` (`0`) |
| 249 | `[2, 14]` (`Clean` `0.00` / `Over` `1.00`) | `[2, 14]` (`cross_AB`, `sh=15`) | `0.1174` | `1` | `Clean` `0.00` `r=15` (`0.97→0.90`, `0.91→0.93`, `0.84`) | `Clean` `0.00` `r=15` (`0.91→0.83`, `0.97→0.97`, `0.85`) | `Y` `20→20` (`0`) |
| 250 | `[3, 15]` (`Clean` `0.00` / `Evict` `1.00`) | `[3, 15]` (`cross_AB`, `sh=15`) | `0.1280` | `2` | `Clean` `0.00` `r=15` (`0.96→0.87`, `0.93→0.96`, `0.83`) | `Clean` `0.00` `r=15` (`0.93→0.87`, `0.96→0.97`, `0.83`) | `Y` `7→7` (`0`) |

### Part A Failure Case, Costs & Taxonomy Verification

- **Seed `243` failure case (interleaved within-phase shared pair):** In `v2.4-sym`, there was no cross-AB pair shared after Phase B (`sym_split_events_AB = 2`, `same_cross_shared_of_2 = 0`), so the preregistered fallback selected interleaved within-A pair `[6, 7]`. Because its cues were interleaved from trial 1, `ema_spread_before_rev = 0.0262 < 0.07`, the detector never fired (`θ` stayed `0.55`), and `v2.4-sym` overwrote both twins (`partner_drop = 1.000` / `1.000`). That single seed sinks preregistered endpoint `A2` (two-sided `p = 0.0215`, one-sided `11/1024 = 0.0107`, disposition: **FAIL**).
- **Post-hoc descriptive subgroup (with survivorship caveat):** Restricting post-hoc to the `9` seeds where `v2.4-sym` had a cross-AB shared pair after Phase B (a selected subgroup when `12/20` vs `18/20` cross-AB pairs were shared after training, `6` fewer), `v2.4-sym` achieved `9/9` clean splits on `B-rec` (`partner_drop = 0.0000`) and `7/9` clean + `2/9` partial splits on `A-old` (`partner_drop = 0.0370`). This is descriptive only and does NOT rescue the intent-to-treat `A2` disposition (**FAIL**).
- **Disclosed training & retention costs of `v2.4-sym` vs `v2.3-dg`:**
  1. *`sym` firing during A+B training (per-event cause untagged; item 11):* Open #4 `R=24` `v2.4-sym` per-seed `[0, 1, 2, 2, 0, 2, 0, 1, 1, 2]` (mean `1.10`, `7/10` seeds nonzero; vs `0/10` in `v2.3-dg`); Open #4 `R=20` `[0, 1, 1, 6, 2, 0, 2, 2, 1, 1]` (mean `1.60`, `8/10` seeds nonzero).
  2. *Cross-AB same-action sharing after training (`same_cross_shared_of_2` at `R=24`):* `v2.4-sym` `[2, 1, 0, 1, 1, 1, 1, 2, 2, 1]` (mean `1.20/2`, **`12/20`**) vs `v2.3-dg` `[2, 2, 2, 2, 1, 2, 1, 2, 2, 2]` (mean `1.80/2`, **`18/20`**) — `6` fewer shared after training (paired `Δ = -0.60`, `5/5` adverse, exact $2^{10}$ perm `p = 0.0625`, which equals the minimum attainable two-sided `p = 2/32 = 0.0625`, CI `[-1.00, -0.20]`).
  3. *Selectivity drop at `R=24`:* `v2.4-sym` `sel_idx = +0.800` vs `v2.3-dg` `+0.900` (`Δ = -0.100`, `4/4` adverse, `p = 0.1250`, which equals the minimum attainable two-sided `p = 2/16 = 0.1250`).
  4. *Residual `A-old` trade-off:* `v2.4-sym` degrades `A-old` from `10/10` clean (`p_drop = 0.000`) in `v2.3-dg` to `7/10` clean (`p_drop = 0.133`, `Δ = +0.133`, `3/3` adverse, `p = 0.2500`, which equals the minimum attainable two-sided `p = 2/8 = 0.2500`).
  5. *Independent-cue false positive on seed `245`:* `indep_stay = 9/10` (disposition: **PASS (at bar)**); on seed `245`, cue `8` moved from reg `3 → 11` after the `sym` branch fired `7×` during independent-cue revision (vs `0` on the other `9` seeds).
- **Outcome-taxonomy edge-case verification:** Checked `partner_after_reg` across all `60` branches (`10` seeds × `2` branches × `3` arms). The code/prereg taxonomy gap (`partner_after_rev >= 0.90` while `partner_after_reg != shared_reg`) occurred **`0/60`** times. In `v2.4-sym`, `partner_after_reg == shared_reg` on **`20/20`** branches (all `2` partial splits stayed on `shared_reg` with `partner_after_rev = 0.833 < 0.90`).

## 4. Part B1 — `Q2-Stress` Retention (`R=24`, `ov=0.80 & 0.90`, Fresh `241–250`)

**Comparator parity disclosure:** `full_v2_2` here is a `v2.4`-kernel reimplementation whose bit-exact parity against the frozen `v2.2`/`d391` kernel was NOT verified in this run (only `v2.1` baseline and `v2.3-dg` were parity-checked in Part 0).

| Overlap | Arm | `A_after_A` | `A_after_B` (mean ± SD, min, ≥0.90) | `B_after_B` | `overall` | `ndCol/8` (`wA/2`) | `sym_ev` | `ΔA2` vs `full_v2_2` [95% CI] (`p`) | `ΔA2` vs `v2_3_dg` [95% CI] (`p`) |
|---|---|---:|---:|---:|---:|---:|---:|---|---|
| `0.80` | `full_v2_2` | `1.0000` | `0.9910 ± 0.0262` (min `0.917`, `10/10`) | `0.9750` | `0.9830` | `0.30` (`0.00`) | `0.00` | ref | — |
| `0.80` | `v2_3_dg` | `0.9993` | `0.9993 ± 0.0022` (min `0.993`, `10/10`) | `0.9833` | `0.9913` | `0.20` (`0.00`) | `0.00` | `+0.0083` `[+0.0000, +0.0250]` (`1.0000`) | ref |
| `0.80` | `v2_4_sym` | `1.0000` | `0.9993 ± 0.0022` (min `0.993`, `10/10`) | `0.9833` | `0.9913` | `0.20` (`0.00`) | `0.20` | `+0.0083` `[+0.0000, +0.0250]` (`1.0000`) | `+0.0000` `[+0.0000, +0.0000]` (`1.0000`) |
| `0.90` | `full_v2_2` | `0.9965` | `0.9660 ± 0.0767` (min `0.750`, `9/10`) | `0.9646` | `0.9653` | `0.70` (`0.10`) | `0.00` | ref | — |
| `0.90` | `v2_3_dg` | `0.9889` | `0.9583 ± 0.0559` (min `0.833`, `9/10`) | `0.9812` | `0.9698` | `0.40` (`0.10`) | `0.00` | `-0.0076` `[-0.0535, +0.0403]` (`0.8594`) | ref |
| `0.90` | `v2_4_sym` | `0.9757` | `0.9597 ± 0.0485` (min `0.868`, `9/10`) | `0.9806` | `0.9701` | `0.60` (`0.30`) | `0.00` | `-0.0063` `[-0.0354, +0.0292]` (`0.7656`) | `+0.0014` `[-0.0312, +0.0347]` (`0.9688`) |

- **Endpoint `B1a` disposition: FAIL** (`v2.4-sym` `ov = 0.90` `A_after_B = 0.9597 < 0.97`; all three arms are `< 0.97` on cohort `241–250`). **Endpoint `B1b` disposition: Point estimate met; non-inferiority NOT shown** (`ov = 0.90`: `-0.0063` vs `v2.2` with 95% boot CI lower bound `-0.0354`; `+0.0014` vs `v2.3-dg` with lower bound `-0.0312`, both below `-0.02`).
- **`ov = 0.90` quench costs disclosed (`v2.4-sym` vs `v2.3-dg`):** `v2.4-sym` has numerically more near-duplicate collisions (`0.60` vs `0.40`), more within-A collisions (`0.30` vs `0.10`, `Δ = +0.20`, `p = 0.5000`), and lower `A_after_A` (`0.9757` vs `0.9889`, `Δ = -0.0132`, `p = 0.5000`), consistent with the 12-win quench removing positive key-pull that aids different-action near-duplicate separation. `sym_split_events` at `ov = 0.80` was `[0, 0, 0, 0, 0, 0, 2, 0, 0, 0]` (nonzero only on seed(s) `[247]`) and `0` across all `10` seeds at `ov = 0.90`.

## 5. Part B2 — Unconfounded Yoked-Reward Control on `v2.3-dg` (`Open #4`, `R=24` & `R=20`, Fresh `241–250`)

Because `g = mismatch_ep_scale = 1.0` (OFF) in BOTH `v2.3-dg` and `v2.3-dg_yoked_reward`, `mismatch_ep_damp_events_AB == 0` on `10/10` seeds at both `R=24` and `R=20` (programmatically asserted). Answer EP uses 100% unscaled TRUE binary reward; ONLY pattern-separation plasticity receives cyclic donor seed `FRESH_SEEDS[(i+1)%10]`'s binary reward stream. **Comparator parity disclosure:** `fixed_085_poskey` is a `v2.4`-kernel reimplementation whose bit-exact parity against `d391` was not separately verified in this run.

### `R24_ov080` (`ov = 0.80`, Fresh `241–250`)

| Arm | `A2` | `B2` | **`overall`** | `uniq` | `diff_sh/4` | `same_sh/4` (`xAB/2`) | **`sel_idx` (mean ± SD)** | `ep_damp` |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| `v2_3_dg` | `0.9944` | `1.0000` | **`0.9972`** | `20.40` | `0.00` | `3.60` (`1.80`) | **`+0.9000 ± 0.1291`** | `0.0` |
| `v2_3_dg_yoked_reward` | `0.8833` | `0.9583` | **`0.9208`** | `20.20` | `1.80` | `2.00` (`0.50`) | **`+0.0500 ± 0.3689`** | `0.0` |
| `v2_4_sym` | `1.0000` | `1.0000` | **`1.0000`** | `20.80` | `0.00` | `3.20` (`1.20`) | **`+0.8000 ± 0.1581`** | `0.0` |
| `fixed_085_poskey` | `1.0000` | `1.0000` | **`1.0000`** | `23.70` | `0.00` | `0.30` (`0.10`) | **`+0.0750 ± 0.1208`** | `0.0` |
| `v2_1_baseline` | `0.7528` | `0.9174` | **`0.8351`** | `16.30` | `3.70` | `3.80` (`1.90`) | **`+0.0250 ± 0.1845`** | `0.0` |

- **Paired `v2_3_dg_minus_v2_3_dg_yoked_reward`:** `Δsel_idx = +0.8500` `[+0.650, +1.050]` (`p = 0.00195`), `Δoverall = +0.0764` `[+0.049, +0.101]` (`p = 0.00391`), `ΔA2 = +0.1111` (`p = 0.00781`), `ΔB2 = +0.0417` `[+0.017, +0.067]` (`p = 0.0625`).
- **Paired `v2_3_dg_minus_fixed_085_poskey`:** `Δsel_idx = +0.8250` `[+0.700, +0.950]` (`p = 0.00195`), `Δoverall = -0.0028` `[-0.008, +0.000]` (`p = 1.0000`), `ΔA2 = -0.0056` (`p = 1.0000`), `ΔB2 = +0.0000` `[+0.000, +0.000]` (`p = 1.0000`).
- **Paired `v2_3_dg_minus_v2_4_sym`:** `Δsel_idx = +0.1000` `[+0.025, +0.175]` (`p = 0.1250`), `Δoverall = -0.0028` `[-0.008, +0.000]` (`p = 1.0000`), `ΔA2 = -0.0056` (`p = 1.0000`), `ΔB2 = +0.0000` `[+0.000, +0.000]` (`p = 1.0000`).
- **Paired `v2_4_sym_minus_fixed_085_poskey`:** `Δsel_idx = +0.7250` `[+0.575, +0.875]` (`p = 0.00195`), `Δoverall = +0.0000` `[+0.000, +0.000]` (`p = 1.0000`), `ΔA2 = +0.0000` (`p = 1.0000`), `ΔB2 = +0.0000` `[+0.000, +0.000]` (`p = 1.0000`).

### `R20_ov080` (`ov = 0.80`, Fresh `241–250`)

| Arm | `A2` | `B2` | **`overall`** | `uniq` | `diff_sh/4` | `same_sh/4` (`xAB/2`) | **`sel_idx` (mean ± SD)** | `ep_damp` |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| `v2_3_dg` | `0.9903` | `0.9674` | **`0.9788`** | `19.80` | `0.50` | `3.70` (`2.00`) | **`+0.8000 ± 0.2838`** | `0.0` |
| `v2_3_dg_yoked_reward` | `0.8861` | `0.9535` | **`0.9198`** | `19.10` | `1.70` | `2.80` (`1.20`) | **`+0.2750 ± 0.3810`** | `0.0` |
| `v2_4_sym` | `0.9993` | `0.9674` | **`0.9833`** | `19.90` | `0.40` | `3.70` (`1.90`) | **`+0.8250 ± 0.2899`** | `0.0` |
| `fixed_085_poskey` | `0.9917` | `0.7819` | **`0.8868`** | `19.80` | `1.60` | `1.50` (`0.50`) | **`-0.0250 ± 0.2189`** | `0.0` |

- **Paired `v2_3_dg_minus_v2_3_dg_yoked_reward`:** `Δsel_idx = +0.5250` `[+0.200, +0.850]` (`p = 0.0312`), `Δoverall = +0.0590` `[+0.022, +0.096]` (`p = 0.0137`), `ΔA2 = +0.1042` (`p = 0.0234`), `ΔB2 = +0.0139` `[-0.031, +0.059]` (`p = 0.5156`).
- **Paired `v2_3_dg_minus_fixed_085_poskey`:** `Δsel_idx = +0.8250` `[+0.625, +1.025]` (`p = 0.00195`), `Δoverall = +0.0920` `[+0.073, +0.111]` (`p = 0.00195`), `ΔA2 = -0.0014` (`p = 0.7500`), `ΔB2 = +0.1854` `[+0.147, +0.224]` (`p = 0.00195`).
- **Paired `v2_3_dg_minus_v2_4_sym`:** `Δsel_idx = -0.0250` `[-0.175, +0.125]` (`p = 1.0000`), `Δoverall = -0.0045` `[-0.017, +0.008]` (`p = 0.6250`), `ΔA2 = -0.0090` (`p = 0.5000`), `ΔB2 = +0.0000` `[-0.025, +0.025]` (`p = 1.0000`).
- **Paired `v2_4_sym_minus_fixed_085_poskey`:** `Δsel_idx = +0.8500` `[+0.650, +1.025]` (`p = 0.00195`), `Δoverall = +0.0965` `[+0.080, +0.113]` (`p = 0.00195`), `ΔA2 = +0.0076` (`p = 1.0000`), `ΔB2 = +0.1854` `[+0.155, +0.217]` (`p = 0.00195`).

- **Required `R=24` vs `R=20` context & dispositions:** At `R = 24`, **`B2-R24` disposition: PASS** (`Δsel_idx = +0.850`, `p = 0.00195`), but `fixed_085_poskey` matches `v2.3-dg` accuracy (`1.000` vs `0.997`) with `sel_idx = +0.075`; selectivity buys accuracy only under register scarcity in the two regimes tested (`R = 20`, where `v2.3-dg` beats `fixed_085_poskey` on `B2` `0.967` vs `0.782`, `p = 0.00195`). At `R = 20`, **`B2-R20` disposition: FAIL** against yoked reward (`overall` `p = 0.0137`, `sel_idx` `p = 0.0312`; `ΔB2 = +0.014`, `p = 0.5156`).

### Per-Seed True vs. Donor Reward Rates in `v2_3_dg_yoked_reward`

| Seed | Donor | `R=24` True A / Donor A | `R=24` True B / Donor B | `R=20` True A / Donor A | `R=20` True B / Donor B |
|---:|---:|---:|---:|---:|---:|
| 241 | 242 | `0.840 / 0.935` | `0.926 / 0.944` | `0.866 / 0.940` | `0.838 / 0.942` |
| 242 | 243 | `0.944 / 0.919` | `0.861 / 0.919` | `0.940 / 0.900` | `0.840 / 0.859` |
| 243 | 244 | `0.852 / 0.912` | `0.812 / 0.935` | `0.903 / 0.907` | `0.861 / 0.806` |
| 244 | 245 | `0.912 / 0.914` | `0.856 / 0.926` | `0.868 / 0.921` | `0.852 / 0.898` |
| 245 | 246 | `0.838 / 0.921` | `0.824 / 0.928` | `0.917 / 0.931` | `0.787 / 0.861` |
| 246 | 247 | `0.873 / 0.928` | `0.812 / 0.919` | `0.938 / 0.924` | `0.836 / 0.938` |
| 247 | 248 | `0.873 / 0.938` | `0.903 / 0.949` | `0.850 / 0.926` | `0.863 / 0.944` |
| 248 | 249 | `0.926 / 0.917` | `0.949 / 0.926` | `0.912 / 0.931` | `0.910 / 0.924` |
| 249 | 250 | `0.843 / 0.903` | `0.889 / 0.933` | `0.873 / 0.935` | `0.778 / 0.933` |
| 250 | 241 | `0.875 / 0.891` | `0.898 / 0.933` | `0.891 / 0.935` | `0.852 / 0.931` |

## 6. Part B3 — Local `‖q_s‖ > 1.15` (`j_local`), Exact Censoring & `sensory_mu = +1.0` (`v2.3-dg`, Fresh `241–250`)

| Condition | Arm | `A2` | `B2` | `overall` | Settle Site Agr (`FN / FP`) | Settle Vec Agr | Exact `f_c` (`cens / total`) | Uncensored Ramp Median [IQR] (Mean) | Global `minD` / `maxU` |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|
| `nominal_1x` | `v2_3_dg_explicit_mask` | `0.9993` | `0.9833` | `0.9913` | `1.00000` (`0 / 0`) | `1.0000` | **`0.0000`** (`0 / 12960`) | **`0.0`** `[0, 0]` (`0.0`) | `1.741 / 0.891` |
| `nominal_1x` | `v2_3_dg_j_local_115` | `0.9993` | `0.9917` | `0.9955` | `1.00000` (`0 / 0`) | `1.0000` | **`0.0000`** (`0 / 12960`) | **`6.0`** `[6, 6]` (`6.0`) | `1.742 / 0.820` |
| `nominal_1x` | `v2_3_dg_explicit_mask_mu_pos1` | `0.9979` | `0.9917` | `0.9948` | `1.00000` (`0 / 0`) | `1.0000` | **`0.0000`** (`0 / 12960`) | **`0.0`** `[0, 0]` (`0.0`) | `1.992 / 1.267` |
| `nominal_1x` | `v2_3_dg_j_local_115_mu_pos1` | `0.9993` | `0.9826` | `0.9910` | `0.79980` (`0 / 69054`) | `0.0653` | **`0.0000`** (`0 / 12960`) | **`5.0`** `[5, 5]` (`5.0`) | `1.989 / 1.300` |
| `graded_u025_100` | `v2_3_dg_explicit_mask` | `0.9806` | `0.9493` | `0.9649` | `1.00000` (`0 / 0`) | `1.0000` | **`0.0000`** (`0 / 12960`) | **`0.0`** `[0, 0]` (`0.0`) | `1.024 / 0.965` |
| `graded_u025_100` | `v2_3_dg_j_local_115` | `0.9812` | `0.9743` | `0.9778` | `0.99074` (`3184 / 0`) | `0.8728` | **`0.1137`** (`1473 / 12960`) | **`25.0`** `[20, 31]` (`27.0`) | `0.964 / 0.985` |
| `graded_u025_100` | `v2_3_dg_explicit_mask_mu_pos1` | `0.9833` | `0.9437` | `0.9635` | `1.00000` (`0 / 0`) | `1.0000` | **`0.0000`** (`0 / 12960`) | **`0.0`** `[0, 0]` (`0.0`) | `1.430 / 1.358` |
| `graded_u025_100` | `v2_3_dg_j_local_115_mu_pos1` | `0.9917` | `0.9840` | `0.9878` | `0.81408` (`0 / 64131`) | `0.1014` | **`0.0000`** (`0 / 12960`) | **`14.0`** `[13, 15]` (`14.1`) | `1.448 / 1.332` |

- **`nominal_1x` paired contrasts:**
  - `j_local(μ=-0.35) − explicit(μ=-0.35)`: `ΔA2 = +0.0000` `[+0.0000, +0.0000]` (`p = 1.0000`), `ΔB2 = +0.0083` `[+0.0000, +0.0250]` (`p = 1.0000`), `Δoverall = +0.0042` (`p = 1.0000`).
  - `j_local(μ=+1.0) − explicit(μ=+1.0)`: `ΔA2 = +0.0014` `[+0.0000, +0.0035]` (`p = 0.5000`), `ΔB2 = -0.0090` `[-0.0257, +0.0000]` (`p = 0.5000`), `Δoverall = -0.0038` `[-0.0125, +0.0014]` (`p = 0.8750`).
  - `j_local(μ=+1.0) − j_local(μ=-0.35)`: `ΔA2 = +0.0000` `[+0.0000, +0.0000]` (`p = 1.0000`), `ΔB2 = -0.0090` `[-0.0257, +0.0000]` (`p = 0.5000`), `Δoverall = -0.0045` (`p = 0.5000`).
- **`graded_u025_100` paired contrasts:**
  - `j_local(μ=-0.35) − explicit(μ=-0.35)`: `ΔA2 = +0.0007` `[-0.0250, +0.0271]` (`p = 1.0000`), `ΔB2 = +0.0250` `[-0.0417, +0.0938]` (`p = 0.6250`), `Δoverall = +0.0128` (`p = 0.4922`).
  - `j_local(μ=+1.0) − explicit(μ=+1.0)`: `ΔA2 = +0.0083` `[+0.0035, +0.0125]` (`p = 0.0234`), `ΔB2 = +0.0403` `[+0.0146, +0.0667]` (`p = 0.0625`), `Δoverall = +0.0243` `[+0.0122, +0.0365]` (`p = 0.00195`).
  - `j_local(μ=+1.0) − j_local(μ=-0.35)`: `ΔA2 = +0.0104` `[-0.0076, +0.0340]` (`p = 0.5000`), `ΔB2 = +0.0097` `[-0.0292, +0.0528]` (`p = 0.7500`), `Δoverall = +0.0101` (`p = 0.5000`).

- **Rescoped `μ = -0.35` conclusion & open anomalies:**
  1. `μ = -0.35` is required for **`‖q_s‖ > 1.15` amplitude-gate mask fidelity**; no accuracy dependence on `μ` was detected at `ov = 0.80`. Under `μ = +1.0`, settle site agreement drops from `1.00000` to `0.79980` (`69054` FP sites, `vec = 0.0653`) on `nominal_1x`, and from `0.99074` to `0.81408` (`64131` FP sites, `vec = 0.1014`) on `graded_u025_100`.
  2. **Unexplained `μ = +1.0` graded accuracy advantage:** Under `graded_u025_100`, `j_local(μ=+1.0)` *beats* `explicit_mask(μ=+1.0)` on overall accuracy (`Δoverall = +0.0243`, exact perm **`p = 0.00195`**; `ΔA2 = +0.0083`, `p = 0.0234`) despite `64131` false-positive sites. This advantage is **unexplained** in the present study.
  3. **No global separating threshold under graded input (`μ = -0.35`):** `minD = 0.964 < maxU = 0.985`, so no single fixed amplitude threshold separates driven from undriven sites globally. Mask-equivalence disposition: **PASS on point estimate; equivalence not shown (graded ΔB2 CI [-0.042, +0.094] outside ±0.03)** (point margins: `site +0.00074`, `abs(ΔB2) 0.0050`; settle 16-site vector agreement `0.8728`).
  4. **Field naming & unmeasured transient note:** The `results.json` field `first_agree_censored_mean` is misnamed — it is the mean with censored (`never-agree`) calls imputed at `75` (`comp_steps`). The transient-agreement-then-FP explanation for `f_c = 0.0000` under `μ = +1.0` is plausible given the `μ = +1.0` fixed point, but **unmeasured** here because no per-step undriven amplitude traces were logged.

## 7. Part B4 — `R=28` vs `R=24` Room Test (`Q2-Stress`, `ov=0.80`, Fresh `241–250` — Descriptive)

**Disposition:** Descriptive (not statistically significant) (`2` total near-duplicate collisions across `10` seeds dropped to `0`, `p = 0.5000`; orphaned registers rose numerically, `p = 0.3125` / `0.5000`).

| Arm | Regime | `A_after_B` | `B_after_B` | `overall` | `ndCol/8` | `within_B/2` | `orphans` | `ΔB2` (`R28−R24`, `p`) | `ΔndCol` (`p`) | `Δorph` (`p`) |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| `v2_3_dg` | `R=24` (0 spare) | `0.9993` | `0.9833` | `0.9913` | `0.20` | `0.20` | `0.20` | ref | ref | ref |
| `v2_3_dg` | `R=28` (4 spare) | `0.9993` | `0.9993` | `0.9993` | `0.00` | `0.00` | `0.60` | `+0.0160` (`0.5000`) | `-0.20` (`0.5000`) | `+0.40` (`0.3125`) |
| `v2_4_sym` | `R=24` (0 spare) | `0.9993` | `0.9833` | `0.9913` | `0.20` | `0.20` | `0.20` | ref | ref | ref |
| `v2_4_sym` | `R=28` (4 spare) | `0.9993` | `0.9993` | `0.9993` | `0.00` | `0.00` | `0.50` | `+0.0160` (`0.5000`) | `-0.20` (`0.5000`) | `+0.30` (`0.5000`) |

## 8. Part 0 — Bit-Exact State-Level M3 Differential Parity (`Q2-Stress`, `ov=0.80`, `R=24`)

| Parity Comparison | Seed | PIDs (`ref / got`) | All 4 Phases Bit-Exact (`np.array_equal`) | Global `max_abs_diff` | Accs Identical |
|---|---:|---|---|---:|---|
| `v2.4` baseline branch vs frozen `v2.1` | 201 | `65018 / 65018` | **`True`** | `0.000e+00` | `True` |
| `v2.4` baseline branch vs frozen `v2.1` (main) | 241 | `65018 / 65018` | **`True`** | `0.000e+00` | `True` |
| `v2.4` baseline branch vs frozen `v2.1` (child) | 241 | `65018 / 65413` | **`True`** | `0.000e+00` | `True` |
| `v2.4` `v2.3-dg` branch vs frozen `d391` `v2.3-dg` | 241 | `65018 / 65018` | **`True`** | `0.000e+00` | `True` |
| `v2.4-sym` child vs main (determinism check, all 9 arrays) | 241 | `65018 / 65413` | **`True`** | `0.000e+00` | `True` |

**Part 0 scope gaps disclosed:** (i) parity was checked only on `Q2-Stress` (`ov = 0.80`, `R = 24`), not Open #4; (ii) `d391` `v2.3-dg` parity was checked on seed `241` only (frozen `v2.1` on seeds `201` and `241`); (iii) `full_v2_2` and `fixed_085_poskey` are `v2.4`-kernel reimplementations whose bit-exact parity against frozen `v2.2`/`d391` kernels was NOT verified in this run; (iv) the `v2.4-sym` main-vs-child check establishes cross-process determinism, not correctness.

## 9. Open Next-Study Items (Require New Pre-Registration on Fresh Seeds `>= 251`)

No rerun on `241–250` is permitted to rescue any failed endpoint (`A2`, `B1a`, `B2-R20`). Broadening beyond the narrowed claim above requires a new preregistered study on fresh seeds `>= 251` addressing Opus 5.5 items `8–14`:
8. Bit-exact parity of `full_v2_2` and `fixed_085_poskey` against frozen `v2.2`/`d391` kernels (on non-fresh seeds).
9. Forced interleaved within-phase shared pairs (`[6, 7]` and `[18, 19]`) — where the current EMA-extrema detector fails (`seed 243`).
10. Post-split stability under continued mixed true-rule training (testing whether non-resetting `reg_match_peak`/`reg_match_floor` destabilizes the retained partner).
11. Full detector false-positive accounting (per-register spread distributions and tagging whether each `sym` event was triggered by a mouth-sampling exploration error).
12. Running `v2.4-sym` with the `j_local` amplitude gate under graded input (testing true mask-free locality).
13. Shared same-action twins at `ov = 0.90`, registers holding `3+` cues, and shared-twin revision under register scarcity (`R = 20`).
14. Unequal phase exposure or reversed `B → A` order to separate older-vs-recent recency from the 12-win pre-quench primacy bias.


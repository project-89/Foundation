# CB-012A Result: Background Drift Resolved — Free Living-Lattice Dipole Surfing Symmetric Within ±1.6% (95% CI; All 32/32 Worlds Inside ±15%)

## Plain-English Summary

### 1. What hypothesis were we testing?
In our previous flagship experiment (`CB-011`), an unpinned three-dimensional topological knot surfed away from a cooled region and toward a warmed region, conserved momentum honestly into the living bond field, and obeyed the First and Second Laws of Thermodynamics. The **only** registered check that failed was the two-way dipole symmetry test—where the knot was pushed in one direction by a cold-left/warm-right patch and in the opposite direction by a warm-left/cold-right patch. We hypothesized that this miss was **not** a real one-way flaw in the living lattice, but simply a shared random background drift inside each simulated world that pushed both forward and reversed runs in the same direction because the earlier test lacked a matched no-drive baseline.

### 2. Did it pass?
**Yes — decisively (`DRIFT_RESOLVED`, passing every single integrity check and every preregistered statistical gate).** On thirty-two brand-new simulated worlds, the original unsubtracted test failed again right on cue—passing only half the worlds—confirming the exact artifact we saw before. The moment we subtracted each world's matched zero-drive background run, the shared drift vanished: every single world pushed cleanly in both directions within the preregistered symmetry tolerance (all thirty-two worlds stayed well inside fifteen percent imbalance, with an ensemble average imbalance indistinguishable from zero), sample mean-squared symmetry error fell more than sixtyfold (root-mean-squared error fell roughly eightfold), and the test for any real directional bias came back completely null.

### 3. Mechanically, why did it behave that way?
Because the thermal lattice fluctuates randomly in space, each finite simulated box happens to have a mild random stiffness tilt in one direction or the other at any given time. When you apply a forward dipole and a reversed dipole on that same thermal realization without subtracting an unperturbed reference run, that shared tilt adds to one polarity and subtracts from the other, making symmetric motion look lopsided. Subtracting the matched zero-drive run cancels that shared tilt cleanly—revealing that the living lattice pushes the unpinned knot symmetrically within the preregistered tolerance in both directions (individual worlds still retain a few percent of ordinary thermal scatter, as expected for finite thermal boxes), amplifies the push cleanly closer to the phase boundary than far away, and—in an extra descriptive comparison outside the primary statistical family—more than doubles the surfing push relative to a linearized non-living feed-forward stand-in built from paired frozen-bond baths.

### 4. What does this tell us to try next?
This cleanly resolves the single open statistical miss from `CB-011` without rewriting history (`CB-011`'s original registered `FAIL` verdict remains untouched as historical provenance). With free-body dipole surfing symmetry verified on a living lattice, the next highest-leverage scientific step is **`CB-013`**: deriving bond inertia, elasticity, and a physical internal clock microscopically from spin dynamics and running the non-circular five-dimensional curvature-response sign test.

---

## Technical Details & Receipts

- **Experiment ID:** `CB-012A` (fresh disjoint Philox-4x32-10 namespace `0xCB12A000`, confirmatory stages `{"calib": 11, "live": 12}`, fixed `N = 32` blocks, zero interim outcome peeking).
- **Pre-Run Locked Commit:** `c13abf0bf17e5cc961784c27255c2ad8e0b05f29` (`git_dirty = False`, `--require-clean-git` enforced, `pre_run_bundle_sha256 = 58c7e2051e80bdaaf0c4da4418adfe692fb9feeda3e9b2078e2b8b8e80b4b0c5`, C99 engine `078c9a7b0e549bf23eb7387c9a2c9d8542f812d8477c818914aa7eed14a93870`; deterministic stage `6.45 s` + confirmatory block-phase runtime `394.4 s` across 8 workers).
- **Multi-Model Review Record:** Archived in `review-012a.md` — Pre-Run cleared with `0 P0 / 0 P1` (`claude-opus-5-5 [xhigh]` R1 `GO-WITH-REVISIONS`, `gpt-6.3-astra [xhigh]` R1 → R2 `GO`); Post-Run cleared with `0 P0 / 0 P1` (`PASS-WITH-NOTES` from both `claude-opus-5-5 [xhigh]` and `gpt-6.3-astra [xhigh]`, including independent bit-exact deterministic replay of Stage 99 and `block_01`).
- **Primary Verdict:** **`DRIFT_RESOLVED`** (`G0_global = True`, `14/14` integrity checks PASS, read-only `--audit-only --require-clean-git` `full_exact_match = True`, `max_p_holm_diff = 0.00e+00`).

### Primary `M = 7` Unified Holm–Bonferroni Family (`N = 32`, $\alpha = 0.05$)

| Gate | Exact Test & Statistic | Raw $p$ | Holm-Adjusted $p$ | Result |
|---|---|---:|---:|---|
| **`G1_cooling_push`** | Exact 1-sided Wilcoxon ($x_{+,n} > 0$, $W = 528/528$) | $2.328 \times 10^{-10}$ | $1.397 \times 10^{-9}$ | **PASS (`32/32`)** |
| **`G2_warming_pull`** | Exact 1-sided Wilcoxon ($-x_{-,n} > 0$, $W = 528/528$) | $2.328 \times 10^{-10}$ | $1.397 \times 10^{-9}$ | **PASS (`32/32`)** |
| **`G3_far_pos_and_near_over_far`** | IUT max-$p$ of 4 exact 1-sided Wilcoxon linear inequalities ($u_1..u_4$, all $W = 528/528$) | $2.328 \times 10^{-10}$ | $1.397 \times 10^{-9}$ | **PASS (`32/32`)** |
| **`G4_signed_symmetry_tost`** | IUT TOST on signed $s_b$ within $\pm 0.15$ (both bounds $W = 528/528$) | $2.328 \times 10^{-10}$ | $1.397 \times 10^{-9}$ | **PASS (`32/32`)** |
| **`G5a_crn_drift_correlation`** | IUT Fisher-$z$ ($\rho > 0.5$): $r_+ = +0.9630$ ($z = 7.73$), $r_- = +0.9770$ ($z = 9.04$) *(normal-tail approx $< 10^{-10}$; 99.9% lower CI on $r_+ \approx 0.88 > 0.5$)* | $5.173 \times 10^{-15}$ | $3.621 \times 10^{-14}$ | **PASS** |
| **`G5b_squared_residual_location`** | Exact 1-sided Wilcoxon on $v_b = \tfrac{1}{2}(d_{+,n}+d_{-,n})^2 - r_{\mathrm{dip}}^2$ ($W = 515/528$; signed-rank location under null sign-symmetry) | $2.049 \times 10^{-8}$ | $4.098 \times 10^{-8}$ | **PASS** |
| **`G6_intrinsic_asymmetry`** | Exact 2-sided Wilcoxon ($s_b \neq 0$, $W = 261$, $\mathrm{med}(s_b) = +0.00432$) | $0.9632$ | $0.9632$ | **Null (No Detected Bias)** |

### Key Measured Observables, Retained `CB-011` Companion & Paired Frozen-$K$ Controls

| Observable | Mean $\pm$ SE (`N = 32`) | SD / Range | Notes |
|---|---:|---:|---|
| Corrected cooling push $x_{+,n}$ | $+0.3935 \pm 0.0032$ | SD $0.0183$ · $[+0.3588, +0.4282]$ | Living `CliffordCLR` ($t_{\mathrm{near}} = 3.20$) |
| Corrected warming pull $x_{-,n}$ | $-0.3938 \pm 0.0027$ | SD $0.0151$ · $[-0.4248, -0.3696]$ | Living `CliffordCLR` ($t_{\mathrm{near}} = 3.20$) |
| Corrected near residual $r_{\mathrm{dip}}$ | $-0.00026 \pm 0.00304$ | SD $0.0172$ · $[-0.0415, +0.0358]$ | Consistent with zero ($-0.085\,\mathrm{SE}$) |
| Signed symmetry residual $s_b$ | $-0.00093 \pm 0.00750$ (`95% CI [-1.62%, +1.44%]`) | SD $0.0424$ · $[-0.1020, +0.0853]$ | Mean $|s_b| = 3.48\%$, $\max |s_b| = 10.20\% < 15\%$ on `32/32` blocks |
| Unsubtracted sum $d_{+,n} + d_{-,n}$ | $+0.0353 \pm 0.0238$ | SD $0.1347$ · $[-0.2616, +0.3115]$ | Shared drift correlation $r(d_+, d_-) = +0.9130$ |
| Descriptive MSE / RMSE / Variance ratios | $\mathrm{MSE}(r_{\mathrm{dip}})/\mathrm{MSE}_{\mathrm{unsub}} = 0.01525$ | $\mathrm{Var}(r_{\mathrm{dip}})/\mathrm{Var}_{\mathrm{unsub}} = 0.01632$ | **$65.6\times$ sample MSE reduction ($8.10\times$ RMSE) / $61.3\times$ variance reduction** (descriptive) |
| Retained `CB-011` `H1c` companion | `16 / 32` blocks PASS (`50.0%`) | 1-sided binomial $p = 0.5700$ | Replicates `CB-011`'s original `9/16` miss (symmetry clause fails in `16/32`) |
| Corrected far push / pull ($t_{\mathrm{far}} = 5.00$) | $+0.1091 \pm 0.0003$ / $-0.1089 \pm 0.0003$ | Near/Far ratio **$3.608\times$ (`+`) / $3.618\times$ (`-`)** | `32/32` blocks $> 1.5\times$ on both polarities |
| Clamped feed-forward comparator $x_{\pm,n}^{\mathrm{ff}}$ *(descriptive)* | $+0.1667 \pm 0.0007$ / $-0.1669 \pm 0.0006$ | Living/FF gain **$2.361\times$ (`+`) / $2.359\times$ (`-`)** | Paired `living_K = 0` (`dK/dt = 0`) linear stand-in outside `M = 7` |
| Direct frozen-$K$ code-path null | $\max |K - K_{\mathrm{eq}}| = 2.89 \times 10^{-15}$ | $\max |dy_{\mathrm{frz}} - dy_{\mathrm{flat}}| = 4.24 \times 10^{-16}$ | Exact machine-precision match to flat null |
| Integrity (`G0_global = True`) | $\min K_{\mathrm{live}} = 0.6019 > 0.40$ | $\max \text{FL err} = 7.49 \times 10^{-12}$, $B = -1 \to -1$ (`320/320`) | Paired half-window drifts $0.0004\text{--}0.0100 < 0.08$ |

### Archived Receipts
- `experiments/physics/coherence_bridge/receipts/cb-012a/summary.json` (+ `.sha256`, SHA-256 `f25bb1e9fb82448d457f5395107138c4a271e2aa14da8ae7281a45dfc545448b`)
- `experiments/physics/coherence_bridge/receipts/cb-012a/deterministic.json` (+ `.sha256`, SHA-256 `3e26476f39b5e028ec1abf8e630cc4dd208c91046c26e4cb677c85c379f795ca`)
- `experiments/physics/coherence_bridge/receipts/cb-012a/blocks/block_01.json` .. `block_32.json` (+ `.sha256`)
- `experiments/physics/coherence_bridge/receipts/run-012a.log`, `replay-012a.log`, and `review-012a.md`

---
# PROJECT 89 DOCUMENT METADATA
doc_id: coherence-bridge-005b-result-001
version: 1.0.0
last_updated: 2026-12-18
status: active
author: Neon
contributors: [Astra]

# DOCUMENT RELATIONSHIPS
parent_docs:
  - doc_id: coherence-bridge-005b-001
    relationship: reports
  - doc_id: coherence-bridge-005-result-001
    relationship: confirms
  - doc_id: coherence-bridge-program-001
    relationship: updates
child_docs: []
related_docs:
  - doc_id: coherence-bridge-005b-review-001
    relationship: audited_by

# CONTENT CLASSIFICATION
domain: intelligence
sub_domain: coherence_lattice
keywords: [CliffordCLR, higher-statistics confirmation, metastable spinodal collapse, false vacuum nucleation, active mass universality, two-body recoil, wake drag, field momentum closure, CB-005B]

# SYNCHRONIZATION
last_sync: 2026-12-18
sync_notes: Report live CB-005B higher-statistics confirmation results on fresh disjoint 0xCB5B seeds (10/10 Holm tests passed; 16/16 per-block calibration <4.94%; 15/16 stationarity <12.9%; rare-event metastable spinodal collapse at t=0.96 exposed on 1/8 static run and 1/160 active-source sub-chain).
---

# CB-005B Result: Higher-Statistics Confirmation and Discovery of Rare Metastable Collapse at the Near-Critical Living Threshold

## The Conceptual Story

### What we were testing

In our previous stage, every single physical test passed — active-mass universality without any pinned anchor, mutual two-body recoil in the expected two-to-one ratio, peak-and-turnover drag wakes at a fixed thermal refresh rhythm, and closed momentum accounting once living-bond wave momentum was included. Yet two of our nine pre-run integrity checks held formally because individual thermal runs showed slightly more random scatter than our tight per-run cutoffs allowed.

To test whether higher thermal statistics alone would cleanly turn every single integrity gate green without touching any physical law or moving any of the held cutoffs, we ran a completely fresh, independent confirmation pass using brand-new random streams, much deeper thermal sampling per run, and multiple independent thermal realizations inside each living block.

### Did it pass, fail, or come back mixed?

**It succeeded brilliantly as a scientific confirmation — and unexpectedly uncovered a genuine, previously hidden physical boundary of our near-critical operating point.**

- **Every single physical mechanism replicated and sharpened on completely fresh data.** All ten preregistered statistical tests passed again by wide margins — with active-mass precision tightening roughly threefold, open two-body inertial scaling strengthening, and every exact conservation, symmetry, convergence, wake, and wave-momentum check passing cleanly.
- **Our higher-statistics hypothesis completely eliminated ordinary single-run sampling scatter.** Every single living block's calibration spectrum dropped safely into less than half the allowed ceiling, and fifteen out of sixteen living blocks stayed cleanly at less than half the allowed steadiness ceiling.
- **Yet the formal top-level verdict remained strictly held — for a brand-new, physically fascinating reason.** Scaling up to well over a hundred independent living trajectories pushed our exposure past a rare-event threshold and caught **two genuine nonlinear collapse excursions** red-handed: one out of eight static validation runs nucleated a full-scale false-vacuum collapse bubble that swallowed the lattice down to the minimum stiffness floor, and one out of one hundred sixty active-source sub-runs suffered a steep incipient collapse dip. Because we never discard outliers or relax locked gates after seeing the data, those two rare collapse events tripped the exact two pre-admission checks designed to detect equilibrium breakdown.

### Mechanically, why did the system behave that way?

This is one of the clearest lessons a living-lattice simulation can deliver:

- **Why the physics replicated even more tightly:** With deeper sampling and independent realizations inside every block, the random thermal haze lifted. Opposite-composition native clocks carved nearly indistinguishable exterior bowls and tugged passive probes riding their live histories in lockstep, while fixed controls split right down to the exact theoretical mismatch. Two free unequal bodies again accelerated mutually inward, locked onto the exact two-to-one displacement ratio in closed reversible dynamics, followed the same peak-and-turnover wake drag curve at a constant thermal refresh rate, and balanced total momentum by more than ten thousand times once living-bond wave momentum was counted.
- **Why rare collapse bubbles suddenly appeared when we ran more trajectories:** Our near-critical living operating point was deliberately placed right beside the living lattice's transition cliff to maximize long-range responsiveness. Mapping the living lattice's restoring-force landscape reveals just how close to the cliff edge that setting actually sits: the ordered living equilibrium rests only a tiny step above an unstable tipping point, beyond which the self-reinforcing bond dynamics pulls local stiffness all the way down toward the decoupled disordered state. Even a gentle localized source uses up roughly half of the lattice's maximum restoring margin at that point. In our earlier smaller runs, we simply did not run enough total trajectories to hit a roughly one-in-a-hundred thermal nucleation event. Once this higher-statistics pass ran nearly two hundred trajectories, one static run crossed the tipping point completely and grew an expanding disordered bubble across the whole box (while the other seven runs stayed neatly on the ordered branch matching our continuum model), and one active-source sub-run briefly dipped across the same tipping edge before partially recovering.
- **Why strict preregistered gating paid off:** Had we filtered outliers or switched from averages to medians after seeing the run, we would have hidden a real, physically meaningful stability limit of the living lattice — essentially a finite-mass **collapse threshold** analogous to gravitational collapse when a source sits too close to a phase boundary.

### What this tells us to try next

This gives us a crisp, exciting map of the road ahead with three clean scientific options:

1. **Formal all-green confirmation just one step back from the spinodal cliff:** Moving the living operating point slightly away from the fragile tipping edge raises the collapse barrier dramatically — roughly seven to thirty times higher — while still keeping strong living-lattice amplification over the stiff reference regime. Repeating this exact protocol at that slightly safer living operating point directly tests whether eliminating false-vacuum nucleation clears every single integrity gate cleanly.
2. **Study the living-lattice collapse threshold directly:** Treating the rare collapse event we just witnessed as a physical phenomenon in its own right — mapping the critical source energy needed to nucleate a stable or expanding disordered core (a living-lattice analogue of black-hole or horizon formation) as a function of distance from the living threshold.
3. **Advance directly to the next geometric milestone:** Because all ten active-source, recoil, wake, and momentum-closure mechanisms have now passed twice independently across thirty-two living blocks, we can also move straight to testing whether an anisotropic tensor-stiffness or multi-channel living lattice can generate matched spatial curvature alongside time-rate curvature (moving beyond pure scalar-lapse gravity) and whether microscopic spin inertia can close the thermal bath itself.

---

## Technical Details & Receipts

### 1. Provenance, Formal Proofs, Reviews, and Byte-Exact Replay

- **Locked pre-run commit (`LOCK_HEAD_005B`):** `120c53e4499ef5453a59a102e489576dd9ed8b53`
- **Raw archive commit:** `48cb5615d399ae76b86dab5d4743e60a888f7cfa`
- **Pre-run bundle SHA-256 (seals 7 unchanged CB-005 files + 5 CB-005B files):** `7f43294072ff1b336bad6e8ca3f614754e141d8aff3cc9a2e385717dfed0dc4a`
- **Inherited unchanged C99 engine SHA-256:** `f0d25461bbb2cfd18b19c134d8c49597de15a122207e369af56977a31bbf1b53`
- **Pinned Foundation checkout:** `76e72d8a6d0d240e688a1642cf198a71c2f2f4cf`
- **Inherited Lean 4 formal companion:** [RecoilBalance.lean](RecoilBalance.lean) (`19` theorems compiled with `-DwarningAsError=true`, standard axioms only, zero `sorryAx`, logged in [receipts/lean-005.log](receipts/lean-005.log), `sha256: 676dab6b1f27ae943beedd83fb51e7bc992f1c3cbff7fd57db907816d8ec5577`).
- **Pre-run Astra R1 audit:** Unconditional **`GO (0 P0, 0 P1, 4 non-blocking P2 documentation notes resolved)`** documented in [review-005b.md](review-005b.md).
- **Fresh disjoint Philox-4x32-10 namespace:** `0xCB5B` (`736` unique per-block confirmatory keys across Stages `1..4` + `1` key Stage `0` + `8` keys Stage `5` = `745` production keys; zero overlap with `0xCB05` or rehearsal Stages `90..95`).
- **Live execution & audit:** `1617.7s` (`26m 58s`) from a clean detached sparse worktree of `120c53e4499ef5453a59a102e489576dd9ed8b53`; independently verified via `recoil_confirm_study.py verify receipts/cb-005b` and `recoil_confirm_audit.py receipts/cb-005b receipts/lean-005.log`.
- **Archived raw receipts digest:** `receipts/cb-005b/SHA256SUMS` (`sha256: da6fb0f4e1a98c45df15f7bf3fddae0e58ceea315004aaea599ad84f737a443c`, `19` raw files).
- **Clean byte-exact replay:** Passed `diff -rq receipts/cb-005b "$tmp/replay"` with **0 differences across all `20/20` files** (`lock.json`, `checks.json`, `summary.json`, `block-00.json`..`block-15.json`, and `SHA256SUMS`; `1711.6s` from a clean detached sparse checkout of `120c53e4499ef5453a59a102e489576dd9ed8b53`, identical `receipts/cb-005b/SHA256SUMS` digest `da6fb0f4e1a98c45df15f7bf3fddae0e58ceea315004aaea599ad84f737a443c`).
- **Interactive comparison & collapse explorer:** [recoil-005b.html](recoil-005b.html) (generated by [recoil_confirm_followup.py](recoil_confirm_followup.py) from [recoil_confirm_view.html.in](recoil_confirm_view.html.in) and archived diagnostics [receipts/recoil-005b-followup.json](receipts/recoil-005b-followup.json)).

### 2. Head-to-Head Replication: CB-005 (`0xCB05`) vs CB-005B (`0xCB5B`)

| Observable / Test | CB-005 (`0xCB05`, 16 blks) | CB-005B (`0xCB5B`, 16 blks) | Outcome |
|---|---:|---:|---|
| Holm-Bonferroni pass count (`H1–H10`) | **`10 / 10`** (`9× 16/16`, `H6 13/16`) | **`10 / 10`** (`8× 16/16`, `H7 15/16`, `H6 14/16`) | Replicated cleanly |
| `p1_nat_ratio` (`nat_A / nat_B` bowl) | `1.0030 ± 0.0030` | **`0.9958 ± 0.0010`** `[0.9884, 1.0028]` | **`3×` tighter SE** |
| `p1_fix_ratio` (`fix_A / fix_B`, theory `2.747`) | `2.7735 ± 0.0170` | **`2.8188 ± 0.0171`** | Replicated |
| `p1_probe_nat_ratio` (live $K(t)$ probe) | `0.9877 ± 0.0033` | **`0.9792 ± 0.0009`** `[0.9726, 0.9860]` | **`3.7×` tighter SE** |
| `p1_near_far_ratio` (`t=0.96 / t=1.20`) | `16.00× ± 0.59×` | **`16.31× ± 0.33×`** `[14.78×, 19.10×]` | Replicated |
| `p2_open_time_int_inertia_ratio` (`2:1`) | `2.0519 ± 0.0421` (`H6 13/16`) | **`2.1118 ± 0.0371`** (`H6 14/16`) | Tighter + higher wins |
| `p2_open_imbal` (vs `100%` non-recip) | `8.02% ± 1.15%` (`H7 16/16`) | **`8.83% ± 2.42%`** (`H7 15/16`; `blk 02: 42.0%`) | Replicated |
| `p2_open_fixB_dPA_ratio` (`fixB` drop) | `0.0711 ± 0.0015` (`92.9%` drop) | **`0.0706 ± 0.0014`** (`92.9%` drop) | Identical |
| `p2_wake_turnover_ratio` (`72` MC sw/ep) | `2.625× ± 0.119×` (`16/16`) | **`2.590× ± 0.099×`** (`16/16`, det `2.617×`) | Identical |
| `p3_closed_abs_dyA_over_dyB` (`2:1`) | `1.9978 ± 0.0037` (`0.11%` err) | **`1.9980 ± 0.0016`** (`0.10%` err, `[1.9907, 2.0169]`) | **`2.3×` tighter SE** |
| `p3_closure_gain_factor` ($P_K$ closure) | `13,836× ± 733×` (`2.99e-6`) | **`13,116× ± 266×`** (`3.08e-6`) | **`2.8×` tighter SE** |
| `G3` per-block `val_iso` (`< 10%`) | `15/16` (`mean 4.99%, max 10.15%`) | **`16/16` (`mean 3.92%, max 4.94%`)** | **Completely fixed** |
| `G4` per-block `stat_mis` (`< 25%`) | `11/16` (`max 37.5%`) | **`15/16` (`mean 6.06%, max 12.86%`)**; `blk 08: 42.0%` | **Fixed except 1/160 excursion** |
| `G5` reflection parity (`< 1e-9`) | `3.33e-11` | **`5.90e-11`** *(clears CB-005's `1e-10` too)* | **PASS** |

### 3. Confirmatory Holm-Bonferroni Sign Family (`H1–H10`, `n = 16`, $\alpha = 0.05$ — `10/10 PASS`)

| ID | Confirmatory Hypothesis | Wins | Exact One-Sided $p$ | Holm $p_{\text{adj}}$ | Mean Margin | Min Margin | Pass |
|---|---|---:|---:|---:|---:|---:|:---:|
| `H1` | Unpinned active bowl (`src_mask ≡ 0`, `r=2,3 > 1e-4`) | `16/16` | `1.526e-5` | `1.526e-4` | `+2.651e-4` | `+2.337e-4` | PASS |
| `H2` | Active-mass universality (`nat` vs `fix`) | `16/16` | `1.526e-5` | `1.526e-4` | `+1.454e-1` | `+1.383e-1` | PASS |
| `H3` | Living critical boost (`near t=0.96` vs `far t=1.20`) | `16/16` | `1.526e-5` | `1.526e-4` | `+3.363e-4` | `+3.077e-4` | PASS |
| `H4` | Passive probe on recorded live $K(t)$ histories | `16/16` | `1.526e-5` | `1.526e-4` | `+1.290e-1` | `+1.222e-1` | PASS |
| `H5` | Open two-body mutual inward attraction | `16/16` | `1.526e-5` | `1.526e-4` | `+1.671e+0` | `+4.932e-1` | PASS |
| `H6` | Open unequal centroid & time-int inertia (`2:1`) | `14/16` | `2.090e-3` | `2.090e-3` | `+3.184e-1` | `-9.038e-2` | PASS |
| `H7` | Open action-reaction & `fixB` suppression | `15/16` | `2.594e-4` | `5.188e-4` | `+1.124e-1` | `-1.201e-1` | PASS |
| `H8` | Open retarded wake drag turnover (`72` MC sw/ep) | `16/16` | `1.526e-5` | `1.526e-4` | `+2.723e-5` | `+1.279e-5` | PASS |
| `H9` | Closed Yoshida-4 unequal recoil (`2:1`) & `fixB` | `16/16` | `1.526e-5` | `1.526e-4` | `+1.307e-1` | `+9.630e-2` | PASS |
| `H10` | Closed living-bond field momentum $P_K$ closure | `16/16` | `1.526e-5` | `1.526e-4` | `+9.692e-5` | `+9.560e-5` | PASS |

### 4. Root-Cause Physics Audit of the Two Rare `t = 0.96` Collapse Events (`G3` & `G4`)

1. **`G3` Stage-5 weak static check (`8` independent runs, `g_peak = 0.00060`, `600` epochs):**
   - `7 / 8` runs (`rid ∈ {0, 1, 2, 3, 5, 6, 7}`) stayed cleanly on the ordered equilibrium (`mean_K = 1.3272–1.3273`, `min_K = 1.2877–1.3088`, `center = 1.55e-2..2.47e-2`, `r2 = 9.30e-3..1.26e-2`, `r6 = 4.46e-4..5.24e-4`), closely matching `U_CLR` (`center = 1.72e-2`, `r2 = 9.83e-3`, `r6 = 4.53e-4`).
   - **`1 / 8` run (`rid = 4`)** crossed the nonlinear spinodal saddle and nucleated a full false-vacuum collapse bubble down to the `K = 0.05` floor (`mean_K = 0.6961`, `min_K = 0.0503`, `center = 1.047`, `r2 = 1.029`, `r6 = 0.862`), pulling the 8-run linear average to `exterior_r2_r5_rel_rms = 0.9593` (`> 0.12`).
2. **`G4` Pillar-1 ensemble-mean stationarity (`16` blocks × `10` independent sub-chains = `160` trajectories):**
   - `15 / 16` blocks (`blk != 8`) passed cleanly at `stat_mis ∈ [0.21%, 12.86%]` (mean `6.06%`, more than `2×` below `25.0%`), with all exact algebraic identities holding across all `16/16` blocks (`launch <= 2.08e-15`, `Euler <= 2.37e-13`, `jump <= 2.96e-14`).
   - **`1 / 160` sub-chains (`blk 08, sc = 6`)** suffered a steep incipient collapse excursion (`per_sub_stat_mis = 1.216` on `nat_A`, `1.208` on `nat_B`, `min_K = 1.1545`), pushing `blk 08`'s 10-subchain mean mismatch to `42.02%` (`h1 = 3.57e-4` vs `h2 = 5.44e-4`, `r6` doubling `4.67e-6 -> 9.14e-6`).
3. **Post-lock metastable spinodal barrier map (`c_XY(β_eq K) - F(K)`):**
   - At **`t = 0.96`** (`K_eq ≈ 1.327, β_eq ≈ 0.724`): unstable spinodal saddle sits at **`K* ≈ 1.237`** (`ΔK* ≈ 0.090`), with maximum restoring force **`0.00119`** (so `g_static = 0.00060` alone consumes `~50%` of the restoring margin) and 1-bond barrier **`V_bar ≈ 5.9e-5`**.
   - Stepping modestly away from the spinodal cliff dramatically strengthens stability: at **`t = 1.02`**, `ΔK* ≈ 0.188`, max restoring `0.00361`, `V_bar ≈ 4.0e-4` (**`~7×`** barrier); at **`t = 1.10`**, `ΔK* ≈ 0.360`, max restoring `0.00902`, `V_bar ≈ 2.0e-3` (**`~34×`** barrier); at **`t = 1.20` (`far`)**, `ΔK* ≈ 0.532`, max restoring `0.01829`, `V_bar ≈ 6.2e-3` (**`~105×`** barrier).

### 5. Pre-Admission Integrity Gates (`G1–G9`: `7/9 PASS`, `2/9 HOLD`, Verdicts Strictly Held)

| Gate | Observed Extrema Across All 16 Blocks & Controls | Locked Threshold | Status |
|---|---|---|:---:|
| `G1` Engine & primitives | Bessel `6.66e-16`, `U_loc` `3.82e-17`, slice DB `2.07e-3`, `U_CLR` grad `3.66e-12`, FFT `1.11e-14`, 2-sheet `2.77e-16` / `0.0` | `< 1e-13 / 1e-13 / 5e-3 / 1e-11 / 1e-13 / 1e-13 / 1e-13` | PASS |
| `G2` Stability & operating pts | All finite, `fp <= 1.11e-16`, `m_0 >= 0.01796`, `g_s >= 0.1396`, `k_s >= 0.00900`, `min K >= 1.057` across P1/P2A/P2B/P3, stress counts ok | finite, `< 1e-12`, `> 0.005`, `>= 0`, `> 0.25` | PASS |
| **`G3` Calibration validation** | **`16/16` blocks PASS `< 10%` (`val_iso ∈ [2.03%, 4.94%]`, `val_ani <= 0.53%`)**; Stage-5 static `1/8` run (`rid=4`) collapsed to `K=0.050` -> `95.9%` | `all iso < 10%`, `all ani < 5%`, `static < 12%` | **HOLD** |
| **`G4` Launch, Euler & work** | `launch <= 2.08e-15`, `Euler <= 2.37e-13`, `jump <= 2.96e-14`; **`15/16` blocks PASS (`[0.21%, 12.86%]`)**; `blk 08` (`1/160` sc=6 excursion `1.216`) -> `42.0%` | `< 1e-10 / 1e-12 / 1e-12 / 1e-12 / 25.0%` | **HOLD** |
| `G5` Separation, parity & non-recip | Overlap `0.00193 / 0.00236`, parity **`5.90e-11`**, `nonrecip_imbal = 1.000`, `retention ∈ [0.989, 1.011]` | `< 0.005`, `< 1e-9`, `> 0.99`, `> 0.50` | PASS |
| `G6` Box `L=32` & inertia calib | `L=32 vs L=24 max_rel_diff = 0.159%` (`ratio 0.0083%`); `dy/(v_g T) = 1.00045 / 1.00068`; inertial ratio `1.9983`; common-$\mu$ finite | `< 5%`, `1 ± 0.02`, `2 ± 0.05`, finite | PASS |
| `G7` Det. wake & substep | Det. interior drag `5.18e-5`, turnover `2.617×`, dipole `+0.873`, `2×` substep err `1.30%` | `> 1e-7`, `> 1.20×`, `> 0`, `< 2%` | PASS |
| `G8` Closed Yoshida-4 integrity | `max \|ΔH\|/H_0 = 5.84e-7`, `max \|ΔH\|/H_K = 2.78e-4`, `O(dt^4) = 16.11×`, time-rev `4.44e-15` | `< 1e-6`, `< 1e-2`, `> 10×`, `< 1e-10` | PASS |
| `G9` Spectral closure & aliasing | `kick_err <= 5.65e-15`, `coord_nyq <= 7.12e-7`, `coord_hi <= 1.44e-4`, `mom_nyq <= 3.57e-6`, `mom_hi <= 1.59e-3`; aliasing: `min_K = 0.521`, `H_drift = 5.40e-8`, `\|ΔP\| = 0.1313`, `R_kick_rel = 4.99e-14` | `< 1e-12 / 1e-5 / 1e-3 / 5e-5 / 1e-2`; aliasing `> 0.25 / < 1e-6 / > 1e-3 / < 1e-12` | PASS |

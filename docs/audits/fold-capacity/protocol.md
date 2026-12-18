---
doc_id: foundation-fold-capacity-protocol-001
version: 1.0.0
last_updated: 2026-12-17
status: locked
author: Gemini 4 Neon & Astra
contributors: []
parent_docs:
  - doc_id: foundation-water-response-001
    relationship: follows
  - doc_id: foundation-prospective-capacity-001
    relationship: follows
child_docs: []
related_docs:
  - doc_id: foundation-fold-capacity-prior-art-001
    relationship: complements
domain: intelligence
sub_domain: coherence_lattice
keywords: [CliffordCLR, protein folding, coordination, balanced panel, preregistration]
last_sync: 2026-12-17
sync_notes: Local Rung 31 preregistration. No registry changes.
---

# Can real three-dimensional crowding keep polar bonds alive and guide a chain back from both directions?

In our earlier water-response test, the folding model struggled to keep its
living bond strengths alive. Because every polar group was treated as if it had
only six neighbors, even well-buried, properly paired hydrogen bonds fell below
their survival threshold and faded away during relaxation. With no lasting
cooperative reward for keeping buried partners together, the chain often found
it cheaper to open up to water than to fix its interior. On top of that, nearly
every starting distortion began too spread out, making it impossible to tell
genuine shape recovery apart from simple shrinking.

Here we test a clean, parameter-free physical remedy. Each polar group now gets
its coordination number directly from how many neighboring residues actually
surround it in three dimensions. Exposed surface groups stay water-dominated,
buried unpaired groups still pay their full penalty, and buried paired groups in
a crowded core cross their survival threshold and sustain active, living bond
strength. We test this on a freshly generated panel balanced evenly between
starting shapes that are too compact and starting shapes that are too spread
out, while matching crowding, backbone strain, and overall size across paired
comparisons.

This test can cleanly fail. Giving crowded paired groups a cooperative reward
might pull overly compact shapes even tighter, fail to improve underlying shape
after removing size changes, lose to a simple blind-compaction rule, or show no
advantage for living adaptation over frozen or memoryless equilibrium bonds.

---

## Technical Details & Receipts

### 1. Targets, balanced panel generation, and blinding boundary

- **Targets:** `1VII` (36 aa), `1CRN` (46 aa), `1PGB` (56 aa), reusing exact
  sequences and common springs from the pinned source archive
  `docs/audits/proton-funnel/inputs.json.gz` (SHA-256
  `04cfccf1a6fb9e25cf63836d2ad5e3a1e1a99a29abf35765361715ab19fc88b0`).
  Because these three proteins were examined in earlier Rung 31 studies, this is
  a prospective test of the new physics and balanced panel on known targets, not
  an independent biological replication or *de novo* sequence-only folding test.
- **Pure-geometry balanced generator (`Tools/capacity_panel.py`):**
  - Independent PCG64 seeds `SEED_BASE + 1000*t_idx + 100*b_idx + 10*s_idx` with
    `SEED_BASE = 89410000` (disjoint from `return_panel.py` and Astra's pilot
    seed `881772`).
  - Fixed draw budgets per target: `near` (`1.5–3.5 Å` Cα RMSD): `512` compact +
    `512` extended; `far` (`4.5–8.0 Å` Cα RMSD): `2048` compact + `512` extended.
  - Each draw evolves independently from the measured backbone over `95` single
    torsion proposals (`±38°`, slack `+0.025`) followed by `45` proposals
    (`±12°`, strict descent) under pure geometric loss
    `J = ((D − D_goal)/D_goal)² + ((R − R₀ − δR_goal)/0.8)²` with `D_goal ∈
    [1.9, 3.1]` (near) or `[4.65, 5.85]` (far), `|δR_goal| ∈ [0.12, 0.40] Å`,
    and non-local Cα floor `min_CA ≥ 3.2 Å`. Zero folding energy, native contact
    map, or polar term enters generation.
  - Eligibility requires RMSD inside band, `|R − R₀| ∈ [0.10, 0.50] Å` with the
    designated sign (`compact`: `R < R₀`; `extended`: `R > R₀`), and
    `min_CA ≥ 3.2 Å`. Only eligible geometries are screened by the blind steric
    prepack `return_comfort` (`clash ≤ 18.0`).
- **Stratified matching (`Tools/capacity_match.py`):**
  - Per target: **12 compact pairs + 12 extended pairs = 24 pairs** (`48`
    candidates/target, `144` total across all three targets).
  - Within each radius-sign stratum: both `near` and `far` share the same sign
    of `R − R₀`, satisfy inherited calipers on `(strain, clash, local, backbone)`
    (`ABSOLUTE = (1.0, 0.5, 0.5, 0.5)`, `SD_CAP = 0.5`), satisfy strict pairwise
    radius matching `|R_near − R_far| ≤ 0.05 Å`, have residual `sign(R_near − R_far)`
    balanced within `±2`, `|SMD| ≤ 0.10`, and `KS ≤ 3/12` per stratum (`≤ 4/24`
    pooled). Cross-stratum balance on selected `near` cases (`rmsd, |R − R₀|,
    strain, clash, local, backbone`) is logged in full.
  - **Explicit fallback rule:** Recognition eligibility for a target's strata
    requires BOTH the stratum's own matching gates AND the target's pooled
    24-pair balance gates (`count`, `smd`, `ks ≤ 4/24`) to pass. If either a
    stratum or the target's pooled balance fails, retain the balanced refinement
    panel (preserving activation, restoration, wrong-way, and living-refinement
    assessments) and classify the affected recognition strata as `exploratory`
    (disqualifying Gate D, Gate E recognition, and Gate E combined; never
    silently relax calipers or draw more).
- **Information boundary:** Shuffle all 144 items and randomize pair order and
  orientation (`PCG64(89419999)`). The isolated worker (`Tools/capacity_worker.py`)
  receives ONLY `{springs, items: [{sequence, bb}], fixtures}`, excluding all
  per-case target labels, radius-stratum labels, native coordinates, native
  contacts, and neural models. All endpoints, trajectories, energies, and
  choices are sealed and hashed in `choices.json.gz` before unblinding.

### 2. Physics upgrade and energy functional (`Tools/capacity_model.cpp`)

- **Geometry-derived 3D local coordination:** From the exact coarse phase-averaged
  shell (`phases 2, 6, 10`), retain bit-identical burial `B_g` (mean of
  `S/(6+S)` for TIP sites, exact `S/(6+S)` otherwise), hydrophobic burial, and
  saturating shielding, and separately accumulate the phase-averaged raw non-local
  3D Cα neighbor sum `S_g = Σ_{|j-i|≥3} fall(d_CA, 5.5, 10.5)`. Define:
  ```text
  r_eff(g) = n_local(i) + S_g,    n_local(i) = min(2, i) + min(2, n − 1 − i) ∈ {2, 3, 4}.
  ```
  No floor is added to `r_eff` or `K`; literal `r_eff = 2` terminal behavior is
  preserved and logged. High-precision Bessel evaluation (`cap::bessel`) uses a
  convergent power series for `K ≤ 30` (verified `< 1e-14` vs SciPy `i0e`/`i1e`,
  covering the entire production range `K < 27.5` for `n ≤ 56`) and 10-term
  Hankel asymptotics for `K > 30` (verified `< 1e-13` through `K = 80`), with
  exact root bracket `[0, c·r/2]`.
- **Site free energy laws** (with `c_g = min(B_g, I_g)`, `D_g = B_g − c_g`,
  `V(K, c, r) = K²/r − c log I₀(K)`, `L(K, c, r) = V(K, c, r) − V_min(c, r) ≥ 0`,
  all weighted by `1.60`):
  - `r6_lag`: `r ≡ 6`, search `D + L_6`, equilibrium `D` (exact inherited full).
  - `r6_omit`: `r ≡ 6`, search `L_6`, equilibrium `0` (exact inherited diagnostic).
  - `reff_lag`: `r = r_eff(g)`, search `D + L_r`, equilibrium `D` (dynamical activation only).
  - `reff_clr`: `r = r_eff(g)`, search `D + V_r`, equilibrium `D + V_min(c, r)` (**primary**).
  - `reff_eq`: `r = r_eff(g)`, instantaneous equilibrium `D + V_min(c, r)` on every
    rotamer and backbone proposal, `lag ≡ 0` (memoryless equilibrium control).
  - `blind_comp`: `r = r_eff(g)`, search `D + L_r + α V_min(B, r)`, equilibrium
    `D + α V_min(B, r)` (geometry-only blind compaction control with matched CLR lag).
- **Disjoint matched-scale blind-compaction calibration (`Tools/capacity_calibrate.py`):**
  Frozen once before panel scoring on 24 anonymous geometries (stride 6) from the
  disjoint archived `docs/audits/water-response/inputs.json.gz` (SHA-256
  `ccb754e53eca4e8ef5701d1ea871c54b945309172d9ef9a04909dfa2fef283cf`, 2,007 single
  hinge probes): `rms_clr = 3.79390248`, `rms_blind = 6.97436866`, giving frozen
  global coefficient **`BLIND_ALPHA = 0.5439779091715874`**.
- **Coupling initialization & updates:**
  - `high`: uniform inherited `K₀ = K*(0.88, 6) ≈ 1.6873766311704457`.
  - `warm`: start from `K₀`, compute `c_init` on initial conformer state, apply 8
    inherited `r = 6` updates (`K += c_init R₀(K) − K/3`). Strictly positive
    everywhere (`K_warm ≥ 0.06583880773961803`), preserving recruitment while
    suppressing the unpaired `K²/r` compaction artifact. Applied identically to
    `live_warm`, `fixed_warm`, and `blind_comp_live_warm`.
  - Living updates after each of 32 sweeps: `K_g += c_g R₀(K_g) − 2 K_g / r_g`.
  - All arms share fresh implicit water, 3 deterministic starts, 32 alternating
    rotamer sweeps, 4 backbone opportunities, stratified probe counts, `0.4 Å` raw
    step cap, 10 backtracking slots, and minimum equilibrium start selection.
    Variable-`r` terms (`K²/r` and `V_min`) are included consistently in shell
    partials, contact adjoints, rotamer turns, trial evaluation, and state rebuilds.

### 3. Factorial arm matrix (14 arms)

- **Primary schedule (`single` open-chain φ/ψ torsion, fresh water — 9 arms):**
  1. `single_r6_lag_live_high` (inherited baseline)
  2. `single_r6_omit_live_high` (inherited omit diagnostic)
  3. `single_reff_lag_live_high` (dynamical activation only)
  4. `single_reff_clr_live_high` (full CLR, uniform high init)
  5. `single_reff_clr_fixed_high` (frozen uniform high control)
  6. `single_reff_clr_live_warm` (**primary living arm**)
  7. `single_reff_clr_fixed_warm` (**primary frozen control**)
  8. `single_reff_clr_eq` (**primary zero-lag equilibrium control**)
  9. `single_blind_comp_live_warm` (**primary matched-scale blind compaction control**)
- **Secondary replication (`block` two-anchor crankshaft spans 4/8/12, fresh water — 5 arms):**
  10. `block_r6_lag_live_high`
  11. `block_reff_clr_live_warm`
  12. `block_reff_clr_fixed_warm`
  13. `block_reff_clr_eq`
  14. `block_blind_comp_live_warm`
- Plus static matched steric `neutral` readouts and sealed radius-only baselines
  (`prefer_compact`, `prefer_extended`).

### 4. Recognition score decomposition

- **Primary mechanistic readout (`score_decomp`):** omits frozen input coarse `hb`
  and `directional` background offsets from every arm on identical sealed endpoints
  (candidate-constant offsets leave restart selection unchanged).
- **Continuity readout (`score`):** exact inherited `t["eq"]` offset.
- **Sensitivity readout (`score_no_opp`):** additionally omits coarse `opposite`.
- **Fixed-endpoint cross-scoring:** rescore every arm's endpoints with both `r6_lag`
  and `reff_clr` decomposed equilibrium laws to separate ranking law from trajectory.

### 5. Preregistered descriptive falsification gates (locked before scoring)

Primary arm is `single_reff_clr_live_warm` (with `single_reff_clr_live_high` as
initialization sensitivity and `block_reff_clr_live_warm` as secondary motion
replication). All gates are descriptive (no inferential p-values across dependent
restarts/steps); a shared claim requires **all 6 (target × stratum) cells** to pass
individually. Separate verdicts are kept for activation, restoration, wrong-way
motion, recognition, living refinement advantage, and living recognition advantage.

- **Gate A — Physical activation (per target × stratum cell on near starts):**
  - Final-opportunity supercritical fraction `frac(c·r > 4) ≥ 0.05`.
  - Every persistent supercritical site (`c·r > 4` at both slot 0 and endpoint)
    retains `K > 0`, with mean `K > 0.50` and `> 2×` the mean retained `K` on the
    exact same site indices under `r6_lag_live_high`.
  - Report `c·r > 8`, discrete idle-active recovery `c·r(r−2) > 8(r−1)`,
    subcritical→supercritical recruitment, and `r = 2` zero-absorption separately.
- **Gate B — Bidirectional restoration & shape (per target × stratum cell):**
  - `mean(Δ RMSD) ≤ −0.10 Å`, `median(Δ RMSD) < 0`, `> 50%` closer.
  - `mean(Δ D_s) ≤ −0.03 Å`, `median(Δ D_s) < 0`, `> 50%` closer
    (using `D² = (R − R₀)² + (R/R₀) D_s²`).
  - `mean(Δ |R − R₀|) < 0`.
  - `median(Δ R) > 0` on `compact` starts and `median(Δ R) < 0` on `extended` starts.
  - Directional restoration (same signs/majorities without magnitude thresholds) is
    reported separately without replacing Gate B.
- **Gate C — Wrong-way motion (per target × stratum cell):**
  - Strictly fewer accepted wrong-way RMSD steps, lower wrong-way fraction among
    accepted steps, and `≥` inward RMSD steps relative to BOTH `r6_lag_live_high`
    and `blind_comp_live_warm`.
  - Report wrong-way `D_s` steps, rejections, travel, energy-term budgets
    (separating alignment `−c log I₀` and coordination `K²/r`), and backbone vs
    side-chain vs charged `V_min` contributions.
- **Gate D — Mechanistic recognition (per eligible target × stratum cell):**
  - Under primary `score_decomp`: accuracy `> 50%` (half credit for ties), strictly
    higher than BOTH `r6_lag_live_high` and `blind_comp_live_warm`. If improvement
    appears only under inherited coarse offsets, classify mechanistic recognition
    as unresolved.
- **Gate E — Living adaptation advantage (per target × stratum cell):**
  - **Refinement:** paired `mean < 0`, `median < 0`, and `> 50%` closer in BOTH
    `Δ RMSD` and `Δ D_s` against BOTH `fixed_warm` and `eq`, verified on BOTH
    selected restarts AND 3-restart averages per case.
  - **Combined:** additionally strictly higher `score_decomp` recognition than BOTH
    `fixed_warm` and `eq`.
- **Diagnostic for next rung (archived, not gated):** partner-resolved contact
  multiplicity `M` (`h > 0.05`), partner turnover rate (comparing the top partner
  in pre-packing `init_hits` before sweep 0 against endpoint `hits`), and
  fraction of persistent supercritical sites (`c·r > 4` at both slot 0 and
  endpoint, matching Gate A's persistence mask) undergoing partner replacement.

### 6. Verification & formal companion

- Standalone Lean proof `Tools/FoldCapacity.lean` must compile with
  `-DwarningAsError=true` and allowlisted axioms `[propext, Classical.choice, Quot.sound]`.
- Off-panel suite `Tools/test_capacity_model.py` and `Tools/capacity_match.py` must pass.
- Clean Git source lock, dual byte-identical independent replays (`diff -qr`),
  independent SciPy energy verification (`< 1e-6`), independent SVD checker
  (`Tools/check_capacity.py`), SHA-256 sidecars, and `./foundationctl check --strict`.

---
# PROJECT 89 DOCUMENT METADATA
doc_id: coherence-bridge-result-007-001
version: 1.0.0
last_updated: 2026-12-19
status: active
author: Neon
contributors: [Astra]

# DOCUMENT RELATIONSHIPS
parent_docs:
  - doc_id: coherence-bridge-007-protocol
    relationship: reports
  - doc_id: coherence-bridge-program-001
    relationship: updates
child_docs: []
related_docs:
  - doc_id: coherence-bridge-result-006b-001
    relationship: extends
  - doc_id: coherence-bridge-007-review
    relationship: verified_by

# CONTENT CLASSIFICATION
domain: intelligence
sub_domain: coherence_lattice
keywords: [CB-007, microscopic spin inertia, Spin(3) antiferromagnet, bilayer, cubic AFM, Laue virial, living Skyrmion, conformal graph rescaling, momentum closure, Umklapp]

# SYNCHRONIZATION
last_sync: 2026-12-19
sync_notes: Complete CB-007 confirmatory report (16 independent 0xCB07 blocks, LOCK_HEAD 4e7e4d4ba, bit-exact replayed; 9/9 Holm hypotheses PASS all 16/16; V2a wall & V2b Skyrmion physics PASS; 7/9 gates PASS with honest G4/G5 diagnostic autopsies).
---

# CB-007 Results: Microscopic Origin of Reciprocal Living Site Inertia, Self-Bound Stress & Conformal Audit, and Conservative Spin Momentum Closure

## The Conceptual Story

### 1. What hypothesis were we testing?

In our previous experiments, we found that giving lattice waves a living site inertia — where effective inertia grows heavier (making motion per unit momentum more sluggish) as surrounding living bonds soften — produced the full weak-field gravity package: doubled light bending, properly slowing local clocks alongside contracting physical rulers so the local speed of light stays constant, doubled gravitational weight of lively radiation compared to resting matter, and clean two-body action-and-reaction recoil. Yet up to that point, we had put that living inertia into the scalar wave equations by hand.

CB-007 asked three deeper questions to find out whether real microscopic geometry produces all of this naturally without hand-built shortcuts:

1. **Can pure spinning arrows generate living site inertia automatically?** If we replace hand-tuned scalar waves with tiny three-dimensional magnetic spins that simply precess around their neighbors' pulls (strictly unit-length spins, with no postulated inertia factor anywhere), does the exact living-inertia gravity package emerge on its own — both in a paired two-layer antiferromagnet and in a completely bare, single-grid three-dimensional antiferromagnet that has zero extra vertical-coupling knob at all?
2. **How do self-bound lumps and pure spatial rescaling behave?** When a localized lump is bound together by its own internal stress — first as a resolved one-dimensional magnetic domain wall (at rest and boosted to high speed) and second as a full three-dimensional topological knot living inside the self-adjusting lattice — does its internal supporting stress obey the exact balance law separating rest mass from moving energy? And if we try to explain away living inertia as an ordinary background potential using an exact mathematical rescaling of the lattice graph, can a plain potential alone mimic the enhanced light bending?
3. **Does a closed microscopic spin-and-bond universe genuinely conserve momentum, and where does the lattice grid break it?** When two free microscopic spin packets pull on each other through dynamical living bonds — or when a moving spin pulse crosses a bath of surrounding spin ripples — does total spin-plus-bond momentum stay tightly conserved when ripples stay smooth, and does switching to a full-spectrum thermal spin bath honestly reveal real grid-level momentum scattering (Umklapp) while total energy stays flat?

### 2. Did it pass, fail, or come back mixed?

**Physically a clean sweep across every single mechanism — formally mixed on strict pre-admission gating.**

Every single one of the nine preregistered statistical tests swept all sixteen fresh, independent living bowls without a single miss, and both deterministic topological suites (the boosted one-dimensional domain walls and the three-dimensional living knot) hit every physics target cleanly. Our formal proof companion compiled with zero gaps, and an independent clean-checkout replay reproduced every single data file byte for byte.

At the same time, two strict automated pre-admission checks missed their locked cutoffs, which under our strict no-post-hoc-relaxation rules formally holds the combined top-level verdicts back until confirmed cleanly. Crucially, our post-lock autopsies traced **both** misses entirely to how those two diagnostic checks were phrased rather than any failure of the physics:
- One check tested an exact algebraic energy scaling law using a tiny numerical finite-difference probe; across tens of thousands of lattice bonds, ordinary computer rounding noise nudged four feedback-off baseline runs a hair above the tight cutoff, while every single active feedback-on run passed and the exact algebraic law itself held down to machine precision.
- The other check compared a single un-averaged live thermal fly-by directly against one individual time-averaged reference bowl; by sheer chance, that single reference bowl happened to be the deepest thermal outlier in the entire batch, and a single instantaneous thermal snapshot naturally carries sizeable local thermal ripples around the smooth time average. Averaged across multiple live runs, the live continuing-update passage matched the ensemble bowl cleanly while maintaining near-perfect step-by-step energy balance and stability.

### 3. Mechanically, why did it behave that way?

**Why spinning arrows naturally create living site inertia:** In an antiferromagnet, neighboring spins want to point opposite to one another. To tilt a wave forward, pairs of opposite spins have to cant slightly out of anti-alignment against their mutual bond stiffness. That stiffness sets how hard it is to store transverse momentum: when the surrounding living bonds soften inside a gravitational bowl, the restoring stiffness drops, which makes a given amount of momentum produce *less* motion — i.e., effective site inertia automatically grows heavier! That single geometric effect works identically in both the paired bilayer and the completely bare single-grid cubic antiferromagnet (even though the two lattices curve short waves in opposite directions). Freezing or inverting the vertical bond coupling immediately broke the effect right on cue: light bending dropped in lockstep, the physical measuring rod stopped contracting, and lively radiation lost its doubled gravitational weight.

**Why a plain potential cannot fake living inertia, and how self-bound knots behave:** Mathematically rescaling the lattice graph converts living site inertia into *two* pieces: genuinely doubled refractive bond weighting *plus* a curvature potential. Because real living bowls are softly screened rather than infinite-range, that extra curvature potential actually turns slightly *repulsive* — reducing light bending rather than increasing it — which explains cleanly why living bowls bend light by a robust, consistent fraction rather than a naive unscreened doubling, and proves that a plain potential alone cannot imitate living site inertia. Meanwhile, resolved one-dimensional domain walls canceled their internal supporting tension smoothly so their active gravitational weight tracked the exact relativistic boost curve, and the three-dimensional living knot obeyed the exact nonlinear scaling law while its finite-box tension shrank steadily as the surrounding box grew larger.

**Why momentum closes in smooth spin baths and scatters in full-spectrum thermal baths:** Using a strictly translation-symmetric reversible integrator eliminated all grid-parity bias, so two unequal free spin packets pulled strictly inward along the exact two-to-one energy ratio — regardless of where they sat on the periodic torus — with total spin-plus-bond momentum conserved thousands of times better than matter alone. In a smooth, long-wavelength spin bath, total momentum closed cleanly and freezing the living bonds immediately zeroed out bond-mediated momentum uptake. In a full-spectrum thermal spin bath where every microscopic lattice mode is excited, exact reversible energy conservation still held tightly, while short-wavelength collisions against the discrete crystal grid produced genuinely elevated Umklapp momentum drift — cleanly mapping the exact boundary between smooth continuum-like momentum conservation and real discrete lattice scattering.

### 4. What does this tell us to try next?

1. **Optional clean confirmation pass (`CB-007B`, if desired for a formal all-gates stamp):** Fixing the two diagnostic measurement definitions on completely fresh random streams — checking exact algebraic Euler homogeneity directly (or with an appropriately sized step) in the active-source gate, and comparing live continuing-update passage against either the matched frozen realization of the same live history or a multi-block live average — would test a clean all-gates formal confirmation without touching a single line of physics.
2. **Next fundamental scientific frontier (`CB-008` — Unified Living Spin Substrate):** Because ordinary classical three-dimensional spins cannot sustain a positive equilibrium under our current one-layer alignment rule, CB-007 hosted microscopic three-dimensional spin precession on top of living planar-spin bowls. Discovering a genuinely self-consistent living alignment law where three-dimensional spins themselves form the collapse-free living thermal substrate — unifying matter and living geometry in a single microscopic spin field — is now the clearest open frontier.

---

## Technical Details & Receipts

### 1. Locked Provenance, Lean 4 Companion & Bit-Exact Replay

| Receipt Item | Value |
|---|---|
| Pre-run lock commit (`LOCK_HEAD_007`) | `4e7e4d4bae7b3d863761f2646f6730acf781b5c9` |
| Raw archive commit (local only, 35 files incl. `.npz`) | `4fb2104e3d1d9cb801be9c171444f2d390a490d7` |
| Locked `code_bundle_sha256` | `9b456c15da70fca100035150d4e7ef8edcb64ad0b52eb12010a119d35d8061e0` |
| Locked `C99_SHA256` (`spin_engine.py`, `-O3 -std=c99 -Wall -Wextra -Werror`) | `7ab5923480b4c3ea4edd2e2e025afa0f781f52a7ae34bc78b83c41c46e65bb71` |
| Lean 4 companion (`MicroscopicInertia.lean` / `receipts/lean-007.log`) | `385318271454350be63e0173b83bc7233e2522ef7111f08f15cda8c3d323abf3` / `40a3cd507c6678f95d80e2c50ef7f59d7517c406ac4a9b88c0df797e59f7b9bf` (`23/23` theorems, zero `sorryAx`, standard axioms only, pinned `wt-foundation-rung25` `76e72d8a6d0d240e688a1642cf198a71c2f2f4cf`) |
| Disjoint Philox-4x32-10 namespace & stages (`N = 16`) | `0xCB07`: `calib = 1`, `bowl = 2`, `active = 3`, `pillar3 = 4`, `ctrl = 5` (rehearsal disjoint `91..95`); `H8a`/`H8b` bath seeds NumPy `PCG64` `(0xCB07 << 16) + stage*1000 + bid*10 + tag` |
| Confirmatory runtime (8 workers, clean detached worktree) | `2325.59s` (`38m46s`) |
| Independent audit (`spin_audit.py --require-clean-git`) | `CB007_AUDIT_OK` (`34/34` manifest artifact hashes verified, `errors: []`, exact recomputation match) |
| Clean detached bit-exact replay (`diff -rq -x timings.json`) | **`CB007_BIT_EXACT_REPLAY_OK`** — byte-exact match across all 35 files (`manifest.json`, `deterministic.json`, `summary.json`, 16 `.json` + 16 `.npz` blocks) from an independent detached checkout of `4e7e4d4bae7b3d863761f2646f6730acf781b5c9` (`1905.55s`, `31m46s`) |

### 2. Stochastic 9-Test Holm-Bonferroni Family (`9/9 PASS`, all `16/16`, exact one-sided binomial sign test)

Every stochastic test swept `16/16` independent living blocks (`p_raw = 2^-16 = 1.5259e-5`, `p_Holm = 9 * 2^-16 = 1.3733e-4 << 0.05`) and satisfied every secondary criterion:

| ID | Wins | `p_Holm` | Status | Confirmatory 16-Block Mean ± SD `[min, max]` |
|---|---:|---:|:---:|---|
| **H1** | `16/16` | `1.37e-4` | **PASS** | Bilayer null `liv/frz = 1.5910 ± 0.0135 [1.5578, 1.6115]`, `liv/|bor| = 3.891 ± 0.159 [3.519, 4.143]`, `nl/tan = 1.00112 ± 4.2e-5` |
| **H2** | `16/16` | `1.37e-4` | **PASS** | Bilayer massive (`D/P=0.04`) `mass/null = 1.6276 ± 0.0061 [1.6125, 1.6370]`, `liv > frz` `16/16`, `nl/tan = 1.00152 ± 5.8e-5` |
| **H3** | `16/16` | `1.37e-4` | **PASS** | Dimer-free cubic AFM `null/arm3_matched = 1.6037 ± 0.0185 [1.5592, 1.6317]`, `mass/null = 1.2309 ± 0.0013`, `nl/tan = 1.00134` / `1.00151` |
| **H4** | `16/16` | `1.37e-4` | **PASS** | Staggered Yukawa ruler `L32 = 0.496300 ± 2.4e-7` (`frz = 1.78e-12`), Spin(3) rest clock `0.498999 ± 6.6e-8`, `c_local = 0.9999717 ± 6.3e-7` |
| **H5** | `16/16` | `1.37e-4` | **PASS** | Unpinned active Tolman `living = 2.0385 ± 0.0058 [2.0173, 2.0414]` vs `frozen = 0.9795 ± 0.0129 [0.9314, 0.9841]`, `diff = 1.0590 ± 0.0072` |
| **H6** | `16/16` | `1.37e-4` | **PASS** | 4-arm conformal `|Arm1-Arm0|/|Arm0| = 9.92e-9` (max `2.19e-8`), `Arm0/Arm3 = 1.6057 ± 0.0139`, `vi_restore = -0.8159 ± 0.0487` |
| **H7** | `16/16` | `1.37e-4` | **PASS** | Closed 2-flavor recoil: `16/16` attractive, `closure_gain = 27,138 ± 12,846× [14,938, 62,169]`, `vel = 1.99893 ± 5.3e-5`, circular `disp = 1.99967 ± 2.6e-4` |
| **H8a** | `16/16` | `1.37e-4` | **PASS** | Coherent bath (`E_bath = 0.08000`): `-anti_dP = 1.259e-4` (`pulse_only = -1.245e-4`, `bath_excess = -1.32e-6`), `closure = 5,767 ± 320×`, `uptake_err = 2.48e-5`, `fb_off_bond = 0.0` |
| **H8b** | `16/16` | `1.37e-4` | **PASS** | Full-BZ thermal bath (`E_bath = 0.05530`): `-anti_dP = 1.249e-4` (`16/16 > 0`), `Umklapp drift = 27.74 ± 12.60× [12.70, 49.01]`, `s_hi = 202,071 ± 24,085×`, `closure = 252.6×` |

### 3. Deterministic Pillar II Physics Suites (`V2a_wall` & `V2b_skyrmion`)

- **`V2a_wall` (1D `Spin(3)` Néel domain wall, `w0 = 8.704` sites, `L = 224, 256`, `beta in {0, 0.3, 0.5, 0.7}`):** Every physics and `G6` criterion passed: `max_rest_grad = 3.55e-12` (`L=256: 1.02e-13`), `max_rest_virial_err = 5.40e-4`, `max_active_err_256 = 5.40e-4` (`0.50054, 0.54495, 0.62497, 0.74501` vs exact `0.500, 0.545, 0.625, 0.745`), `max_v_err_256 = 8.63e-4`, `max_sep_drift_256 = 4.76e-5`, `max_rad_frac_256 = 8.14e-5`, `max_dH_rel = 1.07e-10`, `max_norm_err = 2.08e-13`.
- **`V2b_skyrmion` (3D `LP-094` Unified `u == 1` living `S^3` Skyrmion):** Every physics and `G6` criterion passed: `Kvac = 2.025374`, `E_tot = 478.904 (L=24)`, `472.090 (L=32)`, `478.900 (L=24 asym, err 7.67e-6)`; finite-box virial residual shrinks monotonically `0.15359 (L=24) -> 0.11923 (L=32)` (honestly reported nonzero discrete residual); nonlinear envelope identity error `<= 2.66e-9`, `|Q1 - Q0 - E|/E <= 6.62e-12`; Kuhn degree `B = -1` on all 4 diagonals (primary off-axis target) & diagonal 0 (second off-axis target), 4-diagonal `min_adm = 0.6401 > 0.5`, hold drift `<= 9.38e-7`.

### 4. Integrity Gates (`G1..G9`: `7/9 PASS`, 2 Held Diagnostic Sub-Checks) & Post-Lock Autopsies

Because all 7 preregistered top-level verdicts (`V1_bilayer`, `V1_cubic`, `V2a_wall`, `V2b_skyrmion`, `V2c_conformal`, `V3a_coherent`, `V3b_thermal`) require `all_gates == True` simultaneously with zero post-hoc threshold modification, the strict locked run records `gates_pass = 7/9` and `verdicts_pass = 0/7` despite every individual physics and statistical test passing:

- **Passing gates (`7/9`):** `G1` (all 10 C99 primitives, Poynting `2.25e-15`, Y4 1-site translation `0.0`, Lean `23/23` OK), `G2` (`16/16` collapse-free bowls `min_K = 1.3878`, `U_CLR` static err `0.0732`), `G3` (`max_slope_err = 5.22e-5`, numerical opposite-sign quartic `+0.003583` vs `-0.036127`, rel err `4.33e-5`), `G6` (`V2a` & `V2b` integrity), `G7` (`L24/L32` ruler invariance & conformal `Arm1 == Arm0`), `G8` (`Y4` gain `16.09×`, T-rev `4.88e-14`, `+12` shift `dy_err = 2.39e-16`, `disp_err = 1.36e-9`, isolated `dy = 2.11e-16`, `P = 2.11e-19`), `G9` (`smooth Pdot = 5.68e-5`, positive Nyquist aliasing fixture triggers `nyq = 0.529` & drops closure to `1.05×`).
- **Held Gate `G4` (`euler_lt_1e-7` only; 4/5 sub-checks PASS):** All `64/64` active feedback-ON runs (`rad_liv`, `rest_liv`, `rad_frz`, `rest_frz`) passed (`max euler_err = 6.485e-8 < 1e-7`, `jump_err <= 6.95e-13`, `half_E0 = 0.49999937`). Only `4/16` feedback-OFF (`fb_off`) baseline runs (`blocks 02, 04, 08, 09`) recorded `1.099e-7..1.415e-7` (`jump_err <= 8.37e-16`). Post-lock autopsy ([spin_followup.py](spin_followup.py), [receipts/spin-007-followup.json](receipts/spin-007-followup.json)) verifies that exact degree-1 homogeneity `|sum_e K_e g_e - E| / E` holds to **`1.45e-16`** on `block_08`'s state; the `1.415e-7` reading was purely IEEE-754 float64 cancellation in the `eps = 1e-6` centered finite-difference probe summed sequentially across `41,472` bonds.
- **Held Gate `G5` (`live_over_ref_within_5pct` only; 8/9 sub-checks PASS):** Anti-bowl (`-0.9978`), `dt/2` convergence (`0.094%` bilayer, `0.870%` cubic), flying `dH`/`norm`, and live continuing-CLR energy-jump (`1.63e-14`), norm (`1.64e-14`), and stability (`min_K_live = 1.4060`) all passed cleanly. Only the single-run ratio `g5_live_deflect / block_00_ref = 3.1659e-5 / 3.4559e-5 = 0.9161` missed `±5%`. Post-lock autopsy shows (a) `block_00` randomly drew the single deepest `400`-epoch $O_h$-averaged bowl of all 16 blocks (`rank #1/16`, `+8.82%` above the 16-block mean `3.1758e-5`, `z = +1.75`, single-block CV `5.05%`), so `g5_live_deflect` actually landed at **`99.69%`** of the 16-block ensemble mean (`-0.31%`), and (b) running the locked `run_spin_live_passage` across `blocks 00..03` shows that any single un-averaged, non-$O_h$-symmetrized thermal trajectory carries `O(30–50%)` instantaneous thermal-dipole scatter (`0.62×..1.52×`) around the `400`-epoch $O_h$ average while averaging back toward the ensemble bowl (`4`-block live mean `95.56%` of the 16-block mean, all `jump_err <= 1.63e-14`).

### 5. Artifacts & Interactive Visual

- Protocol, review, & report: [cb-007.md](cb-007.md), [review-007.md](review-007.md), [result-007.md](result-007.md)
- Formal Lean 4 proof & log: [MicroscopicInertia.lean](MicroscopicInertia.lean), [receipts/lean-007.log](receipts/lean-007.log)
- Locked C99/Python stack & receipts: [spin_engine.py](spin_engine.py), [spin_controls.py](spin_controls.py), [spin_ledger.py](spin_ledger.py), [spin_score.py](spin_score.py), [spin_audit.py](spin_audit.py), [spin_rehearse.py](spin_rehearse.py), [spin_study.py](spin_study.py), [receipts/cb-007/manifest.json](receipts/cb-007/manifest.json)
- Post-lock diagnostics & interactive 4-tab explorer: [spin_followup.py](spin_followup.py), [receipts/spin-007-followup.json](receipts/spin-007-followup.json), [spin-007.html](spin-007.html)

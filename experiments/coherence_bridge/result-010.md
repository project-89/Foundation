---
# PROJECT 89 DOCUMENT METADATA
doc_id: coherence-bridge-result-010-001
version: 1.0.0
last_updated: 2026-12-20
status: active
author: Antigravity
contributors: [Astra]

# DOCUMENT RELATIONSHIPS
parent_docs:
  - doc_id: coherence-bridge-010-protocol
    relationship: reports
  - doc_id: coherence-bridge-program-001
    relationship: updates
child_docs: []
related_docs:
  - doc_id: coherence-bridge-result-009-001
    relationship: extends
  - doc_id: coherence-bridge-010-review
    relationship: verified_by

# CONTENT CLASSIFICATION
domain: intelligence
sub_domain: coherence_lattice
keywords: [CB-010, spin-2 quadrupole, plus and cross polarizations, FCC living lattice, LIGO 4-arm interferometer, nonlinear negative scalar trace, single-field SU(2) unification, unpinned Skyrmion co-propagation, canonical Strang closure]

# SYNCHRONIZATION
last_sync: 2026-12-20
sync_notes: Complete CB-010 confirmatory report (16 independent 0xCB10 blocks, LOCK_HEAD 2aca9ace8, raw archive 996e3245d; 4/4 decoupled gates PASS, 15/15 Holm hypotheses PASS, 3/3 independent pillar verdicts PASS, 19/19 Lean 4 theorems verified).
---

# CB-010 Results: Traceless Spin-2 Quadrupole Gravity (`+` and `×` Polarizations), Nonlinear Trace Dynamics, and Single-Field `SU(2) ≅ S³` Unification

## The Conceptual Story

### 1. What hypothesis were we testing?

Every gravitational experiment in this program so far studied ordinary *scalar* gravity — bowls and hills that squeeze or stretch space equally in all directions around a source, much like a heavy ball resting on a rubber sheet. Yet real gravity does something far richer than simple inward or outward bowls: it supports **quadrupole gravitational waves** that stretch one direction while squeezing the perpendicular direction, in **two distinct shapes** rotated by forty-five degrees from one another (the famous "plus" and "cross" patterns detected by laser interferometers), without changing the average volume or ticking speed of a resting clock. And at the microscopic level, all previous experiments also relied on an artificial separation: one layer of spins acted as the living lattice background while a second, separate array of spins carried the passing test waves.

CB-010 set out to test three big physical questions simultaneously across three completely independent pillars, while keeping every claim strictly honest about what the simulations actually prove:

1. **Can a single living three-dimensional crystal carry both gravitational-wave stretch-and-squeeze shapes cleanly — and how does its bare thermal bath behave?** Moving from a plain cubic grid (which can only naturally stretch along its square axes, leaving the rotated diagonal pattern missing) to a denser twelve-neighbor crystal whose bond directions span every possible stretch-and-squeeze pattern in three dimensions, we asked: does the living lattice amplify *both* stretch-and-squeeze patterns equally near its soft operating boundary, with no shift in resting clock rates and zero spillover between the two patterns? Just as importantly, does the bare thermal bath naturally let ordinary uniform stiffness spread over long distances while keeping bare stretch-and-squeeze stiffness strongly amplified yet local — telling us cleanly what additional neighbor coupling is needed for propagating waves?
2. **If we couple neighboring crystal planes gently so quadrupole waves can travel, do both patterns propagate together — and does a pure traveling stretch-and-squeeze wave automatically curve the background itself?** Sending a clean, short, zero-average stretch-and-squeeze pulse down a long chain of crystal planes (long enough to read the wave well before it could ever wrap around the box), we asked whether both patterns travel at the exact same speed while staying trapped at the source whenever that neighbor coupling is switched off. Then we tested a classic hallmark of nonlinear gravity: because the living lattice's restoring curve bends upward, does a pure zero-average traveling quadrupole wave automatically tug the *average* background stiffness slightly downward — growing strictly as the square of the wave's strength, matching exact energy accounting between the two patterns, and vanishing identically when the restoring curve is straightened into a purely linear spring?
3. **Can we finally eliminate the artificial second layer altogether and let one single living rotation field carry background gravity, a real unpinned knotted particle, and a traveling wave all at the same time?** Stripping away our separate test-wave layer completely, we put everything inside **one single relativistic three-dimensional rotation field**. First, does a lone traveling wave in that single field bend identically regardless of its internal spin orientation, double its bending when living inertia is active, and obey active cloaking and repulsive over-cooling? Second, when a real, unpinned three-dimensional topological knot and a traveling wave fly together inside that *exact same field*, can we cleanly separate fierce short-range spin-dependent nuclear-like scattering from the gentle, universal gravitational pull of living inertia — and watch active cloaking turn that gravitational pull down while over-cooling flips it cleanly repulsive without ever unraveling the knot? Finally, when we unlock full two-way energy-conserving dynamics so the knot, wave, and living bonds all push on one another simultaneously, does the system conserve energy tightly while carving its own living stiffness bowl on the fly?

### 2. Did it pass, fail, or come back mixed?

**A clean sweep across all three independent pillars, all four decoupled integrity gates, and all fifteen preregistered statistical tests.**

Across sixteen fresh, completely independent living three-dimensional runs, **every single integrity gate passed**, **every single pillar passed**, and **all fifteen statistical tests cleared multiple-testing correction** — thirteen of them by flawless clean sweeps across every single block, and the remaining two passing comfortably despite three honest, minor single-block thermal-noise misses out of two hundred forty block-level checks.

One of those single-block misses is actually a badge of honor for our pre-run scientific audit: before we locked the code, our independent adversarial referee caught a subtle edge case where random thermal jitter could briefly nudge the softest long-range scalar stiffness slightly below zero, and insisted that any such block be recorded honestly as a failed observation rather than clamped away. During the full sixteen-block run, that exact soft thermal fluctuation really happened on one block — and our locked guard caught it immediately and scored that block honestly as a miss, while the overall dispersion dichotomy still passed decisively across the ensemble. Our formal mathematical companion verified every theorem with zero gaps, nearly four billion certified thermal updates ran with zero numerical faults, and an independent full sixteen-block replay from the locked code confirmed bit-for-bit reproducibility.

### 3. Mechanically, why did it behave that way?

**Why the denser crystal carries both shapes equally — yet keeps bare thermal quadrupole response local:** On a simple square grid, bonds only run north-south, east-west, and up-down, so there are no diagonal bonds to carry a forty-five-degree diagonal squeeze cleanly. Switching to a single connected twelve-neighbor crystal supplies six distinct diagonal bond families that map one-to-one onto every possible directional stretch and shear in three-dimensional space. When a gentle stretch-and-squeeze bias is applied near the living lattice's soft operating boundary, thermal fluctuations align with the biased bonds and feed back through the living stiffness law, amplifying *both* patterns equally by more than fivefold while leaving local rest clocks completely untouched and keeping the two patterns strictly separated with zero crosstalk. Inside a four-arm laser-interferometer test built directly on the crystal, wave speeds and physical measuring rods deform together so the locally measured speed of light stays constant along every arm. Crucially, the bare thermal bath also revealed *why* scalar and quadrupole stiffness behave differently before neighbor-plane coupling is added: uniform scalar fluctuations couple directly to the soft global ordering transition and spread out strongly across long wavelengths, whereas bare stretch-and-squeeze fluctuations remain locally amplified without an automatic long-range gradient stiffness of their own.

**Why a pure traveling stretch-and-squeeze wave automatically pulls the average background downward:** Once we add a simple, minimal elastic coupling between neighboring planes, both stretch-and-squeeze patterns turn into crisp, dispersion-matched traveling waves that race down the long chain at identical speed and register cleanly on a distant interferometer with zero crosstalk between the two shapes — while switching that neighbor coupling off traps the entire pulse at the source. The deeper surprise comes from the shape of the living stiffness curve itself: softening a bond slightly costs *less* restoring pull than stiffening a bond by the exact same amount (the curve bends strictly upward everywhere). As a pure zero-average wave oscillates symmetrically above and below flat background stiffness, the softening half of each cycle pulls slightly harder on the mean than the stiffening half pushes back. The net result is a strictly negative, downward pull on the average scalar stiffness that scales cleanly with the square of the wave's amplitude and obeys exact bond-energy accounting between the two polarizations. Replacing the living curve with a perfectly straight linear spring keeps the traveling wave identical while making that downward scalar pull vanish completely to machine precision — proving directly that the effect is driven purely by the living lattice's upward-curving nonlinearity.

**Why one single rotation field naturally separates strong nuclear scattering from universal gravity:** Putting both a knotted particle and a traveling wave inside a single three-dimensional rotation field might look hopelessly tangled at first, because the knot twists the surrounding field violently — producing huge, spin-orientation-dependent scattering forces tens of thousands of times stronger than gravity, much like strong nuclear forces overshadowing gravity between elementary particles. The key breakthrough was a clean causal experiment: holding the knot's exact relaxed shape and bond stiffness identical while toggling *only* whether the site inertia responds to the living bond bowl isolates the pure gravitational inertia pull with zero contamination from knot shape or strong-force scattering. That surgical comparison revealed a crystal-clear, universal attractive pull across every single block — confirmed independently by both matched wave-perturbation momentum and circular packet position — that our blind thermal cloak suppressed by nearly nine-tenths and stronger cooling flipped cleanly repulsive, while the knot stayed tightly intact throughout every single run. Even better, unlocking the full two-way energy-conserving equations let the knot and wave dynamically carve a deep, living stiffness bowl inside the exact same single field while conserving total energy cleanly at second-order accuracy.

### 4. What does this tell us to try next?

1. **Free-moving topological "coherence surfing" (CB-011 Pillar 1):** Now that a real unpinned three-dimensional knot lives and interacts inside one single rotation field alongside a dynamical living lattice, the boldest mechanical test is to release the knot completely freely inside a sculpted living stiffness slope — and test whether a gentle asymmetric active thermal gradient makes the unpinned knot actually accelerate and "surf" downhill across the living lattice while conserving total knot-plus-bond momentum cleanly.
2. **A genuine non-equilibrium thermal heat engine around a cloaked knot (CB-011 Pillar 2):** Both CB-009 and CB-010 used effective static temperature profiles to sculpt cloaks and anti-bowls, honestly noting that real thermodynamic cost requires continuous heat flow between hot and cold baths. The next decisive milestone is to couple the living lattice to explicit cold and hot microscopic reservoirs obeying local detailed balance, so we can measure real steady-state heat currents, entropy production, and the true thermodynamic power budget of holding a gravitational cloak open.
3. **Toward massless long-range spin-2 elasticity:** CB-010 deliberately used a simple, gapped neighbor-plane bond coupling to establish causal propagation and nonlinear negative trace cleanly without overclaiming full Einsteinian gravity. Deriving a genuine gapless, gauge-invariant spin-2 stiffness from microscopic lattice geometry (rather than a gapped phenomenological chain) remains a crisp, well-defined long-term theoretical frontier.

---

## Technical Details & Receipts

### 1. Locked Provenance, Lean 4 Companion & Replay Receipts

| Receipt Item | Value |
|---|---|
| Pre-run lock commit (`LOCK_HEAD_010`) | `2aca9ace8032f3df0f89e45242e7139ce405202d` (`git_dirty = False`) |
| Raw 16-block confirmatory archive commit (local only, 36 files incl. `block_01_traces.npz`) | `996e3245db88b7487b6d7e06f041750879f89155` |
| Locked `pre_run_bundle_sha256` (9 CB-010 files incl. `metric_engine.py`, `su2_*`, `ctrl_*`) | `c39e427b79855419b25b2c8741b4860dfe55b7bd4bfdabd823cd43451b9ebf34` |
| Locked `spin2_engine.py` SHA-256 (`-O3 -std=c99 -Wall -Wextra -Werror`) | `42b097a9a9da5602c728eba057268d0256399df6faaae00dd65f4d0d4386f5ae` |
| Locked `spin2_study.py` SHA-256 | `4ad60ce631d6a0b98d067915803f370b0d4d4002c16624bb0f6e634497c96eb8` |
| Lean 4 companion (`Spin2SingleField.lean` / `receipts/lean-010.log`) | `19/19` theorems verified (`-DwarningAsError=true`), zero `sorryAx`, zero warnings, standard axioms only (`propext`, `Classical.choice`, `Quot.sound`), compiled against `wt-foundation-rung31` (`144194dd9`, Foundation/Lake sources identical to `cd8487526ee0ac60e77533ac01219138a964fdd0`). SHA-256: `Spin2SingleField.lean` = `cbe02966b5250f60f3fc37d90cffa52fc72cd68479fb60763e0b0d4623766abf`; `receipts/lean-010.log` = `e007554413b7e7f919e51e8eed70f78738fa58552d01ebc74c8641b01ae40c1c`. |
| Disjoint Philox-4x32-10 namespace & stages (`N = 16`) | `0xCB10`: confirmatory stages `1..4` (`N = 16`); disjoint rehearsal stages `91..94` (`N = 2`). Zero overlap with `0xCB01..0xCB09`. |
| Certified smooth-CRN `S³` slice-sampler root calls | **`3,965,081,600`** total tracked calls (`1,775,360,000` Pillar 1 FCC + `2,189,721,600` Pillar 3 cubic `SU(2)`): **`0`** bad brackets, **`0`** iteration caps, `max_root_err = 1.000e-13`. |
| Confirmatory wall-clock runtime (`--confirmatory --workers 4 --require-clean-git`) | `611.7s` (`10m 12s`; per-block `151.4s .. 153.0s`, mean `152.2s`). |
| Independent clean-Git audit (`spin2_study.py --audit-only --out-dir receipts/cb-010 --require-clean-git`) | **`CB010_AUDIT_OK`** (`mode=confirmatory n=16 G0=True G1=True G2=True G3=True V1=PASS V2=PASS V3=PASS OVERALL=PASS`, zero host paths, all sidecars verified, exact summary recomputation). |
| Clean detached 16-block bit-exact replay (`receipts/replay-010.log`) | **`CB010_BIT_EXACT_REPLAY_OK`** — independent clean detached checkout of `2aca9ace8032f3df0f89e45242e7139ce405202d` (`--workers 8`, `571.3s`, out-of-tree `--require-clean-git`): `CB010_AUDIT_OK`, `summary.json BYTE_IDENTICAL` (`99a8d0fb569929b0363436114dd166bdbccd1b6392d8ace86a588b0698549e68`), `block_01_traces.npz BYTE_IDENTICAL` (`17fcb658f1c682671bea03275f574fc60e5687c5c0ecc29c36cb86fe00338699`), `16/16` blocks bit-exact across every scientific field (excluding `wall_seconds` only). |

### 2. Decoupled Integrity Gates & Independent Pillar Verdicts (`N = 16`)

| Gate / Pillar | Verdict | Key Confirmatory Measurements (16 Blocks) |
|---|---|---|
| **`G0_global`** | **PASS** | All `16` blocks finite (`allow_nan=False`), exact namespace `0xCB10` & stages `1..4`, provenance-bound to locked bundle, clean Git (`git_dirty = False`), zero host paths, `19/19` Lean 4 theorems verified, `3.965B` slice calls (`0` bad brackets, `0` caps, `max_root_err = 1.000e-13`), `S³` norm error `<= 2.22e-16`, exact sector-specific topology (`B = 0` vacuum, `B = -1 → -1` across all Sky+Wave and matched Sky-only runs). |
| **`G1_spin2_fcc`** | **PASS** | Single connected even-parity FCC crystal (`L = 20, N_act = 4000, r = 12, c_crit = 1/3`), supercritical & ordered (`c_mean_near = 0.66438 ± 0.00052`, `K_eq_near = 3.05686 ± 0.00337`, `F'_{12} = 0.155570 ± 2.6e-5`, `F''_{12} = 0.007868 ± 2.6e-5`); canonical constitutive LIGO exact (`plus` split `0.060027`, xtalk `1.6e-15`; `cross` split `0.059236`, xtalk `3.4e-14`; `flat` zero `2.3e-14`; rest clock `0.500000`, `Δ = 0.0`; ray-ruler max error `1.42%..1.60%`, `dH_rel <= 2.89e-10`). |
| **`G2_gw_isaacson`** | **PASS** | `null` zero (`0.0`); `local_kR0` (`κ_R = 0`) zero arrival at `z2 = 24` (`max h_z2 = 0.0`); `linear_clr_plus` propagates identically (`v_gw = 1.22862`) with identically zero trace (`max |tr_z2| = 2.22e-16`, `max |tr_glob| = 9.65e-20`); free-flight symplectic closure `dH_free_rel = 2.700e-6` (`dt/2` drop **`4.00155×`**); 17-point convexity `min F''_{12}(K) = 0.007342 > 0` across all 16 realized `[K_min, K_max]` intervals (`[2.988, 3.127]`). |
| **`G3_single_field`** | **PASS** | Arm 3A exact isospin universality (`max |i,j,k| = 1.68e-16`), flat null (`7.83e-17`), `max dH = 2.06e-5`; Arm 3B exact simultaneous `SU(2)` rotation symmetry (`3.99e-15`, max `1.15e-14`), `amp/2` linearity (`8.19e-6`), mirror `-b` parity (`8.46e-4`), co-relaxation `max_grad = 1.18e-7`, `max dH_rel = 4.23e-11`, `B = -1 → -1` on every Sky+Wave and Sky-only run; Arm 3C full canonical 3-way Strang `H(q,p,K,Π)` closure `max dH/H_tot = 3.578e-8`, `max dH/E_wave = 8.015e-4`, `dt/2` drop **`3.99994×`**, vacuum `dK = 0.0`, `B = -1 → -1`. |
| **`V1_spin2_fcc`** | **PASS** | `G0 ∧ G1 ∧` all `5` Holm-adjusted hypotheses PASS (`p_holm <= 2.09e-3`). |
| **`V2_gw_nonlinear_trace`** | **PASS** | `G0 ∧ G2 ∧` all `5` Holm-adjusted hypotheses PASS (`16/16` each, `p_holm = 7.63e-5`). |
| **`V3_single_field_unification`** | **PASS** | `G0 ∧ G3 ∧` all `5` Holm-adjusted hypotheses PASS (`16/16` each, `p_holm = 7.63e-5`). |

### 3. Complete 15-Hypothesis Scorecard (Per-Pillar Holm-Bonferroni, `m = 5`, `α = 0.05`)

| Pillar | Hypothesis | 16-Block Mean ± SD (Range) | Score | `p_raw` | `p_holm` | Result |
|---|---|---|---:|---:|---:|---|
| **V1** | `H1a_plus_amplification` (`> 2.5×`) | `5.160 ± 0.040×` (`5.085 .. 5.221×`) | `16/16` | `1.53e-5` | `7.63e-5` | **PASS** |
| **V1** | `H1b_cross_amplification` (`> 2.5×`) | `5.237 ± 0.061×` (`5.134 .. 5.344×`) | `16/16` | `1.53e-5` | `7.63e-5` | **PASS** |
| **V1** | `H1c_pol_universality_and_traceless` | `amp_+/amp_× = 0.9854 ± 0.0155`; `tr_odd_+ = -0.026 ± 0.099`, `tr_odd_× = -0.038 ± 0.065`; `tr_even_+ = -4.59e-4`, `tr_even_× = -3.62e-4` (`16/16 < 0`) | `15/16` | `2.59e-4` | `5.19e-4` | **PASS** |
| **V1** | `H1d_dispersion_dichotomy` | Positive-denom `D_tr(q²=2)/D_tr(0) = 2.467 ± 0.937×` (ensemble mean ratio `2.53×`); `D_+` range `1.04 ± 0.46%` (`max 1.75%`); `D_×` range `1.34 ± 0.50%` (`max 2.53%`) | `14/16` | `2.09e-3` | `2.09e-3` | **PASS** |
| **V1** | `H1e_live_thermal_ligo_amplified` | Live LIGO amp `+ = 5.160 ± 0.041×`, `× = 5.238 ± 0.061×`; zero crosstalk; flat clock `0.500000` | `16/16` | `1.53e-5` | `7.63e-5` | **PASS** |
| **V2** | `H2a_coherent_first_passage_both_pols` | `v_gw = 1.22862 ± 2.5e-5` (`+` & `×` diff `0.0`); `v_peak = 1.10193`; `h_z2/h_src = 0.97604` | `16/16` | `1.53e-5` | `7.63e-5` | **PASS** |
| **V2** | `H2b_live_distant_ligo_zero_xtalk` | Distant `z2 = 24` instantaneous arm slowness xtalk `0.000000` (`+` & `×`); clock/strain `1.88e-4` (`+`), `9.38e-5` (`×`) | `16/16` | `1.53e-5` | `7.63e-5` | **PASS** |
| **V2** | `H2c_strictly_negative_nonlinear_trace` | Global `⟨δK_tr⟩`: `−5.392e-8` (`+`), `−2.696e-8` (`×`, eqH), `−5.392e-8` (`×`, eqE); local `z2`: `−5.140e-8` (`+`), `−2.570e-8` (`×`) | `16/16` | `1.53e-5` | `7.63e-5` | **PASS** |
| **V2** | `H2d_quadratic_h2_scaling` (`∈ [0.95, 1.05]`) | `tr(2h) / (4 tr(h))` = **`1.000034 ± 4.5e-8`** (glob) & `1.000030` (local `z2`) | `16/16` | `1.53e-5` | `7.63e-5` | **PASS** |
| **V2** | `H2e_multiplicity_2to1_and_eqE_1to1` | Multiplicity `tr_+/ (2 tr_×,eqH)` = **`1.000000000`** (`SD = 0.0`); equal-energy `tr_+/tr_×,eqE` = **`0.999989 ± 1.5e-8`** | `16/16` | `1.53e-5` | `7.63e-5` | **PASS** |
| **V3** | `H3a_wave_only_living_gravity` (`> 1.5×`) | Single-field `S³` `Living/Frozen = 1.9093 ± 0.0001×` (`5.118e-5` vs `2.680e-5`); exact `i=j=k` (`6.2e-17`) | `16/16` | `1.53e-5` | `7.63e-5` | **PASS** |
| **V3** | `H3b_wave_only_cloak_and_overcool` | Blind cloak suppression **`76.04 ± 0.60%`**; over-cool repulsive ratio **`−0.8588 ± 0.0091×`** | `16/16` | `1.53e-5` | `7.63e-5` | **PASS** |
| **V3** | `H3c_coprop_causal_inertia_and_strong_anisotropy` | Unconfounded `Δ_inertia(sky) = +4.779 ± 0.017 × 10⁻⁶`; circular centroid `dy_circ = +1.615 ± 0.011 × 10⁻⁵`; strong anisotropy `|i−j| = 0.10665` | `16/16` | `1.53e-5` | `7.63e-5` | **PASS** |
| **V3** | `H3d_coprop_cloak_and_overcool_inertia` | Co-prop blind cloak suppression **`89.12 ± 0.55%`** (`+5.20e-7`); over-cool strictly repulsive **`−1.609 ± 0.044 × 10⁻⁶`** (`−0.337×`) | `16/16` | `1.53e-5` | `7.63e-5` | **PASS** |
| **V3** | `H3e_twoway_canonical_self_carved_bowl` | Full `H(q,p,K,Π)` Strang: `max ΔK/K = 9.388 ± 0.006%`, `mean ΔK/K = −0.002090`, `sky/wave dK = 853.6×`, `O(dt²) = 3.99994×`, `B = -1 → -1` | `16/16` | `1.53e-5` | `7.63e-5` | **PASS** |

### 4. Transparent Accounting of the 3 Single-Block Outliers (out of 240 Block-Hypothesis Checks)

- **`H1c` (`15/16`) — Block 13:** `amp_+/amp_× = 1.0058` (PASS), `tr_odd_× = +0.0040` (PASS), `tr_even_+ = -4.46e-4 < 0` & `tr_even_× = -4.06e-4 < 0` (PASS); only `tr_odd_plus_signed = -0.2126` exceeded the single-block `|tr_odd| < 0.20` thermal-scatter bound by `0.0126`. Across all 16 blocks, `tr_odd_plus_signed` is centered within `1 SE` of zero (`-0.0259 ± 0.0990`).
- **`H1d` (`14/16`) — Block 04 & Block 05:**
  - **Block 04:** `D_tr(0) = +0.06739`, `D_tr(q²=2) = +0.09179` -> ratio `1.362×` (finite-sample MC scatter slightly below `1.50×`, while `D_+` variation was `1.75%` and `D_×` variation was `1.64%`).
  - **Block 05 (Direct Validation of Astra R1 `P0.1` Guard):** Near the soft spinodal boundary, Block 05's finite-sample `q = 0` scalar trace inverse susceptibility fluctuated negative (`D_tr(0) = -0.02831 <= 0`, `D_tr(q²=2) = +0.08307`). Exactly as fixed following Astra's R1 `P0.1` review, `spin2_study.py` refused to clamp the denominator, recorded `D_tr_q2_over_q0 = null`, and scored Block 05 honestly as `FAIL` on `H1d` (meanwhile `D_+` variation stayed `0.86%` and `D_×` variation stayed `1.31%`).

### 5. Pillar 3 Arm 3B Full Decomposition (16-Block Means)

| Arm 3B Observable (`L = 24`, Single `S³` Field, `B = -1 → -1`) | 16-Block Mean ± SD | Physical Role |
|---|---|---|
| Raw flat Sky+Wave strong scattering (`pol = i` vs `pol = j`) | `−0.459745` vs `−0.353092` (`|Δ| = 0.106654`) | Short-range nonlinear strong-force isospin scattering |
| Primary unconfounded living-inertia pull `Δ_inertia(sky)` | **`+4.779 ± 0.017 × 10⁻⁶`** (`16/16 > 0`) | Pure `M = 1/s` vs `M = 1` gravity at identical `(s, q_s)` |
| Primary active blind-cloak residual `Δ_inertia(cloak)` | **`+5.198 ± 0.248 × 10⁻⁷`** (`89.12%` suppressed) | Blind pre-locked `AMP = 0.117` thermal cloaking |
| Primary active over-cool inversion `Δ_inertia(overcool)` | **`−1.609 ± 0.044 × 10⁻⁶`** (`16/16 < 0`) | Repulsive sign flip at `1.5×` cooling (`−0.337×`) |
| Auxiliary circular matched wave-perturbation centroid `dy_circ(sky)` | **`+1.615 ± 0.011 × 10⁻⁵`** (`16/16 > 0`) | Independent periodic spatial-centroid corroboration |
| Separate full-field canonical momentum contrast `P_full(sky / cloak / overcool)` | `−7.56e-6` / `+9.97e-6` / `+1.93e-5` | Reported separately per Astra R1 `P1.1` (includes Skyrmion recoil momentum) |
| Stiffness+shape & co-relaxation sensitivity (`D(s,1,q_s)−D(1,1,q_1)`, `D(s,1,q_s)−D(s,1,q_1)`) | `−1.043e-6` / `+7.693e-7` | Explicitly separated from pure living-inertia pull |

### 6. Lean 4 Formal Companion Map (`Spin2SingleField.lean`, 19/19 Theorems Verified)

- **FCC `CliffordCLR` Equilibrium & Monotonicity (4):** `su2FccDrift_eq_cliffordCLR_rescaled`, `su2Fcc_existsUnique_iff`, `F12_strictMonoOn`, `su2FccEq_strictMono`.
- **6-to-6 Spatial Metric Bijection & Orthogonal Irrep Basis (6):** `fccMetric_fccBondsOfMetric`, `fccBondsOfMetric_fccMetric`, `fccPlus_exact_metric_and_zero_crosstalk`, `fccCross_exact_metric_and_zero_crosstalk`, `fccMode_orthogonal`, `fccMode_normSq`.
- **4-Arm LIGO Ray-Ruler Universality & Transverse Area (4):** `ligo_rest_clock_invariant`, `ligo_ray_ruler_universal_c_local_one`, `ligo_transverse_area_exact`, `ligo_transverse_area_lt_one`.
- **Conditional Nonlinear Quadrupole Trace & Energy Ratios (2):** `quadrupole_avg_trace_strictly_negative`, `fcc_quadrupole_energy_ratios`.
- **Single-Field `S³` Exact Geodesic & Isospin Symmetry Invariants (3):** `qRightMulExp_preserves_S3`, `s3_geodesic_canonical_invariants`, `isospinCycle_invariants`.

### 7. Independent Review Record & Interactive Explorer

- **Design Review:** [Astra physics & design review for CB-010](t3-thread://v2/ca1e0d6c-caa5-40a8-bc9c-c907a214af4f/thread:delegated-task:command%3Amcp%3Aca22f331-ab16-4717-bd74-5eea1bab2a29%3Adelegate-task%3Acb010-astra-design-review-1)
- **Round 1 Scientific Audit:** [Astra R1 pre-run scientific audit for CB-010](t3-thread://v2/ca1e0d6c-caa5-40a8-bc9c-c907a214af4f/thread:delegated-task:command%3Amcp%3Ab41862cd-f056-4fbe-88e1-c42f36e08bfb%3Adelegate-task%3Acb010-astra-r1-prerun-audit)
- **Round 2 Final Verification (`GO`):** [Astra R2 pre-run verification for CB-010](t3-thread://v2/ca1e0d6c-caa5-40a8-bc9c-c907a214af4f/thread:delegated-task:command%3Amcp%3Af4dbd344-3223-46dc-8aea-996f79dd310c%3Adelegate-task%3Acb010-astra-r2-prerun-verify)
- **Interactive 4-Tab Explorer:** [spin2-010.html](spin2-010.html)

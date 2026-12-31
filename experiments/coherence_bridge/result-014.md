---
doc_id: coherence-bridge-014-results
version: 1.0.0
last_updated: 2026-12-21
status: confirmatory-archived
author: Antigravity
---

# CB-014 Confirmatory Results: Two-Stage Gapless, Gauge-Invariant, Isotropic Spin-2 Gravitational Waves and Active Living-Lattice Control

## Plain-English Summary

### 1. What hypothesis were we testing?
Earlier Coherence Bridge experiments ran into two big walls: on a simple single-shell 3D lattice, spin-2 ripples split into two different speeds depending on polarization (birefringence), and our active cooling, cloaking, and free-particle surfing tests had only been carried out in simpler scalar or massive-wave settings. **CB-014** tested a strict two-stage question built on a **living, self-adjusting 26-neighbor 3D lattice** (where every bond continuously adapts its stiffness in response to local spin alignment):

- **Stage 1 (Strict Gate — had to pass first before Stage 2 was even allowed to run):** Can the 26-neighbor living lattice settle cleanly into an ordered, collapse-free state, and can a gapless, gauge-invariant gravitational-wave operator built on top of that living equilibrium carry clean spin-2 ripples at the same speed in every direction — with both polarizations moving identically, zero ghost instabilities, and clean agreement with the lattice's calibrated wave speed?
- **Stage 2 (Active Control — unlocked only after Stage 1 passed):** When we heat or cool regions of this living lattice, does the self-adjusting medium steer passing gravitational waves and light more strongly than a matched frozen-bond twin? Specifically, can it (a) create a repulsive cooling anti-bowl, (b) cancel out the pull of a full-energy knotted particle (a blind cloak with no tuned fit parameters) and flip it repulsive when over-cooled, (c) push a completely free knotted particle faster across a balanced hot/cold dipole, (d) shield an interior corridor inside a closed cooling-core / warm-shell cavity while still preserving a positive exterior gravitational budget, and (e) bend probe beams more strongly when heated by a prescribed gauge-invariant gravitational-wave energy packet whose amplitude doubles?

### 2. Did it pass, fail, or come back mixed?
**It passed cleanly across both stages inside its preregistered effective-model scope.**
- **Stage 1 passed** all integrity checks and passed admission across all sixteen independent simulated worlds, unlocking Stage 2.
- **Stage 2 passed** all integrity checks and all five empirical comparisons in every one of the sixteen simulated worlds, with clear separation between the living adaptive lattice and its frozen-bond twin at every single test point.

### 3. Mechanically, *why* did it behave that way?
- **Why Stage 1 was clean and ghost-free:** In flat space, our staggered gravitational-wave operator is constructed with exact discrete symmetries that keep the two physical wave polarizations strictly separated from unphysical bookkeeping modes, and its kinetic metric sits at the unique balance point where constraints stay frozen instead of blowing up into unstable ghost modes (when we deliberately broke that balance point in a control run, the ghost mode immediately grew more than sevenfold). Going to a larger grid shrank residual directional differences nearly fivefold, confirming clean high-order isotropy.
- **Why the living lattice consistently beat its frozen-bond twin in Stage 2:** When a region is cooled or heated, spins realign slightly. In the frozen-bond twin, the response stops after one linear step. In the living lattice, tighter spin alignment strengthens the bonds, which in turn pulls neighboring spins into even tighter alignment — a closed-loop feedback gain that boosted active gravitational bending, repulsive over-cooling, free-knot surfing, outer-shell shielding, and wave-energy responses by roughly thirty-eight to sixty-two percent (and more than doubled the zero-net-heat outer-shell deficit while boosting the excess-heat shell deficit by seventy-three percent; for the blind cloak itself, both living and frozen worlds suppressed roughly ninety-six percent of their respective uncloaked pulls).
- **Why the outer-shell cavity shielded the inside yet pulled from the outside:** Because the living lattice's stiffness curve bends downward with temperature (concavity), a warm outer shell loses more stiffness than an equal-and-opposite cool inner core gains. As a result, a beam flying through the interior corridor felt the steep inner core and was pushed outward (shielded), while a beam passing outside the shell still felt a net inward pull — and adding extra heat to the outer shell strengthened that exterior pull while leaving the interior shield intact.
- **Why the blind cloak worked so well with zero fitted knobs:** Once we included the knotted particle's full energy (both its quadratic and dominant quartic pieces), setting the cooling core's width directly from the knot's own measured spread and matching its total heat budget canceled about ninety-six percent of the knot's lensing automatically; doubling that cooling flipped both gravitational waves and light from inward attraction to outward repulsion.

### 4. Important boundaries and what this tells us to try next
To read these results honestly, four clear modeling boundaries must be kept front and center:
1. **Effective wave operator, not yet spontaneous microscopic gravitons:** Stage 1's clean all-direction wave speed comes from our deliberately constructed gauge-invariant wave operator calibrated to the living lattice's equilibrium stiffness — not directly from the 26-neighbor bond springs themselves (which still show polarization splitting at shorter wavelengths if used directly as a spring tensor, and whose own scalar light wave still slows by roughly eight to nine percent along the steepest diagonal at finite grid size before converging toward the continuum limit on finer grids). Deriving an intrinsically isotropic spin-2 stiffness directly from microscopic bond dynamics without imposing the wave operator remains a separate next challenge (`CB-014B`).
2. **Filtered pipeline gauge immunity vs. gauge-fixed curved propagation:** In Stage 2, incoming waves pass through an exact filter that strips unphysical gauge bookkeeping before entering the curved lattice (giving exact invariance to incoming gauge shifts), while the curved wave solver itself evolves in a fixed harmonic gauge (where the two gravitational-wave polarizations and light share the same curved wave equation, so their agreement and factor-of-two living-inertia doubling are built-in structural features of the shared operator).
3. **Prescribed wave heating & inherited Skyrmion response coupling:** The gravitational-wave energy test prescribes the heating sign and gain externally (testing how the living lattice amplifies a gauge-invariant, quadratically scaling energy source rather than discovering self-consistent graviton self-gravity from scratch), and the free-surfing Skyrmion inherits `CB-011`'s coupling convention where its quartic energy term stabilizes the knot without coupling to the local stiffness gradient (so both the surfing direction and the measured living amplification are certified specifically under that inherited coupling convention; invariance under alternative quartic couplings remains open).
4. **Model-internal scope & thermal-seed ensemble:** The sixteen independent "worlds" share identical deterministic landscapes and differ strictly in their independent random thermal seeds — so passing all sixteen worlds certifies robustness against thermal fluctuations inside this Coherence Lattice effective model (with tight one-to-two-percent spread on primary bending and surfing amplitudes and larger six-to-fourteen-percent relative spread on smaller differential observables like cloak residuals and shell deficits, all comfortably inside pass margins), rather than generality across physical parameters or laboratory gravity (open Tier B–C).

**Next scientific step:** With the two-stage gapless spin-2 active-control milestone archived cleanly, the frontier roadmap points directly to two clear follow-ups: (i) **`CB-014B`** (testing whether an intrinsically isotropic spin-2 stiffness can emerge directly from multi-shell microscopic bond couplings without an imposed Symanzik ADM discretization, plus dynamical plastic-reconnection shear fluidization), and (ii) **`CB-015`** (long-time dissipative living thermodynamic work, closed recoil, and energy-budget closure under driven cycles).

---

## Technical Details & Receipts

### Provenance & Execution Receipts
- **Locked Pre-Run Commit (`HEAD`):** `c97c9dd1e6e1c5bb4ab68481df17229c9d75fbe2` (`clean_git_at_run = true`, zero edits to `CB-001`..`CB-013B`)
- **Verified `pre_run_bundle_sha256`:** `624db2256f46fc39d21c8933972e102038fa47a139ed25826240361275a90cdf`
  - [cb-014.md](./cb-014.md): `ac373290c6e11598793edb3e9502258ec0012774ad7be56f6904fc094b3729a9`
  - [GaplessSpin2LivingGravity.lean](./GaplessSpin2LivingGravity.lean): `cd456874134adf027271ae421776bacbc9e8ad07cfed29abb9c98c77a11f0db8`
  - [lean-014.log](./receipts/lean-014.log): `691c693357ec55bcba10e2edabcb87770ba6e23420241d29ee47cde50b4a575f` (8/8 theorems, `-DwarningAsError=true`, strictly `[propext, Classical.choice, Quot.sound]`, zero `sorryAx`)
  - [spin2_gapless_engine.py](./spin2_gapless_engine.py): `c5283fd577b0e245075e9aa12813c914890d9f75fcc8be19a04e3b0d6fb805b8` (`c99_source_sha256 = 518908579c5bf3c46ef45667dbfaffbc34edc71336b59025bdbe6dc3b865b2eb`)
  - [spin2_gapless_study.py](./spin2_gapless_study.py): `825d067c439e63fb154b79dd96b9331558673ab3c9725789ef466a89017e0d54`
- **Confirmatory Archive:** [receipts/cb-014/summary.json](./receipts/cb-014/summary.json) + [receipts/run-014.log](./receipts/run-014.log) (`N = 16`, stages `11, 12`, total elapsed `622.93 s`, `--audit-only` `full_exact_match = true`, `max_p_holm_diff = 0.0`, all 35 `.sha256` sidecars verified).
- **Final Verdicts:**
  - `G0_stage1 = true` (`12/12`), `G0_stage2 = true` (`10/10`), `stage2_executed = true`
  - `V1_stage1_gapless_isotropic_spin2 = PASS`
  - `V2_stage2_living_spin2_control_and_backreaction = PASS`

### Unified Distribution-Free Holm–Bonferroni Family (`M = 6`, `N = 16`, One-Sided `binomtest` vs. $p_0 = 0.5$, $\alpha = 0.05$)

| Hypothesis | Phase | All Subtests `k / N` | `p_raw` | `p_holm` | Result |
|---|---:|---:|---:|---:|---|
| `H1a_s1_lebedev26_living_equilibrium_and_order` | Stage 1 | `16 / 16` (4/4 subtests; `p_s1_cons = 9.155e-5`) | `1.526e-5` | `9.155e-5` | **PASS** |
| `H2a_s2_living_antibowl_and_einstein_doubling_gw_light` | Stage 2 | `16 / 16` (3/3 subtests) | `1.526e-5` | `9.155e-5` | **PASS** |
| `H2b_s2_blind_skyrmion_cloaking_and_overcool_inversion` | Stage 2 | `16 / 16` (3/3 subtests) | `1.526e-5` | `9.155e-5` | **PASS** |
| `H2c_s2_free_skyrmion_surfing_living_over_frozen` | Stage 2 | `16 / 16` (2/2 subtests) | `1.526e-5` | `9.155e-5` | **PASS** |
| `H2d_s2_outer_shell_shielding_and_stiffness_deficit_budget` | Stage 2 | `16 / 16` (4/4 subtests) | `1.526e-5` | `9.155e-5` | **PASS** |
| `H2e_s2_prescribed_tt_energy_heating_and_scaling` | Stage 2 | `16 / 16` (3/3 subtests) | `1.526e-5` | `9.155e-5` | **PASS** |

### Stage 1 Deterministic (`stage99_stage1.json`) & Per-World (`N = 16`) Summary

| Quantity | Measured Value | Gate / Reference |
|---|---:|---|
| Living Lebedev-26 `K_mean` ($\beta_{\mathrm{near}} = 0.38$, `N=16`) | `8.7620 ± 0.0020` (`min_K = 7.258`) | Collapse-free (`> 2.0`), `< 13.0` |
| Living Lebedev-26 shell hierarchy (`SC > FCC > BCC`) | `8.8920 > 8.6733 > 8.5658` | `16/16`; `max CLR fp err = 2.19e-4 < 0.02` |
| Living Lebedev-26 `K_mean` ($\beta_{\mathrm{far}} = 0.70$, `N=16`) | `10.7216 ± 0.0007` | `K_far > K_near` (`16/16`) |
| Flat ADM pure-gauge `max|G3|` / Bianchi / C-vs-Py / C-symbol | `4.35e-14` / `2.13e-14` / `0.00` / `1.11e-14` | `< 1e-12` (`< 1e-9` C-vs-Py) |
| DeWitt $\gamma = -1/2$ vs. broken $\gamma = 0$ `H_ratio` | `1.000000000000` vs. `7.2215` | `|r-1| < 1e-6` vs. `> 5.0` |
| 6-direction ADM anisotropy (`L=32 → L=48`, ref `c_pred`) | `1.0939% → 0.2213%` (`4.94×` reduction) | `aniso_48 < aniso_32`, `< 1.0%` |
| `L=48` ADM `max_biref` / `max_H_run` / `max_M_run` / `v_cm vs v_pk` | `8.38e-14` / `1.31e-14` / `9.14e-16` / `0.146%` | `< 1e-6` / `< 1e-12` / `< 1e-12` / `< 1.0%` |
| 6-dir Lebedev-26 substrate light max dispersion (`L=32 → 48`) | `17.777% → 8.246%` (axial `100` match `0.4975%`; `(321)` GW/substrate mismatch `8.744%`) | `L48 < L32`, axial `< 1.0%` |
| 6-dir matched Symanzik light vs. ADM GW (`L=48`) | `3.03e-11%` | `< 0.5%` |
| Unnormalized bond-spring birefringence disclosure (`110`) | `16.949%` | Disclosed (open `CB-014B` / Tier B) |

### Stage 2 Confirmatory Living vs. CRN-Paired Frozen-$K$ Summary (`N = 16`, Zero-Drive Subtracted; Living/Frozen Ratios Are Ratios of 16-World Ensemble Means)

| Stage 2 Arm & Probe | Living (`freeze_K=0`) | Frozen-$K$ (`freeze_K=1`) | Living / Frozen Ratio | Notes |
|---|---:|---:|---:|---|
| **Anti-bowl** `gw+` (`Z=s`) | `-0.03436 ± 0.00044` | `-0.02467 ± 0.00042` | `1.393×` | `Z=s / Z=1`: `2.047×` (L), `2.053×` (F) |
| **Anti-bowl** `gw×` (`Z=s`) | `-0.03359 ± 0.00041` | `-0.02410 ± 0.00040` | `1.394×` | `Z=s / Z=1`: `2.047×` (L), `2.054×` (F) |
| **Anti-bowl** `light` (`Z=s`) | `-0.03637 ± 0.00049` | `-0.02615 ± 0.00048` | `1.391×` | `Z=s / Z=1`: `2.052×` (L), `2.059×` (F) |
| **Full-E Skyrmion bowl** `gw+` / `gw×` / `light` | `+0.03426` / `+0.03324` / `+0.03609` | `+0.02119` / `+0.02059` / `+0.02236` | `1.617×` / `1.614×` / `1.614×` | 100% `E0+E2+E4` (`rel_err = 5.60e-14`) |
| **Auto-$R_{\mathrm{rms}}/\sqrt{3}$ Blind Cloak** `gw+` / `gw×` / `light` | `+0.00145` / `+0.00144` / `+0.00140` | `+0.00092` / `+0.00092` / `+0.00090` | **Suppression: `95.78%` / `95.66%` / `96.12%` (L)** vs `95.65%` (F `gw+`) | $R_{\mathrm{cloak}} = 1.88846$ (zero fitted knobs) |
| **2× Blind Over-Cool** `gw+` / `gw×` / `light` | `-0.02203` / `-0.02143` / `-0.02358` | `-0.01561` / `-0.01517` / `-0.01671` | `1.411×`–`1.413×` | Clean repulsive flip on all 3 (`16/16`) |
| **Free $B = -1$ Skyrmion Surfing** `dy_net` | `-0.9066 ± 0.0089` | `-0.6199 ± 0.0040` | `1.463×` | `B = -1 → -1` (`64/64` runs), `dH < 1e-6`, `ne < 1e-12` |
| **Free $B = -1$ Skyrmion Surfing** `Ps_net` | `-16.131 ± 0.199` | `-10.875 ± 0.078` | `1.483×` | Certified under inherited `CB-011` coupling |
| **Outer Shell ($\gamma = 1.00$)** `M_def_net` ($\sum\Delta\beta=0$) | `+2.183 ± 0.146` | `+0.935 ± 0.091` | `2.334×` | Living concavity monopole excess (`CV = 6.7%`) |
| **Outer Shell ($\gamma = 1.15$)** `M_def_net` | `+6.896 ± 0.152` | `+3.991 ± 0.092` | `1.728×` | Strict growth over $\gamma = 1.00$ (`16/16`) |
| **Outer Shell** inner corridor `gw+` (`b=3.0`, $\gamma=1.00 / 1.15$) | `-0.04259` / `-0.04363` | `-0.03091` / `-0.03160` | `1.378×` / `1.381×` | Repulsive inner shielding (`16/16`) |
| **Outer Shell** far exterior `gw+` (`b=8.5`, $\gamma=1.00 / 1.15$) | `+0.00403` / `+0.00663` | `+0.00276` / `+0.00449` | `1.461×` / `1.477×` | Attractive exterior pull growing with $\gamma$ (`CV = 6.5%`) |
| **Prescribed TT Heating ($A_1 = 0.04$)** `gw+` / `gw×` / `light` | `+0.00968` / `+0.00942` / `+0.01032` | `+0.00646` / `+0.00628` / `+0.00689` | `1.499×` / `1.500×` / `1.497×` | `ds_ctr`: `-0.01958` (L, `CV = 10.5%`) vs `-0.01225` (F) |
| **Prescribed TT Heating ($2 A_1 = 0.08$)** `gw+` / `gw×` / `light` | `+0.04665` / `+0.04530` / `+0.04965` | `+0.02896` / `+0.02814` / `+0.03087` | `1.611×` / `1.610×` / `1.608×` | **`A2/A1` ratio: `4.823×` / `4.812×` / `4.811×` (L)** vs `4.48×` (F) |
| **Stage 2 Stability & Physical-Mode Bounds (`16 × 10` baths)** | `min_K = 6.147`, `max_K = 9.943` | — | `max_non_TT_L2 = 9.333%` | `max_beam_dE_rel = 1.15e-6`, gauge diff `4.16e-17 / 5.55e-17` |

### Transparent Methodological Disclosures (Incorporating All Pre-Run R2 & Post-Run Certification P2 Notes; Full Audit Trail in [review-014.md](./review-014.md))
1. **Pipeline Gauge Filtering vs. Gauge-Fixed Curved Dynamics:** Entry staggered-Fourier TT projection (`P_TT`) removes incoming pure spatial gauge content exactly (`4.16e-17` / `5.55e-17` on live thermal backgrounds at `dt = 0.04` / `0.005`), while curved evolution runs in fixed harmonic gauge (`use_lichn = 1`), accumulating `<= 9.333%` non-TT $L^2$ norm across all 16 confirmatory blocks. Independent post-run TT reprojection of outgoing fields and momenta across all 16 blocks (`gpt-6.3-astra [xhigh]`) measured mean (max) absolute relative deflection shifts of `0.164%` (`0.434%`) on the anti-bowl, `3.282%` (`5.119%`) on the Skyrmion bowl, and `2.674%` (`4.130%`) on doubled TT heating, with `0/16` sign reversals across every arm.
2. **Shared Harmonic Wave Operator in Stage 2:** Under `use_lichn = 1`, each metric component obeys the same curved Symanzik wave equation as the scalar light probe; agreement between `gw+`, `gw×`, and `light` and `Z = s / Z = 1` doubling (`~2.05×`) reflect that shared effective operator + reciprocal inertia $Z = s$ rather than independent dynamical emergence.
3. **Skyrmion Source vs. Response Coupling:** The heating *source* sums 100% of `E0 + E2 + E4` (`rel_err = 5.60e-14`; lattice-pinned virial residual `E2 - E4 + 3 E0 = -85.99`), while the free-surfing *response* Hamiltonian follows `CB-011`'s convention (`E2 ∝ s`, `E0 ∝ s²`, quartic `E4` unscaled). Both the surfing direction and the certified `1.463×` living displacement amplification are established specifically under that inherited coupling convention; invariance under alternative quartic-coupled response Hamiltonians was not tested and remains open.
4. **Stage 1 Scope & Small Documentation Precision Notes:**
   - The normalized dual-shell `SC+FCC` sixth moment along `(1,1,1)/√3` is `17/135` (`4/27` is the FCC-only value; the Lean inequality `≠ 1/7` and separation stand).
   - Stage 1's 6-direction ADM sweeps run on Stage 99's reference `c_pred_ref`, while per-block runs measure axial `(1,0,0)` substrate light speed (`0.991947 ± 0.000008`); the uniform `c_local = 1` check is an algebraic consistency identity (duplicating Theorem 8), and the `(3,2,1)` finite-wavelength GW/substrate mismatch is `8.744%` at `L=48`.
   - Stage 99's C99 plane-wave check covers 6 directions (`1.11e-14`), while independent post-run full-BZ 36-component impulse-response FFT verification over all `1,728` wavevectors confirmed `3.66e-15` (`3.88e-15` in R2 review; archived in `review-014.md`); `max_H` updates every Verlet step while `max_M` and `dE` sample every 10th step + completion; the block non-TT monitor tracks four living `+` runs per block; `G0_stage1` also checks `light_dE_rel < 1e-4` and `G0_stage2` checks 10 booleans grouped into 8 documented items; the `F''=0` linear CB-010 control is a 64-phase quadrature identity; the engine header mentions the older curved divergence-form path while Stage 2 runs exclusively `use_lichn = 1`; and `H1a`'s `collapse_free` subtest is also gated by `G0_stage1`.
5. **Authentic `CB-010` Comparator Scope:** Stage 99's `CB-010` comparator tests the quasistatic nonlinear equilibrium-curve Jensen shift (`ΔK = -5.941e-5` on pure gauge vs. `-1.73e-17` at linearized `F''=0`, contrasted with TT Isaacson `E_pg = 0.0` and exact `4.000×` amplitude scaling), while full dynamical FCC-chain backreaction remains outside `CB-014`.

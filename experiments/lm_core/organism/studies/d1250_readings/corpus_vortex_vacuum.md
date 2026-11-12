# Corpus map: phase vortices, the coupling rule (CLR) with its Shannon and Fiedler terms, "electrons", and the oscillating vacuum

Worker report, 2026-11-11. Read-only on every repository. No organism dynamics were run. Literature not searched.
Scratch checks (closed-form or static, on the corpus's own lattice and phase builders, each under a minute):
`/Users/parzival/workspace/foundation-runs/workers_2026-11-11/corpus_vortex_vacuum/` (`*.py` with matching `*.out`).

Corpus root used below: `CL = /Users/parzival/workspace/oneirocom/project89/wayfaring/06_intelligence/coherence_lattice`.
Foundation worktree: `F = /Users/parzival/workspace/foundation-lean-integrate2`.

Status words: **PROVED** (kernel-checked Lean, or an exact identity I checked), **MEASURED** (numbers in a saved file or reproduced by me), **DERIVED** (informal derivation in a doc), **ASSERTED** (stated without backing), **WRONG** (contradicted by the corpus's own later work or by my check), **NOT FOUND**.

---

## 0. Short answer

1. **"Splash": NOT FOUND.** No file, commit message, script or directory in the corpus, the Foundation worktree or the wider workspace uses "splash" for this work. The only hits are a Loom Papers metaphor (`CL/papers/the_loom_papers/BOOK_II_THE_SCIENCE/07_the_universal_medium.md:28`, the medium becomes "splashy" at low damping) and unrelated files. The work that matches the description (phase vortices, "electrons", the CLR with a Shannon term and a Fiedler term) is the lattice-theory arc of February to April 2026: LT-105, LT-174, LT-177, LT-179/180, D9 (LT-196 to LT-198), LT-220 and the clr_bkt_soc audit of May to June 2026. The "oscillating vacuum" idea runs from `papers/opus_45/coherence_energy_matter.md` (December 2025) to `COHERENCE_FIRST_FOUNDATION.md` (May to September 2026).
2. **No run holds a vortex in place with the coupling rule.** In every run where a vortex persists, it was frozen, pinned site by site, or imposed by a frequency drive built to produce winding 1. In the one coupled run where the phases move (with the core pinned), the CLR does not leave a dead core: the coupling profile is flat and the bulk coupling matches the run with no vortex.
3. **The "dead core" and the Shannon/Fiedler "protection" rest largely on construction seams.** I rebuilt the phase fields of LT-105 and LT-174 with the corpus's own code. 616 of LT-105's 620 permanently dead bonds lie on minimum-image seams, not at the vortex core. LT-174's graph split (λ₂ = 0, which its Fiedler term then "repairs") is two full-width seam lines that pass through the cores. The "chiral vortex ring" behind the K_bulk → 16/π² protocol leaves 27% of bonds alive and 630 components before any dynamics run.
4. **The electron identification is asserted, and every dynamical g−2 measurement has the wrong sign.** The corpus's own later work closed the mean-field route to g > 2 (journal no-go of 2026-03-11, kernel-checked as `vD_sq_ge_third`). The living-coupling g-factor measurement gives δg < 0. The surviving "g = 2.0023" is α put into the standard QED series.
5. **Lean does not touch vortices under the CLR.** The nearest exact results are the survival line c > 4/r (`CLRBondCollapse`; kernel-checked per DESIGN, but an untracked file outside the library), Fiedler budget neutrality, vortex marginality with 2/π imported, the v_D² no-go, and a toy self-writing ring that keeps a winding when 8|q| < n.

---

## 1. Map of the work

| # | Item (path) | Date (git) | Claim | Backing | Status |
|---|---|---|---|---|---|
| 1 | LT-105 `CL/papers/current/lattice_theory/vortex_clr_equilibrium_theorem.md` + script `CL/experiments/lattice_theory/canon/v4_2026-02-14/108_vortex_clr_equilibrium_verification.py` | 2026-02-23/25 | Per-bond CLR equilibrium K* = (r/2)cos Δθ R₀(K*); K* > 0 iff cos Δθ > 4/r (l.32-36). At r_BKT, 48.2% of bonds dead (l.83); ~31% irreducible at any r, "topologically constrained core" (l.97); paramagnetic "BKT window", the electron lives there (l.151) | Static per-bond solve on a frozen vortex-pair phase field. No saved output found | Threshold: **PROVED** (Lean, §4). Dead-core census: **WRONG** as physics (seam artifact, §2.1). Paramagnetic g > 2: **WRONG** (no-go, §3). Registry: EMPIRICALLY_SUPPORTED (`theorem_registry.yaml:2158`) |
| 2 | LT-174 Shannon-sensitive CLR `.../shannon_sensitive_clr_theorem.md` + `169_shannon_clr_dynamics_verification.py`, `probe_shannon_clr_vortex.py` | 2026-02-25 to 03-01 | Adding η I_phase (∂ρ/∂K_ij − ⟨∂ρ/∂K⟩) (Fiedler sensitivity (v₂ᵢ−v₂ⱼ)²) "protects vortex core bonds", restores λ₂ > 0 and C > 0; 6/6 gates; "VERIFIED" (l.3, 325-358) | K-only Euler dynamics on frozen phases. No saved log found. I reproduced the dead-bond counts exactly | Budget neutrality: **PROVED** (Lean). "Core bonds are the sole bridges": **WRONG** (seams, §2.2). Gates loosened vs. docstring (§2.2). Registry: EMPIRICALLY_SUPPORTED (`:3206`) |
| 3 | LT-177 breathing vortex `CL/journal/theory/2026-02-26-lt177-breathing-vortex-k-dynamics.md` | 2026-02-26 | Honeycomb L=16, one vortex, Shannon-CLR: 2 dead core bonds, K_core 0.021 vs bulk 2.13, 84 complex Jacobian pairs | Journal numbers; output `out/lt177_breathing_vortex.json` NOT FOUND | **ASSERTED** (journal only) |
| 4 | LT-179/180 `.../vortex_gfactor_orbital_current_theorem.md` | 2026-03-01 | "The electron IS a vortex" (l.17); living-K g = 1.962, δg_cloud = −0.087; L-scaling: sign flips, extrapolated δg(L→∞) = −0.108 (l.6) | Ampère-loop measurement | Electron identity **ASSERTED**. δg < 0 **MEASURED** (doc numbers), wrong sign for the electron |
| 5 | LT-76 `.../emergent_dirac_vortex_core.md` | 2026-02-20 | No emergent Dirac cone at a vortex core (2π flux, localized SOC, no sublattice) | Derivation + script 81 | **DERIVED** (negative result; honest) |
| 6 | LT-72 `.../vortex_topology_dynamical_charge.md` | 2026-02-20 | Charge = winding number on a ring T^N; ΔE ≈ 2π²Kn²/N; "WvdM bridge": vortex = confined photon | Standard XY twisted-state algebra; the bridge is labelled HYPOTHESIS in the doc | Algebra **DERIVED** (standard). Particle identification **ASSERTED** |
| 7 | D9 / LT-196, LT-197, LT-198 `.../spontaneous_skyrmion_genesis.md`, `CL/papers/publication/d9_gauge_dressed_vortex/paper.tex`, script `CL/experiments/lattice_theory/scripts/d9_vortex_mc_gauge.py` | 2026-03-05/06 (pub. 2026-04) | A U(1) vortex nucleates an SO(3) skyrmion that survives after the vortex is removed; "matter creation from nothing" (l.11); "electron as midwife" (l.202-207); 3-torque gauge CLR = Shannon + Fiedler + pruning (l.76-83) | Logs `CL/out/d9_kuramoto_circ_L{6,8}*.log`, `d9_L10_s42_dfnone.json` present | Skyrmion persistence after scaffold removal: **MEASURED** (logs). "Spontaneous vortex": **WRONG** wording, because the drive builds the winding in (§2.4). 4 of 7 gates FAIL, relabelled "gate-definition artifact" (l.234-244) |
| 8 | clr_bkt_soc `CL/papers/publication/clr_bkt_soc/` (`paper.tex`, `clr_vortex_kbulk_cert.py` + results, `vortex_necessity_control*`, `diag2*`) | 2026-04-03; audit 2026-05-30 to 06-20 | Original: the CLR + vortex self-tunes K to K_BKT = 2/π, "closes" the α step. Audit (abstract l.34-60): strong form REFUTED; the vortex is a one-sided wall only | Saved JSONs. Seeded-vortex coupled run, core pinned | Refutation **MEASURED/DERIVED** (§2.5). Registry LT-214 downgraded to HYPOTHESIS (`theorem_registry.yaml:4226`) |
| 9 | Living Mind L1 vortex detection, commit `9a5ecaad1` | 2026-04-24 | Real vortices form in bare phase dynamics; K on vortex loops 0.423 vs 0.501 (15% lower) | Commit message; one run (apr32), one checkpoint | **MEASURED** (single run, as reported). Interpretation confounded (§2.6) |
| 10 | LT-220 genesis `CL/research_registry/theorem_registry.yaml:4421-4446`, `lattice_engine/src/bin/genesis.rs` | 2026-04-06 | Clean lattice + derived noise + CLR → "matter from nothing"; 53 "particles" with \|Q\| > 1, largest Q = 6.4 | Cited artifacts `lattice_engine/out/genesis_l48_enhanced/*` NOT FOUND; one seed, one size; its own open validations (seeds, sizes, charge quantization) unrun | **ASSERTED** (no artifacts present; non-integer charges) |
| 11 | LT-221 "diamond chemistry" (`theorem_registry.yaml:4454-4479`) | 2026-04 | {111} planes = orbitals, one vortex = one electron, Pauli = opposite winding, hydrogen = vortex + skyrmion, 13.6 eV | Labelled HYPOTHESIS | **ASSERTED** |
| 12 | Mechanism A′ bridge pin, `lattice_engine/src/fields.rs` (commit `e369d85be`) | 2026-04-27 | Pin high-Fiedler-sensitivity bridges at K_BKT = 2/π, "zero free parameters" | Code. 2/π imported | Engineering rule. "Zero free parameters" **ASSERTED** (2/π is an import) |
| 13 | K_bulk FSS readout (EXP-LT-218), Foundation branch `intake/fable-kbulk-fss-20260903`, `docs/intake/KBULK_FSS_2026-09-03/READOUT.md` | 2026-09-03/04 | On the chiral-vortex-ring protocol, the Fiedler channel is the disconnected-graph fallback in 99.99% of calls (l.35); 50 live components (l.61); K_bulk ≈ 16/π² is geometry plus the chosen r (l.84) | Preregistered runs | **MEASURED** (not merged to main). My static check explains the fragmentation (§2.3) |
| 14 | Vacuum / ontology: `CL/papers/opus_45/coherence_energy_matter.md` (Axiom 1, l.50-52), `coherence_origin_of_spacetime.md` (l.222 "mass is locked coherence"), `self_observing_manifold.md`; `CL/papers/current/lattice_theory/COHERENCE_FIRST_FOUNDATION.md` (l.15-38: vacuum = maximally phase-locked ground state; particles = topological modes); Foundation copy `F/docs/COHERENCE_FIRST_FOUNDATION.md` | 2025-12-03 to 2026-09-28 | One oscillator → many by self-interference; vacuum, particles, forces and constants all emergent | Framework text; its own ledger lists the keystone (Conjecture S) as OPEN and the graph as hand-fed in 100% of experiments (`COHERENCE_FIRST_FOUNDATION.md:355-357`, `genesis.rs:90`) | **ASSERTED** (programmatic); the docs say so themselves |
| 15 | Vacuum entropy sink `CL/papers/current/vacuum_entropy_sink.md` | 2026-04-25 | The CLR's coherence ascent on the vacuum lattice needs the de Sitter horizon as entropy sink | Research plan draft (status: open_direction) | **ASSERTED** (plan only) |
| 16 | α formula 1/α = R₀(2/π)⁻⁴ (π/4)^−(1/√e + α/2π) (e.g. `CL/papers/current/canon/skeleton.md:15`, `UNIFIED_COHERENCE_PARADIGM.md:401` "[PROVED] 1.5 ppb") | 2026-03 onward | α derived from the vacuum CLR on diamond | See §3 | Known-flawed. Audits: 2/π imported; exponent choice; ppb claim misreported |

---

## 2. (a) What the simulations showed about vortices held by the coupling rule

### 2.1 LT-105: the "dead core" is mostly seams (my check, MEASURED)

The script assigns θ = atan2(projected minimum-image offset to core⁺) − atan2(… to core⁻) separately for each core, over the 27 neighbouring images (`108_vortex_clr_equilibrium_verification.py:333-371`). Where a site's nearest image of a core switches, the phase jumps by construction. I imported the script's own `setup_lattice_and_vortex` read-only (python -B) and classified each bond as a "seam" bond (its ends use different images of a core) or a smooth bond (`corpus_vortex_vacuum/check_lt105_seams.py`, `.out`):

| L | r | dead bonds (cos Δθ ≤ 4/r) | on seams | smooth |
|---|---|---|---|---|
| 8 | 4.18 | 987 (48.2%), matching the paper's 48.2% (l.83) | 734 | 253 |
| 8 | 8 | 646 (31.5%) | 641 | 5 |
| 8 | 100 | 620 (30.3%), the paper's "~31% irreducible" (l.97) | 616 | 4 |
| 6 | 100 | 331 (38.3%) | 328 | 3 |

Of the 615 bonds with |Δθ| > 90° at L=8, 611 are seam bonds. The "topologically constrained core that the CLR cannot unwrap" is a property of how the phase field was written, not of the vortex. That 44.8% of all bonds are seam bonds at L=8 and 54.3% at L=6 also predicts the paper's finite-size trend (r* falls with L, l.120-129): the seam share shrinks. The vortex lines run along e_t = (0,0,1), but the minimum-image rule uses images of a core point, not of a line.

### 2.2 LT-174 (Shannon-sensitive CLR): the bridge it protects is two seam lines (my check, MEASURED)

`169_shannon_clr_dynamics_verification.py` freezes the phases (`cos_dth0`, l.298) built by `make_vortex_pair` (l.141-152, minimum image per core, cores on lattice sites at rows L/4 and 3L/4). Only K evolves. My reconstruction (`check_dead_bonds.py`, `locate_dead.py`, `split_cause.py`, `split_map.py`) reproduces every dead-bond count in the paper's table (l.325-334): L=32 at r = 4.5, 5, 6, 8, 12 gives 120, 112, 108, 100, 100; L=16 gives 60; L=24 gives 84.

- At L=32, r ≥ 8, 90 of the 100 dead bonds lie away from the cores, on seams with |Δθ| ≈ 92-109°.
- Removing all dead bonds at r = 6 splits the torus into two halves of 512 sites. The cut is two full-width horizontal lines, between rows 7/8 and rows 23/24. These are the minimum-image row seams of each vortex, and each passes through the other vortex's core because the cores sit exactly L/2 apart (`split_map.out`).
- Removing only the near-core dead bonds leaves the graph connected; so does removing only the off-core ones. The split needs the seam lines.
- So "vortex core bonds, though small in number, are the sole bridges between graph components" (paper l.47) is wrong for this construction. The Fiedler vector of the split graph marks the two halves, so the structural push lands on the seam bonds. The "~10²⁵× bulk" sensitivity (l.18) is a nonzero value divided by a numerical zero. It comes from a repeated zero eigenvalue, exactly the case Lean shows is ill-posed (`equalWeightK3_repeatedFiedler_edgeGap_not_unique`, §4).
- A phase field written as a sum over periodic images (cores at plaquette centres; `seamfree_pair.py`, `.out`) keeps the graph connected at r = 6 with no Fiedler term (1 component). It is not fully seam-free either: the truncated image sum leaves one 28-bond line, and I did not add the linear correction. The disconnection that LT-174 repairs depends on how the field is written.

Process points in the same script, from the code:
- G4 was loosened from the docstring's per-bond 1% (l.34) to mean-ratio > 0.85 (l.481).
- G5 was loosened from |ΔK|∞ < 1e-6 (l.35) to a time-averaged 5e-3 (l.282, 488).
- "Revival" means K > 1e-4 (l.495).
- "Seed independence" (paper l.336) varies the K_seed value in a deterministic run; there is no random seed.
- "Conjecture 4.4 (capital ascent) VERIFIED" (l.358) is a monotone recovery that no gate tests.
- The construct under all of this, C = I_phase·ρ, is being retired by the lead (DESIGN entry near `F/experiments/lm_core/nursery_gate_v0/v15/DESIGN.md:27955-27960`). Lean holds `positive_capital_does_not_force_nonnegative_derivative`.

What survives from LT-174: budget neutrality, Σ S_ij = 0 (a trivial identity, **PROVED** in Lean), and the Fiedler sensitivity formula (v₂ᵢ−v₂ⱼ)² for a simple λ₂ (**PROVED** in Lean, with hypotheses).

### 2.3 The chiral vortex ring under the K_bulk → 16/π² protocol is shattered before dynamics (my check, MEASURED)

`CL/experiments/lattice_theory/scripts/kbulk_at_crossing.py:15-80` runs the "191 birth" with `assign_chiral_vortex_ring_phases` (`184b_lt183_vortex_ring_g2_convergence.py:762-785`). This flips the sign of the poloidal phase on sublattice B. On the bipartite diamond every bond is A–B, so every bond sees Δθ ≈ 2φ. Static count at r = 5.893 (`check_chiral_ring.py`, `.out`):

| L | texture | alive (cos > 4/r) | components | isolated sites | mean cos Δθ |
|---|---|---|---|---|---|
| 8 | acoustic (one sign) | 1882 / 2048 (91.9%) | 1 | 0 | 0.903 |
| 8 | chiral | **554** / 2048 (27.1%) | 630 | 584 | 0.039 |
| 16 | chiral | 4298 / 16384 (26.2%) | 5544 | 5314 | 0.019 |

The 554 matches the EXP-LT-218 readout's "static baseline 554 bonds" (the K_bulk memory note). The chiral texture is not a defect in an ordered vacuum. It is a near-random bond field, which explains why that readout found the Fiedler channel on the disconnected-graph fallback in 99.99% of calls.

### 2.4 D9 / LT-196: the winding is put in by the drive, then frozen (MEASURED from logs and code)

The "Kuramoto vortex bootstrap" uses ω_i ∝ atan2(y, x)/(2π). The script's own docstring says this profile gives a "guaranteed single vortex (winding=±1)" (`d9_vortex_mc_gauge.py:927-928`). The log shows winding 1 at step 90, then "Vortex (Kuramoto) frozen" for nucleation (`CL/out/d9_kuramoto_circ_L8.log:28, 38`). The publication says "the Kuramoto dynamics maintain the vortex winding through the natural frequency gradient" (`d9_gauge_dressed_vortex/paper.tex:243-245`). Its own VERIFICATION.md says the code does Metropolis MC there, not Kuramoto (l.137-139).

The same paper writes the operating point as I₁(2K_BKT)/I₀(2K_BKT) ≈ 0.303 (`paper.tex:247-251`). That ratio is 0.5349; 0.3032 is I₁(K_BKT)/I₀(K_BKT) (`closed_form_numbers.out`). This is the same factor-of-2 convention slip as Finding B of the curvature correction.

What D9 does measure: after the scaffold is removed, a frame-sector "M_sky" persists under Wilson confinement. Random and identity initial frames give 3.11 and 3.12 at L=8. The charges are not integers, and 4 of 7 gates fail.

### 2.5 The coupled run with moving phases: no dead core, no effect on the bulk (MEASURED, saved JSON)

`CL/papers/publication/clr_bkt_soc/clr_vortex_kbulk_cert.py` co-evolves Kuramoto phases (noise 0.2) and the CLR at L=16, r=6, with the vortex core pinned by hand every substep (l.187-188, 230-231). `clr_vortex_kbulk_cert_results.json`:
- Final k_bulk is 2.161 and k_core 1.526. The radial profile is flat (median 2.03 in the innermost bin).
- The control with no vortex gives k_bulk 2.172.
- The vortex count goes from 1 to 3.

`vortex_necessity_control_results.json` and `diag2_stdout.txt`: the vortex gives a one-sided wall below 2/π but no two-sided pin. The audited abstract (`paper.tex:34-60`) records the strong claim as refuted.

One inconsistency remains open. The Foundation copy of COHERENCE_FIRST_FOUNDATION (`F/docs/COHERENCE_FIRST_FOUNDATION.md:150-160`, 2026-05-31) calls this flat run the "thermal red herring". It cites a 24-run L=8 grid at 1.597 ± 0.009 in the "PLM-frozen + vortex" regime. EXP-LT-218 later showed that number follows from the chosen r and the static geometry (§1 row 13).

### 2.6 Living Mind L1 (apr32): vortices do form in living dynamics

Commit `9a5ecaad1` reports vortex/antivortex pairs balanced in bare phase dynamics, with K on vortex loops 15% lower. This is the one record of vortices forming without being placed. It is one run and one checkpoint. It also has a confound: bonds on a vortex loop carry larger |Δθ| by geometry, and the per-bond CLR lowers K at larger |Δθ| whether or not a vortex is present. The script's reading ("ratio < 1 means real BKT vortex topology") does not control for this. Nothing here shows the rule holding a vortex in place.

**Summary of (a).** I found no run in which the CLR, with or without the Shannon/Fiedler term, is what holds a vortex in place. Measured facts that hold:
- (i) A frozen vortex texture loses its core couplings under the bulk CLR. This follows exactly from the survival line, since core bonds of a plaquette-centred vortex have cos Δθ ≈ 0 ≤ 4/r.
- (ii) With moving phases, the CLR around a pinned vortex leaves a flat coupling profile.
- (iii) Vortices nucleate and annihilate in the living L1 lattice.
- (iv) A gauge-confined frame texture survives after a driven vortex scaffold is removed (D9).

---

## 3. (b) What was claimed about electrons

| Claim | Where | Status |
|---|---|---|
| The electron is a phase vortex (2D point) or a vortex line (3D); charge = winding | LT-72 (`vortex_topology_dynamical_charge.md`, abstract); `COHERENCE_FIRST_FOUNDATION.md:278-286`; LT-179 §1.1 | Winding quantization and twisted-state energy: **DERIVED** (standard XY). Identification with the electron: **ASSERTED** (LT-72 itself labels the WvdM bridge HYPOTHESIS) |
| Dirac structure and g = 2 from vortices | LT-76 | **DERIVED negative**: no Dirac cone at a vortex core. g = 2 comes from the honeycomb grading instead (LT-80, labelled HYPOTHESIS) |
| g > 2 (paramagnetic) because the CLR kills vortex-core bonds ("BKT window") | LT-103/LT-105 (`vortex_clr_equilibrium_theorem.md:12, 59-79, 151`) | **WRONG.** (1) Journal no-go `CL/journal/theory/2026-03-11-vD-no-go-theorem.md:38-51`: with normalized weights, anisotropy gives v_D² ≥ 1/3, so g ≤ 2; kernel-checked as `vD_sq_ge_third`, `contraction_nonpos` (`F/Foundation/Rung2_Matter_3D/DiracVelocity.lean:74-89`). LT-105's v_D² < 1/3 comes from unnormalized hoppings. (2) The dead bonds are seams (§2.1). (3) The same journal (l.68-80) retracts a real-space "paramagnetic 0.286" as a zero-mode artifact. LT-105's doc was never updated |
| g−2 from the living K cloud | LT-179/180 | **MEASURED, wrong sign**: δg = −0.087 at L=16, extrapolated −0.108. LT-175 (cited in the LT-177 journal) also gives the wrong sign; the vertex RG flow is "anti-Schwinger" (no-go journal l.139-154) |
| g = 2.002319371 | `CL/journal/theory/2026-03-12-electron-mass-from-lattice.md:24-29` | α inserted into the QED series: imported, not derived |
| Electron mass: lattice spacing h = (√3/2) ƛ_C | same journal, l.9-18 | **DERIVED given m_e as input** (sets the scale; contains no prediction) |
| α = 1/137.036 from vortex marginality on the vacuum lattice | α paper; `skeleton.md`; `UNIFIED_COHERENCE_PARADIGM.md:401` "[PROVED] 1.5 ppb" | Known-flawed. I recomputed R₀(2/π)⁻⁴ = 118.323, and the full formula gives 137.03205 (−28.8 ppm); with exponent 0.6 it gives −1605 ppm (`closed_form_numbers.out`). Audits already found: 2/π imported (`F/docs/ALPHA_2PI_ROLE_AUDIT_2026-07-05.md` §2, [H-STIFF] unproven, fails on a frozen-J lattice); "zero free parameters" false (`COHERENCE_FIRST_FOUNDATION.md:369-371`); the ppb figure uses a misreported uncertainty (foundations review 2026-09-22 memory note); the 1/√e near-identity is stated in the code convention (canon curvature correction, 2026-11-10). `UNIFIED_COHERENCE_PARADIGM.md:401` still says PROVED |
| Electron as "midwife" of the proton (skyrmion) | `spontaneous_skyrmion_genesis.md:202-226` | **ASSERTED** analogy. The simulation uses a driven, frozen vortex (§2.4) |
| Hydrogen = vortex + skyrmion, 13.6 eV, Pauli = opposite winding, shells | LT-221 (`theorem_registry.yaml:4454-4479`) | **ASSERTED** (labelled HYPOTHESIS; 13.6 eV is "theoretical corollary" α²m_e/2, i.e. α and m_e imported) |

---

## 4. (c) What in Lean bears on it

Atlas: `F/docs/LEAN_ATLAS_2026-11-07.md`. Files under `F/Foundation/`.

| Lean | What it proves | Bearing | Status |
|---|---|---|---|
| `CLRBondCollapse.lean`, **not in this library**: untracked file at `/Users/parzival/workspace/foundation-lean-check/Foundation/Rung0_Substrate/CLRBondCollapse.lean` (detached HEAD fddd5887c, `git status` "??") | `R0_lt_half` (R₀(K) < K/2, l.63); `clr_bond_survives_iff` (l.138): a positive bulk-CLR equilibrium exists iff c > 4/r | Exactly LT-105 Result 3.1 / LT-174 §1.1. Shows a frozen vortex's core plaquette (cos ≈ 0) always loses its coupling | **PROVED** per DESIGN 11.x (`DESIGN.md:2788-2797`, "kernel-checked"); I did not build it; no `sorry` by grep. The atlas says it is absent (l.1132). The lab page `F/experiments/lm_core/nursery_gate_v0/lab/web/learn/07-clr.md:25` cites it at `Foundation/Rung0_Substrate/CLRBondCollapse.lean`, which does not exist in integrate2 |
| `Rung0_Substrate/Fiedler.lean:22-31` `fiedler_sum_zero` | Σᵢ(gᵢ − ⟨g⟩) = 0 | LT-174's budget neutrality: the Fiedler channel cannot move ⟨K⟩ | **PROVED** (trivial identity) |
| `FiedlerEdgeIntegrity.lean:261` `simpleFiedlerEdgeEigenbranch_derivative`; `:481` `equalWeightK3_not_simple_at_three` / atlas `equalWeightK3_repeatedFiedler_edgeGap_not_unique` | ∂λ₂/∂K_ij = (v₂ᵢ − v₂ⱼ)² for a simple Fiedler pair with a differentiable branch; non-unique when repeated | LT-174 runs where λ₂ = 0 is repeated (disconnected graph), the case where the formula is not defined | **PROVED** (with hypotheses) |
| `JointCoherenceAscentExtensions.lean:484, 512` `fiedler_partial_eq_gap`, `fiedler_coherence_ascent` | Structural ascent under Fiedler eigenbranch premises | Same premises as above | **PROVED** (conditional) |
| `VortexMarginality.lean:69-73` `vortex_marginality`; `vortex_azimuthal_gradient`, `vortex_energy_minimizing` (per `F/docs/VORTEX_ENERGY_FROM_PRIMITIVES_2026-07-07.md`) | Sign of (πK−2)log(R/a), unique zero at 2/π; 1/r profile as energy minimiser in the unit-winding class | Vortex statics on a fixed K. The header (l.16-21) says the identification K = CLR coupling ([H-STIFF]) is a HYPOTHESIS that fails on a frozen-J lattice | **PROVED** (2/π imported) |
| `NelsonKosterlitz.lean`, `BandEdge.lean`, `Rung1_EM_2D/Critical.lean` | NK jump statements; K_BKT := 2/π, the registry's one `assumed` node | 2/π enters as an import everywhere | **PROVED** (conditional) / imported |
| `Rung2_Matter_3D/DiracVelocity.lean:74-89` | v_D² = Σw²/12 ≥ 1/3 when Σw = 4; 1 − 3v_D² = 0 iff uniform | Closes the mean-field g > 2 route claimed in LT-103/105 | **PROVED** (the diamond identity v_D² = Σw²/12 is a carried input) |
| `Rung2_Matter_3D/Dirac.lean` | Pauli/chiral anticommutators | Algebra only | **PROVED** (no physics content) |
| `ChiralRing.lean` | One-way ring carries winding q round at g sin(2πq/n); reciprocal ring holds still; stable iff g cos ψ ≥ 0 (4\|q\| < n) | Windings on a ring under a fixed gain | **PROVED** |
| `SelfWritingRing.lean:344` `self_written_stable_of_small_winding` (+ `capital_ascent`, `bondForm_neg_iff`) | One-way ring with Hebbian write K̇ = η(cos u − K/r): dC/dt is a sum of squares; a winding-q flowing state is a strict second-order capital maximum iff cos 2ψ > 0, which holds when 8\|q\| < n | **The nearest thing to "a winding held by self-written couplings."** But it is a 1D ring, the Hebbian rule (not the R₀ CLR, no 4/r threshold), and no trajectory-level stability theorem (its header says so) | **PROVED** (toy, as its header states) |
| `CycleWinding.lean` (frozen, quarantined) | Winding residual closure for a C9 scout | Topological memory idea (`DESIGN.md:6957-6960`) | **PROVED**, quarantined |
| `StationaryCirculation.lean`, `SpineCirculation.lean` | Circulation in Markov chains / Langevin drift keeping the Gibbs law | Probability currents, not phase vortices | Not about vortices |

**Not in Lean:** coupled vortex + plastic-coupling dynamics in 2D or 3D; core death in a vortex texture; Shannon-CLR protection; skyrmion genesis; any electron identification.

---

## 5. What the audits had already concluded (checked before judging)

- **2026-05-30 corpus audit / 2026-06-20 Foundation audit** (`COHERENCE_FIRST_FOUNDATION.md` §3, §8; `clr_bkt_soc/paper.tex:34-60`):
  - LT-214 refuted in its strong form.
  - The Fiedler channel cannot move the mean.
  - 2/π is imported.
  - The `clr_bkt_soc` abstract is contradicted by its own data.
  - The graph is hand-fed in 100% of experiments.
- **2026-07-05 α role audit** (`F/docs/ALPHA_2PI_ROLE_AUDIT_2026-07-05.md`): 2/π is used in its marginality role; the identification [H-STIFF] is unstated and open.
- **2026-09-03 EXP-LT-218** (intake branch READOUT): Fiedler fallback 99.99%; 16/π² follows from geometry plus r; r was selected by the target.
- **2026-09-22 foundations review** (memory): α ppb misreport; exponent 0.6 gives −1605 ppm.
- **2026-11-10 curvature correction** (memory): Fisher curvature negative; 1/√e ratio stated in the code convention.

**None of these audits examined the phase-field construction of LT-105/LT-174**, so the seam finding is new as far as I can tell (grep for "minimum image / seam / branch cut" in `CL/audits`, `research_registry`, `journal` and the lattice-theory papers found no such concern).

Stale or contradictory documents:
- `CL/papers/current/lattice_theory/COHERENCE_FIRST_FOUNDATION.md:191` still says Theorem L "PROVEN". The Foundation copy (`F/docs/COHERENCE_FIRST_FOUNDATION.md:204-208`) corrected this on 2026-09-28 (capital form NOT PROVEN).
- LT-105 still claims a paramagnetic BKT window with no link to the 2026-03-11 no-go.
- `UNIFIED_COHERENCE_PARADIGM.md:400-404` still labels α "[PROVED] (1.5 ppb)".
- LT-220's cited artifacts are missing.

---

## 6. Ranked leads: cheap re-tests and the cleanest surviving result

**Cleanest surviving results**
1. **PROVED (exact, small, true):** the bulk CLR keeps a bond iff its mean alignment c > 4/r (`clr_bond_survives_iff`). Corollary: around any frozen vortex the core plaquette's bonds (cos Δθ ≈ 0) always die, for every r. A smooth vortex loses only a handful of bonds and the graph stays connected, so on a correctly written field there is nothing for a Fiedler term to rescue. Action: commit the file into the library; it is untracked in `foundation-lean-check`.
2. **PROVED (toy):** `SelfWritingRing`: a winding on a one-way ring is a second-order maximum of capital under its own Hebbian write when 8|q| < n. This is the only formal statement in the program of "a topological charge kept by couplings it writes".
3. **PROVED (negative):** `vD_sq_ge_third`. The mean-field coupling cloud cannot make g > 2.
4. **MEASURED:** in the one coupled run with moving phases, the CLR around a pinned vortex gives a flat profile and leaves the bulk unchanged (`clr_vortex_kbulk_cert_results.json`).

**Leads, cheapest first**
1. **Closed form, minutes, no simulation:** redo the LT-105 census and the LT-174 starting graph on a seam-free periodic vortex field (an image sum plus the linear correction, or the Green's-function phase; cores at plaquette centres). Prediction (mine, not yet checked): O(4) dead bonds per core, λ₂ > 0 without any Fiedler term, the "31% irreducible" fraction near 0, and no paramagnetic window. My image-sum version already stays connected (`seamfree_pair.out`).
2. **Lean, small:** compose `clr_bond_survives_iff` with the ChiralRing twisted state. Under the R₀ CLR a ring of n units keeps winding q only if cos(2πq/n) > 4/r, which needs n ≥ 7 per unit winding at r* = 6.92 and n ≥ 22 at r = 4.18 (`closed_form_numbers.out`). Then compare with the Hebbian ring's 8|q| < n. This is the honest form of "a vortex held by the CLR" that can actually be proved.
3. **Static, minutes:** check the D9 phase builder (`d9_vortex_mc_gauge.py:604-609`, raw atan2 on periodic positions) and the 184b acoustic ring for the same seams. D9 reports 933 dead bonds at L=8 during nucleation (`d9_kuramoto_circ_L8.log:40`). I did not check this.
4. **The real test of the owner's picture (needs a run, so the owner's approval):** a seam-free vortex pair with unpinned phases under Kuramoto + CLR (with and without the Fiedler term) against a fixed-K control at matched mean K. Measure pair lifetime and drift. Small (L = 32, minutes), but it is dynamics.
5. **Paper hygiene:** fix the D9 operating-point convention (`paper.tex:247-251`); add the no-go and seam caveats to LT-105 and LT-174; update the parent copy of COHERENCE_FIRST_FOUNDATION.

**Vacuum idea.** The "dynamic oscillating vacuum from which matter, life and mind arise" is stated as a framework (§1 rows 14-15). Its own ledger (`COHERENCE_FIRST_FOUNDATION.md:336-359`) says the keystone (structure crystallizes from the ascent) is OPEN, no constant is yet a dynamical output, and the graph is hand-fed. The nearest simulation (LT-220 "genesis") has no artifacts in the corpus.

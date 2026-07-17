# Fluid-dynamics parent-mine inventory — 2026-07-17

Status: read-only provenance inventory for packet `PHY-FLUID-MIGRATION`.

This is an inventory, not an endorsement. It freezes the heap before the useful
metal is carried upstairs. No parent file was edited or copied while producing
it.

## Repository freeze

- Parent mine: `/Users/parzival/workspace/oneirocom/project89/wayfaring/06_intelligence/coherence_lattice`
- Parent Git root: `/Users/parzival/workspace/oneirocom/project89/wayfaring`
- Origin: `git@github.com:Viridientia/wayfaring.git`
- Inspected parent commit: `b41a079ba6849da2eb0bce1cb7d9d52c0fb0ccd7`
- Foundation packet: `PHY-FLUID-MIGRATION`
- Foundation packet-bootstrap candidate: `5a21dc6`
- Parent state at inspection: 80 worktree entries globally, 79 below the mine.
  The six dedicated fluid families below and every tracked primary source in
  the tables were individually clean. Unrelated dirt is not silently treated
  as source evidence.

All paths below are mine-relative. Prefix them with
`06_intelligence/coherence_lattice/` when addressing the parent Git root.

## Completeness protocol

Three nets were used, because one keyword net catches both fish and old boots.

1. Every tracked file under each dedicated fluid family was captured by its
   recursive Git tree object. A tree ID plus the pinned parent commit fixes all
   descendant names and blobs exactly.
2. A tracked path-name sweep used
   `(navier|stokes|euler|vortic|turbul|fluid|cfd|beltrami|helic|enstroph|lohe|kuramoto|renormal)`.
   It produced 245 sorted candidate paths. The normalized list has SHA-256
   `a5d6c8abcc2259a1e82161af306330cb16ddd0f5e1afe0f7b3a0abf97df12f59`.
3. A tracked content sweep used
   `(Navier.?Stokes|vorticity|enstrophy|Beltrami|helical|turbulence|fluid dynamics|Euler equation|Lohe|Kuramoto|renormalization)`.
   It produced 1,404 sorted candidates. The normalized list has SHA-256
   `5d8a41081403013f79586df93ac3cc3f94851776767188c5acdec8842baf1781`.
   This is a discovery universe, not 1,404 fluid claims: bibliography entries,
   generated text corpora, generic Kuramoto applications, and incidental words
   are deliberately not promoted.

The two candidate manifests are reproducible at the pinned commit with
`git ls-tree -r --name-only` and `git grep -Il -E`; no mutable parent list is
being imported as a substitute for Git provenance.

## Complete dedicated families

| Mine-relative family | Tracked files | Git tree object | Scoped dirt |
|---|---:|---|---:|
| `experiments/physics/navier_stokes` | 121 | `c69abbe9ec127e8908bbfdfee3984cf40f59a4de` | 0 |
| `papers/current/physics` | 13 | `25ff40527dd614d115662bb29663f49e79cc0aae` | 0 |
| `papers/publication/ns_stretching_depletion` | 30 | `16672915ff707fc04056cb7a9c225207ea97177b` | 0 |
| `coherence_lattice/cfd` | 8 | `f3432ab179f785f4a231714f1bb5834d971a7e78` | 0 |
| `examples/fluid_sim` | 16 | `466294c3b5ad7f901fe17e4319d5fbfa6709dc00` | 0 |
| `benchmarks/industrial_cfd` | 32 | `264537bab9106d5a34324fe946541753b05acff7` | 0 |

These six rows are the compact, exact manifest for all 220 files in the
dedicated families. For example,
`git ls-tree -r b41a079:06_intelligence/coherence_lattice/experiments/physics/navier_stokes`
expands the first row without consulting the dirty worktree.

## Classical Navier–Stokes program and audit spine

| Path | Git blob | Use in this audit |
|---|---|---|
| `audits/2026-05-11-cfd-status-audit.md` | `57a505296642781109fc805964b1f910a8b6484c` | Latest tracked reconciliation: spectral NS evidence is substantial; CLR CFD is not validated; regularity remains open. |
| `papers/current/physics/navier_stokes.md` | `c5102deb072da8610b4fa0453c7bdd93bcc66f12` | Earlier analytical/numerical NS program. |
| `papers/current/physics/navier_stokes_topological.md` | `c7109458ab62e859941186a2c7a35f687a97b1e2` | Vorticity-direction, forced harmonic-map/Lohe, defect, and numerical claims; contains later caveats and one energy-identity error. |
| `papers/current/physics/ns_global_helical_packet_program.md` | `51e7a96c54418199e262a37d57167b473358153e` | Current classical global program and source for the finite packet algebra rung. |
| `papers/publication/ns_stretching_depletion/paper.md` | `012a7fd5a4826356400bebac0d5427661be13732` | Near-Beltrami mechanism paper; mixes proved identities with empirical scaling. |
| `papers/publication/ns_stretching_depletion/proof_chain.md` | `45d522ea536521f6d5cf509bdd61f1fb80489812` | Honest gap ledger: the solution-uniform decrease of `C_eff` is not proved. |
| `papers/publication/ns_stretching_depletion/proof_summary_for_review.md` | `54375b9e3bed98e805bd1a7e476b105e577d3c2b` | Stronger regularity draft; its shell maximization and all-time closure require rejection/rework. |
| `experiments/physics/navier_stokes/JOURNAL.md` | `8092762771505b50e67ab3b094625aa81e8f2326` | Chronology, including Entry 48's obsolete “UNCONDITIONAL” claim and Entries 49–51's later protocol/global-packet corrections. |
| `journal/theory/2026-03-21-ns-enstrophy-budget-regularity.md` | `441a0fc48c3cf7dad36d31b369987360ee4f427f` | Historical claim that `S/(nu P)<1`; later Re=5000 behavior and other ICs contradict universality. |
| `journal/theory/2026-03-24-cfd-high-re-barrier-and-path.md` | `789deaeb7478a73bcfaac7669a66d43d60bab47e` | High-Re barrier and proposed path. |
| `journal/theory/2026-03-24-clr-cfd-validation-results.md` | `955ff724a7af67f9d2fb3394c22825b363e29a35` | Historical CLR validation story, superseded by corrected readout/audit. |

## Executable classical evidence and negative controls

| Path | Git blob | Evidence class / scar |
|---|---|---|
| `experiments/physics/navier_stokes/ns_global_helical_packet_blocks.py` | `d3aa30e6e6ea35995e46a3a5633b7b50f3a3f1ab` | Diagnostic code, not a certificate. Drops packets below an energy floor and has no assertion gate for completeness or symmetry. |
| `experiments/physics/navier_stokes/ns_global_helical_packet_blocks_results.json` | `c8b9b1dd36f31d1ece9a07b6f4222b7a3e86c1ba` | Historical observation. Its config says `ic=all`, but it stores four cases; the committed script's `all` expands to five including `tubes`. Maximum relative reconstruction error is `0.573` on a near-zero absolute discrepancy. |
| `experiments/physics/navier_stokes/ns_global_helical_packet_sweep.py` | `93077affcc3ba7d56782b768e7b22810e77ec2d3` | Explicit moderate-resolution reconnaissance. |
| `experiments/physics/navier_stokes/ns_global_helical_packet_sweep_results.json` | `8c909f40b84833b98a8e48fd87911945a5e78114` | Five ICs, Re 100–1000, fixed `N=32`, `T=0.15`; `S/(nu P)` log-slopes are about 0.913–1.010, so this sweep does not show Re-depletion. |
| `experiments/physics/navier_stokes/ns_bkt_fourier_crossover_results.json` | `a4238e8d4e495c747d70e1c367c0050c7dfe5a10` | Negative control: BKT fits push `Re_c` to the `-1000` bound with negative R² while power laws fit better. |
| `experiments/physics/navier_stokes/ns_c0_universality_results.json` | `376116c6f0c45bb2f58677b1e86a14d55f262500` | Mixed-object file: only the ABC series is `C0`; TG/KP/random arrays are `S/(nu P)` and rise with Re. |
| `experiments/physics/navier_stokes/ns_shell_rg_stretching_results.json` | `92143f36b1fa2a5384fe24807ade40f3550b1987` | Shell-RG observation; the measured beta sign does not support the proposed destructive-renormalization story. |
| `journal/theory/2026-03-18-ns-bkt-fourier-hypothesis.md` | `e35d711baf641862f0a840581624a5c010283071` | Preregistered/argued BKT analogy later falsified by the crossover artifact. |

The BKT script also hard-codes `R0=0.645` as
`I1(2/pi)/I0(2/pi)`. Direct evaluation gives approximately
`0.3032024617`; therefore the walk-counting constants are not a clean test of
the stated formula.

## Lattice, Lohe, Euler, and CLR bridge sources

| Path | Git blob | Audit classification |
|---|---|---|
| `papers/current/lattice_theory/ns_bridge_theorem.md` | `1ff55629917f2878bc1b5788843514239a3829c1` | Forced harmonic-map/Lohe bridge; local calculation is useful, full bridge claims are conditional. |
| `papers/current/lattice_theory/continuum_limit_theorem.md` | `00ed68c1e03e57ee526b14a186e9a762601ebac9` | Taylor consistency is plausible; the claimed uniform Sobolev convergence omits control of projection derivatives/lower-order terms. |
| `papers/current/lattice_theory/extended_continuum_limit_theorem.md` | `0a0b1d8b8917e71c74485a69973b5d1f406e15e2` | Extended continuum program, not an established NS regularity bridge. |
| `papers/current/lattice_theory/hydrodynamic_bridge_theorem.md` | `a54be69a3aa7b1139f5a5096d91878e70aaaade1` | Continuity/coarse-graining route; Euler/NS closure remains conditional. |
| `papers/current/lattice_theory/fluid_gauge_transport_theorem.md` | `60dc8f8ba52c79999783ccde6d398bb008c2257f` | Gauge transport construction (registry LT-203), derived/unverified. |
| `papers/current/lattice_theory/velocity_reconstruction_theorem.md` | `36635f2920f91831d83edf0e7f0dd974198e3526` | Curvature-to-vorticity/Biot–Savart readout (LT-204), conditional outside classical identities. |
| `papers/current/lattice_theory/beltrami_coherence_equivalence_theorem.md` | `38c6e39bafe4d9b167d67133e74b245ce6a9f8ef` | Claimed equivalence (LT-206), not established and contradicted by corrected experiments. |
| `papers/current/lattice_theory/clr_reynolds_stress_closure_theorem.md` | `98ee272a438ec2e15b88408375417c899386c88c` | Industrial CLR closure proposal; explicitly outside this packet. |
| `papers/current/lattice_theory/fluid_dressed_coherence_capital.md` | `d4d0cb2ca1751c66c57034df94b875a3924a7353` | Fluid/coherence analogy and optimization proposal. |
| `papers/current/lattice_engine/clr_cfd_solver_spec.md` | `58d0f3522b5df59bf28b080460645bd4d63ed008` | Solver specification, not validation. |
| `experiments/lattice_theory/scripts/beltrami_coherence_validation_corrected.py` | `c2b604654e9501fc230f57366ef8e53b281120ab` | Corrected validator code; exact ABC passes its readout, generated lattice states do not. |
| `research_registry/theorem_registry.yaml` | `2f787f3fd66cb66110ec7a5855b31a496b46a498` | Historical registry. Its `PROVED` labels for LT-17 and LT-203–206 conflict with source caveats/results; LT-203 is duplicated. |

There is no separate tracked Euler-equation development. Euler appears mainly
as a conditional hydrodynamic limit or analogy. Paths containing
`euler_maruyama` concern a stochastic numerical integrator and are a path-name
false positive, not incompressible Euler evidence.

## Coherence/living-mind bridge sources

Tracked bridge artifacts include:

| Path | Git blob | Boundary |
|---|---|---|
| `papers/current/manifold/vector_kuramoto.md` | `dd3afd6c7fd9df5030de5fb3e4a742539e5233ef` | Vector-Kuramoto mathematical/program context. |
| `papers/current/UNIFIED_COHERENCE_PARADIGM.md` | `f96f9c8bceeab8655a3ab3f5fa7dc84482b39c0d` | Broad synthesis; not fluid evidence. |
| `journal/theory/2026-02-19-topological-mind-design.md` | `32749aa04d5f2aa0bbb377835d097d36c8a7ae86` | Topological-mind design analogy. |
| `experiments/resonance_model/128_topological_mind.py` | `c1b5f3cce10fbc860f66d42bcc368e55943c0326` | Exploratory mind experiment. |
| `experiments/resonance_model/129_vortex_mind.py` | `ea5dd845009aa21430f20da3735f3712a850c3a3` | Exploratory vortex-mind experiment. |
| `papers/publication/general_theory_intelligence_consciousness/GENERAL_THEORY.md` | `8180c0ae35b8565dfbc84dafa11f943139ecd02f` | Speculative synthesis, not promoted by any fluid result. |

Generic Kuramoto feature extractors, demos, runtime benches, vision/audio/text
experiments, and one-loop/velocity/mass renormalization artifacts were located
by the path/content nets. They are retained in the candidate-manifest hashes
but excluded from the classical NS migration because sharing the word
“coherence,” “Kuramoto,” or “renormalization” is not a fluid provenance edge.

## Worktree-only observations — not importable from parent HEAD

| Path | State | SHA-256 | Bytes | Snapshot verdict |
|---|---|---|---:|---|
| `experiments/lattice_theory/scripts/out/beltrami_coherence_validation_corrected.json` | ignored | `84629a11150df8d0057d16dd97f373f9476f47ad57902f3f4b457ab790d8c575` | 111149 | Supports the May audit's negative CLR gate; needs an explicit immutable snapshot before any import. |
| `coherence-lattice-compression/docs/analysis/LOHE_RECEIVABILITY_PREREG_2026-07-17.md` | untracked | `69f585749d0614a2337e966e3ba064316a5ccf6e1fdf2ced5276b5cd21fd2539` | 5401 | Active-Lohe computation prereg; outside the classical packet. |
| `coherence-lattice-compression/scripts/analysis/lohe_receivability.py` | untracked | `b8b809c5057f3478345e85a25462d49cf2107890d7438921588407425b0f95ec` | 11440 | Quenched-`K` experimental implementation. |
| `coherence-lattice-compression/docs/analysis/lohe_receivability_results.json` | untracked | `5f3a9474360bc23ce0a37ef0d3f77148788350723a9de0a93272d0917c73bfdb` | 368215 | Mutable readout: 359 records; T1 structure PASS, T2 capability NULL, both T3 correctness primaries REDUNDANT. |
| `coherence-lattice-compression/docs/analysis/lohe_run.log` | untracked | `2a9b954bfae065ebeac0846f2195a642deeb1fc96e2f63d9712a1aa56e1eca6c` | 1364 | Run log only. |

These bytes were observed, not blessed. They can change without changing
`b41a079`; this inventory therefore never cites them as committed evidence.

## Chronology and contradiction map

1. Early topological/Lohe work derived a useful vorticity-direction equation,
   then extended it into defect-budget and regularity stories whose load-bearing
   estimates remained open.
2. Journal Entry 48 declared the CLR-mediated chain “UNCONDITIONAL.” Its own
   caveat “up to lattice convergence,” the unclosed continuum argument, later
   corrected experiments, the proof-chain gap, and the May audit jointly defeat
   that promotion.
3. Near-Beltrami simulations found interesting finite-window ABC behavior.
   The result cannot be generalized to all ICs, all times, or global regularity.
4. BKT and destructive shell-renormalization explanations were tested and did
   not survive their own negative controls.
5. Journal Entries 49–51 and the global packet note moved the classical target
   from one Beltrami carrier to finite helical packet blocks. The first sweep is
   a calibration/reconnaissance result, not evidence of Re-depletion.
6. The May audit separates the spectral NS program from the independent CLR
   industrial-fluid program. This packet follows that separation and starts no
   CLR closure packet.

## Migration boundary

The smallest common rigorous floor is the finite algebra behind §3 of
`ns_global_helical_packet_program.md`: for a finite packet family and a frozen
symmetric bilinear form, block symmetry and double-sum reconstruction follow
exactly. The physical strain/velocity snapshot is held fixed while the two
vorticity slots are expanded; the full map through `u(omega)` is cubic.

No numerical file is needed as a proof premise. No claim about helical-projector
completeness, infinite sums, PDE solutions, depletion, existence, uniqueness,
or regularity rides on this rung.

The existing domain expert remains read-only. Foundation permits only a fixed
role enumeration and packet-wide—not per-role—write scope, so a safely confined
`domain_architect` role cannot be represented. A durable expert handoff is still
required before selecting any theorem beyond this finite common floor.

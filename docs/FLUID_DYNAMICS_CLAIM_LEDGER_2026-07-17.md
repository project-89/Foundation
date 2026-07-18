# Fluid-dynamics claim ledger — 2026-07-17

Packet: `PHY-FLUID-MIGRATION`
Parent commit: `b41a079ba6849da2eb0bce1cb7d9d52c0fb0ccd7`

This ledger separates mathematics from measurements and measurements from
mythic bridges. “Established” always means under the assumptions named here;
it never means that a smooth three-dimensional Navier–Stokes solution has been
proved to exist globally.

## Evidence labels

- **Established mathematics:** standard or directly checkable identities under
  explicit regularity/domain assumptions.
- **Derived, unverified:** a written derivation with a missing estimate,
  convergence theorem, scope bridge, or independent check.
- **Numerical observation:** finite code/data output; never a proof premise.
- **Analogy:** a structural resemblance that may generate a test.
- **Speculative bridge:** a proposed connection to coherence/living-mind
  mechanisms without an earned implication.
- **Refuted/negative:** a claimed mechanism that failed a mathematical audit or
  its own numerical control.

## Established mathematics under explicit assumptions

| ID | Claim | Assumptions and exact boundary | Provenance |
|---|---|---|---|
| M1 | The smooth incompressible NS vorticity equation and its enstrophy balance have the usual stretching and viscous terms. | Smooth divergence-free solution on the interval; periodic/decaying boundary conditions sufficient for integration by parts. This is conditional arithmetic, not global existence. | Classical spine summarized in `navier_stokes.md` and the packet program. |
| M2 | Exact ABC fields are curl eigenfields; periodic Biot–Savart reconstructs divergence-free velocity from mean-zero vorticity. | Exact field/readout hypotheses. This says nothing about a generated CLR state. | May audit and corrected validator. |
| M3 | Where `a=|omega|>0`, `n=omega/a` satisfies the forced direction equation `D_t n = P_n(Sn) + nu[Delta n + |grad n|^2 n + 2 grad(log a)·grad n]`. | Smooth solution and nonzero vorticity on the chart. Zeros of vorticity are excluded. Advection, strain, and amplitude-gradient terms are forcing; they are not pure Lohe diffusion. | `navier_stokes_topological.md`, `ns_bridge_theorem.md`. |
| M4 | `|grad omega|^2 = |grad a|^2 + a^2|grad n|^2`, hence the weighted direction-gradient term is bounded by palinstrophy. | Same smooth/nonzero chart; follows from `|n|=1` and `n·partial_i n=0`. No regularity consequence by itself. | Proposition 2.3 line of `navier_stokes_topological.md`. |
| M5 | A finite symmetric bilinear packet family has symmetric blocks, and the double block sum equals evaluation on the packet total. | Finite index type, real module, bilinear form; symmetry is a separate premise. Physical interpretation freezes total `u` and `S(u)` while expanding the two vorticity slots. | §3 of `ns_global_helical_packet_program.md`; Foundation target `PHY-FINITE-PACKET-BILINEAR-EXPANSION`. |
| M6 | If a smooth solution satisfies `S <= theta nu P + B E` with `theta<1`, the enstrophy differential inequality and finite-interval Gronwall bound follow. | The absorption inequality is assumed, not proved. Extending the conditional bound to a global solution requires the usual continuation argument and hypotheses. | Theorem 5.1 of the packet program. |

## Derived but unverified claims

| ID | Claim | Missing load-bearing piece / verdict |
|---|---|---|
| D1 | Nearest-neighbor Lohe coupling with `kappa=nu/h^2` converges to the harmonic-map tension field. | The local Taylor consistency is credible. The tracked Sobolev convergence proof does not uniformly control derivatives of the nonlinear projection and invokes an unshown sharper estimate. Full convergence remains unverified. |
| D2 | The helical Fourier packet decomposition gives a complete infinite expansion whose stretching sum can be rearranged freely. | Standard harmonic-analysis ingredients may support a correct theorem, but they are not carried by the finite Lean rung. Completeness, convergence, and sum/integral interchange must be stated and proved separately. |
| D3 | The near-Beltrami identity `S=S_ww` follows exactly from the written orthogonality argument. | The claim may be repairable using the special relation `w=omega-lambda u`, but the source's generic “orthogonality + integration by parts” justification is insufficient. Re-derive before formalizing. |
| D4 | A shell growth rate `C/p - nu p^2` has an interior maximizing wavenumber and produces an `Re^(-1/3)` all-time bound. | False as written: the function is strictly decreasing for positive `p`. The finite-time-to-all-time step is also unclosed. Do not migrate. |
| D5 | Defect quantization controls NS stretching and regularity. | Classical harmonic-map degree facts do not automatically give a weighted 3D NS defect budget. The numerical floor contaminated the reported `4pi/N` law, degree classification is fragile, and about 90% of stretching lies farther than `8 dx` from detected cores. |
| D6 | Pure harmonic-map heat flow has energy derivative `-integral|tau|^2 + integral|grad n|^4`. | Incorrect double counting. With `n_t=tau`, the constrained identity is `-integral|tau|^2`; the quartic term appears only when rewriting against `Delta n`. Downstream defect-growth prose must be re-audited. |
| D7 | Mobile/gauge lattice coarse-graining closes to Euler or NS. | Continuity-level bookkeeping is the safe part. Stress closure and the hydrodynamic limit remain conditional; convergence assuming a smooth NS comparator cannot prove that comparator exists globally. |
| D8 | Gauge curvature, velocity reconstruction, and CLR dynamics reproduce NS transport (LT-203–205). | A specification/derived construction. Advection and stretching are imposed using reconstructed velocity, and corrected end-to-end CFD gates have not passed. |
| D9 | Maximizing dressed coherence minimizes palinstrophy and forces one Beltrami eigenstate (LT-206). | Not established. Fixed-enstrophy palinstrophy minimization permits mixtures on the lowest shell, and the gauge-energy-to-curvature step is unsupported. Corrected experiments are negative. |
| D10 | The proposed CLR Reynolds-stress closure is an industrial-fluid theorem. | Separate program, presently unvalidated and explicitly out of scope for this packet. |

## Numerical observations

| ID | Observation | Honest interpretation / falsifier |
|---|---|---|
| N1 | ABC `C0` decreases over the archived finite Re range, with a reported Re=7500 mean near 0.0294. | Interesting finite-window evidence. Resolution, physical horizon, and `k_max/k_eta` vary; it is not an asymptotic theorem or a uniform-in-time bound. |
| N2 | `ns_c0_universality_results.json` reports high-fit exponents for ABC, TG, KP, and random. | Same-name trap: TG/KP/random observables are `S/(nu P)`, not `C0`, and they increase with Re. The file does not establish universal `C0` depletion. |
| N3 | The five-IC packet sweep reconstructs blocks at small stored residual and identifies repeatable dangerous families. | Diagnostic reconnaissance only. With fixed `N=32`, `T=0.15`, its `S/(nu P)` slopes are 0.9126–1.0103—calibration-like growth, not Re-depletion. |
| N4 | The earlier packet-block result has mostly tiny reconstruction errors. | Not certificate-grade: `ic=all` stores four cases while code defines five, low-energy packets are dropped, no symmetry/completeness assertion exists, and pure relative error reaches 0.573 near zero. |
| N5 | Fourier-BKT fits drive `Re_c` to `-1000`; BKT R² is slightly negative while power-law R² is positive. | Refutes the proposed BKT critical form in this dataset. The hard-coded Bessel ratio is also wrong (`0.645` versus about `0.3032`). |
| N6 | Shell-RG measurements do not show the predicted negative beta. | Refutes the proposed destructive-renormalization mechanism as measured. A new mechanism needs a new preregistration. |
| N7 | Defect count and PAS remain anti-correlated after detrending in turbulent cases. | Correlation, not control of stretching. Far-field stretching and detector-floor/radius sensitivity are mandatory negative controls. |
| N8 | Corrected ABC readout passes, but generated lattice/skyrmion states have `delta_B` near one and coherence ascent barely changes it. | The readout floor works; the CLR/Beltrami equivalence gate fails. This is a negative result for the solver bridge, not for classical ABC mathematics. |
| N9 | Worktree-only active-Lohe readout has T1 real-vs-shuffled AUC about 0.99998, T2 capability NULL, and T3 correctness REDUNDANT at both primaries. | A promising structure-receivability observation, but not a fluid theorem, not committed at the inspected parent HEAD, uses quenched `K`, and has 359 rather than 360 records. |

## Analogies that may generate tests

| ID | Analogy | Status |
|---|---|---|
| A1 | Reynolds number as inverse coupling / coherence temperature. | Heuristic parameter analogy; no exact map has been earned. |
| A2 | Shell-block crossover as BKT vortex unbinding. | Tested in the current formulation and refuted (N5). |
| A3 | High-coupling bond death as spectral cancellation/renormalization. | Mechanistic metaphor; current shell-RG sign is adverse (N6). |
| A4 | Vorticity direction as a forced Lohe/harmonic-map field. | The differential structure in M3 is real, but pure Lohe supplies only the tension term; the other NS terms are forcing. |
| A5 | Beltrami alignment as “coherence capital.” | Useful only after defining a measured object and controls; equivalence claim D9 is not established. |

## Speculative bridges to coherence/living mind

| ID | Bridge | Status |
|---|---|---|
| S1 | Neural gauge curvature is vorticity and neural Beltrami states are optimal cognition. | Hypothesis/design. No fluid result promotes it. |
| S2 | Questions are vortices; thought is reconnection; transformer attention is exact Lohe dynamics. | Mythic/structural analogy, not a derived identity. |
| S3 | A driven Lohe substrate actively receives computation-relevant structure. | Now falsifiably testable and numerically interesting (N9), but it is a separate computation packet, not the classical NS migration. |
| S4 | Fluid/coherence regularity supplies a living-mind stability theorem. | Unsupported bridge. Requires independent definitions, observables, and adversarial controls. |

## Contradictions and precedence rules

1. `JOURNAL.md` Entry 48 says “UNCONDITIONAL”; the later proof chain, corrected
   experiments, continuum audit, and May status audit take precedence. No NS
   existence/regularity result is established.
2. `proof_summary_for_review.md` is stronger than `proof_chain.md` but contains
   a fatal derivative/sign error and an unclosed all-time step. It is a claim
   artifact, not a theorem receipt.
3. The BKT journal hypothesis loses to its stored negative-control result.
4. The `ns_c0_universality` filename/synthesis loses to the actual field names:
   multi-IC arrays are `S_nuP_mean`, not `C0`.
5. The packet note's exact continuum expansion is narrowed here to finite
   bilinear algebra until analytic completeness is supplied.
6. The theorem registry's `PROVED` labels lose to the source documents and
   corrected outputs when their object or assumptions do not match.
7. The May audit is the current tracked reconciliation between the classical
   spectral program and the separate CLR CFD program.

## Likely “great fluid-dynamics angle” and precise user question

The evidence supports two distinct readings:

1. **Current classical route:** replace one near-Beltrami carrier with a global
   helical packet matrix, then seek a solution-uniform bound on dangerous
   positive blocks.
2. **Coherence route:** use the exact forced vorticity-direction equation as the
   rigorous Lohe/harmonic-map seed, possibly motivating an active driven-Lohe
   computation substrate.

Coordination assigns this builder only route 1's common finite floor. The
intended scientific angle remains a user decision. The precise question already
posed is:

> By the “great fluid-dynamics angle,” do you mean the classical global
> helical-packet depletion route; the rigorous vorticity-direction = forced
> Lohe/harmonic-map bridge; topological defect/vortex coherence; or an active
> Lohe computation mechanism? If it is the last, should its target be a
> falsifiable computation benchmark rather than a regularity theorem?

No answer is inferred from metaphor. Work beyond the common floor waits for the
durable domain handoff and the user's intended-angle answer.

## Smallest rigorous Foundation rung

Target declaration: `Foundation.Rung0.finitePacketBilinearExpansion` in
`Foundation/Rung0_Substrate/FluidPacket.lean`.

It will define a finite packet total and packet block, then prove:

1. block symmetry from an explicit symmetric-bilinear-form hypothesis; and
2. exact double-sum reconstruction from bilinearity.

Object-identity firewall: the physical reading is the frozen-snapshot form
`B_u(x,y)=integral x·S(u)y`, with total `u` held fixed. The nonlinear map
`omega -> integral omega·S(u(omega))omega` is cubic and is not the Lean object.

No numerical certificate is involved; `certs=[]`. A future diagnostic
certificate would need all of the following before it could support even a
finite implementation claim:

- packet-completeness residual;
- maximum block-symmetry residual;
- reconstruction with mixed absolute and relative tolerances;
- deterministic provenance and all five declared ICs;
- negative mutations that drop a significant packet, perturb one block, and
  replace the symmetric form with a nonsymmetric one, each failing its gate.

The frontier claim `PHY-NS-PACKET-DEPLETION` remains separate. Its strongest
analytic falsifier is one admissible smooth solution violating the proposed
uniform absorption inequality. Numerical failure across event/state-matched,
multi-IC controls is strong adverse evidence, never a proof either way.

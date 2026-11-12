# The CLR and the bonds that survive

The organism learns by EP, but the canon has its own plasticity law for the coupling field, the Coherence Learning Rule (CLR), which says which bonds a coherence-driven substrate keeps. The lab uses it as a lens. This chapter states what is proven and how far it reaches, then turns to the canon's coherence meters and their blind spot in this organism.

## The bulk CLR is a gradient flow

For one bond with coupling K and mean alignment c = ⟨cos Δφ⟩, the bulk channel of the CLR is (Foundation/Rung0_Substrate/CLR.lean):

::: eq
K̇ = η [ c · R₀(K) − 2K / r ],    R₀ = I₁ / I₀
:::

R₀ is the Bessel ratio, the mean resultant of a von Mises distribution of concentration K, rising from 0 toward 1. The first term grows a coupling in proportion to how aligned its two ends are. The second, with 1/r the coupling cost, shrinks every coupling. CLR.lean proves (N-CLR-GRAD) that this drift is exactly the negative gradient of the von Mises potential

::: eq
V(K) = η [ −c · log I₀(K) + K² / r ]
:::

using the kernel-certified identity d/dK log I₀ = R₀. The bulk CLR descends an energy, like the organism's own dynamics.

CLR.lean is as clear about what it does not prove: the BKT point K = 2/π is imported, not derived, and the often-quoted repulsion from 2/π is a numeric certificate on the c = 1 slice only.

## The survival line: c > 4/r

The question that matters for memory is not where a coupling settles but whether it survives at all. Foundation/Rung0_Substrate/CLRBondCollapse.lean answers it exactly (`clr_bond_survives_iff`):

> A bond has a positive equilibrium coupling under the bulk CLR if and only if its mean alignment exceeds 4/r.

The idea of the proof is short. The key fact is R₀(K) < K/2 for every K > 0 (`R0_lt_half`): the Bessel ratio always lies below its tangent line at the origin. If c ≤ 4/r, then c·R₀(K) < c·K/2 ≤ 2K/r, so the drift is negative at every positive K and the bond decays. If c > 4/r, the drift is positive at small K, where R₀ ≈ K/2, and negative at large K, where R₀ stays below 1 while the cost keeps growing, so a positive equilibrium exists. At r∗ = 6.92 the line sits at 4/r∗ ≈ 0.578.

::: callout canon The scope, as the file states it
The bulk channel only, for one bond with a fixed mean alignment c: the time average of cos Δφ over what the bond integrates. Convergence of K(t) to zero below the line follows from the drift's sign but is not stated as an ODE theorem. What the line means for a register holding two cues is simulation, not proof (CLRBondCollapse.lean; DESIGN 10.11).
:::

Move c across the line and watch the five starting couplings either decay to zero or converge to one positive value. Move r and the line moves with 4/r.

::: widget clr {}

## The line as a lens on the organism

The organism's couplings are written by EP, not by the CLR, and r∗ = 6.92 is the canon's coupling cost, borrowed. The lab applies the line as a reading. For each coupled pair it computes the alignment cₖⱼ = cos(θₖ − θⱼ − arg Cₖⱼ), the quantity whose mean the CLR integrates, and reports the share of each register's strong bonds above 0.578. In the loom, a thread reddens when its bond falls below the line (explain.js; lab/engine/observables.py).

What the reading can tell you was measured in the canon's world model (v15/DESIGN.md 10.11). A register holding one cue has 0–0.4% of its bonds at or below the line. A register holding two cues, 50/50 at code overlap 0.67, has 18–31%. But the surviving bonds still connect it (1.05–1.10 components). So the line detects a co-tenant; it does not separate the two cues. Separation needs a fresh assembly to be recruited, which the physics does not yet provide (DESIGN 10.11).

## Nested phase depth: a candidate address

The canon counts layered structure with nested phase depth, NPD (Foundation/Rung0_Substrate/NestedDepth.lean, the kernel object of the instrument in v03/canon_metrics.py). At each level it keeps only the bonds whose two units agree, cos Δθ ≥ τ_PLM; finds the connected components; stops if there is one; otherwise coarsens each component to a single node and repeats. The threshold is τ_PLM = R₀(2/π) = 0.3032, corrected from a stale 0.7. Proven: the recursion terminates, the depth is at most the number of nodes, and the depth is 0 exactly when the top level does not split; a coherent connected graph does not split, and a genuine cut always does. The instrument also requires each counted level's phase alignment to reach 0.5, so the Lean depth is its structural upper bound.

NPD's supportable role is an address space. On this body it did not help: with random cues, a tree of register groups found a cue's register less often than flat selection (0.844 or 0.943 against 0.956), and the July lattice test found routing independent of depth (DESIGN 11.30).

## The canon's meters, and the blind spot

v03/canon_metrics.py computes, on the read state:

- I_phase = |Σ σ(a) e^{iθ}| / Σ σ(a), with σ(a) = a²/(a² + 0.1²): amplitude-weighted phase alignment;
- N_active = Σ σ(a), and K̄ = Σ K σσ / N_active²;
- B_fb = 1 − |μ₂|, the spectral gap of the random walk D⁻¹K, with |μ₂| its second-largest eigenvalue magnitude;
- ρ = N_active · K̄ · B_fb · (1 + 0.1·NPD), where 0.1 is a named free postulate;
- the canon's product C = I_phase · ρ (retired as the capital of record on 2026-11-11; the program's capital is free capital, Σ K cos Δθ − Σ U(K)).

Capital.lean is careful about that last line. C = I_φ · ρ is a definition. What follows from the product form is proven: C is zero whenever either factor is, and dC/dt = I′ρ + Iρ′. The ascent law dC/dt ≥ 0 is not proven.

The blind spot is structural. P and L couple only to H, and at birth nothing couples two hidden units, so the coupling graph is bipartite, with P and L on one side and H on the other. A random walk on a bipartite graph has an eigenvalue −1, so |μ₂| = 1 and B_fb = 0, and ρ and C vanish with it. Learning adds only small bonds inside a register (0.009–0.016; DESIGN 11.25). They close odd cycles, so B_fb leaves zero, but only just. In the lab's re-lived d256 life (seed 191, bandit), B_fb is exactly 0 in the first episodes and about 0.003 later, with ρ ≈ 0.008 and C ≈ 0.001 (lab/engine/observables.py, on the stored episodes).

The registered QC-1 test saw exactly this: its quotient capital tracked learning in the phase-only v0.3 bodies, but in the v0.5 amplitude body a learner gained about 0.40 in accuracy while capital stayed at 0 (thesis_capital/artifacts/qc1_registered/analysis.json, token QC1_PARTIAL). Meter v2 swapped in the lazy walk (I + P)/2, which the canon's own definition names, and made the meter nonzero; the repaired meter did not move with learning either, a verdict its Decision narrows as partly definitional (experiments/lm_core/meter_v2; METER_V2_TOY_DECISION.md). So the lab shows the canon's meters as the canon computes them, and reads the organism with I_phase, NPD, the CLR share, the effective rank and the energy alignment I_E (explain.js).

## In the lab

In the Physics view, "Bond alignment and the CLR line" shows the alignments of the strong bonds at this moment against the line at 0.578, and the share of each register's bonds above it. "The canon's meters" lists every meter on the last episode's read state, with the B_fb note beside it. In the Observatory, the cards I_phase, NPD (canon), Strong bonds > 4/r∗ and Effective rank track these over a life, and red threads in the loom are bonds below the line.

# Nursery generalized learning: shared causal modes

Status: inert research intake; queued for scoping only.

Authority: none. This note authorizes no WorkSpec, execution, seed access,
scientific claim, Nursery promotion, or capability credit.

Provenance: distilled on 2026-08-26 from a user-supplied mechanism note. The
content-addressed record in `program/research_backlog/` is the canonical queue
entry; this companion preserves the richer scientific picture.

## Root refinement

Generalization is not merely two stored basins firing together. It is the
formation of shared dynamical structure—a bridge mode, joint attractor, or
reusable trajectory—that distinct experiences can enter and that can
subsequently cause the same expectation or action.

A useful oscillator decomposition is

\[
\dot\theta_i = \omega_i
+ \sum_j K^{\mathrm{sym}}_{ij}\sin(\theta_j-\theta_i)
+ \sum_j A_{ij}\sin(\theta_j-\theta_i-\alpha_{ij})
+ \sum_{jk}T_{ijk}\sin(\theta_j+\theta_k-2\theta_i)
+ I_i(t).
\]

The terms have different jobs:

- `K_sym` carries the autonomous memory landscape and its wells;
- `A` and phase lags carry directed pulse-time transport from cue to memory;
- `T` carries conjunctive or relational structure such as “A and B imply M”;
- `I(t)` is the world currently pressing on the substrate.

Slow gated plasticity can accumulate recurring structure:

\[
\tau_K \dot K_{ij}
= \eta\,g(t)\,\operatorname{Re}(z_i\bar z_j)-\lambda K_{ij},
\]

where `g(t)` may represent novelty, prediction error, reward, context, or a
teacher. Fast phase state represents the present encounter; slow coupling
stores what recurs.

## Candidate mechanisms

1. **Resonant overlap.** Related memories share collective modes. A partial cue
   first excites the shared mode; context and residual differences choose a
   particular basin. Coupling budgets, inhibition, decorrelation, and context
   gates must prevent every memory from collapsing into one enormous bell.

2. **Cross-surface convergence.** Perceptually dissimilar cues can separately
   predict the same outcome, bodily state, action, or later event and thereby
   entrain a common latent assembly. The assembly is a physical equivalence
   class organized by shared causal consequence, not surface resemblance or
   mere co-occurrence.

3. **Phase-relative binding.** Relative phase preserves roles: assemblies can
   occupy different slots, their phase difference can carry the relation, and
   a slower context rhythm can select which relation is currently meaningful.
   This permits reuse without permanent fusion.

4. **Included-middle mode.** Repeated relational activation may create a third
   metastable state `M_AB` that is neither `A`, `B`, nor their numerical
   average. A triadic mixer or relation oscillator should activate only under
   the correct phase relation. A genuine `M_AB` must become a reusable cause:
   a later cue, a memory basin, or a component in higher-order composition.

5. **Joint relaxation.** Several partial constraints may be clamped while free
   oscillators settle once. The answer then lives in the shape of the joint
   attractor rather than in a transported payload.

## Prerequisite

Cue-specific association must work before generalized learning can be judged:

```text
cue alone -> target-basin entry -> all routing withdrawn -> autonomous completion
```

Wrong-cue and no-cue controls must exclude a universal favorite basin. Stable
wells alone are insufficient, and failed cue transport cannot be relabeled as
failed generalization.

## Smallest decisive experiment: three-surface convergence

Use perceptually disjoint, energy-matched cues `A`, `B`, and control `C`.

1. Train `A -> X` and `B -> X` in separate alternating episodes. Never
   co-present `A` and `B`; keep direct `A <-> B` couplings absent or frozen.
2. Train a matched control `C -> Y`.
3. Freeze all plasticity.
4. Present each cue alone, withdraw every cue, teacher, and routing overlay,
   then measure latent relaxation and downstream consequence.

A pass requires all of the following under preregistered metrics:

- `A` and `B` enter the same latent mode or trajectory class after withdrawal;
- the mode persists autonomously for the frozen retention window;
- it remains distinct from `C/Y` and unrelated memories;
- `A` and `B` cause the same downstream expectation or action;
- cross-decoding between held-out `A`- and `B`-evoked states succeeds as
  supporting, not standalone, evidence;
- ablation of the identified mediator destroys shared transfer while
  preserving cue perception and unrelated memories;
- sham ablation does not destroy the effect; and
- the original memories remain distinguishable rather than merging globally.

Required controls include matched `A -> X, B -> Y` exposure, shuffled or
time-displaced `X`, direct `A+B` co-occurrence without `X`, frozen plasticity,
randomized couplings, wrong/no/degraded cue, context swap, phase scramble when
phase binding is claimed, direct-edge audit, and nonspecific ablation.

Hard falsifiers include identical output from disjoint latent states,
dependence on forbidden direct `A <-> B` pairing, survival under mediator
ablation or shuffled consequences, dependence on continuing cue/teacher/`X`
forcing, unrelated `C` entering the same mode, or success only under a
post-hoc-selected latent metric.

## Separate successor: the included middle

Only after shared-consequence convergence is established should a successor
test whether phase-specific `A+B` creates an autonomous `M_AB` distinct from
`A`, `B`, and every frozen mixture control. It must have a novel causal
consequence and disappear under triadic or relation-oscillator ablation.

Even a full pass supports only a conjunctive metastable mode. Calling it a
symbol additionally requires bidirectional grounding, ordered and unseen
composition, causal return, and revision.

## Formal and architectural seams

- `Foundation/Rung0_Substrate/Cancellation.lean` prevents directed association
  from being hidden in the antisymmetric part of an ordinary scalar Kuramoto
  energy. Directed transport therefore needs a genuine non-gradient overlay,
  phase-lagged coupling, dynamic synapse, address layer, or pulse-time forcing.
- `docs/BINDING_ATOM_LEAN_2026-07-08.md` locates binding in the shape of a joint
  attractor rather than a transported payload.
- The grounded-symbol intake and contract already frame abstraction as an
  equivalence class induced by shared affordance plus a causal return path.

## Claim ceiling

A full first-stage pass supports only this bounded statement:

> In the tested oscillator substrate, separate shared-consequence training
> produced a causal, reusable latent equivalence mode.

Same output without shared dynamics is merely behavioral convergence. No
result here establishes human-like abstraction, general intelligence,
symbolic language, arbitrary composition, consciousness, or unseen-domain
generalization.

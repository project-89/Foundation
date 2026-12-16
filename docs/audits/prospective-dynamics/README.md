---
doc_id: foundation-prospective-dynamics-001
version: 1.0.0
last_updated: 2026-12-16
status: draft
author: Codex
contributors: []
parent_docs:
  - doc_id: foundation-water-response-001
    relationship: follows
child_docs: []
related_docs: []
domain: intelligence
sub_domain: coherence_lattice
keywords: [CliffordCLR, protein folding, collective motion, Living Mind, projection, planning]
last_sync: 2026-12-16
sync_notes: Local synthesis and standalone mathematical results. No experimental or capability decision.
---

# What can the present tell us about a move we have yet to make?

## Story Emerging from the Data

Imagine a patch of a folding chain held in place by neighboring contacts. It looks
comfortable. As the patch rocks, a contact starts to give way. Another might take
its place, or the patch might come loose. **Can the way the patch moves now tell
us which will happen before it lets go?**

We have a partial answer. In a small mathematical example, the surroundings can
look equally comfortable for as long as we watch. Even the first disturbance can
leave them looking the same. Keep moving and the safer direction turns out to be
opposite in the different arrangements. Gently loading the contacts in alternation
can expose the difference early.

There is a catch. In this example, simply protecting the stronger contact works
just as well. Someone watching the system could mistake a good local response for
foresight. Our earlier work on memory raises a related question. We can make a
system compare paths when we supply the paths and a clock. Where would the
alternatives and their timing come from inside the system?

The next test should put the stronger contact on the wrong path. Hold the local
picture steady and change what a neighboring region can do a little later. Look
for a trace of that difference in the motion **before** the chain commits. Then
disturb the trace and see if the outcome changes. For a mind there is an extra
test. If what matters to it changes, can it use the same remembered possibilities
to choose differently?

## Technical Details & Receipts

### The shared hypothesis

A region can retain information about recent interactions in the relative motion of
its parts and in their changing couplings. Its boundary is where alternative motions
meet different constraints. Small fluctuations there could expose which contacts
would survive, release or be replaced. A returning signal could bias the next
motion while alternatives are still reversible. **The proposed mechanism is the
return of that information through the living couplings.** The new proof below
isolates information that could return. Its generation, timing, readout and causal
effect in either system are open.

Keep the claims separate.

| Claim | Evidence it needs | What can imitate it |
| --- | --- | --- |
| Memory | Different histories leave distinguishable current states after a matched present cue. | Different current inputs. |
| Prediction | Pre-move state forecasts the later response to each permitted disturbance on held-out cases. | A passive trend or a stronger contact now. |
| Physical steering | Removing or rerouting that specific signal changes subsequent motion in the predicted direction. | Added noise, mobility or search effort. |
| Planning | Before acting, the system evaluates alternatives conditional on consequences and goals. Changing an unchosen continuation or the goal changes the appropriate commitment. | Cached preferences, an external search or supplied schedule. |

A distribution over possible trajectories in our analysis does not put those
trajectories inside the system. Multiple simultaneous modes can belong to a single
trajectory. An external simulation of alternative moves is a useful benchmark for
what an observer could forecast. Successful simulation alone earns no internal planning claim.
A protein needs no externally specified destination in this hypothesis.

### Where the idea comes from in Foundation

- **From the primitive to a site.** The [Clifford pairing and energy](../../../Foundation/Rung0_Substrate/CliffordMotherPrimitive.lean#L171)
  and [scalar response](../../../Foundation/Rung0_Substrate/CliffordMotherPrimitive.lean#L1911)
  constrain how orientations and couplings interact. The [derivation audit](../folding-derivation/README.md)
  shows why the coupling law alone leaves the geometry score undetermined. The
  [atomic reduction](../atomic-residue-transfer/README.md) makes the missing internal
  states explicit. Coherence ascent on a specified functional gives no general
  guarantee of smaller distance to an experimental structure.
- **From a site to a folded region.** The [scale handoff and boundary counterexample](../../../Foundation/Rung2_Matter_3D/AdaptiveMetaOscillatorCoarseGrainingAndScaleHandoff.lean#L1957)
  allow a collective rotor under bounds on interface error. Even nearly perfect
  internal agreement can coexist with a finite error in how a boundary drives a
  neighbor. Test for persistent collective motion and measure interface response
  before replacing a patch by its average. Our [prescribed blocks](../../../experiments/lattice_physics/exp-lp100-results.md)
  are search moves. Their performance cannot establish an emergent oscillator.
- **From history to a prediction.** The [hidden phase example](../oscillator-closure/README.md)
  exhibits a many-body contribution and a case where a recent change recovers
  hidden occupancy. The [angular](../phase-clock/README.md) and [collective clock](../collective-clock/README.md)
  studies separate preference, response speed and observational ambiguity in
  specified models. Recovering a hidden clock from prepared restarts leaves open
  whether the same summary works under a new disturbance.
- **From a prediction to a choice.** [Successor traces](../../../Foundation/Rung0_Substrate/SuccessorTrajectoryPushforward.lean#L109),
  [preference reversal given successors](../../../Foundation/Rung0_Substrate/ActiveQuestioningAgency.lean#L407)
  and [goal-conditioned global optima](../../../Foundation/Rung0_Substrate/BidirectionalPlanningLandscape.lean#L682)
  address different parts of the problem. A reachable global optimum provides
  no algorithm for escaping a poor local solution. The [path-hazard law](../../../Foundation/Rung0_Substrate/PathHazardThoughtTransitiveConsolidationAndPolarityLaws.lean#L1141)
  connects unequal path costs to competition. Their physical origin still matters.

### Why revisit folding now?

In the [live water study](../water-response/README.md#why-the-direction-changed)
at `bfb2820bb`, **142 of 144** previously wrong-way living block steps still
lowered the refreshed energy. The primary test failed. A separate diagnostic
removed the explicit polar deficit while keeping exchange credit and coupling lag.
With fresh exposure and single hinges, **58 of 72** near starts improved. However,
[70 of 72 began too extended](../water-response/README.md#additional-checks-outside-the-registered-decisions). Simple contraction
can look like restoration. The starts were perturbations of measured backbones
on previously examined targets. These were local refinement tests. Sequence-only
folding and reliable correction of overcompact shapes remain open.

The [backbone acceptance rule](../../../Tools/return_model.cpp#L88) allows loss of
a contact when other terms compensate. It rejects a proposed endpoint with higher
total search cost. A finite step may still skip an intervening barrier. Distinguish
an individual contact breaking, a temporary rise in a subsystem's cost, and an
accepted uphill move in the total cost. We have yet to establish that a stalled
trajectory is in a true local minimum. A basin in the visible coordinates can also
shift as hidden coordinates relax.

The [site calculation](../../../Tools/tip_packing.cpp#L127) and
[living update](../../../Tools/fit_relax.cpp#L191) use, in real arithmetic,

```text
I_g = 1 − ∏_h (1 − h_gh)          combined internal satisfaction
c_g = min(B_g, I_g)              credit capped at burial
K_g(next) = K_g + c_g R₀(K_g) − K_g/3
```

Different credit histories can leave different couplings. Identical credit
histories from identical initial couplings erase the distinction between partners
in that scalar. For fixed burial the [contact slope from that site](../../../Tools/fit_relax.cpp#L75)
vanishes in the saturated region. The other endpoints, clashes, raw pair geometry
and solvent response can still distinguish the arrangements. This is a precise
question about the information carried by a reduced state. It does not diagnose
a failure of the entire solver.

### What the new Lean file proves

[ControlledResponse.lean](../../../Tools/ControlledResponse.lean) is standalone.
It imports the existing [bulk CLR](../../../Foundation/Rung0_Substrate/CLR.lean#L37)
and [positive Bessel response](../../../Foundation/Rung0_Substrate/JointCoherenceConvergence.lean#L70).
There are no new axioms or registry entries.

**A reusable test for a proposed state.** For a deterministic update `F(x,a)`
and observation `P(x)`, [sufficient_iff_paths](../../../Tools/ControlledResponse.lean#L27)
proves the equivalence

```text
(∀ x,y,a. P(x) = P(y) ⇒ P(F(x,a)) = P(F(y,a)))
  ⇔ (∀ x,y,w. P(x) = P(y) ⇒ path(P,F,x,w) = path(P,F,y,w))
```

Here `w` is any finite input word, and the path includes the start. By `same_value` any
common function of the observed path, inputs and fixed goal agrees, including
scores for hazards en route. This is a strong criterion for exact prediction from
a summary. A particular decision can require less. For stochastic dynamics the
analogue would need equality of conditional transition laws.

**A delayed collision.** At burial `B = 1/2` take partner strengths `(4/5, 1/5)`
and the reflected pair, with the same starting `K`. Observe only `(c,K)`. An
undisturbed tick holds the contacts and updates `K`. A left move halves the right
contact before the update and a right move halves the left. These are invented
interventions on the packing algebra. They do not model a specific bond rotation.

- [Passive observations](../../../Tools/ControlledResponse.lean#L82) agree at
  every finite horizon. Every possible first move also gives the same reading.
- [On repetition](../../../Tools/ControlledResponse.lean#L106) the favored and
  disfavored paths have credit `1/2` and `9/25`. The best move reverses when the
  partners exchange positions. For positive starting coupling the resulting
  coupling difference is `(7/50) R₀(K_after_first) > 0`.
- Among the **two committed alternatives LL and RR** with final credit as utility,
  any policy using only that common passive history loses at least `7/100` in
  expectation in its worse world. A fair coin [attains the bound](../../../Tools/ControlledResponse.lean#L153).
  Allowing indefinite hold makes this particular decision avoidable.

**How a phase could carry the missing distinction.** Consider the *uncapped*
response `S(a,b) = 1 − (1−a)(1−b)` at a common base. Give the left and right
strengths complementary multipliers `1−ε/2 ± (ε/2) cos(t)` with `0 < ε ≤ 1`.
Call the resulting reading `Y(t)`. The [half-period difference](../../../Tools/ControlledResponse.lean#L223)
cancels the symmetric nonlinear term exactly.

```text
Y(t) − Y(t+π) = ε cos(t) (a−b)
S(a, 2⁻ⁿ b) − S(2⁻ⁿ a, b) = (1−2⁻ⁿ) (a−b)
```

Common modulation of both contacts cannot distinguish the reflected worlds.
The sign at phase zero [selects a maximizer](../../../Tools/ControlledResponse.lean#L273)
between repeating left and repeating right at **any** horizon. Clipping can turn
a preference into a tie. With a baseline and both complementary readings we can
also [recover the full toy state](../../../Tools/ControlledResponse.lean#L189).
If each reading errs by at most `δ` the per-contact error bound is `(2−ε)δ/ε`.
Weak probes can be fragile.

**The most important control is also a theorem.** [direct_comparison](../../../Tools/ControlledResponse.lean#L258)
proves that simply protecting today's stronger partner makes the same choice.
In this example `K` responds to the contacts, but the attenuation rule never
reads `K`. Freezing it leaves the ordering intact. The phase samples are supplied
at the same base, with no drift between them. This proof gives a possible code
for information and an exact shortcut. It gives no endogenous clock, branching,
living advantage, feedback into motion or optimization over arbitrary paths.

### The next protein test

This is a proposed order of work, with no execution or preregistration implied.

1. **Check whether there is a missing signal.** On saved starts, record
   partner-resolved contact strengths, saturation, geometry, recent motion and
   coupling history. At matched current local strengths and immediate costs,
   find a neighboring patch with different freedom to reorganize. Use cloned
   initial states and equal perturbation budgets to grade which contacts later
   release, persist or acquire new partners. Keep those continuations out of
   the predictor. Separate noncovalent exchange from covalent geometry and
   disulfide changes. Report overlap and unmatched cases. If suitable pairs
   are absent, the archive cannot answer this question.
2. **Make the shortcut fail.** Compare the present scalar, strongest partner,
   full instantaneous local geometry and force, short boundary history, and
   phase-sensitive response. Identify candidate regions by past motion only.
   Compare them with length-matched fixed and shuffled regions. Predict delayed
   partner replacement and the signed difference in later cost between the
   same allowed moves. Include held-out cases where the stronger current partner
   loses. Estimate general performance on the unselected panel separately.
   A driven probe tests observability. A signal already present before the probe
   is stronger evidence for an internal mechanism.
3. **Test causal use only if the forecast adds information.** Perturb the
   timing or routing of the returning signal at fixed initial coordinates,
   matching amplitude, work and proposal count against a sham. Compare living
   couplings with frozen controls. Separate greedy endpoint descent, matched
   stochastic escape and explicit lookahead. Count every branch evaluation.
   Track temporary cost rises, contact loss, later replacement, recrossings and
   persistence. If only external search wins, record a search result.
4. **Grade restoration separately from forecast accuracy.** Balance both
   signs of initial radius error within distance, crowding and strain bands.
   Include a simple contraction control. Require correction in both directions
   and improvement after normalizing size. Keep full exchange primary and the
   missing-deficit arm diagnostic. Use `1VII`, `1CRN` and `1PGB` for development.
   Split by independent parent or target, never by correlated steps. Reserve
   fresh targets for confirmation. Reference geometry, native contacts, radius
   errors and grades stay outside the solver. Seal predictions and choices before
   grading. Report ranking, escape and structural recovery separately.

A useful failure would be accurate prediction of exchange and lower model cost
with worse structural recovery. That would send us back to the scoring physics
before spending more effort on planning.

### The corresponding Living Mind test

There is more here than memory alone. [D412](../../../experiments/lm_core/organism/studies/d412_harness_free_projective_planning/REPORT.md#L21)
let competing action weights settle along a continuous trajectory. Its goal,
action set, horizon and separate planning energy were supplied.
[D452](../../../experiments/lm_core/organism/studies/d452_opus_proof_thought_n2_archive_language/REPORT.md#L44)
distinguished routes using intermediate hazards. The [superseding review](../../../experiments/lm_core/organism/studies/d452_opus_proof_thought_n2_archive_language/REPORT_ADDENDUM.md#L45)
documents external scheduling and a threshold matching the onset gate. Even
the [myopic control](../../../experiments/lm_core/organism/studies/d452_opus_proof_thought_n2_archive_language/d452_probes.py#L525)
advances both branches. It changes the cost window, leaving the necessity of
carrying alternatives unresolved.

Use a fork with equally rewarding first moves and a hazard farther along.
Teach a change to a downstream transition away from the decision state. Return
to the same fork without retraining the choice. Separately change the value of
a destination with transitions fixed. Cross the changes so a cached preference,
an immediate comparison and replay of the old path make different predictions.
Leave a route for the system to learn about each change.

Before commitment, test whether internally timed activity identifies the later
consequence of **each** option, including the one eventually rejected. Then
disrupt only one continuation, counterbalance its identity, and compare with
a sham and a single path at equal depth, timing and total work. Assess whether
the committed action and later world outcome change selectively, with language
channels detached. If readout works but the intervention does nothing, retain
prediction only. If externally scheduled branches alone succeed, retain the claim
at that level. Even successful goal revaluation alone can use a stored successor
map. It cannot identify online branch generation.

The [Living Mind entry point](../../../LIVING_MIND.md) remains authoritative.
[N2-3/4](../../../program/architecture/living_mind.json#L1664) and
[THOUGHT-2/3](../../../program/architecture/living_mind.json#L2522) are open.
This proposal complements [successor prediction](../../../program/research_backlog/RSCH-1ecbdb8bf015b90ed77f.json)
and [delayed credit](../../../program/research_backlog/RSCH-2495c58b0faa543c8127.json).
No capability status changes here.

### What to generalize next in Lean

1. **Locality and delay.** In a graph whose node and edge updates depend only
   on their neighborhoods, prove indistinguishability until a changed remote
   edge can influence the observation. Include the coupling state in the graph.
   Construct a matched fork with identical present strengths and local responses
   but reversed delayed preferences. A decision before the return time must
   rely on previously stored information or another channel.
2. **Endogenous readout.** Replace the supplied phase samples by a driven
   boundary mode with a measurable return path. Bound drift over the half-cycle,
   interference and observation noise against the signal margin. Exhibit loss
   under phase scrambling with equal power. Close the loop by making the next
   motion depend on the updated coupling.
3. **Approximate reduction.** Compose an interface error bound with the
   finite-horizon path criterion. Preserve a choice only when its score margin
   exceeds the combined approximation errors. For thermal escape compare
   probabilities of reaching competing regions under specified dynamics.
   Keep ensemble predictions separate from the causal use of an internal signal.

### Boundaries of the analogy

[Backtracking in interleukin-1β](https://pubmed.ncbi.nlm.nih.gov/18806223/)
gives experimental motivation for temporary loss of contacts in a particular
system. [Doll and colleagues](https://www.nature.com/articles/nn.3981) found
decision-time neural activity associated with possible future paths in a human
task. Neither establishes a common physical implementation. The photosynthesis
analogy prompted the question about concurrent modes.
[Cao and colleagues](https://pubmed.ncbi.nlm.nih.gov/32284982/) review the
interpretation of oscillatory signals in light harvesting. There is no premise
here that a photon selects a globally optimal route. The calculation is classical
and causal.

### Verification

The standalone proof has 17 named theorem checks. Reproduce from the prepared
Foundation worktree with the pinned toolchain and built dependencies.

```sh
export LEAN_PATH="$(printf '%s:' .lake/packages/*/.lake/build/lib/lean).lake/build/lib/lean"
lean -DwarningAsError=true Tools/ControlledResponse.lean
./foundationctl check --strict
```

Inspect each `#print axioms` line for a subset of `propext`, `Classical.choice`
and `Quot.sound`. The focused command checks this file separately from the
Foundation registry. This synthesis introduces no new empirical run.

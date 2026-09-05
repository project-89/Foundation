# IL-03 proposal: distinguish retained competence from accumulated writes

2026-09-05 UTC. Scoped definition and falsification proposal. This is not an
executable protocol, frozen preregistration, registered Work, theorem,
hypothesis synthesis, architecture edge, or capability result. Architecture
assignment is explicitly unassigned.

## Dependency and purpose

Canonical planning base: `d6eb939b186da348068da46d23cbc1dfa99cd90e`.
The pending IL-01 owner is
`Foundation/Rung0_Substrate/SquareChainLearningLiveness.lean`, SHA-256
`251e5199bf947c43a736c4479ba35fc89832bd9d3c8c0357a1f153854b64428e`.
Its acceptance is unresolved while its separate verifier repair/qualification
boundary is handled. [IL-02](IL02_QUANTITATIVE_SCOPE.md) is a conditional
quantitative proposal, not an accepted successor result.

Behavioral definitions can be prepared in parallel with those dependencies.
No claim about their realization on the square chain is launched or earned
here. A later attempt to establish competence must explicitly identify its
learner law and which accepted predecessors it uses. IL-01 qualification
would establish prescribed-task liveness; IL-02 would bound its cost. Neither
would provide the new interface or the behavioral conclusions below.

The authoritative direction is
[`RSCH-cde8c2cc8c0a75add921`](../../../../program/research_backlog/RSCH-cde8c2cc8c0a75add921.json),
source lines 38-40, and the
[infinite-learning roadmap](../../../../docs/intake/INFINITE_LEARNING_2026-09-04/README.md).
The current `LEARNING-3` predicate is continual updates preserving old
competence while learning new structure; its status and evidence come from
[`living_mind.json`](../../../../program/architecture/living_mind.json),
source lines 429-440, not from this document.

## Minimum behavioral interface

Freeze one task family, state space, learner transition law, observation and
action alphabets, readout, evaluator and resource ledger before a result run.
The readout has the form `R(state, query) -> answer` or an explicitly specified
answer distribution. It must not take the correct answer, private world
identity, selected revision target, success flag, or desired write location
as an input. A returned answer must use the ordinary declared action route.

For task i, define evaluator-only loss `L_i(state)` on an independently
specified evaluation query distribution or finite query set, with a fixed
loss in [0,1]. Private truth belongs to the evaluator. Fix how answers,
abstentions, invalid outputs, stochastic repeats and ties are scored. Freeze
training/evaluation separation, all selection budgets, and tolerances before
observing the measured results. In a finite protocol every arm receives the
same allowed selection and resource budget.

Use declared evaluation boundaries `S_0,S_1,...` on one lineage. They may be
protocol endpoints or measurable stopping rules based only on permitted
learner observations; a private answer cannot secretly choose the endpoint.
Evaluation forks must start from authenticated snapshots, freeze durable
learning, and never rejoin or advance the main lineage. If readout itself can
change transient state, specify an isolated reset/evaluation convention.

The existence of losses and thresholds is a definition, not a hypothesis
that the learner satisfies them. A later realization theorem must derive its
performance from its actual transition law, not accept these desired
inequalities as replacement premises.

## Separately falsifiable criteria

Let `S_i^-` and `S_i^+` be the declared before/after states for acquiring task i.
The following are proposed predicate shapes; exact tasks, constants and
quantifiers still need freezing in a future contract.

| Criterion | Required observation | Failure that must remain expressible |
| --- | --- | --- |
| Acquisition | `L_i(S_i^+) <= epsilon_i` and `L_i(S_i^-) - L_i(S_i^+) >= eta_i > 0`, with causal learning controls | More writes, phase motion or a changed state without improved answers; an unchanged-learning control already solves the task |
| Earlier competence | At every later declared evaluation boundary k, each unrevised earlier task i obeys `L_i(S_k) <= epsilon_i + retention_i(k)` | New acquisition succeeds only by losing earlier behavior, restoring a checkpoint, or hiding regression in an average |
| Selective revision | After a changed relation is observed through a lawful mismatch, loss on its changed-query cohort improves to the new target; a disjoint unchanged cohort retains its frozen criterion | Whole-model reset, leakage of the private target, revision before mismatch, or collateral failure on unchanged relations |
| Novel-task performance | A fixed novelty rule and independent held-out queries require a new relation or a predeclared unobserved recombination | A task index or repeated public template alone gives the answer; a lookup/replay control matches the result |
| Resource growth | Each finite prefix reports capacity, active substrate, stored state, update magnitude, elapsed time, and interference cost under explicit bounds | Capacity is named infinite, hidden state is omitted, or required resources exceed their declared envelope |

Retention must specify whether its budget is zero, uniformly bounded, or
accumulating. A sum of per-step error allowances can diverge and cannot be
described as uniform lifelong retention. The minimum proposal checks all
earlier unrevised tasks at each declared boundary. It does not claim
uninterrupted correctness at all physical times between checks. Any stronger
continuous-time claim requires explicit observation and quantifier choices.

Revision needs separate pre-change and post-change truths. Protecting an old
answer to a genuinely changed relation is not success. Its changed cohort,
unchanged cohort, and held-out transfer cohort must be pairwise disjoint;
no observation may supply two independent evidence claims by being counted
twice. Fix a nonempty allowed update support before the private target is
revealed, require a nonempty actual causal change within it, and preserve a
matched no-change-world twin to test mismatch ownership.

For a formal infinite extension, freeze the admissible task-stream class and
the order of quantifiers over stream, initial state, learner randomness and
prefix. Proving each finite prefix separately under different laws or initial
states is not one continuing learner. A single common probability-one event
for a fixed stream/initial state, a bound uniform over a task class, and one
common event over all streams are different claims. Choose only the needed
claim and prove its temporal and measurability bridges.

## Anti-oracle and falsification controls

- Private evaluator truth, future queries, the revision target and training
  outcomes must not leak through observations, checkpoints, random seeds,
  task indices, update masks, filenames or timing. Record each permitted
  information channel. A target chosen at a random frontier does not become
  private merely because its variable is named hidden.
- A no-learning/no-durable-write fork must share the permitted observations
  and budget. If it remains fully competent, acquisition cannot be credited
  to the proposed update. Preserve any prior competence it does possess.
- A complete-consequence-shuffled control preserves exposure and resources
  while breaking the task relation. A frozen/scripted or lookup/replay-only
  control tests whether the public curriculum already supplies the answer.
  Controls must be capable of beating the proposed learner.
- Use a naive/pre-learning state, real restart where persistence is claimed,
  and a declared-carrier reset/ablation. Checkpoint restoration cannot repair
  the measured retention result. Survival after removing all declared memory
  carriers is evidence that the carrier census or causal claim is wrong.
- For revision, compare an unchanged-world twin and a no-write fork. The
  private target must remain unavailable, and the first target-specific
  change must descend from an actual permitted mismatch. An unchanged-world
  success must not trigger the same revision.
- Certify the evaluator with a planted positive and a known negative at the
  intended task and resource scale before interpreting learner scores.
  Report acquisition, retention, revision and transfer failures separately;
  aggregate improvement cannot rescue a failed protected cohort.

The strongest joint falsifier is a permitted task stream or changed relation
for which every update that meets acquisition/revision necessarily violates
the frozen retention or resource criterion. A failed instrument, missing
interface, exhausted search budget, and an actual counterexample are distinct
outcomes. Preserve each without weakening the post-result criterion.

## Reuse only at the same object

[`LMHYP-0009`](../../hypotheses/LMHYP-0009.json), source lines 6-10, is an
open empirical finite Nursery A/restart/B question. It requires the same
lineage to acquire B while retaining A without checkpoint restoration.
[`LMHYP-0010`](../../hypotheses/LMHYP-0010.json), source lines 6-10, is an
open empirical finite revision question with four unchanged relations.
Their existing states and ceilings are not changed here.

The finite
[Nursery Growth Gate](../../protocols/NURSERY_GROWTH_GATE_V1.md), lines
315-405, specifies private mismatch-driven revision and disjoint cohorts.
Lines 749-761 separate adaptation, learning, retention, cumulative growth,
revision and transfer. Reuse these controls where the learner and observation
object match; do not rename its finite predicates an infinite theorem.

Formal finite reuse exists in
[PhysicalNurseryGrowthRefinement.lean](../../../../Foundation/Rung0_Substrate/PhysicalNurseryGrowthRefinement.lean):
`exactFiniteSuppliedNovelPrefixStream` at line 1046 proves retained supplied
targets along a finite recursive protected-correction trace, assuming nonzero
innovation at every active prefix. `exactPrefixBank_capacity` at line 1027
charges `n+1 <= finrank V`. The bounded-write version at line 1096 assumes
a supplied positive innovation margin and bounds update gain and displacement.
These statements use supplied cues and targets and exact protected corrections;
they do not generate novel tasks or instantiate the square-chain thermal law.

The IL-01 rail observation is an actual coupling readout, but on `GoodAt m`
its values describe the prescribed comparison field at front m. No independent
behavioral query interface, private task truth or retained arbitrary content
is constructed by that fact. Task traversal cannot satisfy the predicates
above merely by renaming rails as answers.

## Deliverable and later boundary

The present deliverable is a definition and falsification map. A next bounded
IL-03 preparation must select one concrete learner/task/readout interface,
freeze the exact acquisition/retention/revision/capacity criteria, and state
which bridges from existing formal or finite empirical work remain missing.
It must not turn assumed performance fields into a claimed realization.

If the chosen interface needs a different physical update, multiple fronts,
broader initial states or geometry, name the obstruction and scope a new law
with new obligations. No source, simulation, hypothesis, registration, packet
or architecture changes are authorized by this document. Any execution and
later credit require their separate native boundaries. Original Phases52-54
remain unchanged.

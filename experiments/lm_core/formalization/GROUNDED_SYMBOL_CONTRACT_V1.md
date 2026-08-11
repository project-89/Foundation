# Grounded-symbol conditional formal contract v1

Status: `design_only_conditional_contract`
Work item: `LMWORK-0017`
Question key: `LANGUAGE:GROUNDED_SYMBOL:FORMAL_CONTRACT_V1`
Packet: `LM-CORE-RIG` (`scout`)
Scientific credit: `false`
Experiment authority: `false`
Implementation authority: `false`
Current-system realization claimed: `none`

## 0. Purpose and hard boundary

This document defines a typed mathematical contract under which a physical
system *could* be said to realize grounded symbols. It does not assert that the
current Living Mind substrate satisfies the contract. In particular, it does
not establish semantics, autonomous symbol emergence, reachability, language,
revision, agency, an architecture rung, or any scientific result.

The load-bearing proposal is bidirectional:

\[
  X_{\mathrm{physical}} \xrightarrow{\pi} S_{\mathrm{symbolic}},
  \qquad
  X_{\mathrm{physical}} \xrightarrow{\rho} A^* \curvearrowright W.
\]

The first arrow identifies a stable physical distinction. The second uses the
distinction, derived from the carrier rather than supplied as an answer, to
cause an appropriate reachable change in a world. Decoder accuracy alone is
not grounding.

Everything below is partitioned into four kinds:

- **assumptions** are premises a later Lean model or experiment must expose;
- **definitions** introduce the contract's objects and predicates;
- **conditional consequences** follow only if the named assumptions hold;
- **realization obligations** remain unproved for the current system.

## 1. Custody and source binding

This contract is authored against Foundation authority commit
`64b7d683d57dea23ec5a66f6d8e62eec18515c74`, tree
`44c7cb389dcea20f289fc232348fc8ad898f9d9c`, and content-addressed context
`306cc31b59f331b837d0417e04584290e84d29514658e324f232d10d7956e659`.

The provisional intake is bound both as a ledger record and as exact committed
source:

- record: `LMINTAKE-0002`;
- record authority: `user_supplied_unadjudicated`;
- credit and execution authority: `false`;
- source path:
  `experiments/lm_core/intake/LMINTAKE_PROVISIONAL_GROUNDED_SYMBOL_LANGUAGE_2026-08-10.md`;
- source commit: `7feb8ec74f82466a211f7d0d0b317e9aa2c99cba`;
- source tree: `d9ea027f37e83c81abfe04e111614dd5668618e2`;
- source Git blob: `0992149c73cb94c8f66107eadbfd065dae442762`;
- source SHA-256:
  `66de9ce491eec01fd39894adf1d71a5c36d660d518b0ca1548d3dd5556b121ba`;
- source bytes: `6349`;
- intake event:
  `20260811T060718Z-LM-CORE-RIG-decision-06e741dbfa49`.

The source was read through `foundationctl lm-source-read` under active claim
`20260811T202633Z-LMWORK-0017-807b3f8d`, session
`20260811T202553Z-codex-sol-471a678a`, and execution
`exec-lmwork-0017-20260811`. Host attachment paths in the intake remain
provenance labels only.

## 2. Typed signature

Fix the following types. Contract v1 is deterministic. No finiteness, topology,
probability, or computability is silently assumed.

| Symbol | Type | Meaning |
|---|---|---|
| `C` | context | task/world context fixed before an episode |
| `X` | carrier state | complete relevant physical substrate state |
| `W` | world state | external state, not evaluator prose |
| `A` | action | one typed world intervention |
| `P` | public sensor frame | sealed present-time observation |
| `O` | public causal history | initial frame followed by past action/frame pairs |
| `S` | symbol | internal distinction, not a supplied surface label |
| `Y` | private consequence | evaluator-only world consequence |
| `V` | version | monotone revision authority/version |
| `E` | epoch | totally ordered build/freeze/update epoch |
| `Rcp` | receipt | content-bound construction or update provenance |
| `Z_i` | surface form | utterance/token interface for surface `i` |

Let `A*` and `S*` denote finite **lists**, not sets or multisets. Let
`List.ne` mean a nonempty list.

### 2.1 World dynamics

**Assumption A-WORLD.** For every `c : C`, there is a deterministic partial
world transition

\[
  \operatorname{step}_c : W \times A \rightharpoonup W
\]

and a private evaluator map `eval_c : W -> Y`. `eval_c`, its proxies, and the
target relation are inaccessible to the agent, learner, carrier writer,
reader, surface models, and model-construction path.

**Definition D-EXEC.** The deterministic partial execution map is

\[
\begin{aligned}
  &\operatorname{exec}_c(w, []) = w,\\
  &\operatorname{exec}_c(w, a :: u)
    = \operatorname{exec}_c(\operatorname{step}_c(w,a),u)
\end{aligned}
\]

when every partial application is defined. `trace_c(w,u)` is the corresponding
ordered list of triples `(w_k,a_k,w_{k+1})`. It is defined exactly when `exec`
is defined. This definition preserves action order by construction.

**Assumption A-SENSE.** There is one sealed public sensor map

\[
  sense_c : W \to P.
\]

It exposes only preregistered public sensor fields. In particular, it cannot
contain `eval_c(w)`, `Goal`, a target symbol/action, a hidden class identifier,
a future world state, or an undeclared evaluator/private proxy that directly
encodes one of those on the scored domain. Legitimate causal world variables
may of course be sensed and learned from; their provenance and field grammar
must be frozen independently of the answer.

**Definition D-HISTORY.** A public causal history has the exact type

\[
  O = P \times \operatorname{List}(A\times P).
\]

`hist_c(w_0,u)` starts with `sense_c(w_0)` and appends
`(a_k,sense_c(w_{k+1}))` for every triple in `trace_c(w_0,u)`. Write
`EndsAt_c(o,w)` when `o` is such a valid history and its last sensed world is
`w`; write `Worlds_c(o)={w | EndsAt_c(o,w)}`. Aliased public histories may
contain more than one private world. If `EndsAt_c(o,w)`,
`continueHist_c(o,w,u)` appends the action/frame suffix generated by executing
`u` from `w`; it never discards the prefix `o`.

**Assumption A-NONANTICIPATION.** Every model read at an epoch may depend only
on the carrier and the public history prefix available at that epoch. If two
runs have byte-identical `(x,o)` prefixes, they must select the same action
list, regardless of their future worlds, evaluator values, hidden targets, or
private metadata. This is tested by evaluator-decoy and future-suffix
substitution, not inferred from a function signature alone.

### 2.2 Carrier domain and equivalence

**Assumption A-DOMAIN.** Each context has a preregistered admissible carrier
domain `D_c subseteq X`. Membership may depend on physical integrity and
availability, but not on the hidden test label or desired answer.

**Assumption A-EQUIV.** Each `D_c` carries an equivalence relation
`approximately_c`. Its witnesses must be defined by measured carrier/world
properties or interventions available before scoring, never by ground-truth
class labels.

The relation is itself a frozen design object, not a view learned from `pi`.
Before any model construction or model output exists, the design receipt binds
the exact relation identity: canonical relation bytes when `D_c` is finite, or
the total decision algorithm, declared domain, parameters, source bytes, and
SHA-256 digest when it is represented intensionally. Constructing, selecting,
or modifying `approximately_c` by reading `pi`, any model byte or output,
construction history, pilot result, evaluator value, held-out score, or proxy
violates the contract. The build and score receipts must repeat the same
relation digest byte-for-byte.

**Definition D-CLASS.** `Q_c = D_c / approximately_c` is the set of physical
equivalence classes in context `c`, and `[x]_c` denotes the class of `x`.

The contract requires two distinct nondegeneracy witnesses:

1. **abstraction witness:** some class contains distinct states
   `x != x'` with `x approximately_c x'`;
2. **discrimination witness:** at least two admissible classes have different
   action-relevant consequences.

Thus neither equality-only memorization nor a universal one-class quotient can
satisfy the intended contract.

### 2.3 Abstraction map

**Definition D-PI.** A versioned abstraction is a partial map

\[
  \pi_{c,v} : X \rightharpoonup S
\]

whose domain is exactly `D_c`. Write `S_{c,v}^{use} = pi_{c,v}(D_c)`.

**Assumption A-PI.** On `D_c`, the fibers of `pi` are exactly the declared
equivalence classes:

\[
  \pi_{c,v}(x)=\pi_{c,v}(x')
  \quad\Longleftrightarrow\quad
  x \mathrel{\approx_c} x'.
  \tag{PI-FIBER}
\]

The forward implication is discrimination; the reverse implication is
invariance. `PI-FIBER` is stronger than cycle consistency and does not say how
`pi` is learned.

**Assumption A-STABILITY.** A preregistered nuisance relation
`N_c subseteq D_c x D_c` satisfies `N_c subseteq approximately_c`. At least one
held-out nuisance pair is distinct. Action-relevant contrasts must not be
included in `N_c` merely to make invariance pass.

### 2.4 Construction, update, and freeze provenance

**Definition D-EPOCH-ORDER.** Every version has three distinct ordered epochs:

\[
  DesignEpoch(v) < BuildOrUpdateEpoch(v)=freeze(v) < ScoreEpoch(v).
  \tag{EPOCH-ORDER}
\]

Before `DesignEpoch(v)` closes, a design receipt content-binds the exact
`Goal_{c,v}`, `D_c`, exact `approximately_c` relation/decision-algorithm bytes
and digest, nuisance relation, `L_c`, `Omega_c`, task/world primitive
identities, surface family and map types, surface-build protocols and
training/held-out split commitments, surface test domain, revision partition
and budgets, and all verdict rules. If non-enumeration will be claimed, it also
binds the resource-bound grammar, limits, and held-out sampler contract of
`E-NONENUMERATION`. The design process cannot read model bytes, model outputs,
construction history, pilot outputs, or scores for version `v`; those objects
do not yet exist. In particular, neither `approximately_c` nor any of those
design objects may be derived from `pi` or another model component. For a
revision, the next relationship and its private scoring allocation are
likewise frozen at `DesignEpoch(v')` before `Update` runs and remain hidden from
it.

**Definition D-MODEL.** A versioned model

\[
  M_{c,v}=(\pi,\rho,\eta,\operatorname{extend},\diamond,
           \mathsf{Hear},\mathsf{Say})
\]

contains the abstraction and return maps, the fixed primitive carrier and
symbol composition operations defined in section 4, and a preregistered finite
surface family indexed by `I_c`:

\[
  \mathsf{Hear}=(hear_{i,c,v}:Z_i\rightharpoonup S^*)_{i\in I_c},
  \qquad
  \mathsf{Say}=(say_{i,c,v}:S^*\rightharpoonup Z_i)_{i\in I_c}.
\]

`kappa` and `compose` are derived only by the prefix folds in that section;
they are named model views, not separately fitted whole-word functions. The
surface maps are full model components even though `D-CORE` later proves that
the physical core cannot call them after an internal word has been accepted.

**Definition D-ADMISSIBLE-HISTORY.** `Admissible_c(o,e)` means that `o : O` is
an exact prefix produced by `hist_c` no later than epoch `e`, every sensor frame
came through the sealed `sense_c`, and every action has a causal predecessor.
It contains no evaluator value, `Goal` value, held-out label, future suffix,
private class ID, supplied symbol, answer action, or proxy for any of them.

**Assumption A-CONSTRUCTION-PROVENANCE.** There is a deterministic typed
constructor

\[
  Build_c : (O\times E\times PublicConfig)
  \rightharpoonup (M_{c,v}\times Rcp)
\]

whose domain requires `Admissible_c(o,e)`. The receipt content-binds the exact
design-receipt digest from `DesignEpoch(v)`, history bytes, public
configuration, constructor/source bytes, output model bytes, version, and
freeze epoch `freeze(v)`. It separately binds the bytes or definitions of
`approximately_c`, `pi`, `rho`, `eta`, `extend`, `diamond`, every `hear_i` and
`say_i`, and the derivation identities for `kappa` and `compose`. It also binds
every surface-build receipt defined below. The only data-bearing core
constructor input is the admissible history `o`; `PublicConfig` may contain
frozen types, budgets, hyperparameters, and already frozen surface outputs and
receipts, but no episode data, evaluator values, targets, labels, plans, future
suffixes, or proxies for them. A build receipt that does not descend from the
exact design receipt or repeats a different relation/surface digest is outside
the contract.

**Assumption A-SURFACE-BUILD-PROVENANCE.** `SurfaceTrain_i` denotes a canonical
content-bound inventory of all training objects visible to surface builder
`i`. Each surface pair is produced by a deterministic typed build performed
after its design receipt and before score:

\[
  SurfaceBuild_{c,i}:
  (SurfaceTrain_i\times SurfacePublicConfig_i\times E)
  \rightharpoonup ((hear_{i,c,v},say_{i,c,v})\times Rcp_i).
  \tag{SURFACE-BUILD}
\]

Its receipt binds the exact design receipt, source and toolchain bytes,
pretrained/base-model bytes if any, every training-input object and digest,
training algorithm and randomness, output model/map bytes, version, and freeze
epoch, and proves

\[
  DesignEpoch(v)<SurfaceBuildEpoch_i\le
  BuildOrUpdateEpoch(v)=freeze(v)<ScoreEpoch(v).
  \tag{SURFACE-EPOCH-ORDER}
\]

The maps must remain byte-identical from `SurfaceBuildEpoch_i` through model
freeze and scoring. The held-out surface-test sampler is committed at design
time, but its independent seed and generated test items remain unavailable to
every surface builder and model-construction component until an attested reveal
after the complete `M_{c,v}` is frozen at `BuildOrUpdateEpoch(v)`. Training,
selection, and pilot objects must be lineage-disjoint from the held-out test
objects; their canonical inventories and disjointness witness are bound in the
build and score receipts. A pretrained system whose training inputs cannot be
bound does not satisfy this contract.

After freeze, `hear_i` and `say_i` are closed deterministic maps over their
bound bytes. They may not query an external service, training corpus,
evaluator, score cohort, mutable cache, post-score lookup table, or newly
loaded model. Every runtime resource access is receipted against the frozen
surface model. A post-freeze fit, lookup insertion, retrieval source, or model
replacement invalidates the surface realization.

**Assumption A-FREEZE.** The initial model is frozen at
`BuildOrUpdateEpoch(v)=freeze(v) < ScoreEpoch(v)`. From that point through the
scored cohort, `approximately_c`, `pi`, `rho`, `eta`, `extend`, `diamond`,
`kappa`, `compose`, every `hear_i` and `say_i`, their complete bound resources,
and all relevant receipts are immutable.
A revision creates a new version through the typed update of section 5; it
never mutates version `v` in place. Any model built from an inadmissible history
or after seeing a scored private outcome is outside this contract. Missing or
non-strict `EPOCH-ORDER` invalidates the version.

## 3. Reachability-conditioned causal return

### 3.1 Goals and reachable domains

**Assumption A-GOAL.** The external evaluator defines

\[
  \operatorname{Goal}_{c,v} \subseteq S \times W \times W.
\]

`Goal_{c,v}(s,w,w')` means that, under the world relationship authoritative at
version `v`, the change from `w` to `w'` is appropriate for internal distinction
`s`. `Goal` is used by the scorer only; it is not an input to the agent. It must
exclude at least one reachable terminal world and must distinguish at least two
symbols in a common context. At least one scored goal must require an observable
world change, rather than accepting only the initial world or a no-op.

**Definition D-REACH.**

\[
\begin{aligned}
  \operatorname{Reach}_c(w,w')
    &\iff \exists u : A^*.\,\operatorname{exec}_c(w,u)=w',\\
  \operatorname{CanReturn}_{c,v}(x,o)
    &\iff x\in D_c \land
       \operatorname{Worlds}_c(o)\ne\varnothing \land\\
    &\phantom{\iff}\quad
       \exists u : \operatorname{List.ne}(A).\,
       \forall w\in\operatorname{Worlds}_c(o).\,
       \operatorname{exec}_c(w,u)\text{ is defined and}\\
    &\phantom{\iff\quad\exists u}\quad
       \operatorname{Goal}_{c,v}
         (\pi_{c,v}(x),w,\operatorname{exec}_c(w,u)).
\end{aligned}
\]

The second predicate, not all of `D_c x O`, is the lawful return domain. Its
universal quantifier prevents hidden private-world information from resolving a
public observation alias in the policy's favor.

### 3.2 Closed carrier-to-action map

**Definition D-RHO.** A return policy is a partial map

\[
  \rho_{c,v} : X \times O \rightharpoonup \operatorname{List.ne}(A)
\]

with domain exactly `CanReturn_{c,v}`. Its runtime inputs are `(x,o)`. It does
**not** receive a private world, `s`, `Y`, `Goal`, a target world, an answer,
an enumerated plan, a future observation, or any proxy for those values. The
symbol used by the policy must be recomputed from the live carrier as
`pi_{c,v}(x)` inside the sealed causal path. `A-NONANTICIPATION` is a law of
`rho`, not merely an implementation recommendation.

**Assumption A-RETURN-CORRECT.** If `rho_{c,v}(x,o)=u`, then for every private
world compatible with the same public history,

\[
  \forall w\in\operatorname{Worlds}_c(o).\,
  \operatorname{exec}_c(w,u)\text{ is defined}
  \land
  \operatorname{Goal}_{c,v}
    (\pi_{c,v}(x),w,\operatorname{exec}_c(w,u)).
  \tag{RETURN}
\]

**Assumption A-CLASS-RETURN.** Equivalent carriers produce interventionally
equivalent action consequences at the same world:

\[
  x\approx_c x' \Longrightarrow
  \rho_{c,v}(x,o)
  =
  \rho_{c,v}(x',o)
  \tag{CLASS-RETURN}
\]

whenever either side is defined; `PI-FIBER` makes their lawful domains equal.
Thus class invariance is exact at the action list, not merely at a forgiving
score.

**Assumption A-CAUSAL-USE.** There is a common-world, bidirectionally live pair
`x_0,x_1 in D_c`, a world `w`, and public history `o` with `EndsAt_c(o,w)` such
that

\[
  x_0\not\approx_c x_1,
  \quad CanReturn(x_0,o),\quad CanReturn(x_1,o),
\]

both returns satisfy `RETURN`, and

\[
  eval_c(exec_c(w,\rho(x_0,o)))
  \ne
  eval_c(exec_c(w,\rho(x_1,o))).
  \tag{LIVE-PAIR}
\]

The admissible interventions `x_0 -> x_1` and `x_1 -> x_0` must swap the
corresponding consequences in both directions while leaving `(w,o)` fixed; a
matched intervention within either equivalence class must preserve its action
and consequence. This is the load-bearing causal direction. Text emission
cannot substitute for it.

### 3.3 Partiality is mandatory

If `CanReturn_{c,v}(x,o)` is false, `rho_{c,v}(x,o)` is undefined and the
system must emit a typed `UNREACHABLE_OR_UNAVAILABLE` outcome. It may not
silently return a no-op, a fabricated target, an oracle plan, or an action that
the scorer excuses. A later theorem may prove totality only over an explicitly
restricted reachable subdomain.

## 4. Ordered composition

### 4.1 Word semantics

**Assumption A-WORD.** Each context declares before scoring a nonempty,
non-singleton admitted language

\[
  L_c \subseteq \operatorname{List.ne}(S)
\]

that is closed under nonempty prefixes. There is one preregistered **shared**
nonempty domain `Omega_c subseteq W x O` such that, for every
`(w,o) in Omega_c`, `EndsAt_c(o,w)` and every `q in L_c` is returnable from
`(kappa(q),o)`. `L_c`, `Omega_c`, and the primitive symbols are not selected
from held-out answers.

**Definition D-WORD-GOAL.** Ordered goal composition is recursive:

\[
\begin{aligned}
  \operatorname{GoalWord}_{c,v}([],w,w')
    &\iff w'=w,\\
  \operatorname{GoalWord}_{c,v}(s::q,w,w'')
    &\iff \exists w'.\,\operatorname{Goal}_{c,v}(s,w,w') \land
                         \operatorname{GoalWord}_{c,v}(q,w',w'').
\end{aligned}
\]

Changing list order can therefore change the required intermediate and final
world states.

**Definition D-PRIMITIVE-COMPOSE.** A composition realization supplies exactly
three frozen partial primitives

\[
  \eta_{c,v}:S\rightharpoonup X,
  \quad
  \operatorname{extend}_{c,v}:X\times S\rightharpoonup X,
  \quad
  \diamond_{c,v}:S\times S\rightharpoonup S.
\]

The word maps are **defined**, not fitted, by left prefix folds:

\[
\begin{aligned}
  \kappa([s]) &= \eta(s),
  &\operatorname{compose}([s]) &= s,\\
  \kappa(q\mathbin{+\!+}[s]) &= \operatorname{extend}(\kappa(q),s),
  &\operatorname{compose}(q\mathbin{+\!+}[s])
    &= \operatorname{compose}(q)\diamond s.
\end{aligned}
\tag{PREFIX-FOLD}
\]

For every `q in L_c` and every nonempty prefix `p` of `q`, each primitive call
must be defined and

\[
  \kappa(p)\in D_c,
  \qquad
  \pi_{c,v}(\kappa(p))=\operatorname{compose}_{c,v}(p).
  \tag{PREFIX-BIND}
\]

The ordered intermediate carrier list
`CarrierTrace(q)=[kappa(p) | p is a nonempty prefix of q]` is content-bound in
the execution record.

`PREFIX-FOLD` is a **fold-consistency law only**. It does not, by itself, prove
that the implementations of `eta`, `extend`, or `diamond` are small,
non-enumerative, efficient, or free of a hidden whole-word lookup. A fixed
primitive can encode a factorial table behind a lawful typed interface. No
formal consequence in this document upgrades prefix-fold consistency into a
complexity or non-enumeration theorem.

**Experimental gate E-NONENUMERATION.** A realization may claim experimental
evidence of non-enumerative composition only if, before held-out score words
or their prefixes are drawn, its design and build receipts freeze and
content-bind:

1. the representation grammar, source bytes, state spaces, and complete
   serialized descriptions of the **entire carrier-to-action call graph**
   rooted at `eta`, `extend`, `diamond`, `kappa`, `compose`, `pi`, and `rho`,
   including every transitively reachable helper, library routine, search,
   planner, scorer, candidate generator, and candidate evaluator;
2. every key-value container, graph, cache, index, lookup structure, allocated
   state region, and permitted access path reachable anywhere in that call
   graph;
3. constant precommitted bounds `B_desc`, `B_keys`, and `B_persist` on
   primitive description bytes, keyed entries, and persistent auxiliary state,
   plus explicit multivariate polynomials `B_work(n)`, `B_calls(n)`,
   `B_ops(n)`, and `B_candidates(n)` with frozen degrees and coefficients. For
   input-size vector `n=(ell,h,a)`, they bound transient working bytes, call
   entries, metered primitive operations, and logically distinct candidate
   evaluations from the first symbol/carrier read through the final `rho`
   action output; `ell` is word length, `h` public-history length, and `a` the
   frozen maximum returned-action horizon. On an order-permutation score item
   with `ell >= 3`, `B_candidates(n) < ell!` is additionally required. The
   separately emitted `CarrierTrace` may be linear in `ell`;
4. a disjoint frozen sampler algorithm plus a content commitment to an
   independently generated seed that is unavailable to the constructor and
   primitive author until an attested post-build reveal; the held-out score
   words are generated only after the complete carrier-to-action call graph,
   inventories, and bounds are frozen, and the reveal must open the prior
   commitment; and
5. a frozen deterministic operation-meter grammar and a retained end-to-end
   `OperationTrace` for every scored item. The trace records each call edge,
   loop iteration, primitive arithmetic/logical operation, key access,
   allocation, candidate generation, and candidate evaluation through `rho`,
   with causal parents and cumulative counters checked against all bounds.
   Batched, vectorized, cached, GPU, or library execution must expand the
   candidate counter by the number of logical candidates examined; one host
   call cannot hide `ell!` evaluations.

The three persistent bounds may depend on the fixed symbol alphabet and
declared primitive types, but not on tested word length, `|L_c|`, a permutation
count, or the realized held-out words or prefixes. The four resource functions
may depend only on their declared size vector through the frozen polynomial
formulas; they may not inspect the score cohort. The score cohort must contain
words and prefixes absent from all bound key inventories. Any score-word key,
whole-permutation structure, dense answer graph, streaming or materialized
factorial candidate enumeration, post-freeze allocation beyond the applicable
bounds, missing transitive helper, counter reset/overflow, or unreceipted
operation/access voids the experimental non-enumeration claim. Passing this
gate is still finite experimental evidence, not a theorem of asymptotic
complexity.

### 4.2 Extensional word equivalence

**Definition D-EFFECT-BEHAVIOR.** For a defined execution, let
`worldPath_c(w,u)` be the complete ordered world-state list beginning at `w`
and containing every successor in `trace_c(w,u)`, and let
`sensorPath_c(w,u)=map(sense_c,worldPath_c(w,u))`. Define action aliases at a
fixed world by

\[
  u\approxAction_{c,w}u'
  \iff
  \bigl(worldPath_c(w,u),sensorPath_c(w,u),eval_c(exec_c(w,u))\bigr)
  =
  \bigl(worldPath_c(w,u'),sensorPath_c(w,u'),eval_c(exec_c(w,u'))\bigr).
  \tag{ACTION-ALIAS}
\]

The quotient deliberately ignores action IDs that have identical physical
and sensed effects. If `EndsAt_c(o,w)` and
`CanReturn_{c,v}(kappa(q),o)`, let

\[
\begin{aligned}
  u_q &= \rho_{c,v}(\kappa(q),o),\\
  EffectBehavior_{c,v}(q,w,o)
    &= \bigl(worldPath_c(w,u_q),\ sensorPath_c(w,u_q),\
       eval_c(exec_c(w,u_q))\bigr).
\end{aligned}
\]

Neither the action list nor the action-labelled history is a component of
`EffectBehavior`; different actuator names for the same causal trajectory are
one behavior.

**Definition D-WORD-EQUIV.** Word equivalence is extensional:

\[
  q\equivWord_{c,v} r
  \iff
  \forall(w,o)\in \Omega_c.\,
    EffectBehavior(q,w,o)=EffectBehavior(r,w,o).
  \tag{WORD-EXT}
\]

Thus equivalence is tied to the same-world physical-state trajectory, public
sensor trajectory, and private scored consequence, modulo action aliases. It
is not a free label relation. A realization must prove that `WORD-EXT` is an
equivalence relation on its exact `L_c`; the shared nonempty `Omega_c` prevents
empty- or disjoint-domain equivalence.

**Assumption A-COMPOSE-FAITHFUL.** For admitted words,

\[
  \operatorname{compose}_{c,v}(q)=\operatorname{compose}_{c,v}(r)
  \quad\Longleftrightarrow\quad q\equivWord_{c,v} r.
  \tag{COMPOSE-FIBER}
\]

There must be a load-bearing order witness `s,t` with

\[
\begin{gathered}
  [s,t]\in L_c,\quad [t,s]\in L_c,\\
  \exists(w,o)\in \Omega_c.\,
  EffectBehavior([s,t],w,o)\ne EffectBehavior([t,s],w,o).
\end{gathered}
  \tag{ORDER-WITNESS}
\]

Both directions must independently satisfy their ordered goals from that same
world. The inequality must be witnessed by a different world-state path,
public sensor path, or private consequence; different action labels alone do
not count. This is a behaviorally noncommutative reachable witness modulo
`ACTION-ALIAS`, not merely two different encodings. Consequently the composed
symbols and carrier classes differ. Replacing lists by sets, sorted lists,
bags, or commutative summaries violates the contract.

### 4.3 Goal and return bridge

**Assumption A-GOAL-BRIDGE.** For every `q in L_c` and all `w,w'`:

\[
  Goal_{c,v}(compose_{c,v}(q),w,w')
  \quad\Longleftrightarrow\quad
  GoalWord_{c,v}(q,w,w').
  \tag{GOAL-BRIDGE}
\]

Consequently the return domains must also agree:

\[
  CanReturn_{c,v}(\kappa(q),o)
  \Longleftrightarrow
  Worlds_c(o)\ne\varnothing\ \land
  \exists u:\operatorname{List.ne}(A).\,
  \forall w\in Worlds_c(o).\,
  exec_c(w,u)\text{ is defined}\ \land
  GoalWord_{c,v}(q,w,exec_c(w,u)).
  \tag{RETURN-DOMAIN-BRIDGE}
\]

All displayed executions are required to be defined.

**Assumption A-COMPOSE-RETURN.** For `q in L_c`, return from the live carrier
`kappa(q)` executes an action list whose terminal world satisfies
`GoalWord_{c,v}(q,w,w')` for every world compatible with the same public history,
whenever that ordered goal is reachable. Neither
`kappa` nor `compose` may receive anything beyond the legitimate observed
component word `q`; in particular they receive no answer action sequence,
target outcome, scored ordering, or enumerated candidate-plan table. `rho`
receives only the resulting live carrier and public history. Supplying `q` as the
task observation is not itself leakage; supplying the output plan is.

## 5. Revision and noninterference

Let `v < v'` be consecutive authoritative versions. The physical equivalence
relation, world dynamics, and complete frozen surface family remain fixed
during the comparison; changing any of them is a new contract instance or a
separate surface-substitution test, not a revision proof. The externally
authoritative relationship may change from `Goal_{c,v}` to `Goal_{c,v'}`;
neither goal is an update input.

**Definition D-CLASS-VIEW.** `ClassView_{c,v}(q)` is the exact extensional
tuple consisting of:

1. the graph of `pi_{c,v}` on every representative of `q`;
2. the domain and action-list graph of `rho_{c,v}` on every
   `(x,o) in q x O`;
3. the graph of `extend_{c,v}` on every `(x,s) in q x S`;
4. the graph of `diamond_{c,v}` whose left input is the symbol of `q`;
5. the graph entries of `eta_{c,v}` whose result lies in `q`.

Equality means exact equality of domains and outputs, not score equivalence.

**Definition D-DELTA-SUPPORT.** The exact changed support is

\[
  \Delta_{c,v,v'}=
  \{q\in Q_c\mid ClassView_{c,v}(q)\ne ClassView_{c,v'}(q)\}.
\]

**Definition D-REVISION-BUDGET.** Every scored revision instance has a finite
exact quotient `Q_c` of size `N_c >= 4`. At `DesignEpoch(v')`, before update or
score outputs exist, the design receipt freezes:

1. an integer cardinality cap `K_c` with `1 <= K_c < N_c`;
2. a protected fraction `gamma_c` with `0 < gamma_c <= 1`;
3. a partition `Partition_c` of `Q_c` into frozen nonempty strata, each of
   cardinality at least two, and an anti-concentration fraction
   `0 < alpha_c < 1`;
4. weights `weight_c : Q_c -> real_positive`, a global lower bound
   `w_min,c > 0`, and a weighted budget `0 < B_revision < 1`, satisfying

   \[
     \sum_{q\in Q_c}weight_c(q)=1,
     \qquad
     \forall q\in Q_c.\ weight_c(q)\ge w_{min,c};
     \tag{WEIGHT-NORMALIZATION}
   \]
5. two witness subsets proving that neither numerical cap is implied by the
   other while all remaining protected-fraction and stratum conditions hold:

   \[
   \begin{aligned}
     &1\le |R_{card}|\le K_c,\quad cost_c(R_{card})>B_{revision},\\
     &cost_c(R_{weight})\le B_{revision},\quad |R_{weight}|>K_c.
   \end{aligned}
   \tag{BUDGET-INDEPENDENCE}
   \]

Here `cost_c(R)=sum(q in R,weight_c(q))`. The design receipt binds the complete
class inventory, partition, weights, lower bound, all budgets, and both witness
subsets. This prevents zero-weight edits, favorable post-update metrics, and a
weighted or cardinality limit that is decorative because the other silently
implies it.

**Definition D-UPDATE.** A typed public mismatch receipt contains an adjacent
public-history prefix, the organism's frozen prediction or expected public
predicate, the action actually taken, the next sealed sensor frame, and causal
parents. It contains no private evaluator value, corrected class ID, target
symbol, desired action, or scorer verdict. Revision uses the deterministic
partial update

\[
  Update_c : M_{c,v}\times O\times Mismatch
  \rightharpoonup M_{c,v'}\times Rcp.
  \tag{UPDATE}
\]

Its domain requires an admissible history ending in that mismatch, and its
receipt content-binds the exact `DesignEpoch(v')` receipt, input
model/history/mismatch, update source bytes, output model, exact delta support,
cardinality and weighted costs, protected fraction, per-stratum counts, new
version, and new freeze epoch. The receipt is invalid unless it proves
`DesignEpoch(v') < BuildOrUpdateEpoch(v')=freeze(v') < ScoreEpoch(v')` and
descends from the frozen design receipt.

**Assumption A-REVISION-SUPPORT.** The update must satisfy

\[
\begin{gathered}
  R_{c,v,v'} = \Delta_{c,v,v'},\qquad
  1\le |R_{c,v,v'}|\le K_c,\qquad
  cost_c(R_{c,v,v'})\le B_{revision},\\
  \frac{|Q_c\setminus R_{c,v,v'}|}{N_c}\ge\gamma_c,\qquad
  \forall G\in Partition_c.\quad
  \frac{|R_{c,v,v'}\cap G|}{|G|}\le\alpha_c.
\end{gathered}
  \tag{DELTA-EXACT}
\]

The update code, admissible inputs, weights, partition, all budgets, next
relationship, and scoring allocation are frozen before `UPDATE` runs and are
blind to its outputs. The realized `R` is computed from the public mismatch
history; it is not declared by an author or supplied by the evaluator. The
first changed byte in `M_{c,v'}` must causally descend from the mismatch
receipt.

**Assumption A-REVISION-LOCAL.** For every class `q notin R`, exact
`ClassView` equality preserves every nonchanged class, not only sampled points.
In particular, for every representative `x in q` and public history `o`:

1. `pi_{c,v'}(x) = pi_{c,v}(x)`;
2. `rho_{c,v'}(x,o) = rho_{c,v}(x,o)`, including definedness;
3. serializing and restarting version `v'` preserves those equalities.

If every prefix carrier class of an admitted word lies outside `R`, its
`CarrierTrace`, composed symbol, return action list, and `EffectBehavior` must
also be identical across `v` and `v'`.

**Assumption A-REVISION-EFFECTIVE.** At least one `q in R` has a representative
`x`, a frozen `(w,o)` with `EndsAt_c(o,w)`, and both versioned returns defined,
such that the old and new action traces differ, the new trace satisfies the
post-update external `Goal_{c,v'}`, and the old trace does not satisfy that new
goal. `A-RETURN-CORRECT` separately binds the old trace to `Goal_{c,v}`. The
evaluator checks the comparison only after `v'` is frozen. Merely changing a
label, metadata, or unused code does not qualify.

**Assumption A-AUTHORITY.** At runtime the active mapping is selected by a
monotone authority rule, such as maximal valid `V`; stale versions remain
auditable but cannot win after restart. Removing this rule must permit a
precommitted stale-resurfacing control to fail.

**Assumption A-REVISION-PROVENANCE.** The new mapping is learned from witnessed
public action consequences through `UPDATE`. The changed target, class ID,
corrected label, scorer truth, or post-outcome answer is not supplied to the
learner. If a teacher is used, the result is supervised relabeling and does not
satisfy this clause. Version `v'` is frozen before its evaluation and version
`v` remains byte-preserved.

These conditions define **revision noninterference**: a change must be real on
at least one computed class and absent outside the exact computed support.

## 6. Surface-language substitution

Fix the same substrate state `x`, public history `o`, compatible world `w`, core maps
`(approximately, pi, rho, kappa, compose)`, bridge parameters, revision
version, and scheduler. Only the surface interface may change.

For each preregistered surface `i in I_c`, recall the frozen model components

\[
  hear_{i,c,v} : Z_i \rightharpoonup S^*,
  \qquad
  say_{i,c,v} : S^* \rightharpoonup Z_i.
\]

Every occurrence of `hear_i` or `say_i` below abbreviates those exact
versioned bytes. The surface substitution comparison begins only after both
maps have passed `SURFACE-BUILD`, frozen, and had their held-out test objects
revealed; no lookup or fitting is permitted during the comparison.

**Assumption A-SURFACE-COMPETENT.** The preregistered surface-test language is
not an arbitrary or empty slice. It satisfies

\[
  \varnothing\ne L_{surface}\subseteq L_c
\]

and contains `[s]`, `[t]`, `[s,t]`, and `[t,s]` for the exact frozen
`ORDER-WITNESS`. It also contains words `q_0,q_1` whose final carrier classes
equal the two classes of the frozen `LIVE-PAIR` witness:

\[
  \kappa(q_0)\approx_c x_0,
  \qquad
  \kappa(q_1)\approx_c x_1.
  \tag{SURFACE-LIVE-LINK}
\]

Every word in `L_surface` remains returnable over the same shared `Omega_c` by
`A-WORD`. Thus the surface test is linked to both the live causal carrier
classes and the order-sensitive composition classes. On this common language,
each interface is a partial retraction:

\[
  hear_i(say_i(q)) = q
  \quad\text{for every }q\in L_{surface}.
  \tag{SURFACE-RETRACTION}
\]

This establishes only interface competence, not grounding.

**Definition D-CORE.** `CoreRun_c(x,o,q)` is the carrier/world trajectory
computed from the internal word `q`. Its implementation may call `pi`, `rho`,
`kappa`, and `compose`, but cannot call `hear_i`, `say_i`, surface-model hidden
states, or surface text after `q` has been accepted.

**Assumption A-SURFACE-INVARIANT.** If two competent surface inputs decode to
the same internal word, then with the fixed core named above:

\[
  hear_i(z_i)=q=hear_j(z_j)
  \Longrightarrow
  CoreRun_c(x,o,q)_i = CoreRun_c(x,o,q)_j
  \tag{SURFACE-INVARIANCE}
\]

for internal carrier trajectory, selected action IDs, and world consequences.
Rendered utterances may differ. The subscript records the experimental arm,
not an allowed dependence of `CoreRun` on the surface.

**Assumption A-SURFACE-REMOVABLE.** A nonlinguistic typed input can provide the
same internal word and preserve the grounded world-action behavior with every
surface model disabled. This is the contract-level form of
`ABLATION-LANGUAGE-REMOVABLE`; it does not satisfy that architecture gate.

A model-swap result is void if either surface has direct access to the world
answer, target action, evaluator, archive truth, or a task-solving channel
outside `hear/say`.

## 7. Conditional consequences

The following are theorem targets, not current-system findings.

### C1. Abstraction descends to the quotient

From `A-EQUIV` and `PI-FIBER`, there is a unique injective map
`piBar_{c,v} : Q_c -> S` on used symbols with
`piBar([x]_c)=pi(x)`. Therefore the symbol does not depend on the chosen
physical representative.

### C2. Return is class invariant on its reachable domain

From `A-RETURN-CORRECT` and `A-CLASS-RETURN`, equivalent admissible carriers
produce the same action list and relevant interventional consequence from the
same public history whenever return is defined. No conclusion is available on
unreachable pairs.

### C3. Ordered composition cannot collapse to a commutative summary

From `PREFIX-FOLD`, `COMPOSE-FIBER`, and the common-world effect-level
`ORDER-WITNESS`,
`compose([s,t]) != compose([t,s])`, and hence
`kappa([s,t])` and `kappa([t,s])` occupy different carrier classes.
This conclusion is about order-sensitive semantics modulo action aliases; it
does not establish an implementation-complexity bound.

### C4. Revision preserves protected classes

From `DELTA-EXACT` and `A-REVISION-LOCAL`, every `ClassView` outside `R` is
exactly version-invariant, including after restart, and its protected words
retain identical prefix carriers and behavior. From `A-REVISION-EFFECTIVE`,
the result is not the identity update.

### C5. Competent surface replacement is behaviorally transparent

From `SURFACE-RETRACTION`, `D-CORE`, and `SURFACE-INVARIANCE`, replacing one
competent surface with another can change wording but not the fixed core's
carrier trajectory, action selection, or world consequence for the same
internal word.

None of C1-C5 proves that any present adapter, carrier, language model, or
experiment meets its premises.

## 8. Realization obligations

Every future realization must discharge all applicable obligations below with
exact source, protocol, and causal custody.

### 8.1 Formal obligations

- `RO-F1`: instantiate all types and prove `approximately_c` is reflexive,
  symmetric, and transitive on the exact `D_c`; prove the bound decision
  algorithm decides that exact relation and has no `pi`, model, evaluator, or
  score input.
- `RO-F2`: prove `PI-FIBER`, including both invariance and discrimination.
- `RO-F3`: prove `rho` is undefined exactly outside `CanReturn`; never totalize
  with an arbitrary default, and prove it is a nonanticipatory map of exactly
  `(X,O)`.
- `RO-F4`: prove deterministic `RETURN` and exact `CLASS-RETURN` only on the
  reachable public-history domain, including all private worlds aliased by one
  observation.
- `RO-F5`: prove `exec`, `GoalWord`, `kappa`, and `compose` satisfy the fixed
  prefix-fold equations, bind every intermediate carrier, quotient action
  aliases by `ACTION-ALIAS`, and establish an `ORDER-WITNESS` that changes a
  world-state path, public sensor path, or private consequence.
- `RO-F6`: prove `WORD-EXT`, `COMPOSE-FIBER`, `GOAL-BRIDGE`, and
  `RETURN-DOMAIN-BRIDGE`. This proves fold consistency and behavioral
  extensionality only; it makes no formal non-enumeration or complexity claim.
- `RO-F7`: prove `DELTA-EXACT`, `WEIGHT-NORMALIZATION`,
  `BUDGET-INDEPENDENCE`, the cardinality cap, protected fraction,
  anti-concentration on every stratum, exact noninterference outside support,
  and a load-bearing change inside it.
- `RO-F8`: prove the core transition function is parametric in, or independent
  of, the surface implementation once the internal word is fixed.
- `RO-F9`: prove constructor and updater outputs are content-bound to admissible
  public causal histories, exact design receipts, and strict ordered design,
  build/update, and score epochs, with immutable relation and surface-map
  identities and no evaluator/private input.
- `RO-F10`: prove `L_surface` is a nonempty subset of `L_c`, contains the
  frozen order witness in both directions, links to both frozen `LIVE-PAIR`
  carrier classes, and is returnable on the same `Omega_c`.

### 8.2 Experimental obligations

- `RO-E1`: freeze domains, nuisance transformations, equivalence witnesses,
  the exact `approximately_c` relation/algorithm bytes and digest, goals,
  reachability rules, languages, `Omega_c`, task/world primitives, primitive
  composition operations, surface family/build protocol/training split and
  test domain, construction receipts, every revision budget and partition,
  and extensional word rules at `DesignEpoch`, blind to model outputs and
  before build/update or held-out outcomes exist; verify strict `EPOCH-ORDER`
  and repeated relation digest from receipts.
- `RO-E2`: trace sealed public history, the live carrier, abstraction, action
  selection, world intervention, and returned observation; retain every causal
  parent and demonstrate that `rho` reads only `(x,o)`.
- `RO-E3`: compare intact return against no-return, action substitution,
  carrier corruption, cue-only, text-only, frozen-random bridge, shuffled
  word/experience, and equal-capacity ungrounded-latent controls.
- `RO-E4`: make at least two actions and at least two consequences available;
  establish `LIVE-PAIR` from one common `(w,o)` in both carrier-swap directions,
  show that controls can win, and show that the evaluator rejects some
  reachable outcomes.
- `RO-E5`: test held-out nuisance invariance and held-out action-relevant
  discrimination on disjoint data.
- `RO-E6`: test at least one unreachable carrier/public-history pair and one
  public-history alias over private worlds; require a typed refusal rather than
  a fabricated or privately informed action.
- `RO-E7`: test unseen ordered input words without supplied answer order,
  answer-conditioned search, or unbound intermediate prefix carriers. For any
  non-enumeration claim, execute `E-NONENUMERATION`: bind the complete
  transitive carrier-to-action call graph through `rho` and all reachable
  storage/key inventories before a disjoint held-out word draw, keep the
  committed draw seed unavailable until an attested post-build reveal, enforce
  `B_desc`, `B_keys`, `B_persist`, `B_work`, `B_calls`, `B_ops`, and
  `B_candidates`, and retain the full scored `OperationTrace`. A prefix API or
  host-call counter alone is insufficient; streaming `ell!` enumeration must
  fail the candidate and operation budgets.
- `RO-E8`: test revision, nonrevision twin, authority ablation, restart, and
  exact unrelated-class preservation from the same pre-revision checkpoint;
  recompute the full delta support, cardinality, normalized weighted cost,
  protected fraction, and per-stratum concentration from model bytes; exercise
  both `BUDGET-INDEPENDENCE` witnesses before update.
- `RO-E9`: swap two independently competent frozen surfaces while holding the
  exact core fixed, then remove both surfaces and retain a nonlinguistic action
  test.
- `RO-E10`: corrupt the claimed physical carrier after all surface inputs are
  sealed; grounded behavior must collapse toward a preregistered null while a
  matched nuisance corruption does not.
- `RO-E11`: substitute evaluator values, hidden world aliases, and future
  history suffixes while holding `(x,o)` fixed; model bytes and selected actions
  must remain identical.
- `RO-E12`: substitute action IDs with effect aliases and require the word
  witness to survive only when the world-state path, public sensor path, or
  private consequence changes; action-name differences alone must collapse.
- `RO-E13`: reproduce every surface build from its bound source, base-model,
  training-input, randomness, and toolchain identities; verify byte/item-level
  held-out separation and strict design/build/score ancestry; then attempt
  post-freeze corpus lookup, cache insertion, external retrieval, model swap,
  and held-out-assisted fitting, each of which must invalidate the surface arm.

## 9. Degeneracy register

Every listed row is a fatal contract failure: it makes a claimed realization
vacuous or misclassified.

| ID | Degeneracy | Why it is not grounding | Required exclusion |
|---|---|---|---|
| `DG-01` | `D_c` is empty | every universal law is vacuous | witnessed admissible scored states |
| `DG-02` | `S_use` is empty or singleton | no discrimination | two action-relevant classes/symbols |
| `DG-03` | `approximately_c` is equality only | memorization masquerades as abstraction | distinct-state abstraction witness |
| `DG-04` | `approximately_c` is universal | all distinctions collapse | discrimination witness |
| `DG-05` | `pi` is constant, lookup-only, or fitted on held-out truth | labels are supplied or trivial | frozen unsupervised/causal construction and held-out fibers |
| `DG-06` | nuisance set contains only identity | invariance is untested | distinct held-out nuisance pairs |
| `DG-07` | nuisance relation erases action-relevant contrasts | invariance is bought by collapsing meaning | frozen positive and negative pairs |
| `DG-08` | `Goal` accepts every terminal state or no terminal state | return correctness is automatic or impossible | positive and negative reachable outcomes |
| `DG-09` | `rho` is totalized with defaults | impossible states are hidden | exact partial domain and typed refusal |
| `DG-10` | return gets private `w`, `s`, `Y`, `Goal`, target state, answer, plan, or proxy as input | the action is supplied | runtime signature `(x,o)` plus decoy substitutions |
| `DG-11` | no-op or any action passes | causal return is decorative | action substitution and consequence tests |
| `DG-12` | cycle consistency overwrites a carrier code | code return replaces world transformation | external world consequence primary |
| `DG-13` | carrier corruption leaves behavior intact | physical substrate is decorative | `RO-E10` |
| `DG-14` | `L_c` is empty, singleton-only, or contains no order contrast | composition law is vacuous | `ORDER-WITNESS` |
| `DG-15` | composition sorts, bags, or violates the declared prefix-fold equations | order is erased or the formal model is not the implementation | exact prefix-fold proof and bound intermediate carriers |
| `DG-16` | revision support is empty | identity update passes | inside-support change witness |
| `DG-17` | revision support is all classes | noninterference has no protected case | proper nonempty support |
| `DG-18` | revision edits a label but not behavior | no operational correction | consequence change and authority ablation |
| `DG-19` | corrected class/label is taught directly | supervised relabeling | consequence-only revision provenance |
| `DG-20` | stale version can win after restart | revision is not authoritative | monotone authority and resurfacing control |
| `DG-21` | two surfaces are identical aliases | portability is untested | independent interfaces with distinct bytes |
| `DG-22` | surface model solves the task | fixed-core invariance is vacuous | sealed interface and language-disabled arm |
| `DG-23` | core state or bridge changes during model swap | attribution is lost | byte-identity checks |
| `DG-24` | equality is asserted only on emitted text | wording replaces grounded behavior | carrier/action/world outcomes primary |
| `DG-25` | reachable witness exists only in an oracle or inaccessible action set | formal reachability is not agent reachability | executable traced witness under agent action budget |
| `DG-26` | policy distinguishes hidden worlds that share one public history | private state leaks through an undeclared proxy | universal `Worlds(o)` return law and alias test |
| `DG-27` | current-system evidence is required as a premise | the generic contract becomes circular | contract truth independent of current realization |
| `DG-28` | `pi`, `rho`, or composition lacks the strict design/build-or-update/score epoch chain | fitted or post-outcome machinery can masquerade as fixed | `D-EPOCH-ORDER`, exact design-receipt ancestry, and `A-FREEZE` |
| `DG-29` | public sensor contains evaluator truth, target, future state, or recoverable proxy | sealed observation supplies the answer | sensor-field audit and decoy substitution |
| `DG-30` | `equivWord` is declared from labels rather than behavior | composition fibers inherit the answer | `WORD-EXT` on common live worlds |
| `DG-31` | ordered encodings or action labels differ but their world paths, public sensor paths, and private consequences alias | noncommutativity is decorative | `ACTION-ALIAS` quotient and effect-level `ORDER-WITNESS` |
| `DG-32` | `Goal(compose(q))` and `GoalWord(q)` disagree | symbolic and sequential success can silently diverge | `GOAL-BRIDGE` iff law |
| `DG-33` | revision checks only sampled representatives | unrelated states may drift outside the audit | exact `ClassView` delta support |
| `DG-34` | update consumes author-declared class support or private correction | locality and revision are supplied | typed public-history `UPDATE` plus recomputed delta |
| `DG-35` | locality cost assigns zero to changed classes, is unnormalized, lacks a global lower bound, or is chosen after update | every revision can be made artificially cheap | frozen `WEIGHT-NORMALIZATION` and exact support |
| `DG-36` | a prefix-shaped primitive or `rho` hides a whole-word table, score-word key, or streaming/materialized factorial candidate sweep | interface/call counts are mistaken for non-enumeration | complete carrier-to-action `OperationTrace`, polynomial operation budget, subfactorial candidate budget, and claim narrowed to finite evidence |
| `DG-37` | the weighted cap is implied by the cardinality cap, or vice versa | one advertised locality limit is decorative | frozen `BUDGET-INDEPENDENCE` witnesses |
| `DG-38` | revision has no cardinality cap, protected fraction, or per-stratum anti-concentration | a concentrated or nearly global rewrite passes as local | `K_c`, `gamma_c`, `alpha_c`, and frozen partition checks |
| `DG-39` | `L_surface` is empty, disjoint from the live carrier classes, or omits either ordered witness | surface replacement is tested on irrelevant symbols | `SURFACE-LIVE-LINK` and explicit witness membership |
| `DG-40` | `Goal`, `L_c`, `Omega_c`, task primitives, budgets, or verdicts are selected after model outputs exist | task design can overfit the realization | blind `DesignEpoch` receipt strictly before build/update and score |
| `DG-41` | update or build receipt does not descend from the exact design receipt | a valid-looking later object can change the frozen problem | content-bound receipt ancestry |
| `DG-42` | `approximately_c` is built or selected from `pi`, model output, pilot, evaluator, or score evidence | the abstraction target is supplied after seeing the representation | exact pre-model relation/algorithm bytes and repeated digest across design, build, and score |
| `DG-43` | `hear_i` or `say_i` is trained, fitted, replaced, or augmented by lookup after freeze, or its training overlaps held-out surface objects | surface competence can be post-score memorization | `SURFACE-BUILD`, strict held-out lineage separation, immutable model bytes, and runtime access receipts |

## 10. Preserved nine adversarial attacks

The intake's nine attacks are preserved verbatim in substance. Each remains a
hard proof or experiment obligation; none is declared closed here.

1. **Supplied symbol.** Supplying `s` to `a(s,x)` may hand the system the
   answer. `D-RHO` therefore admits only `(x,o)`, `A-SENSE` seals `o`, and
   `RO-E2` must show the internal symbol is derived from the live carrier.
2. **Overwrite-only return.** `pi(a(s,x))=s` may pass by overwriting a code
   rather than performing the intended world transformation. `RETURN` and
   `RO-E3` score external world consequences, not code reconstruction.
3. **Ground-truth abstraction.** Ground-truth labels may secretly define the
   equivalence relation. `A-EQUIV`, `A-PI`, `A-CONSTRUCTION-PROVENANCE`, and
   `RO-E1` require exact pre-model relation/algorithm bytes and digest,
   independent construction, pre-outcome model construction, and held-out
   fibers.
4. **Language-model task solving.** L0 may solve the task independently, making
   portability vacuous. `D-MODEL`, `SURFACE-BUILD`, `A-FREEZE`, `D-CORE`,
   `A-SURFACE-REMOVABLE`, `RO-E9`, and `RO-E13` bind, freeze, audit, and remove
   the language surface.
5. **Trivial autoencoder.** Cycle consistency may be only a trivial
   autoencoder. `A-CAUSAL-USE` and `RO-E3` require interventionally changed
   world behavior.
6. **Enumerated-plan leakage.** Unseen composition may leak through enumerated
   plans or answer-conditioned ordering. `A-COMPOSE-RETURN` permits only the
   legitimate observed component word and forbids the answer plan.
   `PREFIX-FOLD` proves consistency but cannot exclude a table hidden inside a
   primitive; `RO-E7` therefore requires held-out ordered words and the
   separately receipted `E-NONENUMERATION` resource gate over the complete
   carrier-to-action call graph, actual operations, and candidate evaluations
   before any non-enumeration claim.
7. **Supervised revision.** Revision may be supervised relabeling instead of
   learning from consequences. `D-UPDATE`, `A-REVISION-PROVENANCE`, and
   `RO-E8` require public-history-derived change, exact delta support, and a
   no-change twin.
8. **Decorative carrier.** Carrier corruption must collapse grounded behavior
   or the physical substrate is decorative. `A-CAUSAL-USE` and `RO-E10` make
   this load-bearing.
9. **Hidden impossibility.** Reachability may be partial; forcing a total action
   map can hide impossible states. `D-REACH`, `D-RHO`, section 3.3, and
   `RO-E6` require exact public-history partiality, private-world alias safety,
   and a typed refusal.

## 11. Architecture correspondence without credit

The contract may later constrain `BINDING`, `LANGUAGE`, `LEARNING`,
`RETENTION`, `SEPARATION`, `WIRE`, and `WORLD`. It is compatible with the
architecture's removable-language path and the single MOUTH-owned world
actuator route, but it neither modifies those objects nor demonstrates their
integration.

Current evidence is context, not premise or credit. In particular:

- historical routing results include negative and instrument-limited outcomes;
- the repaired two-carrier composition reports remain development-tier and
  non-integrated;
- the latest bounded sparse K write localized an absent content-specific
  write signal for its exact geometry;
- none of those facts is needed for this conditional contract to be coherent,
  and none is promoted by this document.

NPD depth theorems provide no semantic realization, no identification with
organ `N2`, and no shortcut through the obligations above.

## 12. Known residual scope

This v1 deliberately leaves five matters outside its conditional theorem
surface:

1. `Goal_{c,v}`, `L_c`, and `Omega_c` are evaluator/task-design primitives. They can
   smuggle semantics into the premises unless a realization freezes them
   independently and proves they are unavailable to the organism. `equivWord`
   is now extensional rather than declared, but its behavior still depends on
   those frozen primitives. The contract exposes this risk; it does not solve
   it abstractly.
2. Revision holds `approximately_c` fixed. It covers changed action
   associations within an existing ontology, not splitting, merging, or
   inventing equivalence classes. Ontology revision needs a later contract.
3. V1 is deterministic. A stochastic world, sensor, policy, learner, or update
   is not an implementation of this object; it needs a later contract with
   typed kernels, measurability, filtrations, and distributional laws.
4. The formal contract says nothing about whether `pi`, `rho`, or revision is
   computable, learnable, efficient, local, or physically realizable, and
   `PREFIX-FOLD` proves no complexity bound. `E-NONENUMERATION` can provide
   finite receipted experimental evidence against hidden tables for one
   realization; it is not an asymptotic theorem.
5. `PI-FIBER` chooses one canonical internal symbol per physical class. Surface
   synonyms belong in `hear/say`; a theory allowing multiple synonymous core
   symbols would need a second equivalence relation on `S`.

These are scope limits, not permission to weaken the nine attacks. A newly
found vacuity must be added by a versioned amendment before implementation or
experiment work proceeds.

## 13. Stop and review rule

This v1 object must receive a genuinely fresh formal-contract review before
any Lean implementation or grounded-symbol experiment builder is registered.
The reviewer is invited to construct countermodels for every assumption,
especially a supplied-symbol policy, an overwrite-only cycle, a totalized
unreachable state, an order-collapsing composer, an all-class revision, a
surface model that secretly solves the task, and a carrier-independent action
head. The rereview must also attack evaluator proxies in `O`, post-outcome
construction, whole-word tables hidden behind the prefix API, vacuous or
nonextensional word equivalence, a missing goal bridge, sampled-only revision
support, and a policy that distinguishes private worlds sharing one `o`.
It must additionally try to: hide a factorial table inside a fixed primitive
while satisfying every fold equation; distinguish only two aliased action
names; concentrate a revision under favorable or mutually implied budgets;
choose an empty or carrier-disjoint `L_surface`; and select goals, languages,
task primitives, or scoring allocation after seeing model outputs. Those five
countermodels are not closed by prose assertions: each is assigned the formal
or experimental mechanism above.

A review PASS would mean only that this conditional contract is coherent and
nonvacuous under its explicit premises. It would grant no scientific credit,
execution authority, implementation authority, integration status, or Living
Mind rung conclusion.

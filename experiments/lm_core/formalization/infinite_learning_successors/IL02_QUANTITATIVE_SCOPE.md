# IL-02 proposal: explicit finite-prefix completion tails

2026-09-05 UTC. Scoped mathematical proposal, conditional on IL-01 source
qualification and adoption. This is not an executable contract, preregistration,
registered Work, proof, hypothesis synthesis, or grant of credit. Architecture
assignment is explicitly unassigned.

## Object, dependency, and claim

Keep the unchanged Phase51 square-chain process, physical rates, marked clocks,
observed-mask CLR actuator, and deterministic initial domain `GoodAt 0 s0`.
The proposed result is a quantitative probability bound for completing a
prescribed finite prefix. It does not define behavioral competence.

Planning base: canonical main `d6eb939b186da348068da46d23cbc1dfa99cd90e`.
The pending IL-01 owner is
`Foundation/Rung0_Substrate/SquareChainLearningLiveness.lean`, 967 lines,
SHA-256 `251e5199bf947c43a736c4479ba35fc89832bd9d3c8c0357a1f153854b64428e`.
The inspected candidate was frozen in
`/private/tmp/foundation-il01-authoring.JYvSE1/worktree/`; it is not adopted
into this planning worktree. Its combined audit had failed at the verifier's
rooted `Lean.MetaM` alias. Compilation reports for six groups do not turn that
failed combined check into acceptance. Verifier repair and exact-source
qualification remain a separate boundary; this document does not replace them.

The authoritative direction is
[`RSCH-cde8c2cc8c0a75add921`](../../../../program/research_backlog/RSCH-cde8c2cc8c0a75add921.json),
especially success criteria 38-40 by source line, and the
[infinite-learning roadmap](../../../../docs/intake/INFINITE_LEARNING_2026-09-04/README.md).
`LMHYP-0040` has a qualitative IL-01 ceiling. A quantitative theorem requires
its own subsequently scoped hypothesis and execution contract; this proposal
creates neither. IL-02 and IL-03 are navigation labels, not native Work IDs.

## Constants and probability types

Use these abbreviations only for existing definitions:

```text
mu    = clockMeasure columnClockRate clockSlabWidth
P     = infinitePhysicalProcess
kappa = (columnClockRate : Real)
Delta = (clockSlabWidth : Real)
alpha = witnessAcceptance = rateLower / rateUpper
lambda = kappa * Delta
```

`kappa = 4 * rateUpper`, `Delta = 1 / (1 + kappa)`, and
`0 < alpha <= 1`. Consequently `0 < lambda < 1`. These constants are fixed by
the inherited law, including its fixed substrate constants and quarter-grid
resolution. Displaying their dependence is not a theorem for arbitrarily
chosen physical parameters.

For square `k` and trial `j`, let `E(k,j) = forcingEvent k j`. Define

```text
pE(k) : ENNReal = mu (E(k,0))
pR(k) : Real   = (lambda * alpha / 4)^84
                 * exp (-84 * lambda * (k + 4))
```

The primary measure identities and inequalities use `ENNReal` (`Real >= 0`
with infinity), as does Lean's measure API. Required bridges are
`pE(k) = ENNReal.ofReal (pR(k))`, `0 < pR(k) < 1`, and
`0 < pE(k) < 1`. Thus `1 - pE(k)` is the usual nonnegative complement mass,
despite ENNReal subtraction being truncated. A real presentation uses
`(mu A).toReal`; conversion must retain finiteness, nonnegativity, finite-sum,
power, and subtraction side conditions. Do not silently mix these types.

## First obligation: compute the actual event mass

The IL-01 event occupies 84 consecutive existing slabs. In every slab,
columns `0` through `k+3` are constrained. Exactly one designated cell has
one ring, the prescribed label in `Fin 4`, a time in `(0,Delta]`, and a
thinning mark at most `alpha`. Each other constrained cell has zero rings.
More distant columns are unrestricted.

For the actual Poisson mean `lambda`, a zero-ring cell has mass
`exp(-lambda)`. A designated cell has mass
`lambda * exp(-lambda) * (alpha/4)`: the time interval has mass one, the label
has mass one quarter, and the independent unit mark interval has mass alpha.
There are 84 designated cells and `84*(k+3)` zero-ring cells. Therefore the
candidate exact identity is

```text
mu (E(k,j))
  = ofReal ((lambda * exp(-lambda) * alpha/4)^84
             * exp(-lambda)^(84*(k+3)))
  = ofReal (pR(k)).
```

Use the already defined finite product and genuine count/mark law, not an
assumed success probability or independence of counts alone. The closed form
also gives `pR(k+1) = pR(k) * exp(-84*lambda)`, so these particular forcing
probabilities decrease with task index. This does not show that the actual
learner's optimal or typical completion speed decreases at that rate.

## Second obligation: deterministic-stage completion bound

For `n q : Nat`, put `D(n,q) = (84*n*q)*Delta`. The proposed primary theorem
is the following Lean-shaped, uncompiled statement in the IL-01 namespace:

```lean
(s0 : PhysicalState) (hs0 : GoodAt 0 s0) (n q : Nat) :
  mu {omega | not (Reached n
      (P omega s0 (((84*n*q : Nat) : Real) * Delta)))} <=
    sum k in Finset.range n, (1 - pE k)^q
```

The displayed `sum`, `mu`, and ASCII type notation are mathematical
placeholders, not a prospectively frozen Lean signature. A launch contract
must freeze the elaborated types and required inventory before proof search.

Here `q` means the number of trials allocated per stage; it is unrelated to
the inherited four-phase grid. For stage `k < n`, use the deterministic
indices `k*q <= j < (k+1)*q`. Define its failure event

```text
B(k,q) = intersection over k*q <= j < (k+1)*q of complement E(k,j).
```

The derivation has four explicit parts:

1. All observations, `E(k,j)`, and `B(k,q)` are measurable. Fixed-k
   independence and equal trial mass give
   `mu (B(k,q)) = (1 - pE(k))^q`, including the empty intersection for q=0.
2. On good clocks, suppose prefix k holds at the start of stage k and some
   `E(k,j)` occurs in that stage. Monotonicity gives prefix k at trial start.
   Obtain its actual sharp-good front m. The rail/front equivalence gives
   `k <= m`. If `k+1 <= m`, progress already holds. Otherwise `m=k`, so the
   existing same-path `trial_progress` gives prefix k+1 at trial end.
   Monotonicity carries it to the stage endpoint.
3. For q>0, induct through the n stages. If no stage fails, prefix n holds
   at `D(n,q)`. For q=0 and n>0, every stage failure event is the whole
   sample space; handle this endpoint directly instead of selecting a trial
   from an empty interval.
4. Nonarrival is contained in the finite union of stage failures together
   with the null complement of good clocks. Apply the union bound. No
   independence between different stage indices k is needed for this step.

This construction needs neither random-front conditional probabilities nor
a strong-Markov restart package. The actual process is never altered to follow
the deterministic stage schedule; the schedule organizes witness events only.

Endpoint checks are mandatory. For n=0, `Reached 0` is true, the failure event
is empty and the empty sum is zero, for every q. For n>0 and q=0,
`GoodAt 0 s0` makes nonarrival at time zero certain; the bound is `1 <= n`.
The right side may exceed one at small q. Capping it by one is a harmless
corollary, not a reason to redefine the measured probability.

For n>0 a real-valued corollary, after the type bridges, is

```text
Prob(prefix n unfinished at D(n,q))
  <= sum_{k<n} (1-pR(k))^q
  <= n * (1-pR(n-1))^q
  <= n * exp(-q*pR(n-1)).
```

## Quantitative boundary control and optional expectation

Retain the IL-01 quiet event, which constrains four columns for K slabs.
Its `4*K` independent zero-ring cells give
`mu (quietEvent K) = ofReal (exp(-4*lambda*K))`. Existing quiet-path
nonarrival and almost-sure good clocks then imply

```text
ofReal (exp(-4*lambda*K))
  <= mu {omega | not (Reached 1 (P omega s0 (K*Delta)))}.
```

At K=0 this is equality with one. For every finite K its strict positivity
rules out a deterministic finite deadline. Quiet events do not replace the
law or prove a permanent trap.

An optional later strengthening defines the first slab hitting index
`tau_n = inf {r : Nat | Reached n (P omega s0 (r*Delta))}`, with infinity
for nonarrival. Its measurable extended value, `tau_0=0`, equivalence between
its tail and endpoint nonarrival on good clocks, and the discrete tail-sum
identity require proof. For n>0 the displayed tail suggests the conservative
bound

```text
E[Delta*tau_n] <= 84*Delta*n*sum_{k<n} (1/pR(k)) < infinity.
```

One route groups the slab tail sum into intervals of length `84*n`, applies
the bound at their left endpoints, and sums each geometric series. No finite
expectation is inherited from IL-01 alone. This analytic strengthening is
optional; the exact mass, physical completion tail, and quiet control already
form one bounded quantitative milestone.

## Resource ceiling, exclusions, and launch boundary

For n>0 the witness construction constrains at most `n+3` columns, through
time `84*n*q*Delta`. Its largest individual trial constrains
`84*(n+3)` cells. Those counts describe the event's finite influence
certificate, not all active remote clocks, all stored state, or a finite-device
implementation. Infinite space remains part of the model. No graph, initial
domain, simultaneous-front, or actuator extension is proposed.

The conservative cost grows with task index through the explicit pR(k).
No positive asymptotic speed, uniform-in-volume efficiency, arbitrary useful
memory, energy advantage, ODE/SDE realization, or device claim follows.
Conjoin any eventual theorem with the inherited finite-horizon front and
write bounds; do not suggest infinitely many accepted writes by a finite time.

Before execution, qualify/adopt the exact IL-01 dependency; independently scope
the quantitative hypothesis, sole source path, theorem types, axiom allowlist,
strongest controls, bounded authoring budget and combined checker. None of
those execution artifacts or authorities is supplied here. The existing
IL-01 source and instrument stay frozen. Original Phases52-54 remain separate.

## Read-only source map

Line anchors below identify the inspected bytes, not acceptance status.

- Pending IL-01 owner: trial representation 39-51; cell/product mass 139-171;
  readout and measurability 199-248; path monotonicity 319-345; marked-event
  intersection/independence 468-517; quiet control 773-784; same-path trial
  progress 878-888; qualitative stage argument 905-930; finite-write
  conjunction 935-964.
- [SquareChainInfiniteVolume.lean](../../../../Foundation/Rung0_Substrate/SquareChainInfiniteVolume.lean):
  constants/process 366-379, actual front/nonexplosion 665-711,
  acceptance bound and full marked-cell mass 1988-2019.
- [SquareChainLocalLearning.lean](../../../../Foundation/Rung0_Substrate/SquareChainLocalLearning.lean):
  fixed prefactor/rate definitions and positivity 576-584.
- [CountableMarkedLocalClocks.lean](../../../../Foundation/Rung0_Substrate/CountableMarkedLocalClocks.lean):
  actual count/mark/cell product probability law 27-63.
- Installed pinned mathlib source inspected in the IL-01 worktree:
  `Mathlib/Probability/Independence/Basic.lean:217` (`iIndepSet_iff`) applies
  to complements measurable in each generated singleton sigma algebra;
  `Mathlib/Probability/Distributions/Poisson/Basic.lean:48` gives the
  singleton mass. No mathlib source change or compiler invocation occurred.

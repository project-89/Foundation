# Semantic ear–mouth preregistration fresh referee — 2026-07-11

**Verdict:** **FATAL**

**Review kind:** prereg

**Freeze candidate tip:** `e7337161a554b44cd41fe8d31053e9c4b5638b0f`

**Scientific prereg commit:** `bc70d2c1dbc075f190ca0a074fef8208be488608`

**Author handoff:** `340904ce58f5d9f618a103c7940acf041b0e316c`

**Artifact/packet commit:** `fc26cd52eb505cf8495a92dd8ef63094046fba40`

**Prereg receipt:**
`20260711T153752Z-LM-SEMANTIC-EAR-MOUTH-artifact-5a130f705f3c`

**Prereg SHA-256 / bytes:**
`150239a6edf90adb9fe3ec493d828dc2d0ed8bae203a1cf02d54c119a77b5bee` /
`31081`

**Independence:** fresh-context same-model procedural separation; not an
independent empirical replication. No rig, smoke, calibration, or outcome-seeking
run was performed.

## Decision

The proposed vehicle is substantially better than the dead rolling-grammar vehicle:
it defines a causal one-step task, uses a same-vehicle BPTT gate, separates calibration
from verdict, removes temporal-credit confounds, names strong interventions, and scopes
any positive result to a finite synthetic sensorimotor task. Those virtues do not cure
four load-bearing design errors. Any one of F1–F4 below blocks freezing; together they
would make an affirmative result uninterpretable.

The packet must return to `referee_blocked`. No rig or smoke is authorized from these
bytes. A v1.1 amendment must be content-addressed and independently rereviewed.

## F1 — M1 is outside the learned ear's feasible class

The prereg calls M1 capacity-matched because its emitted 12-component field has norm
`sqrt(12)`, described as the learned arm's maximum. That matches a loose per-example
Cauchy bound, not the hypothesis class over the full surface design.

For one LEARNED Cartesian output component, let `p` be the corresponding row of `Pc`
or `Ps`. The prereg enforces `||p||_2 <= 1`. Each instruction has three active
coordinates of value `1/sqrt(3)`, so `|p dot x| <= 1` for an individual example.
M1's random norm-`sqrt(12)` vector almost surely already violates this componentwise
box: if all 12 absolute components were at most one while their squared sum were 12,
all would have to be exactly one, a probability-zero event for the stated Gaussian
orthoprojector.

The repeated synonym/slot constraint is much stronger. A class-consistent target
component `+a` for every teal form and `-a` for every amber form must cover four
synonyms in each of three possible color slots. With verb/style contribution fixed to
zero as specified, the row needs 24 color-coordinate weights of magnitude
`sqrt(3)*|a|`. Therefore

```text
||p||_2^2 >= 24 * 3 * a^2 = 72*a^2,
```

so the learned row ball requires `|a| <= 1/sqrt(72)`. Across 12 Cartesian components,
an invariant fixed target code in the learned feasible class has norm at most
`sqrt(12/72) = 1/sqrt(6)`, approximately `0.408`. The proposed M1 code has norm
`sqrt(12)`, approximately `3.464`: a factor `sqrt(72)`, approximately `8.49`, larger.

M1 thus imports perfect target semantics at a field strength no admissible learned
matrix can reproduce across the registered synonyms and slots. Requiring LEARNED to
beat it by both action and flip margins is not the intended "learned alignment versus
fixed imported meaning" test; it is an out-of-class gain handicap and may be
mechanically unreachable.

**Required amendment:** instantiate M1 as an explicit frozen `12 x 48` matrix that
satisfies the identical per-row projection constraints, and capacity-match it on the
complete registered design matrix rather than one emitted vector. Record its row
norms, per-coordinate extrema, field norms over every split, and proof that it could
be a legal LEARNED parameter state. If the learned constraints change instead, all
settle bounds, candidate cells, and controls must be recalibrated before refreeze.

## F2 — the global candidate sweep selects LEARNED randomness but not control randomness

Candidate id `j` is presented as an operating cell, but it simultaneously selects:

- `K`, depth, and learning rate;
- LEARNED ear initialization;
- mouth initialization;
- one M1 projector; and
- one HASH seed.

SAME-VEHICLE BPTT selects `j*` from the treatment's action/flip performance. The local
LEARNED arm then inherits the treatment-favored ear and mouth bytes. M1 and HASH do not
receive an equal selection; they inherit whichever random projector/hash happened to
share the treatment-optimal id. This is not repaired by using one global id. It couples
arm-specific nuisance randomness to treatment selection and makes the phrases "best
fixed class-consistent M1" and "best meaning-blind hash" false.

The issue is separate from held-out leakage: SELECT remains disjoint, but the selection
budget is asymmetric across the scientific arms.

**Required amendment:** decouple operating-cell identity from all arm-specific RNG.
Fix initialization/projector/hash streams independently of the `K/depth/lr` row, or
average the vehicle selection over preregistered initialization replicates. If the
claim names a best fixed null, give M1 and HASH a frozen SELECT-only nuisance search at
least as strong as the treatment's corresponding search, without allowing verdict
selection. Publish the exact estimand: one common physics cell with fixed arm RNG, or
separately selected best-in-class arms. Do not mix the two.

## F3 — G2 can pass without validating the actual verdict cell

G2 checks only candidate ids `{0,2,4,7,9,11}`. BPTT may choose any `j*` in `0..11`.
If it chooses `{1,3,5,6,8,10}`, the centered local estimator used for all physical
training is never hard-gated at the selected operating cell. The instrument can pass
on six other cells while the actual verdict gradient has the wrong scale, sign, branch,
or finite-depth error.

G2 also does not freeze enough of its own ruler. It does not unambiguously name the
ear coordinate indices/count, the parameter state or training epoch, the example/batch
subset, the finite-difference step for this gate, whether decay is included, or how
projection-boundary coordinates are treated. "Same coordinates and objective" leaves
builder discretion on a gate that decides whether a negative is scientific or void.

**Required amendment:** hard-gate `j*` on every calibration seed, in addition to any
preselected audit cells. Freeze exact coordinate lists by a deterministic formula,
the exact parameter checkpoint, examples, batch reduction, objective including or
excluding decay, finite-difference step, projection/interior rule, and all three
vectors being compared. Add a constant-cost or equivalent real null showing the local
instrument emits no phantom gradient; the positive block-norm guard alone cannot test
that branch.

## F4 — BODY-BYPASS is algebraically unable to solve the registered task

BODY-BYPASS is described as steelmanned because its affine readout has 34 parameters.
Parameter count does not supply the missing interaction. Its two-action logit
difference has the form

```text
z(instruction, layout) = f(instruction) + g(layout) + b.
```

Every instruction occurs under both layouts. For a target-0 instruction, XOR requires
the layout-1 score to exceed the layout-0 score, hence `g(1) > g(0)`. For a target-1
instruction, XOR requires the reverse, hence `g(0) > g(1)`. No affine concatenated
readout can satisfy both. The control is therefore guaranteed to fail the core relation
regardless of its 34 parameters.

This makes G1's requirement that BPTT exceed BODY-BYPASS redundant once BPTT clears
`0.90`, and makes the composite win against BODY-BYPASS decorative. It cannot rule out
a generic nonphysical bilinear or nonlinear solution.

**Required amendment:** retain this arm only under the honest name
`AFFINE-BODY-BYPASS`. Add a bilinear or small MLP bypass on the exact learned-ear field
and world field, with a frozen calibration budget strong enough to solve XOR. Because
that nonlinear ceiling may approach one, do not automatically demand that the physical
system beat it by `0.05`; either treat it as a reported ceiling/resource comparator or
redesign the body-value estimand and task so a meaningful matched comparison is
reachable. G1 should establish same-vehicle learnability, not obtain an easy margin
over a known-impossible null.

## F5 — SEPARATION-2 geometry is confounded by the trained mouth

The primary geometry vector uses body sites `H union R` after settling `H_total`, and
`H_total` includes the reciprocal, parent-specific trained mouth. Each ear parent trains
its own mouth. Because mouth bonds feed back physically into `R` and then the body, the
supervised mouth can create or amplify within-layout target/action clustering in the
very sites used to credit the ear and body. Within a fixed layout, action and target are
equivalent up to a fixed XOR, so action-supervised mouth feedback can look exactly like
target-semantic separation.

The action scramble is a useful causal ear test, but it does not identify the source of
the reported geometry across separately trained parents.

**Required amendment:** measure the primary SEPARATION-2 geometry at a mouth-cut body
endpoint or under one common frozen mouth that is identical across ear levels. If
trained-mouth geometry is scientifically interesting, report it as a separate downstream
joint-system metric. Do not let parent-specific mouth feedback fire the ear/body
separation token.

## F6 — the stated worst-case compute count omits likely dominant gates

The advertised 69,120 physical calibration calls counts five parent training runs. It
does not include G2 on six candidate ids and three seeds with BPTT plus five-point
finite differences over an unspecified ear coordinate set and all mouth coordinates.
Even if G2 uses only the 32 ear coordinates named in G1 plus 16 mouth coordinates, a
five-point stencil requires four perturbed objective evaluations per coordinate. Before
overheads, that is roughly 192 finite-depth objective unrolls per candidate/seed, and
can exceed the counted parent-training work. If G2 means full ear blocks, it is much
larger. The count also omits the 12-way semantic scrambles, 12-way phase-shuffle
selection, interventions, and conventional-baseline tuning.

The budget token is honest, but the text calls the incomplete subtotal a frozen
worst-case count. A vehicle should not discover after freeze that its mandatory ruler
dominates its budget.

**Required amendment:** freeze the G2 coordinates first, then provide calibration and
verdict upper bounds that include every free/plus/minus settle, every BPTT/FD objective
evaluation, all control selection/scoring, autodiff backward cost assumptions, and
artifact/checkpoint overhead. Time one representative G2 stencil as well as one parent
cell before the budget gate.

## F7 — terminal and multiplicity rules are not fully executable

G3 has no named failure token even though gate precedence is declared G0 through G3.
`VEHICLE-INFEASIBLE-BUDGET` is named later but its precedence relative to G0–G3 is not
placed in the exhaustive token tree. The composite token adds BODY-BYPASS,
LABEL-SHUFFLE, DIRECT-LINEAR, WORLD-CUT, and EAR–BODY-CUT action/flip margins, but the
text does not assign their p-values unambiguously to one of the three claim-level
intersection-union tests or define a fourth family before Holm correction. "Corrected
p" is not an adjudicator.

**Required amendment:** add an explicit G3 failure token, place the budget token in the
precedence order, and map every composite margin to an exact family p-value and Holm
family count. The planted reachability table must exercise these repaired branches.

## F8 — two control descriptions overclaim what they preserve

PHASE-SHUFFLE rewires the reciprocal mouth bonds and then re-settles the entire system.
The unchanged parameter marginals are preserved, but the body and mouth phase marginals
need not be: changing reciprocal connections changes `H_total` and can move `R`, `H`,
and mouth phases. The sentence saying marginal phases are preserved is false for the
defined intervention. This can remain a useful wiring intervention, but it is not a
post-settle phase-label permutation and must be interpreted accordingly.

MOUTH-OFF emits an alternating schedule after cutting bonds, while the ordinary physical
decoder would generally see unequal content-independent initial `cos(m)` values rather
than an exact tie. The canonical episode ordering gives 0.50 action accuracy under the
obvious variant/layout order, which this referee independently checked, but paired
target/layout interventions need an explicit shared episode index so the schedule cannot
change merely because the counterfactual was reindexed.

**Required amendment:** rename the phase arm as a rewired-and-resettled mouth control or
add the genuinely post-settle permutation it claims to be. Freeze shared pair ids and
assert MOUTH-OFF/D0 action and flip behavior in G0/G3.

## What survived attack

The following parts are worth preserving in v1.1:

- The old grammar's BPTT failure is inherited as vehicle infeasibility rather than
  quietly rerun or rescaled.
- The target/layout XOR world is balanced and causal. Independent enumeration confirmed
  256/128/128 TRAIN/SELECT/VERDICT surface variants, 512/256/256 episodes after the two
  layouts, and all 48 slot-token coordinates present in every split.
- Instruction-only and world-only predictors are balanced by construction; the
  fixed split residue contains no outcome label.
- All semantic atoms are seen in TRAIN, so verdict asks held-out recombination rather
  than an impossible unseen lookup row.
- SAME-VEHICLE BPTT is defined on the same raw input, body, mouth, finite unroll, and
  bounds; this is the correct type of upstream vehicle gate once F3 is repaired.
- The soft Cartesian Zeeman ear, physical periodic mouth, shared centered contrast,
  no-carry episode reset, paired cuts, and separate ear/mouth axis tokens are strong
  bones for the next version.
- The negative scope is excellent: even a future PASS remains a finite, one-step,
  nonlanguage sensorimotor result.

## Required disposition

Record this review as `FATAL` against exact freeze tip `e733716` and artifact receipt
`20260711T153752Z-LM-SEMANTIC-EAR-MOUTH-artifact-5a130f705f3c`, then transition
`LM-SEMANTIC-EAR-MOUTH` from `proposed` to `referee_blocked`. The next author may amend
the design, but must not run a scout, smoke, calibration, or verdict under v1.0. A new
content-addressed freeze candidate and fresh prereg referee are mandatory.

## Validation

- `sha256sum docs/SEMANTIC_EAR_MOUTH_PREREG.md` matched the registered
  `150239a6...` receipt and byte count 31,081.
- `git diff --check 411f45e..e733716` — PASS.
- `./foundationctl check --strict` at the immutable freeze tip — PASS: 26 claims,
  9 packets, 52 events, 18 organs, and 173 generated Lean nodes.
- Independent combinatorial enumeration verified split sizes, exact active-coordinate
  coverage, and 0.50 alternating-schedule accuracy under canonical variant/layout
  ordering.
- No experiment or outcome-seeking scout was run.

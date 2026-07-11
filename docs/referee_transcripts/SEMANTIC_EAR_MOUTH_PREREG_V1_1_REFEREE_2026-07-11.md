# Semantic ear–mouth preregistration v1.1 fresh rereferee — 2026-07-11

**Verdict:** **FATAL**

**Review kind:** prereg

**Exact clean tip attacked:** `8133f720057569da31f45ee05193627a7e838444`

**Scientific prereg commit:** `b91e15126b7c3987e70f1013d1beefb474bb59c9`

**Prereg receipt:**
`20260711T161656Z-LM-SEMANTIC-EAR-MOUTH-artifact-706c09dc6aa9`

**Prereg SHA-256 / bytes:**
`15bffb88a30d9f55c07b9226446594f481909de2a69f4759480b146a47fe11ea` /
`30522`

**Referee:** `fresh-ear-mouth-referee`, session
`20260711T162819Z-fresh-ear-mouth-referee-418eb3d0`

**Independence:** fresh-context same-model procedural separation; not an independent empirical
replication. I read the complete v1 FATAL report and complete v1.1 candidate, recomputed its finite
combinatorics, M1 bounds, coordinate counts, bypass algebra, and budget arithmetic, and attempted to make
every gate and token executable. No rig, scout, smoke, calibration, or verdict run was performed.

## Decision

v1.1 genuinely repairs the load-bearing physical errors in v1.0. M1 is now an exact legal matrix, arm RNG
is separated from the physics-cell id, G2 hard-gates the selected cell, the nonlinear bypass is correctly a
ceiling rather than a must-beat null, primary geometry is mouth-cut, and the positive Holm family is
explicit. Those are real closures.

The vehicle still cannot freeze. Three separate selection procedures have no objective or tie-break, the
rewiring null is neither byte-defined nor pair-defined, several terminal predicates remain prose, and the
ledger called complete omits mandatory baseline scoring. Two metric/data arrays that can change outcomes
are also not materialized. These are pre-outcome choices, not implementation trivia. Any one of F1–F4 is
FATAL.

The packet must return to `referee_blocked`. Preserve v1.1 unchanged and issue a content-addressed v1.2;
do not patch these choices informally in a rig.

## Independent recomputations

### Split and surface census

Direct enumeration gives 64 variants at each residue `0..7`, hence exactly 256/128/128
TRAIN/SELECT/VERDICT variants and 512/256/256 layout episodes. Each split contains all 48 active
slot-token coordinates. In SELECT and VERDICT, each `(target,layout,action)` cell has 64 episodes; in TRAIN
it has 128. Instruction-only and layout-only predictors are therefore exactly balanced.

### Legal M1 bound

Each M1 row has `3 slots * (4 amber + 4 teal) = 24` nonzero coordinates of magnitude
`1/sqrt(24)`, so every row norm is exactly one and its extrema are `±1/sqrt(24)`. A phrase activates one
color coordinate at `1/sqrt(3)`, giving each Cartesian component magnitude `1/sqrt(72)`. With 12
components the field norm is exactly `sqrt(12/72)=1/sqrt(6)=0.408248290463863...`. All 256 surfaces per
target collapse to one vector and the target vectors are exact negatives. F1 from v1.0 is closed.

### Selected-cell gradient coordinates and null

The stated deterministic formula yields 24 color, four verb, and four style coordinates with no duplicate
triples: 32 ear coordinates total, plus all 16 mouth coordinates. G2 names `j*`, every calibration seed,
the EP epoch-4 checkpoint, the full 256-episode SELECT batch, `h=1e-4`, an unconstrained temporary probe,
the decay-free free-settled objective, all three comparison vectors, and a literal-zero null. F3 from v1.0
is closed at the prereg level.

### Bypass algebra and mouth-cut geometry

DIRECT-LINEAR and LINEAR-BYPASS remain affine functions `f(instruction)+g(layout)+b`, so the two target
classes require contradictory layout orderings and cannot solve XOR. The explicit `x outer w` block can
represent the target-layout interaction, so BILINEAR is a legitimate learnability ceiling. It is not a
must-beat null. Primary geometry sets every `J=0`, resets, and settles `H_body`, while trained-mouth
geometry is diagnostic only. v1 F4 and F5 are closed.

### Ledger arithmetic that does match

I independently recover the listed trajectory terms:

- BPTT forward: `3*16*(6*48+6*96)=41,472`;
- G1 FD: `48*4*48=9,216`;
- BPTT SELECT: `3*(6*48+6*96)=2,592`;
- G2 checkpoint/FD/references/null: `3,456 / 55,296 / 1,152 / 5,760`;
- physical calibration, scramble, rewire, other scoring:
  `69,120 / 3,456 / 13,824 / 4,320`;
- physical verdict training/scoring: `230,400 / 19,200`;
- baseline optimizer steps: `28,800` calibration and `8,000` verdict.

The listed terms are arithmetically correct; F4 below concerns required terms that are absent.

## F1 — calibration searches have no frozen selection functions

Section 3.3 gives every baseline family 12 calibration candidates over learning rate, decay, and
initialization. Section 7 then budgets only one candidate per family on each verdict seed. Nowhere does
v1.1 say how the 12 are reduced to that one candidate: there is no ordered SELECT objective, seed
aggregation, flip aggregation, or deterministic tie-break. G0B also does not say whether its reported
score is the best candidate, every candidate, or another reduction.

The same hole occurs twice in physical controls:

- SCRAMBLED evaluates 12 permutations and freezes the “best null”, without defining best;
- REWIRED evaluates 12 streams per ear parent and freezes the “best null”, without defining best.

Action, target-flip, and layout-flip can order these candidates differently. A builder could choose a
weak control, a strong control, a metric-private winner, or a different Pareto rule while remaining inside
the prose. That directly changes G0B, EAR-2, MOUTH-3, COMPOSITE, and their p-values.

Even treatment selection is not fully executable: BPTT first uses calibration-seed mean action, but
“worst flip accuracy” does not say whether the minimum is over flip axes, seeds, or both, and “TRAIN loss”
does not name its seed reduction or checkpoint.

**Required v1.2 repair:** for every search, freeze one ordered score tuple, exact per-seed and per-axis
reductions, checkpoint, strict/inclusive comparisons, and final id tie-break. State that one selected
candidate/transform is used for every downstream metric; forbid metric-private winners. Materialize and
hash the complete candidate table and selected ids.

## F2 — the rewired null and two RNG transforms are not byte-defined

The seed namespace is much better, but a seed is not an algorithm. Component 9 does not freeze which
local ids denote the 12 streams, how PCG64 draws map to the 23 nonidentity permutations of four endpoints,
how identity draws are handled, or the exact draw consumption order. “Assigns each episode” also fails to
say whether the four `(target,layout)` counterfactuals sharing one `pair_id` receive the same permutation.
If they do not, target/layout flip scores mix the causal counterfactual with a changed wiring draw—the
same kind of reindexing F8 correctly removed from OFF and D0.

Component 6 similarly says to rank indices in each label stratum but does not freeze whether this is a
permutation call, random-score sort, or another PCG64 transform, including tie/index ordering. These
choices produce different LABEL-SHUFFLE bytes from the same seed.

**Required v1.2 repair:** freeze exact component-9 `u` values, draw shapes, index order, integer-to-
permutation map (or exact rejection rule), and make the rewire assignment a deterministic function of
`pair_id` shared by all four counterfactuals. Freeze the component-6 draw/rank algorithm and stratum/index
order. Hash both mappings before training. G3 must kill changed draw consumption, mapping, or pair
reindexing.

## F3 — inferential and terminal predicates remain non-executable

The four positive Holm hypotheses are now assigned correctly, but the underlying exhaustive
sign-permutation test does not name its statistic, inclusive `>=` tie convention, treatment of zero
differences, or finite-sample p convention. With ten seeds and Holm thresholds as small as `0.0025`, these
are token-changing choices, not cosmetic statistics.

Several terminal branches then rely on undefined predicates:

- `EAR-2-MATCHES-LEGAL-M1` says “within” `NONINFERIOR_M1` without defining the two-metric seed predicate;
- `LEGAL-M1-STANDS` and `RANDOM-OR-HASH-STANDS` say “resolved better” without a reverse-margin test;
- `MEANING-NOT-CAUSAL` says “raw accuracy rises” without a reference or threshold;
- `SEPARATION-2-FAIL` uses “resolved worse”; and
- `MOUTH-3-INERT` uses “resolved no better”.

The residual branches make the tree exhaustive only syntactically. G3 cannot prove reachability and
precedence for predicates that do not exist.

**Required v1.2 repair:** define the exact sign-flip statistic and p formula, including ties/zeros. Give
every PASS, partial, negative, and residual branch an ordered Boolean predicate over named per-seed
vectors, margins, usefulness thresholds, and (where claimed resolved) exact p rule. Then plant boundary
fixtures on both sides of every comparison and verify unique token emission.

## F4 — the “complete” budget omits mandatory baseline scoring

The baseline optimizer-step arithmetic is correct, but every one of `4*12*3=144` calibrated baseline
candidate/seed pairs must run a batch-256 SELECT forward to satisfy G0B and the missing selection rule.
After the frozen candidate is trained on verdict seeds, another `4*10=40` batch-256 VERDICT forwards are
required. Neither term appears in the complete ledger. The GB text also does not give the exact formula
that converts its timed “one epoch of every baseline family” units and these forward-only units into the
calibration/verdict projections.

These costs are likely smaller than the physical trajectory work, but v1 F6 required every baseline
selection/scoring call before freeze. A budget gate cannot call an incomplete subtotal exact.

**Required v1.2 repair:** add both forward-scoring terms, separately time a forward-only unit for each
baseline feature width, and freeze the count-times-unit projection formula, backward multiplier, I/O
addition, 1.25 overhead, and rounding convention. G3 must reject deletion or double-counting of a term.

## F5 — the primary geometry ruler does not materialize its pair set

`mean(cosine | same target,different surface)-mean(cosine | opposite target)` does not identify whether
opposite-target comparisons use matched `(c,v,s,q)` surfaces or every cross-surface pair; nor whether
pairs are ordered/unordered and equally weighted per surface, target, or pair. These legitimate readings
produce different `G_cut` values and can move a `0.10` margin or `0.15` usefulness gate.

**Required v1.2 repair:** define surface identity, enumerate exact integer pair-index arrays for both
terms, state ordering/deduplication and weights, and hash the arrays in G0A. Use the identical arrays for
every ear and seed.

## F6 — baseline sensory arrays are ambiguous

Section 1.3 adds paired 12-component semantic and four-component world field noise. Section 3.3 gives
baselines raw `[x,w]` (or `[ear(x),w]`) without saying whether `w` is the noiseless four-vector or its
noisy realization, and without saying whether the 12 semantic field-noise bytes enter any baseline. The
physical arm and baseline controls therefore do not yet have one exact shared data carrier. This can alter
finite-sample null and ceiling scores even though the noiseless XOR algebra is unchanged.

**Required v1.2 repair:** write the exact feature-construction formula for every baseline, explicitly
place or exclude each of the 16 paired noise components, state whether exclusions intentionally steelman
a ceiling/null, and hash TRAIN/SELECT/VERDICT feature matrices before optimization.

## Repairs that survived review

- v1.0 remains a durable FATAL rather than being silently overwritten.
- M1 is legal and exactly capacity-matched on the complete registered design.
- Candidate id no longer selects physical arm initialization, HASH, M1, data, or label bytes.
- G2 validates the actual selected physics cell on every calibration seed and has a real zero-cost null.
- LINEAR is honestly incapable; MLP/BILINEAR must demonstrate vehicle learnability and remain ceilings.
- Only mouth-cut geometry can fire SEPARATION; trained-mouth geometry is diagnostic.
- Float64, physical projected gradient descent, BPTT projected gradient descent, and baseline Adam are
  substantially frozen and mutation-tested.
- REWIRED no longer claims phase marginals are preserved; OFF and D0 have exact shared-pair identities.
- Gate/budget precedence and the four positive Holm family memberships are explicit.
- The scientific scope remains finite, one-step, synthetic, and nonlanguage.

## Required disposition

Record this FATAL against the exact v1.1 receipt
`20260711T161656Z-LM-SEMANTIC-EAR-MOUTH-artifact-706c09dc6aa9`, transition the packet from `proposed` to
`referee_blocked`, and preserve v1.1 byte-for-byte. No rig, smoke, calibration, or verdict is authorized.
The next candidate is v1.2 with its own content hash, receipt, and fresh review.

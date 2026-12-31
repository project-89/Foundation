# Geometry of number

## Story Emerging from the Data

Can clocks represent multiplication using the same agreement rule as the rest of Foundation?
The correspondence works. One clock turns the signal from a second clock before it is
compared with the proposed answer. When a clock plays more than one part, each turn
contributes to the motion. Counting all these turns and charging each bond once gives a
balance for how agreement changes as the clocks and their connections move together.

The balance leaves a real ambiguity. A motionless pattern with identical readings and a
spread-out triangle can agree equally well on every true product. They disagree on wrong
answers. The next question is what could select between these patterns. Neither a rising
score nor a successful response to a supplied probe settles that question.

## Technical Details & Receipts

**PROVEN (Lean 4) under the stated premises.** Import `Foundation` and open
`Foundation.GeometryOfNumber`. The [theorem map](theorems.tsv) lists exactly the 73
distinct local statements selected by the notebook at Platonic Manifolds commit
`75febf39fda682137d836db662630be3caa73ea7`. Source paths are relative to
`experiments/geometry_of_number` in that repository. The original snapshots, checkers,
notebooks, exploratory results and failures remain there. No sibling checkout is needed
for a Foundation build.

| Final receipt directory | Statements | Scope |
|---|---:|---|
| `lean` | 22 | Prime permutations, metric collapse, ordered logarithmic scale, pooling and ring controls |
| `order_clues/lean` | 6 | Reversal and nonuniqueness under finitely many comparisons |
| `order_clues/sampling` | 4 | One exchange, including the second slot of an eligible square |
| `order_clues/sampling/general` | 1 | Counterexample to extending the comparison to arbitrary permutations |
| `clifford_cycle` | 15 | Prime cycles, product score, rephasing and Gram matrices |
| `operations` | 7 | Successor, shared group laws and exact multiplier squares |
| `choice` | 4 | Candidate scores and margins in a common frame |
| `response` | 14 | Supplied phase probes, conditional impulses and directed readouts |

The [Rung 0 registry](../../Foundation/Rung0_Substrate/GeometryOfNumber/Registry.lean)
includes the arithmetic, observations and general product identities.
[Choice](../../Foundation/Rung0_Substrate/GeometryOfNumber/Choice.lean)
imports [Triangle](../../Foundation/Rung0_Substrate/GeometryOfNumber/Triangle.lean)
instead of appending it. The two statements using the aligned Clifford law move to
[Rung 2](../../Foundation/Rung2_Matter_3D/GeometryOfNumber/Rephasing.lean).
There is no import back from Rung 0 to Rung 2. The old cutoff prefix,
the shared input to Choice and imported Foundation lemmas contribute no new count.

### What connects to the spine

**PROVEN (Lean 4).** The 23 additional public statements are separate from the notebook
inventory. The [proof dependency check](Dependencies.lean) looks inside theorem bodies.
The root gate separately examines statement types. The notebook results and auxiliary
algebra stay classified as mathematics, including statements about `triTerm` or
`triForce` alone. The registered energy and drift bridges reach spine laws in their
statements. No new primitive or root allowlist entry is required.

* [ProductEnergy](../../Foundation/Rung0_Substrate/GeometryOfNumber/ProductEnergy.lean)
  stores a row as `(c,a,b)`, with result first. Its score is
  $s=\mathrm{Re}(\bar c\,a\,b)$, via `productBond_eq_triad` and
  `productBond_eq_real`. The Clifford trace and reversion are those of the existing
  complex plane in $Cl_{0,2}$. The reciprocal pair uses `pairBond (k*a)` and sites
  $[c,b]$. The two directed weights are $|ka|/2$, hence $k/2$ for a unit operand and
  nonnegative strength. `product_cartesian` uses `cartesianEnergy_pairBond` to obtain
  $-ks$. `matrix_product_table` uses `motherEnergy_u1_eq_cartesianEnergy`.
  `clifford_product_table` uses that result and `clifford_polar_cartesian`, which
  reduces the polar Clifford sum through `cliffordBond_cl02_eq_matrixBond`.
  Both sums give the same negative `triEnergy` on shared sites. This is a pointwise
  pullback with a moving first operand. A fixed-connection derivative would omit a role.
* [ProductFlow](../../Foundation/Rung0_Substrate/GeometryOfNumber/ProductFlow.lean)
  uses $B_e=\mathbf e_a+\mathbf e_b-\mathbf e_c$ and $\delta=B\theta$.
  The spine's `bondArg` is $-\delta_e$. Cosine is even. The force sign follows
  independently from `triEnergy_grad_eq_force` and `triEnergy_hasDerivAt_line`.
  Projecting onto $i v_j e^{i\theta_j}$ gives $-v^T B^T(k\sin\delta)$ in
  `triForce_phase`. The energy derivative has the opposite sign in
  `triEnergy_phase_gradient`. Each occurrence is counted, with no distinctness
  premise. Thus $a=b$ contributes twice, while $a=c$ cancels.
* `tableCapital_eq_freeCapital` pulls back the reference one-edge
  `JointCoherenceAscent.freeCapital` at angles $(\theta_a+\theta_b,\theta_c)$.
  The sum is $F=-H-\sum_e U_r(k_e)$ with $H$ the triad energy. Each physical
  weight pays `clrCost` once, at full strength. The pairwise phase flow on those
  auxiliary endpoints is not assumed. `tableCapital_derivative` uses
  `clrCost_hasDerivAt` and arbitrary velocities. For a phase drive $d$ added
  to the autonomous velocity, this retains the work term $-d^T B^T(k\sin\delta)$.
* [Ascent](../../Foundation/Rung2_Matter_3D/GeometryOfNumber/Ascent.lean)
  uses `alignedCliffordCLR_U1_eq_clrDrift` and `Spine.clr_eq_clrDrift` with
  $\lambda=1/r$. On a fixed finite table assume $r>0$, $k_e(t)>0$ and the
  stated derivatives at the evaluation time. Write $R=I_1/I_0$ and
  $U'_r(k)=2k/(rR(k))$. For $\dot\theta=-B^T(k\sin\delta)$ and
  $\dot k_e=\eta[R(k_e)\cos\delta_e-2k_e/r]$, `product_ascent` uses
  `clrDrift_eq_mobility_form` to prove
  $F'=\sum_i\dot\theta_i^2+\sum_e\eta R(k_e)(\cos\delta_e-U'_r(k_e))^2$.
  `product_ascent_nonneg` adds $\eta\ge0$. Zero rate is a frozen control.
  Perfect agreement yields the zero-mismatch update, which need not be zero.

### Limits

**PROVEN (Lean 4).** `cycle_cartesian` and `cycle_clr` identify the same true-product
energy and local update for trivial and nontrivial unit cube roots. In the shared frame
`effective_dimensions` gives participation ratios 1 and 2, and
`equal_fit_different_margin` gives wrong-answer margins 0 and 3/2.
`triangle_clr` also applies away from exact fits. `factor_probe_energy` preserves
energy under a supplied factorization direction. `additive_step` uses
`impulse_invariant` to preserve the additive coordinates of a signed step.
The endpoint fit and displacement in `impulse_rows_iff` remain hypotheses.

**HYPOTHESIS / open bridges.** The instantaneous equalities give no global flow,
positivity guarantee along a solution, discrete-step ascent, convergence, character
selection probabilities, prime-axis identification, learned behavior or memory.
The directed triangle is a constructed response witness. No spectral assertion
about zeta zeros or the Riemann hypothesis follows.

### Reproduce

From a clean Foundation checkout with its pinned Lean dependencies, supply
`PLATONIC_MANIFOLDS` as the path to a local Git repository containing the source commit.
The [inventory checker](check.py) reads Git objects, verifies the notebook's final source
digests and original Foundation dependency, compares the migrated declaration bodies
and checks the compiled axiom bases against both the receipts and the generated registry.

```sh
set -e
lake --no-cache build
lake --no-cache exe gen_views
git diff --exit-code -- generated/registry.yaml generated/bridge_audit.json generated/BRIDGE_AUDIT.md
python3 -B docs/geometry_of_number/check.py "$PLATONIC_MANIFOLDS"
lake --no-cache env lean docs/geometry_of_number/Dependencies.lean
./foundationctl check --strict
./foundationctl render --check
python3 -I -B experiments/lm_core/reconciliation/formal_map/build_formal_declaration_map.py --check
```

The [independent integration protocol](../REVIEW_GATE_PROTOCOL.md) is separate.
The formal work packet is `FND-RIEMANN-GEOMETRY` and the report path reserved for the
referee is `docs/referee_transcripts/RIEMANN_GEOMETRY_OF_NUMBER.md`.

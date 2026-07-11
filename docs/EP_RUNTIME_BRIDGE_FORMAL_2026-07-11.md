# EP runtime bridge — first formal contract (2026-07-11)

Status: **kernel-checked contract; engine conformance open**.

This packet puts three small bones under the runtime-learning rail:

1. a typed decoding boundary from a phase-only engine snapshot to Foundation's
   `Oscillator` and `Coupling` carriers;
2. exact accounting for centered finite-time EP error, with settle error named and
   bounded under explicit per-sign tolerances; and
3. a scheduler specification in which every free/signed-nudge measurement excludes
   directed overlays and `K_succ`, freezes parameter writers, and permits only the
   reciprocal fast energy coupling to be written in the subsequent update state.

The implementation is
[`Foundation/Rung0_Substrate/EngineRuntimeBridge.lean`](../Foundation/Rung0_Substrate/EngineRuntimeBridge.lean).
It does **not** prove that Rust refines this contract, that finite-depth settling is
accurate, or that EP learns a task.

## 1. Exact source read and provenance boundary

The EP source object was inspected at its committed modifying commit
`902f837ccaa079ad203cfe4c2cc9aec40a0f318a` and by exact blob identity. Those
source blobs remained unchanged through `c37a365268ad0aac784d85ed7d775b031840bc22`
and the live Wayfaring HEAD at final author review,
`7d98023ace5abe9368cd4d7b066ba36c524f58a4`. The committed `parallel.rs` blob is
`ac62d4f34fec3fa35c73f3fa70432061d57e97bb`; its last modifying commit is
`902f837ccaa079ad203cfe4c2cc9aec40a0f318a` (`engine: THE EP PORT —
PARITY-CONFIRMED`). The committed `fields.rs` blob is
`514a5eedcd4de3828f1ef80b5e885c7a591224d3`.

The parent checkout was dirty during this authoring pass. Its then-current working
blobs were `0c969e956f887aeb877868daeade7ebed44a5eeb` (`parallel.rs`) and
`5d6dd7686653231efc88da81fc99a6cfe74e9fd4` (`fields.rs`). Those bytes include
ongoing `K_succ` changes and are **not** a committed engine candidate. They were read
to avoid designing against an obsolete shape, but no claim below treats them as
conformance evidence. A future adapter packet must pin and import an exact clean
parent commit/blob and run the corresponding Rust tests.

Facts verified in the committed `parallel.rs` blob:

- `HighPerfLattice` stores active phase in the `theta_a`/`theta_b` `f32` buffers and
  has no oscillator-amplitude field (`parallel.rs:537-544`). The formal refinement
  therefore fixes amplitude to one; it does not invent an amplitude port.
- The engine stores `CouplingField` plus distinct `k_total_cache` and
  `k_eff_cache` objects (`parallel.rs:626-666`). The latter can contain
  `alpha_inter` and question-trace deformation; it is not automatically the
  reciprocal energy coupling.
- `CouplingField` contains `k_slow`, `k_fast`, and directed `k_succ`; `k_total`
  clamps only `k_slow+k_fast` (`fields.rs:120-202`). Defaults are non-negative,
  but its bounds are public, so the formal adapter still requires non-negativity
  rather than inferring it from a default constructor.
- `ep_measure` branches both signed settles from the same free endpoint and computes
  `(cos_minus-cos_plus)/(2*beta)` (`parallel.rs:5650-5691`). The sign in the new Lean
  definition follows these committed bytes, not the opposite sign in the older port
  prose.
- `ep_window` hard-checks `alpha_inter=1`, absent gauge, and disabled/unallocated
  `K_succ`, then applies `-eta*ep_grad` only after the coherence gate passes
  (`parallel.rs:5709-5817`). The field-reciprocity half is a `debug_assert`, not a
  release-mode proof.
- The method named `ep_grounded_lambda2` is **not a grounded-Hessian eigenvalue
  computation** in the committed blob. It forms weights and calls the full-graph
  `SpectralConstants::compute_weighted(...).fiedler` (`parallel.rs:5606-5619`) without
  eliminating clamped coordinates. A three-node unit chain already separates the
  objects: the full Laplacian has `lambda2=1`, while grounding one endpoint gives
  free Hessian `[[2,-1],[-1,1]]` with minimum eigenvalue
  `(3-sqrt(5))/2`, approximately `0.382`. Therefore the current `nstar` is
  **telemetry, not a certified settle-depth receipt**.
- Moreover, `nstar` is computed after the free settle and merely stored in
  `EpMeasure`; it does not cap or certify any of the three calls to
  `ep_settle_probe` (`parallel.rs:5650-5675`). A corrected grounded operator and
  an enforced depth/error relation are required before any `N*` claim can promote.
- The off/target-inactive path is not literally mutation-free:
  `ep_fired_this_step` is first reset to `false`, then the function returns
  (`parallel.rs:5764-5768`). That reset is intended control state. No bit-identity
  statement is proved in Lean.

The formal file therefore models the abstract contract suggested by these committed
objects. It is not a translation-validation certificate for either committed or dirty
Rust bytes.

## 2. Carrier refinement and its assumptions

`EngineEnergySnapshot V` contains:

- `phaseRadians : V -> Real`;
- `energyCoupling : V -> V -> Real`; and
- an explicit proof that every decoded energy coupling is non-negative.

`toOscillator` sends decoded radians to `Real.Angle` and fixes `amp=1`.
`toCoupling` packages each decoded value as `NNReal`. The theorem
`refinement_preserves_carriers` proves those projections exactly. If the separate
premise `Reciprocal` is supplied, `refinement_reciprocal` proves reciprocity survives
the map.

That value-preserving `toCoupling` is only a **raw primitive-carrier decoder**. It is
not the coupling normalization for Foundation's current Kuramoto energy. The latter is

```text
kuramotoEnergy K phi = -sum_i sum_j K[i,j] cos(phi[i]-phi[j]),
```

with no factor `1/2`. For reciprocal `K`, its gradient therefore receives both directed
terms and is twice the single neighbor sum used by Rust. The bridge now makes this trap
executable:

```text
toKuramotoMatrix[i,j] = energyCoupling[i,j] / 2
runtimeDriftAt[i] = sum_j energyCoupling[i,j] sin(phi[j]-phi[i])
```

and `runtimeKuramotoDriftAt_eq_neg_kuramotoGrad` proves under exact reciprocity that

```text
runtimeDriftAt[i] = -(kuramotoGrad toKuramotoMatrix phi)[i].
```

Thus a dynamics adapter must use `K_Lean=K_Rust/2` (or equivalently introduce a
half-scaled runtime energy). Using raw `toCoupling` directly in `kuramotoEnergy` would
be a factor-of-two same-name/wrong-object error. The new theorem is over real, total
matrices; sparse indexing, finite `f32`, accumulation order, and timestep semantics are
still adapter obligations.

What a concrete Rust adapter must still establish:

| Boundary fact | Current formal status |
|---|---|
| Which double-buffer half is active | Adapter obligation |
| `f32` is finite and its exact real decoding | Adapter obligation |
| Active sparse half-edges assemble into a total matrix; absent edges map to zero | Adapter obligation |
| Chosen field is the in-energy `k_total`, not directed/deformed `k_eff` | Adapter obligation |
| Coupling is non-negative after decoding | Constructor premise |
| Reverse half-edges agree exactly, or a justified approximate theorem replaces exact reciprocity | Separate premise |
| Energy normalization/double-count convention agrees with `kuramotoEnergy` | Half-scaling theorem proved over a total real reciprocal matrix; sparse/f32 adapter open |
| Unit amplitude is the intended frozen-amplitude reduction | Explicit modeling choice |

This separation prevents a same-name/wrong-object error: a Rust `Vec<f32>` called
coupling is not yet Foundation's `Coupling`, and `k_eff` is not the reciprocal energy
object merely because it drives phase dynamics.

## 3. Centered finite-time error accounting

For edge/parameter index `e`, the committed probe convention is

```text
centeredEPContrast(nudge, minus, plus, e)
  = (minus[e] - plus[e]) / (2*nudge).
```

Let `observed` denote the finite-settle observables, `equilibrium` the nominated exact
signed equilibria at the same finite nudge, and `exactGradient` the desired zero-nudge
gradient. The formal definitions are

```text
settleError = centered(observed) - centered(equilibrium)
nudgeError  = centered(equilibrium) - exactGradient.
```

The kernel then proves

```text
centered(observed) = exactGradient + nudgeError + settleError.
```

For positive `nudge`, if the minus and plus observables have absolute settle errors at
most `epsMinus` and `epsPlus`, respectively, it also proves

```text
abs(settleError) <= (epsMinus + epsPlus) / (2*nudge).
```

This is deliberately weaker and safer than a claimed convergence rate. The committed
scratch settle has three distinguishable exits: strict residual tolerance
(`max_drift < tol`), 200-step improvement-plateau, and configured maximum iteration
count (`parallel.rs:5513-5577`). The returned pair contains only iteration count and
last residual, not a typed exit reason. No theorem here treats the plateau as the strict
tolerance exit or turns its iteration count or `N*` telemetry into a certificate. The
bound exposes the `1/nudge`
amplification. Symmetric branching can cancel correlated/common-mode error, but that
requires an additional relation between the two errors and is not smuggled into this
general result.

Two links remain open:

1. identify `exactGradient` with the derivative in `finiteTempEP` (or the appropriate
   zero-temperature envelope theorem) under the correct ensemble/equilibrium object;
2. produce a runtime receipt bounding each signed observable's actual settle error.

Without both, the decomposition is accounting, not finite-depth parity.

## 4. Scheduler contract

The formal scheduler distinguishes three `EPMeasurementPhase` values: `free`,
`nudgedPlus`, and `nudgedMinus`. It separately types parameter blocks:

- reciprocal `energyFast` and `energySlow`;
- `directedOverlay` and `successor` (`K_succ`);
- `naturalFrequency`;
- clamp/target parameters; and
- readout parameters.

Oscillator phase is intentionally **not** a parameter block. It is the dynamical state
that must evolve during a settle.

`epMeasurementState phase` has:

- directed overlay inactive;
- `K_succ` inactive; and
- every parameter block frozen.

`epMeasurementState_safe` proves this uniformly for all three measurement constructors.
After measurement, `epUpdateState_trainable_iff` proves that a block is trainable exactly
when it is `energyFast`; everything else remains frozen/off.

This is a specification with invalid states excluded by construction. A Rust refinement
still needs to show, at each probe call, that:

- the scratch settle reads only the reciprocal in-energy coupling;
- natural-frequency, stochastic-noise, replay/listen/question, gauge, `alpha_inter`, and
  successor actuation do not enter the probe drift;
- no coupling/readout/consolidation writer runs between the free, plus, and minus
  observations;
- both signed branches start from the same recorded free endpoint; and
- exactly the intended `k_fast` entries are updated after all measurements and gates.

It must also repair the grounded-eigenvalue object mismatch above and record which of
the tolerance, plateau, or maximum-iteration exits occurred for each free/plus/minus
scratch settle. Merely returning a finite residual or a value called `nstar` does not
discharge the settle-error premise.

The committed code visibly implements parts of this shape, but source inspection is not
the missing refinement theorem or runtime trace certificate.

## 5. New kernel nodes and negative scope

Seven conditional structural nodes are added:

1. `EngineEnergySnapshot.refinement_preserves_carriers`
2. `EngineEnergySnapshot.refinement_reciprocal`
3. `EngineEnergySnapshot.runtimeKuramotoDriftAt_eq_neg_kuramotoGrad`
4. `centeredFiniteEP_decomposition`
5. `centeredSettleError_abs_le`
6. `epMeasurementState_safe`
7. `epUpdateState_trainable_iff`

They establish no finite-depth convergence, no Gibbs-settling premise, no floating-point
correctness, no engine parity, no empirical learning, no continual credit, and no language
capability. The next honest packet is translation validation: pin a clean parent candidate,
define the exact decoder and trace predicate, add Rust instrumentation for every measurement
boundary, and compare its receipts with this contract.

## 6. Validation performed

The author ran:

```bash
lake build Foundation.Rung0_Substrate.EngineRuntimeBridge
```

successfully in the isolated Foundation worktree. A second session independently ran
`lake env lean Foundation/Rung0_Substrate/EngineRuntimeBridge.lean` on the same worktree
bytes with exit status zero. The author then ran the full `lake build`; all 8,541 build
jobs completed successfully (existing unrelated linter warnings only). Generated-registry
refresh belongs to integration because this author session is not leased to edit generated
records.

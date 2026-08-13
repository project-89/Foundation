# Memory-Conditioned Bounded Orbit — Fresh Formal Review (2026-08-13)

## Verdict

**PASS**, narrowly and creditlessly, for `LMFORMAL-0016` at source commit
`8794bfbd0dda07674d7cf0cacaea0933f32202c4`, submitted by event
`20260813T091644Z-LM-CORE-RIG-decision-dae3f517c418` and handed off at exact candidate tip
`58981b6c997ff3543a71876eb3c485e5dbf60d5a`.

The accepted object is an explicit positive control. A **supplied** scalar `m` is held constant,
an arbitrary supplied law `omega : R -> R` selects angular velocity `omega(m)`, and the resulting
unit-circle orbit solves the declared autonomous product ODE. This is not evidence that any carrier
wrote, retained, retrieved, or learned `m`; it is not an oscillator-lattice realization; and it
grants no recurrence, stability, energy-budget, experiment, integration, capability, promotion, or
rung credit.

## Independence and exact custody

- Author/integrator: `codex-sol`. Fresh referee: `fresh-lm-core-software-referee`, the
  packet-assigned `built_rig_referee`, distinct from the author and future adjudicator.
- Review began read-only from clean submitted tip `58981b6`. The source commit `8794bfb` is a true
  ancestor and changes only `Foundation/Rung0_Substrate/BoundedNonsettling.lean`; the two later
  commits add only the submission event, work-state transition, and handoff.
- The sealed source matches Git exactly: blob `f08ab214e0ae6c258b7a242fcb7478a6bdcc017f`,
  11,229 bytes, SHA-256 `909cc5dd20335dab30dade3ceb8740f7900f57fa0229c8572c6c4e5a73cd3e29`.
  The source tree is `18224cc82d6c500e4fee0b6472cc1675eceeedc9`.
- The embedded formal request digest independently recomputes to
  `9ecc762eed4efe6e485d3de6348e8ec8d9b4471c1706621d767d626a053a8f15` after removing only its
  two self-identity fields and applying the canonical compact transport encoding.
- All-ref introduction searches found the candidate names only at `8794bfb`; current-tree searches
  found exactly one definition of each candidate object. No duplicate theorem was found.

## Mathematical audit

### ODE and bounded phase

`memoryConditionedOrbit omega m t` is exactly
`((cos (omega m * t), sin (omega m * t)), m)`. Its derivative is
`((omega m) * (-sin, cos), 0)`. The declared autonomous field reads the current state's second
coordinate and returns exactly that phase velocity paired with zero protected-coordinate velocity.
The proof composes the already certified derivative of `rotationOrbit` with the linear time map
`t |-> omega(m) * t`; it does not differentiate an unrelated look-alike field.

`memoryConditionedOrbit_unit` is the exact trigonometric identity `cos^2 + sin^2 = 1` at the
rescaled time. `memoryConditionedOrbit_memory` is deliberately `rfl`: it establishes only that the
supplied product coordinate is invariant by construction. For each fixed finite `m`, these two
facts give the intended explicit bounded-product positive control; no global solution theorem or
attractor statement is asserted.

### Nonzero drive and load-bearing conditioning

Along the explicit orbit, `rotationDrive` cannot vanish because its phase point is on the unit
circle. Therefore the full product field is zero iff `omega(m) = 0`, and is nonzero iff
`omega(m) != 0`. The source calls this a scoped non-settling criterion and states the exact
nonzero-field fact; it does not claim a general recurrence or convergence theorem.

At the common phase point `(1,0)`, the phase velocity is `(0, omega(m))`. Thus the hypothesis
`omega(m1) != omega(m2)` load-bearingly yields different phase velocities. The concrete witness
uses `omega = id`, `m1 = 1`, and `m2 = 2`. Replacing the state-dependent frequency by a constant
destroys this witness. The protected coordinate is consequently not a decorative tag in this
declared vector field, while remaining explicitly supplied rather than learned or retrieved.

## Independent formal checks

- `lake env lean Foundation/Rung0_Substrate/BoundedNonsettling.lean`: **PASS**.
- `lake build Foundation.Rung0_Substrate.BoundedNonsettling`: **PASS** from the sealed review tree.
- `git diff --check 8794bfb^ 8794bfb`: **PASS**.
- `foundationctl check --strict`: **PASS** at 879 events and 292 registered Lean nodes before this
  review report was added.
- Fresh `#print axioms` on all seven declared theorem outputs reports exactly `propext`,
  `Classical.choice`, and `Quot.sound`. Each of the six new `NodeMeta` declarations is axiom-free.

The formal-checker image remains explicitly uninstalled in the sealed request; these local kernel
checks do not manufacture a checker receipt, theorem-status grant, or promotion credit.

## Hostile mutations

Four independently compiled mutation attempts failed at the intended mathematical seams:

1. a constant-frequency drive made the two common-phase velocities definitionally equal, so the
   `m=1` versus `m=2` witness reduced to `False`;
2. doubling the orbit time scale while retaining the undoubled drive produced a derivative with
   phase velocity `2 * rotationDrive` where `rotationDrive` was required;
3. removing the nonzero-frequency premise at the explicit law `omega = 0` reduced the claimed
   nonzero field to `False`;
4. changing the protected-coordinate velocity from `0` to `1` made the original constant-memory
   trajectory's derivative fail to match the declared field.

These failures establish that conditioning, time scale, the `omega(m) != 0` premise, and zero
memory velocity are load-bearing. They are not offered as metatheoretic impossibility results.

## Disposition

The seven sealed theorem outputs are kernel-clean, non-duplicate, mathematically correct, and
scoped to an explicit supplied-scalar positive control. A distinct trusted adjudicator may
adjudicate `LMFORMAL-0016`. This PASS authorizes no generated-view integration or broader Living
Mind conclusion.

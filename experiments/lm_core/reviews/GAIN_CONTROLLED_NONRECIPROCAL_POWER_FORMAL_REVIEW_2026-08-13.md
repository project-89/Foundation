# Gain-Controlled Nonreciprocal Power — Fresh Formal Review (2026-08-13)

## Verdict

**PASS**, narrowly and creditlessly, for `LMFORMAL-0018` at source commit
`4fc7450615a1c497e2593d1b4a6bef9b18e8c67b`, submitted by event
`20260813T123921Z-LM-CORE-RIG-decision-794a71ff7ccd` and handed off at exact candidate tip
`c930eca4b8cc5b5c4dafaad7973adac414985a99`.

The accepted object is a pointwise algebraic and instantaneous-derivative theorem family. The
single scalar `gain` scales only the accepted antisymmetric residual while the reciprocal term
remains exactly `(-1/2) • kuramotoGrad`. The result supplies neither a gain-selection law nor a
global safe gain. It grants no sustained descent, boundedness, convergence, recurrence, useful
work, routing, learning, runtime, integration, capability, promotion, or rung credit.

## Independence and exact custody

- Author/integrator: `codex-sol`. Fresh referee: `fresh-lm-core-software-referee`, the
  packet-assigned `built_rig_referee`, distinct from both author and future adjudicator.
- Review began read-only at clean exact tip `c930eca`. Source commit `4fc7450` is its ancestor and
  changes only `Foundation/Rung0_Substrate/NonreciprocalFlow.lean`; the two later candidate commits
  add only the work submission and handoff state.
- The sealed source matches Git exactly: tree
  `4d9efd4f3102bcb4d31cc84d06883b3b9d1dc74a`, blob
  `250f793faf58f56e3a22429537c1f4f3df8b7d5a`, 36,113 bytes, SHA-256
  `030c004bae375f70f9b79884bbb649245f35f61161fed35149d783d45ea5efd6`.
- Removing only `request_id` and `request_sha256` from the copied formal request and hashing its
  canonical compact JSON transport independently reproduces
  `74d893e57ba37068796dd6dc3a1a2dce99a3a5be0e12cc8d73ce6da2983a7622`.
- All-ref introduction search found the candidate names introduced only by `4fc7450`; current-tree
  search found one definition of each. The twelve declared outputs are unique.
- The review used the complete non-main cache rooted at
  `/Users/parzival/.codex/worktrees/lm-formal-status-v2/.lake`, after independently matching the
  repository manifest and toolchain bytes and counting 8,112 Mathlib oleans. Lake operations were
  run serially. The `lm-hermes-controls` cache was neither used nor touched.
- A first setup-only referee session was accidentally opened on the author worktree. It was
  immediately terminalized as failed by handoff
  `20260813T124655Z-LM-CORE-RIG-handoff-1ba474d982bb`, before any source, report, review, or
  experiment action. The actual review ran under fresh session
  `20260813T124713Z-fresh-lm-core-software-referee-f8d25b3e` on the isolated referee branch.

The malformed predecessor was also handled before this successor: event
`20260813T121910Z-LM-CORE-RIG-decision-8b4ff9c83935` lawfully records `LMFORMAL-0013` as blocked
because its registered review path does not exist. No source was edited or formal object sealed for
that scar.

## Mathematical audit

### Residual-only gain and the unit seam

`gainControlledNonreciprocalFlow` is literally

`(-1/2) • kuramotoGrad K phi + gain • directNonreciprocalFlow (antisymPart K) phi`.

There is no second gain and no multiplication around the whole field. At `gain = 1`, `one_smul`
and the previously certified exact split prove equality to `directNonreciprocalFlow K phi`; the
seam is mathematical equality, not naming or prose.

### Exact rate and trajectory derivative

Inner-product linearity gives exactly

`<grad, F_gain> = (-1/2)||grad||^2 + gain * residualPower`.

The reciprocal sign and half factor are inherited visibly from the accepted split. The trajectory
theorem composes `kuramoto_hasGradientAt` with the explicit hypothesis
`HasDerivAt traj (gainControlledNonreciprocalFlow gain K (traj t)) t`; it therefore states the
actual derivative of `kuramotoEnergy K (traj s)` at one named time. The companion `deriv` theorem
uses that derivative proof rather than assuming differentiability separately.

### Total criterion and all three sign cases

The division-free equivalence is total for arbitrary real gain:

`rate <= 0` iff `gain * P <= (1/2)||grad||^2`.

The source then keeps the load-bearing cases distinct:

- `P = 0` is safe for every real gain because only the nonpositive reciprocal term remains;
- `P <= 0` is safe only under the explicit premise `0 <= gain`;
- division appears only under `0 < P`, where `le_div_iff₀` preserves the inequality direction and
  proves the exact arbitrary-real-gain threshold.

The separately named sufficient corollary also exposes `0 < P` and the threshold premise. It is
described only as pointwise sufficiency, not as a nonnegative controller interval, so no hidden
`0 <= gain` claim is made.

An independent hostile construction transposed the accepted four-site coupling. This leaves the
symmetric gradient unchanged and reverses the antisymmetric residual, producing the concrete
state `P = -4`. At `gain = -1`, its instantaneous rate is `-3 + 4 = 1`, so the nonnegative-gain
premise is demonstrably necessary. The same state makes the positive-denominator division formula
false if it is reused at negative `P`.

### Bound and finite witness

The Cauchy--Schwarz theorem is exactly the instantaneous state-dependent bound

`|gain * P| <= |gain| * ||grad|| * ||antisymmetric residual flow||`.

It contains no state-independent or temporal guarantee. On the accepted nonnegative four-site
witness, the source reuses the certified values `||grad||^2 = 6` and `P = 4`, obtaining the exact
law `-3 + 4 * gain`; at unit gain the rate is `1 > 0`. This simultaneously fixes sign, factor,
orientation, threshold direction, and nonvacuity.

## Kernel, metadata, and hostile checks

- `lake env lean Foundation/Rung0_Substrate/NonreciprocalFlow.lean`: **PASS**.
- `lake build Foundation.Rung0_Substrate.NonreciprocalFlow`: **PASS**, 8,498/8,498 jobs; only two
  inherited deprecation warnings in `Kuramoto.lean`.
- Fresh axiom harness SHA-256
  `214724c563fbd6d2f4e229cb203d8f020823c303b5709b449b32c9961aff8482`: all twelve theorem outputs
  depend on exactly `propext`, `Classical.choice`, and `Quot.sound`; all twelve `NodeMeta` objects
  are axiom-free.
- Exactly twelve `NodeMeta` objects occur in the new section. Their declarations biject the twelve
  sealed outputs; every record is rung 0, `.proven`, and tagged `LMFORMAL-0018`. Generated registry
  integration remains intentionally separate.
- `git diff --check 4fc7450^ 4fc7450`: **PASS**.
- `foundationctl check --strict`: **PASS** at 930 events and the pre-integration 292-node generated
  snapshot.

Independent hostile harness SHA-256
`c4a405df9d2223a90960caac808ad066de9eb3f057bf549cadce19e259c254ba` compiled successfully and
proved seven concrete mutation controls:

1. scaling the whole field disagrees already at `gain = 0`;
2. reversing the residual sign disagrees at unit gain;
3. replacing `-1/2` by a full `-1` gradient coefficient disagrees at unit gain;
4. reversing the positive-power threshold inequality is false on the accepted witness;
5. dividing at `P = 0` gives a false equivalence on an explicit zero coupling/state;
6. the transposed witness has actual `P = -4`, and negative gain makes its rate positive;
7. reusing the positive-denominator formula at that negative-power state gives the wrong truth
   value.

These are finite theorem-level refutations, not claims of metatheoretic impossibility.

## Disposition

The twelve sealed outputs are kernel-clean, non-duplicate, exactly source-bound, and scoped to the
registered instantaneous theorem family. A distinct trusted adjudicator may adjudicate
`LMFORMAL-0018`. This PASS authorizes no generated-view integration or broader Living Mind
conclusion.

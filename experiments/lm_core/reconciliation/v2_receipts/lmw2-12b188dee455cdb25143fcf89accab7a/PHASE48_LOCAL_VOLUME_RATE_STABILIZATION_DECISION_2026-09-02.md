# Phase48 local-volume rate stabilization — Decision

Disposition: **complete**

This Decision completes only the generation-0, credit-false Rung-0 formal source
qualification bounded by:

- WorkSpec `be2d4fddfd4a267a55d3cbcf90688ecb467c2d1ea865f7f1b49f78a9fe6793b3`;
- Candidate `b28c1ecbe593dfde702505a09cb6fd2401cb4e5dff87b6a22d0d8216013871b1`;
- PASS software Review
  `0d3f9ea33ab9c73d387410da06d4ee505e57eae3d84ddc51bc08fd36e97fa908`;
- Review report SHA-256
  `0373ab38afddc34ecdb146d642efd307b2e61f8aa539790b5738d741f2a81b9f`;
- frozen integration commit `67d403bb2d54d15809192c3a968a0f29968316c3`,
  tree `7c3c0b6a39345dc4bf328837609fa4de9a6dc0a0`.

It does not complete the Phase48 cadlag/strong-Markov frontier or the Phase51
infinite-volume frontier. It creates no scientific, empirical, runtime,
capability, safety, integration, architecture-rung, or Living Mind credit.

## Independent adjudication and causal closure

The exact WorkSpec, Candidate, and Review each pass
`foundationctl lm-work-object-check`. Their authority projection is clean, has
no blockers, is at `decision_pending`, and names `decision_maker` with next
action `publish_decision`. The launch context contains the exact Candidate, no
Decision, and no RunReceipt SHA. The prospective Decision therefore consumes
exactly the lexically ordered causal inputs:

1. `0d3f9ea33ab9c73d387410da06d4ee505e57eae3d84ddc51bc08fd36e97fa908`
2. `b28c1ecbe593dfde702505a09cb6fd2401cb4e5dff87b6a22d0d8216013871b1`
3. `be2d4fddfd4a267a55d3cbcf90688ecb467c2d1ea865f7f1b49f78a9fe6793b3`

The WorkSpec is generation 0 and engineering-gated, requires exactly one
software Review kind, does not require an immutable RunReceipt or a separate
executor, and has one Rung-0 claim ceiling. Its two dependencies are bound to
COMPLETE Decision
`432c3b9a89bab847b31eb9a7fca96c05cf866b00356e152f01802d385008ceb5`
for the `LocalSelectedStarTrace` source and COMPLETE Decision
`592d95222b23cc7c5271c55649588e71cd13b762923868704ca5171d0327b5e4`
for local-volume-rate packet-path authority.

The decision maker `fresh-lm-core-evidence-adjudicator` is distinct in actor,
session, and role from all causal custodians:

- author `codex-retention-sensitivity-v12-author`, session
  `20260902T065633Z-codex-retention-sensitivity-v12-author-584b1041`;
- producer `codex-retention-builder-v1-4`, session
  `20260902T071603Z-codex-retention-builder-v1-4-36a9f167`;
- software reviewer `fresh-lm-core-software-referee`, session
  `20260902T073752Z-fresh-lm-core-software-referee-a7487602`.

The packet assigns `fresh-lm-core-evidence-adjudicator` the `adjudicator` role,
the WorkSpec permits the `decision_maker` object role, and its required
producer/decision-maker and software-reviewer/decision-maker separations are
satisfied.

## Candidate custody and bounded execution evidence

Candidate content commit `64cbc02be17926d9a376b0b1736815439b5bdb01` /
tree `0d052e144c03968bcd2aa9489a98f2ebcddc3ab6` is the sole-parent child of
clean-main seal `0b1d981d9dc988d9886f1b58f44a5adb300877a0` / tree
`654df8c7cddfd31305a17f442a9dbdd69bb871ca`. Its delta contains exactly:

- `Foundation/Rung0_Substrate/SizeParametricStarChainJointAdaptiveProcessLocalVolumeRateStabilization.lean`,
  Git blob `096432aa80ec280e00171f31030dddf4a076d0e6`, SHA-256
  `03ce59cdbc6c427a74c818e70d79a9e49e18dc576c70e13a27d80c1407ce907f`,
  21,525 bytes and 495 newline-terminated lines;
- the compact operational receipt, Git blob
  `3d1399b0f6d6a9a0a55d76b2a4d0410343f4ea93`, SHA-256
  `51595214bc5692a188e7f555a89d6f9623ab509f203f0ce5178e62634c1f6cac`,
  and 24,228 bytes.

Those exact payload bytes survive unchanged at the frozen integration. The
Candidate content, Candidate publication, producer closure, Review report,
Review publication, reviewer closure, and post-review convergence commits are
all in the integration ancestry.

The compact operational receipt reports one bounded successful execution with
exit code zero, 7,992 stdout bytes at SHA-256
`92a286ede2cd8254ed47fcca25b85a070d62c1132ebc00c5fc141aec08e07e83`,
and empty stderr at SHA-256
`e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855`.
It binds registered command SHA-256
`08431e09c8ae11079b6f550ce6a84a04f44bd880849302723280a7fbcdb8624d`
and environment SHA-256
`4fddab1b3c58e4d3cd8850d835f7d5266822e268d10c67266006dc0983316c46`.
This operational receipt is Candidate payload evidence, not a Living Mind v2
RunReceipt authority object. None is required or present.

## Exact theorem surface accepted

The source has one import and 27 public declarations: one abbreviation, four
definitions, six noncomputable definitions, and sixteen theorems. Under the
bounded execution closure accepted by the WorkSpec and PASS Review, this
Decision accepts only the following surface:

1. At a general explicit finite-volume field/phase/site/direction address, the
   raw rate is positive and has the exact thermal spelling
   `phaseRatePrefactor * Real.exp (-(1/2) * energyIncrement)`. The existing
   active diagonal proposal wrapper recovers that scalar.
2. Rate stability is proved only at `initialCoupling`, `zeroPhase`,
   `leftBoundary`, and forward direction. At that one address the energy
   increment is `2*a`, the raw rate is exactly
   `phaseRatePrefactor * Real.exp (-a)`, and the scalar agrees across every pair
   of finite volumes.
3. For every `m > 0`, only the canonical normalized direct **phase marginal**
   of the diagonal volume=budget family is unequal to the prefix restriction
   of the volume `m+1` marginal. Its witness is positive fresh-site forward
   mass restricting to old-phase self mass while the active smaller row has
   zero phase-self mass. The `m=1` to `m=2` statement is an exact regression.

No other theorem surface is inferred from the file name, declaration names,
or those three results.

## Review observations retained as scope fences

The PASS Review has no punches, but its three observations remain attached to
this completion:

1. **Name-width observation:** “rate stabilization” is wider than the proved
   surface. Only the fixed initial-coupling, zero-phase,
   left-boundary-forward clock is volume-stable. General addressed positivity
   and a thermal formula do not imply stability under changes of field, phase,
   site, direction, history, controller, or volume.
2. **Parameter-separation observation:** physical volume and record budget are
   separated only by `LocalVolumeBudgetState`; the negative theorem returns to
   the diagonal family and increments both. It provides no fixed-budget
   comparison, full-joint nonprojectivity, transition-kernel or generator
   incompatibility, or general projectivity theorem in either direction.
3. **Execution-boundary observation:** the compact receipt seals repository,
   dependency, build-control, and cache-census identities, but does not attest
   Python, Git, Lake, or Lean executable bytes, individual `.olean` bytes, an
   arbitrary cache, or a hermetic fresh-source rebuild.

These are not defects and require no source correction. They are walls around
the accepted claim. No selector is constructed, and no selector-locality,
selector-existence, current-task compatibility, arbitrary-site,
arbitrary-direction, arbitrary-phase, arbitrary-field, learned-field,
statewise, or fixed-budget rate-stability theorem is granted. No compatible
generator, generator convergence, projectively compatible PMF family or
transition kernel, full-joint restriction, fixed-budget projectivity, or
general projectivity is granted. No process construction, Markov or
strong-Markov law, cadlag, Feller, tightness, nonexplosion or uniform
nonexplosion, cylinder-event or other convergence, infinite-volume existence,
thermodynamic limit, or learning limit is granted.

## Exact retained scope

This Decision preserves the full WorkSpec scope without widening or dropping a
path.

Read paths:

- `AXIOM_ALLOWLIST.txt`
- `Foundation`
- `ci/lean_cache.py`
- `experiments/lm_core/hypotheses/LMHYP-0004.json`
- `experiments/lm_core/hypotheses/LMHYP-0005.json`
- `experiments/lm_core/reconciliation/v2_receipts/lmw2-12b188dee455cdb25143fcf89accab7a`
- `experiments/lm_core/research_manifests/lmw2-12b188dee455cdb25143fcf89accab7a.json`
- `lake-manifest.json`
- `lakefile.toml`
- `lean-toolchain`
- `program/living_mind/work_objects/lmw2-2a8d316a09bfb20113a1a81cfa43c2ed/candidate/7bca4808c24096d6e7e5a5c0cb00e0f7fc27284cbfbd742e986da5de0bd0f252.json`
- `program/living_mind/work_objects/lmw2-2a8d316a09bfb20113a1a81cfa43c2ed/decision/432c3b9a89bab847b31eb9a7fca96c05cf866b00356e152f01802d385008ceb5.json`
- `program/living_mind/work_objects/lmw2-2a8d316a09bfb20113a1a81cfa43c2ed/review/b0fbd581af83a72c48a2fd92fa27fe3a2072b2a7d5e15d7888c42045fdc18ef0.json`
- `program/living_mind/work_objects/lmw2-2a8d316a09bfb20113a1a81cfa43c2ed/work_spec/a6452955919bdca19d7f191e1997bdd72064f2c4526c42dacb3f9cf3c999411f.json`
- `program/living_mind/work_objects/lmw2-b55a8dcb0e83382acd4f514ccd84af56/candidate/149983061dacd895eb29321851df10ce1fb55c28a10e22fb1c46a0840a36fa8b.json`
- `program/living_mind/work_objects/lmw2-b55a8dcb0e83382acd4f514ccd84af56/decision/592d95222b23cc7c5271c55649588e71cd13b762923868704ca5171d0327b5e4.json`
- `program/living_mind/work_objects/lmw2-b55a8dcb0e83382acd4f514ccd84af56/review/34ffdb8b0b589e9cf0e3b5e9512c7e315446a213ff32e43511dea7544328f66b.json`
- `program/living_mind/work_objects/lmw2-b55a8dcb0e83382acd4f514ccd84af56/work_spec/b63a76711754d1850bf900eb73c1f8ef8309f95984d9bcdb2267bcb5bba58ba2.json`
- `program/packets/LM-CORE-RIG.json`
- `program/research_backlog/RSCH-da622ed4f0e74fd717e3.json`

Write paths:

- `Foundation/Rung0_Substrate/SizeParametricStarChainJointAdaptiveProcessLocalVolumeRateStabilization.lean`
- `experiments/lm_core/reconciliation/v2_receipts/lmw2-12b188dee455cdb25143fcf89accab7a`

## Credit boundary

Completion grants exactly one effect for claim
`local-volume-rate-stabilization-source-qualification-only-v1`, with its
statement and scope copied byte-for-byte from the WorkSpec ceiling. The effect
is creditless formal source qualification at Rung 0. It does not grant selector
locality or existence, wider rate stability, process or limit theory,
projectivity beyond the exact negative phase-marginal statement, umbrella or
registry integration, empirical or scientific result, runtime or device
capability, Living Mind capability or safety, integration, or architecture-rung
credit.

No Lean or Lake command was invoked during this adjudication. No source,
Candidate, Review, operational receipt, packet, dependency object, generated
view, formal map, or main branch was changed in reaching this Decision.

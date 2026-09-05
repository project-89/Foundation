# Historical formal-projection fixture repair

User-authorized control-plane repair under `OPS-DETACHED-FIXTURE-REPAIR`.
No production controller, policy, schema, Lean source, nursery source, or
scientific claim changes. Both consumed nursery reviews remain immutable RED.

## Reproduced defect

At clean preparation commit `2f1b505b4f7154ee1074ec5ca1d40d656b374910`,
one focused developer invocation of
`tests.test_foundationctl.FormalFrontierStatusV2Tests.test_formal_projection_is_identical_across_pinned_generated_only_descendants`
failed in 21.118 seconds. The traceback ends in `foundationctl:8318` with
`KeyError: 'program/packets/OPS-DETACHED-FIXTURE-REPAIR.json'`.
This establishes the exception that the interrupted V2 batch could not print.
No full gate or consumed candidate was rerun.

The fixture loaded today's validated context but asked the projector to bind it
to historical commits `2acbfb6ed14948de9670cae06eb9696210062ed1` and
`4448ea2a6e243a6a20df29faeb1475b03301a8eb`. The new operations packet is absent
from both trees. Existing records could also have mixed later values with old
blob identities even before the missing packet made that mismatch visible.

## Repair and verification boundary

Load the complete historical claims, packets, events, proof registry, and work
registry from each exact pinned commit. Reuse the canonical immutable Git-object
batch reader. Preserve the six-path generated-only diff assertion, source-anchor
equality, and final byte-for-byte projection equality. A regression supplies the
real later packet from the failed V2 candidate, demonstrates the contamination
failure, and verifies that the historical fixture retains all original records
and values without consulting live validation or live record loading.

Run only focused developer tests before independent FATAL-capable review.
The next integration candidate must include current main ancestry, regenerated
projections, and its own green readiness receipt before one new fused review.
Never edit the old reports, retry a consumed fuse, or move main manually.

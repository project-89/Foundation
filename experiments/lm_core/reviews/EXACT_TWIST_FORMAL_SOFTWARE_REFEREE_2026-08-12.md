# Exact U(1) Twist Formal Software Referee — 2026-08-12

## Verdict

**PASS**, narrowly and creditlessly, for `LMFORMAL-0012` at submitted source commit
`0da942d2787bfae6fe43391e3b47480c0355ca8b`, bound by submission event
`20260812T183312Z-LM-CORE-RIG-decision-ae25c48813f8` and submission commit
`cfe5ba1593b4c4d528f0b5e50f5091ba54998a45`.

The accepted statement is only the exact energy identity

`twistedBondEnergy J (fun i j => chi i - chi j) phi = kuramotoEnergy J (phi - chi)`.

It gives no scientific, runtime, adapter, integration, claim, capability, promotion, or rung credit.

## Custody and source binding

- Review began on the clean submitted branch at `cfe5ba1`, tree
  `dfd1f5c8fe6b283f7aebcf22d9b6396dbfe84067`; strict validation passed at
  30 claims / 19 packets / 833 events / 18 organs / 291 Lean nodes.
- Source commit `0da942d` has one parent and changes exactly
  `Foundation/Rung0_Substrate/GaugeRooting.lean`: 31 insertions, no deletion.
- The sealed candidate source matches Git exactly: blob
  `b2b1c1e3be894310ec1aa508a7172d733cf5fb67`, 10,767 bytes, SHA-256
  `9ad94f647f13e23556f20eba11657882819f866fd620e3ee4be61bf7efb5357a`.
- `0da942d` is an ancestor of the exact submission commit. The submission event names the same
  source commit, blob, byte count, SHA-256, theorem, and NodeMeta.

## Independent formal checks

- The sign and orientation follow the committed definition
  `cos (phi_i - phi_j - Delta_ij)`: with `Delta_ij = chi_i - chi_j`, the argument is
  `(phi_i-chi_i) - (phi_j-chi_j)`. Thus the translated state is `phi-chi`, not `phi+chi`.
- Direct `lake env lean Foundation/Rung0_Substrate/GaugeRooting.lean` passed.
- `lake build Foundation.Rung0_Substrate.GaugeRooting` passed (8,502 jobs; only inherited
  deprecation warnings in `Kuramoto.lean`).
- Fresh `#print axioms` reports exactly `propext`, `Classical.choice`, and `Quot.sound` for the
  theorem; its NodeMeta depends on no axioms.
- Repository and all-ref history search found no pre-existing duplicate theorem.

## Hostile mutations

All three neighboring wrong statements failed at the intended symbolic equality, not at import or
tool setup:

1. reversed coboundary `chi_j - chi_i` with state `phi-chi`;
2. exact coboundary with no state translation;
3. doubled coboundary with only a single translation.

## Scope attacks

The statement, docstring, NodeMeta, and registered work fences consistently reject the following
overreads: pointwise inertness at fixed coordinates; exactness of every antisymmetric twist; an
arbitrary-graph curl-free/exact theorem; gradient-flow or trajectory conjugacy; routing or runtime
equivalence; SU(2), non-abelian, Wilson-loop, or plaquette conclusions; and any Living Mind
capability. `twistedTwist_active` remains compatible: an exact twist can be active at fixed
coordinates while removable by the stated coordinate translation.

## Disposition

The theorem is mathematically correct, non-duplicate, load-bearing in its sign/orientation, and
honestly scoped. A distinct adjudicator may adjudicate `LMFORMAL-0012`; no broader conclusion is
authorized by this PASS.

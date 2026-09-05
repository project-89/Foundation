# IL01 replacement validation — build passes, namespace audit fails

2026-09-05 UTC. Local owner verification is **FAIL / incomplete**. No real-owner
all-owned PASS, source acceptance, canonical qualification, main adoption,
formal-registry entry or capability credit is produced.

## Completed cache repair

Cache preparation completed at 18:01:20 UTC, committed at
9b0e87e5d5daa5afea726870ef0fb806431e639b. Its sealed result has SHA-256
3f4be376a5f6847f84ad51dabab92ecc15cc6d252b05a1b6b097b2768ed634dd.
Both isolated and restored canonical caches passed official offline checks of
8,113 Mathlib artifacts. Both COW copies passed complete byte/type/path census,
symlink-target equality and distinct regular-inode checks. The completed donor
was only read; no old authoring cache or protected Phase51 authoring cache was
modified. Canonical main now has a verified cache. This is not proof acceptance.

## The exact two-call owner check

Protocol/source commit 7cebd086ba67b5a568d08912bf6d04185a025f36 was frozen
after successful cache preparation. Invocation:

    python3 -B experiments/lm_core/formalization/il01_frozen_source_validation_v2/validate_once.py 7cebd086ba67b5a568d08912bf6d04185a025f36

The exclusive begin and both raw command records are retained in receipt/.

| Step | UTC interval | Outcome and raw log |
| --- | --- | --- |
| Fresh unchanged-owner build | 18:06:00.944216–18:06:45.741259 | Exit 0; 59,399 bytes; SHA-256 80619a4ad04a6368e4a47112882b551a1f40b78b1770aa6e49174a62b755519d |
| Actual combined literal/all-owned audit | 18:06:45.754453–18:10:15.768924 | Exit 1; 208 bytes; SHA-256 080213ae56d014915ce96aaa635d436bd63031942b41613a0fefee10cc07c6d8 |

The complete second raw log is:

    uncaught exception: Owner declaration escapes the sole namespace: Foundation.Rung0.FiniteRangeLineGraphicalProcess.RingActive.eq_1; normalized=Foundation.Rung0.FiniteRangeLineGraphicalProcess.RingActive.eq_1

There are no success markers or result.json. The driver preserved failure.json
and exited 1. Neither timeout nor budget exhaustion caused this failure.
No further compiler, audit or test invocation was performed after the stop.
The frozen protocol, driver and instrument are not patched or rerun.

## What the failure establishes

The exact compiled module contains an owned declaration outside the sole
permitted namespace, as judged by the accepted auditor's frozen module mapping
and normalized-name rule. That rule rejects it before completing the all-owned
transitive axiom census. No theorem count or complete allowlist certificate may
be inferred from the successful build or from partial traversal.

Static source investigation supports lazy generation of an inherited equation
helper, not an explicitly authored namespace escape. RingActive is defined in
FiniteRangeLineGraphicalProcess.lean:860 as index.2 < count sample index.1.
The unchanged owner's line 122 uses simpa [RingActive, hd.1]; lines 824 and 830
also unfold it. In the pinned Lean source, Meta/Tactic/Simp/SimpTheorems.lean
asks getEqnsFor? for requested definition unfolds. Meta/Eqns.lean:181–200
constructs a simple equation theorem with Eq.refl through realizeConst, and
its following code documents on-demand generation and reuse. The nonrecursive
path in Elab/PreDefinition/Eqns.lean:382–395 uses the definition's eq_1 name.
Meta/Basic.lean:2658–2680 documents realization for imported constants;
Environment.lean:2265–2280 associates serialized constants with the first
containing module. These sources explain how the inherited namespace can
survive while its newly realized helper is owned by IL01's compiled module.

This is a real source/verifier-contract incompatibility. It is not evidence
that the liveness theorem is false, and it grants no permission to ignore the
helper, add a suffix-based exemption, narrow the audit to six headlines, or
declare all remaining axioms clean. A separate reviewed repair or contract
amendment would need to distinguish authentic imported generated helpers from
arbitrary public/private escapes while retaining every-constant axiom checks.
No such repair is implemented or authorized by this failure report.

## Post-failure preservation checks

The sole owner still has SHA-256
251e5199bf947c43a736c4479ba35fc89832bd9d3c8c0357a1f153854b64428e.
The actual combined artifact still has SHA-256
8f6942146ed8ffa9b187f8307ab9883821a2f549ff70bc5248c35c1671491ab3.
All eight freshly built owner-product sizes/hashes match the pre-audit
fresh_owner_products.json; the olean SHA-256 is
7355129be6b173cfc1c820afd00c945378eff61c0ac43f859a4b4a1e5f9eb3d4.
Read-only Git checks found no tracked changes; only the new receipt directory
was untracked before this outcome report. The owner, inherited Foundation,
umbrella, toolchain, manifest, build configuration and axiom allowlist remain
unchanged. The original nine-call attempt, old FATAL, V1/V2 synthetic records,
natural-expiry custody and failed local V1 remain intact.

The source theorem's qualitative fixed-initial-state prescribed-curriculum
ceiling is unchanged. IL02 quantitative bounds and IL03 competence definitions
remain inert proposals. Finish the sole corrected independent source review,
close all custody, and preserve the failed result. Main adoption and canonical
formal qualification remain blocked; no full release gate is launched.

# IV04 / IV05 frozen instrument review

Verdict: ACCEPT, instrument scope only. One static attack; no correction requested.
Reviewed commit 627aeadd776a0e10a873ceca0dc42acb716d5542,
tree 69e44c8e5c857628fa6d5e328fd6079991eedefb.
Independent reviewing context: phase49_v2_held_report_hostile. It provided
earlier read-only scoping advice but did not author these artifacts, edit source,
open a session, register work, or run Lean.

The review covered PREREG.md, authoring_manifest.json, check.sh, axiom_audit.lean,
LMHYP-0037 and WorkSpec 3ac56f69d9974cf5200c7a99e16f9074efac242646d67757d46558897594282f
for Work lmw2-cecaa8af07cf2a6066a2c740b228758f. Both new source files were absent
from this frozen pre-proof commit. The native Work was published before source
authoring, not fabricated retrospectively from a successful compiler run.

## Resisted attacks

- Missing-module/wrong-owner escape: both modules are imported; eight IV04 and
  seven IV05 required declarations have exact owner and theorem-kind checks.
  Each module is separately audited.
- Unused admitted-definition escape: every owned constant, including unused
  definitions, has its transitive axioms checked. New axiom declarations and
  dependencies outside propext, Classical.choice, Quot.sound are rejected.
- Partial success: the final combined marker and zero return occur only after
  both audits complete. An IV04 marker alone is not bundle success; the shell
  fails on either build or audit failure.
- Vacuity: B2 controls require an accepted step whose successor remains active
  and nonaligned before a second accepted step reaches terminal count2.
  IV05 requires positive aggregate count-generator equality, not merely one
  positive term. Unsupported zero-rate replacement, phase-only specialization,
  ambient premise controls and stopped boundaries are also mandatory.
- Wrong object/chronology: the fitting new primary hypothesis covers both
  passes; deterministic supported finite paths are not stochastic support;
  matched count/full-halo premises remain; authoring, shared source adoption
  and later one-shot qualification are distinct.

## Binding limitations

The audit establishes owner/kind/axiom dependency, not proposition equivalence.
Independent exact-source review must compare all fifteen actual theorem types
and the unchanged operator/dynamics to the preregistration. A green audit of
vacuous or weakened types is insufficient.

The 150-minute/50-invocation authoring bound needs preserved operational
accounting; this checker does not enforce it. A successful combined check uses
two individual invocations. Ordinary Lean/toolchain/compiled-cache trust is
accepted; this is not a hermetic reconstruction or executable/olean-byte audit.

## Exact seals independently checked

- PREREG.md: cb7da9a8e817720a686d0b4b76cbeea0274ce6cc7cc940034079eaba06992175
- authoring_manifest.json: e6f2d29df8ec54691af0801d3fe5c6b3a67cbee9329ef76deafffec866cdf775
- check.sh: ffcc6427ab51277408ab623dd23f07559d2e904759ee2733cd879f58f802d614
- axiom_audit.lean: 1770a3b5dea8c9594b145efa6fa852b45c38513bac58311c35b76ab942d83957

No blocking defect was found and none was manufactured to satisfy the
repository adversarial slogan. This accepts the instrument and contract only,
not implementation, qualification, main adoption, or mathematical completion.

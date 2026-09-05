# Frozen-source validation V1 — preflight failure, no compiler calls

Observed and preserved 2026-09-05 UTC. This is an honest local preflight
failure, not a canonical runtime receipt, proof failure, or successful audit.

The coordinator invoked the frozen script once from clean source commit
059c0c64a4d75cd33b12e7cd53430e2f531bb109:

    python3 -B experiments/lm_core/formalization/il01_frozen_source_validation_v1/validate_once.py b66090791344d64f790537c6689f85bbb2a577c8 da8001ec8c63fcfdabe53202131d8ff0906a4db912ac398ddd39ab5794a9cb7f

The terminal returned exit 1. The observed traceback ended at line 61:

    assert (CANON / ".lake").is_dir() and not (CANON / ".lake").is_symlink()
    AssertionError

This excerpt is a transcription of the tool-reported terminal result, not a
retroactively manufactured native raw-log or RunReceipt. No run receipt begin
was written: the cache assertion precedes the exclusive receipt-directory
creation. Subsequent read-only filesystem checks at 17:38:38 UTC confirmed
that canonical /Users/parzival/workspace/foundation-main/.lake and this
validation worktree's .lake were both absent. Git remained clean.

## What ran, and what did not

Decision Git-object reading, logical-digest/empty-credit/COMPLETE validation,
and clean-source preflight ran. Zero Lean or Lake invocations occurred.
There was no cache verification, copy, download, build, combined audit, source
edit, synthetic rerun, old-runner invocation, or old-attempt reopening.
Neither receipt/ nor .lake was created in this validation worktree.

The exact repaired instrument remains independently accepted only at its
synthetic engineering scope. Native V2 COMPLETE Decision
da8001ec8c63fcfdabe53202131d8ff0906a4db912ac398ddd39ab5794a9cb7f
does not accept the real owner. Its full closed adjudication lineage is
db833767962b4d8e2a940f144110ab479db5ff54 and retains V1 BLOCKED.

The frozen real owner still has SHA-256
251e5199bf947c43a736c4479ba35fc89832bd9d3c8c0357a1f153854b64428e.
The old authoring's nine calls, failed audit, FATAL review and natural-expiry
custody record remain unchanged. No source or mathematical counterexample
was found by this failed cache preflight.

## Responsibility and stop boundary

The coordinator should have inspected the canonical cache before freezing
this one-shot protocol. Its absence is a missing execution prerequisite, not
evidence that the theorem is false or that the repaired audit is defective.

The protocol permits one invocation and no correction/retry. It is not changed
after failure. No rerun is performed, even though no compiler allowance was
spent. Preserve this failure and the original protocol/script unchanged.

A continuation needs a suitable verified cache, explicitly preflighted before
a separately authorized replacement qualification protocol. It must preserve
this failure, keep the original proof source and attempt immutable, and perform
the outstanding real literal-contract/all-owned audit. Shared source adoption
and canonical qualification remain blocked until their actual prerequisites
are met. IL02/IL03 documents are scoped proposals only, not executed phases.

The native session closes with status blocked to describe this incomplete
owner check. That closeout does not alter the earlier custody recovery or
accepted synthetic repair, and grants no source adoption or credit.

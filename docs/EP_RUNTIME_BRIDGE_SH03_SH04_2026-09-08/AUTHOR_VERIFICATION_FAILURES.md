# Preserved author verification and review findings

This file is not a referee verdict. Exact compiler inputs, raw logs and exit
receipts live under attempt/call-NNN; failures are never overwritten.

## Compiler development

Calls 001,003,005,007,009 failed on proof elaboration/tactic details. Their
successful successors retained the same frozen mathematical targets. These
are failed development checks, not refutations of the theorem statements.

## Strict namespace audit, call 012

Source candidate 41a59037 compiled all three owners but failed the frozen
all-owned audit. The rejected declaration was:

`_private.Foundation.Rung0_Substrate.BoundedSuccessorActuation.0.Foundation.Rung0.TransactionalGrowthSemantics.TransactionalGrowthOutcome.logicalState.match_1.splitter`

The proof tactic generated an auxiliary declaration under an imported
namespace. Commit 28bc3a50 changes only the three settle proof scripts to
explicit constructor/case reductions. It changes no definition, theorem
statement, contract, allowed axiom or audit predicate. Calls 013/014/015
rebuild the dependency chain. Call 012 is retained as FAILED, not erased or
relabeled as PASS; its raw-log SHA-256 is
61880ff146d1f5d909261c81a71b6388c7fda94e928f39c2f6d30cd461fbc737.

## Independent first-pass semantic finding

The independent reviewer found that candidate 41a59037's settle/safeHop
guards checked signed margin but omitted the Admissible phase domain needed
by label_is_cosine_sign. A query ending at normalized phase zero and servo
errors (0,-1) yields phase -1 with a positive true-labelled lifted margin,
although cos(-pi)=-1. The old guards would admit this out-of-domain result.

This does not refute the bounded-error success theorem: the example violates
SmallErrors. It does refute the advertised total runtime-facing guard. The
necessary correction is an explicit observed-domain check in both admission
paths, with a kernel-checked rejection/quarantine witness. No replacement
actuator, error tolerance, learning law or axiom policy is authorized. The
one semantic correction/recheck pass remains on this same authoring clock.
Final review and verification outcomes are recorded separately after they
actually complete.

## Single semantic correction pass

The completed independent first pass returned FATAL for source candidate
41a59037a60d1f32038cdd4d2f847c63f6ab5883 as written, with the domain check as
its one required semantic repair. It also retained the scalar-port/full-
Nursery distinction, per-hop versus whole-array law distinction, strict
delay < lifetime boundary, exact-phase versus sensor-noise distinction, and
the preparatory delayed-label ceiling. BUNDLE.md states each limitation.

The correction adds Admissible to both admission guards, preserves the
bounded-error positive theorems, and adds rejection proofs for the actual
all-hold-query / errors (0,-1) counterexample. Compiler call 016 failed because
the new named predicate needed its explicit Decidable instance; Lean emitted
error-recovery sorry warnings in that FAILED build, not authored proof escapes.
Call 017 compiles the corrected SH-03 owner cleanly. The original audit is
unchanged, and the failure records remain on the original shared clock.

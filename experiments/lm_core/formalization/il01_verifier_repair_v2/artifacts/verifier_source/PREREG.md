# IL01 verifier repair V2 — one bounded correction

Prospective synthetic engineering contract, 2026-09-05. User-approved verifier
repair; no real source execution or renewal of the old proof attempt.

## Preserved failure and exact correction

V1 Work lmw2-99d1dba21765cd00090f223cf3571856, WorkSpec
886432e567acf7def87f017d8f4cb49e5ebdd9e35295f2b5393859b3cabf1daf,
ran once, producing failed Candidate
7d17530e3993b9c4e4c51b15c17da7be8a25a8a70b3b0ffa73761577c3f6d6b7.
The positive synthetic owner compiled. The two-name repaired audit then exited
1 with "(interpreter) unknown declaration 'main'"; no audit success marker,
hostile cases, real owner call, or completed synthetic result exists.
Native operational receipt:
5a4195ec9b66ed4d3c44f985711786e910ba60054c0244aa35afb0619f31c31d.
Raw stdout f21c1700cd39d5419fd9cd5432e497a44561cba61ea281b5b2085d577652b4fe;
stderr 5758309db8eccd77a7a8979a21b84ced8537247c0b03cb9e99183f2cbde8c664.
Preserve that Work, Candidate, run and subsequent independent FATAL review.

Pinned Lean Elab/BuiltinCommand.lean addScopes pushes a namespace scope for
each name component, and end drops only the named number of components.
"namespace _root_.IL01AuthoringAudit" followed by "end IL01AuthoringAudit"
therefore leaves an extra scope. A rooted term reference and a namespace
declaration are not interchangeable.

Relative to the historical frozen audit, the NEW V2 copy makes exactly three
text substitutions:
1. _root_.Lean.MetaM -> _root_.Lean.Meta.MetaM;
2. _root_.Lean.getEnv -> _root_.Lean.MonadEnv.getEnv;
3. namespace _root_.IL01AuthoringAudit -> namespace IL01AuthoringAudit.

The third substitution starts the verifier's namespace at the actual top-level
of this standalone file. Every rooted term reference, strict owner namespace
guard, private-name normalization, required theorem/type check, all-owned
constant traversal, transitive axiom collection and allowlist stays unchanged.
Fixed V2 auditor SHA-256:
594ddf568780a319c88bca03a1411616cd76be8864fa4851abe6a2d881c0d06c.

## Fixed test and ceiling

One separate registered command, 600 seconds, at most 45 seconds per child,
no automatic retry. The ten synthetic outcomes and exact rejection predicates
are unchanged from V1: one positive, eight hostile fixtures, original alias
failure reproduction. Timing is a fresh engineering budget, not an extension
of IL01's expired proof attempt. The per-child cap is increased prospectively
from 25 to 45 seconds because V1's completed audit invocation brought the
whole failed test to 25.9 seconds; this changes no correctness predicate.

Fixtures use pinned Lean 4.31.0-rc1 core, not the real owner, Lake, mathlib or
protected caches. All child output goes to the native append-only run receipt.
Synthetic temporary files are generated test data only.

The inherited "IL01_LITERAL_CONTRACT_AND_AUTHORING_CHECK_OK" line printed by
the audit is NOT evidence of literal contract acceptance in these synthetic
runs: their six required theorems deliberately have type True, and the actual
expected_contract.lean is not appended here. Only the named synthetic guards
are tested. The broader all-owned loop receives static inspection; the suite
does not separately place every axiom attack in an unused private helper.
Actual qualification must append the unchanged frozen expected_contract.lean
and test the exact real owner in separately authorized work.

This is the one corrected instrument qualification/recheck, not an unlimited
review loop. Freeze the result even on failure. Independent review and a
distinct credit-false Decision precede adoption. No real owner edit or call,
old runner/begin/resume, source acceptance, hypothesis support, NodeMeta,
umbrella, architecture, runtime, scientific, integration or rung credit.

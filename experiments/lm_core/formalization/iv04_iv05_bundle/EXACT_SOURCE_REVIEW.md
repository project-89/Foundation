# IV04 / IV05 exact-source review

Verdict: PASS for the frozen source contract. No source correction required.
This is the single combined independent source attack; no corrected recheck
was consumed. Reviewer: fresh iv0405_exact_source_review context. Root archives
this reviewer-supplied report under existing builder custody; root is not its
independent reviewer.

Reviewed commit: 242e53da5f8de41868ed1c00a089df069084e710
Tree: d8cda0009352f335034f6570c4d5c3408c1e1b24
Sole parent: 627aeadd776a0e10a873ceca0dc42acb716d5542

Exact committed SHA256 seals:
- IV04: 46b0a0f34d2bf5b548bbdc8d5a1515e557fc7cc28d10bd75b6c4a0ad863f1ec5
- IV05: 32d9f0df753068aff8a1e51bf4fbd4f29c03a76eb9b64614daf891dcdd865252
- Final log: 311068003573285be862d290cd4f1a173b94309dc2c69f090c1efa7452eabed8
- Ledger: 6db876cd5d3017d62ca1b6ac476b3ab846eae4d9aa69426bc49ecaf4dd97ab86

Exactly nine additions: two sources, ledger, six complete diagnostic logs.
No old source, frozen preregistration, authoring manifest, checker or audit changed.

## Substantive attack findings

All eight IV04 and seven IV05 mandatory propositions match the frozen prereg.
Both sources were read completely; load-bearing upstream definitions/proofs
were inspected directly.

- IV04 uses the original policy-driven update. Its canonical root is initialPhase,
  not an arbitrary phase root. The B2/V4-V5 intermediate state has count1 and is
  explicitly active/nonaligned, eliminating terminal vacuity. Both accepted
  rates are positive; the second state is terminal; intermediate site7 preserves
  exact history and strict core.
- Support is essential: total primitive advance can install an unsupported
  phase. The uniform-quarter control proves zero physical rate, unchanged
  count, active alignment and failure of sharp goodness. It is not a
  counterexample to supported finite-path closure.
- IV05 defines the actual all-phase-destination joint-update pushforward.
  Its addressed identity uses upstream sparse-support reindexing and
  advance_self, not a renamed phase-only operator. Outside-core cancellation
  uses exact history/core preservation.
- The positive regression proves strict positivity of both complete
  B1/r2/V3-V4 count-observable sums, not merely one positive rate. Phase-only
  recovery, terminal zero and zero-budget stopping despite a present selector
  are explicit.
- The site3/site7 controls remain individual ambient count contributions with
  unchanged cores: neither aggregate cross-volume inequality nor a reachable
  path obstruction follows.

No FATAL source-contract defect identified; none manufactured.

## Build and audit evidence

The committed final log reports 8600 successful build jobs and:
```text
IV04_AUTHORING_AXIOM_AUDIT_OK theorems=29 forbidden=0 required=8
IV05_AUTHORING_AXIOM_AUDIT_OK theorems=19 forbidden=0 required=7
IV04_IV05_BUNDLE_AUTHORING_CHECK_OK passes=2
```

Module counts include generated auxiliary declarations. All six diagnostic
hashes match the ledger. Failures2 and4 preserve the described elaboration
errors. Seven invocations and23m37s are within the frozen50/150-minute budget.
Raw compiler whitespace is retained as evidence, not silently normalized.

## Limits

Count remains global bookkeeping. Equal counts and full-halo phases remain
hypotheses, including in the reachable corollary. This does not establish an
autonomous Markov process on count plus strict core alone, stochastic
reachability, cross-volume coupling, normalized kernels, path laws, semigroups,
or infinite-volume existence.

Fresh procedural independence is not independent execution or scientific
replication. The audit uses ordinary trusted compiled-cache/toolchain
assumptions, not hermetic reconstruction or byte-level olean attestation.
No canonical qualification, adoption, registry, capability, architecture or
rung credit follows.

The reviewer performed no writes, compiler calls, sessions or gates. Its
scope is exact source commit242e53da, not subsequently added reports or the
future qualification manifest.

# EP V4 engineering-authority envelope 007 software Review

Verdict: **PASS**  
Review kind: `software`  
Reviewer: `fresh-lm-core-software-referee` / `software_reviewer`

## Exact target and method

This is an independent static review of Work
`lmw2-6e8c3e024b249a487d8f9b55d1002bce`, WorkSpec
`bd8e8cf2f83a57b980382b4d7b15a43875c01c250cf22d9d63de03b89b5ee561`,
and Candidate
`e32b0a289696143e51a19ae334ed83764d37ee3dcac98caad7a8eafc7e2351c0`.
The sealed Candidate is commit
`a129a87d2290151040d57c891bf8bd302a134dd0`, tree
`bc38ee0f193981fe6275bf7be86a34e2d222d1a6`; the exact clean producer tip is
`732502a2686d20c8fefc6374cbb4845a92257d2f`, tree
`3ea1bde2ce71ddbb489e5461323fe215510363ce`.

The review read only committed Work, Candidate, receipt, envelope, source
authority objects, and scars. It did not rerun the registered command, invoke
tests, a validator, a strict check, a render, or any scientific path. It did
not read or disclose private nonce material.

## Candidate and modified-plus-untracked inventory

The WorkSpec and Candidate governance digests reproduce their filenames. The
Candidate has exactly three changed paths:

1. added `scientific_005_readiness_failure/scar.json`;
2. added the governed envelope-007 operational receipt; and
3. modified `engineering_authority_envelope.json`.

Every Candidate inventory byte count, SHA-256, Git blob, mode, and change kind
matches the exact producer tree. The focused receipt is
`e47727f5e57060dece29eae2fdfba56f706661911476e1e865e3dfb5c64f1741`,
records exit code zero with empty stderr, and binds authority commit/tree
`781ac421a88d8cc9dd76a906ea6be7ed5ee39915` /
`8df64ee75e2a57d3a793814e328b994afe4fa996`.

The immutable encoded producer source contains exactly two governed postimage
payload keys: the new scar and the modified envelope. Its census is
`git ls-files --modified --others --exclude-standard`, followed by equality to
the sorted two payload keys. Thus it observes both the tracked modification and
the untracked addition that defeated envelope 006. Both embedded postimages
are byte-identical to the Candidate tree. The operational receipt is added by
the governed runner after the exact two source postimages and is correctly the
third Candidate path.

## Envelope identity, self-seal, and source bindings

The envelope file is 6,662 bytes with SHA-256
`759dedf7188424d4efbe608d4b06bc25d08c366ee63da8bafb93412c2cf02163`.
Its RFC-8785 closed-domain preimage reproduces embedded self-digest
`40f1dfce907a1d277b76dd32ed7129564fb0e4dff2e5e2ecac96146426cd3de8`.
The identity is freshly `EP_V4_ENGINEERING_AUTHORITY_007`; its public nonce
commitment is a lowercase 64-hex SHA-256 distinct from envelope 005. No nonce
reveal is present or was inspected.

All frozen freeze, preregistration, seed-manifest, runtime wrapper, lock, and
nine implementation path hashes match the exact producer tree. The only two
implementation-hash updates are:

- `common.py` ->
  `c4196de84a4884c079e1bb838c9900cf8925976137440a858c6198c5aa784242`;
- `tests/test_v4_runner.py` ->
  `d4b40f5c3b837152146ad7646a1bd3511437fcc7e9e57a1966e1464abe418e9e`.

Those are exactly the two governed implementation paths in corrected adapter
source Candidate
`e9930f1838efcb77ff9b854ca738d96396cbba58e3357977188facf4b14aec48`.
Its independent PASS Review and COMPLETE Decision
`8399763b77dbd51cbf3cc1e690b2fdbadb80a41c0b4d621ff78e085cccf78aff`
grant only credit-false rung-0 source custody. The envelope and WorkSpec bind
that Decision together with the unchanged runner-source and formal-basis
Decisions; all referenced governance digests reproduce their object names.

## Preserved scars and frozen ceiling

The exact tree preserves the 003 failed partial-run corpus and failed
pre-execution authority objects, all credit-false and without RunReceipt or
scientific credit. It preserves the 004 custody failure, its exact receipt and
state, the false-paused correction chain, and quarantined invalid-role
handoffs, with retry forbidden and no RNG, lease, or output.

The new scar binds the spent 005 readiness boundary, corrected adapter source,
blocked adapter-source 001 Candidate/FATAL Review/Decision, and blocked
envelope 006 Candidate/FATAL Review/Decision. Its handoff file hash is exact;
it records no lease, output, scientific RNG, RunReceipt, retry authority, or
credit. Every referenced object digest reproduces its filename.

Relative to envelope 005, the only changed JSON leaves are the two
implementation hashes, envelope identity, self-digest, public commitment, and
the source-authority list. Schema, one-shot policy, failed predecessor,
environment, runtime, launch policy, claim ceiling, and all three negative
authority/credit booleans remain byte-semantically unchanged. There is no
scope, claim, execution, science, result, capability, or credit widening.

## Disposition

**PASS with no punches.** The Candidate supports only the preregistered,
credit-false engineering-envelope claim. It does not itself authorize
execution, scientific seed use, a lease, output, RNG, RunReceipt, result,
scientific finding, capability credit, or integration credit.

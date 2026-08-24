# EP V4 engineering-authority envelope 008 recovery software Review

Verdict: **PASS**  
Review kind: `software`  
Reviewer: `fresh-ep-v4-envelope008-recovery-software-referee` / `software_reviewer`

## Exact target and method

This is a fresh independent static review of Work
`lmw2-cc1068d752205b9992c66e010c1ba781`, WorkSpec
`4def7f4940bb65ab94f578be50e4597208144796d39240e98c69241c973c2819`,
and Candidate
`855c4d870195bff1c9264720b35fe08fcdbd860dfac070e31858414b97a7309d`.
The sealed Candidate is commit
`aea47742fcd7998a460ba68385a2b263f2af0dbd`, tree
`45e104de2b7c9bfa083d7aeedeef9cfca9b89899`; the exact green closed producer
tip is `e39f3eeda026c207a2fb501b6c9dc0e6b535a765`, tree
`23ebb1762e57e8dd7251e714977dae7fa710d511`.

The review read only sealed Work, Candidate, source-authority, receipt,
envelope, scar, and Git-tree bytes. It did not rerun the registered command,
tests, a validator, a strict check, a render, or a scientific path. It did not
read, derive, copy, or disclose any private nonce reveal, raw launch argument,
or environment payload.

## Candidate inventory and producer census

The WorkSpec and Candidate governance digests reproduce their filenames. The
Candidate has exactly three changed paths:

1. added `experiments/lm_core/reconciliation/ep_v4_scars/envelope_008_successor/scar.json`;
2. added the governed envelope-008 operational receipt; and
3. modified `experiments/lm_core/two_slot_delay_covariance_v4/engineering_authority_envelope.json`.

Every Candidate inventory byte count, SHA-256, Git blob, mode, and change kind
matches the exact Candidate tree. The operational receipt is green: exit code
zero, `passed: true`, `command_outcome: passed`, empty stderr, exact expected
environment digest, and authority commit/tree
`4582206050591069596796db567559c50856bc62` /
`9822a4bafb086b89c54ffd244133d350dfc61a6f`. Its file SHA-256 is
`b2f63ecd61afdc7833264b3c286701c29d57f1376b83702362ea6220ccba8b10`.

The immutable encoded producer source uses
`git ls-files --modified --others --exclude-standard` and requires its sorted
result to equal the two governed source postimages: the modified envelope and
the new scar. Thus the source explicitly counts both tracked modifications and
untracked additions. The runner-added receipt is correctly the third Candidate
path. Both quarantined poison tips named by the sealed scar are non-ancestors
of the Candidate commit.

## Exact source authority and frozen bindings

The WorkSpec dependencies exactly equal the envelope's required source
authorities: generation-1 authorization-source Decision
`2905b6e4d2320662fafb0b2794933da30ce93e68d37e8f60e4dee1864f33aaab`,
the runner-source Decision, and the formal-basis Decision. Each dependency
tuple is byte-bound by work ID, WorkSpec digest, and Decision digest.

The generation-1 source Decision is COMPLETE and has exactly one grant effect
for claim
`two-slot-ep-v4-noncircular-authorization-source-successor-only`. Its write
scope includes exactly the required four frozen source paths:

- `experiments/lm_core/two_slot_delay_covariance_v4/README.md`;
- `experiments/lm_core/two_slot_delay_covariance_v4/common.py`;
- `experiments/lm_core/two_slot_delay_covariance_v4/execution_authorization.schema.json`; and
- `experiments/lm_core/two_slot_delay_covariance_v4/tests/test_v4_runner.py`.

The current SHA-256 values of those four paths equal the corresponding
envelope bindings. The Decision grants only credit-false rung-0 source custody
and explicitly excludes envelope, execution, seed, lease, output, RNG,
RunReceipt, result, scientific, architecture, safety, Nursery, device, and
capability credit.

## Envelope identity, self-seal, and scar

The envelope is 6,662 bytes with file SHA-256
`092c358ae397cbbe1dab57843649e15f07e2f4dc48c171ba40564b877bf9c57c`.
Independent canonical hashing of the object with its self-digest field removed
reproduces embedded self-digest
`888565b4a0c8fe67d8926b373764cc9b625225ecb756505e0715800916378af7`.
Its identity is `EP_V4_ENGINEERING_AUTHORITY_008`. The sealed public launch
commitment is present in the required lowercase digest shape; no private reveal
is present or inspected.

All freeze, preregistration, seed-manifest, runtime, lock, and implementation
bindings remain exact. The successor scar is 3,927 bytes with SHA-256
`2ffa7d4d48a27079a5c03828c131b9e6cd1d76e359be6ff5a664b50598a256e6`.
It preserves envelope 007 as scientifically unusable, scientific 007 as
nonce-burned and retry-forbidden with no lease/output/RNG/RunReceipt, both
source-attestation generations, the generation-1 pre-dispatch refusal scar,
and the earlier custody/readiness scars. The scar preserves only public
commitments and digests, never a nonce value.

The envelope remains credit-false, one-shot, engineering-authority-only, and
explicitly false for execution authorization and scientific seed use. Its
launch policy still requires separate execution, immutable RunReceipt custody,
the four independent scientific review kinds, the frozen lease ceiling, and
the frozen output ceiling. There is no scope, claim, execution, science,
result, integration, architecture, capability, or credit widening.

## Disposition

**PASS with no punches.** The sealed Candidate supports only the registered
credit-false engineering-envelope claim. It does not itself authorize
execution, nonce reveal, scientific seed use, a lease, output, RNG,
RunReceipt, result, scientific finding, capability credit, or integration
credit.

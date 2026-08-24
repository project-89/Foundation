# EP V4 engineering-authority envelope 008 software Review

Verdict: **PASS**  
Review kind: `software`  
Reviewer: `fresh-ep-v4-envelope008-software-referee` / `software_reviewer`

## Exact target and static method

This is an independent static review of Work
`lmw2-cc1068d752205b9992c66e010c1ba781`, generation-0 WorkSpec
`4def7f4940bb65ab94f578be50e4597208144796d39240e98c69241c973c2819`,
and Candidate
`855c4d870195bff1c9264720b35fe08fcdbd860dfac070e31858414b97a7309d`.
The Candidate commit is
`aea47742fcd7998a460ba68385a2b263f2af0dbd`, tree
`45e104de2b7c9bfa083d7aeedeef9cfca9b89899`; the exact closed producer tip is
`e39f3eeda026c207a2fb501b6c9dc0e6b535a765`, tree
`23ebb1762e57e8dd7251e714977dae7fa710d511`.

The review read committed Work, Candidate, receipt, envelope, scar, and source
authority objects only. It did not rerun the registered command, tests, an
object validator, a strict check, a render, or any scientific path. It did not
read a nonce reveal or private nonce material and did not inspect runtime argv
or environment material for scientific execution.

## Candidate inventory and receipt

The Candidate contains exactly three changed paths relative to clean
registration parent `4582206050591069596796db567559c50856bc62`:

1. added `ep_v4_scars/envelope_008_successor/scar.json`;
2. added the envelope-008 operational receipt; and
3. modified `engineering_authority_envelope.json`.

The Candidate inventory records the exact change kind, mode, Git blob, byte
count, and SHA-256 for all three paths. The focused receipt has SHA-256
`b2f63ecd61afdc7833264b3c286701c29d57f1376b83702362ea6220ccba8b10`,
records exit code zero, 436 stdout bytes with SHA-256
`42c6b464929d9dd2b6861069a606302e1de2c905d74502f02485bc20d72ba0ad`,
and empty stderr. Static inspection of the decoded producer source confirms
the exact census invocation is the argument-vector equivalent of
`git ls-files --modified --others --exclude-standard`, followed by equality to
the sorted payload paths; there is no tracked-only `git diff --name-only`
census.

## Frozen claim, envelope seal, and sources

The Work claim is exactly
`two-slot-delay-covariance-v4-engineering-authority-envelope-v2` with the
frozen statement: “A credit-false static engineering envelope for at most one
later governed V4 scientific WorkSpec; this envelope alone authorizes no
execution or scientific seed use.” The WorkSpec dependencies equal exactly the
sorted three source authorities in the envelope: generation-1 source
attestation, runner source, and formal basis.

The envelope file is 6,662 bytes with raw SHA-256
`092c358ae397cbbe1dab57843649e15f07e2f4dc48c171ba40564b877bf9c57c`.
Removing only `envelope_sha256` and applying the registered sorted compact JSON
self-seal reproduces
`888565b4a0c8fe67d8926b373764cc9b625225ecb756505e0715800916378af7`.
All nine implementation bindings match the exact producer tree. Identity is
`EP_V4_ENGINEERING_AUTHORITY_008`; its public commitment is a lowercase
64-hex SHA-256 distinct from envelope 007. Freshness was checked only by public
commitment comparison; no nonce material was accessed.

The generation-1 authority tuple is Work
`lmw2-38edeebb227a64b7cf77e34e692b6ca8`, WorkSpec
`7ff6c7c86974b4f28b3d3866c20fc0863f1697088b7c951ef8657f972b221619`,
COMPLETE Decision
`2905b6e4d2320662fafb0b2794933da30ce93e68d37e8f60e4dee1864f33aaab`.
That Decision has one grant for exact claim
`two-slot-ep-v4-noncircular-authorization-source-successor-only`. Its write
scope contains the receipt root and all four required paths: `README.md`,
`common.py`, `execution_authorization.schema.json`, and
`tests/test_v4_runner.py`. The other two dependency tuples are unchanged and
their exact Decision objects are present.

## Successor scar and poison quarantine

The successor scar is 3,927 bytes with SHA-256
`2ffa7d4d48a27079a5c03828c131b9e6cd1d76e359be6ff5a664b50598a256e6`.
It binds scientific 007's blocked Candidate, Review, Decision and receipt,
including nonce exposure, no preserved nonce value, zero retry, and no lease,
output, scientific RNG, or RunReceipt. It also binds the generation-0 corrected
Decision, the valid recovery Review, generation-1 PASS Review, exact
predispatch refusal scar, and COMPLETE generation-1 source Decision. All four
older 004/005 scar hashes reproduce from the producer tree.

The quarantined invalid-Review tip
`60f7d5c284fb5caad85c8d9b310e4acf922e06a5` and rejected-adjudication tip
`b1e8cef93046970ca6466caec2f8f0544986440d` are both non-ancestors of the
producer tip. The generation-1 WorkSpec, Candidate, valid PASS Review, and
COMPLETE Decision contain no reference to invalid Review
`1c25cec3290618b5a7e661e221c5ae2b87cc6d79e3e75fe01de7a8c3d5193ea2`.

## Frozen stop and disposition

No P0 punch or scientific invalidity is present. Under the frozen stop rule,
the verdict is **PASS with no punches**. The Candidate supports only the exact
credit-false engineering-envelope claim. It grants no execution readiness,
nonce reveal, scientific seed use, lease, output, RNG, RunReceipt, result,
scientific finding, integration, architecture, Nursery, device, or capability
credit.

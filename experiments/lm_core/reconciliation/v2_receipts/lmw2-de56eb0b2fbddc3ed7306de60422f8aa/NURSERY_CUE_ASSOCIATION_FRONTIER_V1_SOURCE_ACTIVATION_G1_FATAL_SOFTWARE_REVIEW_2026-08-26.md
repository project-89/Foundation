# Nursery cue-association frontier V1 generation-1 terminal software Review

Verdict: **FATAL**  
Review kind: `software`  
Reviewer: `cue-association-g1-static-software-referee` / `software_reviewer`

## Exact target and method

This is an independent static Review of Work
`lmw2-de56eb0b2fbddc3ed7306de60422f8aa`, generation-1 WorkSpec
`460e5f9166eb2070fde6a1758261f9697c3e60a2e60fc9b8be8bda747b123df2`,
and failed Candidate
`eacebba0a11bb60e0393f80ce622182646d9650a18c115b7ac806d4c1e2119c0`.
It read sealed objects, exact Git identities, the committed focused receipt,
and the immutable runtime receipt and complete streams. It ran no test,
checker, experiment, publisher, recovery, Decision, or scientific seed and did
not mutate `main`.

## Object, Candidate, and receipt authentication

The 17196-byte WorkSpec recomputes to its stated object digest. The Candidate
object is stable JSON of 3002 bytes, file SHA-256
`d4ab6969f0c952b2990fc3a7d3f999c56ffe63b72e6aaa2169c235a5d2c15759`,
blob `2bd12ff10e142040cd29d5f125950201ab117181`, and independently
recomputes to its stated object digest.

Candidate commit `b9f4d044b82fd3bb3774eee787a33a1e7e8ef564`, tree
`ca445a29defb6fce2d7a9d3de8a30a2a5fe4cff5`, is a sole-parent child of
the clean authority commit `fe72c719fbaa5392aaf155f36163d4347d836881`,
tree `29940572a6d55d42ac9cb2916c4f7296ac1227d8`. It changes exactly one
path: the focused operational receipt. The Candidate was published at
`173e842e25aa1e7b0ff6cb9859882932c82fdb61`, tree
`93ff8a41cba54191bbd0239ec4046b9c26f94e85`; its clean closed run branch
ends at `c97f1cb3d3275325a00c210717b5e74c0fce4c82`, tree
`b40530471a3f4db94e726f8158b89760478f77be`.

The focused receipt is 10291 bytes, blob
`3b64c3fa962ed31f11285bfc4f9ce9090ea9c8aa`, SHA-256
`7fe8c69fdfdcec1684ec0d96ebc1f3a6c2ae03c85e971c014378c327ab42f101`.
It binds the exact generation-1 command and environment, failed outcome, exit
code `1`, zero-byte stdout, and the complete 129-byte stderr.

The immutable 12836-byte runtime receipt has file SHA-256
`f2b73f36c4cbba9336fb3a61d93f497a753f48dd010d22a7089cfa789adaac08`
and recomputes to its sealed receipt digest
`a76887c2ebcf18271320a42560f7991764f18fb0bdb4ee931beaae995aa72591`.
It binds the same authority, WorkSpec, command, environment, Candidate and
publication commits; duration `142.545438` seconds; exit code `1`; no timeout,
signal, truncation, lifecycle error, or cleanup error; clean terminal Git
status; and `credit: false`. Stdout is empty with SHA-256
`e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855`.
Stderr has SHA-256
`1a862969c1f35783d1e127bca48f1a14e301bd7ba182e9898dcccfdb50248c18`
and says exactly:

```text
Traceback (most recent call last):
  File "<string>", line 1, in <module>
  File "<string>", line 33, in <module>
AssertionError
```

## Exact failed predicate and current postimages

Line 33 is:

```python
assert gout('diff','--name-only','--no-renames',BASE,'HEAD','--',*PATHS)==b''
```

That predicate asks generation 1 to see the generation-0 base preimages at the
current authority commit. It is stale. The compact base-to-donor reconstruction
still contains exactly the frozen 16 paths and reproduces inventory SHA-256
`fee62dc4da794240e47fe227eb7e87f692a62437bbd722ec3b8a1e32fdb4eee2`.
But all 16 paths differ between base
`463d8d0f8c4b6c6637f0d13d355825426dd78000` and current authority
`fe72c719fbaa5392aaf155f36163d4347d836881`, while the current-authority
versus donor `20634f98ac325dda40def7729fd0d4cd65c6eaff` diff over those paths is
empty. Every current path is already mode-, blob-, byte-, and SHA-256-identical
to the donor postimage.

This is accounted lineage, not unexplained drift: generation-0 Candidate source
commit `a72b4d413e40f3a8d72a01544b9a03a31467c435`, its terminal FATAL Review
`845672c274a050cc2a0ea6bc2ecb812ec06f11ecf33f88c6070210dc1b564a6a`,
and corrected Decision
`7f84a9ae48dbe9ee2153fcb975c394087e1b506e455bf00ca0d208684709b149`
all precede the generation-1 authority in the canonical lineage. The earlier
Decision denied generation-0 qualification and activation while authorizing a
narrow generation-1 correction; it did not erase the exact source bytes
already present in that lineage.

## Control-flow boundary

The failure precedes every mutation and test. Donor restoration begins at line
39. The fail-closed cache census begins at line 55. The 11-test source contract,
6-test hostile route suite, and 34-test publisher suite begin at lines 60, 61,
and 63. The PASS record is line 67. Because execution stopped at line 33:

- no restore or source staging occurred;
- no cache baseline was taken;
- none of the 51 intended test invocations ran;
- no synthetic or scientific seed was accessed; and
- no source qualification, protected activation, or PASS record exists.

The receipt-only Candidate and empty stdout agree with that boundary. Prior
generation-0 test evidence cannot be laundered into this generation-1 terminal
command.

## P0 punch — `STALE_PREIMAGE_TRANSPLANT_ON_POSTIMAGE_MAIN`

Generation 1 preserved a pre-transplant assertion and restore block after the
exact donor postimages had already entered its clean authority lineage. The
assertion therefore rejects the correct current state before the cache census
or any test. The registered command is terminally failed, so both source
qualification and protected activation are denied.

No experiment result, empirical finding, learned recall, association, basin,
capacity, generic-NPD, source qualification, protected activation, execution,
publication, capability, safety, Nursery, Living Mind, or architecture-rung
credit is granted.

## Narrow successor boundary

A separate generation-2 successor may replace only the stale preimage and
transplant block (lines 33-42) with fail-closed authentication that all 16
current authority paths exactly equal the frozen donor postimages. It must not
restore, stage, or rewrite those paths; a successful execution must therefore
produce a receipt-only Candidate. Preserve the generation-1 exact cache census,
the three dependency and authority identities, the same 11+6+34 test
composition, synthetic seed 990307 only, 240-second internal wall, clean-state
checks, combined qualification-plus-protected-activation boundary, exact donor
inventory, environment, custody, scope, credit ceiling, and every
no-science/no-publication prohibition. This Review grants no successor
authority and stops before Decision.

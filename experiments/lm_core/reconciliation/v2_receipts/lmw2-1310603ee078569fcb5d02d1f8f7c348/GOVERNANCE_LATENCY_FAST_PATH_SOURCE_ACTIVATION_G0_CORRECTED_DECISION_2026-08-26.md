# Governance latency fast path source activation G0 — corrected Decision

Date: 2026-08-26 (America/Vancouver)
Disposition: **CORRECTED**, generation 0 denied

## Ruling

Generation-0 Work `lmw2-1310603ee078569fcb5d02d1f8f7c348` is
corrected. Its sealed Candidate failed its only registered command, and the
sole independent software Review is FATAL. Generation 0 therefore earns no
exact-byte source qualification, protected activation, activation, credit, or
integration.

Exactly one correction edge authorizes a separately authored generation-1
WorkSpec. Generation 1 may change only the false absolute cache-absence
predicate into a fail-closed equality check over exact pre-command and
post-command cache censuses. The inherited pre-command census may contain only
the command-center CPython 3.14 control-plane cache family; every new, removed,
renamed, relocated, kind-shifted, or byte-changed cache entry must fail. This
Decision does not authorize reuse of the failed Candidate or direct execution.

## Exact causal chain

- WorkSpec generation 0:
  `dccb62b75af1b73036955f5e176f0816425e5e12fd1f3c27cf0af68fd290da16`
- Candidate:
  `777389797bc0201d3f74cf88460772f861cf2847cbf850c4051ac32c4b9a4ce7`
- Candidate commit/tree:
  `96a58f6ffcc4f61d5fd1b6d719fa5a670d7b612e` /
  `6fca108eb2098afb99806182d9ce5f847ffed7c3`
- Candidate publication commit/tree:
  `8979468ecc04118443e40588c2151d55791454f8` /
  `ee977959d1d7a3cc81803f59a8d0a2638915a59f`
- FATAL software Review:
  `2a00f05ce866b0364f67c8b323162f9dd084e6ca9f394c068b3c1dde300e05f9`
- Settled Review tip/tree:
  `5b648ed63d8bdece4486558beb9ce66cd93053ba` /
  `ac951e2425bdc43cbb6a0b6c9c9d20ac017592c8`

## Static finding

The command completed all 67 intended tests with `OK` and passed its
post-test Git checks before failing at the next assertion. That assertion
demanded global absence of every `__pycache__` directory and `.pyc` file below
the command-center and tests roots.

The FATAL Review binds the preserved matches to the inherited command-center
CPython 3.14 control-plane cache family:

- `command_center/__pycache__/`
- `command_center/__pycache__/__init__.cpython-314.pyc`
- `command_center/__pycache__/work_slots.cpython-314.pyc`
- `command_center/__pycache__/work_objects.cpython-314.pyc`

The registered test child is authenticated CPython 3.12.11, requires isolated
and no-bytecode flags, and receives `PYTHONDONTWRITEBYTECODE=1`. The absolute
absence predicate therefore measured inherited ambient control-plane state,
not whether the candidate-side command created or altered a cache. The command
still exited `1` and emitted no PASS object, so the preceding test success and
exact donor identity cannot be laundered into qualification or activation.

## Sole authorized correction

Generation 1 may replace only the absolute-zero assertion with this
fail-closed census comparison:

1. Immediately before candidate-side source mutation or test execution,
   enumerate every `__pycache__` directory and `.pyc` file below the same
   command-center and tests roots.
2. Fail unless every inherited entry is confined to the command-center
   `__pycache__` CPython 3.14 family. Bind each entry by root-relative path and
   entry kind and, for every file, exact mode, byte count, and SHA-256.
3. After the existing tests and post-test Git checks, repeat the identical
   census and require exact equality with the pre-command census.
4. Reject every new, removed, renamed, relocated, kind-shifted, mode-changed,
   size-changed, or byte-changed matching entry, including ignored entries.

No cleanup, deletion, baseline laundering, widened cache family, weakened
comparison, extra scan root, or excluded matching entry is authorized.

## Frozen generation-1 surface

Generation 1 must preserve byte-for-byte and semantically unchanged:

- the exact five donor postimages at
  `1ed84e3b995f484c0ad91345e84453f90ca65375` / tree
  `7c557f84d899aa7d0ae27e5e175bacb5c1234699` and compact inventory SHA-256
  `061356f8bed59144e9ec14ee8a388f41960ce854f40c3b78648456b4b9d936e3`;
- the exact claim and question, two dependencies and authority identities,
  scope and scheduling, roles and role separations of generation 0;
- the same 67-test composition, authenticated CPython 3.12.11 runtime,
  environment binding, 120-second internal wall, and registered external
  custody bounds;
- the donor/preimage authentication, staging and cleanliness checks, combined
  exact-byte source-qualification/protected-activation boundary, receipt
  fields, and every no-science/no-recovery/no-publication prohibition.

Only the generation transition metadata, separately independent author
identity, and exact command-argv and object hashes necessarily induced by the
authorized cache-census correction may differ. Any other delta lies outside
this correction edge and requires new authority.

## Boundary

This Decision has no integration target and no supersession edge. Its sole
credit effect denies the exact generation-0 rung-0 claim. It grants no
exact-byte source qualification, protected activation, activation, execution,
recovery, result publication, scientific or empirical finding, theorem,
Nursery, Living Mind, architecture, safety, capability, or integration credit.

The adjudication was static. It ran no command, test, checker, validator,
publisher, recovery path, or science. A generation-1 WorkSpec must be authored,
registered, produced, independently reviewed, and decided in its own custody.

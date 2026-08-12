# Grounded-symbol minimal causal core v1.2 — fresh preregistration review

**Verdict:** PASS — design only

**Work:** `LMWORK-0029`

**Reviewed source commit:**
`1345744dde9f160243dca7977389f1045e5f868b`

**Reviewed submitted HEAD:**
`5ff7fe10db55a3833a11f53c4923da84f3fc67b8`

**Reviewed file:**
`experiments/lm_core/protocols/GROUNDED_SYMBOL_MINIMAL_CAUSAL_CORE_V1_2.md`

**File SHA-256:**
`cdb156bb1819593532a097fda346c7a0be94bc6a204195e719d5025017aa2306`

**Size:** 11,955 bytes; 250 lines

The reviewer did not author v1.2, build an implementation, choose a seed, run a
pilot or scientific process, submit the work, adjudicate it, or participate in
the predecessor v1/v1.1 authoring. The review was a fresh static/diff-focused
attack on the exact submitted design.

## Identity and scope

The four predecessor commit/blob/SHA-256 identities quoted by v1.2 match their
canonical Foundation objects. Source commit `1345744` adds only the v1.2
protocol. The submitted worktree was clean. The semantic delta is confined to
replacing the invalid N2 inversion with a fixed organism-facing request and
preserving the already-reviewed N4 law. No runner, implementation, seed, pilot,
result, command, integration, or credit exists.

## N2 attack result

N2 requires the complete organism-facing request to be byte-identical across
all 32 score items, not merely to carry an equal scalar payload. The identity
includes framing, `O_READY`, type identifiers, and the replacement payload.
Item IDs, provenance, digests, lengths, paths, environment, timing, process
state, caches, counters, and other item-dependent metadata are excluded from the
organism boundary.

The generation chain is acyclic:

1. `E` is the canonical structural envelope derived only from the frozen public
   schema.
2. `S = SHA256(E)`.
3. For zero-based byte position `p`, encoded as exactly eight-byte `U64BE(p)`,
   `R[p]` is the first octet of
   `SHA256(domain || S || U64BE(p))`.
4. `T_N2 = reassemble(E, R)` is constructed once and reused byte-for-byte for
   every item.

The domain is exactly the 39-byte UTF-8-plus-NUL string
`FOUNDATION/GSMCC/N2/FIXED-PAYLOAD/V1.2\0`; its published hexadecimal encoding
is correct. Neither live payload nor live metadata can affect `R` or `T_N2`.
Malformed or variable-length inputs fail closed. This removes the v1.1 defect:
there is no itemwise invertible corruption left from which a decoder can recover
the original carrier. Raw-request replay and all-32 byte equality are required;
digest-only comparison is insufficient.

## N4 attack result

N4 is semantically unchanged: one uniformly sampled 32-bit vector, one IID fair
action bit per lexicographically fixed score item, sampled once, content-bound,
never retried, and replayed from raw draw bytes. The exact tails recompute to:

- `P[X >= 24] = 15033173 / 2^32 = 0.0035001833457499743`;
- `P[X >= 23] = 43081973 / 2^32 = 0.010030803503468633`.

Therefore the 24-of-32 threshold remains the exact one-sided alpha-under-.01
bar for N4; the 23-of-32 bar does not.

## Residual built-review obligations

The future implementation review must mechanically attack:

- PID, timing, scheduling, cache, serialization, and framing side channels;
- uniqueness of canonical `E` and deterministic `reassemble`;
- malformed and variable payload lengths;
- raw equality of all 32 organism-facing requests;
- digest-cycle or live-payload dependencies;
- N4 draw count/order, retry prohibition, and raw-byte replay.

These are explicit fail-closed implementation obligations already present in
the preregistration. They do not require a further design amendment.

## Authority ceiling

This PASS authorizes only registration of a distinct implementation work item.
It does not authorize construction, a command, seed, pilot, execution,
scientific result, evidence transition, integration, capability, or rung
credit. A built candidate requires its own exact manifest, hostile controls,
and genuinely fresh built-software review before any execution request exists.

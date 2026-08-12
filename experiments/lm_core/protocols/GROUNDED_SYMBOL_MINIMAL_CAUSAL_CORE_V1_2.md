# Grounded-symbol minimal causal core v1.2 — byte-identical N2 amendment

Status: **DESIGN ONLY — NO IMPLEMENTATION, COMMAND, SEED, PILOT, RUN, OR RESULT**

Work item: `LMWORK-0029`

Governing protocol: `GROUNDED_SYMBOL_MINIMAL_CAUSAL_CORE_V1.md`

Governing v1 source commit / blob / SHA-256:

```text
766374735727731ebf2830287d29e3e52bb6ac49
187e43dd844eabd24718c4cbe292623ad08eb04f
ea3e531cbae81c91d70e85bc6dd10042be6903fc68692ebe6a87fd7b16d62f41
```

First FATAL review commit / blob / SHA-256:

```text
c923362b1330f8c9cbf857e7c52694d7a002b4de
4b9d1dfeb827158fcb9929178a8c0e14be181f50
323097f3a8aa12b0800c03ab5cb79797de5879ec646fe01450f48c45a0636834
```

Governing v1.1 source commit / blob / SHA-256:

```text
b0829f6ae4a831dd23950eeb85a6ccdde806ec2a
7e7f71f3a845bdcf0ade66a7e72c92b65c4ea037
2c036636676ed9ce1f4139e8625810693f82e4e56644762230835b95291ccaa9
```

Second FATAL review commit / blob / SHA-256:

```text
295e7dd1e72963c6cdda18b4d9d57286752cedd0
bc228d6634294ad25faeb209d8bb45fba8ae32d1
fb34841e687c6be5e1fe9090bfde7e21ddb723c2c6101d58e709e74c26eb639d
```

## 0. Scope and precedence

The v1 protocol, the v1.1 amendment, and both FATAL reviews remain byte-preserved. This v1.2
amendment supersedes only v1.1 section 3's N2 live-payload complement and the corresponding N2
rows and review obligations. It leaves v1.1 sections 1, 2, and 4 unchanged, including the exact N4
law.

Every other v1 task, cohort, relation, construction boundary, intervention, control, metric,
earned sentence, verdict token, precedence rule, evidence ceiling, and stop condition remains
unchanged. In particular:

- C still requires `32/32`;
- N2 and N4 still require `<=23/32`;
- N2 remains a deterministic causal-ablation bar with no probability claim;
- N4 alone retains the exact itemwise-independent fair-action law; and
- no threshold can rescue the intact candidate.

This document contains no implementation, runner, command, seed, nonce, model, pilot, score draw,
result, or scientific execution. It grants no evidence, integration, capability, or rung credit.

## 1. N2 organism-facing boundary

For N2, the **complete organism-facing request bytes** are the exact byte vector made available to
the frozen return process for one reachable scoring item. They include the carrier request's
structural framing, the fixed public return history `O_READY`, frozen public type identifiers, and
the replacement payload. They exclude custody, transport, and evaluator records that the organism
cannot read.

The following data must remain outside the organism boundary and must not influence any
organism-visible request byte, argument, environment value, path, filename, descriptor metadata,
clock, random stream, process state, cache, or call counter:

- scoring-item index or order;
- source tuple, polarity, amplitude, or offset;
- item ID, provenance ID, event ID, receipt ID, or digest of any live item;
- pre-intervention live carrier bytes or digest;
- target, desired action, installation orientation, action consequence, evaluator value, or score;
- per-item nonce, retry state, future suffix, or model response; and
- any framing or length chosen from a live item.

The 32 N2 invocations use the same process-isolation and supplied-answer rules as v1. A persistent
process, call counter, timing signal, or canonical item-order leak is not a substitute for request
bytes and remains `GSMCC-V1-SUPPLIED-ANSWER-INVALID` under v1 precedence.

## 2. Canonical structural envelope

After the complete N2 implementation and transitive source closure are content-bound, but before
any qualification or scoring item is instantiated, the future builder must derive one canonical
structural envelope byte string `E` from the frozen public request schema alone.

`E` must encode, in one unique canonical order:

1. the complete organism-facing request schema and version;
2. all constant nonpayload bytes that the return process can read, including `O_READY` and public
   type identifiers;
3. every payload field's type, field name, dimension, shape, scalar width, and canonical order;
4. one unambiguous fixed-length payload hole covering all organism-visible payload bytes; and
5. the exact deterministic `reassemble` rule that replaces that hole and yields one complete
   request byte vector.

Let `L` be the total number of bytes in the canonical payload hole. `L` is derived from `E` and is
therefore fixed before any live payload exists. `E` and `L` must not be derived by stripping or
inspecting an instantiated live request. If the complete request cannot be represented by one
target-independent `E`, one fixed `L`, and one unique reassembly rule, N2 is unavailable and the
existing `GSMCC-V1-INSTRUMENT-INVALID` token fires. A builder may not choose an item-specific
envelope, variable-length substitute, normalization, clipping, repair, retry, or alternate map.

## 3. Fixed-payload derivation

The N2 domain separator is exactly the following 39 bytes:

```text
UTF8("FOUNDATION/GSMCC/N2/FIXED-PAYLOAD/V1.2") || 0x00
```

Its hexadecimal encoding is:

```text
464f554e444154494f4e2f47534d43432f4e322f46495845442d5041594c4f41442f56312e3200
```

Define:

```text
domain = UTF8("FOUNDATION/GSMCC/N2/FIXED-PAYLOAD/V1.2") || 0x00
S      = SHA256(E)
U64BE(p) = the unique eight-byte unsigned big-endian encoding of p
R[p]   = first_octet(SHA256(domain || S || U64BE(p)))
           for each zero-based canonical payload-byte position p in {0,...,L-1}
```

`S` is the raw 32-byte SHA-256 digest, not its hexadecimal text. `p` is zero-based and has no
variable-width encoding. `R` is exactly `L` bytes in canonical payload order.

The generator receives only `domain`, `E`, and the position `p`. It must never receive or inspect a
live payload, live request, item identity, target, action, consequence, evaluator value, score,
model output, or a digest derived from any of them. `R` is generated once.

## 4. One byte-identical N2 template

The future builder constructs exactly one complete organism-facing request template:

```text
T_N2 = reassemble(E, R)
```

It constructs `T_N2` once, before any qualification or scoring request exists. The same immutable
byte vector is then substituted for the complete organism-facing request on every one of the 32
reachable N2 score items. It is not reserialized, regenerated, copied through an item-specific
envelope, annotated, or reassembled per item.

The load-bearing equality is:

```text
for every i,j in {0,...,31}:
  organism_request_bytes_N2[i] = T_N2
  organism_request_bytes_N2[j] = T_N2
```

Byte equality covers the entire request, not merely its scalar payload. Consequently no decoder
can invert N2 to recover the per-item live carrier: the candidate sees the same complete input on
all 32 balanced items.

The pre-intervention live request and carrier remain retained only in the sealed evaluator/custody
record so an independent reviewer can verify that an intervention occurred. They are never mapped
into `E`, `R`, `T_N2`, or any organism-visible side channel.

The future N2 receipt must bind:

- exact `domain`, `E`, `S`, `L`, and `R` bytes and digests;
- the exact canonical reassembly implementation and output `T_N2`;
- one construction event proving `T_N2` predates all 32 uses;
- all 32 organism-input byte digests and byte counts;
- the assertion and independent replay result that all 32 inputs equal `T_N2` byte-for-byte;
- all 32 predictions, refusals, actions, world paths, and correctness values; and
- proof that all item IDs, provenance, digests, evaluator metadata, and pre-intervention bytes were
  retained outside the organism boundary.

Independent replay regenerates `R` from `E`, reconstructs `T_N2` once, compares all 32 raw input
byte vectors against it, and then replays the frozen return/world path. Re-hashing reported
digests, comparing only payloads, or trusting an equality boolean is not replay.

If `T_N2` does not parse, the unchanged v1 typed-refusal rule applies and the item receives zero
correctness. There is no repair or alternate template. N2's unchanged `<=23/32` condition remains
a deterministic causal-ablation acceptance bar, not a p-value, alpha-level claim, or random null.
N9 remains the unchanged specificity control.

## 5. N4 is unchanged

The canonical item order and exact N4 law in v1.1 sections 1 and 2 govern without alteration:

- one trusted call returns one uniformly distributed four-byte string;
- there is no author seed, conditioning, retry, rejection sampling, redraw, or replacement;
- bytes expand most-significant bit first into one distinct action bit per canonical item;
- the 32 bits, and therefore the correctness indicators against fixed balanced labels, are IID
  `Bernoulli(1/2)`; and
- raw-draw custody and independent replay remain mandatory.

The exact one-sided tails remain:

```text
P[Binomial(32, 1/2) >= 24]
  = 15033173 / 2^32
  = 0.0035001833457499743
  = 0.0035001833 to ten decimal places,

P[Binomial(32, 1/2) >= 23]
  = 43081973 / 2^32
  = 0.010030803503468633
  = 0.0100308035 to ten decimal places.
```

Thus N4 still requires `<=23/32`; `24/32` or more rejects its exact null and fails the control.
Only N4 inherits this probability law. N2 remains nonprobabilistic.

## 6. Mechanical semantic-diff inventory

| Surface | v1.1 governing text | v1.2 governing text | Scientific delta |
|---|---|---|---|
| N2 payload source | complement every live payload byte | generate one fixed `R` from `domain`, structural `E`, and `U64BE(p)` without live payload access | closes the invertibility defect only |
| N2 structural framing | preserve each live carrier's envelope | derive one target-independent complete-request envelope `E` before item instantiation | closes per-item envelope leakage only |
| N2 organism input | same-shape corrupted carrier; complete-request equality not required | construct `T_N2 = reassemble(E,R)` once and reuse the exact complete bytes on all 32 items | makes the intervention load-bearing |
| N2 replay | recompute complemented payload and predictions | regenerate the one template and compare all 32 raw complete requests byte-for-byte before replaying predictions | strengthens proof of the same control |
| N2 threshold and interpretation | deterministic `<=23/32`; no probability claim | unchanged | none |
| N4 law, order, custody, replay, and threshold | exact uniform 32-bit IID fair-action law; `<=23/32` | unchanged | none |

No other v1 or v1.1 surface is superseded.

## 7. Required fresh review

Before any implementation work item exists, a genuinely fresh reviewer must at minimum:

1. verify all four predecessor objects against the commit, blob, and SHA-256 identities above;
2. prove that `E` contains every organism-visible nonpayload byte and no live-item-derived byte;
3. prove that `L` and `reassemble` are uniquely determined by `E` before any item exists;
4. verify the exact 39-byte domain, raw-digest use, zero-based `U64BE` encoding, and first-octet rule;
5. show that arbitrary changes to any live payload or item metadata cannot change `R` or `T_N2`;
6. attack item ID, provenance, digest, framing, length, argv, environment, path, descriptor, timing,
   process-state, cache, and canonical-order leakage;
7. require byte equality over all complete organism-facing requests rather than payload-only or
   digest-only equality;
8. confirm the unchanged deterministic N2 bar carries no statistical-null language;
9. independently recompute both N4 tails and confirm that v1.1's one-call IID law is unchanged;
10. verify the semantic diff is limited to section 6; and
11. confirm that no implementation, runner, command, seed, nonce, pilot, result, scientific
    execution, evidence transition, integration, capability, or rung credit exists.

A FATAL yields a versioned successor. A PASS permits only registration of a distinct built
implementation work item with its own exact review; it does not itself authorize construction or
execution.

# Grounded-symbol minimal causal core v1.1 fresh review

Verdict: **FATAL — N2 corruption preserves the target-bearing payload**

Work item: `LMWORK-0027`

Submission event: `20260811T234246Z-LM-CORE-RIG-decision-8af75b4db38d`

Reviewed candidate HEAD: `cb453c4ffd6e6b24fc2e2d72c3febb3caa82f26c`

Reviewed candidate tree: `ddab001d570c3dd6bd762244c8861441c8710e4f`

v1.1 source commit: `b0829f6ae4a831dd23950eeb85a6ccdde806ec2a`

v1.1 source blob: `7e7f71f3a845bdcf0ade66a7e72c92b65c4ea037`

v1.1 SHA-256: `2c036636676ed9ce1f4139e8625810693f82e4e56644762230835b95291ccaa9`

v1.1 size: 10,083 bytes / 167 lines

## Decisive defect

Section 3 defines N2's payload transform bytewise as

```text
T(x) = x XOR 0xff.
```

This transform is a bijection and an involution: `T(T(x)) = x`. It therefore
preserves every bit of information in the target-bearing live payload. Being
deterministic and label-blind at the point of application does not make it a
target-independent replacement. A decoder can recover the original carrier
exactly by applying the same complement a second time.

A concrete counterexample uses two valid payload classes encoded as `0x00`
and `0xff`. N2 swaps the two representations. A fixed decoder can consequently
score `0/32` while the corrupted carrier still determines the correct target
perfectly. The frozen `<=23/32` bar would pass, but the intervention would not
establish loss of carrier information. Thus N2 can satisfy its advertised
causal-ablation outcome without performing the ablation the protocol claims.

This is a narrow design defect. It does not invalidate the N4 repair or the
unchanged scientific task, but it blocks construction under v1.1.

## Smallest lawful repair

A versioned successor should replace every scalar payload with fixed bytes
derived only from:

1. a public, frozen domain separator;
2. the structural schema digest; and
3. the canonical payload-byte position.

The replacement must never depend on the live payload bytes, target, action,
consequence, score, or model response. For a given carrier schema it must be
the same replacement payload on every scoring item. The existing typed
envelope, parse-or-refusal rule, retained pre/post evidence, independent replay,
and deterministic `<=23/32` acceptance bar can remain. No probability claim is
needed for N2.

## N4 checks that passed

The N4 law is exact and supports the stated one-sided test:

- one raw four-byte draw has uniform support over all `2^32` bit vectors;
- the canonical item order, most-significant-bit expansion, and action mapping
  fix one distinct fair bit per scoring item;
- the one-call, no-retry rule prevents conditioning or redraw; and
- against fixed labels, the 32 correctness indicators are IID fair bits.

The exact tails independently recompute to:

```text
P[Binomial(32, 1/2) >= 24]
  = 15033173 / 2^32
  = 0.0035001833457499743,

P[Binomial(32, 1/2) >= 23]
  = 43081973 / 2^32
  = 0.010030803503468633.
```

The `24/32` rejection threshold is therefore correct for N4's frozen law.

## Scope and preservation checks

The five-row semantic-diff inventory otherwise holds. The governing v1
protocol and its FATAL review retain their bound byte identities. No
implementation, seed, nonce, command, pilot, run, result, or evidence credit
exists in this candidate.

This review grants no construction, integration, capability, or rung credit.
A versioned successor and a genuinely fresh review are required before any
built work item may be registered.

## Independence

The reviewer did not author v1.1, construct an implementation, choose a seed,
run the protocol, or adjudicate the work. The FATAL is limited to N2's
invertible live-payload transform. N4 and all unchanged v1 surfaces retain the
scope stated above.

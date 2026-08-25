# Nursery EP Local Consolidation V2 — frozen design

Date: 2026-08-25  
Status: design preregistration; no V2 calibration or scientific seed observed  
Maximum rung: 0

## 1. The wound this experiment addresses

Mode Lineage V1 established a real but insufficient effect. One reciprocal
carrier recalled five supplied associations after cue withdrawal, remained
phase locked, survived one conservative growth/merge cycle, and reproduced
answers after restart. On fresh qualification seeds it nevertheless suffered a
worst prior-memory fidelity drop of 0.50 against a frozen maximum of 0.25. Its
maximum post-growth relational-signature drift was 0.3735 against 0.35.

The failure was concentrated: a newly acquired fourth association was damaged
by the fifth write. The next experiment therefore changes the plasticity law,
not the readout, thresholds, topology map, or interpretation.

## 2. Hypothesis and claim ceiling

> A reciprocal oscillator carrier with a local metaplastic hardness on every
> physical coupling can retain the V1 autonomous phase-locked modes within the
> frozen interference bound while still learning the next association, because
> committed plastic work makes only the affected material progressively harder
> to reverse.

The maximum positive claim is one finite, supplied five-association result:
local transaction-level consolidation improves the preregistered retention /
plasticity endpoints over V1 and scalar-hardness controls through one declared
split/write/merge cycle. It is not a proof of unlimited capacity, topology-
invariant memory, autonomous growth, semantic memory, generic continual
learning, a biological mechanism, a Nursery-wide rung, or Living Mind.

## 3. Substrate and forbidden hidden memory

The dynamical carrier remains one reciprocal matrix `K` on the oscillator
population. Query dynamics, phase-locked modes, and readout use `K` and phases
only. V2 adds a symmetric nonnegative material field `H` with zero diagonal.
`H[i,j]` may affect the learning rate of the same physical edge and nothing
else. It is never read during settle, cue, release, decoding, or fingerprinting.

`H` may not contain a source label, target label, address, cue vector, recalled
phase, outcome, query score, archive pointer, per-memory slot, or replay data.
An `H`-only decoder must remain at its frozen null level. This is local
metaplastic state, not a second addressed memory bank; the controls below are
required to test that distinction rather than assume it.

## 4. Frozen local consolidation law

For one association transaction, freeze `H` at transaction entry. Let
`delta[i,j]` be the nominal symmetric centered-EP coupling proposal after the
existing decay term. For `i != j`,

```text
opposes = delta[i,j] * K[i,j] < 0
effective_delta[i,j] =
    delta[i,j] / (1 + alpha * H[i,j])  if opposes
    delta[i,j]                         otherwise
K'[i,j] = clip(K[i,j] + effective_delta[i,j], -6, 6)
```

The same scalar is written to `(i,j)` and `(j,i)`; the diagonal remains zero.
No hardness update occurs between passes of the same transaction. After the
transaction commits atomically,

```text
H'[i,j] = min(H_max, H[i,j] + abs(K'[i,j] - K_entry[i,j]))
```

with exact symmetry and zero diagonal restored. Abort preserves both `K` and
`H` byte-for-byte. Query preserves both byte-for-byte.

This differs from V1's instantaneous `abs(K)` protection: an edge remembers
how much committed plastic work it has carried even when later writes partly
cancel its current coupling. It still knows nothing about which association
caused that work.

## 5. Growth and merge transport

The V1 coupling split remains unchanged and exactly conserves every logical
external coupling. Hardness is copied, not divided, to every child edge derived
from one parent edge; the new sibling edge starts at hardness zero. This treats
hardness as a material property rather than conserved interaction mass.

On merge, each logical edge receives the maximum hardness of its physical
preimages. The max rule cannot make an already hardened logical bond softer.
It uses topology lineage only and no cue or result. A split followed immediately
by merge, with no intervening write, must recover both `K` and `H` exactly.

## 6. Calibration and fresh qualification

Calibration is creditless and may use only the eight already disclosed V1 seed
families `2026082501..04` and `2026082511..14`. Freeze `H_max = 1`. Evaluate
`alpha` in `[0, 2, 4, 8, 16, 32, 64]`. Select the smallest alpha that passes all
V1 endpoint thresholds on the pooled eight-seed calibration and has no seed
with prior-memory drop above 0.25. If none passes, V2 terminates negative.

After selection is committed, qualification uses fresh seeds
`2026082521..24`, eight query replicates, the V1 transaction order, 800-step
cue, 800-step release, four-node output-side split, sibling coupling 3.0, and
base-update scale 0.5. No post-qualification parameter change is allowed.

Every phase has a 15-minute wall ceiling. Output remains compact: summaries,
checkpoints, and receipts only; no raw trajectories and no bulk Git corpus.

## 7. Primary gates

The V1 primary thresholds remain:

- final pooled recall at least 0.80;
- every-label final recall at least 0.625;
- maximum prior-memory fidelity drop at most 0.25;
- post-growth and post-merge pooled recall at least 0.75;
- maximum topology-relative harmonic signature drift at most 0.35;
- release phase-lock score at least 0.75;
- no-write fidelity at most 0.35;
- restart answers and signatures exact.

V2 additionally requires:

- final new-association fidelity at least 0.75;
- consolidation beats V1 on the pooled worst-drop endpoint;
- local `H` beats an equal-mean scalar-hardness control on worst drop without
  reducing new-association fidelity below 0.75;
- `H` alone cannot decode the association above 0.35;
- resetting or independently permuting `H` cannot improve the primary endpoint;
- severing or scrambling `K` remains destructive while preserving `H`;
- lawful hardness split/merge beats random hardness transport; and
- changed-edge and hardness-census receipts prove one shared carrier lineage.

Behavior and relational signature are independent gates. Neither rescues the
other.

## 8. Adversarial arms

Required arms share source-local query banks and frozen seeds:

1. V1 instantaneous-`abs(K)` protection.
2. `alpha = 0` no-consolidation.
3. Equal-mean global scalar hardness.
4. Independently permuted local hardness.
5. Hardness reset before the fifth write.
6. Hardness-only decoder / `K`-severed query.
7. `K` scramble with lawful `H` retained.
8. Broken hardness split and random hardness merge.
9. Query mutation sentinel.
10. Injected precommit abort and real process restart.

## 9. Lean boundary

More Lean is warranted, but only for mechanism invariants. Existing
`RetentionPlasticity.lean` already proves the important no-go: exact retention
and nonzero plasticity cannot coexist for overlapping codes in a single shared
write direction. V2 therefore claims bounded empirical retention, not a
mathematical escape from that theorem.

Before governed execution, a small new formal unit should prove:

1. nonnegative hardness makes the opposing-update scale lie in `(0,1]`;
2. the scale preserves update sign and cannot increase update magnitude;
3. symmetric `K`, `H`, and nominal delta yield symmetric updated `K` with zero
   diagonal;
4. committed hardness is nonnegative, bounded by `H_max`, and monotone before
   saturation;
5. lawful hardness split followed by immediate merge is identity; and
6. max-merge never softens any physical preimage.

These are algebraic and topology-transport facts. Lean must not claim that the
rule recalls a mode, solves continual learning, or passes the experiment.

## 10. Terminal interpretation

Positive: under the frozen finite protocol, local metaplastic state improves
the stability–plasticity tradeoff of one shared reciprocal carrier and the
effect survives the declared topology map and adversarial controls.

Negative: any primary or control gate fails. In particular, if `H` itself
decodes memories, if only global freezing works, or if the fifth association
still destroys the fourth, the mechanism is not the claimed local substrate
consolidation.

# Weighted-gradient integration-custody adjudication

Date: 2026-07-18

Packet: `PHY-FLUID-MIGRATION`

Actor: `fresh-fluid-adjudicator`

Role: `adjudicator`

Review kind: `artifact`

Verdict: **PASS — metadata and ancestry custody only**

Underlying candidate: `4e9a9fabd4e4330ca12f79ffded521c8930e472d`

Underlying candidate tree: `82ca0c2764dcf21a1084a1a0f9523d9d6857d63f`

This is a static, nonpromoting integration-custody adjudication at packet stage
`proposed`. It is not a terminal experiment adjudication. It authorizes no
packet transition, artifact rotation, theorem expansion, empirical finding,
Navier–Stokes or CLR claim, architecture rung credit, or scientific promotion.
The control-plane `reviewed_commit` is the report-only descendant that introduces
this document; the underlying scientific and bookkeeping object remains the
candidate named above.

## Decision

PASS for preserving this exact ancestry in an integration lineage, provided the
scope remains the finite algebra and the lineage is carried by an ancestry merge,
not by transplanting durable events.

The theorem object, claim object, two artifact receipts, two prior PASS reviews,
bookkeeping commit, and closing handoff form one internally consistent causal
lineage. The existing `codex/fluid-ci-count-repair` tip
`b5efeac17eaa17fb47e1a9a53c293f39cc75c183` is a strict descendant of `4e9a9fa`
by twelve commits with zero fluid-side divergence at this review's pre-report
boundary. Thus its custody of the pre-report fluid lineage is honest. This new
report and its later event must themselves be ancestry-merged before they can be
claimed by a successor integration tip.

## Exact carrier and object bytes

The current carrier is byte-identical to the formal receipt's object:

- path: `Foundation/Rung0_Substrate/FluidPacket.lean`;
- receipt candidate commit: `117d63c7a76ec48582c926d7027284e9fadbbd3f`;
- Git blob: `d23ec546f930b846298a4b3524a0d6e3cda21180`;
- bytes: `4321`;
- SHA-256: `23fdee9293137f4b627a657eb6df78a138839000c797943abcabb352bf2968e5`;
- formal receipt: `20260718T013029Z-PHY-FLUID-MIGRATION-artifact-7b0219095803`.

The registered claim names exactly
`Foundation.Rung0.fluidWeightedGradientDecomposition` and
`Foundation.Rung0.fluidWeightedDirectionTerm_le_gradient`. No finite packet
bilinear, cubic stretching, depletion, or PDE declaration is smuggled into that
identity.

## Static mathematical audit

For every finite coordinate `j`, the carrier defines

```text
domega j = (da j) • n + a • dn j.
```

The pointwise proof expands the squared norm as a real inner product. The premise
`inner ℝ n n = 1` converts the amplitude term to `(da j)^2`, while
`inner ℝ n (dn j) = 0` and real-inner-product symmetry cancel both cross terms.
Finite summation then yields

```text
sum_j ||domega j||^2
  = sum_j (da j)^2 + a^2 * sum_j ||dn j||^2.
```

The inequality is only the removal of the nonnegative sum of squares
`sum_j (da j)^2`; it contains no analytic estimate. The proof performs no
division by `a` and therefore does not construct `n = omega / |omega|`, choose
values on a zero-vorticity set, pass to an almost-everywhere chart, integrate in
space, invoke a PDE, establish absorption, or prove continuation or regularity.

The explicit orthogonality-removal falsifier is valid. With `V = R`, singleton
`J`, and `a = da = n = dn = 1`, `domega = 2`, so the squared left side is `4`
while the proposed decomposed right side is `2`. The orthogonality premise is
therefore load-bearing.

## Receipt and review ancestry

The following introductions are all ancestors of the candidate, in causal
order, and their reviewed blobs retain their recorded hashes:

1. Formal carrier candidate `117d63c7...`; receipt event introduced by
   `59aaeded8abee6ef920698e070635bdb2ad8f88d`.
2. Domain red-team report candidate `7642e07d26314f58c770663e7afa9d466c01775c`,
   1974 bytes, SHA-256
   `3e4e9fe7f7e644a79b49f30151c24a369e7eb05380c4ed4d94648ea8707b2306`;
   receipt `20260718T034025Z-PHY-FLUID-MIGRATION-artifact-0d1ff646f79c`
   introduced by `9fa817360b7272d60128ec49ced928795818d49d`.
3. Design PASS report commit
   `80f1cdd78ab8be38c4fc75c6b861a8d5ff882c8d`, SHA-256
   `cd845c25704ee8c59464a8c92b5a39156f08a1a543a32694e85207975bfe0078`;
   event `20260718T034350Z-PHY-FLUID-MIGRATION-referee-04ba8cc57541`
   introduced by `a71b345a0285fe7e2311c471fa31a3e0f1029966`.
4. Exact claim identity repair `6586e7242169d4e25beffe24a682bbf381469767`.
5. Object-identity PASS report commit
   `f3ce766198b58fdf52e62cc0fbb36f2d7605b5ef`, SHA-256
   `07efed78c90bb78f9fccc7b3004298a61e07bd74e754a71c165e2156c8e686e2`;
   event `20260718T040125Z-PHY-FLUID-MIGRATION-referee-1e3391022f0b`
   introduced by `59ede05a2484acf4e735ba31d64fa64c3f809653`.
6. Bookkeeping commit `3b75f5e` and closing handoff `4e9a9fa`.

The packet remains `proposed`; the claim alone remains `proven` within the exact
finite-algebra premises. Those are different statements and are not collapsed
by this adjudication.

## Parent-mine provenance firewall

The Foundation inventory and claim ledger pin a historical parent inspection at
`b41a079ba6849da2eb0bce1cb7d9d52c0fb0ccd7` and explicitly separate classical
Navier–Stokes, CLR/modified-fluid engineering, numerical observations, negative
findings, and speculative Living Mind bridges. No parent numerical result is a
premise of the Lean theorem.

The packet's two parent artifacts remain `expected`, not content-addressed
`record-import` receipts. Consequently this PASS covers custody of the Foundation
carrier and its review ancestry only. It does **not** certify immutable parent
source bytes or completeness of the current parent mine. A later claim of exact
parent provenance must supply its own lawful import/snapshot receipts.

## Findings and limitations

A review that finds nothing is a failed review. This audit records three real
limitations:

1. The pointwise theorem accepts the global premise
   `forall j, inner ℝ n (dn j) = 0` although it uses only the selected coordinate.
   This is an unnecessarily strong API, not a false conclusion.
2. The registered inequality also carries `inner ℝ n n = 1`, although
   orthogonality alone suffices for a stronger inequality with the surviving
   nonnegative term `(da j)^2 * ||n||^2`. The present claim matches the weaker
   declaration exactly; no stronger theorem credit is awarded.
3. Parent provenance is documentary at this stage: the expected parent artifacts
   lack exact import receipts. Integration must not relabel that documentary
   boundary as content-addressed source custody.

This review is static and performed in the same repository and machine. It did
not rerun Lean, full CI, simulations, or any fluid solver, and is not independent
scientific replication.

## Scope exclusions

This PASS excludes all of the following: a zero-set or a.e. vorticity-direction
construction; spatial integration; helical completeness; finite packet
bilinear expansion; the cubic Navier–Stokes stretching map; packet depletion;
dangerous-state absorption; Gronwall or continuation premises; global existence
or regularity; numerical or empirical promotion; CLR industrial-fluid validity;
Living Mind capability; packet freeze/promotion; and architecture rung closure.

## Integration instruction

Preserve the entire causal lineage and this exact boundary by a future
ancestry-preserving merge only. Do not cherry-pick the report or event, do not
hand-edit generated views, and do not treat this custody PASS as lifecycle
evidence for `proposed -> frozen`.

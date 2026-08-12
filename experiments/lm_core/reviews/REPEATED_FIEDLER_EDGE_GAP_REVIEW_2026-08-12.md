# Repeated-Fiedler edge-gap nonuniqueness — independent formal review

## Verdict

**PASS.**

The exact submitted `LMFORMAL-0011` candidate proves the registered finite claim on the
equal-weight three-vertex complete graph. The one-dimensional eigenspace premise in the accepted
simple-Fiedler bridge is load-bearing: at the repeated least-positive eigenvalue, two explicit
zero-sum unit eigenvectors give different squared gaps on the same frozen edge.

This is a creditless formal result. It constructs no differentiable branch, chooses no physical
eigendirection, proves no general repeated-eigenvalue perturbation theorem, and grants no
controller, runtime, scientific, integration, promotion, Living Mind rung, or capability credit.

## Referee identity and mode

- Role: genuinely fresh `built_rig_referee`
- Actor: `fresh-lm-core-software-referee`
- Session: `20260812T144934Z-fresh-lm-core-software-referee-a4029fce`
- Work item: `LMFORMAL-0011`
- Question key: `FORMAL:FIEDLER:REPEATED_EIGENSPACE_EDGE_GAP_NONUNIQUENESS:V1`
- Packet: `LM-CORE-RIG`
- Review mode: independent, FATAL-capable, no lifecycle or science execution

The referee did not author or submit the candidate and did not modify any theorem, work record,
packet, event, claim, generated view, or program status.

## Reviewed authority and custody

- Reviewed clean descendant: `5696a4801c32744a3a9288dc54d62e78b5125f4e`
- Reviewed tree: `813ead742f36a7f67629123de553e7cd87a76ce5`
- Source candidate commit: `34fb7ad9c981591c91b03b0586b02c9188ad21d6`
- Source candidate tree: `cad503236ef095739072b8520bad69dc6f1b51ed`
- Source parent: `fdedc232efdbce952a67829b425b61498a098f60`
- Candidate path: `Foundation/Rung0_Substrate/FiedlerEdgeIntegrity.lean`
- Candidate blob: `61192fdc0a7d5aa83138c7276d9fd1e45b739f61`
- Candidate SHA-256: `69bcba1afab27bd3d9e6d71b5e72b80c0c1805980974d3262fa40be6683945ee`
- Candidate bytes: `25017`

The source candidate is a true ancestor of the reviewed descendant, and the candidate path is
byte-identical between those commits.

The formal submission is bound by:

- Submission event: `20260812T144753Z-LM-CORE-RIG-decision-7b48ef68cdf6`
- Submission content SHA-256: `7b48ef68cdf646ab2b467de391d04bf665bed2a90777c5047032e8f8cf3a6a4e`
- Submission-event introduction commit: `a044c249e85963e169ac8d8c4b3c566433ff3f4a`
- Formal request ID: `6202eae0e4914495f6f951ec422b4012cd32439422261f03a1e8362f58e1f83c`
- Credit: `false`
- Execution authorized: `false`
- Theorem status granted: `false`

The original author handoff is preserved at
`20260812T144823Z-LM-CORE-RIG-handoff-dc5cde7537b7`, content SHA-256
`dc5cde7537b7cff369500cfbc2bb330e8b28b7ecb7e6589b4ae1a7c676846f3b`, introduced by
`0ac854d3ea9883fa8b839350c577bfbc853cef02`. Its narrative mistypes the candidate blob.
The immutable correction is
`20260812T144902Z-LM-CORE-RIG-handoff-51385215b3af`, content SHA-256
`51385215b3afd705074888ca87bb5a660a6d22d634766f2d42e1659307e69d72`, introduced by the
reviewed descendant `5696a4801c32744a3a9288dc54d62e78b5125f4e`. The correction gives the exact blob,
SHA-256, and byte count reproduced above. The original error is a governance scar, not source
drift.

## Mathematical attacks and outcomes

### Ordered-row convention and factor

`equalWeightK3` has zero diagonal and unit off-diagonal weights. Under the already-frozen
ordered-row definition,

`Lx(i) = sum_j w(i,j) * (x(i)-x(j)) = 3*x(i) - sum_j x(j)`.

There is no hidden edge factor. Replacing the coefficient `3` by `2` makes the direct Lean proof
fail at every row and breaks the later spectral classification.

### Least-positive eigenvalue

The candidate does not merely name eigenvalue `3` as Fiedler. For an arbitrary nonzero positive
eigenpair `(mu,x)`, summing the three eigen-equations gives `mu * sum_i x(i) = 0`; positivity of
`mu` forces zero sum. Nonzeroness supplies a coordinate `x(i) != 0`, and that row becomes
`3*x(i) = mu*x(i)`, hence `mu = 3`. The explicit `V` eigenpair plus `0 < 3` establishes existence,
so `3` is genuinely the least positive eigenvalue under the file's convention.

### Two normalized zero-sum directions

The explicit vectors are

- `V = (sqrt(2)/2, -sqrt(2)/2, 0)`;
- `U = (sqrt(6)/6, sqrt(6)/6, -sqrt(6)/3)`.

Lean proves both are eigenvectors at `3`, both sum to zero, and both have squared Euclidean norm
one. Changing the second coordinate of `U` to its negative breaks the eigenpair, zero-sum,
normalization, and downstream proof chain. The construction is therefore load-bearing rather than
decorative.

### Non-span and frozen-edge gap

The non-span theorem uses coordinate `2`: `V(2)=0` while `U(2)=-sqrt(6)/3`, so no scalar multiple
of `V` equals `U`. On the single frozen edge `{0,1}`, Lean proves

- `(V(0)-V(1))^2 = 2`;
- `(U(0)-U(1))^2 = 0`.

Changing the first result to `1` fails directly and also prevents construction of the capstone.
The capstone's final contradiction therefore proves that no single real scalar is simultaneously
the squared edge gap of both normalized directions.

### Branch, multiplicity, and controller boundaries

The candidate proves a finite witness only. It does not construct a differentiable eigenbranch at
the repeated eigenvalue, prove existence or classification of split branches, or compute their
physical derivatives. It does not generalize the K3 witness to every repeated eigenspace. It does
not imply a controller, address, routing mechanism, memory law, or experimental behavior.

One source docstring says that “neither the eigenspace nor the edge derivative scalar is
canonical.” The eigenspace itself is canonical; the noncanonical object is the choice of normalized
eigendirection, and consequently its edge-gap scalar. This is a non-blocking terminology blemish:
the theorem statement, allowed claim, capstone proof, and `NodeMeta` title all state the correct
narrow result and make no claim that the eigenspace as a subspace is undefined.

## Mechanical evidence

On exact reviewed descendant `5696a48`, the referee independently obtained:

- module build: PASS, `8495` jobs;
- direct compilation of the candidate file: PASS;
- direct `#print axioms` audit of all 13 public theorem declarations: PASS;
- axiom basis for every theorem: exactly `propext`, `Classical.choice`, and `Quot.sound`;
- `sorryAx`: absent;
- `sorry`, `admit`, new `axiom`, and `unsafe` declarations in the candidate: absent;
- strict program check: PASS at 30 claims, 19 packets, 811 events, 18 organs, and 290 registered
  Lean nodes;
- initial tracked porcelain: empty.

The bound axiom-audit source has SHA-256
`26b8b2ddc266cf5fc38caa54247ae3b6fe8725cf507d2637590f77e121b959d0`. Its emitted output has
SHA-256 `1114dffe2bfbc056d1d8effb51ec350441ccd0d266885b6e8f7cf9fe5ae5c070` and lists all 13
declarations on the blessed three axioms.

The three bound hostile mutations were rerun independently and each failed with substantive Lean
errors rather than import or environment errors:

| Mutation | Input SHA-256 | Outcome |
|---|---|---|
| second coordinate of `U` changed | `45d9197242398fbbf4db7fad6f39a78e0536e67d50bfd7f079b215cc5917e94c` | FAIL as required: eigen, zero-sum, and normalization goals remain unsolved |
| K3 row coefficient `3 -> 2` | `9866a3adbc4cdd97abe6976ffb6961a4159e1e78755ebbb10b566997f6c60930` | FAIL as required: all three row identities and the spectral classification break |
| edge gap `2 -> 1` | `5a4a84de41419b9aaeb1920b2148fb531506d7e5f8dfc4a38995dfb42d33ab09` | FAIL as required: the gap theorem and capstone construction break |

## Final disposition

**PASS for creditless adjudication of `LMFORMAL-0011` on the exact reviewed descendant.**

The result may enter the formal registry only at its exact finite scope. No scientific, runtime,
adapter, controller, integration, promotion, claim, rung, gate, or capability credit follows.

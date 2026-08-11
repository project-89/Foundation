# K write/read localization v1.3 — N2 signed-zero and verdict closure

Status: **DESIGN ONLY — NO REQUEST, SEED, RUNNER, EXECUTABLE, IMAGE, COMMAND, QUALIFICATION, OR RESULT**

Work item: `LMWORK-0026`

Question key: `RETENTION:K:DISJOINT_KEY_WRITE_READ_LOCALIZATION:EXECUTION_COMPATIBILITY_V1_3`

Packet: `LM-CORE-RIG`

Organ / rung: `RETENTION` / `RETENTION-1`

## 1. Immutable ancestry and exact scope

This amendment binds and preserves:

- v1.1 protocol SHA-256
  `8547818daae7a4e45eb3af11df1e06c127836e4c18ec1eb77a97ed1aa35ef021`;
- v1.1 PASS review;
- v1.2 protocol SHA-256
  `673af06900891a9a434c405a19bb596c8a498518ee94ce66cd64733297ba4ce7`;
- v1.2 FATAL review SHA-256
  `47a07b220961de55f236a9e5a1a782efe0d801ab7ace324508288230e010a30e`.

The effective v1.3 contract is the exact v1.1 contract plus the v1.2 replacements, with only the
two v1.2 E3 clauses replaced below. Every other v1.1 and v1.2 byte retains its meaning. In
particular, the passed six-key environment, content-addressed uppercase-hyphen command identity,
K-free N2 request, separate static executable and argv, 131-event trace shape, six-field child
receipt, six-field custody join, hostile capsule, and auxiliary no-credit ceiling are unchanged.

This document changes no scientific task, dimension, codebook, support, gain, rational value,
primary-reader arithmetic, arm, seed derivation, scoring cohort, verdict precedence, claim scope,
or court boundary.

## 2. Replacement Z1 — exact N2 signed-zero words

This section replaces only v1.2 section 5.3's sentence requiring every accessed theta word,
product term, partial sum, and score to be positive zero, plus the corresponding positive-zero
gate in v1.2 section 5.6.

The carried operation is unchanged:

```text
term     = RN(value_rows[s][v_sites[j]] * theta_words[v_sites[j]])
score[s] = RN(score[s] + term)
```

Theta is supported only on Q, so every accessed `theta_words[v_sites[j]]` is positive zero
`0000000000000000`. The carried H codebook has value word `+1/4` when
`H[s,j mod 4]=+1` and `-1/4` when `H[s,j mod 4]=-1`. IEEE-754 round-to-nearest-ties-to-even
multiplication therefore fixes the exact product word:

```text
expected_term_word(s,j) =
  0000000000000000  if H[s,j mod 4] = +1
  8000000000000000  if H[s,j mod 4] = -1
```

This formula, the carried H matrix, and the frozen loop order are the authority. The complete
loop-ordered sign pattern is:

```text
s=0: + + + + | + + + + | + + + + | + + + +
s=1: + - + - | + - + - | + - + - | + - + -
s=2: + + - - | + + - - | + + - - | + + - -
s=3: + - - + | + - - + | + - - + | + - - +
```

Thus the 64 multiplication events contain exactly 40 positive-zero and 24 negative-zero result
words. Each multiplication trace event must retain that exact sign. Canonicalizing, applying
absolute value, tolerance-comparing, or rewriting negative zero to positive zero is forbidden.

Under round-to-nearest-ties-to-even, each carried addition begins with a positive-zero accumulator
and adds either signed zero. Every one of the 64 addition result words is positive zero
`0000000000000000`. All four final scores are positive zero; the carried strict-greater/smallest-
index tie rule predicts label 0. Across the balanced 16 cells, N2 must therefore remain exactly
`4/16`.

Independent replay must derive the 64 expected product words from the request's exact value-row and
theta words and then check all 131 events. It may not consult the aggregate `40/24` count as a
substitute for checking the loop-ordered word vector.

## 3. Replacement Z2 — total N2 failure classification

This section replaces v1.2 section 5.6's phrase “as appropriate.” Every N2 failure belongs to
exactly one family below and emits the one named existing v1.1 token:

| N2 failure family | Exact token |
|---|---|
| Preregistration chronology, authority/source drift, repeated scoring, missing required raw request/result/trace/receipt/custody bytes | `KWRL-V1.1-CUSTODY-INVALID` |
| Registered command, image, executable, static closure, argv, cwd, six-key environment, stdin, network, resource/output limit, container inspection, denial canary, executor receipt, or six-field custody join absent or different | `KWRL-V1.1-CAPSULE-INVALID` |
| Request key/shape/domain, V set, value-codebook identity/order, theta support/value-independence, balanced-cell construction, or forbidden-input rejection different | `KWRL-V1.1-TASK-INVALID` |
| Binary64 word, signed-zero product pattern, addition word, operation order/count, trace grammar, no-FMA rule, result word, tie rule, output digest, child receipt, or independent replay different | `KWRL-V1.1-NUMERIC-INVALID` |
| All earlier N2 families pass, but prediction/count differs from label 0 and exactly `4/16`, or a target/value/evaluator-bearing channel influences N2 output | `KWRL-V1.1-SEVERANCE-INVALID` |

Classification is performed from retained predicates, never from prose or a builder-selected
branch. If more than one family fails, the inherited v1.1 global precedence decides exactly:

```text
CUSTODY-INVALID
  > CAPSULE-INVALID
  > TASK-INVALID
  > NUMERIC-INVALID
  > SEVERANCE-INVALID
```

The inherited `INSTRUMENT-INVALID` and `WRITE-CONTRACT-INVALID` positions remain between numeric
and severance in the full experiment, but N2 cannot emit either because it is neither the planted
primary instrument nor the candidate writer. A failure satisfying no row is a contract defect and
must stop before execution; it may not be assigned post hoc.

## 4. Mechanical semantic-diff inventory

The complete allowed difference set from v1.2 is:

| ID | v1.2 defect | v1.3 repair | Scientific delta |
|---|---|---|---|
| Z1 | Required every N2 multiplication term to be positive zero despite negative value-codebook coefficients. | Exact per-operation signed-zero formula and loop-ordered 40-positive/24-negative product fixture; additions and scores remain positive zero. | None. |
| Z2 | Mapped N2 failures to four tokens “as appropriate.” | Exact five-family token partition with inherited deterministic precedence. | None. |

There are exactly two rows. A diff-focused reviewer must reject any third change.

## 5. Construction remains forbidden

This amendment authorizes only fresh diff-focused review. A PASS may authorize registration of a
separate `LMWORK-0027` construction item; it does not itself authorize materializing a request,
numeric seed, cohort, runner, executable, image, toolchain, registered command, qualification,
result, adapter state, evidence transition, integration, capability, or rung credit.

No direct host launch, hidden selector, dynamic input alias, scientific execution, or weakening of
the external-worker boundary is permitted.

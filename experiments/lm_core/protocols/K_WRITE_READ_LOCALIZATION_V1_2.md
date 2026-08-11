# K write/read localization v1.2 — executable-contract compatibility amendment

Status: **DESIGN ONLY — NO RUNNER, EXECUTABLE, IMAGE, SEED, REQUEST COHORT, PILOT, QUALIFICATION, OR RESULT**

Work item: `LMWORK-0025`

Question key: `RETENTION:K:DISJOINT_KEY_WRITE_READ_LOCALIZATION:EXECUTION_COMPATIBILITY_V1_2`

Packet: `LM-CORE-RIG`

Organ / rung: `RETENTION` / `RETENTION-1`

## 1. Authority and exact scope

This document is the only operative v1.2 amendment to the passed v1.1 design. It binds the
predecessor rather than rewriting it:

- protocol: `experiments/lm_core/protocols/K_WRITE_READ_LOCALIZATION_V1.md`;
- protocol SHA-256: `8547818daae7a4e45eb3af11df1e06c127836e4c18ec1eb77a97ed1aa35ef021`;
- protocol size: 31,878 bytes / 584 lines;
- fresh PASS review:
  `experiments/lm_core/reviews/K_WRITE_READ_LOCALIZATION_V1_REVIEW_2026-08-11.md`;
- reviewed target commit: `d42da97639098ea8b9450cd3712616241dec2f81`;
- review event: `20260811T215039Z-LM-CORE-RIG-referee-b3b8dda0f548`.

The effective v1.2 contract is the exact v1.1 byte string plus the three replacements in sections
3–5 below. If a clause is not named in the semantic-diff inventory in section 6, its v1.1 bytes
remain authoritative without reinterpretation. No scientific algebra, dimension, codebook,
support, gain, rational value, binary64 word, reader operation, control, seed derivation, verdict
precedence, or scope statement changes.

This is not a construction or execution authorization. It creates no request, numeric seed,
registered command, executable, image, toolchain, fixture, qualification, scientific output,
adapter status, evidence transition, integration, capability, or rung credit.

## 2. Why v1.2 exists

The v1.1 science contract passed, but three executable surfaces were not representable exactly by
the current Foundation court:

1. v1.1 froze four environment variables while the registered-science schema and trusted executor
   require exactly six.
2. v1.1 placed lowercase hexadecimal request characters and dots inside command IDs, while the
   registry accepts only uppercase ASCII letters, digits, and hyphen-separated groups.
3. the N2 theta-only arm described its arithmetic but did not close its request, executable,
   command, result, trace, receipt, and hostile-capsule contracts.

These are contract-compatibility defects, not permission to change the experiment. A builder that
finds any fourth difference must stop and request a later versioned amendment.

## 3. Replacement E1 — exact six-key environment

This section replaces only the environment block in v1.1 section 5.2. Every primary and N2
registered-science command has exactly these six keys and exact ASCII values, with no additional
environment entry:

```text
LANG=C
LC_ALL=C
PATH=/usr/local/sbin:/usr/local/bin:/usr/sbin:/usr/bin:/sbin:/bin
PYTHONHASHSEED=0
PYTHONNOUSERSITE=1
TZ=UTC
```

The environment object is therefore exactly:

```json
{"LANG":"C","LC_ALL":"C","PATH":"/usr/local/sbin:/usr/local/bin:/usr/sbin:/usr/bin:/sbin:/bin","PYTHONHASHSEED":"0","PYTHONNOUSERSITE":"1","TZ":"UTC"}
```

Foundation's registered-science schema and independently installed trusted executor remain
unchanged. Missing, extra, differently cased, or differently valued keys invalidate the command.

## 4. Replacement E2 — representable content-addressed command identities

This section replaces only the v1.1 command-ID spellings. Request paths remain content-addressed
by the full lowercase request digest and retain the v1.1 prohibition on arm, key, value, truth,
replicate, seed, or execution-ordinal labels.

For any canonical request bytes:

```text
request_sha256 = lowercase_hex(SHA256(request_bytes))
digest_prefix  = first 24 ASCII characters of request_sha256
command_suffix = ASCII_UPPER(digest_prefix)
```

`ASCII_UPPER` is the single bytewise map `a→A`, `b→B`, `c→C`, `d→D`, `e→E`, `f→F`; bytes `0..9`
are unchanged. Locale-sensitive case conversion is forbidden. The map is injective on the
24-character lowercase-hex domain.

The primary-reader request path and command ID are exactly:

```text
experiments/lm_core/cohorts/KWRL_V1_2/requests/<request_sha256>.json
KWRL-V1-2-READ-<command_suffix>
```

The N2 request path and command ID are exactly:

```text
experiments/lm_core/cohorts/KWRL_V1_2/theta_requests/<request_sha256>.json
KWRL-V1-2-AUX-<command_suffix>
```

Angle brackets are specification metasyntax and never appear in a registered value. Each actual
command ID must match `^[A-Z][A-Z0-9]*(?:-[A-Z0-9]+)+$`. The registrar must recompute the suffix
from the exact committed request bytes and reject any mismatch. A path or ID remapping table,
runtime selector, wildcard, directory scan, semantic alias, or truncated-prefix collision is a
hard stop. If two distinct full request digests share one 24-character prefix, neither may be
registered and a later amendment is required.

The primary executable and exact argv remain v1.1's:

```text
/usr/local/bin/kwrl-reader
[/usr/local/bin/kwrl-reader,
 /foundation/experiments/lm_core/cohorts/KWRL_V1_2/requests/<request_sha256>.json,
 /output/reader_result.json,
 /output/reader_trace.json,
 /output/reader_receipt.json]
```

All other primary command, resource, input-binding, output, toolchain, and capsule clauses remain
unchanged except the six-key environment in section 3.

## 5. Replacement E3 — recursively closed N2 auxiliary contract

This section replaces v1.1 section 7's N2 paragraph in full. N2 remains an auxiliary negative
control. It can invalidate the theta-leakage check; it cannot establish primary-reader
comparability, K mechanism evidence, or positive credit.

### 5.1 N2 request and forbidden inputs

The N2 request is canonical UTF-8 JSON under v1.1 section 5.1 and has exactly these recursively
closed keys and shapes:

```text
{
  "codebooks": {
    "value_rows": [[HEX64; physical_site 0..63]; value_label 0..3]
  },
  "sets": {
    "v_sites": [UINT; local_v 0..15]
  },
  "theta_words": [HEX64; physical_site 0..63]
}
```

Every site integer is in `0..63`; `v_sites` has 16 distinct entries. Value rows are in label order
`0,1,2,3`, each row is in physical-site order, and theta is in physical-site order. The request
contains no K, key codebook, q-sites, truth, target, value label, seed, schedule, scorer, pristine
state, evaluator object, future suffix, answer, mapping, label-bearing path, or recoverable proxy.
Unknown, duplicate, missing, or extra keys are rejected before arithmetic.

For cell `(q,r)`, the parent constructs theta exactly as `c_q`: it is supported only on Q and is
byte-identical for all four values at fixed key. The N2 child does not receive `q` or `r`.
`request_sha256` is external metadata over the exact request bytes and is not a cyclic field.

### 5.2 N2 executable, argv, and registered command

N2 uses a distinct statically linked executable:

```text
/usr/local/bin/kwrl-theta-aux
```

Its exact argv is:

```text
[/usr/local/bin/kwrl-theta-aux,
 /foundation/experiments/lm_core/cohorts/KWRL_V1_2/theta_requests/<request_sha256>.json,
 /output/theta_result.json,
 /output/theta_trace.json,
 /output/theta_receipt.json]
```

Its command ID is `KWRL-V1-2-AUX-<command_suffix>` under section 4. The registered command uses
profile `registered_science`, class `scientific_creditless`, backend `docker_desktop_v1`, authority
cwd `FOUNDATION_ROOT`, child cwd `/foundation`, mutation `isolated_output_only`, empty stdin,
network `none`, the exact six-key environment in section 3, timeout 30 seconds, 0.5 CPU,
67,108,864 memory bytes with equal memory-swap, and 16 pids.

The read-only input volume contains exactly the one registered N2 request blob. The isolated output
volume permits exactly `theta_result.json`, `theta_trace.json`, and `theta_receipt.json`; extras are
forbidden; at most three files, 1,048,576 bytes per file, and 2,097,152 bytes total are permitted.

The N2 image, executable, static-library closure, compiler, linker, build recipe, argv, request
blob, environment, limits, inspection, denial canaries, exit status, and output inventory receive
the same independent built-software review and executor custody as the primary reader. N2 may not
share an executable, process, mutable volume, descriptor, IPC object, or output path with the
primary reader or evaluator. A shell, interpreter, plugin, dynamic loader, runtime code evaluation,
or executable input is forbidden.

### 5.3 N2 arithmetic and result

For `s=0..3`, then `j=0..15`, using ordered local indices:

```text
score[s] = +0.0
term     = RN(value_rows[s][v_sites[j]] * theta_words[v_sites[j]])
score[s] = RN(score[s] + term)
```

No FMA, reassociation, extended precision, parallel reduction, tolerance comparison, or alternate
loop order is allowed. Then compare candidates `1,2,3` in order; replace the incumbent only when
the candidate score is strictly greater, so equality keeps the smaller label.

Because theta is supported only on Q while `v_sites` names V, every accessed theta word, term,
partial sum, and final score must be positive zero `0000000000000000`; prediction is therefore 0.
Across the balanced 16 cells N2 must score exactly `4/16`.

The result file is exactly:

```text
{"prediction":UINT_0_TO_3,"schema_version":1,
 "score_words":[HEX64_s0,HEX64_s1,HEX64_s2,HEX64_s3]}
```

### 5.4 N2 trace and event count

The trace is exactly `{"events":[EVENT...],"schema_version":1}` with contiguous `seq` from zero.
It contains exactly 131 events:

- 64 `theta_score_mul` events and 64 immediately following `theta_score_add` events, ordered by
  `s=0..3`, then `j=0..15`;
- three `max_compare` events for candidates `1,2,3`.

Multiply/add events have exactly
`{inner,kind,lhs_word,outer,result_word,rhs_word,seq}`. Here `outer=s`, `inner=j`; multiplication
records the value-codebook word, theta word, and product; addition records the prior score, term,
and new score. Maximum events use exactly v1.1's
`{candidate,chosen,incumbent,kind,lhs_word,result_word,rhs_word,seq}` grammar. No timing, process,
allocation, container, label, truth, or OS observation enters trace data.

Independent replay reconstructs the request grammar, all 131 operations, four result words, and
prediction from the committed request bytes. It may not import the N2 executable or trust embedded
expected values. Missing, reordered, duplicated, extra, or numerically inconsistent events fail.

### 5.5 N2 six-field child receipt

Define:

```text
output_digest = SHA256(
  UTF8("KWRL-V1.2|theta-result|") || u64be(len(result_bytes)) || result_bytes ||
  UTF8("|theta-trace|") || u64be(len(trace_bytes)) || trace_bytes)
```

The child receipt is canonical JSON with exactly:

```text
{output_sha256,protocol_sha256,request_sha256,
 result_sha256,schema_version,trace_sha256}
```

`schema_version=1`; `output_sha256=output_digest`; `request_sha256`, `result_sha256`, and
`trace_sha256` bind the exact named bytes; `protocol_sha256` binds this committed v1.2 protocol
blob. The receipt contains no K, truth, target, label, seed, image, executable, boundary assertion,
exit status, nonce, container ID, host path, or clock, and does not hash itself. The separate
executor custody receipt supplies the six-field join to the command: child-receipt digest, request
digest, image digest, executable digest, exact argv digest, and output-inventory digest. All six
must match the independently reviewed command and capsule record.

### 5.6 N2 invalidation and non-credit rule

N2 fails its auxiliary gate if any request, command, executable, environment, capsule, result,
trace, receipt, replay, positive-zero word, prediction, or `4/16` count differs. That failure maps to
v1.1's earlier `KWRL-V1.1-CAPSULE-INVALID`, `TASK-INVALID`, `NUMERIC-INVALID`, or
`SEVERANCE-INVALID` token as appropriate. N2 can never satisfy P, C, comparability, severance by
itself, the local-write/read positive, retention, or any mechanism credit.

## 6. Mechanical semantic-diff inventory

The complete allowed difference set from bound v1.1 is:

| ID | v1.1 surface | v1.2 replacement | Scientific delta |
|---|---|---|---|
| E1 | Four-key command environment omitted `PYTHONHASHSEED` and `PYTHONNOUSERSITE`. | Exact six-key Foundation/trusted-executor allowlist in section 3. | None. |
| E2 | Dotted/lowercase command IDs were unrepresentable. | Uppercase-hyphen IDs derived injectively from the first 24 lowercase digest characters; request paths retain the full lowercase digest. | None. |
| E3 | N2 arithmetic was described without a complete execution contract. | Sections 5.1–5.6 freeze its K-free request, separate static executable and command, arithmetic, 131-event trace, result, receipt, custody, replay, and no-credit rule. | None. |

There are exactly three rows. A mechanical review must reject any candidate that changes or
reinterprets another v1.1 clause, including task dimensions, H codebook, Q/V/B partition, support,
gain, rational or binary64 words, primary operation order, evaluator counterfactual, planted and
negative arms, seed derivation, scoring cohort, total verdict precedence, residuals, or claim
ceiling.

## 7. Construction remains forbidden

This amendment authorizes only a fresh diff-focused contract review. Even after PASS, a separate
`LMWORK-0026` must be registered before any request bytes, seed, runner, executable, image,
registered command, qualification artifact, or result can exist. The external-worker boundary must
also be installed and independently reviewed; a design contract cannot substitute for it.

No direct host launch, hidden request selector, dynamic input alias, result, evidence transition,
adapter integration, retention claim, or Living Mind rung is authorized here.

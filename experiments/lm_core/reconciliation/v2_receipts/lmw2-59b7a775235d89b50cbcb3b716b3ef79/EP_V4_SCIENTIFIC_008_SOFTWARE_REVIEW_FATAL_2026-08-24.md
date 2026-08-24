# EP V4 scientific 008 terminal software Review

Verdict: **FATAL**  
Review kind: `software`  
Reviewer: `fresh-lm-core-software-referee` / `software_reviewer`

## Exact target and method

This is an independent terminal static review of Work
`lmw2-59b7a775235d89b50cbcb3b716b3ef79`, WorkSpec
`fe5b71334c6dc00cfb24ec269e19348c73d208cf5a2003e2b7367b506d940770`,
and Candidate
`ef3f5715696b380745bcd8fd54fa03777aca49b87c8e3531ff718ee9af4888cd`.
The exact reviewed exposure-scar tip is
`928134a79b392b137d5c1ebcf0b4d9040542a488`, tree
`c7e722c6174b9a5a376d3a74cb45b139e5b0a8dd`.

The review used only the secret-free redacted review bundle, the committed
exposure scar, content-addressed governance schemas and templates, and
boolean/digest predicates. It did not inspect or repeat any protected value.
It did not run any test, runner, validator, strict check, render, plan,
readiness path, publisher-result path, recovery path, or scientific command.

## P0 punch — `SCIENTIFIC_008_NONCE_DERIVED_PATH_TRANSCRIPT_EXPOSURE`

The scientific-008 bearer credential was exposed through nonce-derived path
material in transcript storage before execution. A credential that has crossed
that boundary is no longer private. It is burned, and the zero-retry contract
for this Work admits no recovery, reconstruction, or second attempt.

This finding relies only on redacted, digest-bound incident predicates. The
Review neither contains nor derives the credential, any nonce-derived basename,
command arguments, process environment, WorkSpec path/scope payload, receipt
bytes, or diagnostic stream bytes.

## No scientific custody or output

The redacted bundle and committed scar agree on the terminal custody facts:

- lease created: **false**
- output created: **false**
- RNG consumed: **false**
- RunReceipt published: **false**
- scientific execution started: **false**

No execution, result, empirical, scientific, capability, architecture, or
integration credit can arise from this Work.

## Disposition

**FATAL.** Preserve Work 008, its failed readiness Candidate and receipt, the
exposure scar, and this Review as immutable evidence. Zero retry: do not execute,
recover, or republish this Work, and do not reuse its burned credential. This
Review grants no successor authority and authorizes no scientific execution.

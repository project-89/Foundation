# EP V4 engineering-authority envelope 006 software Review

Verdict: **FATAL**  
Review kind: `software`  
Reviewer: `fresh-lm-core-software-referee` / `software_reviewer`

## Exact target and method

This is an independent static review of Work
`lmw2-af9efdc4bf952e9948cf1195df07fc06`, WorkSpec
`eee958f1d66744b64e16191f105796beccbb507aff6b8398408e73a0f47ef5e4`,
and Candidate
`9b05d4b6dea10c30f4e63c5e882e81e50b3be59eb78ab79d4e5f8f75dbb8bfd9`
at exact producer commit `fb4054ea7e3e12b2a5791d8e88a4d4f4df93f585`
and tree `a0aaede3970b059c62c240d5f6ed8e51dd7be5cc`.

The review used only the committed WorkSpec, failed Candidate, and operational
receipt. It did not rerun the registered command, invoke a test, validator,
strict check, render, or scientific path, and it did not inspect or disclose a
private nonce.

## P0 punch — the inventory assertion cannot see the required new scar

The exact envelope-006 program's line-11 inventory assertion derives its path
set from `git diff --name-only`. That command omits untracked files. The required
scientific-005 readiness scar was newly created and therefore untracked at the
moment of the assertion, so the asserted inventory could not include it. The
program failed deterministically and entered rollback.

The operational receipt is
`e5e3139d4a90bf4d7daa94c705d704169556bad14f315e583f5056d79bced523`:
exit code `1`, stderr `141` bytes with SHA-256
`4db01caedc43befb04a7bc251edb02eff66d7812a48f84e520f85869a4cbfbf9`,
and empty stdout. Rollback restored the prior engineering-authority envelope
and removed the newly created scar. The sealed Candidate consequently contains
only the failed operational receipt as its changed path; it contains neither
the envelope-006 postimage nor the required scar postimage.

This is P0 because the Work's sole claim is to install envelope 006 together
with that immutable scar. Neither authority exists in the Candidate. A failed
receipt is valid evidence of the attempt, but it cannot stand in for either
missing governed postimage.

## Disposition

**FATAL.** Preserve this failed Work, Candidate, receipt, and Review as immutable
scars. Grant no engineering-envelope, execution, scientific, result, capability,
or integration credit. Do not retry this Work. Any repair must be a distinct
successor whose inventory census includes both tracked changes and untracked
additions before publication.

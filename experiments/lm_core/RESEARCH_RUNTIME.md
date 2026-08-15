# Minimum viable research runtime

`researchctl` is a deliberately small operational layer over `foundationctl`.
Foundation remains the system of record; this layer decides how much autonomy a
coordinator may exercise without changing the activation-bound authority kernel.

The defaults are intentionally boring:

- `researchctl plan` selects nothing. Use `--work ID` for one explicit item or
  `--auto` to opt into at most three ready items.
- A human may use `--work ID --acknowledge-grandfather` when the *only* block is
  stale frozen-grandfather overlap. This never overrides a live conflict or an
  incomplete dependency, and it never applies to automatic selection.
- `researchctl review-budget --work ID --kind software --check` permits one
  initial review and one correction. It exits `42` when that budget is spent.
- `researchctl withdraw` records an append-only operational stop before a
  Candidate exists. `resume` appends a new state; it never deletes the scar.
- Operational withdrawal does not pretend to be a scientific Decision. It
  suppresses dispatch while preserving Foundation's authority boundary.

Typical use:

```console
./researchctl plan --work lmw2-0123456789abcdef0123456789abcdef
./researchctl plan --work lmw2-0123456789abcdef0123456789abcdef \
  --acknowledge-grandfather
./researchctl plan --auto --max-auto 2
./researchctl review-budget --work lmw2-0123456789abcdef0123456789abcdef \
  --kind software --check
./researchctl withdraw --work lmw2-0123456789abcdef0123456789abcdef \
  --actor coordinator --reason "pre-candidate contract is impossible"
./researchctl resume --work lmw2-0123456789abcdef0123456789abcdef \
  --actor coordinator --reason "replacement contract is registered"
```

This is coordination, not a subprocess executor. Agents still establish normal
Foundation custody and run the exact registered command. Full CI remains reserved
for release, authority, recovery, or explicit forensic gates; focused experiment
checks remain the default.

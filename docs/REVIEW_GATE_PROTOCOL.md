# Single-use review gate

The final integration review is a transaction, not a command to rerun until it
turns green.

## Contract

`foundationctl review-run` binds one review id to one exact candidate commit and
tree. It:

1. requires the invoking worktree to be clean at the exact candidate and the
   candidate to descend from the expected `main`;
2. creates private detached positive and hostile worktrees;
3. COW-clones the declared Lean cache, rejects shared inodes, verifies every
   regular file and symlink target, and runs the official offline cache check;
4. runs cheap strict/currentness, formal-map, research-ledger, status, and intake
   checks before consuming the review fuse;
5. atomically consumes both the review id and candidate commit;
6. invokes `ci/check.sh`, `ci/negative_test.sh`, and
   `ci/rung_negative_test.sh` exactly once each, stopping after the first red;
7. continuously terminates the positive gate if HEAD, tree, index, or tracked
   status moves; and
8. writes an immutable local attestation. There is no retry, force, or override
   option.

A preflight failure does not consume the fuse because no expensive certification
has begun. Once consumed, a failed or interrupted review remains failed. Repair
the defect in a new commit and begin a new review. Do not delete or edit fuse or
attestation records.

The negative harnesses internally run the analyzer once against their injected
counterexample and once after restoration. Those two phases are the definition
of one hostile-suite invocation; they are not retries.

## Invocation

From the clean candidate worktree:

```bash
./foundationctl review-run \
  --review-id <durable-review-id> \
  --candidate HEAD \
  --expected-main refs/heads/main \
  --cache-source <receipt-bearing-worktree-or-.lake>
```

Inspect the local record without changing authority:

```bash
./foundationctl review-status --review-id <durable-review-id>
```

Only after the attestation is green, run from a worktree containing the same
controller version:

```bash
./foundationctl review-cutover \
  --review-id <durable-review-id> \
  --main-worktree <clean-canonical-main-worktree>
```

Cutover requires the attested old `main`, a clean worktree attached to `main`,
three exact single-invocation green suite records, unchanged log hashes, and the
same candidate commit/tree. It detaches the canonical worktree, performs an
old-value-guarded `update-ref`, and switches back to `main`. Any drift refuses
before authority moves.

## Local custody

Fuses, attestations, and cutover receipts live under the shared Git directory at
`foundation-review-control-v1/`. They are local control records, not scientific
evidence and not tracked program state. While a review is active, a kernel-held
exclusive lock and nonce-bound worktree lease reject unrelated `foundationctl`
commands inside its private run root. Raw filesystem or Git mutation is caught
by the continuous repository-identity sentinel.

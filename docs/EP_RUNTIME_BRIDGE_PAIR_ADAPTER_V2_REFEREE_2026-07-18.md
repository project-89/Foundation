# Runtime software referee — projected reciprocal pair adapter v2

Date: 2026-07-18

Packet: `FND-LEAN-MIND-BRIDGES`

Actor: `fresh-runtime-referee`

Role: `referee`

Review kind: software

Verdict: **FATAL**

## 1. Decision

The v2 candidate does not pass its exact evidence boundary. The runtime repair
survived independent static challenge of the four v1 defects, but the official
deterministic-runner receipt records a command that cannot execute the runner,
and the runner cannot materialize the committed evidence tree it describes.
The full-library evidence is consequently not independently reproducible from
the candidate-bound records.

This is fatal to a runtime commit receipt, production integration, packet
promotion, `BODY` or `LEARNING` credit, or any scientific use of the green
full-library observations. It is not a finding that the proposed runtime bytes
are known unsafe. It is a finding that the fourth accepted v1 repair—seeded,
toolchain-pinned, content-addressed, replayable full-library evidence—is still
open at the exact governance boundary.

The packet remains proposed. This review authorizes no production write,
runtime commit, application, formatter run, Cargo run, full CI run, lifecycle
transition, artifact rotation, experiment, or architecture claim.

## 2. Exact reviewed identities

### Foundation lineage

- Review worktree: `/Users/parzival/.codex/worktrees/7804/foundation`
- Branch: `codex/living-mind-grounded-operator`
- Clean pre-review HEAD:
  `d833b5e763a26329b5abfe1f18a9eb1da2ae8543`
- Clean pre-review tree:
  `71d4c6dc7946e9208dc16bc505600ab424386039`
- Immutable v2 candidate core commit:
  `0e23817259780bc6d127e2c8f3568d1b31b5f756`
- Immutable v2 candidate core tree:
  `644964213d769dcb76359343b361dc997eab98dc`
- Artifact-receipt commit:
  `a454b167c865dcf0f2131fecde314360789c4cc3`
- Packet-binding commit:
  `8fc668a779915f55e27969dff1ca5336a196d532`
- Next-action commit:
  `fc6cb42bb8461a2e1d2311c49fe50a57b8dd73f9`
- Author-handoff commit:
  `d833b5e763a26329b5abfe1f18a9eb1da2ae8543`

The official referee event reviews the immutable commit containing this report.
The v2 core and every reviewed artifact were unchanged from `0e238172...`
through the pre-review handoff.

### Eight candidate artifact receipts

All eight receipts bind core commit
`0e23817259780bc6d127e2c8f3568d1b31b5f756`:

1. Lean contract:
   `20260718T142420Z-FND-LEAN-MIND-BRIDGES-artifact-a89b42996785`
2. Apply-ready runtime patch v2:
   `20260718T142531Z-FND-LEAN-MIND-BRIDGES-artifact-b0476eff36ab`
3. Rust candidate harness v2:
   `20260718T142602Z-FND-LEAN-MIND-BRIDGES-artifact-f7dae7817693`
4. Machine candidate certificate v2:
   `20260718T142634Z-FND-LEAN-MIND-BRIDGES-artifact-23d7fd58b3ac`
5. Validation record v2:
   `20260718T142705Z-FND-LEAN-MIND-BRIDGES-artifact-70fbfed07eb8`
6. Historical negative provenance:
   `20260718T142737Z-FND-LEAN-MIND-BRIDGES-artifact-2fbcca04bb73`
7. Deterministic runtime runner v2:
   `20260718T142809Z-FND-LEAN-MIND-BRIDGES-artifact-64219aeae3f6`
8. Candidate design v2:
   `20260718T142842Z-FND-LEAN-MIND-BRIDGES-artifact-599b686c29d7`

The reviewed patch SHA-256 is
`084b6648a17282e3c161a9e0d5347c49eb1dc02410529f372a8d3759c3f8c7aa`.
The reviewed runner SHA-256 is
`6fa638f301a6d2a53e1fae11475b1f52ad48853e8d14e98fa8968efcc9acecad`.
All receipt byte counts and SHA-256 values matched the files on disk.

### Exact clean runtime source and quarantined production object

The candidate declares only this clean runtime source:

- commit: `8fead7f0ab1a9170225e3b14f7ad38b9bba31f72`
- tree: `dbb0c371259e40b00e7e48ab98c400bc6f7f0294`

I independently resolved the Git blobs and SHA-256 values for `Cargo.toml`,
`Cargo.lock`, all fourteen patch targets, and unchanged `graph.rs`. They match
the validation record and certificate. I also archived the exact base crate to
a temporary directory, checked and applied the exact patch there, and verified
all fourteen derived source SHA-256 values. This was a source-only replay; I did
not invoke Cargo, rustc, Lake, CI, or runtime tests.

The separate production integration worktree remained read-only at:

- branch: `codex/runtime-pair-adapter-integration`
- HEAD: `8fead7f0ab1a9170225e3b14f7ad38b9bba31f72`
- tree: `dbb0c371259e40b00e7e48ab98c400bc6f7f0294`
- dirty paths, exactly: `fields.rs` and `parallel.rs`
- binary diff SHA-256:
  `840ece853baefee75e16f0c084604f3be9a5b5e83003a39dd3e7156f5de23b22`

No production bytes were changed.

## 3. Independent review method

This was a genuinely fresh review. I read the packet and claim, the accepted v1
FATAL and its event, the v2 design, Lean source, complete patch, complete Rust
harness, complete machine certificate, validation ledger, historical record,
runner, all raw logs, all status records, the 438-test inventory, all eight
receipts, relevant schemas and policy, the complete base sources affected by the
patch, and the reconstructed derived sources.

I checked Git ancestry, commit trees, blob identities, file hashes, receipt
bindings, status/log hashes, inventory names, packet stage, session census, and
the production quarantine identity. I ran `./foundationctl check --strict`,
which passed before this report with 26 claims, 9 packets, 194 events, 18
organs, and 201 Lean nodes.

The only executable challenge was pure and bounded: patch application in a
temporary archive and exact invocation of the receipt-recorded runner command.
The latter exits before materialization or test execution because its argument
count is invalid. I did not rerun Lake, Cargo, the harness, the certificate, the
full library, or full CI.

## 4. Fatal finding

### F1 — the candidate-bound runner cannot reproduce its evidence cohort

The official runner artifact receipt records this command:

```text
bash certs/finite_gibbs_ep/engine_projected_pair_adapter_v2/deterministic_full_library_runner.sh OUTPUT_ROOT
```

The content-pinned runner requires two positional arguments:

```text
deterministic_full_library_runner.sh SOURCE_GIT_REPOSITORY OUTPUT_DIRECTORY
```

Its argument guard rejects the receipt command before doing any work. Exact
replay produced its usage message and exit status `64`. Thus the sole official
command bound to the deterministic runner is not runnable.

Correcting the missing argument by inference is insufficient. The runner still
cannot generate the committed evidence cohort:

1. It requires an absent or empty output directory.
2. It writes `v2-environment.log`, every `*.stdout.log`, every `*.stderr.log`,
   and every `*.status.json` directly into that one directory.
3. Each generated status record nevertheless declares its log paths as
   `raw/<run>.stdout.log` and `raw/<run>.stderr.log`, paths that do not exist in
   the runner's fresh output.
4. It creates neither the committed `raw/` directory nor the committed `runs/`
   directory and contains no move, copy, or normalization step that could make
   those declarations true.
5. It never creates
   `runs/v2-full-library-test-inventory.txt`, even though the candidate's
   deterministic evidence claim depends on that sorted 438-name inventory and
   its SHA-256.

There is no candidate-bound postprocessor or exact command that transforms the
runner output into the committed tree and inventory. The existing certificate
can verify the already committed cohort, but verification of present bytes is
not a reproduction path for those bytes. The raw logs and status hashes may be
authentic; this finding does not assert fabrication. It establishes that the
candidate's documented deterministic runner and official receipt cannot
independently reproduce what the design says they produced.

The toolchain record has a related provenance crack. The runner captures
`rustc -Vv` and `cargo -Vv` before changing into the reconstructed candidate
crate. Consequently those two commands use the reviewer's ambient toolchain,
not necessarily the candidate's `rust-toolchain.toml`. The actual Cargo test
subprocesses do change into the crate, so this is not a claim that the committed
tests used the wrong toolchain. It means the runner's environment log does not
mechanically establish which pinned toolchain those tests selected. The
committed log happens to report Rust 1.90.0; the runner structure does not bind
that observation to the patched crate.

These defects defeat exact replay at the point where v1 FATAL F4 required a
seeded, toolchain-pinned, content-addressed runtime observation. Since the
receipt and runner are immutable members of the reviewed cohort, this cannot be
closed by silently supplying an argument or manually rearranging files.

## 5. Repairs that survived challenge

The evidence failure above is independently fatal. The following v1 repair
surfaces survived this review within the candidate's explicit scope; they are
not promoted beyond that scope.

### Visible binary32 arithmetic

The reconstructed runtime checks both inclusive visible rails and binary32 word
equality between the reconstructed stored total and the projected total before
the first write. It includes the original `1e30/-1e30` failure, a late invalid
pair rollback, exact rail edges, and an in-rail one-ULP mismatch. The abstract
Lean `EngineVisibleArithmetic` theorem is properly conditional: it proves a
contract for accepted representable plans and does not pretend to derive IEEE
754 behavior. No concrete survivor was found in this seam.

### Early-exit current-fire state

`ep_window` calls the clear helper before disabled/inactive, cold-phase, or gate
returns. The runtime and harness controls prime a prior fire before each exit.
The helper clears the active edge prefix, while the Lean model clears all of its
modeled fired bits. Production consumers inspected here also range over the
active prefix; the candidate does not claim the unused capacity tail is current
edge state. No exposed stale-state survivor was established.

### Bounded counters

The Lean model defines a bounded saturating successor and proves the `MAX-1`
and `MAX` boundaries. Rust uses `saturating_add(1)` for all four counters and
computes the two possible write-counter successors before the substrate call.
Debug and release evidence includes both boundaries. Saturation deliberately
loses exact event cardinality after exhaustion, but the candidate calls the
counters lossy telemetry and makes no exact post-exhaustion count claim. That
tradeoff is explicit rather than a panic-or-wrap refinement defect.

### Entropy surface, mutation evidence, and historical absence

The exact reconstructed no-default library source routes the historical direct
`thread_rng()` test surface through the seeded site-labelled seam. Remaining
direct sites are in the production macro branch, excluded feature/binary
surfaces, or comments, consistent with the candidate's stated boundary. The
certificate's mutation surface is not a proof of all Rust behavior, but its
seventeen dynamic and three static controls cover the accepted v1 defect sites;
static challenge found no concrete surviving mutation that reintroduces one.

The absent historical 431/432 raw log is handled honestly. The historical JSON
names the durable provenance, sets `raw_log_present` to false, and uses a null
raw-log hash. This review does not demand invented bytes. The fatal issue is the
new v2 cohort's broken replay path, not the candid record of an old missing log.

## 6. Preserved open assumptions

This review does not upgrade any boundary the candidate leaves open:

- reverse-map endpoint correctness is not proved merely by involution;
- active-prefix reverse closure remains an external graph obligation;
- later or competing writers must still be excluded across the scheduler;
- feature-gated and binary entropy surfaces are outside this evidence;
- allocation failure is not modeled as a total transition;
- no finite-settle parity, per-sign gradient accuracy, retention, continual
  learning, language behavior, or complete-mind behavior is demonstrated.

## 7. Required versioned successor

The reviewed cohort must not be edited in place. A fresh author amendment must
create new immutable identities and receipts. At minimum it must:

1. record an exact runnable command with both source repository and fresh output
   directory arguments;
2. make one content-pinned runner or companion postprocessor create the final
   `raw/` and `runs/` layout whose paths are declared by the status records;
3. deterministically derive, sort, validate, and write the 438-test inventory,
   or explicitly document and receipt the exact independent derivation step;
4. capture toolchain identity from inside the reconstructed candidate crate and
   fail if it differs from the pinned version;
5. regenerate and receipt a coherent status/log/inventory cohort from that exact
   path, preserving distinct raw bytes and honest timing/path variation;
6. return through fresh independent software review before any runtime commit,
   production application, integration, packet transition, rung credit, or
   experiment.

Until then, the code repair is an interesting machine in the heap, but its
evidence handle is broken. The next legal action is authoring a versioned
successor only.

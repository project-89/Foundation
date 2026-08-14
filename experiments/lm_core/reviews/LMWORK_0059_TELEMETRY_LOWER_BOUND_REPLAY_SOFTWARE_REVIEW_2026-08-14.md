# LMWORK-0059 telemetry lower-bound replay software review

**Reviewer:** `fresh-lm-core-software-referee`

**Role / kind:** packet-assigned `built_rig_referee` / `software`

**Work item:** `LMWORK-0059`

**Submission event:** `20260814T074215Z-LM-CORE-RIG-decision-bd09eb8c53d9`

**Exact submission-introduction commit:** `6a1b6c09745c0278b54cf2ed186f584e8306695a`

**Exact submitted authority / source-and-test commit:** `6a4c66a38b893ede438d43ea66e16c50d093a6d0` / tree `66a3c393c11259e379f1bf33bf2bc930b61c6f54`

**Verdict:** **PASS**

## Review boundary

This is a genuinely fresh, creditless software review rooted at the exact Git commit that introduces the submitted event. I did not author, repair, submit, adjudicate, integrate, or render this work. I made no candidate, packet, generated-view, policy, schema, validator, measured-child, scientific, or credit change.

I did **not** run `ci/check.sh`, Lake, GenViews, either full Foundation or Living Mind test suite, N2, a numeric certificate, `foundationctl render`, or any measured child. The only executable checks were Python byte compilation, the focused telemetry test module, strict registry validation, Git/read-only hashing, and one offline `verify-run` settlement against a fresh byte-copy of the frozen final vault. The replay read already-recorded receipts and event transcripts; it did not invoke their commands.

## Registration, submission, and predecessor scar

The registered row has canonical ready-state SHA-256 `cc23e940eee3236361dcf3829d97089ac42a3123ebf02d507fbd3fd29d7cb977`. Its registration event content hash recomputes to `c93fe1a4b9c3c2998f9754a263583b967e2f8fd0436932ea5e475eec9d872e1e`. The submission event content hash recomputes to `bd09eb8c53d93acbd1150e4f3a4b6eb040dfceee57bfd83f46a85e819e049d7a`, binds context SHA-256 `6d0c140eb244eaa812ef028e0bd102faedc0a5c8700a1e397affb66378500249`, names exact authority `6a4c66a`, and is introduced only at `6a1b6c0`.

The exact blocked LMWORK-0056 lineage remains present and immutable:

- submission `20260814T061737Z-LM-CORE-RIG-decision-71b5452e0ed6`, introduced at `49b118085e93f0db83dd1ee45a67b4f35a22a05b`;
- 18,666-byte FATAL report SHA-256 `5f47b2ba255aec2aa95da6b160e634175e431327c98cf5f8a65630854ee389ad`, blob `3edaf83e4f7022205a0802738c8b58fd9576ebfe`, at commit `25e3c825fb295e6f225b9ad76d55ee41375a7d6d` / tree `cfcb6188c2ba95d3699c61402d6b1db22cebc0f9`;
- FATAL event `20260814T063207Z-LM-CORE-RIG-referee-06a285ce5bdc`, introduced at `beed64b16627ab812703cd4d8514d21b8b1035a9`;
- blocked decision `20260814T063605Z-LM-CORE-RIG-decision-f8fa10a6b033`, introduced at `72a8a3c9d480ef9d495fd20e364117d766b1d52b`;
- terminal handoff `20260814T063655Z-LM-CORE-RIG-handoff-ae6d5ea43bd7`, introduced at `ca4acd7c2c3a6ce9368b5a137767a0c7bd1f04c2` / tree `b8ac5d479f35df12e4b24165b1f1479f99572f98`.

That terminal commit is an ancestor of this submission, and the registry still marks LMWORK-0056 `blocked`. This PASS repairs a distinct verifier identity; it does not revise the old failed exit or FATAL disposition.

## Exact repair scope

The semantic repair is exactly the direct diff `4f82c6b..6a4c66a`: two files, no packet, no lifecycle object, and no other path.

| Path | Git blob | Bytes | SHA-256 | Diff |
|---|---|---:|---|---:|
| `experiments/lm_core/reconciliation/control_plane_measurement/measure_gate.py` | `e783edb50ef883046f4f9a3e55861f48bdd2b4eb` | 136,003 | `db8acba43caa19a33ac02ac09e8445c633103012d76154e1b13a2e11d5649c34` | +1,059 / -115 |
| `experiments/lm_core/tests/test_control_plane_measurement.py` | `a66ccb7e7b2c6fdbad919dc678559e01cb34a4dc` | 78,246 | `aa69724f5f945f6b8ef9c3aa029135c2d6621e41572bf503eaa7f4447c4e85f3` | +684 / -0 |

`git diff --check` passes. Every `measure_gate.py` source hunk is confined to verifier constants and the `verify-run` settlement region before `run_gate`; the child-facing runner has no diff. `ci/check.sh`, `foundation_measure_hooks.py`, `measure_foundation_tests.py`, `sitecustomize.py`, `foundationctl`, and `program/packets/LM-CORE-RIG.json` are byte-unchanged across the repair. Existing test assertions are unchanged; the test diff is additive.

## Independent defect and repair audit

I independently traced the candidate against the row's fail-closed requirements and the shadow finding ledger.

| Finding | Independent disposition |
|---|---|
| Incomplete accounting could be paired with empty or truthy histograms. | Closed. Every accepted incomplete gate requires nonempty dictionaries, positive exact `int` counts (not booleans), identical reason/binding keys, equal per-reason totals, and an aggregate total reconstructed from the transcript. |
| Path/file replacement could race verification. | Closed for the registered local threat boundary. The verifier holds mode-0700 directory descriptors, takes a mode-0600 regular-file census, opens with `O_NOFOLLOW`, binds `(dev, inode, size, mode)`, rechecks after reads, and rejects late directory-path or content drift. |
| The original frozen vault could be used as output or silently substituted. | Closed. The optional source contract binds 40 files, 86,820,141 bytes, and manifest `dedb3572...`; source and destination directories and every corresponding file inode must differ; both held vaults and their paths are rechecked before and after publish. Same-directory, mutation, coherent-substitution, and hard-link controls fail. |
| Test attribution bound only a digest. | Closed. Descendant test events bind exact byte length, SHA-256, and `raw_value_persisted=false`; `test_finished.safe_test_id` must reproduce the binding; every digest must resolve to the discovered report, except the reserved SHA-256 of `__unattributed__`. |
| A successful suite summary could coexist with failed timing rows. | Closed. The report is rebuilt from its bound transcript, its stable fields must match, IDs must be unique and ordered with the exact manifest digest, and only green statuses consistent with all result counters are accepted. |
| Truthy outcome and repository values could masquerade as typed green values. | Closed. Exit, timeout, stream completion, instrumentation validity, repository identity flags, before/after identity, coverage semantics, and observer/measured-process separation are checked with exact types/values. |
| A rejection after summary write could leave a green-looking artifact. | Closed. Settlement writes a mode-0600 provisional file, rereads and rechecks both vaults, publishes by no-replace hard link, rechecks again, and removes provisional/final artifacts on rejection. |
| The native-root disclosure pair was counted without causal order. | Closed. Exactly one intent and one spawn must occur in transcript order with strictly increasing typed wall and monotonic clocks, matching nonvolatile payloads, and one typed child PID only on spawn. The receipt's two observations remain explicit while the canonical causal count is one pair. |
| Late extra-file and directory-swap attacks could occur at publish time. | Closed. Final held-directory census, snapshots, path identities, and source checks run on both sides of the atomic publish; the focused late-mutation controls leave neither pending nor final summary. |

Gate-specific vocabularies are exact. Unknown, empty, malformed, negative, boolean, cross-gate, missing-attach, parse/read-error, digest/count drift, undiscovered-test, unauthorized reserved-bucket, non-green child, dirty/wrong candidate, or duplicate-summary states all fail closed. The summary explicitly reports global process accounting as incomplete whenever a lower bound remains.

## Frozen evidence custody

I computed each canonical digest with the predecessor report's exact serialization before the focused tests/replay and again afterward:

```sh
find . -maxdepth 1 -type f -print0 | LC_ALL=C sort -z | xargs -0 shasum -a 256 | shasum -a 256
```

| Original vault | Mode | Files | Bytes | Manifest SHA-256 | Before / after | `run-summary.json` |
|---|---:|---:|---:|---|---|---|
| `/tmp/lmwork-0056-full-telemetry.ElsQ19` | 0700 | 2 | 2,060,320 | `cbab76abc551300dd56d1381cf50ed4d35bc69f019e2008f579a868a83a94c8c` | identical | absent |
| `/tmp/lmwork-0056-retry-telemetry.w5ZEYc` | 0700 | 8 | 1,968,870 | `4edd07b3d239c1f00e869692c081857e4450ae9fef65c947373ed42cb4b8c461` | identical | absent |
| `/tmp/lmwork-0056-final-telemetry.40oVLg` | 0700 | 40 | 86,820,141 | `dedb35728ed3fbc07698cce574dd438d90fd12f4a97e894d21a79093345d526d` | identical | absent |

The final original still binds `foundation-tests.json` SHA-256 `c6a6f26a7a4e2436731eafc5c892103b9ea031eed0df83a65d7ac7bc9d6d41ce` and `living-mind-tests.json` SHA-256 `7b8af6dcceedf99200b9117d17eda060aea2ab74d01935223dd2cf4599dac999`. All vault entries are regular mode-0600 files. No byte, name, mode, or directory identity changed.

## Implementer replay and fresh referee replay

The submitted private replay `/tmp/lmwork-0059-final-replay.fdEK2w` has a 40-file pre-summary manifest exactly equal to the frozen source and a mode-0600 `run-summary.json` SHA-256 `152d8cd4b2341d40fec901aa08b461041e9e3de2dd668367561689fda417b5a7`. It binds candidate `7c48073281a57713272c51b3a9a12211ad00423c` / tree `34b07ccab13c9514d00eb0a1e1ed6493a08830c5`, all 19 labels in exact gate order, both exact test reports, 11 exact gates, 8 explicit-lower-bound gates, and `global_complete=false`.

I made a separate mode-0700 byte-copy at `/tmp/lmwork-0059-referee-replay.NlIJPh`. Before settlement it had 40 regular files, 86,820,141 bytes, the same `dedb3572...` manifest, and zero shared file inodes with the original. I ran only the candidate `verify-run` entry point against a clean detached checkout of `7c48073` / `34b07cca`, with the original final vault supplied read-only as the exact source contract. It returned 0 in 1.877 seconds and created summary SHA-256 `ea792ef7fbfc49cc06889c22d768e4364494f918aa8a7ba84e5e90644fb60066`.

The two summaries differ only in `verified_at`. After deleting that field and canonicalizing with sorted JSON, both hash to `577b0334e022900d22b3b44f755de42d05108c37f01e89c86fb38fa4f4c285bf`. The referee summary independently reproduces:

- 19 receipts and 19 bijectively named event transcripts;
- Foundation 191 tests, ID manifest `4c532d82...`, baseline match true;
- Living Mind 314 tests, ID manifest `aefb6dc4...`;
- lower bounds on gates 0–6 and 8 only;
- native-root receipt count 2 / exact causal pair count 1 for gates 0, 1, and 8;
- Foundation 108 test IDs carrying attributed blind spots;
- Living Mind 122 attributed test IDs plus 845 transcript-proved reserved `opaque_cwd_not_inspected` suite operations;
- 11 exact gates, 8 explicit lower bounds, and global completeness false;
- exact clean repository identity before, during, and after replay.

The three original vaults were rehashed after this replay and remained exact. No measured child was invoked.

## Focused validation

- `python3 -m py_compile` on the two modified Python files: PASS.
- `python3 -m unittest experiments.lm_core.tests.test_control_plane_measurement`: **32/32 PASS** in 27.496 seconds.
- The added synthetic verifier controls cover the positive 19-gate settlement plus empty/boolean/cross-gate counts, missing attaches, event digest/count/parse/identity drift, native causal pairing, observer census, coverage note, binding totals, exact test identities, reserved-bucket restrictions, contradictory test status, duplicate IDs, typed outcomes, repository and instrumentation drift, extra/wrong-mode/symlink files, dirty candidate, duplicate summary, source/destination aliasing, source mutation/substitution/hard links, directory swaps, late files, and post-write source/output swaps.
- `git diff --check 4f82c6b..6a4c66a`: PASS.
- `./foundationctl check --strict` at the exact submission-introduction ancestry: PASS, 30 claims / 19 packets / 1,010 events / 18 organs / 320 Lean nodes.

These checks are deliberately narrow. They validate the repair and frozen replay without resummoning the 26-minute Git-history courthouse.

## Verdict

**PASS.** The repair is exactly scoped, the child-facing observer is unchanged, every accepted lower bound is reconstructed from frozen transcript evidence under a gate-specific vocabulary, test bindings reconcile exactly, global incompleteness remains explicit, both frozen-vault custody and atomic settlement fail closed, and an independent replay reproduces the submitted result without executing a measured child.

This is creditless instrumentation repair only. It grants no theorem, proof, experiment, scientific evidence, independent-validation, integration, capability, packet, promotion, rung, execution, performance, or speedup credit. A distinct adjudicator must still bind this report and decide LMWORK-0059.

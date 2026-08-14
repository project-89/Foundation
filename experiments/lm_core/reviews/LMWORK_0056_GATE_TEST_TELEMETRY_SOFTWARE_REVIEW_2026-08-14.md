# LMWORK-0056 gate/test telemetry software review

**Reviewer:** `fresh-lm-core-software-referee`

**Role / kind:** packet-assigned `built_rig_referee` / `software`

**Work item:** `LMWORK-0056`

**Submission event:** `20260814T061737Z-LM-CORE-RIG-decision-71b5452e0ed6`

**Exact submission-introduction commit:** `49b118085e93f0db83dd1ee45a67b4f35a22a05b`

**Exact submitted authority:** `7c48073281a57713272c51b3a9a12211ad00423c` / tree `34b07ccab13c9514d00eb0a1e1ed6493a08830c5`

**Exact source-and-test commit:** `16a1664eec3f898b7b5c25cfe05e4278b61b5dcb` / tree `29a56c4c83720b026fd4a2ed42d66bf67140b443`

**Verdict:** **FATAL**

## Review boundary

This is a genuinely fresh, creditless software review of the exact submitted candidate and its preserved external telemetry. I did not author, build, submit, adjudicate, integrate, or render this work. I made no source, test, packet, policy, schema, validator, generated-view, or scientific change. I did not rerun `ci/check.sh`, Lake, GenViews, either full unit-test suite, N2, or a numeric certificate.

I did run the candidate's focused observer module once. Its 27 tests passed in 24.041 seconds. I also replayed only the terminal `verify-run` operation against the frozen final vault. That read-only replay returned 86 with the same fail-closed diagnostic and did not create `run-summary.json`. These small checks do not replace the preserved complete run.

The verdict is about settlement of the complete instrumented gate. It does not erase the useful observer implementation or the fact that every measured child in the final attempt exited zero.

## Candidate binding and scope

The source commit is a direct descendant of settled base `2bd1688c5740c232cab9d377dcc923381cb97c2c`. Its exact semantic diff is the six registered paths below and no packet file. The later commits through `7c48073` contain only append-only lifecycle events and mechanical formal-map/program/Living-Mind projection settlement; `git diff 16a1664..7c48073` shows no change to any of these six source/test blobs.

| Path | Git blob | Bytes | SHA-256 |
|---|---|---:|---|
| `ci/check.sh` | `52d2b40ef7beaddfb47529b3c9b268077edd112d` | 6,094 | `33a9b1144e09b423f8548116961fca44c8d917f1d1c55afc4261e3b5f44ea382` |
| `experiments/lm_core/reconciliation/control_plane_measurement/foundation_measure_hooks.py` | `0f9be1dabb5efc47744376b0f83d01772020e1f0` | 23,071 | `d15853443bb2e77d72949ea91537133e55ea2cec1e225ed6d4bffcd5d15107b6` |
| `experiments/lm_core/reconciliation/control_plane_measurement/measure_foundation_tests.py` | `a6ad903f91f4ee9b7e24c1a4a66a173a33851a29` | 35,874 | `6df0eadedb159f8b17a70ced169ff0adb18efae7c94f8f353d0de4f738c3f6f4` |
| `experiments/lm_core/reconciliation/control_plane_measurement/measure_gate.py` | `8e5dedca44765b90a9219d054203b131bcd5ae6f` | 97,675 | `6b54679ed44d0efc45c533106d6d1dad86515a74c14606a7a8d13bf69c63fb70` |
| `experiments/lm_core/reconciliation/control_plane_measurement/sitecustomize.py` | `efc2370d1791a3dff3393f0d451491702d800c9a` | 3,916 | `57f8d45902eb9b643611a6a23fc8fa1c38bf0b5d7e71ae3cd69018d319636653` |
| `experiments/lm_core/tests/test_control_plane_measurement.py` | `96ff3e4f5750150b4663113bf89fe85c02115260` | 45,439 | `b9e0a6a598563c939464c309aa9bceebf95974b148aaf4b0153d6b7c20e9b5ad` |

The submission event is content-addressed by `71b5452e0ed60ae27271b66afee5ad8af14066f73789416c8e33dd83d6c4181f`. It binds claim `20260814T053722Z-LMWORK-0056-cd4ccc77`, context SHA-256 `2c886c2818370f2525b58c8f69ffb1c7596190b6eb28484e338c8c3dd8b94a4e`, execution `lmwork-0056-final-ci-20260814t0535z`, and credit `false`. The event explicitly discloses the failed final verifier and requests fresh software adjudication; it does not claim PASS.

## Preserved run scars

All three directories were mode 0700 and contained only regular files when reviewed. I rehashed every file without writing into any vault.

| Vault | Bound candidate | Files | Bytes | Relative-name-ordered shasum-manifest SHA-256 | Persisted outcome |
|---|---|---:|---:|---|---|
| `/tmp/lmwork-0056-full-telemetry.ElsQ19` | `16a1664` / `29a56c4c` | 2 | 2,060,320 | `cbab76abc551300dd56d1381cf50ed4d35bc69f019e2008f579a868a83a94c8c` | Gate 0 `lean-build` exited 1 after 4,120.590 s; repository identity remained exact and clean; instrumentation was non-green with two `failure_marker_append_failed` and two `rss_observer_failed` observations. The author identifies this as the ENOSPC scar; raw child output was intentionally not persisted. |
| `/tmp/lmwork-0056-retry-telemetry.w5ZEYc` | `16a1664` / `29a56c4c` | 8 | 1,968,870 | `4edd07b3d239c1f00e869692c081857e4450ae9fef65c947373ed42cb4b8c461` | Gates 0–2 exited 0; gate 3 `program-views` exited 1 because the newly introduced source made the inventory projection stale. All four receipts kept exact clean repository identity. |
| `/tmp/lmwork-0056-final-telemetry.40oVLg` | `7c48073` / `34b07cca` | 40 | 86,820,141 | `dedb35728ed3fbc07698cce574dd438d90fd12f4a97e894d21a79093345d526d` | All 19 measured children exited 0 with valid instrumentation and exact clean repository identity. Terminal `verify-run` exited 86; no summary exists. |

The canonical manifest digest in this report is computed from the following exact serialization, run from each vault root:

```sh
find . -maxdepth 1 -type f -print0 | LC_ALL=C sort -z | xargs -0 shasum -a 256 | shasum -a 256
```

The submission separately records aggregate SHA-256 `404f6a340752b490f2dc94664db91caea3d53d36973f91f959eb233f886c8b5`; that aggregate's serialization is not stated in the event. A simple relative glob `shasum` serialization yields `fc69bd3f66677bcb920249a04b40ce0f6305f140359951225fbc34f8fe3c1f7f`. These values are not contradictions: aggregate digests are format-dependent. The explicit command and per-file manifest below are the review binding.

## Final child outcomes

Every final receipt has child exit status 0, no signal, no timeout, complete child streams, `instrumentation.valid = true`, exact root argv binding, exact before/after commit and tree, clean tracked status, tracked-file byte identity, and green LMWORK-0052 causal checks.

| Seq. | Gate | Wall seconds | Process accounting |
|---:|---|---:|---|
| 0 | `lean-build` | 5.486 | lower bound: `native_root_descendant_launches_unobservable=2` |
| 1 | `genviews-axiom` | 219.581 | lower bound: `native_root_descendant_launches_unobservable=2` |
| 2 | `program-strict` | 16.470 | lower bound: `opaque_cwd_not_inspected=741` |
| 3 | `program-views` | 16.554 | lower bound: `opaque_cwd_not_inspected=780` |
| 4 | `living-mind-status` | 0.178 | lower bound: `opaque_cwd_not_inspected=4` |
| 5 | `foundation-tests` | 1,444.184 | lower bound: `opaque_cwd_not_inspected=72,496` |
| 6 | `living-mind-tests` | 92.643 | lower bounds: environment mapping 1; missing instrumentation directory 1; opaque argv 1; opaque cwd 2,617; isolated/environment-ignoring Python 30; event path not propagated 20; event stream redirected 5 |
| 7 | `n2-regressions` | 0.060 | complete |
| 8 | `generated-diff` | 0.031 | lower bound: `native_root_descendant_launches_unobservable=2` |
| 9 | `cert-r0-value` | 0.374 | complete |
| 10 | `cert-clr-repulsion` | 0.488 | complete |
| 11 | `cert-alpha-readout` | 0.199 | complete |
| 12 | `cert-noise-band` | 0.278 | complete |
| 13 | `cert-bessel-ratios` | 0.295 | complete |
| 14 | `cert-lt03-decalibration` | 0.305 | complete |
| 15 | `cert-annealed-extinction` | 0.290 | complete |
| 16 | `cert-binding-verdict` | 0.039 | complete |
| 17 | `cert-edge-memory-instrument` | 8.644 | complete |
| 18 | `cert-edge-verdicts` | 0.041 | complete |

The two parent-owned post-hoc timing reports are also internally green:

| Suite | Tests | Result | Timing rows | Wall seconds | ID-manifest SHA-256 | Baseline match |
|---|---:|---|---:|---:|---|---|
| Foundation | 191 | 0 failures, 0 errors, 1 skip | 191 | 1,444.100 | `4c532d82f228250258e66fa22c6d468e721c58a0fb324ad0e2b101abb97e9c74` | true; prior two stale-map failures repaired |
| Living Mind | 314 | 0 failures, 0 errors, 0 skips | 314 | 92.527 | `aefb6dc4237acd60e825e6887458342b6d2a895d9032e094f9525475d7b3f1c6` | no external baseline claimed |

This is valuable evidence. It is not a complete `ci/check.sh` PASS because the verifier is part of that command and runs before the final `ALL GATES PASS` line.

## Decisive verifier defect

The failure is deterministic in the submitted source.

1. `verify_run` accepts an incomplete native-root gate only when the reason histogram is exactly `{"native_root_descendant_launches_unobservable": 1}` and the label is `lean-build`, `genviews-axiom`, or `generated-diff`.
2. Gate 0's bound event transcript records the same disclosed native-root limitation on both `measured_root_spawn_intent` and `measured_root_spawn`. Aggregation therefore produces the internally faithful count 2.
3. Gate 0 is consequently rejected as `gate process accounting has an unapproved unknown`. The exact frozen replay returns 86 before candidate-head or summary settlement. No `run-summary.json` exists.
4. Normalizing only that double observation would not close the candidate. Gates 2–5 carry exact disclosed `opaque_cwd_not_inspected` lower bounds that the verifier has no gate-labelled acceptance path for. Gate 6 also includes `telemetry_event_path_not_propagated`, which is absent from the observer-self-test allowlist. Gate 8 repeats the native count 2.
5. The focused test `test_nested_observer_unknowns_require_exact_discovered_test_attribution` tests the helper with a synthetic Living Mind receipt. No focused test drives `verify_run` across a realistic 19-gate receipt census with the lower-bound patterns produced by the real observer. The focused suite can therefore be green while the sole complete-run settlement path is impossible for its own receipts.

This is not permission to accept arbitrary unknowns. A repair must reconstruct every accepted histogram from the bound event transcript, use exact gate-specific reason vocabularies, reconcile test-ID bindings to the per-test reports, retain explicit global incompleteness, and reject missing attaches, malformed or unbound counts, transcript drift, observer failures, non-green children, repository drift, or test-manifest drift. It must replay a byte-identical private copy of this evidence rather than summon the courthouse again.

## Verdict

**FATAL.** The observer preserves useful child evidence and all 19 final children are green, but the submitted end-to-end gate cannot settle the exact lower bounds it emits. `ci/check.sh` therefore exits 86, emits no complete-run summary, and never reaches its PASS terminus. The complete instrumented acceptance condition is not met.

LMWORK-0056 must remain failed/blocked as an immutable scar. A distinct successor may repair only verifier settlement and replay a proved-identical copy of the frozen vault. It may not rerun the children, rewrite this FATAL, or claim that disclosed lower bounds are complete accounting.

No theorem, proof, experiment, scientific evidence, independent validation, integration, capability, packet, promotion, rung, execution, or credit authority is granted.

## Appendix A: exact preserved-file manifest

### Cold ENOSPC scar

| SHA-256 | Bytes | Relative path |
|---|---:|---|
| `2abac9ac9e23565db99740bd02f1f6b38e724fb69453ee42cb4656e1778d475c` | 2,033,230 | `gate-000-lean-build-1786680050113510000-27142.events.ndjson` |
| `0084ccf7889e48c0711ec45c82f00f3a161184afe3615d40be37e37f3ecb1ff1` | 27,090 | `gate-000-lean-build-1786680050113510000-27142.json` |

### Projection-stale retry scar

| SHA-256 | Bytes | Relative path |
|---|---:|---|
| `df16c5cad766b96322ad22bfb48d174c4b7d76f08367600737bb7700d30d6f52` | 52,849 | `gate-000-lean-build-1786684374132947000-57358.events.ndjson` |
| `374d437a3d21b7f22db3ba8c332c47a3030e986affd05f9f31a5c304f112577e` | 26,916 | `gate-000-lean-build-1786684374132947000-57358.json` |
| `7bfbf53676f7c7ce5d9bbbaf0b77714aaa7f17224ca62409915bc25e6e5c1ff0` | 107,805 | `gate-001-genviews-axiom-1786684468089261000-57561.events.ndjson` |
| `9792b1f22a04d19d1647d28f990f0859b8ed964b3e7f04de7337e2d7eb75e9b7` | 26,974 | `gate-001-genviews-axiom-1786684468089261000-57561.json` |
| `2666f67e7d86fb24359749c8756b7bf2fdc89f8e19ab2f48eee9a722a55daabe` | 828,279 | `gate-002-program-strict-1786684670002697000-58117.events.ndjson` |
| `24eca542ffbde5c4c30b3184e2dd9bf18a18eb8e5c02a728c6f06f33f5545a6c` | 27,272 | `gate-002-program-strict-1786684670002697000-58117.json` |
| `ff867f96f5f3f756e71c7503cb81ee82dbe9818145e98b79095e95373fdacd5d` | 871,559 | `gate-003-program-views-1786684685406721000-58897.events.ndjson` |
| `34055dd359f5ef54fd191ff62aeea6880e1d5b09cdcca75868a780e2a091e466` | 27,216 | `gate-003-program-views-1786684685406721000-58897.json` |

### Final green-child / failed-settlement vault

| SHA-256 | Bytes | Relative path |
|---|---:|---|
| `c6a6f26a7a4e2436731eafc5c892103b9ea031eed0df83a65d7ac7bc9d6d41ce` | 170,977 | `foundation-tests.json` |
| `33b526079165a256c3ca20e51d8ccc3e63bb5ec5da9f9e0dd51eb9279a19eb12` | 9,958 | `gate-000-lean-build-1786685880803278000-86510.events.ndjson` |
| `ad8998afcd9a67796bb977b1357b75a53d07a9269ead24db3da8e73e23c37adc` | 26,884 | `gate-000-lean-build-1786685880803278000-86510.json` |
| `17b2c8d7d1b30bdfd90ee38a204bca3a3096a02a4c7fdcedbd04da247779a6ff` | 117,324 | `gate-001-genviews-axiom-1786685886810525000-86569.events.ndjson` |
| `ee5b611d8c4fafdd1794e0337141ce78bb400ac7ba3c84b1f69e8bd75294afc6` | 27,002 | `gate-001-genviews-axiom-1786685886810525000-86569.json` |
| `0b1f1ec0717029d5570b7a830f1497deefdffd20091f5f05f4d23ca0ed9d0542` | 829,281 | `gate-002-program-strict-1786686106944675000-87178.events.ndjson` |
| `60c16b6f33959a6492b5604410c0c60065911589362b4445eb4c92f0a3a13e43` | 27,269 | `gate-002-program-strict-1786686106944675000-87178.json` |
| `acc9292aa2f1b49ab2f1ceb7fa873ffc0460fa5e55c276d80b0db07ef1aa1412` | 872,058 | `gate-003-program-views-1786686124172766000-88001.events.ndjson` |
| `13409334eb82a3e4d66ebf1f1d093a8a7f648ac2b2e9ad369eebb6fee5d318ac` | 27,227 | `gate-003-program-views-1786686124172766000-88001.json` |
| `c73fef1a40a940ec8333c5be3194e9b8fc4d56b66b922fd6fcbafe6b8fbcbe8d` | 12,598 | `gate-004-living-mind-status-1786686141229427000-88860.events.ndjson` |
| `206c595f6e50a072f7d8bc9587271790edf3944302112f3e9b9c5e4822974e36` | 27,099 | `gate-004-living-mind-status-1786686141229427000-88860.json` |
| `913febba620c86b762cb663223eead8cceaaa7de947a98871eb0351291a9ac88` | 80,635,461 | `gate-005-foundation-tests-1786686141870603000-88879.events.ndjson` |
| `1691602db318dd210b832d0474fc66a6560e4bd7501a043f73fcd9c4fbcac48b` | 38,443 | `gate-005-foundation-tests-1786686141870603000-88879.json` |
| `3749c526fdb2b840c44976817d397a4af7d4c1da395aff488b0c77eadb5b1d53` | 3,261,928 | `gate-006-living-mind-tests-1786687587844395000-65714.events.ndjson` |
| `1e1b7c8de996d211257554e91454671cb83c11818b3b5cb7b4ff3072a399e9ec` | 40,619 | `gate-006-living-mind-tests-1786687587844395000-65714.json` |
| `d6eb21784a20ecf6ce8281689f284dc692f47023b23e7a972c6f4fa020400995` | 8,091 | `gate-007-n2-regressions-1786687681008622000-69253.events.ndjson` |
| `23cd9f56ac74708405c182fb5337b0a4630c0b1de58d6e3385d73710544f8a86` | 26,798 | `gate-007-n2-regressions-1786687681008622000-69253.json` |
| `a3fcf8a5e5f7716aa7bfd9758331b5d65edfca2fed3406bd2107de4b67b2d3c2` | 7,599 | `gate-008-generated-diff-1786687681567823000-69270.events.ndjson` |
| `ba5c83bfe5b08da163290ba22a0da3993bb83cbb29cfaa65ec4245050e8271f6` | 27,026 | `gate-008-generated-diff-1786687681567823000-69270.json` |
| `09a40b1bf044dae21721f65c4078e1aaccf5c750b519c7d43298b99f9b1ed5de` | 8,063 | `gate-009-cert-r0-value-1786687682072758000-69284.events.ndjson` |
| `d6d1a04ee61254d8c8a99fdc2cf59fd322ad913df0015ecf2389176204c5928b` | 26,805 | `gate-009-cert-r0-value-1786687682072758000-69284.json` |
| `5b07580b88ff1a730608c4b363b08d994ceb6f268ef196fb73da532df687fc0c` | 8,203 | `gate-010-cert-clr-repulsion-1786687682922729000-69298.events.ndjson` |
| `ffa059e2b434b6c83bba68ee6b5d1e34e158496cd7b950e8f84c624e34db5646` | 26,789 | `gate-010-cert-clr-repulsion-1786687682922729000-69298.json` |
| `278cb3603ff094abea454bdaa08879dd1a2ff493cf035f7ffb60ee1491d4b931` | 8,203 | `gate-011-cert-alpha-readout-1786687683883725000-69313.events.ndjson` |
| `ee3a7bf049cb896d08ea699a812d3718191fa36b846d6d0c59bc8824a71d15b5` | 26,827 | `gate-011-cert-alpha-readout-1786687683883725000-69313.json` |
| `face474d0cce70d9c39108c4a5637de6f96b12c44c9df4b7f81de030c134c9a4` | 8,119 | `gate-012-cert-noise-band-1786687684554822000-69327.events.ndjson` |
| `37dade3d57208a833737b632275a120714eb665ca68b33e4dbfa1059cfc0fe44` | 26,869 | `gate-012-cert-noise-band-1786687684554822000-69327.json` |
| `e5c1ac90275d48634210d5d7ea0b05a573a2bd68ca62cd088bc1d0d3728381dc` | 8,203 | `gate-013-cert-bessel-ratios-1786687685298720000-69342.events.ndjson` |
| `ad7318c20825133f47bdf63ad0afdd591c7b3d54e3a2dd40a79c9180f3462b79` | 26,773 | `gate-013-cert-bessel-ratios-1786687685298720000-69342.json` |
| `15370d6a6921ea42eb16e8fa372f07f0d0d1a5001ea3cc03716d5e30b450c38d` | 8,343 | `gate-014-cert-lt03-decalibration-1786687686048819000-69356.events.ndjson` |
| `f2351d1ce85e313a550b1d38afaf4a6af1f196c404b3c08202244f3bbeda17f7` | 26,843 | `gate-014-cert-lt03-decalibration-1786687686048819000-69356.json` |
| `b07f0b02044289b7158aadabd8101276dd3c03fb0a3e28fd3853c0645544a63f` | 8,371 | `gate-015-cert-annealed-extinction-1786687686827560000-69372.events.ndjson` |
| `a700757421e1bd79f8bcf87e7521b8287a78425536a1f8c106e41b8b215cff73` | 26,850 | `gate-015-cert-annealed-extinction-1786687686827560000-69372.json` |
| `15c7f9649816806253767fd9486edcdf951e66546cb1a031fddfcb3583153ab6` | 8,259 | `gate-016-cert-binding-verdict-1786687687577836000-69401.events.ndjson` |
| `fa5a54df9570fc88830dc656eaa82daa45fe4ffc8fa69062a929f18c555ffb05` | 26,861 | `gate-016-cert-binding-verdict-1786687687577836000-69401.json` |
| `42e6135bd3947e96960c05df57f6f64006b85eddd2e8083d9e8e89d96de608f1` | 12,671 | `gate-017-cert-edge-memory-instrument-1786687688076876000-69415.events.ndjson` |
| `858eca7aa26a6102bf51ff105e399e35700fb28b9c2ee031d1f51f0c5ef08559` | 26,845 | `gate-017-cert-edge-memory-instrument-1786687688076876000-69415.json` |
| `f44caf32a3ae1882b537b365f69c700618d7a59d0585707f885532d24fe0bf0a` | 8,203 | `gate-018-cert-edge-verdicts-1786687697180574000-69452.events.ndjson` |
| `0547bca917935044ac92276fb605ebc456e7b49fb10dbabc0b2a9587ff64c132` | 26,835 | `gate-018-cert-edge-verdicts-1786687697180574000-69452.json` |
| `7b8af6dcceedf99200b9117d17eda060aea2ab74d01935223dd2cf4599dac999` | 271,564 | `living-mind-tests.json` |

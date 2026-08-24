# EP V4 lease-v2 model repair — independent software Review

Verdict: **PASS**

- Work: `lmw2-aeb5ffdf97a44b0a5a9d802ece92fe19`
- WorkSpec: `fbcb2ac483acb792c39a02203347db19e05a7104607610fe1ff509147266f58b`
- Candidate: `654bf446c20c5c07e44651c25056d6af761a25d5c9f404f280e3dda90ef1d06c`
- Required envelope Decision: `67f12dc8d065ecb11a6bf3cdad687db52b4d5b55c28eb78bafc362af6f36468f`
- Producer: `codex-retention-builder-v1-4`, session `20260822T141124Z-codex-retention-builder-v1-4-ae3e93e7`
- Reviewer: `fresh-lm-core-software-referee`, session `20260822T142339Z-fresh-lm-core-software-referee-9e26f898`

## Ruling

The exact Candidate satisfies the WorkSpec's rung-0, credit-false source-repair claim. It preserves ten failed-run scar/receipt files and changes exactly two source paths:

| Source postimage | SHA-256 | Bytes |
|---|---|---:|
| `experiments/lm_core/two_slot_delay_covariance_v4/model.py` | `2d40605bc551b1b9b21b68dfe1f80eb06aa5b58c5523630773239b1a1b6ae0a8` | 24,910 |
| `experiments/lm_core/two_slot_delay_covariance_v4/tests/test_v4_runner.py` | `0bb5a6e83bba41752772084f9de2edc1eb1ad78d2d5633e9ead352bcc28878e7` | 31,210 |

Both postimages are byte-identical to donor commit `ee2405ab106f116c7d9eae20fb29e9b391d145e2`, with Git blobs `8fbfce5d1f8b1d1416d37616bfb4281ad995cc1d` and `94230b64bb56f107968d4948013a0136c58b1a57`. No other file beneath the EP V4 source directory changes from the clean Candidate parent.

No P0 evidence-integrity or claim-invalidating defect was found. Under the assigned hard stopping rule, lesser P1/P2 refinements are backlog and do not punch this Review. This verdict grants no Decision, integration, envelope replacement, nonce, lease, scientific retry or execution, seed use, terminal corpus, publisher invocation, result, evidence, EP finding, Living Mind architecture rung, Nursery, device, metrology, safety, or capability credit.

## Repair semantics

`ScientificSeedBank` no longer hard-codes the obsolete lease-v1-shaped key set. It derives `expected_claim` from `common._lease_claim(authorization)`, requires the receipt keys to be exactly those v2 keys plus the three local seal fields `path`, `sha256`, and `bytes`, and then requires the preimage itself to equal the expected consumed authority before accepting the byte/path/hash seals.

The focused hostile regression test accepts a valid v2 consumption receipt without consuming a row and patches `numpy.random.PCG64` to fail if scientific RNG is instantiated. It checks three structural rejection classes: the obsolete `decision_sha256` spelling substituted for `engineering_decision_sha256`, a missing `lease_nonce`, and an extra key. It separately mutates `engineering_decision_sha256`, `engineering_work_id`, `engineering_work_spec_sha256`, and `lease_nonce` and requires authority-mismatch rejection. The production byte and file-type checks remain in place.

This closes the exact failure seen in the retained run: the consumed lease is schema `two-slot-delay-covariance-v4-lease-consumption-v2` and contains the engineering identities and `lease_nonce` produced by `_lease_claim`; the prior model rejected that honest v2 shape as `lease receipt fields drifted` before manifest loading or RNG construction.

## Mandatory later-Decision source scope

The envelope loader's `_validate_engineering_authority_records` requires the source-successor Decision grant to include, at minimum, these four governed paths:

1. `experiments/lm_core/two_slot_delay_covariance_v4/README.md`
2. `experiments/lm_core/two_slot_delay_covariance_v4/common.py`
3. `experiments/lm_core/two_slot_delay_covariance_v4/execution_authorization.schema.json`
4. `experiments/lm_core/two_slot_delay_covariance_v4/tests/test_v4_runner.py`

To install this reviewed repair, the later Decision must additionally include `experiments/lm_core/two_slot_delay_covariance_v4/model.py`. Therefore the bounded source grant for this Work must preserve the receipt root plus exactly the WorkSpec's five source paths: `README.md`, `common.py`, `execution_authorization.schema.json`, `model.py`, and `tests/test_v4_runner.py`. Omitting any of the loader-required four fails envelope loading; omitting `model.py` fails to install the repair. `runner.py` is neither changed by this Candidate nor part of this successor grant.

## Candidate and custody closure

The WorkSpec and Candidate semantic identities recompute exactly to their content-addressed filenames. Candidate commit/tree are `99c92609479068315540eaaca981cd898fc01a0a` / `f0c9b81541f984cb574c45010df0aa476ce2629d`, a sole-parent child of clean canonical parent `0988347b28236c3d350b167a33d0c49d9d290b08` / tree `0541c9a6685beb202284710189a085e6bf22723a`.

The Candidate delta is exactly twelve regular mode-`100644` paths: the two source postimages above and ten additions under its receipt root. Publication and closure are linear: Candidate commit `99c92609`, Candidate-object publication `259cfe0344d652a113ac2a6955e3d3d38d98f522`, then producer handoff closure `01f8c25821d00c17cd9b9b5e26bae2ac224fa5bb` / tree `3a8c521d070e8198f674afc41df47e90d4c350bf`. The affected-closure object check passes with 38 objects, merge state `clean`, and only the expected pre-Review blocker `missing_review:software`; projection SHA-256 is `3875e4445887e60cbd3d4b736d2549f7d78b917aeeeae95b74ac4b5770782482`.

The ten preserved additions are one focused operational receipt plus nine scar files: consumed lease, empty chunk index, execution start, failed-run scar, failed runtime receipt, failed runtime state, failed stderr, empty failed stdout, and failed handoff event. Candidate inventory modes, byte counts, Git blobs, and SHA-256 seals match the committed files.

## Failed-run preservation and proof boundary

The original failed run is `20260822T133432Z-794272df-run-ep-v4-scientific-exa-bd8d248a`, Work `lmw2-86f0f1d9bbc51ed68b7799f1794272df`, closed at `60386a084b281efdaf18ebada4d886924a3234dd` / tree `238bd2ee01628b61cc016470044c27c56c60a609`. Its retained runtime receipt, state, stdout, and stderr are byte-identical to the external immutable runtime files:

- failed runtime receipt: 4,988 bytes / `602851778e69833c4f659a4440821ad31064da39480584bd5cf6a3cd8a397353`, embedded receipt identity `23e718e095350d0e516bc23e30db5a53c9d93b0487aa66242ba32782bf8bdb4e`;
- failed runtime state: 669 bytes / `91339e2a15da81b3395f24f0e81a040f808251b1897e424a7adb46189741771f`;
- failed stderr: 149 bytes / `34f855ecf96f953325fd91416e0ebeb808096f2e4f0faa520f53073c1baf8ba8`, exactly the credit-false lease-field-drift rejection;
- failed stdout and preserved chunk index: both empty / `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855`;
- consumed lease: 1,077 bytes / `9d87e3ec9fc9a985b540ffc1af98f5e374f0b86bc2d679252c0d6a44166d30f2`;
- execution start: 630 bytes / `2c9aa3fe94a8c5b65823db4905c2a415ad9c2614c3331ee4236bbf139f41c12e`.

The failed receipt records exit 2, outcome `failed`, `credit: false`, and Candidate status `not_attempted`. The preserved partial scaffold inventory is only `blobs/`, `chunk-index.jsonl`, `chunks/`, and `execution-start.json`. The scar's proof boundary is exact and all false for corpus, evidence commit, publisher invocation, RNG instantiation, RunReceipt, and scientific credit. No result or lease root is tracked in the Candidate tree.

## Sealed validation evidence

The focused receipt is 10,156 bytes / `3a3fad7e39ab5411a564b67fcdca67bc72d9ba4d40d174ef1a58d3a9cefe338d`. It binds `PRESERVE_FAILED_EP_V4_RUN_AND_REPAIR_LEASE_V2_VALIDATION`, argv SHA-256 `4ef5ad7e66329449635dab404f0a9af16d74cbe715079e41f7528e8f4012fc7b`, exact environment `42fe4e9f1d758c56dee4bfb7ebe608ba376bde88e6c1e697b4108aa290845deb`, exit zero, and PASS.

The retained producer receipt is 12,659 bytes / `e85aec365bb2b5efb132e2fe9f8231fdfba4c7032c3dd1daeac6a2b484131104`, with semantic receipt identity `0a9ee66f90214c6f69bd6c3e8d33d954b4fb0b9006b896dcbdfc08e8514c3588`. Its terminal state is 699 bytes / `ba909542f8191515edacfa3e19ffd77bc822d8a669f2e13627f03adb6e6840e4`. Outcome is `passed`, exit is zero, credit is false, lifecycle and cleanup errors are empty, activity stopped, handoff committed, and the exact Candidate was published.

Sealed stdout is 777 bytes / `c54e6b4ec03908e3e62beb4a2833fa8c1df12190e3ede04311eb62ab33ae4d78`; sealed stderr is 1,041 bytes / `d2cf70893b90e194991aa8d036db5cd4178689361f98241ace84e47c4bb86b6b`. The seals record the frozen checker at 36 hostile mutants, the focused no-RNG test at 1/1, and the synthetic suite at 19/19, with `scientific_execution_performed: false`, `rng_instantiated: false`, and `credit: false`.

This independent Review did not rerun the checker, focused test, synthetic suite, launcher, science, RNG, seed manifest, or publisher.

## Attack ledger

1. **A receipt bundle hides extra source changes:** resisted by the exact twelve-path Candidate delta, exact two-file source split, and unchanged remainder of the V4 source tree.
2. **Donor or postimage substitution:** resisted by equality to donor commit `ee2405ab` and exact SHA-256, byte, blob, and mode identities.
3. **Lease-v2 shape remains rejected:** resisted by deriving the accepted key set and full preimage from `_lease_claim`, while retaining path/byte/hash seals.
4. **Obsolete, missing, extra, or authority-mismatched fields pass:** resisted by the focused hostile cases for all four classes and the production exact-set/exact-preimage gates.
5. **The repair crosses the no-RNG boundary:** resisted by the PCG64 trap in the sealed focused test and the retained failed-run proof boundary.
6. **Failed execution evidence is laundered into a result:** resisted by exact failed receipt/state/streams, empty index, partial-scaffold inventory, absent terminal corpus and publisher, and all credit fields false.
7. **Sealed 36/1/19 evidence is misrepresented as a reviewer rerun:** resisted by treating it only as immutable producer evidence; no scientific or test command was executed in this Review.
8. **A later Decision grants an unloadable or incomplete source boundary:** resisted by the explicit loader-minimum four-file scope plus the changed `model.py` repair path.

Punches: none.

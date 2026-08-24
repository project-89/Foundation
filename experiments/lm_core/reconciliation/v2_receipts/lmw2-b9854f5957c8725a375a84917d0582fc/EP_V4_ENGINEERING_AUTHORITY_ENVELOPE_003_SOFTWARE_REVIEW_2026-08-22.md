# EP V4 engineering authority envelope `_003` — independent software Review

Verdict: **PASS**

- Work: `lmw2-b9854f5957c8725a375a84917d0582fc`
- WorkSpec: `ecbc51bc4c06f3d810ffa629a848340f4dee6d317bdc95bd789d121ebe705635`
- Candidate: `2f10b886207bf6225b2700ec8337ccc91a94ec3ffc04ce2789a13dfc1534d9ab`
- Producer: `codex-retention-builder-v1-4`, session `20260822T151237Z-codex-retention-builder-v1-4-87091742`
- Reviewer: `fresh-lm-core-software-referee`, session `20260822T152217Z-fresh-lm-core-software-referee-eecdb676`

## Ruling

The exact Candidate satisfies the bounded rung-0 static-envelope claim. It changes exactly two paths: one focused operational receipt and `experiments/lm_core/two_slot_delay_covariance_v4/engineering_authority_envelope.json`. The envelope postimage is 6,662 bytes, mode `100644`, Git blob `b2121b26cdf134d66fdb8b909a0b6442b1211f97`, and file SHA-256 `62a4adc5a3648f97c5210056262008894c7671d4ce97ac5fff84ed4cd3853f63`. Its identity is `EP_V4_ENGINEERING_AUTHORITY_003`; its canonical preimage recomputes the embedded self-digest `bd7d905c510787058c35ed5db7c77de3028aaa3edd47000d7c847a8da6f6e50f`.

The envelope carries the fresh one-way launch commitment `2881d7088b19b5c9a10d727be4c9f0dd1184c2dee25815c13050c2ae3f5db43d`. This Review inspected only that public commitment. It did not access, derive, record, or print any nonce reveal.

No P0 evidence-integrity or claim-invalidating defect was found. Under the assigned hard stopping rule, lesser P1/P2 refinements remain backlog and do not punch this Review. This verdict grants no Decision, envelope integration, nonce reveal, scientific WorkSpec, execution lease, seed use, retry, scientific execution, corpus, publisher invocation, result, evidence, EP conclusion, Living Mind architecture rung, Nursery, device, metrology, safety, or capability credit.

## Exact `_002` to `_003` delta

Comparison against the tracked `_002` parent envelope yields exactly six semantic changes:

1. `envelope_id` advances from `_002` to `_003`;
2. the embedded envelope self-digest advances to `bd7d905c...`;
3. the public launch nonce commitment changes to the fresh `2881d708...` commitment;
4. the unique source-successor authority changes from the previous custody tuple to completed lease-v2 repair Decision `b7ec47c51873e6919c6ff81b9361d913640a29c26f29be1b3c28529aab617110` for Work `lmw2-aeb5ffdf97a44b0a5a9d802ece92fe19` / WorkSpec `fbcb2ac483acb792c39a02203347db19e05a7104607610fe1ff509147266f58b`;
5. the `model.py` implementation binding advances to `2d40605bc551b1b9b21b68dfe1f80eb06aa5b58c5523630773239b1a1b6ae0a8`;
6. the `tests/test_v4_runner.py` binding advances to `0bb5a6e83bba41752772084f9de2edc1eb1ad78d2d5633e9ead352bcc28878e7`.

All other top-level fields are byte-semantic equals: schema, engineering-only flag, execution prohibition, scientific-seed prohibition, `credit: false`, one-shot policy, required claim, historical failed-envelope predecessor, exact runtime, environment, launch policy, and claim ceiling. Every non-implementation binding is unchanged: freeze, preregistration, seed-manifest path/digest/rows/namespace, unit IDs, runtime lock, tolerance, and maximum output bytes. The implementation map has the same path set; its seven remaining entries are unchanged. Every `_003` implementation digest matches the exact file at Candidate HEAD.

The other two required source authorities remain exactly runner Decision `a78f7deac0a989c1ade45da5b63dc61f810d0933633f31499fd4db7f78cbf592` and centered-EP formal Decision `0d5c924097595946d741a070aad26fce3bc297094178a4be7dfbda5a57ed94de` with their exact Work/WorkSpec identities.

## Lease-v2 source tuple and consumed `_002` scar

Decision `b7ec47c5...` recomputes to its content-addressed identity, is complete for the exact lease-v2 repair WorkSpec, and integrates commit/tree `99c92609479068315540eaaca981cd898fc01a0a` / `f0c9b81541f984cb574c45010df0aa476ce2629d`. Its sole grant preserves the failed scientific run, the lease-v2 source repair, the envelope-loader minimum source boundary, and exact `model.py` and test postimages while denying envelope, nonce, lease, retry, science, result, and capability credit.

That source authority binds the consumed `_002` failed-run scar. The current files recompute to these seals without inspecting or exposing any nonce value:

- consumed lease: 1,077 bytes / `9d87e3ec9fc9a985b540ffc1af98f5e374f0b86bc2d679252c0d6a44166d30f2`;
- execution start: 630 bytes / `2c9aa3fe94a8c5b65823db4905c2a415ad9c2614c3331ee4236bbf139f41c12e`;
- empty chunk index: zero bytes / `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855`;
- failed-run scar: 3,742 bytes / `9fce12c99d2e27e1583150fd4ed9b030dc235b15ff76cf14f991ac133d847a9d`;
- failed runtime receipt: 4,988 bytes / `602851778e69833c4f659a4440821ad31064da39480584bd5cf6a3cd8a397353`;
- failed runtime state: 669 bytes / `91339e2a15da81b3395f24f0e81a040f808251b1897e424a7adb46189741771f`;
- failed stderr: 149 bytes / `34f855ecf96f953325fd91416e0ebeb808096f2e4f0faa520f53073c1baf8ba8`;
- empty failed stdout: zero bytes / the empty SHA-256;
- failed handoff event: 911 bytes / `0c53888a1b8941f8bee48c59f4f6c191b6e1b1959ab1bc86112fbb0006ce4d9e`.

The sealed `_003` producer output additionally identifies the bound failed run as `20260822T133432Z-794272df-run-ep-v4-scientific-exa-bd8d248a`. The historical `failed_predecessor` field inside the envelope remains unchanged from `_002`; the consumed scientific scar is bound through the completed lease-v2 source Decision and exact producer preflight, rather than silently replacing that distinct historical field.

## Candidate and custody closure

WorkSpec and Candidate semantic digests recompute exactly to their filenames. Candidate commit/tree are `de832acafd016c49e90cac983c3a88d0f0031c98` / `633e95f918b02d74f5ef94bdb0d32d699e2812ff`, a sole-parent child of clean canonical parent `06954726a7bbb09d62ae956eec25bb6e9738359c` / tree `eee6c525a6aa2f1f9c9c39ba5ed0667960fb8961`.

The focused receipt is 7,315 bytes / `0d28201fe2225af24d6c008fca53606096b453ca4465f0870ab87a35060f8243`, mode `100644`, Git blob `a724f961495877769149767152a97b1a5f61f74b`. Candidate publication is `3ec68d43d4a9e5e20d3b60c7461be9af276fddfe`; clean producer closure is `34d6ab88bd66b5d69166f3f32785561edaa0b71c` / tree `9bfe4f2a0cfcaedea7b6ecba78cc91506d85aa69`.

Affected-closure validation passes with 42 objects, exact three-Decision dependencies, merge state `clean`, and only the expected pre-Review blocker `missing_review:software`. The next role is `software_reviewer`; projection SHA-256 is `95b55693a8efa25f3f7d4331c09f619bd732a08d260036d0ab9fb89e2f71da7f`.

## Sealed validation evidence

The focused receipt binds command `MINT_EP_V4_ENGINEERING_AUTHORITY_ENVELOPE_003_EXACT`, argv SHA-256 `eec1f02322c0d1959ae2d3b9b2c36a0d5ceb4f6773332b76c2c19675e3f2d6f7`, environment `42fe4e9f1d758c56dee4bfb7ebe608ba376bde88e6c1e697b4108aa290845deb`, exit zero, and PASS. Its stdout is 826 bytes / `0bd5820c4f683841b48f85a5a90ff14c81ff4c7e60aad243e540f007145bc159`; stderr is 787 bytes / `a482237291e0b7e8e06111874e2802b02e6827b26e30788674d893a5041e208f`.

The retained operational receipt is 9,820 bytes / `cc86d3bd1445aab09bcbc5cc8a7d459abe8ea9d074302074ee65508f4d9fe765`, with semantic receipt identity `82a9a56fb9cdfef30fdacc5c07b379ae126b4ea5fbf61182e1ee3f878219c057`. Terminal state is 694 bytes / `ab228273cd2f7560dab7c4051ef4345581e45dc3aabe9999885cb7d94f6e83fd`. Outcome and command outcome are `passed`; Git status, lifecycle errors, and cleanup errors are empty; activity stopped, handoff committed, exact Candidate published, and credit is false.

The sealed output records the frozen checker at 36 hostile mutants and the synthetic suite at 19/19, with `execution_performed: false`, `scientific_execution_performed: false`, and `credit: false`. This independent Review did not rerun the checker, tests, launcher, RNG, seed manifest, publisher, or science.

## Attack ledger

1. **Extra Candidate path or source mutation:** resisted by the exact two-path Candidate inventory and clean sole-parent lineage.
2. **Envelope file or self-identity substitution:** resisted by the exact file SHA-256, byte count, Git blob, mode, and canonical embedded self-digest.
3. **Nonce reveal leakage or commitment reuse:** resisted by auditing only the fresh public commitment; no reveal was accessed or emitted.
4. **Lease-v2 source authority substitution:** resisted by exact completed Decision/Work/WorkSpec identities, integration commit/tree, and dependency closure.
5. **Consumed `_002` failure erased or mislabeled:** resisted by exact nine-file scar seals, the source Decision, and the producer's bound failed-run identifier.
6. **Model or regression-test binding left stale:** resisted by the only two changed implementation-map entries matching the exact repaired HEAD files.
7. **Claim, preregistration, seeds, launcher, runtime, or unrelated bindings drift:** resisted by the exhaustive six-change semantic diff and equality of every remaining field.
8. **Sealed 36/19 evidence promoted to a reviewer rerun:** resisted by treating it only as immutable producer evidence; no validation or scientific command was executed in this Review.
9. **Static engineering envelope promoted to science:** resisted by the false execution, seed-use, result, and credit ceilings and the absence of any scientific output path in the Candidate.

Punches: none.

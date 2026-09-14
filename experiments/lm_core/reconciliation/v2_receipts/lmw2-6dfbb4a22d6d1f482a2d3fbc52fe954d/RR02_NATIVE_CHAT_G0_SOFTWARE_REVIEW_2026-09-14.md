# RR02 native-chat generation 0 — SOFTWARE/results review

**FATAL: operational API-shape defect; no completed model table or readiness verdict.** The saved failure is authentic. The prospective one machinery correction is applicable only after distinct adjudication; this Review neither repairs source nor authorizes a retry.

## Exact target and independence

Work `lmw2-6dfbb4a22d6d1f482a2d3fbc52fe954d`, generation 0; Spec `347fe4abed2f71467c66848c85d869defe68d6a0cbdb45ca6ae00a7b7e97d4e3`.
Candidate `4b8ffd8417420d7660d31857b0996bf5ecef8d91f0dce0512790c6ccc5f9b25d` at commit `ae1f608799df5437a5ebe25a319e85db466adf8a`, tree `2962237305ae9587019d4ad4c8572945770bae08`.
Clean registered main `1af01b5979337d4c7376fbf4ebb776cd3c4694d8`.
Closed producer tip/tree inspected with no active sessions: `4fbfec8fc4f6ae8886e94817c05113556ffcba40` / `95508cf085ad0defd060e1f57c5a07c4c92e38a1`.
Actual run `20260914T000934Z-52fe954d-check-rr02-native-chat-i-e866eca7`.

Reviewer fresh-lm-core-software-referee is distinct from source author and producer, under assigned built_rig_referee/software_reviewer custody. The same independent context reviewed the previous plain-prompt failure and prospective native PLAN/source; that preparation is not independent replication. It missed the installed return-type default; this report preserves that limitation rather than upgrading the prior static preparation.

Mandatory hostile instruction: “a review that finds nothing is a FAILED review.” No tests, tokenizer calls, model inference, learner, compiler, source edits or replay occurred during this review. Only source inspection and stdlib byte/hash authentication were performed.

## Actual evidence

WorkSpec/Candidate canonical digests, all 17 source pins, source identity at registered main, exact command/environment and both Candidate postimages authenticate. Source lock SHA256 `ac41fa948af3fbad1269fad9da6e1ff6c38641885dc930ae71964e02936419f6`. Candidate adds only operational receipt and failure result, not modified source.

Archive: Git-common `foundation-coordination-v1/research-runtime-v1/runs/WORK/RUN`.
- stdout.txt: 1,352 bytes, SHA256 `e272493838e6e1d20cfac6adb01b5870b50416b730a1b82c9d726956e5edad80`.
- stderr.txt: 6,393 bytes, SHA256 `b4face6bb1ddfae2437d8945f208dc564885e2163e8244384d0006d67d354667`.
- receipt.json: 4,838 bytes, SHA256 `212087f49c8327284e5a32687bab2858c3eb5a257449338e2ce2fd0c649ee4de`; internal identity `a0bbb9b44de6abe204a2b5655c0fb76f5aafbc5012d474c21b431948caa9a1f2`.
- instrument_result.json: 1,186 bytes, SHA256 `495f36d9f342a6d43bd6c3c6e1aa57a28dfa9f4e154eb7342f87990422c39953`.
- Focused receipt: 2,277 bytes, SHA256 `2bf4c3cbed7b324d9ab2a6d5fc01ed7daad9c34661af8a978e0f96597f7f15e2`.

All 17 synthetic fixtures passed in 0.026 seconds. Production runtime authentication and model loading proceeded, but the worker raised invalid native prompt token inventory at protocol.py:30, called from prepare before compose enters its score loop. Worker stdout contains zero bytes. No model rows, model scores, completed census, final frozen-state hash or native-chat accuracy exists. Planned 72 decisions/144 forwards must not be reported as executed.

The error propagates as child exit 1, SupervisionFailure with cleanup None, then operational_failure. Native exit 1 after 33.397491 seconds; no signal, lifecycle/cleanup error or truncation. Group 76843 was reaped, with two empty censuses separated by 0.138756917 seconds, no signals. Checker elapsed 11.188539 seconds, sampled RSS 1,130,889,216 bytes, below 6 GiB; logged free disk above 20 GiB, streams within 16 MiB, configured checker/outer 870/900 seconds. Successful fixtures/load/cleanup do not supply missing inference evidence.

## Source-bound defect and fixture gap

**P0 — incompatible return-shape assumption.** The frozen prepare calls apply_chat_template(tokenize=True, add_generation_prompt=True) without return_dict, then requires type(native_ids) is list. The installed, inventory-authenticated Transformers 5.5.0 tokenization_utils_base.py declares return_dict=True at line 2961. Its tokenize=True branch invokes the tokenizer with add_special_tokens=False and returns the BatchEncoding out at line 3114; only return_dict=False returns out["input_ids"] at line 3116. tokenize=False forces return_dict=False internally at lines 3034–3035. encode separately returns encoded_inputs["input_ids"] at line 2274. GPT2Tokenizer inherits TokenizersBackend, which inherits this implementation.

Thus the tokenized native call's default mapping is incompatible with the list-only guard. The actual trace is consistent with this deterministic source-level defect, although the failed runtime object/value was not printed; do not invent a captured runtime type or token count. The exception occurs before the score loop, not because a model answered incorrectly.

The installed API files were independently matched to the already locked runtime inventory, without importing them:
- tokenization_utils_base.py: 174,361 bytes, SHA256 `0aec7f150d12808c9f6af0811ef577463f5e8a0a0a01f950d3e90e002e1d6965`.
- tokenization_utils_tokenizers.py: 65,604 bytes, SHA256 `2a41b4e2ab5a3f467ce6ab9efa818cbd9442260c08b2d6e16eec33a4a56b3883`.
- models/gpt2/tokenization_gpt2.py: 5,370 bytes, SHA256 `a9dbc47fb0304b98cc9a0c4642b9292473f96652c89c1f1d78f420613535f1e5`.

**P1 — fake API concealed the defect.** FakeTokenizer.apply_chat_template has no return_dict parameter and always returns a list when tokenize=True. Its positive fixture therefore models a different default from the installed dependency. Seventeen passing structural fixtures did not certify that integration seam.

## Minimal prospective correction recommendation, not authority

The frozen Work explicitly permits at most one expressly adjudicated machinery correction. This is such a defect, not a completed negative table and not a license for tuning. A distinct CORRECTED Decision may narrowly permit:

1. Add explicit return_dict=False solely to the native tokenize=True call; preserve template equality, literal-render equality, list/type/length checks and token equality.
2. Make the fake API accept return_dict with the installed True default: default tokenized output is mapping-shaped, explicit False returns IDs, tokenize=False remains text. Require the fixture to detect omission and test the explicit list-return path, retaining existing negative render/token guards.
3. Update only necessary source pins and additive correction evidence, preserving this Candidate/Review/raw failure. Any one corrected run/recheck must remain within explicitly adjudicated existing budgets, unchanged model/template/user prompt/suffixes/score arithmetic/census/controls/thresholds, with no fallback or further automatic attempt.

The return-shape option selects the same already-produced input_ids; it does not alter rendering, tokenizer input, token IDs, model weights or likelihood arithmetic. This is a static justification for the bounded proposal, not evidence that corrected execution has succeeded.

## Claim limits

Retain the separate plain-prompt completed negative (all 72 FALSE, 16/32, zero complements) and its BLOCKED Decision; do not substitute this operational failure for another negative accuracy result. The full native wrapper, unequal suffix lengths and fixed unnormalized likelihood remain a specific post-failure configuration, not a causal isolation of previous failure or untouched semantic holdout. Frozen-state checks bracket a batch, fixtures do not prove logits, forward counts are source-accounted, and process bounds are cooperative/sampled. No learned associations, intrinsic checkpoint incapacity, substrate failure, model advantage, scientific/registry/rung credit, or full learning-study launch is established. All SH06 and RR01 contrary evidence and historical failures remain intact.


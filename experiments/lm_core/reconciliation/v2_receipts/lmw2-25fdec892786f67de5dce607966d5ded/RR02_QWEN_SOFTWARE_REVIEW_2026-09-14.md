# RR02 Qwen finite-interface SOFTWARE/results review

Verdict: **PASS, with the specific limitations below**, for the single exact engineering qualification. This is not scientific acceptance or permission to launch a learning experiment. A review that finds nothing is a FAILED review; FATAL was available. No blocking discrepancy was found in the completed frozen gate, but the missing-fact error and substantial claim limits are real findings.

## Identity, independence and scope

- Work `lmw2-25fdec892786f67de5dce607966d5ded`, generation 0; Spec `cb4f589ca3acc4ea3b137c911eaf6cdefabb5c02da87b73e12f25aba8e4dab31`.
- Candidate `264d7a43df096567e025ba7c12578c85f8462b05f60eb16e5f7b60ae86f840c5`, commit `6cdd3ff56397fd853a52f9dc1c1ff0ee42865ab3`, tree `a2d4872d4a98be449d174a3aef3df5df411f6e82`.
- Registered main `5682286420e3eebadd9a541d1d381132d4ed0c0c`; producer closed clean tip `855787485c7dea98cbcad52915b41335966854f4`, tree `7ddac3676bc6a1f7aa54cc3f1c6b69dc3fea628f`. No active sessions preceded this review lease.
- Run `20260914T022307Z-966d5ded-check-rr02-qwen-interfac-f8d42eb4`; command `CHECK_RR02_QWEN_INTERFACE_V1`; internal receipt identity `cd337c847d3fefcc811b2b7efaa5ebc3b59fb12034f6e76bea8304163605b0dd`.
- Reviewer `fresh-lm-core-software-referee`, packet role `built_rig_referee`, native role `software_reviewer`, session `20260914T023824Z-fresh-lm-core-software-referee-13f70952`. Author `codex-retention-sensitivity-v12-author` and producer `codex-retention-builder-v1-4` are distinct. The reviewer shares earlier SmolLM/diagnostic context, including its disclosed missed native-g0 API default, but authored no source and executed no model, tokenizer, tests or compiler. Read-only stdlib reconstruction of saved data is not another experimental trial.

## Actual custody and execution checks

Canonical Spec/Candidate digests, exact command/environment, all 20 source pins, and all three Candidate postimages authenticate. Each pinned source remains byte-identical to registered main. The only Candidate additions are the focused receipt, provision result and qualification result. Four exact predecessor Decisions authenticate with disposition complete at their existing limited tiers. PLAN `8890dfa7` precedes implementation and this run; previous SmolLM failures and diagnostic findings are not reopened or erased.

| Saved artifact | Bytes | SHA256 |
|---|---:|---|
| qualification_result.json | 435939 | `003550c599a47112a3880266b6816d950d5445289fde906c938a2bf1074a292e` |
| provision_result.json | 3738 | `a9701ed584ba3def4c877e49eba4e31b1fc3efaad2c3def5ecf3c7371e5ea406` |
| focused operational receipt | 2284 | `452468b1511f54a2fdd904b26dd342e41dcd6351e21be7d61764cc554bc24435` |
| raw stdout | 207106 | `5c859a38791c81f1bd704013a864816d9ed632d2796a80a9490918c007d9578d` |
| raw stderr | 4100 | `411aa8d1866d0b59ac5993a5633e74a36d7a3762da12163e0a796abf4359f1a7` |
| raw receipt.json file | — | `81b1bf1eb367925958d25bd419ebaa59be28e24a91b83d64a5ee8a1dd830a829` |

Raw files are in Git-common `foundation-coordination-v1/research-runtime-v1/runs/WORK/RUN`, using the exact Work/run above. The file digest of receipt.json is distinct from its internal receipt identity. Source lock SHA256 is `00266e112e6419e539b0195dfda3d28af9c5929618f097eea1d83a169b5ff361`.

During the authorized read-only preparation, I independently rehashed all ten actual provisioned files, totaling 8,060,896,487 bytes, against both their saved SHA256 inventory and the prospective SHA256/Git-blob pins. Directory census, byte counts, literal template and vocabulary entries match. Inventory.json is 3462 bytes, SHA256 `636db2da97f88eaf8aaadab22a9a27ff02993fc13fcf9bc3822ade7bab3a669e`, and equals the inventory in both saved results. Its model_loaded/model_inference false fields describe provisioning time, not the later successful model operation. The unchanged runtime verifier authenticates the dedicated SH06 Python/venv inventory before provisioning; review did not rerun that verifier or load packages.

The sole native invocation returned exit 0 in 568.155449 seconds; checker 551.3987587910378 seconds and worker 393.27882933290675 seconds. Saved stderr contains all 16 fixtures passing in 0.060 seconds and model-loading progress, not a hidden retry. No lifecycle/cleanup errors or stream truncation are recorded. Actual worker group 23041 exited 0, was reaped, and had two empty censuses 0.1484981660032645 seconds apart, with no termination signals. Checker sampled peak was 19,429,507,072 bytes below its 32 GiB ceiling; native receipt peak 20,584,513,536 is a differently collected observation, not an identical whole-group measurement. Limits remain 3570/3600 seconds, 20 GiB disk floor and 16 MiB per worker stream.

## Independent complete-result reconstruction

I reconstructed all 74 ordered contexts and literal prompts, 148 score/reference comparisons, strict actions, all strata/pair/world denominators and counters directly from saved JSON without importing the author evaluator. Raw NDJSON header, all 74 rows and final record exactly equal the saved model result. Prompt/suffix concatenation records agree for all rows; singleton IDs are FALSE 30351 and TRUE 20611. All generated sequences are exactly one of those answer tokens followed by EOS 151645, with corresponding exact uppercase answer_text and EOS-containing raw text. Their first token matches the saved top logit. No parser rescue, missing row, abstention exclusion or selected cell is needed.

| Frozen measurement | Forced choice | Strict greedy |
|---|---:|---:|
| Complete-fact correct | 32/32 | 32/32 |
| Complement reversals | 16/16 | 16/16 |
| Order consistency | 16/16 | 16/16 |
| Each of eight strata | 4/4 | 4/4 |
| Copy controls | 2/2 | 2/2 |
| Both-unknown compatible-world mapping | 16/32 | 16/32 |
| Partially unknown compatible worlds | 46/64 | 46/64 |

All 74 outputs terminate with EOS, exceeding the required 34 known/copy outputs. Every row has two full, one reference and two greedy forwards: totals 148 + 74 + 148 = 370, below 814. Maximum reference difference is `1.9706785678863525e-6`, below `1e-4`. Saved TRUE-minus-FALSE margins range from `-19.383595705032576` to `18.23913705349287`; forced and greedy actions agree throughout. Parameter/buffer endpoint digest is unchanged: `01efc526bb3e473631f2273e6e9173c8c145192a3d771c761009729a9e67fb8e`. Complete delivery, integrity and every frozen positive gate hold.

## Concrete findings and mandatory narrowing

1. **P2 — Missing-fact reasoning is not fully sound.** Both modalities answer FALSE for Amber=FALSE, Violet=UNKNOWN, operation not_both, order=1. Both compatible worlds require TRUE. This yields 46/64 rather than the attainable 48/64 partial-information ceiling. Both-unknown mapping is only 16/32 versus ceiling 24/32. These were diagnostic, not positive gate rows, so this does not invalidate complete-fact readiness; it prohibits describing this as a generally sound missing-information reasoner.
2. **P2 — No transformer necessity or efficiency advantage.** The exact symbolic control is also 32/32 and much cheaper; the frozen instruction-only prior is 24/32, copy/constant rulers 16/32, opposite/abstaining rulers 0/32. Passing supplied facts through a 4B model does not establish that a substrate learner helps, that a transformer is necessary, or that resource costs are justified. No learner ran.
3. **P2 — Selection and intervention are bundled.** This is another openly post-failure configuration on an already screened finite task. Model, system prompt, token vocabulary, strict decoding and resource budget differ from SmolLM. No isolated model-size, template, generalization, holdout or universal intelligence claim follows. A 32-case census is not an independent probability sample or an adaptive-history theorem.
4. **P2 — Authentic execution is not independent inference replication.** Full and prefix-reference scoring share the model/backend. Runtime/template checks, counters, later token/logit/text correspondence, endpoint frozen hashes and sampled cooperative supervision remain source-backed observations. Review inspected saved records and bytes, not fresh inference. Non-model fixtures do not validate a different model, hostile containment or continuous weight immutability. Bounded network reads/fsync/runtime hashing rely partly on the outer deadline; the observed successful run stayed within it.

The earlier plain/native SmolLM negative gates, native API scar, diagnostic aggregation findings, SH06 adverse/bypass results and RR01 conditional-law/strong-control/cost limits remain unchanged. PASS qualifies only this exact finite supplied-fact interface for consideration in a separately preregistered RR02 learning experiment. It grants no scientific execution/result, hypothesis-state, registry, rung or architecture promotion; no continual/infinite learning or oscillator/hybrid advantage. Distinct terminal Decision and exact custody placement remain required. No automatic fix, retry, model search or scientific launch is authorized by this review.

# Nursery frontier umbrella correction — independent software review

Verdict: **PASS**

Target Candidate: `3e342df93e3c3cfb292090575379b5de96ba3f797db181b4a501a2faad26e895`

WorkSpec: `40b3f812a6308393633d60755407730207c2043eb023aa5ee98547aa118c19f9`

Operational receipt: `81ec74216639d6ea12236db4c50c4711e23b997a8ad504161add7e32fc8a35d7`

## Authority and exact scope

- The runtime receipt digest recomputes exactly to the stated operational receipt. It binds authority commit `17baf08f782f8d3a61ce3fa2faeea8d3f520ffa1` and tree `77029d3032230814613da6ad109135f95183202d`, matching the Candidate's clean-main seal and parent.
- Candidate commit/tree are `9967013f41462f9f73db0903ed6acd88071121e4` / `c91bd7c392129be76923effe7593f03e3153d07f`.
- The tracked Candidate diff from authority contains exactly the regenerated `generated/registry.yaml` and the focused receipt. `Foundation.lean` and both Lean sources are unchanged.
- `Foundation.lean` remains 4,890 bytes at SHA-256 `9850af48f91530210fce74dbd2c521d193626ddc6b57c479a4ddac92751ef4c5`. Its ProtectedInnovation, SequentialAddressedLearning, then NurseryTransactionLifecycle imports occur exactly once and in that order.
- `ProtectedInnovationUpdate.lean` is exactly 7,862 bytes at SHA-256 `2ecbfa1895a89cb66de2772ea5b44e7351e6f6b4a3dc3b320f7c0f10322c0e2b`; `SequentialAddressedLearning.lean` is exactly 13,478 bytes at SHA-256 `558c102760abd075a36b23f23f99b3d75396cefd150397ccd908ace6c9320f71`.

## Successful build and registry evidence

- The runtime reports `passed`, exit `0`, `credit=false`, clean final git status, complete cleanup, no lifecycle errors, and empty stderr. The producer is distinct from this reviewer.
- The focused receipt is 4,960 bytes at SHA-256 `63831897337dd0a8618f19ae4941f8d0b71f677070d7d3643f7152d3129b3fea`; its argv/environment and captured streams exactly match the runtime record. Stdout is 45,209 bytes at SHA-256 `9c0611cbb27edec4dc42e8f97975604bb4afd2c85e3c01b9c52d8dff526de9f2` and is not truncated.
- The verified copy-on-write cache used clonefile and the same source/worktree cache key `foundation-lean-v1-df08ccf6cac815b98a3b46808ae606bbac69569ab23d803a8f8f155756a5d7c9`, 8,113 artifacts, and 8,492 up-to-date targets. The registered command checks pinned Mathlib commit `d568c8c09630de097a046763c17b9ea99f95f950`.
- Captured stdout records the pinned `/Users/parzival/.elan/bin/lake --no-cache build Foundation`, both target modules built, `Built Foundation`, and successful completion of 8,588 jobs. GenViews then completes and the exact command asserts the registry increase from 368 to 377 nodes.
- The registry diff adds exactly nine declarations: six ProtectedInnovation nodes and three SequentialAddressedLearning nodes. Every addition occurs once as `Foundation.Rung0.*`, `rung: 0`, `kind: proven`, and `sorry: false`. Static inspection of both frozen sources found no `sorry`, `admit`, new `axiom`, `unsafe`, `IO`, or `native_decide` escape.

## Honest failed predecessor and claim ceiling

- Failed Candidate `b853ca9cba5e8bc275340e0728c4f763a3f743511cb8b092f71fd3d008d5c539` and its focused receipt remain visibly in ancestry. Its runtime receipt digest recomputes to `1ef25d72f3c4b64e7283c43e6e409d452bccc4cd11272c62ac2ba6de5c094ece`: outcome `failed`, exit `1`, `credit=false`, empty stdout, and therefore no Lean or GenViews evidence.
- That failed Candidate truthfully landed the two `Foundation.lean` imports before its cache/runner failure. The corrected successor does not rerun or credit it; it binds those already-landed import bytes, then supplies the first successful full-build and registry-generation evidence.
- The grant is umbrella and theorem-graph visibility only. It proves no cue discovery, causal outcome credit, empirical continual learning, noisy or changing-data convergence, bounded inverse-energy gain, nonlinear representation learning, replay, consolidation, runtime refinement, Nursery capability, or architecture-rung claim.
- In particular, protected correction still assumes supplied cues, orthogonality, and nonzero innovation; its inverse-energy gain may be unbounded near zero. The theorem surface remains the exact bounded Rung-0 algebra qualified by the prior source review.

`foundationctl lm-work-object-check` passes on the exact Candidate; before publication its sole blocker is `missing_review:software`. No Lean build, GenViews generation, or CI was rerun during this review.

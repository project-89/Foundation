# SequentialAddressedLearning source custody — independent software review

Verdict: **PASS**

Target Candidate: `b4158246c869f412a6ddeac193fe33751fa671dd2b06b8486a4ca41f985dfa0d`

WorkSpec: `28cf0f5389f9456421363c076760265ed9ce8de8e082324bb360ffb3a1ebe626`

Operational receipt: `5e935514d9749c44cec1688318eb41e90a7c08db1d977d675b444d7902828a0c`

## Exact source custody

- `Foundation/Rung0_Substrate/SequentialAddressedLearning.lean` is exactly 13,478 bytes at SHA-256 `558c102760abd075a36b23f23f99b3d75396cefd150397ccd908ace6c9320f71`, matching the sealed payload, focused receipt, Candidate inventory, and source-stage claim.
- The promotion command requires the destination to be absent, decodes the two frozen payload arguments, verifies length and digest before writing, publishes atomically, then verifies the written bytes again.
- Candidate content changes contain only the new Lean source and focused receipt. `Foundation.lean`, the registry, hypotheses, experiments, and generated theorem views are unchanged.
- Packet-scope authority is bound by completed Decision `1474376b99a2cc01c8f7856f14cdac35798434e59065886d3995ac1159a2392d`.

## Exact theorem and hostile-control surface

- Orthogonal addressed delta updates commute exactly for supplied states, cues, targets, and gains. A concrete same-cue hostile control proves that nonorthogonal updates need not commute.
- For supplied unit orthogonal cues, the two-phase unit-gain update corrects A, preserves A through B, and corrects B.
- For a supplied finite schedule over an orthonormal cue family, unscheduled addresses retain their prior readout; every scheduled address ends at its supplied target; a schedule covering all addresses realizes the whole supplied target table. Repeated addresses merely reassert the same target.
- Protected correction chooses error divided by innovation energy. Under an orthonormal protected family and explicit nonzero-innovation hypothesis, it hits the new-cue target exactly while preserving every protected readout.
- The gain has no bound and can diverge as innovation approaches zero. No stability, robustness, noise, or finite-precision conclusion follows.
- Zero innovation remains hostile and explicit: proposing an already protected cue leaves state unchanged for every requested target rather than claiming plasticity.
- The three `NodeMeta` values are labeled scratch-only and are not registered by this Candidate.
- Static inspection found no `sorry`, `admit`, new `axiom`, `unsafe`, `IO`, `native_decide`, or comparable proof escape. `noncomputable` marks the expected real inner-product constructions.

## Receipt and hard claim ceiling

- The operational receipt passed at authority commit/tree `8e8f59caff2b40eb41cc714d0724e46e98ff6ca5` / `5830148d83d753d61c6c943d1c386fe32f20d9ef`, exit `0`, clean final status, complete cleanup, empty lifecycle errors, and empty stdout/stderr.
- Producer custody (`codex-retention-builder-v1-4`, session `20260820T002456Z-codex-retention-builder-v1-4-6584ad88`) is distinct from this reviewer.
- The source assumes cues, targets, schedules, orthogonality, and—in the protected correction—the nonzero innovation. It discovers none of them and assigns no causal outcome credit.
- This PASS grants byte-exact source custody only: no theorem qualification, `Foundation.lean` import, registry or integration visibility, empirical continual learning, changing/noisy-data convergence, replay, consolidation, nonlinear representation learning, capacity law, Nursery capability, or architecture-rung credit.

No Lean build or CI was rerun during review.

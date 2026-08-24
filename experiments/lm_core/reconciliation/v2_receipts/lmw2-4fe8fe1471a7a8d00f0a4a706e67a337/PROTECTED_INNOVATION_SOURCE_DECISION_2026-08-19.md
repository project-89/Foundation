# ProtectedInnovation source custody — Decision

Disposition: **COMPLETE**, at Rung 0 and only for the registered byte-exact source-stage claim.

I independently adjudicated WorkSpec `98aa3a35c303c5e5593e82b50fdf222db6f4dcde2108ce7a13bc232f481ee27f`, Candidate `46a72fbab8a72131b948118b52bb523251f7771e2e6c9629712011fa7c3d029a`, and sole software Review `db7e085cc0e9047b71c8a1f466ab83cbf1267ccfbf3d28582ba0f0f5e89ed531`. Their exact bytes form one valid causal chain. Author, producer, reviewer, and decision-maker custody satisfy the required separations. The reviewed Candidate lineage is integrated at commit `2732c6cbdfe1c16438d43d4a98faf5af6da73241`, tree `6ebc2bdf89494ab4dd44792409bbec709828d540`.

The promoted `Foundation/Rung0_Substrate/ProtectedInnovationUpdate.lean` is exactly 5,849 bytes at SHA-256 `458d056e11665835a22f61033b7e45743276719cbfb490d0bfa0d850b3eaef5c`, matching the WorkSpec payload and Candidate inventory. The Candidate diff contains only that new source and its focused receipt. I independently recomputed operational receipt self-hash `5a0bd114468de74d601a56731762f99f7ef562d6f967d45dc82068ca963c4cb7` and verified its exact command/environment, clean authority, exit 0, empty stdout/stderr, clean final status, and complete cleanup. I did not rerun Lean or CI.

Static inspection confirms the intended finite-projection, protected-readout, innovation-energy, one-way nontriviality, and zero-innovation control surface without `sorry`, `admit`, new `axiom`, `unsafe`, `IO`, or `native_decide`. The source theorem is only `newCue ∉ span(range cue) → protectedInnovation cue newCue ≠ 0`. It does not state or prove the converse or an `iff`; any future equivalence claim requires its own formal proof and qualification.

Credit is granted only for byte-exact source custody under the completed packet-scope dependency. This Decision grants no theorem qualification, `Foundation.lean` import, registry or integration status, empirical continual-learning or capacity law, runtime refinement, Nursery architecture, or capability credit.

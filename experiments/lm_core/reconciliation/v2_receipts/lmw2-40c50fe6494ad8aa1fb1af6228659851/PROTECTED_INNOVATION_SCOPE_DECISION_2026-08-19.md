# ProtectedInnovation packet scope — Decision

Disposition: **COMPLETE**, at Rung 0 and only for the registered packet-scope claim.

I independently adjudicated WorkSpec `11298fd9ee2f5884bf9eb3406376e7d6857abea9d71873a9095c7f460ec9ba92`, Candidate `f383bf1e172dcfb2bfaddeff3232b2853ee7973997cd47efb515a3292f9da897`, and software Review `ff6aa4e08e370f83fb3d4bc08862b2857a12926f148c7ad2cc16a90c1e040dff`. Their exact bytes form one valid causal chain. Author, producer, reviewer, and decision-maker custody satisfy the required separations. The reviewed Candidate lineage is integrated at commit `e743dc4680b1127a9248cd795719d3e079ca69ad`, tree `5ea4987938bf0de24bfa8b7ddc6c7f54523ae26e`.

I independently extracted the packet preimage from authority commit `e700c7ebaca16046482e73ea55ac4589e24f5a5e`: SHA-256 `e72a28fd0c6fdfcc085f321393d2c3a33b0db00a0b0475d4202e479afd378b31`, 6,918 bytes. The postimage is SHA-256 `f79bebe4413307ba874e733bc8119f01124ba68c04dcbc9208d23875c2f076ca`, 6,983 bytes. Every non-`write_scope` field is identical, and the scope sequence differs only by one tail append of `Foundation/Rung0_Substrate/ProtectedInnovationUpdate.lean`, which occurs exactly once.

The Candidate diff contains only that packet postimage and its focused receipt. I recomputed operational receipt self-hash `af620e9b40232729190b7f682b14d5379a184044d9f5576abcce95cfe2ebdd6c` and verified its exact command/environment, clean authority, exit 0, empty stdout/stderr, clean final status, and complete cleanup. I did not execute Lean, source generation, or CI.

Credit is granted only for LM-CORE-RIG write permission over that one frozen Lean source path. This Decision grants no source implementation, theorem, build, experiment, integration, publication, empirical continual-learning, Nursery capability, or architecture-rung credit. Permission to enter the workshop is not evidence that the machine has been built.

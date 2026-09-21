# Independent read-only target sanity check

2026-09-21. Reviewer: existing independent `b8_referee` / software-referee
context. Source: exact WAYFARING commit and paths in
[TARGET_ASSESSMENT.md](TARGET_ASSESSMENT.md). No files were edited by the reviewer;
no compiler, fixture, model, sampler or experiment ran. These notes preserve an
advisory source/design check, not a native Work Review/Decision or accuracy token.

The reviewer was explicitly FATAL-capable and instructed that a review finding
nothing is a failed review. Disposition: conditional suitability of the selected
unchanged primitive, not numerical accuracy qualification. The real-valued
dual-rail sign/scaling is consistent with the inspected neighbor-sum kernel.

Load-bearing findings, incorporated into the target assessment and future
contract requirements:

1. Zero noise still samples a Normal at every node/step, and `per_node_noise`
   overrides `noise_d`. Pin RNG and require the override to be absent.
2. `wrap_phases` performs two f32 remainders with an intervening addition, even
   for positive phases. Real Euler contraction is not an f32 error guarantee.
3. `from_edges` inserts both directions. Passing both directions doubles the
   intended coupling, and CSR edge order differs from input-list order. Map
   coefficients by endpoints and verify reciprocal equality.
4. Initialize outputs at a fixed zero phase, never at digitally computed
   `atan(z)`. The reader must decode only the evolved phase, reject nonfinite or
   out-of-branch output, and never fall back to the digital dot product.
5. Validate finite inputs/lengths and coupling decomposition. Pay for all
   clamped nodes, all directed incidences, graph construction, weight conversion,
   clamp/reset, RNG, trig, wrapping, decoding and restoration—not only outputs.
6. The full crate enables Candle by default and also contains unconditional
   tokenizers/HTTP dependencies. A minimal harness using unchanged complete
   graph/fields/Kuramoto modules is an extracted primitive qualification, not
   whole-engine validation. Offline dependency availability remains unchecked.
7. K is frozen during retrieval and updated digitally between observations.
   This excludes CLR, reconsolidation and oscillator-native plasticity. The
   parallel EP plateau exit and ungrounded Fiedler telemetry certify neither
   this adapter nor its finite read-error bound.

No experiment contract has yet passed review. The next review must attack the
complete frozen contract and its numerical ruler, rather than treating this
source-level suitability check as execution authorization.

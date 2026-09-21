# B15 target assessment: existing Rust Kuramoto kernel

2026-09-21. User authorization: try the existing engine if it is a suitable,
accurate target. Architecture unassigned; LMHYP-0043 instrument/design only.
This is a source assessment, not numerical qualification or a launch contract.

## Selection and source identity

Select the existing `KuramotoSolver::step` as the candidate phase-dynamics
kernel, not the full organism, parallel EP settle, CLR writer or transformer.
The kernel is a component of registered WAYFARING, not a separate repository:

- WAYFARING commit/main: `89263b8c8d83cf097f1b59e36e46e863d7ac7d0f`.
- Component: `06_intelligence/coherence_lattice/lattice_engine`.
- `src/kuramoto.rs`: blob `181507a0723591cfeb75ebeeca32b530a13e4799`,
  7156 bytes, SHA256 `81c02df67fdb8c02cb0d1f52f5c5fedd744c36b79250b6f65620fcf5dc07c4e6`.
- `src/fields.rs`: blob `5d6dd7686653231efc88da81fc99a6cfe74e9fd4`,
  68577 bytes, SHA256 `e6676d1c0e2efe64efdff25b47fd8c41521fec0b3567062007503fdc8a4a5637`.
- `src/graph.rs`: blob `2f2f3010a0837edf1df23d2ded9bb70e7f7ab739`,
  9087 bytes, SHA256 `1d1aa871868319da866f27c357b1c91256924bc2e904cf8bef2f0e9fa1f87b06`.
- Inspected but not selected: `src/parallel.rs`, blob
  `0c969e956f887aeb877868daeade7ebed44a5eeb`, SHA256
  `ed4c68aee41ce9f17a29f196539e06b3fce873efe55ec9abc85dd4ed68dab704`.

The engine subtree has no tracked modifications relative to that commit.
The parent checkout has unrelated modified/untracked files; they are preserved
and must not be copied as an allegedly clean engine snapshot. Future source
custody must export exact Git objects, with Foundation import receipts, before
any registered build. This assessment is not such an import receipt.

## Why it is a credible target

`kuramoto.rs:68-120` computes sparse neighbor drift
`omega_i + sum_j K_ij sin(theta_j-theta_i) + drive_i`, computes all drifts
before updating any phase, then performs f32 Euler-Maruyama steps and phase
wrapping. These are actual phase dynamics, not a Boolean chain or a servo
returning a supplied target. `graph.rs:48-86` builds reciprocal stored edges;
`fields.rs:200-202` supplies their assembled, clamped coupling.

Those observations justify testing the kernel. They do not certify accuracy,
convergence, energy descent in f32, or the competence of the larger engine.

## Defects a naive adapter would introduce

1. **Signed weights would be clipped.** B14 coordinates are signed, while
   `CouplingField::uniform` defaults to `[0,10]` and `k_total` clamps every read.
   Simply assigning B14 weights would silently change the learned mechanism.
2. **A settle exit is not an error certificate.** The parallel EP probe exits
   on tolerance, 200-step stagnation, or its iteration cap and returns an untyped
   pair. Its plateau comment is not proof of the required score accuracy. The
   associated `ep_grounded_lambda2` calls a full-graph Fiedler calculation, not
   a grounded free-Hessian minimum. Neither is an acceptance ruler here.
3. **The basic stepper does not clamp inputs.** With multiple internal substeps,
   cue and anchor phases move before later output updates. A wrapper must set
   `substeps=1` and restore every clamped phase before/after each call. Its
   Jacobi order then makes the free-node update use the intended clamped inputs.
4. **Noise-off still consumes RNG.** The stepper samples a normal even when
   noise scale is zero. RNG state, draws and cost must remain explicit; the
   wrapper must not silently edit the kernel to skip them.
5. **f32 conversion and wrap matter.** Antipodal input angles, weight conversion,
   sine evaluation, accumulation, Euler updates, wrapping and the final decoder
   all contribute error. A real-valued equilibrium formula does not discharge
   these implementation obligations.

## Proposed adapter, not yet qualified

Use a nonnegative dual-rail representation rather than widening the engine's
coupling carrier. For one B14 bank, use 32 clamped cue-rail nodes (two per
coordinate), one zero-phase anchor, and three free output nodes. This is a
36-node graph with 99 undirected / 198 directed edges if zero-weight rail
edges remain explicit. Two banks require two such graphs; all duplication,
indices, phases, coefficients, RNG and reconstruction costs must be paid.

Let `w_i = stored_integer_i / 2^24` and the cue be `s_i/4`, `s_i` in {-1,1}.
Clamp the positive rail at `s_i*pi/2` modulo 2pi, the negative rail at its
antipode, and connect them with reciprocal weights
`max(w_i,0)/512` and `max(-w_i,0)/512`. Connect each output to the anchor with
weight 1. Since `|w_i| <= 32`, learned edge weights are at most 1/16; the default
nonnegative carrier can represent them without intentional clipping.

In real arithmetic the free-output drift is
`(z/128)*cos(theta) - sin(theta)`, where `z = sum_i w_i*s_i/4` and `|z| <= 128`.
Starting at zero, its intended stable branch has `theta = atan(z/128)` within
[-pi/4,pi/4]. The proposed phase-only decoder is `128*tan(signed_theta)`.
This identity is a design derivation, not yet a compiled theorem or f32 result.
The runtime reader receives stored couplings and the cue only; it must not
compute z digitally to initialize, drive, stop, correct or replace its answer.
The digital dot product is evaluator-only and a separately labelled baseline.

Candidate numerical settings are dt=1/16, exactly 512 single-substep calls,
zero frequencies, zero noise, explicitly `per_node_noise=None`, no external
drive, cold-start outputs at zero, and a
prospective absolute score-error gate 1/64. They are analytically motivated
design choices made before any new execution, not achieved guarantees. Exact
fixture census, error ruler, costs and resource stop rules must be frozen and
independently reviewed before registration; failure cannot trigger silent tuning.

Independent source review adds the following hard adapter conditions:
`from_edges` already creates reverse incidences, so submit each undirected edge
once and assign K by actual CSR source/destination rather than input-list index.
Use `k_slow=0`, encoded `k_fast`, empty `k_succ`; validate every finite value and
array length before entering the kernel. Freeze exact f32 phase constants, CSR
accumulation order, RNG/toolchain and decoder precision. Check the principal
signed output branch away from tan's poles; nonfinite or out-of-branch values
are failures, never inferred answers. Account for all 36 nodes and 198 directed
edges, including temporary clamped-node updates, wrapping and random draws.
See [read-only review notes](TARGET_REVIEW_NOTES.md).

## Honest stage boundary

B15 first qualifies **phase-mediated readout of digitally learned couplings**.
B14's update remains digital and its own-score computation remains unchanged.
K changes only on declared observation events and is frozen during each query:
this is an explicit static-K measurement approximation, not full fluctuating-K
or CLR dynamics. K fluctuation, simultaneous plasticity and noise would change
the proposed drift/error analysis and remain outside this stage.

Passing would justify a later phase-feedback update experiment. It would not
prove oscillator-native plasticity, EP learning, full-engine conformance,
physical-device realization, transformer integration or a continually learning
mind. Strong KV may still beat the whole construction. No claim is borrowed
from the conditional `EngineRuntimeBridge.lean` carrier/EP contracts.

**Assessment:** suitable candidate kernel; accuracy and adapter feasibility
remain to be qualified. Existing engine target chosen conditionally for this
bounded stage; no source repair, build or experiment has been run here.

# Living Mind recovery handoff — 2026-07-18

This handoff fixes the original program-lead recovery boundary at integrated commit `f63c35ffff78b06ca3c842df5c14417aba7692c9` and records its successor census at clean program authority `384bbfb4ee40e4f51988e4129d66fd8f50d81fb5`. The machine-readable authority is `program/recovery/LIVING_MIND_RECOVERY_2026-07-18.json`. Raw claims, packets, events, receipts, architecture records, Lean declarations, certificates, experiments, and adjudications remain authoritative for their own evidence classes.

## Successor safe boundary

The successor census cutoff is `2026-07-18T07:10:00Z`. Runtime, WIRE, OPS, and topology tasks are active and must be re-queried before any later action.

The active program-lead worktree is `/Users/parzival/.codex/worktrees/f5a8/foundation` on `codex/living-mind-program-lead`; it is clean at `384bbfb` before this recovery-record edit. Strict validation passes with 26 claims, 9 packets, 187 events, 18 organs, and 187 Lean nodes. The two post-`f63c35f` events are exactly the recovery-census handoff at `ec8e547` and the semantic frozen-to-building transition at `384bbfb`; the latter contains no semantic implementation bytes.

The old semantic builder lease is now a true orphan. Its owner task cannot resume because the archived rollout file is missing, and `/Users/parzival/.codex/worktrees/c7f9/foundation` no longer exists or appears in the Git worktree inventory. The lease remains active until `2026-07-18T12:19:00Z`; it must not be stolen, overlapped, recreated, or edited by hand. Lawful expiry or a reviewed lifecycle recovery is required.

A static-only audit found that the executable rig, schema, config, and adjudicator remain byte-identical v1.4. They lack the R3 typed control-event loader, current-tail lifecycle selection, introduction proofs, deterministic launch claim, authority carriers, direct-ref/mirror verification, stdout-only preflight, M133–M161, and positive routes. Worse, lifecycle verification still constructs scientific state before authorization. Nothing in that rig or adjudicator may be executed, imported, compiled, smoked, preflighted, or sampled.

Two successor sessions encountered host cybersecurity safeguards. No exact trigger is proven. This recurrence strengthens the quarantine: before any semantic implementation, a fresh author/referee amendment must replace the security-shaped Git/ref/crash smoke contract with a host-approved test surface. Host rejection means stop, amend, and rereview—never probe, bypass, or weaken controls.

### Post-cutoff WIRE escalation

After the 07:10 census, the fresh WIRE science and control challenges returned PASS, but the referee correctly refused to freeze. `foundationctl` exposed a historical-time bug: a later review by the same assigned referee can retroactively invalidate an earlier lawful `referee_blocked` transition because validation asks for the globally latest review instead of the latest review available as of that transition. The attempted report also says two-sided `2/256` where the preregistration correctly freezes one-sided `1/256`.

The packet remains PROPOSED at candidate `512818e`; no transition occurred. The inaccurate report is 17,136 bytes with SHA-256 `a7c8f7e9de3fe90cb361de7f8c26fae76dbedab39a2d63fb32c70f2b72c7b2d1`; uncommitted event `20260718T071422Z-LM-WIRE-CONTENT-ADDRESS-referee-8ecd45c34e67` is 1,584 bytes with SHA-256 `dfc798d7ae3758e6cfcfff73bf9d00e4682fb4692c483e1597cc1c3c43eccd45`. Both are quarantined byte-for-byte in place. They must not be silently corrected, deleted, renamed, committed, or used for authority.

Recovery path A is authorized sequentially. The already-running `78fea787` OPS CI must first terminate and preserve its two observed test failures and final receipt. Only then may the scoped OPS lane create a descendant that validates historical transitions against reviews available at their event time while preserving current-latest behavior for new transitions. Focused adversarial tests, exact clean CI, and fresh OPS review are mandatory. WIRE remains untouched until that reviewed OPS ancestry can be merged; the failed attempt will then be explicitly quarantined and a genuinely fresh exact-descendant referee commissioned.

### Post-cutoff OPS and runtime falsifiers

The exact `78fea787f92df6be1cb700cd6c1fcf42a4d11c91` OPS boundary is now sealed red, not pending. Its tree is `e2bf8e1d6798a568fa6270bba4c2f46770cbba69`; the worktree was clean before and after. Lake passed 8,543 jobs, GenViews passed with 189 nodes/no sorry/no rung leaks, strict passed at 29 claims/11 packets/190 events/18 organs/189 Lean nodes, and generated views were current. The 48-test suite then ended after 5,771.703 seconds with five failures and one error. The 10,351-byte log `/tmp/foundation-78fea787-ci.log` has SHA-256 `366f692cdb4f5879e1c766d5354cc71dd2251ce7d22a52fc0cba27a0fbf98845`. The effective exit is nonzero; `set -e` prevented the wrapper's intended trailer from printing.

The failures split into one fixture error and one historical-state cluster: an exact-path test tried to create a directory where the leased handoff file already existed; historical artifact tests read present statuses instead of the committed pre-transition packet; one negative test no longer selected a candidate-status receipt; one stale-review test attempted an already-illegal transition; and the XFER fixture cascaded from the invalid historical registry. After the first worker closed, an attributable partial descendant appeared in exactly `foundationctl`, `tests/test_foundationctl.py`, and `tests/test_foundationctl_integration.py`. It has 167 insertions/117 deletions, passes `git diff --check`, and its binary diff SHA-256 is `19e4c90ce549ba521cdbe5f3c8a1bf961353c4c605a86310786e43d47b123863`. Recovery decision A is explicit: adopt and review those bytes under the existing lease, add only necessary corrections, and run focused regressions plus strict validation before commit. No generated views, policy/WIP limit, packet, WIRE, physics, science, or full-CI action is authorized yet.

The runtime/local-learning lane also produced a valuable FATAL. The Foundation author handoff is clean at corrected HEAD `a151d97afa3d21cfb2c48ef47edbe266ead7f9e8`, tree `96ab209ada59c2666c61afc37c737394617ec9cd`; its packet remains proposed and its lease is closed. A separate runtime owner applied patch SHA-256 `0d3d43794c4311ba5e84393ba185a495f46b5349383ddd070d9054272eb292a1` at exact base `8fead7f0ab1a9170225e3b14f7ad38b9bba31f72`/tree `dbb0c371259e40b00e7e48ab98c400bc6f7f0294` in `wt-runtime-pair-adapter-integration`. Only `fields.rs` and `parallel.rs` changed; their derived SHA-256 values are `15a576015c1a81e599c4c6c05e5b7e85617d44477251cd0bbc173c2fa72c5e1e` and `a2298732c3a304a015128c660f12403de265587ffe0d9678a71f834eacb90edc`; `graph.rs` remains `1d1aa871868319da866f27c357b1c91256924bc2e904cf8bef2f0e9fa1f87b06`.

Focused tests, an owner 432-test library run, the pair-adapter opt0/opt3 certificate with 10/10 mutants killed, and the current-writer rejection certificate passed. Formatting remains globally red at 2,796 base sections and 2,807 candidate sections; nothing was formatted. A fresh adjudicator nevertheless returned FATAL for candidate commit or receipt:

- With binary32 `slow=1e30`, `fast=-1e30`, `delta=0`, and rails `[0.5,1.0]`, projection chooses `0.5` but residual reconstruction rounds back to `-1e30`; the stored raw post-total is `0.0` outside the rails while the method reports `AppliedUnchanged`.
- An early-returning `ep_window` clears the aggregate flag but leaves prior `ep_fired_edge` bits stale, contradicting the per-edge clearing contract.
- `ep_updates` and rejection-counter exhaustion can panic in debug or wrap in release after or around mutation, so cumulative disposition-driven telemetry is not total.

The fresh replay also observed one inherited/nondeterministic `test_alpha_inter_bypassed_in_noise_phase` failure at 431/432 before its isolated retry and a second full run passed. Reverse-endpoint construction, active-prefix completeness, later competing-writer exclusion, binary32-to-Lean refinement, deterministic suite behavior, and toolchain pinning remain open. The exact two-file runtime object stays uncommitted and quarantined. Any repair is a newly pinned descendant requiring new Foundation author/referee hashes, expanded controls, full runtime replay, and fresh adjudication. No runtime integration, receipt, rung closure, settle experiment, or learning claim is authorized.

## What is actually established

The strict successor graph now passes with 26 claims, 9 packets, 188 events, 18 organs, and 187 Lean nodes. The supplied semantic v1.5 R3 receipts, hashes, ancestry, and contiguous `M001`–`M161` fixture IDs match. The apparent 184/188 discrepancy is exact: `8078b65` passed with 184 events; `f63c35f` added the integration handoff; `a52c0a8` added only recovery-census files; `ec8e547` added the recovery handoff; `384bbfb` added the builder transition; `5f96417` added only the successor census; and `853d3b8` added this recovery handoff event.

The architecture does **not** yet contain a demonstrated Living Mind. All 54 rungs are open, all 54 remain `synthesis_only`, and none has a closure artifact. BODY and LEARNING have proven claim cores; BINDING and RETENTION have empirical claim evidence; those facts do not close architecture rungs.

The semantic packet is R3 `building`, not v1.4 `ready_to_fire`, but that lifecycle label grants no execution credit. Its implementation is still v1.4 and its builder lease is orphaned. The next legal action is command-surface amendment and fresh review after lawful lease resolution—not smoke. Calibration, scientific seeds, verdict, promotion, production authority initialization, and hostile-route execution remain forbidden.

## Portfolio gates

| Lane | Exact state | Gate / next legal action |
|---|---|---|
| Program lead | `853d3b8`, clean before this addendum; divergence from `f63c35f` is `0/5` | Seal this reviewed negative-evidence addendum; quarantine semantic execution and the orphan lease. |
| Runtime/Lean | Foundation handoff `a151d97`, clean, tree `96ab209`; separate runtime application remains uncommitted at base `8fead7f` | `FND-LEAN-MIND-BRIDGES proposed`. Fresh runtime adjudication is FATAL on binary32 rail reconstruction, stale per-edge masks, and counter exhaustion. Preserve the failed object; any repair needs a new pinned Foundation author/referee descendant. |
| WIRE/dynamic-K | `512818e`, clean at census and now exactly two quarantined untracked attempt paths; divergence `168/29` | `LM-WIRE-CONTENT-ADDRESS proposed`. Science/control challenges PASS, but freeze is blocked by the historical-time validator defect and inaccurate uncommitted report. Follow post-cutoff recovery path A; no transition, builder, seed, or silent repair. |
| Fluid | `4e9a9fa`; original worktree absent; divergence `19/54` | Weighted-gradient theorem evidence is narrow and real, but the packet remains proposed and lacks fresh adjudication. No merge or promotion. |
| Fluid bilinear | `3579bbf`, clean; divergence `19/55` | Proposed/frontier and blocked by honest WIP limits (`formal 3>2`, `active 6>5`). Do not weaken policy or build. |
| OPS repair | `78fea787` base; three attributable leased paths dirty in an adopted partial descendant; divergence `19/57` | Exact CI is red: 48 tests, five failures, one error; log SHA-256 `366f692c…8845`. Review/adopt diff `19e4c90c…3863`, run focused regressions and strict first, then commit exact candidate if green. No full CI, WIRE action, science, or promotion yet. |
| Nucleogenesis/topology | `63a2cf2`, clean; divergence `19/98` | Packet is proposed, v2.2 design PASS, and `execution_authorized=false`; a fresh exact-proposal freeze referee is active. Only a lawful freeze may precede an execution-forbidden content-addressed candidate with compile/static/unit checks and fixture/M01–M12 byte materialization; no estimator, mutation verdict, simulation, Lake/full CI, or science. |
| Parent-mine NS/CLR | shared dirty `main@8fead7f` | Preserve all unrelated changes. The preregistered existing-data analysis—not a new PDE run—is negative: 12/80 states are dangerous, all 11 held-out dangerous states fail, and the worst coefficient is about 91 times the one-example development fit. No Foundation authority follows. |
| N2 | paused | No continuation, sweep, or promotion until the declared completeness and positive-enclosure prerequisites close under a fresh packet. |

No recent runtime, WIRE, fluid, or physics lane head is an ancestor of the integrated baseline. Post-anchor events must therefore arrive through ancestry-preserving merges, never cherry-picks. Generated views must be regenerated after conflict resolution, never hand-merged.

The parent custody report and separated NS/CLR dependency ledger are frozen by SHA-256 in the JSON record. They preserve the load-bearing failures: false projected-trace identity, incompatible `C_0` objects, reversed Reynolds interpretation, spectral-maximizer calculus error, reversed Gronwall direction, incorrect harmonic-map dissipation, false 3D embedding, topological overreach, missing root refinement, pure-gauge frame links, false gauge/geometry claims, incomplete lattice Biot–Savart, and industrial stability confounded by projection/filter/SGS/hyperviscosity/clipping. None may be reused as a premise without a new correction and review.

## The rung map

The priority spine is:

`WORLD → BODY → LEARNING → EAR → BINDING → RETENTION → SEPARATION → MOUTH → WIRE → N2 → TEMPORAL → ARCHIVE → HOMEOSTAT → THOUGHT → AGENCY → LANGUAGE → PI`

This is a priority order, not the dependency DAG. WORLD and BODY are independent roots; RETENTION may progress from BODY; MOUTH depends on BODY and LEARNING; ANALOG is a side branch. The JSON record gives every organ's exact dependencies, evidence class, rungs, current gate, owner, and next legal action.

The practical sequence remains:

1. Local-learning oracle: production runtime parity for BODY-2 and LEARNING-2.
2. Tiny semantic transduction: first redesign and freshly review the security-shaped R3 command surface; only then may host-approved zero-science machinery and built-rig review precede EAR-2, SEPARATION-2, and MOUTH-3 science.
3. Non-IID retention and working context: active write/read with delay, reset, generic-medium, and BPTT controls.
4. Self-generated thought/action: only after upstream WIRE, N2, TEMPORAL, ARCHIVE, and HOMEOSTAT gates, with LANGUAGE removed during causal intervention.

## Dynamic-K and WIRE: useful scrap, not a crown

The formal content-address carrier proves narrow affinity, normalization, detailed-balance, and fixed-coupling boundary facts. It does not prove routing trajectories, semantic delivery, latching, N2, or rung closure.

The development results are mixed and must stay labelled:

- Permanent adaptive-K single-ring rescue missed its four-basin bar, reaching at most three.
- Full-state registered oracle delivery over 478 free sites reached 1.000 and latched.
- The 54-site decodable cue and self-referential attention arms each scored 0.125.
- The parent router has exact-key/clamp scope and N/budget discrepancies.

These findings can inform a fresh clamped-wire microcosm and later retained-latch/separatrix packet. They cannot close WIRE-2, WIRE-3, or restart N2.

## Security recovery law

No exact host-safeguard trigger is proven. The frozen semantic contract and recent OPS fixtures both contain security-shaped operations that could plausibly be classified as Git persistence/tampering, hook neutralization, crash/process interference, or authorization bypass. Two successor sessions reached host safeguards, which is a recurrence, but the causal command remains unknown.

The recovery task did not reproduce any direct-ref, hook, alternate/replacement-object, authority-deletion, crash, or process-kill probe. It will not weaken or evade host security. The hostile semantic smoke is now quarantined outright: a new independently reviewed amendment must replace it with a host-approved surface before implementation. If host security rejects any route, the legal response is stop, amend, and rereview—not bypass.

## Immediate parallel plan

- Program lead: independently review, strictly validate, and seal this successor census without integrating a candidate lane.
- Semantic: wait for lawful orphan-lease resolution; then amendment plus fresh referee only. No implementation or execution.
- Runtime lane: preserve the freshly FATAL two-file application; author a newly pinned Foundation repair covering binary32 rail reconstruction, per-edge early-return clearing, and counter exhaustion, then obtain fresh review before any second runtime application.
- WIRE: preserve the two hashed uncommitted attempt artifacts byte-for-byte; remain PROPOSED until reviewed OPS ancestry, explicit quarantine, and a genuinely fresh corrected referee.
- OPS repair: preserve the exact red CI and adopt the attributable three-file partial descendant under the existing lease; focused regressions and strict validation precede any commit, and one later exact clean CI plus fresh software review precede integration.
- Fluid: preserve the proposed packet and WIP limits; obtain separate adjudication before any integration.
- Topology: build only the authorized execution-forbidden candidate and stop for fresh built-rig review.
- N2: remain stopped.

The center of gravity is evidence, not prose: theorem, certificate, empirical finding, hypothesis, and speculation stay in separate bins. Negative results remain in the ledger. Language stays a removable interface, never a substitute for the substrate.

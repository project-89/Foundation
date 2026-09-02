# Phase49 V2 fixed-budget cylinder compatibility — Decision

Disposition: **complete**

This Decision completes only the generation-zero, credit-false Rung-0 formal source qualification for Work `lmw2-609c8bd5b3a43c02ddb77d80317550f8`. It consumes the existing successful V2 attempt; it does not launch another attempt, qualify V1 retroactively, complete Phase50 or Phase51, or authorize a separate FND main-branch rollup.

## Frozen authority and independent custody

- WorkSpec: `e96652f9f88c6d8832d2cb14101d60b56975dd2d749726f48f4130f3e7b386ce`.
- Candidate: `9439253d57ebae8c66995ab85379b11f43ec1846b3718c586dc31450b0488672`.
- Sole applicable software Review: `4c2b1d23da860eab486d64afff78dda04ce09667f180e4e873409d53733432af`, verdict `PASS`, `punches=[]`.
- Review report: `PHASE49_LOCAL_FIXED_BUDGET_CYLINDER_COMPATIBILITY_V2_SOFTWARE_REVIEW_2026-09-02.md` in this receipt directory, SHA-256 `a61cdac1238ceed0adca395a0407fd25987e21b32eeb273b546a9fe4c2e7f7c9`, 8,157 bytes.
- Frozen integration commit: `09b787c8cf7e9e5f060b079cbcd4132fdc990f29`; tree: `24177322f49eafb9aa692163335f50a7edc89402`.
- Decision maker: `fresh-lm-core-evidence-adjudicator`, packet role `adjudicator`, object role `decision_maker`, session `20260902T204127Z-fresh-lm-core-evidence-adjudicator-8caf8606`.

The adjudicator is distinct from the author `codex-retention-sensitivity-v12-author` / session `20260902T193053Z-codex-retention-sensitivity-v12-author-0331d476`, producer `codex-retention-builder-v1-4` / session `20260902T194309Z-codex-retention-builder-v1-4-d1980b87`, and software reviewer `fresh-lm-core-software-referee` / session `20260902T201641Z-fresh-lm-core-software-referee-6262e2c3`. The WorkSpec permits this role and requires the producer/adjudicator and software-reviewer/adjudicator separations. The fresh session leases only this report, this Work's Decision namespace, and `program/events`.

At the frozen integration, the strict program check passes. The exact Review-pinned causal closure passes, has no blockers, and is at `decision_pending` with next role `decision_maker` and action `publish_decision`. The context contains the exact Candidate, no Decision, and no RunReceipt. The WorkSpec is engineering-gated, requires only software Review, and requires neither an immutable RunReceipt nor a separate executor. The Decision consumes exactly the lexically sorted causal inputs Review `4c2b1d23...`, Candidate `9439253d...`, and WorkSpec `e96652f9...`; its sole Review list contains the full digest above. Correction and supersession edges are empty.

## Existing one-attempt evidence

Clean-main seal `78ab350af5e19547a2f0f5c6e90848ee5d9adc5d` / tree `aad9b36c8702b2bc888f1df9dc157a51469389ea` precedes the linear producer chain: receipt-only content commit `5a9c409d97d37405daf73d435d3050d630f6bdcf` / tree `55ea0a60bf78f7e9f6642523eb82f8636f825ce1`, Candidate publication `db3e7fa02b4ccb1a177febe1983143e3f124b2ae`, and handoff-only close `4226b9f325139f3c64fc355093bb6ce4515137ff`. Review report, Review publication, reviewer closure `e53fbdc436a085c8be421eee14c3dc810b205c68`, and settled projections are in the frozen integration ancestry. Exact Candidate payload and Review bytes survive unchanged there.

The only V2 run is `20260902T194206Z-317550f8-qualify-local-fixed-budg-a80130f5`, complete and passed with exit zero, no signal or lifecycle error, untruncated streams, and clean producer custody. Its operational receipt has logical SHA-256 `59aa1c4d2e5b2f5aa56fd5c034454eda55ad07851db26b9061d22707022591a6` and raw SHA-256 `765c87314f4c560a755d262da20382bd43b81b6da614fc389e82ce54d403b01d`. The sole Candidate payload is the 77,318-byte focused receipt at SHA-256 `7d53dbabfe90344e2033ef9c2a41e398a934f069aa437d5c6f0d9c2924f5fe97`, Git blob `bcb0b14ee568daf72271f29a78a17579c0d7cba0`. It binds command SHA-256 `9202fe1d972f3ef34988200082c8679820e0af8763e99902dd27dee19fa6a99a` and environment SHA-256 `4fddab1b3c58e4d3cd8850d835f7d5266822e268d10c67266006dc0983316c46`. Preserved stdout is 13,035 bytes at `5776770b55bb76d62be7510a40e3ea7ee9b92f63128aadea4e111bfa71a36bfe`; stderr is empty at `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855`. These operational receipts are evidence, not Living Mind v2 RunReceipt authority objects.

The already-present source is `Foundation/Rung0_Substrate/SizeParametricStarChainJointAdaptiveProcessLocalFixedBudgetCylinderCompatibility.lean`, mode `100644`, Git blob `4a25f8912463510f612e400141dfc0b0cb77dd7b`, SHA-256 `1f1f96e2680c94e79e708e6efd7d06e86976fc7af44ba4268a1d8a7e84364e42`, 61,845 bytes and 1,326 newline-terminated lines. V2 did not write or transplant it; the manifest's required source authorization was deliberately unused. Its 81 public declarations comprise 2 abbreviations, 19 ordinary definitions, 2 noncomputable definitions, and 58 theorems, with no private or local declarations.

The repaired probe is SHA-256 `c9fd79c4c2d2778b815bbb94dbabf6f877899ea163fe5e755d92abb0eb73cb7a`, 2,645 bytes, 2,629 Unicode characters, and 74 lines. It retains the exact first 2,582 V1 bytes and adds only the 63-byte root-main wrapper at SHA-256 `fd35e4207c85ff4ce875e539a02af5b903cfff4368f66d7315ee68052e4d136d`. The successful dynamic audit emits exactly 114 stdout bytes at SHA-256 `593f5ee1df9c327cb872561f332cd665bd22b23861c906a832313a5136027507` and empty stderr: 153 target-owned constants, 128 theorem constants, zero forbidden axioms, and precisely the axiom union `Classical.choice`, `Quot.sound`, `propext`. This adjudication accepts that frozen execution, not a second execution.

## Accepted finite-volume theorem surface

The accepted compatibility is pairwise equality of the terminal-gated raw physical **phase** generator on strict-core cylinder observables for one fixed raw-record budget. The strict core has carrier `Fin (2 * radius + 1)`; the supporting one-site halo is `PhaseState radius`, with site carrier `Fin (2 * radius + 2)`. The observable depends only on the strict core, while the premise compares the entire radius-halo phase restrictions.

All seven load-bearing premises remain explicit:

1. `budget ≤ radius`.
2. `radius < innerVolume`.
3. `innerVolume ≤ outerVolume`.
4. Equal inner and outer history counts.
5. Inner `LocalVolumeActualFieldAdapted` for this same budget.
6. Outer `LocalVolumeActualFieldAdapted` for this same budget.
7. Equality of the full radius-halo phase restrictions.

The source transports the actual fields through the halo, proves bonds from strict-core sites beyond that halo vanish, splits and cancels the complete outer incident-energy tails, and reindexes the remaining sum. This yields addressed raw-rate equality at embedded strict-core addresses. Reindexing the raw phase generator then removes halo and farther moves because the core cylinder observable is unchanged. Equal history counts synchronize the terminal gates; the active branch uses that core reindexing and addressed-rate transport. No normalized row, selector, guard, or full-joint pushforward is substituted for this object.

The positive regression is budget one, radius one, volumes two and three: the named forward-atom generator evaluations agree and the common inner value is strictly positive. At budget zero the raw phase generator is stopped even though the policy still selects task zero. These are separate positive and terminal-gate checks, not a policy-compatibility theorem.

The halo endpoint is deliberately excluded from the observable core. Under volume growth it becomes the next task center, has a strictly positive bond to that task's fresh spoke outside the halo before the radius budget can be exhausted, and its forward move changes the full-halo restriction. This blocks widening the outside-move cancellation argument to the whole halo. It is not a proved full-halo generator inequality.

## Dependencies, retained scars, and exact scope

The only direct typed dependencies are COMPLETE Phase48 Decision `81a0350f382448480b751635f7295cf84c9646b5ee0e62c49f3dff46c717273a` / WorkSpec `be2d4fddfd4a267a55d3cbcf90688ecb467c2d1ea865f7f1b49f78a9fe6793b3`, and COMPLETE Phase49 packet-scope Decision `205b9366ad9ffd053e5a6c93e0b3f4124bf3b08f3f82459ddeb638310dbd6667` / WorkSpec `ecf3a4f2d75dcc3fc4d2fbf5ae6b001f7cda625213d3d0f5bf62ed65b011edd4`.

V1 Work `lmw2-da3a1bc2ab802ea89797308e2ce39547` remains blocked and unqualified: FATAL software Review `9fe68cd19b17193eacdb41659eab525da476ed2299a310b274bb8f7825b135a8` and BLOCKED Decision `5491959a71ee66aecc28740a3e420fc589d7ee31fa429a526e0e04b483d9bcd1` are unchanged immutable no-credit scars. V1's failed probe lacked root `main`; V2's successful repaired execution cannot retroactively qualify it. V1 is evidence, not a typed dependency, correction, or supersession of this Decision.

The Decision's `narrowed_scope` and sole effect `scope` copy the exact WorkSpec `scope` object without dropping, adding, or widening paths. Its sole grant is claim `local-fixed-budget-cylinder-compatibility-qualification-only-v2`, whose `statement` is copied byte-for-byte from the exact WorkSpec claim ceiling. The schema's effect name `grant` means only that creditless formal qualification; it does not grant scientific or capability credit. The full scar and path inventory remains bound by that immutable WorkSpec rather than being re-authored here.

## Trust boundary and exclusions

Qualification remains conditional on the registered trusted runner/process boundary, hardened bytecode-suppressed Python startup, exact Foundation/root-build-control projection, nine detached package revisions and configuration bytes, and the sole verified copy-on-write cache receipt. It does not attest Python, Git, Lake, or Lean executable bytes, individual cached `.olean` bytes, arbitrary cache contents, or a hermetic fresh-source rebuild.

No selector or guard compatibility; normalized-row, PMF-family, or transition-kernel compatibility; full-joint generator or restriction compatibility; cross-budget compatibility; global restriction-compatible family; projective process; process construction; Markov or strong-Markov property; semigroup; cadlag; Feller; tightness; nonexplosion or uniform nonexplosion; convergence; infinite-volume existence; thermodynamic or learning limit is granted. Nor is there `NodeMeta`, `Foundation.lean` umbrella or registry integration; empirical or scientific result; runtime/device capability; Living Mind capability or safety; integration credit; or architecture-rung credit. Phase50 and Phase51 remain open.

No Lean or Lake invocation, qualification rerun, source/manifest/registry/packet edit, projection rendering, formal-map edit, or main-branch change occurred in this adjudication. This completion does not perform or authorize the distinct FND main-rollup lane.

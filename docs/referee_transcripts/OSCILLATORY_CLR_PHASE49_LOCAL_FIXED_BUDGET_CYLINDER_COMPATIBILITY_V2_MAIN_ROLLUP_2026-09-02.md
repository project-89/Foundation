# Phase49 V2 fixed-budget cylinder compatibility — outer FND main-rollup referee report

Verdict: `PASS` for the exact repository integration and guarded production cutover below. Punches: none. This is not a new qualification attempt or an expansion of the mathematical or scientific claim.

Referee: `fresh-runtime-referee`, packet role `referee`, independent of owner `codex-sol` / `integrator`. Report session: `20260903T000413Z-fresh-runtime-referee-3377dbe4`, with only this reserved report path leased. The report date is September 2 in America/Vancouver; the final attestation and cutover timestamps below are September 3 UTC.

## Exact qualification custody

Work `lmw2-609c8bd5b3a43c02ddb77d80317550f8`, generation zero, is complete only as the existing credit-false Rung-0 formal source qualification:

- WorkSpec: `e96652f9f88c6d8832d2cb14101d60b56975dd2d749726f48f4130f3e7b386ce`.
- Candidate: `9439253d57ebae8c66995ab85379b11f43ec1846b3718c586dc31450b0488672`; raw object SHA-256 `5beb46b37d8dd3b7c6449762f7411e7d56e16b92ceba62c6e79349d6dd9dceeb`, 3,202 bytes.
- Software Review: `4c2b1d23da860eab486d64afff78dda04ce09667f180e4e873409d53733432af`, `PASS`, `punches=[]`; raw object SHA-256 `ee730853222cccf7a3f0e79e81b2f0771ba93ab51a6e2deab695b3f6c6a8f006`, 3,935 bytes. Its report is SHA-256 `a61cdac1238ceed0adca395a0407fd25987e21b32eeb273b546a9fe4c2e7f7c9`, 8,157 bytes.
- Decision: `935c41d53650cca4cc58d7a140ad290c83a807104d4d73f3c55997943e9eb344`, disposition `complete`; raw object SHA-256 `4cd8926a445b7cda2972dc2f35cde635b0941dc6caa6b14f45459c64e2bf48d8`, 16,606 bytes. Its report is SHA-256 `978fc920a8f444ce78efca3d0bcc7d5f8b2b4172ffb41d3f3ff92cca6d19e870`, 10,789 bytes.

These canonical objects survive byte-for-byte from completed-record tip `36807d3f49ac23c8541c2b0e6cbba11e68d57760` into the certified candidate. The Decision's sole `grant` effect is `local-fixed-budget-cylinder-compatibility-qualification-only-v2`, copying the WorkSpec ceiling; the effect name does not grant scientific, capability, safety, integration, or architecture-rung credit.

The sole V2 qualification run remains `20260902T194206Z-317550f8-qualify-local-fixed-budg-a80130f5`, complete/passed with exit zero, no signal or lifecycle error, and untruncated streams. Its operational receipt has logical digest `59aa1c4d2e5b2f5aa56fd5c034454eda55ad07851db26b9061d22707022591a6` and raw SHA-256 `765c87314f4c560a755d262da20382bd43b81b6da614fc389e82ce54d403b01d`. The sole Candidate payload is the 77,318-byte focused operational receipt, SHA-256 `7d53dbabfe90344e2033ef9c2a41e398a934f069aa437d5c6f0d9c2924f5fe97`, blob `bcb0b14ee568daf72271f29a78a17579c0d7cba0`. Preserved stdout is 13,035 bytes at `5776770b55bb76d62be7510a40e3ea7ee9b92f63128aadea4e111bfa71a36bfe`; stderr is empty. These are operational evidence, not v2 RunReceipt authority objects.

The repaired probe is `c9fd79c4c2d2778b815bbb94dbabf6f877899ea163fe5e755d92abb0eb73cb7a`, 2,645 bytes / 2,629 characters / 74 lines: the exact 2,582-byte V1 prefix plus the 63-byte root-main wrapper. Its preserved 114-byte sentinel, SHA-256 `593f5ee1df9c327cb872561f332cd665bd22b23861c906a832313a5136027507`, records 153 target-owned constants, 128 theorem constants, zero forbidden axioms, and exactly `Classical.choice`, `Quot.sound`, `propext`. This report consumes that already-completed execution; it does not repeat it.

The source `Foundation/Rung0_Substrate/SizeParametricStarChainJointAdaptiveProcessLocalFixedBudgetCylinderCompatibility.lean` was already on main at `78ab350af5e19547a2f0f5c6e90848ee5d9adc5d`. It remains mode `100644`, blob `4a25f8912463510f612e400141dfc0b0cb77dd7b`, SHA-256 `1f1f96e2680c94e79e708e6efd7d06e86976fc7af44ba4268a1d8a7e84364e42`, 61,845 bytes / 1,326 LF. The source, manifest, WorkSpec, and V1 scars are not new outer-rollup deltas. The V2 producer chain was receipt-only `5a9c409d97d37405daf73d435d3050d630f6bdcf`, Candidate-only `db3e7fa02b4ccb1a177febe1983143e3f124b2ae`, then handoff-only `4226b9f325139f3c64fc355093bb6ce4515137ff`; the source-write authorization was unused.

V1 Work `lmw2-da3a1bc2ab802ea89797308e2ce39547` remains blocked and unqualified. FATAL Review `9fe68cd19b17193eacdb41659eab525da476ed2299a310b274bb8f7825b135a8` and BLOCKED Decision `5491959a71ee66aecc28740a3e420fc589d7ee31fa429a526e0e04b483d9bcd1` remain immutable no-credit scars. The repaired successful V2 run does not retroactively qualify V1. The only direct typed dependencies remain completed Phase48 Decision `81a0350f382448480b751635f7295cf84c9646b5ee0e62c49f3dff46c717273a` and completed Phase49 packet-scope Decision `205b9366ad9ffd053e5a6c93e0b3f4124bf3b08f3f82459ddeb638310dbd6667`; V1 is evidence, not a typed dependency, correction, or supersession.

## Mathematical ceiling remains unchanged

The accepted result is pairwise equality of the terminal-gated raw physical PHASE generator on strict-core `Fin (2 * radius + 1)` cylinder observables, with a one-site `PhaseState radius` halo whose site carrier is `Fin (2 * radius + 2)`, for one fixed raw-record budget. All seven premises remain explicit: `budget ≤ radius`; `radius < innerVolume`; `innerVolume ≤ outerVolume`; equal history counts; inner actual-field adaptedness for that budget; outer actual-field adaptedness for that budget; and equality of the full radius-halo phase restrictions.

Actual fields and addressed raw rates are transported through the halo; strict-core bonds beyond it vanish; the complete incident-energy tails cancel; and generator reindexing removes moves that leave the strict-core observable unchanged. Equal history counts synchronize the terminal gates. The halo endpoint is deliberately excluded: it becomes the next task center and couples positively to a fresh spoke outside the halo. That blocks widening this cancellation argument; it is not a proved full-halo generator inequality. The budget-one/radius-one/volumes-two-and-three regression has equal, strictly positive forward-atom evaluations. At budget zero the raw phase generator stops although policy still selects task zero.

No selector/guard compatibility; normalized-row, PMF-family, or transition-kernel compatibility; full-joint generator/restriction compatibility; cross-budget compatibility; global restriction-compatible family; projective process or process construction; Markov/strong-Markov property; semigroup; cadlag; Feller; tightness; nonexplosion/uniform nonexplosion; convergence; infinite-volume existence; thermodynamic or learning limit; empirical result; runtime/device capability; or new scientific/capability/safety/architecture-rung credit follows. Phase50 and Phase51 remain open. No new `NodeMeta`, umbrella import, or registry node is introduced by this rollup.

The standalone qualification's trusted-runner/cache boundary is unchanged: it is not a hermetic fresh-source rebuild or an attestation of executable bytes, individual cached `.olean` bytes, or arbitrary cache contents. The distinct repository certification below has its own controller/runtime/log/cache-copy bindings; these do not retroactively broaden the qualification receipt or its theorem ceiling. Umbrella CI is not a replacement for the focused standalone qualification.

## Exact outer aperture and integration

The separately audited aperture was packet-only `02a4d48884540939fb598160d805d0ab5bba0fc4`, then handoff-only `9be104861dd23332f7134da27dc3f9e44619a9ce` / tree `cbcb57dc6ef6bb35a9df2263435b3d5f852aa215`. Packet SHA-256 is `d64bf277d59b07ec9de032e90bdf65745d8d0b2eaeca5acf4ae4e2dc8b8a1cd5`, 16,584 bytes / 31 LF, blob `35eb0c6e24b823b7b9b68676b60addf37a80c42f`. All 131 prior scope entries, their order, surrounding bytes, and non-scope fields were preserved. Exactly 12 unique literal paths were appended: the 11 uncovered completed-record paths, then this reserved report. Final scope is 143 unique entries with two unchanged inherited wildcards and no new wildcard.

The integration chain is merge `428fa9121e305080286b2f5280fce22e1f2b362d` (parents completed record `36807d3f49ac23c8541c2b0e6cbba11e68d57760` and aperture main `9be104861dd23332f7134da27dc3f9e44619a9ce`), map-only `7547ed8efc5ad3f1dbd5f2f66494ff1c4eaf4084`, then view-only `ec48c72d10f18dbecb9fca5be2e2459087be50e5` / tree `c8be259d3fc2c1aa51f95973678eef8827a4f537`.

Relative to expected main `9be104861dd23332f7134da27dc3f9e44619a9ce`, the certified delta is exactly 15 concrete paths: the formal-map JSON and three generated views already covered by scope, plus the Decision report, software Review report, focused receipt, five LM-CORE-RIG handoffs, and canonical Candidate/Decision/Review. The readiness receipt binds their full literal list with SHA-256 `9e703351e05c7cdd2d369a5f366072cdd61a83b85c4da57157d38fd4684e1d67`. This report is not in that delta. There is no source, manifest, WorkSpec, V1, `program/claims`, umbrella, or new registry-node delta.

## One independent repository certification

Review ID: `phase49-v2-local-fixed-budget-cylinder-ec48c72d-20260902-v1`. The clean, detached driver was `/private/tmp/foundation-phase49-v2-outer-referee.q6XiFT/worktree`, exactly at candidate `ec48c72d10f18dbecb9fca5be2e2459087be50e5` / tree `c8be259d3fc2c1aa51f95973678eef8827a4f537`. Owner role was `integrator`, not `author`; the owner was `codex-sol`, independent referee `fresh-runtime-referee`.

Exactly one `review-run` invocation was issued after green owner-readiness and final custody ACCEPT. Its original process was retained across all waits: controller PID `41843`, tool session `69323`. Both absent fuse indexes were inspected before invocation; they were consumed once at `2026-09-02T22:44:56.511731+00:00`. No retry, replacement process, fuse removal, manual private-worktree mutation, or qualification run was launched. The controller alone invoked the positive, negative, and rung-negative scripts, including their defined hostile injection/restoration phases.

Local control records are under the shared Git directory's `foundation-review-control-v1/`:

- Readiness `readiness/FND-LEAN-MIND-BRIDGES.ec48c72d10f18dbecb9fca5be2e2459087be50e5.json`: SHA-256 `7aa7462612c8f8635076f9919cbe63b1e3805d03dbf6420fe7f7242b258e8410`; green, blockers empty, seven exact checks each invocation one / exit zero. All seven actual log sizes and hashes were independently checked.
- Both hardlinked fuse indexes: SHA-256 `de6830abd873b7710b4c078b6321a01cfeab672aa52fe6b6f358da1ef6203280`, 1,403 bytes; exact candidate/tree/expected-main/readiness binding, maximum one invocation per suite, `retry_authorized=false`.
- Attestation `attestations/phase49-v2-local-fixed-budget-cylinder-ec48c72d-20260902-v1.json`: SHA-256 `541e56027ca6a59b873d8f71386aa046df647e769b9c308bc3be0af889d287f9`, 6,830 bytes / 1 LF; `outcome=green`, `cutover_eligible=true`, `error=null`, finished `2026-09-03T00:00:45.462103+00:00`.
- Candidate-exact controller SHA-256: `35a29e72364295af725eb7d2ae8a8d05e646e5b883a44decc59bd255314f913b`. The readiness-bound certification Python resolves to Python 3.11.7, executable SHA-256 `6999015a1fc8a43b8fe5381135cd1b49b0349a77b9717fae9f92d58fd662a8ab`.

The source cache was the retained canonical-main `.lake` at `/private/tmp/foundation-phase42-main-cutover.MVGm4Y/worktree/.lake`. Positive and hostile COW copies have identical canonical manifest `acad07eb424201e7a4231009a7c951ad1f54e1763eb2ae088e7535b14d9614b1`: 151,742 regular files, 4,013 directories, three symlinks; all regular inodes distinct from source and all copied bytes/symlink targets equal. The sole source receipt is `foundation-lean-v1-df08ccf6cac815b98a3b46808ae606bbac69569ab23d803a8f8f155756a5d7c9`, raw SHA-256 `0ec4bd3c6af0ab01fae3c09b50fa0dba3e2b1823db298d6be09a3936c4eea93c`. Cache preflight exited zero in 14.407923 seconds; its 161-byte log is SHA-256 `0a9d220e22d72809063b58447e81edf2450d99de50626f4ad71991524c6ce2da` (8,113 artifacts; 8,492 up-to-date jobs).

| Suite | Invocations | Exit | Seconds | Log bytes | Log SHA-256 |
| --- | ---: | ---: | ---: | ---: | --- |
| positive | 1 | 0 | 2805.968388 | 113182 | `9f4e67a62f3fd379ad24a83001cc4eb4df5b61dd2e391353dd391c7a9aac9b32` |
| negative | 1 | 0 | 962.921340 | 669 | `ef07a05150ad68d2cd68a35c5261b91612ad263b81b81be8907c347bb527c250` |
| rung-negative | 1 | 0 | 673.074803 | 653 | `45ab0a6afd3dcebd212430f51656e300377661cf0f39906ba712a6a14e8990fd` |

The positive suite reports `ALL GATES PASS`, successful build (8,701 jobs), strict census 31 claims / 20 packets / 1,786 events / 18 organs / 535 Lean nodes, Foundation 219 tests with zero failures/errors and one skip, Living Mind 715 tests `OK`, and quarantined N2 six tests `OK`. Nested subprocess-test summaries are not added to these primary corpus counts. The negative suite correctly rejects a fake proven node supported by `sorryAx`; the rung-negative suite correctly rejects a genuine proof registered below its dependency rung. Both restore the exact candidate before the controller accepts them.

All four review logs (preflight plus three suites), readiness logs, linked fuses, runtime/controller hashes, and before/after identities were checked read-only against the final attestation. Every suite snapshot is clean, detached, and exact at the candidate commit/tree. The original review process exited zero. The controller removed its positive and hostile certification worktrees; retained logs are under `/var/folders/bd/gbspsd8d20s2gn96lh9jl_2m0000gn/T/foundation-review-phase49-v2-local-fixed-budget-cylinder-ec48c72d-20260902-v1.k35qq6cr`. No further test or certification command was run.

## Actual production cutover and archival boundary

The regression output line `MAIN CUTOVER PASS: 6b36e76673bc99084d9686b4a64c4960e0a815fc -> ba85e478862eca784d556242400d9d4eab610fec` belongs to an isolated test fixture. It is not production-main authority.

The separate guarded production cutover succeeded at `2026-09-03T00:03:52.757611+00:00`, from old main `9be104861dd23332f7134da27dc3f9e44619a9ce` to new main `ec48c72d10f18dbecb9fca5be2e2459087be50e5`, tree `c8be259d3fc2c1aa51f95973678eef8827a4f537`. Its actual receipt is `cutovers/phase49-v2-local-fixed-budget-cylinder-ec48c72d-20260902-v1.json`, SHA-256 `fa18f61604d335360ccc518ad7459c329afd91c43b3bbd5a934e04f53583f516`, 538 bytes / 1 LF, binding the same readiness digest and three invocation-one counts. The coordinator verified canonical main attached to `main`, exact commit/tree, clean tracked/untracked status, retained `.lake`, and unchanged source SHA-256.

The certification driver remains separate and unchanged. This report was absent from the certified tree. Its report-only commit and subsequent non-rendering control-plane handoff are archival children, not the attested candidate, not production main, and not themselves certified. The owner's session-close child is likewise archival. This report lane performs no tests, requalification, certification, source/packet/claim/Work-object edit, map regeneration, rendering, or main movement.

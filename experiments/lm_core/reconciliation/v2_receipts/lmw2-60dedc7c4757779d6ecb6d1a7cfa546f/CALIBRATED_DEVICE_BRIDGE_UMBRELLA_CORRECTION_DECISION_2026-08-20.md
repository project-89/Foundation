# Calibrated Device Bridge Umbrella Correction — Decision

Date: 2026-08-20  
Work: `lmw2-60dedc7c4757779d6ecb6d1a7cfa546f`  
Display ID: `LMFORMAL_CALIBRATED_DEVICE_BRIDGE_UMBRELLA_FIX_001`  
Disposition: **COMPLETE — corrected umbrella/full-build/registry qualification only**

## Bound authority

- WorkSpec: `da1764a928c1bed0fb7b031f9781b3cfc63488342b6e592803349162ae4dfe72`
- Candidate: `3ece50c0a1249a927d162308417fe5d89401bf3862396857ba3b01b55aef841b`
- Corrected external receipt self-digest: `d157d855ee59597c903ebb66afc1bff45d1979bbd5fee9d1cfdc01700ac987dd`
- Sole required software Review: `1ea5cef304bc3a216f362652e9466c4bf6256deb45f2b8a9b266e6b538575a5c` — `PASS`, zero punches
- Review report: `3206dc839e7f1b871351a51484cfd1ca7749606b812a8e9e2ebf8681d41394ef` / 10,552 bytes
- Completed formal dependency: Work `lmw2-068c6a0f3075562881b131610dd90b59`, WorkSpec `2ed817c5daff88a38d6d8877620bff91bec22cbaf8b88845d6c757c1228fd38b`, Decision `331cba69a38ddf4800e95f3a7a69a7eadd8ac8f3f5712e64ceb5a4447686fdf6`

The author, producer, software reviewer, and decision maker have distinct actor and session identities as required. The decision-maker session is packet-native under an `adjudicator` lease; the immutable Decision actor role is `decision_maker`.

## Corrected closure

The Candidate content commit `bd6eb81af0e0c3cd152f0cb8de72f6a8126ee331` (tree `e551ce7ca7c98bbdfe67719b68ad4fcf34cbd91b`) is the sole-parent child of clean authority `dfe8e55c94f92686d931508b774f67a76f8f236a` (tree `f05a3b4957f83fa8f1e1494aa5f6feabf80baf65`). Candidate publication `70c5fad4a494fb8a8d1a3fe673834a668b223c38` and producer closeout `0798f5e04b91effd9f0f212eafc1aee6643452f3` continue by sole-parent commits. The exact focused-formal integration commit is ancestral to the authority.

The corrected Candidate adds exactly one work-local path and changes nothing else: `QUALIFY_CALIBRATED_DEVICE_BRIDGE_UMBRELLA_CORRECTION_EXACT.operational.json`, SHA-256 `0d14c646aa9fa4963c9d46ac36fc4e0f60a92355f3818f0fb305a819863de952`, 4,626 bytes, git blob `c3521543788d807084eea77afd7602ce1b5d9773`. It does not rewrite the umbrella, source, generated registry, or predecessor evidence.

The command seals and rechecks the already-published poststate before and after execution:

- `Foundation.lean`: SHA-256 `8afdd08d3c8d68daf176659922a0e16d593cc571bde797e3612eba0cda870e03` / 5,526 bytes;
- `generated/registry.yaml`: SHA-256 `8dc745ba4543c997cd3bcc0997edf9cdf222b96d975ff2d7de611920f8bc2d25` / 165,612 bytes;
- `CalibratedDeviceLearningBridge.lean`: SHA-256 `d32fb7a41ccbb2a2a1a3d73839bcf319629867542f3ff678b94dceb85ec5b2b8` / 22,901 bytes.

The umbrella contains exactly one calibrated-bridge import in the final Rung-0 slot: immediately after `PhysicalNurseryGrowthRefinement` and before `Rung1_EM_2D.Critical`. The registry contains `node_count: 412` once and one unique `calibratedDeviceBridge_closesCanonicalLeaves` row whose fields are exactly Rung 0, proven, and sorry false.

## Corrected execution evidence

I independently read and recomputed the corrected runtime receipt. Its serialized file is SHA-256 `450ac1f0790a9a3b0e8b53edacf521381082d9269d766c027473d23ca9f8ee9f` / 7,056 bytes. Removing only its embedded self-digest and applying stable JSON recomputes exactly `d157d855ee59597c903ebb66afc1bff45d1979bbd5fee9d1cfdc01700ac987dd`.

The receipt records 372.891292 seconds, exit zero, no signal, clean Git status, untruncated streams, no lifecycle or cleanup errors, stopped producer activity, and committed handoff. Its `credit: false` bit correctly leaves qualification to this Decision. Copy-on-write cache custody is `clonefile`; source and isolated-worktree verification agree on cache seal `foundation-lean-v1-df08ccf6cac815b98a3b46808ae606bbac69569ab23d803a8f8f155756a5d7c9` and 8,113 Mathlib artifacts.

The complete stdout is SHA-256 `14c354d62d8976fd38da653a095badfac959663b47276e3c8442b92efcb3c2a2` / 45,469 bytes. It contains exactly one full-umbrella terminal marker `[8604/8605] Built Foundation`, one `Build completed successfully (8605 jobs).` marker, one successful `gen_views OK — 412 nodes` report, and one narrow correction sentinel. Stderr is empty at SHA-256 `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855`. Existing dependency and deprecation warnings are disclosed on stdout; this Decision grants no warning-clean status. The 8,605 number is the total Lake job count, not a module-count claim.

I did not rerun Lean, Lake, GenViews, the cache verifier, or CI during adjudication.

## Failed predecessor scar

The predecessor is preserved, not polished into false success:

- Work `lmw2-eedcb2e374d3cefd5aa4b5c390418bb2`;
- WorkSpec `eee2e48bc577cf1eec86685899169471c916f57416554da5a29850431de0051c`;
- Candidate `861f615ad800b6ff5d093cb2a7dd81e2b8f0d04c0454eb1c5d08d894bad10f74`;
- external receipt self-digest `bff1dbf8099addb524fdbab728236dfad1203c3a734f519758dc0f42b24d75c5`.

The predecessor WorkSpec and Candidate serialized files independently match their successor-bound seals: `6f72d7bfa2f0e15828ce84e6385cfa383564b649bf0b9d9208a6d6bfdfd0bb11` / 8,802 bytes and `9523f529e568627e495b4acf3ffcc004af4bcbfd94514f920bf6907bc0f39188` / 3,583 bytes. Its focused receipt is `b04ccdfdde2e3c40c8b4beb9e8a6a880b28e46593e224ecf4496b59b5cb85128` / 4,651 bytes, records failure and exit one, and seals 392-byte stderr at `b6d7b0cd2274e4b4061da2213188b36536932393672c38f381c01d9df44b5a00`.

I independently recomputed the failed runtime receipt: full-file SHA-256 `79273abb5d8fa9f37fa954e51fa8ffb353a797733a8c87ffa23a001d626dbc0d` / 7,080 bytes and self-digest `bff1dbf8099addb524fdbab728236dfad1203c3a734f519758dc0f42b24d75c5`. It remains `outcome: failed`, exit one, `credit: false`, with no Decision. Its untruncated 45,310-byte stdout nevertheless contains the successful full 8,605-job Foundation build and 412-node GenViews report; its untruncated stderr contains the final Python `AssertionError`.

The failure is orchestration-only and exact. The helper's `G` wrapper applied `.strip()` to the whole porcelain-status output before `splitlines()`, deleting the first line's leading status-column space. The later fixed-width `x[3:]` path slice then malformed that first path, and the final assertion failed after build and view generation. The corrected run starts from the clean published poststate and uses a raw-byte clean-state test. Nothing here changes the predecessor's failed/no-credit status or supplies its missing Review and Decision.

## Decision and ceiling

I grant exactly the WorkSpec claim `calibrated-device-learning-bridge-umbrella-corrected-qualification-only` at Rung 0 and close this successor Work complete. The exact already-published import poststate is compatible with the sealed full Foundation build and produces one unique bounded 412th theorem-graph node.

This grants only corrected umbrella integration, full-build compatibility, and generated-registry visibility for the already formally qualified conditional receipt compiler. It grants **no** new theorem or source qualification, warning-clean status, truth or automatic construction of calibration, actuation, observation, score, residual, energy, capital, decoder, or restoration receipts; no deployed transaction, device or skyrmion conformance, material realization, decoder identifiability, metrology, empirical result, thermodynamic or Landauer interpretation, safety, universal physics, continual-learning result, Living Mind or Nursery capability, or architecture-rung promotion.

The Review's hostile attacks are resisted with no punches: corrected-Candidate topology escape, poststate substitution, duplicate or misplaced import, duplicate or inflated node, partial-build promotion, shared-cache laundering, failed-predecessor credit laundering, parser-cause substitution, and umbrella-to-physical credit escalation.

No further review layer is required for this corrected umbrella WorkSpec. Experimental calibration, device realization, thermodynamic interpretation, automatic receipts, safety, and capability promotion remain separate future gates.

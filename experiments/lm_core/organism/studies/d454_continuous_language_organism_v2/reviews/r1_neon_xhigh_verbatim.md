# Adversarial Referee Report (Cold-Start Neon xhigh) — Stage S14-v2 (`d454_continuous_language_organism_v2`)

**Verdict:** `APPROVE_WITH_SCOPING (0B / 0M / 6m)`  
**Archived verbatim from subagent `37384758-8476-4cd9-901b-25cb853f2a02` (`2026-12-03T21:39:50Z`).**

- Custody & Locks: `d454/PREREG_LOCK.json` `23/23` SHA-256 verified (`0` mismatches); `d453/PREREG_LOCK.json` `21/21` SHA-256 verified (`0` mismatches); `20/20` shared organism files byte-identical.
- Independent Statistics & Gates: Exact agreement (`< 1e-12`) on all `5/5` primary Holm contrasts (`20/0/0`, `p_holm = 9.5367e-6`), `8/8` secondary BH-FDR contrasts (`q <= 1.2093e-3`), and `22/22` gates.
- AST Purity & Parity: `0` bare asserts, `0` banned imports, `0` `allow_pickle=True`, `0` `argmax`/sort in `d453_body.py`, `0` POS dictionary accesses in `FiberBundleOrganismVoice50K`; live `python3 -B` == `python3 -O -B` parity confirmed (`6ece5f39d0f8a12077218c48c2cb9744ad9e8275af96f6c37e3dc89f600dacda`).
- Live Counterfactual Probes (`seed = 99901` & 10-seed `45411..45420`):
  - Gate 18 random Haar `O(128)`: `max_vec_err <= 1.082e-15`, `pol_err = 3.331e-16`, `exact_speech = True` on `3/3` articles; corrupted-anchor attack fail-closed rejected (`anchor_rel_err = 0.9310 > 0.35`).
  - Corrupting memory `C0` (`F1: 0.493 -> 0.151`) or vocal-tract `C0` (`0.493 -> 0.166`) collapses output; `59/59` vocal-tract `C0` steps physically settled strictly 1-lit (`median c12 = 0.9949`), matching `argmax(energies)` `59/59`.
  - Joint row-permutation stress test preserving `(V_j, Phi_j)` binding: `Live_SO128_JointRowPermuted = +0.1502` vs `FrozenFlat = +0.0428` (`+0.1074`, `10/10` wins).
  - Minors `m1–m6`: `CLG-4` Part B `ret_p2[:6]` EMA asymmetry (`S6/S7` stay confirmed `18/0/2` & `17/0/3` when updated, null vs hard-reset prefix); `CLG-3` top-3 shortlist & radar floor clamping (AUROC `1.0000`/`0.9885` unchanged at `floor=0.0`); `neg_seed_ids`/`q_seed_ids` injection; vocal-tract `C0` single-basin fast-path & max-mask readout; row-index adjacency assist; `contracts.py` omitted from lock list.
  - Candid prose scope limits: topical bag-of-words F1 does not establish propositional truth; frequent MKN-4 factual hallucinations (*South Africa*, *Canterbury*, *1869*, *ship was reagents*), occasional clause splices, low strict 4-slot swap (`0.2833`), and single-domain `WT-103` scope.

# Stage S15 (`d455_broad_corpus_language3_organism`) — Dual-Family R1 Audit Addendum

**Date:** `2026-12-03`  
**Custody Notice:** All `27` locked files in `PREREG_LOCK.json` and `results_d455.json` remain **100% immutable** (`0` post-lock edits).

## Verbatim Dual-Family R1 Verdicts (Unanimous Hold)

| Referee | Model / Mode | Verdict | Archive |
|---|---|---|---|
| External Family | Claude Opus 5.5 `[1m] xhigh` (live-probing) | **`REJECT (5B / 6M / 9m)`** | [r1_opus_5_5_xhigh_verbatim.md](reviews/r1_opus_5_5_xhigh_verbatim.md) |
| Internal Family | Fresh Cold-Start Neon `xhigh` (live-probing) | **`REVISE (4B / 5M / 6m)`** | [r1_neon_xhigh_verbatim.md](reviews/r1_neon_xhigh_verbatim.md) |

## Official Status
- **`LM-LANGUAGE-INTERFACE` (`LANGUAGE-3`) Promotion:** **HELD (`0/6` primaries credited as stated).**
- **`living-mind v0.1.0` Release Tag:** **HELD** (remains `v0.0.1-dev` pending full remediation and unanimous `0B/0M` Dual-Family approval on superseding study `d456_pure_physics_language3_v2`).
- **Retained Strictly As:** Cryptographically verified engineering receipt (`27/27` lock parity, `0` statistical mismatches, `python3 == python3 -O` bit-parity `e6827209...4072`, exact zero-sidecar `LMBODY01` R3 reboot, verified zero explicit `MKN-4` count-table access via `PoisonMKN4`, and `6/6` `living-mind` CI/pytest).

## Convergent Defects Identified for Superseding `living-mind v0.0.2-dev` + `d456`
1. **`O(D)` Equivariance Bug (`Neon B1`, `Opus M4`):** Coordinate-wise `np.tanh(drive)` in `living_mind/learning.py:34` breaks `$O(128)` equivariance (`W_ep` `frob_err = 3.44e-3`), directly causing BOTH failed gates (`G5 = 6.26e-5`, `G6 = 59/60`). Fix: radial `$O(D)`-equivariant `(tanh(‖drive‖) / ‖drive‖) * drive` + strengthened `TV-01` (`W_ep`, `ep_predict_association`, `h_raw`, `n_lit >= 2`).
2. **Oscillator Necessity & Capable Comparators (`Opus B1`, `Neon B3`):** `L3-2` comparators were incapable by construction (`Argmax_kNN` cannot light 2 pages or read history; `Recency-kNN` and `Threshold-kNN` tied `C0` on `d455`'s easy separator), `stateless_argmax_override` conflated `C0` recall with vocal-tract working-memory zeroing, `L3-2(b)` had a false code comment (`d455_probes.py:243`) and never generated text, and isolated `Argmax_kNN` beat `C0` on `L3-1`.
3. **Natural-Text `$Z_2$` Polarity (`Opus B2`, `Neon B2`):** `e_pol` collapsed to a single-token `' not'` spike (`pol_joint ** 6`), failing on `96%` of non-`"not"` negations (`never`, `no`, `n't`, `cannot`, `none`, `without`) and falsely flagging `"not only ... but also"` and `"does"`, while dropping `81%` of clean negated sentences and slicing prompts immediately before `"not"`.
4. **Equal-Capacity Sleep Consolidation (`Opus B3`, `Neon M3`):** `v_seq` was written noise-free, `StayAwake` had `corroborate_on_write=False`, and the gain appeared only at `chatter == M_fast = 24`, tied identically by `OnlineDedup`. Fix: add isotropic geometric noise to `v_seq` as well as `k_topic`/`v_topic`, run full chatter sweep (`N = 0, 6, 12, 18, 24`), and benchmark against equal-capacity `OnlineDedup(M=24)` as well as `StayAwake_LRU(M=24)`.
5. **Calibration (`Opus B4`, `Neon M1`):** `ambiguous_collision` was synthetic `unit(k_i + k_j)` with forced margin `0.00`, `s_self` was write-only, `k_cue != prompt`, and a stateless 2D `(peak, margin)` rule matched `237/240` decisions.
6. **Factuality, Order, Fluency & Honest Labeling (`Opus B5, M1, M3`, `Neon M2, m1`):** Unordered bag-of-lemmas F1 rewarded word salad and truth inversions; `ext-PPL` ranked loops and outputs above human text; `SPEECH_GALLERY.md` omitted 2 of 5 domains; `"PurePhysics_0NGram / 0 MB"` hid `~167M` factored PMI-SVD + per-pivot trigram parameters.
7. **Corpus Hygiene (`Neon B4`, `Opus M2`):** Hashing paths instead of content leaked `38.9–43.9%` of `dialogue_narrative` `test_sealed` sentences via `/out/` mirrors and included `reno_twin_pilot` GLB notes and internal referee transcripts.
8. **Online EP Generalization, Procrustes Attribution, & Uncoupled Organs (`Opus M5, M6`, `Neon M4, M5`):** `L3-6` evaluated same-pair memorization; `S5` measured Epoch-1 refit rather than orthogonal `Q_rebase`; `G8` checked tautological `||Q^T Q - I||`; several `UnifiedOrganismState` fields were uncoupled during language.

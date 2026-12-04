# Stage S17 (`d457_pure_physics_language3_v3`) — Candid Confirmatory Addendum

**Custody Status:** **FROZEN AS-IS (`0` mutations to the 26 cryptographically locked files in `PREREG_LOCK.json`).**
**Milestone Verdict:** **`LANGUAGE-3` HELD** (and `living-mind v0.1.0` tag held) pending superseding Stage S18 (`d458_pure_physics_language3_v4`) on a strictly fresh, disjoint sealed test split.

## Verified Sealed Wins (`n = 20`, `45711..45730`, `python3 == python3 -O`)
- **`4/6` Primaries PASSED Holm–Bonferroni (`p_holm < 0.001`):**
  - `L3-1` Grounded Grammatical Synthesis (`GGS`): **`+0.1831` (`20/0/0`, `p_holm = 1.14e-05`)** — `C0 = 0.4035` vs `OD_SlotDump = 0.0943` (`4.3x`), `Unordered = 0.2204`, `markup_leak = 0.0000`, `rep4 = 0.0012` (`S4 = +0.6403`, `20/0/0`).
  - `L3-2` Unified 5-Regime Bistable `C0` on 100% Natural Keys: **`+0.2000` (`20/0/0`, `p_holm = 1.14e-05`)** — `1.0000` across all 5 regimes on all 20 seeds vs `0.8000` best comparator (including Oracle EMA-RelativeMargin); `S6` dual generated `min_cov = +0.3906` vs `0.0000` Argmax.
  - `L3-5` Equal-Capacity `|clique| >= 3` Offline `C3` Sleep: **`+0.0750` (`20/0/0`, `p_holm = 1.14e-05`)** — `Sleep_C3 = 0.9575` (`ab_clean = 1.0000`, `c_n24 = 0.9151`) beating `ValTuned_OnlineDedup = 0.8800`, `StayAwake = 0.8077`, `ReadPool = 0.7360`, AND per-seed `Oracle_OnlineDedup = 0.8957` (`+0.0619`, `20/0/0`).
  - `L3-6` Post-Eviction Cross-Article Radial-`O(D)` Centered EP: **`+0.0941` (`16/4/0`, `p_holm = 9.67e-04`)** — `EP_On = +0.1215` vs `EP_Off = 0.0000`, `RawCue = -0.0145`, `PostEvict_Recall = -0.0083`; `S3` Tikhonov-ZCA cross-epoch Procrustes `cos = 0.7958`, `F1 = 0.2677` vs `0.0070` (`20/0/0`).
- **`11/12` Integrity Gates PASSED:** `G1` (`20/20` behavioral gates), `G2` (`PoisonMKN4`), `G3/G4` (`R3 = 0.0`, `20/20` text parity), `G5/G6/G7` (`Gate 18`: `0.0` vec err, `5.55e-16` `h_raw` err, `60/60` nat parity, `47/47` non-abstain parity, `0/47` wrong-frame parity & `0/47` wrong-frame ignitions), `G8`, `G9` (closed-form 6-pair Fisher-LDA Ear `unseen_bal = 0.8625`, `10/10` fresh probes, `AUC = 0.8604`), `G11`, `G12`.

## Exact Sealed Misses Driving Superseding `d458` (on a Fresh Sealed Split)
1. **`L3-3` Mouth (`+0.0600`, `12/4/4`, `p_holm = 0.193` — FAIL):** `Full_Z2 = 0.9100` (`neg = 0.9100`, `aff = 0.9100`) vs capable `No_Z2_KeepNegInVSeq = 0.8500` (`neg = 0.7500`, `aff = 0.9500`). Underpowered at `5 neg + 5 aff` per seed (`0.10` quantization step).
2. **`L3-4` Multi-Turn `SO(12)_self` (`+0.0172`, `7/5/8`, `p_holm = 0.242` — FAIL):** Directionally positive (`Full = +0.2966 > ValTuned_3D = +0.2793 > NoSelf = +0.2776 >> Val2D/Val1D/Always`), but only `1.55` decision flips/seed across a single degraded block yielded `8` exact ties.
3. **`G10` (`bpe_splice = 0.0312` vs `< 0.02` — FAIL):** Slashed 18× from `d456`'s `56.3%`, with `rep4 = 0.0012 << 0.02`, leaving only `10/320` punctuation-preceded word-head chains (e.g. `"(Byzantine)"` chaining onto preceding `"Roman"` when `"("` was filtered).

All three are remediated cleanly in superseding Stage S18 (`d458_pure_physics_language3_v4`) with a **strictly fresh, disjoint sealed test split (`split_seed = 458`)** that excludes every `d457` sealed test document.

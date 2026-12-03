# Stage S10-B2 (`d445_cured_temporal_and_homeostat_integration`) — Dual-Family Adversarial Audit Addendum

**OFFICIAL STATUS: `REJECTED / DIAGNOSTIC-ONLY (0/4 CONFIRMATORY CREDIT)`**

- **Audit Date:** 2026-12-03
- **Audited Commits:** Commit 1 pre-fresh lock `84043d961` (`11/11` SHA-256 verified) | Commit 2 sealed fresh `n = 20` `a5213a3a9`
- **External Referee (Family A — Claude Opus 5.5 `[1m]` `xhigh`):** **`REJECT` (`3B / 5M / 8m`)** — verbatim archive in [`reviews/opus_r1_review.md`](reviews/opus_r1_review.md)
- **Internal Referee (Family B — Cold-Start Live-Probing Neon `xhigh`):** **`APPROVE_WITH_SCOPING` (`0B / 0M / 5m`)** — verbatim archive in [`reviews/neon_r1_review.md`](reviews/neon_r1_review.md)
- **Custody Rule:** Under the Dual-Family protocol, an external `Claude Opus 5.5 xhigh` `REJECT` (`3B`) yields **0/4 confirmatory credit**. Zero locked code files or sealed fresh artifacts have been edited; `run_d445.py --verify-lock` remains `11/11` intact.

---

## 1. Custody & Verified Surviving Mechanisms (Diagnostic Only — Zero Confirmatory Credit Here)

- **Custody & Hygiene (100% PASS by both referees):** `11/11` lock verified (`lock_sha256 = 48b249ed...`); bit-exact dev-grid reproduction (`selection_sha256 = c3cc159a...`); bit-exact `python3 == python3 -O`; bit-exact `2^20` DP Wilcoxon + Holm + BH-FDR + t-CIs; `0` bare asserts, `0` forbidden imports, `0` `eigh`/`svd`/`qr`/`det` and `0` `"argmax"` strings in `d445_body.py`.
- **Surviving physical mechanisms independently verified by Opus 5.5:**
  1. `CTH-2` non-Abelian order sensitivity is real (`GatedWire 0.969` vs. `AbelianNonIdWire 0.715`, leaky commutative `0.519`, commutative two-slot `0.655`).
  2. Pure gated credit beats EMA credit at matched gated working memory even at `4x` training data (`+0.417` -> `+0.216`).
  3. `TrueEMA` is genuinely near-optimal among un-weighted traces (`0.7335`).
  4. Law 1 holds mechanically: thermal Day-1 weight erosion is genuinely continuous in `T` with zero scripted drift rules in `apply_uniform_hebbian_plasticity`, and Day-2 recall scoring is genuine (`0.000` random vs. `0.912` true concepts).
  5. `CTH-3` initial phases are genuinely uniform (`R_init = 0.115 / 0.057`).

---

## 2. Why `d445` Is Retracted (`Opus 3B / 5M` Counterfactual Findings)

1. **`B1` (Pre-Known Oracle Subspace `U_sens` in `CTH-1`/`CTH-2`):** `protos = U_sens[:4]` used the exact unlearned frame the resonator projects onto. An un-gated `||U_sens x||^8` trace (no commit slot, no resonator) scored **`0.9565` vs. `CommitSlot 0.9528`** (`14/20` wins); rotating cues away from `U_sens` collapsed `CommitSlot` to `0.349 < TrueEMA 0.726` and `CTH-2` to `0.2500`.
2. **`B2` (`CTH-4` Self-Inverse `SO(64)` Wire):** World rotation `Q_env(t)` was built from the body's own wire parameters (`Q_in(t) - Q_env(t) == 0.0`), so removing both the world rotation and the wire reproduced bit-identical `0.9563` on `20/20` seeds; `WireFrozen` merely failed to undo an experimenter-injected rotation.
3. **`B3` (`CTH-3` Cold-Only `0.28` Input Gain):** Scaling `Cold` streams to `0.28` while `Critical`/`Hot` were `1.0` drove the static impossibility; setting `Cold` to unit norm `1.0` raised a single static `(T, h_bar)` to **`0.868 (M=64) / 0.958 (M=256)`**, wiping out `Endogenous - Static` (`-0.000 / -0.111`).
4. **Key Majors (`M1–M5`):** `NormPow8` is bit-identical to `TrueEMA` at unit norm (`||x||^8 == 1`, `M1`); `CommutingWire_I` received no input (`0.2500` always, `M2`, while genuine `AbelianNonIdWire` was only diagnostic); `CTH-3` `R_probe` ignored initial phases/amplitudes and `nov` was closed-form (`M3`), and operating points were chosen via regime-labelled dev scores (`M4`); `_run_cth4_arm` retained 7 `if/elif regime ==` branches and no open-loop schedule comparator (`M5`).

---

## 3. Exact Physics Remedies for Successor Integration

- **Cure `B1` (`TEMPORAL`):** Route BOTH cues AND post-distractors from the **EXACT SAME structured subspace and exact same unit norm `||x|| = 1.0`** (so `||U x||^8` is identically constant across cues and distractors!), using stateful `I_outer` onset/first-event latching (`1 - occ`) or `PacemakerCycle` onset gating — zero oracle subspace!
- **Cure `B2` (`WIRE`):** Use genuine uncancelled non-Abelian group composition (`R_2 R_1 != R_1 R_2`, like `CTH-2` against `AbelianNonIdWire`) instead of self-inverse `Q^T Q = I` frame un-rotation!
- **Cure `B3` (`HOMEOSTAT`):** Keep **STRICT EQUAL UNIT NORM `||x|| = 1.0`** across ALL three regimes (`Cold` = equal-norm 2-memory associative superposition `(k_1 + k_2)/sqrt(2)` needing `h_bar < 0.65` & low `T`; `Critical` = equal-norm `cos = 0.75` rival disambiguation needing `h_bar in [0.78, 0.92]` & low `T`; `Hot` = equal-norm stale-basin escape needing `T >= 0.50`), with zero `if regime ==` harness branches and an open-loop schedule comparator!

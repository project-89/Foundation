# Stage S10-v1 (`d441_learning_temporal_homeostat_integration`) — Superseding Dual-Family Adversarial Audit Addendum

> **AUTHORITY & IMMUTABILITY NOTICE:**
> This read-only addendum **supersedes** `REPORT.md` while keeping ALL `16/16` files sealed in [`PREREG_LOCK.json`](PREREG_LOCK.json) (Commit 1 `76e4180d2`) and all `4` fresh result artifacts (Commit 2 `90fe4b0f9`) **100% unmodified (`verified = True`, `16/16 ALL MATCH`)**.
>
> **FINAL DUAL-FAMILY ADJUDICATION VERDICT:** **`STAGE S10-v1 REJECTED / DIAGNOSTIC-ONLY (0/6 Confirmatory Credit)`**
> - **Study's Own Preregistered Verdict:** `overall_pass = false` (`25/26` gates; Gate 13 `lth2_hollow_inhibition_n1_recruits_cleanly` failed on Seed `44119` due to supercritical `mu_recall = 0.60 > theta_lit = 0.25`).
> - **Independent Claude Opus 5.5 (`claude-opus-5-5[1m] --effort xhigh`) R1 Audit** ([`reviews/OPUS_5_5_R1_REVIEW.md`](reviews/OPUS_5_5_R1_REVIEW.md)): **`REJECT` (`4` Blockers, `6` Majors, `5` Minors)**
> - **Independent Cold-Start Live-Probing Gemini Neon (`xhigh`) R1 Audit** ([`reviews/NEON_XHIGH_R1_REVIEW.md`](reviews/NEON_XHIGH_R1_REVIEW.md)): **`REJECT` (`3` Blockers, `5` Majors, `5` Minors)**
>
> Preserved permanently as **immutable negative/diagnostic custody (`0/6` capability credit)**. Every verified blocker below drives our refactored **one-organ-cluster-at-a-time** integration sequence (`d442`: `LEARNING`+`MOUTH` → `d443`: `TEMPORAL`+`HOMEOSTAT` → `d444`: `THOUGHT`+`N2`+`ARCHIVE`+`LANGUAGE` → `d445`: `WORLD`+`AGENCY`+Language Detachment).

---

## 1. Verified Clean Components Retained for Carry-Forward (Zero Confirmatory Credit Here)

Both independent referees confirmed these exact engineering & mathematical components are sound:
1. **Custody, Purity & Exact Stats:** `16/16` `PREREG_LOCK.json` verified untouched; literal `0` AST ranking/`argmax`/`sort`/`svd` calls in `d441_body.py`; `0` scipy/ML/autograd/pickle/bare-asserts; bit-exact `python3 == python3 -O` (`02757174...`); exact `2^20` DP Wilcoxon + Holm + BH-FDR (`0.000e+00` error).
2. **Exact Centered Finite-T EP & Mouth FD Match:** Centered EP FD cosine = **`0.99999999974`** (`O(β²)` error vs uncentered `O(β)`, beating dev-tuned uncentered EP `0.872 vs 0.843` / `0.8698 vs 0.8290`); EP-legal Mouth FD cosine = **`0.99999999965`**.
3. **Genuine Hollow `(n-1)` Lateral Inhibition Formula (`d441_body.py:1237-1242`):** Verified smooth across `n_act = 1..16` (no `n==1` hack); requires subcritical bare `mu_recall < 0` (per Wave 22 Thm 1(d)) so the self-inclusive mutant has zero positive fixed point rather than finite-time truncation at `mu_recall = 0.60`.
4. **Haar $Q \in SO(64)$ Product-Bundle Vault (`d441_vault.py`):** Fresh Haar $Q$ (`||Q-I||_F > 11`) verified **`2.3–2.7e-15`** geometric equivariance + `100%` symbolic preservation (needs wrong-frame negative control in `d442+`).
5. **Non-Tautological `S12` Difficulty Halting (`d440 B5` Cure):** Fixed `c_min = 0.80` with strictly independent RNG streams (`+17.94` ticks on hard vs easy cues).

---

## 2. Unanimous Dual-Family Blockers Refuting Stage S10-v1 (`0/6` Credit)

| ID | Rung | Verified Root Cause (Code & Live Counterfactual Evidence) | Mandatory Fix in Refactored One-by-One Stages (`d442–d444`) |
|---|---|---|---|
| **`Opus B1` / `Neon B1`** | **`LTH-3` (`TEMPORAL`)** | **Oracle `Q_in`-only distractor routing, no pre-distractors (`TrueEMA` beats `CommitSlot`), & no real delayed credit:** `CommitSlot` routed distractors exclusively to `Q_in` (leaving `I_outer` identity) with `write_gate=True` hardcoded; on a shared channel `CommitSlot` (`0.802/0.477`) tied `PassiveCarry(ρ=1.0)` (`0.804/0.450`); on the original task, un-gated convex `TrueEMA(0.97)` got **`0.9533 > 0.9444`** (`p=0.47`); and `g_sym` multiplied immediate decision-time reward (testing delayed recall, not delayed credit!). | **`d443` (`TEMPORAL`):** Route context + pre-distractors (`pre_dist = 8`) + post-distractors through the **same 64-D Ear**, use an **endogenous salience/novelty write gate**, take actions at `t = 0` and deliver reward ONLY at `t = L` so `γ^L` eligibility truly mediates delayed credit, and compare against real reverse-mode BPTT + `TrueEMA`. |
| **`Opus B2` / `Neon M1`** | **`LTH-4` (`HOMEOSTAT`)** | **Occupancy (`0.25` vs `0.75`) acted as a 1-to-1 regime tag proxy + missing grid-search code:** Decoupling occupancy from regime collapsed `Endogenous` to **`0.000`** on Crowded Cold and **`0.500`** on Uncrowded Critical (vs `1.000` `BestStatic` / `Oracle`); and locked `BestStatic` (`0.6667`) missed stronger static points (`0.790–0.802`) with no locked grid-search script. | **`d443` (`HOMEOSTAT`):** Use a **2×3 factorial design** crossing occupancy `{0.25, 0.75}` × regime `{Cold, Crit, Hot}`, lock the full grid-search code in Commit 1, step active `SO(64)` wire & writes across switching cycles. |
| **`Opus B3` / `Neon B2`** | **`LTH-5` (`ARCHIVE`)** | **Day-1 FIFO eviction + Day-4 omission + Online Awake beats `Sleep_with_Day4`:** Despite docstring claiming zero evictions, `StayAwake_M72` (`Day 1 = 0.006`) & `WriteThrough` (`Day 1 = 0.000`) evicted Day 1; on retained Days 2–3, `WriteThrough` (`0.694–0.698`) tied/beat `Sleep` (`0.667–0.698`); restoring Day-4 bank parity dropped `Sleep` to `0.5299`, beaten **`18/0/2`** by zero-sleep Pure-C0 `OnlineAwake(M=72)` (`0.6167`); and the `SO(64)` wire was never invoked during sleep. | **`d444` (`ARCHIVE`):** Use a **no-eviction equal-budget regime** with genuinely overlapping (non-orthogonal) multi-exposure concepts, include `AwakeOnlineMerge` and `Sleep_NoOrth` comparators, report per-day accuracy with symmetric 4-day eval banks, and invoke `SO(64)` wire transport during replay. |
| **`Opus B4` / `Neon M3`** | **`LTH-6` (`MOUTH`)** | **`Unbounded_NoCap` strawman (`g = 2.65 = 6.5x g*`) & zero causal effect of caps:** At `g = 0.36`, removing `AnswerHomeostasis`/`FillerLoop` caps changed accuracy `0.946 -> 0.944` (Opus) / `0.963 -> 0.983` (Neon); `g = 2.65` already failed (`0.261`) with zero learning. | **`d442` (`LEARNING+MOUTH`):** Run `Unbounded` at matched legal `g`, run full `g` dose-response under genuine recurring-filler capture pressure where caps causally prevent runaway, and include a delta-rule readout baseline. |
| **`Neon B3` / `Opus M4`** | **`LTH-2` (`Gate 13`)** | **Supercritical `mu_recall = 0.60 > theta_lit = 0.25` failed Gate 13 (`25/26`, `overall_pass = false`):** The self-inclusive mutant had a supercritical fixed point `a* = sqrt(0.60) = 0.775` (`100%` lights up by 180 steps; `1/12` on Seed `44119` at 90 steps). Also asymmetric `freezeKJB` and untuned `η` confounded `LTH-2` (`M2`), and `LTH-1` `phase_advance = 1` artificially injected `1/β` blow-up (`M1`). | **`d442` (`LEARNING+MOUTH`):** Set bare `mu_recall < 0` (subcritical per Wave 22 Thm 1(d)), symmetrically tune `η` per arm on dev with matched updated parameter subsets, separate construction invariants from empirical gates (`Opus M5`), and test static-overlay vs centered/uncentered EP honestly (`Opus M1`). |

---

## 3. Verbatim Audit Archive & Custody Verification

- Full Claude Opus 5.5 R1 review: [`reviews/OPUS_5_5_R1_REVIEW.md`](reviews/OPUS_5_5_R1_REVIEW.md)
- Full Cold-Start Neon xhigh R1 review: [`reviews/NEON_XHIGH_R1_REVIEW.md`](reviews/NEON_XHIGH_R1_REVIEW.md)
- Pre-fresh lock verification after adding this addendum & reviews: `16/16` locked files untouched (`verified = True`).
- **Disposition:** Stage S10-v1 (`d441`) is **REJECTED** (`0/6` confirmatory credit; immutable diagnostic custody). Replaced by focused, one-organ-cluster-at-a-time integration stages (`d442`–`d445`) directly following Wave 22 Lean 4 R2 sign-off.

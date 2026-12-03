# Stage S10-B3 (`d447_final_temporal_and_homeostat_integration`) — Superseding Dual-Family Adversarial Audit Addendum

> **AUTHORITY & IMMUTABILITY NOTICE:**
> This read-only addendum **supersedes** the headline verdict (`PASS 4/4 Holm`) of [`REPORT.md`](REPORT.md) while keeping ALL `11/11` files sealed in [`PREREG_LOCK.json`](PREREG_LOCK.json) (Commit 1 `c01305236`) and all `4` fresh result artifacts (Commit 2 `bac8d157b`) **100% unmodified (`verified = true`, `11/11 ALL MATCH`)**.
>
> **FINAL DUAL-FAMILY ADJUDICATION VERDICT:** **`STAGE S10-B3 REJECTED / DIAGNOSTIC-ONLY (0/4 Confirmatory Credit)`**
> - **Independent Claude Opus 5.5 (`claude-opus-5-5[1m] --effort xhigh`) R1 Audit** ([`reviews/OPUS_5_5_R1_REVIEW.md`](reviews/OPUS_5_5_R1_REVIEW.md)): **`REJECT` (`3` Blockers, `3` Majors, `8` Minors)**
> - **Independent Cold-Start Live-Probing Gemini Neon (`xhigh`) R1 Audit** ([`reviews/NEON_XHIGH_R1_REVIEW.md`](reviews/NEON_XHIGH_R1_REVIEW.md)): **`APPROVE_WITH_SCOPING` (`0` Blockers, `2` Majors, `4` Minors)**
>
> Under our non-negotiable Dual-Family Epistemic Contract, **any verified Blocker from either independent referee family blocks confirmatory credit**. Stage S10-B3 (`d447`) is preserved permanently as **immutable negative/diagnostic evidence (`0/4` confirmatory credit)**.

---

## 1. What Verified Cleanly (Custody, Purity & Narrow Scoped Facts — Zero Confirmatory Credit)

1. **Cryptographic Custody & Arithmetic:** `11/11` SHA-256 lock hashes verified untouched (`lock_sha256 = 0d4e6088...`); Commit 2 added strictly 4 fresh files; `python3 == python3 -O` bit-exact on both `44711` and independent seed `44730`; exact `2^20` DP Wilcoxon + Holm + BH-FDR matched to `0.00e+00`; `0` AST `argmax`/`sort`/`linalg` in `d447_body.py`; `0` `if` statements in `_run_fth4_arm`.
2. **Narrow Surviving Facts (Zero Organ Promotion Credit):**
   - **Static Operating-Point Impossibility (`FTH-3`):** Even a 440-point fine-grid per-seed oracle static `(T, h_bar)` tops out at `0.5917–0.6083` (`minR <= 0.335`), whereas regime-adaptive points achieve `0.9735` and zero-retune `M=64 -> M=256` transfer (`0.9613`).
   - **Genuine Physical Over-Imprinting (`S4`):** `AlwaysHot`'s Day-1 failure is genuine unscripted Langevin nucleation + immature duplicate-clone interference (not a scripted loop, though mislabelled as mature-key drift — `Opus M3 / Neon m3`).

---

## 2. Verified Attribution Blockers Refuting Stage S10-B3 (`Opus B1–B3` + `Neon M1–M2`)

| Blocker | Affected Rung | Verified Live-Probe Evidence | Required Redesign for Cured S10-B4 |
|---|---|---|---|
| **Opus `B1`** | **`FTH-1`** | `step_pacemaker_onset_latch` reads only `||x_t||^2 ≡ 1.0`, making it bit-identical (`Δ = 0.0000`) to a literal `t == 0` mask; cue and action are hardcoded at `t == 0`. | Variable unknown cue onset `t_cue ~ Uniform` detected from **content resonance** (NOT `t == 0` and NOT `||x||^2`), adding `LiteralT0Mask_EP` & `CommitTickEMA` comparators. |
| **Opus `B2` / Neon `M2`** | **`FTH-2`, `FTH-4`** | `omega_pm = 2π / t_c2` hardcodes cue spacing (`±1` tick collapses to `0.20–0.24`), and `step_pacemaker_two_beat` exposes separate beat tags `(w1_t, w2_t)`. A strictly commuting **beat-tagged Abelian torus** (`||[R1(A), R2(B)]|| = 6.8e-15`) achieves `0.9472 / 0.9572` (`FTH-2`) and `0.9604` (`FTH-4`), cutting margins to `+0.0025` and `+0.0014`! | Jittered/aperiodic cue spacing without hardcoded `omega_pm = 2π/t_c2` or separate beat-index tags, plus `BeatTaggedTorus_Abelian` comparator! |
| **Opus `B3` / Neon `M1`** | **`FTH-3`, `FTH-4`** | In `FTH-3`, stateless top-1 cosine `max_m(x · k_m)` (centroids `0.710 / 0.932 / 0.999`, ZERO oscillator dynamics!) ties Endogenous (`0.9738` vs `0.9735`, `0/19/1`), AND `FTH-3` resets amplitudes between probe and main (`h_bar = 0.85` drops to `0.000` without reset). In `FTH-4`, the phase schedule `(Cold, Seq, Hot, Cold)×2` is fixed across all seeds, so **`OpenLoop_CorrectPhase_DevFit` beats Endogenous (`0.9639` vs `0.9618`, `0/16/4`)**! | Match input-bank similarity profiles across regimes so regime identity lives ONLY in internal oscillator state (no amp rewind!), AND randomize hidden phase schedules per episode in `FTH-4` against `StatelessFamiliarity_Selector` & `OpenLoop_CorrectPhase_DevFit`! |

---

## 3. Verbatim Audit Archive & Custody Verification

- Full Claude Opus 5.5 R1 review: [`reviews/OPUS_5_5_R1_REVIEW.md`](reviews/OPUS_5_5_R1_REVIEW.md)
- Full Cold-Start Neon xhigh R1 review: [`reviews/NEON_XHIGH_R1_REVIEW.md`](reviews/NEON_XHIGH_R1_REVIEW.md)
- **Disposition:** **`STAGE S10-B3 (d447) REJECTED / DIAGNOSTIC-ONLY (0/4 Confirmatory Credit)`** (`11/11` lock intact).

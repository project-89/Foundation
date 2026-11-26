# Independent Adversarial Audit: `d401_v1_s9_uncapped` (U1–U5, seeds 261–270)

**Verdict: PASS-WITH-REPAIRS, conditional on a short Round 2.** All five verdicts follow correctly from the locked analysis code, and I found no numerical errors that change any of them. Three things need repair before promotion:

- **Three blocking checks.** Their outcomes are not visible in the material, and any one could change the verdict.
- **Two design tautologies.** U2a cannot fail by construction, and the arbitration half of U2b's attribution is fixed by the design.
- **Wrong causal framing.** Several of the causal stories attached to U3, U4 and U5 don't match the data, and the most important negative result is never called out.

No new fresh-seed runs are needed for the narrowed claim at the end.

**Scope.** I had no file or shell access in this session, so this audit works only from the material you pasted. I could not recompute SHA-256s, read the per-seed run JSONs or the v1 source (`gate.py`, `organism.py`), or rerun anything. Where I say "verified", I mean I recomputed the value by hand from the per-seed lists in `results.json`, or checked that two of the documents agree. I also don't have the d398 audit itself, so I'm taking its five gap items as you stated them.

---

## 1. Preregistration, locking and provenance

**What holds up:**
- `generate_report.py` is hash-locked, so the way each verdict is computed was fixed before the runs. That is the strongest feature of this study.
- Every script hash agrees across the lock, `results.json` and the manifest.
- The lock's `n4_v1_sha256` equals the manifest entry for `runs/n4_v1.json` (`f97dfca3…`).
- The lock-time listing contains only dev runs (s101, two arms) plus n4.
- Seeds are disjoint, including the derived world seeds: the stream bandit worlds use seed+10000 (10261–10270), which doesn't collide with d393 or d398.

| # | Finding | Severity |
|---|---|---|
| P1 | **HEAD drift not disclosed.** `results.json` has `foundation_lean_integrate2_head_matches_lock: false` (43daeef → 9ffc317), and `REPORT.md` never mentions it. The organism tree hash still matches, which mitigates this. | Required text |
| P2 | **The v1 tree hash comes from `git ls-tree HEAD`, not the working tree that was actually imported.** `status --short` was checked only at lock time, and run files don't record which v1 commit they imported. Only `*.py` and `fast_lattice` entries are covered. | Required (G4) |
| P3 | **Only the latest run time is reported** (10:19:07Z). Nothing shows that the *earliest* fresh run came after 04:27:15Z. | **Blocking (G1)** |
| P4 | **n4's script hashes are never checked.** The check reads top-level keys, but n4 stores them under `provenance.*`, so it is skipped silently. Any file missing the keys also passes. "All 91 match" is really 90 checked. If the scripts changed between n4 and lock, the bit-identity check applies to older code. | **Blocking (G2)** |
| P5 | `scan_for_fresh_peeking` checks only file **names**, but its docstring says "any file mentions". | Text fix |
| P6 | "`0` diffs across 11 arrays" is a hardcoded literal, which contradicts the "zero hardcoded observed literals" claim. Two of the 11 entries (`stats`, `elapsed`) aren't arrays. | Required (G5) |
| P7 | **All provenance is local and self-attested.** Timestamps are written by the runner itself, and `PREREG_LOCK.json` was never committed or externally timestamped before the fresh runs. This can't be fixed after the fact. | Disclose |
| P8 | Thresholds were set after seeing dev s101 for d393_fixed and strict_full. That's normal, but U3's 0.90 bar sits only 0.02 below strict_full's pre-stream baseline (0.922). | Disclose |

N4 covers this much: on the strict_full config at dev seed 101, a zero-current op branch leaves v1 bit-identical, and 1255 clamped-branch calls equal the factored reads, which supports the `learn_from_reward → respond` dispatch. The `_force_op_off` path matches base v1 by reading the code, not by a test. The EP gradchecks pass, but the mixed-reward check (neg_scale = 1/3) matches no arm that was run.

## 2. Code correctness and hidden confounds

**C1 — Main confound: arms are matched in hyperparameters, not in starting state.** Each arm trains G2 and Set-A under its own router and arbitration, so the op organ **and v1** differ before any stream starts:

| Arm | G2 pre (A2) | Exact-G2 seeds | v1 registers before live stream (A3) | Set-A-Hard pre, coupled / op_off |
|---|---:|---:|---:|---|
| d393_fixed | 0.533 | 4 | 25.4 | 0.867 / 0.909 |
| mpc8_fixed / strict_fixed | 0.400 | 3 | — | — |
| ov10_fixed | 0.533 | 4 | — | — |
| d393_full | 0.723 | 7 | 21.9 | 0.942 / 0.956 |
| strict_full | 0.740 | 7 | 21.9 | 0.922 / 0.939 |

- **Trigger-rate contrasts (U1, U4) are clean.** Keys and co-occurrence counts don't depend on the actions taken, and identical slot and trigger counts at matching `min_overlap` confirm the states match.
- **G2 and Set-A outcome contrasts (U2b, U3) are confounded** by these different starting states.

**C2 — "Uncapped" applies to the streams only.** G2 and Set-A training ran with `op_max_slots = 32`, and `reset_saturation_counters()` wipes any hits from that phase. Checking that `seta_slot_bounds < 32` in every run settles it. **(Blocking, G3)**

**C3 — U2a is guaranteed by construction.**
- The standard stream does no EP update, so every trigger has at least one slot with `pos_ep = 0` (new, Set-A, or the new half of a mixed pair).
- With `mat_target = 40` that makes `g_mat = m1·m2 = 0`, hence `J_eff ≡ 0`. The measured weighted-mean J_eff is 0.000, and flips are 0/387.
- This verifies the gate's code, not its judgment.

**C4 — In A2, arbitration has no way to protect plasticity.** `run_uncapped_256_stream` calls `ep_update` directly on every trigger, and J_eff only gates the mouth current. So the "router, not arbitration" attribution for G2 protection is fixed by the design.

**C5 — The damage path is the shared readout.**
- `both_G2 = 0` in every A2 stream, and there are at most 10 mixed triggers. G2 slots are essentially never written directly.
- With `n_ch = n_out = 1`, the whole shared readout is one complex scalar W plus four mode phasors. `lr_c = 0.5` and `wd_W = 0.16` apply on every positive EP update.

**C6 — Smaller issues:**
- `mat_target` also differs between arms (0 vs 40). It has no effect under `fixed`, but it makes the fixed-arm g_mat columns definitional 1.0. That includes the U5 d393_fixed trajectory, which takes the `elif` branch.
- The report's sentence "ONLY (ov, mpc) and arb_mode vary" is therefore inaccurate.

**C7 — "G2 pre" is measured before Set-A training, not at the point where the streams fork.** It's harmless in A2 (the standard-stream ΔG2 ≈ 0), but the label is wrong.

**C8 — The flip counts are biased samples.**
- They are the **first** 40 or 24 triggers of each stream (A3: the first 8 triggered reps per cue).
- They also use a separate noise stream from `gate.evaluate`.
- In strict_full live_adv they disagree with the coupled-vs-op_off accuracy gap on every seed where the op organ had any effect:

  | Seed | Flips | Accuracy gap (coupled − op_off) |
  |---|---:|---:|
  | 261 | 0 | −0.104 |
  | 266 | 0 | −0.056 |
  | 268 | 12 | 0.000 |

- At low J_eff, flips are near-tie events that depend on the noise realization. The accuracy gap is the more robust measure.

**C9 — Set-A-Hard is built so the op organ can't learn it.**
- `[a,a,a,b]` is not Z4-additive.
- Coupled accuracy is below op_off in **all three arms before the stream starts**.
- So A3 measures how well v1 retains Set-A-Hard and whether the op organ stays out of the way. It does not measure retention of anything the op organ learned.

**C10 — Labels in A3 don't match what was run.**
- `live_v1_std` is unrewarded `respond(learn=True)`.
- The "adversarial" maturity-saturation phase is correct-label training on a non-compositional table.

**C11 — Minor:**
- Tests and ratios are computed on rates rounded to 6 decimals. This breaks two exact ties in the ov10 contrast: the true W is 15.5, not 15.0, though p ≈ 0.23 either way. It also distorts the ratios (§3).
- t-intervals on sparse rates go negative.
- `per_seed_flip_rate_or_zero` treats "no triggers" as "zero flips".
- How often the random-cue reward RNG is called may depend on v1 internals.
- The generator never checks each run's `arm`/`seed`/`op_config` against the lock (they're implied by the script hash, but checking is cheap).

**Correct as written:**
- The 4-bucket taxonomy is mutually exclusive and exhaustive.
- `expand_max_slots` draws new slot parameters from an RNG that is shared across arms, so expansion is matched.
- The checks that raise on violation hold. A run that saturated, logged an unfactored flip check, or changed v1 in A2 would have crashed and can't exist on disk. So those U1 and U3(a) items are **runtime invariants, not findings**.

## 3. Statistical verification

| Item | Recomputed | Status |
|---|---|---|
| U1: mpc8 < d393 | 10/0/0, exact p = 1/1024 = 0.000977; mean diff 0.015015 | ✓ |
| U2a | 10/0/0, p = 0.000977 | ✓ (degenerate, see C3) |
| U2b | Differences [.049, .632, .326, .007, .167, .0625, .5, .569, 0, 0]; zeros dropped, n = 8, p = 1/256 = 0.00391; mean 0.23125 | ✓ |
| U3 flips | Per-seed d393 − strict = [45, 21, 23, 43, 29, 32, 31, 11, 35, 27], all > 0, p = 0.000977 | ✓ |
| Holm | 5 × 1/1024 = 0.00488; the running maximum carries 0.00488 to the 1/256 test | ✓ (verdicts use raw p; all survive) |
| U4 | 663/163840 = 0.004047; 9/40960 = 0.00022 | ✓ |
| U4 ratio | **Exact 663/36 = 18.42×** (reported 18.395 / 18.40, computed from rounded rates). Exact conditional-Poisson 95% CI ≈ **9.6–41×**, before accounting for seed clustering (the 9 events fall 5, 3, 1 in 3 seeds). | Repair |
| mpc8 ratio | **Exact 594/12 = 49.50×** (reported 49.66×) | Repair |
| U5 | Mean 0.47222 ✓. Note the 64-vs-0 Wilcoxon compares against a **structural zero** (the slots don't exist at reps = 0), so it only says "flips > 0 in 10/10 seeds". | Reframe |
| Clopper–Pearson, 0/387 | 1 − 0.025^(1/387) = 0.0095 | ✓ |
| Bridge-cue transition | 958 + 2 cues × 24 reps × 10 seeds = 1438 | ✓ |

- **Point-rule margins:**
  - U3's FAIL holds by the point rule, but strict_full's CI [0.794, 0.939] includes 0.90.
  - U5's lower CI bound is 0.251, right at the threshold, and 3/10 seeds are below 0.25.
  - U4's CI [0.0025, 0.0056] is entirely above the ceiling, so that FAIL is robust.
- **Floor:** with n = 10, the minimum attainable one-sided p is 0.000977. "p = 0.0010" means every seed went the same way; it says nothing about effect size.
- **REPORT vs results.json:** I spot-checked about 40 values across §§1–5. They are consistent apart from the ratio rounding, the hardcoded literal, and the omitted HEAD mismatch. I could not check `results.json` against the raw run files.

## 4. Interpretation and overclaim audit

**U2 — "router protects G2".** True at 16 reps/cue, with this mechanism:
- Strict lets through about 2 adversarial positive EP writes; d393 lets through about 150.
- A better-matched router contrast backs this up: under full_local the two arms have similar G2 baselines (0.72 vs 0.74), and the exact-G2 subset goes 0.995 → 0.995 (strict) vs 0.995 → 0.551 (d393). My hand recomputation of strict_full vs d393_full ΔG2 gives 7/1/2, one-sided p ≈ 0.04 (exploratory).
- **It fails at 64 reps:** strict_full G2 drops 0.740 → 0.397, CI [−0.54, −0.15]. This is the most important negative result and the report leaves it in a table column.

**U2 — "g_mat suppresses immature mouth flips".** True by definition (C3). It isn't evidence that arbitration is good at anything.

**U3 — the proposed causes are misattributed:**
- **"G2 overwrite 0.740 → 0.199" is not a cause of U3 FAIL.** It happens during Set-A-Hard *training*, before any stream, and concerns a different task.
- That collapse is a separate, unflagged finding in all three arms (0.53 → 0.22, 0.72 → 0.30, 0.74 → 0.20). Neither the router nor arbitration prevents it.
- The A2/A3 contrast points to the shared readout: in A2, Set A never factors and G2 survives; in A3, the factored but unrepresentable block destroys it. That remains a hypothesis until a freeze-W/c ablation tests it.
- **"Crowding 62.8/64" is not established.** It moves together with rewarded conflicting learning: the standard stream reaches 57.4 registers with op_off −0.004; the adversarial stream reaches 62.8 with op_off −0.056. Register count was never manipulated, and per-seed eviction isn't reported.
- **What the data do support:** the FAIL comes mostly from v1's own Set-A-Hard degradation (op_off 0.939 → 0.883); the op organ adds −0.016. **A fully silent op organ would also fail the 0.90 bar.**
- **The protection comes from arbitration (g_v1 ≈ 0.06 on cues v1 knows), not the router.** d393_full vs d393_fixed gives 30.2 fewer flips per seed. Under full_local, strict adds nothing over d393 (0.867 vs 0.905, 1.2 vs 0.7 flips per seed).
- **Coupled failure lead (one seed only):** on seed 268, where v1 was weakest (op_off 0.715), g_v1 opened and the op organ flipped 12 times. Arbitration hands control to the op organ exactly where v1's memory has degraded.

**U4 — "18.4× jump".**
- Say 18.42× with CI ≈ 10–41×. The 16-rep rate rests on 9 events.
- The boundary lies somewhere in (16, 64] reps/cue and has not been localized. It can be localized for free: in strict arms at 64 reps every trigger is logged (at most 119 per seed, under the 250-entry log cap), and `step` is saved.
- All triggers are both_new, i.e. false factoring of random holistic cues. Whether these come from noise-carved duplicate slots or cross-cue collisions is not determined.

**U5 — "g_mat → 1 breaks at reps = 24" is imprecise:**
- At reps 24, g_mat = 0.50, not 1. The 0.25 flip threshold is crossed between reps 16 and 24 (g_mat 0.12 → 0.50, J_eff 0.15 → 0.64), well before saturation.
- "Non-decaying" was never isolated, because there was no decaying comparator.
- The defect shown is **identifiability**: none of the gates tests pair-level evidence.
  - The router factors held-out recombinations because degree is computed per slot.
  - g_mat is computed per slot.
  - g_v1 is open *by design* on cues novel to v1 (≈ 0.95).
  - The implied g_coh is ≈ 0.8 (from J_eff 1.22 ≈ 1.6 × 0.95 × g_coh).
- full_local does help partially: it moves takeover from under 8 to 16–24 reps/cue and lowers the plateau (0.44–0.47 vs 0.71 under fixed).
- The G2-interference sub-aim is uninformative, because G2 was already at ≈ 0.20 when this phase started.

**Verdict vocabulary.** U5 "PASS" means *the predicted failure happened*. No summary should read these results as "3/5 pass".

## 5. Verdict, required repairs and promotable claim

**Verdict: PASS-WITH-REPAIRS.** The preregistered verdicts stand as computed. The interpretation must be narrowed as below.

**Round 2: yes, a short verification round only.** It should confirm G1–G3 and review the addendum text. If G1 or G2 fails, the verdict becomes FAIL pending reruns. If G3 fails, claim 1 narrows to "stream-only".

### 5A. Required repairs

`generate_report.py` is hash-locked, so **don't edit it**. Add `audit_addendum_r1.py` → `REPORT_ADDENDUM_R1.md` and `addendum_r1.json`, record their hashes, and label them post-hoc.

- **G1 (blocking):** assert that the earliest fresh-run `timestamp_utc` and every fresh file mtime are later than `locked_utc`.
- **G2 (blocking):** check `n4_v1.json` `provenance.{uncapped_organ,run_s9_uncapped}_sha256` against the lock. Treat any missing embedded-hash key as a mismatch.
- **G3 (blocking):** check that the maximum `g2_slot_bounds`, `seta_slot_bounds` and `seta_hard_slot_bounds` across all 90 runs is below 32.
- **G4:** at addendum time, record `git status --short` and a hash of the working-tree `organism/` files. From now on, record the v1 HEAD in every run.
- **G5:** replace the hardcoded "0 diffs across 11 arrays" with `len(digest_diffs)/len(digest_ref)`.
- **G6:** compute ratios and tests from integer counts (18.42×, 49.50×) and add Poisson rate-ratio CIs.
- **G7:** add the pre-stream state table from §2 (C1).
- **G8 (exploratory contrasts):**
  - strict_full vs d393_full on A3 flips and accuracy, and on A2 16-rep adversarial ΔG2;
  - per-seed coupled − op_off gap;
  - a paired test of pre- vs post-stream op_off;
  - U4 trigger onset vs exposure, from the existing logs.
- **G9:** check every run's `arm`, `seed`, `cohort` and `op_config` against the lock.
- **Text fixes:**
  - Add the HEAD-drift / self-attestation disclosure (P1, P7).
  - Fix the "ONLY … vary" sentence (add `mat_target`, which has no effect under `fixed`).
  - Mark the fixed-arm g_mat values as definitional.
  - Mark A2 Set-A retention as vacuous (0 triggers).
  - In the U3 row, write "strict = 1436, fixed = 1438" instead of "1436/1438".
  - State that flip checks are first-k samples.
  - Insert the U2–U5 annotations from §4 verbatim, plus the Set-A-Hard → G2 collapse as a headline finding.

### Promotable claim block

```
DESIGN 11.371 — d401_v1_s9_uncapped (U1–U5; fresh seeds 261–270, n=10; prereg locked 2026-11-26T04:27:15Z)
Status: PROMOTED WITH QUALIFICATIONS (pending Round-2 checks G1–G3). Toy scale: op organ n_ch=1, n_out=1;
v1 = FCXP0KSL_R64_W64; one config family; local, self-attested provenance.

Established
1. Stream capacity is not binding: across 240 A2 streams with 4096-slot banks, at most 341 slots were used
   (341 > 320, consistent with d398's cap having bound). [Pre-stream training ran at 32 slots; see G3.]
2. min_partner_count is the operative router parameter. On random cues (256 × 16 reps, op-organ-only stream),
   mpc 3→8 cut the false-factoring rate from 1.51% to 0.007% (10/10 seeds, exact p=0.00098);
   min_overlap 4→10 had no detectable effect (two-sided p≈0.23).
3. At 16 reps/cue, suppressing triggers protects G2 from adversarial writes: strict router ΔG2=+0.001 vs
   d393 −0.231 (8/0/2 seeds, p=0.0039), via ~2 vs ~150 adversarial positive EP writes. G2 slots are not
   written directly (both_G2=0); the damage path is the shared readout (W, mode targets).
   This protection does NOT hold at 64 reps/cue (strict_router__full_local G2 0.740→0.397, exploratory).
4. In a non-vacuous live-v1 stream (v1 changed 10/10; bridge cues became factored, triggers 958→1438),
   full_local arbitration (g_v1≈0.06 on v1-familiar cues) prevented op-organ override:
   Set-A-Hard coupled 0.87–0.90 vs 0.35 for d393_router__fixed_J16. With the router held at d393, full vs
   fixed gave 30.9→0.7 flips/seed (p=0.00098). The strict router showed no further benefit under full_local.
5. Preregistered failures stand.
   U3 FAIL: strict_router__full_local Set-A-Hard coupled 0.867 < 0.90 (95% CI 0.79–0.94); v1 alone
   (op_off) fell 0.939→0.883, so a silent op organ would also have failed.
   U4 FAIL: strict-router false-factoring rose from 0.00022 (9 events, 3/10 seeds) to 0.00405
   (663 events, 10/10 seeds) at 64 reps/cue — 18.4× per presentation (95% ≈10–41×); boundary in (16, 64].
6. Predicted U5 failure observed: per-slot maturity cannot tell spurious recombinations from real
   compositions. Held-out recombinations of trained halves (arbitrary, non-compositional 3×3 table) were
   factored, novel to v1 (g_v1≈0.95), and inherited slot maturity; their flip rate crossed 0.25 between
   16 and 24 reps/cue (g_mat 0.12→0.50) and reached 0.47 at 64 (g_mat=1.0). full_local delayed this
   from <8 to 16–24 reps/cue relative to fixed.
7. Unpreregistered, all A3 arms: training Set-A-Hard alone dropped G2 test accuracy (0.53→0.22,
   0.72→0.30, 0.74→0.20). No router or arbitration setting prevented this sequential-task interference.

Not established
- Any arbitration effect on plasticity (A2 adversarial EP never consults J_eff, by design).
- U2a as evidence that arbitration is good at anything (J_eff≡0 by construction in the standard stream).
- v1 register crowding (62.8/64) as the cause of U3 FAIL; the G2 overwrite as a cause of U3 FAIL.
- "Non-decaying" as the specific U5 defect (no decaying comparator).
- Any G2-interference conclusion from A3 or U5 (G2 already at ≈0.20 floor).
- Generality beyond n_ch=1, this world family, this v1 config, n=10.

Qualifications
Arms are matched in hyperparameters, not in pre-stream state (G2 pre 0.40–0.74; v1 registers 21.9–25.4).
Flip counts are capped first-k samples on a separate noise stream. foundation-lean-integrate2 HEAD moved
between lock and report (43daeef→9ffc317; organism tree hash unchanged). All locks, hashes and
timestamps are local and self-attested.
```

The scientific follow-ups (common-base forking, a W/c-freeze ablation, an arbitration arm that gates plasticity, a v1-capacity manipulation, a pair-level consistency gate) belong in a new preregistration. They are not conditions for promoting this narrowed claim.
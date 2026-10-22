Write is disabled (and your instructions say read-only), so I'll deliver the review inline.

---

# Round 2 Reviewer C: false negatives in the earlier legs

Round 1 converged: the organism is a gradient flow that settles once; everything that needs the state to MOVE (explore, revise, chain, think) was exported to software. Scoring rubric for a false negative: (a) the rule-out measurement no longer holds in the current organism; (b) the reported failure traces to a bug/protocol/interaction; or (c) it was declined without ever being run on this substrate at all. Confounds are named, not asserted.

## Top 5

### 1. The triadic organ T on the living organism, without the harness carrier (W1 v0.6)
- **Tested:** `w1/PREREG_W1.md:22-31`; `w1/organism_w1.py:56-109`. Energy term `H_T = -Re Σ_{i∈L, j<k∈P} T_ijk conj(w_i) w_j w_k`; T learned by EP contrast of triple moments; G2 = (f1+f2) mod 4 is literally phase addition. **This is Round 1's five-of-six "phase multiplication / cubic coupling" proposal already built.**
- **Judged failing:** `w1/ERRATA.md:17-22`, `w1/PREREG_W1.md:103`. G2 held-out under reward "AT chance (mean 0.27)". Under supervision, the noise-free decode is 1.0.
- **Confound:** (i) the hidden population was reduced to one silenced pair in `v06-organ` (`w1/gate_w1.py:58`), stripping the WTA that R5-type arbitration needs; (ii) the organ was never run with the re-entrant beat (`v15/DESIGN.md:1019-1028`), so Round 1's closed-loop requirement was absent; (iii) heterosynaptic pruning κ_T=0.04 is a global surrogate for the "eligibility gate" Round 1 asks for — a per-triad eligibility trace tied to the ROUTED register was never built. The unused `NonorthogonalAddressedLearning.lean:30` and `CenteredEPRefinesTwoSlotProtectedUpdate.lean` instruments (`PRIOR_ART_W1_POSTREG.md:51,54`) would already quantify this.
- **Re-test on `gate_life.py`:** `--variant triad-only-lv` composing the W1 triad onto v15's living substrate (keep H bistable; add T; re-entrant beat on; all learning reward-only). Measure G2 held-out, chain direct-no-hop, R5 per-cue. Prediction: G2 held-out ≥ 0.60 on ≥ 6/8 seeds and chain direct ≥ 0.6 on ≥ 6/8 seeds, with R1-R4 non-regressed.

### 2. T depression on failure (`rho_T`), under reward-gated local segregation
- **Tested:** `w1/learners_w1.py:20-24,120-124`; `w1/PREREG_W1.md:46`. "T depression on failure passes R5 but wrecks everything else (the shared carrier), so it is off."
- **Judged failing** on dev seed 101: other rules moved 0.29-0.49; G1 fell 0.85 → 0.03-0.30; A-after-B 0.56 → 0.09-0.34 (`PRIOR_ART_W1_POSTREG.md:75`).
- **Confound:** the depression was global over T, not gated to the routed register's active triads. Round 1 Opus-4-8 ("error → temperature on the routed register") and Fable-5-1 ("scale EP nudge by contrast magnitude") propose the local version. The cited reason (`RetentionPlasticity.lean`, qualitative) is correct for an unsegregated T but silent on a segregation-gated T. The segregation infrastructure now exists (register authority; identity gates; `V014i/j/pk/qk` contested-memory shields in `v14/DESIGN.md:342-526`).
- **Re-test:** re-enable `rho_T` masked by the active register's EP support (eligibility mask over triads whose row L lies in that register's output map), κ_T=0.04. Compare R5 flip, G1, A-after-B with and without the mask. Prediction: masked ρ_T restores R5 without the G1 / A-after-B collapse.

### 3. K_successor coupling on the oscillator substrate (parent repo exp93, exp112)
- **Tested in parent repo:** `journal/theory/2026-02-13-exp112-word-k-successor.md` (compositional generalization +0.319 subject, +0.335 object; 93% NN structural overlap vs 44% chance); `journal/2026-01-05-exp93-gauntlet-konly-k-successor-validation-report.md` (pre/post delayed recall ≈ 455×, multi-token chained recall ≈ 1380×, scale-out token accuracy 1.0 on n=50).
- **Judged** "declined for this run" (`PRIOR_ART_W1_POSTREG.md:55,86`): "would need re-derivation, not transplant." Never re-derived.
- **Confound:** declined by procedural caution, not by data on this substrate. Chaining has been the leading Gate failure for every v09-v14 leg. Two Foundation files, `DelayedSuccessorEligibility.lean` and `RewardCreditAlignment.lean`, were flagged as never-opened in `PRIOR_ART_W1_POSTREG.md:94` — the Lean side is also unexamined. The exp93 report (section 6) also records that successor steering was effectively invisible until internal-drive coupling was turned on, so prior oscillator attempts without that step would have null-looked.
- **Re-test:** add a per-register `K_succ[r]` drive to h-units during a short post-settle "thinking phase" (future-edge mask, ~10 steps, strength ~5, per exp93 §4). On the chain world (`v15/gate_life.py` phase C), measure x → a(o(x)) with no hop. Prediction (Round 1 Opus-4-6/Fable-5-1): chain direct ≥ 0.6 across seeds, G1/G2 non-regressed. Falsifier: chain stays at phase-A' level, or thinking phase steals R4 budget.

### 4. Structural growth of hidden registers under softer inhibition (v09 D2/D5, confounded)
- **Tested:** `v09/DESIGN.md:52-110`. "Growth fires in almost every run and reaches the 16-module cap... adding registers hurts."
- **Confound:** a single λ=4 (hard WTA) and a single trigger (false-novel on one presentation). Round 1 (Fable-5-1, Fable-5, Opus-4-7) says the right growth is "32 units under global k-winners inhibition, k ~ 4" or λ ~ 1.5 so H can hold sparse combinations. v09 D1b/D2b/D2c already measured that body construction depends on module count AND that inhibition sums over dormant modules — i.e. the test as-run cannot cleanly isolate growth from inhibition change.
- **Re-test:** on `gate_life.py` with λ reduced to 1.5-2.0 and k-winners-in-H inhibition (one scalar switch in `test_minimal_scaffold.episode`); re-run D5 with a stronger collision trigger (two-failed-novel-read, per v09 D6 strike2) + capacity + similar14. Prediction: A24 > 0.70 on a majority of seeds AND R4 non-regressed. Falsifier: A24 unchanged, or R5 regressions ≥ 0.1.

### 5. The stimulus-identity reopen gate (v10 D38-D41) under adaptation
- **Tested:** `v10/DESIGN.md:213-269`. "In a stable world [the gate] reopens committed memories ~106× per run... churn loop: reopen, uncommitted, failures, recommit, reopen." G2 regression 0.898 → ~0.83.
- **Confound:** the gate had no SLOW variable to limit its own firing. Round 1 (both Fables) proposes per-H adaptation `da_i/dt = (|w_i|² - a_i)/τ_a`, `μ_eff → μ - κ a_i`, so engaged registers fatigue and release instead of the gate firing on every ambiguous match. V010s' CUSUM solved the SYMPTOM (0 reopens, G2 back to 0.898) but gave R5 only 3/8 — the control variable (threshold vs integrated evidence) was mis-chosen; adaptation is the physics the control was trying to be.
- **Re-test:** add adaptation (τ_a ≈ 300·dt, κ ≈ 0.5) to h-units, re-enable V010e's stimulus-identity gate (no CUSUM); run `gate_life.py` R2/R4/G2/R5. Prediction: stable-world reopen rate small because incumbents fatigue; R5 ≥ 5/8 because fatigued incumbents let supersedes take. Falsifier: fatigue cuts R2/R4.

## Verification
For each re-test: run `v15/gate_life.py --seeds 101-108 --teach bandit --parts life,controls,G1,G2,chain --variant <name>`, compare the headline row (R1-R6, A12, A24, G1, G2) to the baseline audit in `v15/DESIGN.md` §11.39. A candidate is confirmed as a false negative only if the full headline row non-regresses outside noise.

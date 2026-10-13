# Nursery organism v0.12: registered run (pre-registration)

**Status:** frozen before the registered run (Michael 2026-10-13: register; R1 and R3 definitions below).

- **Predecessor:** v0.11 (Work lmw2-f5b6436b; Review ec7a8df0 PASS; Decision eb79f978, narrowed grant). PRIMARY
  R1–R4 passed on 5/5 seeds, but the Gate's first sentence was NOT earned. The Decision named what is missing:
  1. the R2 answer-leak and R4 carrier-ablation must-fail controls;
  2. an R1 that an untrained organism cannot pass;
  3. a per-cue R4;
  4. an R3 that can fail;
  5. the seed-61 false reopen (cue 3 destroyed by a similar new B cue);
  6. gating of the EP write settles.
- **Dev record:** `../v12/DESIGN.md` (D63–D75).

## Candidate (`gate_v012.py`, `learners_v012_dev.V012e`)

The v0.11 organism (V011d, via the hooked dev chain, verified bit-identical) plus three changes, each from a traced
failure:

1. **Gated write settles** (Review P2-3). The EP write settles disconnect every non-engaged register, as the engaged
   reads already did. A wrapper on `learners_2s.langevin` acts only on settles marked `gate_writes`; V011d is
   bit-identical with it installed.
2. **Group-identity test before an evidence-gated reopen** (D63/D72/D73).
   - The failing presentations of the current evidence run must match the memory's own-stimulus centroid no worse
     than a one-sided bound: the LEAVE-ONE-OUT own mean − z_α·σ_own/√k, at the gate's own α.
   - A failed test DEFERS the reopen; evidence keeps accumulating.
   - D74 disclosure: against a genuinely similar new stimulus (overlap ≈ 0.60 vs own 0.67), the unbiased test cannot
     separate within 2–3 failures. It protects only statistically. The biased version that "protected" seed 61 also
     blocked 3/21 genuine revisions and was rejected.
3. **Confirmed-only prototype familiarity** (D69/D70; the K_MIN rule, "no single observation counts"):
   - observations join a prototype only at ≥ θ*; a full table replaces its oldest one-member prototype or drops the
     observation (it no longer forces absorption at any match);
   - only prototypes with ≥ 2 members enter the familiarity read, θ_fam and the identity read/threshold.

   This closed the sleep-time forgetting channel under interference (dev 102: 89.8% → 98.6%).

## Suites

Every A/B quantity is POOLED over the 5 registered evaluation draws.

| suite | what it does |
|---|---|
| bandit, ladder, G1, G2, chain, r1 | as v0.11 |
| **leak** (R2 control) | Training and answering go through a world view whose answer table is corrupted (each rule +1 mod 4). Rewards and scoring are true. |
| **carrier** (R4 control) | After A then B, a 2×2 ablation: A's registers (committed at the end of A) × the slow store (dense + rule organs reset to pre-A). Plus an irrelevant-blocks control (as many of B's registers). |
| **r1x** (R1) | The cue is clamped for one settle, then the clamp is RELEASED and the body free-runs. The cue is decoded from the unclamped units (4-fold nearest centroid, 200-permutation shuffled-cue null), for the trained organism (after A) and the same organism untrained. |
| **r3x** (R3 under interference) | After A, the delay is DISTRACTOR experience: per_cue × \|A\| episodes of novel random cue patterns, masked like real cues, random 25% reward, plasticity on. Then 3 maintenance sleeps, SAVE / TERMINATE / FRESH-PROCESS restart, retest A. Controls: maintenance disabled (the state before the sleeps), pre-learning checkpoint, memory reset. |
| **r3i** | the v0.11 idle protocol (2000 idle steps + 1 sleep; fresh-process restart), pooled |

## Arms

| Arm | Roles | Suites |
|---|---|---|
| v012-candidate | native, shuffled, frozen | all (the new suites native only) |
| v011-candidate (V011d, paired) | native | bandit, G2, chain, r3x, carrier |
| v012-no-identity-check | native | bandit, r3x |
| v012-no-write-gating | native | bandit, G2 |
| v012-one-mismatch (α = 1, no identity check) | native | bandit |
| v012-no-hop | native | chain |
| v012-no-proto-hygiene | native | r3x |
| twin-rule, kv-equal-bytes | as v0.11 | bandit, ladder, G1, G2 |

- **Seeds 71–75 are fresh.** Registered runs have used 1–5, 11–15, 21–25, 31–35, 41–45, 51–55 and 61–65. Dev used
  101–116, plus the spent 51–55 and 61–65; smoke uses 201.
- `per_cue` 96; W1 unchanged.

## Criteria (`analyze_v012.py`)

Every rung must pass on ALL 5 seeds.

**PRIMARY = R1 ∧ R2 ∧ R3 ∧ R4** (the Gate's first sentence, with the Gate's must-fail controls).

Michael's choices (2026-10-13):
- **R1 = released clamp + learned gain.** The v0.11 within-settle R1 is descriptive: it passes untrained.
- **R3 = interference AND idle.** Both must retain ≥ 90%.

| Token | Pass condition |
|---|---|
| R1 | r1x trained: p ≤ 0.05 and acc ≥ chance + 0.15, AND trained − untrained ≥ 0.10 (the adaptation must vanish when plasticity is ablated) |
| R2 | A ≥ 0.70 and ≥ +0.20 over frozen and shuffled; answer-leak \|A_native − A_corrupt\| ≤ 0.05 |
| R3 | r3x retains ≥ 90% of the post-learning gain after a fresh-process restart; its pre-learning and memory-reset controls retain < 50%; r3i also retains ≥ 90% |
| R4 | B ≥ 0.70 and ≥ +0.20 over frozen and shuffled; A keeps ≥ 80% of its gain; PER CUE, no A cue drops ≥ 0.25 from after-A to after-B; the full carrier ablation leaves A < 50% of its gain |
| R5, R5_SLEEP, R6, ROBUST_G2, GEN_G1/G2, HOP_CAUSES_R6 | as v0.11 |
| IDENTITY_CHECK_PROTECTS_UNDER_INTERFERENCE | mean r3x retained − no-identity-check ≥ +0.05 |
| PROTO_HYGIENE_PROTECTS_UNDER_INTERFERENCE | mean r3x retained − no-proto-hygiene ≥ +0.03 |
| EVIDENCE_GATE_PROTECTS_RETENTION | mean gain_kept − one-mismatch ≥ +0.05 |

- **Descriptive:**
  - v011 paired (r3x, carrier, gain_kept, per-cue drop, G2);
  - no-write-gating (B, gain_kept, G2);
  - the carrier single ablations and the irrelevant-blocks control;
  - r3x maintenance disabled (Michael 2026-10-12: descriptive; memory is structural);
  - r1 (within-settle) and r1x untrained;
  - counters.
- **Not citable:** W1's unguarded GEN_G2_BEATS_DIGITAL.

## Stated prior (written so it can be wrong)

| Criterion | P(pass) | Dev basis |
|---|---|---|
| R1 | 0.85 | D66 4/4: adaptation gain +0.19…+0.44, p = 0.005; weakest seed trained 0.646 |
| R2 | 0.95 | A ≈ 0.99 vs frozen/shuffled ≈ 0.2; leak effect exactly 0 on 4/4 |
| R3 | 0.85 | r3x 0.971–0.993 (D66, 4/4) and 0.986–0.987 (D70); r3i 1.0 (v0.11) |
| R4 | 0.85 | D71 21/21 (gain kept min 0.823; per-cue worst 0.167); carrier full ablation −0.03…0.08 (4/4) |
| **PRIMARY** | **0.60** | joint |
| R5 (robust) | 0.75 | D71 20/21 (112: split revision, D68) |
| R5_SLEEP | 0.75 | D71 20/21 |
| R6 | 0.90 | D75 8/8 (0.958–1.0) |
| ROBUST_G2 | 0.80 | D75 min 0.819 over 8 |
| GEN_G1 / GEN_G2 | 0.90 / 0.90 | as v0.11 |
| HOP_CAUSES_R6 | 0.75 | v0.11 5/5 |
| IDENTITY_CHECK_PROTECTS_UNDER_INTERFERENCE | 0.20 | Expected NULL. The distractor-time loss was the prototype channel (D69), not reopens. D74: the unbiased check cannot stop a similar-stimulus misroute within budget. Smoke diff 0.0. |
| PROTO_HYGIENE_PROTECTS_UNDER_INTERFERENCE | 0.50 | D70 seed 102 +0.088, seed 101 +0.002; smoke +0.032 |
| EVIDENCE_GATE_PROTECTS_RETENTION | 0.45 | v0.11 registered +0.054 (thin) |

## Disclosures

1. **Design selection.**
   - Selected on dev seeds 101–116 and on the SPENT seeds 61–65 (v0.11's registered seeds; the seed-61 failure
     appeared only there).
   - Chain V012a → V012e. Each step followed a traced failure (D63–D74). Every step is recorded, including the
     rejected biased test (V012b/c/d).
2. **Code of record:** the files at the registration commit.
   - `learners_v012_dev.py`, `learners_v011_dev.py`, `learners_v010_dev.py`, `gate_v012.py`, `analyze_v012.py`,
     `suites_v012.py`, `suites_v011.py` (r1), `r3_restart_eval_v012.py`.
   - The write-gating wrapper patches `learners_2s.langevin` at import; it is inert for unmarked settles.
3. **New suites are new protocol.** leak, carrier, r1x, r3x and r3i were written in this leg and validated on dev seeds
   only. Their parameters are hand-set:
   - distractor volume = A volume; reward 25%; 3 sleeps;
   - r1x free-run length = one query settle;
   - the 0.10 adaptation margin;
   - carrier = "committed at the end of A".
4. **The identity test's limit** (D74). It is unbiased but statistically weak against genuinely similar new stimuli
   within 2–3 failures. Per-cue R4 is the honest guard.
5. **Hand-set:** α = 0.01, K_MIN = 2, everything in item 3, and every v0.11 constant.
   **Derived:** C_τ, θ_join, θ_merge, θ*, ρ*(N_eff), θ_fam, and z_α (from α).
6. **Physical vs digital.**
   - The identity test and the prototype table are learner-side digital scaffolds.
   - Write gating is physically motivated (shunting inhibition).
   - The substrate ledger now counts 12 digital scaffolds (the identity test added).
7. **Runtime.** Dev used pyenv Python 3.11. The registered run uses the pinned runtime.
8. **Statistics.** All-seed rungs on 5 seeds bound per-seed failure rates only coarsely.

9. **Smoke.**
   - Seed 201 at `per_cue` 8, all arms, harness → analysis: EXIT 0.
   - Pinned runtime at `per_cue` 3 (candidate, v011, no-identity-check, no-proto-hygiene; restart suites): exit 0. Every
     arm's learner restarted in a fresh process.

## Claim ceiling

Rung 0 development evidence, bounded to this organism, W1's Fourier codes, its suites (including the new interference,
answer-leak, carrier-ablation and released-clamp suites), the pooled 5-draw evaluation and these splits. No capability,
growth, substrate-advantage, physical-law or hardware claim.

A PRIMARY pass would support exactly this: on five fresh W1 seeds this organism:
- carries cue information in its internal state after input removal, and does so because of what it learned (R1);
- learns from reward without using any answer channel (R2);
- retains what it learned across interfering experience, maintenance sleeps and a fresh-process restart from its own
  serialized state (R3);
- learns a second cue family while keeping ≥ 80% of the first family's gain and every first-family cue, with that
  retention carried by identified carriers whose ablation removes it (R4).

**Hypothesis links:**
- **LMHYP-0009 (primary)**
- **LMHYP-0010**
- **LMHYP-0012**

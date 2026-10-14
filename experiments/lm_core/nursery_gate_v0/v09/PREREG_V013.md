# Nursery organism v0.13: registered run (pre-registration)

**Status:** frozen before the registered run (Michael 2026-10-14: register; R1 and R3 definitions below).

- **Predecessor:** v0.12 (Work lmw2-e8c7e94a; Review 4ef1dcb5 PASS; Decision 49644a30, complete, narrowed grant).
  PRIMARY failed on R3: seed 73 kept 0.836 of A under interference. The Gate's first sentence was not earned.
- **The Decision's next-leg inputs:**
  1. repair the sleep path;
  2. R3 over many distractor draws;
  3. R1 with a shuffled-reward comparator;
  4. a leak positive control;
  5. a matched union-irrelevant carrier control;
  6. the identity check on a genuinely similar stimulus;
  7. seed-level token criteria.
- **Dev record:** `../v13/DESIGN.md` (D76–D83).

## Candidate (`gate_v013.py`, `learners_v013_dev.V013d`)

The v0.12 organism (V012e) plus two changes to the sleep path, each from the v0.12 Review's traced failure:

1. **Committed-memory sleep acceptance** (canon: `RegularizedProtectedInnovation.lean`, protected readouts are
   preserved).
   - The dense organ's cold commit keeps its rule (accept iff the slow store's accuracy does not fall).
   - It is now validated on the committed memories' own rewarded presentations (≤ 8 per committed register, with the
     remembered action), not on the recent-experience archive, which distractor experience flushes.
   - With no committed memory, the archive is used as before.
2. **Coherent-prototype familiarity.**
   - v0.9.2's data-driven θ_fam = ½(median member match + max different-action pair overlap) is computed over COHERENT
     prototypes only: ≥ K_MIN members whose mean leave-one-out member match reaches θ_join(n), the L1-law
     same-stimulus boundary. Non-coherent prototypes are never familiar.
   - Chance agglomerations of unrelated observations do not cohere, so they cannot inflate θ_fam.
   - In normal learning every prototype coheres (G2 is unchanged from v0.12).

Dev: R3 over 6 distractor draws gives 0/30 failing draws (worst 0.985), against v0.12's 2/36. G2 0.806–0.910
(= v0.12). Rejected alternatives are recorded:
- V013b (fixed θ_join familiarity): G2 0.667;
- V013c (local margins): G2 0.757.

## Suites

Every A/B quantity is POOLED over the 5 registered evaluation draws.

| suite | what it does |
|---|---|
| bandit, ladder, G1, G2, chain, r1 (within-settle; descriptive) | as v0.11/v0.12 |
| **r1y** | The cue is clamped for one settle, released, and the body free-runs. The cue is decoded from the unclamped units (4-fold nearest centroid vs a 100-permutation shuffled-cue null), pooled over 5 noise draws, for the trained, untrained, shuffled-reward-trained and causally CUT (sensory→body couplings and dense organ removed) organisms. |
| **leak13** | The corrupted answer table, with POSITIVE controls: leak-at-answer and leak-at-training learners. |
| **r3x13** | Interference over 3 distractor draws (keys 21–23) from the same trained state. Each draw: per_cue × \|A\| novel masked random patterns, random 25% reward, plasticity on; then 3 sleeps; then save / terminate / FRESH-PROCESS restart. Controls: pre-learning checkpoint, memory reset; maintenance-disabled per draw (descriptive). |
| **carrier13** | 2×2 of A's registers × slow store, plus the MATCHED union-irrelevant arm (as many of B's registers as A has, plus the slow store). |
| **r3i** | the idle protocol (descriptive: it cannot fail by decay) |
| **similar** (ρ = 0.8) | Six new cues, each a perturbed copy of an A cue with a different answer. Descriptive: the pattern-separation limit. |

## Arms

| Arm | Roles | Suites |
|---|---|---|
| v013-candidate | native, shuffled, frozen | all (the new suites native only) |
| v012-candidate (V012e, paired) | native | bandit, G2, chain, r3x13, carrier13 |
| v013-no-committed-acceptance | native | r3x13 |
| v013-no-coherent-familiarity (= V013a) | native | r3x13, G2 |
| v013-no-identity-check | native | bandit, r3x13 |
| v013-one-mismatch (α = 1, no identity check) | native | bandit |
| v013-no-hop | native | chain |
| v013-no-write-gating | native | bandit, G2 |
| twin-rule, kv-equal-bytes | as before | bandit, ladder, G1, G2 |

- **Seeds 81–85 are fresh.** Registered runs have used 1–5, 11–15, 21–25, 31–35, 41–45, 51–55, 61–65 and 71–75. Dev
  used 101–116 and the spent 51–55, 61–65 and 73; smoke used 201.
- `per_cue` 96; W1 unchanged.

## Criteria (`analyze_v013.py`)

Every rung must pass on ALL 5 seeds.

**PRIMARY = R1 ∧ R2 ∧ R3 ∧ R4.**

Michael's choices (2026-10-14):
- **R1 = within-episode cue information + causal cut.** Trained vs shuffled is descriptive.
- **R3 = every one of the 3 distractor draws ≥ 90%.**

| Token | Pass condition |
|---|---|
| R1 | r1y trained ≥ chance + 0.15 with every draw's p ≤ 0.05, AND the causal cut ≤ chance + 0.10 |
| R2 | A ≥ 0.70 and ≥ +0.20 over frozen and shuffled; candidate \|leak effect\| ≤ 0.05 AND both positive controls ≥ 0.30 |
| R3 | EVERY one of 3 distractor draws retains ≥ 90% after a fresh-process restart; the pre-learning and memory-reset controls < 50% |
| R4 | B ≥ 0.70 and ≥ +0.20 over frozen and shuffled; A keeps ≥ 80%; no A cue drops ≥ 0.25; the A-union ablation keeps < 50% AND the matched irrelevant union keeps ≥ 50% |
| R5, R5_SLEEP, R6, ROBUST_G2, GEN_G1/G2, HOP_CAUSES_R6 | as v0.11/v0.12 |
| COMMITTED_ACCEPTANCE_PROTECTS | r3x13 worst draw, candidate − no-committed-acceptance: positive on ≥ 4/5 seeds AND mean ≥ +0.03 |
| COHERENT_FAMILIARITY_PROTECTS | r3x13 worst draw, candidate − no-coherent-familiarity: positive on ≥ 4/5 seeds AND mean ≥ +0.03 |
| EVIDENCE_GATE_PROTECTS_RETENTION | gain kept, candidate − one-mismatch: positive on ≥ 4/5 seeds AND mean ≥ +0.05 |

- **R1 claims within-episode cue information in the state, with a causal channel.** It does NOT claim learned content:
  the v0.12 Review showed shuffled-reward organisms decode as well. Trained vs untrained vs shuffled is descriptive.
- **Descriptive:**
  - v012 paired;
  - the identity-check and write-gating ablations;
  - similar;
  - r3i;
  - maintenance-disabled;
  - r1 within-settle;
  - counters.

## Stated prior

| Criterion | P(pass) | Dev basis |
|---|---|---|
| R1 | 0.92 | D83 4/4: trained 0.744–0.972 (bar 0.317); cut 0.144–0.183 (bar ≤ 0.267) |
| R2 | 0.93 | A ≈ 0.99; candidate leak 0 by construction; positive controls 0.66–0.999 (bar 0.30) |
| R3 | 0.85 | D80 30/30 draws ≥ 0.985; D83 12/12 draws ≥ 0.996 (fresh process) |
| R4 | 0.85 | D81 21/21 (gain kept ≥ 0.877; per-cue ≤ 0.142); carrier union −0.007…0.079 vs irrelevant union 0.95–0.97 (4/4) |
| **PRIMARY** | **0.65** | joint |
| R5 (robust) | 0.85 | D81 21/21 |
| R5_SLEEP | 0.75 | D81 20/21 (106 exactly at 0.25) |
| R6 | 0.90 | D82 8/8 |
| ROBUST_G2 | 0.80 | D80 min 0.806 over 8 |
| GEN_G1 / GEN_G2 | 0.90 / 0.90 | as v0.12 |
| HOP_CAUSES_R6 | 0.75 | v0.12 5/5 |
| COMMITTED_ACCEPTANCE_PROTECTS | 0.25 | Seed-level: the archive-validated ablation fails only on vulnerable draws (v0.12: 2/36). With the candidate near 1.0, most seeds give a ~0 difference, so "positive on ≥ 4/5" is unlikely. |
| COHERENT_FAMILIARITY_PROTECTS | 0.25 | The same argument; the ablation (= V013a) failed 1/36 draws in dev |
| EVIDENCE_GATE_PROTECTS_RETENTION | 0.75 | v0.12 +0.171, positive on 5/5 seeds |

**Expected-negative descriptive (stated so it can be checked):** in `similar` (ρ = 0.8) an A cue is overwritten (worst
drop ≈ 1.0) on most seeds. This is the pattern-separation limit (D83), not part of PRIMARY.

## Disclosures

1. **Design selection.**
   - Selected on dev 101–116 and the SPENT seeds 61–65 and 73 (disclosed).
   - Chain V013a → V013d. Each step followed a traced failure (D76, D75, D79/D80), and the rejected variants are
     recorded.
2. **Code of record:** the files at the registration commit.
   - `learners_v013_dev.py`, `learners_v012_dev.py`, `learners_v011_dev.py`, `learners_v010_dev.py`;
   - `ablations_v013.py`, `gate_v013.py`, `analyze_v013.py`;
   - `suites_v013.py`, `suites_v012.py`, `suites_v011.py`, `r3_restart_eval_v012.py`.
3. **Hand-set:**
   - distractor volume = A volume; reward 25%; 3 sleeps; 3 distractor draws;
   - PROT_KEEP = 8;
   - r1y: 5 draws, 100 permutations, chance + 0.15 / + 0.10;
   - leak positive-control bar 0.30;
   - similar ρ = 0.8;
   - every v0.12 constant.

   **Derived:** θ_join (coherence and familiarity), θ_fam, C_τ, θ_merge, θ*, ρ*(N_eff), z_α.
4. **Physical vs digital.** Committed-memory acceptance and coherence checks are learner-side digital scaffolds. That
   makes 14 in the substrate ledger.
5. **Runtime.** Dev used Python 3.11. The registered run uses the pinned runtime.
6. **Statistics.** All-seed rungs on 5 seeds bound per-seed failure rates only coarsely.

7. **Known limit.** Genuinely similar new stimuli (code overlap 0.8, different answer) overwrite the old memory (D83).
   No similar-stimulus retention claim is made.
8. **Smoke.** Full harness → analysis at `per_cue` 3, seed 201, on the pinned runtime (all arms, including the fresh-
   process restarts of module-level ablation classes).

## Claim ceiling

Rung 0 development evidence, bounded to this organism, W1's Fourier codes, its suites, the pooled evaluation and these
splits. No capability, growth, substrate-advantage, physical-law or hardware claim.

**Hypothesis links:**
- **LMHYP-0009 (primary)**
- **LMHYP-0010**
- **LMHYP-0012**

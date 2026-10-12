# Nursery organism v0.10: registered run (pre-registration)

**Status:** frozen before the registered run.

- **Predecessor:** v0.9.2 (Work lmw2-2d521353; Review b234fb1d PASS; Decision 3673ac70, narrowed grant).
  PRIMARY passed with G2 ≥ 0.75 on 5/5 (min 0.750, a one-trial margin; mean 0.871). **R4–R6 failed** and A24 was 0.50.
- **Dev record:** `../v10/DESIGN.md` (D33–D53, the substrate ledger, the canon map).
- **Formal (dev, not imported):** `Foundation/Rung0_Substrate/EvidenceGatedRevision.lean`, kernel-checked, standard
  axioms. It proves the reset-CUSUM run-counter identity, liveness (opens within k = ⌈log(1/α)/log(1/ε)⌉ trials of a
  genuine change), product-measure safety εᵏ ≤ α per window, the canon one-mismatch gate as the k = 1 case, a barrier
  correspondence conditional on the canon's external Kramers receipt, and the unanimous-verification bound.

## Candidate (`gate_v010.py`, `learners_v010.V010z4`)

`learners_v010.py` is a **byte-identical frozen copy** of the dev chain `learners_v010_dev.py`
(sha256 prefix 963c4ac417fb8299 at freeze). The v0.9.2 body, dense EP memorizer, rule organ, familiarity arbitration
and sleep are unchanged. It adds three groups of mechanisms.

**R5 revision**
- **Evidence gate.** A committed memory reopens only when a reset-CUSUM of failures of ITS OWN remembered action
  reaches log(1/α), α = 0.01. The increment is log(1/ε), with ε the memory's own Laplace failure rate FROZEN at the
  start of each failure run. A reward for a different action is change evidence; a reward for the remembered action
  resets the statistic.
- **Revising.** Elimination (a failed action is never retried), then supersede on the first success:
  - verified CLEAR-AND-REWRITE (all `reps` settles on the current and up to 3 remembered presentations of the stimulus
    decode the new action; ≤ 8 writes);
  - key inheritance from those presentations;
  - authority;
  - retirement of stale same-stimulus memories.
- **Integrated authority read.** The superseding memory is read through the same `reps` settles that verified it.
- **Per-identity surprise CUSUM.** For stimuli whose old answer lives only in the dense organ: rewards contradicting a
  mature stimulus identity accumulate the same evidence statistic.

**R4 cumulative learning**
- **Familiar CLS read.** A committed register answers its own familiar stimuli (integrated read; capture at the L1-law
  own/other boundary θ_join(n)).
- **Merge at commit.** Duplicate memories merge at a key-vs-key boundary: the midpoint of the L1-law same-stimulus key
  overlap S(n₁)S(n₂)/S(∞)² and the organism's measured different-stimulus tail (the max key overlap between memories
  with different answers).
- **Canon elimination** for registers in formation.

**R6 chaining**
- A guarded output-to-cue re-addressing hop: an unfamiliar cue whose recalled output pattern is familiar is answered by
  reading that pattern.

## Arms

| Arm | Roles | Purpose |
|---|---|---|
| v010-candidate | native, shuffled, frozen | the candidate (controls for R2/R4/R5/GEN) |
| v092-candidate | native | the registered predecessor, paired (G1/G2 non-inferiority; descriptive R-quantities) |
| v010-one-mismatch | native | ablation: the candidate with α = 1, so every single observation acts (the canon one-mismatch gate) |
| twin-rule, kv-equal-bytes | as v0.9.2 | descriptive references |

- **Seeds 51–55 are fresh.** Registered runs have used 1–5, 11–15, 21–25, 31–35 and 41–45. Dev used 101–116, with
  smoke seed 201.
- **W1 and every suite are unchanged:** bandit (A, B, revision), ladder (A12, A24), G1, G2, chain; `per_cue` 96.

## Criteria (`analyze_v010.py`; W1's `analyze_w1` unchanged)

**PRIMARY = R4 AND R5 AND R6** (each on ALL 5 seeds).

| Token | Pass condition |
|---|---|
| R4 | B ≥ 0.70 and ≥ +0.20 over frozen and shuffled; A_after_B − A_pre ≥ 0.80 × (A_after_A − A_pre) |
| R5 | the changed cue's new rule ≥ 0.70 after 10 episodes; the other cues move < 0.10; the new rule ≥ 0.70 after delay + byte-exact restore; the FROZEN control's new rule < 0.70 |
| R6 | chained x → a ≥ 0.50 and ≥ +0.15 over A-only and B-only |
| R2_ALL | A ≥ 0.70 and ≥ +0.20 over frozen and shuffled, all seeds |
| ROBUST_G2 | G2 ≥ 0.75 on ALL 5 seeds (the v0.9.2 floor) |
| G2_NONINFERIOR_V092 | mean over seeds of (G2 − v092-candidate G2) ≥ −0.05 (paired) |
| GEN_G1, GEN_G2 | `analyze_w1` (≥ 4/5) |
| EVIDENCE_GATE_PROTECTS_G2 | mean over seeds of (G2 − v010-one-mismatch G2) ≥ +0.02 (paired) |
| EVIDENCE_GATE_PROTECTS_RETENTION | mean over seeds of (gain_kept − v010-one-mismatch gain_kept) ≥ +0.05 (paired; gain_kept = (A_after_B − A_pre)/(A_after_A − A_pre)) |

**Descriptive:**
- v092-candidate paired: G1, G2, A, B, A_after_B, revision, chain and its R6;
- the ablation's quantities;
- the v0.10 event counters per suite and job (reopens in the stable G1/G2 worlds; grants, merges, eliminations);
- ladder A12/A24; twin-rule and KV G1/G2; every arm's means.

**Not citable:** W1's unguarded GEN_G2_BEATS_DIGITAL (removed from every arm's summary, as in v0.9.2).

## Stated prior (dev 101–108 and 109–116; written so it can be wrong)

| Criterion | P(pass) | Dev basis |
|---|---|---|
| R4 (all 5) | 0.70 | 16/16 seeds. B min 0.951; A kept min 0.845 (two seeds 0.845/0.848, near 0.80). D54 controls (dev 101–104): frozen B 0.19–0.28, shuffled B 0.12–0.42, so the B margin is ≥ 0.53. |
| R5 (all 5) | 0.70 | 16/16 with V010z4, but one seed (110) was used post hoc to find the frozen-ε / other-action-reward fix. V010z3 was 15/16. |
| R6 (all 5) | 0.85 | 12/12 seeds; chained min 0.75 vs controls ≤ 0.375 |
| **PRIMARY** | **0.45** | joint, with positive correlation assumed |
| R2_ALL | 0.90 | A min 0.903 over 16 seeds. D54: frozen A 0.20–0.24, shuffled A 0.15–0.21. Frozen revision 0.13–0.33 (< 0.70 as R5 requires). |
| ROBUST_G2 | 0.85 | G2 min 0.826 over 16 seeds (mean 0.881) |
| G2_NONINFERIOR_V092 | 0.75 | dev candidate 0.881 vs v0.9.2 dev 0.904 (v0.9.2 registered: 0.871) |
| GEN_G1 / GEN_G2 | 0.90 / 0.85 | G1 0.981, G2 0.881 vs chance-level controls |
| EVIDENCE_GATE_PROTECTS_G2 | 0.80 | D53 (dev 101–108): candidate 0.879 vs ablation 0.814; paired diff +0.064, sd 0.079; ablation reopens 6–20 per stable G2 run vs 0 |
| EVIDENCE_GATE_PROTECTS_RETENTION | 0.85 | D53: A kept 0.944 vs 0.777 (paired diff +0.166); the ablation has 4/8 seeds below 0.80. Token added after D53. |

## Disclosures

1. **The design was SELECTED on dev seeds through a long sequence of probes, D33–D53**
   (`../v10/DESIGN.md`).
   - **Failed variants:** the stimulus-identity reopen gate (G2 0.83), the mismatch gate, the size-aware protect
     threshold, fine-identity single-observation surprise, and θ_join merging.
   - **Kept:** each kept mechanism was adopted from a traced failure.
   - **Seeds:** 101–108 were the tuning seeds; 109–116 were checked untuned (D50). Seed 110's R5 failure motivated
     V010z4's frozen-ε / other-action-reward change, which aligns the code with the proven gate, so 110 is not clean.
   - **Ablation tokens:** both were set after the D53 ablation check on dev 101–108.
     EVIDENCE_GATE_PROTECTS_RETENTION was added because D53 showed the effect.
2. **The candidate class is the end of a 30-class dev inheritance chain.** Behavior-preserving hooks were added along
   the way: each hook's default reproduces the earlier classes. The registered learner is the dev file frozen
   byte-identically, not a consolidation.
3. **What is physical vs digital (the substrate ledger in DESIGN.md: 8 digital scaffolds).**
   - **Physical (simulated):** settling, reads and EP statistics.
   - **Learner-side digital control:** the evidence gate, supersede, authority, merge, elimination, the
     prototype/identity tables and the archive.
   - **Theorem bridge:** the evidence gate has a proven correspondence to a thermally activated barrier, CONDITIONAL on
     the canon's external Kramers receipt.
   - **Not shown:** that any mechanism is physically realized.
4. **Hand-set:**
   - α = 0.01 (convention);
   - SUPERSEDE_BUDGET = REWRITE_BUDGET = 8;
   - up to 3 remembered presentations for verification;
   - `reps` = 4 (from v0.8);
   - every v0.9.2 constant.

   **Derived:** θ_join(n), θ_merge, θ*, ρ*(N_eff), θ_fam.
5. **Runtime.** Dev ran on pyenv Python 3.11. The registered run uses the pinned research runtime (Python 3.12.11,
   numpy 2.2.6); the pinned smoke passed. Numerical differences from dev are possible.
6. **Hypotheses.** LMHYP-0009's "after a real process restart" is not tested by W1's R4 (no restart between A and B).
   Only R5's restore is a byte-exact in-process restore. LMHYP-0010's "four preregistered unchanged relations" maps to
   R5's other-cue movement over all other A and B cues.
7. **Statistics.** The R-rungs are all-seed criteria on 5 seeds. A pass bounds per-seed failure rates only coarsely.

## Claim ceiling

Rung 0 development evidence, bounded to this organism, W1's Fourier codes, its suites and these splits. No capability,
growth, substrate-advantage, retention-over-real-restart, physical-law or hardware claim.

A PRIMARY pass would support exactly this: on five fresh W1 seeds this organism learns a second cue family while
keeping ≥ 80% of the first family's gain, revises one changed rule within 10 episodes without moving the others or
resurrecting the old rule after restore, and chains two learned relations, with the R4/R5 controls failing as
required.

**Hypothesis links:** LMHYP-0009 (primary), LMHYP-0010, LMHYP-0012 (secondary).

# Nursery organism v0.11: registered run (pre-registration)

**Status:** frozen before the registered run.

- **Predecessor:** v0.10 (Work lmw2-4f692e30; Review 624f9f00 PASS; Decision 0d5d013a, narrowed grant). Its PRIMARY
  (R4, R5, R6) passed thinly at one evaluation draw. Four Review P2s:
  1. mature memories degrade to a one-mismatch gate;
  2. R5 "others" is a mean that hides lost relations;
  3. R5/R6 are not attributable to the gate;
  4. there was no process restart, and R1/R3 were never run.

  The Gate's earned sentences could not be used.
- **Dev record:** `../v11/DESIGN.md` (D55–D62).
- **Formal (dev, not imported):** `Foundation/Rung0_Substrate/EvidenceGatedRevision.lean` and
  `EvidenceGatedScaling.lean` (the leaky gate's liveness condition fixes τ).

## Candidate (`gate_v011.py`, `learners_v011_dev.V011d`)

The v0.10 organism (V010z4, via the dev chain `learners_v010_dev.py` with default-preserving hooks, verified
bit-identical to the registered `learners_v010.py`) plus five changes, each from a traced failure:

1. **Leaky evidence** (D55). Each memory's CUSUM decays with τ_w = C_τ · iv_w, where iv_w is the memory's own
   inter-presentation interval. C_τ = 1/(−ln(1 − ln2/ln(1/α))) ≈ 6.13 is DERIVED from the Lean liveness condition for
   the weakest increment.
2. **k ≥ 2 and own-stimulus evidence.**
   - ε is floored at α^{1/2}, so no single observation reopens a consolidated memory.
   - Only presentations matching the memory at its L1-law own/other boundary θ_join(n) count as evidence.
3. **Commitment is evidence** (D58). The reliability estimate counts the commit streak; a new run starts when the
   decayed evidence falls below one failure's worth.
4. **Identity-level retirement** (D56). At a supersede:
   - a prototype is retired only at identity level (θ_join(n_members)), not at gist level (θ*);
   - a register is a stale duplicate only at key-vs-key overlap ≥ θ_merge.
5. **Gated engagement** (D59d). In every engaged settle and write, every other register is DISCONNECTED (shunting
   inhibition), as the dense-organ read already does. Before, it was only quenched, and a quenched register relayed a
   rewritten neighbour's answer into similar cues' reads.
   - Implemented as a μ field carrying `gate_units`, recognized by a wrapper on the settle functions. Unmarked settles
     are untouched.

## Suites

Every suite is the W1 suite, except:

- **bandit:** identical training streams and draw-0 outputs (`analyze_w1` runs unchanged), plus 4 extra evaluation
  draws. Every rung quantity is POOLED (the mean over 5 draws). It adds:
  - per-cue revision drops;
  - two post-revision sleeps.
- **r3 (Gate R3):** train A, then delay (2000 idle noisy steps + one maintenance sleep), then **SAVE** the full state
  (organism checkpoint bytes + pickled learner), **TERMINATE**, and retest A in a **FRESH python process**.
  Controls:
  - restart from the pre-learning checkpoint;
  - memory reset;
  - maintenance disabled (descriptive; see the criteria).
- **r1 (Gate R1):** the cue is decoded from the UNCLAMPED (hidden + output) units after one settle. Method: 4-fold
  nearest-centroid on unit phasors, against a 200-permutation label-shuffled null.

## Arms

| Arm | Roles | Suites |
|---|---|---|
| v011-candidate | native, shuffled, frozen | all (r3, r1, chain native only) |
| v010-candidate (V010z4, paired) | native | bandit, G1, G2, chain, r3 |
| v011-no-hop, -no-familiar-read, -no-merge, -no-elimination, -one-mismatch (α = 1) | native | bandit, G2, chain |
| twin-rule, kv-equal-bytes | as v0.10 | bandit, ladder, G1, G2 |

- **Seeds 61–65 are fresh.** Registered runs have used 1–5, 11–15, 21–25, 31–35, 41–45 and 51–55. Dev used 101–116,
  plus 51–55 after their registered use; smoke used 201.
- **`per_cue` 96.** W1 is unchanged.

## Criteria (`analyze_v011.py`)

Every rung must pass on ALL 5 seeds, with pooled quantities.

**PRIMARY = R1 ∧ R2 ∧ R3 ∧ R4** (Michael 2026-10-12): the Gate's first earned sentence, robustly.

| Token | Pass condition |
|---|---|
| R1 | decoding p ≤ 0.05 and accuracy ≥ chance + 0.15 |
| R2 | A ≥ 0.70 and ≥ +0.20 over frozen and shuffled |
| R3 | fresh-process restart retains ≥ 90% of the post-learning gain; the pre-learning-checkpoint and memory-reset controls retain < 50% |
| R4 | B ≥ 0.70 and ≥ +0.20 over frozen and shuffled; A keeps ≥ 80% of its gain |
| R5 (robust) | new rule ≥ 0.70; unchanged cues' mean \|change\| < 0.10 AND every unchanged cue drops < 0.25; restored new rule ≥ 0.70; frozen control's new rule < 0.70 |
| R5_SLEEP | after two post-revision sleeps: new ≥ 0.70, old ≤ 0.30, every unchanged cue drops < 0.25 |
| R6 | chained ≥ 0.50 and ≥ +0.15 over A-only and B-only |
| ROBUST_G2 | G2 ≥ 0.75 on all seeds |
| GEN_G1, GEN_G2 | `analyze_w1` (≥ 4/5) |
| EVIDENCE_GATE_PROTECTS_RETENTION | mean (gain_kept − one-mismatch gain_kept) ≥ +0.05 |
| HOP_CAUSES_R6 | R6 passes AND no-hop fails R6 on ≥ 4/5 seeds |
| Ablation differences (no-elimination, no-familiar-read, no-merge) | descriptive, with stated directional priors |

- **Maintenance-disabled R3 control** (Michael 2026-10-12): DESCRIPTIVE. GATE_SCOPED_v0 lists it as a must-fail
  control. For this organism memory is structural (couplings), so retention holds without maintenance (dev
  0.95–1.0). The deviation is disclosed.
- **Descriptive:** v010 paired (gain_kept, B, the worst revision drop, G2, R3), counters, legacy draw-0 rungs.
- **Not citable:** W1's unguarded GEN_G2_BEATS_DIGITAL.

## Stated prior (written so it can be wrong)

| Criterion | P(pass) | Dev basis (worst over 5 draws unless stated) |
|---|---|---|
| R1 | 0.97 | 8/8; decode 0.95–0.99 |
| R2 | 0.95 | A ≈ 0.95–1.0 vs frozen/shuffled ≈ 0.2 |
| R3 | 0.90 | 8/8 retained 1.0 (full budget, fresh process) |
| R4 | 0.85 | 21/21 (gain kept 0.851–1.0; B margin > 0.5) |
| **PRIMARY** | **0.70** | joint |
| R5 (robust) | 0.80 | 21/21; worst drop ≤ 0.21 |
| R5_SLEEP | 0.65 | 20/21 (110: 0.417) |
| R6 | 0.85 | 8/8 (0.958–1.0) |
| ROBUST_G2 | 0.80 | min 0.812 over 8 |
| GEN_G1 / GEN_G2 | 0.90 / 0.90 | G1 0.977, G2 0.894 |
| EVIDENCE_GATE_PROTECTS_RETENTION | 0.55 | v0.10 registered +0.175, but never measured with gating |
| HOP_CAUSES_R6 | 0.75 | v0.10 Review: hop-off seed 55 0.74 → 0.33 |
| no-elimination / no-familiar-read / no-merge B diffs | > 0 / > 0 / ≥ 0 | D49, D47zr, D48 (pre-gating chain) |

## Disclosures

1. **Design selection.**
   - Selected on dev seeds 101–116 and on the SPENT v0.10 seeds 51–55, used as dev in this leg because the P2-2 failure
     appeared only there.
   - The class chain is V011a → V011d. Each step followed a traced failure (D55–D61); every step is recorded,
     including one that regressed (V011a on seed 110).
2. **Code of record:** the files at the registration commit.
   - `learners_v011_dev.py`, `learners_v010_dev.py` (the hooked dev chain), `learners_v010.py` (the paired arm),
     `gate_v011.py`, `analyze_v011.py`, `suites_v011.py`, `r3_restart_eval.py`.
   - The gated-engagement wrapper patches the settle functions at import; it is inert for unmarked settles (verified
     bit-identical for V010z4).
3. **Measurement protocol changed** after the v0.10 Review:
   - pooled 5-draw evaluation;
   - a per-cue revision criterion;
   - post-revision sleep.

   The draw-0 legacy rungs are reported for continuity.
4. **R3 scope.** A restart on one machine from serialized state: the organism checkpoint bytes and the learner
   pickled with protocol 5. It is not a hardware or cross-machine restart. The maintenance-disabled control is
   descriptive (Michael's decision).
5. **Hand-set:**
   - α = 0.01;
   - K_MIN = 2 ("no single observation");
   - 4 extra evaluation draws;
   - the 0.25 per-cue drop bound (6/24 trials);
   - 2 post-revision sleeps;
   - R3 delay = 2000 steps + 1 sleep;
   - R1 method (4-fold nearest centroid, 200 permutations, chance + 0.15);
   - every v0.10 constant.

   **Derived:** C_τ, θ_join, θ_merge, θ*, ρ*(N_eff), θ_fam.
6. **Physical vs digital.** Gating is physically motivated (shunting inhibition) but implemented as a coupling mask in
   simulation. The substrate ledger should now count 11 digital scaffolds (merge, elimination and the familiar read
   added). None is shown physically realized.
7. **Runtime.** Dev used pyenv Python 3.11. The registered run uses the pinned runtime (Python 3.12.11, numpy 2.2.6).
8. **Statistics.** All-seed rungs on 5 seeds bound per-seed failure rates only coarsely (≤ 45% at 95% for a 5/5
   pass).

## Claim ceiling

Rung 0 development evidence, bounded to this organism, W1's Fourier codes, its suites, the pooled 5-draw evaluation and
these splits. No capability, growth, substrate-advantage, physical-law or hardware claim.

A PRIMARY pass would support exactly this: on five fresh W1 seeds this organism carries cue information in its internal
state (R1), learns from reward (R2), retains what it learned across delay and a fresh-process restart from its own
serialized state (R3), and learns a second cue family while keeping ≥ 80% of the first family's gain (R4). Each rung
passes robustly on pooled evaluation, with its controls failing as required.

**Hypothesis links:**
- **LMHYP-0009 (primary):** its restart clause is now tested.
- **LMHYP-0010:** its preservation clause is now tested by the per-cue R5.
- **LMHYP-0012.**

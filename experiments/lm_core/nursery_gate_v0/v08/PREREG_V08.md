# Nursery organism v0.8: registered run (pre-registration)

**Status:** frozen before the registered run. Michael (2026-10-01): "ok lets run that", meaning register v0.8, the best
organism, on fresh seeds.
- Predecessor: v0.7 (Work lmw2-4addaff4, Decision fcc3027b).
- Dev record: `DESIGN.md` (A1–A6 addressing, B1–B2 arbitration, C1–C5 G2) and `../v09/DESIGN.md` (D1–D5, all
  negative).

## Candidate (`gate_v08.py`, `learners_v08.TwoSystemV08`)

v0.7 two-system with two changes, each with its own dev evidence.

**v0.7 base (unchanged):**
- own replay;
- register-balanced sleep with cold commit;
- coupling keys, theta_new 0.50;
- the organ T;
- exclusive training writes.

**Change 1: the reconsolidation gate (θ_protect 0.70).**
- A committed register is reopened only when the failing presentation matched it at ≥ 0.70.
- A failure on an ambiguous match writes nothing.
- Dev A3 (8 seeds): A after B +0.075, misroutes −40%, revision 0.47 → 0.32.

**Change 2: the vote_fam read policy.**
- A register answers when its key match is ≥ θ_protect, or when its decode beats the organ's. Otherwise the organ
  answers.
- Dev B1/B2 (8 seeds): G1 held-out 0.70 → 0.88, A 0.79 → 0.84, B 0.49 → 0.60, A after B 0.78 → 0.76.

## Arms

| Arm | Roles | Role in the test |
|---|---|---|
| v08-candidate | native, shuffled, frozen | the candidate |
| v08-no-replay, v08-random-replay | native | consolidation controls |
| v08-proto | native | secondary: generative prototype replay without cold commit (dev C5/D4: best own-archive G2 arm, 0.335 vs 0.285) |
| v07-two-system | native | paired predecessor |
| v06-organ | native | — |
| kv-equal-bytes, reservoir | all three | equal-storage baselines (same budget as v0.7) |

- World W1 and all suites (bandit, ladder, G1, G2, chain) are unchanged: `../w1/gate_w1.py` through
  `../two_system/gate_2s.py`.
- **Seeds 11–15 are fresh.** Dev used 101–108; v0.7 used 1–5.

## Criteria (`analyze_v08.py`)

**Gate rungs and generalization (W1's `analyze_w1`, unchanged):**
- R2, R4, R5 and R6 need all 5 seeds.
- GEN_G1 and GEN_G2 need ≥ 4/5 seeds, with held-out ≥ 0.40 and ≥ max(frozen, shuffled) + 0.15.
- The ladder is description.

**Candidate tokens (each needs ≥ 4 of 5 seeds):**

| Token | Pass condition |
|---|---|
| CONSOLIDATION_EFFICACY_G1/G2 | held-out ≥ 0.40 and ≥ max(v08-no-replay, v08-random-replay) + 0.15 |
| BEATS_EQUAL_STORAGE_G1/G2 | held-out ≥ 0.40 and ≥ kv-equal-bytes + 0.15 |
| **GEN_G2_BEATS_DIGITAL_GUARDED** | G2 held-out ≥ 0.40 AND ≥ max(KV, reservoir) + 0.15 |
| V08_IMPROVES_G1 | candidate G1 held-out ≥ v07-two-system's + 0.05 (same seed) |
| V08_IMPROVES_RETENTION | candidate A after B ≥ v07-two-system's + 0.05 (same seed) |
| ARCHIVE_DISCONNECTED | holds on every seed |
| *Secondary:* PROTO_IMPROVES_G2 | v08-proto G2 held-out ≥ candidate's + 0.05 |

- **CONSOLIDATION_EFFICACY is RELATIVE ONLY.** A pass says replay helps over this organism's own no-replay and
  random-replay controls. It says nothing absolute (v0.7 Review P1).
- **GEN_G2_BEATS_DIGITAL_GUARDED is the citable form.** W1's unguarded GEN_G2_BEATS_DIGITAL is reported but must not
  be cited: the digital baselines score below chance on G2, which manufactures a pass (v0.7 P1).

## Stated prior (from dev seeds 101–108; written so it can be wrong)

| Criterion | P(pass) | Basis |
|---|---|---|
| R2 (all 5 seeds) | 0.3 | dev A ≥ 0.70 on 6/8 seeds (0.61 and 0.70 the weak ones); v0.7's R2 failed on seed fragility |
| R4 (all 5) | 0.05 | dev B mean 0.60 |
| R5, R6 | < 0.05 | revision cost of the gate; no chaining mechanism |
| GEN_G1 | 0.85 | dev 0.88 against controls near chance |
| GEN_G2 | 0.05 | dev about 0.29 |
| CONSOLIDATION_EFFICACY_G1 | 0.8 | candidate about 0.88 against v0.7 no-replay 0.44 |
| CONSOLIDATION_EFFICACY_G2 | 0.05 | under the floor |
| BEATS_EQUAL_STORAGE_G1 | 0.75 | KV G1 0.58 (v0.7) |
| BEATS_EQUAL_STORAGE_G2 | 0.02 | under the floor |
| GEN_G2_BEATS_DIGITAL_GUARDED | 0.05 | under the floor |
| V08_IMPROVES_G1 | 0.8 | dev +0.18 |
| V08_IMPROVES_RETENTION | 0.45 | dev about +0.07–0.12 over gate-less v0.7 |
| ARCHIVE_DISCONNECTED | 0.9 | as in v0.7 |
| PROTO_IMPROVES_G2 (secondary) | 0.3 | dev +0.05, at the margin |

**Expected overall:**
- v0.8 clearly improves G1 and the equal-storage comparison over v0.7.
- It may improve retention.
- R2 is a coin flip because of seed fragility.
- R4, R5, R6 and G2 stay out of reach.

## Not included, and why

Structure-specific capital is not computed here. Its registered instrument exists for the v0.3/v0.5 bodies. The W1
organism's energy needs the triadic T term and the register quench, which are not yet implemented. A follow-up can
replay this run's checkpoints.

## Claim ceiling

Rung 0, development evidence only:
- bounded to this organism, W1's Fourier codes and these splits;
- no capability, growth, substrate-advantage, retention-over-time or physical-law claim.

**Hypothesis links** (as for v0.7):
- LMHYP-0012, `test`, primary;
- LMHYP-0009 and LMHYP-0010, `test`, secondary.

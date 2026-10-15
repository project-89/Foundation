# Nursery v0.14 leg: pattern separation, a discriminating R3, the composed sequence, 24-cue capacity

**Inputs:** the v0.13 Decision 1d8dcc19 (complete, narrowed grant). Gate sentence 1 was earned as narrowed (distinct W1
cues only). Michael's list (2026-10-15):
1. pattern separation for similar cues;
2. an R3 stress where turning maintenance off actually fails;
3. the composed sequence (A, restart, B, restart, retest A and B);
4. 24-cue capacity.

## Canon (searched first)

| Item | Canon |
|---|---|
| Separation | `docs/DG_KEY_ENCODER_PREREG_2026-07-06.md` (expansion + sparsification key encoder; d′ deliverable); `docs/BINDING_VS_SEPARATION_2026-07-08.md` (binding ∝ λ_min(H_FF), separation ∝ 1/λ_min, both at the edge); driven-lattice §7 (64 → 256 + k-WTA halves within-family overlap); `PrototypeCentroidLaw.lean` (pairwise statistics carry no in-sample bias). |
| Capacity | v09 `DESIGN.md` D9 + C1–C4: the organ T REPRESENTS 24 cues at about 0.91 (linear LS). The realization was capped by sensory back-action, which a stiff clamp (×16, now standard) fixes. Training from the 128-entry archive reaches about 0.45. `CyclicLRUThrash.lean`: register hits ≤ R per cycle. |
| R3 maintenance | `GATE_SCOPED_v0.md` R3: "maintenance disabled" is a must-fail control. In the v0.13 organism nothing erodes a committed register, so maintenance can only hurt (v0.12's sleep failure) and never helps. Canon A_K carries a leak (−2λK). CLS (driven-lattice §6): a slow store trained on recent experience forgets unless it is replayed. |

## Suites (`v09/suites_v014.py`, `v09/composed_step_v014.py`, runner `v09/run_v014_dev.py`)

| suite | what it does |
|---|---|
| composed | A, then save / terminate / FRESH-PROCESS restart, then B, then save / terminate / restart, then retest A and B (pooled over 5 draws) |
| capacity | A24 pooled; the slow store ALONE (every register ablated); registers only; registers committed; per-cue accuracy |
| similar14 | suite_similar (ρ = 0.8) plus the identity-test log and the supersede counter |

## D84: baseline V013d on the v0.14 suites (dev 101–104)

(running)

## D85: power of the identity tests (`probe_d85_identity_power.py`; W1 presentations, no organism training)

P(REVISE) [P(PROTECT)], n = 32 own presentations, 8 seeds × 6 cues × 4 draws:

| test | ρ = 0.8, k = 2 | k = 3 | k = 4 | k = 8 | ρ = 1.0 (genuine change), k = 2–8 |
|---|---|---|---|---|---|
| v0.12e one-sided (registered) | 0.32 | 0.23 | 0.12 | 0.07 | 0.95–0.98 revise |
| two-class permutation (pairwise) | 0.48 [0.52] | 0.21 [0.79] | 0.09 [0.91] | 0.02 [0.98] | 0.94–0.98 revise, 0.02–0.06 protect |
| Gaussian SPRT (ρ_sep 0.9) | 0.01 [0.65] | 0.01 [0.76] | 0.01 [0.85] | 0.01 [0.92] | revise only 0.21 → 0.82 (slow) |

- The registered test accepts a ρ = 0.8 NEW stimulus as "same stimulus, rule changed" 23–32% of the time at the k
  (2–3) where it is applied. It cannot conclude "different"; it only defers.
- The two-class test reaches PROTECT 0.91 at k = 4 with ≈ α false PROTECT on genuine changes.

**Lean.** `PermutationTest.lean` (new): `perm_pvalue_le_alpha`, P(p ≤ α) ≤ α under exchangeability. It certifies the
split rule's false-protect rate and R1's decode null.

## D86: split variants (`learners_v014_dev.py`; dev 101–104; similar14 + bandit/R5)

- V014a: the two-class test plus SPLIT (protect the memory; route presentations that match the split centroid better to
  a free register); revision unchanged (K_REV = 2).
- V014b: also K_REV = 4.
- V014c: also K_REV = 6.

(running)

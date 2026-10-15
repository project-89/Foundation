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

**Composed sequence** (A, restart, B, restart, retest; pooled over 5 draws; every restart a fresh process):

| seed | A after A | A kept after restart → B → restart | B after B | B kept after the second restart | worst A-cue drop |
|---|---|---|---|---|---|
| 101 | 0.989 | 0.991 | 0.972 | 1.0 | 0.025 |
| 102 | 0.993 | 0.996 | 0.981 | 1.0 | 0.025 |
| 103 | 0.996 | 1.002 | 0.965 | 1.0 | 0.008 |
| 104 | 0.996 | 0.993 | 0.974 | 1.0 | 0.017 |

**The composed sequence holds on 4/4 dev seeds** (A kept ≥ 0.99 through restart → B → restart; B ≥ 0.965 and fully kept
through the second restart; worst A cue drop ≤ 0.025; three distinct processes every time). This closes the v0.13
Decision's "A, restart, B, retest A was never run" on dev seeds, for distinct W1 cues.

**Capacity, A24** (pooled over 5 draws):

| seed | A24 | cues ≥ 0.7 | slow store alone | registers alone | registers committed / carved |
|---|---|---|---|---|---|
| 101 | 0.657 | 14 | 0.544 | 0.475 | 8 / 16 |
| 102 | 0.475 | 8 | **0.245 (chance)** | 0.475 | 9 / 16 |
| 103 | 0.584 | 13 | 0.504 | 0.467 | 8 / 16 |
| 104 | 0.615 | 11 | 0.532 | 0.423 | 8 / 16 |

- **Exactly 8 of 16 registers commit on every seed.** This is the thrash equilibrium of least-recently-used eviction of
  UNCOMMITTED registers. Committed registers are safe, so the uncommitted pool shrinks. Once 8 are committed, 16 cues
  share 8 registers. Under shuffled cycles a register then almost never survives the 6 consecutive successes it needs
  to commit (`CyclicLRUThrash.lean`: LRU over a cyclic working set larger than the bank gets ZERO hits).
- **The slow store alone holds 0.50–0.54 on three seeds and is at CHANCE on seed 102.** v09 C1 shows T can represent
  24 cues at about 0.91, so T is under-trained, not too small.

**Similar cues (ρ = 0.8 nominal; realized overlaps 0.73–0.91)**, V013d:

| seed | supersedes | A after S | worst A-cue drop | S learned |
|---|---|---|---|---|
| 101 | 2 | 0.543 | 0.992 | 0.840 |
| 102 | 6 | 0.001 | 1.000 | 0.997 |
| 103 | 4 | 0.296 | 1.000 | 0.897 |
| 104 | 5 | 0.104 | 1.000 | 0.975 |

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

**V014a (split path, revision still allowed at k ≥ 2): FAILS.**

| seed | realized code overlaps | supersedes | A after S | A cues lost |
|---|---|---|---|---|
| 101 | 0.73–0.91 | 1 | 0.504 | 1 (overlap 0.91) |
| 102 | 0.82–0.89 | 5 | 0.135 | 5 |
| 103 | 0.73–0.87 | 3 | 0.440 | 3 (overlaps 0.81, 0.84, 0.87) |

- The id-check log shows the failing group's mean match to the memory's centroid at 0.61–0.73, as high as the memory's
  own presentations.
- The realized similar cues are near-copies: overlap 0.82–0.91 against the nominal 0.8. At that overlap, an S code
  differs from its A code by about as much as one noisy presentation (κ = 4) differs from the clean code.
- At k = 3 failures the two-class test cannot reject "same", so V014a revises.
- **Revising at the first conflict is the error.** Overwriting is irreversible; a split is not. This leads to D89.

- V014a: the two-class test plus SPLIT (protect the memory; route presentations that match the split centroid better to
  a free register); revision unchanged (K_REV = 2).
- V014b: also K_REV = 4.
- V014c: also K_REV = 6.

(running)

## D87/D88: consolidation with register release (V014r) and the full CLS loop (V014s)

- **V014r:** consolidated replay plus RELEASE of committed registers once T answers their exemplars (≥ 7 of 8).
- **V014s:** V014r plus two changes.
  - Committed registers replay their own exemplars into T every sleep (one balanced bucket per memory; v09 D9's
    design consequence).
  - An EVICTION GUARD: a still-learning register may be evicted only when stale, i.e. idle for ≥ 2 × the median
    observed cue recurrence. Under a cyclic stream with that threshold, eviction behaves like admission, which
    `CyclicLRUThrash` proves optimal.
- **New suite `pressure`:** A (6 cues), then 16 new cues (22 > 16 registers), then a fresh-process restart, then retest
  A and B. Its must-fail control `nomaint` disables consolidated replay on a fork of the same trained state.

(smokes running)

## D89: split first, revise on persistence (V014d)

- The FIRST evidence-gate reopen of a committed memory never revises: it splits (the memory is protected and a
  provisional memory starts from the failing group).
- Revision needs PERSISTENCE: the memory's own stimulus keeps failing after the split, and the two-class test cannot
  tell the new failures from the memory's own presentations.
- Runs with V014b / V014c (K_REV 4 / 6): similar14 first, then bandit/R5.

(running)

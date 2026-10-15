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

**D88, V014s at full budget (dev 101–104).** The eviction guard and the release were INERT (see D92). This run measures
committed-register replay alone:

| seed | V013d A24 | V014s A24 | V013d slow store alone | V014s slow store alone | V014s recycles |
|---|---|---|---|---|---|
| 101 | 0.657 | 0.654 | 0.544 | 0.570 | 805 |
| 102 | 0.475 | **0.611** | 0.245 | **0.527** | 829 |
| 103 | 0.584 | 0.641 | 0.504 | 0.571 | 875 |
| 104 | 0.615 | 0.619 | 0.532 | 0.576 | 850 |

- Committed-register replay into T raises the slow store on 4/4 seeds and A24 by +0.048 on average.
- It rescues seed 102, where V013d's T had learned nothing.
- This is a real CLS effect, but small. The register thrash is untouched (recycles ≈ 800–875).

**D92: the guard was inert.** The registered lineage (V012c on) PEEKS the address at the start of every episode with an
explicit `TwoSystemV092.address(self, …)` call (w_pre bookkeeping). That call runs the base address in full, including
the recycle side effect, which lives in `learners_2s.TwoSystemEP.address` (TwoSystemV09 is not in the chain). So a
learner-level `address` override never sees a novel presentation while every register is carved.
- Fix (V014u): a transparent wrapper on `TwoSystemEP.address` consults an instance eviction gate only when one is set.
- Smoke (A24, `per_cue` 8): 109 refused evictions, 59 stale recycles (77 before), the release check active.

## D89: split first, revise on persistence (V014d)

- The FIRST evidence-gate reopen of a committed memory never revises: it splits (the memory is protected and a
  provisional memory starts from the failing group).
- Revision needs PERSISTENCE: the memory's own stimulus keeps failing after the split, and the two-class test cannot
  tell the new failures from the memory's own presentations.
- Runs with V014b / V014c (K_REV 4 / 6): similar14 first, then bandit/R5.

**Results (similar14: A after S, with supersedes; kept = (A after S − A pre) / (A after A − A pre)):**

| seed | V013d | V014a (K_REV 2) | V014b (K_REV 4) | V014c (K_REV 6) | V014e (split-first + authority) | V014f (+ adaptive splits) | V014g (K_REV 6 + authority) |
|---|---|---|---|---|---|---|---|
| 101 | 0.543 (2 sup) | 0.504 (1) | 0.614 (1) | 0.588 (**0**) | 0.615 (2) | | |
| 102 | 0.001 (6 sup) | 0.135 (5) | 0.393 (3) | 0.524 (1) | 0.163 (4) | 0.167 (3) | **0.710 (1)** |
| 103 | 0.296 (4 sup) | 0.440 (3) | 0.464 (2) | 0.585 (1) | | 0.711 (1) | |
| 104 | 0.104 (5 sup) | | 0.435 (2) | 0.390 (**0**) | | | |
| mean kept | 0.01 | 0.17 | 0.32 | 0.38 | 0.22 | 0.28 | 0.63 (1 seed) |

- Cues lost (drop ≥ 0.25) per seed: V013d 3/6/4/6; V014c 3/4/4/5 **with 0–1 supersedes**; V014g 2 (seed 102).
- **Most of the remaining loss is the READ path, not revision:** V014c revises 0–1 times per seed and still loses 3–5
  A cues.
- V014f (adaptive splits, run stopped after 2 seeds) did not prevent supersedes on seed 102 (3).
- **R5 cost of the split machinery is nil so far.** V014d bandit (seeds 101–103): new rule 0.98–1.00, other cues
  ≤ 0.002 mean change, worst drop ≤ 0.017, post-sleep new 0.98–1.00 / old ≤ 0.017. The V013d reference on the same seeds
  (D81, 5 draws each): new 0.99–1.00, others ≤ 0.002, worst ≤ 0.042.

- **V014b doubles A's survival** (mean 0.477 vs 0.236; supersedes 8 vs 17).
- **Two separate failure channels:**
  - REVISION: near-copies superseded. Waiting for more evidence fixes it; V014c on seed 101 has 0 supersedes.
  - The READ path: A cues drop with no supersede, because familiar cues are answered by the dense organ T, which mixes
    near-copies. Contested-region authority fixes it. On V014e seed 101, the non-superseded cues' drops fell to
    0.01–0.12, against 0.03–0.53 for V014b.
- **Split-first + persistence (V014d/e) fails on near-copies.** After the split, S presentations keep routing to A's
  register (the frozen 3-presentation split centroid cannot out-match A's), so the next conflict looks like
  persistence and A is revised.
  - V014f makes splits adaptive.
  - **V014g = V014c + authority combines the two fixes.**

## D90/D93: LS consolidation (V014t) and the working eviction gate (V014u/V014v)

**A24 capacity, pooled over 5 draws (slow store alone in brackets):**

| seed | V013d | V014s (committed replay) | V014t (+ LS) | V014v (+ gate, better-conditioned LS) |
|---|---|---|---|---|
| 101 | 0.657 (0.544) | 0.654 (0.570) | **0.682 (0.630)** | 0.582 (0.582) |
| 102 | 0.475 (0.245) | 0.611 (0.527) | 0.611 (0.527) | (running) |
| 103 | 0.584 (0.504) | 0.641 (0.571) | 0.627 (0.484) | 0.516 (0.507) |
| 104 | 0.615 (0.532) | 0.619 (0.576) | 0.610 (0.552) | 0.606 (0.617) |

- **V014t:** the LS T is mostly REJECTED by the acceptance test after the first sleep. It over-fits about 190 noisy masked
  presentations against 120 complex pair features.
- **V014v:** the LS fit uses each committed register's own presentations, and the ridge scales with the sample. LS is
  now accepted at every sleep (protected accuracy 0.87–1.0). The working gate refuses 1266–2018 presentations and
  releases 8–13 consolidated registers per seed.
- Yet A24 FALLS (0.52–0.61). Only 1–2 registers are committed at the end, and 5–6 cues per seed sit at accuracy
  < 0.15.

**D97 diagnosis: the refused-presentation trap.**
- A presentation refused a register is answered by the body with every register quenched (T alone).
- A rewarded answer is the only way such a cue enters the archive, and so the LS consolidation.
- A cue on which T is confidently WRONG gets the same wrong action every time. It is never rewarded, never archived,
  never learned.
- The thrash was traded for starvation.

**V014w = V014v + SLOW-PATH ELIMINATION.**
- Failure centroids (FIFO 64) remember which actions failed for an unregistered stimulus.
- The body's own mouth scores answer with those actions excluded, the elimination the register path already uses
  while revising. Under a deterministic rule this finds the rewarded action within |A| − 1 failures. The rewarded
  presentation is archived and consolidated at the next sleep.
- The excluded set resets when every action has failed (a rule change).
- This is controller bookkeeping (an exploration policy). The answer is always the body's readout, and evaluation is
  unchanged.
- The refusal decision is now made once per episode. V014u/v counted each refusal up to 4 times, because the lineage
  peeks the address 3 times.
- Running: d97, dev 101–104.

## D98: composite V014x = V014w (CLS loop) + V014g (pattern separation)

- **Hypothesis:** the read-path loss under similar cues comes from T being trained mostly on S's recent exemplars.
  Committed-register replay and LS consolidation train T on A's and S's exemplars interleaved (the CLS remedy), and
  authority covers what T still mixes.
- **Composition:**
  - address = V014g's split routing over the gated base address;
  - a released register drops its splits and split routes.
- Running: d98, similar14 + capacity on 101–104 and bandit (R5) on 101–102.


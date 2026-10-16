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

## D100: the split test against `PermutationTest.lean` (`probe_d100_permtest_validity.py`)

The question: does the organism's two-class test, `learners_v014_dev.two_class_p` (199 random relabelings,
p = (1 + #≥)/200), satisfy the Lean guarantee `perm_pvalue_le_alpha` (P(p ≤ α) ≤ α under exchangeability) on W1's
actual presentation model?

**H0 rows.** O and F are iid presentations of one stimulus, 400 trials per cell over seeds 101–104.

| n, k | α = 0.01 | α = 0.05 | α = 0.10 |
|---|---|---|---|
| 8, 2 | 0.003 | 0.062 | 0.120 |
| 8, 4 | 0.005 | 0.045 | 0.107 |
| 32, 2 | 0.010 | 0.045 | 0.087 |
| 32, 4 | 0.010 | 0.048 | 0.102 |
| 32, 8 | 0.015 | 0.062 | 0.113 |

- **Verdict: MATCH.** Every cell is ≤ α + 3 binomial SE; the worst excess is 1.33 SE.
- **Teeth.** The same test with ties counted against the observed statistic (strict >) exceeds α. At n = 8, k = 2:
  0.04 / 0.11 / 0.20.
- **Power at ρ = 0.8**, P(p ≤ 0.05): 0.52 / 0.88 / 0.54 / 0.95 / 0.99 for the five cells. This agrees with D85.
- This is the Lean ↔ organism correspondence for edge E30 (`docs/LEAN_TO_ORGANISM_EDGES_2026-10-15.md`). The
  registered one-sided test it replaces falsely blocks 2.4–15 % of genuine reopens against its own 1 % design α (the
  correspondence suite's G2 finding).

## D96/D97 outcome and D101: encoding-mode keys

**V014w (slow-path elimination) did NOT fix V014v.** A24 by seed (101 / 102 / 103 / 104):

| class | 101 | 102 | 103 | 104 | registers committed at end |
|---|---|---|---|---|---|
| V014w | 0.640 | 0.538 | (= V014x) | 0.610 | 0–1 |
| V014x | (similar run only) | 0.538 | 0.658 | 0.610 | 0–3 |
| V014u (reference) | 0.768 | 0.577 | 0.803 | 0.822 | 4–12 |

On distinct cues the split machinery never fires, so V014x reproduces V014w exactly (same counters). This doubles as a
determinism check. The refused-presentation trap (D97) was real but minor.

**D96 traces (seed 104, V014u vs V014v; `probe_d96_capacity_trace.py`).**

The lost cues of V014v are presented as NOVEL again and again: on each presentation the slow organ T proposes, and
the proposal fails.

| cue | V014v "novel, T proposes" presentations (reward) | V014v final accuracy | V014u final accuracy |
|---|---|---|---|
| 4 | 60 (0.017) | 0.06 | 0.81 |
| 18 | 40 (0.0) | 0.02 | 0.94 |
| 23 | 46 (0.0) | 0.00 | 0.83 |
| 20 | 26 (0.0) | 0.00 | 0.30 |
| 6 | 47 (0.19) | 0.08 | 0.95 |

- In total, V014v made 648 T proposals against V014u's 254.
- **Mechanism.** A novel presentation's register key is carved (`crm_key`) from the settle in which a CONFIDENT T
  proposed the answer.
  - T's back-action pulls the sensory phases off the cue (v09 C4; `ReciprocalBackAction`). The carved key therefore
    encodes T's completion, not the stimulus.
  - The cue never matches its own register (key_match < θ_new), stays novel, and T proposes the same wrong answer
    forever.
- **Why V014u survives.** Its acceptance test REJECTED the LS T on days 1–2, so T was weak while most keys were carved.

**D101: encoding-mode keys (`_EncodeKeys` mixin).** When an episode's settle had the slow organ engaged, the key is
carved from a second settle with the organ OFF. The answer is still T's proposal.
- Hippocampal analogy: acetylcholine-gated encoding suppresses recurrent cortical feedback while new patterns are
  stored (Hasselmo).
- Variants running:
  - **V014z** = V014y + keys: capacity and similar14 on 101–104.
  - **V014uk** = V014u + keys: capacity, the one-factor control.
  - **V014z2** = V014x + keys: capacity on 102 and 104. This asks whether the always-accepted LS base becomes the
    better one once the trap is closed.

## D102: alpha-spent identity decisions (`probe_d102_revision_budget.py`)

**V014g fails R5 on dev seed 102.** Its curve is 0 for all 10 REVISE_EPISODES. Seeds 101 / 103 / 104 flip at
exactly episode 7: 6 failures, then the new action. Other cues ≤ 0.002 and worst drop ≤ 0.008 on all four seeds.

The cause is repeated looks. V014g tests at every failure k ≥ 2 at α = 0.05. Each look is valid, but the family is
not. A false split restarts the evidence run, and the 10-episode budget cannot absorb that.

Simulated on W1 presentations: n = 32 own presentations, failures one per episode, first look at k = 3. 384 runs per
rule.

| rule | genuine change revised by episode 8 | by 10 | any false split | near-copy revised at the first decision |
|---|---|---|---|---|
| g6 (V014g: every k, α 0.05, + V012e check) | 0.896 | 0.974 | 0.096 | 0.026 |
| g6n (same, no V012e check) | 0.831 | 0.940 | 0.169 | 0.047 |
| s6 (one look at k = 6, α 0.05) | 0.945 | 0.945 | 0.055 | 0.029 |
| **s6a (α 0.002 at k = 3–5, 0.044 at k = 6)** | **0.974** | **0.974** | **0.026** | **0.039** |
| s5 (one look at k = 5) | 0.956 | 0.997 | 0.044 | 0.102 |
| s4 (one look at k = 4) | 1.000 | 1.000 | 0.055 | 0.208 |

- **V014h** uses s6a and drops the registered V012e check. The correspondence suite measures its false-block rate at
  2.4–15 % against its 1 % design α.
- **Lean.** `PermutationTest.alpha_spending_le` is a union bound over valid looks.
  `organism_split_schedule_le`: 3 × 0.002 + 0.044 spends 0.05, so a genuine change is falsely split with
  probability ≤ 0.05 per evidence run.
- **V014hk** = V014h + encoding-mode keys.
- Running: d103, bandit on 101–104 for both; similar14 on 101–104 for V014hk.

## D99: the R3 stress test (pressure suite) on V014u

Protocol: A (6 cues), then 16 new cues (22 > 16 registers), then a fresh-process restart, then a retest. `nomaint`
disables consolidated and committed replay on a fork.

| seed | A kept (maintenance on) | A kept (maintenance off) | B (on / off) | pre-learning restart / memory reset |
|---|---|---|---|---|
| 102 | 0.452 (A 0.604) | **−0.130 (A 0.188)** | 0.959 / 0.912 | 0.0 / 0.0 |

- **The maintenance-off control FAILS, as it must.** This is the R3 stress the Gate asks for. The v0.13 controls
  could not fail.
- **Maintenance on is weak on this seed.** Seed 102 is also V014u's weak capacity seed (0.577).

**D99, seed 101.**
- Maintenance on: A kept 0.691 (A 0.772, B 0.933, 15 releases).
- Maintenance off: A kept −0.068 (A 0.228, B 0.888).
- Pre-learning restart and memory reset: both 0.0.

## D104: never release contested memories (V014i / V014ik)

V014y on similar14, seed 101, kept 0.42 of A, against V014g's 0.71. There were 0 supersedes, 8 splits, and 4 A cues
lost on the read path.

- **Mechanism.** Splits take registers, so the bank fills and the eviction gate RELEASES consolidated A memories into
  T. T cannot separate near-copies that carry different answers. This is the CLS interference case.
- **V014i.** A memory in a contested region is never released. Contested means one of:
  - it has a split;
  - it is a split's register;
  - it holds authority (it superseded or separated).

  The same rule keeps a revised memory out of T, which still holds the old answer.
- **V014ik** = V014i + encoding-mode keys.
- Running: d104, similar14 on 101–104.

## D101 result: encoding-mode keys trade the mean for the worst seed

A24, dev seeds 101–104:

| class | 101 | 102 | 103 | 104 | mean | worst |
|---|---|---|---|---|---|---|
| V014y (= V014u on distinct cues) | 0.768 | 0.577 | 0.803 | 0.822 | 0.743 | 0.577 |
| V014z (V014y + keys) | 0.756 | **0.815** | 0.753 | 0.699 | 0.756 | **0.699** |
| V014uk (V014u + keys) | 0.756 | — | — | — | | |

- On seed 102, with 13 registers committed against 4, the keys close the novel-presentation trap (D96).
- Elsewhere they cost 0.01–0.12.
- The means are equal; the keys raise the worst seed by 0.12.
- The extra organ-off settle also shifts the random stream, so per-seed differences of a few hundredths are noise.

## D99y: the capacity loop breaks pattern separation (V014y similar14)

| seed | V014g kept | V014y kept | V014y supersedes / splits / A cues lost |
|---|---|---|---|
| 101 | 0.71 | 0.42 | 0 / 8 / 4 |
| 102 | 0.63 | 0.29 | 1 / 9 / 4 |
| 103 | 0.67 | 0.43 | 1 / 3 / 3 |
| 104 | 0.85 | **−0.05** | 1 / 2 / **6** |

- The read path (V010z FAMILIAR_READ) answers a familiar cue from the best-matching COMMITTED register.
- Once an A memory is RELEASED, its cue is read by the S near-copy's register. Key match is 0.80 > θ_new: the
  Gram-law near-copy misroute the correspondence suite measured.
- V014i shields only memories with a split, and seed 104 made just 2.

**D105, V014j.** A committed memory is CONTESTED, and therefore never released, when another committed memory's
stimulus centroid overlaps its own (≥ θ_new) with a different remembered action. This adds to V014i's split /
split-target / authority set.
- V014jk = V014j + keys.
- Running: d105, similar14 on 101–104.

## D99 complete: R3 stress on V014u (pressure suite, dev 101–104)

| seed | A kept (maintenance on) | A kept (maintenance off) | gap | B (on / off) | releases (on) |
|---|---|---|---|---|---|
| 101 | 0.691 | −0.068 | 0.76 | 0.933 / 0.888 | 15 |
| 102 | 0.452 | −0.130 | 0.58 | 0.959 / 0.912 | 11 |
| 103 | 0.462 | 0.128 | 0.33 | 0.913 / 0.926 | 12 |
| 104 | 0.578 | 0.220 | 0.36 | 0.890 / 0.857 | 10 |

- **The maintenance-off control FAILS on 4/4 seeds.** Gaps are 0.33–0.76 (mean 0.51), and the pre-learning-restart
  and memory-reset controls are 0.
- This is the R3 stress the Gate's must-fail control needs. The v0.13 controls could not fail, because nothing in
  them pressured memory.
- **Absolute retention with maintenance on is moderate** (mean 0.55): 22 cues share 16 registers.

## D103: alpha-spent decisions in the composite, R5 (bandit suite)

| class | 101 | 102 | 103 | 104 |
|---|---|---|---|---|
| V014g (every-k rule, no CLS loop) | flip at 7 | **never** | flip at 7 | flip at 7 |
| V014h (alpha-spent + CLS loop) | flip at 8 | **never** | (running) | (running) |
| V014hk (V014h + keys) | flip at 8 | flip at 9 | flip at 8 | **never** |

- **A after B is lower with the CLS loop:**
  - V014hk 0.983 / 0.961 / 0.947 / 0.851;
  - V014h 0.983 / 0.885;
  - V014g 0.985–0.992.
- In the composite the flip lands at episode 8–9, against a 10-episode budget, so one extra delay fails it.
- d107 re-runs V014hk on seed 104 with the decision trace now saved by `run_v014_dev`: `sep_checks`, `id_checks`,
  counters, authority.

## D106: the similar-cue loss is RELEASE (`probe_d106_similar_readpath.py`, seed 104)

| class | A full | A registers only | A slow store only | committed registers at end | releases / consolidated-familiar hits |
|---|---|---|---|---|---|
| V014g | 0.881 | 0.882 | 0.376 | 13: 6 hold A (all with authority and splits), 7 hold S | 0 / 0 |
| V014y | 0.194 | 0.101 | 0.421 | 7: ALL hold S | 7 / 66 |

- **What happened.** The eviction gate released the A memories into T while their near-copies were still arriving.
  The bank was full of still-learning S registers.
- **Why T could not keep A.** T keeps A apart from its near-copies poorly (0.42).
- **Why the contested rules came too late.** V014i/V014j only shield memories already contested (a split, authority,
  or a committed conflicting near-copy). At release time A had none of these.
- **The same channel likely defeats R5 on V014hk seed 104.** Once the revised cue's memory has been released, its
  presentations go to T, T answers the old rule, and T changes only at sleep.

**D108: V014n.**
1. **Stale first.** When no register is free, a stale still-learning register is evicted BEFORE any committed memory is
   released. Release is the last resort before refusal.
2. **Reconsolidation.** A T-answered presentation familiar to a consolidated memory that fails K_RECON = 2 times
   revokes that memory. The stimulus then competes for a register again: prediction error re-engages the fast system.
   T-path answers exclude actions that already failed (V014w's elimination).

V014nk = V014n + keys. Running: d108, similar14 + bandit + capacity on 101–104.

## D107: the R5 failure is also RELEASE (decision trace, V014hk bandit, seed 104)

- **The organism never decided anything.** cusum_reopens 0, identity/split checks 0, protected failures 3.
- **Five memories were released in a 12-cue suite**, the revised cue's among them.
- **Its 10 revision presentations were all answered by T**, which still held the old rule. No evidence gate opened.
  New rule 0.008; after sleep, old rule 0.825.
- **The fix in progress.** V014n's reconsolidation revokes such a memory after 2 failures. But a fresh register needs
  6 consecutive successes before the read path uses it, which does not fit the budget.

**D109: V014o.** The register that next takes a revoked stimulus starts in REVISING mode (V010's supersede path).
- Actions that already failed are excluded.
- The first success commits the register with authority, as a genuine revision of a committed memory does.
- V014ok = V014o + keys. Running: d109, bandit on 101–104.

## D103 complete; D108 partial; D110 (session crash at 15:41)

- **V014h R5 (alpha-spent, no keys) passes 3/4.**

  | seed | flip at | A after B |
  |---|---|---|
  | 101 | 8 | 0.983 |
  | 102 | — (fail) | 0.885 |
  | 103 | 7 | 0.968 |
  | 104 | 6 | 0.803 |

  - V014hk fails seed 104 instead. Each variant loses one seed, through the release channel of D106/D107.
  - The 103/104 results were written by orphaned workers after their batch was "stopped". They are valid runs of the
    same code.
- **V014nk** (stale-first gate + K_RECON = 2):

  | suite | 101 | 102 | 103 | 104 |
  |---|---|---|---|---|
  | similar kept | 0.68 | 0.50 | | |
  | A24 | 0.522 | 0.536 | 0.653 | 0.596 |

  - Capacity is lost: the gate thrashes (500–670 recycles) and revokes memories that never changed.
- **V014pk (D110).** Release first, but never release a memory with a RECENT near-copy arrival (overlap ≥ 0.55 within
  2 × stale_k). Revoke a consolidated memory only on evidence: ε̂^k ≤ 0.01. Revoked stimuli re-enter in revising mode.
  Running: d110, similar14 + capacity + bandit on 101–104.
- **Operations note.** The 15:41 crash of the GUI session (Chrome/Spotify aborts, the Claude Code session lost) came
  with machine load at about 300 on 10 cores. That load was mostly orphaned dev workers: the stop loops had not killed
  them (zsh does not word-split `$kids`). Runs are now capped at 8 concurrent workers machine-wide.

## D110 similar result; D111 queued

**V014pk similar14, A kept:**

| seed | kept | A cues lost |
|---|---|---|
| 101 | 0.52 | 3 |
| 102 | 0.34 | 3 |
| 103 | 0.53 | 3 |
| 104 | 0.44 | 4 |

- **Mean 0.46.** Seeds 101 and 102 are identical to V014jk.
- **The near-copy contest never fired.** A ρ = 0.8 near-copy MATCHES the A memory's register key (0.80 > θ_new), so it
  is never a novel presentation, and `_near_seen_update` (called after the key-match early return) never sees it.

**D111: V014qk.** V014n's stale-first gate + V014p's evidence-gated revocation + V014o's revising re-entry + keys.
- V014nk's capacity loss was the K_RECON = 2 revocation thrash (0–3 consolidated at the end), not the stale-first gate.
- Queued: it launches automatically when d110 exits (8-worker cap).

**D110 capacity (V014pk), A24:**

| seed | A24 | consolidated memories left |
|---|---|---|
| 101 | 0.655 | 1 |
| 102 | 0.807 | 12 |
| 103 | 0.794 | 11 |
| 104 | 0.711 | 4 |

- Mean 0.742; worst seed 0.655.
- Revocation still thrashes on 101 and 104. ε̂^k ≤ 0.01 counts every T-path failure, but T answers consolidated cues
  only 0.6–0.9 correctly, and a failure of an action other than the memory's says nothing about the memory.

**D112: V014q2 / V014q2k.** Identity-tested reconsolidation.
- W1's reward is deterministic, so EVIDENCE is a T-path failure of the memory's own action.
- The α-spent two-class decision (looks at k = 3–5 at 0.002, at k = 6 at 0.044) compares those failing presentations
  with the memory's consolidated exemplars:
  - **near-copy:** keep the memory; route the near-copy to the registers from then on;
  - **rule changed:** revoke; the stimulus re-enters a register in revising mode.
- The same identity rule now governs both stores.
- V014qk (D111) was superseded before launch. d112 is queued after d110.

**D110 R5 (V014pk).**

| seed | flip at | A after B | releases |
|---|---|---|---|
| 101 | 8 | 0.983 | 1 |
| 102 | 9 | 0.961 | 2 |
| 103 | 8 | 0.947 | 2 |
| 104 | — (fail) | 0.900 | 5 |

- 3/4, as V014hk. On seed 104: 0 reopens; one success at episode 9, then a failure.
- **This also exposes a flaw in V014q2 (never launched).** Slow-path elimination stops T from offering the memory's
  action t after it fails once, so a run of t-failures stalls at k = 1.

**D113: V014q3 / V014q3k.**
1. A T-path SUCCESS with a ≠ t also counts as decisive evidence, since the reward is deterministic.
2. **Nearest-memory read across stores.** A cue whose overlap with a consolidated centroid exceeds its overlap with
   every committed register's own-presentation centroid by more than READ_MARGIN = 0.05 is answered by the slow store
   alone. The margin is hand-set; its derivation is owed.

Running: d113, similar14 + capacity + bandit on 101–104.

## D113 complete: V014q3k (dev 101–104)

| suite | 101 | 102 | 103 | 104 | summary |
|---|---|---|---|---|---|
| similar14, A kept | 0.68 | 0.50 | 0.53 | 0.44 | mean 0.54 (V014g alone: 0.72) |
| capacity A24 | 0.748 | 0.758 | 0.828 | 0.624 | mean 0.740, worst 0.624; every released memory still consolidated at the end |
| R5 flip at episode | 8 | 9 | 9 | 8 | **4/4**: new 0.975–1.000; others ≤ 0.002; old after sleep ≤ 0.017; A after B 0.969–0.990 |

- **First composite to pass R5 on all four seeds.** Identity-tested reconsolidation with decisive success evidence
  revises released memories within budget.
- **Similar-cue results are identical to V014pk on 103/104 and to V014nk on 101.** The read-path and evidence changes
  never fire in similar14. A second A-loss channel remains; the D114 read-path probe (V014q3k, seeds 104 and 102) is
  running.

## Body legality checks (`legality/body_legality.py`, 2026-10-15)

L1–L8 test the docstring claim "gradient system, Gibbs stationary law, EP legal" on the candidate body.

**Smoke run** (seed 101, per_cue 2, barely trained; `legality/results/body_legality_101_2_smoke.json`):

| check | result |
|---|---|
| L1 gradient | the code's drift equals −2∂H/∂w̄ term by term (Landau, Hermitian pairs, inhibition, triad, drives, mu_extra): worst relative error 2e-8 |
| L2 couplings | C exactly Hermitian, inside the mask, within caps |
| L3 confinement | rigorous bound H ≥ −7504 (deepest minimum found −4031); every unit coercive (quartic on P/L, sextic on hidden) |
| L4 amplitude clip | never hit in 34 settles; max \|w\| P 5.1, L 2.6, hidden 1.8 vs amp_max 6 |
| L5 stiffness | Euler–Maruyama stable (min dt·λ = −0.72 > −2); P radial stiffness from the clamp is the stiffest direction |
| L6 sampler bias | 4-unit body, EM at dt 0.01 vs exact Gibbs (MALA): max relative bias 0.16 % free, 0.03 % clamped |
| L7 settle length | 800-step settles are NOT equilibrated: 8000 more steps lower H by up to 62 T; answers stay the same on average 0.94 (min 0.5) |
| L8 EP nudge | ν = 1 vs ν = 0.25 contrast: cosine 0.99999999, norm ratio 0.9997 (finite-ν bias negligible); B = 4 seed spread 2.9 % |

Full runs on trained organisms (per_cue 24, seeds 101 and 104) are running.

## D114: V014q3k read-path probe; the similar-cue loss is in the REGISTER system

| seed | A full | registers only | slow store only | releases / consolidated | splits / defers / supersedes / recycled |
|---|---|---|---|---|---|
| 104 | 0.562 | 0.442 | **0.686** | 0 / 0 | 3 / 26 / 0 / 0 |
| 102 | 0.610 | 0.624 | 0.482 | 0 / 0 | 6 / 38 / 1 / 3 |

The CLS loop is inert in similar14 for this class: no release, no consolidation. Three register-side causes:

1. **Authority asymmetry and mixed registers (seed 104).**
   - 10 of 15 committed registers hold authority. Most are S registers; A0, A1, A4 and A5's registers do not.
   - A register nearest A1 holds S31's action. The slow store alone answers A better than the full system.
2. **A false supersede (seed 102).** A1's register now holds S31's action (3) with authority and a split. The α-spent
   decision accepted near-copy failures as "same stimulus, rule changed". D102 predicted this at 3.9 % per evidence
   run.
3. **Duplicate registers per near-copy, and recycling.**
   - On 102, S32, S33 and S35 hold two registers each; on 104, S33, S34 and S35 do. This wastes bank capacity.
   - On 102, A2's register was recycled (3 recycles), and A2 is now answered by S32's register.

Next: the mechanism inventory (`v14/MECHANISMS_V014q3k.md`) should show where authority is granted and why duplicate
registers are carved, before the next integration attempt.

## Mechanism inventory and verified bugs (2026-10-15)

`v14/MECHANISMS_V014q3k.md` lists 69 mechanisms over a 56-class MRO: 10 SUBSTRATE, 7 BROADCAST, 40 SCAFFOLD,
12 INERT. Only the amplitude clip acts DURING a settle; every other intervention on C, T or mu happens between settles.

Confirmed:

- **BUG 1, repeated gate.** The eviction gate runs 12× per episode: 10 wrappers "peek" at the address, plus the
  pre-gate and the core call.
  - Its side effects repeat with it, but only on the gate's "no action" path: `_note_recurrence` 9× per episode.
    CORRECTION (v0.15 flattening): a refusal or a consolidated-familiar answer diverts the episode at the FIRST gate
    call, before any peek, so the `refused_evict` and `consol_hits` counters are NOT inflated; earlier tables stand.
  - The stale threshold is mis-estimated: median interval 5, stale_k 10, against an intended ~24 in a 12-cue rotation.
    Registers become recyclable early. This likely contributes to the recycling and to A2's loss in D114.
- **BUG 2, key collision.** `V014r._release` keys consolidated memories by `len(self.consol)`. After any revocation
  the next release overwrites a live consolidated memory.
- **BUG 3, alpha accounting (code-read).** For mature memories the ε floor allows a first look at k = 2, which spends
  4 × 0.002 + 0.044 = 0.052 against the 0.05 that `organism_split_schedule_le` certifies.

Also from the inventory:
- **Physics inconsistency.** Reads disconnect hidden units, but sleep acceptance, release tests, T-path answers, the
  nearest-memory read and the encoding-mode re-settle only quench them; D59d showed quenched registers leak.
- **Inert code.** The 12 INERT mechanisms include the V012e identity test, the V014p near-copy contest and K_RECON.
- **Constants.** `theta_new` is documented as 0.60 but runs at 0.5.

**Next integration step.** Fix bugs 1–3, unify quench vs disconnect, and remove the inert code. Ideally that means a
flattened single-class implementation of the candidate in place of the 56-class wrapper chain. Then re-measure all
three suites.

## Body legality on trained organisms (per_cue 24 on bandit A then B; `legality/results/body_legality_{101,104}_24.json`)

| check | seed 101 | seed 104 |
|---|---|---|
| trained slow store T | max \|T\| 0.156, per-output row sum 0.9 (sparse) | max \|T\| 0.500 (at cap), row sum 20.6 (dense; least-squares refit) |
| L1 gradient identity | PASS (1.5e-8) | PASS (2.7e-9) |
| L2 couplings | Hermitian, in mask, within caps | same |
| L3 confinement | PASS: bound −7.7e3 ≤ deepest found −4.0e3 | bounded below (the quartic beats the cubic eventually), but the bound is −3.0e6 and the deepest minimum found is −2.9e4, at amplitudes far outside amp_max |
| L4 amplitude clip | **never hit** (34 settles; max \|w\| P 5.0, L 2.5) | **hit in 34/34 settles**, 2.2 M clipped unit-steps; unclipped amplitude would reach P 11.5, L 7.1 |
| L5 stiffness (dt·λ) | −0.70 … −0.01: stable | −1.65 (near the EM limit of −2) and +0.23 (growing directions at clipped states) |
| L6 sampler bias (small body) | ≤ 0.16 % | same |
| L7 settle | answers unchanged after 8000 more steps; H drop ≤ 6 T | answers unchanged; H drop ≤ 6.6 T |
| L8 EP nudge | ν = 1 ≡ ν = 0.25 (cos 0.99999999); B = 4 spread 6.9 % | same; spread 0.9 % |

**Verdict.**
- **The body as written is a legal energy system:** an exact gradient of one explicit energy, Hermitian, bounded below.
  The integrator's bias and the EP nudge are negligible. The smoke run's "not equilibrated" flag (L7) went away on
  trained organisms.
- **A dense least-squares slow store breaks it in practice.** With the row sums the V014t refit produces (≈ 21 per
  output unit), the triad's cubic drive pushes sensory and output amplitudes far past amp_max. The "numerical guard"
  clip then binds in every settle, so the code's dynamics are the clip, not the energy's gradient flow, and EP's Gibbs
  premise fails.
- The inventory flagged this risk (the refit rescales to max \|T\| = 0.5; v09 records showed at-cap implants drove
  sensory amplitude into the guard).
- Seed 104 is also V014q3k's worst capacity seed (0.624).

**Fix candidates.**
- (a) **Bound the refit by a derived row-sum cap**, so the triad drive cannot push \|w_L\| past O(2–3) at clamped
  \|w_P\| ≈ 4.6. This requires Σ_pairs \|T_i,pair\| ≲ 1, which is seed 101's operating point.
- (b) Make the wall part of the energy (reflecting boundary). That is legal, but it leaves the organism computing
  against a wall.
- (c) Drop the least-squares refit for EP replay, which is physical but slow.

(a) is recommended, with L4 "zero clip hits on trained organisms" as a standing check.


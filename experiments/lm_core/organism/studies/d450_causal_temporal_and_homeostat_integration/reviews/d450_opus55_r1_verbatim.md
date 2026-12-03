# d450 (Stage S10-B4) referee report: MAJOR_REVISIONS, 2 blockers / 4 majors / 7 minors

The bookkeeping is clean. Custody, the lock, determinism, the statistics, code purity, zero rewind, the matched input profiles and the randomized schedule all hold up under live probes. The problems are in what the results are claimed to show. One stated claim is false within its own scope (CTH-2, "non-Abelian necessity"). Another rests on a comparator that was tuned so it could not succeed (the beat-tagged torus, used in CTH-2's S2 and in the CTH-4 primary). I made no changes to the repo: `git status` is empty and there is no `__pycache__`. The probe scripts and logs are in `/tmp/d450_probe_*.{py,log}`. One fine-grid run (seed 45030 at M=256) was still going when I stopped.

## 1. What checked out clean

| Check | Result |
|---|---|
| Last 3 commits, `--verify-lock` | Commit 2 adds only the 4 fresh files. Lock verifies 12/12, `lock_sha256 af7f99ce…`, `selection_sha256 faf94fce…` |
| Fresh seed **45030** rerun under `python3 -I -B` and `-I -B -O` | Same hash (`80b6aa725db6a349`) both ways, and identical to the sealed `per_seed` row |
| Statistics, recomputed independently | Exact 2^20 Wilcoxon: all 8 contrasts are 20/0/0 with p = 1.907e-6. Holm (m=4) gives 7.63e-6 and BH (m=4) gives 1.91e-6, matching the report. Max primary×secondary \|r\| = 0.6001 (CTH-1 × S1) |
| Banned operations in `d450_body.py` | No argmax, sort or linalg. The `If`/`IfExp`/`np.where` that exist are numerical guards or optional-argument checks, not branches on regime, arm, phase or T |
| `_run_cth4_arm` | 0 `If`, 0 `IfExp`, 0 `np.where`, no `p_idx`. The only policy call is `policy_fn(float(pr['coherence_R']), float(pr['novelty']))` |
| CTH-3 zero rewind (live instrumentation) | In all 517 of 517 main-run calls per seed (seeds 45011, 45030, 45020), the starting amplitude and phase are bit-identical to the probe output. Endogenous M64 score reproduces exactly |
| CTH-3 matched profiles | A 138-feature stateless classifier (mean and std of x, top1/top2/gap moments, norms) trained on dev seeds scores **0.333 / 0.353 at M64 and 0.325 at M256** on fresh seeds, i.e. chance |
| CTH-3 static ceiling on a finer grid (24×37 = 888 points) | Best static score is 0.375 (seed 45011) and 0.392 (45030), the same as the 81-point oracle. The best compromise between the Cold and Critical regimes is only 0.10. The static ceiling is real |
| CTH-4 schedule | 16 distinct schedules across the 20 fresh seeds |
| CommitTickEMA fairness (CTH-1) | Wider grid (ρ ∈ {0.5, 0.9, 0.985, 1}, η from 16 to 640): best 3-seed mean is 0.612 vs 0.607 locked, best single seed 0.708, against CommitSlot at 1.000. **The comparator is fair** |

## 2. Blockers

**B1: CTH-2 "non-Abelian necessity" is false within its stated scope, and where it is true it holds by construction.**
- **Design flaw:** in `d450_probes.py:116-124`, every one of the 6 words is uniquely identified by its symbol counts plus its last symbol.
- **The decision tick shows that last symbol:** the decision tick is the second tick of the last cue (`:729`, `:733`), so the input at that moment is the last symbol.
- **The commuting arms were blocked from seeing it:** the wire arms only read the wire state, never the current input (`:903-906`, `:809-811`).
- **Live probe:** I took the same commuting SO(64) wire and added the current input to the readout. This is still counter-free and time-translation-invariant.
  - A ridge decoder at the decision tick reaches **0.97–0.99**.
  - The study's own EP learner with gated credit, untuned, reaches **0.756 / 0.861 / 0.739** (seeds 45011 / 45030 / 45022).
  - The sealed Abelian arm scored **0.44**; the non-Abelian wire scores **0.97** under the same learner.
- **Without that input, the cap is a theorem, not a finding:**
  - Bare Abelian and AdditiveWM states decode at only 0.44–0.56. A ceiling of 0.5 follows from permutation invariance.
  - So the "vs Abelian" and "vs Additive" margins are guaranteed, not empirical.
- **Scope text:** `REPORT.md:114` and `PROTOCOL.md:27` scope out only discrete event counters. They do not mention access to the current input.
- **What survives:** a real advantage of about +0.18 over Abelian-plus-input under the same learner.

**B2: the beat-tagged torus comparator is handicapped by its period grid.** This affects S2 and the CTH-4 primary.
- **Grid:** the dev grid only tries periods of 6–12 ticks (`d450_probes.py:179`), shorter than the 28–38-tick episodes. CTH-4 inherits period 12 (`:2052-2053`).
- **CTH-2:** with periods of 80 or 160 ticks, the decoder reaches **0.97–1.00** and the untuned learner reaches **0.65–0.86**, against the sealed 0.258. S2's +0.688 margin is inflated.
- **CTH-4:** with a 160-tick period, the torus scores **0.917 / 0.861 / 0.944**, against the endogenous arm's 0.917 / 0.982 / 0.982. **Seed 45011 is an exact tie.**
- **Impact:** the CTH-4 primary margin of +0.257 drops to roughly +0.05.
- **This was a question you asked directly:** whether this comparator was "non-crippled and fairly dev-tuned". It was not.

## 3. Majors

**M1: in CTH-1 the write-protected latch does nothing in the task.**
- **Census:** across about 53,000 active ticks (3 seeds), **0** ticks outside the decision tick have a resonance score ≥ 0.01; the maximum is 0.0014.
- **Ablation:** removing the latch term (`d450_body.py:589-590`) gives **1.0 / 1.0 / 1.0**, identical to the full arm.
- **Why detection is trivially perfect:** the stream generator never repeats a symbol on consecutive distractor ticks (`d450_probes.py:279-281`).
- **What this means:** the whole effect comes from the 2-tick resonance gate. The write-protection is only tested in a synthetic unit check.

**M2: in CTH-3 and CTH-4 the regime is planted by the test harness in the starting internal state, and the stateless comparator has no information by construction.**
- **CTH-3 setup:** the harness sets the starting state per regime: pre-lit pair at 1.15 plus phase lock for Cold, a stale unit at 1.45 for Hot, quiet for Critical (`:1132-1165`). The target changes with the regime even though the input is identical (`:1206-1221`).
- **CTH-4 setup:** every trial restarts from the harness's phase-specific state (`:1655-1697`, `:1820`). Measured values (max amplitude / starting coherence) by phase: Cold 1.15/0.99, Critical 0.14/0.17, Hot 1.45/0.17. Only the synaptic bank and the h̄ setting carry over between trials.
- **Consequence:** an open-loop arm given the **true** schedule scores **0.935 / 0.991 / 0.981**, the same as the endogenous arm (0.917 / 0.982 / 0.982). The closed-loop advantage amounts to reading the planted phase label each trial.
- **Disclosure gap:** the report's "a_bg = 0.14 identical" receipt (`REPORT.md:34`) leaves out this channel.

**M3: the CTH-4 Abelian comparator is capped by an algebraic identity.**
- **Measurement:** the paired keys (AB/BA and the other twins) are identical, with ‖Δ‖ about 3e-15 (`:1603-1612`).
- **Consequence:** this forces sequence recall to 0 and Day-1 wire-slot retention to 0.5.
- **Impact:** it is the best comparator in 13 of 20 seeds, so most of the primary margin is guaranteed rather than measured.

**M4: §6 claims all 8 gates are "strictly falsifiable"; only 2 are free of built-in guarantees.** For each gate:
- **G1:** the "vs T0" term is guaranteed, since t_cue ≥ 2 means the t=0 mask only ever sees distractors.
- **G2:** it includes Abelian/Additive (capped at 0.5 by identity), OneStep (capped at 1/3) and the handicapped torus.
- **G3–G5:** the stateless halves are zero-information by construction; stateless is the best comparator in all 20 seeds.
- **G7:** it compares against the open-loop arm (a replay of the dev schedule, so it matches fresh schedules only by chance), the stateless arm, the handicapped torus, and the identity-capped Abelian arm.
- **Clean:** only **G6** (CTH-4 life components) and **G8** (over-imprinting clones) are fully empirical.

## 4. Minors

1. **CTH-1 single-tick marginals are not identical.** On in-subspace purity, cue second ticks are separable from distractors with AUC **0.67–0.68** (`:298-304`). ‖Px‖ itself is matched (AUC about 0.5).
2. **AdditiveSlotWM is learner-limited.** It scores 0.241 against its own information ceiling of about 0.5, which inflates the reported "+0.70" margin.
3. **`OpenLoop_CorrectPhase_DevFit` is misnamed.** It replays the dev schedule, so it scores 0.689 on dev and 0.355 on fresh seeds.
4. **CTH-3 "unsupervised" k-means is seeded at the known regime locations** (`:2344`). Calibrating each pure cluster by its regime-specific reward is equivalent to using labels.
5. **CTH-3 "dynamical emergence" is partly real.** Cold is already readable at t=0 (coherence about 0.99). The probe dynamics are what separates Critical from Hot: purity goes from 0.667 before the probe to about 1.0 after it. That is real credit.
6. **The parity unit check only covers seed 45011.** 45030 now independently verified.
7. **CTH-4 Hot-phase utility is close to a "T > 0" test** (`:1938`).

## 5. Verdict per rung

| Rung | Verdict | What is needed |
|---|---|---|
| CTH-1 | **APPROVE_WITH_SCOPING** | Retitle the mechanism as a content-detected 2-tick resonance gate. Either add a no-latch ablation or add decoy persistent repeats so the latch is actually exercised |
| CTH-2 | **MAJOR_REVISIONS** (B1, B2) | Withdraw "necessity" or redesign: add ABA/BAB-style words or delay the readout past post-cue distractors. Add the Abelian-plus-input comparator. Extend the torus period grid to at least the episode length |
| CTH-3 | **APPROVE_WITH_SCOPING** | Every probe you asked for passes. Disclose that the regime is planted in the starting state and that the stateless comparator has zero information by construction |
| CTH-4 | **MAJOR_REVISIONS** (B2, M2, M3) | Re-tune the torus period, relabel the Abelian contrast as an identity, rename the open-loop arm. Either carry oscillator state across trials or disclose the per-trial reset. S4 is honest and physical, so keep it |

**Path to approval:**
- Rescope CTH-1 and CTH-3.
- Rescope or redesign CTH-2.
- Extend the torus period grid on the dev seeds, re-lock, and rerun on a fresh disjoint seed block.
- Rewrite the §6 gate table to separate built-in guarantees from falsifiable residues.

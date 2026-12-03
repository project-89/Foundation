# d448 (Stage S12): live-probe referee verdict

**VERDICT: `MAJOR_REVISIONS`: 2 Blockers / 5 Majors / 7 Minors**

Custody, the lock, parity and the statistics are all clean and reproduce bit-for-bit. All four primary results are real against the comparators that were pre-registered. The problems are in what the rungs claim:

- **WAD-2 and WAD-3:** each oscillator gives exactly the same decision as a threshold or argmax rule. A simple rule given the same information ties or beats it.
- **WAD-1:** about two-thirds of the headline margin comes from a weak commuting comparator.
- **WAD-4:** the primary contrast tests memory against no memory, not language detachment.

Every probe ran as an inline `python3 -I -c` from `/tmp`. Nothing was written to the repo. The plan-file write was blocked in this session, so the verdict is here only.

## Custody and statistics (all pass)

| Check | Result |
|---|---|
| `run_d448.py --verify-lock` | `12/12`, `lock_sha256 e8ec3478…` |
| Commit 2 contents | Adds only `REPORT.md`, `parity_receipt.json`, `results_fresh.json`. No locked file touched; worktree clean |
| Independent seed **44830** | `python3` and `python3 -O` both give sha `6ad2e388…`, identical to the sealed per-seed row |
| Wilcoxon recomputed with my own code (2^20 enumeration) | Raw p = `1.907e-06` for three primaries; `9.537e-05` for WAD-2 (19 non-zero diffs, 18/1/1) |
| Holm and BH-FDR | Holm `7.63e-06` ×3 and `9.54e-05`; BH q `1.907e-06` ×4. Exact match to the sealed values |

## Blockers

**B1 — WAD-2: the oscillator is a threshold, and the threshold baseline the d440 review required is missing.**
- The d440 review's fix for B2 said: "Include a TrivialAbstain/threshold baseline in the confirmatory family" (`d440…/reviews/OPUS_5_5_R1_REVIEW.md:34`). The REPORT claims "Curing `d440 B1/B2`" (`REPORT.md:44`), but the comparator set at `d448_worlds.py:569-574` has no threshold arm.
- The two-oscillator gate returns wait exactly when `g_wait > g_speak` (0 mismatches in 3000 random tests). Both drives are fixed before the ODE runs (`d448_body.py:668-669`).
- On fresh trials, LiveMind's decisions are a pure threshold on s: the largest s that waited was 1.45425, the smallest s that spoke was 1.46001.
- The 8-oscillator readout picks the same class as a raw cosine argmax on every fresh trial.

Plain thresholds, tuned on dev seeds, evaluated on fresh seeds (LiveMind = 0.7332):

| Threshold on | Fresh utility | LiveMind W/T/L |
|---|---:|---:|
| s | 0.7342 | 6/13/1 |
| raw top cosine (no oscillator at all) | **0.7479** | 10/1/9 |
| top1 − top2 cosine margin | 0.7310 | 7/10/3 |

**B2 — WAD-3: the primary comparators ignore content, and a one-line rule ties or beats LiveMind.**
- `comp_max` (`d448_worlds.py:812-817`) leaves out the only arm that looks at content, `NoReplay` (0.7691). With it included, the mean margin falls from +0.416 to +0.223.
- The three-way oscillator returns the same mode as `argmax(u_l, u_r, 0)` (0 mismatches in 3000).
- The two-sample coherence separates event types perfectly: noise coherence tops out at 0.597, real events start at 0.887.
- Equal-budget heuristic, enforced by the same `apply_mode`: learn if coh > 0.5 and nov > 0.5; replay every k-th tick, with k tuned on dev to 4. On fresh seeds it scores **0.9972 against LiveMind's 0.9917**, and LiveMind goes **0 wins / 18 ties / 2 losses**. It used at most 23.95 energy and 20 slots.
- The dev objective is saturated: 81 of 256 grid configs score 1.0 on dev.

## Majors

**M1 — WAD-1: `AbelianNonId_Core` is not the strongest commuting comparator.**
- The "exhaustive best of 60 group laws" search ties actions and disturbances to one shared Z₆ map. In that setup involutions get the wrong inverse, so the comparator fails even when the state is already the identity element.
- I built a fully commuting Z₆ ⊂ SO(12) family: all 12 operators commute pairwise, none is the identity. It uses separate action and disturbance shifts, `sL[a] = −φ(a⁻¹)`, and the labelling φ was selected on dev.
- On fresh seeds it scores **0.6976, against 0.3319** for the sealed Abelian comparator. LiveMind still wins 20/0, but the margin drops from +0.534 to **+0.176**.
- What remains is concentrated on non-commuting pairs: this comparator scores 0.872 on commuting pairs but 0.282 on non-commuting ones. So the non-Abelian effect is real, just about 3× smaller than reported.

**M2 — The system is handed the true model, and this is not disclosed.**
- WAD-1 and WAD-4 cores get the exact S₃ multiplication table and the world's true observation prototypes (`d448_worlds.py:333-337`, `856-857`). WAD-2 perception gets the true class prototypes (`:424`, `:485`). Nothing is learned in WAD-1, 2 or 4.
- WAD-3 is supervised: every Learn writes the true one-hot label, and noise distractors carry a random class label (`:639-646`, `:746`). The "`T = 60` unlabeled ticks" wording (`REPORT.md:59`) is false.

**M3 — The WAD-4 primary tests memory, not detachment.**
- The binding comparator is `LeakyCore_Detached` on 20/20 seeds. Its action trace is identical to a memoryless `S3WorldCore` (fresh uniform prior every tick) on 20/20 seeds.
- So the primary is "Bayes filter with memory vs. without memory", the WAD-1 effect again on another salt. S4 is the same comparison by construction.
- Detachment is guaranteed by the architecture. It is correctly filed as a unit check (`run_d448.py:147`).
- LeakyCore does really parse its own English output (`d448_worlds.py:937`, `d448_lang.py:312-350`). But the class is built with no memory register, so passing `None` (`d448_worlds.py:952`) amounts to deleting its state.

**M4 — The language interface fills two fixed templates.**
- The grounding mask leaves about one allowed token per content slot. Replacing the "autoregressive prior" with random Dirichlet noise changed content tokens in only **5/144** utterances.
- The verb comes from a discourse counter, `(act + phase) % 4`, and counts as "grounded" only because it is added to the grounded set (`d448_lang.py:236-246`).
- A core with no state at all, reading only the outside disturbance clue, produces **33–35 distinct utterances per seed** and passes the ≥16 diversity gate.

**M5 — Three of the six empirical gates are fixed by construction or carry no evidence.**
- #4 (diversity): passed by a core with no state (M4).
- #5 (Leaky collapse range): the collapse is guaranteed by building an agent with no memory.
- #6 (winner_mass ≥ 0.80): every decision is an argmax whatever the mass, so the gate says nothing about decisions.
- The heading "Zero Analytic / Architectural Tautologies" (`REPORT.md:89`) overclaims.

## Minors

- **m1:** `d448_body.py` selects winners with comparison chains (`:296`, `:328-333`), even though `:27` claims zero discrete max-index selection. The AST audit cannot see these.
- **m2:** `FixedNorm_Gate` is identical to `AlwaysWait` on 20/20 seeds (std of the norm ≈ 9e-17). It is honest, but it is a duplicate.
- **m3:** The WAD-3 dev choice is the first of 81 tied configs, at the grid corner. Across the ties, fresh scores range 0.975–1.000; the selected config scores 0.9917, below the median. Benign, but not disclosed.
- **m4:** Gates are judged on 20-seed means only. Abelian viability is below 0.30 on 7/20 seeds (minimum 0.236). WORLD-1 asks for a margin on every seed; the per-seed minimum of `perm_obs_div` is 0.466, so that part passes.
- **m5:** The ObsReplay null replays a world where no actions are taken (`d448_worlds.py:222`), so it sits at chance (0.163).
- **m6:** WAD-3's drift signal reads the whole archive every tick at no energy cost (`d448_body.py:763-775`). The H1 heuristic shows drift isn't needed anyway.
- **m7:** The REPORT doesn't say that WAD-2's fresh result is 18/1/1, with seed 44816 at −0.0525, which makes the dev-screen count 3/4.

## Specific checks you asked about (no issues found)

- **Budgets:** Every arm stays within E ≤ 24.0 and ≤ 20 slots; `apply_mode` enforces this (`d448_body.py:818`, `:834`). No hidden off-budget writes.
- **Shared readout:** The WAD-2 baselines use the same 8-oscillator readout as LiveMind (`d448_worlds.py:514-520`, `:555-560`).
- **Nulls:** `ShuffledEvidence` and `RandomMatched` are implemented honestly.
- **Purity:** The body uses no matrix factorisations, and there are no `if arm`/`if regime` branches.

## Per-rung scoping

| Rung | Assessment |
|---|---|
| **WAD-1** | **Earnable with scoping.** Disclose that the S₃ law and observation prototypes are hand-coded. Report the stronger commuting comparator; the margin to claim is about +0.18, not +0.53. |
| **WAD-2** | **Not earned as oscillator agency.** What holds is "a calibrated confidence threshold beats fixed policies". Re-register with tuned threshold baselines in the primary family and run on new fresh seeds. |
| **WAD-3** | **Not earned as three-way oscillator superiority.** Re-register with content-aware heuristic comparators, include `NoReplay` in `comp_max`, and make the task harder so dev scores don't hit the ceiling. |
| **WAD-4** | **The invariance unit check is valid. The primary should become a sanity check.** Describe the language part as a deterministic two-template slot filler. A real detachment test needs an agent that has its own memory and also sends part of its state through language. |

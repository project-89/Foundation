# Stage S11-v2 (`d451`): Round 1 hostile forensic referee report

## Overall verdict: **REJECT** (organ promotion). **2 Blockers / 5 Majors / 7 Minors**

The record itself holds up. Custody, the 19/19 lock, bit-exact determinism and the exact statistics all reproduced live. The self-reported `OVERALL FAIL` is genuine and binding.

The four organ claims do not hold up. Under live probing, the named mechanism in each rung is either causally inert or not needed:
- **W24-1:** the pacemaker behaves exactly like a mod-9 tick counter.
- **W24-2:** the continuous SO(48) wire does no better than a 16-entry symbolic lookup table.
- **W24-3:** the FoldCoreArchive can be replaced by archive-free offline composition with almost no loss.
- **W24-4:** the PoE / 4-phase language layer has no effect on the output.

Three of the four primaries collapse to ≤ +0.015 when one fair comparator is added. I accept the sealed record as an honest FAIL. I reject it as earning THOUGHT, N2, ARCHIVE or LANGUAGE.

| Rung | Reported primary | One added fair comparator (fresh seeds, diagnostic only) | Main minus that comparator | W/T/L |
|---|---:|---|---:|---:|
| W24-1 | +0.249 | None found. Abelian with τ re-swept peaks at 0.668 vs 0.665 locked | still ≈ +0.25 | — |
| W24-2 | +0.357 | `SymbolicTable16` + StrictMin relaxation, same locked dt | **0.0000** | 1/18/1 |
| W24-3 | +0.214 | Archive-free backward-recall sleep, using only the awake arm's own live arrays | **+0.015** | 13/2/5 |
| W24-4 | +0.187 | SentenceGate with 1024 samples (temp 0.9) | **+0.0016** | 2/18/0 |

These are post-hoc falsification probes. They cannot serve as confirmatory results in either direction.

---

## 1. Custody, lock, determinism and stats: all PASS (live)

| Check | Live receipt |
|---|---|
| Commits | `987808890` (lock) contains 15 files and no fresh outputs. `478bb6d45` adds only `REPORT.md`, `results_d451.json`, `audit_extract.json` and `artifacts/py_pyo_parity.json`. No locked file was touched. |
| `--verify-lock` | `verified: true`, **19/19**, `lock_sha256 = 0784cae6…ee869`, `selection_sha256` verified. |
| Fresh seed **45130** under `-I -B` and `-I -B -O` | Both give sha `8157b0dd…b535`, which equals the sealed `per_seed` row **bit-exactly**. |
| Exact Wilcoxon | Brute-force enumeration of all 2^20 sign patterns gives p = 2/2^20 = **1.907e-06** for all 8 contrasts, all 20/0/0. |
| Holm (m=4) and BH (m=4) | **7.629e-06** and **1.907e-06**, both exact matches. |
| max \|r(Primary, Secondary)\| | **0.826952**, pair (W24_3, S3), exact match. Spearman is 0.809. |
| Body purity | My own AST scan of `d451_body.py` found 0 banned names and 0 forbidden imports. All 32 `If`/`IfExp` tests are numerical guards, physics thresholds or DFA logic. None is keyed to an arm, regime or oracle. The raw-text hits (`eigh`, `scipy`, `pickle`, `det(`) are all docstring or identifier substrings. |
| Hygiene | All probes were piped through stdin from `/tmp` with `-I -B`, so no probe files were written anywhere. `git status --short --ignored` is empty at the end. |

Nit: `d451_lang.py` does not exist. The language code lives in `d451_probes.py:1036-1607` plus the body's PoE/DFA functions.

---

## 2. Blockers

### B1. W24-4: the LANGUAGE mechanisms are causally inert, and the primary margin is a compute-cap artifact

**What I found live (fresh seeds, n=20):**
- `Full_Integrated_Mind` is **bit-identical on 20/20 seeds** when the base-LM logits are replaced with random N(0, 25) garbage.
- It is also **bit-identical on 20/20 seeds** when the 4-phase DFA mask is removed from the generator. The oracle keeps the body's exact DFA.

**Why:** both grounding masks are one-hot on the grounded token (`d451_probes.py:1415-1419`, `:1449-1453`). PoE therefore emits a fixed template, and neither the LM nor the DFA influences the output.

**What Full's score actually measures:** its success equals sense accuracy. The correlation is r = 0.956, and ext − sense = −0.004.

**Where the margin comes from.** SentenceGate is the max comparator on 15/20 seeds. Its sample count was locked at the grid boundary, `w4_sg_nsamp = 64` (`touches_boundary = True`, grid at `:1856`).

| SentenceGate samples | Ext success | vs Full |
|---|---:|---|
| 64 (locked) | 0.696 | Full ahead by 0.19 |
| 256 | 0.842 | |
| 1024 | 0.889 | −0.0016, ties 18/20 seeds |

The comparator logits were also designed to hit target bands. The docstrings say so: "~40-55% on Known, ~65-72% overall … while still cleanly beaten" (`:1246-1248`, `:1282-1284`).

**What survives:** SPD sense disambiguation (0.894 vs 0.637 for diagonal whitening) and the live wiring from W24-3's matrix into the language stage.

### B2. W24-3: the ARCHIVE is not causally necessary (undisclosed)

**The archive is a pass-through.** The vault unfold returns the Day-1 means bit-exactly (20/20 seeds). Building `W_sleep` from the raw means, bypassing the vault, gives a bit-identical matrix (20/20).

**Sleep is a matrix product.** Without Lohe settling, `W_sleep = W_awake + η·W2·W1` to 2.2e-16 (`d451_body.py:780-785`, `d451_probes.py:934-938`).

**Archive-free variants nearly match it (fresh seeds, n=20):**

| Arm | Joint | A→C |
|---|---:|---:|
| Official `Sleep_TransitiveFoldCore_Archive` | 0.9056 | 0.924 |
| Self-composition `W + 1.15·W@W` (18,432 B, no archive) | 0.8979 | 0.881 |
| Backward-recall sleep using only `[W_awake, b_day2_mean, c_day2_mean]` | 0.8903 | 0.905 |

The backward-recall arm beats `AwakeEndOfDayOrth` by +0.207 (20/0/0). Together the two variants recover 93–97% of the sleep effect.

**The ablation meant to show the archive matters does not test it.** `Sleep_NoReplay_Ablation` is `W + 0.25·W2` (`:968`). That removes the composition step, not the archive.

**W24-4 doesn't need the archive either.** Driving it with the archive-free `W + 1.15·W²` gives ext success 0.8914, slightly above Full's 0.8906.

**What survives:** offline transitive composition (C3) beats causal awake learners.

---

## 3. Majors

**M1. W24-1: the pacemaker does no work beyond a clock.**
- Each episode is exactly 9 ticks at `dt = period/9` (`d451_probes.py:359, 398, 409`).
- Replacing `PacemakerOscillator` with a bare `n % 9 == 0` counter, with no oscillator integration at all, gives **identical result dicts on 20/20 fresh seeds** (accuracy 0.9198 both ways).
- `Pacemaker_AlwaysOpen_Ablation` overwrites `x_in` as well as `h_outer` with distractors (`d451_body.py:385-391`, `probes:402`). It therefore tests "don't overwrite the trajectory with noise", not autonomy.

**M2. W24-1: the comparators are algebraic caps but are presented as empirical nulls.**
- `StatelessEndpoint`: with the true operators, `M0 = M1` (1.0e-14), so this arm is a coin flip (53.6 ties per 96 episodes). S1 is therefore a constructional contrast.
- `SinglePath_Myopic`: blind to the k=2,3 templates by design.
- `AbelianCommuting` on the E/F commutator templates scores 0.489. An oracle commuting pair fitted to the *true* operators scores 0.494.
- The E/F template appears twice in `_W1_K23_TEMPLATES` (`:219-228`), so 46.7% of episodes are commuting-blind by construction.
- The genuinely empirical separation is on the AD/CB templates only (0.941 vs 0.717).
- `REPORT.md:35` gives `‖M0x0 − M1x0‖ = 2.43e-15`. That holds for the true operators only. Under the learned operators the arms actually use, the gap reaches 0.809 (seed 45130).
- The Abelian arm is fairly tuned: its τ sweep peaks at 0.668 vs 0.665 locked.

**M3. W24-2: the continuous SO(48) / non-Abelian advantage is not demonstrated.**
- The transport step is an exact {0, π}³ lattice translation chosen by `d4_group_apply(current_basin_index)`: 0/2000 violations (`d451_body.py:636-646`).
- The `SymbolicTable16 + StrictMin` hybrid equals the main arm exactly (above). The learned table is exact on all 16 entries (16.00/16).
- AltProcrustes and PowerPair are capped algebraically, because for commuting operators the `rf` and `fr` predictions are identical. The real AltProcrustes facts (commutator 2.7e-14, `tr_align` 73.97 > 42.98) therefore don't bear on the claim.
- What genuinely shows up is relaxation, through S2 (+0.42). Basin escapes are 11 vs 73 and do not depend on the action taken.
- `REPORT §6` frames the commuting arms as the test of "continuous-geometry advantage"; that framing is incorrect.
- The comparators are dt-fair. Their best values were AltProcrustes 0.447 and PowerPair 0.436, vs 0.434 and 0.430 at the locked dt.

**M4. The "zero analytic or constructional tautologies" claim (`REPORT.md:86`) is false.**
- Gate 5 is constructional. Setting `W_sleep := 0` reproduces `Diagnostic_AwakeMemorySwap` exactly (ext 0.4508, Known 0.000), because the awake A→C block is at chance by Thm 2(b).
- The comparator-side clauses of gates 1–4 are fixed by template mix, commutator identity or hand-set logits. Section 5 below classifies each clause.

**M5. S3 is nested inside the W24-3 primary, so the gate-6 FAIL is structural and binding.**
- Joint = (AB + BC + AC)/3, and the awake A→C scores sit at chance (0.090, 0.095, 0.091 vs 1/12 = 0.083). S3 is therefore a sub-component of the primary, and r = 0.827 is mechanical redundancy.
- This does not threaten either p-value; both sit at the floor.
- It does falsify the protocol's "strictly non-redundant" family claim (`PROTOCOL.md §4`).
- It cannot be waived after the fact. The dev rule couldn't catch it: dev checked within-rung only, at n=5, where W24_3 × S3 was r = −0.676.

## 4. Minors

- **m1. Locked RK4 step is unstable on two modes, and the interiority claim is noise-level.**
  - `w2_relax_dt = 0.95` is outside RK4's stability region for the λ = 3.5 modes: |R| = 2.169.
  - A 1e-3 perturbation grows to 0.15 after 12 steps, and 0 of 3832 in-basin starts converge to the root.
  - The unit check certifies dt = 0.08 × 80 steps instead (`d451_body.py:1084`), and the lock's `body_config` records an unused `n2_relax_dt = 0.08`.
  - The "strict interior" peak is 0.8625 vs 0.85625, a 2-episode difference out of 320.
  - Results are robust anyway: 0.843–0.850 across dt 0.18–1.10.
- **m2. Some comparator hyperparameters sit at grid boundaries.** `sg_nsamp = 64`, `pol_blind_thresh = 0.99` and `euc_shrink = 0.0` are all boundary values, while `all_core_strictly_interior` audits only main-arm parameters.
- **m3. Knowledge-gap detection is constructional.** The missing keys are exactly orthogonal to the stored keys (`a_unused_4`, `:807, 1145`). The margin is wide: minimum known energy 1.143 vs maximum missing 0.173, against a threshold of 0.52.
- **m4. Ground truth leaks into the generator in three places.**
  - `r_hat = ep["r_true"]` (`:1355`).
  - `MaskedRandomLM` reads `ep["is_known"]`.
  - The oracle shares the body's `interrog_run_4phase` with the generator, which makes the null's 100% syntax score tautological.
- **m5. The body's purity claim is overstated.** `readout_threshold_lit`, `current_basin_index` and `d4_group_apply` are discrete index selectors, despite the "ZERO … index-selection primitives" claim.
- **m6.** `REPORT §3` presents the endpoint-identity diagnostic as true-operator only without saying so (detail in M2).
- **m7. Gate-6 uses different rules in dev and fresh.** Dev's full max \|r\| was 0.912, which would have failed the fresh rule (`run_d451.py:464-465`).

---

## 5. Empirical gate falsifiability audit

| Gate | Genuinely empirical clauses | Constructional or algebraic clauses |
|---|---|---|
| G1 THOUGHT | `main ≥ 0.85` | `myopic ≥ 0.58` and `abelian ≥ 0.55` are set by template mix (30% k1, 46.7% E/F). `vsCompMax` is half algebraic. |
| G2 N2 | `main ≥ 0.80`, `vsNoRelax ≥ 0.30` (the only real N2 test) | `altProc ≥ 0.40` is about half the commutator cap. `vsCompMax` is algebraic on the commuting arms. |
| G3 ARCHIVE | `sleepJoint`, `sleepAC`, `awAB`, `rlsAB` | `vsCompMax`: comparator A→C is at chance by Thm 2(b). |
| G4 LANGUAGE | `full ≥ 0.80` (but this equals sense accuracy) | `vsCompMax` is a 64-sample cap artifact. The `sg`, `no4p` and `euc` floors are set by hand-tuned logits. |
| G5 Coupling | — | Entirely constructional (`W := 0` gives the identical result). Belongs in `unit_checks`. |
| G6 Non-redundancy | Design property | Genuine FAIL, structurally nested (M5). |

---

## 6. Per-rung verdicts

| Rung | Passes clean (live) | Needs scoping or withdrawal | Rung verdict |
|---|---|---|---|
| **W24-1 THOUGHT** | `M0 = M1` (1e-14), multiset `{r,r,f,f}`, I_outer drift 0, gate opens 96/96, Abelian τ not handicapped, primary survives every probe | Withdraw the pacemaker as a mechanism (M1). Reclassify the comparators and S1 as algebraic witnesses (M2). | **APPROVE_WITH_SCOPING**, as "multi-step rollout of learned non-commuting operators detects intermediate hazards" |
| **W24-2 N2** | S2 relaxation effect (+0.42), commuting pairs valid, dt-fair comparators | Withdraw the continuous SO(48) / non-Abelian advantage and the "zero teleportation" framing (M3). Primary collapses to 0.000 against the hybrid. | **SCOPE to S2 only**; N2 not earned |
| **W24-3 ARCHIVE** | nbytes 18,432 B on all arms, vault invariance, no leakage or Day-1/Day-2 cheat, awake comparators competent (AB ≈ 0.98) | Withdraw the ARCHIVE attribution (B2). The S3 FAIL is binding (M5). | **WITHDRAW ARCHIVE**; keep "offline C3 composition" |
| **W24-4 LANGUAGE** | `W_sleep` is genuinely consumed (no fallback), oracle scores surface tokens only, PolarityBlind is a real Z₂ test (polarity 0.48–0.50 at every threshold), Euc and No4Phase fairly tuned | Withdraw PoE / 4-phase / LANGUAGE (B1). Move G5 to unit checks. | **WITHDRAW**; keep SPD sense disambiguation + live wiring |

### Path to approval

Approval needs a new pre-registered stage on new fresh seeds. A sealed FAIL can't be revised into a pass.

1. **W24-1.** Build a task where a fixed counter would mis-gate, such as jittered or variable-length episodes. Report per-template results. Move S1 and the comparator floors into `unit_checks`.
2. **W24-2.** Put `SymbolicTable16 + StrictMin` and `exactD4 + StrictMin` into the max-comparator set. Use targets a 16-entry table can't represent (off-lattice, continuous, unseen elements). Lock dt at or below 0.79 and certify that regime.
3. **W24-3.** Put dev-tuned archive-free offline comparators (`W + ηW²`, backward-recall sleep) into the max-comparator set. Show archive necessity in a regime where `Wᵀ` can't recover the A-keys (interference, forgetting, capacity). Use a non-nested secondary, for example sleep vs archive-free sleep.
4. **W24-4.** Use non-one-hot grounding, so several tokens are admissible and the LM has to choose. Make the DFA necessary: grounding must not fix the syntax by itself. Use a learned base LM instead of hand-set logits. Report SentenceGate's full compute-vs-accuracy curve to saturation, and a "sense + memory template filler" baseline.

I made no changes. Everything ran read-only, and the worktree is clean.

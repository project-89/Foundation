# Software/Results Review — lmw2-35c7904bfeabc23a8bb330fcd75ac98d (NURSERY_GATE_V0_M1_D1)

**Verdict: PASS**

Role: software_reviewer (independent). Target: toy Candidate testing LMHYP-0009, claim ceiling
max_rung 0 (development evidence only). Run branch `codex/run-d75ac98d-20260926t001933z-117ab65e`.

## Binding / custody facts

- Candidate parent commit `82b9668c99...` is a genuine ancestor of `origin/main` (currently at
  `c2d47bba...`); `clean_main_seal.is_clean=true`, `status_porcelain_bytes=0` — the run started from
  an unmodified checkout of main.
- The three run-branch commits are minimal and additive: `9d15c5a9` adds only
  `result.json` + the operational receipt (no source-code changes); `1b001635` adds only the
  candidate object; `71b65aed` adds only the execution-close handoff event. `gate.py`/`organism.py`/
  `learners.py`/`world.py` are byte-identical to what shipped on main — the candidate did not quietly
  edit the instrument it was tested with.
- `work_spec.exact_commands[0]`, the manifest's `command`, and the receipt's `argv` are character-
  identical; `environment_sha256` (`42fe4e9f1d...`) matches across work_spec / receipt
  (`expected_environment_sha256` == `actual_environment.sha256`), `exit_code=0`, `passed=true`.
- No prior Decision or review object exists for this work_id — this is the first review.
- Roles: work_spec author (`codex-retention-sensitivity-v12-author`) and Candidate producer
  (`codex-retention-builder-v1-4`) are distinct actors; I am a separate reviewing session — the
  required author/producer/software_reviewer/decision_maker separations are respected.

## Attacks

### 1. Reproducibility — RESISTED
- `sha256(result.json)` at the raw run path == `content_inventory[0].sha256` in the candidate ==
  `sha256` of the git blob committed on the run branch: all three equal
  `8a59cd122718cccefb6303542a5dff258cdef24e6d238997fb43a69f14e4feb4`.
- I copied `experiments/lm_core/nursery_gate_v0` via `git archive` (repo left untouched — verified
  `git status` clean before/after) into the scratch dir and ran, with the pinned interpreter and the
  receipt's exact env vars (`PYTHONHASHSEED=0`, `LANG=C`, `TZ=UTC`, etc.):
  `python3.12 -I -B smoke_test.py` → `SMOKE OK`, `BLOCK KEYS OK` (drift = -∂H/∂θ by finite difference,
  checkpoint round-trips byte-exact, oracle block keys survive with correct type).
  `python3.12 -I -B gate.py --seeds 1 --out rerun_seed1.json` → every field for all 5 arms at seed 1
  (accuracies, `restart_answers_exact`, `restart_semantic_ok`, and all five `checkpoint_sha256`
  values) matched the official result **exactly**, byte for byte. This is a strong result: it
  reproduces not just accuracy but the full serialized physical state's hash.

### 2. Verdict arithmetic — RESISTED (one documentation-precision gap, immaterial here)
- Recomputed R2/R3/R4 for all 5 arms × 5 seeds directly from `result.json` rows using the thresholds
  in `gate.py`'s own formulas: zero mismatches against the stored `verdicts` block.
- R2 encodes "≥0.70 absolute and ≥+0.20 over both frozen and shuffled" as
  `A_after_A - max(fz, sh) >= 0.20`, which is algebraically equivalent to clearing both margins
  individually — correct, not a shortcut.
- **Gap found:** `GATE_SCOPED_v0.md` §3 says R4 requires "B meets R2['s criterion]" (i.e., arguably
  the full R2 bar, absolute + control margin). `gate.py`'s `ok4` only checks `B_after_B >= 0.70` —
  the docstring calls this out explicitly ("R4 B meets R2's **absolute** bar"), so it's a disclosed,
  self-consistent implementation choice, not a silent bug — but it narrows the frozen spec without a
  corresponding edit to `GATE_SCOPED_v0.md`. In this run it changed no verdict: the native arm's
  `B_after_B` (0.33–0.50) fails either way, and the oracle/scaffold arms' B-scores (≥0.95) clear the
  control margin trivially. Recorded as punch `R4_B_CRITERION_NARROWED_VS_SPEC` (P3).
- R3's "gain" is defined as gain-over-chance (`A_after_A - 0.25`), not gain-over-controls; the frozen
  doc doesn't disambiguate. Also immaterial to any verdict here (same punch/recommendation).

### 3. Learning-rule correctness — RESISTED
- `learners.EPShared.episode`: `contrast = (pair_observables(s_to) - pair_observables(s_aw)) / (2*nu)`,
  `K += eta*contrast - eta*decay*K` — exactly the claimed
  `ΔK = +η(⟨cos⟩_toward − ⟨cos⟩_away)/(2ν)` centered/symmetric-nudge EP form (common-random-numbers
  used for the two nudge branches, a legitimate variance-reduction technique, not a bias source).
  `s_to`/`s_aw` come from nudging only the output (`L`) block toward the target consequence with
  `+ν`/`−ν`; this is the correct sign convention (README documents that the seed's *opposite* sign
  still "passed" only because its decoder is phase-invariant — a good, honest historical note).
- Symmetric: `K[:] = 0.5*(K+K.T)` after every update. Diagonal-zero: `np.fill_diagonal(K, 0.0)`.
  Capped: `np.clip(K, -entry_cap, entry_cap)`. All three enforced every episode, confirmed by reading
  the code and independently by `smoke_test.py`'s single-cue learning check.
- `organism.drift` (`-∂H/∂θ` for `H = -Σ_{i<j} K_ij cos(θ_i-θ_j)`) verified against a finite-difference
  gradient in `smoke_test.py`, and I ran it: it passes (`atol=1e-5`).

### 4. Answer leakage / oracle — RESISTED, with one disclosed scope limitation worth naming
- `EPShared.coupling()` is `org.coupling_for(cue if self.oracle else None)`; for `L-EP-shared`,
  `control:outcome-shuffled`, and `control:plasticity-frozen`, `self.oracle=False`, so the true cue
  index passed into `episode`/`respond` is discarded and only the single shared `org.K` is ever used
  — no address-oracle leak for the credited/control arms. `L-EP-oracle(diagnostic)` is the only arm
  that indexes memory by true cue identity, its name literally says "(diagnostic)", and `gate.py`
  computes its rungs but the manifest's `claim` never cites it for credit — consistent with
  GATE_SCOPED_v0.md §2b ("Oracle addressing may run only as a diagnostic arm, and it never counts
  toward a rung").
- `L-scaffold(digital)` (explicitly non-native) derives its training label the same way the native
  arm derives its nudge target — from `consequence`, not from `cue_idx` — so it has no informational
  advantage over the native arm; the comparison is fair.
- **Scope limitation (disclosed, not a leak):** the "consequence" delivered every training episode is
  always the objectively-correct `world.outcome_codes[rule[cue]]`, independent of what action the
  learner would have taken — i.e., milestone 1 does not actually run an act→observe-consequence loop;
  it hands the correct target pattern as an EP nudge every trial (a per-site clamp of the consequence,
  which is exactly one of the two channel forms the `NullBroadcast` design rule permits — so it is
  *formally* legal, just not the literal "acts, world returns a consequence" story told in §2 prose).
  `README.md` discloses this precisely under "Not in milestone 1: **Consequence-by-action**
  (reward-gated contrast)... milestone 2." Because it's disclosed and the claim statement never
  asserts action-contingent consequences, I do not treat this as an overclaim — but a reader should
  know that "learn from observed consequences" in the manifest's question currently means "learn from
  the (always-correct) target pattern," not exploration-driven credit assignment.

### 5. Controls — RESISTED
- `control:plasticity-frozen` (`Frozen.episode` is a hard no-op) cannot learn by construction; its
  `A_after_A` sits at 0.23–0.28 (chance 0.25) across all seeds — behaves as intended, not a strawman.
- `control:outcome-shuffled` nudges toward a uniformly random `outcome_codes` entry, uncorrelated with
  the true cue; its `A_after_A` sits at 0.22–0.31 across seeds — noise around chance, no systematic
  learning leaking through the shuffle. Neither control ever comes close to clearing R2.

### 6. R3 restart — RESISTED
- Checkpoint (`Organism.checkpoint_bytes`) serializes `phys`, `K`, `blocks` (JSON-keyed, so
  int/tuple keys round-trip with their original type — checked explicitly by `smoke_test.py`'s
  "BLOCK KEYS OK" and the very defect (1) fixed vs. the prior unregistered dev run, which used string
  keys and silently emptied oracle blocks after restart), and the RNG `bit_generator.state`. This is
  the complete physical state per GATE_SCOPED_v0.md §1.
- The restart is a genuine new OS process: `subprocess.run([sys.executable, __file__,
  "--eval-checkpoint", ...])`, not an in-process reload (the in-process reload path exists too, as a
  separate cross-check, `A_restart_inproc`).
- The semantic check is non-vacuous: evaluation noise is drawn from a RNG seeded purely by
  `(eval_seed, ...)`, independent of the organism's own mutable `rng` stream, so pre-kill and
  post-restart evaluations see identical dynamics noise by construction — this fixes the prior
  unregistered run's defect (2), where noise came from the organism's own stream and R3 was
  conflating evaluation-noise variance with real forgetting. `restart_semantic_ok` (post-restart
  answers == pre-kill answers) and `restart_answers_exact` (subprocess answers == in-process-reload
  answers) are both `true` for every native arm/seed in the official result, and I reproduced the same
  `true`/`true` plus identical `checkpoint_sha256` independently at seed 1.

### 7. Statistics / scope — RESISTED
- 5 seeds, `EVAL_REPS=24 × 6 cues = 144` held-out queries per set (A or B), matching the review brief.
- Conclusions checked against the data: `L-EP-shared` shows real, control-beating learning (gain over
  frozen/shuffled of 0.19–0.38 across seeds) but never reaches the 0.70 absolute bar (max 0.65) →
  R2 fails all 5 seeds, correctly; `R4` fails because `B_after_B` never exceeds 0.50; `R3` passes for
  every seed because there is no decay/forgetting mechanism operating during the undirected delay
  (plasticity is episode-gated) — a real, restart-verified retention result, not a trivial one, since
  a broken checkpoint/restart would have produced a different number, not the same one.
  `L-EP-oracle(diagnostic)` clears all rungs (as expected — it's the "seed" design) but is correctly
  fenced off from credit. `L-scaffold(digital)` clears R2 but fails R4 (`A_after_B` falls well short of
  retaining 80% of A's gain in 4/5 seeds) — "scaffold forgets" is numerically supported, and its `R3`
  is reported as `null` (not `false`), which correctly encodes "not applicable" rather than "failed."
- I found no overclaiming language: `README.md` calls the whole milestone "creditless," and the
  manifest's `claim.statement` is scoped to "rung-by-rung pass/fail... no growth, capability, or
  substrate-advantage claim," matching `max_rung: 0`.

### 8. Other
- The unregistered dev run's two documented defects (oracle-block string-keying; evaluation-noise
  stream shared with the organism's own RNG) are both fixed in this codebase, and I independently
  confirmed both fixes (BLOCK KEYS OK; explicit `rng=dyn` decoupling in `evaluate()`).
- Aggregate accuracy means for `L-EP-shared` in this registered run (A 0.554, B 0.419, A-after-B
  0.431) closely track the old unregistered run's headline (A 0.56, B 0.42, A-after-B 0.43),
  confirming the two bug fixes changed measurement fidelity (restart/eval-noise semantics), not the
  underlying learning result.
- Administrative note in the manifest's `question` field (this work_id is a "dispatch-only
  replacement" of a withdrawn work item refused for `unknown_capacity_class` before any run) is a
  paperwork history note with no bearing on this run's validity — same exact command and sources.

## What this establishes / does not establish

**Establishes:** the registered command ran exactly as specified, against unmodified source, from a
clean main parent; the raw output is bit-identical to what's committed and independently
reproducible (including full checkpoint state hashes) on a fresh process with the pinned interpreter;
every reported rung verdict is arithmetically correct against the frozen thresholds; the EP update
rule, symmetry/cap/diagonal constraints, and the restart's completeness and semantic soundness all
match their documented claims; the two prior known defects are fixed; the controls are real controls;
no arm gains an unfair informational advantage; and the claim as stated (development evidence only,
max_rung 0) is not an overclaim of what the data show.

**Does not establish:** anything about growth, capability, or substrate advantage (explicitly out of
scope at max_rung 0); that "learning from consequences" in milestone 1 is exploration/action-driven
(it isn't — disclosed as deferred to milestone 2); or that the R4 B-criterion as coded is the same
thing the frozen GATE_SCOPED_v0.md literally says (it's a documented narrowing that happened not to
change any verdict here).

## Recommendation

Accept this Candidate's execution and result as reported. Before any future milestone-1 rerun is used
for rung *credit* (as opposed to development evidence), reconcile `gate.py`'s R4 (`ok4`) and R3
(`gainA` = gain-over-chance) implementations against `GATE_SCOPED_v0.md` §3 wording — either tighten
the code to the literal spec or edit the frozen doc to match the code — so the two documents cannot
drift further apart. No other change is required for this Candidate.

# Opus 5.5 Independent Audit — Mute-Home Part A Dev Rescue & Part B Pre-Registration Design

- **Model:** `claude-opus-5-5` (1 independent agent, `--tools ""`)
- **Cost (USD):** `$2.3990906`
- **Usage:** `{"input_tokens": 2, "cache_creation_input_tokens": 124779, "cache_read_input_tokens": 33153, "output_tokens": 69711, "output_tokens_details": {"thinking_tokens": 60481}, "server_tool_use": {"web_search_requests": 0, "web_fetch_requests": 0}, "service_tier": "standard", "cache_creation": {"ephemeral_1h_input_tokens": 124779, "ephemeral_5m_input_tokens": 0}, "inference_geo": "global", "iterations": [{"input_tokens": 2, "output_tokens": 69711, "cache_read_input_tokens": 33153, "cache_creation_input_tokens": 124779, "cache_creation": {"ephemeral_5m_input_tokens": 0, "ephemeral_1h_input_tokens": 124779}, "type": "message"}], "speed": "standard", "fallback_credit": null}`
- **ModelUsage:** `{"claude-opus-5-5": {"inputTokens": 2, "outputTokens": 69711, "cacheReadInputTokens": 33153, "cacheCreationInputTokens": 124779, "webSearchRequests": 0, "costUSD": 2.3990906, "contextWindow": 1000000, "maxOutputTokens": 128000, "thinkingTokens": 60481, "cacheCreationEphemeral5mInputTokens": 0, "cacheCreationEphemeral1hInputTokens": 124779, "canonicalModel": "claude-opus-5-5", "provider": "firstParty", "costBasis": "list"}}`

---

# Adversarial review: Mute-Home Part A (dev archive) and Part B pre-registration design

**Scope.** I reviewed only the six files you pasted. The bundle doesn't include `dynamics.py`, `gate.py`, `pacemaker.py`, `read_cert.py`, `census.py`/`census_results.json`, or the stored `d1233`/`d1244` artifacts. Any finding that depends on those files is marked **UNVERIFIED** rather than stated as fact. I ran nothing and edited nothing.

## Verdicts

- **(a) Part A as a dev-only archive: PASS-WITH-REPAIRS.**
  - Every number I recomputed matches.
  - The default-OFF identity evidence is strong.
  - However, REPORT.md makes four claims that its own raw data either contradicts or doesn't support.
  - Part A also never tests the one property that separates `unit0_phasor` from `power_ceiling`: the bell's phase.
- **(b) Part B draft: NOT READY TO LOCK.**
  - Two of the draft bars would probably fail even a fix that changes nothing (per-life `|Δ| ≤ 0.015`, and the uncalibrated null window).
  - One bar can pass with no evidence at all (B1 when a cohort has no homes in the mute band).
  - The confirmatory tool `read_cert.py` has never been run, even on dev seeds.
  - Cohort 3's baseline is itself a LEDGER item that is still open.

---

## 1. Part A: what holds up

I recomputed these and all match:
- **Mute home (ctx 3) changes:**
  - `slow_rel`: 0.8816−0.4012 = +0.4804 (`power_ceiling`) and 0.9081−0.4012 = +0.5069 (`unit0_phasor`).
  - `read_rel`: +0.7255 and +0.7614.
  - `ctx_eval`: +0.2500 and +0.1667.
  - Whole-life eval: +0.0026 and +0.0391.
- **Gate `train_success_B` (`power_ceiling`):** diffs (−.00347, −.01215, 0, −.00174) give a permutation p of 4/16 = 0.25 and t-CI [−0.0129, +0.0042]. `leak_eval` has 4/4 diffs of the same sign, so p = 2/16 = 0.125. The Holm floor is 8 × 0.125 = 1.0.
- **KG16 within-life tests:** the `unit0_phasor` non-mute mean |Δ| is 1.1042/7 = 0.1577, and Holm gives 7 × 0.1406 = 0.9844.
- **Wilcoxon edge case:** with only one nonzero diff, the code correctly returns p = 1.0. The Holm step-down is implemented correctly.
- **Identity is stronger than the report says.**
  - `smoke_unmodified.final.pkl` and `smoke_monopole.final.pkl` have the same SHA (`1a54fefc…`, 17,373,487 bytes).
  - Their traces also share a SHA (`4fe5608a…`).
  - Byte-identical pickles cover every pickled attribute, including `bank_resource` and RNG state. That is stronger than the field subset compared by `np.array_equal`.
  - Gate seed 101 also reproduces `d1244` field-for-field over the full run.

## 2. Part A: defects shown by the bundle itself

- **A1. False claim: "including `pacemaker.state`"** (§0.2 and §1.1).
  - `live_v1_head_parity_pacemaker_codepath_smoke.unmodified_vs_monopole_fields` lists exactly 10 fields, and none is `pacemaker.state`.
  - `compare_organisms_exact` skips the pacemaker silently when `org.pacemaker` is missing or its `state`/`z` attribute is 0-d.
  - So either the pacemaker isn't where the check looked, or it has no array state. Either way the claim is unsupported.
- **A2. The Pacemaker smoke probably never ran the pacemaker.**
  - It ran 4 trials with `pacemaker=64`. If 64 is a period, the pacemaker may never have fired.
  - No firing or tick count is logged.
  - Until a run covers at least one full period and logs a nonzero firing count, call this "config-load parity", not "code-path parity".
- **A3. Unsupported claim in §3:** "skipping the P=24 checkpoint and null passes does not alter a single bit."
  - The prefix check covers sequences 1–32 only. The P=24 checkpoint falls at sequence 384 of 768.
  - The cited `kg16_reconciliation` only checks each run against its own JSON. It does not compare the two harnesses.
  - `run_rescue` re-implements the normal eval pass directly on `org`, while `run_probe` uses `evaluate_copy`.
  - If `d1233`'s `final.pkl` was written after its checkpoint or null passes, and those passes advance `amp_mean`, then the baseline `slow_rel` includes eval dynamics that the candidate runs don't.
  - Until fixed, the KG16 baseline is a different harness from the candidates (cross-harness, not a twin).
- **A4. "Sole source of mute-home bell collapse" (§5) overclaims.**
  - With the fix, the mute home's `eval_rd_rel` is 0.7985 (`power_ceiling`) and 0.8432 (`unit0_phasor`).
  - That is below every non-mute home in the same life (0.931–1.114).
  - The slot-target law explains most of the deficit (0.17 → 0.80–0.84), but not all of it. Say "dominant source" and report the remainder.
- **A5. A behavioural rescue is not shown, but the executive summary puts it in bold.**
  - Under `unit0_phasor`, ctx 3 goes 3_8: 0.792 → 0.375 and 3_9: 0.250 → 1.000. That is a swap between the two targets, not restored discrimination.
  - The +0.167 change sits inside this life's own non-mute swing (mean |Δ| 0.158; worst case −0.4375 at ctx 7).
  - The physical rescue, by contrast, is clean: `slow_rel` rises +0.48/+0.51 while non-mute homes move at most 0.046.
  - Correct framing: a physical readout rescue in one life; the behavioural effect can't be told apart from closed-loop divergence.
- **A6. §6 says 2701–2708 are "verified unused".** `check_fresh_seed_availability` never searches that block.
- **A7. Interpretation: the dev Gate hardly exercises the bell.**
  - `train_success_A` is identical to every printed digit across all three arms on all four seeds. `frozen_A` is identical too.
  - Every accuracy endpoint sits at the 1.000 ceiling.
  - `unit0_phasor`'s `train_success_B` equals `monopole`'s on 3 of 4 seeds, even though the 6-trial live check shows `bank_state` already differs by 4.98.
  - So 20/20 rules out collapse, not regression. With 0 failures in 4 seeds, the 95% upper bound on the per-seed failure rate is 1−0.05^(1/4) ≈ 53%.
- **Minor issues to fix when regenerating the report:**
  - The `unit0_phasor` patch changes two lines, not one.
  - The f-string hard-codes literals that are never reconciled against data: `855`, "15 distinct seeds", `3/68 (4.4%)`, `1.26s` in §5, and "line 425".
  - `score_r15_from_raw` re-implements the Gate rungs but never asserts that its results equal `gate.seed_rungs`.
  - The stored references in `foundation-runs` are not hashed.
  - The bit-identity `.pkl`/`.npz` files are missing from the §7 provenance table.
  - Arm identity exists only in directory paths: every config is byte-equal to the FCXP0KSL reference.
  - Delete the p-value columns in §3.2. Pseudo-replicated p-values get quoted out of context whatever their label says.

## 3. Part A: code risks in the `unit0_phasor` patch (UNVERIFIED; close these before Part B)

- **C1. Phase correctness is untested, and Part A's metrics cannot test it.**
  - Every law normalises `|slot_target|` to `bank_scale`. `power_ceiling`, which carries no phase information at all, still reaches `slow_rel` 0.88.
  - So the amplitude metrics would look the same whether the target phase is the correct `arg(w0)`, the wrong unit's phase, or a constant.
  - Assert that `first_hidden + m*per_register == body.register_units(m)[0]` for every m. If the layout is blocked rather than interleaved, each bell tracks another register's unit. That would be a cross-register leak the amplitude metrics can't see.
  - Add a direct test: on lit slots, the circular correlation between the slow bank phase and `arg(w0_m)` should be about 1.
- **C2. Indentation hazard.**
  - The second replacement line uses a hard-coded 20-space indent, while the first line inherits the original line's indentation.
  - Suppose the original line sits deeper (say inside `if g > 0:` at 24 spaces) and is the last statement in that block. The patch still compiles, but it silently moves the assignment outside the condition.
  - Archive `patched_src` for each mode with its SHA and a unified diff, and AST-assert that the assignment's parent block is unchanged.
- **C3. Possible stage mismatch.**
  - The patch re-reads `state[b, …]` instead of reusing the local `w0` that feeds `power`.
  - If the state is updated in place earlier in the same loop iteration, `unit0_phasor` reads a different half-step than `monopole`'s `w0+w1` and `power` do.
- **C4. The rebuilt function may not match the original's compile settings.**
  - `njit(cache=False, nogil=True)` drops whatever options the original decorator set.
  - `_ORIG_GLOBALS` is a snapshot taken at import time, and Numba freezes globals at compile time.
  - Both problems are latent: identity held for the configs tested, but every new config needs its own identity check.
- **C5. Coverage is not proven.** "The bank differs" shows that at least one code path is patched, not all of them.
  - A module that bound `_steps` by name, or an njit caller that captured the old dispatcher, would keep running `monopole`.
  - Poison-pill test: a mode that sets `slot_target = NaN` must make the bank non-finite on every path (training, `respond(learn=False)`, Gate controls, and the pacemaker path).
- **C6. "Readout-only" is asserted, not measured.**
  - Report, for each field, the step at which the candidate first diverges from `monopole`.
  - If `substrate.state` or `body.C` diverge at the same step as `bank_state`, the bank feeds back into the dynamics and the fix is not readout-only.

**Required Part A repairs, cheapest first:**
1. Correct A1 and A4–A6 plus the minor text issues, then regenerate the report.
2. Run a Pacemaker smoke that spans at least one full period, logs a nonzero firing count, and records the pacemaker's state.
3. Run one full `replay_kg16 --mode monopole --per-combo 48`. It must reproduce `eval.target = 0.6640625`, every `by_combo` value, `ck48_rows == eval_rows`, and `d1233`'s `final.pkl` arrays, especially `amp_mean`. If it doesn't, relabel the KG16 comparison as cross-harness.
4. Close C1–C3: archived patched sources and diffs, the index assertion, and the phase-tracking test.
5. Close C5 and C6: the poison-pill test and the first-divergence map.
6. Hash the `foundation-runs` reference files, and re-run `monopole` Gate seeds 102–104 live.

## 4. A structural fact that should shape Part B

**Every bell target that preserves phase must go silent somewhere.**
- Setup:
  - The lit region `{|w0|²+|w1|² > θ}` retracts onto the 3-sphere S³, which is simply connected.
  - A target-phase law f that rotates with the global phase satisfies f(e^{iφ}w) = e^{iφ}f(w). So f winds once around every orbit loop φ ↦ e^{iφ}w.
- Contradiction:
  - Those orbit loops can be shrunk to a point inside S³, so f would have to wind zero times around them.
  - Therefore f must be undefined or discontinuous somewhere in the lit region.
- Corollary for laws that are also symmetric between the two units:
  - At w = (1, −1), symmetry gives f(−1, 1) = f(1, −1).
  - Phase-equivariance gives f(−1, 1) = −f(1, −1).
  - So f = 0 exactly at equal-amplitude anti-phase. Monopole's mute set is forced by its symmetry.

Consequences for Part B:
1. **`unit0_phasor` moves the singularity rather than removing it.** It shifts from `{w0 = −w1}` to `{w0 = 0}`: lit registers whose power sits mostly in unit 1.
   - Part A, the census and the draft bars all bin homes only by `|δ−π|`, so nothing measures the new locus yet.
   - That locus may be empty in practice (the census `single_u0` minimum of 0.929 is consistent with that), but this is unmeasured, not shown.
2. **`power_ceiling` is the only candidate with no singular set, and it pays by discarding phase.** That is the real trade-off. The head-to-head question is which singular set real organisms populate, and whether anything downstream reads bell phase.
3. **`unit0_phasor` differs from `monopole` on every home, not just mute ones.**
   - Its target phase is offset by arg(1+ρe^{iδ}) from monopole's (δ/2 at equal amplitude) on every home.
   - The offset is invisible to amplitude-only consumers only while δ is static.
   - Under live `write_keys`, or during carving, δ̇ ≠ 0. `monopole`'s target then rotates at ω₀+δ̇/2 while `unit0_phasor`'s rotates at ω₀. Low-pass bank amplitudes on non-mute homes diverge, and the property "only mute homes change" breaks.
   - Any phase consumer (`read_phase=True`, a pacemaker phase reference, or a key-writer reading bank phase) sees a per-home δ/2 offset.
4. **There is no gain mismatch by construction.** `|target|`, `g` and `bank_resource` are identical across laws. The real confounds are phase (point 3), timing (C3), the unit index (C1), and instrumentation (`read_cert` replay must know which `bank_target` to use).

## 5. Part B: answers to your questions

**Freshness.**
- Zero hits only shows that no filename outside the pruned directories matches `*_250[1-8][._]*` / `*_260[1-8][._]*`.
- What the search misses:
  - The pruned directories (`run-*`, `workers_*`, `research_*`, `rulings_*`, `lean_*`), which is where earlier runs are most likely to live.
  - Names like `seed2501`, `_2501t0`, or a directory named exactly `…_2501`.
  - Seeds that appear only inside JSON configs.
  - `foundation-scratch`, the study directories, and LEDGER/DESIGN.
  - Block 2701–2708 entirely.
- Real freshness means nobody has seen outputs from these seeds, so grep file contents as well as names.

**Power.**
- **Gate:** 8/8 passes with zero failures only bounds the per-seed failure rate below 31% (95%: 1−0.05^(1/8)). That is a "no catastrophic regression" claim, not equivalence.
- **Sign-flip floor:** two-sided 2/256 = 0.0078, one-sided 1/256.
  - Getting p ≤ 0.0167 needs essentially all 8 diffs with the same sign.
  - With m tests under Holm, the smallest possible adjusted p is m × 0.0078, so a family of 7 or more can never reject at 0.05.
- **Non-inferiority on `eval_target`:** with N=8, the one-sided 95% t lower bound is mean − 0.67·SD_Δ.
  - For 80% power when the true effect is zero, the margin must be about SD_Δ.
  - A margin of 0.015 is adequately powered only if the paired-twin SD is ≤ ~0.015. At SD 0.03, power is about 30%. SD_Δ is unknown, so calibrate it before locking.
- **Efficacy:** the physical effect is huge (0.40 → 0.90), so power depends on exposure (enough mute-band homes), not on effect size.

**Arms.**
- `monopole` twin: mandatory.
- `unit0_phasor`: the sole confirmatory candidate.
- `power_ceiling`: a pre-declared exploratory third arm, outside the confirmatory family.
  - Its value is as the singularity-free control: if some `w0≈0` home collapses under `unit0_phasor` but not under `power_ceiling`, that settles the question.
  - Run it on the Gate cohort, which is cheap. Add it to Cohort 1 if the extra compute is affordable (8 more runs at about 9.4 h each).
  - Add a no-switching rule: if `unit0_phasor` fails and `power_ceiling` passes, that is a new hypothesis and needs a new seed block.
  - Make no claim that `unit0_phasor` beats `power_ceiling`; N=8 can't support it.

**Multiplicity.**
- Promotion is conjunctive (every component must pass), so use an intersection–union test with each component at its own α. Holm adds nothing there except lost power.
- Use Holm only for separate "any of these" claims, keep that family to 3 at most, and expect it to fail at N=8.

**`write_keys`.** Lock `"none"` everywhere and exclude live `write_keys` from the claim (see §4.3).

**Pacemaker.** Leave it out of this promotion.
- Cohort 3's baseline (`monopole` + pacemaker 64 + `one_turn` + `write_keys` none) is the very join the LEDGER still lists as owed. A failure in Cohort 3 couldn't be attributed to either change.
- Suggested order:
  1. Dev pacemaker coverage, plus a dev Gate on seeds 101–104 under every arm.
  2. Close the `monopole` join under its own pre-registration.
  3. Only then, if wanted, run a 2×2 design on 2701–2708 (pacemaker off/on × `monopole`/`unit0_phasor`) so the interaction can be estimated, with `pacemaker=64, cycle="exact", one_turn=True` locked by config hash.

**Problems with the draft bars in §6.**
- **B1:**
  - It passes with no evidence if a cohort has no band homes.
  - It is undefined for non-context homes: `read_rel` exists only for context homes, and the `slow_rel` denominator is the median of the other context homes.
  - It is relative, so it would hide a global drop in amplitude.
- **B2:**
  - "Mean ≥ −0.015" is a point estimate, not a non-inferiority test.
  - A per-life `|Δ| ≤ 0.015` would very likely fail from closed-loop divergence alone: the dev run shows context swings up to 0.44 and a whole-life Δ of 0.039.
  - "Non-mute life" must be defined from the `monopole` arm only, because homes re-carve across arms (ctx 6 moved from h55 to h89 under `power_ceiling`).
- **Nulls in [0.15, 0.35]:** the window is uncalibrated. The dev Gate controls swing outside it on the baseline itself (`monopole` `shuffled_B` 0.104; `unit0_phasor` 0.021).
- **B3:** `read_cert.py` has never been run, even on dev seeds. Replay will report non-identical unless it reconstructs `bank_target`. `max_column` and `C6` may assume monopole normalisation.
- **Cohort 2:** 40/40 is saturated and can't detect a regression short of collapse.
- **Scale:** the first-ever 32-back P=256 run of `unit0_phasor` would happen on confirmatory seeds.

## 6. Part B pre-registration sign-off checklist (all MUST-INCLUDE before locking)

**A. Pre-lock engineering (dev seeds only)**
1. Implement `bank_target` in the repo as an integer argument or as separate dispatchers, never as a module global. Numba freezes globals at first compile, so a global would silently run the wrong arm in multi-arm processes.
2. Add a pure helper with unit tests:
   - `|target| = bank_scale`;
   - the target rotates with the global phase;
   - the `monopole` path is bit-equal to the old expression.
3. Default-OFF identity at the frozen commit versus its parent:
   - pickle-SHA equality on smoke seed 105;
   - Gate seed 101 equal to `d1244`;
   - the KG16 prefix equal to `d1233`;
   - on every step loop the locked configs actually use, with the loop logged.
4. Bridge identity: the in-repo `unit0_phasor` (and `power_ceiling`, if used) reproduces the Part A monkeypatch bit-for-bit. If it can't, document why and re-run the dev evidence on the in-repo build.
5. Close C1–C6.
6. Statically audit every consumer of `bank_state`/`slot_target` and classify each as amplitude or phase. Put the result in the lock.
7. Log per-unit amplitudes so `r0 = |w0|²/power` can be computed per home. Add an `r0` stratification to the census of stored lives; it costs nothing.
8. Dry-run `read_cert.py` on dev seeds for every arm.
9. Dev pilot at full scale: one 32-back P=256 dev life × {`monopole`, `unit0_phasor`}, with the full instrument stack and the analysis script run end to end.
10. Calibrate the chaos floor (SD_Δ):
    - same-seed, different-`noise_tag` pairs from stored lives (free);
    - a rounding-only placebo twin at depth 16 on dev seeds;
    - set N and the margin for 80% power; if N must exceed 8, widen the seed block (2501–2516) before locking.
11. Calibrate the null windows on stored `monopole` lives (at least 95% coverage), or drop them.
12. Gate sensitivity positive control: a deliberately broken bell (`bank_channel=0` or a random-phase target) must fail the Gate or shift its continuous endpoints. If it doesn't, describe the Gate as bell-insensitive.
13. Part A repairs 1–6 complete.

**B. `PREREG_LOCK.json` contents**

14. Commit SHAs for both worktrees, both clean; SHAs for the analysis script (tested on the pilot) and the metric functions.
15. Environment: Python, numpy, numba and llvmlite versions; OS and CPU; all environment variables (`HISTORY_VOCAB=16`, `ORGANISM_SPARSE=0`, `ORGANISM_NOISE_THREAD=0`, thread counts); a fresh Numba cache. Every output records its environment, config hash and `bank_target`.
16. Frozen per-cohort config files with SHAs, not read from `d1244` at runtime, with `bank_target` inside the config.
17. Seed blocks plus reserve blocks, and the freshness search (content grep, no unexplained prunes, all roots including 2701–2708) with its output hash.
18. A claim-scope sentence: standing config, `write_keys="none"`, no pacemaker, `read_phase=False`, 32-back and Gate FCXP0KSL, with the exclusions listed.
19. Arm roles and the no-switching rule.

**C. Endpoints and decision rules**

20. The B1 population and formulas written as code: which homes, the ≥64-presentation rule, δ from key vectors, the per-arm `slow_rel` denominator, and a `read_rel` definition for non-context homes.
21. Exposure: at least N_min pooled band homes (`|δ−π| ≤ 0.0633`) from at least k lives. Otherwise the result is INCONCLUSIVE and the extension block runs.
22. Assay sensitivity: the `monopole` arm must show at least M band homes with `slow_rel < 0.65`. Otherwise INCONCLUSIVE.
23. Safety on the new singular set: no lit home with `r0 < r*` and `slow_rel < 0.65`.
24. Absolute guard: the non-mute median `slow_mean` under `unit0_phasor` is within ±X% of `monopole`'s.
25. Behavioural non-inferiority: paired life-level Δ`eval_target`, one-sided 95% lower bound ≥ −m, with the method named. No per-life `|Δ|` bar.
26. Mute/non-mute life classification taken from the `monopole` arm only.
27. Gate: 8/8 R1–R5 in both arms, plus continuous non-inferiority on `train_success_B` and `leak_eval`. State the 31% bound.
28. `read_cert`: 8/8 `replay_identical`, `max_column ≤ 2.0001`, `C6 = 0`, in both arms.
29. Decision rule: intersection–union with a PASS / FAIL / INCONCLUSIVE table. Secondary claims go in a Holm family of 3 at most (6 is the hard limit). No context-level p-values.
30. Dev seeds 101–106 and the census lives are excluded from confirmatory analysis.

**D. Running the experiment**

31. Launch only after the lock commit, with launch timestamps after the lock hash.
32. No interim efficacy looks. `run_rescue` prints the rolling `tgt_win` every 128 trials; suppress it, or commit to using it for liveness only.
33. Crash rule: an infrastructure crash means a deterministic re-run of the same seed, with the digest verified. A NaN or overflow caused by the candidate counts as a FAIL and is not replaced.
34. Log any deviation in a DEVIATIONS file; label all post-hoc analyses exploratory.

**E. Reporting**

35. Record the PREREG hash in the LEDGER at lock time, and report every outcome, including FAIL and INCONCLUSIVE.
36. Pacemaker cohort only after items 1–35 and after the `monopole` join is closed: a 2×2 design, with a nonzero firing count and the pacemaker state recorded in every output.
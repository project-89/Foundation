# Independent software review — NURSERY_ORGANISM_V03_GATE_M1 (lmw2-9ffaf12f8d0f7ddd53129401dd541bac)

**Verdict: PASS**

The Candidate is a correct, reproducible run of the registered command. Custody binds exactly, verdict
arithmetic is exact across every (body, seed) cell, the Hermitian physics is exactly what is documented,
fairness/leakage controls hold, the development pilot is exactly reproducible and does not touch registered
seeds, the vendored instrument is byte-identical to canon and used as declared, and the claim ceiling
(max_rung 0, "development evidence only") is not exceeded anywhere in DESIGN.md/README/manifest. One
substantive finding (R3's "delay" component) is recorded as a P2 punch for future rung-credit reviews; it
does not implicate this Candidate's own claim, which asserts no rung credit.

## Binding / custody facts

- Candidate object `0abd1830...` → work_spec `d235a031...` → manifest `RUN_NURSERY_ORGANISM_V03_GATE_M1` all
  cross-reference the same `work_id`, `argv`, and `environment_sha256`; the operational receipt
  (`.../v2_receipts/lmw2-.../RUN_NURSERY_ORGANISM_V03_GATE_M1.g0....operational.json`) shows `exit_code: 0`,
  `passed: true`, matching `argv_sha256`/`environment_sha256`.
- `content_inventory`'s three blobs verified independently in the worktree:
  - `result.json`: sha256 `4ee24a18...` ✓, git blob `42b23896...` ✓ (1,162,391 bytes)
  - `timing.json`: sha256 `2503ada1...` ✓, git blob `441e910e...` ✓
  - the receipt file itself: sha256 `532baa02...` ✓, git blob `33d8dfee...` ✓
- `clean_main_seal.is_clean: true`, and the candidate commit's `changed_paths` touch only the two
  `v03_registered` artifacts and the receipt — no other file changed, confirming "the v0.2 files one level up
  stay unchanged."
- `canon_metrics.py` sha256 `ab6c26c1...` matches PROVENANCE.md's declared hash **and** is byte-identical
  (`diff` clean) to the live source at
  `06_intelligence/coherence_lattice/coherence_lattice/metrics/canon_metrics.py`.

## Attack-by-attack

**1. Reproducibility / custody — resisted.** Copied `nursery_gate_v0/` to scratch, ran with the pinned
interpreter. `smoke_test.py` passes (drift = −∂H/∂θ Hermitian check, real-case exact match to v0.2, exact
checkpoint round-trip for all 6 body plans, real update = Re(Hermitian update), EP learns one association).
Partial gate rerun `--seeds 1 --bodies flat-real modular-herm --workers 6` (a different worker count and
body subset than the registered `--workers 8`, all 6 bodies) reproduced **every field of all 6 matching rows
exactly**, including `A_pre/A_after_A/B_after_B`, `curve_A`/`curve_B`, `restart_answers_exact`,
`restart_semantic_ok`, `checkpoint_sha256`, `final_checkpoint_sha256`, `coupling_blocks`, and the full
`capital` dict (RNG-driven instrument readouts) — zero diffs. This confirms rows are independent of worker
scheduling and body-subset selection, as claimed.

**2. Verdict arithmetic — resisted.** Recomputed R2/R3/R4 independently from the 90 raw rows (6 bodies × 5
seeds × {native, frozen, shuffled}) against gate.py's own documented formulas (gain over own pre-learning
baseline; R2 margin over max(frozen, shuffled) same body/seed; R3 ≥0.9×gain + both byte-identical checks;
R4 = R2 on B + A keeps ≥0.8×gain) — **0 mismatches** against the stored `verdicts` block, at both the
per-seed and the all-seeds-pass level. Cross-checked against the prior v0.2 milestone-1 review
(`lmw2-35c7904b.../NURSERY_GATE_M1_TOY_REVIEW.md`), which had flagged two gaps: (a) `gainA` computed
over chance rather than the organism's own baseline, and (b) R4's B-criterion checking only the absolute bar,
not the full R2 margin. Both are fixed in this v0.3 `gate.py` (`gain = A_after_A - A_pre`;
`ok4` includes `B_after_B - max(fz,sh) >= 0.20`) — DESIGN.md's claim that "the two v0.2 review findings
[are] reconciled to GATE_SCOPED_v0.md" is verified true, not just asserted.

**3. Physics/learning correctness — resisted.** `drift = Im(conj(z)*(z@C.T))` verified numerically equal to
−∂H/∂θ by finite difference (smoke_test, both Hermitian and real). Hand-derivation of the Hermitian EP update
confirms the docstring: with H_pair = −Re(C_kj·conj(z_k)z_j), −∂H/∂Re(C_kj) = Re(conj(z_k)z_j) and
−∂H/∂Im(C_kj) = −Im(conj(z_k)z_j), so (ΔRe, ΔIm) = conj(conj(z_k)z_j) = z_k·conj(z_j) = `pair_moments`'
M_kj exactly — the code's `contrast` term is this gradient, correctly signed and conjugated. `project()`
enforces on-mask, Hermitian-symmetric (or forced real), zero-diagonal, magnitude-capped (phase-preserving
scaling) — a legal coupling. Real bodies stay exactly real: `smoke_test.py` test 5 (Re(Hermitian update) ==
real update, same state/noise) passed in the rerun, and `project()`/`build_structure()` force
`np.real(...)` whenever `not hermitian`.

**4. Leakage/fairness — resisted.** `run_job` builds `rng = np.random.default_rng([seed, 7])` (episode order
+ cue noise) identically across every body/role for a given seed — same seed ⇒ same draw sequence, and the
same number of RNG calls per episode regardless of body, so all arms of a seed see identical order and noise.
`structure_seed=[seed, 101]` is shared across native/frozen/shuffled (only `rng_seed` differs by role index),
so controls grow from the identical initial body, as designed. `evaluate()` uses `eval_seed`/`dyn` streams
keyed only to the fixed module constant `EVAL_SEED=424242` and never touches `org.rng` — held-out noise is
identical across native/frozen/shuffled and across checkpoints, and isolated from the organism's own RNG.
The learner never receives cue identity, only the noisy phase pattern and the world's revealed consequence
pattern (an outcome, not the answer); there is exactly one shared coupling matrix (no oracle addressing by
cue identity, per GATE_SCOPED_v0.md §2b).

**5. Controls — resisted.** `frozen.episode()` returns immediately; verified numerically that `A_after_A ==
A_pre` bit-for-bit in every one of the 30 frozen rows — genuinely inert, not merely low-accuracy. `shuffled`
rows stay in a ~0.15–0.38 band around chance (0.25) across all 6 bodies × 5 seeds with no systematic upward
drift, i.e., mismatched-target EP training does not "accidentally" teach anything usable — controls are not
strawmen.

**6. R3 checkpoint — resisted for the restart mechanism; one real finding on the "delay" component.** The
checkpoint (`C`, `mask`, RNG state, body/phys params) is the complete persistent physical state of this
architecture — θ is not part of memory since every query redraws θ from `rng.standard_normal` and discards
it, so there is nothing else that could persist. The restart is genuine: a real `subprocess.run([sys.executable,
"-I", "-B", ...])`, a separate OS process reading the checkpoint from a temp file. `restart_answers_exact`
(vs. in-process restore) and `restart_semantic_ok` (vs. the live pre-checkpoint organism) are both required
for R3 and are not the same comparison — a serialization bug (wrong dtype, dropped field, base64 mis-decode)
would break at least one of them; this is not a vacuous self-comparison. **However**, the 2000-step idle
"delay" itself never touches `C` (no `learner.episode()` call runs during delay; `langevin()` only evolves
θ, which is later discarded), and `evaluate()`'s RNG streams are keyed only to the fixed `EVAL_SEED`, not to
anything delay-dependent. I verified numerically: `A_after_delay == A_after_A` to machine precision in all 30
native rows with restart data (0 diffs). So R3 as run tests checkpoint-serialization / process-restart
fidelity only — it exercises no mechanism by which idle/resting dynamics could erode or perturb the learned
coupling, because no such mechanism exists in this substrate outside of a learning episode. This is recorded
as punch `R3_DELAY_INERT_TO_SUBSTRATE` (P2): not a defect in this Candidate's run or its (undertated) claim,
but a caveat that should be surfaced before any future rung-credit review treats R3's pass as evidence of
"retention through time" beyond "retention through serialization."

**7. Pilot hygiene — resisted.** Recomputed the pilot's selection rule independently from
`artifacts/dev_pilot/pilot.json`'s 84 raw rows (verified structure: 3 etas × {3 scales for 4 hidden bodies,
1 scale for 2 flat bodies} × 2 dev seeds = 84). Mean final-A score at (η=0.05, scale=0.1) = 0.7153,
runner-up (η=0.05, scale=0.25) = 0.6418 — matches README.md's reported "0.715 / runner-up 0.642" exactly, and
selects the same operating point frozen into `research_manifest_v03.json` (eta=0.05, init_scale=0.1). Only
seeds 101/102 and role "native" appear anywhere in `pilot.json` — registered seeds 1–5 are absent, confirming
the registered run was untouched by the pilot.

**8. Instrument — resisted.** `canon_metrics.py` sha256 matches both PROVENANCE.md and the live source
(byte-diff clean). Canon dials confirmed unchanged at their source defaults: `TAU_PLM_CANON = 0.30320246`,
`tau_PAS = 0.5`, `BETA_NPD_POSTULATE = 0.1`, activation `tau = 0.1`; `instrument.py` calls
`compute_all_canon_metrics(theta, ones, Cmag, adj)` with no overrides. Declared adaptations verified applied:
`Cmag = np.abs(org.C)` (magnitudes only) feeds K̄/B_fb; NPD's PLM gate is literally
`cos_diff >= tau_PLM` (canon's in-phase test, unaware of a Hermitian bond's phase offset, exactly as
declared); the meta-oscillator readout (`group_lock`, `meta_pas`) is a separate, clearly non-canon function
in `instrument.py`, not part of `canon_metrics.py`. `measure()` only writes into `row["capital"]` for
reporting — no code path feeds any capital readout back into `learners.py` or `project()`.

**9. Scope/overclaim — resisted.** The claim ceiling text is identical, verbatim, across
`research_manifest_v03.json`, the work_spec, and the candidate object, and matches the task's stated ceiling
exactly (max_rung 0, "no growth, capability, substrate-advantage, NPD-capacity, Hermitian-advantage, or
physical-law claim"). DESIGN.md and both README.md files stay within this: dev-pilot findings ("Hermitian
beat real in every body," etc.) are explicitly marked "from dev seeds only... carry no credit." The one
falsifiable factual claim I could check independently — "a REAL C reduces exactly to the v0.2 energy" — is
verified true (smoke_test.py tests 3 and 5, both passing in the rerun).

**10. Other observations (not defects).** NPD stays exactly 0 at every checkpoint, in every body, for the
entire registered run (checked all `capital_summary` trajectories) — consistent with DESIGN.md's stated
(creditless) development finding and with the declared PLM-gate caveat; correctly reported as observational,
no claim rests on it. Modular bodies' seeded intra-module coupling (`intra_init=1.0`) decays under the
learning rule's weight-decay term but stabilizes near |C|≈0.51 rather than collapsing to the ~0.03–0.11 level
of the non-seeded (P↔H, H↔L, H↔H-between-module) bonds — the meta-oscillator seed structure is eroded in
magnitude but not destroyed. Modular `group_lock` starts near 0.996 (from the seed, before any learning) and
`meta_pas` falls from ~0.75–0.80 (pre) to ~0.50–0.63 (after B) — modules stay internally locked but grow
progressively less synchronized with each other as learning proceeds, which is exactly the qualitative
pattern DESIGN.md poses as an open question, not a claim.

## What the evidence establishes / does not

**Establishes:** the registered command ran exactly as specified against the frozen v0.2 carrier plus the
declared v0.3 additions; every reported R2/R3/R4 verdict is arithmetically correct and faithful to
GATE_SCOPED_v0.md (including both prior-review fixes); the Hermitian generalization of the EP rule and its
real-case reduction are mathematically and numerically correct; no arm gains an unfair informational
advantage and controls are genuine; the operating point was chosen by a pre-committed, independently
reproducible dev-only pilot that never touched registered seeds; the vendored instrument is exactly canon,
used with its declared (disclosed) adaptations, and cannot leak into learning; and the claim as stated
(development evidence only, max_rung 0) is fully supported and not exceeded anywhere in the accompanying
documentation.

**Does not establish:** anything about growth, capability, substrate advantage, NPD capacity, or a
Hermitian advantage (the Candidate does not claim these). It also does not establish that this substrate can
retain a memory against any process that perturbs it while idle — only that it can survive a
serialize/kill/restart cycle — because the only "delay" mechanism exercised here is inert to the substrate by
construction (see punch `R3_DELAY_INERT_TO_SUBSTRATE`).

## Recommendation

Accept as a correct run of the registered command; claim as stated (max_rung 0, development evidence only) is
supported. Before any future work item treats R3's pass/fail as rung-credit-bearing evidence of "retention
through time," the `R3_DELAY_INERT_TO_SUBSTRATE` finding should be resolved — either by adding a real
idle-decay/consolidation mechanism to the substrate that the delay period would exercise, or by re-labeling
R3 (in `GATE_SCOPED_v0.md`/`gate.py`'s docstring) as testing checkpoint/process-restart fidelity rather than
temporal retention.

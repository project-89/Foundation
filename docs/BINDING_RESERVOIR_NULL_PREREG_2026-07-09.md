# BINDING — THE RANDOM-MEDIUM (RESERVOIR) NULL — pre-registration (2026-07-09)

**STATUS: PRE-REGISTRATION ONLY. The null verdict has NOT run.** This document freezes the design,
selection budget, margins, and both-way tokens for the RESERVOIR NULL amendment to
`experiments/ep_kuramoto/binding_by_relaxation.py` (§B AMENDMENT block in its header). The rig's
`--run-null` REFUSES until THIS file is git-committed clean (gate mirrors
`binding_by_relaxation.prereg_committed`, the `routing_check.py:736-752` idiom). The ORIGINAL
binding verdict (token `AMBIGUOUS`, commit-gated at `4c4d91e`, results in
`binding_by_relaxation_results.json`) is UNCHANGED and is NOT re-adjudicated here — this is a NEW,
separately-tokened comparison. **No git commits are made by the building task; the orchestrator
gate-commits.**

**Label discipline:** `EMPIRICAL` numbers cited below were re-read from
`binding_by_relaxation_results.json` / `SWEEP_A6_METHODOLOGY_2026-07-09.md` on disk this session
(INTEGRITY SCAR: never cite unread). Everything in §3–§8 is FROZEN before the run.

---

## §1 WHY THIS NULL, WHY NOW (the motivation, with the verified numbers)

The binding-by-relaxation program's only positive-direction signal is the coupled-read
**`JOINT_LIFT = +0.133`** at the critical op-point (`J_joint=0.556` vs `J_seq=0.423`, token
`AMBIGUOUS` because sub-margin; `binding_by_relaxation_results.json:VERDICT`, verified). The
SWEEP-A6 hostile audit (`docs/SWEEP_A6_METHODOLOGY_2026-07-09.md` §(a),(f)) found this is the ONE
other live positive carrying the exact strawman-null precondition that inverted passive-kernel:
**the rig has only two arms** (`arm_joint_relax` :479, `arm_sequential` :487) **plus a
task-instance shuffle** (`shuffle_instance` :538 — it re-wires the CONSTRAINTS, not the MEDIUM).
**No random-medium / matched-DOF generic-substrate null ever ran.** When passive-kernel added that
null (N3: random reservoir + same constraint bonds, spectral radius swept), the lattice LOST
(`J3=0.854 ≫ J0=0.379` → `PHYSICS-DECORATIVE`).

**The scored quantity MUST be the JOINT LIFT, not raw J.** The original rig's own op-sweep proves
raw J is confounded by task triviality: at the disordered op-point `J_joint=0.958` (the largest raw
J anywhere) **but the lift over sequential is NEGATIVE** (seed-101 G1: joint `0.9125` <
sequential `1.000`; all three seeds negative on G1, verified). A medium on which BOTH protocols
solve everything has a big J and NO binding claim. The reframe's teeth were always
`JOINT_LIFT = J(joint-relax) − J(sequential)` **computed on the SAME medium** — so the null must be
run through BOTH protocols and compared on ITS OWN lift.

**The question this run answers:** is the `+0.133` lift a property of the STRUCTURED critical
lattice medium, or does ANY generic random coupling medium of matched DOF produce the same (or a
bigger) relaxation-over-sequential advantage?

## §2 THE PASSIVE-KERNEL LESSON APPLIED IN REVERSE (what poisoned N3's verdict there)

`passive_kernel.py:1672-1678` swept N3's spectral radius and took the argmax **on the same held-out
set it was scored on**, while N0 stayed **pinned** at `K_CRIT=0.90` — an asymmetric selection
budget, disclosed there as conservative-for-that-negative, but the direct template for how NOT to
run a comparison where the favored arm could win. Here we do the OPPOSITE, symmetrically:

**PRIME DIRECTIVE (frozen): SYMMETRIC SELECTION BUDGET.** BOTH arms get their operating point swept
on identical-size grids with nested CV — the inner fold SELECTS the operating point, the outer fold
SCORES it. NEITHER arm is pinned. NEITHER arm tunes on the number it is graded on.
**(Referee label precision, punch P2 2026-07-09: "nested CV" here is a 2-fold cross-fit — select on
the inner half, score on the disjoint held half — leak-free but 2-level, not a 3-level nested scheme;
do not oversell the label when reporting.)**

## §3 ARMS AND GRIDS (frozen)

Both arms share: the SAME task instances (same streams `make_instances(fam, 400, seed=sd*1000,
L=10)` as the original verdict), the SAME constraint bonds (`K_CONS=2.0` twisted-XY sub-bonds, same
offsets), the SAME clamps, the SAME per-trial free-phase inits (`TRIAL_SEED_BASE + sd*100000 + t`),
the SAME settle (`settle_offset`, `N_SETTLE=300`), the SAME decode and scorers (Gate A0 unchanged).
They differ ONLY in the MEDIUM (the L²-site torus nearest-neighbour bond weights):

- **S (STRUCTURED)** — the original uniform ferromagnetic torus medium at coupling `K_int`,
  `K_int ∈ K_INT_GRID = [0.30, 0.90, 1.50, 3.00]` (contains the three original op-points; 0.90
  reproduces the original arm bit-for-bit — verified by a paired-equality assert in smoke).
- **R (N-RESERVOIR)** — a GENERIC random medium: the SAME torus edge set (matched connectivity,
  matched DOF), i.i.d. signed Gaussian weights drawn ONCE per seed
  (`default_rng(RS_MEDIUM_SEED_BASE=550000 + sd)`, fixed across trials — the medium is fixed like
  the grammar), rescaled per grid point to spectral radius `rho ∈ RHO_GRID = [1.2, 3.6, 6.0, 12.0]`.
  **(Stated limitation, referee punch P1 2026-07-09: because the medium is drawn once per seed and
  only RESCALED across the 4 rho points, the whole verdict rests on 3 random reservoir draws total —
  symmetric with the structured arm's single-scalar sweep, and probed by leave-one-seed-out, but
  power against an unlucky-draw explanation is thin; any RESERVOIR-side token must carry this
  limitation when reported.)**

**Grid matching (the symmetry certificate):** the uniform torus adjacency has max eigenvalue 4
(verified numerically in smoke), so the structured medium at `K_int` has spectral radius `4·K_int`.
`RHO_GRID = 4 × K_INT_GRID` — the two arms sweep the IDENTICAL medium-spectral-radius range
`{1.2, 3.6, 6.0, 12.0}` with the same number of points (4 each). Neither arm gets extra range or
extra resolution.

**Protocols (both arms run BOTH):** (a) JOINT-RELAX (clamp all, settle once, decode free) and
(b) SEQUENTIAL (the fair §A router: oracle-best order, wave propagation, one-bond-at-a-time
commits, full N_SETTLE per step, seed-per-component fallback). Mirrored medium-parameterized
functions (`arm_joint_relax_med`/`arm_sequential_med`); the original functions are untouched.

## §4 THE SCORED QUANTITY AND NESTED CV (frozen)

Per seed `sd ∈ [101,102,103]`, per coupled family `fam ∈ {G1, G2}` (the original primary read),
per arm, per grid point: per-trial satisfaction booleans for both protocols over all 400 instances.

- **Folds:** `F_OUTER = 2`, deterministic assignment `fold(t) = t % 2`.
- **Inner selection (per seed × fold × arm):** the arm's grid point
  `gi* = argmax_gi [ mean over {G1,G2} of (J_joint − J_seq) on INNER trials (t%2 ≠ fold) ]`.
  Tie-breaks (frozen): higher inner J_joint, then lower grid index. The selection criterion is the
  SAME for both arms (each maximizes its OWN inner lift).
- **Outer score (per seed × fold × arm):** pooled coupled lift on OUTER trials (t%2 == fold) at
  that arm's gi*.
- **Seed-level lift** = mean over the 2 folds. **Pooled S and R** = mean over the 3 seeds.
- **Ruler:** `DELTA = S − R` (structured pooled outer lift minus reservoir pooled outer lift).

## §5 MARGINS — resolution-vs-effect gate (frozen)

Measurement quantum: one trial flip changes one family×fold outer J by `1/200`; the pooled per-seed
lift by `1/800`; the 3-seed pooled read by `1/2400`. Conservative quantum declared at the largest
single-cell scale: **q = 1/200 = 0.005**.

- **`MARGIN_RES = 0.10`** (arm-vs-arm lift margin) = **20×q** (k=20 > 1). Binomial noise: per-seed
  lift s.e. ≈ √(2·0.25/800) ≈ 0.025 → 3-seed pooled s.e. ≈ 0.014 → margin ≈ 7σ.
- **`LIFT_FLOOR = 0.05`** (does a lift exist at all) = **10×q** (k=10 > 1); matches the original
  rig's `FACTORIZE_EPS=0.05` scale.

## §6 FROZEN BOTH-WAY TOKENS (adjudication order as listed; committed BEFORE the run)

With S, R the pooled outer lifts:

1. **`LIFT-VANISHES`** — `S < LIFT_FLOOR` AND `R < LIFT_FLOOR`. Under a symmetric selection budget
   neither arm shows a real relaxation-over-sequential lift ⇒ the original `+0.133` was
   op-point-bound / selection-borne; the positive-direction reading is withdrawn.
2. **`BINDING-SURVIVES-RESERVOIR`** — `S − R ≥ MARGIN_RES`. The lift is specific to the structured
   medium: the strongest surviving form of the binding reading (still sub-`JOINT_LIFT_MARGIN` in
   absolute terms unless S ≥ 0.15 — reported, not re-tokened).
3. **`RESERVOIR-BEATS`** — `R − S ≥ MARGIN_RES`. The passive-kernel-style inversion: a generic
   random medium shows a BIGGER relaxation advantage ⇒ the structured/critical medium is
   decorative for binding too.
4. **`RESERVOIR-MATCHES`** — otherwise (`|S − R| < MARGIN_RES`, at least one ≥ LIFT_FLOOR). The
   lift is medium-generic: constraint bonds + any relaxing substrate produce it; the "critical
   lattice binds" attribution is refuted while binding-by-relaxation-as-an-operation survives.

**Robustness (frozen):** leave-one-seed-out re-adjudication (house idiom `routing_check.py:604-616`);
if any 2-seed subset yields a different token, the reported token is **`AMBIGUOUS`** with all
constituent tokens listed. AMBIGUOUS is never relabeled.

**Multiplicity budget (frozen):** exactly ONE scored comparison (pooled S vs R on the coupled
read). Per-family, per-grid, per-op-point numbers are REPORTED-ONLY. No other token may fire from
this run.

## §7 PRE-CERTIFICATION + REACHABILITY (both hard-gate the verdict)

- **Ruler pre-cert AT VERDICT SCALE (frozen):** the decision procedure (nested-CV pooling +
  §6 cuts) is fed synthetic binomial outcomes at the exact verdict n (2 families × 2 folds × 200
  outer trials × 3 seeds), 300 resamples per plant, rng seed 424242. Four plants: SURVIVES
  (S_true=0.20, R_true=0.05), BEATS (0.05, 0.20), MATCHES (0.15, 0.15), VANISHES (0.00, 0.00).
  Each must fire its intended token in **≥95%** of resamples. A miss ABORTS the verdict (VOID, no
  rows).
- **Adjudicator synthetic battery:** all four tokens + the AMBIGUOUS flip path fire on crafted
  (S, R, per-seed) tuples.
- **The null must be REAL (able to win) — smoke-traced:** (i) the reservoir arm RUNS on real
  instances (settles move phases; decodes in range; sequential leaves no sentinel −1 — no
  passing-by-refusing); (ii) at its best grid point the reservoir JOINT-RELAX J on the coupled
  smoke read clears the analytic joint chance floor by ≥0.3 (if a random medium carrying the same
  dominant constraint bonds cannot solve anything, `RESERVOIR-BEATS`/`MATCHES` are mechanically
  unreachable and the rig is pre-doomed → build FAILS); (iii) the structured-medium plumbing at
  K=0.90 reproduces the ORIGINAL `arm_joint_relax`/`arm_sequential` decodes exactly (paired assert)
  — the favored arm is not altered by the new code path.

## §8 DETERMINISM, CHECKPOINTING, CONTINUITY, RUNTIME, GATE

- **Determinism:** all randomness via `numpy.random.default_rng` with frozen seeds (instances
  `sd*1000` + family offsets; trials `TRIAL_SEED_BASE + sd*100000 + t`; reservoir medium
  `550000 + sd`; pre-cert 424242). No `hash()`. PYTHONHASHSEED-independent.
- **Checkpointing:** per-cell incremental JSON (`binding_reservoir_null_results_partial.json`,
  cells keyed `sd|fam|arm|gi` with per-trial arrays) written after every cell; `--run-null`
  resumes by skipping completed cells. Final: `binding_reservoir_null_results.json`.
- **Continuity diagnostics (REPORTED-ONLY):** the pinned-op-point cells of the original verdict
  are recomputed for free from the grid (structured K ∈ {0.30, 0.90, 3.00} = grid points 0,1,3,
  full-stream J_joint/J_seq/lift per seed) and printed next to the original verdict's numbers;
  reservoir pinned at rho=3.6 likewise. These carry no token weight.
- **Not run (disclosed):** G0/G3 families (not part of the original coupled read), the shuffled-
  scaffold floor (the token ruler is arm-vs-arm lift, not raw-J-vs-chance), and finite-T phase
  certificates (op-point demoted in §A; certificates already on file from the original run).
- **Runtime:** projected from the smoke micro-benchmark; budget ≤ 90 min (measured projection in
  the rig's smoke output).
- **Gate:** `--run-null` requires `--confirm-verdict` AND this file git-tracked and clean. The
  verdict is HELD for the orchestrator; the building task runs ONLY `--smoke-null`.

## §9 WHAT EACH OUTCOME DOES TO THE PROGRAM LEDGER

- `BINDING-SURVIVES-RESERVOIR`: the coupled-read lift is medium-specific — the one surviving
  positive gains the control it lacked; it remains sub-margin (`AMBIGUOUS`-scale) in absolute size.
- `RESERVOIR-MATCHES`: the operation (joint relaxation beats sequential commit) is real but
  substrate-generic — re-attribute from "the critical lattice binds" to "relaxation-with-constraint-
  bonds binds"; the criticality reading is dead.
- `RESERVOIR-BEATS`: full passive-kernel-style inversion — the structured medium is decorative;
  the binding positive joins the routing negatives.
- `LIFT-VANISHES`: the original +0.133 was op-point selection — the positive is withdrawn entirely.

*All four are reportable findings. Whichever fires is reported, never relabeled.*

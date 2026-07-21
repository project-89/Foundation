# LM-HELLO v4 TASK GATE — the DUAL FROZEN-ORACLE pre-registration (2026-07-19)

**STATUS: PRE-REGISTRATION ONLY. No statistic in this document is measured; §8's numbers are placeholders
until §13 is appended post-run, exactly as `LM_HELLO_V3_PREREG_2026-07-18.md` §13 was appended.** This is
**PRE-CHECK B** (referee Rec-1): before any v4 learner is built, gate the CANDIDATE TASK itself — verify it
is simultaneously FEASIBLE (a strong learner clears it) and RESERVOIR-INSUFFICIENT (a frozen random medium
does not), with a STRUCTURED frozen medium reported alongside as a bonus diagnostic. **No learner is built
in this rig.** File: `experiments/lm_hello/lm_hello_v4_taskgate.py` (NEW file; `lm_hello.py`/`lm_hello_v2.py`/
`lm_hello_v3.py` are READ-ONLY and untouched — imported/reused, never edited). Concurrent work in
`experiments/lm_hello/*_precheckA*` (a different agent, different files) is out of scope and not touched.

**House style / discipline inherited:** `LM_HELLO_V3_PREREG_2026-07-18.md` (development-tier, frozen
anchors before arms, disclosed calibration); `BINDING_RESERVOIR_NULL_PREREG_2026-07-09.md` (symmetric
selection budget, matched-DOF medium swap, both-way tokens, leave-one-seed-out robustness).

---

## 0. Why this rig exists (provenance, verified by reading this session)

`docs/REFEREE_LM_HELLO_V3_2026-07-18.md` Part 2 (commit range up to `3e92978`, read in full this session):
v3's task (`gappair`, a 2-token LUT) was **oracle-saturated by a frozen random reservoir** (oracle 0.993,
tying the BPTT ceiling 0.993/0.712-mean) — a perfect readout on an untrained random medium already solves
it, so K-learning has **no room** (§Part-1(c), §C2/§C5). **V4-Rec-1** (`REFEREE_LM_HELLO_V3:315-323`): before
building any learner, pre-gate the candidate task with **zero learning** — run frozen probes only, and
require **feasible (a strong learner clears it) ∧ reservoir-insufficient (a frozen random medium's oracle
sits materially below the feasible ceiling)**. The referee names the one **measured** regime where a frozen
random medium is insufficient and structure adds: **BINDING-SURVIVES-RESERVOIR**
(`HANDOFF_JUDGMENT_2026-07-06.md:729-733`, `OVERLAY_LEARNING_LAW_2026-07-10.md §3` citation of the same
result, both read in full this session) — structured joint-lift `S=+0.1329` vs random-reservoir lift
`R=+0.0125` (`S−R=+0.1204`), 3/3 seeds, at **intermediate coupling K_int=0.90** (`binding_reservoir_null_results.json`
`VERDICT`, read this session: `gi_star=1` on every seed×fold ⇒ `K_INT_GRID[1]=0.90`), token
`BINDING-SURVIVES-RESERVOIR` (`docs/BINDING_RESERVOIR_NULL_PREREG_2026-07-09.md` §6/§9).

**What that rig actually tested** (`experiments/ep_kuramoto/binding_by_relaxation.py`, read in full this
session): a **joint constraint-satisfaction** task on a 2D-XY torus — clamp an entity `E` and require several
`EQUAL`/`SHIFT_δ` bonds to co-satisfy at one settled fixed point; family **G2** is the minimal **genuinely
joint** core, anchored so the global optimum is a **unique** solution of a connected linear system over
`Z_M` (`§A.1`, `n_sol==1`), certified structurally by a **free-cycle** (`n_free_cycles`, not the vacuous
gauge-orbit oracle `g`). The S-vs-R null swapped **only the background medium** (uniform ferromagnetic torus
at `K_int` vs a random reservoir on the identical edge set, matched spectral radius `ρ=4·K_int`,
`build_medium_bonds_structured`/`build_medium_bonds_reservoir`, both read this session) and scored the
**joint-relax-vs-sequential LIFT**, never raw accuracy.

**The translation this prereg commits to** (the open design question the task hands me): LM-HELLO is a
**supervised, teacher-labelable, decoder-scorable, sequential** vehicle (tokens presented one at a time,
scored by held-out classification accuracy) — it has no "joint-relax vs sequential-commit" arm pair. The
faithful supervised analogue of G2's genuinely-joint anchored core is a label that is a **connected linear
function over `Z_C` of ≥3 facts presented at scattered sequence positions**, engineered so that **no proper
subset of the facts is informative** (the modular-arithmetic analogue of the free-cycle certificate — proved
structurally in §2, not measured). This is `BindTask` (§2). The **medium** axis (structured-torus vs
random-torus, matched DOF and spectral radius, `K_int=0.90` reused verbatim from `routing_check.K_CRIT`) is
ported unmodified as the bonus diagnostic (§4c) reproducing the wave-1 S−R signature inside the LM-HELLO
harness.

---

## 1. The question

For each of 2–3 candidate tasks in the binding regime: is there a task that is (a) **FEASIBLE** — a strong
learner (BPTT with full gradient access through the settle + flux features + linear decoder) clears
`majority + 0.15` — **and** (b) **RESERVOIR-INSUFFICIENT** — a **frozen random** medium's flux, read by an
**oracle** (logistic-regression) readout, sits **materially below** (`≥0.15`) that feasible ceiling? If yes,
that task is the recommended v4 vehicle (a learner is only worth building where there is room). If no task
in budget passes, that is the decisive, reportable finding: the binding regime translated into a supervised
sequential vehicle does not yet exist in this design family.

---

## 2. The task family — weighted modular-sum k-ary BINDING (`BindTask`)

`[DERIVED, exact-rule teacher, disclosed]`. `C` classes, `K_ARY` "fact" slots at **fixed** sequence
positions `fact_pos` (never randomized — positions are a task invariant exactly as v1–v3's `pos_a,pos_b`
are fixed), each carrying a value `v_k ∈ Z_C` via a shared `items` vocabulary (`item_id = n_filler + v_k`,
reused across slots, mirroring `lm_hello_v3.Task`'s `items` convention). All non-fact positions are i.i.d.
**filler** tokens (semantically inert). The label is

```
y = ( Σ_k  w_k · v_k )  mod C
```

with integer weights `w_k` **each coprime to `C`** (asserted by `math.gcd(w_k, C) == 1`, hard assertion at
construction — a build-time refusal, not a runtime check).

**Why this operationalizes "genuinely joint" as a structural (proved) certificate, not an empirical oracle
run** (the modular-arithmetic analogue of `binding_by_relaxation`'s `n_free_cycles`/§A.2 structural
certificate, which itself replaced the gauge-tied oracle `g`): for `w_k` invertible mod `C`, conditioning on
any **proper subset** of the `K_ARY` facts (holding the rest hidden) leaves `y` **exactly uniform** over
`Z_C` — the missing facts' weighted sum is itself uniform over `Z_C` (a shift of a uniform group element by
an invertible-weighted uniform element is uniform). So **no `k`-of-`(K_ARY-1)` subset of facts is
informative about `y`**; the label is load-bearing on the **full joint set**, by group theory, not by
empirical measurement. This is checked in `--smoke` by an empirical histogram (a sanity spot-check of the
proof, not the certificate itself).

**Why this is automatically BALANCED** (no `_balanced_lut` search needed, unlike v1–v3): `v_k` i.i.d. uniform
over `Z_C` and `w_k` invertible ⇒ `y` uniform over `Z_C` exactly, by the same group-theory fact. `majority_class_rate`
is still measured empirically every run (R2 discipline: never assume, always verify).

### 2.1 Candidates (the difficulty ladder — arity axis then distance axis, mirroring G1→G2→G3)

| candidate | `C` | `K_ARY` | `seq_len` | `fact_pos` | `weights` | `n_filler` | `V` |
|---|---|---|---|---|---|---|---|
| **BIND3**      | 5 | 3 | 11 | `[1,5,9]`     | `[1,2,3]`   | 4 | 9 |
| **BIND4**      | 5 | 4 | 14 | `[1,5,9,12]`  | `[1,2,3,4]` | 4 | 9 |
| **BIND4-DEEP** | 5 | 4 | 22 | `[1,7,13,19]` | `[1,2,3,4]` | 4 | 9 |

`C=5` prime ⇒ every weight `1..4` is invertible for every candidate (uniform structural check). BIND4-DEEP
holds arity fixed at BIND4 and only stretches the temporal span (`seq_len` 14→22, wider gaps between facts,
1 extra trailing filler after the last fact) — the distance axis, mirroring G3's deeper torus distance at
fixed jointness order. All facts leave ≥1 trailing filler position after the last fact (never the literal
last token) so a naive "read the terminal window only" cannot win by construction (unlike v1-v3's
tail-anchored `pos_b=T-1`, which this design deliberately does NOT reuse, precisely because a terminal-only
readout tied the terminal window to the informative content).

---

## 3. Substrate — dense-learnable (feasibility arm) vs matched torus media (oracle arms)

**Common sizing (frozen across all three candidates, so only the TASK varies):** driven region
`N_E=N_R=N_H=12` ⇒ `n_drive=36=6²` (a perfect square, required for the torus mapping below); embedding
dimension `d=16`; ear = `lm_hello_v3.EarEmb` (READ-ONLY reuse, unmodified) built once per seed on a **frozen
random** embedding table (§3.1 — NOT a trained teacher; see §3.2 for why).

**(a) Dense-learnable substrate (BPTT feasibility arm).** `lm_hello_v3.SubstrateV3(N_E,N_R,N_H,seed,latch=False)`,
**unmodified, imported read-only**. Latch rings OFF, matching the v3 dev-config finding (rings never wrote at
window scale; dropped by their own pre-registered gates, `LM_HELLO_V3_PREREG §8`). BPTT (`lm_hello_v3.bptt_ceiling`,
unmodified) trains the FULL dense driven-region coupling via gradient through the settle + flux features +
linear decoder — the strongest learner this rig admits, exactly v1–v3's feasibility-control convention.

**(b)/(c) Matched torus media (frozen-oracle arms — reused verbatim from the wave-1 rig).** `import
binding_by_relaxation as bbr` (READ-ONLY, same `sys.path` idiom as `lm_hello_v3.py`'s import of
`ear_mouth_training`). A `lm_hello_v3.SubstrateV3` instance is built (for its `E`/`R`/`H` index bookkeeping,
`step_size`, `settle_batch` machinery — all unmodified) and then, **in this new file only**, its instance
attributes are overridden so the ENTIRE medium is the frozen torus bond set and NOTHING is learnable:
`sub.mask[:] = False`; `sub.K_random = zeros`; `sub.Dd = zeros` (pure `EQUAL` bonds, no twist); `sub.K_struct
= ` the `L=6` torus's `bi,bj,wmag` laid onto a dense `(36,36)` matrix, via:
- **R (random reservoir):** `bbr.build_medium_bonds_reservoir(L=6, rho=4·K_CRIT=3.6, seed)` — i.i.d. signed
  Gaussian on the torus edge set, rescaled to spectral radius `4·K_CRIT` (exact, since the periodic torus
  adjacency's max eigenvalue is 4 — `bbr`'s own certified fact, reused not re-derived).
- **S (structured):** `bbr.build_medium_bonds_structured(L=6, K_int=bbr.K_CRIT=0.90)` — the uniform
  ferromagnetic torus at the wave-1 **intermediate/critical** coupling (`routing_check.K_CRIT`, imported
  transitively), the exact operating point where `BINDING-SURVIVES-RESERVOIR` fired (§0).

Because `K_total(K_learn) = K_learn·mask + K_struct` and `mask` is now all-`False`, `K_total` is **exactly**
`K_struct` regardless of the (inert) `K_learn` argument — `lm_hello_v3.free_pass` /
`lm_hello_v3.reservoir_flux_probe` run **unmodified** against a purely frozen torus medium. `N_E=N_R=N_H=12`
is held identical across (a)/(b)/(c) so the flux feature dimensionality `D` (`lm_hello_v3.feat_offsets`) is
IDENTICAL in every arm — a fair, apples-to-apples comparison.

### 3.1 The ear embedding (frozen random, not a trained teacher — disclosed, and why)

`emb ∈ R^{V×16}`, `emb[i] ~ N(0,1)/√16` i.i.d., seed `89` (the repo's `CODE_SEED` convention, reused for
continuity, e.g. `routing_check.py:113`, `binding_by_relaxation.py:137`). **No transformer is trained.**

### 3.2 Why an exact-rule teacher, not a trained transformer (disclosed design choice)

The task explicitly allows "teacher = a small transformer or exact rule (disclose)." The label `y` is a pure
arithmetic function of token **identity** (which value each fact slot carries), not of any learned semantic
geometry — training a transformer to reproduce a closed-form modular sum would only add teacher-training
noise (convergence variance, capacity artifacts) without changing what is being tested (the SUBSTRATE's
capacity for temporal/relational binding, not teacher fidelity). The exact rule is the ground truth directly
(`teacher accuracy ≡ 1.0` by construction, reported as such, never assumed silently). The frozen random
embedding table stands in for "the teacher's embedding" input channel `lm_hello_v3.EarEmb` expects; it is
**not** claimed to be semantically informative (§8 pooled-probe diagnostic checks this directly).

---

## 4. The dual gate procedure (per candidate, per seed `∈ {0,1,2}`)

All of (a)–(d) below are **frozen probes**; **no learner is built** for the verdict (BPTT in (a) exists only
as the feasibility CONTROL, exactly its role in v1–v3, never as "the v4 learner").

1. `Xtr,ytr = task.make_batch(n_train=260, seed=100+7·s)`; `Xte,yte = task.make_batch(n_heldout=360, seed=300+7·s)`.
2. `majority = lm_hello_v3.majority_class_rate(yte)` (R2 idiom, empirical, never assumed `1/C`).
3. `pooled = lm_hello_v3.linear_probe_pooled(task, emb, Xtr, ytr, Xte, yte, seed=s)` (unmodified reuse) —
   reported diagnostic: is the task solvable by an order-invariant mean-pooled linear probe? Expected ≈
   `majority` (temporal/relational structure should be load-bearing); **not a hard gate**, but flagged
   (`POOLED_OK = |pooled − majority| < 0.10`) since a task where pooling already wins is not testing binding.
4. **(a) FEASIBILITY** — `bptt = lm_hello_v3.bptt_ceiling(sub_dense, ear, task, Xtr, ytr, Xte, yte, cfg,
   pulse_cfg=None, seed=s)` (unmodified reuse; `cfg["settle_iter"]=25`, `bptt_epochs=100`, `bptt_n=180`,
   `bptt_lr=5e-3`, `bptt_lr_head=5e-2`, `bptt_n_eval=300`). `y_target = ytr` directly (teacher ≡ exact rule,
   §3.2, so no teacher-vs-ground-truth distinction exists here, unlike v1–v3's `teacher["decide"](Xtr)`).
5. **(b) RESERVOIR ORACLE** — `oracle_random = oracle_probe(sub_torus_random, ear, task, Xtr, ytr, Xte, yte,
   cfg, seed=s)`, a THIS-FILE function (§4.1) that calls `lm_hello_v3.free_pass` (unmodified) then trains the
   SAME logistic-regression readout as `lm_hello_v3.reservoir_flux_probe` (`lr=0.2`, 600 iters — hyperparameters
   copied verbatim for comparability with "the referee's instrument"), additionally returning collapse
   diagnostics (`pred_max`, `n_distinct_pred`, `feat_std` — the R3 idiom, not present in `reservoir_flux_probe`'s
   return signature so re-implemented here rather than edited into the read-only file).
6. **(c) STRUCTURED ORACLE (bonus, reported, non-gating)** — identical to (b) but on `sub_torus_structured`.

### 4.1 `oracle_probe` (this file; not a v3 edit)

Mirrors `lm_hello_v3.reservoir_flux_probe` exactly (same standardization, same logistic-regression
hyperparameters) so the accuracy numbers are comparable to that function's convention; adds the R3 collapse
report (`pred_max`, `n_distinct_pred`, `feat_std` on the held-out predictions) that `reservoir_flux_probe`
does not expose. **Disclosed deviation:** the BPTT arm's collapse guard is NOT separately instrumented
(re-implementing `bptt_ceiling`'s ~110 lines to expose a prediction histogram was judged not worth the
duplication risk for a pre-gate); its proxy is the feasibility bar itself — a collapsed learner cannot exceed
`majority + 0.15` by construction, so `FEASIBLE` already excludes collapse for arm (a). This is weaker than
full R3 parity and is named here, not discovered later.

---

## 5. Frozen bars, margins, and quantum (pre-registered before any run)

Measurement quantum at verdict scale: one held-out trial flip changes accuracy by `1/n_heldout = 1/360 ≈
0.0028`; pooled over 3 seeds, the per-seed-mean quantum is `~0.0009`.

- **`MARGIN_FEAS = 0.15`** (R4 idiom, `lm_hello_v3.py:1194`) — `54×` the pooled quantum.
- **`ROOM_MARGIN = 0.15`** (this prereg's mandate, "state the room margin, e.g. ≥0.15") — `54×` the pooled
  quantum, same scale as `MARGIN_FEAS` by design (symmetric bar, not chosen post-hoc to fit a result).
- **`STRUCT_MARGIN = 0.05`** (bonus diagnostic only, not gating) — `18×` the pooled quantum; deliberately
  looser than the two gating bars since (c) is reported-only.
- **`COLLAPSE_PRED_MAX = 0.85`** (R3 idiom, `lm_hello_v3.py:1114`), collapsed iff true on `≥1/2` seeds.
- **`POOLED_OK` threshold `0.10`** (reported diagnostic, not gating).

---

## 6. Frozen both-way tokens (adjudication order, committed BEFORE any run)

Per candidate, over the 3-seed pooled means (`bptt`, `oracle_random`, `oracle_structured`, `majority`):

1. **`GATE-FAIL-INFEASIBLE`** — `bptt < majority + MARGIN_FEAS`. The strongest learner this rig admits
   cannot clear the task; reservoir numbers are still computed and reported, but the token is this, full
   stop — a task/vehicle problem, not evidence about reservoirs.
2. **`GATE-FAIL-RESERVOIR-SUFFICIENT`** — `bptt ≥ majority + MARGIN_FEAS` **AND**
   `bptt − oracle_random < ROOM_MARGIN`. Feasible, but a frozen random medium's oracle already ties or nearly
   ties the feasible ceiling — no room for a learner (exactly v3's finding, reproduced or not on this task).
3. **`GATE-PASS`** — `bptt ≥ majority + MARGIN_FEAS` **AND** `bptt − oracle_random ≥ ROOM_MARGIN`. The
   existence-proof-viable band the referee named: feasible AND reservoir-insufficient.
4. **`AMBIGUOUS`** (never relabeled) — leave-one-seed-out re-adjudication (house idiom,
   `routing_check.py:604-616`, reused via `binding_by_relaxation`'s
   `adjudicate_reservoir_over_seeds` convention) flips the token; reported with all constituent tokens.

**Bonus diagnostic token (reported alongside every gate token, never itself a gate):**
- **`S-R-REPRODUCED`** — `oracle_structured − oracle_random ≥ STRUCT_MARGIN`, i.e. the wave-1
  structure-beats-random signature reproduces inside this harness.
- **`S-R-NOT-REPRODUCED`** — otherwise.

**Harness sanity precondition (hard-gates the whole run, not per-candidate):** on BIND3 (the easiest
candidate), at least one of `{bptt, oracle_structured}` must clear `majority + MARGIN_FEAS` in `--smoke`
scale, or the harness itself is presumed broken (a plumbing bug, not a finding) and the dev run refuses.

---

## 7. Reuse discipline (read-only imports; nothing shared is edited)

- `lm_hello_v3` (`experiments/lm_hello/lm_hello_v3.py`) — `wrap`, `EarEmb`, `SubstrateV3`, `free_pass`,
  `window_features` (via `free_pass`), `feat_offsets`, `reservoir_flux_probe` (cited as the hyperparameter
  template for `oracle_probe`, §4.1), `bptt_ceiling`, `linear_probe_pooled`, `majority_class_rate`. **NOT
  imported/used:** the mouth/EP-contrast machinery (`mouth_u_flat`, `ep_grad_closed_flat`, `k_contrast_batch`,
  `train_student`) — no learner is built in this rig, so the EP-legal delta-rule readout has no role here.
- `binding_by_relaxation` (`experiments/ep_kuramoto/binding_by_relaxation.py`) — `build_medium_bonds_structured`,
  `build_medium_bonds_reservoir`, `K_CRIT` (transitively `routing_check.K_CRIT=0.90`). **NOT reused:** the
  CSP arms (`arm_joint_relax`/`arm_sequential`), the graph-family generators (`gen_G0..G3`), the nested-CV
  selection machinery — this rig is a supervised sequential classification harness, not a CSP joint-relaxation
  rig; only the MEDIUM builders transfer.
- **New in this file, not a v3/bbr edit:** `BindTask` (§2), the torus-substrate builder that overrides a
  `SubstrateV3` instance's `mask`/`K_random`/`Dd`/`K_struct` attributes (§3), `oracle_probe` (§4.1), the
  adjudicator (§6), the genuinely-joint structural-certificate smoke check (§2).

---

## 8. Pre-registered honest outcomes (both-way; §13 will append the measured numbers, not relabel this section)

Any of `GATE-PASS` / `GATE-FAIL-INFEASIBLE` / `GATE-FAIL-RESERVOIR-SUFFICIENT` / `AMBIGUOUS`, independently
per candidate. **All are worth having.** If BIND3 and BIND4 both `GATE-FAIL-RESERVOIR-SUFFICIENT` while
BIND4-DEEP `GATE-PASS`s, the reportable finding is "temporal distance, not arity, is what breaks reservoir
sufficiency in this design family" (or the reverse, or neither). If **no** candidate passes, that is the
decisive finding named in the task mandate: report precisely which leg failed for each, and whether the
S−R bonus diagnostic still reproduces (structure helping while remaining short of a usable gap) — a partial
result distinct from a total null.

---

## 9. Disclosed deviations / limitations (named before any run, not discovered after)

- **D-V4-1** This is a **development-tier pre-check** (PRE-CHECK B), not a frozen ≥5-seed verdict; 3 seeds,
  `--dev`-scale only, matching the referee's own framing ("pure frozen-forward inference (~minutes)") plus
  the mandated BPTT feasibility leg. No `--run --confirm-verdict` gate is implemented; a frozen verdict, if
  ever wanted, is a separate future packet.
- **D-V4-2** The structured-vs-random medium comparison (§3(b)/(c)) is a DENSE-VS-SPARSE fairness question
  resolved by using the **identical `bbr` medium builders** (matched connectivity, matched spectral radius)
  that the wave-1 rig itself used — but the DRIVEN-REGION PARTITION (which of the 36 torus sites are `E`/`R`/`H`)
  is arbitrary (first 12 rows-worth of torus indices for `E`, next 12 for `R`, last 12 for `H` — not chosen to
  favor either arm) and is NOT swept or selected on; disclosed, not hidden.
- **D-V4-3** BPTT's collapse guard is a proxy (the feasibility bar itself), not full R3 parity — §4.1.
- **D-V4-4** The genuinely-joint certificate (§2) is a PROVEN group-theoretic fact, checked empirically in
  smoke as a sanity spot-check, not re-derived as a Lean object; label `[DERIVED]`, not `[STANDARD-lit]`.
- **D-V4-5** `n_train=260` is small relative to `V^{K_ARY}` state space for BIND4/BIND4-DEEP
  (`5^4=625` fact combinations vs 260 examples) — feasibility numbers should be read as "can this learner
  generalize from this budget," not as an information-theoretic ceiling; if BPTT fails, a larger-`n_train`
  rerun is the first thing to try before concluding `GATE-FAIL-INFEASIBLE`, and this is flagged per-candidate
  if it occurs.
- **D-V4-6** Filler tokens are drawn i.i.d. **including possible incidental repeats of an `items`-range id
  at a non-fact position is IMPOSSIBLE by construction** (`filler` and `items` are disjoint token-id ranges) —
  no accidental extra "fact-looking" tokens leak in; stated explicitly since v1–v3 relied on the same
  disjointness and it is easy to break silently when arities change.

---

## 10. Determinism, checkpointing, runtime, gate

- **Determinism:** all randomness via `numpy.random.default_rng` with frozen seeds (task batches
  `100/300 + 7·s`; embedding seed `89`; torus-reservoir medium seed `550000+s`, the `bbr` convention reused
  verbatim; BPTT `torch.manual_seed(s)`). No `hash()`.
- **Checkpointing:** per-candidate incremental JSON (`lm_hello_v4_taskgate_results.json`, keyed by candidate
  name, written after each candidate completes across its 3 seeds) — `--dev` resumes by skipping candidates
  already present with `n_seeds_done==3`.
- **Runtime:** projected from `--smoke` (tiny sizes) before `--dev` is launched; `--dev` run via
  `nohup ../../../.venv/bin/python -u lm_hello_v4_taskgate.py --dev > lm_hello_v4_dev.log 2>&1 &` per the
  M1-box convention (background-task cleanup risk otherwise).
- **Gate:** this file is committed to git BEFORE `--dev` is run (prereg-before-stats; no hard `--confirm-verdict`
  code gate, per D-V4-1 — a discipline convention, not a missing mechanism, since this is explicitly a
  development-tier pre-check, not a claim awaiting a fresh FATAL-capable referee).

---

## 11. Citation / verification log (every file:line cited above was opened and read this session)

| claim used here | source | verified |
|---|---|---|
| v3's reservoir oracle 0.993 ties BPTT ceiling; "no room" framing | `docs/REFEREE_LM_HELLO_V3_2026-07-18.md:24,49,139-141,178-180` | read |
| V4-Rec-1 (pre-gate with zero learning, feasible∧reservoir-insufficient) | `docs/REFEREE_LM_HELLO_V3_2026-07-18.md:315-323` | read |
| BINDING-SURVIVES-RESERVOIR, S=+0.1329/R=+0.0125, 3/3 seeds | `docs/HANDOFF_JUDGMENT_2026-07-06.md:729-733` | read |
| same result cited as the reservoir-insufficient regime for v4 | `docs/OVERLAY_LEARNING_LAW_2026-07-10.md:53` (via `REFEREE_LM_HELLO_V3_2026-07-18.md:267-274`) | read |
| exact VERDICT numbers (S=0.13291666…, R=0.0125, gi_star=1 every fold) | `experiments/ep_kuramoto/binding_reservoir_null_results.json` | read |
| symmetric selection budget, matched `RHO_GRID=4×K_INT_GRID` | `docs/BINDING_RESERVOIR_NULL_PREREG_2026-07-09.md:79-83` | read |
| G2 anchored joint core, unique global-min, structural free-cycle certificate | `docs/BINDING_BY_RELAXATION_PREREG_2026-07-08.md:617-639` (§A amendment) | read |
| `build_medium_bonds_structured`/`build_medium_bonds_reservoir`, spectral radius 4 (torus) | `experiments/ep_kuramoto/binding_by_relaxation.py:1317-1344` | read |
| `K_CRIT=0.90` intermediate/critical op-point | `experiments/ep_kuramoto/routing_check.py:83-85` | read |
| `lattice_neighbors` torus geometry | `experiments/ep_kuramoto/edge_memory_v2.py:160-169` | read |
| `SubstrateV3`, `EarEmb`, `free_pass`, `window_features`, `feat_offsets` | `experiments/lm_hello/lm_hello_v3.py:203-431` | read |
| `reservoir_flux_probe` (hyperparameter template for `oracle_probe`) | `experiments/lm_hello/lm_hello_v3.py:711-729` | read |
| `bptt_ceiling` | `experiments/lm_hello/lm_hello_v3.py:732-844` | read |
| R1-R7 (balanced LUT, majority floor, collapse guard, imbalance-proof feasibility, floor=max, K-gradcheck@config, retraction) | `docs/REFEREE_LM_HELLO_2026-07-18.md:196-210` | read |
| v3's own R1-R7 inheritance + dev-config anchors | `docs/LM_HELLO_V3_PREREG_2026-07-18.md:234-344` | read |

*Nothing above is claimed measured. §2's balance/genuine-jointness claims are `[DERIVED]` (proved by group
theory, not run). §8 is the frozen both-way outcome space; §13 (not yet written) will append the measured
numbers after `--dev` runs, exactly as `LM_HELLO_V3_PREREG_2026-07-18.md §13` did — never relabeling this
section.*

---

## 12. DEVELOPMENT-TIER READOUT (2026-07-19; 3 seeds; frozen dev config; full detail in
`docs/LM_HELLO_V4_TASKGATE_RESULTS_2026-07-19.md`)

All three candidates: **`GATE-FAIL-INFEASIBLE`** (robust to leave-one-seed-out). BPTT never clears
`majority+0.15` on any candidate (pooled `bptt` 0.181/0.196/0.163 vs required ≈0.37-0.39). `pooled_ok=true`
on all three (the pooled linear probe does not beat majority — the anti-triviality precondition holds).
Both oracle arms (random and structured) also sit near chance/majority on all three; the bonus S−R
diagnostic is `S-R-NOT-REPRODUCED` on all three (gaps `+0.013/+0.008/+0.019`, all `< STRUCT_MARGIN=0.05`).
**Two disclosed supplementary robustness checks (D-V4-5 mitigation, run before finalizing the token, both
negative):** (i) 5x `n_train` (260→1200) + 3x `bptt_epochs` (100→300) on BIND3/seed 0 — train accuracy
plateaus at 0.327 (loss plateaus ≈1.526), held-out 0.210 — a genuine convergent plateau, not
under-training; (ii) a GROUP-STRUCTURED (ring) ear embedding in place of the frozen random JL projection —
no material change (BPTT 0.200, oracle_random 0.214, oracle_structured 0.206). Neither check rescues
feasibility. This is the decisive, reportable finding named in §8: **no candidate in this design family
passes the dual gate at reasonable compute**, and the failure is at the FEASIBILITY leg, not the
reservoir-insufficiency leg — the opposite failure mode from v3 (which was reservoir-SUFFICIENT). See the
results doc for the full gate table, the likely bottleneck diagnosis (the summary-only flux feature family
for non-terminal windows), and the forward recommendation.

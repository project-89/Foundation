# EAR+MOUTH TRAINING — PREREGISTRATION

*Rig: `experiments/ep_kuramoto/ear_mouth_training.py` (OWN NEW file). Formalizes
`docs/EAR_MOUTH_TRAINING_SPEC_2026-07-10.md` §1–§5 into the frozen-token/margin format the corpus's
`prereg_committed()` gate expects. This doc is the frozen pre-registration the verdict answers to; it is
pinned BEFORE any scoring run and the rig REFUSES the verdict unless this file is git-committed clean
(`--confirm-verdict` + `prereg_committed()`, the `mouth_lattice.py:865-881` / `w2_intervention.py:531-547`
idiom, copied verbatim). 2026-07-10 · EP-Kuramoto track. NO lake, NO engine, NO git write from the rig;
`foundation/` is a NESTED repo — no `git add` from the parent, the orchestrator commits. The build agent
owns the rig + this prereg; `rolling_ep.py`, `end_to_end.py`, `w2_intervention.py`, `depth_resolved_decode.py`,
`binding_by_relaxation.py`, `Foundation/Rung0_Substrate/{Mouth,FiniteTempEP,Zeeman,Kuramoto}.lean` are
READ-ONLY. The rig REPRODUCES machinery that must be extended (mouth feature dim, no-clamp settle)
self-contained with `file:line` citations, and literally imports machinery that needs no change (Grammar,
oracle, precert, K_INT_GRID/RHO_GRID medium builders), exactly as the existing corpus's rigs do for each
other.

**Tiers (never rounded up).** `MEASURED` [frozen token + numbers on disk] · `CARRIED` [imported/published] ·
`DERIVED` [algebra shown] · `PROVEN-KERNEL` [Lean, blessed-three, no `sorry`] · `HYPOTHESIS` [what this rig
tests] · `DESIGN-CHOICE` [a build-time decision, disclosed] · `REFUTED`.

**Status of this document at authoring time: SMOKE-BUILD prereg.** The margins below are PINNED AS A RULE
(`k · quantum`, `k=2`) with PROVISIONAL anchor numbers carried from comparable existing rulers in this
corpus (per spec §4) — the pilot run that measures this rig's OWN quantum at the SELECTED configuration has
NOT been run (the build agent ran `--smoke` only, per its charter: "HOLD the verdict — do not fire"). The
provisional numbers below are NOT to be treated as final; whoever fires `--run` must first run the pilot
(≥5 seeds at the SELECTED config, BEFORE the held-out verdict stream is scored) and REPLACE the provisional
numbers with the measured ones, then re-commit this file before `--run --confirm-verdict` will pass the gate.

---

## 0. The question

No prior rig in this program fixed all five pipeline stages (ear, channel, settle depth, mouth, training
rule) at once and pitted the trained result against a control battery built to kill it. This rig is that
test, at clean toy scale:

> Does the certified EP two-settle contrast (`FiniteTempEP.lean:206`, `Zeeman.lean` ear channel,
> `Mouth.lean` output channel — "one learning law, ears to mouth") actually TRAIN a learned ear (`h,φ`) and
> a learned-linear mouth (`[cos,sin,r]→logits`) that beat mouth-off, unigram-cache, phase-shuffle, and
> read-at-d0 on a genuinely long-range (non-unigram-solvable) grammar task?

## 1. Task — `rolling_ep.Grammar`, reused verbatim (spec §1)

`SUBJ_a,(gap×DIST),CUE,VERB_a`; correct continuation at `CUE` is `VERB_a` where `a` was set `Δ=gap+1`
steps back. Not unigram-solvable by construction (CUE is a single fixed id; its correct continuation
varies with a token Δ steps in the past). Reused literal import: `rolling_ep.Grammar`, `.make_stream`,
`rolling_ep.oracle_score_from_state`, `rolling_ep.metric_precert`, `rolling_ep.Substrate` +
`rolling_ep.Encoder` + `rolling_ep.train_bptt` + `rolling_ep.score_heldout` (the latter four ONLY to
compute the architecture-limited BPTT ceiling used by the informativeness gate below — a SEPARATE
architecture from this rig's own free settle, run purely as a numeric comparator, per spec §1(b)).

**VERDICT sizing** (spec §1, DESIGN-CHOICE, not frozen until the build-time pilot): `A=4, D=6, gap=2`
(`V=15`, chance `1/A=0.25`). **SMOKE sizing** (this build): `A=2, D=3, gap=1` (`V=8`, chance `0.5`) —
shrunk for runtime, same grammar mechanics, same non-unigram-solvability argument.

## 2. Pipeline (spec §2) — all five stages

- **EAR** (spec §2.1): three variants, matched substrate/mouth/depth, DOF disclosed not forced —
  `EAR-HASH` (golden-ratio phase hash, `h=h0` const, zero trained params — `rolling_ep.Encoder`'s formula,
  restricted to the `N_E` ear sites), `EAR-M1` (frozen class-consistent projection: `SUBJ_a`/`VERB_a` of the
  same class share a frozen random meaning vector routed through a frozen dense projection `P`; `CUE`/
  `DIST_d` get private frozen vectors; `h=h0` const, zero trained params — retargets `w2_intervention.
  make_maps["m1"]`'s formula from concept-classification tokens to grammar tokens, disclosed **D4**),
  `EAR-LEARNED` (`V×N_E` magnitude matrix `H` and `V×N_E` phase matrix `Φ`, both free parameters, DOF
  `2·V·N_E`, trained by the two-settle contrast).
- **CHANNEL** (spec §2.2): Zeeman phase-clamp (`E_in=−Σh_i cos(θ_i−φ_i)`), forced by EP-legality
  (`zeemanEnergy_bddBelow`) — not the engine's deployed ω-tilt (unbounded below, no Gibbs equilibrium).
- **SETTLE** (spec §2.3, **Deviation D1/D2, load-bearing**): NO hard Dirichlet clamp. All `N=N_E+N_R+N_H`
  oscillators are free; ear sites are pulled by the tunable Zeeman drive, not pinned. This is new code
  (`FreeSubstrate` in the rig), licensed by `drivenEnergy_bddBelow` (`Zeeman.lean:107`), NOT a literal reuse
  of any existing hard-clamp `Substrate.settle` (all of `rolling_ep`/`w2_intervention`/`end_to_end`'s
  `Substrate` classes zero the input-input bond block and pin `S`; that is architecturally incompatible
  with EAR-LEARNS, since a clamped site's `(h,φ)` would have zero effect on the free trajectory by
  construction — `Deviation D1`). The `E–E` bond block is consequently UN-zeroed (`Deviation D2`). Read
  depth floor: `d≥60` in the frozen VERDICT depth grid `{40,60,90,120}` (STILL-RISING-certified, spec §2.3);
  this SMOKE build uses a scaled-down analog grid (below) for runtime.
- **MOUTH** (spec §2.4): learned-linear affine readout on `F(θ*)=[cosθ*_R, sinθ*_R, r_R]`
  (`r_R=|mean_{r∈R} e^{iθ*_r}|`, the population Kuramoto order-parameter amplitude — a genuine amplitude
  channel `[cos,sin]` alone lacks). `u_a(F)=wc_a·cosθ*_R+ws_a·sinθ*_R+w_{r,a}·r_R+b_a`, EP-clean by
  `mouthCouplingEP_affine` (affine-in-parameter proof structure unaffected by the extra feature block).
  Decode `argmax_a u_a`. This is `end_to_end.py`'s mouth machinery (`mouth_u`, `gibbs_p`, `token_cost`,
  `ep_grad_closed`, `gradcheck_mouth`) REPRODUCED and extended by one feature block (`r_R`) — spec's
  explicitly sanctioned extension, cited `end_to_end.py:264-373`.
- **TRAIN** (spec §2.5): one two-settle EP contrast per training example — free settle → `±β` nudged
  re-settles (warm-started from the free fixed point) → mouth gradient (closed form, literal
  `finiteTempEP` instantiation) + ear gradient (finite-difference two-settle contrast, generalizing
  `rolling_ep.Substrate.ep_contrast`/`dH_dW_pairs` from bonds to Zeeman parameters, **Deviation D3**,
  standard-practice extension not a new kernel node). **Deviation D7 (this rig, disclosed, load-bearing)**:
  spec §2.5 literally says "per training example (token step k at a CUE position...)" — but a literal
  CUE-only nudge never touches the `SUBJ_a` row of the ear's `(H,Φ)` (SUBJ is never the active token AT a
  CUE step), which would make `EAR-LEARNS` structurally untestable (the SUBJ-encoding parameters the whole
  axis is about would never receive a gradient). This rig instead nudges/trains at EVERY stream step using
  a `pending-label` target `y_k` = the most recently opened agreement class (constant from the moment
  `SUBJ_a` is seen until the next `SUBJ` resets it) — which reduces EXACTLY to `cue_feat[k]` at CUE steps
  (so the CUE-position case in spec is a strict special case, unchanged) while ALSO giving the `SUBJ_a`
  step itself (and the intervening `DIST`/`VERB` steps) a well-defined, meaningful local target. The
  physical `±β` nudge force on `R` is constructed as the gradient of the Gibbs-expected task cost
  `C(θ)=Σ_a p_a(θ)·L_a` w.r.t. `θ_R` (chain rule through the CURRENT, frozen-during-the-nudge mouth
  weights) — the standard EP energy-augmentation move (`H_total=H+λ·C(θ)`, settle at `λ=±β`), unifying the
  mouth's closed-form gradient and the ear's finite-difference gradient under ONE shared nudge pair, as
  spec's step 5 requires ("a single settle-triple... supplies both gradients").
- **MEDIUM K** (spec §2.6): fixed `K`, drawn from the frozen `K_INT_GRID=[0.30,0.90,1.50,3.00]`
  (`binding_by_relaxation.py:1303`, reused verbatim, no new constant), selected via the SAME inner/outer
  discipline as §5. CLR/dynamical-K left out of scope (**D5**, unchanged from spec). `structured-medium` /
  `random-reservoir` diagnostic control reuses `binding_by_relaxation.build_medium_bonds_structured`/
  `build_medium_bonds_reservoir` verbatim (`RHO_GRID=[4·k for k in K_INT_GRID]`), requiring `N=L²`; this
  rig sizes `N_E,N_R,N_H` so `N_E+N_R+N_H=L²` for a small `L` so the swap is a true drop-in.

## 3. Control battery (spec §3)

All controls computed on the SAME trained ear+medium+depth as the arm they control for.

| Control | Status | Construction |
|---|---|---|
| mouth-off | GATE | frozen at untrained random init, never EP-updated |
| unigram-cache | GATE | argmax next-token frequency conditioned on current token id, fit on TRAIN, scored at held-out CUE |
| phase-shuffle | GATE | permute the site-index labels of `[cosθ*_R,sinθ*_R]` (not `r_R`) per held-out example before scoring the trained, frozen mouth |
| read-at-d0 | GATE | score the trained mouth off the `d=0` snapshot instead of the certified deep depth |
| hash-ear / m1-ear / learned-ear | DIAGNOSTIC (its own axis) | §2.1, all three run the identical pipeline |
| structured-medium / random-reservoir | DIAGNOSTIC (mechanism robustness) | §2.6, matched spectral radius `ρ=4K` |

## 4. Frozen both-way tokens (spec §4) — 3 axes, 12 combinations

**AXIS 1 — MOUTH**: `MOUTH-TRAINS` (best-ear arm beats all 4 gate controls by `≥MARGIN_MOUTH`) /
`PARTIAL` (beats floor controls, ties/loses to d0) / `MOUTH-INERT-AGAIN` (fails `MARGIN_MOUTH`) /
`VOID` (pre-cert fails OR `(BPTT_ceiling−chance)<0.35`).

**AXIS 2 — EAR**: `EAR-LEARNS` (EAR-LEARNED beats both EAR-HASH and EAR-M1 by `≥MARGIN_EAR`) /
`EAR-NEUTRAL` (does not).

**AXIS 3 — DEPTH**: `DEPTH-HELPS` (certified-deep beats d0 by `≥MARGIN_DEPTH`, best-ear arm) /
`DEPTH-NEUTRAL` (ties/loses).

**Margins (RULE frozen now; NUMBERS provisional, spec §4 verbatim)**: `MARGIN_X = k·quantum_X`, `k=2`,
`quantum_X` = observed std of the relevant decode metric across `≥5` pilot seeds at the SELECTED config,
measured BEFORE the held-out verdict stream is scored. Provisional anchors (NOT final, pending pilot):
`MARGIN_MOUTH ≈ MARGIN_DEPTH ≈ 0.38` (from `depth_resolved_decode.QUANTUM_DECODE=0.19`, likely too tight
at this rig's smaller `A`/sample scale per spec — re-derive), `MARGIN_EAR ≈ 0.10` (corpus-standard
`CTRL_MARGIN` convention).

**Reachability self-test** (mandatory before any real number is scored): hand-built synthetic arm-mean
dictionaries independently fire each of the 12 axis combinations through the adjudicator, mirroring
`end_to_end.adjudicator_selftest` / `depth_resolved_decode.reachability_trace`.

## 5. Symmetric selection (PRIME DIRECTIVE, spec §5)

Three-way disjoint stream split: **TRAIN** (fit `K` if trainable, `H,Φ,wc,ws,w_r,b` via the two-settle
contrast) / **SELECT** (disjoint seed; choose `K`-grid-point and settle-depth by inner-fold decode
accuracy on THIS stream, never the held-out stream; identical menu offered to every ear/medium arm) /
**HELD-OUT** (disjoint seed; the graded score, computed once per cell at the SELECT-chosen `K`/depth).
Fixed identically across every arm: EP epoch budget + learning rate, feature set `[cos,sin,r_R]`, `K`-grid
and depth candidate menus, mouth architecture. Differs by construction (the axis under test, reported not
forced): EAR-LEARNED's `2·V·N_E` trained ear-DOF vs. zero for the frozen ears.

**SMOKE deviation (disclosed, this build only)**: the full grid (`3 ear × 4 K × 4 depth × 2 medium × ≥3
seed`) is NOT swept in `--smoke` (machinery-and-reachability check only, not the verdict). `--smoke`
exercises the SELECT/nested-selection MECHANISM on a reduced grid (`K∈{0.30,0.90}` ⊂ `K_INT_GRID`,
depth-candidates ⊂ the frozen depth ladder) to prove it runs and picks sanely, and runs the 3-ear headline
comparison at one fixed `(K,depth)` cell. The full grid is deferred to `--run` (runtime projected 3–20 min
per spec §6.1, same order of magnitude as this program's other nested-CV rigs).

## 6. Metric pre-cert (HARD-GATED FIRST)

Reuses `rolling_ep.metric_precert` verbatim (subject-recall oracle: planted dependency detected `≥
baseline+0.30`, i.i.d.-null oracle at baseline `<0.12`) plus this rig's own EP gradcheck (mouth closed-form
vs. finite-difference, AND ear two-settle contrast vs. direct parameter finite-difference of the same
instantaneous task cost) as an ADDITIONAL hard gate specific to this rig's new (ear-side) machinery.
Fail → VOID before any arm is scored.

## 7. Disclosed deviations (D1–D7)

D1/D2/D3/D4/D5/D6 are inherited unchanged from `EAR_MOUTH_TRAINING_SPEC_2026-07-10.md` §7. **D7** (new,
this prereg, §2 TRAIN above): the per-step training target is generalized from "CUE positions only" to a
`pending-label` construction so the ear's `SUBJ_a`-row parameters are reachable by the certified two-settle
rule at all; the physical `±β` nudge is realized as the gradient of the mouth's own Gibbs-expected task
cost w.r.t. `θ_R` (chain rule through the frozen-during-the-nudge mouth weights), a standard EP
energy-augmentation construction, not a new theorem.

## 8. Gate

`prereg_committed()`: refuses `--run`/`--confirm-verdict` unless this file is git-tracked and clean
(`git diff --name-only HEAD -- <this file>` empty). Idiom copied verbatim from `w2_intervention.py:531-547`
/ `end_to_end.py:607-623` / `depth_resolved_decode.py:289-305` / `binding_by_relaxation.py`.

## 9. PRE-FIRE PUNCH RECONCILIATION (Opus referee, 2026-07-10, applied before commit — the frozen record)

The referee returned PASS-WITH-PUNCHES; the central FATAL check (is the gradcheck real?) PASSED — the sign
flip is stable across all 12 verdict cells (an `∂_h E = −cos` vs `∂_h u = +cos` convention correction, not
an outcome-fudge), and `expected_loss` descends monotonically (0.5015→0.4354, train-acc 0.45→0.625). The law
genuinely trains both couplings. Corrections folded into the frozen tokens BEFORE firing:

- **P3 (ear-gradcheck is an approximate, depth-dependent estimator — report the RANGE, not best-foot):** the
  mouth gradcheck is exact (cos 1.000000, fd_residual 7e-12). The EAR gradcheck is an APPROXIMATION: cos(EP,FD)
  ranges **~0.40 (n_iter=90) to +0.908 (n_iter=10)**, ≈0.88 at the training depth (settle_iter=40), and
  requires the calibrated sign. The ear estimator's tier is DERIVED-approximate, NOT the mouth's PROVEN-exact.
- **P5 (tier — the trained mouth is NOT "certified"):** only the finite-T `finiteTempEP` identity is
  PROVEN-KERNEL; the T=0 two-settle contrast the rig runs is CARRIED, and `Mouth.lean` gives only the static
  single-bond identity. Any sentence reading "the certified contrast" means "the CARRIED T=0 limit of the
  certified identity." The trained mouth is MEASURED, never certified.
- **P4 (`best_ear_kind` look-elsewhere, disclosed):** the MOUTH token maxes held-out decode over 3 ear arms —
  a 3-way look-elsewhere on the scored quantity, mitigated by the k=2·quantum margin. The SELECT-stream
  K/depth selection is clean (disjoint seed, never held-out). Disclosed as a selection cost, not hidden.
- **P1/P2 PRE-REGISTERED RISKS (both-way honesty — the rig may return a NEGATIVE or a VOID, and that is
  correct):** at smoke scale the trained pipeline TIES/LOSES every control (held-out learned 0.250 <
  mouth-off 0.375) and the informativeness gate FAILS (BPTT ceiling 0.375 < chance+0.35). The affirmative
  (MOUTH-TRAINS / EAR-LEARNS) rests so far on loss-descent ALONE, not on any decode clearing a control. FIRING
  AT VERDICT SCALE IS THE TEST. Pre-registered outcomes: (a) informativeness gate clears AND a trained arm
  beats mouth-off+unigram+shuffle by k·quantum → MOUTH-TRAINS (first end-to-end readout win); (b) gate clears
  but no arm beats the controls → MOUTH-INERT-AGAIN (a real negative — the law trains the gradient but the
  readout doesn't clear the bar); (c) informativeness gate FAILS at verdict scale → VEHICLE-INFEASIBLE (the
  rolling_ep grammar is too hard at this n; NOT a statement about the mouth — needs an easier/larger task).
  All three are worth having; the rig is honestly built to return any of them.

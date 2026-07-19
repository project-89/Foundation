# LM-HELLO v4 TASK GATE ROUND 2 — the EVENT-LOCKED feature variant (2026-07-19)

**STATUS: PRE-REGISTRATION ONLY. No statistic in this document is measured; §12's numbers are placeholders
until appended post-run, exactly as `LM_HELLO_V4_TASKGATE_PREREG_2026-07-19.md` §12 was appended.** This is
**TASKGATE ROUND 2**: the same dual frozen-oracle pre-check as round 1, re-run with ONE change — the flux
feature family — to test the named bracketing hypothesis (§0). **No learner is built in this rig either**
(BPTT is the feasibility CONTROL only, exactly rounds 1–3's convention). File:
`experiments/lm_hello/lm_hello_v4_taskgate2.py` (NEW file; `lm_hello.py`/`lm_hello_v2.py`/`lm_hello_v3.py`
AND `lm_hello_v4_taskgate.py` are now READ-ONLY and untouched — imported/reused, never edited).

**House style / discipline inherited:** `LM_HELLO_V4_TASKGATE_PREREG_2026-07-19.md` (the round-1 dual-gate
procedure, bars, and adjudicator, reused **verbatim**, not re-derived); `LM_HELLO_V3_PREREG_2026-07-18.md`
(development-tier, disclosed calibration); `BINDING_RESERVOIR_NULL_PREREG_2026-07-09.md` (symmetric
selection budget, matched-DOF medium swap, leave-one-seed-out robustness).

---

## 0. Why this rig exists — the bracket, verified by reading this session

Three documents were read in full this session and pin the bracket this round tests:

1. **`docs/LM_HELLO_V4_TASKGATE_PREREG_2026-07-19.md` §12 + `docs/LM_HELLO_V4_TASKGATE_RESULTS_2026-07-18.md`
   (round 1, committed `007751a`/`0492c12`/`40fd293`, all read in full):** on the weighted modular-sum
   k-ary `BindTask` family (BIND3/BIND4/BIND4-DEEP), **all three candidates `GATE-FAIL-INFEASIBLE`** — even
   BPTT with full gradient access through the settle + flux features could not clear `majority+0.15`
   (measured `bptt` 0.163–0.196 vs required ≈0.37–0.39, §1 of the results doc). Two disclosed robustness
   checks (6.7× training data + 3× epochs on BIND3; a group-structured ring embedding) both failed to rescue
   feasibility (§2 of the results doc) — ruling out under-training and wrong-embedding as the explanation.
   The results doc's own diagnosed-but-not-tested bottleneck (§2.3, not re-derived here, read verbatim):
   `lm_hello_v3`'s flux feature family (reused unmodified in round 1) records **per-site phase only at the
   TERMINAL window**; every other window — including the windows at the `K_ARY` fact positions, which are
   never the terminal position by the task's own construction (`max(fact_pos) < seq_len-1`) — contributes
   only scalar summaries (`R_R,R_H,R_E,align_E,disp,sfrac`). For a genuinely-joint label needing every
   scattered fact's *specific value*, discarding the per-site phase at the fact's own window may starve the
   readout of exactly the content it needs.
2. **`docs/LM_HELLO_V3_PREREG_2026-07-18.md` §8/§13 + `docs/REFEREE_LM_HELLO_V3_2026-07-18.md`
   (round-1-history calibration, read in full):** the *opposite* failure mode fired on the easier, arity-2,
   tail-anchored `gappair` task under the **pre-registered round-1 per-site-per-window** feature family
   (calibration round 1 of v3, `LM_HELLO_V3_PREREG §8` history): "the frozen-reservoir ORACLE saturates the
   task (0.91–1.00)... leaving learning no room" — a full per-site-per-window family let a random reservoir
   **oracle-SATURATE** an easy task.
3. **THE BRACKET, stated precisely (this is what this prereg tests, not asserts):** full-everywhere per-site
   phase reads → reservoir-oracle SATURATION (v3 round 1, an easy task); summary-only reads (everywhere
   except the terminal window) → FEASIBILITY STARVATION (v4 round 1, a genuinely-joint task). Round 1's own
   named recommendation (`LM_HELLO_V4_TASKGATE_RESULTS_2026-07-18.md` §5, "Recommended next task"): read
   **per-site phase at each fact's own window (and the terminal window), summary features elsewhere** — a
   feature-family **dial** between the two known extremes, not yet measured at any intermediate setting.

**This round's question:** does dialing the feature family to this named middle setting — EVENT-LOCKED
reads — open the middle regime (feasible **and** reservoir-insufficient), or does the bracket persist (no
dial setting tried yields anything but starvation or saturation)? Both answers are pre-registered as
decisive findings (§8).

**Also read this session (bears on the readout, not gated here, disclosed for context):**
`docs/LM_HELLO_V3_PRECHECKA_RESULTS_2026-07-18.md` — the certified affine delta-rule mouth is an
unregularized, saturating-gradient readout that races a moving substrate to a degenerate boundary; per-epoch
re-standardization recovers it. This round's readout is the same **oracle** (frozen logistic regression, not
the delta-rule mouth) round 1 used — the mouth's pathology does not bite an oracle probe (fresh
standardization every call, §4 below), so this finding is noted for the record (a future v4 *learner*, if one
is ever built, must not reuse the unregularized delta-rule mouth) but does not change anything measured here.

---

## 1. The question

For each `(candidate, feature-family)` cell: is there a cell that is (a) **FEASIBLE** — BPTT (full gradient
through the settle + this cell's flux features + a linear decoder) clears `majority+0.15` — **and** (b)
**RESERVOIR-INSUFFICIENT** — a frozen **random** medium's flux, read by an oracle (logistic-regression)
readout, sits **materially below** (`≥0.15`) that feasible ceiling? Additionally: does the wave-1
`BINDING-SURVIVES-RESERVOIR` structure-beats-random signature (`oracle_structured − oracle_random ≥ 0.05`)
reproduce under event-locked reads where it did not under summary-only reads (round-1 result:
`S-R-NOT-REPRODUCED` on all three candidates, gaps `+0.008` to `+0.019`)? Both legs are measured on **every**
cell so the family-dial effect is visible directly, not just through the gate token.

---

## 2. Task family — UNCHANGED, imported read-only

`BindTask` and the three candidates (`BIND3`, `BIND4`, `BIND4-DEEP`) are **imported verbatim** from
`lm_hello_v4_taskgate.CANDIDATES` / `lm_hello_v4_taskgate.BindTask` — **not redefined, not edited**. The
exact-rule teacher, the `gcd(w_k,C)==1` genuinely-joint structural certificate, the automatic label balance,
and the frozen-random ear embedding (`lm_hello_v4_taskgate.make_frozen_embedding`, seed 89) are all reused
unmodified; see `LM_HELLO_V4_TASKGATE_PREREG_2026-07-19.md` §2/§3.1/§3.2 for their proofs and disclosures
(not re-derived here — reading that file's citations satisfies R2/R4 idioms for this file too, since the task
object is byte-identical).

| candidate | `C` | `K_ARY` | `seq_len` | `fact_pos` | `weights` | locked-set size (event-locked) |
|---|---|---|---|---|---|---|
| **BIND3**      | 5 | 3 | 11 | `[1,5,9]`     | `[1,2,3]`   | 4 (3 facts + terminal) |
| **BIND4**      | 5 | 4 | 14 | `[1,5,9,12]`  | `[1,2,3,4]` | 5 (4 facts + terminal) |
| **BIND4-DEEP** | 5 | 4 | 22 | `[1,7,13,19]` | `[1,2,3,4]` | 5 (4 facts + terminal) |

By construction (`BindTask.__init__` assertion `max(fact_pos) < seq_len - 1`, read this session,
`lm_hello_v4_taskgate.py:79`) the terminal position is never itself a fact position, so the locked-set sizes
above are exact (no overlap/double-count).

---

## 3. Substrate — UNCHANGED, imported read-only

Dense-learnable `SubstrateV3` (BPTT feasibility arm) and the two matched frozen `L=6` torus media
(reservoir at `ρ=4·K_CRIT`, structured at `K_int=K_CRIT=0.90`) are **imported verbatim** from
`lm_hello_v4_taskgate.build_dense_substrate` / `lm_hello_v4_taskgate.build_torus_substrate` — not redefined.
`N_E=N_R=N_H=12`, `d=16` embedding, embedding seed 89, `ρ=4×0.90=3.6` — all cited from
`lm_hello_v4_taskgate.py:138-178`, read this session, unchanged.

---

## 4. THE FEATURE FAMILY DIAL — the one axis this round adds (new code, this file only)

**`locked_set(task, family)`** — the set of window indices `t ∈ {0..T-1}` at which the per-site
`(cos θ*_R, sin θ*_R)` block (the existing `2·N_R`-dim block `lm_hello_v3.window_features` already computes
at the terminal window, generalized to any window index — `window_features`'s `terminal` argument is a bare
boolean controlling that block's inclusion, so it is reused **unmodified**, called with
`terminal=(t in locked_set)` instead of `terminal=(t==T-1)`) is included; every other window gets the
existing summary-only block (`R_R,R_H,R_E,align_E,disp,sfrac`, dim 6 since `latch=False` throughout, no
ring-winding columns).

- **`summary_only`** — `locked_set = {T-1}` (terminal only). **This is byte-for-byte round 1's feature
  family** (`lm_hello_v3.free_pass`'s hardcoded `terminal=(t==T-1)` is exactly this special case) — included
  here as the **control arm of the dial**, not a new condition, and also as a **reproduction check**: run
  fresh in this new file, its numbers should match round 1's committed `lm_hello_v4_taskgate_results.json`
  to within seed-identical floating point (same RNG streams, same config, same computation graph modulo the
  necessarily-reimplemented `free_pass`/`bptt_ceiling` wrappers, §7). Reported explicitly in §12.
- **`event_locked`** — `locked_set = set(fact_pos) ∪ {T-1}` — full per-site phase read at each fact's own
  presentation window (the window immediately following that fact token, i.e. the settle equilibrium driven
  by it) **and** the terminal window; summary-only elsewhere. **This is the named middle setting** (§0.3):
  strictly more information than `summary_only` (every fact window gains the per-site block) and strictly
  less than the round-1-`v3`-round-1 "every window" family that saturated the easier gappair task (only the
  `K_ARY+1` locked windows out of `T` get the rich block, not all `T`).

**Feature dimensionality by cell** (`D = Σ_t win_dim(sub,t∈locked_set)`, `win_dim(sub,True)=2·12+6=30`,
`win_dim(sub,False)=6`, computed by `feat_offsets_ev`, this file, a thin wrapper calling
`lm_hello_v3.win_dim` unmodified per window — `win_dim` takes a bare boolean and does not care what it
means):

| candidate | `T` | `summary_only` D | `event_locked` D |
|---|---|---|---|
| BIND3      | 11 | `1·30+10·6=90`  | `4·30+7·6=162` |
| BIND4      | 14 | `1·30+13·6=108` | `5·30+9·6=204` |
| BIND4-DEEP | 22 | `1·30+21·6=156` | `5·30+17·6=252` |

**Cells run this round (the mandated 2×2 + one extra, prereg budget):**

| candidate | summary_only | event_locked |
|---|---|---|
| BIND3      | run (reproduction check) | run |
| BIND4      | run (reproduction check) | run |
| BIND4-DEEP | **NOT run** (cited from round 1: `bptt=0.163, oracle_R=0.174, oracle_S=0.193`, `GATE-FAIL-INFEASIBLE`, `S-R-NOT-REPRODUCED`) | run |

5 cells × 3 seeds = 15 full (BPTT + oracle-random + oracle-structured) pipelines. BIND4-DEEP/summary_only is
the one cell in the mandate's 2×2+1 design not re-run (its family is byte-identical to round 1's own
committed BIND4-DEEP run, and round 1 already measured it) — cited, not duplicated, to keep this round's
compute budget to the mandate's 2×2 (both candidates × both families) plus the one BIND4-DEEP extension,
not a full 3×2 grid.

---

## 5. New code, this file only (reuse discipline — nothing shared is edited)

- **`free_pass_ev(sub, K_learn, ear, X, theta0, n_iter, locked_set)`** — mirrors `lm_hello_v3.free_pass`
  exactly (same settle loop, same `sub.settle_batch` call), replacing the hardcoded
  `terminal=(t==T-1)` with `terminal=(t in locked_set)` in the `lm_hello_v3.window_features` call. Drops the
  `want_trace`/eligibility-trace branch (dead here — no learner, no eligibility arm in this rig, exactly
  round 1's scope).
- **`feat_offsets_ev(sub, T, locked_set)`** — thin wrapper, calls `lm_hello_v3.win_dim(sub, t in locked_set)`
  per window; unmodified `win_dim` reused.
- **`oracle_probe_ev(sub, ear, task, Xtr, ytr, Xte, yte, cfg, locked_set, seed)`** — mirrors
  `lm_hello_v4_taskgate.oracle_probe`'s logistic-regression training loop **exactly** (same `lr=0.2`, 600
  iters, same standardize-then-fit structure), swapping `v3.free_pass` for `free_pass_ev`. **One disclosed
  fix, not a hyperparameter change (D-TG2-1, §9):** the standardization floor is `max(Ftr.std(0), 1e-3)`
  instead of round 1's `Ftr.std(0) + 1e-9` — the exact floor convention `lm_hello_v3.train_student` already
  uses for its own frozen standardization (`lm_hello_v3.py:640`) — fixing the numerical fragility round 1's
  own results doc named (§4 there: 3/27 cells hit `feat_std` up to `~4×10^6` from dividing by `sd≈1e-9` on a
  near-constant training column) and flagged as "worth a `max(sd,floor)` guard if this instrument is reused
  again." This round reuses it, so the guard is applied. Round 1's own finding was that this fragility "did
  not appear to correlate with anomalously different accuracy," so no material change to any comparison is
  expected from this fix; it removes the numerical-astronomical-value artifact, not the finding.
- **`bptt_ceiling_ev(sub, ear, task, X, y_target, Xte, yte, cfg, locked_set, seed)`** — a **necessary,
  disclosed, near-full reimplementation** of `lm_hello_v3.bptt_ceiling`'s ~110-line torch settle+feature+train
  loop (round 1's D-V4-3 explicitly declined this reimplementation because round 1's feature family never
  varied within the rig; this round's independent variable IS the feature family, so the torch feature-block
  construction — the single hardcoded line `if t == T - 1: cols += [cos,sin]` — must become
  `if t in locked_set: cols += [cos,sin]`, and `D` must come from `feat_offsets_ev`, not `lm_hello_v3.feat_offsets`).
  Every other line (the settle recursion, the `Kt`/`Wm`/`bm` parameters, the Adam optimizer, the frozen
  epoch-0 standardization, the mask-restricted gradient, the eval pass) is copied unchanged from
  `lm_hello_v3.bptt_ceiling` (read in full, `lm_hello_v3.py:732-844`). This duplication is the direct
  analogue of round 1's own disclosed `oracle_probe` vs `reservoir_flux_probe` duplication (round-1 prereg
  §4.1) — same pattern, one level up, disclosed here rather than discovered later.
- **`locked_set_for(task, family)`** — the one-line dial switch (§4).
- **`run_one_seed_ev` / `run_cell` / `adjudicate` reuse:** per-seed records are built with the **identical
  key names** `lm_hello_v4_taskgate.adjudicate_candidate` expects
  (`majority, pooled, bptt, oracle_random_acc, oracle_random_diag, oracle_structured_acc,
  oracle_structured_diag`) so **the round-1 adjudicator function itself is called unmodified**
  (`lm_hello_v4_taskgate.adjudicate_candidate(per_seed)`) — the dual-gate tokens, the leave-one-seed-out
  robustness check, and the `S-R` bonus-diagnostic token are **the same frozen logic**, not re-derived, for
  every cell in this round. **No new token vocabulary is introduced** (see §9 D-TG2-2 on the task
  assignment's `GATE-FAIL-SATURATED` phrasing vs the existing `GATE-FAIL-RESERVOIR-SUFFICIENT` token).

---

## 6. Frozen bars, margins — UNCHANGED, imported read-only (symmetric with round 1, no new bar invented)

`MARGIN_FEAS = lm_hello_v4_taskgate.MARGIN_FEAS = 0.15`; `ROOM_MARGIN = lm_hello_v4_taskgate.ROOM_MARGIN =
0.15`; `STRUCT_MARGIN = lm_hello_v4_taskgate.STRUCT_MARGIN = 0.05`; `COLLAPSE_PRED_MAX =
lm_hello_v4_taskgate.COLLAPSE_PRED_MAX = 0.85`; `POOLED_OK_THRESH = 0.10`. Reusing the exact round-1 bars
(not retuning them for the new feature family) keeps the family-dial comparison symmetric: the SAME gate a
cell had to clear in round 1 is the gate every cell must clear here, so any `GATE-PASS` this round is
directly comparable to round 1's uniform `GATE-FAIL-INFEASIBLE`, not an artifact of a loosened bar.

Measurement quantum at dev scale is unchanged from round 1 (`n_heldout=360` ⇒ per-seed quantum `≈0.0028`,
pooled-3-seed `≈0.0009`) — `0.15` remains `~54×` the pooled quantum.

---

## 7. Frozen both-way tokens per cell (adjudication order, unchanged from round 1, imported)

Per `(candidate, family)` cell, over the 3-seed pooled means, `lm_hello_v4_taskgate.gate_token` /
`lm_hello_v4_taskgate.adjudicate_candidate` (unmodified) emit exactly one of:

1. **`GATE-FAIL-INFEASIBLE`** — `bptt < majority + 0.15`.
2. **`GATE-FAIL-RESERVOIR-SUFFICIENT`** — feasible, but `bptt − oracle_random < 0.15` (the task assignment's
   `GATE-FAIL-SATURATED` phrasing names the same concept — a frozen random medium's oracle already
   saturates the feasible ceiling; the token string kept is the one the reused, unmodified adjudicator
   function already emits, per D-TG2-2, §9).
3. **`GATE-PASS`** — feasible AND `bptt − oracle_random ≥ 0.15`.
4. **`AMBIGUOUS`** (leave-one-seed-out flip, appended to the token string, never silently relabeled).

Bonus, per cell, non-gating: **`S-R-REPRODUCED`** (`oracle_structured − oracle_random ≥ 0.05`) /
**`S-R-NOT-REPRODUCED`**.

**Harness-sanity precondition (hard-gates the whole run, unchanged in spirit from round 1 §6, adapted to the
new family):** at `--smoke` scale, on `BIND3/event_locked` (the easiest candidate, the new family), at least
one of `{bptt, oracle_structured}` must clear `majority+0.15`, or the harness is presumed broken (a plumbing
bug, not a finding) and `--dev` refuses.

---

## 8. Pre-registered honest outcomes (both-way; §12 will append the measured numbers, never relabeling this section)

Any of the following, independently per cell, are worth having:

- **The bracket opens somewhere:** at least one `(candidate, event_locked)` cell reaches `GATE-PASS` while
  the matched `summary_only` cell (where run) does not. This licenses writing the v4 task spec (§8.1) around
  that exact cell's config.
- **The bracket persists everywhere:** every cell — `event_locked` included — is `GATE-FAIL-INFEASIBLE` or
  `GATE-FAIL-RESERVOIR-SUFFICIENT`, i.e. no dial setting tried (round-1 summary-only, this round's
  event-locked, v3-round-1's every-window) lands in the feasible-and-insufficient middle. This is itself a
  decisive, reportable finding: it would mean the starvation/saturation bracket in THIS substrate/BPTT/oracle
  instrument family is not an artifact of exactly where the dial sat in round 1, and the missing regime is
  not reachable by re-weighting *which windows* get rich features — pointing at either the readout (a linear
  decoder over hand-built flux summaries) or the substrate's carry mechanism (a T=0 gradient settle with no
  persistent memory beyond the immediately-preceding window's phase) as the deeper bottleneck, not the
  feature-selection dial. §8.2 below commits in advance to naming what a different read would need to change.
- **A mixed result** (e.g. `event_locked` moves BPTT up but reservoir-random moves up by the same or more,
  keeping room ≈ constant; or BIND3 opens while BIND4/BIND4-DEEP do not) is explicitly anticipated and would
  itself answer "arity vs information-per-window" as the controlling axis — reported plainly either way.
- **The S−R bonus diagnostic** may recover (`event_locked` reproduces the wave-1 signature where
  `summary_only` did not) independently of the main gate token — this is flagged as an important result on
  its own even if no cell reaches `GATE-PASS`, per the task mandate ("either answer is important").

### 8.1 If a cell reaches `GATE-PASS`: the v4 task spec commitment

If any cell passes, §12 (post-run) will state, as the literal v4 build spec: the exact candidate (`C, K_ARY,
seq_len, fact_pos, weights`), the exact feature family (`locked_set` rule), the exact substrate sizing
(`N_E,N_R,N_H,d`), and the exact dev config (`n_train, n_heldout, settle_iter`) of that cell — nothing more
is invented; the passing cell's own configuration IS the spec.

### 8.2 If the bracket persists: what a fundamentally different read would need to supply

Named here, BEFORE the run, so it is not backfilled: if no dial setting opens the middle, the two next moves
the corpus already points at (not run in this budget) are (i) **learned features** — replace the hand-built
summary/per-site split with a *learned* linear or shallow readout over the FULL per-site-per-window family
(the v3-round-1 "every window" case), trained end-to-end so it can allocate capacity to whichever windows
carry the fact information, rather than a human-authored dial; the risk this doesn't fix is the SAME risk
that made v3-round-1 saturate (a random reservoir's raw per-site trace may already be linearly decodable
everywhere, leaving nothing for structure or learning to add) — so this would need to be gated by the SAME
dual criterion, not assumed to help; (ii) **the N2-reads-N1 architecture**
(`docs/REFEREE_LM_HELLO_V3_2026-07-18.md` Part 2, C1/convergence section, read this session) — relocate the
"which window matters" decision itself into a second learned oscillator network reading N1's flux, rather
than encoding it as a fixed human-chosen `locked_set`; this changes what "feasible" tests (a learned reader
instead of a fixed rule) and would need its own fresh dual-gate pre-check before any learner is built on it,
exactly the discipline this whole TASKGATE line exists to enforce.

---

## 9. Disclosed deviations / limitations (named before any run)

- **D-TG2-1** `oracle_probe_ev`'s standardization floor is `max(Ftr.std(0), 1e-3)`, not round 1's
  `Ftr.std(0)+1e-9` — a disclosed fix of round 1's own named numerical fragility (§5 above), reusing
  `lm_hello_v3.train_student`'s existing floor constant, not inventing a new one.
- **D-TG2-2** The task assignment's phrasing `GATE-FAIL-SATURATED` is treated as the SAME concept as the
  existing, already-frozen `GATE-FAIL-RESERVOIR-SUFFICIENT` token (both mean: feasible, but a frozen random
  medium's oracle ties or nearly ties the feasible ceiling — no room). The existing token string is kept
  (the reused, unmodified `adjudicate_candidate` function emits it) rather than introducing a second string
  for the identical condition, to avoid a same-value/wrong-object duplication in the token vocabulary
  (AGENT.md §0.1 anti-pattern catalogue). This is a naming-continuity choice, not a semantic change.
- **D-TG2-3** `bptt_ceiling_ev` is a near-full reimplementation of `lm_hello_v3.bptt_ceiling` (§5) — the one
  necessary duplication this round's independent variable (the feature family) forces; disclosed, not
  discovered later.
- **D-TG2-4** BIND4-DEEP/`summary_only` is cited from round 1's committed results
  (`lm_hello_v4_taskgate_results.json`, `bptt=0.163, oracle_random=0.174, oracle_structured=0.193`), not
  re-run — it is byte-identical in family to round 1's own measurement of that exact cell. BIND3/`summary_only`
  and BIND4/`summary_only` ARE re-run fresh in this file (not merely cited) specifically to serve as a
  reproduction/consistency check on `free_pass_ev`/`bptt_ceiling_ev`'s correctness before trusting the new
  `event_locked` numbers computed by the same new code paths (§10).
- **D-TG2-5** This is a **development-tier pre-check** (3 seeds, `--dev`-scale only), matching round 1's own
  tier (D-V4-1 there). No `--run --confirm-verdict` gate is implemented (mirrors round 1; this is explicitly
  not a frozen ≥5-seed verdict).
- **D-TG2-6** `n_train=260` is unchanged from round 1 and is small relative to the state space for
  BIND4/BIND4-DEEP (as round 1 disclosed, D-V4-5 there); the same caveat applies here — if a cell is
  `GATE-FAIL-INFEASIBLE`, the appropriate first check (per round 1's own precedent, already run there and
  negative for `summary_only`) is more data/epochs before concluding infeasibility, and this is flagged if it
  recurs, but is not pre-committed as a mandatory rerun in this budget (round 1 already showed a 6.7×/3×
  rescue attempt failed on `summary_only`; repeating that exact check here would not test the feature-family
  dial, which is this round's actual question).
- **D-TG2-7** The pulse mechanism (`pulse_cfg`) is not threaded through `free_pass_ev`/`bptt_ceiling_ev` at
  all (both substrates have `latch=False`, `sub.rings=[]`, so `pulse_cfg` is always `None` and inert in round
  1 too — this round drops the dead parameter from the new functions' signatures entirely rather than
  carrying an always-`None` argument, a simplification, not a scope change).

---

## 10. Determinism, checkpointing, runtime, gate

- **Determinism:** identical to round 1 — `numpy.random.default_rng` frozen seeds (task batches
  `100/300 + 7·s`; embedding seed `89`; torus-reservoir medium seed `550000+s`); BPTT `torch.manual_seed(s)`.
  No `hash()`.
- **Checkpointing:** per-`(candidate,family)`-cell incremental JSON
  (`lm_hello_v4_taskgate2_results.json`, keyed `f"{candidate}__{family}"`) — `--dev` resumes by skipping
  cells already present with `n_seeds_done==3`.
- **Runtime projection (from round 1's measured per-seed BPTT wall time, `lm_hello_v4_taskgate_results.json`
  `bptt_seconds`, cited: BIND3≈99s, BIND4≈123s, BIND4-DEEP≈177s per seed):** 5 cells × 3 seeds ≈
  `3·(99+99+123+123+177) ≈ 1863s` (~31 min) of BPTT alone, plus oracle-probe overhead (logistic regression,
  seconds per call, small next to BPTT) — projected **≈35 minutes total**, run via
  `nohup ../../../.venv/bin/python -u lm_hello_v4_taskgate2.py --dev > lm_hello_v4_taskgate2_dev.log 2>&1 &`
  per the M1-box convention, polled in the foreground with blocking until-loops (background monitors do not
  re-invoke the agent on this box).
- **Gate:** this file is committed to git BEFORE `--dev` is run (prereg-before-stats; no hard
  `--confirm-verdict` code gate, per D-TG2-5, mirroring round 1's D-V4-1 — a discipline convention, since this
  is explicitly a development-tier pre-check).

---

## 11. Citation / verification log (every file:line cited above was opened and read this session)

| claim used here | source | verified |
|---|---|---|
| round-1 gate table, all three GATE-FAIL-INFEASIBLE, bptt 0.163-0.196 | `docs/LM_HELLO_V4_TASKGATE_RESULTS_2026-07-18.md` §1 | read |
| round-1 robustness checks (6.7x data/3x epochs; ring embedding), both negative | `docs/LM_HELLO_V4_TASKGATE_RESULTS_2026-07-18.md` §2.1/§2.2 | read |
| diagnosed bottleneck: summary-only family discards scattered-fact-window phase | `docs/LM_HELLO_V4_TASKGATE_RESULTS_2026-07-18.md` §2.3 | read |
| named next step: read per-site phase at each fact's own window | `docs/LM_HELLO_V4_TASKGATE_RESULTS_2026-07-18.md` §5 | read |
| S-R bonus not reproduced round 1 (+0.008/+0.013/+0.019, all < 0.05) | `docs/LM_HELLO_V4_TASKGATE_RESULTS_2026-07-18.md` §1/§3 | read |
| v3 round-1 calibration: per-site-per-window family saturates reservoir oracle 0.91-1.00 | `docs/LM_HELLO_V3_PREREG_2026-07-18.md` §8 | read |
| BindTask genuinely-joint certificate, gcd assertion, fact_pos<seq_len-1 assertion | `experiments/lm_hello/lm_hello_v4_taskgate.py:74-125` | read |
| round-1 substrate/media builders, N_E=N_R=N_H=12, rho=4*K_CRIT | `experiments/lm_hello/lm_hello_v4_taskgate.py:138-178` | read |
| round-1 oracle_probe (hyperparameter template) | `experiments/lm_hello/lm_hello_v4_taskgate.py:187-214` | read |
| round-1 gate_token/adjudicate_candidate (reused verbatim) | `experiments/lm_hello/lm_hello_v4_taskgate.py:227-273` | read |
| round-1 bptt_seconds per candidate (runtime projection) | `experiments/lm_hello/lm_hello_v4_taskgate_results.json` | read |
| `lm_hello_v3.window_features`/`win_dim`/`feat_offsets`/`free_pass` (terminal boolean generalized) | `experiments/lm_hello/lm_hello_v3.py:334-416` | read |
| `lm_hello_v3.bptt_ceiling` (torch feature-block construction to be generalized) | `experiments/lm_hello/lm_hello_v3.py:732-844` | read |
| `lm_hello_v3.train_student`'s sd-floor convention (`sd = where(sd<1e-3, 1.0, sd)`) reused for D-TG2-1 | `experiments/lm_hello/lm_hello_v3.py:638-642` | read |
| numerical fragility in `oracle_probe`'s `sd+1e-9` floor, named as worth fixing on reuse | `docs/LM_HELLO_V4_TASKGATE_RESULTS_2026-07-18.md` §4 | read |
| K_CRIT=0.90 op-point (transitively) | `experiments/ep_kuramoto/routing_check.py:84`, `experiments/ep_kuramoto/binding_by_relaxation.py:141` | read |
| referee Part 2 N2-reads-N1 architecture (cited for §8.2, not re-derived) | `docs/REFEREE_LM_HELLO_V3_2026-07-18.md` Part 2 (C1, convergence section) | read |

*Nothing above is claimed measured. §8 is the frozen both-way outcome space; §12 (not yet written) will
append the measured numbers after `--dev` runs, exactly as round 1's §12 did — never relabeling this
section.*

---

## 12. DEVELOPMENT-TIER READOUT (2026-07-19; 5 fresh cells x 3 seeds + 1 cited cell; frozen dev config;
full detail in `docs/LM_HELLO_V4_TASKGATE2_RESULTS_2026-07-19.md`)

**THE BRACKET PERSISTS.** All 6 cells (`{BIND3,BIND4,BIND4-DEEP} x {summary_only,event_locked}`) are
**`GATE-FAIL-INFEASIBLE`**, robust to leave-one-seed-out on every freshly-run cell. Event-locked reads (full
per-site cos/sin phase at each fact's own window + terminal, `D` 90->162 / 108->204 / 156->252) moved `bptt`
by at most `∓0.010` relative to the matched summary-only cell in every candidate — within cross-seed noise
(observed spreads 0.02-0.05), not a real effect; `bptt` remains at or below majority itself in every cell
(required `>= majority+0.15 ~ 0.37-0.39`, measured `0.163-0.203`). The bonus S-R diagnostic is
**`S-R-NOT-REPRODUCED`** on all 6 cells (gaps -0.008 to +0.019, all far under `STRUCT_MARGIN=0.05`) —
event-locking does not recover the wave-1 `BINDING-SURVIVES-RESERVOIR` signature either. A reproduction
check (re-running `summary_only` fresh in this file for BIND3/BIND4) confirms `majority/pooled/bptt/
oracle_random` reproduce round 1's committed numbers exactly; `oracle_structured` differs modestly, traced
to a disclosed, deliberate fix (D-TG2-1: `max(sd,1e-3)` floor, removing the `~5e5x` feat_std blowup round 1's
own results doc named in exactly the BIND4/seed2/oracle_structured cell) — no qualitative conclusion changes.
A citation-transcription bug (BIND4-DEEP/summary_only cited with only 1 of 3 seeds) was caught by the
reproduction check's own discipline and corrected before this readout was written.

**Verdict, read plainly per the task mandate:** the feature-selection dial (which windows get rich per-site
phase vs summary-only) is demonstrably **not** the controlling variable for this task family's
learnability on this vehicle — neither extreme (v3-round-1's every-window family, which saturated an
*easier* task) nor round-1's summary-only family, nor this round's named middle setting, lands in the
feasible-and-reservoir-insufficient band. The binding lift measured in the wave-1 CSP/joint-relaxation
vehicle (`S-R=+0.1204`) is **CSP/relaxation-specific**, not a general property recoverable by choosing a
genuinely-joint supervised label and reading the right windows through a linear flux decoder — round 1's
"binding names the task" recommendation is re-scoped, not retracted (SS6 of the results doc). A disclosed,
not-measured, sharper hypothesis for *why*: every decoder here (BPTT's head, the oracle's logistic
regression) is linear in the concatenated flux feature vector, and a `K_ARY>=3`-way modular sum is not
realizable by a linear map over any fixed per-fact encoding — round 1's own ring-embedding diagnostic (fixing
the encoding) and this round's event-locking (fixing which window is read) each independently failed to
rescue feasibility, consistent with the missing ingredient being the **combination step itself**, not either
axis tested so far. Named next steps (neither built here): a learned nonlinear reader over the full
per-site-per-window family, or the N2-reads-N1 architecture (a second EP-legal oscillator network performing
the combination in its own settle) — each would need its own fresh dual-gate pre-check before any learner is
built on it.

No frozen token; this is a development-tier pre-check (D-TG2-5); a frozen verdict, if ever wanted, requires
separately-assigned fresh FATAL-capable referees.

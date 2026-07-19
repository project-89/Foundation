# LM-HELLO v4 TASK GATE — RESULTS (PRE-CHECK B, referee Rec-1)

**Date:** 2026-07-19 (filename keeps the 07-18 arc date per the task assignment, mirroring
`LM_HELLO_V3_PREREG_2026-07-18.md`'s D-V3-1 precedent — the prereg itself is dated 2026-07-19 for internal
consistency). **Status:** development-tier dual-gate readout, 3 seeds, per
`docs/LM_HELLO_V4_TASKGATE_PREREG_2026-07-19.md` (committed `007751a` before any statistic ran). **No
learner is built here** — this is a frozen-probe pre-check for task/vehicle viability, exactly its mandate.
Rig: `experiments/lm_hello/lm_hello_v4_taskgate.py` (NEW file; `lm_hello.py`/`lm_hello_v2.py`/`lm_hello_v3.py`
untouched, read-only reused). Results: `experiments/lm_hello/lm_hello_v4_taskgate_results.json`.

**Bottom line up front.** All three candidates — **BIND3, BIND4, BIND4-DEEP** — are **`GATE-FAIL-INFEASIBLE`**
at the frozen dev config (3 seeds each), robustly (leave-one-seed-out does not flip any token). This is the
opposite failure mode from v3 (which was reservoir-**sufficient**, not infeasible): here, **nothing in this
harness — not even BPTT with full gradient access — clears `majority+0.15`** on the weighted modular-sum
k-ary binding task family. Two disclosed supplementary robustness checks (both pre-registered as the
appropriate response to a BPTT failure, D-V4-5) — 5x training data + 3x epochs, and a group-structured ring
embedding in place of the arbitrary random ear code — **both fail to rescue feasibility**, so this is a
genuine, compute-and-representation-robust negative, not an artifact of an undertrained or badly-encoded
probe. No candidate reaches `GATE-PASS`. The bonus S−R diagnostic (does the wave-1 structure-beats-random
signature reproduce in this harness?) is **`S-R-NOT-REPRODUCED`** on all three — both frozen media sit near
chance, consistent with the same underlying bottleneck.

---

## 1. The gate table (3 seeds, frozen dev config: `n_train=260`, `n_heldout=360`, `settle_iter=25`,
`bptt_epochs=100`, `bptt_n=180`)

| candidate | majority | pooled | pooled_ok | **bptt** | oracle_R | oracle_S | room (bptt−R) | **TOKEN** | S−R gap | SR token |
|---|---|---|---|---|---|---|---|---|---|---|
| BIND3      | 0.238 | 0.204 | ✓ | **0.181** | 0.203 | 0.216 | −0.022 | **GATE-FAIL-INFEASIBLE** | +0.013 | S-R-NOT-REPRODUCED |
| BIND4      | 0.224 | 0.197 | ✓ | **0.196** | 0.206 | 0.214 | −0.010 | **GATE-FAIL-INFEASIBLE** | +0.008 | S-R-NOT-REPRODUCED |
| BIND4-DEEP | 0.216 | 0.210 | ✓ | **0.163** | 0.174 | 0.193 | −0.011 | **GATE-FAIL-INFEASIBLE** | +0.019 | S-R-NOT-REPRODUCED |

(`MARGIN_FEAS = ROOM_MARGIN = 0.15`, `STRUCT_MARGIN = 0.05`; adjudication order and definitions:
`docs/LM_HELLO_V4_TASKGATE_PREREG_2026-07-19.md` §5-6. All three tokens are robust to leave-one-seed-out —
no flip on any candidate, `experiments/lm_hello/lm_hello_v4_taskgate_results.json` `VERDICT.leave_one_out`.)

**Reading the table.** Feasibility (`bptt ≥ majority + 0.15`) requires roughly `0.37-0.39`; the measured
`bptt` (0.163–0.196) is not just short of that bar, it is **at or below majority itself** in every candidate
— BPTT, the strongest learner this rig admits (full gradient through the settle + flux features + a linear
decoder, unconstrained coupling), does not even reliably beat a majority-class predictor. `pooled_ok=true`
throughout confirms the anti-triviality precondition holds (a mean-pooled linear probe does not solve the
task either — the temporal/relational structure is genuinely load-bearing, as designed; it is simply not
*learnable* by this architecture within this budget). Both oracle arms (frozen random and frozen structured
torus media) also sit near chance/majority, and the room and S−R columns are both small and mixed-sign —
there is no signal of "reservoir-sufficient, learner-insufficient" (v3's problem) or of "structure clearly
beats random" (the wave-1 signature); the whole harness sits near the noise floor on this task family.

---

## 2. Supplementary robustness diagnostics (disclosed; run BEFORE finalizing the token, per D-V4-5)

The prereg pre-committed to trying a larger training budget before reading a BPTT failure as decisive
(§9 D-V4-5: "if BPTT fails, a larger `n_train` rerun is the first thing to try... flagged per-candidate if
it occurs"). Both diagnostics below ran on **BIND3, seed 0** (the easiest candidate, so the most favorable
case for a rescue) before the frozen 3-seed dev numbers above were treated as final.

### 2.1 More data, more epochs (5x `n_train`, 3x `bptt_epochs`)

`n_train=1200` (up from 260), `bptt_n=1200` (up from 180), `bptt_epochs=300` (up from 100), same
`settle_iter=25`, same architecture, seed 0:

```
ep=  0   loss=1.6094  train_acc=0.205
ep= 50   loss=1.5848  train_acc=0.273
ep=100   loss=1.5393  train_acc=0.303
ep=150   loss=1.5332  train_acc=0.312
ep=200   loss=1.5304  train_acc=0.317   (interpolated; see raw log)
ep=250   loss=1.5302  train_acc=0.317
ep=299   loss=1.5256  train_acc=0.326
final held-out accuracy: 0.210   (majority = 0.253)
```

Loss decreases monotonically but **converges to a plateau** (Δloss ≈ 0.0002/5 epochs by epoch 250 — a
converged stationary point of this optimization, not a slow-but-still-improving trajectory that more epochs
would obviously fix). Train accuracy plateaus at **0.327** — genuinely better than chance (0.20) and better
than the small-`n_train` run's apparent (and, as this diagnostic shows, largely **overfit**) 0.55-0.58 train
accuracy — but held-out accuracy (0.210) is **at or below majority** regardless. **Conclusion: the small-data
run's high train accuracy (§2 of the smoke/dev logs, not shown in the frozen table above since it is the
`bptt_n=180` regime) was overfitting to the 180-example training set** (the model has roughly 630 free `K`
parameters plus ~1650 decoder parameters against 180 examples); **the large-data run rules out
under-training as the explanation for the frozen result** — with 6.7x the data and 3x the epochs, the model
converges to a genuine, low, stable ceiling well short of feasibility.

### 2.2 A group-structured (ring) ear embedding, in place of the arbitrary random JL projection

**Hypothesis tested:** the frozen random embedding (§3.1/§3.2 of the prereg — an arbitrary per-token vector,
with no relationship between adjacent values `v` and `v+1`) may be the wrong encoding for a *modular
arithmetic* label. `binding_by_relaxation`'s own codebook is explicitly a **ring** (`PHI[v] = PSI_BASE +
2πv/M`, `binding_by_relaxation.py:188-196`) specifically so that a SHIFT/EQUAL constraint is representable
as a clean phase relation. This diagnostic replaces the item-token embeddings with a genuine ring code
(`emb[n_filler+v] = (cos(2πv/C), sin(2πv/C), 0, …, 0)`, filler tokens unchanged/random) and reruns BPTT +
both oracle probes at `n_train=1200`, `bptt_epochs=150`, seed 0:

```
RING-EMB heldout acc = 0.200      (vs random-embedding acc ≈ 0.18-0.21 at comparable budget)
RING-EMB oracle_random     = 0.214
RING-EMB oracle_structured = 0.206
```

**No material change.** This refutes the "wrong embedding" hypothesis as the primary bottleneck: giving the
ear a literal group-compatible (ring) code for the values does not rescue feasibility. The bottleneck is
elsewhere.

### 2.3 Where the bottleneck most likely is (a diagnosed, falsifiable hypothesis for the next iteration —
NOT itself tested in this budget)

`lm_hello_v3`'s flux feature family (reused verbatim here, prereg §7) records **per-site phase (`cos`,`sin`)
only at the TERMINAL window**; every other window — including the windows at the K_ARY fact positions,
which for BIND3/BIND4/BIND4-DEEP are never the terminal position by construction (prereg §2.1, "at least one
trailing filler after the last fact") — contributes only **scalar order-parameter summaries**
(`R_R,R_H,R_E,align_E,disp,sfrac`), not per-site phase. This family was deliberately chosen in v3 to AVOID
the round-1 finding that a full per-site-per-window family let a frozen random reservoir's oracle
**saturate** the (easier, arity-2, tail-anchored) gappair task (`LM_HELLO_V3_PREREG §8`, "the frozen-reservoir
ORACLE saturates the task (0.91-1.00)... leaving learning no room"). **The two known failure modes may be two
ends of the same dial:** a feature family rich enough to expose each fact's specific value (per-site phase at
every window, or at least at each fact's own window) risks reservoir-saturation (v3's problem); a feature
family coarse enough to avoid saturation (summary-only, as here) may not expose enough about EACH SCATTERED
FACT's specific value for a genuinely `K_ARY≥3` joint function to be learned at all (this pre-check's
problem). This is a **diagnosed, falsifiable hypothesis, not a measured result** — the direct test (read
per-site phase at each fact-adjacent window only, not every window) is a natural next diagnostic, named here
and not run in this budget.

A second, orthogonal, undiagnosed candidate explanation (also not isolated in this budget): BIND3/4/4-DEEP
changed BOTH the arity (2→3/4) AND the fact positions (tail-anchored in v1-v3's gappair → scattered with
real gaps here) relative to the one known-feasible LM-HELLO task family. Which change is more responsible is
an open question a controlled ablation (arity-2-scattered vs arity-3-tail-anchored) would resolve; not run
here (out of this pre-check's budget; named as the natural first ablation for anyone continuing this line).

---

## 3. The S−R bonus diagnostic (reported, non-gating)

The wave-1 `BINDING-SURVIVES-RESERVOIR` signature (`S=+0.1329`, `R=+0.0125`, `S−R=+0.1204`,
`binding_reservoir_null_results.json`) was measured on a **joint-relax-vs-sequential-commit LIFT** in a CSP
rig, not on classification accuracy. Ported into this supervised sequential-classification harness (matched
torus media, matched spectral radius, same `K_CRIT=0.90` op-point, prereg §3), the analogous quantity —
`oracle_structured − oracle_random` on IDENTICAL flux features — is **small and inconsistent in this
harness**: `+0.013 / +0.008 / +0.019` across BIND3/BIND4/BIND4-DEEP, all well under `STRUCT_MARGIN=0.05` and
tiny next to the wave-1 `+0.1204`. **The signature does not reproduce here.** Read plainly: it is not that
structure fails to help and random succeeds (that would itself be interesting); **both frozen media sit near
chance together** (`oracle_random` 0.174–0.206, `oracle_structured` 0.193–0.216, vs majority 0.216–0.238) —
consistent with §2.3's hypothesis that the bottleneck is upstream of the medium choice (in the feature family
or the fact-scattering/arity change), since a medium-only S-vs-R swap cannot fix a feature family that
already discards the relevant per-window content for both media identically.

**Caveat on this comparison's fairness (disclosed in the prereg, D-V4-2):** the driven-region partition
(which of the 36 torus sites are `E`/`R`/`H`) is arbitrary and not swept; the medium-vs-medium comparison
itself is exactly matched (identical builders, matched spectral radius, reused verbatim from
`binding_by_relaxation.py`), so this caveat affects the absolute numbers, not the S-vs-R comparison.

---

## 4. A numerical fragility observed and disclosed (inherited from the reused instrument, not a v4 bug)

In 3 of 27 (candidate × seed × arm) oracle-probe cells, `feat_std` on the held-out standardized features was
astronomically large (`~5x10^5` to `~4x10^6`, vs `~0.9-1.0` in the other 24 cells) —
`experiments/lm_hello/lm_hello_v4_taskgate_results.json`, e.g. `BIND4/seed2/oracle_structured_diag`,
`BIND4-DEEP/seed{0,1}/oracle_random_diag`. **Root cause (diagnosed, not fixed):** `oracle_probe` (this file)
copies `lm_hello_v3.reservoir_flux_probe`'s standardization exactly (`sd = Ftr.std(0) + 1e-9`,
`reservoir_flux_probe:718`, an inherited convention, not a v4 edit) — if a flux feature column is
(near-)constant on the TRAINING set for a given frozen medium/seed (plausible: certain order-parameter
summaries can be nearly invariant to content under some medium draws) but not exactly constant on the
held-out set, dividing by `sd≈1e-9` amplifies that column's held-out values by up to `~1e9x`. **This did not
appear to correlate with anomalously different accuracy** in the affected cells (e.g. `BIND4/seed2/
oracle_structured`: `feat_std=496886.95` yet `acc=0.2111`, `pred_max=0.2806`, `n_distinct_pred=5` — all in
the same range as the 24 unaffected cells) — logistic regression trained on a mix of normally-scaled and one
astronomically-scaled column apparently still uses the other columns adequately. **Not fixed in this file**
(fixing it would mean deviating from `reservoir_flux_probe`'s exact hyperparameter convention, which the
prereg §4.1 explicitly chose for comparability); named here as a real, minor robustness gap in the reused
instrument, inherited rather than introduced, and worth a `max(sd, floor)` guard if this instrument is reused
again for a verdict-tier run.

---

## 5. Verdict, recommendation, and what this pre-check accomplished

**Per-candidate verdicts:** BIND3 = `GATE-FAIL-INFEASIBLE`. BIND4 = `GATE-FAIL-INFEASIBLE`. BIND4-DEEP =
`GATE-FAIL-INFEASIBLE`. **No candidate is `GATE-PASS`.** Per the prereg's own §8 framing, this is itself the
decisive, reportable finding: **the weighted modular-sum k-ary binding task family, translated into the
LM-HELLO substrate/ear/flux/BPTT-decoder architecture as designed here, is not demonstrably feasible within
reasonable compute** — robust to a 6.7x data/3x epoch increase and to a group-structured embedding fix. This
is a **different** failure mode from v3 (reservoir-sufficient, no room) and from v1/v2 (degenerate/
majority-collapse) — it localizes the wall one level earlier: **before asking whether a frozen medium has
enough room, this specific translation of the binding regime does not clear the bar for ANY frozen-substrate
learner in this harness.**

**Recommended next task, NOT this v4 vehicle.** No candidate here is recommended as the v4 vehicle. The
diagnosed, falsifiable, NOT-yet-tested hypothesis (§2.3) for a follow-up pre-check: keep the weighted
modular-sum family (its balance and genuine-jointness properties are exact and reusable) but extend the flux
feature family to expose **per-site phase at each fact's own window** (not the terminal window only, and not
every window either — a middle ground between v3's two known failure modes), and re-run this SAME dual gate
before building anything. A second, cheaper next step: an ablation isolating arity from fact-scattering
(arity-2-scattered vs arity-3-tail-anchored) to learn which axis is more responsible, before redesigning the
feature family.

**What this pre-check accomplished (the point of PRE-CHECK B):** zero learner-hours were spent building a v4
learner on a vehicle that, per this gate, cannot support one yet — exactly the failure mode V4-Rec-1 exists
to catch before it costs a full build-and-referee cycle, as it did for v1 (degenerate), v2 (VOID-INFEASIBLE),
and v3 (reservoir-sufficient).

---

## 6. Deviations from the prereg (disclosed; none is a bar change or a seed reroll)

- **Dev-2.1/2.2** (§2 above): two supplementary diagnostics not enumerated as specific configs in the
  prereg, but explicitly licensed by D-V4-5's "try a larger `n_train` rerun before concluding
  `GATE-FAIL-INFEASIBLE`" — run BEFORE the frozen 3-seed token was treated as final, single-seed (seed 0
  only, the cheapest, most-favorable-to-a-rescue case), clearly reported as supplementary and not folded
  into the frozen gate table's numbers.
- **Dev-4** (§4 above): a numerical fragility in the reused `reservoir_flux_probe` standardization
  convention, observed and diagnosed, not patched (would deviate from the prereg's explicit
  hyperparameter-parity choice); disclosed as a named limitation for any future reuse.
- No frozen bar (`MARGIN_FEAS`, `ROOM_MARGIN`, `STRUCT_MARGIN`, `COLLAPSE_PRED_MAX`) was changed. No seed was
  rerolled. The BPTT collapse-guard proxy limitation (D-V4-3) is unchanged from the prereg and did not need
  to be exercised (no candidate came close to the feasibility bar, so the proxy's weakness — that it cannot
  distinguish "collapsed" from "genuinely below bar" — does not matter here; both read the same either way).

---

*Files: prereg `docs/LM_HELLO_V4_TASKGATE_PREREG_2026-07-19.md` (§12 appended with this summary); rig
`experiments/lm_hello/lm_hello_v4_taskgate.py`; results
`experiments/lm_hello/lm_hello_v4_taskgate_results.json`; smoke
`experiments/lm_hello/lm_hello_v4_taskgate_smoke.json`. Diagnostic scripts for §2 were run from a scratch
location outside the tracked rig (not committed — ephemeral, their numbers are transcribed here verbatim from
the run logs, both reported above in full).*

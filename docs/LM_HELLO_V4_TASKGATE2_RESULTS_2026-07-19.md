# LM-HELLO v4 TASK GATE ROUND 2 — RESULTS: the EVENT-LOCKED feature variant

**Date:** 2026-07-19. **Status:** development-tier dual-gate readout, 5 fresh cells (3 seeds each) + 1 cited
cell, per `docs/LM_HELLO_V4_TASKGATE2_PREREG_2026-07-19.md` (committed `21b953d` before any statistic ran).
**No learner is built here** — this is a frozen-probe pre-check, exactly its mandate. Rig:
`experiments/lm_hello/lm_hello_v4_taskgate2.py` (NEW file; `lm_hello.py`/`lm_hello_v2.py`/`lm_hello_v3.py`/
`lm_hello_v4_taskgate.py` untouched, read-only reused). Results:
`experiments/lm_hello/lm_hello_v4_taskgate2_results.json`. Runtime: 1853s (~31 min), matching the prereg's
~35-min projection.

**Bottom line up front. THE BRACKET PERSISTS.** Event-locked reads (full per-site cos/sin phase at each
fact's own presentation window + the terminal window) do **not** open the middle regime. All 6 cells —
`{BIND3, BIND4, BIND4-DEEP} × {summary_only, event_locked}` — are **`GATE-FAIL-INFEASIBLE`**, robust to
leave-one-seed-out on every cell. BPTT with full gradient access through the settle + the richer feature
family still cannot clear `majority+0.15` (required ≈0.366–0.388; measured 0.163–0.203 — at or below majority
itself, exactly round 1's failure mode, unchanged). Doubling-to-tripling the feature dimensionality
(`D` 90→162, 108→204, 156→252) moved BPTT by at most `∓0.010` across all three candidates — **within
cross-seed noise, not a real effect** (per-seed spreads inside a single cell run 0.02–0.05). The bonus S−R
diagnostic is **`S-R-NOT-REPRODUCED`** on all 6 cells (gaps `−0.008` to `+0.019`, all far under
`STRUCT_MARGIN=0.05`) — event-locking does **not** recover the wave-1 `BINDING-SURVIVES-RESERVOIR`
signature either. **Read plainly per the task mandate's own framing: the binding lift measured in the
CSP/joint-relaxation vehicle is CSP/relaxation-specific, not a general property of "genuinely-joint tasks
read through a Kuramoto-settle flux with a linear decoder" — the "binding names the task" recommendation
from round 1 needs re-scoping, not just a richer feature read.** This is the decisive, reportable finding
this round's mandate asked for either way.

---

## 1. The gate table (6 cells: 5 fresh dev runs + 1 cited from round 1; frozen dev config unchanged from
round 1: `n_train=260, n_heldout=360, settle_iter=25, bptt_epochs=100, bptt_n=180`, seeds `[0,1,2]`)

| cell | `D` | majority | req. `bptt`(`+0.15`) | pooled | **bptt** | oracle_R | oracle_S | room (bptt−R) | **TOKEN** | S−R gap | SR token |
|---|---|---|---|---|---|---|---|---|---|---|---|
| BIND3 / summary_only      | 90  | 0.238 | 0.388 | 0.204 | **0.181** | 0.203 | 0.201 | −0.022 | **GATE-FAIL-INFEASIBLE** | −0.002 | S-R-NOT-REPRODUCED |
| BIND3 / event_locked      | 162 | 0.238 | 0.388 | 0.204 | **0.184** | 0.215 | 0.222 | −0.030 | **GATE-FAIL-INFEASIBLE** | +0.007 | S-R-NOT-REPRODUCED |
| BIND4 / summary_only      | 108 | 0.224 | 0.374 | 0.197 | **0.196** | 0.205 | 0.224 | −0.009 | **GATE-FAIL-INFEASIBLE** | +0.019 | S-R-NOT-REPRODUCED |
| BIND4 / event_locked      | 204 | 0.224 | 0.374 | 0.197 | **0.186** | 0.200 | 0.219 | −0.014 | **GATE-FAIL-INFEASIBLE** | +0.019 | S-R-NOT-REPRODUCED |
| BIND4-DEEP / event_locked | 252 | 0.216 | 0.366 | 0.210 | **0.166** | 0.190 | 0.181 | −0.024 | **GATE-FAIL-INFEASIBLE** | −0.008 | S-R-NOT-REPRODUCED |
| BIND4-DEEP / summary_only **[CITED, round 1]** | 156 | 0.216 | 0.366 | 0.210 | **0.163** | 0.174 | 0.193 | −0.011 | **GATE-FAIL-INFEASIBLE** | +0.019 | S-R-NOT-REPRODUCED |

(`MARGIN_FEAS = ROOM_MARGIN = 0.15`, `STRUCT_MARGIN = 0.05` — reused verbatim from round 1's frozen bars,
not retuned; adjudication by `lm_hello_v4_taskgate.adjudicate_candidate`, imported and called unmodified.
All 5 fresh cells are leave-one-seed-out robust — no token flip on any cell,
`lm_hello_v4_taskgate2_results.json` `VERDICT.leave_one_out`. `pooled_ok=True` throughout: the mean-pooled
linear probe stays near majority, so the anti-triviality precondition holds in every cell. No collapse in
any fresh cell — `pred_max` stays in `0.22–0.47`, well under `COLLAPSE_PRED_MAX=0.85`, `n_distinct_pred=5`
throughout.)

**Reading the table.** `bptt` is not just short of the `majority+0.15` bar in every cell — as in round 1, it
sits at or below majority itself. The event-locked columns move `bptt` by `+0.003` (BIND3), `−0.010` (BIND4),
`+0.003` (BIND4-DEEP) relative to their matched summary-only cells — all three deltas are smaller than the
within-cell cross-seed spread (e.g. BIND4/summary_only's own three seeds are `[0.193, 0.173, 0.220]`, a
spread of `0.047`) — **statistically indistinguishable from zero, not a directional trend.** Doubling to
nearly-tripling the input feature dimensionality bought nothing measurable for the learner that has full
gradient access to that same feature family.

---

## 2. The reproduction check (D-TG2-4/§10 of the prereg): does this new rig's `summary_only` family
reproduce round 1's committed numbers?

`summary_only`'s `locked_set = {T−1}` is byte-for-byte round 1's (and `lm_hello_v3`'s) hardcoded
terminal-only family. BIND3 and BIND4 were re-run fresh in this file (not merely cited) specifically to
validate `free_pass_ev`/`bptt_ceiling_ev`'s correctness before trusting the new `event_locked` numbers
computed by the same new code paths.

| quantity | round 1 (committed `0492c12`) | round 2 `summary_only` rerun | match? |
|---|---|---|---|
| BIND3 majority | 0.238 | 0.238 | **exact** |
| BIND3 pooled | 0.204 | 0.204 | **exact** |
| BIND3 bptt | 0.181 | 0.181 | **exact** |
| BIND3 oracle_random | 0.203 | 0.203 | **exact** |
| BIND3 oracle_structured | 0.216 | 0.201 | differs (−0.015) |
| BIND4 majority | 0.224 | 0.224 | **exact** |
| BIND4 pooled | 0.197 | 0.197 | **exact** |
| BIND4 bptt | 0.196 | 0.196 | **exact** |
| BIND4 oracle_random | 0.206 | 0.205 | near-exact |
| BIND4 oracle_structured | 0.214 | 0.224 | differs (+0.010) |

**majority/pooled/bptt/oracle_random reproduce to machine-level or near-machine-level precision** — the
task/embedding/substrate/BPTT machinery in this new file is correct. **oracle_structured is the one quantity
that differs, and the difference has a named, disclosed cause, not a bug:** `oracle_probe_ev`'s
standardization floor is `max(Ftr.std(0), 1e-3)` (D-TG2-1), fixing the numerical fragility round 1's own
results doc named (§4 there) — round 1's raw `oracle_structured_diag.feat_std` for **BIND4/seed2** was
`4.97×10^5` (confirmed by re-reading `lm_hello_v4_taskgate_results.json` this session), i.e. exactly the
`sd≈1e-9`-division blowup round 1 flagged as "worth a `max(sd,floor)` guard if this instrument is reused
again." This round reuses it, so the guard fires, and the fitted logistic-regression readout shifts modestly
on the affected medium/candidate combinations. **This does not change any qualitative conclusion**: both the
round-1 and round-2 `oracle_structured` numbers sit near majority/chance in every case, and the `S−R` bonus
token is `S-R-NOT-REPRODUCED` under both computations for both candidates (round 1: `+0.013`/`+0.008`;
round 2 fresh rerun: `−0.002`/`+0.019` — same conclusion, different point estimate, both far under the
`0.05` margin).

**A citation bug was caught and fixed before this document was written.** The cited BIND4-DEEP/summary_only
cell (D-TG2-4) was first transcribed into `lm_hello_v4_taskgate2.py` with only 1 of round 1's 3 seeds and
placeholder diagnostic values (an editing error, not a measurement error). This was caught by recomputing
the per-seed mean against round 1's own results-doc table and finding a mismatch (`bptt=0.150` vs the
expected `0.163`), **before** any gate token was read off the citation. The dict was corrected with all 3
seeds' verbatim values (`lm_hello_v4_taskgate.py`'s and `lm_hello_v4_taskgate_results.json`'s per-seed
records, re-read and re-transcribed), and the cited cell's adjudicator output was regenerated. The corrected
cited numbers now match round 1's committed table exactly (`majority=0.2157≈0.216, pooled=0.2102≈0.210,
bptt=0.1633≈0.163, oracle_random=0.1741≈0.174, oracle_structured=0.1926≈0.193, room=−0.0107≈−0.011`). Named
here per CLEAN_RIG discipline ("never cite what you haven't verified") — the error never propagated into an
adjudicated token or into this document's conclusions, but is disclosed as a real mistake made and corrected
in-band.

---

## 3. The S−R bonus diagnostic: does event-locking recover the wave-1 signature? **NO, in either direction
tested.**

The wave-1 `BINDING-SURVIVES-RESERVOIR` signature (`S=+0.1329, R=+0.0125, S−R=+0.1204`, 3/3 seeds, CSP joint-
relaxation lift at `K_int=0.90`) did not reproduce under round 1's summary-only flux-classification harness
(`S−R` gaps `+0.008` to `+0.019`). **Under event-locked reads, the gaps are `+0.007` (BIND3), `+0.019`
(BIND4), `−0.008` (BIND4-DEEP)** — still tiny, still mixed-sign, still an order of magnitude under the wave-1
value and well under `STRUCT_MARGIN=0.05`. **Event-locking does not recover the signature.** Both frozen
media (random reservoir and structured torus at the identical `K_CRIT=0.90` op-point) continue to sit near
majority/chance together, for both feature families, on all three candidates. This is the answer to the
prereg's explicit two-way question (§1): the structured-medium advantage measured in the CSP vehicle is not
merely masked by a summary-only feature read that could be un-masked by richer per-fact-window reads — it
is **absent from this classification harness regardless of which windows get the rich feature block.**

---

## 4. What moved and what didn't (the "did the dial do anything" question, answered directly)

| candidate | Δ`bptt` (event−summary) | Δ`oracle_R` | Δ`oracle_S` | Δ`room` | Δ(S−R gap) |
|---|---|---|---|---|---|
| BIND3 | +0.003 | +0.012 | +0.021 | −0.008 | +0.009 |
| BIND4 | −0.010 | −0.005 | −0.005 | −0.005 | 0.000 |
| BIND4-DEEP | +0.003 | +0.016 | −0.012 | −0.013 | −0.027 |

**BPTT (the feasibility control) is flat to noise across the dial in all three candidates** (`|Δ|≤0.010`,
smaller than the observed within-cell cross-seed spread of `0.02–0.05`). Where anything moves at all, it is
usually `oracle_random` that moves (BIND3: `+0.012`; BIND4-DEEP: `+0.016`) — **the frozen random reservoir
picks up at least as much of the added per-site information as the trained BPTT learner does**, so `room`
gets slightly *worse* (more negative), not better, in 2 of 3 candidates when event-locking is applied. This
is the sharpest single fact in this round's data: **event-locking is not a dial that differentially helps
learning over a frozen random medium** — it is (weak) information added to the feature vector that a frozen
random substrate's readout exploits just as readily as a trained one, because BPTT never gets anywhere near
its own feasibility bar regardless, so there is no learning signal for the richer features to feed.

---

## 5. Verdict

**Per-cell token: `GATE-FAIL-INFEASIBLE` on all 6 cells** (5 fresh, 1 cited), robust to leave-one-seed-out on
every fresh cell. **No cell reaches `GATE-PASS`.** Mapping the task assignment's three-way vocabulary
(`GATE-PASS` / `GATE-FAIL-INFEASIBLE` / `GATE-FAIL-SATURATED`) onto the actually-emitted tokens: this round
never produced a `GATE-FAIL-RESERVOIR-SUFFICIENT` (= the task assignment's "GATE-FAIL-SATURATED") cell either
— every cell fails at the **feasibility** leg first, exactly as in round 1, so the adjudicator never even
reaches the question of whether a frozen reservoir would have saturated a feasible cell. **THE BRACKET
PERSISTS**, in the strong sense: not one of the three settings tried across this whole `LM-HELLO`/`BindTask`
line — v3-round-1's every-window-per-site family (saturated an *easier*, arity-2, tail-anchored task);
round-1's summary-only family (starved this arity≥3, scattered-fact task); this round's event-locked
middle-dial family (also starved it, identically) — lands in the feasible-and-insufficient middle for the
`BindTask` family on this substrate/BPTT/oracle instrument.

**§8's pre-registered "bracket persists" outcome is the one that occurred, and it licenses the honest
negative the prereg committed to in advance:** the feature-selection dial (which windows get rich per-site
phase vs summary-only) is **not** the controlling variable for whether this task family is learnable on this
vehicle. The controlling bottleneck is elsewhere.

### 5.1 A sharper, disclosed (not further-measured) hypothesis for *why* the dial didn't matter

Not tested in this budget — offered as a falsifiable diagnosis for the next iteration, in the same spirit as
round 1's own §2.3 (which correctly named the feature-family axis this round then tested and found
insufficient). **The decoder in every arm here (BPTT's `Wm`/`bm`, and the oracle's logistic-regression `W`)
is *linear* in the concatenated flux feature vector.** `BindTask`'s label is `y = (Σ_k w_k v_k) mod C` —
by construction (prereg round 1 §2) no proper subset of facts is informative, and mod-`C` addition of
`K_ARY≥3` values is **not** a linear function of any fixed per-fact encoding unless that encoding is itself
group-compatible (e.g. `exp(i·2πv/C)` phases combining by literal complex multiplication under the group
operation) *and* the combination step is realized by the architecture, not assumed by the readout. Round 1's
own ring-embedding diagnostic (`LM_HELLO_V4_TASKGATE_RESULTS_2026-07-18.md` §2.2) gave the item embeddings a
group-compatible ring code and found **no material change** (0.200 vs 0.18–0.21) — suggestive that the
bottleneck is not simply "the wrong encoding of individual values" but the **combination step**: even with
each fact's specific value made maximally legible at its own window (this round's manipulation) *and* with a
group-compatible code for what that value IS (round 1's manipulation), nothing in this pipeline performs the
K-ary modular combination — the Kuramoto settle windows are read out and then summed **linearly** by the
decoder, and a linear map cannot realize a `K_ARY`-way modular sum-then-reduce of underlying phase readings
in general. **This is a candidate explanation for why event-locking (this round) and ring-encoding (round 1)
both independently failed to rescue feasibility: both fix a different, non-bottleneck axis (which window is
read; how a single value is encoded), while the actual missing ingredient — a mechanism that performs the
joint combination, not just exposes the individual operands — was untouched by either.** Not measured here
(no ablation isolating decoder linearity was run); named as the most specific falsifiable hypothesis this
round's data supports, sharper than round 1's generic "the readout is the failure locus."

---

## 6. What a fundamentally different read would need to supply (per prereg §8.2, committed in advance)

Two directions the corpus already points at, neither built or gated in this budget:

1. **Learned features over the full per-site-per-window family**, trained end-to-end so the model — not a
   human-authored `locked_set` — decides which windows and which nonlinear combinations of phases carry the
   fact information. The risk this does **not** automatically fix (named in the prereg before this run):
   the same risk that made v3-round-1 saturate on an *easier* task — a sufficiently expressive learned reader
   over full per-site traces might make even the **frozen random medium** oracle-decodable again, reproducing
   the saturation failure mode one level up, rather than opening the middle. §5.1 sharpens this further: a
   learned *linear* readout would inherit the same combination-step limitation; the more targeted fix is a
   learned **nonlinear** combination (e.g. a shallow MLP head, or — more in keeping with this program's
   EP-legality constraints — a second symmetric substrate that performs the combination in its own settle
   dynamics before a linear read, which is exactly recommendation 2).
2. **The N2-reads-N1 architecture** (`docs/REFEREE_LM_HELLO_V3_2026-07-18.md` Part 2, the certified
   EP-legality argument: `FiniteTempEP.lean` + `Cancellation.lean` + the `CONTENT_K_ENERGY_THEORY` router
   result together force any *learned* parameter to live inside a symmetric-in-energy substrate, with
   composition realized as an out-of-energy drive). A second oscillator network reading N1's per-fact-window
   flux and performing the K-ary combination in its own settle (rather than a human/linear decoder) would
   relocate exactly the missing ingredient §5.1 names — the combination step — into a physically-legal
   learnable object, rather than a fixed human choice (`locked_set`) feeding a linear map. This changes what
   "feasible" even tests (a learned reader/combiner, not a fixed rule) and needs its own fresh dual-gate
   pre-check before any learner is built on it — exactly the discipline this whole TASKGATE line exists to
   enforce, not a shortcut around it.

**The "binding names the task" recommendation from round 1 is re-scoped, not retracted:** the wave-1
`BINDING-SURVIVES-RESERVOIR` regime is real and measured (the CSP joint-relaxation vehicle, `binding_by_relaxation.py`,
S−R=+0.1204, 3/3 seeds) — but this round's clean negative shows that regime's advantage does not transfer, by
construction of a supervised-classification analogue alone, into an LM-HELLO-style flux-classification harness
merely by choosing a genuinely-joint label and reading the right windows. The CSP vehicle's joint-relaxation
mechanism (settling a coupled system to find a mutually-consistent fixed point across simultaneously-visible
constraints) may be doing real work that a strictly-sequential, one-token-at-a-time presentation with a
linear decoder cannot reproduce, independent of which windows are read richly.

---

## 7. Disclosed deviations from the prereg (none is a bar change or a seed reroll)

- **Dev-1** (§2 above): the citation-transcription bug (1 seed instead of 3, placeholder diag values) in
  `BIND4_DEEP_SUMMARY_ONLY_CITED`, caught and corrected before this document was written, per D-TG2-4's own
  stated purpose (a reproduction/consistency check) — the check did its job by catching an error in the
  citation itself, not just in the new feature-family code.
- **Dev-2**: D-TG2-1 (the `sd`-floor fix) produced the expected, disclosed, modest shift in
  `oracle_structured` numbers relative to round 1 for BIND3/BIND4 (§2); no shift in `majority`/`pooled`/`bptt`/
  `oracle_random` beyond float-level noise. No qualitative conclusion changed.
- No frozen bar (`MARGIN_FEAS`, `ROOM_MARGIN`, `STRUCT_MARGIN`, `COLLAPSE_PRED_MAX`) was changed from round 1.
  No seed was rerolled. `--smoke` (run before `--dev`) showed the expected "not fatal at smoke scale" harness
  precondition result (matching round 1's own smoke behavior at the same tiny config), not a plumbing bug.
- §5.1's decoder-linearity hypothesis is offered as a diagnosis, explicitly **not** measured in this budget
  (no linear-vs-nonlinear-decoder ablation was run) — named per CLEAN_RIG discipline as a next step, not
  claimed as a finding.

---

## 8. Files

- Prereg: `docs/LM_HELLO_V4_TASKGATE2_PREREG_2026-07-19.md` (§12 to be appended with this summary).
- Rig: `experiments/lm_hello/lm_hello_v4_taskgate2.py` (NEW; imports `lm_hello_v3`, `lm_hello_v4_taskgate`,
  `binding_by_relaxation`, all read-only).
- Results: `experiments/lm_hello/lm_hello_v4_taskgate2_results.json`.
- Smoke: `experiments/lm_hello/lm_hello_v4_taskgate2_smoke.json`.
- Dev log: `experiments/lm_hello/lm_hello_v4_taskgate2_dev.log`.
- Cited (not re-run): `experiments/lm_hello/lm_hello_v4_taskgate_results.json` (round 1, BIND4-DEEP cell).

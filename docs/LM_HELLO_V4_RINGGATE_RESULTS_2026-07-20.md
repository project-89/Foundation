# LM-HELLO v4 RING-PHASE GATE — RESULTS: the encoding wins, the certified-learning leg is the new wall

**Date:** 2026-07-20. **Status:** development-tier scout thread per
`docs/LM_HELLO_V4_RINGGATE_PREREG_2026-07-20.md` (committed `1133db3` BEFORE any statistic). **No frozen
token; fresh FATAL-capable referee + production packet required before any freeze** (the standing
LM-HELLO-V4 requirement). Rig: `experiments/lm_hello/lm_hello_v4_ringgate.py` (NEW file; all prior
lm_hello files imported read-only, unmodified). Results: `lm_hello_v4_ringgate_results.json` (Phase 1 +
diagnostics), `lm_hello_v4_ringgate_phase2_results.json` (Phase-2 n=60), `..._phase2_results_deep400.json`
(D-RING-2 n=400); logs `ringgate_phase1.log`, `ringgate_phase2_deep.log` (untracked).

## Bottom line up front

**The paradigm-native encoding hypothesis is HALF-CONFIRMED, and the failure has MOVED one leg deeper.**
Ring-coding the operands as group-aligned phases `ψ_k = 2π w_k v_k / C` on the N2 banks makes the k-ary
modular COMBINATION **BPTT-feasible** — held-out **0.907** (3 seeds, majority 0.238, room **+0.557** over
the frozen probes), **RING-GATE-PASS**, leave-one-seed-out robust — where v4's random-projection wire
capped the IDENTICAL BPTT arm at 0.24. **The encoding was hiding the group structure; the ring code
exposes it, and the trainable settle can now learn the combination.** This overturns v4's
"combination-is-unlearnable" wall AND this prereg's own Claim-3 prediction (a learned multi-site content-K
settle CAN do what a single hand-wired summing site cannot).

**But the certified-EP existence proof does NOT go through.** Phase 2's pre-registered R6 K-gradcheck
FAILED at the frozen config (`n2_settle=60`: cos 0.457/0.434 < 0.5) → `V4-GRADCHECK-FAIL` (arms did not
run, exactly as pre-committed). A committed localization showed this is pure **settle under-convergence**
(the strong `h2=4` ring drive needs a deeper settle): the EP-gradcheck cos is a monotone function of settle
depth, reaching **1.000 at n=600** (EP EXACT at equilibrium, as FiniteTempEP proves). The single disclosed
deviation **D-RING-2** re-ran Phase 2 at `n2_settle=400` (gradcheck now **PASSES 0.961/0.985**); the
certified EP arms then scored **full 0.200 ≈ frozen 0.215 ≈ shuffle 0.215 ≈ chance** →
**`V4-RING-LEARNER-FAIL`**. With a gradcheck-faithful gradient, the certified two-settle EP contrast — at
its pre-registered budget (60 epochs, per-family trust region 0.02·‖·‖, ridge-bounded mouth) — does not
reach the BPTT-demonstrated solution (BPTT: unbounded Adam, 400 epochs). **The broken leg is no longer the
encoding or the feasibility; it is the certified LEARNING reaching the feasible solution.**

The mechanism diagnostics stand exactly as derived (prereg §2): a single Kuramoto summing site gives the
circular MEAN not the sum (`oracle_barycenter` 0.251 ≈ chance, Claim 2); a linear read of per-fact ring
features cannot add phases (`oracle_wire` 0.234 ≈ chance, Claim 5); only bond FRUSTRATION adds
(`oracle_ladder`/`oracle_twistsettle` 1.000, Claim 4). The operands are delivered losslessly
(`decode` 1.00 through the real N1; drive fidelity 1.00).

---

## 1. Phase-1 THREE-WAY ring gate (BIND3; 3 seeds; bars `MARGIN=ROOM=0.15`; frozen `v4g.gate_token`)

| config | form | N2 | β | h2 | **bptt** | bptt train | orN2 | orWIRE | frozen_max | room | fidelity | **TOKEN** |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| R1 | pairlocal | 32 | 4 | 4.0 | **0.907** | 1.000 | 0.350 | 0.234 | 0.350 | **+0.557** | 1.00 | **RING-GATE-PASS** |
| R2 | pairlocal | 48 | 4 | 4.0 | — (not run) | | | | | | | earlier config passed |
| R3 | laplacian | 48 | 8 | 4.0 | — (not run) | | | | | | | earlier config passed |

- 3-seed means: majority 0.238, pooled 0.204 (pooled_ok), need bptt ≥ 0.388; bptt per-seed
  [0.906, 0.892, 0.925]; orN2 per-seed [0.336, 0.372, 0.342]. **Leave-one-seed-out: PASS on every drop.**
- **The encoding is load-bearing:** v4's random-projection per-bank wire → BPTT 0.24 (N2GATE-FAIL-INFEASIBLE);
  the ring wire (same BPTT arm, same task, stronger drive) → 0.907. The only change that matters is that the
  bank drive is the GROUP-ALIGNED phase `2π w_k v_k/C` rather than a random projection of N1's flux.
- Winner R1 frozen; R2/R3 correctly not run (pre-registered stop-at-first-PASS). Drive fidelity 1.00: the
  ring code is delivered onto the banks intact (h2=4 drive-dominated).

### 1.1 Mechanism localization (frozen probes, 3-seed mean; prereg §4 — the derivation adjudicated)

| probe | acc | what it shows |
|---|---|---|
| `oracle_wire` (linear read of `[cosψ_k,sinψ_k]`) | **0.234** | Claim 5: a linear readout has no product terms → **cannot add phases** (≈ chance) |
| `oracle_wire_n1decode` (same, through a fixed N1 decoder) | **0.234** | same wall through the REAL instrument; `decode` acc 1.00/1.00/1.00 (delivery won) |
| `oracle_barycenter` (1 Kuramoto summing site) | **0.251** | Claim 2: Kuramoto mean-field → circular MEAN, **not** the group sum (≈ chance) |
| `oracle_ladder` (sequential accumulator) | **1.000** | Claim 4: bond frustration / accumulator **adds** — a FIXED wire, nothing learned |
| `oracle_twistsettle` (symmetric twisted-bond relaxation) | **1.000** | Claim 4: a genuine energy-relaxation realization of the sum (also a fixed frustration wire) |

**Reading:** the group-sum is realizable on the substrate ONLY as bond frustration (a fixed twist wire) or
as a *learned* multi-site content-K settle (BPTT 0.907). It is NOT realizable by a linear read (0.234) nor
by a naive/random pairwise relaxation (barycenter 0.251). So the "circle-group operation = phasor
multiplication ≠ Kuramoto's phasor addition" derivation (prereg §2) is confirmed for the *hand-wired* and
*linear* cases; the *learned* case escapes it via the deep (60–400 iter) transient — the honest escape the
prereg flagged for Claim 3.

## 2. Phase-2 at the frozen config (`n2_settle=60`) — `V4-GRADCHECK-FAIL` (pre-registered)

R6 K-gradcheck at R1 config: **cos_S 0.457, cos_a 0.434 < 0.5** → both families fail → arms do not run
(prereg §8, pre-committed STOP). This token stands as the Phase-2-at-n60 outcome; **no bar was changed.**

### 2.1 Committed localization (disclosed, non-gating; scratch, numbers verbatim — the v4 §3 precedent)

The gradcheck failure is **settle under-convergence**, not an EP-law failure. At R1 the strong `h2=4` drive
leaves the `n_iter=60` settle far from equilibrium (`max|Δθ vs n=600| = 2.68 rad`), violating
FiniteTempEP's Gibbs premise. The EP-gradcheck cos is a monotone function of settle depth:

| n2_settle | 60 | 150 | 300 | 600 |
|---|---|---|---|---|
| cos_S / cos_a (h2=4) | 0.457 / 0.434 | 0.477 / 0.256 | **0.834 / 0.845** (PASS) | **1.000 / 1.000** (EP EXACT) |

At weaker drive `h2=1.5`, n=60 already gives 0.553/0.477 (converges faster). **The certified EP contrast IS
the true loss gradient once the settle converges; the frozen n=60 simply did not reach it.**

## 3. Phase-2 D-RING-2 (`n2_settle=400`, gradcheck-faithful) — `V4-RING-LEARNER-FAIL`

The single disclosed deviation (prereg §12; committed `156bae3` BEFORE the re-run stats): re-run Phase 2 on
the SAME R1 config with `n2_settle 60→400`, gradcheck re-gated FIRST, §7 bars unchanged, development-tier.

- **R6 gradcheck @ n=400: cos_S 0.961, cos_a 0.985 — PASS.** The EP gradient is faithful.

| arm (TRACK-FINAL, 3 seeds) | acc | per-seed | collapsed |
|---|---|---|---|
| **full** (certified EP on {S,a}) | **0.200** | [0.211, 0.197, 0.192] | False |
| **frozen** (reservoir, mouth only) | 0.215 | [0.211, 0.214, 0.219] | False |
| **shuffle** (nudge permuted) | 0.215 | [0.211, 0.228, 0.206] | False |
| floor = max(majority, pooled) | 0.238 | | |
| bptt (cited, n=60) | 0.907 | | |

**`V4-RING-LEARNER-FAIL`**: full (0.200) < floor+0.15 (0.388); full ≤ frozen (0.200 < 0.215). All three arms
tie the frozen reservoir at ≈ chance (coupling drift small, ~0.06–0.08 ‖ΔS‖/‖S0‖ at the trust-region
budget) — the EP coupling learning is effectively inert at its pre-registered budget while the readout
ceiling on frozen features is itself only ~0.21–0.35. BPTT reaches 0.907 by moving the couplings far
(unbounded Adam, 400 epochs) AND co-adapting an unconstrained cross-entropy readout.

### 3.1 Budget localization (disclosed, non-gating; scratch, seed 0, n=400 — is the fail budget or fundamental?)

Is the LEARNER-FAIL a trust-region BUDGET artifact, or a deeper EP-vs-BPTT gap? Baseline: the frozen init
couplings read by a STRONG oracle (600-iter logistic, not the ridge mouth) = **0.350** (= Phase-1 orN2).
Loosening the pre-registered EP budget (trust region 0.02 → **0.10**, epochs 60 → **120**, 5×/2×):

| EP full-arm budget | drift_S | ridge-mouth acc | **EP-final couplings, STRONG oracle** |
|---|---|---|---|
| frozen init (baseline) | 0.000 | — | 0.350 |
| KCAP 0.10 · 120 ep · lr_k 0.15 | 0.114 | 0.258 | **0.389** |

**Reading:** even at 5× the trust region and 2× the epochs, the certified EP arm moves the couplings only
marginally usefully — a strong oracle reads its final couplings at **0.389**, barely above the frozen
baseline (0.350) and nowhere near BPTT's 0.907. Two separable bottlenecks: (i) the certified two-settle EP
flow lifts the *coupling-encoded* competence only ~+0.04 even at 5× budget (not a simple trust-region cap);
(ii) the ridge-bounded mouth (0.258) reads even those couplings far worse than a strong oracle (0.389) — the
readout is an additional, separable limiter (consistent with the v3/pre-check-A "delta-rule mouth
saturates" finding). So the LEARNER-FAIL localizes to a substantive gap between the certified EP flow
(+ ridge mouth) and exact-gradient BPTT on this task's landscape — not merely the frozen budget. (A more
extreme KCAP 0.30 · 200-epoch run was launched to probe the plateau; directionally consistent, reported as
a pilot only — the +0.04 lift at 5× budget already localizes the leg.)

## 4. Verdict and what it establishes

**Per the prereg, this is a first-class honest result with the broken leg NAMED and MOVED:**
- **WON — the encoding leg.** The paradigm-native ring code makes the mod-C combination BPTT-feasible
  (0.907) and reservoir-insufficient (frozen 0.35, wire 0.23), overturning the v4 negative and this
  prereg's Claim-3. The group-aligned phase encoding is the load-bearing ingredient.
- **WON — the delivery leg** (inherited + re-confirmed): operands 1.00 decodable through the real N1;
  drive fidelity 1.00.
- **WON — the equilibrium learning-law identity** (localized): the certified EP contrast is the exact loss
  gradient at a converged settle (gradcheck cos → 1.000 at n=600; 0.961/0.985 at n=400).
- **BROKEN — the certified LEARNING reaching the feasible solution.** At the pre-registered EP budget, the
  certified two-settle EP arm does not learn the ring-coded combination (full 0.200 ≈ frozen ≈ chance),
  even with a gradcheck-faithful gradient — a gap between exact-gradient descent (BPTT 0.907) and the
  trust-region-bounded + ridge-mouth certified law.

**What this does and does not kill:**
- It does NOT kill the ring-phase hypothesis — it CONFIRMS its feasibility half (the encoding makes the
  combination learnable) and relocates the wall to the certified learner's ability to reach the solution.
- It does NOT touch FiniteTempEP's equilibrium identity (localized as exact at convergence).
- It sharpens the standing LM-HELLO gap: the existence proof needs feasible AND reservoir-insufficient AND
  a certified learner that reaches the feasible solution at a legal budget — the first two now hold on this
  vehicle for the first time in the arc; the third is the new frontier.
- Honest scope caveats (named): the ring wire uses ground-truth `v_k` (perfect-fixed-decoder idealization,
  licensed by v4's 0.96–1.00 delivery — a real fitted decoder is strictly weaker, so a negative
  learner-leg is upper-bounded, a positive feasibility is caveated); D-RING-2 is an
  instrument-change-after-a-gate-fired, hence development-tier/exploratory (cannot self-freeze); the EP
  budget (60 epochs, trust region 0.02, ridge mouth) is the v4-inherited default, not re-tuned.

**Recommended next moves (orchestrator; none frozen here):**
1. A fresh FATAL-capable referee for this scout thread + a production packet (the standing requirement).
2. Re-pre-register Phase 2 with an EP budget matched to the BPTT budget (more epochs / looser trust region /
   a non-saturating or stronger mouth), gradcheck-gated at n≥400, to test whether the certified law reaches
   the feasible solution when given comparable budget — the decisive existence test the feasibility PASS now
   licenses. §3.1 is the disclosed pilot.
3. Close the delivery idealization: run the whole gate through a fixed N1-decoder ring wire (the
   `oracle_wire_n1decode` machinery already exists) so the feasibility PASS carries no ground-truth caveat.

## 5. R1–R7 / discipline accounting

R1 balance: exact (BindTask, inherited). R2 majority anchor: recomputed per seed (0.225–0.253). R3 collapse
guard: no arm collapsed (`pred_max` ≤ 0.39 on the deep arms; Phase-1 diagnostics normal). R4 feasibility
gate: majority+0.15, CLEARED by bptt (0.907) — the first PASS in the arc. R5 floor: max(majority, pooled) =
0.238, pooled_ok. R6 gradchecks: mouth closed form PROVEN-exact (cos 1.000000); parity 1e-16; K-EP contrast
gradcheck run AT config both depths (n=60 FAIL 0.457/0.434 → the pre-registered STOP; n=400 PASS
0.961/0.985). R7: machine tokens emitted by the adjudicators (`ring_gate_token`, `v4.adjudicate_phase2` with
the ring rename).

## 6. Disclosed deviations

- **D-RING-1** (pre-registered §6 hardening): NOT triggered (the gate did not fire SATURATED).
- **D-RING-2** (pre-registered §12): the `n2_settle 60→400` settle-depth re-gate, committed BEFORE the
  re-run statistics, justified by the committed convergence localization; §7 bars unchanged; development-tier.
- **Idealization** (pre-registered §4): the ring wire uses ground-truth `v_k` (perfect-fixed-decoder),
  disclosed; the `oracle_wire_n1decode` probe keeps N1 in the loop and reproduces the leg-c wall (0.234).
- **§2.1 / §3.1 localizations** are post-hoc, non-gating, from scratch scripts (numbers transcribed
  verbatim; the v4 §3 precedent) — they change no token.

## 7. Files

- Prereg: `docs/LM_HELLO_V4_RINGGATE_PREREG_2026-07-20.md` (§12 = D-RING-2).
- Rig: `experiments/lm_hello/lm_hello_v4_ringgate.py`.
- Results: `lm_hello_v4_ringgate_results.json` (Phase-1 + diagnostics),
  `lm_hello_v4_ringgate_phase2_results.json` (n=60 gradcheck-fail),
  `lm_hello_v4_ringgate_phase2_results_deep400.json` (D-RING-2 arms). Smoke: `lm_hello_v4_ringgate_smoke.json`.
- N1 caches / logs: `experiments/lm_hello/v4_ckpt/`, `ringgate_*.log` (untracked, regenerable).
- Read-only reused: `lm_hello_v3.py`, `lm_hello_v4_taskgate.py`, `lm_hello_v4.py`.

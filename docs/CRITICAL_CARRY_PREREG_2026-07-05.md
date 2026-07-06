# CRITICAL-CARRY VEHICLE — PRE-REGISTRATION (2026-07-05)

**THE DECISIVE TEMPORAL EXPERIMENT.** Does holding the vehicle's internal substrate **AT THE EDGE**
— in the `EDGE_MEMORY_V2`-CONFIRMED QLRO marginal memory phase — **close the EP-vs-BPTT carry gap**
that the deep-basin vehicle exposed? I.e. does the **critical medium supply the temporal kernel
"for free"**, so EP's local equilibrium estimator stops paying the cross-window credit-assignment
penalty that BPTT's backprop-through-time captured on the deep basin?

Rig: `experiments/ep_vehicle/critical_carry_vehicle.py`. Comparator (frozen): the deep-basin
verdict `EP_VEHICLE_VERDICT_2026-07-04.md` / `ep_vehicle_results_verdict.json`.

**STATUS OF THIS DOCUMENT:** frozen §0–§9 BEFORE the verdict launch. The verdict run is **GATED**:
`critical_carry_vehicle.py:prereg_committed()` refuses to run `--mode verdict` unless THIS file is
git-tracked and clean. §10 records the pre-freeze SMOKE (harness-proof only, NOT interpreted).

Honest-label vocabulary (mandatory, per house discipline): **STANDARD / DERIVED / EMPIRICAL /
DESIGN-CHOICE / CONJECTURAL / HYPOTHESIS**. Never round up. A NULL is a result. Both-way frozen
falsifiers. Verdict rig gated on the orchestrator's commit.

---

## §0 THE FROZEN COMPARATOR — the deep-basin verdict (branch 4), read verbatim

`ep_vehicle_results_verdict.json` (3 seeds {42,43,44}, 25 epochs, 2048/2048, β=0.003, 9740.8 s):

| metric | EP | BPTT (oracle) | zo |
|---|---|---|---|
| final held-out next-token acc (with carry) | **0.637** | **0.720** | 0.205 |
| carry reset each window | 0.663 | 0.691 | — |

- **gap (BPTT − EP), with carry = 0.083** · **ratio (EP/BPTT) = 0.885** · gap, carry-ablated = **0.028**.
- Carry-ablation direction (deep basin): **EP Δ = +0.026** (the carry HURT EP) · **BPTT Δ = −0.029**
  (the carry HELPED BPTT). Two-thirds of EP's deficit lived in the recurrent carry — precisely the
  cross-window temporal credit assignment BPTT does and EP's local equilibrium estimator does not.
- The equilibrium theorem was CONFIRMED there: `cos(ĝ_EP_settled, ĝ_implicit) = 1.0000000` (10 digits).
  EP computes the exact equilibrium gradient; the deficit is temporal, not gradient-correctness.

These eight numbers are **FROZEN CONSTANTS** in the rig (`critical_carry_vehicle.py:98` `DEEP`)
and are never re-tuned.

---

## §1 HYPOTHESIS — both-way, frozen (falsifiers in §8)

The deep basin forgets exponentially (strong contraction; the carried state is quickly slaved to the
input), so temporal credit must be *learned* — where BPTT beats EP. At the **QLRO edge** the medium
has a **long algebraic memory** (a slow collective mode; `EDGE_MEMORY_V2_VERDICT`: CONFIRMED power-law
memory in a marginal phase). If the medium *carries* the temporal information, EP no longer needs to
learn it. Frozen, mutually exclusive predictions:

- **(A) GAP-CLOSES** — the reservoir-computing thesis. `ratio_crit` rises toward 1 (vs deep 0.885);
  the QLRO carry supplies the temporal kernel for free; **medium-beats-mechanisms, QUANTIFIED**.
- **(B) GAP-WIDENS** — the RC-ceiling thesis. BPTT exploits the long critical memory *better* than
  EP (it can assign credit *through* the long kernel); the temporal side genuinely needs trained
  recurrence; `ratio_crit` falls below 0.885.
- **(C) BOTH-DEGRADE** — the operating-point-tension thesis. Criticality helps memory but *hurts task
  learning* (soft modes ⇒ ill-conditioned learning / critical slowing eats the budget); both arms
  fall well below the deep-basin absolute accuracies (or the informativeness gate fails).

---

## §2 WHAT IS REUSED (import, NO fork) vs WHAT IS SWAPPED (the ONE change)

**REUSED VERBATIM.** `critical_carry_vehicle.py` **imports** `ep_vehicle.py` as `ev` and **rebinds
its module globals** (`patch_ev()`, `critical_carry_vehicle.py:180`) so the *same* code runs on a *different*
substrate — not one physics function is copied:

- grammar + phase codes: `ev.grammar_checks`, `ev.sample_stream`, `ev.PHI_IN/PSI_OUT` (unchanged: N_IN=N_OUT=8);
- T=0 vehicle physics: `ev.grad_theta`, `ev.settle_n`, `ev.hessian_free`, `ev.hess_vec` (ep_vehicle.py:163-217);
- the three arms: `ev.ep_window` / `ev.bptt_window` / `ev.run_block_free` (ep_vehicle.py:273-326);
- N* self-certification + equivalence battery: `ev.certify`, `ev.equivalence_checks` (ep_vehicle.py:351-668);
- the leak certificate: `ev.leak_check_1` / `ev.leak_check_2` (ep_vehicle.py:575-606);
- the training loop + carry-ablation: `ev.train_arm`, `ev.evaluate` (ep_vehicle.py:447-557).

Also imported: `edge_memory_v2.py` as `em` — the finite-T QLRO instrument (`run_lattice`,
`phase_two_time_acf_unbiased`, `lambda_mem`, the `TAU_MARG_TIME=5.0` criterion) — used ONLY as the
external substrate certificate (§3.3). [DESIGN-CHOICE: reuse, not re-derivation.]

**SWAPPED — the ONLY change: the internal substrate.**

| | deep basin (comparator) | critical (here) |
|---|---|---|
| internal N_INT=16/100 coupling | TRAINABLE dense mixed-sign Gaussian W (frustrated) | **FIXED 2D-XY ferro torus, K_int held at the edge** |
| what is trained | all pairs with a free endpoint (P=468) | **read-in + read-out only** (P=1692; the internal bulk is a fixed RESERVOIR) |
| the carry | free phase state (quickly slaved) | **the persisting phase field** (slow collective mode) |

The swap is **CONTROLLED**: everything else (N_IN=N_OUT=8, ANCHOR=0.25, β_nudge=0.003, η=0.05,
block=32, grammar, codes, arms, N* machinery, leak certificate, verdict-rule scaffolding) is held
identical to the comparator. The critical substrate has more oscillators (N=116 vs 32) — an
unavoidable consequence of instantiating a genuine 2D-XY patch — so the **primary comparison
quantity is the dimensionless EP/BPTT RATIO** (§5.2), which both arms share at the same shape.

---

## §3 SUBSTRATE DESIGN — the reservoir held at the edge

### §3.1 Architecture [DESIGN-CHOICE]
- Clamped inputs: N_IN = 8 (token phase code `PHI_IN`, streamed causally). Unchanged.
- Internal reservoir: an **L_INT × L_INT = 10×10 = 100-oscillator 2D-XY torus** (`em.lattice_neighbors(10)`),
  nearest-neighbour ferromagnetic bonds **K_int = 0.90**, held FIXED (200 undirected bonds; never in
  the trainable `PAIRS`, so the arms never touch them — `make_weights_reservoir`, `critical_carry_vehicle.py:163`).
- Free outputs: N_OUT = 8 (readout phase code `PSI_OUT`). Onsite anchor a = 0.25 on all free
  oscillators (guarantees the T=0 clamped Hessian is PD — `ev.hessian_free`, ep_vehicle.py:201).
- Trained bonds `PAIRS` (P = 1692): input→internal (800), input→output (64), internal→output (800),
  output→output (28). Init ~ N(0, 0.30) (SAME scale as the deep-basin `make_weights`). [DESIGN-CHOICE]

### §3.2 Why K_int = 0.90 [DESIGN-CHOICE, disclosed]
For a small patch the finite-size marginal edge is a razor-thin window (bulk→frozen over Δβ ≈ 0.05).
Empirical location on the vehicle's OWN 10×10 patch, v2 instrument, seeds {42,43,44}, fuller
equilibration (n_anneal=8000, n_record=12000): **K_int = 0.90 gives tau_e = [77.9, 11.8, 78.2]** — all
≥ 5 (marginal), none frozen/censored, r ≈ 0.6 (quasi-ordered). Lower (0.80–0.86) drops seeds below 5
(bulk); higher (≥ 0.95) freezes the collective mode (censored). 0.90 is the robust marginal edge.

### §3.3 The substrate certificate (HARD GATE, `tau_e_certificate()`, `critical_carry_vehicle.py:200`)
Before any arm runs (smoke AND verdict), the finite-T v2 instrument is run on the vehicle's own
reservoir at K_int; **every seed must have tau_e ≥ 5.0** (`em.lambda_mem(...)["marginal"]`), else
the run **aborts** ("SUBSTRATE NOT AT THE EDGE"). This certifies, in the object it actually is, that
the reservoir sits in the marginal window.

### §3.4 The finite-T ↔ T=0 reconciliation [HONEST-SCOPE — the load-bearing caveat]
QLRO/BKT physics is intrinsically **finite temperature**; the vehicle's LEARNING dynamics are **T=0
deterministic** (this is what makes N*, the settling certificate, BPTT-through-settling, and the
equilibrium theorem well-defined — and the frozen comparator is *also* T=0, so the swap stays
controlled). We therefore state honestly:
1. **"At the edge" is an EXTERNAL substrate property** certified by the finite-T instrument on the
   *same coupling* (§3.3) — NOT a claim that the T=0 loop runs at finite T.
2. The **finite-size marginal edge (K_int ≈ 0.90) is shifted DOWN** from the L=96 bulk plateau
   (β ≥ 1.12, `EDGE_MEMORY_V2_VERDICT`) by finite size — DISCLOSED. It is the faithful *small-system*
   realization of the v2-CONFIRMED QLRO memory phase; the CONFIRMED verdict is what licenses
   "this coupling is in the QLRO memory phase".
3. Inside the T=0 loop the edge coupling manifests as a **near-marginal clamped Hessian** (soft
   collective mode) ⇒ **critical slowing** (large N*, §6) ⇒ a long-lived carried phase field. The
   experiment MEASURES whether that changes the EP/BPTT gap; it does not pre-assume the mechanism.

---

## §4 THE THREE ARMS — reused verbatim (ep_vehicle §6)
- **EP** — symmetric ±β nudge from the free endpoint; estimate = (dH/dW|_+ − dH/dW|_−)/2β on the
  trained `PAIRS`; ONLY the free state is carried (`ev.ep_window`). One-sided nudge FORBIDDEN.
- **BPTT (fair oracle)** — exact reverse-mode gradient of C(θ_N) through the N*-step settling unroll
  (`ev.bptt_window`); carried state + step size treated as constants.
- **zo** — accept-only zeroth-order on the free-phase block loss (`ev.run_block_free`).

Matched per-update norm η = 0.05, matched update count, block = 32. β_nudge = 0.003 inherited and
RE-VALIDATED on the critical substrate (§10: `cos(EP,implicit)=1.0`, no branch-hop; the A2
branch-continuation guard `BRANCH_GUARD_RAD=0.5` is active in `ev.certify`).

---

## §5 SHAPES, BUDGET, and the reduced-verdict caveat

### §5.1 Shapes [DESIGN-CHOICE, frozen]
- SMOKE: 1 seed {42}, 2 epochs, 256/256. Harness-proof only (§10).
- VERDICT (FROZEN): seeds {42,43,44}, **15 epochs, 1024/1024**, block 32
  (`critical_carry_vehicle.py:126-128`, `VERDICT_SEEDS/EPOCHS/LEN`).

### §5.2 Budget + the reduced-shape caveat [HONEST]
The critical substrate's critical slowing (N* ≈ 2.4k, rising under re-cert; §6) multiplies per-window
cost. Micro-benchmarked projection (§10): the frozen 1024/15/3 shape ≈ **6.0 h**; the full-comparator
2048/25/3 shape would be ≈ **19.9 h**. We therefore run the **reduced** shape and DISCLOSE:
- the **PRIMARY discriminator is the dimensionless EP/BPTT RATIO** (both arms, identical shape),
  which is far more shape-robust than absolute accuracy;
- absolute accuracies at 1024/15 will be **lower** than the comparator's 2048/25 (less training);
  the both-degrade gate (§8) is stated on the RATIO/gate structure, and the C-branch's absolute-acc
  threshold (0.45) is set with this reduced-shape headroom in mind;
- a fully-matched control (re-running the deep basin at 1024/15/3) is NOT done here to conserve
  budget — flagged as the single clean follow-up if the ratio verdict lands near a boundary.

---

## §6 N* / CRITICAL SLOWING — budget honestly [EMPIRICAL, measured in §10]
`ev.certify` reports N* = ⌈ln(C0/ε)/(−ln(1 − τ·μ_min))⌉ with a binding empirical truncation
certificate. On the critical substrate μ_min is small (soft collective mode) ⇒ **N* ≈ 2413 at init,
rising to ≈ 2608 under mid-training re-cert** (seed 42; vs deep-basin N* ∈ [491, 1521] init). The
re-cert (`ev.train_arm`, ep_vehicle.py:536-546) raises depth live if μ_min softens; the truncation
error stayed 0.0002 ≪ ε=0.05. Critical slowing is **reported, not hidden**; the runtime projection
(§5.2) carries a 1.6× re-cert headroom factor.

---

## §7 LEAK CERTIFICATE — reused, re-run on the reservoir (INVARIANT L)
CHECK-1 (eval path) and CHECK-2 (training path, all three arms): prediction at window t is a function
of (W as of the last block boundary ≤ t, tokens_0..t, fixed init) only — mechanical
prefix-divergence certificates (`ev.leak_check_1/2`). Both **PASS** on the reservoir substrate (§10).
A leak FAIL aborts the run.

---

## §8 THE FROZEN VERDICT RULE (`critical_verdict_rule`, `critical_carry_vehicle.py:243`; `_branch` at :228)

Means over the 3 verdict seeds. `ratio = EP/BPTT`, `gap = BPTT − EP`, `gap_ab = ` carry-reset gap.
Deep-basin frozen: `ratio=0.885`, `gap=0.083`, `gap_ab=0.028`.

**Branch decision (checked in this order, thresholds FROZEN, `critical_carry_vehicle.py:110-115`):**
1. **C_BOTH_DEGRADE** if `BPTT < 0.35` (gate V fails) **OR** (`EP < 0.45` AND `BPTT < 0.45`).
2. **A_GAP_CLOSES** if `ratio ≥ 0.95` AND `gap ≤ 0.045` (gap closed toward 1; ≈ half the deep gap).
3. **B_GAP_WIDENS** if `ratio ≤ 0.82` **OR** `gap ≥ 0.12`.
4. **AMBIGUOUS_gap_essentially_unchanged** otherwise (ratio in (0.82, 0.95), i.e. 0.885 ± 0.065).

**Carry-ablation corroboration** (frozen predicted DIRECTION per branch; REPORTED, not gating):
- **A** corroborated iff ablation NO LONGER closes the gap (`gap_ab ≥ gap − 0.02`) AND EP's carry
  penalty is gone (`ep_carry_delta ≤ +0.026`, the deep-basin value) — the medium supplies the kernel.
- **B** corroborated iff ablation closes the critical gap MORE than deep-basin (`gap_ab ≤ 0.5·gap`)
  AND BPTT loses more on reset (`bptt_carry_delta ≤ −0.029`) — BPTT exploits the long memory.
- Reported scalars: `medium_closes_gap_fraction = (0.083 − gap)/0.083`, `delta_ratio_vs_deep = ratio − 0.885`.

**Robustness:** the branch is recomputed on each leave-one-seed-out subset; any flip appends
`(seed-removal flip: …)` to the token (mirrors `ep_vehicle.verdict_rule`).

---

## §9 WHAT EACH OUTCOME MEANS (frozen interpretation)
- **A** — the QLRO edge medium supplies the temporal kernel; EP ≈ BPTT because the *substrate*, not
  the *mechanism*, carries cross-window memory. Medium-beats-mechanisms, QUANTIFIED. (Reservoir thesis.)
- **B** — the medium's long memory is *more* exploitable by exact through-time credit assignment;
  criticality does not rescue EP; the temporal side needs trained recurrence. (RC-ceiling thesis.)
- **C** — criticality's soft modes hurt task learning (ill-conditioning / critical slowing); the
  operating-point tension re-appears at the task level. A NULL for "edge helps learning" is a result.
- **AMBIGUOUS** — the swap did not move the EP/BPTT ratio outside the deep-basin band; the edge is
  temporally inert for this vehicle at this scale. Also a result.

Scope (pre-registered): this vehicle, N=116, P=1692, 12-token grammar, T=0 learning, K_int=0.90
finite-size edge, 15 epochs / 1024. NOT language, NOT the engine, NOT a claim about finite-T learning.

---

## §10 PRE-FREEZE SMOKE — harness-proof ONLY (NOT interpreted)
`critical_carry_vehicle.py --mode smoke` (175.6 s; `critical_carry_smoke.json`):
- **Substrate certificate PASSES:** tau_e = [77.9, 11.8, 78.2] over {42,43,44}; all marginal (≥5),
  none censored. The reservoir verifiably sits in the marginal window. ✓
- **Leak CHECK-1 PASS, CHECK-2 PASS** (all three arms; prefix preds + losses identical, suffix differs). ✓
- **Certify:** μ_min = 0.157, **N* = 2413** (escalations 0), truncation mean 0.0002 ≪ ε=0.05
  (critical slowing vs deep-basin N* ∈ [491,1521]). ✓
- **Equivalence:** `cos(EP,implicit) = 1.000000`, `cos(BPTT_N*,implicit) = 0.999999` — the
  equilibrium theorem HOLDS on the critical substrate (EP computes the exact equilibrium gradient). ✓
- **All three arms mechanically work** (EP 57.0 s, BPTT 60.0 s, zo 31.5 s at 256/2/1); N*_final rose
  to 2608 under re-cert. ✓
- **Projection:** frozen verdict shape 1024/15/3 ≈ **5.96 h** (full-comparator 2048/25/3 ≈ 19.9 h).

The smoke's accuracy numbers (2 epochs, 256 tokens) are **NOT interpreted** — harness proof only.

**LAUNCH (after this prereg is git-committed):**
```
python3 experiments/ep_vehicle/critical_carry_vehicle.py --mode verdict --confirm-verdict
```
Runtime projection: ~6.0 h (frozen 1024/15/3 shape; carries a 1.6× re-cert headroom). GATED: the
rig refuses to launch until THIS file is committed clean.

# EP VEHICLE PRE-REGISTRATION: EP vs BPTT-through-settling vs zeroth-order on the recurrent Kuramoto stream vehicle

**STATUS: FROZEN 2026-07-04 (§1–9). THE VERDICT RUN IS GATED on this file being git-committed by
the orchestrator BEFORE launch** (the T5 ERRATA process fix, adopted:
`T5_RESCUE_PREREG_2026-07-02.md` ERRATA item 3 — freeze-order must be provable from git history).
The smoke run (harness-proof only, never interpreted) is appended as §10 after execution; §1–9 are
never edited after this freeze. House style: `KEYSTONE_Z4_PREREG_DRAFT_2026-06-24.md` §4 /
`T5_RESCUE_PREREG_2026-07-02.md` (disclosure-first, frozen thresholds, both-way falsifiers,
AMBIGUOUS never relabeled).

**Script:** `foundation/experiments/ep_vehicle/ep_vehicle.py` (implemented AFTER this freeze; §5–8
specify it). **Smoke artifact:** `ep_vehicle_smoke.json`. **Verdict artifact:**
`ep_vehicle_results_verdict.json`.

**Label discipline:** PROVEN / DERIVED / EMPIRICAL / EXPLORATORY as annotated; never round up; a
negative result is a result.

---

## 1. Provenance: the vehicle flag this design obeys

`EP_GAP_LEDGER_2026-07-03.md` Appendix B (:164-194), adopted verbatim:

1. **NOT the WS2 rig.** Symmetric coupling over token POSITIONS rebuilds the exp96 leak (position
   t absorbs t+1). The vehicle is a **recurrent Kuramoto network**: symmetric internal K
   (EP-valid), tokens streaming in causally as DRIVE (future tokens cannot leak — they have not
   arrived), prediction read from internal state. This is L1 as Gap 1(b) intended.
2. **The fair oracle is BPTT-through-settling on the SAME vehicle** — the cached AdamW 44%/88%
   baselines live on a different architecture and do NOT transfer. The frozen arm ORDERING is
   architecture-relative and survives.
3. **Two Gap-4 findings are HARD BUILD CONSTRAINTS** (`EP_BOUNDS_2026-07-03.md` §1.5): symmetric
   ±β nudging is mandatory (one-sided with unconverged free phase measured DESTROYED, cos 0.006);
   settling depth is a certified ACCURACY knob via N*(μ,τ,β), not a speed knob.

This experiment is the ledger's adopted-sequence step (2) (:189-194): miniature-first Python
vehicle, pre-registered and git-committed before the verdict run. Step (3), the Rust engine port
with the α_inter/k_eff guard, is downstream and out of scope here.

## 2. Hypothesis (frozen)

**H-ORDER [pre-registered, inherited from `EP_BOUNDS_2026-07-03.md` §2.4]:** at matched per-update
norm and matched update count on this vehicle,

> **EP (symmetric ±β) ≈ BPTT-through-settling ≫ zeroth-order accept (Dec-18 class)**,

with the zeroth-order arm's per-update progress smaller by ~**√(πP/2) = 27.11 at this vehicle's
P = 468** trainable weights (sign-fold form; the faithful accept-only rule is a further ~2× worse:
E|cos| = Γ(P/2)/(√π·Γ((P+1)/2)) = 0.0369 at P = 468, halved by rejection). [DERIVED-STANDARD
formula; the P = 468 numbers are computed from it — the script recomputes and records them.]

**Why EP ≈ BPTT is the honest expectation and not a tautology:** EP's settled symmetric estimator
equals the implicit gradient of the settled cost up to O(β²) bias (measured 2.0×10⁻³ relative at
β = 0.1, toy) + truncation ≤ ε (certified, §5); BPTT-through-the-same-N*-step-unroll is the exact
gradient of the deployed computation. At certified depth the two estimands coincide within ~ε.
EP ≪ BPTT therefore indicts the certificate or the β budget first (`EP_BOUNDS` §2.4 triage), and
only after that the EP-on-recurrent-vehicle transfer itself.

**Falsifiers, both ways, verbatim commitment:**
- If the zeroth-order arm matches EP at matched update norm/count, the variance theorem's isotropy
  assumption failed on this proposal family — **a finding, reported as such** (the theorem is not
  contradicted; the proposal family is then gradient-aligned by construction and we must say why).
- If EP falls materially below BPTT with the N* certificate holding and β at its measured-bias
  operating point, then **EP-as-stated does not transfer to this recurrent streaming vehicle at
  this scale — a negative result, recorded in the ledger as such.**
- If BPTT itself cannot learn the task (Gate V fails), the VEHICLE is uninformative for the EP
  question; that is a design failure, not an EP verdict, and any retry needs a new prereg.

## 3. The vehicle (frozen architecture)

**Oscillators:** N = 32: `N_in = 8` input (indices 0–7), `N_int = 16` internal (8–23),
`N_out = 8` output (24–31). FREE = internal ∪ output (24 coordinates); inputs are CLAMPED.

**Energy** (Kuramoto/XY pair energy, `ep_toy.py:32-35` convention, plus a fixed onsite anchor):

    H(θ; W) = − Σ_{(i,j) ∈ PAIRS} W_ij cos(θ_i − θ_j) + a · Σ_{i ∈ FREE} (1 − cos θ_i)

- W symmetric, zero diagonal, **no input–input bonds**; PAIRS = all unordered pairs with ≥ 1 free
  endpoint ⇒ **P = C(32,2) − C(8,2) = 468 trainable weights**. Init W ~ sym-N(0, 0.3²) (toy
  construction, W_SCALE = 0.3).
- **Anchor a = 0.25, FIXED (never trained).** Role: stiffens the soft Hessian modes so the
  certified settling depth fits the compute budget (design-pilot measurement, §9.1: N* 1636 → 1296
  at seed-42 W₀). The dynamics remain gradient flow of a single scalar energy with symmetric
  trainable coupling — EP validity is untouched (the anchor is an onsite potential, not a directed
  force). [Design choice, disclosed; scoped before freeze, §9.1.]

**Settle dynamics** (the toy's own rule, `ep_toy.py:126-143`, matvec-form gradient — identical
math): θ ← θ − τ_β ∇_F(H + βC)(θ) on free coordinates, inputs clamped;
τ_β = 0.9 / (2·max_i Σ_j |W_ij| + |β| + a) (Gershgorin; (B2) of `EP_BOUNDS` §1.2 automatic).
**Deterministic, T = 0** (§8 temperature slot).

**Phase codes:** each token k ∈ {0..11} gets a fixed random input code φ(k) ∈ [−π,π)^{N_in} and a
fixed random output code ψ(k) ∈ [−π,π)^{N_out}, drawn once from rng seed 89 (shared by all arms
and seeds; recorded in the artifact). Cost = the toy's form: **C(θ, ψ) = Σ_o (1 − cos(θ_o − ψ_o))**
(`ep_toy.py:35,107-108`). Decode = nearest code: pred(θ) = argmin_k C(θ, ψ(k)).

**Per-token window (the recurrence, documented choice):** at stream position t —
1. clamp θ[IN] = φ(token_t); **free coordinates carry over from the previous window's settled
   FREE state (full carry, λ_carry = 1)** — this state persistence is what makes the vehicle
   recurrent. Nudged-phase states are NEVER carried (leak hygiene, §7).
2. settle N* steps at β = 0 → θ_F; prediction = pred(θ_F); window loss = C(θ_F, ψ(token_{t+1})).
3. (EP arm only) settle N* steps at +β and at −β from θ_F with the target code, form the
   symmetric estimator (§6.1).

Stream-start state: free coordinates ~ U(−π,π) from the run rng; eval passes use a fixed init rng
(seed 4242) so evals are comparable across epochs.

## 4. Task (frozen): 12-token cyclic SVO-like stochastic grammar

- Vocab 12; categories S = {0-3}, V = {4-7}, O = {8-11}; category cycle S→V→O→S (exp96-flavored,
  NOT the exp96 rig — no position lattice, no shared code).
- Successor rule for token k (cat c, within-index i = k mod 4): legal set =
  { 4·nc + i (prob 0.75), 4·nc + (i+1) mod 4 (prob 0.25) }, nc = (c+1) mod 3.
- **Chance ladder, exact** (script recomputes and asserts): uniform chance = 1/12 = 0.0833;
  category-oracle = 0.25; **bigram-optimal = 0.75**. Stationary distribution is exactly uniform by
  construction (verified in the design pilot, §9.1) ⇒ the unigram ceiling degenerates to uniform
  chance — a learner must use the current token to beat 0.0833.
- The grammar is first-order Markov BY DESIGN: the window-local gradient (what both EP and BPTT
  compute — §6 states both estimands) suffices for the task; cross-window credit assignment is
  out of scope for BOTH gradient arms symmetrically. Recurrent state carry is an architectural
  property under test only diagnostically (carry-ablation, §6.5). [Honest scope: this experiment
  adjudicates gradient QUALITY on the recurrent vehicle, not long-range memory.]
- **Streams:** train stream = 2048 tokens sampled with rng seed 891; held-out stream = 2048 tokens
  with rng seed 892 (fresh sample from the same grammar — the split tests distributional
  generalization, not compositional novelty; stated, not hidden). Streams are IDENTICAL across
  seeds and arms; W-init and proposal randomness vary by seed.

## 5. N* self-certification (frozen procedure — the bias bound as a build step)

Per `EP_BOUNDS_2026-07-03.md` §1.3-1.5 (|EP_N − EP_∞| ≤ C·ρ^N, ρ = 1 − τμ; the SOFTER of the ±β
nudged Hessians sets the symmetric rate — that discovery is honored below by taking the min over
all three equilibria).

**Bias budget (stated):** ε = 0.05 relative truncation error of the symmetric EP estimator — an
order of magnitude below the arm-separation effects the verdict rides on, and ~25× the measured
β = 0.1 settled-bias floor (2.0×10⁻³, toy), which it therefore dominates: total estimator error
budget ≈ 5.2% relative. Conservative prefactor C₀ = 10 (toy-measured intercepts correspond to
C ≈ 0.5; C₀ is ~20× conservative; the empirical certificate below is the binding check, not C₀).

**Procedure (at init, per seed; and once mid-training, per arm at its halfway epoch):**
1. Take M = 8 window positions evenly spaced in the train stream. For each: clamp the token, settle
   to tol 10⁻¹² from the certification init state → θ*; settle the ±β nudged equilibria from θ*;
   compute the exact clamped Hessians of H(+βC) at all three equilibria (weighted-Laplacian form,
   `ep_toy.py:146-156` + anchor + cost diagonal); record λ_min and λ_max of each.
2. **μ = min λ_min over all sampled equilibria (free, +β, −β).** E1 numeric check: if any
   λ_min ≤ 10⁻⁶, redraw the certification init once; if it persists — **UNCERTIFIABLE / E1
   VIOLATED at the operating point**: verdict run aborts, result reported (E1 is the ledger's
   Gap 3, carried by name; a violation here is a reportable finding about the vehicle).
3. τ = the deployed nudged step 0.9/(2·max_i Σ_j |W_ij| + β + a); ρ = 1 − τμ;
   **N* = ⌈ ln(C₀/ε) / (−ln ρ) ⌉** (discrete form, per `EP_BOUNDS` §1.4).
4. **Empirical certificate (binding):** on the same M windows, measure
   ‖EP_{N*} − EP_tol‖/‖EP_tol‖ (identical-truncation protocol, `ep_bounds.py:95-117`). Require
   mean ≤ ε AND max ≤ 2ε; else N* ← 2·N* and re-check (≤ 3 doublings, then UNCERTIFIABLE-abort).
5. Mid-training re-cert: recompute (1)–(4) on the arm's current W; the arm's settling depth
   becomes max(N*_init, N*_recert) for its remaining epochs — **settling depth may only be raised
   by the certificate, never lowered for speed.** All arms of a seed START from the same N*_init;
   if a re-cert raises depth, that is recorded per-arm.

μ, τ, N* at init are recorded in the artifact AND in the appended smoke record (§10) — instance
measurements, recomputed per seed at verdict time by the same frozen procedure.

## 6. Arms (frozen; matched update-norm protocol per `EP_BOUNDS` §2.3)

Common to all arms: same streams, same W₀ (per seed), same N* free-phase settle per window, same
block size B = 32 windows, same update norm η = 0.05, same update count (1 update per block; 2047
windows/epoch ⇒ 64 blocks/epoch ⇒ **1600 updates over 25 epochs**). Updates apply symmetrically to
both directed entries (W_ij = W_ji always — the EP-validity invariant, trivially enforced here by
the pair parametrization; the engine-side analogue is the Appendix-A guard).

### 6.1 ARM 1 — EP, symmetric ±β nudging (mandatory form; β = 0.1)
Per window: free settle → θ_F; ±β settles warm-started from θ_F (branch continuation,
`ep_toy.py:164-177`); estimator (∂H/∂W eval, `dH/dW_ij = −cos(θ_i−θ_j)`):
ĝ_w = [f(θ₊) − f(θ₋)]/(2β). Block gradient = mean over the block's windows; update
W ← W − η·ĝ/‖ĝ‖. One-sided nudging is FORBIDDEN in this rig (Gap-4 hard constraint). Free state
θ_F (only) is carried to the next window.

### 6.2 ARM 2 — BPTT-through-settling (the fair oracle, same vehicle)
Per window: the SAME N*-step free settle, unrolled; manual reverse-mode through the unroll (numpy
adjoint recursion λ_k = λ_{k+1} − τ·H(θ_k)·λ_{k+1} masked to free coords; weight accumulation
through ∂g/∂W_ij = sin-pair terms). **Estimand honesty:** BPTT computes the EXACT gradient of the
deployed N*-step computation w.r.t. W, with (i) the carried initial state treated as a constant of
the window (identical convention to EP's estimand — neither arm does cross-window credit
assignment) and (ii) the step size τ treated as a constant (its W-dependence is a step-size
schedule, not part of the estimand; disclosed, applies to the oracle only in its favor as an
approximation-free convention). Mechanical equivalence check (smoke + verdict, per seed): at a
settled window state, cos(BPTT_{N*}, implicit-adjoint gradient) ≥ 0.99 and cos(EP_settled,
implicit-adjoint) ≥ 0.995 must PASS (else the rig is broken — abort, not interpret).

### 6.3 ARM 3 — zeroth-order accept rule (Dec-18 class, faithful accept-only)
Per block: run the block with current W from the block-start carried state (this pass produces the
arm's predictions/losses — the same free-phase computation as the other arms); propose u uniform
on S^{P−1} (‖ΔW‖ = η, matched norm); re-run the SAME block from the SAME cached start state with
W + ηu; accept iff block mean loss strictly decreases (reject ⇒ no move — the faithful Dec-18
rule, `EP_KURAMOTO_2026-07-02.md` §1.1 as priced in `EP_BOUNDS` §2). Accepted candidate's
end-of-block state becomes the carried state.

### 6.4 Honest per-settle budget disclosure (fixed by design, reported not hidden)
Per window-equivalent: EP = 3 settles; BPTT = 1 settle + 1 backward pass (≈ 2 settle-cost);
zo = 2 settles per block-window (current + candidate pass). Per-update accounting at matched norm
is the pre-registered comparison (the `EP_BOUNDS` protocol); per-settle accounting is reported
alongside (it shifts the zo deficit by only ~⅔·√(πP/2), still O(√P)).

### 6.5 Frozen instruments (diagnostic, non-verdict)
(a) EP↔BPTT alignment: in the EP arm, at the first block of epochs 1, 13, 25, also compute the
BPTT block gradient from a copy of the same state and record cos(ĝ_EP, ĝ_BPTT) — the branch-4
triage instrument. (b) zo accept rate per epoch. (c) carry-ablation: at the final epoch, one extra
held-out eval with state RESET to the fixed init every window — measures what the recurrent carry
contributes behaviorally. (d) isotropy spot-check (smoke): mean |cos(u, ĝ_BPTT)| over 500 draws vs
the Γ-ratio prediction 0.0369.

## 7. Leak audit (the no-future-path argument, stated as a checkable invariant)

**INVARIANT L: the prediction emitted at window t is a function of (W as of the last block
boundary ≤ t, tokens_{0..t}, the fixed init state) only.** Why it holds by construction:
1. Input clamps at window t encode token_t only; codes are token-local (no position, no lookahead).
   There are no position oscillators — the exp96 leak surface (symmetric coupling between position
   t and t+1) does not exist in this architecture; tokens not yet streamed have no physical path
   into the state.
2. The carried state is the FREE-phase settled state only; the free settle uses no target. By
   induction the carried state entering window t depends on tokens_{<t} only.
3. Nudged settles (EP) do consume token_{t+1} (the training target) — their states are DISCARDED
   after the estimator is formed; they touch only the weight update.
4. Weight updates: the update at the end of block [t₀, t₁] uses targets up to token_{t₁+1} and
   first affects predictions at windows ≥ t₁+1, where token_{t₁+1} has already arrived as input.
   At held-out EVAL, W is frozen — predictions depend only on tokens ≤ t.
5. The zo accept decision at a block uses that block's targets only, and takes effect after it.

**Mechanical checks (run and asserted in smoke AND at verdict launch; any failure = rig dirty =
abort):**
- **CHECK-1 (eval path):** two streams identical for t < t_c, forcibly different from t_c on;
  frozen W, same init ⇒ decoded predictions bit-identical for all windows t < t_c, window losses
  bit-identical for t < t_c − 1, and the suffixes must differ (teeth).
- **CHECK-2 (training path, run for ALL THREE arms — the EP nudged path is the riskiest):** full
  training loop (1 epoch, 160-token streams, t_c = 80 mid-block) on both streams ⇒ training-time
  predictions bit-identical for all t < t_c; some prediction/loss must differ at t ≥ t_c (teeth).

## 8. Frozen metrics, decision rule, temperature

**Frozen metrics:** PRIMARY = final-epoch held-out next-token accuracy (nearest-code decode), mean
over 3 seeds, computed per arm. SECONDARY = train mean-loss curves per epoch; descent fraction
D_arm = 1 − (final-epoch mean train loss)/(first-epoch mean train loss). Held-out stream noise
scale: sd ≈ √(0.75·0.25/2047) ≈ 0.010 per seed — the 5-pt thresholds below are ≥ 5× the 3-seed
sem. Seeds {42, 43, 44}. Budget: projected from measured smoke scaling; if the projection exceeds
12 h wall-clock the run is STAGED, not launched. Abort criteria: NaN/divergence (report, re-run
affected cell once with same seed, else AMBIGUOUS); certificate escalation failure (§5.4);
CHECK-1/2 failure.

**Decision rule (branches called by the numbers; 3-seed means):**
1. **Gate V (vehicle informative):** acc_BPTT ≥ 0.35 (≥ 10 pt above the 0.25 category ceiling).
   FAIL ⇒ **VEHICLE UNINFORMATIVE** — a design failure; no EP verdict may be claimed either way;
   redesign requires a new prereg.
2. Gate V passes AND acc_EP ≥ acc_BPTT − 0.05 AND (acc_EP − acc_zo ≥ 0.10 AND D_zo ≤ 0.5·D_EP) ⇒
   **ORDERING CONFIRMED** — the pre-registered EP ≈ BPTT ≫ zeroth-order at P = 468; the ledger's
   empirical-keystone item advances to the engine port (adopted-sequence step 3) with the
   α_inter/k_eff guard obligation. Scope: this vehicle, this scale, T = 0 — not language, not the
   engine.
3. Gate V passes AND acc_zo ≥ acc_EP − 0.05 ⇒ **ISOTROPY FAILURE FINDING** — the variance
   theorem's isotropy assumption failed on this proposal family; report with the accept-rate and
   alignment diagnostics; NOT a refutation of the theorem, and NOT a win for either side until the
   mechanism is named.
4. Gate V passes AND acc_EP < acc_BPTT − 0.05 ⇒ **EP UNDERPERFORMS** — triage per `EP_BOUNDS`
   §2.4: first suspects are N* (did the mid-training re-cert raise depth? did the certificate
   hold?) and β; if both held, **EP-on-recurrent-vehicle is refuted at this scale** — a result,
   recorded in the ledger.
5. Any other combination (e.g. zo beats BPTT; gates disagree across seeds such that removing any
   single seed flips the branch) ⇒ **AMBIGUOUS — reported loudly, never relabeled.**

**Temperature:** the PRIMARY is deterministic settling, T = 0, all arms. **NAMED SLOT — ARM-T
(finite-temperature secondary):** if Track 1's band-intersection check names an operating
temperature T_op inside the EP-viability band, a fourth arm (EP-symmetric-nudge with Langevin
settling at T_op, with its own re-derived depth budget) MAY be added by a pre-verdict amendment to
this document that records T_op and its budget. Absent that amendment before launch, the slot
stays EMPTY and no finite-T claim of any kind is made. No post-hoc temperature arms, ever.

## 9. Chronology disclosure (what has been seen; what is blind)

### 9.1 Design pilots (this session, BEFORE this freeze — no arms, no task training, no verdict-
relevant quantity observed)
Two scoping scripts (scratchpad `vehicle_scoping.py`, `vehicle_scoping2.py`), disclosed numbers:
- Grammar: stationary distribution exactly uniform (max dev 0.0); irreducible; optimal acc 0.75.
- Codes (seed 89): min pairwise output-code cost distance 4.40 (scale 0–16) — decode well-posed.
- μ/τ/N* at the seed-42 W₀ instance, M = 8 windows × 3 equilibria: anchor a = 0 ⇒ μ ∈
  [0.073, 0.341], N* = 1636; a = 0.25 ⇒ μ ∈ [0.093, 0.392], τ = 0.04406, μ_min·τ = 0.00408,
  **N* = 1296**; a = 0.4 ⇒ N* = 901. Constant frozen at a = 0.25 (diminishing returns vs physics
  distortion). Settle-to-10⁻¹² median 2493 iters. Matvec gradient: 4.6 µs/step.
- NOTHING task-related was run: no training, no arm, no accuracy, no loss curve exists on disk.

### 9.2 What is blind
Everything verdict-relevant: all three arms, all seeds, all epochs, every accuracy/loss number.
No training step of any arm has ever executed at freeze time.

### 9.3 Order of operations from here (binding)
(1) freeze §1–9 (this commit-candidate) → (2) implement `ep_vehicle.py` to this spec → (3) SMOKE
(1 seed × 2 epochs × 256-token streams, all three arms, certification, CHECK-1/2, estimator
equivalence checks; harness-proof ONLY, appended as §10, never interpreted) → (4) orchestrator
GIT-COMMITS this file → (5) only then the verdict run, exactly:

    python3 foundation/experiments/ep_vehicle/ep_vehicle.py --mode verdict --confirm-verdict \
        --seeds 42,43,44 --epochs 25 --train-len 2048 --ho-len 2048 --out-tag verdict

(6) results appended as §11, computed by the frozen rule of §8; §1–9 untouched.

---

*(§10 SMOKE RECORD and §11 RESULTS are appended after their runs; nothing above this line changes.)*

## 10. SMOKE RECORD + PRE-COMMIT AMENDMENTS (appended 2026-07-04, after the harness-proof run; §1–9 untouched)

**Run:** `python3 ep_vehicle.py --mode smoke` — 95.6 s wall-clock, artifact
`foundation/experiments/ep_vehicle/ep_vehicle_smoke.json`. **Harness-proof ONLY — no number below
is a verdict quantity and none is interpreted as evidence for or against H-ORDER.** All numbers
below are from the committed smoke JSON.

### 10.1 AMENDMENTS (disclosed BEFORE the prereg commit and the verdict run; T5-precedent open
deviations — the reason the verdict gate exists)

- **A1 — β: 0.1 → 0.003.** The smoke's equivalence check FAILED at the §2-inherited β = 0.1:
  cos(EP_settled, implicit) = 0.632. Debug measurement (FD cross-check exonerated the ground
  truth: cos(FD, implicit) = 1.00000000, rel 6.5×10⁻⁶; BPTT_N* vs implicit cos = 1.00000000):
  the ±β nudged settles **hop basins** at β ≥ 0.03 on this vehicle's landscape (soft mode
  μ ≈ 0.05; displacement ‖θ^{±β} − θ*‖ ≈ 3–4 rad ⇒ branch continuation E3 of
  `EP_KURAMOTO_2026-07-02.md` fails). Measured sweep (settled estimator vs implicit, cert
  window 0, seed 42): β = 0.2 → cos 0.768; 0.1 → 0.632; 0.03 → 0.054; **0.01 → 0.99977;
  0.003 → 0.999999 (rel 4.2×10⁻³); 0.001 → 1.000000 (rel 4.6×10⁻⁴)** — clean O(β²) scaling once
  the branch holds. Frozen at **β = 0.003** (bias 4.2×10⁻³ relative ≈ the toy's 2×10⁻³ operating
  point; nudge displacement ~0.04 rad). The Gap-4 hard constraint (symmetric ±β) is unchanged.
  [EMPIRICAL, this instance; a physics fact about soft recurrent landscapes worth carrying:
  **the toy's β = 0.1 does not transfer to softer vehicles — β must be branch-checked per
  instance.**]
- **A2 — branch-continuation guard added to certification (E3 numeric check):** certify() now
  records max ‖θ^{±β} − θ*‖_∞ over the sample windows and ABORTS as UNCERTIFIABLE if ≥ 0.5 rad.
  (Smoke value: 0.0387 rad — 13× under the guard.)
- **A3 — eval cadence in verdict mode: every 5 epochs + final** (budget; the PRIMARY metric —
  final-epoch held-out accuracy — is unchanged; smoke evals every epoch).

### 10.2 Mechanical certificates (all PASS; any FAIL = abort, per §7/§6.2)

- **LEAK CHECK-1 (eval path)**: prefix predictions bit-identical, prefix losses bit-identical,
  suffix differs — PASS. **LEAK CHECK-2 (training path, ALL THREE arms)**: PASS per arm
  (prefix-divergence certificate; t_c = 80, mid-block).
- **N* self-certification (seed 42, init):** μ_min = 0.04938 (min over free/±β Hessians, 8
  windows; all positive — E1 numeric check holds), τ = 0.04427, ρ = 0.99781, **N* = 2421,
  0 escalations**; binding empirical certificate: truncation rel-err mean 4.2×10⁻⁴, max 3.4×10⁻³
  vs budget ε = 0.05. Branch guard 0.0387 rad < 0.5. (At the failed β = 0.1 the certificate had
  escalated 2210 → 4420 chasing the branch hop — the certificate catches E3 damage even without
  the A2 guard; with A1+A2 it passes at the formula depth.)
- **Estimator equivalence:** cos(EP_settled, implicit) = 0.9999987; cos(BPTT_N*, implicit) =
  0.99999995; hess_vec vs dense Hessian rel-err 2.7×10⁻¹⁶; FD 20-pair spot-check cos
  1.0000000000 / rel 6.5×10⁻⁶ (two independent ground truths agree).
- **Isotropy spot-check:** mean |cos(u, ĝ_BPTT)| = 0.03655 vs Γ-ratio prediction 0.03690
  (ratio 0.990, 500 draws) — the √(πP/2) = 27.11 separation prediction's premise holds on this
  vehicle's gradient.
- **Mid-training re-cert exercised per arm** (after epoch 0): μ_min rose to 0.078–0.102, recert
  N* 1169–1549 < 2421 ⇒ depth correctly NOT lowered (accuracy-knob semantics: raise-only).

### 10.3 Smoke arm mechanics (1 seed × 2 epochs × 255 windows — NOT interpreted)

| arm | train loss ep0→ep1 | held-out acc ep0→ep1 | wall | notes |
|---|---|---|---|---|
| ep | 7.2527 → 6.6869 | 0.2588 → 0.3333 | 32.8 s (64.4 ms/window) | align diag §10.4 |
| bptt | 7.2744 → 6.9162 | 0.1882 → 0.2431 | 30.1 s (59.0 ms/window) | |
| zo | 7.3863 → 7.4259 | 0.1176 → 0.0902 | 17.8 s (34.9 ms/window) | accepts 2/8, 5/8 |

All three arms mechanically work (losses/updates/evals/carry produced; chance floor 0.0833). The
16 updates here license NO ordering claim — that is the verdict run's job.

### 10.4 Open diagnostic (recorded, not resolved, not a verdict input)

The EP↔BPTT first-block alignment diagnostic (§6.5a) read cos = 0.989 at epoch 0 but **0.666 at
epoch 1** (after 8 updates). Candidate explanations (deferred to the verdict run's three-point
diagnostic): warm-carry transient outside the settled-start certificate's scope (`EP_BOUNDS` §1.4
honest boundary), or W-motion re-softening a mode between re-certs. The branch-4 triage
instrument exists precisely to adjudicate this at verdict time.

### 10.5 Budget projection

Measured smoke training cost × verdict shape (3 seeds × 25 epochs × 2047 windows):
**6.75 h projected < 12 h stage threshold — WITHIN BUDGET** (`verdict_projection` in the JSON).

### 10.6 Verdict launch (unchanged, still GATED on the orchestrator git-committing this file first)

    python3 foundation/experiments/ep_vehicle/ep_vehicle.py --mode verdict --confirm-verdict \
        --seeds 42,43,44 --epochs 25 --train-len 2048 --ho-len 2048 --out-tag verdict

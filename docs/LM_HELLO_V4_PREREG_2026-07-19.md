# LM-HELLO v4 PREREG — N2 READS N1: a second EP-legal oscillator substrate performs the COMBINATION in its own settle

**Date:** 2026-07-19. **Status:** SCOUT packet, development tier (3 seeds, no frozen token; any freeze
needs a separately-assigned fresh FATAL-capable referee). Committed BEFORE any statistic runs
(prereg-before-stats; the rig's `--dev` refuses to run if this file is uncommitted). The active-packet
cap is saturated: this enters as a scout thread in STATE.md (the `LM-HELLO-V4-TASKGATE`/`TASKGATE2`
precedent), with an explicit note for the orchestrator that a production packet + fresh referee cycle
is required before this line can produce any frozen verdict.

**Rig:** `experiments/lm_hello/lm_hello_v4.py` (NEW file). `lm_hello.py` / `lm_hello_v2.py` /
`lm_hello_v3.py` / `lm_hello_v3_precheckA.py` / `lm_hello_v4_taskgate.py` / `lm_hello_v4_taskgate2.py`
are ALL READ-ONLY: imported and reused, never edited.

---

## 1. The four-fold convergence this implements (every citation opened and read this session)

1. **Theorem-forced architecture.** `Foundation/Rung0_Substrate/FiniteTempEP.lean` (`finiteTempEP`,
   ~line 206): the certified backprop-free learning law exists only for parameters of a symmetric
   in-energy substrate (∂_K⟨L⟩_free = β·Cov_free(L, ∂_K u); T=0 envelope carried, not proven).
   `Foundation/Rung0_Substrate/Cancellation.lean` (`kuramotoGrad_eq_symPart`): a directed coupling
   inside the settle energy is inert — and the file's own scope note says a per-site DRIVE `d_i(t)` on
   θ̇ is OUTSIDE the hypothesis of every cancellation lemma. So: **the learner must be a second
   symmetric substrate (N2); N1→N2 must be a per-site drive, not a coupling.**
2. **The steering organ.** `docs/OVERLAY_LEARNING_LAW_2026-07-10.md` §6 (Michael): the overlay is a
   second oscillator network with its own symmetric energy; N2's internal K learns by the certified
   law; the inter-network projection is a fixed wire needing no certificate.
3. **The instrument/learner split, empirically.** `docs/REFEREE_LM_HELLO_V3_2026-07-18.md` (oracle-on-
   drifted-K: N1's flux is drift-robust; the readout was the failure) +
   `docs/LM_HELLO_V3_PRECHECKA_RESULTS_2026-07-18.md` (REFEREE-CONFIRMED; per-epoch re-standardization
   mandatory; the unregularized delta-rule runaway mechanism). So: **N1 stays FROZEN; readouts
   re-standardize per epoch; the mouth gets bounded (ridge) updates.**
4. **The linear-readability wall.** `docs/LM_HELLO_V4_TASKGATE_RESULTS_2026-07-18.md` +
   `docs/LM_HELLO_V4_TASKGATE2_RESULTS_2026-07-19.md`: all 9 cells GATE-FAIL-INFEASIBLE; the disclosed
   §5.1 hypothesis — a K_ARY≥3 modular sum is not linearly realizable over any fixed per-fact flux
   encoding; the missing ingredient is the COMBINATION step. The named fix (taskgate2 §6.2) is exactly
   this experiment: **a second symmetric substrate performs the combination in its own settle before a
   linear read.**

**The routing mechanism carried in (design latitude, not a claim):**
`experiments/router_test/ROUTER_TEST_2026-07-17.md` (parent repo) + `docs/CONTENT_K_ENERGY_THEORY_2026-07-17.md`:
content-addressed FAST dynamical K routes (1.000) where static K sits at chance; pair-local symmetric
content-K `K_ij = g(cos Δ_ij)` is PROVEN gradient flow (fully EP-legal; trains per-edge gains + gate
params); the routing power lives in competitive normalization — the symmetric-Laplacian
`D^{-1/2}ÂD^{-1/2}` form routes 1.000 at a measured ~2% asymmetry (near-legal, disclosed bias). N2's
internal coupling gets content-K slots; the form per config is labeled below.

## 2. Task and inherited anchors (all reused VERBATIM, read-only)

- **Task:** `BIND3` — `lm_hello_v4_taskgate.BindTask(C=5, K_ARY=3, seq_len=11, fact_pos=[1,5,9],
  weights=[1,2,3])`. Exactly balanced (group theory, R1 by construction) and provably genuinely joint
  (any proper fact subset leaves y uniform). Teacher = the exact rule (taskgate convention, disclosed:
  "teacher-decision nudges" here means nudges keyed to the exact-rule teacher's decisions ≡ true
  labels; the transformer-tutelage framing lives at the program level, not in this rig).
- **Data protocol (taskgate parity):** `n_train=260`, `n_heldout=360`, batch seeds `100+7·seed` /
  `300+7·seed`, seeds `[0,1,2]` (dev tier).
- **N1 (the frozen instrument):** `lm_hello_v4_taskgate.build_dense_substrate(seed)` =
  `SubstrateV3(12,12,12, latch=False)`, `K = K_random` FROZEN forever (never updated in any arm of any
  phase). Ear = `v3.EarEmb` on the frozen embedding (`make_frozen_embedding`), `settle_iter=25`,
  `theta_init` per seed (v3 convention). N1 free passes are computed ONCE per seed and cached — every
  arm reads the identical cached states.
- **Anchors recomputed per seed (R2/R5):** `majority = v3.majority_class_rate(yte)`,
  `pooled = v3.linear_probe_pooled(...)`; floor = max(majority, pooled). Cited context (not re-run):
  taskgate2 BIND3 event_locked oracle on frozen torus media = 0.215/0.222 (chance-level; the wall).

## 3. The N1→N2 stack (the new object)

**Wire (fixed, never trained — legal by the Cancellation scope note):** for each fact window
`t_k ∈ fact_pos` (a human-authored architectural choice with exactly the status of taskgate2's
`locked_set` dial — disclosed, not learned), take N1's settled full state
`x_k = [cos θ^(t_k), sin θ^(t_k)] ∈ R^72`. Per-bank wiring: bank k of N2 receives per-site drive
phases `ψ_k = wrap(WIRE_GAIN · P_k x_k)`, `P_k ~ N(0,1)/√72` frozen per seed (rng `seed+55000+k`),
`WIRE_GAIN = 2.0` (frozen constant, not swept). Drive strength `H2` on bank sites, 0 on hidden sites.
The drive enters N2's settle as `h_i sin(θ_i − ψ_i)` — a per-site field, the theorem-allowed channel.
Mixed-wire variant (grid G6): one `P ~ N(0,1)/√216` over the concatenation `[x_1;x_2;x_3]`, driving
ALL N2 sites. The drives also pin N2's gauge (E1 handled the way CONTENT_K §2 prescribes: clamped
inputs exclude the global rotation mode).

**N2 (the learner):** scalar Kuramoto phases, `N2 = K_ARY·N2_BANK + N2_HID` sites, all-to-all
off-diagonal mask. Internal coupling, two pre-registered forms:

- **PAIRLOCAL (exactly EP-legal):** `K2_ij(θ) = S_ij + a_ij · g_β(cos Δ_ij)`,
  `g_β(s) = exp(β(s−1)) ∈ (0,1]`, with `S, a` symmetric trainable, `β` FIXED per config (frozen: the
  trainable set is {S, a} in both BPTT and EP, identical). Bond potential
  `G_β(s) = exp(β(s−1))/β` (`G' = g` — CONTENT_K §1.2's proven identity), so the settle is EXACT
  gradient descent of `Φ = −½ΣΣ[S_ij cos Δ_ij + a_ij G_β(cos Δ_ij)] + Σ_i h_i(1−cos(θ_i−ψ_i))`-form
  energy; EP is licensed on {S_ij, a_ij} (CONTENT_K §2a: `Δa_ij ∝ G_β|nudged − G_β|free`;
  `ΔS_ij ∝ cos Δ|nudged − cos Δ|free`).
- **LAPLACIAN (near-legal, disclosed ~2% bias — CONTENT_K §4.2):**
  `K2_ij(θ) = S_ij + Â_ij/√(d_i d_j)`, `Â_ij = exp(a_ij + β(cos Δ_ij − 1))`, `d_i = Σ_k Â_ik`. Routes
  with competitive normalization; approximately (not exactly) a gradient flow (measured ambient-Jacobian
  antisymmetry 0.019 at the router scale). If a LAPLACIAN config is the gate-winner, Phase 2's EP runs
  with this bias DISCLOSED in every readout (the same biased-but-usable regime as Scellier et al. 2018
  weak-asymmetry EP), and the pair-local FD-gradcheck is the arbiter of whether the contrast still
  tracks the true gradient (§6).

**Settle:** forward-Euler descent, `step = 0.9/(2·max_row + 1)`, `row_i = Σ_j(|S_ij| + bound_ij) + h_i`
(`bound = |a_ij|` pairlocal since `g_β ≤ 1`; `= 1` for the normalized Laplacian part), `n_iter2 = 60`
(deep settle — STILL-RISING), `θ0` per seed U(−π,π) (rng `seed+777` convention). Init:
`S = sym(N(0, 0.2))`, `a = sym(N(0, 0.2))`.

**Readout features:** `F2 = [cos θ*, sin θ*] ∈ R^{2·N2}` — all-smooth (NO disp/sfrac/winding columns:
the v3 T3 truncation is designed out). Because N2 performs ONE settle per example (no windows), the v3
T1 per-window carry truncation is ALSO designed out: the two-settle contrast here is the certified
single-equilibrium structure itself (T=0 envelope still carried-not-proven; measured by gradcheck §6).

## 4. PHASE 1 — the N2-feasibility DUAL GATE (frozen probes + the illegal ceiling; no EP learner runs
until a config passes)

Arms per config × seed (identical cached N1 states and wire):
- **bptt_n2** (the illegal ceiling control, EXCLUDED-AS-ILLEGAL for any claim): torch float64,
  autograd through the N2 settle only (N1 cached). Params {S_raw, a_raw, Wm, bm}; Adam, lr 5e-3
  couplings / 5e-2 head (taskgate convention); `bptt_epochs=400`, `bptt_n=260` (full train set),
  eval on all 360 held-out; frozen epoch-0 feature standardization (optimization aid, taskgate
  convention); cross-entropy.
- **oracle_randN2**: N2 frozen at its init draw (S0, a0 — the exact tensors BPTT starts from), oracle
  logistic readout on F2 (600 iters, lr 0.2, sd floor `max(sd,1e-3)` — the D-TG2-1 convention).
- **oracle_wire**: oracle logistic readout directly on `[cos ψ, sin ψ]` (all driven banks) — does the
  WIRE alone already linearize the task? (If yes, N2 deserves no credit — the saturation guard.)
- **majority / pooled** (recomputed, R2/R5).

**Gate (frozen bars, imported from the taskgate line unmodified):** `MARGIN_FEAS = ROOM_MARGIN = 0.15`.
Per config, on 3-seed means: **N2GATE-PASS** iff
`bptt_n2 ≥ majority + 0.15` **AND** `bptt_n2 − max(oracle_randN2, oracle_wire) ≥ 0.15`.
Else `N2GATE-FAIL-INFEASIBLE` (first leg fails) or `N2GATE-FAIL-SATURATED` (second leg fails).
Leave-one-seed-out must not flip the token (flip ⇒ token annotated, config not accepted).

**Design grid (pre-registered order; run until first PASS or exhaustion; every run cell reported):**

| # | coupling form | legality label | wire | N2 (bank/hid) | β | H2 |
|---|---|---|---|---|---|---|
| G1 | PAIRLOCAL | exact | per-bank | 32 (8/8) | 4 | 1.5 |
| G2 | PAIRLOCAL | exact | per-bank | 48 (12/12) | 4 | 1.5 |
| G3 | PAIRLOCAL | exact | per-bank | 48 (12/12) | 8 | 2.5 |
| G4 | LAPLACIAN | ~2% bias, disclosed | per-bank | 32 (8/8) | 4 | 1.5 |
| G5 | LAPLACIAN | ~2% bias, disclosed | per-bank | 48 (12/12) | 8 | 2.5 |
| G6 | PAIRLOCAL | exact | mixed | 48 (12/12) | 4 | 1.5 |

- **Overfit-rescue contingency (disclosed in advance, D-V4-5 precedent):** if a config fails the
  feasibility leg with a strong overfit signature (final train_acc − heldout_acc ≥ 0.25), it may be
  re-run ONCE with `n_train = bptt_n = 1200` (and `n_heldout=360` unchanged). At most 2 such rescues
  across the whole grid. A config that passes only at 1200 carries `n_train=1200` into Phase 2 for ALL
  arms symmetrically.
- **Selection-budget note (§0 discipline):** the grid selects an architecture by the gate criterion —
  this is the mandated feasibility search, disclosed as such. Within every config, the BPTT arm and the
  frozen-oracle arms share the identical wire/init/settle (no per-arm tuning). Phase 2's EP-vs-controls
  question is then asked fresh on the ONE frozen winning config, all arms symmetric.
- **If NO config passes: STOP.** That is the decisive substrate-family finding (an N2-settle over this
  wire family cannot realize the k-ary combination even with exact gradients); report per-config
  numbers and failure modes; Phase 2 does not run.
- **Content-K ablation (reported-only diagnostic, winning config, seed 0):** bptt with `a` frozen at
  init (S-only trainable) — does the content slot earn its place in the ceiling?

## 5. PHASE 2 — the EP arms (only on N2GATE-PASS; winning config frozen)

All arms share: cached N1/wire, per-epoch re-standardized features (`max(sd,1e-3)` floor; the
pre-check-A mandate), ridge-bounded mouth (the certified closed form `ep_grad_closed_flat` on the
stated objective `⟨L⟩ + (wd/2)‖W‖²`, `wd = 1e-3`, `mouth_inner = 60` steps/epoch, `lr_mouth = 0.01`,
applied as `W -= (lr_mouth/λ)·(gW + wd·W)` — the EP-clean bounding pre-check A argued for), `epochs=60`,
nudge strength `λ = 0.02` (v3's `beta`), `lr_k = 0.15` with per-family per-epoch trust region
`‖ΔS‖_F ≤ 0.02·‖S0‖_F`, `‖Δa‖_F ≤ 0.02·‖a0‖_F`. Scoring = TRACK-FINAL (after the last coupling
update: one free pass, re-fit chart, `mouth_inner` further mouth steps, score held-out).

- **(a) full** — certified two-settle EP on {S, a}: free settle → nudged settles `θ±` warm-started from
  `θ*` with force `±λ·∂C/∂θ` (C = expected loss through the mouth in the RAW chart:
  `Wr = W/sd, br = b − (mu/sd)W`; the v1-D7 raw-coefficient convention, terminal-block cos/sin force
  structure); `est_S = ⟨−cos Δ⟩_+ − ⟨−cos Δ⟩_− /(2λ)`, `est_a` likewise with `−G_β(cos Δ)`; descend.
- **(b) frozen** — N2 reservoir: couplings never move; mouth only (identical mouth budget).
- **(c) shuffle** — nudge labels permuted (pairing-broken); mouth trains on TRUE labels (v3 convention).
- **(d) bptt** — cited from Phase 1 (the ceiling; not retrained).
- **(e) majority / pooled** — floor.

**Pre-registered verdict bars (3-seed means; floor = max(majority, pooled)):**
- **V4-CONFIRMED**: `full ≥ floor + 0.15` AND `full ≥ frozen + 0.05` AND `full ≥ shuffle + 0.05`,
  no leave-one-seed-out flip on any of the three inequalities, and full not collapsed (R3 guard:
  `pred_max > 0.85` on ≥2/3 seeds ⇒ COLLAPSED). If it lands: the first evidence that a resonance
  substrate learns a transformer-line task's combination step through certified physics, in the organ
  the theory demanded.
- **V4-RESERVOIR-SUFFICIENT**: `full ≥ floor + 0.15` but `full − frozen < 0.05`.
- **V4-PAIRING-INDEPENDENT**: `full ≥ floor + 0.15`, `full − frozen ≥ 0.05`, but `full − shuffle < 0.05`.
- **V4-LEARNER-FAIL**: `full < floor + 0.15`.
A gated honest negative is first-class; no bar may be changed after this commit; no seed rerolls.

## 6. Gradchecks and self-tests (before any Phase-2 arm statistic; R6 at the verdict config)

1. **Mouth closed form**: `v3.gradcheck_mouth_flux(D=2·N2, A=5, β=λ)` — must PASS at its own
   PROVEN-exact bars (cos > 0.999, resid ≤ 2e-4, null ≤ 1e-12).
2. **K-gradcheck AT CONFIG** (both families): EP contrast vs central FD of the total held expected
   loss, ≥16 probed S-edges + ≥16 probed a-edges, ≥3 fresh examples, at the exact dev config
   (winning form/β/H2/`n_iter2`, warm-start protocol, non-degenerate W). Bar: `cos_mean ≥ 0.5` per
   family (v3's direction-only gate). If ONE family fails: that family's updates are disabled for the
   arms and the readout says so (an instrument decision, pre-registered here, not a bar change). If
   BOTH fail: `V4-GRADCHECK-FAIL`, arms do not run, decisive reportable finding.
3. **Torch/numpy settle parity**: identical params/drives ⇒ `max|θ_torch − θ_numpy| < 1e-8` (float64),
   else the rig aborts (the two phases must measure the same physics).
4. **Collapse/anti-triviality preconditions**: `pooled_ok` (|pooled − majority| < 0.10) and feature
   non-collapse (`feat_std > 1e-6`) asserted at smoke.

## 7. EP-legality table (the accounting the mandate requires)

| object | trained? | where it lives | label |
|---|---|---|---|
| N1 couplings (K_random, dense) | NO (frozen) | N1 energy | instrument; no certificate needed |
| N1 ear (EarEmb, frozen JL) | NO | per-site drive on N1's E sites | input protocol (v1–v3 convention) |
| N1→N2 wire (P_k, WIRE_GAIN, H2) | NO | per-site drive on N2 (`h sin(θ−ψ)`) | LEGAL channel — Cancellation scope note: per-site drive is outside every cancellation lemma; OVERLAY §6: the wire needs no certificate |
| N2 static S_ij (symmetric) | YES (EP arms; BPTT ceiling) | N2 energy | CERTIFIED slot (FiniteTempEP; T=0 envelope carried) |
| N2 content gains a_ij + gate g_β (PAIRLOCAL) | a YES, β fixed | N2 energy (pair potential G_β) | EP-LICENSED, DERIVED (CONTENT_K §1–2; exact gradient flow) |
| N2 LAPLACIAN normalization (if winner) | a YES, β fixed | N2 flow (approx. gradient) | NEAR-LEGAL, ~2% measured asymmetry bias, DISCLOSED (CONTENT_K §4.2) |
| mouth (affine W,b + ridge) | YES | outside physics (readout) | closed form PROVEN-exact for the stated ridge objective; per-epoch chart re-fit (pre-check A) |
| nudge (±λ·∂C/∂θ on N2) | — | second settle | certified two-phase structure, SINGLE equilibrium (v3's T1/T3 truncations designed out); gradcheck-measured |
| BPTT (Phase 1) | — | control only | EXCLUDED-AS-ILLEGAL for claims; feasibility ceiling |

## 8. Outcomes pre-committed

- Every Phase-1 config's table row is reported whether or not it passes; the grid order above is the
  selection rule; no post-hoc config addition without a disclosed deviation note.
- `N2GATE-FAIL` across the grid ⇒ the headline is the decisive negative: *the N2-reads-N1 combination
  step, over per-site-drive wires from N1's fact-window flux, is not realizable by this
  content-K/static-K N2 family even for exact gradients* — with per-config failure modes.
- `N2GATE-PASS` + any Phase-2 token ⇒ report the arm table against the §5 bars exactly.
- Dev-tier throughout; smoke (machinery selftests only, no gate statistics read) runs before dev;
  `--dev` refuses without this file committed. Checkpoint/resume per (config, seed) and (arm, seed).
- Runtime projection: Phase 1 ≈ 3–8 min/config (3 seeds); Phase 2 ≈ 20–40 min. psutil watchdog
  (<6 GiB → `os._exit(1)`) in every entry point; long runs via `nohup ../../../.venv/bin/python -u`
  with foreground blocking polls only.

## 9. Files

- Prereg: `docs/LM_HELLO_V4_PREREG_2026-07-19.md` (this file; §10 appended after runs).
- Rig: `experiments/lm_hello/lm_hello_v4.py` (NEW; all prior lm_hello files read-only).
- Results: `experiments/lm_hello/lm_hello_v4_results.json` (Phase 1),
  `experiments/lm_hello/lm_hello_v4_phase2_results.json` (Phase 2),
  `experiments/lm_hello/lm_hello_v4_smoke.json`; logs `v4_phase1.log` / `v4_phase2.log`;
  checkpoints `experiments/lm_hello/v4_ckpt/`.

---

## 10. OUTCOME (appended 2026-07-20, after the runs; full readout in `docs/LM_HELLO_V4_RESULTS_2026-07-19.md`)

**The gate did not pass.** All six grid configs `N2GATE-FAIL-INFEASIBLE` (bptt 0.218–0.242 vs required
0.388; frozen probes never saturate), leave-one-seed-out robust. The §4 rescue contingency fired (G3,
G5 — the two largest train−heldout gaps among three qualifiers, cap 2): both fail harder at
`n_train=1200` (0.200/0.217; train converges to a genuine 0.29–0.32 plateau) — under-data ruled out.
**RESCUE WINNER: NONE; Phase 2 did not run (the pre-registered STOP).** A disclosed post-hoc
localization diagnostic finds every operand ~perfectly decodable from N1's fact-window state
(0.999–1.000) and from the wire bank drives (0.96–1.00) — the wall is the k-ary modular COMBINATION
LEARNING inside the N2 settle, not the instrument, wire, windows, or encoding. Deviations Dev-1/2/3
disclosed in the results doc §6. Dev-tier; no frozen token; fresh FATAL-capable referee required
before any freeze.

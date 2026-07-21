# LM-HELLO v4 RING-PHASE GATE PREREG — put the group structure in the WIRE: the task's mod-C operation IS the substrate's native phase arithmetic

**Date:** 2026-07-20. **Status:** SCOUT thread, development tier (3 seeds, no frozen token; any freeze
needs a separately-assigned fresh FATAL-capable referee). Committed BEFORE any statistic runs
(prereg-before-stats; the rig's `--phase1` refuses if this file is uncommitted). The active-packet cap
is saturated (5 active): this enters as a scout thread in STATE.md (the `LM-HELLO-V4` precedent), with an
explicit note for the orchestrator that a production packet + fresh referee cycle is required before this
line can produce any frozen verdict.

**Rig:** `experiments/lm_hello/lm_hello_v4_ringgate.py` (NEW file). `lm_hello.py` / `lm_hello_v2.py` /
`lm_hello_v3.py` / `lm_hello_v3_precheckA.py` / `lm_hello_v4_taskgate.py` / `lm_hello_v4_taskgate2.py` /
`lm_hello_v4.py` are ALL READ-ONLY: imported and reused verbatim, never edited.

---

## 1. The hypothesis and the four aligned walls it must break

**The hypothesis (the maximally paradigm-native one of the whole arc).** BindTask's label
`y = (Σ_k w_k v_k) mod C` is a CIRCLE-GROUP operation. A phase oscillator's state `θ_i ∈ ℝ/2πℤ` is
literally an element of that same circle group. So: with a group-respecting encoding — drive fact `k`'s
wire bank to the ring phase `ψ_k = 2π·w_k·v_k/C` — the label becomes the phase SUM `φ_y = Σ_k ψ_k (mod
2π)`, and **nothing needs to LEARN the combination if the substrate's own phase arithmetic performs it**;
learning would only route and read. The prior encodings (random JL projection of N1's flux, v4) were
hiding the group structure inside an arbitrary basis.

**The four walls this must break (each verified on disk this session):**
1. `docs/LM_HELLO_V4_TASKGATE_RESULTS_2026-07-18.md` + `..._TASKGATE2_RESULTS_2026-07-19.md`: 9/9
   `GATE-FAIL-INFEASIBLE` — a K_ARY≥3 modular sum is not LINEARLY realizable over any fixed per-fact flux
   encoding. (linear readers can't.)
2. `docs/LM_HELLO_V4_RESULTS_2026-07-19.md`: all 6 N2 configs `N2GATE-FAIL-INFEASIBLE` — a *trainable*
   content-K/static-K Kuramoto SETTLE fed per-site drives from N1 also cannot LEARN the combination
   under exact gradients (BPTT 0.218–0.242 vs required 0.388), while partially fitting in-sample
   (0.29–0.32). (a settling nonlinear combiner can't LEARN it.)
3. The same results doc, §3 localization: every operand `v_k` is ~perfectly decodable at N2's input from
   N1's fact-window state (0.999–1.000) AND from the wire bank drives (0.96–1.00). **The DELIVERY leg is
   already won; the wall is the COMBINATION.** This prereg isolates the combination.
4. The results doc's own named next move (§4.2): "give N2 group structure: ring-phase operand encoding at
   the WIRE (ψ ∝ 2π w_k v_k/C) makes the modular sum a phase ADDITION the substrate natively supports."
   This experiment is exactly that move.

## 2. THE SUMMING-MECHANISM DERIVATION (the heart of the prereg — the difference between "phases can add" and "this wiring adds them")

Setup. Fact `k` carries operand `v_k ∈ Z_C`, fixed weight `w_k` (coprime to `C`). Ring code:
`ψ_k = 2π·w_k·v_k / C ∈ ℝ/2πℤ`. Then `φ_y := 2π·y/C ≡ Σ_k ψ_k (mod 2π)` — **mod-C addition IS phase
addition mod 2π** under the injection `Z_C ↪ ℝ/2πℤ, v ↦ 2πv/C`. The circle group is the task's own group.
The question is not whether phases can add (they can, in the group) but whether **any physically realizable
process on THIS substrate produces a site whose terminal phase equals `Σ_k ψ_k`.** Five claims:

**Claim 1 — a per-site drive delivers ONE phase (the drive side, already won by v4 leg 3).** A site under
drive `h·sin(θ−ψ)` relaxes to `θ* = ψ`. Driving bank `k` to `ψ_k` pins that bank at the ring code. ✓

**Claim 2 — Kuramoto mean-field ADDS PHASORS → gives the circular MEAN, NOT the phase sum.** A summing
site `s` coupled with real weights `c_k` to sites at fixed `{ψ_k}` has equilibrium
`Σ_k c_k sin(θ_s − ψ_k) = 0`, i.e. `Im(e^{−iθ_s} Σ_k c_k e^{iψ_k}) = 0`, i.e.
`θ_s = arg(Σ_k c_k e^{iψ_k})` = the (weighted) **circular mean** (Fréchet mean on the circle). The
circular mean is not the phase sum: e.g. `C=5, w=[1,2,3], v=[1,1,1]` → `ψ=[72°,144°,216°]`, phase-sum
`= 432° ≡ 72°` (class 1), circular mean `= arg(e^{i72°}+e^{i144°}+e^{i216°}) ≈ 144°` (class 2). Worse,
`v ↦ arg(Σ e^{iψ_k(v)})` is **not a group homomorphism** `Z_C^K → Z_C`, so it cannot classify
`y = Σ w_k v_k`. **Kuramoto's additive coupling implements phasor ADDITION (a barycenter); the circle
group's operation is phasor MULTIPLICATION (`e^{iΣψ} = Π e^{iψ_k}`). These are different operations.**
This predicts the frozen-random-N2 probe (leg b) ≈ chance.

**Claim 3 — content-K gating cannot synthesize the product either.** `K_ij(θ)=S_ij+a_ij·e^{β(cosΔ_ij−1)}`
modulates coupling STRENGTH by phase alignment; the force stays `K_ij(θ)·sin(θ_i−θ_j)` — a
nonlinearly-weighted phasor DIFFERENCE. No real symmetric pairwise-difference coupling can turn
`Σ_k c_k e^{iψ_k}` into `e^{iΣ ψ_k}`, because the latter needs cross-products `e^{i(ψ_j+ψ_k)}` (degree-K
monomials in the drive phasors) that pairwise mean-field never generates. Hence a LEARNED pairwise
content-K settle also cannot realize the phase sum at its fixed point. This predicts BPTT (leg a)
INFEASIBLE. (The one honest escape the experiment tests: 60 settle iterations compose the content
nonlinearity into a deep map whose fixed point the mean-field argument bounds but whose transient could,
in principle, be exploited by a learned readout — so we RUN BPTT rather than assert.)

**Claim 4 — what DOES add: bond FRUSTRATION (a twist ladder), a FIXED wire with no learning.** A twisted
bond, energy `−cos(θ_i−θ_j−Δ_ij)` with antisymmetric twist `Δ_ij=−Δ_ji` (the frustrated-XY /
vector-potential model — a genuine SYMMETRIC energy), makes site `i` lock to `θ_j+Δ_ij`. A feed-forward
LADDER `a_0` driven to `ψ_1`; bond `(a_1,a_0)` twist `ψ_2` → `a_1*=ψ_1+ψ_2`; bond `(a_2,a_1)` twist `ψ_3`
→ `a_2*=Σψ_k=φ_y`. The terminal phase is the EXACT label phase. Equivalently, a **sequential accumulator**
(each fact kicks a running site by `ψ_k`) is the drive-only realization. **This is the only mechanism that
realizes the group sum — and it encodes each `ψ_k` as a hand-set BOND TWIST (input-dependent frustration)
or drive schedule: a FIXED wire, nothing learned.** Legality label: a frozen input-dependent
coupling/drive schedule; per `OVERLAY_LEARNING_LAW_2026-07-10.md` §6 an inter-site wire needs no
certificate, and the twisted-XY energy is symmetric (EP-legal in FORM) — but the combination lives
entirely in the fixed twists, so **learning is not load-bearing.** A phase-additive computation therefore
requires *at minimum* a twist (or a triadic 3-wave coupling `−cos(θ_i−θ_j−θ_k)`, which adds phases but is
OUTSIDE the certified PAIRWISE substrate). Pairwise untwisted Kuramoto — random or learned — cannot.

**Claim 5 — a LINEAR readout cannot add phases (leg c prediction, verified empirically).** The optimal
class-`c` score for the phase sum is `Re(e^{−i2πc/C}·Π_k e^{iψ_k})`, a degree-K PRODUCT of the per-fact
features `{cosψ_k, sinψ_k}`. A linear readout over the concatenated per-fact features has no product
terms → cannot recover the sum (predict `oracle_wire` ≈ chance). By contrast a single site AT `θ*=Σψ_k`
makes the label linearly readable: `score_c = cos(θ*−2πc/C)` is linear in `[cosθ*, sinθ*]`. So the whole
question reduces to **whether the substrate forms the phase-sum site** — and Claims 2–4 answer: only a
fixed twist wire does, no learned/random pairwise relaxation does.

**Synthesis (the pre-registered predictions, to be adjudicated by the run, NOT asserted):**
delivery ✓ (Claim 1) · frozen-random-N2 ≈ chance (Claim 2) · linear ring-feature read ≈ chance (Claim 5)
· BPTT infeasible (Claim 3) · twisted/accumulator ladder ≈ 1.0 but a fixed non-learning wire (Claim 4) ·
naive barycenter site ≈ chance (Claim 2). If any prediction is empirically wrong, the token follows the
DATA per §5, not this derivation.

## 3. Task and inherited anchors (reused VERBATIM, read-only)

- **Task:** `BIND3` = `v4g.BindTask(C=5, K_ARY=3, seq_len=11, fact_pos=[1,5,9], weights=[1,2,3])`. Exactly
  balanced (group theory, R1 by construction) and provably genuinely joint. `v_k` recovered from the input
  tokens: `v_k = X[:,fact_pos[k]] − n_filler` (the item token id convention, `BindTask.make_batch`).
- **Data protocol (v4 parity):** `n_train=260`, `n_heldout=360`, batch seeds `100+7·seed`/`300+7·seed`,
  seeds `[0,1,2]`.
- **N1 (frozen instrument, reused for anchors + the n1-decode leg):** `v4.build_n1_cache` =
  `v4g.build_dense_substrate` (`SubstrateV3(12,12,12, latch=False)`, `K_random` FROZEN), `n1_settle=25`,
  ear = frozen `EarEmb`. Never updated in any arm.
- **Anchors recomputed per seed (R2/R5):** `majority`, `pooled = linear_probe_pooled`; floor =
  `max(majority, pooled)`; `pooled_ok` guard (|pooled−majority|<0.10).

## 4. The ring wire and the mechanism probes (all fixed, never trained)

**The ring wire (the drive object).** For each fact `k` and each site `i` in bank `k`:
target phase `ψ_i = wrap(2π·w_k·v_k/C + φ_k^off)`. Per-bank offsets `φ_k^off` are set to **0** and justified
as GAUGE: `Σ_k φ_k^off` is a constant global shift of the label phase, absorbed by the readout (the mouth
can undo any fixed rotation); the drives themselves break N1→N2's global-rotation (E1) degeneracy because
`ψ_k` are absolute targets. All sites in a bank share the common target `ψ_k` (a coherent coded bank). The
drive enters N2's settle as the theorem-legal per-site field `h2·sin(θ_i−ψ_i)`; hidden sites get `h2=0`.
Drive strength `h2` frozen per config (§5); **drive fidelity** (can `v_k` be decoded back from the settled
bank phases) is a reported precondition, not a gate.

**Isolation disclosure (deliberate, licensed).** The ring code is built from the GROUND-TRUTH operand
`v_k` (equivalently, a PERFECT fixed N1-decoder). This is LICENSED by wall-3 (v4 measured `v_k`
0.96–1.00 decodable from N1's wire drives) and ISOLATES the combination question from the (already-won)
delivery question. A real fitted decoder is strictly weaker, so **a negative here is an UPPER-BOUND
negative**; any positive would carry the caveat "assuming perfect fixed delivery, which v4 nearly
achieves." The `oracle_wire_n1decode` probe (below) keeps N1 genuinely in the loop.

**The four mechanism probes (frozen, reported; localize the broken leg per §2):**
- `oracle_wire` (leg c): oracle logistic on per-fact ring features `[cosψ_k, sinψ_k]_k` (2·K_ARY dims).
  PREDICT ≈ chance (Claim 5).
- `oracle_wire_n1decode` (leg c, real instrument): fit a FIXED per-seed linear decoder `x_k → onehot(v_k)`
  ONCE on train (a one-time calibration, disclosed — not per-epoch learning), read `v̂_k`, ring-code from
  `v̂_k`, oracle logistic on those features. PREDICT ≈ chance (same wall through the real N1).
- `oracle_barycenter` (Claim 2 localization): a frozen K_ARY-bank + 1-summing-site oscillator; banks
  hard-driven to `ψ_k`, summing site coupled unit-weight to all banks, settled; oracle on the summing
  site `[cosθ*, sinθ*]`. PREDICT ≈ chance (circular mean ≠ sum).
- `oracle_ladder` (Claim 4 localization, the mechanism that WORKS): the sequential accumulator
  `θ_acc ← wrap(θ_acc + ψ_k)` over facts (a fixed accumulator wire), oracle on `[cosθ_acc, sinθ_acc]`; and
  a genuine SYMMETRIC twisted-bond-ladder RELAXATION `oracle_twistsettle` (feed-forward chain, `a_0`
  strongly pinned to `ψ_1`, bond twists `ψ_2,ψ_3`, Euler-descended) reported when its smoke fidelity
  ≥0.90. PREDICT ≈ 1.0 — but LABELED a fixed frustration/accumulator wire (no learning).

## 5. PHASE 1 — the THREE-WAY ring gate (frozen probes + the illegal BPTT ceiling; no EP learner until a config passes)

Arms per config × seed (identical ring wire; the diagnostics §4 computed once per seed, config-independent):
- **bptt_ring** (leg a, illegal ceiling, EXCLUDED-AS-ILLEGAL for claims): `v4.bptt_n2` VERBATIM on ring
  `psi`; autograd through the N2 settle only; params `{S,a,W,b}`; Adam; `bptt_epochs=400`; frozen epoch-0
  standardization; cross-entropy; eval all 360 held-out. Reports `train_acc` (overfit signature).
- **oracle_randN2** (leg b, saturation): N2 frozen at its init draw `(S0,a0)`, ring-driven settle, oracle
  logistic on `[cosθ*, sinθ*]`.
- **oracle_wire** (leg c): §4.
- **majority / pooled** (R2/R5).

**Gate (frozen bars, imported from the taskgate line unmodified): `MARGIN_FEAS = ROOM_MARGIN = 0.15`.**
On 3-seed means:
- **RING-GATE-FAIL-SATURATED** iff `max(oracle_randN2, oracle_wire) ≥ majority + 0.15` (a frozen probe
  clears feasibility WITHOUT learning → the encoding/physics does the combination for free —
  paradigm-confirming) → go to §6 (harden once) and re-gate.
- else **RING-GATE-PASS** iff `bptt_ring ≥ majority + 0.15` AND
  `bptt_ring − max(oracle_randN2, oracle_wire) ≥ 0.15` → PROCEED TO PHASE 2 (§7).
- else **RING-GATE-FAIL-INFEASIBLE**. Broken leg NAMED by the §4 diagnostics: `oracle_barycenter`≈chance
  ⇒ the SUMMING mechanism (mean≠sum, Claim 2); `oracle_ladder`≈1 ⇒ the group structure is realizable
  ONLY as a fixed bond twist / accumulator wire (Claim 4), not by any learned/random pairwise relaxation;
  `oracle_wire`≈chance ⇒ the readout can't add phases (Claim 5). Report drive fidelity to exclude a
  delivery artifact.
Leave-one-seed-out must not flip the token (flip ⇒ token annotated, config not accepted).

**Design grid (pre-registered order; run until first PASS or exhaustion; every cell reported):**

| # | coupling form | legality label | wire | N2 (bank/hid) | β | h2 |
|---|---|---|---|---|---|---|
| R1 | PAIRLOCAL | exact | ring-bank | 32 (8/8) | 4 | 4.0 |
| R2 | PAIRLOCAL | exact | ring-bank | 48 (12/12) | 4 | 4.0 |
| R3 | LAPLACIAN | ~2% bias, disclosed | ring-bank | 48 (12/12) | 8 | 4.0 |

`h2=4.0` (stronger than v4's 1.5/2.5) is frozen so the drive dominates the random coupling and the ring
code actually appears on the banks (verified by the reported drive fidelity). The grid varies capacity
(32/48) and coupling form (pairlocal/laplacian) to give BPTT its fair shot; the summing mechanism is
form-independent (§2), so a narrow grid suffices. Selection-budget note (§0): within every config all
arms share the identical ring wire/init/settle (no per-arm tuning); the grid is the mandated feasibility
search, disclosed as such; Phase 2 (if reached) asks the EP-vs-controls question fresh on the ONE frozen
winning config, all arms symmetric.

**If NO config passes and none saturates: STOP** — the decisive negative is the headline (§10).

## 6. Hardening contingency (ONLY if §5 fires RING-GATE-FAIL-SATURATED; one iteration, in-budget, disclosed)

If a frozen probe clears feasibility for free, the task is not making routing/learning load-bearing.
Harden ONCE: **variable per-trial weights** — weights `w_k` drawn per trial (coprime to C) and supplied
as ADDITIONAL fact tokens, so the label is `(Σ_k w_k v_k) mod C` with `w` varying, and the wire may only
see the tokens (`v_k` and `w_k` separately), NOT the product `w_k v_k`. A fixed linear wire cannot
multiply two variable inputs, so the ring code `ψ_k=2π w_k v_k/C` is no longer a fixed function of the
inputs → a fixed accumulator/ladder cannot precompute it → routing becomes load-bearing. Re-run the §5
three-way gate on the hardened task (`BIND3-VW`), same bars. Disclosed as the single licensed hardening
(D-RING-1). If it then PASSES, Phase 2 runs on the hardened task.

## 7. PHASE 2 — the EP arms (only on RING-GATE-PASS; winning config + task frozen)

Reuses `v4.train_ep_n2` / `v4.score_ep_n2` / `v4.adjudicate_phase2` VERBATIM on the ring `psi` (they take
`psi`/`hvec` as arguments), with a ring-`psi` K-gradcheck mirroring `v4.gradcheck_k_n2`. Arms, budgets,
and bars are the v4 prereg §5 set unchanged: per-epoch re-standardized features (`max(sd,1e-3)` floor —
the pre-check A mandate), ridge-bounded mouth (`wd=1e-3`, `ep_grad_closed_flat`), `epochs=60`,
`mouth_inner=60`, nudge `λ=0.02`, `lr_k=0.15` with per-family trust region `0.02·‖·‖_F`, TRACK-FINAL
scoring.
- **(a) full** — certified two-settle EP on `{S,a}`. **(b) frozen** — reservoir, mouth only.
  **(c) shuffle** — nudge labels permuted, mouth on true labels. **(d) bptt** — cited from Phase 1.
  **(e) majority/pooled** — floor.
- **Pre-registered bars (3-seed means; floor=max(majority,pooled)):**
  **V4-RING-CONFIRMED**: `full ≥ floor+0.15` AND `full ≥ frozen+0.05` AND `full ≥ shuffle+0.05`, no LOO
  flip, full not collapsed (`pred_max>0.85` on ≥2/3 ⇒ COLLAPSED). If it lands: the FIRST evidence a
  resonance substrate acquires a transformer-taught competence through certified physics with the
  combination performed by the substrate's OWN group operation.
  **V4-RING-RESERVOIR-SUFFICIENT** / **V4-RING-PAIRING-INDEPENDENT** / **V4-RING-LEARNER-FAIL** exactly as
  v4 §5. A gated honest negative is first-class; no bar may change after this commit; no seed rerolls.

## 8. Gradchecks and self-tests (R6; before any statistic)

1. **torch/numpy settle parity** (`v4.parity_selftest`): `max|Δθ|<1e-8` both forms, else abort.
2. **Mouth closed form** (`v3.gradcheck_mouth_flux`): PROVEN-exact bars (cos>0.999, resid≤2e-4, null≤1e-12).
3. **Drive fidelity** (smoke + reported per seed): decode `v_k` from settled bank phases (logistic) —
   sanity that the ring code is delivered; not a gate.
4. **Ladder fidelity** (smoke): the accumulator recovers the label phase to argmax accuracy ≥0.99; the
   symmetric twist-settle fidelity reported (used only if ≥0.90).
5. **K-gradcheck AT CONFIG** (Phase 2 only, on PASS): EP contrast vs central FD, `cos≥0.5` per family
   (v4's direction-only gate); both fail ⇒ `V4-GRADCHECK-FAIL`, arms don't run.
6. Collapse/anti-triviality: `pooled_ok`, `feat_std>1e-6` asserted at smoke.

## 9. EP-legality table (the accounting the mandate requires)

| object | trained? | where | label |
|---|---|---|---|
| N1 couplings (frozen dense) | NO | N1 energy | instrument; no certificate |
| ring wire `ψ_k=2π w_k v_k/C` (per-site drive) | NO | per-site drive on N2 (`h·sin(θ−ψ)`) | LEGAL channel (Cancellation scope note; OVERLAY §6); built from ground-truth `v_k` = perfect-decoder IDEALIZATION, disclosed |
| N2 static `S_ij` (symmetric) | YES (EP; BPTT ceiling) | N2 energy | CERTIFIED slot (FiniteTempEP; T=0 envelope carried) |
| N2 content gains `a_ij`+gate (pairlocal) | a YES, β fixed | N2 energy | EP-LICENSED, DERIVED (CONTENT_K §1–2) |
| N2 laplacian normalization (if winner) | a YES, β fixed | N2 flow | NEAR-LEGAL, ~2% asymmetry, DISCLOSED |
| twisted-bond ladder / accumulator (diagnostic) | NO | fixed inter-site wire | LEGAL in FORM (symmetric twisted-XY / OVERLAY §6) but NOTHING learned — the combination is the fixed twist; labeled so |
| mouth (affine + ridge) | YES | readout | closed form PROVEN-exact; per-epoch re-fit (pre-check A) |
| BPTT (Phase 1) | — | control only | EXCLUDED-AS-ILLEGAL for claims; feasibility ceiling |

## 10. Outcomes pre-committed

- Every Phase-1 config row is reported whether or not it passes; grid order is the selection rule; no
  post-hoc config addition without a disclosed deviation note.
- `RING-GATE-FAIL-INFEASIBLE` across the grid ⇒ headline is the decisive negative *with the broken leg
  named*: the ring encoding delivers the operands as phases (drive side won) but a pairwise Kuramoto
  relaxation — random or learned — cannot ADD them (it computes a barycenter, provably ≠ the group sum);
  the sum is realizable ONLY as a fixed bond-twist/accumulator wire, so learning is never load-bearing for
  this task family in this substrate. The circle-group's operation (phasor multiplication) is NOT the
  operation Kuramoto's mean-field implements (phasor addition). Paradigm-native hope, precisely localized.
- `RING-GATE-FAIL-SATURATED` ⇒ the physics/encoding does it for free (paradigm-confirming) → §6 harden →
  re-gate; the hardened token is the headline.
- `RING-GATE-PASS` + any Phase-2 token ⇒ report the §7 arm table against the bars exactly.
- Dev tier throughout; smoke (machinery only, no gate statistics) before phase1; `--phase1` refuses
  without this file committed; checkpoint/resume per (config, seed) and (arm, seed). psutil watchdog
  (<6 GiB → `os._exit(1)`); long runs via `nohup ../../../.venv/bin/python -u` with foreground blocking
  polls only.

## 11. Files

- Prereg: `docs/LM_HELLO_V4_RINGGATE_PREREG_2026-07-20.md` (this file; §12 appended after runs).
- Rig: `experiments/lm_hello/lm_hello_v4_ringgate.py` (NEW; all prior lm_hello files read-only).
- Results: `experiments/lm_hello/lm_hello_v4_ringgate_results.json` (Phase 1 + diagnostics),
  `..._ringgate_phase2_results.json` (Phase 2, on PASS), `..._ringgate_smoke.json`; logs
  `ringgate_phase1.log` / `ringgate_phase2.log`; checkpoints `experiments/lm_hello/v4_ckpt/` (reused).
- Results doc: `docs/LM_HELLO_V4_RINGGATE_RESULTS_2026-07-20.md`.

## 12. DISCLOSED DEVIATION D-RING-2 (committed BEFORE the re-run statistics) — the settle-depth re-gate

**What fired.** Phase 1 = `RING-GATE-PASS` on R1 (bptt 0.907, room +0.557, LOO-robust, fidelity 1.00) —
overturning this prereg's own Claim-3 prediction: the ring code makes the combination BPTT-feasible where
v4's random projection did not. Phase 2's pre-registered R6 K-gradcheck AT the frozen R1 config
(`n2_settle=60`) then **FAILED both families** (cos_S 0.457, cos_a 0.434 < 0.5) → `V4-GRADCHECK-FAIL`,
arms did not run (prereg §8, exactly as pre-committed). **This token stands as the Phase-2-at-n60 outcome;
no bar is changed.**

**The committed localization (disclosed, non-gating; scratch diagnostic, numbers transcribed verbatim,
the v4 §3 precedent).** At the R1 config the strong `h2=4` ring drive leaves the `n_iter=60` settle deeply
under-converged (max|Δθ vs n=600| = 2.68 rad at n=60), violating FiniteTempEP's equilibrium premise. The
K-gradcheck cos is a pure function of settle convergence:
`n2_settle 60→0.457/0.434 · 150→0.477/0.256 · 300→0.834/0.845 (PASS) · 600→1.000/1.000 (EP EXACT)`.
At weaker drive `h2=1.5`, n=60 already gives 0.553/0.477 (converges faster). So the EP contrast IS the true
loss gradient at equilibrium (FiniteTempEP as proven); the frozen `n_iter=60` simply did not reach it.

**The single disclosed deviation (D-RING-2).** Re-run Phase 2 on the SAME frozen R1 config with the ONE
change `n2_settle: 60 → 400` (a settle-depth increase justified by the committed convergence diagnostic;
NOT a bar change). The R6 gradcheck is re-gated FIRST at n=400 and must PASS (cos≥0.5 per family) before any
arm runs — if it fails, `V4-RING-GRADCHECK-FAIL(deep)` and arms don't run. The §7 arm set and verdict bars
(`V4-RING-CONFIRMED` / RESERVOIR-SUFFICIENT / PAIRING-INDEPENDENT / LEARNER-FAIL) are UNCHANGED. Because
this is an instrument-change-AFTER-a-gate-fired (the AGENT.md anti-pattern), the re-run is DEVELOPMENT-TIER
and EXPLORATORY: it cannot self-supply a frozen verdict and requires the standing fresh FATAL-capable
referee + production packet (already this whole thread's requirement) before any freeze. `bptt` is re-cited
at n=400 as the ceiling for the same config.


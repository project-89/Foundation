## VERDICT: **REJECT** (the claimed `PASS` stands only on custody and arithmetic) — **2 Blockers / 7 Majors / 6 Minors**

Custody, determinism and arithmetic all reproduce. The science does not. The TNAL-3 primary disappears once the awake comparator gets the same orthogonalization the sleep arm gets. The TNAL-4 primary is a scaled copy of secondary S5, sitting on sub-tests whose results are fixed by construction. TNAL-1 and TNAL-2 beat their comparators, but the mechanisms named in their titles (pacemaker, strict-minimum potential, "N2 cycle") do no measurable work.

All probes were read-only, run with `python3 -I` on the locked code and the fresh seeds.

### What reproduces (clean)
- `--verify-lock`: **17/17**, selection hash `f12cf244…`, lock hash `0828b786…`. Commit `76ae24ad1` adds only the 4 fresh files; no locked file changed between `f253415cb` and HEAD.
- Re-evaluating seed 44630 live matches the stored row on every field. `python3` and `python3 -O` give identical output on 44630, a different seed from the runner's own parity seed (44611).
- An independent brute-force Wilcoxon over all 2^20 sign patterns matches all 10 stored p-values (1.907e-06). Holm (7.63e-06) and BH (1.91e-06) also match.
- `d446_body.py` contains no arm/regime branches, no argmax/argsort/sort and no `linalg`. `linalg` (eigh, qr, det) appears only in the comparator builder in `d446_vault.py`.

---

## BLOCKERS

**B1 — TNAL-3: the "sleep consolidation" win comes entirely from orthogonalization the comparator was denied.**
- `Sleep_OrthDenoise_Archive` applies `offline_sleep_orth_page_ns` (G⁻¹K) to each day's page (`d446_probes.py:878-882`).
- `AwakeOnlineMerge_EqualCap72` gets raw `world["k_mean"]` (`:1045-1048`). The comment at `:1032-1033` claims "zero handicap".
- **Probe:** I applied the same per-day G⁻¹K (same λ=0.04) to an awake flat 72-slot bank at the end of each day: no sleep, no archive, no hard routing. w_ctx was tuned on the dev seeds only (selected 1.10). Over 20 fresh seeds:
  - Sleep minus AwakeEndOfDayOrth = **+0.0022**, CI [−0.0000, +0.0045], W/T/L 10/5/5, exact p = 0.047.
  - Reported gap: +0.1053.
  - The same baseline with **no wire at all** (day context = mean of observed exposure contexts): +0.0019, W/T/L 11/7/2.
- The pre-registered gate `vsAwakeMerge ≥ 0.08` would fail by about 36×.
- No oracle is involved: routing uses `q_day`, which every arm sees, and `symbolic_fiber={"day": d}` is never read. The unfair advantage is the extra G⁻¹K Newton-Schulz pass itself.

**B2 — TNAL-4: the primary is S5/3, two of the three sub-tests are fixed by construction, and nothing is integrated.**
- **Primary = S5/3:** this holds to within 1e-12 on **19/20 seeds** (max deviation 0.0017). It is a rescaled duplicate that slips past the duplicate check, which tests `max|Δ| ≤ 1e-9` (`run_d446.py:327-344`).
- **4B-Z2 comparator is pure noise:** its only input is `er_overlap ~ U(0.75, 0.98)`, drawn independently of the label (`:1224`). Measured correlation with the label: 0.042. With `er_thresh` = 0.5 (`:1588`) it always predicts "same", so it scores exactly **0.500** on every seed. A plain `sign(<z_q, z_s>)` scores **1.000**, the same as the Z2 lohe arm.
- **4B-PoE leak is circular:** leakage is scored against `allowed_mask` (`:1417-1418`), the same mask the PoE arm multiplies by (`:1398`). Leak = 0 is guaranteed.
- **4C syntax is circular:** generation is masked by `interrog_step_4phase` (`:1529-1539`), and the regex scorer (`:1154`) encodes the same regular language. **Probe:** with a random garbage LM, 4-phase syntax accuracy is still **1.000**. The d440 ban scores 0 by construction.
- **No integration:** 4A, 4B and 4C use separate worlds with no shared state. The "unified score" is their arithmetic mean (`:1599-1605`).

---

## MAJORS

**M1 — TNAL-1 plants the answer, and the pacemaker, wire and two-register state are decorative.**
- `s0_obs = (W_win8ᵀ − W_los8ᵀ)g + 0.9·step1_term + noise` (`:272-277`). The generator encodes exactly the 8-step functional the main arm evaluates.
- **Probe (seeds 44611–44615):** a stateless closed form `(R̂_B R̂_A)⁴`, `(R̂_A R̂_B)⁴` via `np.linalg.matrix_power` reproduces the main arm **bit-identically** (0.9938 / 0.9812 / 1.0 / 1.0 / 1.0).
- Replacing `onset_gate` with `t == 0.0` is also bit-identical. A gate opening mid-roll would actually *zero* the state, because it commits `x_off = 0` (`d446_body.py:453-455`).
- Horizons K = 2/4/6 score 0.36–0.74, i.e. near chance on most seeds: only the exact planted horizon works.
- The Myopic null is genuinely tuned (18 combinations, not degenerate), but `deceptive_prob = 0.56` structurally caps it near 0.57.
- No self-inverse QᵀQ trick is present: the composition is forward, with ‖[T_A, T_B]‖ ≈ 9.6. That claim holds.

**M2 — TNAL-1: three of its five comparators are the same constant null, and S1 is the wire-kill vector.**
- AblateCtx, UndrivenSettle and WireFrozen are **exactly equal on 20/20 seeds**, and each equals P(b* = 0).
- S1 equals the `wire_kill_drop` vector on all 20 seeds, yet gate `tnal1_freeroll…` counts aDrop and wDrop as two pieces of evidence (`run_d446.py:472-475`).
- AblateCtx is a zero-multiply: `m_hat @ 0` gives a tie (`d446_probes.py:395-396`). It shows a goal is needed to score a goal, not that working context is carried.

**M3 — TNAL-2's mechanism is not what the rung's name claims.**
- **Potential:** 0/1600 perturbed RK4 relaxations ever leave their starting basin. The Hessian strict minimum does work only in the unit check, and arrival (`:640`) is equivalent to `s_cur == sg`.
- **Symbolic baseline:** a 16-entry transition table learned by nearest-basis decoding (no matrices, no MLP) recovers 16/16 transitions. Its closed-loop search scores 0.875 / 0.865 / **0.917** / **0.896** against main's 0.875 / 0.865 / 0.740 / 0.833.
- **CycleCut** is simply open-loop execution (`:617-624`) under a constructed 36% hop-0 actuator slip (`:635`). It is feedback-vs-no-feedback, not an "N2 cycle" ablation.

**M4 — TNAL-2: `AbelianCommutingWire_Null` is not the strongest commuting wire.**
- The trivial exactly-commuting pair (R̂_r, R̂_r³) averages **0.4495** against the null's 0.3375, winning on **16/20** seeds.
- The torus projection in `d446_vault.py:168-251` is a fixed heuristic (skew weights 0.5/0.37, fallback angles) and is never optimized, so S2 is inflated.

**M5 — TNAL-3: the S4 wire-causality test is a strawman.**
- Freezing the wire collapses all four day anchors onto c₀ (`:729-741`).
- **Probe:** with the wire frozen but anchors set to the per-day mean of the exposure contexts the arm already observed, Sleep scores **0.8914** (routing 1.000), against 0.8911 with the wire and 0.2319 for the frozen null (10 seeds).

**M6 — TNAL-4 comparators are under-tuned or have dead knobs.**
- **4A:** `euc_shrink` does nothing (0.5573 at shrink 0, 0.3, 0.6 and 0.9) and is fixed at 0 anyway (`:1579`). SPD-lohe equals textbook LDA, `sign(q·S_w⁻¹(m₁ − m₀))`, exactly (0.9531 = 0.9531).
- **4B:** the sentence gate's `n_samples = 4` is never tuned. On dev seeds 16 samples gives 0.891 against 0.666.
- **4C:** the bias grid jumps from 0.45 to 0.70 across a cliff. On dev seeds the skipped value 0.6 scores 0.371 against 0.3125 at the locked 0.45.

**M7 — Cross-cutting: no organ integration, and the "falsifiable" gates contain built-in quantities.**
- The four rungs run on disjoint worlds and RNG streams (`d446_probes.py:1915-1918`); no state passes between THOUGHT, N2, ARCHIVE and LANGUAGE.
- Several of the "8/8 strictly falsifiable" gates contain quantities guaranteed by construction: aDrop ≡ wDrop, the Z2 comparator fixed at 0.5, and 4C at 1.0.

---

## MINORS
1. **Tie bias:** `(1/√2)² = 0.5000000000000001 > 0.5`, so ties always pick branch 0 and `rng_tie` is never used in TNAL-1 (`d446_body.py:533`, `d446_probes.py:398-404`).
2. **Interiority on plateaus:** TNAL-2's λ = 10 counts as "interior" only because the first index wins a tie (10 / 50 / 400 all score 0.85625; `:1651-1668`). CycleCut inherits main's λ rather than its own optimum (gap 0.002).
3. **Byte "receipt" is a formula:** `key_bytes = slots·64·8` and `n_evictions = 0.0` are literals (`:956-957`, `:1020-1021`). Flat arms actually store 96 floats per slot (55,296 B). This does not favour sleep, but the check is a tautology.
4. **Saturated statistics:** all 10 tests sit at the 2/2^20 floor, so the exact-DP machinery adds no information beyond "20/20 wins".
5. **Pre-lock history:** code, dev run and lock are a single commit (07:38). Pre-lock iteration on the hard-coded `FRESH_SEEDS` cannot be ruled out.
6. **Readout framing:** `lohe_nway_compete` is a softmax of rms-rescaled drives plus a 0.5 threshold (`d446_body.py:497-503`), not a ranking-free physical process. The 72-way flat arms leave 0.6–1.9% of readouts unresolved (randomly reassigned), a small handicap.

---

## Per-rung scoping

| Rung | Genuinely earned | Overclaimed / refuted |
|---|---|---|
| **TNAL-1** | 8-step forward composition of learned non-Abelian R̂_A, R̂_B (no QᵀQ cancellation) keeps enough fidelity to evaluate a planted 8-step value functional (0.994). | "Pacemaker-gated free-roll thought" (bit-identical to stateless closed form and to a trivial gate); "working-context carry" (S1 is a zero-multiply equal to wire-kill); 3 of 5 nulls are one constant null. |
| **TNAL-2** | Closed-loop replanning with a correctly learned non-Abelian D4 model beats greedy, open-loop (under a constructed slip) and a heuristic commuting model. | Strict-minimum potential/Hessian doing dynamical work (0/1600); "N2 cycle" mechanism; "strongest commuting wire" (beaten 16/20); any advantage of SO(48) operators over a 16-entry symbolic table. |
| **TNAL-3** | S3 only: per-page ridge decorrelation G⁻¹K adds about +0.11 recall on overlapping keys at fixed 72 slots. No oracle metadata is used. | Sleep/offline advantage over equal-capacity awake memory: **refuted** (+0.0022 at parity). Active SO(64) wire causality: strawman (observed anchors give 0.8914). |
| **TNAL-4** | 4A only: LDA/SPD whitening beats an untuned nearest-centroid readout on anisotropic two-sense Gaussians (textbook). | 4B-Z2, 4B-leak and 4C syntax are built in by construction; the primary is S5/3; "integrated grounded language" is not demonstrated. |

**What a re-run needs** (new pre-registration on unseen seeds; the current fresh seeds are now spent):
- **TNAL-3:** add AwakeEndOfDayOrth and online-RLS (recursive least-squares) equal-capacity comparators.
- **TNAL-4:**
  - Give the Z2 comparator a polarity-blind readout of the same quaternions.
  - Tune the sentence gate's sample budget.
  - Score 4C on something other than the generator's own grammar.
  - Either share state across 4A/4B/4C or drop "integration".
- **TNAL-1:** add stateless closed-form, trivial-gate and shuffled-context controls, and fix the tie-break.
- **TNAL-2:** add the symbolic-table planner, commuting power-pair comparators and a potential-ablation (`s_cur == sg`) control, and rename CycleCut.

Note: plan mode asked for a plan file, but `Write` was disabled in this session, so this verdict is returned here only.

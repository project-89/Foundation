# EP VEHICLE VERDICT — the pre-registered run, adjudicated by the frozen rule (2026-07-04)

*Adjudicates the run launched against `EP_VEHICLE_PREREG_2026-07-04.md` (prereg committed BEFORE
the verdict at 4c68470 — the gate). The frozen 5-branch decision rule (prereg §8) is applied to
the 3-seed means verbatim; no metric was reinterpreted post-hoc. Results:
`experiments/ep_vehicle/ep_vehicle_results_verdict.json` (9740.8 s, seeds {42,43,44}).*

## VERDICT: BRANCH 4 — EP UNDERPERFORMS. Triage clears both suspects ⇒ per the frozen rule,
## **EP-on-the-recurrent-vehicle is REFUTED at this scale.** A pre-registered negative result.
## The mechanism is localized (carry ablation) and theory-consistent — see §3.

The frozen rule fired `branch: "4_EP_UNDERPERFORMS"`, **stable across all three leave-one-out
subsets** (removing any single seed does not flip it). The core equilibrium theorem is
simultaneously **confirmed** (§2). This is exactly the outcome the apparatus was built to report
faithfully: the theorem holds, the practical bet does not, and we now know *where* it fails.

---

## 1. The numbers (3-seed means, frozen metrics)

| metric | EP | BPTT (oracle) | zeroth-order |
|---|---|---|---|
| final held-out next-token acc | **0.637** | **0.720** | 0.205 |
| descent fraction (train) | 0.571 | 0.625 | 0.146 |

Chance ladder: next-token floor ≈ 0.083, category ceiling 0.25. **Gate V PASSES** (BPTT 0.720 ≫
0.35): the vehicle is informative — both EP and BPTT learn real structure far above chance.

**The ordering's second half HOLDS decisively:** EP (0.637) ≫ zeroth-order (0.205); acc_EP − acc_zo
= 0.432 ≫ 0.10 and D_zo = 0.146 ≤ 0.5·D_EP. EP is a genuine gradient method, not a dressed-up
random search. **The first half is REFUTED:** EP < BPTT − 0.05 on all three seeds (gaps +0.102,
+0.085, +0.063; each ≫ 5× the 3-seed sem of ~0.006), so the pre-registered "EP ≈ BPTT" fails.

## 2. Triage (prereg §8 branch-4 protocol: check N* and β BEFORE pronouncing) — both HELD

**N\* (settling depth) HELD, and tracked the basin.** The mid-training re-cert (epoch 11) found the
clamped Hessian had SOFTENED (μ_min dropped ~2–2.5×) and **raised the required depth accordingly —
and the EP arm adopted it**: seed 42 491→1097, seed 43 1069→**2728**, seed 44 1521→1798. At those
raised depths the truncation error stayed **< 0.001** (budget 0.05) — the certificate held
throughout. Settling depth was not the culprit; the rig self-certified its own accuracy knob, live.

**β HELD.** β = 0.003 is the amended clean-continuation value (prereg amendment A1, pre-freeze:
β = 0.1 branch-hops on this vehicle; β = 0.003 gives clean O(β²) continuation). No evidence β was
mis-set.

Both suspects cleared ⇒ the frozen rule's branch-4 conclusion applies verbatim:
**"EP-on-recurrent-vehicle is refuted at this scale — a result, recorded in the ledger."** Scope, as
pre-registered: this vehicle, P = 468, this 12-token grammar, 25 epochs, T = 0. Not language, not
the engine.

## 3. Mechanism — CONFIRMED theorem + carry-localized deficit

**The equilibrium theorem is empirically CONFIRMED.** `cos(ĝ_EP_settled, ĝ_implicit) = 1.0000000` to
ten digits on ALL three seeds: at the settled state, the EP two-phase contrast **equals the exact
gradient**. FiniteTempEP is not in question — EP computes the right equilibrium gradient. The
underperformance is therefore NOT a gradient-correctness failure.

**The deficit is the RECURRENT CARRY — the robust signal (carry ablation).** Resetting the carried
state to the fixed init every window (killing the recurrence) closes most of the gap:

| | with carry | carry reset each window |
|---|---|---|
| EP | 0.637 | 0.663 (Δ **+0.026**) |
| BPTT | 0.720 | 0.691 (Δ **−0.029**) |
| gap (BPTT − EP) | **0.083** | **0.028** |

Two-thirds of EP's deficit lives in the recurrent carry. BPTT *loses* from the reset (−0.029) while
EP *gains* (+0.026): BPTT's advantage is precisely its exact **backprop-through-time** on the carried
state — the cross-window temporal credit assignment — which EP's local equilibrium estimator does
not capture. The residual within-block gap (0.028, ~4 sem) is consistent with the O(β²) finite-nudge
bias on the within-block gradient, caught between branch-hopping (β too large) and the deep-mode
signal floor (β too small).

*(The per-epoch `cos(ĝ_EP, ĝ_BPTT)` diagnostic was SEED-INCONSISTENT — final-epoch values 0.236 /
1.000 / −0.004 across seeds — and is reported as inconclusive; the carry ablation, not the alignment
probe, is the load-bearing mechanism evidence.)*

**Theory reconciliation.** EP is proven for the static clamped EQUILIBRIUM (FiniteTempEP: ∂_K⟨L⟩ at
fixed clamp). The recurrent carry couples successive settles across block boundaries — a temporal
dependency OUTSIDE the equilibrium theorem, in the QS/adiabatic frontier (`ADIABATIC_SPEEDLIMIT`'s
named QS hypothesis: "each settle is at fixed clamp" holds *within* a block; the carry links
*between* blocks). EP nails the within-block equilibrium gradient and misses the between-block carry
gradient; BPTT-through-time gets both.

## 4. The tension this exposes (the real, newly-sharpened frontier)

Gap-1(b) **forced** the recurrent vehicle: symmetric coupling must live on internal oscillators with
tokens streamed as causal drive (not a position lattice — that rebuilds the exp96 leak), and the
carried state IS the streaming/memory mechanism. But EP's equilibrium validity is exactly what the
recurrence's temporal credit falls outside of. **The architecture EP needs for VALIDITY (symmetric,
non-leaking ⇒ recurrent) is one whose LEARNING signal (temporal credit through the carry) EP's
equilibrium gradient does not fully deliver.** This is not a bug in the run; it is a genuine
structural finding about equilibrium-EP on streaming substrates.

## 5. What the next prereg tests (options, not yet chosen)

- **(a) Isolate the recurrence — cleanest, do first.** A single-block / carry-detached vehicle (no
  cross-window temporal credit). Prediction from the carry ablation: EP ≈ BPTT there (0.663 vs 0.691,
  within a few sem). If confirmed, the finding is cleanly "equilibrium-EP matches backprop WHEN there
  is no temporal credit; the recurrent carry is the entire gap."
- **(b) Temporal-EP extension.** Nudge the carry-OUT as well and propagate the two-phase contrast
  across block boundaries (an EP analogue of BPTT-through-time / RTRL). Whether EP admits a clean
  temporal generalization on this substrate is itself an open theory question.
- **(c) Eligibility-trace hybrid.** EP within block + a trace mechanism for cross-block credit.

**Consequence for the adopted sequence (ledger App. B step 3):** the engine port must NOT proceed as
a naive "EP matches backprop" bet. The equilibrium gradient is confirmed; the recurrent temporal
credit is not. Resolve the carry question (option a first) before committing engine effort.

## 6. What is NOT claimed

Not a refutation of FiniteTempEP (confirmed, cos = 1.0). Not a claim about language or the engine
(toy, P = 468, one grammar, T = 0). Not a win for zeroth-order (crushed). Not softened: the frozen
branch-4 call — EP-on-recurrent-vehicle refuted at this scale — stands as recorded; §3–§5 explain and
direct it, they do not relabel it.

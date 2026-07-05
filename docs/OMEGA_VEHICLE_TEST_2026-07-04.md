# THE OMEGA-RESTORED VEHICLE TEST — does putting ω back open a harmonic-sector memory? (2026-07-04)

*Numerical adjudication of the harmonic-sector reframing (`HARMONIC_SECTOR_FRONTIER_2026-07-04.md`
§8, predictions a–d) against the FROZEN pre-registration (`OMEGA_VEHICLE_PREREG_2026-07-04.md` §3,
git-committed `62841d3` BEFORE launch — gate cleared). Rig: `experiments/ep_vehicle/omega_vehicle_test.py`
(imports the FROZEN `ep_vehicle.py` physics + mirrors `bridge_test.py` carry-map / oracle / JVP
machinery; neither frozen file was modified). Results: `experiments/ep_vehicle/omega_vehicle_results.json`
(3 seeds {42,43,44} × 3 anchors {0.25,0.05,0} × 7 σ_ω {0,0.1,0.25,0.5,1.0,1.5,3.0} = 63 cells, T=0
deterministic, 183.7 s). Exploratory best-shot: `omega_vehicle_explore.json`.*

**Label discipline** (`OMEGA_VEHICLE_PREREG` §0): DERIVED-STANDARD / DERIVED / EMPIRICAL / EXPLORATORY /
CONJECTURAL. Never round up. A NULL is a result. **ω ≠ 0 breaks the E1/FiniteTempEP gradient premises
(`EP_KURAMOTO_2026-07-02.md` §2.3e), so the kernel no-backprop guarantees do NOT transfer — every (a)–(c)
number here is EMPIRICAL on the OTHER sector.** The SAME-WORD GUARD (§3.5) is PARAMOUNT — we were burned
twice (the bridge "holonomy" was backprop; the skyrmion was energetic) and the guard is what stops a third.

---

## VERDICT (verbatim from the frozen rule)

> **PARTIAL** — restoring ω opens the other (non-equilibrium) sector this substrate had clamped away,
> **but that sector is CHAOTIC DRIFT, not the pre-registered clean phase-locked limit cycle.** The
> reframing's **DIAGNOSIS holds** (an ω ≠ 0 sector exists: a sustained current, a broken E1-null); its
> central **POSITIVE claim — a durable-continuous-topological marginal circulation (harmonic memory) — is
> REFUTED here.**
> - **(a)** 0 of 31 near-unit-eigenvalue cells clear the PARAMOUNT same-word guard. Every near-unit modulus
>   is a chaotic Lyapunov explosion (window M_a up to 3×10³⁹; monodromy modulus ≥ 1.15) or, in the single
>   best case, a weakly-unstable mode contaminated by the ω = 0 gradient soft mode (|cos(v_lead,u_soft)| =
>   0.47 > 0.3) — never a symmetry-pinned Floquet-1 mode.
> - **(b)** ω ≠ 0 sustains a live current (‖θ̇_int‖: 4×10⁻¹⁵ → 2.4; collapses to 0 at ω = 0) but
>   perturbations GROW (positive Lyapunov, along-cycle separation ×5000 over the horizon), so there is **no
>   barrier-free MARGINAL persistence** — the motion is chaotic, not a durable neutral phase.
> - **(c)** ‖cross‖/‖diag‖ rises from the ω = 0 E1-null (median 6.9×10⁻¹⁴) but EXPLODES chaotically (up to
>   6×10¹⁰⁹), **not a smooth learnable channel**; the forward-eligibility read is NULL (cos median 0.029).
> - **(d)** the literal NULL-falsifier does not fire only because ω ≠ 0 verifiably changes the sector — but
>   **no harmonic MEMORY was found.**
>
> The Adler racetrack band [a, K_eff] ≈ [0.25, 1.5] does NOT exist on dense random spin-glass W with
> clamp + anchor pinning: the depinning goes **PINNED → CHAOS, skipping the clean racetrack** — robust
> across 3 seeds × 3 anchors AND the internal-only-ω best-shot probe.

This is a **NEGATIVE for the harmonic-MEMORY hypothesis** and a **PASS for the reframing's diagnosis
only**: ω = 0 really was a clamped equilibrium reduction, and its other half is real but turns out to be
**chaotic**, not oscillatory-orderly. Per-layer verdict lines:

- **DIAGNOSIS CONFIRMED (DERIVED + EMPIRICAL)** — the ω = 0 vehicle is a fixed-point (equilibrium) sector:
  for σ_ω ≤ 0.25 every one of 27 cells is PINNED (θ̇ = 4×10⁻¹⁵, ‖cross‖/‖diag‖ = 1×10⁻¹⁶ — reproduces
  `BRIDGE_TEST`'s E1-null). Restoring ω opens a NESS sector: sustained current + broken E1-null. The
  clamp deleted a real half of the physics.
- **POSITIVE CLAIM REFUTED (EMPIRICAL)** — that other half is **not** a stable limit cycle carrying a
  marginal circulation. It is spin-glass chaos. No Floquet-1 marginal mode survives the guard.
- **GUARD DID ITS JOB (the discipline that matters)** — 31 cells presented a "near-unit eigenvalue"
  (M_a ≥ 0.98); the guard voided all 31 as chaotic / gradient-impostor. Had the guard been skipped, this
  would read as an (a)-PASS — the exact same-word trap.

---

## 1. The rig — what was modified (and what was NOT)

Reused **verbatim** from the FROZEN `ep_vehicle.py`: `grad_theta` (:163), `hess_vec` (:210), `step_of`
(:158), `hessian_free` (:196), `make_weights` (:150), `init_state`, the phase codes, the grammar stream.
The **only** dynamical change (prereg §3.0), all inside `omega_vehicle_test.py`:

    (star)   theta <- theta - step*(g - omega)   on free coords     [omega added to the drift]
             g[INT] anchor re-tuned 0.25 -> a_int  (a_out = 0.25 fixed)

ω is a CONSTANT drift, so it drops out of the linearization (`dg_eff/dθ = H_FF`, ω-independent) — the
carry-map Jacobian, the BPTT co-state, and the JVP are the same operators as `bridge_test.py`, with the
anchor re-tuned. `omega_i ~ N(0, σ_ω²)` on the free coords, frozen sub-seed. Classification (PINNED /
LOCKED / DRIFT) is read from the settled per-oscillator mean frequency, not fit.

**The ω = 0, a_int = 0.25 cell reproduces the baseline** (`BRIDGE_TEST` / `EP_VEHICLE_VERDICT`): M_a =
7.5×10⁻³⁵, ‖cross‖/‖diag‖ = 1.5×10⁻⁸ (over-converged past the prereg's stated 6×10⁻⁶ because L_win = 8000
> N* — the correct same-rig baseline per honest gap §3).

## 2. The Adler transition that DIDN'T happen — PINNED → chaos, no racetrack

Regime distribution over the 9 cells (3 seeds × 3 anchors) at each σ_ω:

| σ_ω | 0 | 0.1 | 0.25 | 0.5 | 1.0 | 1.5 | 3.0 |
|---|---|---|---|---|---|---|---|
| PINNED | 9 | 9 | 9 | 1 | 0 | 0 | 0 |
| "LOCKED"\* | 0 | 0 | 0 | 4 | 3 | 0 | 0 |
| DRIFT | 0 | 0 | 0 | 4 | 6 | 9 | 9 |

\* The σ_ω = 0.5–1.0 "LOCKED" labels are **incoherent partial states** (std(Ω_int) ≈ 0.09–0.44 ≫
mean(Ω_int) ≈ 0.01–0.05 — no common rotation) with window M_a = 15–4×10¹¹ (Lyapunov-exploding), NOT
clean racetracks. **Every one fails the guard.** [DERIVED-STANDARD read: the prereg's mean-field band
[a, K_eff] ≈ [0.25, 1.5] assumes clean Kuramoto locking; dense random symmetric W with a strong static
pinning field from the 8 clamped inputs + 8 anchored outputs (effective ~1.2, ≫ the bare anchor a = 0.25)
is spin-glass-like — the internal cluster stays PINNED until σ_ω overtakes the pinning, at which point it
is already past its own internal-coupling scale and goes straight to CHAOS. Honest gap §2 realized: the
band is not smeared, it is absent.]

## 3. (a) CARRY-MAP near-unit eigenvalue → guard-VOID on all 31 candidates

M_a (mean |λ_lead| of the full-window carry-map Jacobian) vs σ_ω, seed 42, a_int = 0:

| σ_ω | 0 | 0.1 | 0.25 | 0.5 | 1.0 | 1.5 | 3.0 |
|---|---|---|---|---|---|---|---|
| M_a | 7×10⁻⁴⁰ | ~0 | ~0 | 0.074 | **1.8×10⁶** | **1.3×10²⁶** | **1.5×10²³** |

At ω = 0 the settle converges → Φ → 0 (E1-null, M_a ~ 10⁻³⁵–10⁻⁴⁰). At σ_ω ≥ 1.0 the window map does not
saturate near 1 — **it explodes** (positive top Lyapunov exponent), the signature of chaos, not a marginal
mode. The literal prereg threshold "M_a ≥ 0.98" fires on 31 cells; the PARAMOUNT guard (§3.5) then
adjudicates each:

| guard prong | requirement | result across 31 cells |
|---|---|---|
| **1 modulus-1 precision** | \|1 − \|λ_lead\|\| ≤ 1×10⁻³ on the one-period MONODROMY, stable in σ_ω/W | **0 pass**; best = 2.5×10⁻³ (monodromy modulus 1.0025, still unstable), typical 10⁰–10³⁸ |
| **2 rotational alignment** | cos(v_lead, f(θ*)) ≥ 0.9 AND \|cos(v_lead, u_soft)\| ≤ 0.3 | **1 pass** (seed42 σ1.0 a0.25: cf 0.93, cu 0.05) — but its prong 1 fails (modulus 1.15) |
| **3 NESS current (literal)** | ‖P_ker∂ J*‖/‖J*‖ ≥ 0.3 at ω≠0 AND collapses at ω=0 | **0 pass** — dimension-confounded (see §6); the velocity NESS check passes but that is chaos, not a marginal current |

**The two closest candidates fail complementarily** (the guard's whole point):

- `seed43_σ1.0_a0.0`: monodromy modulus 1.0025 (prong 1 off by 2.5×10⁻³ — near-miss), cos(v_lead,f) = 0.99
  (aligned with the flow) — **BUT** |cos(v_lead,u_soft)| = 0.47 (prong 2 fail: the mode is *half the ω = 0
  gradient soft mode*), and its window M_a = 5041 (it expands over the window). = a **slow-gradient /
  weak-instability impostor**, exactly what the guard names.
- `seed42_σ1.0_a0.25`: cos(v_lead,f) = 0.93, |cos(v_lead,u_soft)| = 0.05 (prong 2 clean) — **BUT** monodromy
  modulus = 1.15 (prong 1 fail: an *expanding* mode, not marginal), window M_a = 1.6×10⁴. = a **chaotic
  instability aligned with the flow**, not a Floquet-1 mode.

Nothing is simultaneously (modulus 1) AND (rotational, not gradient). **(a) does not confirm a marginal
circulation — the near-unit eigenvalues are guard-voided impostors.** [EMPIRICAL]

## 4. (b) BARRIER-FREE PERSISTENCE → live current YES, marginal persistence NO

**T = 0 primary (live-vs-frozen), CLEAN and POSITIVE.** Sustained internal velocity ‖θ̇_int‖ (the NESS
current, `live_vs_frozen`), seed 42, a_int = 0:

| σ_ω | 0 | 0.1 | 0.25 | 0.5 | 1.0 | 1.5 | 3.0 |
|---|---|---|---|---|---|---|---|
| ‖θ̇_int‖ | 4×10⁻¹⁵ | 4×10⁻¹⁵ | 4×10⁻¹⁵ | 0.095 | 0.60 | 1.48 | 2.37 |

A sharp threshold at σ_ω ≈ a = 0.25 (the single-oscillator Adler unpinning, §1.3 of the prereg): below it
θ̇ = machine-zero (a frozen fixed point, the equilibrium/no-current side); above it a persistent current
that GROWS with drive. **The equilibrium-no-current discriminator (prereg §2.6) fires exactly as
predicted.** [EMPIRICAL — clean]

**BUT the persistence is chaotic, not marginal.** On the "LOCKED"-labeled cells the along-cycle
perturbation does not persist neutrally — it **grows** (`marginal_persistence`): e.g. `seed42_σ1.0_a0.0`
along-cycle separation goes 1.0×10⁻³ → 5.24 over the horizon (×5000, decay-rate γ = −2.7×10⁻³ < 0 =
growth); the transverse perturbation grows too. A Floquet-1 marginal mode would hold at γ ≈ 0 with
transverse γ > 0. **There is no barrier-free MARGINAL memory — the "durable" coordinate is a positive-
Lyapunov chaotic direction, which is durable in the useless sense (it forgets by diverging, not by
settling).** [EMPIRICAL]

The full Kramers-vs-drive partial-correlation battery (prereg §3.2) is **moot**: it presupposes a stable
cycle whose persistence one can separate from a barrier; with no stable cycle there is no τ_mem to
regress. Reported honestly as not-applicable, not forced.

## 5. (c) SMOOTH LOCAL CREDIT → magnitude rises but EXPLODES; local read NULL

‖cross‖/‖diag‖ (oracle BPTT) and the forward-eligibility cos (c2), seed 42, a_int = 0:

| σ_ω | 0 | 0.1 | 0.25 | 0.5 | 1.0 | 1.5 | 3.0 |
|---|---|---|---|---|---|---|---|
| ‖cross‖/‖diag‖ | 1.2×10⁻¹⁶ | 1.1×10⁻¹⁶ | 5.2×10⁻¹³ | **0.32** | **5.0×10⁴⁶** | **6.2×10¹⁰⁹** | 3.1×10⁹⁹ |
| ‖Φ‖ (carry) | 3×10⁻³⁸ | 2×10⁻³⁵ | 2×10⁻²⁸ | 3.19 | 5×10¹¹ | 3×10³⁰ | 4×10¹⁹ |
| c2 cos(fwd-elig, oracle-cross) | −0.004 | −0.011 | 0.30 | −0.74 | −1.0 | +1.0 | −1.0 |

- **c1 magnitude:** the E1-null IS broken (‖Φ‖ jumps from 10⁻²⁸ to O(1) at σ_ω = 0.5; ‖cross‖/‖diag‖ from
  10⁻¹⁶ to 0.32). **But this is not the smooth channel the reframing hoped for** — at σ_ω ≥ 1.0 the BPTT
  co-state through a chaotic settle DIVERGES (‖cross‖/‖diag‖ = 10⁴⁶–10¹⁰⁹), the classic exploding-gradient
  pathology of backprop-through-chaos, not learnable credit. The prereg's PASS band "≥ 10⁻²" is met only
  in the transition/chaos, where the number is meaningless.
- **c2 local readability (the real prize): NULL.** Median over LOCKED cells = 0.029 (below the 0.1 NULL
  threshold). Where |c2| → 1 (σ_ω ≥ 1.5) it is the **chaos-collapse artifact** — both the forward
  eligibility and the oracle cross project onto the single dominant Lyapunov direction, so they (anti)align
  trivially (±1) while carrying no distributed credit. **The forward, local, no-adjoint read does NOT
  recover the cross gradient.** [EMPIRICAL]

## 6. The same-word guard's own honest caveat — prong 3 (literal) is dimension-confounded

Prong 3 as literally written (‖P_ker∂ J*‖/‖J*‖ ≥ 0.3 at ω ≠ 0, collapses at ω = 0) **cannot discriminate
on this substrate, for a graph-theoretic reason we report rather than paper over:** the free-oscillator
subgraph is near-complete, so the cycle space (β₁ = 105 on internal K₁₆) dominates the edge count (120) by
dimension — the divergence-free fraction of ANY bond current is ≈ 0.93, at both ω = 0 (df_off = 0.97) and
ω ≠ 0 (df_on = 0.93–0.99). It never collapses because it is measuring dimensionality, not a NESS. The
operative NESS discriminator is therefore the **sustained state velocity θ̇** (`ness_velocity`), which
does collapse cleanly (4×10⁻¹⁵ at ω = 0 vs 0.16–3.3 at ω ≠ 0). **This does not rescue any cell** — the
velocity-NESS passes on all 31, precisely because all 31 have sustained CHAOTIC motion; it is prongs 1 & 2
(modulus-1 + rotational-not-gradient) that every cell fails. Recorded, not relabeled: the guard's *literal*
prong 3 is uninformative here; its verdict is unchanged (0 cleared) and driven by prongs 1 & 2.

## 7. Robustness — the NULL is not an artifact of ω-placement (EXPLORATORY, beyond-prereg)

To rule out "the prereg put ω in the wrong place," an explicitly-beyond-prereg best-shot probe
(`omega_vehicle_explore.json`): ω on the **16 internal only**, a_int = 0, outputs pinned by anchor — the
clean K₁₆ rig the prereg §2.1 names (currents entirely off the pinned outputs, β₁ = 105). Result (seeds
42, 43):

| σ_ω | 0.3 | 0.5 | 0.8 | 1.2 | 2.0 |
|---|---|---|---|---|---|
| regime | PINNED | DRIFT/LOCKED\* | DRIFT | DRIFT (chaos) | DRIFT (chaos) |
| M_a | ~0 | 0.25–0.78 | 0.30–10² | 10⁶–10²² | 10⁷–10²¹ |

**ANY guard-cleared marginal circulation: False. ANY clean coherent LOCKED cell: False** (the one
"LOCKED" label has M_a = 0.25 — contracting, not marginal — and std ≫ mean). Same PINNED → chaos, no
racetrack. **The absence of a clean phase-locked limit cycle is a property of the substrate (dense random
spin-glass W + clamp/anchor pinning), not of where ω was injected.** [EXPLORATORY]

## 8. What is NOT claimed (honest scope)

- **Not a refutation of the harmonic-sector MATH.** Hodge (β₁ = 253 loop capacity on K₂₄) and Floquet
  (multiplier-1 tangent *if a stable cycle exists*) are correct textbook theory (`OMEGA_VEHICLE_PREREG`
  §2, §5). The test's finding is that **no stable cycle exists on THIS substrate** for ω to make marginal
  — the antecedent of the Floquet theorem is not met. On a substrate engineered to phase-lock (weak,
  structured, low-frustration W; no strong static pinning) the harmonic memory could still be real. That
  is CONJECTURAL and untested.
- **Not a warm-substrate (T > 0) test.** The T = 0 live-vs-frozen primary fired; the Kramers/Arrhenius
  ARM-T slot stays EMPTY (no pre-launch amendment was made). No finite-T claim.
- **Not a claim that ω = 0 is "wrong."** The clean kernel (E1, FiniteTempEP, ascent law) is the tractable
  gradient half and is CONFIRMED as the equilibrium sector here. The reframing's diagnosis — that this is a
  *half*, and the other half is non-equilibrium — is CORROBORATED. Its hope that the other half is
  *orderly* (a racetrack) is what failed: on this vehicle the other half is *chaotic*.
- **Usefulness is downstream and UNCLAIMED** — since (a)–(c) did not pass, the door (`HARMONIC_SECTOR` §8)
  did not open. Reservoir-computing on the harmonic circulation, learnable phase memory: untested,
  unentailed, CONJECTURAL.

## 9. Honest gaps carried forward

1. **Capacity vs realized (moot here).** β₁ = 253 is the loop CAPACITY; the realized sustained-current
   dimension was going to be the rank of the clean modulus-1 modes — there are **zero** clean modes, so the
   realized dimension is 0 (all motion is chaotic, full-rank Lyapunov spectrum, no marginal subspace).
2. **The band is absent, not measured.** The prereg listed the racetrack band as EMPIRICAL; the empirical
   answer is that no coherent locked band exists between PINNED and CHAOS on dense random W. A structured-W
   substrate is a separate experiment.
3. **Anchor surgery.** a_int ∈ {0.25, 0.05, 0} changes the dynamical system; comparisons are same-rig
   (the σ_ω = 0 cell at each a_int is that row's baseline). All three anchor rows give the same PINNED →
   chaos outcome — the result is anchor-robust.
4. **Prong-3 literal is dimension-confounded (§6)** — reported, not silently substituted; the guard's
   verdict is driven by prongs 1 & 2 and is unaffected.
5. **Chaos may hide a slow torus.** Positive-Lyapunov "DRIFT" could in principle contain a slow
   quasiperiodic torus the finite horizon missed; the guard's monodromy-modulus and rotational-alignment
   prongs are the safeguard, and they fail cleanly (not marginally), so this is unlikely but not excluded.
6. **T = 0 only** — the sharpest Kramers separation is at T > 0 (ARM-T, empty). No post-hoc T.

---

## Status ledger

| claim | label |
|---|---|
| ω = 0 sector is a PINNED equilibrium (E1-null): σ_ω ≤ 0.25 all PINNED, θ̇ ≈ 4e-15, ‖cross‖/‖diag‖ ≈ 1e-16 | EMPIRICAL (reproduces `BRIDGE_TEST`) |
| restoring ω opens a non-equilibrium sector (sustained current + broken E1-null) | EMPIRICAL (diagnosis confirmed) |
| that sector is CHAOTIC DRIFT, not a clean phase-locked limit cycle (PINNED → chaos, no racetrack) | EMPIRICAL (3 seeds × 3 anchors + internal-only probe) |
| (a) 0/31 near-unit-eigenvalue cells clear the same-word guard (all chaotic/gradient impostors) | EMPIRICAL |
| (b) live current YES (θ̇ collapses at ω=0); barrier-free MARGINAL persistence NO (positive Lyapunov) | EMPIRICAL |
| (c) ‖cross‖/‖diag‖ rises but EXPLODES (exploding-gradient chaos); forward-eligibility cos NULL (0.029) | EMPIRICAL |
| (d) literal NULL-falsifier does not fire (ω≠0 does change the sector) → frozen verdict PARTIAL | FROZEN RULE |
| harmonic-sector MATH (Hodge β₁, Floquet-1) correct; antecedent (stable cycle) unmet on THIS W | DERIVED-STANDARD + EMPIRICAL |
| harmonic memory real on a lock-friendly substrate; usefulness/learnability | CONJECTURAL (untested) |

*Deterministic; bit-identical on rerun. The prereg (`OMEGA_VEHICLE_PREREG_2026-07-04.md` §1–3) was frozen
and git-committed (`62841d3`) before this run; §3.5 thresholds and the both-way falsifiers were applied as
written; AMBIGUOUS/near-miss cells were reported loudly, never relabeled.*

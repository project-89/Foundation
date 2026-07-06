# Part 5 — Memory, criticality, and the third kind of memory

> **Shared notation.** Phases `θ_i` on the circle; coupling `K_ij` (learned, symmetric); noise
> `D` (the program temperature: `β = K/D`, LT-18); `K_BKT = 2/π ≈ 0.6366` (program units);
> `τ* = R₀(K_BKT) = 0.30320246`; `R₀(K) = I₁(K)/I₀(K)` (von Mises mean resultant); order parameter
> `r`; capital `Ĉ = I_φ · ρ`; the Kuramoto/XY energy `H = −Σ K_ij cos(θ_i − θ_j)`; EP nudge strength
> `β_n` (symmetric ±); Fiedler value `λ₂`; QLRO = the critical quasi-long-range-ordered phase.
>
> **Tier vocabulary (on every claim).** PROVEN-KERNEL (Lean, blessed-three axioms) · PROVEN-PAPER
> (rigorous derivation, pinned citations) · MEASURED (frozen-token verdict, cite the commit) ·
> DERIVED (from proven pieces) · CARRIED (standard physics imported, named) · HYPOTHESIS · REFUTED
> (cite the frozen FAIL) · IN-FLIGHT (gate commit cited).

---

## 5.1 Three registers of memory

A living mind that never stops running has to keep three different things. It keeps its **synapses** —
the coupling field `K_ij`, split into a slowly-crystallizing `K_slow` and a fast working `K_fast`
(LT-21; `DRIVE_SYSTEM.md §2.2`). It keeps its **activations** — the instantaneous phases `θ_i(t)`
carried in the drift. And, less obviously, it keeps a third thing that is neither a weight nor an
activation: **the shape of the medium's own memory of its past**, encoded in the autocorrelation
kernel `C(t)` of the running substrate. Where the two familiar registers store *what* was learned and
*what* is being computed right now, the third register stores *how long the substrate remembers at
all* — and that is a property not of any parameter but of **which phase of matter the coupling sits
in**.

This part establishes the central claim of the memory sector: **the critical (QLRO) phase carries a
power-law memory that no exponentially-forgetting phase can have**, that this "third kind of memory"
is a genuine phase-of-matter statement rather than a tuned timescale, and — with equal weight — where
the claim is honestly bounded. The reference chain is `EDGE_MEMORY_V2_VERDICT_2026-07-05.md` (the
measured verdict), `TMEM_CAPACITY_2026-07-05.md` (the capacity theorem that explains it), and the
`critical_carry` and capacity-audit experiments that fence the claim in.

---

## 5.2 The measured verdict: algebraic memory in a critical phase [MEASURED]

The decisive measurement is `EDGE_MEMORY_V2_VERDICT_2026-07-05.md`, **Column A: CONFIRMED**. The rig
runs a finite-`D` 2D-XY lattice across a `β`-sweep, freezes the two-time phase autocorrelation
`C(t) = ⟨cos(θ_i(t)−θ_i(0))⟩`, and fits its decay. The prereg was frozen at commit **`20039d7`
before launch**; the run passed a bidirectional G2 calibration battery at start (the same battery
that reproduces the v1 false-negative under the old estimator — `α = 0.04 → drift 0.52` biased vs
`0.02` unbiased — certifying the instrument can *both* see ground-truth power and reject spin-glass
decoys); results are `edge_memory_v2_results.json`, scored on the pre-committed adjudication split.

The result is a **three-phase memory fingerprint** in the autocorrelation kernel, read live from the
frozen JSON (`TMEM_CAPACITY_2026-07-05.md §5.2`):

| regime | `β = K/D` | measured `α` (3 seeds) | horizon exponent `1−α` | 1/e memory time `τ_e` |
|---|---|---|---|---|
| **disordered / BULK** | `≤ 0.80` | `1.5 – 2.8` (steep) | — | `0.5 – 2` (fast exponential) |
| marginal-unresolved | `1.00` | `0.273` | `0.727` | `16.6` |
| **critical / QLRO** | **`1.12`** | **`0.127`** | **`0.873`** | **`146`** |
| **critical / QLRO** | **`1.30`** | **`0.088`** | **`0.912`** | **`1029`** |
| **critical / QLRO** | **`1.60`** | **`0.060`** | **`0.940`** | **`≥ 2000` (censored)** |
| ordered | `2.00` | `0.047` | `0.953` | `~1757` |
| ordered | `3.00` | `0.028` | `0.972` | `≥ 2000` (censored) |

The load-bearing fact is the **contiguous power-marginal plateau at `β ∈ {1.12, 1.30, 1.60+}`, 3/3
seeds** — at and above the lattice's own transition. In the bulk the kernel forgets exponentially in a
few time units; in the critical window it forgets *algebraically*, and the empirical `τ_e` explodes
from `O(1)` to `146 → 1029 → ≥2000` (censored at the record length). This is the third kind of memory,
measured on external physics with a bidirectionally-calibrated instrument.

**The consequence, stated as the arc's answer.** A recurring worry across this program was a supposed
law that *durable* memory and *differentiable* (smoothly learnable) memory trade off — that you cannot
have a long, slow, still-learnable memory. The verdict refutes this: **the durable-vs-differentiable
tension is NOT a law.** There is a phase — the critical/QLRO phase — where *durable* + *learnable
(smooth `C`)* + *long* coexist. The v1 referee's prediction ("debiasing certifies") held on fresh
seeds; **v1's earlier NULL is confirmed as an instrument artifact**, demonstrated end-to-end.

**Honest on the exponent [MEASURED, honest].** The verdict's spin-wave expectation `α ≈ η/2 = 1/(4πβ)`
is a *hypothesis band* (`edge_memory_v2.py:45`), not a fitted law. Measured versus `1/(4πβ)`:
`β=1.12` gives `0.127` vs `0.071`; `β=1.30` gives `0.088` vs `0.061`; `β=3.0` gives `0.028` vs
`0.027`. The relation is approximate near the edge and becomes exact only deep in the QLRO phase
(`β ≳ 3`), with measured `α` running `~1.3–1.8×` the spin-wave value near the transition. **The
load-bearing fact is the sign and trend — `α ↓` as `β ↑`, hence the horizon exponent `1−α ↑ → 1` —
not the precise `1/(4πβ)` law, which is not certified near the edge.**

**Column B, kept honest — now closed by v3.** The companion question is whether the Nelson–Kosterlitz
*renormalized* universal jump `K_R = 2/π` is met at the lattice's own edge. The v2 pass left it
**SUGGESTED, not certified**: its frozen adjudicator returned **JUMP-ELSEWHERE** (`β_c(∞) ≈ 1.56`,
`g_cross ≈ 0.24`) off an under-equilibrated helicity leg (a negative `Υ̃` cell at `L=64, β=1.05`,
budget-bounded 2-seed scatter — a candidate diagnosis analogous to v1's estimator-bias), even as its
*per-L* universal-line crossings marched **onto** the lattice's true transition (`β*(L) = 1.080/1.098/
1.117/1.209`, straddling `β·Υ̃ = 2/π` at `β ≈ 1.12`). The single remaining measurement — a clean v3
helicity leg with hardened equilibration and ≥3 seeds — has since **fired: JUMP-AT-EDGE-CONFIRMED**
(frozen token, gate `053bda1`, commit `cd4cc04`; `HELICITY_V3_PREREG_2026-07-05.md`,
`helicity_v3_results.json`; Part 2 §2.2, Part 10 W2). It measures `β_c^{WM} = 1.109`, per-size crossings
`β*(L) = 1.072/1.094/1.087/1.092` stable across all four sizes, extrapolated `g_∞|_{β_c} = β·Υ̃ = 0.668`
vs `2/π = 0.637` (within the frozen tolerance, a Villain finite-`L` log correction), `20/168` cells
censored by the stationarity gate that eliminated v2's under-equilibration class. So the *bare-wall*
placement of `2/π` stays **un-vindicated** (at `β = 2/π` the lattice patch is disordered BULK — the
same-value/wrong-object catch), while the *renormalized* `2/π` is now **measured fact at the transition**
— not a name-match. The memory law (Column A) never depended on this; it is a statement about the
*kernel shape*, which is separately certified.

---

## 5.3 Why the phase carries the memory: the T-MEM capacity theorem [DERIVED + CARRIED]

`TMEM_CAPACITY_2026-07-05.md` supplies the physics that explains the measurement, and it is the exact
**temporal analogue of FiniteTempEP**: *time lives in the MEDIUM; learning stays LOCAL.* FiniteTempEP
(kernel-certified, `FiniteTempEP.lean`) says the *spatial* credit is a local two-phase (free/nudge)
contrast — the equilibrium physics of the medium does the credit assignment. T-MEM says the *temporal*
capacity is set by the medium's autocorrelation kernel `C(t)` while the readout stays local/linear. In
both, the substrate does the work a backprop pass would otherwise do.

> **Theorem (T-MEM, informal).** Train a linear/local readout on a stationary reservoir whose
> normalized autocorrelation is `C(τ)`, `C(0)=1`. The recoverable-past **horizon** is a functional of
> `C`: an **exponential** `C ⇒` a **bounded** horizon `~ τ`; a **power-law** `C(τ) ~ τ^{−α}` with
> `0 < α < 1 ⇒` an **unbounded** horizon growing with the observation window as `T^{1−α}`.

The two branches are elementary and both-way verified (`tmem_capacity_check.py`, full run **PASS
8/8**, deterministic):

- **Exponential medium → BOUNDED horizon [DERIVED — geometric series].** For `C(k) = e^{−k/τ} = ρ^k`,
  the integrated horizon `τ_int(T) = Σ_{k=1}^T ρ^k → ρ/(1−ρ) = τ − ½ + O(1/τ)` **saturates**; the
  `ε`-horizon `H_ε = τ·ln(1/ε)` is only **logarithmic** in resolution. (Numeric: `τ_int(∞) = 99.00` at
  `ρ = 0.99`, exactly `τ − ½`.)
- **Power-law medium → DIVERGENT horizon [DERIVED — Euler–Maclaurin].** For `C(k) = c·k^{−α}`,
  `0 < α < 1`, `τ_int(T) = c·[T^{1−α}/(1−α) + ζ(α) + …]`; the leading term **diverges**, and truncated
  at window `T` grows with exponent **`1−α`**. As `α → 0` the exponent `1−α → 1`: the memory depth
  grows *linearly* with the observation window — a near-perfect integrator that weights all past
  epochs nearly equally. The measured QLRO plateau (`α` down to `0.027`) sits in exactly this corner.
  (Numeric: the windowed log-log slope matches `1−α` to 3 decimals across `α ∈ {0.060, 0.088, 0.127,
  0.300}`.)

**The honest split — which capacity notion diverges.** This is the crux the sector demands be made
explicit, because two different "memory capacities" answer differently:

| notion | object | exponential `C` | power-law `C ~ τ^{−α}` | verdict |
|---|---|---|---|---|
| **N1 total** (Jaeger recall of white input) | `Σ_k MC_k` | `≤ N` (bounded) | `≤ N` (bounded) | **Jaeger ceiling — BOTH** |
| **N2 integrated** (persistence / correlated target) | `τ_int(T)` | `~ τ` (**bounded**) | `~ T^{1−α}` (**DIVERGES**) | **the third-kind advantage** |
| N3 features (task-family) | processing capacity | `≤ N` fixed | `≤ N` fixed | **fixed-kernel ceiling** (Dambre) |

The headline `T^{1−α}` divergence is an **N2** statement — the persistence depth needed to track a
slow latent or accumulate evidence — **not** N1-total. Input-reconstruction *total* capacity is
bounded by `N` (the number of independent reservoir modes) in **both** regimes: for the power-law
medium the per-lag memory function `MC_k ~ k^{−(1+α)}` is one power *steeper* than `C`, so `Σ_k MC_k`
still converges (`= 1.0000` scalar, `≤ N` for `N` nodes; the Jaeger/Dambre ceiling). **Both notions
are quoted; the divergence attaches only to the one it is true for.** What the power medium buys in N1
is the *horizon at fixed readout resolution* (`H_ε ~ ε^{−1/(1+α)}`, a power of `1/ε`, vs the
exponential's logarithm — measured `H@ε=1e-4`: power `481` vs exp `36`).

The physical bridge is why *criticality* gives the power law and not merely a large timescale
[DERIVED — Tauberian]. A single large `τ` (edge-of-chaos, `ρ → 1`) is exponential-with-large-`τ` — a
*bounded* horizon that merely grows. A power-law `C` requires a **scale-free spectrum of relaxation
times** `ϱ(τ) ~ τ^{−(1+α)}`, whose superposition `∫ dτ ϱ(τ) e^{−t/τ} ~ t^{−α}`. A critical medium has
excitations at all timescales — that *is* a scale-free relaxation spectrum. **Criticality is the
distinguishing ingredient; the QLRO edge is a strictly stronger claim than `ρ → 1`.**

### The fixed-kernel ceiling — the named open [CARRIED, honest]

The theorem is about the **horizon**, not about **which** temporal features the medium exposes. A
fixed kernel `C` fixes the temporal-feature family: by Dambre's conservation, total processing
capacity `= N`, and nonlinear-memory trades against linear-memory — `C` sets the *allocation* across
lags (cliff vs tail; `~τ` vs `~T^{1−α}`) but **never the total**. The power-law medium *reallocates*
the same `N` units toward the deep past (verified: a scale-free leaky bank spreads the same `Σ MC_k`
over `H@1e-3 = 2224` vs exp `60`) — **reallocation, not manufacture.** To exceed the fixed-kernel
family — to select *which* temporal features to expose — you must **move the kernel = train the
medium**, which leaves the local-readout paradigm. This is the `§12.8` trained-readout / winding-readout
frontier, **OPEN, not claimed here.** The homeostat (Part 7) picks the *phase* (power-law) and the
coupling `β` picks the *exponent* (`α ≈ 1/(4πβ)`, approximately) — but *which* `α`, hence which
temporal computation, is set by physics, not task.

---

## 5.4 The two branches are two measured anchors — one theorem

The exponential and power-law branches are not hypothetical: each is anchored to a certified rig.

**The exponential / bounded branch = the deep-basin vehicle.** The recurrent EP vehicle is run at
`ω = 0, T = 0` — fixed-point (bowl) dynamics, exponential forgetting, short `τ`. The theorem predicts
the cross-block *smooth* temporal credit should be exponentially negligible, and it is:
`EP_VEHICLE_VERDICT_2026-07-04.md:66` measures a carry deficit `0.083`, two-thirds of which lives in
the recurrent carry (`→ 0.028` on carry-reset); `BRIDGE_TEST_2026-07-04.md:220,230` shows the smooth
cross-block gradient is `‖Φ‖ ≈ 1.4–2.9e-5` (exponentially tiny), the surviving carry a *discrete
basin flip* (`π₀`), not a smooth recoverable gradient. The branch-4 refutation is therefore **not a
substrate failure — it is the exponential branch of the T-MEM theorem on bowl dynamics.** Bounded
horizon ⇒ no long smooth temporal credit to read, for local EP *or* the backprop oracle.

**The power-law / divergent branch = the QLRO edge**, `EDGE_MEMORY_V2_VERDICT` above. This is why the
verdict's headline ("the durable-vs-differentiable tension dissolves in the QLRO phase") *is* the T-MEM
statement: in the power branch the horizon is unbounded (`τ_int ~ T^{1−α}`) **and** `C` is
smooth/learnable — durable + differentiable + long, all at once, which the exponential/bowl branch
structurally cannot have. The Edge Law / homeostat (Part 7) holds the substrate **at this edge** = in
the power-law / divergent-horizon phase.

---

## 5.5 Critical-carry: the deficit inverts at the edge — AMBIGUOUS pending power [IN-FLIGHT]

The two anchors above are separate systems. The decisive question is whether they are the *same*
system in two phases: **does holding one vehicle's substrate AT THE EDGE close the EP-vs-BPTT carry
gap the deep basin exposed?** `CRITICAL_CARRY_PREREG_2026-07-05.md` runs exactly this controlled swap
— the *only* change from the deep-basin comparator is the internal substrate: a trainable frustrated
mixer replaced by a **fixed 2D-XY torus held at the marginal edge** (`K_int = 0.90`, a
finite-size-shifted realization of the v2-CONFIRMED QLRO phase, certified `tau_e = [77.9, 11.8, 78.2]`
before any arm runs; only read-in/read-out are trained). Everything else is held identical, and the
primary discriminator is the dimensionless EP/BPTT **ratio**.

The frozen comparator (deep basin): `ratio = 0.885`, `gap = 0.083`; carry-ablation direction — EP's
carry *hurt* (`Δ = +0.026`), BPTT's carry *helped* (`Δ = −0.029`); two-thirds of EP's deficit lived in
the recurrent carry. The result (`critical_carry_results.json`, 3 seeds, `17792.7 s`):

| quantity | deep basin | critical edge |
|---|---|---|
| EP / BPTT held-out acc | 0.637 / 0.720 | 0.517 / 0.575 |
| **ratio (EP/BPTT)** | **0.885** | **0.900** |
| gap (BPTT − EP) | 0.083 | 0.058 |
| `medium_closes_gap_fraction` | — | **0.307** |
| gap with carry reset | +0.028 | **−0.086** |
| BPTT carry-reset Δ | −0.029 | **−0.123** |

**The frozen verdict is `AMBIGUOUS_gap_essentially_unchanged`** — the ratio `0.900` sits inside the
deep-basin band `0.885 ± 0.065`, and the leave-one-seed-out branches flip
`[AMBIGUOUS, A_GAP_CLOSES, AMBIGUOUS]`. The equilibrium theorem still held on the critical substrate
(`cos(ĝ_EP, ĝ_implicit) = 1.0000000`), and critical slowing is real and reported (`N* ≈ 2413` at init,
BPTT's re-cert `→ 13031`).

**The genuine, honest finding is the INVERSION.** On the deep basin, resetting the carry *widened* the
gap (`+0.028`, EP's carry hurt); at the edge, resetting the carry makes the gap go **negative
(`−0.086`) — EP BEATS BPTT with the carry off** — and BPTT loses far more on reset (`−0.123` vs the
deep basin's `−0.029`). The deep-basin carry-ablation direction is *reversed*: the medium supplies a
carry that BPTT was exploiting through-time, so removing it hurts BPTT and (relatively) helps EP. The
frozen scalars record this: `A_corroborated_ep_carry_penalty_gone = true`,
`B_corroborated_ablation_closes_more = true`. So the edge **closes ~31% of the gap and inverts the
carry-ablation signature** — but the pre-registered *ratio* gate, the primary discriminator, stays
inside the band and returns **AMBIGUOUS**.

**Verdict: substrate-dependent, AMBIGUOUS pending power [IN-FLIGHT].** The run used the reduced shape
(1024 tokens / 15 epochs) rather than the comparator's 2048/25, disclosed in the prereg; the single
clean follow-up — a fully-matched 1024/15 deep-basin control and more seeds — is exactly what the ratio
lands near a boundary requires. The direction (the medium carries the temporal kernel, inverting the
ablation signature) is the physics; the magnitude did not clear the frozen gate. **A null-of-strong-
form that inverts the ablation is reported as what it is, not rounded up to A_GAP_CLOSES.**

---

## 5.6 The capacity audit — a classical ceiling, and the routing-task overload lesson [MEASURED]

The critical phase buys **horizon**, not **capacity**, and the associative-memory side sets a hard
classical ceiling that a fixed-coupling reservoir cannot beat. `ROUTING_SCOUT_I0SOFTMAX_2026-07-06.md`
does the capacity arithmetic on the routing task. For continuous-phase (XY/phasor) associative memory
the storage capacity is `α_c ≈ 0.038` patterns per oscillator (Noest, *Phasor neural networks*, NIPS
1988; Cook, *J. Phys. A* **22**, 2057, 1989; corroborated in-session, knee `≈ 0.038`) — *below* the
binary-Hopfield value. On the actual rig (`N = 100` oscillators, per-context load `R = 8`),
`P_max ≈ 0.038 × 100 ≈ 3.8`, so **`R = 8 > 3.8` — the load exceeds the reservoir's classical phasor
capacity by `~2.1×`** (`:143–145`); holding 8 bindings classically would need `N ≥ 8/0.038 ≈ 211`
oscillators.

This is the mechanical reading of the frozen **ROUTING-FAILS** baseline
(`ROUTING_EXPERIMENT_PREREG_2026-07-05.md §5`: fixed coupling at criticality cannot route; attention
`1.000`, substrate `~0`), reproduced analytically by the gauge scout (`ROUTING_SCOUT_GAUGE §"A ≡ 0"`).
**The overload lesson is load-bearing for the whole memory sector:** power-law *horizon* (§5.2–5.3) and
associative *capacity* are orthogonal axes. Criticality maximizes how *far back* the medium remembers;
it does nothing for how *many* distinct bindings a fixed kernel can hold. A living mind that must route
more than `α_c·N` contexts cannot do it by sitting at the edge with a fixed `K` — it must either grow
(`N ≥ R/α_c`), or move the kernel (the trained-readout / fast-weight frontier), or use a supra-classical
per-pattern nonlinearity (modern-Hopfield/attention, capacity exponential in `N`). The audit is the
honest fence around the memory claim: **the phase carries a divergent horizon; it does not carry
unbounded capacity.**

---

## 5.7 The memory synthesis

The living mind's third memory register is a **phase of matter**, not a parameter. The critical/QLRO
phase carries a power-law autocorrelation kernel (`EDGE_MEMORY_V2`: CONFIRMED, `τ_e` from `~1` to
`≥2000` as `α → 0`); the T-MEM theorem explains why — a scale-free relaxation spectrum gives a
divergent integrated horizon `T^{1−α}` (N2), while the input-reconstruction *total* stays bounded by
`N` (N1) and the temporal-feature family stays fixed by the kernel (N3, the named open). The two
branches are two certified anchors: the deep-basin bowl (exponential, bounded, no smooth carry) and
the QLRO edge (power-law, divergent, durable *and* differentiable). The critical-carry swap shows the
edge **inverts** the deep-basin carry-ablation signature and closes ~31% of the EP/BPTT gap, but the
strict ratio gate returns AMBIGUOUS — substrate-dependent, pending power. And the capacity audit fences
it all: the edge buys horizon, never the `α_c ≈ 0.038` associative ceiling. Everything here is a
statement about *where in the phase diagram the coupling sits* — which is precisely the quantity the
homeostat of Part 7 controls.

---

### Files and provenance (Part 5)

- `foundation/docs/EDGE_MEMORY_V2_VERDICT_2026-07-05.md` — Column A CONFIRMED (frozen prereg `20039d7`;
  `edge_memory_v2_results.json`); Column B v2 SUGGESTED (JUMP-ELSEWHERE + the per-`L` `β*(L)`
  observation), since **closed by v3**: `HELICITY_V3_PREREG_2026-07-05.md` / `helicity_v3_results.json`
  fired **JUMP-AT-EDGE-CONFIRMED** (gate `053bda1`, commit `cd4cc04`; Part 10 W2).
- `foundation/docs/TMEM_CAPACITY_2026-07-05.md` — the capacity theorem; `tmem_capacity_check.py`
  (PASS 8/8); N1/N2/N3 split; the fixed-kernel ceiling (Dambre 2012; Jaeger 2002; Ganguli–Huh–
  Sompolinsky 2008; Boedecker 2012).
- `foundation/docs/CRITICAL_CARRY_PREREG_2026-07-05.md` +
  `foundation/experiments/ep_vehicle/critical_carry_results.json` — BRANCH `AMBIGUOUS`
  (`ratio 0.900`, `medium_closes_gap_fraction 0.307`, `gap_ablated −0.086`; runtime `17792.7 s`).
- `foundation/docs/ROUTING_SCOUT_I0SOFTMAX_2026-07-06.md` (`α_c ≈ 0.038`; `R = 8 > 3.8`) +
  `ROUTING_EXPERIMENT_PREREG_2026-07-05.md §5` (ROUTING-FAILS baseline).
- Anchors: `EP_VEHICLE_VERDICT_2026-07-04.md:66`, `BRIDGE_TEST_2026-07-04.md:220,230`,
  `BASIN_CREDIT_T_2026-07-04.md` (the exponential-branch measurements).

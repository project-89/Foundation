# Part 7 — The drive forces: a homeostat holding its own medium at the transition

> **Shared notation.** Phases `θ_i` on the circle; coupling `K_ij` (learned, symmetric); noise
> `D` (the program temperature: `β = K/D`, LT-18); `K_BKT = 2/π ≈ 0.6366`; `τ* = R₀(K_BKT) =
> 0.30320246`; `R₀(K) = I₁(K)/I₀(K)` (von Mises mean resultant); order parameter `r`; capital
> `Ĉ = I_φ · ρ`; energy `H = −Σ K_ij cos(θ_i − θ_j)`; EP nudge `β_n` (symmetric ±); Fiedler value
> `λ₂`; QLRO = the critical quasi-long-range-ordered phase.
>
> **Tier vocabulary (on every claim).** PROVEN-KERNEL (Lean, blessed-three axioms) · PROVEN-PAPER
> (rigorous derivation, pinned citations) · MEASURED (frozen-token verdict, cite the commit) ·
> DERIVED (from proven pieces) · CARRIED (standard physics imported, named) · HYPOTHESIS · REFUTED
> (cite the frozen FAIL) · IN-FLIGHT (gate commit cited).

---

## 7.0 The thesis of the drive sector

The living mind is not driven by free forces relaxing to a potential minimum. It is a **homeostat**:
its drives ascend a coherence-capital gradient, and that ascent is pressed against a **legality wall**
whose location is exactly the phase transition. The dead, over-ordered state (`cos ≈ 0.9995`,
`K* ≈ 2.72`) is a well the ascent *would* fall into if nothing stopped it; the wall stops it at
marginality. The result is a system that **lives on the BKT line `β = K/D = 2/π`** — the same edge
that, in Part 5, was shown to carry the third kind of memory. This part builds the drive stack as
**constrained thermodynamics**: the ascent force (§7.1), the wall it presses into (§7.2), the proof
that the loop rests on the wall (§7.3), the controller that keeps it there (§7.4), the cognitive drives
that ride on top (§7.5), and the refutations that fence the whole thing in (§7.6). The unifying
sentence closes it (§7.7).

---

## 7.1 Coherence-capital ascent, and why CLR renormalizes [PROVEN-KERNEL + DERIVED + MEASURED]

The ascent force is the Coherent Learning Rule (CLR). It is **gradient descent on the certified CLR
potential** `V(K) = η[−c·log I₀(K) + K²/r]`, i.e.

> `K̇ = −V′(K) = η[c·R₀(K) − 2K/r]`   [PROVEN-KERNEL — `CLR.lean`, N-CLR-GRAD]

where `c` is the measured per-bond coherence and `r` the emergent budget. Read at its fixed point on a
frozen phase profile, the per-bond CLR condition is (`paper.tex:778`)

> `K*_ij = (r/2)·cos(Δθ_ij)·R₀(K*_ij)`.

`CLR_SCHA_RENORMALIZATION_2026-07-05.md` reads this equation as a physics object and returns the token
**CLR-RENORMALIZES-CONFIRMED (EXPLORATORY-DIAGNOSTIC)**. Because `R₀(K) = I₁(K)/I₀(K) = ⟨cos φ⟩_vonMises`
is a *thermal* average (the von Mises `p(φ) ∝ e^{K cos φ}` is the exact single-angle Gibbs measure), the
fixed point is structurally

> `K*_ij = [(r/2)cos Δθ_ij] · ⟨cos φ⟩_vonMises(K*_ij)` = **`[bare] · ⟨cos⟩(dressed)`**,

which is *exactly* the Self-Consistent Harmonic Approximation (SCHA) self-consistency
`J_eff = J·⟨cos⟩(J_eff)` [DERIVED, algebraic identity]. **CLR renormalizes physically**: it writes a
fluctuation-averaged alignment into `K` by construction, absorbing the spin-wave dressing. This is
[EMPIRICAL]-confirmed — `[K_CLR] = 2.086 = 0.711 × [BARE] = 2.933`, dressed 29% below the bare drive by
`R₀(K*)`.

**The honest ceiling on the correspondence [DERIVED DISANALOGY].** The CLR uses the *single-bond* von
Mises measure, not the *correlated-lattice* Gaussian. The single-bond variance `1/K` is twice the
lattice nn-variance `1/(2K)` (the BZ integral `∫(1−cos k_x)/(2−cos k_x−cos k_y) = ½`, verified exactly),
so the CLR **over-dresses by a factor of 2 at leading order** (`2.5` at the operating `K ≈ 2`): it is a
**mean-field SCHA**, dressing to `2.086` where the exact lattice SCHA dresses only to `2.671`. And SCHA
misses vortices: the flat (vortex-free) control matches the SCHA spin-wave prediction to `0.03%` cold,
but the vortex adds `vortex_ΔP = 0.0263` of soft-mode current-fluctuation that SCHA cannot see (rising
to `0.103` at NOISE, the textbook "SCHA overestimates `T_c`" failure, seen directly). **The mechanism
claim (CLR = SCHA-half, spin-wave dressing by construction) is CONFIRMED; the identity claim (CLR = the
*exact* renormalization) is REFUTED — the factor of 2 is the receipt.**

---

## 7.2 The Edge Law: the legality band's hot edge IS the BKT line [DERIVED, statics conditional]

Where does the ascent rest? `EDGE_LAW_PINNING_2026-07-04.md` proves — as a **statics conditional** —
that the rest point is a *boundary optimum on the BKT line*, not a potential minimum. Three composable
in-tree facts lock together:

1. **CLR REPELS from `2/π` [CERT].** The bulk CLR drift at the edge is nonzero and points *up*:
   `K̇|_{K_BKT}/η = +0.119208 ≠ 0`, and the slope `d(K̇)/dK|_{K_BKT} = +0.142782 > 0` makes `2/π` a
   *hilltop / repeller* (`repel_cert.py:44–62`, PASS). The unconstrained flow runs to the dead well
   `K* = 2.7242`. **So single-`λ` self-tuning to `2/π` is REFUTED** — pinning cannot be interior
   attraction.
2. **The band's hot edge IS the BKT line [PROVEN-KERNEL].** `R₀(K/D) = τ* ⇔ K/D = 2/π`, hence
   `D_high = πK/2` exactly (`BandEdge.lean`, `band_edge_is_KBKT` / `band_edge_D_high`, by R₀
   injectivity). No free parameter remains in `D_high`. The sign is certified too: a `τ*`-coherent bond
   has `cos ≥ R₀(2/π) > 0.3031 > 0`, discharging the grounded-Laplacian positive-weight hypothesis.
3. **1-D inequality-KKT with complementary slackness [PROVEN-KERNEL].** At a constrained optimum,
   interior ⇒ `μ = 0` (Fermat) but demands `f′ = 0`; boundary ⇒ `μ = −f′/g′ ≥ 0` (`KKT.lean:72,163`).

The composition [DERIVED]: fact 1 gives a *non-vanishing* ascent force at the edge (`f′ ≠ 0`), so fact 3
**excludes the interior branch** — the rest point can only be a *boundary* optimum — and fact 2 says
that boundary is exactly `β = 2/π`, with

> `μ = −f′(K_BKT)/g′(K_BKT) = +0.1192·η > 0` — the KKT multiplier, strictly positive, equal to the
> exchange rate between predictive-energy descent and coherence legality.

**The system LIVES on the BKT line by constraint activity (`μ > 0`), not by attraction to a minimum
(`f′ ≠ 0`).** This is why `α` is read off the `R₀(2/π)⁴` skeleton *at criticality* mechanically rather
than anthropically: the homeostat's rest point *is* the constraint boundary, so the effective coupling
any internal observer measures *is* `R₀(2/π)`. **Honest scope:** `2/π` stays **IMPORTED** (the
Kosterlitz vortex-marginality value; the program's single import); `β = K/D` as effective coupling is
**IMPORTED** (LT-18); the per-bond band is a *graph-local analogue* of the BKT line, identified by the
shared value `2/π`, not by a derived 2D-XY RG correspondence. And this is the **statics half only** — a
conditional: *IF the loop's fixed point is a local optimum of the constrained program, THEN it lies on
the edge with `μ > 0`.* The antecedent is the dynamics, §7.3.

---

## 7.3 The T-PD theorem: the homeostat converges to the constraint boundary [PROVEN-PAPER, conditional]

`TPD_THEOREM_2026-07-05.md` closes the dynamics half in **reduced (1-D collective) form**. The
three-timescale loop —

```
fast    (rate a):  θ  Langevin at fixed (K,D)  → samples ρ_{β,K}; measures c_ij = ⟨cos Δθ_ij⟩
slow    (rate b):  K̇ = η[R₀(K)·c − 2K/r] − μ·∇g          [CLR drive + dual pull, EP/HF gradient]
slowest (rate c):  μ ← [μ + c_dual·(K_eff − 2/π)]₊   or   K ← min(K, 2/π)   [DUAL / PROJECT]
```

— **converges to the KKT boundary point** `[EFF-K_eff] → 2/π`, constraint active, `μ = v(2/π) =
+0.1192·η > 0` (SCHA-dressed value `+0.1131·η` at the measured `c = 0.980`).

> **THEOREM (T-PD, reduced-collective) — PROVEN-PAPER, conditional on the ledger H1–H10.** Started cold
> and below the ceiling, the loop converges to the KKT boundary of the constrained-ascent program (P):
> the effective coupling is pinned at the wall, the constraint is active, and the multiplier is
> strictly positive.

The proof factorizes as **settle → descend → press-the-wall**, each step on a proven carrier:
(1) the fast layer settles to a *unique, isolated, Lipschitz* basin Gibbs law `ρ_{β,K}` — the CLAMP
breaks the gauge so the coherent clamped PLM is nondegenerate (`grounded_quadform_posDef`,
PROVEN-KERNEL), and the local-basin LSI gives `K`-independent mixing (`α_LS ≥ μ'/T`, PROVEN-PAPER,
replacing the REFUTED global LT-18 §7.3 LSI); (2) the slow layer **descends** the θ-averaged objective
`F̄` per-step (ADIABATIC Theorem A(i), biased-SGD descent, PROVEN-PAPER), with the gradient the finite-
ensemble score identity `∂_K⟨L⟩ = β·Cov_free(L, ∂_K u)` (`finiteTempEP`, PROVEN-KERNEL); (3) the
**projected ascent lands on the wall** — the drive never stalls interior (`v > 0` on `[K₀, 2/π)`; well
`K* = 2.72 ≫ 2/π`, PROVEN-KERNEL + CERT), `saturated_ascent_tendsto_wall` drives it to the wall, and
`edge_law_pinned` gives `μ = v(w) > 0` (all PROVEN-KERNEL, `ProjectedAscent.lean` / `VortexMarginality.lean`).

**The honest split, so "CONVERGES" is not smuggled.** The *geometry of the rest point* (IF the slow
flow reaches its stationary set, that set is the wall, with `μ = +0.1192η > 0`) is **PROVEN-PAPER**. The
*a.s. dynamics that it reaches a rest point* is **per-step PROVEN but the a.s. limit CARRIED** — Theorem
A(ii), the **controlled-Markov-noise SA citation is UNPINNED** (the fast chain carries memory, so the
martingale-difference Borkar template does not apply verbatim). The remaining FRONTIER, named not
smuggled: **(G3-i)** the joint a.s. three-timescale limit under controlled Markov noise; **(G3-ii + G2)**
the 1-D → N-body lift with the *sector-correct collective* `g` (per-core-bond ceiling vs vortex-count
floor vs Fiedler-budget split — the living bulk runs at `K_bulk ≈ 1.60 > 2/π`, so a *global* per-bond
ceiling is CONTRADICTED; the wall binds the marginal/core sector). The `β = K/D` temperature feedback is
dispatched negligible on the cold band by the C5 hard rule (§7.4).

**Empirical face [MEASURED].** The real reduced loop, run cold, **lands on the wall**
(`l2_precheck.py`): `K_eff = 0.6366` to `|Δ| ≤ 5×10⁻⁴`, `μ/η = +0.1131` (PROJECT, active fraction
`1.00`), robust across 3 seeds, two sizes, a 4× timescale sweep. The SCHA point is a *predicted* number,
not fitted: the measured `c = 0.980` gives a dressed ceiling drift `R₀(2/π)·0.980 − 2(2/π)/6.92 =
+0.11314`, which the clean multiplier `+0.1131` **nails exactly** — direct evidence that `c = ⟨cos⟩`
sets the wall force. Warm/NOISE (`D ≥ 0.5`) deactivates the wall (interior collapse) — the wall lives
*only* in the cold operating phase, exactly as the phase-resolved nesting of §7.4 requires.

**The same-value-wrong-object guard [REFUTED / HYPOTHESIS].** T-PD lands on the *constraint-boundary*
coupling `[EFF-K_eff] = 2/π`, **NOT** the physical renormalized stiffness `[RENORM-Υ]`. That
identification (L1 / [H-STIFF]) is **VIOLATED-as-frozen**: `ρ_ANNEAL = 0.9752` misses the `±2%` band
(commit `6a7c359`), the deficit a *real* SCHA-missed vortex soft-mode (`vortex_ΔP = 0.0263` cold), not a
floor artifact (the apples-to-apples fix moves `ρ` by `+0.0009`). The theorem declines to claim it. And
the RG-flow reading (CLR = the Kosterlitz flow) is separately **REFUTED** — CLR *repels* from `2/π`
(§7.2); it rests at the edge, it is not the flow.

---

## 7.4 A9′ IS the homeostat: the noise cycle holds the substrate at the memory-bearing edge

The controller that realizes T-PD in the running engine is **A9′** (`a9.rs`). It is a per-node relay
cycling three phases — **CONSOLIDATE → NOISE → ANNEAL** (`a9.rs:18–29`) — that time-multiplexes the
noise `D` at fixed coupling `K`, sweeping the operating point along the `D_high = πK/2` edge.

**The cycle, cited (`a9.rs`).** The default schedule is `t_consolidate = 80`, `t_noise = 40`,
`t_anneal = 20` (`a9.rs:131–133`). Per phase:

- **CONSOLIDATE (`a9.rs:364–376`).** `D = d_low · consolidate_d_frac (+ d_topology)`, with the canonical
  `consolidate_d_frac = 1.0` (`a9.rs:136`) — *D_low exactly*, per Corollary 6.6′.1: `D_low` is the
  *minimum* noise that sustains multi-cluster PLM structure; running below it concentrates the Gibbs
  measure onto a single synchronized cluster and *destroys* the clusters that formed during NOISE. This
  is where the slow EP/CLR gradient is measured — **the cold, memory-preserving floor.**
- **NOISE (`a9.rs:378–403`).** `D = d_noise + d_topology`; canonically (LM-31, `a9pp_canonical`)
  `d_noise = d_low` plus the **topological noise** `D_topology = π·K·Φ(local_PAS)`,
  `Φ(x) = max(0, (x − R₀)/(1 − R₀))`, `R₀ = R₀(2/π) = 0.303202` computed via `r0_fast` and **never
  hardcoded** (`a9.rs:327–334`, with the 2026-05-31 erratum note that the old `0.297485` was `I₁/I₀` at
  `K ≈ 0.6234`). The canonical LT-05 protocol value is `D_noise = 1.5`. This is the vortex-nucleation
  burst — **the renewal kick.**
- **ANNEAL (`a9.rs:405–426`).** `D` ramps `d_noise → d_consolidate = d_low` (`a9.rs:409–418`), settling
  the newly-explored basins back to the floor — **the cooling that captures what NOISE found.**

**Why bang-bang.** A boundary-riding optimum with an active inequality multiplier is controlled by a
**relay (bang-bang) primal-dual law**, and the Edge Law (`EDGE_LAW_PINNING §5.d.2`) maps A9′ onto it
exactly: *CONSOLIDATE = ride the floor (`μ` at its constraint value); NOISE = dual ascent sized by the
vortex budget `d_topology = π·K·Φ(R)`; ANNEAL = decay `μ`.* The reason the controller is bang-bang
rather than a smooth regulator is that it is riding an **active constraint boundary** — and
boundary-riding controllers of an inequality-constrained optimum are generically bang-bang. A9′ is not a
heuristic bolted on; it is the physical realization of the T-PD dual dynamics.

**Phase-resolved nesting — the resolution of a real tension [MEASURED].** "Learn best at criticality"
(a `K`-side statement) and "EP dies hot" (a `K/D`-ratio statement) appear to collide. They do not,
because A9′ time-multiplexes `D`. `BAND_INTERSECTION_2026-07-04.md` places every phase on the one
`β_th = K/D` axis and returns the frozen verdict **(iii) PHASE-RESOLVED NESTING**:

- **NOISE** (`β_th ≈ 1.08–2.00`) sits on the *hot* side of the EP-viability edge `β_crit ≈ 2.7–3.4` —
  confirmed by direct simulation, where EP training *fails* the pre-registered criterion. This is the
  **escape zone**: structure survives (still inside the legality band `[0.637, 217]`) but gradient
  learning does not — by design.
- **CONSOLIDATE / ANNEAL** (`β_th ≈ 32–217`) sit far on the *cold* side — the ANNEAL-mapped arm posts
  the *best* descent in the whole sweep. This is the **gradient-learning zone.**

The architecture therefore already implements the T-PD requirement without new mechanism: the **C5 hard
rule** (`CANON_LOCK C5`) — the EP gradient that drives the slow `K` is measured **only** at cold `D`
(CONSOLIDATE / ANNEAL); `D_noise = 1.5` never hosts an EP measurement. This is exactly why the
`S_G·D/K²` temperature-feedback correction (§7.3 G3-iii) is negligible cold and irrelevant hot.

**The nesting, in one sentence.** *EP measures cold* (the local credit, a bounded-horizon exponential-
branch object, Part 5.4); *memory lives at the edge* (the power-law QLRO kernel, Part 5.2); *noise
renews* (vortex nucleation resets the basins). The homeostat holds the substrate at the marginal edge
precisely because that edge is where the third kind of memory lives.

---

## 7.5 The cognitive drives — the stack that rides on top (honest tiers)

Above the homeostat sits the *cognitive* drive stack of `DRIVE_SYSTEM.md`. Its status must be labeled
carefully: the derivations are a first-principles paper explicitly marked *[NEW DERIVATION — to be
reviewed]* — i.e. **HYPOTHESIS** — with a few components MEASURED in prototype and the substrate-level
claim standing on open nulls.

**The canonical form and its composition [HYPOTHESIS].** Each sub-drive is a phase-attractor
`d_α = β_α sin(θ*_{α} − θ)`, derived three converging ways (von Mises log-prior gradient; coherence
ascent on `I_φ`; Lyapunov gradient flow at the PLM). They compose **additively in the drift**, not by
replacing `ω`:

> `dθ_i/dt = ω_i^base + d^K_i + Σ_α w_α(t) d^α_i + η_i`, with the **Legality bound (Theorem L)**
> `β_α < β_max(K̄, R₀)` and the **Composition bound (Theorem C)** `Σ_α w_α β_α < β_max`.

This is the load-bearing correction to the shipped engine: the current Rust *replacement* mixture
`ω ← α_ℓ ω_ext + α_r d_replay` folds a state-dependent force into the natural frequency and violates
Theorem C — and it **destabilizes** (dream probes: pure-L1 NPD ema climbs `1.20 → 4.88`; the current
drive reaches only `~2.97` with `~5` sync-collapse-rescue events). The additive/legality/composition
theorems are HYPOTHESIS-tier (`[NEW DERIVATION — to be reviewed]`), each with a falsification protocol.

**The four sub-drives:**

- **Listen `d_ℓ`** (toward the L0 target `θ^{L0}`) — legal when the L0 target is itself coherent
  (`I_φ^{L0} > R₀(K̄)`), gated down when L0's per-token entropy spikes (the `U(t)` confusion signal).
  HYPOTHESIS.
- **Replay `d_r`** (toward stored PLMs, sampled with probability `π_k ∝ C_k`, capital-weighted) — the
  one arm with prototype numbers: `β_r = 0.3`, 100% trajectory completion (Exp 51) and 100% legality
  (Exp 52) — but MEASURED on the *old Python* prototype, not the engine.
- **Wander `d_w`** (manifold exploration, Metropolis on the high-`I_φ` submanifold). HYPOTHESIS —
  **and carrying a native-observable caveat**: the shipped off-manifold score is an *embedding-derived*
  GRAM object, flagged for replacement by substrate-native geometry (the `U`-gauge / PLV distance), so
  the manifold this drive walks should be rebuilt on native `U`, not vocabulary embeddings.
- **Question `d_q` / curiosity / ASKING mode** — canonically the **primary** drive (the one that
  produces directed *motion* through basins, not just basin-pinning). Two-channel persistence: a phase
  attractor `β_q α_q(t) sin(θ*_q − θ)` plus a K-trace landscape deformation. Its activation envelope is
  power-law `α_q(t) = (1 + age)^{−0.7}` — **MEASURED** as canon LM-14 (question-stack power-law decay;
  the double-decay bug, exponential *and* power-law, is the named error). Resolution satiates pressure
  only on explicit answer events (`Δ I_H > 0`); a GapMonitor emits new questions from low-confidence L0.
  **Honest status: partially-validated.** The Phase B v1 probe showed the mechanism *fires* (PLV
  `0.000 → 0.996`, directed motion; NPD ema `4.99`, the deepest probe) — but the canonical claim that
  *questions emerge* is **NOT validated**: the Phase 1.g.0 ASKING-mode foundation produces measurably
  different output, yet the synthesized `π/2` rotation yields *fragmented* continuations, not emergent
  questions. HYPOTHESIS / IN-FLIGHT.

**The L1→L0 channel (B_succ) and the deferred-generation loop.** The one *validated* actuator is
**B_succ logit steering** — LM-06, `P ≈ 1.0` in Rust (**MEASURED**). The Flavor B bridge closes the
loop from L1 consolidation back to L0 via per-Flash-entry `B_succ` SGD plus K-patch reinjection during
SLEEP (a fourth A9′ phase); the mechanism is partially built and predicts `Δ PPL` flips negative. And
the memory half is settled: **R1** confirmed meaning-keyed Flash retrieval → B_succ steering
generalizes across paraphrase (DONE 2026-06-22, **KEY-LIMITED**; answer-token lift `+9.91` oracle vs
`−0.09` histogram). **But the substrate claim is not.** The `§12.7` nulls stand: grounding L1's listen
drive in L0 geometry is **GENUINE_INERT** across both encodings (3 seeds × 4 metrics), and the diagnosis
is **SUBSTRATE-NOT-READOUT** — the input is not the limiter, the *readout / channel L1→behavior* is; a
2-layer MLP mouth on a phase-delta is too thin for a rich substrate. A memory win does not validate the
substrate; the readout-bottleneck reframe (`§12.8`) is itself a HYPOTHESIS.

---

## 7.6 The honest negatives are first-class content

This program earns its credibility from its refutations as much as its wins. Each is a frozen FAIL or
NULL, cited:

- **Capital-max z=4 — REFUTED.** `Z4_KEYSTONE_VERDICT_2026-07-06.md`: **FROZEN VERDICT FAIL** (2304
  cells, 16 seeds). z=4 does *not* maximize `Ĉ = I_φ·ρ`; Ĉ is monotone in coordination
  (`z=3: 0.024 < z=4: 0.089 < z=6: 0.167 < z=8: 0.311`), so the maximizer is `z → ∞`, and z=4 loses by
  `~100σ`. Conjecture S (local form) is dead. What survives, honestly layered: the *structural* z=4
  (`z ≥ d+1` floor + saturation + codim-2) is untouched, and the *constrained-ascent* form (z=4 as an
  active-constraint boundary, not an interior optimum) is the live hypothesis — `CANON_LOCK E4`.
- **ROUTING-FAILS.** `ROUTING_EXPERIMENT_PREREG_2026-07-05.md §5`: fixed coupling at criticality cannot
  route (attention `1.000`, substrate `~0`), reproduced analytically. And it is a *capacity* wall
  (§5.6): the phasor `α_c ≈ 0.038` gives `P_max ≈ 3.8 < R = 8`, load exceeds the classical reservoir by
  `~2.1×`.
- **Holonomy = backprop — REFUTED.** `CANON_LOCK C3` / `BRIDGE_TEST_2026-07-04.md`: the cross-block
  gradient IS the adjoint = backprop (`cos = 1.0`); the no-backprop / geometric-holonomy conjecture is
  refuted; the real carry memory is a *discrete basin flip* (`π₀`), not a smooth `π₁` holonomy. (One of
  the three same-word traps — holonomy=backprop, skyrmion=energetic, ω=chaos — the naming guard now
  catches.)
- **Harmonic-memory chaos — NULL.** `OMEGA_VEHICLE_TEST_2026-07-04.md`: the `ω ≠ 0` harmonic sector
  *chaoses* on generic coupling, so the harmonic-sector fading-memory conjecture cannot carry the
  memory result — which is why Part 5 stands entirely on the `ω = 0` overdamped QLRO ACF, not the
  harmonic sector.
- **Basin-credit — NULL.** `BASIN_CREDIT_T_2026-07-04.md`: **NULL-noresurrect** — turning on finite-`T`
  Langevin noise does *not* open a readable long smooth temporal credit; the prereg predicted shallow
  barriers would flip it to BRIDGE-RESURRECTS, and they did not (shallow *and* still null). The
  exponential/bowl branch has no long smooth past to read, at any `T`.

These are not caveats appended to a result; several of them *are* the result — they are what fixed the
memory claim onto the `ω = 0` QLRO ACF (Part 5), fenced the drive stack with the legality/composition
bounds, and forced the Edge Law to be constraint-activity rather than interior attraction.

---

## 7.7 The synthesis

The drive stack is **constrained thermodynamics**. CLR ascends the coherence-capital gradient (a
SCHA-dressed renormalization, mean-field, confirmed); the Edge Law shows the ascent presses into a
legality wall whose boundary is exactly the BKT line `2/π`, held there by an active KKT multiplier
`μ > 0` (statics, proven-kernel spine, conditional); T-PD proves the three-timescale loop *rests on
that wall* in reduced form (proven-paper geometry riding a carried a.s. limit, empirically landing on
`K_eff = 2/π`, `μ/η = +0.1131`); and A9′ is the bang-bang controller that realizes the dual dynamics —
CONSOLIDATE rides the floor, NOISE nucleates vortices, ANNEAL cools — time-multiplexing `D` so that EP
learns cold and the substrate escapes hot, all at fixed critical `K`. The cognitive drives (listen,
replay, wander, question) ride on top, legal iff `Σ_α w_α β_α < β_max`, with the memory half validated
(R1, KEY-LIMITED) and the substrate half honestly open (SUBSTRATE-NOT-READOUT). And the wall the loop
rests on is *the same edge* that Part 5 showed carries the power-law third kind of memory. Which gives
the one sentence the whole sector reduces to:

> **The mind is a homeostat holding its own medium at the phase transition where memory and computation
> live.**

---

### Files and provenance (Part 7)

- `foundation/docs/CLR_SCHA_RENORMALIZATION_2026-07-05.md` — CLR = SCHA-half (CLR-RENORMALIZES-CONFIRMED,
  EXPLORATORY-DIAGNOSTIC; commit `6a7c359`); von-Mises→lattice factor of 2; `scha_check.py`.
- `foundation/docs/EDGE_LAW_PINNING_2026-07-04.md` — the statics conditional (repel cert `+0.119208`;
  `BandEdge.lean`, `KKT.lean`, `CLR.lean`, all PROVEN-KERNEL).
- `foundation/docs/TPD_THEOREM_2026-07-05.md` — the reduced-collective T-PD (H1–H10 ledger;
  `ProjectedAscent.lean`, `VortexMarginality.lean`, PROVEN-KERNEL; `l2_precheck.py` lands on the wall).
- `foundation/docs/BAND_INTERSECTION_2026-07-04.md` — PHASE-RESOLVED NESTING (β_crit ≈ 2.7–3.4; C5 rule).
- `lattice_engine/src/a9.rs` — the cycle: enum `:18–29`; defaults `:131–136`; NOISE/ANNEAL D selection
  `:390–418`; `D_topology = π·K·Φ(local_PAS)`, `R₀ = r0_fast(2/π) = 0.303202` `:327–334`.
- `papers/drive_system_derivation/DRIVE_SYSTEM.md` — the cognitive drive stack (`[NEW DERIVATION — to be
  reviewed]` = HYPOTHESIS); LM-14 `α_q = (1+t)^{−0.7}`; LM-06 B_succ steering (`P ≈ 1.0`, MEASURED).
- Refutations: `Z4_KEYSTONE_VERDICT_2026-07-06.md`, `ROUTING_EXPERIMENT_PREREG_2026-07-05.md §5`,
  `CANON_LOCK_2026-07-05.md C3`, `OMEGA_VEHICLE_TEST_2026-07-04.md`, `BASIN_CREDIT_T_2026-07-04.md`.

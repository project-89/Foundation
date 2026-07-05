# OMEGA-RESTORED VEHICLE — theory of the harmonic-sector memory + FROZEN pre-registration (2026-07-04)

**STATUS: THEORY (§1–2, labeled per claim) + FROZEN PRE-REGISTRATION (§3, §1–3 never edited after
this commit). NO RUN in this document — the test is registered, not executed.** This derives the
ω-restored vehicle's free-settle dynamics (the Adler phase-locking-vs-drift transition), names the
concrete marginal memory object (the graph cycle-space circulation of the free-oscillator coupling
graph), and freezes the prediction battery (a)–(d) mirroring `HARMONIC_SECTOR_FRONTIER_2026-07-04.md`
§8, with a mandatory SAME-WORD GUARD.

**Provenance.** Reframing under test: `HARMONIC_SECTOR_FRONTIER_2026-07-04.md` §8 (the ω-restored
vehicle, predictions a–d). ω = 0 baseline it must beat: `BRIDGE_TEST_2026-07-04.md` (at ω = 0, T = 0
the carry is a DISCRETE basin flip; within-basin smooth memory ≈ 0; ‖cross‖/‖diag‖ ≈ 6×10⁻⁶). The
vehicle whose settle we modify: `experiments/ep_vehicle/ep_vehicle.py` (frozen); the Jacobian/BPTT
harness we reuse: `experiments/ep_vehicle/bridge_test.py`. Where ω was clamped to 0:
`EP_KURAMOTO_2026-07-02.md` §2.3(e) and `ep_vehicle.py:174-181` (the settle is pure gradient descent,
no ω term).

**Label discipline** (house style, `EP_VEHICLE_PREREG_2026-07-04.md` §1): DERIVED-STANDARD (textbook
Adler / Floquet / graph-Hodge) / DERIVED (from this substrate's equations) / CONJECTURAL (the memory
lives here) / EMPIRICAL (would be measured by the frozen run) / EXPLORATORY (ω ≠ 0 breaks the
E1/FiniteTempEP gradient premises — the kernel no-backprop guarantees do NOT transfer). Never round
up. A NULL is a result. **We were burned twice — the bridge "holonomy" was backprop (`BRIDGE_TEST`
§T1/T3), the corpus skyrmion was energetic (`TOPOLOGICAL_ELIGIBILITY_TRACE` assessment) — so the
same-word guard (§3.5) is paramount and gates every "marginal" claim.**

---

## 0. What this document establishes

1. **[DERIVED]** The ω = 0 vehicle settle is `θ̇ = −∇H` with an anchor; restoring ω adds a term that
   is **not a gradient** — it is literally the **harmonic 1-form** on the phase torus. The free settle
   then relaxes to a **rotating limit cycle** (racetrack), a shifted **fixed point** (pinned, bowl),
   or **drift** (incoherent), across an Adler transition set by ω relative to the anchor a and the
   coupling K (§1).
2. **[DERIVED]** The concrete marginal memory object is the **cycle-space circulation of the
   free-oscillator coupling graph** — a divergence-free loop current on the free subgraph K₂₄ whose
   capacity is **dim H¹ = β₁ = 253** independent loops. It is **marginal** (Floquet multiplier exactly
   1, a symmetry direction), **topology-protected** (by the loop / winding number, not an energy
   barrier), and **sustained only at ω ≠ 0** (a NESS current; at ω = 0 detailed balance forbids
   persistent currents — it decays) (§2).
3. **[DERIVED — the subtlety honesty]** The marginal mode is **not** the rigid global rotation (the
   anchor `a·sin θ` and the clamped inputs break phase-shift symmetry). It is the **loop circulation**,
   which survives the symmetry breaking because a nonzero winding number is a **topological obstruction
   to pinning** (§2.4).
4. **[FROZEN PREREG]** Predictions (a) carry continuity / near-unit eigenvalue; (b) barrier-free
   persistence; (c) smooth local credit; (d) NULL falsifier — each with a metric, a threshold, and a
   both-way falsifier, plus the mandatory SAME-WORD GUARD proving the near-unit mode is an **exactly-1
   circulation direction**, not a **slow gradient mode** (multiplier merely close to 1) (§3).
5. **[EXPLORATORY, not claimed]** That these sustained currents are learnable, useful, or that the
   engine's memory in fact lives here — CONJECTURAL, downstream of a positive (a)–(c). ω ≠ 0 voids the
   equilibrium theorems; this is honest exploration of the OTHER sector (§3.6, §4).

---

## 1. The ω-restored free settle — Adler transition, the ω scale, the co-rotating frame

### 1.1 The dynamics and where ω = 0 was baked in

The vehicle's free coordinates evolve by the gradient descent `θ ← θ − τ·∇_F(H+βC)`
(`ep_vehicle.py:174-181`, `settle_n`), i.e. at β = 0, for each free i:

    θ̇_i = − ∂H/∂θ_i = Σ_j W_ij sin(θ_j − θ_i) − a·sin(θ_i),    a = 0.25  (ep_vehicle.py:59,168)

with the inputs CLAMPED (`θ_i = φ(token)` for i ∈ IN, `grad_theta` masked at `ep_vehicle.py:180`),
W symmetric with zero diagonal and no input–input bonds (`make_weights`, `:150-155`), W_ij ~
sym-N(0, 0.3²) (`W_SCALE = 0.3`, `:58`). This is exactly the Kuramoto flow **with the natural
frequencies clamped to zero** (`EP_KURAMOTO_2026-07-02.md` §2.3(e), `:220-224`: "Heterogeneous ω
breaks the gradient-flow structure outright … EP requires ω = 0"). Setting ω = 0 makes the RHS a pure
gradient — every racetrack becomes a bowl (`HARMONIC_SECTOR` §1).

**The ω-restored settle** (the object under test — modifies only the drift, not the topology):

    θ̇_i = ω_i + Σ_j W_ij sin(θ_j − θ_i) − a_i·sin(θ_i),    i ∈ FREE,   inputs clamped   (★)

with `ω_i` drawn once per rig (scale σ_ω), and the anchor `a_i` allowed to be reduced on internal
oscillators (§1.6). This is `θ̇_i = ω_i + K·Σ_j sin(θ_j − θ_i) − a·sin(θ_i)` with per-bond K = W_ij.

### 1.2 ω is the harmonic 1-form (why "restore ω" = "open the harmonic sector") [DERIVED-STANDARD]

On the phase torus Tⁿ, a constant drift field `ω·∂_θ` is the archetypal **harmonic 1-form**: it is
curl-free and divergence-free but **not exact** — there is no single-valued potential U on the torus
with `∇U = ω` (a would-be potential `U = ω·θ` is not 2π-periodic). So (★) decomposes exactly as
`flow = (−∇H) + ω`: a **gradient/exact part** (the dissipative settle) plus a **harmonic part** (the
non-decaying circulation). The ω = 0 clamp deleted precisely the harmonic summand — this is the
Helmholtz–Hodge statement of `HARMONIC_SECTOR` §2, made concrete on this substrate. [DERIVED-STANDARD:
Hodge decomposition on Tⁿ.]

### 1.3 Single-oscillator Adler: the anchor pinning threshold [DERIVED-STANDARD]

Strip coupling to isolate the anchor. One free oscillator: `θ̇ = ω − a·sin θ`. This is the **Adler
equation** for an oscillator entrained to a zero-frequency reference of strength a:

- **|ω| < a ⇒ PINNED.** A stable fixed point at `θ* = arcsin(ω/a)` (the anchor holds it). Deformed
  bowl, no rotation, no current. (e.g. ω = 0.1, a = 0.25 → θ* = 0.412 rad — checked.)
- **|ω| > a ⇒ RUNNING.** No fixed point; θ circulates periodically at mean frequency
  `Ω = √(ω² − a²)` (period `2π/√(ω²−a²)`). A limit cycle. (ω = 0.35, a = 0.25 → Ω = 0.245; ω = 0.5 →
  Ω = 0.433 — checked.)
- **|ω| = a**: the saddle-node-on-invariant-circle (SNIC) bifurcation, `Ω → 0⁺` (infinite-period).

So the anchor sets the **first threshold: σ_ω ≳ a = 0.25 to unpin.** [DERIVED-STANDARD: Adler 1946.]

### 1.4 Ensemble locking: the racetrack band a ≲ σ_ω ≲ K_eff [DERIVED-STANDARD + DERIVED]

Reinstate coupling. The free ensemble of 24 oscillators with heterogeneous ω_i and dense symmetric
coupling admits three regimes (Kuramoto / two-oscillator Adler `ψ̇ = Δω − 2K sin ψ`, locked iff
|Δω| ≤ 2K):

| regime | condition (order of magnitude) | free settle | current |
|---|---|---|---|
| **PINNED (bowl)** | σ_ω ≲ a and ≲ clamp pinning | shifted fixed point (ω = 0-like) | none |
| **PHASE-LOCKED (racetrack)** | a ≲ σ_ω ≲ K_eff | **rotating limit cycle** (collective + loop currents) | **sustained** |
| **DRIFT (incoherent)** | σ_ω ≳ K_eff | desynchronized, quasiperiodic/chaotic | no clean marginal |

The upper edge is the Kuramoto/Adler locking scale. For W_ij ~ N(0, 0.3²) on 24 free nodes the
spectral coupling scale is `W_SCALE·√N_free ≈ 0.3·√24 ≈ 1.47` (checked) — so the **racetrack band is
roughly σ_ω ∈ [a, K_eff] ≈ [0.25, 1.5]**, i.e. `σ_ω/a ∈ [1, ~6]`, `σ_ω/K_eff ∈ [~0.17, 1]`. [The band
edges are DERIVED order-of-magnitude; the realized band on this random W is EMPIRICAL — the sweep
§3.1 measures it. The dense-random W synchronization is spin-glass-like, not clean mean-field, so the
band is stated as a scale, not a sharp number.]

### 1.5 The co-rotating frame [DERIVED]

In the phase-locked regime with the anchor removed on the rotating cluster (§1.6), write
`θ_i(t) = Ω t + ϕ_i`. Then `θ_j − θ_i = ϕ_j − ϕ_i` is time-independent and (★) becomes the fixed-point
condition `Ω = ω_i + Σ_j W_ij sin(ϕ_j − ϕ_i)`. **In the frame rotating at Ω the state is a fixed point
`ϕ` plus a persistent uniform phase current Ω** — exactly the `HARMONIC_SECTOR` §8 mechanism ("relaxes
to a rotating PLM; in the co-rotating frame, a fixed point + a persistent phase current"). The carry =
where the ensemble is on that cycle (§2).

### 1.6 SUBTLETY 1 handled — the marginal mode is NOT a rigid global rotation [DERIVED]

Two terms in (★) break the global phase-shift symmetry `θ → θ + c`:

1. **The anchor** `a·sin θ_i` — not invariant; pins phases toward 0.
2. **The clamped inputs** — coupling `W_ij sin(θ_j^clamp − θ_i)` to fixed reference phases pins the
   free phases relative to the input code.

Consequently a **rigid global rotation of all free coordinates is not a symmetry**, so it is **not**
the marginal (Floquet-1) mode of (★) — restoring ω does not simply resurrect the global-phase
Goldstone that clamping deliberately killed (`EP_KURAMOTO` §2.3(a); the clamped-Hessian min-eigenvalue
is strictly positive, `ep_vehicle.py:388` E1 check). **Honest handling, adopted into the rig
(§3.0):** (i) **reduce/zero the anchor on internal oscillators** (`a_int → 0`, keep `a_out` for decode
stability) so the internal cluster can rotate; (ii) **measure clamp-reference-invariant observables** —
loop windings/circulations (§2), which are defined without any external phase reference. The marginal
object we actually look for is therefore the **graph-loop circulation** (§2), which is protected by
topology and survives the anchor + clamp, not the global rotation.

---

## 2. The marginal memory object — the graph cycle-space circulation (SUBTLETY 2)

### 2.1 The free-oscillator coupling graph and its cycle-space dimension [DERIVED]

The free-oscillator coupling graph G_free has **V = 24 free vertices** (16 internal + 8 output,
`ep_vehicle.py:49-53`) and an edge for every free–free bond. Because `make_weights` fills every
allowed pair with a nonzero symmetric weight (`:150-155`), G_free is the **complete graph K₂₄**:

    V = 24,   E = C(24,2) = 276,   β₁ = E − V + 1 = 276 − 24 + 1 = **253**   (checked)

`β₁ = (V−1)(V−2)/2 = 23·22/2 = 253` for a complete graph. **This first Betti number is the capacity of
the durable-continuous-topological memory: dim H¹ = 253 independent loop circulations** (mirrors
`HARMONIC_SECTOR` §6.1). Variants, disclosed:
- **Internal-only K₁₆** (the clean-rig case `a_int = 0`, outputs anchor-pinned): V = 16, E = 120,
  **β₁ = 105** — the cleanest sustained-current candidates (currents entirely off the pinned outputs).
- **Full P-graph** (32 nodes, K₃₂ minus the input–input K₈, E = 468 = P_DIM): connected, **β₁ = 437**.
  The extra 437 − 253 = 184 loops pass through ≥ 1 clamped input; those inputs are **fixed boundary
  references (grounded)**, so those loops are clamp-pinned, not dynamically free. The 253 purely-free
  loops are the marginal candidates. (checked)

**Realized ≤ capacity.** Not all 253 loops carry a sustained current — only those the ω pattern pumps
and the coupling locks. β₁ = 253 is the CAPACITY (upper bound); the realized sustained-current
dimension is the rank of the loop-circulation covariance, an EMPIRICAL number (§3, honest gap §4).

### 2.2 Graph Hodge — on a 1-complex the cycle space IS the harmonic sector [DERIVED-STANDARD]

Orient the edges; let ∂ (V×E) be the incidence matrix and `d = ∂ᵀ` the graph gradient
(`(dθ)_e = θ_head − θ_tail`). The edge space splits orthogonally

    ℝ^E = im(d)  ⊕  ker(∂),     dim im(d) = V − 1,   dim ker(∂) = β₁ = 253.

im(d) is the **gradient/exact** part; ker(∂) is the **cycle space** (divergence-free flows). A pure
graph has **no 2-cells**, so there is no co-exact (curl) part — **ker(∂) is exactly the discrete
HARMONIC sector.** This is the discrete Helmholtz–Hodge of `HARMONIC_SECTOR` §2: gradient ⊕ (nothing) ⊕
harmonic, and the harmonic piece is the loop currents. A **bowl** (tree / simply-connected coupling,
β₁ = 0) has no cycle space and hence no harmonic memory — precisely why the ω = 0 basin theory hit the
wall (`HARMONIC_SECTOR` §2). K₂₄ has β₁ = 253 holes; the memory can live in them. [DERIVED-STANDARD:
graph Hodge / algebraic topology of 1-complexes.]

### 2.3 The observable — divergence-free loop current + winding number [DERIVED]

Define the **bond current** on edge e = (i,j): `J_e = W_ij·sin(θ_j − θ_i)` (the coupling flux, the same
quantity the eligibility trace already tracks, `clr.rs:83-84`). Its node divergence is
`(∂J)_i = Σ_j W_ij sin(θ_j − θ_i) = θ̇_i − ω_i + a_i sin θ_i` (from (★)). Project J onto the cycle space:

    J = d·(potential)  +  J_harm,     J_harm = Σ_{k=1}^{253} C_k · z_k  ∈ ker(∂),

where {z_k} is a basis of independent cycles and **C_k = Σ_{e∈z_k} σ_{z,e} J_e is the loop circulation
around cycle z_k** (a divergence-free loop current — the marginal memory coordinate). Companion
discrete-topological label: the **winding number** `n_z = (1/2π) Σ_{e∈z} σ_{z,e}·prin(θ_head − θ_tail)
∈ ℤ` (prin = principal branch in (−π,π]); n_z counts the phase vortices threading loop z.

- **{C_k}** — continuous, real: the *magnitude/phase* of the sustained circulation (the marginal
  Floquet coordinate — durable + continuous).
- **{n_z}** — discrete, integer: which winding sector (topological — a barrier-protected cliff, but
  protected by the **loop**, not an energy wall).

### 2.4 Winding = topological obstruction to pinning (resolves the anchor tension) [DERIVED]

Why the loop circulation survives the anchor + clamp where the global rotation does not: **a
configuration with n_z ≠ 0 cannot be a static, fully-relaxed fixed point of the anchored dynamics.**
Zero current at every bond would need every `sin(θ_j − θ_i) = 0` and every `sin θ_i = 0`
simultaneously; but a nonzero winding forces at least one frustrated bond (the phases cannot all align
around a wound loop). So in a nonzero-winding sector the system is **obstructed from settling** — it
either (a) **sustains a circulating current** when ω ≠ 0 pumps it against dissipation, or (b) at ω = 0
**phase-slips to unwind** over a Kramers barrier (§2.6). The winding number supplies the topological
protection; the ω drive supplies the sustaining; the continuous where-on-the-cycle phase is the
marginal Floquet mode. **This threads all three subtleties at once** — protection without a global
symmetry, continuity without a ripple, durability without a cliff.

### 2.5 Floquet: the marginal multiplier is EXACTLY 1 (SUBTLETY 3) [DERIVED-STANDARD]

On a limit cycle `θ*(t)` of the autonomous flow `θ̇ = f(θ)` (here f = (★)), the tangent `f(θ*(t))` is a
periodic solution of the variational equation `v̇ = Df(θ*(t))·v` — so it is a Floquet eigenvector with
multiplier **exactly 1**. This is a theorem, not a fit: it is the Goldstone mode of time-translation
along the orbit. The transverse multipliers are `< 1` iff the cycle is attracting (the robustness —
`HARMONIC_SECTOR` §3). Thus:

- **The along-cycle phase** (where on the racetrack; the C_k circulation phase) — multiplier **= 1**,
  undamped, continuous. Durable + learnable at once.
- **Transverse directions** — multiplier `< 1`, contracting. Robust without a wall.

**The danger this section exists to flag:** at ω = 0 the settle is a stable fixed point whose
per-step carry Jacobian `I − τ·H_FF` has slowest eigenvalue `ρ = 1 − τ·μ_min ≈ 0.998`
(μ_min ≈ 0.049, τ ≈ 0.044, checked). That 0.998 is **close to 1 but is a decaying gradient mode**
(a soft-Hessian direction), and over a full N*-step window it dies to `ρ^{N*} ≈ 0.005` (E1-null,
`BRIDGE_TEST` §5; checked `0.99781^2421 = 5.0×10⁻³ = ε/C₀`). **Mislabeling that 0.998 slow gradient
mode as "the marginal phase mode" is the exact same-word trap** we must guard against (§3.5).

### 2.6 Sustained only at ω ≠ 0 — NESS vs equilibrium [DERIVED-STANDARD + DERIVED]

**Equilibrium (ω = 0) has no persistent currents.** Gradient flow at detailed balance carries zero
steady bond current: at a fixed point θ̇ = 0, and even a frozen wound state (n_z ≠ 0 metastable) has
`J_e = W_ij sin(θ_j−θ_i)` summing to zero circulation on the relaxed branch — a **static** configuration,
no live current. Empirically this is the `BRIDGE_TEST` finding: at ω = 0 the smooth carry channel is
the E1-null (‖Φ‖ → 0, within-basin smooth distance ≈ 0, §T4/§5); the only surviving memory is the
discrete basin (a cliff). **Circulation decays at ω = 0.** [DERIVED-STANDARD: detailed-balance ⇒
zero-current; EMPIRICAL anchor: `BRIDGE_TEST` §4-5.]

**Non-equilibrium steady state (ω ≠ 0) sustains circulation.** The drift pumps steady loop currents
`C_k ≠ 0` against dissipation — a dissipative structure kept alive by entropy export (`HARMONIC_SECTOR`
§5). The circulation is the durable-continuous-topological memory **because it is driven**, not stored.
[DERIVED from (★); the "memory lives here" is CONJECTURAL until §3 (a)-(c) fire.]

### 2.7 The marginal memory object, defined precisely enough to measure

> **The MARGINAL MEMORY OBJECT** = the **divergence-free loop-current field `J_harm ∈ ker(∂)` on the
> free-oscillator coupling graph K₂₄**, coordinatized by the **β₁ = 253 independent cycle circulations
> `C_k = Σ_{e∈z_k} σ_{z,e}·W_{e}·sin(Δθ_e)`**, whose dynamical signature is a **carry-map / Poincaré
> return-map eigenvalue of modulus exactly 1** (the along-cycle Floquet mode, §2.5), whose eigenvector
> lies in the **rotational/flow sector** (aligned with the limit-cycle tangent `f(θ*)`, orthogonal to
> the ω = 0 gradient soft mode), and which is **sustained only at ω ≠ 0** (nonzero steady C_k; C_k → 0
> at ω = 0). The companion discrete label is the winding-number sector `{n_z} ∈ ℤ^{253}`.**

This is the object §3 measures; §3.5 is the guard that the modulus-1 mode is genuinely this, not the
0.998 gradient impostor.

---

## 3. FROZEN PRE-REGISTRATION — predictions (a)–(d) + SAME-WORD GUARD

**Freeze semantics** (`EP_VEHICLE_PREREG_2026-07-04.md` §1, `T5_RESCUE` ERRATA-3): §1–3 are frozen at
this commit; the run is GATED on this file being git-committed BEFORE launch; a smoke record and the
verdict are appended below the freeze line and never edit above it. All thresholds below are frozen;
both-way falsifiers are stated; **AMBIGUOUS is reported loudly and never relabeled.** No run in this
document.

### 3.0 The ω-restored vehicle rig (what is modified; frozen parameters)

Reuse `ep_vehicle.py` verbatim EXCEPT: (i) add ω to the free drift — `grad_theta` returns `g` and the
settle becomes `θ ← θ + τ·(ω_free − g)` on free coords (one added constant vector `ω`, IN masked);
(ii) allow `a_int` (anchor on the 16 internal) to be swept, keeping `a_out = 0.25` for decode
(§1.6). The carry-map Jacobian, BPTT oracle, JVP transport, and settle are the FROZEN `bridge_test.py`
machinery (`window_jacobian` `:204`, `oracle_gradients` `:170`, `jvp_through` `:119`, `settle_traj`
`:98`), with ω added identically inside the settle step. Frozen controls:

- **ω pattern:** `ω_i ~ N(0, σ_ω²)`, drawn once per seed from a frozen sub-seed; the sweep variable
  is σ_ω ∈ {0 (baseline), 0.1, 0.25, 0.5, 1.0, 1.5, 3.0} (spanning pinned → racetrack → drift, §1.4).
- **anchor sweep:** a_int ∈ {0.25 (as-is), 0.05, 0} × a_out = 0.25 fixed.
- **seeds** {42, 43, 44}; **M-window chains** as in `bridge_test.py`; T = 0 deterministic primary.
- **regime read-out per (σ_ω, a_int):** classify PINNED / LOCKED / DRIFT from the settled free
  trajectory (does θ_free reach a fixed point / a common-Ω limit cycle / desync) — recorded, not fit.

The ω = 0, a_int = 0.25 cell reproduces `BRIDGE_TEST`/`EP_VEHICLE_VERDICT` exactly and is the baseline
every prediction is measured *against*.

### 3.1 (a) CARRY CONTINUITY — a near-UNIT marginal eigenvalue the ω = 0 map lacks

**Object.** `J_carry` (24×24) = ∂(carried-out free state)/∂(carried-in free state) over one ω-restored
window settle, built by the FROZEN forward JVP columns (`bridge_test.py:window_jacobian`, `:204`, with
ω in the settle). Eigendecompose; `λ_lead` = eigenvalue of maximum modulus, `v_lead` its eigenvector.

**Metric.** `M_a(σ_ω, a_int) = mean over sampled windows of |λ_lead|`, reported as a curve vs σ_ω, with
the full spectrum and the spectral gap `|λ_lead| − |λ_2|` recorded.

**Frozen thresholds (both-way).**
- **PASS (marginal mode present):** ∃ a (σ_ω, a_int) cell in the LOCKED band (§1.4) with
  `M_a ≥ 0.98` **AND** the ω = 0 baseline `M_a ≤ 0.05` (the E1-null; measured ‖Φ‖ median ≈
  1.4–2.9×10⁻⁵ over a window, `BRIDGE_TEST` §5). The contrast `M_a(locked) − M_a(0) ≥ 0.9` is the
  headline. **This PASS is provisional until the §3.5 guard clears it.**
- **NULL (no marginal mode):** `M_a ≤ 0.05` for ALL swept cells (the carry map never retains a
  near-unit mode) → prediction (a) FAILS → contributes to falsifier (d).
- **AMBIGUOUS:** `M_a` lands in (0.05, 0.98) with no clean band, or the locked-regime classification
  disagrees across seeds such that dropping one seed flips PASS↔NULL → reported, not relabeled.

**Reading.** At ω = 0 (and in the PINNED band, σ_ω ≲ a_int) the settle is a converged fixed point and
`|λ_lead| = ρ^{N*} ≈ 0.005` — no near-unit mode. Crossing the Adler threshold into LOCKED, the settle
lands on a limit cycle and `|λ_lead| → 1` (the along-cycle Floquet mode). The **jump in M_a at the
Adler transition** is the (a)-signal.

### 3.2 (b) BARRIER-FREE PERSISTENCE — persistence grows without a deepening energy barrier

**Objects.** (1) circulation decay rate `γ = −d log|C_k(t)|/dt` after seeding a loop circulation
(set a winding in a cycle sector, evolve (★), track the loop current C_k); persistence time
`τ_mem = 1/γ` (or the survival window at T = 0). (2) energy barrier `ΔE_slip` = the saddle energy
between the seeded winding sector and the adjacent (n_z ∓ 1) sector along the minimal unwinding path
(NEB/string on H; softest-bond proxy `≈ 2·min_{e∈z} W_e`). (3) drive proxy = σ_ω (and the locked-cycle
transverse Floquet contraction ρ_⊥).

**Metric (the separation).** Sweep σ_ω (drive) and coupling scale (which moves ΔE_slip)
INDEPENDENTLY; report the two partial dependencies of `log τ_mem`:
`∂ log τ_mem/∂(drive) |_{ΔE fixed}` and `∂ log τ_mem/∂ΔE |_{drive fixed}`.

**Frozen thresholds (both-way).**
- **PASS (topology/NESS persistence, barrier-free):** in the LOCKED band, `τ_mem` grows with the drive
  at FIXED ΔE_slip — `∂ log τ_mem/∂(drive)|_{ΔE} > 0` — AND `τ_mem` is decoupled from the barrier:
  partial correlation of `log τ_mem` with ΔE_slip controlling for drive `|r| ≤ 0.2`, while the partial
  with drive controlling for ΔE_slip `≥ 0.5`. Concretely: the circulation persists (large τ_mem) in a
  cell where ΔE_slip is SMALL but the drive is in the locked band.
- **NULL (Kramers persistence):** `τ_mem` tracks ΔE_slip only (partial with ΔE ≥ 0.5, partial with
  drive ≤ 0.2, `τ_mem ~ exp(ΔE/T)`) and is flat in the drive → the persistence is a barrier, the
  reframing is wrong for (b) → contributes to falsifier (d).
- **AMBIGUOUS:** both partials moderate / seed-inconsistent → reported, not relabeled.

**Temperature discipline (NAMED SLOT — ARM-T, `EP_VEHICLE_PREREG` §8 precedent).** The T = 0
deterministic version is PRIMARY: it separates a *sustained live current* (ω ≠ 0: nonzero steady C_k)
from a *static frozen winding* (ω = 0: C_k → 0 even if n_z is frozen) — the equilibrium-no-current
discriminator (§2.6), which needs no noise. The Kramers-rate `τ_mem ~ exp(ΔE/T)` comparison is cleanest
at T > 0; it may be added ONLY by a pre-launch amendment that records T_op and its settle budget.
Absent that amendment the slot stays EMPTY and no finite-T claim is made. No post-hoc T arms.

### 3.3 (c) SMOOTH LOCAL CREDIT — cross-block credit becomes non-negligible and forward-readable

**Metric c1 (magnitude).** `‖G_cross‖/‖G_diag‖` from the FROZEN BPTT oracle (`bridge_test.py:
oracle_gradients`, `:170`, ω in the settle), the cross-block temporal gradient relative to the
within-block diagonal. **ω = 0 baseline ≈ 6×10⁻⁶** (E1-null, `BRIDGE_TEST` §4, referee caveat 4).
- **PASS:** in the LOCKED band `‖cross‖/‖diag‖ ≥ 1×10⁻²` (≥ ~1000× the ω = 0 value) — the carry now
  transmits smooth gradient because ‖Φ‖ no longer collapses (the Floquet-1 mode survives the window).
- **NULL:** stays `≤ 1×10⁻⁴` across the sweep → no smooth cross channel → falsifier (d).

**Metric c2 (local readability — the real prize).** `cos(forward eligibility, G_cross^oracle)`, where
the forward eligibility is the NO-BACKPROP forward-transported carry sensitivity (JVP through the
ω-restored settle, `bridge_test.py:ep_forward_transport_jvp` `:231` / FD-grounded `:241`) — a local,
forward, no-adjoint read. **ω = 0 baseline ≈ 0** (`BRIDGE_TEST` T2 R = 0; the local lab-gauge shortcut
is inconsistent, cos −0.196/+0.054/+0.452, §T1). At ω ≠ 0 the forward Jacobian ‖Φ‖ is O(1) (Floquet-1),
so a forward eligibility trace carries real cross-window credit.
- **PASS:** in the LOCKED band `cos ≥ 0.5` (STRONG if ≥ 0.9), consistent across ≥ 2/3 seeds.
- **NULL:** `cos ≤ 0.1` across the sweep → the local read carries no cross credit → falsifier (d).
- **AMBIGUOUS:** cos ∈ (0.1, 0.5) or seed-inconsistent → reported, not relabeled.

**Honesty carry-over (does NOT change the metric).** Causality is unchanged by ω: the carry is still a
one-way handoff (`BRIDGE_TEST` T5), so a *downstream* nudge still cannot recompute an *upstream*
window (that read is identically 0). The (c2) object is therefore the FORWARD-mode eligibility
(RTRL-direction, carried with the state), not the backward endpoint read that T2 refuted — this is the
honest sense in which credit becomes "locally readable" at ω ≠ 0.

### 3.4 (d) NULL FALSIFIER — the reframing is wrong for this substrate

**Fires iff:** (a) NULL (no near-unit marginal mode, M_a ≤ 0.05 everywhere) **AND** (b) NULL
(persistence is Kramers-barrier, not drive/topology) **AND** (c) NULL (‖cross‖/‖diag‖ ≤ 1×10⁻⁴ and
forward-eligibility cos ≤ 0.1). **Then:** restoring ω yields no harmonic-sector memory on this
substrate — the durable-vs-differentiable tension (`HARMONIC_SECTOR` §1: durable ⇒ cliff, continuous ⇒
ripple) STANDS, and the reframing does not rescue it here. Recorded as a pre-registered NEGATIVE, as
`BRIDGE_TEST`/`EP_VEHICLE_VERDICT` recorded theirs. A NULL is a result.

### 3.5 SAME-WORD GUARD (MANDATORY, PARAMOUNT) — exactly-1 circulation vs slow gradient mode

Any (a)-PASS is VOID unless the near-unit eigenvalue passes ALL THREE prongs. This is the gate that
"marginal" means the §2.7 circulation object, not a `ρ = 0.998` slow gradient mode dressed up
(the trap that sank the bridge and the skyrmion — same word, different object).

1. **Modulus-1 precision (symmetry-pinned, not merely close).** The along-cycle Floquet mode sits at
   `|λ| = 1` to numerical precision because it is protected by the exact time-translation symmetry of
   the autonomous flow (§2.5). **Require `|1 − |λ_lead|| ≤ 1×10⁻³` on the FULL-WINDOW carry map (or the
   true Poincaré return map), AND that this pinning is STABLE as σ_ω and W vary within the locked band**
   (it does not drift with μ_min). A slow gradient mode fails this: its per-step value 0.998 dies to
   `ρ^{N*} ≈ 0.005` over the full window (so a full-window `|λ| ≈ 1` cannot be the gradient mode), and
   where a residual soft mode lingers near 1 it TRACKS μ_min (drifts as W changes), it is not pinned.
2. **Rotational-sector alignment (not the gradient soft mode).** `cos(v_lead, f(θ*)) ≥ 0.9` (aligns
   with the limit-cycle tangent `f = θ̇` from (★)) **AND** `|cos(v_lead, u_soft)| ≤ 0.3`, where
   `u_soft` = the softest eigenvector of the ω = 0 free Hessian `H_FF` at the corresponding pinned
   fixed point (`ep_vehicle.py:hessian_free`, `:196`). A slow gradient mode is the inverse:
   `cos(v_lead, u_soft) ≈ 1`, `cos(v_lead, f) ≈ 0`.
3. **Sustained-current / NESS content (vanishes at ω = 0).** The steady bond current `J*` of the mode's
   state must carry O(1) divergence-free (cycle-space) content — `‖P_{ker∂} J*‖ / ‖J*‖ ≥ 0.3` at ω ≠ 0
   (a genuine loop current, §2.3) — **AND this must collapse at ω = 0** (‖P_{ker∂} J*‖ → 0; no
   persistent current at equilibrium, §2.6). A conserved gradient quantity would persist at ω = 0 too;
   a driven circulation cannot. This is the deepest guard: it proves the memory is the *driven NESS
   current*, not an equilibrium invariant.

**A near-unit eigenvalue that fails ANY prong is declared a SLOW GRADIENT MODE, not a marginal
circulation — (a) is NULL for that cell, regardless of M_a.** No exceptions, no post-hoc reweighting.

### 3.6 Guardrails (the honest scope)

ω ≠ 0 **breaks the E1/FiniteTempEP gradient premises** (`EP_KURAMOTO` §2.3(e); no energy descends, no
Lyapunov function). Therefore: (i) the equilibrium no-backprop guarantees and the FiniteTempEP
gradient-equality (`EP_VEHICLE_VERDICT` §2, cos = 1.0) do NOT transfer — nothing here claims the kernel
theorems extend; every (a)–(c) number would be **EMPIRICAL/EXPLORATORY**, measured on the OTHER sector.
(ii) The BPTT oracle is still well-defined (it differentiates the deployed ω-restored computation);
"credit" (c) is measured against THAT, not against a gradient of any energy. (iii) No Floquet
multiplier is *asserted* to be 1 — the theorem says the cycle-tangent is Floquet-1 *if a stable cycle
exists*; whether the ω-restored settle reaches one on this random W is EMPIRICAL (§3.1 classifies it).
(iv) `HARMONIC_SECTOR` §7's honest difficulty stands: non-gradient oscillatory dynamics can be chaotic
and resist convergence proofs — the DRIFT regime (§1.4) is expected to be uninformative, and is
reported as such, not forced.

---

## 4. Honest gaps carried forward

1. **Capacity ≠ realized.** β₁ = 253 (K₂₄) is the loop-memory CAPACITY; the realized sustained-current
   dimension (rank of the C_k covariance / count of clean modulus-1 modes) is unmeasured and expected
   `≪ 253` (locking couples loops). Reporting the realized rank is part of (a), not assumed.
2. **Band is a scale, not a number.** The racetrack band `[a, K_eff] ≈ [0.25, 1.5]` is DERIVED
   order-of-magnitude; dense-random-W synchronization is spin-glass-like, so the true band edges are
   EMPIRICAL (§3.1 sweep). The transition may be smeared, not sharp.
3. **Anchor surgery changes the vehicle.** Setting a_int = 0 (§1.6) alters the certified N* and the
   landscape the `EP_VEHICLE_VERDICT` measured — the ω-restored rig is a DIFFERENT dynamical system
   from the frozen ω = 0 vehicle; comparisons are at matched (σ_ω, a) cells, and the a_int = 0, ω = 0
   cell is the correct baseline for the a_int = 0, ω ≠ 0 cells (not the a = 0.25 verdict numbers).
4. **T = 0 only (primary).** The Kramers-vs-topology separation (b) is sharpest at T > 0; the primary
   T = 0 version separates live-current vs frozen-winding but not the full Arrhenius law. The T > 0 arm
   is a named, empty, pre-launch-only slot (§3.2).
5. **Usefulness is downstream and unclaimed.** That sustained currents are *learnable* or that the
   engine's memory *lives* here is CONJECTURAL; it is not tested here and not entailed by (a)–(c). A
   positive (a)–(c) opens the door (`HARMONIC_SECTOR` §8 close); it does not walk through it.
6. **Winding-number wraparound.** The n_z integers depend on the principal-branch cut; seeding /
   reading windings must fix a consistent branch (recorded in the rig), else n_z is ill-defined near
   Δθ = ±π (exactly where phase slips live).

## 5. Status ledger

| claim | label |
|---|---|
| ω = 0 settle = gradient flow + anchor; ω-restore adds the harmonic 1-form (not a gradient) | DERIVED (`ep_vehicle.py:174-181`, `EP_KURAMOTO` §2.3e) |
| Adler transition: pinned (σ_ω<a) / locked limit cycle (a≲σ_ω≲K_eff) / drift (σ_ω>K_eff) | DERIVED-STANDARD (Adler/Kuramoto); band edges EMPIRICAL |
| free-graph K₂₄, β₁ = 253 = dim H¹ = loop-memory capacity (105 internal-only, 437 full) | DERIVED (checked) |
| cycle space = discrete harmonic sector (graph Hodge, no 2-cells) | DERIVED-STANDARD |
| marginal mode = along-cycle Floquet multiplier exactly 1; transverse < 1 | DERIVED-STANDARD (variational equation) |
| winding n_z ≠ 0 = topological obstruction to pinning (survives anchor + clamp) | DERIVED |
| circulation sustained only at ω ≠ 0 (NESS); decays at ω = 0 (no equilibrium current) | DERIVED-STANDARD + EMPIRICAL anchor (`BRIDGE_TEST` §4-5) |
| marginal ≠ rigid global rotation (anchor + clamp break phase symmetry) | DERIVED (subtlety 1) |
| predictions (a)-(d) metrics/thresholds/both-way falsifiers | FROZEN PREREG (this doc §3) |
| same-word guard: modulus-1 precision + rotational sector + NESS-current-vanishes-at-ω=0 | FROZEN PREREG (§3.5), PARAMOUNT |
| ω ≠ 0 voids E1/FiniteTempEP; (a)-(c) numbers would be EMPIRICAL/EXPLORATORY | EXPLORATORY (labeled, `EP_KURAMOTO` §2.3e) |
| sustained currents learnable / engine memory lives here | CONJECTURAL (not tested; §4) |

---

*(§6 SMOKE RECORD and §7 RESULTS are appended after their runs; nothing above this line changes.
The run is GATED on this file being git-committed BEFORE launch. NO RUN was performed in producing
this document.)*

---

## 7. RESULTS (appended 2026-07-04, after the git-committed freeze `62841d3`)

**Run executed.** Rig `experiments/ep_vehicle/omega_vehicle_test.py`; results
`experiments/ep_vehicle/omega_vehicle_results.json` (63 cells, 183.7 s, deterministic); full write-up
`docs/OMEGA_VEHICLE_TEST_2026-07-04.md`.

**FROZEN VERDICT: PARTIAL** — ω restore opens the non-equilibrium sector (diagnosis confirmed: PINNED
→ sustained current, E1-null broken) but that sector is **chaotic drift, not the pre-registered clean
limit cycle** (positive claim refuted).

- **(a)** 0 of 31 near-unit-eigenvalue cells clear the §3.5 same-word guard. Baseline M_a ≤ 7.5×10⁻³⁵
  (E1-null); near-unit M_a = chaotic Lyapunov explosion (up to 3×10³⁹). Best guard near-miss:
  monodromy modulus 1.0025 (prong 1) contaminated by the ω = 0 gradient soft mode (|cos u_soft| = 0.47,
  prong 2); the clean-rotational cell is *expanding* (modulus 1.15). No symmetry-pinned Floquet-1 mode.
- **(b)** live current YES (‖θ̇_int‖ 4×10⁻¹⁵ → 2.4, collapses at ω = 0); barrier-free MARGINAL
  persistence NO (positive Lyapunov, perturbations grow ×5000).
- **(c)** ‖cross‖/‖diag‖ rises from 6.9×10⁻¹⁴ but EXPLODES chaotically (6×10¹⁰⁹); forward-eligibility cos
  NULL (median 0.029).
- **(d)** literal NULL-falsifier does not fire (ω ≠ 0 verifiably changes the sector) → PARTIAL.

The Adler racetrack band [a, K_eff] ≈ [0.25, 1.5] does NOT exist on dense random spin-glass W with
clamp + anchor pinning (PINNED → chaos), robust across 3 seeds × 3 anchors AND an internal-only-ω
best-shot probe (`omega_vehicle_explore.json`). Prong-3-literal was found dimension-confounded on the
near-complete free graph (reported, not relabeled; guard verdict driven by prongs 1 & 2). Honest gaps
§4 stand; §6 SMOKE RECORD folded into the results doc.

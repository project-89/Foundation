# FRONTIER PROPOSAL — the topological eligibility trace: holonomy as the temporal-credit variable (2026-07-04)

**STATUS: TESTED 2026-07-04 → the no-backprop bridge is REFUTED; a genuine EP piece survives at
range-1 (abelian); the dominant carry credit is a DISCRETE BASIN FLIP, not a smooth holonomy — which
REDIRECTS the frontier (see the VERDICT box below).** The original proposal (a hypothesis with a named
theorem to prove and named ways to fail) is preserved intact below §1; the derive→test→referee result
sits on top.

> ## VERDICT (bridge theorem, `BRIDGE_TEST_2026-07-04.md`, workflow derive+synth+test+referee, referee-reproduced)
>
> **The gauge-pinned bridge theorem is REFUTED as a NO-BACKPROP object — and the refutation is highly
> informative.** Layered:
> - **PASS (STANDARD, confirmed cos=1.0):** (A) the within-block *equilibrium* gradient IS a local
>   free/nudge two-phase contrast, no backprop (FiniteTempEP). (B) the cross-block gradient IS an
>   adjoint-holonomy expression `G_cross = Σ g_bᵀ Φ_b…Φ_{a+1} B_a`, `Φ = 𝒯exp(−∫H_FF)` the path-ordered
>   holonomy of the connection `J = −H_FF`. **But this "holonomy" is the ADJOINT — i.e. backprop:** the
>   test measured `cos(reverse-costate, forward-Jacobian-transpose) = 1.0` to 4e-16. The geometric word
>   adds zero computational content.
> - **CRITICAL CORRECTION:** the connection is `J = −H_FF` (minus the E1 grounded weighted Laplacian) —
>   a **GL(F,ℝ) tangent-space / Jacobi holonomy, NOT the SU(2)/SO(3) frame holonomy** the proposal
>   named. Same word, different object. The frame-sector SU(2) bridge (§3) is neither used nor delivered.
> - **REFUTED (the conjecture):** the free/nudge carry-region difference does NOT give `G_cross` locally.
>   Single-contrast endpoint estimator `R = 0.00` all seeds (the E1 endpoint-null: converged fixed points
>   forget their carry-in). The only local+no-backprop regime is **range-1 with the symmetric single-step
>   Jacobian — which is ABELIAN (order-blind), a scalar eligibility trace, zero non-abelian advantage.**
>   Range ≥2 (where order-sensitivity is real — commutator ≈ 0.2, OPERATIVE) needs the O(N*) sweep =
>   backprop-in-disguise; no gauge fixes it (the gauge no-go bites).
> - **THE REDIRECT (the useful finding):** on this deep-basin vehicle the smooth cross-block gradient is
>   exponentially negligible (`‖Φ‖ ≈ 1e-5`, `‖cross‖/‖diag‖ ≈ 6e-6`). The behavioral carry deficit is a
>   **DISCRETE BASIN FLIP** — within-basin smooth distance ≈ 0, basin-flip distance O(1) rad, flip rate
>   0.17–0.5 — captured by NO smooth holonomy (EP or backprop). **Temporal memory here is a discrete
>   attractor-selection (π₀-like) quantity, not a smooth-path (π₁) winding.** The topological intuition
>   was right in spirit (memory is discrete/robust/topological) but the object is basin-label, not holonomy.
> - **OPEN (named):** the T>0 nonequilibrium correction (Angle 2's entropy-production term) is UNTESTED
>   (T=0 makes it identically zero); the frame-sector SU(2) holonomy remains unexamined as a *separate*
>   object. Both carried honestly, neither load-bearing for the refutation.

---

**ORIGINAL PROPOSAL (preserved as banked; STATUS at time of writing: PROPOSED / CONJECTURE).** This
banks the concrete candidate for the temporal-credit frontier that the EP-vehicle verdict opened
(`EP_VEHICLE_VERDICT_2026-07-04.md`: EP nails the equilibrium gradient — cos(ĝ_EP, implicit)=1.0 —
but underperforms BPTT specifically on the recurrent CARRY, i.e. cross-block temporal credit, which
lies outside the equilibrium theorem). Source: LM-side proposal, 2026-07-04, adopted-in-substance.
This document exists to make the idea checkable and to keep its cautions first-class — it is a
hypothesis with a named theorem to prove and named ways to fail, not a result.

---

## 1. The problem, stated precisely

FiniteTempEP (kernel-certified, `FiniteTempEP.lean`) gives credit through SPACE: the loss gradient
at each edge is the difference in equilibrium correlations between the free settle and the nudged
settle, ∂_K⟨L⟩ = (nudge-response of ⟨∂_K H⟩). It is an EQUILIBRIUM statement — a fixed-clamp
quantity. The recurrent vehicle's carry couples successive settles ACROSS block boundaries; the
credit that must flow backward through that carry is a TEMPORAL quantity the equilibrium theorem does
not address (the QS/adiabatic frontier: "settle at fixed clamp" holds within a block; the carry links
between blocks). The verdict localized EP's entire deficit here. **We need a variable that assigns
credit through time.**

## 2. What temporal credit actually requires — and why winding is the object

A temporal-credit variable must be:
- **(a) trajectory-integrating** — it summarizes *how we got here*, not just *where we are*;
- **(b) noise-robust** — the substrate is warm (β = K/D finite); a stored scalar drifts;
- **(c) order-sensitive** — "A then B" must credit differently than "B then A".

The standard answer, a **decaying scalar eligibility trace** (neuroscience/RL), gets (a) and fails
(b) and (c): it is a fading tag — noise-vulnerable, and order-blind (it knows *how recently*, never
*in what sequence*).

**Winding hits all three by construction:**
- (a) — a winding number is literally a path integral, ∮dθ, the phase accumulated ALONG the
  trajectory. Trajectory-integrating is its definition.
- (b) — it is a topological invariant: an integer that cannot drift under smooth noise, changing only
  on discrete phase-slip events. This is *the* reason topological quantities are how information
  survives in a noisy analog medium. The memory is IN THE TRAJECTORY, not parked in a value that
  decays.
- (c) — here is the crux, and it is why the proposal must reach for the WHOLE group, not a single
  phase. See §3.

## 3. Why non-abelian (SU(2)/SO(3)) is the load-bearing choice, not a decoration

- **U(1) winding** (a single phase wrapping — the ordinary BKT vortex) COUNTS. Windings add
  commutatively ⇒ an order-blind running total. Noise-immune memory, but it cannot tell sequence
  from sequence. **A counter.**
- **Non-abelian SU(2) winding** — the holonomy, the path-ordered exponential of an su(2)-valued
  connection around the trajectory — does not merely count: because SU(2) elements do not commute,
  the path-ordering is RECORDED in the result. "A then B" lands at a different group element than
  "B then A". **A sequence-recorder.**

One-line statement of the idea: *an eligibility trace with infinite memory (topological — does not
decay) and, in the SU(2) case, order-sensitivity (non-commutative — records the sequence)* — the two
things the scalar trace lacks. Non-abelian holonomy is a noise-robust sequence recorder where abelian
winding is only a noise-robust counter.

## 4. THE CENTRAL CONJECTURE (the theorem to prove)

> **Temporal credit = the difference in non-abelian holonomy between the free trajectory and the
> nudged trajectory, read at each coupling.**
>
> ΔW = W_holonomy[nudged trajectory] − W_holonomy[free trajectory], per edge, computes the
> cross-block temporal gradient — the way FiniteTempEP's correlation-difference computes the spatial
> gradient.

If it holds: a SINGLE two-phase rule (same free/nudge protocol) assigns credit on BOTH axes — two
readouts of one physics. Correlation-difference → credit through space; holonomy-difference → credit
through time. This is precisely a **topological eligibility trace**: the physical/thermodynamic
eligibility object the ledger flagged as the temporal frontier, now with a concrete form. And it is
the right *kind* of mechanism by this arc's repeated lesson — the phases in the recurrent vehicle
ALREADY wind; this reads a quantity the dynamics produce, it does not bolt on a memory. **Precise
status (companion inventory, Q3):** the substrate PRODUCES winding (PROVED as substrate structure —
`UNIVERSAL_PLM_MANIFOLD.md:965` Thm 6.3; computed in the physics binaries) but the deployed
Living-Mind readout DISCARDS it (a thin 2-layer MLP on a `last_phase_delta` scalar — winding never
reaches logits). So the memory is genuinely in the trajectory (not bolted on), but the READOUT that
reads it must be BUILT — this is exactly the **§12.8 "PLM/winding readout" sub-direction-1, proposed
since ~2026-06-01 and never implemented.** The proposal gives that standing open item its first
concrete job: not just "read winding," but "read the free/nudge holonomy DIFFERENCE as temporal
credit."

## 5. THE GATING QUESTION (resolve before anything else)

**Which winding does the α work actually use — abelian U(1) BKT-vortex winding (a counter, too weak
for temporal credit), or non-abelian SO(3)/SU(2) holonomy (a sequence-recorder, exactly what is
needed)?**

This decides whether the α "winding remembers" precedent TRANSFERS at all. The ledger has both a
U(1) BKT-vortex thread and an SO(3) rotor thread (and there are TWO distinct "R₀" functions in the
corpus — von Mises I₁/I₀ vs SO(3) a₁/a₀ — which the bessel_ratios cert deliberately keeps separate).
If the α value runs through U(1)/von-Mises machinery, the precedent gives a *counter*, and the
SU(2)/SO(3) holonomy temporal credit needs is a SEPARATE object (living in the frame/Dirac sector)
that would need its own theorem to connect — same word, not yet same object. If it runs through the
non-abelian sector, the precedent is much closer to load-bearing.

**VERDICT (2026-07-04, kernel-level audit, file:line evidence): the α value is U(1)/von-Mises — a
COUNTER. The precedent does NOT transfer. BUT the order-sensitive object exists elsewhere in the
corpus, and the corpus independently confirms non-abelian = order-sensitive.**

**(i) The α VALUE runs through the abelian U(1)/von-Mises sector — kernel-certified.** The
`1/R₀⁴ → 118` skeleton uses the von Mises mean-resultant `R₀ = I₁(K)/I₀(K)` (the 2D-XY / U(1)
function): `Bessel.lean:27` defines it and names it the von Mises order parameter; `R0Interval.lean:332`
proves `1/R₀⁴ ∈ (118.1,118.6)` on *that* R₀; `bessel_ratios_cert.py:11-15` exists specifically to keep
it apart from the SO(3) `a₁/a₀` and pins `alpha_D = (I₁/I₀)⁴` to the von Mises one; `paper.tex:167`
concurs. The α "remembering" object is the **abelian integer vortex winding** `n ∈ ℤ` from
`π₁(S¹) = ℤ` (`paper.tex:451,523,555`; the VP screening is a sum over closed integer-charge flows,
character expansion `tₙ = Iₙ/I₀`, hexagon `R₀⁶` vortex). Integer charges commute ⇒ **order-insensitive
counter**, exactly the too-weak kind.

**(ii) CORRECTION to the framing (the two-R₀ trap, sprung).** The value **0.30320246 is the VON MISES
(U(1)) `I₁/I₀` at K=2/π** — NOT an SO(3) value. The record does NOT establish that the SO(3) `a₁/a₀`
equals ~0.3032 at K=2/π (the cert evaluates `a₁/a₀` only at K=0.97, 2.28 — phase-structure roots, not
α). So "the SO(3) rotor thread (the R₀=0.3032 value)" conflated the two R₀'s — the precise trap
`bessel_ratios_cert.py:9-16` was built to catch. (There is even a THIRD `a₁` — a Zeeman spectral-flow
quantity in the g-factor work, `paper.tex:506` — a further glyph collision. The α value uses only the
von Mises R₀.)

**(iii) Transfer verdict: SAME-WORD, NOT SAME-OBJECT — no direct transfer.** The α "winding remembers"
precedent is an abelian counter; it does not supply the order-sensitive object. HOWEVER — the
non-abelian object the proposal needs DOES exist in the corpus, in the **frame/Dirac (SO(3)/SU(2))
sector**, a genuine path-ordered holonomy: frame holonomy `π₁(SO(3)) = ℤ₂` (`paper.tex:1428`), SU(2)
parallel transport `U_ijk` (`:497`), WZW face holonomy `W_012 = V_01 V_12 V_20` (ordered product,
`2026-03-04-wzw...md:160`). But it is a SEPARATE object: (a) not wired into the α value (it is
*triggered by* the abelian winding and only yields spin-½/g=2), (b) its cross-sector dynamics are
"deferred to a companion paper" and tree-level decoupled (`paper.tex:443,574`), (c) unproven for this
or any dynamical role.

**(iv) The encouraging flip side (independent corroboration of the core physics).** The corpus already
assigns order-sensitivity to exactly the right place: `2026-02-16-abelian-nonabelian-clr-phase-
structure.md:30-33` — "**Abelian systems: history-independent, unique outcomes / Non-abelian systems:
hysteresis, multiple attractors**." That is the (c) property, established from CLR phase structure, not
from this proposal. So while the α VALUE lives in the history-independent abelian sector (correctly —
a physical constant should not be path-dependent), the corpus has *independently* characterized the
non-abelian sector as the order-sensitive one. The proposal's core physics claim (non-abelian holonomy
= order-recording) is corroborated; what is missing is the BRIDGE THEOREM (§7.2) founding that object
in the temporal-credit role.

**NET:** the α precedent gives vocabulary and an existence proof that non-abelian holonomy lives in
this substrate — but NOT a head start on the credit theorem. The SU(2)/SO(3) temporal-credit variable
must be **founded fresh** (frame-sector object, own theorem), not inherited from the α derivation.

### 5.5 What exists to build ON (companion inventory, 2026-07-04, file:line) — an ENGINEERING head-start, not a theorem one

The "founded fresh" is not green-field code — only green-field *theory*. Precise status:
- **Lean kernel holds the non-abelian GENERATOR ALGEBRA only** — Cl(3)/SU(2) Pauli anticommutators
  (LT-80 `Dirac.lean:42`, LT-89 chiral grading `:30`), PROVEN, blessed-three. **No connection, no
  holonomy** in the kernel (`Dirac.lean:9-12` scope guard says so). The SO(3)/SU(2) frame sector is
  **Rung 3, explicitly OPEN** (`STATE.md:264`; no `Rung3_*` dir).
- **The connection/holonomy machinery exists in the physics sector, empirically validated:** LT-36
  SO(3) Yang-Mills bridge, **LT-195 SU(2) gauge links V_ij + Wilson plaquette** (Skyrmion stable,
  20k sweeps zero drift), LT-203/204 SO(3) gauge connection + curvature. Status EMPIRICAL /
  PROVED-at-theorem, NOT migrated to Lean.
- **The engine already implements an su(2)-valued connection:** per-edge SU(2) links + per-node SO(3)
  frames + Wilson plaquette (`train_metal.rs:664 --gauge-sector`, `topology.rs`, `gauge_ext.rs`) —
  but **OFF by default and in the α/physics sector, not the learning rule.** So the holonomy *code*
  exists and is validated; repurposing it for the learning role is an engineering port, not a build.
- **Caution on a false friend:** the substrate's "Berry phase = π" (LT-89) is the **abelian U(1)**
  Bloch-band geometric phase — NOT the non-abelian holonomy the proposal needs. Don't mistake it for
  a head-start; it's the counter again in geometric-phase clothing.

So: **the non-abelian holonomy object exists as validated physics-sector code + theorem-level results;
what must be founded fresh is (1) its migration into a learning-rule role at Rung 3, and (2) the bridge
theorem §7.2.** The engineering is a port; the theory is new.

## 6. Cautions — first-class, per Clean-Rig discipline (this is a theory idea; the discipline still applies)

1. **Wilson holonomy has bitten before — RULING (companion inventory, 2026-07-04): OUTSIDE the closure
   scope, but Variant C leaves a transferable design constraint.** The closure (`reference_wilson_closed.md`
   → `WILSON_SURGERY_RESULTS.md`) is scoped precisely to **holonomy as a LINEAR RE-PARAMETRIZATION of
   FROZEN transformer weights**: all three failed variants (A stacked O-proj, B k-plaquette basis worse
   as k grows, C joint W_O+W_Q catastrophic at every rank) share that one property. The **compression
   failure mode does NOT transfer**: it was "the linear holonomy is a lossy SHADOW of a separate
   nonlinear computation the activation basis already captures" (`WILSON_SURGERY_RESULTS.md:167,206-210`)
   — but in the dynamical role there IS no separate nonlinear computation being shadowed; the holonomy is
   read off the *actual* Kuramoto trajectory, so it is not a linear proxy for something richer. So this
   role is genuinely outside the closure. **BUT Variant C's deeper lesson DOES transfer as a design
   constraint (new, keep it):** *a quantity invariant under a transformation the behavior does not
   respect is the wrong credit object.* The dynamical holonomy is gauge-covariant; if its gauge freedom
   is not matched to what the readout/learning actually consumes, it will credit an invariant the output
   ignores. **The bridge theorem §7.2 must pin the gauge: the holonomy's covariance has to align with the
   readout's dependence, or the credit is assigned to a direction the loss can't see.** Eyes-open, and now
   with the specific failure axis named — not the compression one, the gauge-mismatch one.
2. **Rhyme vs. bridge (the keystone's own caution).** "Winding remembers in the α work" and "winding
   does temporal credit here" are the same WORD and possibly the same mathematics — but they are NOT
   the same OBJECT until a theorem relates the α-context winding to the credit-assignment integral.
   Same-form ≠ same-thing. Write the relating theorem or it is vocabulary.
3. **Integer vs. continuous — a real physics tension.** Integer winding is noise-immune but COARSE
   (it stores integers; gradients are continuous). The continuous version — the non-abelian geometric
   phase (Berry/Wilson holonomy) — is order-sensitive and continuous but trades away some of the
   topological protection that made winding attractive. The useful object is almost certainly the
   MIDDLE one (continuous non-abelian holonomy), and whether it stays robust enough in a WARM
   substrate is an EMPIRICAL question the analogy cannot settle.
4. **Grounding echo (encouraging, not evidence).** The brain appears to do something in this family —
   hippocampal phase precession encodes sequence order in the accumulated phase of firing relative to
   an ongoing oscillation: temporal order stored in phase, not in a scalar. A biological existence
   proof that "order in accumulated phase" is a viable code — not a proof it is THIS code.

## 7. Next steps (ordered)

1. ✔ **§5 RESOLVED (2026-07-04):** the α precedent does NOT transfer (α value is U(1)/von-Mises,
   a counter); the SU(2)/SO(3) object exists as validated physics-sector code (engineering head-start)
   but must be founded fresh in the learning role + given its own bridge theorem (§5, §5.5).
2. **Write the relating (bridge) theorem (caution 2):** does the free/nudge two-phase difference of the
   non-abelian holonomy equal the cross-block temporal gradient? This is the α-analogue of
   FiniteTempEP; proving it is what turns the rhyme into a bridge. **Must pin the GAUGE (caution 1's
   transferable lesson):** the holonomy's covariance has to be matched to the readout's dependence, or
   it credits an invariant the loss can't see. Likely a paper-level statement first, toy-validated on
   the recurrent vehicle (where the carry ablation already isolated the target signal).
3. **Toy test on the vehicle:** the recurrent vehicle already produces winding phases and already has
   the carry as the isolated deficit — the cleanest possible testbed. Prediction to pre-register: a
   holonomy-difference temporal-credit term closes the carry gap (0.083 → toward 0) where the scalar
   the equilibrium rule lacks does not.
4. **Robustness (caution 3):** measure whether continuous non-abelian holonomy survives the warm
   substrate at the viable-band temperatures (the band check + T3 already characterize that regime).

## 8. What is NOT claimed

Not a mechanism (proposed). Not a theorem (the central conjecture §4 is unproven). Not a transfer
from the α work (the gating question §5 is open; the relating theorem §7.2 is unwritten). Not a
revival of Wilson-as-compression (a different role; eyes-open on the prior failure). The value banked
here is a precise, checkable candidate with its cautions and its one gating question stated — the
frontier now has a concrete target instead of a gap.

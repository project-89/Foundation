# FRONTIER PROPOSAL — the topological eligibility trace: holonomy as the temporal-credit variable (2026-07-04)

**STATUS: PROPOSED / CONJECTURE. Nothing here is proven.** This banks the concrete candidate for
the temporal-credit frontier that the EP-vehicle verdict opened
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
ALREADY wind; this reads a quantity the dynamics produce, it does not bolt on a memory. (It is also
the long-circling §12.8 "PLM/winding readout" candidate, now with a job.)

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
[Wilson-closure scope + full frame-sector status: refined from the companion inventory, §6.1.]

## 6. Cautions — first-class, per Clean-Rig discipline (this is a theory idea; the discipline still applies)

1. **Wilson holonomy has bitten before (`reference_wilson_closed.md`).** It is marked "do not propose
   again" — BUT that closure was for holonomy as a COMPRESSION of static/frozen weights (fiber-bundle
   paper §15.2; all three variants failed, joint W_O+W_Q catastrophic). This is a CATEGORICALLY
   different role: holonomy as a DYNAMICAL temporal-credit variable in the learning rule, reading a
   quantity the warm dynamics already produce — not a re-parametrization of frozen weights. Genuinely
   different use — but we go in EYES-OPEN: the object has failed before, and elegance does not skip
   the check. [Whether the old failure MODE would also bite the dynamical role is part of the
   investigation.]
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

1. **Resolve §5** (the gating question) — in flight. It decides whether the α precedent transfers or
   the SU(2) object must be founded fresh.
2. **Write the relating theorem (caution 2):** does the free/nudge two-phase difference of the
   non-abelian holonomy equal the cross-block temporal gradient? This is the α-analogue of
   FiniteTempEP; proving it is what turns the rhyme into a bridge. Likely a paper-level statement
   first, toy-validated on the recurrent vehicle (where the carry ablation already isolated the
   target signal).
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

# PHYSICALLY-MOTIVATED DRIVE MAPS — the rank-1 lever, derived and ranked

*Foundation theory note, 2026-07-08 · P-track (theory + design; NO scoring run fired here, no lake, no
git write — the orchestrator commits; `foundation/` is a nested repo). Own NEW file. Every `file:line`
was opened on disk this session before being cited (INTEGRITY SCAR discipline); no number is remembered —
each is either produced by the algebra below or read from a frozen token / kernel node cited at its line.*

**Tiers (never rounded up).** `PROVEN-KERNEL` [Lean, blessed-three `{propext, Classical.choice, Quot.sound}`,
no `sorry`] · `PROVEN-PAPER` · `DERIVED` [algebra shown here] · `MEASURED` [frozen token + sha] ·
`CARRIED` [imported/standard] · `HYPOTHESIS` [what the Build rig would test] · `REFUTED`.

**Inherits the standing errata (`docs/ERRATA_2026-07-09.md`, `c827103`).** W2 is rank-1 input-map-bound but
genuinely MULTI-CAUSE; the WORLD_I upstream-manifold key is UNTESTED (not a result); GROWTH placement is
UNRESOLVED (quantization), not null; the "criticality is the unique bind+separate regime" conjecture is
REFUTED (separation is best DEEP-ORDERED, not at the edge, not `2/π`). Nothing below over-rides those.

---

## VERDICT (one line)

**For a coupled-oscillator substrate, similarity IS co-entrainment: two tokens are similar iff their drives
entrain the substrate into the same locked cluster (overlapping basin / adjacent Arnold tongue), so a drive
map is admissible iff the composite `meaning → drive → settle` is an approximate ISOMETRY into the
substrate's settled-state metric.** This criterion falls out of the binding atom (the settle `Φ: d ↦ y*(d)`
is a function of the drive alone, `BindingRelaxation.lean:90,148,164`) and the drive-sensitivity `G =
‖(H_FF)⁻¹H_FS‖` (`docs/BINDING_VS_SEPARATION_2026-07-08.md §2.2`) — and it has a **literal Arnold-tongue
realization** for the engine's native `ω`-channel, where `G = 1/(Kr cosφ⋆) = 1/λ_min(H_FF)` (§2.3). Ranked
slate: **(a) FREQUENCY/ω #1** (physically forced, engine already drives ω, automatically soft-mode-aligned),
**(c) RANDOM-PROJECTION/JL #2** (the empirically-validated control — W2's 0.538 — that everything must
beat), **(b) POPULATION/PLACE #3**, **(f) LEARNED-EAR #4** (asymptotic ceiling, needs training), **(d)
RESONANCE #5** (optimal-in-principle but fights the DYNAMICAL K), **(e) TOPOLOGICAL/winding #6 —
REFUTED-BY-DESIGN** (destroys the metric; `WINDING-NO-SEPARATION` `19149d3` already froze it).

**Headline build recommendation.** Port W2's validated metric-preserving random projection onto the engine's
native `ω`-channel: replace the golden-ratio hash (`encoding.rs:4,16` — "maximally separates consecutive
token IDs", meaning-blind BY DESIGN) with a fixed JL meaning→ω projection driving `organism.rs:273`
(`self.l1.omega[i] = drive[i]`). This is **(a)⊗(c)** — the native channel × the proven map — and it is the
minimal, day-1, no-new-learner intervention.

---

## 1. Why this is rank-1 (the fork the program handed us)

W2 is **rank-1 INPUT-MAP-BOUND** (`docs/W2_DIAGNOSIS_2026-07-08.md §3,§7`, MEASURED, 3 seeds): same
substrate, golden-ratio hash → held-out concept-decode `0.118 ≈ chance 0.125`, drive synonym cos-gap
`−0.056`; a similarity-preserving distributed map (M-1) → `0.538` (~4.3× chance), cos-gap `+0.178`;
Δ = `+0.420`. Separation appears **only** with the meaning-preserving map. The substrate can separate; it was
never handed anything separable to preserve, because the golden hash gives synonyms **uncorrelated** phase
codewords (`w2_separation_diagnosis.py:172` `golden_clamp` — depends on token id only). So the single most
consequential lever is upstream of the substrate: **the drive map**. This doc derives the criterion that map
must meet, then ranks the candidates against it.

The subordinate causes are inherited and honored, not re-opened: CONTRACTION is real but non-fatal (`G_emp ≈
0.05`, ~18× compression; the residual clears chance once meaning is present, W2 §4); the OPERATING POINT must
be the ORDERED phase (W2 §5); CAPACITY is meaning-gated (W2 §6). The drive map is rank-1; these set the
regime it must live in and are folded into the criterion below.

---

## 2. DERIVING THE CRITERION — what "similarity" IS for coupled oscillators

The task's instruction is explicit and I follow it literally: **do not import cosine-similarity of an
arbitrary embedding; derive the similarity notion from the substrate physics.** It falls out in four steps.

### 2.1 The object that must be well-behaved is the COMPOSITE map

The system is a chain of three maps:

```
meaning  m  --[ drive map E ]-->  drive d = E(m)  --[ settle Φ ]-->  y⋆ = Φ(d)  --[ Mouth ]-->  token
```

`Φ` is the binding atom: clamp the drive sites at `d`, run the clamped gradient flow, land at the
branch-unique fixed point `y⋆(d)` (`BindingRelaxation.lean:90` `restrictedEnergy_hasGradientAt`, `:164`
`kuramoto_binding_omegaLimit_subset_critical`, `:148` `binding_unique_critical_of_strictMonoGrad` — all
PROVEN-KERNEL, leg iii conditional on the convex branch). **The settled state is a function of the drive
alone** (given the frozen substrate `K`). The Mouth reads `y⋆` (`docs/MOUTH_AS_LATTICE_2026-07-08.md`: the
settle IS the decode; a learned-linear head reads `Re⟨c_a, e^{iθ}⟩`).

The task the whole program is graded on — **held-out concept decode** (train on some synonyms, score on
disjoint synonyms; W2's ruler) — requires exactly this of the composite `Φ∘E`:

> paraphrases of one concept (`‖m − m'‖_sem` small) must settle to **nearby** states, and distinct concepts
> must settle to **separated** states, both measured in the readout's resolution.

That is a **continuity + injectivity** requirement on `Φ∘E`. The golden hash breaks it at the first arrow
(synonyms → uncorrelated `d`, so `Φ∘E` is discontinuous in meaning); a good map must make `Φ∘E` an
approximate isometry from the semantic metric into the settled-state metric. DERIVED.

### 2.2 Substrate-native similarity = CO-ENTRAINMENT (the pullback of the settle metric)

The substrate does not know "cosine similarity." What it knows is: **do two drives end up in the same
place?** Define the substrate's own drive-metric as the pullback of the settled-state metric through `Φ`:

```
d_sub(d, d') := ‖Φ(d) − Φ(d')‖      (or the basin/geodesic distance — same class boundary or not)
```

Two drives are "the same to the substrate" iff they **co-entrain it to the same fixed point / overlapping
basin** — `d_sub(d,d') ≈ 0`. This is the Arnold-tongue / basin-overlap notion the task anticipated, derived
rather than assumed: it is *forced* by the binding atom, because `Φ` is the only thing that turns a drive
into a state, so the only substrate-meaningful distance on drives is the one `Φ` induces. The admissibility
criterion is then that the **drive map intertwines the semantic metric with this native metric**:

```
d_sub(E(m), E(m'))  ≈  c · d_sem(m, m')      for a global constant c  —  the CO-ENTRAINMENT ISOMETRY (CEI).
```

CEI is the physics-native replacement for "preserve cosine similarity." DERIVED (definitional, anchored on
the binding atom).

### 2.3 The Arnold tongue makes CEI LITERAL for the engine's ω-channel — and equals the reciprocal G

The engine drives `ω`, not phase: the token map feeds `self.l1.omega[i] = drive[i]` (`organism.rs:263-273`)
— **the drive is a natural-frequency perturbation**, the oscillator's native identity. For a free node `i`
with natural frequency `ω_i` coupled at strength `Kr` to the collective mean phase `Ψ` (mean-field
reduction), in the rotating frame `φ_i = θ_i − Ψ`:

```
φ̇_i = ω_i − Kr sin φ_i .
```

Fixed point `sinφ_i⋆ = ω_i/(Kr)`, which **exists iff `|ω_i| ≤ Kr` — the Arnold tongue (locking band)** —
with stable branch `φ_i⋆ = arcsin(ω_i/Kr) ∈ [−π/2, π/2]`. Two facts drop out by one differentiation:

- **stiffness (binding rate)** `λ = Kr cosφ_i⋆ = √((Kr)² − ω_i²)`  — this is the 1-site `H_FF`;
- **drive-sensitivity (separation gain)** `G = dφ_i⋆/dω_i = 1/(Kr cosφ_i⋆) = 1/λ`.

So **`G = 1/λ_min(H_FF)` is realized literally as the inverse Arnold-tongue stiffness**, and the ω-tilt has
`H_FS = 1` (the drive couples straight into `φ̇`), so `G = |H_FS|/λ = 1/λ` — the exact reciprocal of
`docs/BINDING_VS_SEPARATION_2026-07-08.md §2.3` (`|λ_bind|·G ≈ ‖H_FS‖`), now with a closed-form oscillator
picture. The three regimes of that doc's §3.1 become the tongue geometry (DERIVED):

| tongue geometry | `ω_i` vs `Kr` | `φ⋆` | `λ = H_FF` | `G` | regime |
|---|---|---|---|---|---|
| deep inside | `|ω| ≪ Kr` | `→ 0` (consensus) | `→ Kr` (stiff) | `→ 1/Kr` (small) | over-bound: separation dies |
| tongue edge | `|ω| → Kr` | `→ ±π/2` | `→ 0` (marginal) | `→ ∞` | edge: max gain (and max noise) |
| outside | `|ω| > Kr` | none | — | ill-defined (drift) | unbound: binding dies |

**Co-entrainment is now concrete:** synonyms must land at `ω`'s inside ONE tongue (co-locked → nearby `φ⋆`,
`d_sub ≈ 0`); distinct concepts must land at `ω`'s separated by **more than a tongue width** (different
sub-tongues → distinguishable `φ⋆`). The map `ω ↦ φ⋆` = `arcsin(ω/Kr)` is smooth and monotone inside the
tongue — it IS the native similarity kernel. DERIVED.

### 2.4 The criterion has TWO parts, and a G-scaled margin design equation

CEI decomposes exactly along the two axes W2 and BINDING_VS_SEPARATION already isolated:

- **CEI-1 (metric preservation) — the rank-1 axis.** `E` maps nearby meanings to nearby drives and distinct
  meanings to distinct drives: `‖E(m)−E(m')‖ ∝ d_sem(m,m')`. This is precisely what golden fails
  (cos-gap `−0.056`) and M-1 passes (`+0.178`). Necessary; W2-decisive.
- **CEI-2 (soft-mode alignment) — the rank-2 axis (the DRIVE-SOFT-ALIGNMENT hypothesis,
  `BINDING_VS_SEPARATION §6`).** `E` must write the concept-discriminating direction onto the **soft**
  (low-`λ`, high-susceptibility) eigenvectors of `H_FF`, where `(H_FF)⁻¹` amplifies. Otherwise the ~18×
  semantic contraction (`G_emp 0.05` vs linear `0.98`, W2 §4) annihilates the margin even when CEI-1 holds.
  This is why W2's random M-1 *cleared* chance but only reached `0.538`, not the drive's `d′≈7.4`: CEI-1 was
  met, CEI-2 only partially.

**The design equation.** To first order the settled gap is `‖Φ(E(m)) − Φ(E(m'))‖ ≈ G·‖E(m)−E(m')‖`. For a
readout resolution `ρ`, CEI demands synonyms settle within `ρ` and concepts beyond `ρ`:

```
within-concept:   ‖E(m) − E(m')‖  <  ρ / G          (synonyms closer than ρ/G in drive space)
between-concept:  ‖E(m_A) − E(m_B)‖  >  ρ / G        (concepts farther than ρ/G in drive space)
```

With `G ≈ 0.05` (18× contraction) the drive map must **over-separate concepts by ~20×** the readout
resolution to survive the settle. This is the concrete knob the M-1 probe's `gain` parameter tunes
(`w2_separation_diagnosis.py:179` `simprep_map` — "gain tuned so within-concept phase spread stays smooth
(sub-wrap)"): enough gain that between-concept clears `ρ/G`, not so much that within-concept wraps. DERIVED.

**A structural gift of the ω-channel.** For an ω-tilt, `H_FS = I` (the drive couples to *every* free
coordinate directly), so the drive has full overlap with **every** eigenvector of `H_FF` — including the
softest. **The ω-drive satisfies CEI-2 automatically**: the settled response is dominated by the soft-mode
projection of the ω-difference, which is exactly the amplified direction. A phase-clamp on a content
*subset* (what W2 tested) couples through the sparse boundary block `H_FS`, which may be soft-mode-orthogonal
— the CEI-2 risk. This is a first-principles reason to prefer the ω-channel over a subset phase-clamp.
DERIVED.

### 2.5 Operate DEEP-ORDERED, NOT at the tongue edge (honest reconciliation with W2 §5)

A naive reading of §2.3 says "operate at the edge, `G→∞`, maximal separation." **That is wrong, and W2 §5
already refuted it empirically** (separation-optimal is STIFF/deep-ordered, `g⋆≈3.3`, `λ_min≈10` — NOT the
marginal edge, NOT `2/π`). Two reasons, one derived here, one measured:

1. **Isometry requires the convex branch.** CEI is a *continuity* statement, and `Φ` is continuous only
   where `H_FF` is SPD (leg iii, `BindingRelaxation.lean:148`). At the tongue edge `λ_min→0`, `Φ` develops a
   fold — similar drives can jump to *different* basins (`d_sub` discontinuous). The edge maximizes raw gain
   but **breaks the isometry**. So CEI forces operation strictly *inside* the tongue (ordered), never at the
   edge. DERIVED.
2. **The edge amplifies noise equally.** `G→∞` amplifies signal AND drive/thermal noise by the same factor,
   so the separation *ratio* (`d′`, the graded thing the readout uses) does not peak at the edge; W2 §5 found
   it peaks deep-ordered, where stiffness suppresses transverse noise faster than it collapses the
   consensus. MEASURED.

**Design rule:** operate deep-ordered (well inside the collective tongue, `Kr` comfortably `>` the
concept-`ω` spread), with the concept spread set to `≈` a fraction of the tongue width so distinct concepts
occupy adjacent sub-tongues without overflowing. The tongue-edge is a **red herring** for `d′`; the
BINDING_VS_SEPARATION edge-optimum is the shared-ambient/bulk limit that does not govern a per-token distinct
drive (W2 §5 reconciliation, honored not re-opened).

---

## 3. THE RANKED SLATE — six candidate maps against CEI

Five axes per candidate, exactly as the task requires: **[F]** physically forced or chosen · **[CEI]**
preserves co-entrainment similarity (CEI-1 metric / CEI-2 soft-mode) · **[EP]** EP-compatible
(`finiteTempEP`, `FiniteTempEP.lean:206` — general `ι`, general `u`, trains any coupling *differentiable in
K*) · **[FAIL]** failure mode · **[GROW]** can it be grown.

| # | map | [F] forced? | [CEI-1] metric | [CEI-2] soft-mode | [EP] | [GROW] | headline status |
|---|---|---|---|---|---|---|---|
| **1** | **(a) FREQUENCY / ω** | **FORCED** (native id; engine already drives ω) | yes if map metric-preserving | **AUTOMATIC** (`H_FS=I`) | yes (via reference-oscillator reduction) | **best** (ω-band subdivision) | **rank-1 native channel** |
| **2** | **(c) RANDOM PROJ / JL** | chosen (JL-guaranteed) | **yes** (JL, w.h.p.) | agnostic (random `H_FS`) | yes (frozen, no learner) | weak (adds random dims) | **empirical floor — W2 0.538** |
| **3** | **(b) POPULATION / PLACE** | chosen (biological) | **yes** (overlap = sim) | tunable (via which sites) | yes (sparse input map) | **best** (neurogenesis) | high-capacity metric code |
| **4** | **(f) LEARNED EAR** | chosen + LEARNED | in principle optimal | **in principle optimal** | **native** (more couplings EP trains) | yes (co-grows) | asymptotic ceiling; needs training |
| **5** | **(d) RESONANCE / mode-match** | chosen | yes | **maximal by construction** | mixed (modes MOVE with K) | awkward (spectrum shifts) | optimal but fights dynamical K |
| **6** | **(e) TOPOLOGICAL / winding** | chosen (native invariant) | **NO — destroys metric** | n/a | no (not differentiable in K) | weak (global, not local) | **REFUTED-BY-DESIGN** |

### (a) FREQUENCY / ω — RANK 1

**[F] FORCED.** `ω` is the oscillator's only intrinsic per-node identity besides phase, and the engine
*already* injects the drive as `ω` (`organism.rs:273` `self.l1.omega[i] = drive[i]`). No channel is more
native; the current failure is not the channel, it is that the golden hash feeds it meaning-blind ω
(`encoding.rs:16` "maximally separates consecutive token IDs").
**[CEI]** Metric-preserving *if* the meaning→ω map is metric-preserving; then §2.3 gives co-entrainment for
free (nearby ω → same tongue → nearby `φ⋆`). CEI-2 is **automatic** (`H_FS=I`, §2.4) — the decisive
theoretical advantage over a subset phase-clamp.
**[EP]** ω is an external tilt, not a coupling — but a per-node frequency `ω_i·φ_i` is exactly the energy of
a bond to a phantom reference oscillator rotating at `ω_i` (standard Kuramoto reduction), so a *learned*
meaning→ω projection's weights ARE couplings and `finiteTempEP` (`FiniteTempEP.lean:206`) trains them by the
two-phase contrast. The K-part still obeys the cancellation theorem (`Cancellation.lean:175`
`kuramotoGrad_eq_symPart` — only the symmetric part exerts force). A *fixed* ω-map needs no EP (it is the
boundary condition).
**[FAIL]** (i) **tongue overflow** — concept-ω spread `> Kr` → distinct concepts drift, no stable FP,
binding dies (the disordered/saddle regime, W2 §5). (ii) **tongue collapse** — `Kr` too large → all ω lock
at `φ⋆≈0`, `G→0`, concepts collapse to consensus. Both are *tunable* (set spread `≈` tongue fraction, stay
deep-ordered), not fatal. (iii) **1-D bottleneck** — a scalar ω per node has low capacity; use the engine's
multi-**band** ω (`encode_token_drive` already emits `bands` freq-multiples) for a *vector* ω-code
(composes with (b)).
**[GROW]** Cleanest of all. New nodes spawn at the neighbour consensus (`Growth.lean:163`
`exists_consensus_polar`, `θ_new = arg∑K e^{iθ}`) and can be handed a fresh ω to *subdivide* a crowded band;
splitting a collided synonym pair by giving them adjacent sub-tongue ω's is literally `differentiation_
separates` (`Growth.lean:233`, `0<x₁⋆<π` — a discriminating drive strictly separates a collided pair).
Growth = refining the ω-band as concept density rises. **HYPOTHESIS** (placement is UNRESOLVED per E1 errata
— do not claim targeted placement works, only that the op is available).

### (c) RANDOM PROJECTION / Johnson–Lindenstrauss — RANK 2 (the control)

**[F] Chosen, strongest guarantee.** JL: a random linear `R^d → R^k` preserves pairwise distances within
`(1±ε)` w.h.p. for `k = O(ε⁻²log N)` — the liquid-state-machine "separation property" (Maass): a random
input map into a high-dim reservoir separates distinct inputs. Directly relevant: our readout result already
vindicated LSM (readout neurons LEARN, substrate is a fixed random reservoir). **Already implemented**
(`encoding.rs:66` `encode_l0_phase_drive` — atan2 of two random projections, "by JL a random projection
approximately preserves the hidden-state metric") and it is the map that **WON W2** (`simprep_map`, `0.538`).
**[CEI]** CEI-1 by JL (metric preserved w.h.p.). CEI-2 **agnostic** — a random `H_FS` may write concepts on
stiff modes and eat the 18× contraction; this is the exact residual W2 flagged (`0.538` not `~7`).
**[EP]** Frozen projection = no new learner (`encoding.rs:52` `det_uniform` — "add semantic grounding without
adding a new plastic learner"); substrate K trains normally. Learn the projection ⇒ that is (f).
**[FAIL]** (i) soft-mode misalignment (the CEI-2 gap). (ii) atan2-wrap aliasing if projection scale too large
(mitigated by the gain tune). (iii) worst-case-optimal but exploits no structure — a learned map beats it.
**[GROW]** Weak: extend the projection with fresh random rows (`det_uniform` regenerates per index) — adds
capacity but does NOT differentiate collided concepts (random rows are meaning-blind to the collision). This
IS the W2 "capacity is meaning-gated, second-order" reading. **This is the FLOOR every other candidate is
scored against, and the map to freeze as the control.**

### (b) POPULATION / PLACE code — RANK 3

**[F] Chosen, biologically principled.** Each concept activates an overlapping population of drive sites (a
place field); field-overlap = similarity (sparse distributed representations; place/grid cells). The natural
way to beat (a)'s 1-D bottleneck: a *vector* metric code where similarity is graded overlap.
**[CEI]** CEI-1 by construction (Jaccard overlap of fields ≈ semantic similarity → co-entrainment of shared
sites → agreeing settled states on the shared sites, differing on the private ones — a basin-overlap image).
CEI-2 tunable by *which* sites carry each field (can be aimed at soft-mode sites). Composes with (a) or a
phase-clamp.
**[EP]** A sparse input map — does not touch the coupling graph, so K trains normally; a learned sparse
field-assignment is EP-trainable (⇒ merges with (f)).
**[FAIL]** (i) **superposition catastrophe** — fields too dense/overlapping → distinct concepts collide on
shared sites → cross-talk. (ii) too sparse (disjoint fields) → one-hot lookup, no held-out generalization
(golden-like). Goldilocks sparsity. (iii) inherits settle contraction like everyone.
**[GROW]** Excellent — the neurogenesis story: spawn adds sites, a new concept gets a new partially-
overlapping field on the enlarged set; splitting collided fields by allocating a discriminating site is
`differentiation_separates` (`Growth.lean:233`). This is the dentate-gyrus pattern-separation idea the
DG-encoder chased — but recall it FAILED downstream (`DG-FAILS-INFO-ABSENT`, `062cd39`); a place code is an
INPUT map (upstream), a different object. **HYPOTHESIS**; placement UNRESOLVED (E1 errata).

### (f) LEARNED EAR (track E) — RANK 4 (the ceiling, not the day-1 map)

**[F] Chosen + LEARNED — maximally flexible.** Let EP (or a co-trained encoder) learn the meaning→drive map
that maximizes settled held-out separation. It can in principle *discover* CEI-optimality: preserve the
metric (learn (c)'s guarantee), align to soft modes (learn (d)'s answer), allocate places (learn (b)'s
code) — and, uniquely, **adapt to the DYNAMICAL K** by continued learning, solving (d)'s staleness.
**[CEI]** Optimal in principle (directly optimizes the held-out ruler ⇒ both CEI-1 and CEI-2). Caveat: the
LEARNED encoders on record FAILED (`DG-FAILS-INFO-ABSENT`, supervised `d′≈1.0` at L1) — but those read
DOWNSTREAM (post-settle L1), recovering what the settle already destroyed. A learned *input* ear writes the
info IN, upstream; the upstream key is **UNTESTED** (`READOUT_LEDGER:196-201,232` — WORLD_I "still
UNTESTED"). So (f) is not refuted for the input role; the refuted object was the downstream readout.
**[EP] Most native of all.** `finiteTempEP` (`FiniteTempEP.lean:206`) trains any coupling differentiable in
K; a learned input projection = more such couplings, end-to-end EP-trainable by the two-phase contrast (the
`grown_encoder` already runs FD-gradchecked EP, residual `1.95e-7`, `READOUT_LEDGER:252`).
**[FAIL]** (i) **two-timescale instability** — co-training ear + substrate is the `K_fast`-corruption / v13b
divergence hazard. (ii) **collapse** to a trivial code if the loss is PPL not held-out separation (the
anti-PPL lesson — the metric guard must be held-out concept decode). (iii) **overfit** train synonyms. (iv)
slow / needs a learning signal (unlike day-1 fixed maps).
**[GROW]** Best adaptive growth (the ear grows couplings as sites are added; differentiation gives it DOF to
split collided concepts) — but with the co-training hazard. **Framing: start with a fixed metric-preserving
map ((a)/(c)) for day-1 separation, THEN let the ear refine toward soft-mode alignment — the fixed map is
the initialization, the ear closes the CEI-2 gap (c) leaves open.** Do not lead with (f).

### (d) RESONANCE / mode-matching — RANK 5

**[F] Chosen.** Drive the substrate along its OWN eigenmodes — specifically the SOFT (low-λ) modes where
`(H_FF)⁻¹` amplifies. This is the WORLD_I / manifold-key idea made precise, already implemented as
`encode_manifold_position_drive` (`encoding.rs`, "frozen rank-2 PCA MEANING directions" — MEANING directions
vs the random directions of (c), tightest control).
**[CEI]** The ONLY candidate that targets CEI-2 directly: resonant drive maximizes fixed-point sensitivity
along the soft modes, so the settle AMPLIFIES the concept direction instead of contracting it. But it
requires KNOWING the soft modes, which are **K-dependent and DYNAMICAL** (K is dynamical — every fixed-K
computation is a quenched approximation; AGENT canon). Chicken-and-egg: the modes depend on the K that
learning is moving.
**[EP] Mixed / hazardous.** The resonant map changes as H_FF's spectrum evolves under EP → not a fixed input
map; must be re-diagonalized (O(N³)) and tracked adiabatically → a two-timescale coupling of input to state.
**[FAIL]** (i) **mode drift** — soft modes move as K learns → map goes stale → separation degrades. (ii)
**soft-mode degeneracy near criticality** — at BKT (`ξ→∞`) many modes soften together → "which soft mode"
becomes ill-conditioned (do NOT rely on `2/π` here — it is IMPORTED, and separation is best deep-ordered not
critical, W2 §5). (iii) cost. **[GROW]** Awkward: growth *creates* new soft modes (`BINDING_VS_SEPARATION
§4` — growth enlarges the soft subspace) which resonance must then re-target; the two interact but the
bookkeeping is heavy. **Best used as a DIAGNOSTIC probe** (does soft-mode injection recover margin — the
P-KEY test of `BINDING_VS_SEPARATION §5`), not the robust default.

### (e) TOPOLOGICAL / winding — RANK 6 (REFUTED-BY-DESIGN)

**[F] Chosen; a genuine native invariant** (winding number / vortex charge is robust to smooth deformation —
why it was tried as a readout).
**[CEI] VIOLATES CEI-1 — it destroys the metric.** A winding code is DISCRETE and quantizing: it collapses a
whole homotopy class to one integer, so two very different meanings in the same class are "identical" and two
nearby meanings across a boundary are "maximally different." This is the *opposite* failure from golden
(golden scrambles the metric; winding quantizes it away) — and the record already froze it:
`WINDING-NO-SEPARATION-WINDOW` (`19149d3`, `READOUT_LEDGER` row 6 — "no separation window"). Predicted-FAIL,
and the prediction is retrodicted by an existing MEASURED token.
**[EP]** Winding is not differentiable in K → outside `finiteTempEP`'s single hypothesis (differentiability
of `u` in K) → not EP-trainable.
**[FAIL]** metric destruction, confirmed. Discreteness is good for a ROBUST POINTER (a stable address) but
bad for graded SIMILARITY. **[GROW]** weak (topological sectors are global, no local "grow a concept" op).
**Keep only as a discrete robust-pointer layer ON TOP of a metric drive map — never as the drive map
itself.**

---

## 4. THE TOKENS THE BUILD RIG SHOULD FREEZE

Each is a **both-way** token (fires DETECT on a planted signal AND REJECT on a planted null), pre-committed
BEFORE any scoring, anti-PPL metric-gated FIRST at verdict scale (the program has been bitten FIVE times by
metric scale-sensitivity — PPL-blindness, eigengap-closure, cos-overlap dilution, the n=8 below-chance
artifact, the raw-Hungarian up-bias), deterministic (`default_rng`, NO raw `hash()`). The **ruler is W2's**:
held-out concept-decode (train synonyms → disjoint test synonyms). Every non-control token is scored **against
the `JL-MAP-FLOOR` control** on the *same* substrate and operating point (deep-ordered), so a win is a win
over the proven baseline, not over chance.

| candidate | token | fires when (DETECT) | two-sided REJECT guard | freezes |
|---|---|---|---|---|
| (c) control | **`JL-MAP-FLOOR`** | fixed JL random-proj reproduces W2 `0.538` (≥4× chance) at verdict scale | per-token-private code (`random_clamp`) → chance | the floor everything is scored against (CEI-1) |
| (a) ω | **`OMEGA-MAP-SEPARATES`** | JL meaning→ω on the native ω-channel ≥ `JL-MAP-FLOOR` AND ≫ golden-ω | tongue-overflow (concept spread > Kr) → drift/binding-death (NOT a spurious pass) | co-entrainment isometry on the forced channel; CEI-2 automatic (`H_FS=I`) |
| (d) resonance | **`SOFT-MODE-ALIGN-RECOVERS`** | drive along SOFT (low-λ `H_FF`) modes ≫ drive along STIFF modes, same operating point (the P-KEY test) | stiff-mode injection → contracted → chance | CEI-2 / DRIVE-SOFT-ALIGNMENT — the rank-2 axis of the golden diagnosis |
| (b) place | **`OVERLAP-IS-SIMILARITY`** | held-out decode MONOTONE in field-overlap fraction; graded overlap ≥ floor | disjoint (one-hot) fields → no held-out generalization → chance | overlap = similarity (a metric code, not a lookup) |
| (f) ear | **`LEARNED-EAR-BEATS-FIXED`** | EP-trained input map > fixed `JL-MAP-FLOOR` on held-out; EP grad = FD to `≤2e-7` | label-shuffled task → ear CANNOT beat chance (no phantom learning) | the CEI-2-closing refinement is learnable UPSTREAM (vs the downstream DG-FAIL) |
| (e) winding | **`WINDING-DESTROYS-METRIC`** | winding-address held-out ≤ chance while JL on the SAME data ≥4× chance | (negative token) — must FAIL to separate, and for the metric-destruction reason | re-freezes `WINDING-NO-SEPARATION` at verdict scale under the CEI lens |

**Predicted outcomes (HYPOTHESIS — rig NOT fired).** `JL-MAP-FLOOR` fires (`= W2 0.538`). `OMEGA-MAP-
SEPARATES` fires and should MEET the floor (CEI-1 met on the ω-channel) and may EXCEED it (CEI-2 automatic).
`SOFT-MODE-ALIGN-RECOVERS` is the pivotal experiment: if it fires, CEI-2 is real and the 18× contraction is
recoverable by aiming the drive — the clearest path past `0.538` toward the drive's `d′≈7`. `OVERLAP-IS-
SIMILARITY` fires wherever sparsity is in the Goldilocks band. `LEARNED-EAR-BEATS-FIXED` is the ceiling test.
`WINDING-DESTROYS-METRIC` fires as a confirmed negative (retrodicts `19149d3`).

---

## 5. THE HEADLINE BUILD RECOMMENDATION — (a)⊗(c), rank-ordered

1. **Replace golden with a fixed JL meaning→ω map on the native channel** (`encoding.rs` golden hash →
   JL projection feeding `organism.rs:273` `omega[i]`). Native channel (a) × proven map (c); day-1, no new
   learner, minimal diff. Expect `OMEGA-MAP-SEPARATES` to meet `JL-MAP-FLOOR`. **Falsifier (run first):** if
   a real JL→ω wire does NOT lift held-out concept-decode above chance on the engine substrate, W2's rank-1
   input-map claim does not transfer to the ω-channel and the diagnosis is scoped to the phase-clamp toy —
   report that.
2. **Operate DEEP-ORDERED** (Kr comfortably above the concept-ω spread), NOT the tongue edge (§2.5). Set the
   concept spread `≈` a fraction of the tongue width so distinct concepts occupy adjacent sub-tongues.
3. **Run the `SOFT-MODE-ALIGN-RECOVERS` probe** (candidate d as diagnostic): does aiming the drive at the
   soft modes recover the margin the random JL leaves on the table (`0.538 → ?`)? This is the single most
   informative experiment for getting past the floor, and it directly tests the golden diagnosis's rank-2
   axis.
4. **Only then** add a **learned ear (f)** to refine toward CEI-2, and **growth (a/b)** to subdivide the band
   as concept density rises — both second-order amplifiers, inert until step 1 holds (W2 §6: capacity is
   meaning-gated).

---

## 6. Tier ledger + honest gaps

| # | statement | tier | basis |
|---|---|---|---|
| 1 | settle `Φ:d↦y⋆(d)` is a function of the drive alone (binding atom) | **PROVEN-KERNEL** (leg iii cond.) | `BindingRelaxation.lean:90,148,164` |
| 2 | separation gain `G = ‖(H_FF)⁻¹H_FS‖` (IFT drive-sensitivity) | **DERIVED** (carried) | `BINDING_VS_SEPARATION §2.2` |
| 3 | substrate-native similarity = co-entrainment (pullback of settle metric); CEI criterion | **DERIVED** | §2.1–2.2 |
| 4 | ω-channel: `G = 1/(Kr cosφ⋆) = 1/λ_min(H_FF)`; three regimes = tongue geometry | **DERIVED** (elementary) | §2.3; consistent with `BINDING_VS_SEPARATION §3.1` |
| 5 | ω-drive `H_FS=I` ⇒ CEI-2 automatic; subset phase-clamp does not | **DERIVED** | §2.4 |
| 6 | CEI = CEI-1 (metric) + CEI-2 (soft-mode); G-scaled margin `‖Δd‖ ≷ ρ/G` | **DERIVED**, resting on **MEASURED** W2 | §2.4; `W2 §3,§4` |
| 7 | operate deep-ordered not edge (isometry needs SPD `H_FF`; edge amplifies noise) | **DERIVED** + **MEASURED** | §2.5; `W2 §5` |
| 8 | engine drives ω (`omega[i]=drive[i]`) with meaning-blind golden hash | **CARRIED** (engine, read) | `organism.rs:263-273`; `encoding.rs:4,16` |
| 9 | (c) JL/M-1 separates on the SAME substrate (`0.538` ~4.3× chance) | **MEASURED** (frozen) | `W2 §3`; `w2_separation_diagnosis.py:179` |
| 10 | (e) winding gives no separation window | **MEASURED** (frozen) | `WINDING-NO-SEPARATION` `19149d3`; `READOUT_LEDGER` row 6 |
| 11 | `finiteTempEP` trains any coupling differentiable in K (no cosine) ⇒ (a via ref-osc),(b),(f) EP-trainable | **PROVEN-KERNEL** | `FiniteTempEP.lean:206` |
| 12 | cancellation: only symmetric part exerts force (K routing part EP-invisible) | **PROVEN-KERNEL** | `Cancellation.lean:175` |
| 13 | growth ops available (consensus spawn; differentiating a collided pair) | **PROVEN-KERNEL** | `Growth.lean:163,233` |
| 14 | the ranked slate + all §4 Build tokens | **HYPOTHESIS** (rig NOT fired) | §3,§4 |

**Honest gaps (what this does NOT show).**
- **No scoring run fired.** Every §4 token and every ranking is HYPOTHESIS; the only MEASURED anchors are
  W2's `0.538`/`0.118` (rows 9, and the `−0.056/+0.178` cos-gaps) and the frozen `WINDING-NO-SEPARATION`
  (row 10). The rankings are a *reasoned* slate, not a measured leaderboard.
- **The Arnold-tongue reduction is single-node / mean-field.** `G = 1/(Kr cosφ⋆)` is the 1-site image of the
  full `‖(H_FF)⁻¹H_FS‖`; the multi-node H_FF spectrum (the real object) is not diagonalized here. The
  identification is exact for the diagonal/consensus limit and DERIVED-by-analogy for the coupled case
  (consistent with, and imported from, `BINDING_VS_SEPARATION`, itself DERIVED not kernel).
- **CEI-2 is a HYPOTHESIS, not a result.** DRIVE-SOFT-ALIGNMENT (`BINDING_VS_SEPARATION §6`) is a named
  non-degeneracy hypothesis; `SOFT-MODE-ALIGN-RECOVERS` is its first direct test. The ω-channel's "CEI-2
  automatic" claim (`H_FS=I`) is derived for the ω-tilt but has NOT been measured on the engine.
- **W2 is scoped to a phase-clamp toy** (`C=8`, `N≈34`, synthetic sphere-centroid meaning, random M-1). The
  central Build falsifier (§5 step 1) is exactly whether the rank-1 input-map claim transfers to the engine's
  ω-channel at scale — untested. The magnitudes are not promoted.
- **The WORLD_I upstream key is UNTESTED** (ledger + E5 errata) — so (d)/(f) upstream are HYPOTHESIS, and W3's
  "closure" is RESOLVED-BY-CONCESSION / scoped-to-toy, conditional on W2. **GROWTH placement is UNRESOLVED**
  (E1 errata, quantization) — the growth stories name an available op, they do NOT claim targeted placement
  works. Separation-optimal is DEEP-ORDERED, not the edge, **not `2/π`** — `2/π`/`R₀=0.30320246` is IMPORTED
  and appears in NO derivation above (anti-circularity).

---

## 7. Provenance (every file:line opened this session)

| claim | tier | source (read this session) |
|---|---|---|
| golden hash "maximally separates consecutive token IDs", meaning-blind BY DESIGN | CARRIED (engine) | `lattice_engine/src/encoding.rs:4-6,16-18` |
| drive injected as natural-frequency perturbation `omega[i]=drive[i]` | CARRIED (engine) | `lattice_engine/src/organism.rs:263-273` |
| `encode_l0_phase_drive` (JL random-proj, variant i); `encode_manifold_position_drive` (PCA meaning dirs); `det_uniform` frozen no-learner | CARRIED (engine) | `encoding.rs:52-64,66-140,140-160` |
| binding atom: restricted-grad, ω-limit⊆critical, unique on convex branch | PROVEN-KERNEL (leg iii cond.) | `BindingRelaxation.lean:90,148,164` |
| separation gain `G=‖(H_FF)⁻¹H_FS‖`; reciprocal `|λ_bind|·G≈‖H_FS‖`; three regimes; DRIVE-SOFT-ALIGNMENT | DERIVED | `docs/BINDING_VS_SEPARATION_2026-07-08.md §2.2,§2.3,§3.1,§6` |
| W2 rank-1 input-map-bound; golden `0.118`≈chance vs M-1 `0.538`; cos-gap `−0.056` vs `+0.178`; contraction `G_emp≈0.05`; separation is deep-ordered not edge not 2/π; capacity meaning-gated | MEASURED (frozen, 3 seeds) | `docs/W2_DIAGNOSIS_2026-07-08.md §3,§4,§5,§6,§7` |
| `golden_clamp`, `simprep_map` (gain-tuned random proj), `random_clamp` null, `make_semantics` | CARRIED (probe) | `experiments/ep_kuramoto/w2_separation_diagnosis.py:151,172,179,188` |
| Mouth = output-oscillator layer; settle IS decode; learned-linear reads `Re⟨c,e^{iθ}⟩` | DERIVED / MEASURED | `docs/MOUTH_AS_LATTICE_2026-07-08.md §1,§3` |
| `finiteTempEP` general `ι`, general `u`, NO cosine — trains any coupling differentiable in K | PROVEN-KERNEL | `FiniteTempEP.lean:206` |
| cancellation: `kuramotoGrad_eq_symPart` — only symmetric part exerts force | PROVEN-KERNEL | `Cancellation.lean:175` (also `:50` scalar atom) |
| growth: consensus spawn `x⋆=arg∑K e^{iθ}`; `differentiation_separates` `0<x₁⋆<π` | PROVEN-KERNEL | `Growth.lean:163,233` |
| `WINDING-NO-SEPARATION-WINDOW`; W1/W2/W3 walls; WORLD_I upstream key UNTESTED | MEASURED / CARRIED | `docs/READOUT_LEDGER_2026-07-08.md:103-105,121,196-201,232` |
| errata: W2 multi-cause; WORLD_I untested; GROWTH placement UNRESOLVED; edge conjecture refuted | CARRIED | `docs/ERRATA_2026-07-09.md E1,E3,E5` |
| Arnold-tongue `G=1/(Kr cosφ⋆)=1/λ_min`; CEI criterion; ω `H_FS=I`⇒CEI-2 automatic; G-margin equation | DERIVED (this doc) | §2 |

*Discipline: no scoring run performed; no lake track claimed; this file is `.md` only and is a NEW file I
own. No git, no lake, no edits to any other file. Read-only files respected: `w2_intervention.py`,
`mouth_lattice.py`, `MOUTH_AS_LATTICE`, `MOUTH_LATTICE_PREREG`, `W2_INTERVENTION_PREREG`,
`BIPARTITE_NONRECIPROCITY`, `Cancellation.lean` (cited, not edited). Canon constants (`z=4`, `K_BKT`,
`R₀(2/π)=0.30320246`) appear only at their proven tier and in NO derivation above.*

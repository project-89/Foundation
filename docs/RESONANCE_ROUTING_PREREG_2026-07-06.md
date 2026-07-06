# THE RESONANCE-ROUTING EXPERIMENT — PRE-REGISTRATION (2026-07-06)

---
> ## ⚠ AMENDMENT 2026-07-06 — OPERATOR FIX (referee-caught, blocking; the gate has NEVER been opened)
>
> This document is **UNTRACKED** (never git-committed); the verdict gate has never fired. This amendment
> is therefore legal and is made BEFORE any verdict run. It **supersedes** §2.4, §3.2, §4-last-¶, §5.2,
> §5.3, and §7 wherever they describe the ω-injection operator, and the `resonance_routing.py` rig is
> rebuilt to match. Every other section (task, dissociations §3.1/§3.3, readout ladder §4, same-word guard
> §1.4, both-way token *logic* §7) is unchanged.
>
> **THE DEFECT (a foregone RESONANCE-FAILS as built).** The original design injected the frequency channel
> into the **T=0 PD-ANCHORED settle** (`settle_omega`: `θ ← θ − step·(gradθ − ω)` with `gradθ` carrying the
> onsite `ANCHOR·sinθ·FREE_MASK` term). That map is a **CONTRACTION to a fixed point** (measured FTLE ≈ **−1.3**
> at every `Ω_SCALE ∈ [0.5, 60]`): the anchor pins the state at a shifted fixed point and **damps ω**, so it
> **cannot sustain the running limit cycle Arnold-locking requires**. Measured `frac_locked = 0.00` everywhere,
> and the positive token gates on `frac_locked ≥ 0.5` → **unreachable by construction**. The 2-oscillator toy
> (§10) locks correctly because it is the *free* Adler flow — the mechanism is real; the SUBSTRATE OPERATOR was wrong.
>
> **THE FIX (the operator).** The frequency channel is re-targeted into the **FREE-RUNNING finite-T noisy-Kuramoto
> dynamics** — the SAME operator (`edge_memory_v2.run_lattice` / `grad_H_dense`) that certified the memory edge
> `τ_e = 60`:
>
> &nbsp;&nbsp;&nbsp;`θ ← θ + dt·( ω − grad_coupling(W, θ) ) + √(2 D dt)·ξ` &nbsp; **(NO onsite anchor)**.
>
> The value band is CLAMPED (the value phase); the key band carries the natural-frequency **address**;
> internal+output run free (`ω = 0`); the key band is **NEVER** anchored. The readout reads the **running phase**
> directly (the F2–F5 tiers are rotation/co-rotation invariant). This operator CAN sustain a running limit cycle
> **and** CAN go chaotic — so the chaos guard is a REAL certification, not a guaranteed contraction.
>
> **EXHIBITED LOCKING POINT (the mechanism-existence deliverable — before any gate).** The rig's `locking_sweep`
> (`Ω_SCALE × K_int × D × window`) on the free operator EXHIBITS a clean lock at criticality:
>
> | K_int | Ω_SCALE | addr \|ω\| | D | window | frac_locked | \|running rate\| | FTLE | verdict |
> |---|---|---|---|---|---|---|---|---|
> | **0.90 (critical)** | **1.0** | **[2.5, 3.5]** | **0.30** | **600** | **1.00** | **2.10** | **−0.19** | **LOCKS + EDGE** |
> | 0.90 critical | 1.0 | [2.5,3.5] | 1.0 | 600 | 0.50 | 1.80 | **+0.10** | chaotic (VOID) |
> | 0.90 critical | 0.6 | [1.5,2.1] | 0.3 | 600 | 0.25 | 0.88 | −0.12 | no-lock (unresolvable) |
> | 0.30 disordered | 1.0 | [2.5,3.5] | 1.0 | 600 | 0.75 | 1.80 | **+0.28** | chaotic |
>
> Locking requires **resolvable addresses** (`Ω_SCALE ≥ 1.0`, so `|ω| ∈ [2.5,3.5]` — the near-0 band is
> unresolvable), **low noise** (`D = 0.3`; `D = 1.0` chaoses many cells), and a **long-enough window** (~400–600
> free-running steps). The chaos guard genuinely fires (positive FTLE at `D=1.0`), so *critical-not-chaotic* is a
> real both-way certification. **The mechanism EXISTS** on the free operator (was `frac_locked = 0.00` on the anchored one).
>
> **CORRECTED CHAOS GUARD.** FTLE is measured on the **free-running** map (Jacobian `I − dt·H_coupling`, ω constant
> so it drops out, noise absent from the linearization), NOT the anchored settle. Exhibited: critical FTLE ≈ **−0.19**
> at the locking point (edge, non-chaotic — not the −1.3 contraction, not chaos); `+0.08…+0.28` at `D=1.0` (CHAOTIC).
>
> **PINNED CONSTANTS (no FROZEN-PENDING left).** `D_NOISE = 0.3`; addresses = two-band resolvable set `|ω| ∈
> [OMEGA_MIN, OMEGA_MAX] = [2.5, 3.5]`, symmetric ±, permuted (CODE_SEED); `OMEGA_SCALE = 1.0` (the swept-axis
> point); `N_SETTLE = 600 / 150` (verdict/smoke) free-running steps per event (was 60/30 — too short for a running
> cluster); `CYCLE_FLOOR = 0.05` (|median key-band frequency| must exceed this = a sustained cycle, not pinned);
> `LYAP_CHAOS_CEIL = 0.02`; `LOCK_SPREAD_CEIL = 0.25`. **A0-b (§3.2) fixed-ω baseline is re-measured on the SAME
> free-running operator** (ω=0, key clamped to the PHI_KEY phase) — NOT the committed anchored winding number — so
> the A/B is clean (the ONLY difference is the frequency channel, not the operator). The positive token now REQUIRES
> the exhibited locking-point conditions (`frac_locked ≥ 0.5` AND `FTLE ≤ 0.02` at critical); all four both-way
> tokens and the same-word ω-blindness guard (verified clean) are UNCHANGED. Runtime projection: ~3.3 h.
---

**THE PHYSICS REFRAME THIS BUILDS ON.** The winding-readout verdict (`winding_readout_proto_results.json`,
commit `9b9b6d9`) closed the last loophole on the fixed-topology substrate: on the `EDGE_MEMORY_V2`
critical lattice, the routing task is **SUBSTRATE-NOT-READOUT** — even the best *structured* readout
(windings/PLM/Fiedler) does NOT recover content-routing (best-struct **0.155** vs flat-MLP **0.119**,
Δ_kill **0.036** < 0.15, anti-confound witness **0.031** < 0.10 → gate **FAIL**); the routing signal is
**NOT IN THE REPRESENTATION**. Memory on the same instrument was **PARTIAL** (features help,
best-struct 0.252, Δ_kill 0.128, gate PASS). So the certified statement is now sharp:

> **Fixed-topology, symmetric-cosine Kuramoto at criticality REMEMBERS (T-MEM / EDGE_MEMORY_V2) but
> does NOT content-route.**

**THE HYPOTHESIS (the reframe).** Memory is *state on a fixed graph*; **ROUTING is the graph becoming a
function of content**. The winding verdict says the fixed graph carries no routing — so routing needs a
*new degree of freedom* that makes the effective coupling content-dependent. This prereg tests the most
substrate-native candidate: **FREQUENCY / RESONANCE routing.** Encode the KEY in a natural frequency `ω`,
the VALUE in phase. Frequency-matched oscillators phase-lock (Arnold tongue / frequency clustering —
standard Kuramoto); mismatched ones drift. At query, the query frequency `ω_q` forms a *transient
coherent channel* with — and only with — the stored key at matching `ω`, and the bound value (a phase)
transports along that channel. This is **communication-through-coherence** (Fries): routing = **selective
coherence**. One new ingredient (`ω`), the SAME task, the SAME readout grid.

**Rig plan:** `experiments/ep_kuramoto/resonance_routing.py` (to be built), reusing `routing_check.py`
(task + arms + anti-cheat + attention/memory comparators) and `winding_readout_proto.py` (the feature
ladder + both-way adjudicator) VERBATIM (import-and-rebind, the `critical_carry_vehicle.py:patch_ev()`
idiom), plus the `omega_vehicle_test.py:settle_omega` ω-injection idiom. The ONE new physics ingredient
is the frequency channel; not one existing physics function is forked.

**STATUS OF THIS DOCUMENT:** THEORY + DESIGN (§0–§6, labeled per claim) + FROZEN PRE-REGISTRATION
(§5–§9, never edited above the freeze line after the registering commit). **NO VERDICT RUN in this
document.** The verdict grid is GATED (twice): (1) on this file being git-committed clean BEFORE launch
(`prereg_committed()` refuses `--run` until then — the house gate idiom copied from
`edge_memory_v2.py:1093` / `routing_check.py:736`), and (2) on the **anti-cheat + criticality battery**
(§3 / A0 + the OMEGA-CHAOS guard §2.4) passing at run start (abort with NO rows on failure). §10 records
the pre-freeze **numeric spot-check** (a 2-oscillator Arnold-tongue demo — DONE, `ALL_PASS`), which
proves the mechanism is LIVE but interprets no verdict number.

**Honest-label vocabulary (mandatory, house discipline):** STANDARD-lit / DERIVED-STANDARD / DERIVED /
EMPIRICAL / DESIGN-CHOICE / CONJECTURAL / HYPOTHESIS. **Never round up. A NULL is a result** — here
**RESONANCE-FAILS is a MAJOR honest negative** that redirects the whole language program, not a failure of
the experiment. Both-way falsifiers frozen BEFORE any run.

**THE SAME-WORD GUARD IS PARAMOUNT — routing is the thing we WANT, so max skepticism.** "Resonance ≈
routing" is a **RHYME** unless (i) the readout sees ONLY the resulting **phase field**, never the
frequency labels `ω`, and (ii) the key→value association **FORMS through the coupling dynamics**, not
hand-wired. §1.4 states these two conditions as hard design invariants and §2.4 confronts the
OMEGA-CHAOS precedent (ω on generic coupling CHAOSES — `OMEGA_VEHICLE_TEST`) head-on. This document
**STAGES** the sharp claim; it does not assert it.

---

## §0 THE SHARP CLAIM BEING STAGED (NOT asserted) — and its literature spine

**[HYPOTHESIS — the thesis this experiment probes, stated so it is falsifiable]** *Content-addressed
retrieval on a Kuramoto substrate is carried by SELECTIVE COHERENCE: a query oscillation at frequency
`ω_q` entrains (phase-locks) the stored trace laid down at matching `ω`, and only that trace, forming a
transient channel that transports the bound value phase to the readout. This routing is possible ONLY at
criticality — where the lattice sustains long-range but SELECTIVE coherence — and is destroyed by
over-synchronization (ordered) and by incoherence/chaos (disordered).* The experiment does not try to
prove this; it asks whether adding the frequency channel moves routing from **not-in-representation**
(the fixed-ω verdict, KNOWN) to **in-representation**, and whether that move is criticality-gated.

### 0.1 CITATION LEDGER (verified via web search 2026-07-06; central claim USED here, and its tier)

| # | source | locator | verified central claim USED here | tier |
|---|---|---|---|---|
| R1 | Kuramoto, *Chemical Oscillations, Waves, and Turbulence* (1984); Acebrón et al., *The Kuramoto model: a simple paradigm for synchronization phenomena*, Rev. Mod. Phys. 77, 137 (2005) | RMP review | coupled phase oscillators frequency-CLUSTER; a subpopulation within a coupling-set entrains to a common mean frequency; the rest drift — synchronization is SELECTIVE in frequency | STANDARD-lit |
| R2 | Adler (1946); Pikovsky, Rosenblum, Kurths, *Synchronization: A Universal Concept in Nonlinear Sciences* (2001); Strogatz, *Nonlinear Dynamics and Chaos* | Adler eq. / Arnold tongue | two oscillators with detuning `Δω` and coupling `K` PHASE-LOCK iff `\|Δω\| ≤ 2K` (the symmetric-pair Adler condition); the lock region in the `(Δω, K)` plane is the triangular **Arnold tongue**; the locked phase offset is `φ* = arcsin(Δω/2K)`; outside, `φ` winds at the drift rate `√(Δω² − (2K)²)` | DERIVED-STANDARD |
| R3 | Fries, P. — *A mechanism for cognitive dynamics: neuronal communication through neuronal coherence*, Trends Cogn. Sci. 9, 474–480 (2005) | [PubMed 16150631](https://pubmed.ncbi.nlm.nih.gov/16150631/); DOI 10.1016/j.tics.2005.08.011 | **communication-through-coherence (CTC)**: neuronal groups that oscillate COHERENTLY have open temporal windows for effective communication; groups that are not coherent do not effectively exchange signals — communication is GATED by coherence | STANDARD-lit (neuroscience hypothesis) |
| R4 | Fries, P. — *Rhythms for Cognition: Communication through Coherence*, Neuron 88, 220–235 (2015) | DOI 10.1016/j.neuron.2015.09.034 | a postsynaptic group receiving several presynaptic inputs responds **primarily to the presynaptic group to which it is coherent** ⇒ **selective communication through selective coherence** — the exact "route by matched rhythm" primitive | STANDARD-lit (neuroscience hypothesis) |
| R5 | Nelson & Kosterlitz universal jump; `EDGE_MEMORY_V2_VERDICT` §0.1, `EDGE_MEMORY_V2_PREREG §0.1` | in-tree | the QLRO/critical phase carries **certified scale-free (power-law) memory** in a marginal window (`β = 2/π` renormalized edge); the ordered phase collapses coherence, the disordered has none | EMPIRICAL (in-tree, CONFIRMED) |

**What the spine licenses, and what it does NOT.** R1–R2 are the *mechanism*: frequency selectivity is a
real, standard property of coupled oscillators, and the lock/drift boundary is the exact Arnold-tongue
condition `|Δω| ≤ 2K` (spot-checked LIVE in §10). R3–R4 are the *frame*: "route by matched rhythm" is a
named, published hypothesis (in neuroscience, itself not settled — imported as a *design metaphor with a
precise mechanical core*, NOT as proof). R5 is *why criticality is the phase to look in*. **None of these
is a proof that THIS substrate routes** — that is exactly what the verdict grid tests. The rhyme-vs-mechanism
line is §1.4.

---

## §1 THE MECHANISM — derived, tiered, and where it is a MECHANISM vs a RHYME

### 1.1 The locking primitive [DERIVED-STANDARD — R1, R2; spot-checked §10]

Two symmetrically-coupled phase oscillators
`θ̇_A = ω_A + K sin(θ_B − θ_A)`, `θ̇_B = ω_B + K sin(θ_A − θ_B)`
reduce (subtract) to the **Adler equation** for the phase difference `φ = θ_A − θ_B`:

&nbsp;&nbsp;&nbsp;`φ̇ = Δω − 2K sin(φ)`,&nbsp;&nbsp;`Δω = ω_A − ω_B`.

A fixed point `φ* = arcsin(Δω / 2K)` (⇒ phase-LOCK, a *frozen phase relation* = a coherent channel)
**exists iff `|Δω| ≤ 2K`** — the **Arnold tongue**. Outside (`|Δω| > 2K`), `φ` winds monotonically at
the drift rate `√(Δω² − (2K)²)` (no channel). §10 confirms all of this numerically to <1%: matched pair
PLV = 1.000, `φ*` exact, tongue boundary measured at `Δω_c = 1.025` vs `2K = 1.000` (sweep step 0.05).

### 1.2 From pair-locking to CONTENT-ADDRESSED retrieval [HYPOTHESIS — the construction]

Lift the pair primitive to a memory: assign each **key class** `k` a distinct natural frequency
`ω_key[k]` (a discrete *frequency address*); write a binding `(k, v)` by driving the substrate at
`ω_key[k]` while clamping the **value** phase `v`; the value phase leaves a frequency-tagged trace in the
lattice. At query, drive at `ω_q = ω_key[k_q]`. **Only** the stored trace at matching frequency lies
inside the query's Arnold tongue, so **only** it re-forms a coherent channel with the query, and its
value phase transports to the output oscillators; all mismatched traces drift and average out. The
readout reads the resulting **phase field** and decodes the value. This is content-addressing by
resonance: the *selector* is frequency match; the *payload* is transported phase — exactly R4's "respond
to the input you are coherent with." §10 check (5) demonstrates the minimal 3-oscillator instance:
a query locks to (PLV 0.993, transports the phase of) the matched store and drifts vs the mismatched one
(PLV 0.086).

### 1.3 Why this is the RIGHT new ingredient given the fixed-ω verdict [DERIVED]

The winding verdict already ran the substrate with **no frequency channel** (`ω ≡ 0`). Its result
(SUBSTRATE-NOT-READOUT) is the statement *"a fixed, content-independent graph carries no routing."*
Resonance routing is the minimal way to make the *effective* coupling content-dependent WITHOUT adding a
learned/plastic weight: at each event the ACTIVE frequency selects which stored oscillators are inside
each other's tongue, i.e. which bonds are effectively "on." The graph of *effective* couplings becomes a
function of the content-frequency — the reframe's requirement — realized by a single scalar per site
(`ω`), not a new weight matrix. This is why `ω` (not "learned K", the routing prereg's escalation) is the
first candidate: it is substrate-native and parameter-cheap.

### 1.4 THE SAME-WORD GUARD — two hard invariants that separate MECHANISM from RHYME [DESIGN-CHOICE, frozen]

Resonance routing is a physical mechanism **only if both hold**; the rig enforces both, and violating
either turns a "positive" into a lookup-table artifact:

- **(I) READOUT IS FREQUENCY-BLIND.** The readout (§4) sees ONLY the settled/co-rotating **phase field**
  `[cos θ, sin θ]` (and its winding/PLM/Fiedler derivatives) over the FREE internal+output oscillators.
  It is NEVER given `ω_key`, the active key index, or the frequency labels. If the readout could see `ω`,
  "retrieval" would be a hash lookup, not physical routing. (Guard: the feature functions in
  `winding_readout_proto.py:95–189` take only `theta`; they are re-used verbatim, so this is structural.)
- **(II) THE ASSOCIATION FORMS THROUGH THE DYNAMICS.** No per-context weight is set by hand. The binding
  `(k, v)` is written ONLY by running the ω-driven settle (`settle_omega`) through the FIXED coupling
  `W` (input→internal + torus), and retrieved ONLY by running the query settle. The trainable readout is
  fit on TRAIN contexts and frozen for HELD-OUT — it cannot encode any single held-out binding (the
  MQAR/per-context-random guarantee, inherited from `routing_check.make_context:173`). A held-out win ⟺
  the *dynamics* formed the association.

**A THIRD guard is forced by the OMEGA-CHAOS precedent (§2.4): the channel must FORM WITHOUT DESTROYING
CRITICALITY.** If the frequency drive pushes the lattice off the critical edge into chaos, any apparent
"routing" is chaotic mixing, not selective coherence — that is a real, reportable negative, not a pass.

---

## §2 WHY CRITICALITY — the 3-phase claim, and the OMEGA-CHAOS guard

### 2.1 The 3-phase prediction [HYPOTHESIS — the criticality claim, made falsifiable]

Frequency routing should exhibit the **SAME 3-phase fingerprint as memory** (`EDGE_MEMORY_V2`), and PEAK
at the edge:

| phase | operating point | coherence structure | routing prediction |
|---|---|---|---|
| **ordered** | `K_ORD = 3.00` (`r → 1`, collapsed) | everything syncs to one cluster; the tongue is so wide `2K ≫ Δω_addr` that ALL keys lock together — **NO frequency selectivity** | routing **FAILS** (no selection) |
| **critical** | `K_CRIT = 0.90` (QLRO edge, `r ≈ 0.7–0.94`) | long-range but SELECTIVE coherence; the marginal effective coupling resolves distinct frequency addresses while still transporting phase over the lattice | routing **WORKS** (peak) |
| **disordered** | `K_DIS = 0.30` (`r` low) | coupling too weak to form ANY channel; `2K ≪ Δω_addr` so nothing locks, or (with ω drive) incoherent/chaotic | routing **FAILS** (no channel) |

The physical crux: **selectivity wants keys OUTSIDE each other's tongues** (`Δω_addr > 2K_eff`, so
mismatched keys don't cross-lock) **while transport wants the query INSIDE the matched trace's tongue**
(`|ω_q − ω_key[k_q]| = 0 < 2K_eff`, trivially). Ordered makes `2K_eff` too large (loses selectivity);
disordered makes it too small (loses transport). **Only a marginal/critical `K_eff` can satisfy both** —
that is the mechanistic reason criticality is predicted to be privileged, and it is *specific to this
mechanism* (not imported hand-wavingly from "criticality is good").

### 2.2 The order parameter this is the same 3-phase axis as EDGE_MEMORY_V2 [DERIVED]

The three arms are a BKT/QLRO **K-sweep**, NOT a mean-field sync sweep. `K_CRIT = 0.90` is the
substrate's own **finite-size QLRO marginal edge** on the `L_INT = 10` torus (`routing_check.py:84`;
`r`/`τ_e`-certified by the finite-T instrument `em.run_lattice`), NOT the thermodynamic `β_edge = 2/π =
0.63662` renormalized jump. The rig re-certifies `r`/`τ_e` per arm (§6) so the phases land where nominally
forced — the referee-measurement punch inherited from `routing_check §11.4`.

### 2.3 The frequency-address scale is a SWEPT design axis, not a hidden knob [DESIGN-CHOICE]

Because the working window (§2.1) is `2K_eff < Δω_addr` AND `max|ω| < ω_chaos` (§2.4), the rig **sweeps
the ω-scale** `Ω_SCALE ∈ {small … large}` and reports routing accuracy vs `Ω_SCALE` at each phase. A
resonance router should show a **non-monotone `Ω_SCALE` profile at criticality** (too small ⇒ keys
unresolved, ⇒ chance; too large ⇒ chaos, ⇒ chance; a peak in between) and NO such peak off-critical. The
existence of a non-empty working window is itself an empirical outcome (it may be empty — see §7).

### 2.4 THE OMEGA-CHAOS GUARD — confronting the precedent head-on [EMPIRICAL precedent + frozen gate]

**The precedent (must not be papered over).** `OMEGA_VEHICLE_TEST_2026-07-04.md` found that restoring
`ω ≠ 0` on **generic dense random spin-glass `W`** with anchor/clamp pinning goes **PINNED → CHAOS,
skipping the clean racetrack**: for `σ_ω ≤ 0.25` all cells PINNED (`θ̇ ≈ 4×10⁻¹⁵`); above the
single-oscillator Adler unpinning `σ_ω ≈ a = 0.25`, the state is chaotic (`θ̇` grows to 2.37, positive
Lyapunov, `‖cross‖/‖diag‖` explodes to `10¹⁰⁹`). Harmonic-memory was **REFUTED** there. **That result is
a live threat to this one.**

**Why this rig is a DIFFERENT test (stated as a hypothesis, not an escape hatch).** Three differences,
each of which could fail: (a) the coupling here is **STRUCTURED** (a critical 2D-XY torus at `K_CRIT`),
not dense random spin-glass — the marginal QLRO edge may admit an entrainment window the frustrated
spin-glass lacked; (b) `ω` here is a **small DISCRETE content-ADDRESS** channel (a handful of separated
frequencies), not a broadband random drive engineered to desync; (c) the frequencies are chosen
**inside the safe band** `max|ω| < ω_chaos` and the rig SWEEPS to find whether such a band that also
resolves keys exists. **If no such band exists — if every `Ω_SCALE` that resolves keys also chaoses the
critical lattice — that is the finding: resonance-routing is INCOMPATIBLE with criticality on this
substrate** (token RESONANCE-DESTROYS-CRITICALITY, §7).

**The frozen guard (HARD gate, mirrors `OMEGA_VEHICLE §3.5`).** [**AMENDED 2026-07-06: measured on the
FREE-RUNNING operator, where chaos is a real possibility — NOT the anchored settle, which was a guaranteed
contraction.**] At each arm × `Ω_SCALE`, the rig measures, over held-out contexts:
1. the **order parameter** `r`/`τ_e` of the internal torus (the `em.run_lattice` phase certificate) — must
   stay in its arm's certified band (critical: `r ∈ [R_DIS_MAX, R_ORD_MIN] = [0.45, 0.85]`, `τ_e` marginal);
2. the **free-running finite-time Lyapunov exponent** (Benettin, Jacobian `I − dt·H_coupling`, ω constant so
   it drops out; noise absent from the linearization) over the query window: `FTLE ≤ LYAP_CHAOS_CEIL = 0.02`.
   This operator CAN go positive (chaotic) — exhibited critical FTLE ≈ −0.19 (edge) at `D=0.3`, `+0.08…+0.28`
   (CHAOTIC) at `D=1.0` — so the guard is a REAL both-way certification, not the −1.3 anchored contraction.

A "routing" number is REPORTED for a cell only if the cell is NOT chaotic. A critical-arm cell that is
chaotic cannot be a RESONANCE-ROUTES pass — it is logged as RESONANCE-DESTROYS-CRITICALITY. **This is the
guard that stops the OMEGA-CHAOS same-word trap** (chaotic mixing masquerading as content-routing).

---

## §3 THE DISSOCIATIONS — the anti-cheat, the crux (mirror the routing prereg 2×2)

The task must be UNSOLVABLE by anything but the resonance mechanism. Three dissociations, all frozen
BEFORE the run, all HARD-GATED (`anticheat_battery()` + the two new controls). Failure ⇒ ABORT, NO rows.

### 3.1 (A0-a) NOT memory / recency [DERIVED + EMPIRICAL — inherited verbatim]

The task is `routing_check.make_context` (`:173`): per-context random bijective binding, **interior
query** (`q ∈ {1..R−2}`, never first/last), DISTINCT values with `N_VAL = R`. So recency/primacy/frequency
carry ZERO information (the four A0-i oracles — last/first/most-frequent/prior — are provably at chance;
smoke-measured `last=first=0.000`, `freq=prior≈0.12`). A **contractive fading-memory ESN** (`ρ = 0.90 <
1`, provable fading memory) + ridge must score `< MEM_FAIL_CEIL = chance+0.10` on the routing target
(`routing_check.memory_only_control:509`). Randomizing positions leaves the answer content-addressed only.
**Memory-only control FAILS ⟹ a positive is not the CONFIRMED memory result re-run.**

### 3.2 (A0-b) NOT phase-similarity alone — the DIRECT A/B, the crux [the fixed-ω control]

**This is the sharpest dissociation and the reason the experiment is decisive.** The **fixed-ω control**
sets `ω_key[k] ≡ 0` for ALL keys and clamps the key band to the phase code `PHI_KEY[k]` — **no frequency
channel, no selectivity.** [**AMENDED 2026-07-06: this baseline is now RE-MEASURED on the SAME free-running
operator (`run_to_query_fixed`), NOT read from the committed anchored winding number.** The old A/B anchored
the baseline to the committed `witness ≈ 0.03`; that would confound the A/B with the operator change, so both
arms now share the free-running operator and the ONLY difference is the frequency channel.] The experiment is a
clean before/after on ONE operator:

> **Does adding the distinct-per-key frequency channel move the SAME readout grid on the SAME task from
> anti-confound-gate-FAIL (`witness ≈ 0.03`) to gate-PASS + Δ_kill clearing?**

The pre-registered routing metric is the **INTERACTION** (frequency channel isolated, phase-similarity
held constant):

&nbsp;&nbsp;&nbsp;`RESONANCE_GAIN := [best_struct_crit(freq-channel) − ch] − [best_struct_crit(fixed-ω) − ch]`

and the fixed-ω term is anchored to the committed `≈ 0.031` witness. A positive that is the SAME with and
without the frequency channel is NOT resonance — it is whatever the fixed substrate already did (i.e. not
routing). Only `RESONANCE_GAIN` beyond the margin isolates the frequency mechanism.

### 3.3 (A0-c) NOT the already-proven QLRO memory — the 2×2 (mirror `routing_check §11`) [frozen]

Every arm × ω-mode ALSO runs the **position-addressed MEMORY-CONTROL task**
(`winding_readout_proto.make_mem_ctrl_contexts:227`, lag `MEM_CTRL_LAG = 4`): same stream, same alphabet,
same settle budget — only the answer-selection rule differs (value at a FIXED lag, provably
recency-solvable, requires NO content-routing). The criticality claim rests on the **memory-held-constant
interaction**, not the main effect:

&nbsp;&nbsp;&nbsp;`ROUTING := [acc_crit(routing) − acc_offcrit(routing)] − [acc_crit(mem-ctrl) − acc_offcrit(mem-ctrl)]`,
&nbsp;&nbsp;`acc_offcrit = max(ordered, disordered)`.

A critical win that is the SAME size on both tasks (`ROUTING ≈ 0`) is the already-proven QLRO memory, not
routing ⇒ MEMORY-CONFOUND. This is the `routing_check.py:630` / `winding_readout_proto.dissociate:452`
adjudicator, reused verbatim.

**The three dissociations compose:** A0-a kills recency, A0-b (the fixed-ω A/B) isolates the frequency
channel from phase-similarity, A0-c isolates content-routing from QLRO memory. A RESONANCE-ROUTES verdict
must clear all three.

---

## §4 THE READOUT INSTRUMENT — reuse the winding grid VERBATIM (the same instrument that said "not there")

The readout is the `winding_readout_proto.py` feature ladder + adjudicator, unchanged — **the same
instrument that returned SUBSTRATE-NOT-READOUT for fixed-ω**. Reusing it exactly is what makes the A/B
clean (any change is the frequency channel, not the readout).

- **The feature ladder** (`winding_readout_proto.py:95–189`), all frequency-BLIND (guard §1.4-I):
  `F0_delta` (the deployed flat `|Δθ|` baseline) · `F0_mlp` (frozen-random MLP on `F0`, the generous
  deployed-readout emulation) · `F1_theta` (ridge on raw `[cos θ, sin θ]`) · `F2_field` (QLRO low-|k|
  slow modes) · `F3_fp` (PLM `cos Δθ` fingerprint histogram) · `F4_wind` (plaquette winding + toroidal
  holonomy) · `F5_fied` (Fiedler-mode projections) · `Fall` (concatenation).
- **Two readouts** (`winding_readout_proto.py:206`, `routing_check.ep_train_readout:363`):
  - **RIDGE** = "is routing PRESENT in the representation now" (the ceiling / fair best shot).
  - **EP** = "is it NATIVELY extractable" (the pre-registered native mechanism, EP-learned readout).
- **The primary metric** (`winding_readout_proto.adjudicate_task:401`): does the **best-structured** ridge
  readout CLEAR the **frozen margin the fixed-ω version FAILED**? Concretely — the anti-confound witness
  `max_family(acc − ch) ≥ ABOVE_CHANCE = 0.10` (gate that FAILED at 0.031 for fixed-ω) AND
  `Δ_kill = best_struct − F0_mlp ≥ KILL_MARGIN = 0.15` (that was 0.036 for fixed-ω). The margins are
  frozen and IDENTICAL to the winding design (`winding_readout_proto.py:74–80`); nothing is re-tuned.

**On reading a DRIVEN/rotating state (a subtlety, stated honestly).** [**AMENDED 2026-07-06.**] On the
FREE-RUNNING operator the query state co-rotates (a running limit cycle), so it never fixes. The
winding/PLM/Fiedler tiers (`F2–F5`) are **phase-DIFFERENCE based ⇒ global-rotation-invariant**, so they read
the relative-phase structure that carries the value regardless of the co-rotating global phase — this is the
mechanism-native readout and is PRIMARY. The raw `F1 [cos θ, sin θ]` is rotation-sensitive and is expected
noisier on the running state; it is REPORTED, not primary. **The running phase is read DIRECTLY** (no
co-rotating-frame snapshot, no `N_FREEZE`, and — per referee — NO anchor is ever applied to the key band; if a
readout snapshot ever needs stabilising it may anchor ONLY the output band). [DESIGN-CHOICE, break point stated.]

---

## §5 FROZEN DESIGN (the pre-registration; §5.1–§5.4 not edited after the registering commit)

### 5.1 Substrate + arms [DESIGN-CHOICE, frozen] — reuse `routing_check` arms VERBATIM

The internal bulk is the `L_INT × L_INT` 2D-XY torus reservoir (`routing_check.make_reservoir:294`), the
three operating points `K_DIS/K_CRIT/K_ORD = 0.30/0.90/3.00` (`routing_check.py:83–86`), fixed
input→internal + torus, trainable readout only. **The ONLY addition** is the frequency channel (§5.2).
The comparators are unchanged: attention baseline (`attention_baseline:458`, the content-router ceiling)
and the memory-only control (`memory_only_control:509`, must fail).

### 5.2 THE ONE NEW INGREDIENT — the frequency channel [DESIGN-CHOICE, PINNED] (**AMENDED: the FREE-RUNNING operator**)

> **AMENDED 2026-07-06.** The ω-injection is NO LONGER the anchored `settle_omega` (a contraction — see the
> top banner). It is the **FREE-RUNNING noisy-Kuramoto** operator (the `edge_memory_v2.run_lattice` /
> `grad_H_dense` operator that certified the memory edge), with NO onsite anchor.

A frozen discrete frequency-address set `OMEGA_KEY[N_KEY_CLASSES]` = a **two-band resolvable** set: distinct
magnitudes in `[OMEGA_MIN, OMEGA_MAX] = [2.5, 3.5]`, symmetric ±, permuted (CODE_SEED). Every address is a
*resolvable* running frequency (`|ω| ≥ OMEGA_MIN`) so every key CAN form a running cluster — the near-0 band
(where the key band pins and cannot cycle) is excluded. The event dynamics are the **free-running step**

&nbsp;&nbsp;&nbsp;`θ ← θ + dt·( ω − grad_coupling(W, θ) ) + √(2 D dt)·ξ`, &nbsp; `dt = min(DT, 0.9/ρ(W))`, `D = D_NOISE = 0.3`,

with `grad_coupling = em.grad_H_dense(θ, W, 1)` (NO anchor), the **value band CLAMPED** to `PHI_VAL[v]` (query:
`QUERY_CODE`), the **key band carrying** `ω = OMEGA_KEY[k]·Ω_SCALE` (the address; NEVER anchored, NEVER a
rotating phase-clamp), and internal+output free at `ω = 0` (they acquire frequency ONLY by entrainment — guard
§1.4-II). `run_to_query` is replaced by `run_to_query_free` (frequency arm) and `run_to_query_fixed` (the A/B
baseline). The readout reads the **running phase** directly (F2–F5 are co-rotation invariant); no anchor is
applied to the key band at any point (referee).

- **Frequency-channel arm** (`run_to_query_free`): `OMEGA_KEY[k]` DISTINCT per key.
- **Fixed-ω control (the A/B, §3.2)** (`run_to_query_fixed`): `ω ≡ 0`, key band clamped to the phase code
  `PHI_KEY[k]` — the phase-key baseline **re-measured on the SAME free-running operator** (NOT the committed
  anchored winding number; that would confound the A/B with the operator change).

### 5.3 FROZEN CONSTANTS

| symbol | value | role |
|---|---|---|
| task / arms / comparators | — | inherited VERBATIM from `routing_check.py:66–145` (N_KEY=24, N_VAL=R=8, chance 0.125, K_DIS/K_CRIT/K_ORD, ESN ρ=0.90, β_attn=30) |
| readout ladder + margins | — | inherited VERBATIM from `winding_readout_proto.py:45–84` (ABOVE_CHANCE 0.10, KILL_MARGIN 0.15, NULL_MARGIN 0.05, APPROACH_GAP 0.15, EXTRACT_GAP 0.10, PARTIAL_DECAY 0.15) |
| `OMEGA_KEY` **[AMENDED]** | two-band resolvable: \|ω\| ∈ `[OMEGA_MIN, OMEGA_MAX]=[2.5, 3.5]`, symmetric ±, permuted | the frequency-address set (every address resolvable) |
| `Ω_SCALE` sweep **[AMENDED]** | `{0.3, 0.6, 1.0}` (multiplies the magnitudes; **1.0 = the pinned point**) | the swept ω-scale axis (§2.3); reported per phase |
| `D_NOISE` **[NEW]** | `0.3` | EM noise/temperature; critical NON-chaotic here, chaotic at `D=1.0` (real guard) |
| `LYAP_CHAOS_CEIL` **[AMENDED]** | `0.02` (max FREE-RUNNING FTLE at the edge; `> 0.02` ⇒ CHAOS ⇒ VOID) | OMEGA-CHAOS guard (§2.4), measured on the free operator |
| `CYCLE_FLOOR` **[NEW]** | `0.05` (\|median key-band frequency\| must exceed = a SUSTAINED running cycle) | distinguishes a limit cycle from the old pinned/contracted state |
| `LOCK_SPREAD_CEIL` | `0.25` (max normalized key-band frequency spread to count IN the locked cluster) | Arnold-tongue coherence formed |
| `R_DIS_MAX / R_ORD_MIN` | `0.45 / 0.85` | phase bands (`routing_check.py:140–141`); critical `r` strictly between |
| `MEM_CTRL_LAG` | `4` | position-addressed dissociation lag (`routing_check §11.3`) |
| `L_INT` (verdict / smoke) | `10 / 6` | internal torus side (`routing_check.py:79–80`) |
| `N_SETTLE` (verdict / smoke) **[AMENDED]** | `600 / 150` | FREE-RUNNING steps per event (was 60/30 — too short for a running cluster; 600 is the exhibited locking window) |
| `N_TRAIN_CTX / N_HO_CTX` | `4000 / 2000` | readout train / held-out (`routing_check.py:98–99`) |
| `EP_EPOCHS` | `20` | EP-readout passes |
| `SEEDS` | `{101, 102, 103}` | fresh (NOT ep_vehicle `{42,43,44}`) |
| `CODE_SEED` | `89` | frozen phase codes + `OMEGA_KEY` draw |

(The `OMEGA_KEY`/`Ω_SCALE` bands and the `FTLE`/`r` guard thresholds are VERIFIED in the §10-adjacent
pre-freeze smoke of the built rig and frozen here; if a band misses, the smoke prints the measured value
and the constant is corrected BEFORE the freeze commit — the `routing_check §3.6` idiom.)

### 5.4 A0 — the hard gate at verdict start [frozen]

`anticheat_battery()` (`routing_check.py:538`, VERBATIM) — oracles at chance AND memory-only fails —
**AND** the OMEGA-CHAOS guard (§2.4) run per arm × `Ω_SCALE`. Any A0-a/A0-b/A0-c failure ⇒ `sys.exit`,
NO rows. A chaotic critical cell is not a routing row (logged separately).

---

## §6 FROZEN OBSERVABLES

Primary: **held-out routing accuracy at criticality, best-structured ridge readout** (frequency-channel
arm), and its clearance of the two frozen margins the fixed-ω version FAILED (witness ≥ 0.10, Δ_kill ≥
0.15). EP accuracy reported alongside (the native-extractable whisper). Comparators: `acc_attn` (ceiling),
`acc_mem` (must be low). Dissociations: the fixed-ω A/B interaction `RESONANCE_GAIN` (§3.2) and the
memory-held-constant `ROUTING` interaction (§3.3). Phase/criticality certificates per arm × `Ω_SCALE`:
`r_mean`, `τ_e`, `FTLE`, `‖θ̇‖`. Range-resolved `acc(d)` vs query-to-binding distance (the PARTIAL clause).
`Ω_SCALE` profile at each phase (the §2.3 non-monotone signature).

---

## §7 THE FROZEN VERDICT RULE — both-way tokens (decided BEFORE any run)

Let `g = RESONANCE_GAIN` (§3.2, freq-channel minus fixed-ω, criticality), `I = ROUTING` interaction
(§3.3, memory dissociated), `c = best-struct crit acc (freq channel)`, `o,s = ordered,disordered`,
`ch = 0.125`, `w = witness`, `Δk = Δ_kill`. **Every RESONANCE-ROUTES pass additionally requires the arm to
be NON-CHAOTIC (§2.4).** `adjudicate()`:

- **RESONANCE-ROUTES-AT-CRITICALITY** — critical arm is non-chaotic AND `w ≥ 0.10` AND `Δk ≥ 0.15` (clears
  the fixed-ω-FAILED margins) AND `c − max(o,s) ≥ PEAK_MARGIN` AND `g > MEM_MATCHED_MARGIN` (the frequency
  channel moved it, A/B) AND `I > MEM_MATCHED_MARGIN` (memory dissociated) AND `acc_attn − c ≤ APPROACH_GAP`.
  ⇒ *Frequency routing has a NATIVE physical solution, criticality required. The reframe (memory=fixed
  graph, routing=content-dependent graph) is realized by resonance.* Escalation: does learned/plastic `K`
  raise the ceiling further, or is `ω` sufficient?
- **RESONANCE-FLAT** — `c − ch ≥ 0.10` but `c − max(o,s) < PEAK_MARGIN` (works everywhere) OR
  `g ≤ MEM_MATCHED_MARGIN` (fixed-ω already did it — not the frequency channel) OR `I ≤ MEM_MATCHED_MARGIN`
  (it's the QLRO memory). ⇒ *Not the criticality/resonance mechanism.*
- **RESONANCE-FAILS** — the frequency channel does NOT route at ANY phase (`g ≤ 0` and no arm clears the
  fixed-ω margins). ⇒ **MAJOR honest negative: resonance is NOT the routing mechanism on this substrate.**
  Routing needs an IMPORTED mechanism (learned/plastic asymmetric `K` — the routing prereg's escalation; a
  gauge/vortex channel; a fast-weight asymmetric bond) or is substrate-irreducible. **This redirects the
  whole language program** (the transformer's data-dependent softmax may be genuinely needed).
- **RESONANCE-DESTROYS-CRITICALITY** — every `Ω_SCALE` that resolves keys drives the critical arm chaotic
  (FTLE > 0 / ‖θ̇‖ explosion) — the `OMEGA_VEHICLE` PINNED→CHAOS pattern reproduced on the structured
  lattice. ⇒ *Resonance-routing is incompatible with criticality here; the safe-ω window is empty.* An
  honest sub-negative distinct from RESONANCE-FAILS (the channel is not benign, not merely inert).
- **PARTIAL** — routing peaks at criticality and clears the margins but `acc(d)` decays to chance for far
  bindings (`Δfar ≥ PARTIAL_DECAY`). ⇒ *The RC computational ceiling (short-range / capacity-limited
  resonance), mirroring the memory ceiling.*

Robustness: single-seed-removal re-adjudication (branch-flip annotated), mirroring
`routing_check.adjudicate_routing:604` and `winding_readout_proto.py:426`. RIDGE-vs-EP whisper reported
with every token. `Ω_SCALE` profile reported with every token.

---

## §8 WHAT WOULD CHANGE EACH TOKEN (pre-committed reading)

- **RESONANCE-ROUTES-AT-CRITICALITY** ⇒ the §0 HYPOTHESIS graduates to EMPIRICAL-supported (not "proven";
  §1.4 guards and the S¹/finite-scale scope stand). The substrate does attention's *computation* via a
  native, parameter-cheap channel. `ω` becomes the reframe's answer to "how does the graph become
  content-dependent." Next: `Ω_SCALE`-window characterization, learned-`K` comparison, capacity scaling.
- **RESONANCE-FLAT** ⇒ frequency is not the criticality mechanism; the edge is not privileged for routing,
  or the fixed-ω substrate already contained whatever signal there is. Retire the resonance lead; escalate
  to learned/plastic `K`.
- **RESONANCE-FAILS** ⇒ the honest negative that MATTERS: routing is not resonance-native. The next
  experiment MUST make the coupling data-dependent (learned/plastic asymmetric `K`), or concede that
  content-routing is irreducible to a fixed-coupling Kuramoto substrate (break point 1 of the routing
  prereg made load-bearing). The whole "substrate computes like attention" language program pivots.
- **RESONANCE-DESTROYS-CRITICALITY** ⇒ the `OMEGA_VEHICLE` chaos generalizes to the structured critical
  lattice; the frequency degree of freedom and the criticality requirement are mutually exclusive here.
  Redirect to non-ω channels (gauge/vortex/fast-weight) — `ω` is off the table for THIS substrate.
- **PARTIAL** ⇒ quantify the range; test whether learned/plastic `K` or a deeper settle extends it.

---

## §9 SCOPE / NON-CLAIMS [honest]

This STAGES and PRE-REGISTERS; it does not prove §0. R1–R2 (frequency clustering, the Arnold-tongue
locking condition) are STANDARD-lit and spot-checked (§10); R3–R4 (communication-through-coherence) are a
published *neuroscience hypothesis* imported as a design frame with a precise mechanical core — NOT a
proof that this substrate routes. A positive is evidence the substrate *can* route by resonance at
criticality on THIS task at THIS finite scale (`L_INT = 10`, `R = 8`, S¹ phases) — not that attention *is*
resonance, and not a thermodynamic-limit claim. The `settle_omega` ω-injection breaks the E1/FiniteTempEP
gradient premises (the EP readout on the ω-driven sector is EMPIRICAL, not certified — same caveat as
`OMEGA_VEHICLE §0`); the RIDGE readout (frequency-blind, on the phase field) is the clean primary. The
OMEGA-CHAOS precedent is a live threat, not a solved problem — §2.4 confronts it and RESONANCE-DESTROYS-
CRITICALITY is a real, pre-registered outcome. `fast_settle.py` (FAST-CERTIFIED-CONFIRMED, median 2.46×)
does NOT drop in here (fixed `N_SETTLE = 60`, not certified depth — `routing_check.py:32–36`); settles
stay brute.

---
<!-- FREEZE LINE — nothing above this line is edited after the git commit that registers this prereg. -->

## §10 PRE-FREEZE NUMERIC SPOT-CHECK — the 2-oscillator Arnold-tongue demo (DONE; mechanism LIVE, NOT a verdict)

`experiments/ep_kuramoto/resonance_arnold_demo.py` (deterministic, RK4, numpy-only, no RNG;
`resonance_arnold_demo_results.json`). This proves ONLY that the locking primitive (§1.1) and the minimal
content-addressing instance (§1.2) are LIVE — it interprets NO verdict number and touches no lattice.
**`ALL_PASS = True`** (`K = 0.5`, `2K = 1.0`):

| check | result | vs theory (R2) |
|---|---|---|
| (1) MATCHED `Δω = 0` | **locks**, PLV `1.0000`, mean-freq-diff `0` | tongue interior ⇒ lock ✓ |
| (2) INSIDE `Δω = 0.6 < 2K` | **locks**, PLV `1.0000`, `φ*_meas = +0.6435` | `arcsin(0.6/1.0) = +0.6435` EXACT ✓ |
| (3) OUTSIDE `Δω = 1.6 > 2K` | **drifts**, PLV `0.348`, drift `1.2516` | Adler `√(1.6²−1.0²) = 1.2490` (<0.3%) ✓ |
| (4) TONGUE boundary sweep | `Δω_c ∈ [1.000, 1.05]`, midpoint `1.025` | vs `2K = 1.000` (err `0.025`, step `0.05`) ✓ |
| (5) RESONANCE ROUTING toy | query→MATCHED PLV `0.9934` (transports phase); query→MISMATCHED PLV `0.0860` | content-addressing by resonance ✓ |

**Reading (mechanism only):** a frequency-matched pair forms a coherent channel and transports phase; a
mismatched pair does not; the lock/drift boundary is the Arnold-tongue condition `|Δω| ≤ 2K` to <3%; and a
query selects — by frequency match alone, through the coupling dynamics — the matching stored oscillator's
phase while rejecting the mismatched one. The mechanism the full rig is built on is LIVE. **This is not
evidence the LATTICE routes** — that is the gated §7 verdict, which does not run until this file is
committed clean and the rig (`resonance_routing.py`) matches it.

## §11 GATE MECHANISM + REUSE LEDGER

**Gate** (`prereg_committed()`, copied from `routing_check.py:736` / `edge_memory_v2.py:1093`): the rig
`resonance_routing.py:--run` resolves THIS file relative to `foundation/`, requires it `git ls-files`-
tracked AND `git diff HEAD` clean, else refuses; `--run` additionally needs `--confirm-verdict` AND the
A0 + OMEGA-CHAOS battery (§5.4) passing. `--smoke` never touches the gate except to report it.

**Reuse (import-and-rebind, NO fork):** `rc = routing_check` — `make_context, make_contexts,
make_reservoir, patch_ev, substrate_features, ridge_fit/predict, ep_train_readout, eval_ep,
attention_baseline, memory_only_control, anticheat_battery, adjudicate_routing, K_DIS/K_CRIT/K_ORD,
PHI_KEY/PHI_VAL/QUERY_CODE/PSI_VAL, N_VAL_CLASSES, R_BINDINGS, CHANCE` (`routing_check.py:66–767`).
`wr = winding_readout_proto` — the feature ladder `feat_*` + `run_task` + `adjudicate_task` + `dissociate`
+ `make_mem_ctrl_contexts` + all frozen margins (`winding_readout_proto.py:45–465`). `ev = ep_vehicle` —
`grad_theta(:163), settle_n(:174), step_of(:158), dHdW_pairs(:228), upd_matrix(:232), hessian_free(:196)`.
`omega_vehicle_test` — the `settle_omega(:81)` / `grad_omega(:69)` ω-injection idiom (the `(★)` drift).
`em = edge_memory_v2` — `lattice_neighbors, run_lattice, phase_two_time_acf_unbiased, lambda_mem` (the
finite-T phase certificate). **The ONLY new code is `run_to_query_omega` (the rotating-key-clamp ω-driven
settle) + the OMEGA-CHAOS guard (`r`/FTLE/‖θ̇‖) + the `RESONANCE_GAIN` A/B adjudicator.** Not one physics
function is copied.

---

## Status ledger

| claim | tier |
|---|---|
| Arnold-tongue locking `\|Δω\| ≤ 2K`; `φ* = arcsin(Δω/2K)`; Adler drift `√(Δω²−4K²)` | DERIVED-STANDARD (R1,R2) + spot-checked §10 |
| communication-through-coherence = route by matched rhythm (the frame) | STANDARD-lit neuroscience hypothesis (R3,R4) — a metaphor with a precise core, NOT proof |
| fixed-ω substrate does NOT content-route (SUBSTRATE-NOT-READOUT) | EMPIRICAL, CONFIRMED (`winding_readout_proto_results.json`, commit 9b9b6d9) |
| resonance routing works AT CRITICALITY on this lattice | HYPOTHESIS — the gated §7 verdict (NOT run here) |
| criticality is required (3-phase peak) | HYPOTHESIS — §2.1, mechanistically motivated by the `2K_eff` selectivity/transport window |
| ω on generic coupling CHAOSES (PINNED→CHAOS) | EMPIRICAL, CONFIRMED (`OMEGA_VEHICLE_TEST`) — the live threat §2.4 guards against |
| the safe-ω window (resolves keys AND stays critical) is non-empty on the structured lattice | OPEN — the crux; may be empty (⇒ RESONANCE-DESTROYS-CRITICALITY) |
| 2-oscillator mechanism is LIVE (matched locks/transports, mismatched drifts) | EMPIRICAL, DONE (§10, `ALL_PASS`) |

*The spot-check is deterministic and bit-reproducible. This prereg freezes the design + both-way tokens +
the OMEGA-CHAOS guard BEFORE any lattice run; the verdict cannot run until this file is committed clean and
`resonance_routing.py` matches it (the gate enforces prereg-committed-clean).*

# SWEEP A2 — DRIVE / INPUT (hostile stage audit)

*Foundation audit note, 2026-07-09. Read-only against COMMITTED state (HEAD `8ca17ed`, kernel 166 nodes).
NO commits, NO lake, NO verdict firing. Every `file:line` was opened on disk this session before being
cited (INTEGRITY SCAR discipline). Inherits `docs/ERRATA_2026-07-09.md` (`c827103`) verbatim; repeats none
of its refuted claims (in particular: "δ is outside EP" stays REFUTED — the Zeeman ear's phase channel is
EP-trainable, `Zeeman.lean:197` `zeemanEarPhaseEP`).*

**Charge audited:** *"everything is downstream of how tokens drive the substrate."* A stage audit that finds
no risk in its stage is a FAILED audit — this one finds five, one of them a live bottleneck candidate.

---

## 0. VERDICT (one line)

The input-map claim (a) is TRUE and MEASURED, but its causal weight (b) is bounded — the map buys the entire
*above-chance* signal (`0.118→0.538`) yet the settle's ~18× contraction still discards the drive's ceiling
(`0.538` vs `0.986`), so the input is **rank-1 but NOT sufficient**. The load-bearing risk is (c)/(e): **the
CLEAN verdict corpus (W2, passive-kernel, binding-by-relaxation, the coupling-routing negatives, readout,
rolling-EP) is all measured on the EP-legal phase-CLAMP / Zeeman channel, while (i) the deployed ENGINE and
(ii) the RESONANCE / frequency-routing FAIL run the EP-ILLEGAL ω-tilt.** The single direct ω-vs-clamp
measurement on disk (`drive_maps` smoke) shows the ω version of the *winning* map falling BELOW chance while
the clamp version clears it — so the DRIVE_MAPS headline "port JL→ω" is, at smoke scale, **contradicted by
its own rig**, and its §5 falsifier is pointing at FIRE. The CEI criterion (d) is **definitional, not a
theorem**; the ~20× design equation rests on a clamp-measured `G` and does not yet survive contact with the
ω data. **Bottleneck finding: the drive channel is a genuine root-cause candidate for the ENGINE-side and
RESONANCE-side divergences — but it does NOT explain the clamp-channel wall, which stands independent of ω.**

---

## 1. (a) The golden hash IS meaning-blind by design — VERIFIED, and it is rank-1 for separation

**VERIFIED on disk.** `lattice_engine/src/encoding.rs`:
- `:4` — "which maximally separates consecutive token IDs in phase space" (module doc).
- `:16-18` — `token_to_phase`: `theta = 2π·(token_id·φ) mod 1`; "maximally separates consecutive token IDs …
  because φ is the 'most irrational' number … the lowest-discrepancy 1D sequence."
- The map is a pure function of `token_id` (`:21` `token_id as f32 * PHI`) — no semantic argument enters. A
  token's phase is decorrelated from its *meaning* by construction; synonyms get uncorrelated codewords.
  **This is meaning-blind BY DESIGN — TRUE.** [tier: **MEASURED** (engine source, read)]

**Held-out decode = chance, and M-1 rescues it. VERIFIED.** `docs/W2_DIAGNOSIS_2026-07-08.md:17,99-100`:
golden-ratio hash → held-out concept-decode **`0.118`** (≈ chance `0.125`), drive synonym cos-gap **`−0.056`**
(no meaning at the drive); similarity-preserving M-1 map on the SAME substrate → **`0.538`** (~4.3× chance),
cos-gap **`+0.178`**; Δ = **`+0.420`**. Per-seed golden is pinned at chance (`0.073/0.130/0.151`, `:102`).
So the input map is **rank-1 for SEPARATION** — the single most consequential lever is upstream of the
substrate. [tier: **MEASURED** (frozen, 3 seeds)]

---

## 2. (b) How much does the input actually explain? — QUANTIFIED (and it is NOT the whole wall)

The task's own framing: "W2-STANDS shows fixing the input does NOT break the wall." Confirmed and quantified
against the frozen surfaces:

| quantity | value | source (read) | reads as |
|---|---|---|---|
| golden held-out decode | `0.118` ≈ chance `0.125` | `W2_DIAGNOSIS:99` | input carries nothing |
| M-1 held-out decode (input FIXED) | `0.538` (~4.3× chance) | `W2_DIAGNOSIS:100` | input is the rank-1 lift |
| **raw M-1 DRIVE decode (pre-settle ceiling)** | **`0.986`**, d′ `7.42` | `out_w2_intervention.log:39` | the info the drive HOLDS |
| **M-1 SETTLED decode (post-settle)** | **`0.575`**, d′ `0.54` | `out_w2_intervention.log:36` | what survives the settle |
| unsupervised eigvec-recovery raw→settled | `0.814 → 0.053` | `out_w2_intervention.log:39,36` | ~15× recovery collapse |
| settle contraction `G_emp` | `≈0.05` (~18×) | `W2_DIAGNOSIS:134`; `DRIVE_MAPS:53` | the residual, non-input |

**The decomposition.** Fixing the input moves held-out decode from `0.118` (chance) to `0.538` — that Δ =
`+0.420` is the *entire above-chance signal*, and it is 100% attributable to the input map. **But** the drive
itself carries `0.986` (d′ 7.42); the settle throws away the gap from `0.538` to `0.986`. That residual gap is
NOT the input — it is the ~18× contractive settle (`G_emp≈0.05`), the OPERATING-POINT requirement (separation
needs the ordered phase, `W2_DIAGNOSIS:159,169-170`), and the meaning-gated CAPACITY ceiling
(`W2_DIAGNOSIS:196,199`, golden Δacc `≈−0.002` every seed). `W2_DIAGNOSIS:16` states it in one line: **"W2 is
MULTI-CAUSE, and its rank-1 cause is the INPUT MAP."** Multi-cause, not mono-cause.

**Quantified answer to (b): the input map explains all of the difference between chance and `0.538`, i.e. the
*existence* of separation. It explains NONE of the `0.538→0.986` shortfall, which is the settle's own
contraction.** The charge "everything is downstream of the drive" is FALSE as stated: separation's *presence*
is downstream of the drive; separation's *magnitude ceiling* is downstream of the settle. [tier: **MEASURED**]

This is consistent with the passive-kernel verdict, which localizes a *different* deficiency (the trained
critical substrate is beaten at the headroom task by a generic reservoir) that no input map can touch —
`out_passive_kernel.log:13`: J0(trained critical)=`0.379` < J3(generic random reservoir, ρ* swept)=`0.854`,
chance `0.040` (VERIFIED; per-seed `:5,7,9`). The settle-side problems are real and input-independent.

---

## 3. (c) THE ω-vs-ZEEMAN CHANNEL — the systematic confound, and it runs OPPOSITE to the naive fear

### 3.1 The engine drives ω (EP-illegal); the kernel certifies only the clamp (EP-clean)

**Engine = ω-tilt. VERIFIED.**
- `lattice_engine/src/organism.rs:267` — `drive = encode_token_drive(token_ids, …)` (the golden hash).
- `:270` comment "Inject first band as omega[node] = drive[node]." `:272-273` — `for i in 0..inject_len {
  self.l1.omega[i] = drive[i]; }`.
- `lattice_engine/src/kuramoto.rs:89` — `let mut d = phase.omega[i]; // natural frequency`. So the injected
  drive is consumed as a **natural-frequency tilt** in θ̇. [tier: **MEASURED** (engine source)]

**The kernel proves the CLAMP/Zeeman channel is EP-clean, and states (in prose) that the ω-tilt is not.**
`Foundation/Rung0_Substrate/Zeeman.lean`:
- `:78` `zeemanEnergy_bddBelow` — the phase-clamp ear `E_in = −∑ hᵢ cos(θᵢ−φᵢ) ≥ −∑|hᵢ|` (PROVEN, blessed
  three, no sorry).
- `:107` `drivenEnergy_bddBelow` — `kuramotoEnergy K + zeemanEnergy h φ ≥ −∑|Kᵢⱼ|−∑|hᵢ|`: the CLAMP-driven
  total stays bounded below, so the Gibbs equilibrium that grounds `finiteTempEP` transfers. (PROVEN.)
- `:129` `zeeman_hasGradientAt` — the clamp's `H_FS` is a DIAGONAL per-site field (generically full-rank),
  NOT the ω-tilt's identity.
- `:197` `zeemanEarPhaseEP` + `:170` `zeemanEarMagEP` — BOTH the field strength `h` and the reference phase
  `φ` of the ear are EP-trainable (this is what REFUTES "a phase inside a cosine is outside EP").

**CRITICAL AUDIT CAVEAT (a risk in this stage).** The claim "the ω-tilt is EP-ILLEGAL / breaks
`kuramoto_bddBelow`" is stated only in PROSE — `Zeeman.lean:8-10,67-68,75-76` ("`−∑ωᵢθᵢ` is LINEAR in the
angle, multivalued on the torus, and unbounded below"). There is **no Lean theorem** asserting the ω-tilt
fails `BddBelow`. The kernel certifies the CLEAN channel (positive lemmas) and is SILENT on the illegal one.
The prose claim is mathematically obvious (a nonzero linear functional on the phase lift ℝ is unbounded
below), but the audit must tier it honestly: **the "ω is EP-illegal" premise is DERIVED/structural, not
PROVEN-KERNEL.** [tier: **DERIVED** — carried, not certified]

**Second caveat — the word "unbounded" is about the ENERGY, not the ω VALUE.** The engine's ω values are
*bounded* to `[0, 2π)` (`encoding.rs:21-22` wraps to `[0,TAU)`). "Unbounded below" refers to the tilt ENERGY
`−∑ωᵢθᵢ` on the phase cover, which winds — a nonzero bounded ω still produces an unbounded-below potential.
And the engine's L1 runs a *deterministic* Kuramoto integration, not a Gibbs sampler, so the illegality does
not make the engine *crash*; it makes the finite-T EP LEARNING theorem (`FiniteTempEP.lean:206`)
inapplicable to the ω-driven substrate. The bite is on the **theory→engine bridge**, not on numerical
stability. [tier: **DERIVED**]

### 3.2 Channel census — which frozen tokens were measured on WHICH drive (traced on disk)

| rig / frozen token | drive channel | evidence (read) | EP-legal? |
|---|---|---|---|
| **passive_kernel** (PASSIVE-KERNEL verdict) | **phase CLAMP** (Dirichlet) | `passive_kernel.py:184` `theta[self.S]=clamp_S`; `:132,145` "clamped … Dirichlet drive" | **clean** |
| **w2_separation_diagnosis** (W2 DIAGNOSIS) | phase CLAMP | `:130` "clamped T=0 relaxation"; `golden_clamp`/`simprep_map` | clean |
| **w2_intervention / end_to_end** (W2-STANDS / THE BAR) | phase CLAMP | `passive_kernel.py:130` cites `w2_intervention.py:120-161` / `end_to_end.py:115-156` | clean |
| **binding_by_relaxation** (the arc's only positive, J=0.556) | phase CLAMP + onsite cos-anchor | `binding_by_relaxation.py:431` `settle_offset(…clamp_idx…)`, `:16-17` `anchor*sin(theta)` (∇ of −cos) | clean |
| **readout_candidates / readout_diagnosis** | phase CLAMP | `readout_candidates.py:134` `clamp_S=enc.codeword(...)[sub.S]` | clean |
| **rolling_ep** (ROLLING-EP infeasible) | phase CLAMP (explicit) | `rolling_ep.py:10` "Dirichlet clamp (phase pinned, zeroed gradient)"; `:214` `theta[self.S]=clamp_val_S` | clean |
| **routing_check / flash / gauge / l0_keyed / compositional / settle_timecourse** (the coupling-routing negatives) | onsite ANCHOR + `β·ψ` phase-anchor (Zeeman-family), NOT ω | `routing_check.py:91` `ANCHOR=0.25` "onsite anchor (clamped Hessian PD)", `:377-378` `ev.settle_n(W, th_q, ±β, psi, …)`; `settle_timecourse_key.py:141` `settle_n_depth(W,θ0,β,ψ,n)` | clean |
| **multiband_substrate** | phase CLAMP | `multiband_substrate.py:314` `theta[clamp_mask]=theta0[clamp_mask]` | clean |
| — | — | — | — |
| **THE ENGINE** (l0_clr F1≈0.025 plateau; −46% PPL prototype claim) | **ω-TILT** | `organism.rs:272-273` → `kuramoto.rs:89` | **ILLEGAL** |
| **resonance_routing** (RESONANCE / frequency-routing FAIL) | **ω-TILT** (key→ωᵢ) | `resonance_routing.py:22,40` "Encode the KEY in natural frequency omega_i" | **ILLEGAL** |
| **active_exploration_routing** | **ω-TILT** | `active_exploration_routing.py:125` "free-running omega operator of resonance_routing" | **ILLEGAL** |
| **drive_maps** `omega_jl`/`omega_golden` arms (SMOKE only, unfired) | **ω-TILT** (isolates channel) | `drive_maps.py:105-115` `"channel":"omega"` | illegal (by design, to test it) |

**What the census means for the charge.** The confound EXISTS but runs OPPOSITE to the naive fear: **the
entire VERDICT corpus is on the EP-clean channel**; the EP-illegal ω-channel appears only in (i) the deployed
engine and (ii) the frequency/resonance routing FAIL. Therefore:

- **NO clean-channel frozen token is invalidated by the ω-illegality** — W2, passive-kernel, binding, readout,
  rolling-EP, and the coupling-routing negatives all ran on the clamp/Zeeman channel the kernel certifies.
- **The RESONANCE-routing FAIL is CONFOUNDED by the drive channel.** `resonance_routing.py:29-30` records that
  the ω-channel is independently known to be pathological: "OMEGA_VEHICLE_TEST found omega!=0 CHAOSES on
  GENERIC / spin-glass coupling … harmonic-memory REFUTED: 'PINNED → chaos'." So the frequency-routing FAIL
  does NOT cleanly establish "frequency-routing is impossible"; it may fail because **ω chaoses**, a
  drive-stage artifact. This is a divergence whose interpretation this stage must caveat. (resonance_routing
  is itself BUILD+SMOKE, verdict GATED/unfired — `resonance_routing.py:6` — so it is not even a frozen
  positive; but where it is cited as a routing NEGATIVE, the ω-confound applies.)
- **The engine→theory bridge is broken at the input.** Every clean EP/binding result (the binding atom
  `BindingRelaxation.lean:90,164`; `finiteTempEP`; the passive-kernel headroom) is proven/measured on the
  clamp/Zeeman channel. The engine feeds ω. So NO clean result transfers to the engine's actual input path
  without the channel swap `DRIVE_MAPS §5` itself recommends — and (§5 below) that swap smoke-*underperforms*.

[tier for the census: **MEASURED** (each rig read this session)]

---

## 4. (d) The CO-ENTRAINMENT ISOMETRY criterion — DEFINITIONAL, not derived; and the design equation is clamp-anchored

**CEI is a definition wearing a derivation's label.** `docs/DRIVE_MAPS_2026-07-08.md`:
- The FRAMEWORK it rests on IS proven: the settle `Φ: d ↦ y⋆(d)` is a function of the drive alone
  (`BindingRelaxation.lean:90` `restrictedEnergy_hasGradientAt`, `:164` ω-limit⊆critical, `:148` uniqueness —
  PROVEN-KERNEL, leg iii CONDITIONAL on the convex branch). [tier: **PROVEN-KERNEL** (conditional)]
- The CRITERION itself is labeled, by the doc, **"DERIVED (definitional, anchored on the binding atom)"**
  (`DRIVE_MAPS:109`, and `:88` "a good map must make `Φ∘E` an approximate isometry"). The word *definitional*
  is the tell: CEI DEFINES the substrate-native metric as the pullback `d_sub(d,d') := ‖Φ(d)−Φ(d')‖`
  (`:93-96`) and then ASSERTS that admissibility = intertwining that metric with the semantic one (`:106`).
  This is a reasonable, well-motivated *choice of criterion*; it is **not a theorem**. [tier: **DERIVED**
  (definitional / asserted) — flagged]
- The Arnold-tongue realization `G = 1/(Kr cosφ⋆) = 1/λ_min(H_FF)` (`:127`) is elementary algebra but is a
  **single-node / mean-field** reduction — the doc itself concedes this (`:421-424`: "single-node / mean-field
  … the multi-node H_FF spectrum … is not diagonalized here … DERIVED-by-analogy for the coupled case"). The
  full `‖(H_FF)⁻¹H_FS‖` object is not diagonalized anywhere. [tier: **DERIVED** (mean-field only)]

**The ~20×-over-separation design equation (`DRIVE_MAPS §2.4`, `:159-170`).** `‖Δd‖ ≷ ρ/G` with `G≈0.05`
demands over-separating concepts by ~20× the readout resolution. Its numeric premise `G_emp≈0.05` is
**MEASURED ON THE CLAMP** (`W2_DIAGNOSIS §4`, `:134`), and its "ω-drive satisfies CEI-2 automatically because
`H_FS=I`" claim (`DRIVE_MAPS:172-177`) is DERIVED for the ω-tilt but, by the doc's own admission,
**"has NOT been measured on the engine"** (`DRIVE_MAPS:427`).

**Does the design equation survive the passive-kernel result?** Partially, with a demotion:
- It is NOT refuted — the passive kernel scores a different task (headroom joint-constraint), not held-out
  decode.
- But the passive kernel DEMOTES the equation's framing. The ~18× contraction was presented as a property of
  the *trained critical substrate*; the passive kernel shows a **generic random reservoir contracts and
  solves the settle just as well or better** (J3 `0.854` > J0 `0.379`, `out_passive_kernel.log:13`). So the
  contraction to design around is a **generic reservoir property, not a signature of the trained critical K**
  — the "operate deep-ordered on the *trained* substrate" recommendation (`DRIVE_MAPS §5 step 2`) loses its
  special status. Note the DISCLOSED ASYMMETRY (task facts + `passive_kernel.py` doctrine): J3's ρ* was
  SWEPT while J0 was PINNED at K_CRIT — which itself vindicates `DRIVE_MAPS §2.5` ("operate deep-ordered, NOT
  at the marginal edge"): the pinned-at-critical arm LOST. The operating point is a free knob that matters
  more than the training — a refinement the design equation does not encode. [tier: **MEASURED** vs
  **DERIVED**; net: design equation SURVIVES weakly, its "trained-substrate" motivation is UNDERCUT]

---

## 5. (e) BOTTLENECK RISK — is the drive THE root cause? The one direct ω-vs-clamp datum contradicts the headline

**The passive-kernel headroom rig uses a CLAMP drive → its verdict is NOT confounded by ω. CONFIRMED.**
`passive_kernel.py:184` (`theta[self.S]=clamp_S`), `:132` ("clamped … Dirichlet drive"). So the answer to the
task's sharpest sub-question is **yes**: the passive-kernel result is clean w.r.t. the drive channel — its
"physics-decorative / random-reservoir-wins" finding is a real property of the CLAMP substrate and cannot be
dismissed as an ω artifact. Good news for *that* verdict; it also means the passive kernel speaks to the
clamp substrate, not the ω-engine.

**BUT the single direct measurement of the DRIVE_MAPS headline is on disk, and it points the other way.**
`drive_maps.py` is purpose-built to isolate CHANNEL: `m1_phase` (JL on the CLAMP channel) vs `omega_jl` (the
IDENTICAL JL projection on the ω channel) — `drive_maps.py:94-115`, "m1_phase vs omega_jl isolates CHANNEL
(identical code)." The smoke run (`drive_maps_results_smoke.json`, C=4, 1 seed, chance `0.25`):

| arm | channel | drive-ceiling (pre-settle) | held-out decode (post-settle) |
|---|---|---|---|
| `m1_phase` (JL, CLAMP) | phase | `1.0` | **`0.4375`** (clears chance) |
| `omega_jl` (SAME JL, ω) | omega | `1.0` | **`0.1875`** (BELOW chance `0.25`) |
| `golden_phase` (blind, CLAMP) | phase | `0.0` | `0.3125` |

`drive_maps_results_smoke.json:96-115,187-192`. **Both channels carry the info at the drive (ceiling `1.0`);
after the settle, the CLAMP retains `0.4375` while the ω channel COLLAPSES to `0.1875` — below chance.** This
is exactly the EP-illegal-ω → chaos/contraction story (§3): the ω-settle destroys the separation the ω-drive
holds.

**This is SMOKE, not a verdict.** `drive_maps` adjudication = **VOID** (`…smoke.json:212-214`, "floor gate:
golden acc 0.312 not at chance 0.250 → anchor broken"), verdict GATED and UNFIRED (`DRIVE_MAPS_PREREG:183-185`,
"the Build agent does NOT fire the verdict"). C=4, one seed, n_iter=20 — **magnitudes must NOT be promoted.**
But it is the ONLY on-disk ω-vs-clamp datum, and it is pointing at the `DRIVE_MAPS §5` FALSIFIER: `:382-385`
— "**if a real JL→ω wire does NOT lift held-out concept-decode above chance on the engine substrate, W2's
rank-1 input-map claim does not transfer to the ω-channel and the diagnosis is scoped to the phase-clamp
toy.**" At smoke scale, the JL→ω wire lands at `0.1875` ≈ below chance. **The headline recommendation
("replace golden with JL→ω on the native channel", `DRIVE_MAPS §5 step 1`) is, at smoke scale, contradicted
by its own rig.** [tier: **MEASURED-SMOKE** — a signal, explicitly NOT a verdict]

**Bottleneck adjudication.**
- **The drive IS a live root-cause candidate for the ENGINE-side and RESONANCE-side divergences.** Those are
  precisely the results run on the ω-channel: the engine's L1 F1≈0.025 plateau and the frequency-routing
  FAIL. Both are measured through a channel the kernel does not certify and that `drive_maps`-smoke +
  `resonance_routing`'s own OMEGA_VEHICLE_TEST show is separation-destroying / chaotic. A clean re-run of
  either on the Zeeman channel (`Zeeman.lean:78,107` — the EP-legal ear that already exists in the kernel but
  NOT in the engine, `Zeeman.lean:42` "the engine simply has the WRONG input channel") is the discriminating
  experiment nobody has run.
- **The drive is NOT the root cause of the clamp-channel wall.** W2 stands on the clamp; its `0.538` ceiling,
  ~18× contraction, ordered-phase requirement, and the passive-kernel "random-reservoir-wins" are all
  observed with a clean channel. Swapping to Zeeman/ω cannot rescue them; those are settle-side and
  substrate-side, not drive-side.

**So "everything is downstream of the drive" is HALF-TRUE and dangerously so:** it is true for the
ω-channel results (engine, resonance) — which is precisely where the program has been reading its
engine-side failures — and FALSE for the clamp-channel wall. Conflating the two is the confound this stage
flags.

---

## 6. Tier ledger

| # | statement | tier | basis (read this session) |
|---|---|---|---|
| 1 | golden hash meaning-blind by design; held-out `0.118`≈chance; M-1 `0.538`; Δ`+0.420` | **MEASURED** | `encoding.rs:4,16-18`; `W2_DIAGNOSIS:17,99-100,102` |
| 2 | input explains chance→`0.538`; settle discards `0.538`→`0.986` (drive ceiling) | **MEASURED** | `out_w2_intervention.log:36,39`; `W2_DIAGNOSIS:16,134` |
| 3 | W2 is MULTI-CAUSE (input rank-1, but settle/operating-point/capacity residual) | **MEASURED** | `W2_DIAGNOSIS:16,159,196` |
| 4 | engine drives ω (`omega[i]=drive[i]` → natural frequency) | **MEASURED** (engine) | `organism.rs:272-273`; `kuramoto.rs:89` |
| 5 | phase-clamp / Zeeman ear is bounded-below & EP-clean (both h and φ trainable) | **PROVEN-KERNEL** | `Zeeman.lean:78,107,129,170,197` |
| 6 | "ω-tilt is EP-illegal / unbounded-below" is PROSE, not a Lean theorem; energy (not ω value) is unbounded | **DERIVED** (uncertified) | `Zeeman.lean:8-10,67-68,75-76`; `encoding.rs:21-22` |
| 7 | verdict corpus (W2/passive/binding/readout/rolling/coupling-routing) all on CLAMP/Zeeman | **MEASURED** | census §3.2 (each rig read) |
| 8 | ENGINE + resonance_routing + active_exploration on ω; ω known to CHAOS | **MEASURED** | `resonance_routing.py:22,29-30,40` |
| 9 | passive-kernel headroom rig uses CLAMP → not ω-confounded | **MEASURED** | `passive_kernel.py:130,132,145,184` |
| 10 | CEI is definitional (asserted criterion), not a theorem; Arnold-tongue is mean-field | **DERIVED** (definitional) | `DRIVE_MAPS:88,106,109,421-424` |
| 11 | ~20× design equation rests on clamp-measured `G≈0.05`; ω `H_FS=I` UNMEASURED on engine | **DERIVED / INHERITED-UNTESTED** | `DRIVE_MAPS:159-170,172-177,427` |
| 12 | passive-kernel demotes the "trained critical substrate" framing (J3`0.854`>J0`0.379`) | **MEASURED** | `out_passive_kernel.log:13` |
| 13 | direct ω-vs-clamp smoke: omega_jl `0.1875`(<chance) vs m1_phase `0.4375`, ceilings both `1.0` | **MEASURED-SMOKE** (VOID, unfired) | `drive_maps_results_smoke.json:96-115,187-214` |
| 14 | DRIVE_MAPS §5 JL→ω falsifier is pointing at FIRE at smoke scale | **DERIVED** from #13 | `DRIVE_MAPS:382-385` |

---

## 7. Honest gaps (what this audit does NOT show)

- **No verdict-scale ω-vs-clamp comparison exists.** #13/#14 are C=4 single-seed SMOKE with VOID adjudication.
  They are directionally decisive for *flagging the confound* but MUST NOT be promoted to a magnitude. The
  discriminating experiment — a verdict-scale `drive_maps` run, or a Zeeman-channel re-run of the engine /
  resonance FAIL — is UNRUN. This stage does not fire it (read-only).
- **The "ω is EP-illegal" premise is uncertified** (#6). It is correct and structural, but the kernel only
  certifies the clean side. If a future rig runs EP on the ω-driven substrate and it *works* numerically,
  that would not contradict the kernel (which is silent) — the illegality is about the Gibbs premise, not
  observed divergence.
- **CEI's mean-field reduction is not validated against the multi-node H_FF.** The `G=1/λ_min` identity is
  single-node; the coupled-case identification is DERIVED-by-analogy (`DRIVE_MAPS:421-424`), not measured.
- **The engine also does not run EP in its default loop at all** (MEMORY: synchrony-only plasticity, Flash
  unwired) — so the ω-illegality invalidates the *bridge claim* ("the engine realizes the EP/binding theory")
  rather than a specific engine EP result, because there is no engine EP result to invalidate. The engine's
  learning path is a separate audit (not this stage).
- Canon constants (`z=4`, `K_BKT`, `R₀=0.30320246`, `2/π`) appear in NO derivation here — anti-circularity
  respected. Separation-optimal is DEEP-ORDERED, not the edge, not `2/π` (inherited from ERRATA).

---

## 8. Provenance (every file:line opened this session)

| claim | source |
|---|---|
| golden hash meaning-blind; formula; separation | `lattice_engine/src/encoding.rs:4,16-18,21-22` |
| M-1 distributed encoder (metric-preserving alternative) | `lattice_engine/src/encoding.rs:293-357` |
| engine injects drive as ω | `lattice_engine/src/organism.rs:267,270,272-273` |
| ω consumed as natural frequency | `lattice_engine/src/kuramoto.rs:89` |
| Zeeman ear bounded-below + EP-clean (h, φ); ω-tilt prose-illegal | `Foundation/Rung0_Substrate/Zeeman.lean:8-10,78,107,129,170,197` |
| finiteTempEP capstone (Gibbs premise) | `Foundation/Rung0_Substrate/FiniteTempEP.lean:2-18,45,206` |
| W2 rank-1 input-map; `0.118`/`0.538`; multi-cause; operating point; capacity | `docs/W2_DIAGNOSIS_2026-07-08.md:16,17,99-100,102,134,159,169-170,196,199` |
| raw drive `0.986`/d′7.42 → settled `0.575`/d′0.54; recovery `0.814→0.053` | `experiments/ep_kuramoto/out_w2_intervention.log:36,39` |
| passive-kernel J0/J1/J2/J3/chance/g; per-seed | `experiments/ep_kuramoto/out_passive_kernel.log:5,7,9,13,15` |
| passive-kernel uses CLAMP (Dirichlet) | `experiments/ep_kuramoto/passive_kernel.py:130,132,145,184` |
| CEI definitional; pullback metric; Arnold-tongue; design eq; §5 falsifier; mean-field caveat; ω unmeasured | `docs/DRIVE_MAPS_2026-07-08.md:88,93-96,106,109,127,159-177,382-385,421-427` |
| binding_by_relaxation clamp + onsite cos-anchor | `experiments/ep_kuramoto/binding_by_relaxation.py:431,3-4,16-17` |
| routing rigs use onsite-anchor + β·ψ (Zeeman-family), not ω | `routing_check.py:91,377-378`; `settle_timecourse_key.py:141-158`; `gauge_routing.py:322` |
| resonance/active-exploration on ω; ω known to CHAOS | `resonance_routing.py:22,29-30,40`; `active_exploration_routing.py:125` |
| readout / rolling-ep / multiband on CLAMP | `readout_candidates.py:134`; `rolling_ep.py:10,214`; `multiband_substrate.py:314` |
| drive_maps channel-isolation arms; smoke; VOID adjudication | `drive_maps.py:1-58,94-115`; `drive_maps_results_smoke.json:96-115,187-214` |
| drive_maps verdict GATED / unfired | `docs/DRIVE_MAPS_PREREG_2026-07-08.md:6,183-185,202` |

*Discipline: read-only; no git, no lake, no verdict fired; this file is a NEW `.md` I own. Inherits
`ERRATA_2026-07-09.md`; repeats none of its refuted claims.*

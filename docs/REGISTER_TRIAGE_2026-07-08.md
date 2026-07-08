# REGISTER TRIAGE — the 189-LT migration queue, untouched-sector map, and demotion ledger (2026-07-08)

*Synthesis of a six-segment adversarial re-audit of `research_registry/theorem_registry.yaml` (189 entries, numbered
01→221) against the Lean kernel (`foundation/generated/registry.yaml`, 122 nodes / 124 in the current view),
the certs, `STATE.md`, `CANON_LOCK_2026-07-05.md`, `LT_1_20_REVIEW.md`, `MIGRATION_STRATEGY.md`, and the
per-entry register text. Companion to the refreshed `docs/LT_MAP.md`. Honest tiers, never the registry's drifted `claim_label`.*

## 0. Triage histogram (each entry in exactly one bucket)

| bucket | N | meaning |
|---|---|---|
| **MIGRATED** (✓/◐/✗) | **25** | clean kernel core lands (or a refutation is recorded); the rest carried |
| **KERNELIZABLE-NOW** | **16** | cheap, deps satisfied, rides existing Bessel/R₀/Dirac/mathlib machinery |
| **DERIVATION-NEEDED** | **34** | hard/new math before Lean (the deep-QFT bridge tower, Borel/OS chains, conditional annealing) |
| **SECTOR-IMPORT** | **85** | belongs to an untouched physics sector — import = cert or standing up the sector |
| — gravity | 2 | LT-38, LT-200 |
| — mass/QED (incl. the g-2/Schwinger saga) | 54 | LT-58, 69–76, 94–95, 98–99, 102–122, 147–180, 192, 199, 216, 218 |
| — nucleogenesis / Genesis | 8 | LT-193, 195–198, 217, 219, 220 |
| — mind-drive (WordMind / routing / compression) | 14 | LT-22–33, 202, 203b |
| — NS / CFD (minor sixth sector) | 7 | LT-17, 37, 96, 203a, 204, 205, 206 |
| **STALE / DEMOTED** | **7** | refuted/artifact/mislabel (primary disposition) — LT-06, 20, 159, 160, 188, 194, 215 |
| **HYPOTHESIS** | **22** | named-open conjecture (register HYPOTHESIS/PLANNED/draft) |
| **total** | **189** | |

*The migration reality (per `MIGRATION_STRATEGY.md`): 189 LTs is NOT 189 proofs. The Lean obligation is a
minority backbone (~48, of which ~10 ready now); the headline physics (α, G, Koide, m_p/m_e, the noise law) is
~13 CERTS, not proofs; the empirical majority (~96) stays as reproduced-run provenance and a large fraction are
honest NEGATIVES.*

## 1. THE PRIORITIZED MIGRATION QUEUE — top 15 by value × cheapness (kernelizable-now, not-yet-migrated)

Ranked so the cheapest high-value consolidations come first. Cost = rough tier / person-days. "Buys" = what closes.

| # | LT | cost | why it buys the most |
|---|---|---|---|
| 1 | **LT-13** Tightening Supplement | EASY ~0.5d | Rides the now-migrated LT-03; closes the noise-band tightened constants. **Migrate WITHOUT the "100% closure" claim** (R_amp≤0 stays conditional on general graphs). |
| 2 | **LT-65** Compactness-Coding | EASY ~1d | Rides migrated ChannelCapacity (LT-64). Proves the info-bridge identity is a CONSEQUENCE of compactness — structural capstone over the whole capacity ridge (LT-57/64/67/68). |
| 3 | **LT-97** Dirac velocity renorm (v_D²=1/3) | EASY-MED ~1d | Exact algebra on Dirac.lean; the v_D²=1/3 no-go is a clean headline and the gate for the whole Dirac-velocity sector. |
| 4 | **LT-62** Weyl-denominator bifurcation | EASY-MED ~1d | Rides `turan` (already in kernel). Structural explanation of LT-60/61 subcritical bifurcation — consolidates the Bessel ridge. |
| 5 | **LT-100** X-point semi-Dirac crossing | EASY ~1d | Exact structure-factor algebra (exponents 1,2,2) on the diamond; rides Dirac. |
| 6 | **LT-101** Valley Clifford at nodal-line points | EASY ~1d | Exact algebra riding Dirac; completes the nodal-line valley picture that LT-82/85 (migrated) opened. |
| 7 | **LT-71** Furry / trilinear Z₂ obstruction | MED ~1-2d | Finite-group action (mathlib) — makes the QED odd-photon-vanishing honest; the one clean rep-theory win in the EM sector. |
| 8 | **LT-118** Cubic YM vertices f^{abc}=ε^{abc} | MED ~2d | su(2) structure constants, exact algebra; the foundational gauge-sector kernel. |
| 9 | **LT-87** Weyl-diamond bridge (A_d Cartan) | MED ~2d | Connects the migrated geometry-selection (LT-82/85) to gauge-group selection — high value ON the keystone spine. |
| 10 | **LT-109** S₄ symmetry classification | MED ~2d | mathlib rep-theory / character tables; quadratic-order phase-frame decoupling is EXACT. |
| 11 | **LT-116** 2O double-group / center symmetry | MED ~2d | Peter-Weyl; b_j=0 for half-integer j (the center obstruction). Pairs with LT-109/118 as one rep-theory push. |
| 12 | **LT-12** Bloom/Doom threshold | MED ~1-2d | p_doom ~ exp(−NΓ), Kramers on a 1-D projection; directly feeds the live survival-by-renewal reframe. |
| 13 | **LT-07** A9 band non-empty / collapse | MED ~2d | Rides GroundedLaplacian reachability + spectral; closes the annealing-band existence honestly (sparse vs expander). |
| 14 | **LT-66** Compact-noncompact interface (cert) | EASY cert ~0.5d | Bessel-ratio-root recompute; a cheap independent cert riding Bessel primitives. |
| 15 | **LT-219** BKT noise law (cert / lean-easy) | EASY ~1d | D=πK·max(0,(I_φ−R₀)/(1−R₀)) is clean algebra; HIGH visibility (the noise law). **MUST drop the "zero free parameters" headline** — it presupposes K_BKT self-organization, REFUTED by LT-214. Migrate the formula, not the claim. |

**Headline-number cert candidates (separate bucket — high visibility, low cost, but each imports its sector's OPEN
derivation gaps, so they are NOT pure "wins"):** LT-199 (VP-crossover α=1/137.036), LT-200 (G to 6.7 ppm; 3 open
derivation gaps), LT-216 (Koide Q 46 ppm; deps on refuted LT-214/215), LT-218 (m_p/m_e 4.9 ppm). Do them as
`certs/<theme>/` recompute-scripts wired into `ci/check.sh`, each carrying its "IMPORTED / SELECTED / OPEN" caveat
exactly as `certs/alpha_readout` does for LT-187.

## 2. THE UNTOUCHED-SECTOR MAP — what physics is still open to import

The α-chain spine (LT-01/03/15/18/21/57/60/61/64/67/68/77/80/81/82/85/89/106/174/186/187 + the BKT/vortex/z=4
structural work) is **heavily absorbed** (25 migrated). Everything below is essentially **untouched by the kernel**.
For each: what it holds · the flagship result · what a foundation-grade import would take.

### GRAVITY (LT-38, LT-200) — 2 entries, 0 migrated
- **Holds:** GR as an emergent K-field theory (LT-38, "Gravity Bridge", Axiom-12 K-field coupling → GR dynamics) + the walk-counting Newton-constant formula (LT-200, α_G=(4/π)(1+zα)·α^(z²+z+1)).
- **Flagship:** **G = 6.674×10⁻¹¹ to 6.7 ppm** from lattice walk-counting; emergent-GR bridge (LT-38).
- **Import cost:** LT-200 is a **cert now** (recompute the formula; ~1d) but the registry itself flags **3 open
  derivation gaps** in the prefactor (the (4/π) angular prefactor and (1+zα) vertex correction are not yet from LCE
  diagrammatics — bare α²¹ is a 23.6% headline). LT-38's emergent-GR bridge is **derivation-needed / hard** (deep-QFT
  tower, imports the continuum limit). *Cheapest real move: LT-200 cert + name the 3 gaps as `Foundation/Frontier/`.*

### MASS / QED-CONVERSION (54 entries) — the single biggest untouched sector, 0 positive migrations
- **Holds:** the whole electron-photon / g-2 program (LT-69–122), the Schwinger-Supplemental no-go saga
  (LT-147–180), running-α (LT-199), and the mass spectrum (LT-216 Koide, LT-218 proton).
- **Flagship:** **the g-2 / Schwinger α/2π target** (LT-107 "HOLY GRAIL", LT-122 "CAPSTONE") and the **mass ladder**
  (m_p/m_e=1836.16 @ 4.9 ppm, Koide Q @ 46 ppm, electron h=√3/2·λ_C).
- **Reality:** the g-2 magnitude is **NOT closed** — every mechanism in LT-147–180 failed (thermal annealing 439×
  short, self-consistent renorm 1.03–1.05× short; LT-159/160 collapsed to ARTIFACT_RISK; the 82% one-loop ceiling
  was INVALIDATED by the LT-172B propagator convention). LT-122's "capstone closure" is contradicted by its own
  downstream chain. This is an **honestly-recorded no-go**, not a win.
- **Import cost:** the CLEAN algebra migrates cheap (LT-71/97/100/101/116/118 — in the queue above; the g=2 root
  LT-80/89 already in). The mass CERTS (LT-216/218) are ~1d each but import the refuted LT-214/215 deps + open
  j-values. The **g-2 magnitude itself is derivation-needed and currently a no-go** — do NOT queue it as migratable;
  record the negatives. *Per the memory ledger, the physics-transfer priority here is to port the clean rep-theory
  kernels and leave the g-2 magnitude as frontier.*

### NUCLEOGENESIS / GENESIS (LT-193, 195–198, 217, 219, 220) — 8 entries, 0 migrated
- **Holds:** spontaneous topological-matter formation on a clean lattice (Genesis), skyrmion stabilization via gauge
  confinement (LT-195), π₁/π₃ nucleation (LT-196/197), the BKT noise law that drives it (LT-219).
- **Flagship:** **LT-220 Genesis** — clean lattice (phases=0, frames=identity) + BKT noise + CLR → spontaneous
  topological matter (M_sky sign-flip at step ~5000, cos_dr → 2/3 BKT operating point); **the "Big Bang" run** in
  `lattice_engine/src/bin/genesis.rs`.
- **Import cost:** LT-219 noise-law is **lean-easy algebra** (queue #15) — but its "zero free parameters" headline is
  CONTESTED (presupposes K_BKT self-org, refuted by LT-214). Genesis itself (LT-220) is a **Rust simulation
  (empirical-script)** — reproduced-run provenance, NOT a kernel node. *Cheapest move: migrate the noise-law formula
  (honestly, no "zero-param" claim); keep Genesis as cited provenance.*

### BENCH / ANALOG (physical-substrate north-star) — 0 register entries
- **Holds:** the analog-hardware program (coupling 923.967 MHz ISM, force-sign adjudication energy=attract/K-metric=repel,
  K*=2.1044, 16/π², K_2f=0.9455A²) in `coherence_lattice_bench/`.
- **Flagship:** the force-sign adjudication + the K* operating point.
- **Import cost:** **this sector lives OUTSIDE the theorem registry** — it has no LT entries. It maps to the kernel
  only through the shared substrate constants (R₀, K_BKT, the Edge-Law repel-sign, already migrated). No direct import
  obligation; the bench is an instrument that CHECKS the migrated constants, not a source of new nodes.

### MIND-DRIVE (LT-22–33, 202, 203b, + the HYP neural LT-207–213) — 14 SI + 8 HYP, 0 migrated
- **Holds:** the WordMind / L0-L1 control stack (plan-question thermodynamics, runtime contracts, switching stability,
  legality composition, joint training, actuation, tokenizer soundness), Flash retrieval (LT-33), the cross-domain
  isomorphism (LT-201) + compression (LT-202), and the speculative EEG/BCI family (LT-207–213).
- **Flagship:** **the routing/readout frontier** — the substrate-is-a-memory-MEDIUM-not-a-wire result (9 in-medium
  static-address routes all fail; binding-by-relaxation in flight, `STATE.md` routing matrix).
- **Import cost:** these are **design/empirical specifications**, not theorems — they map to `empirical-script`
  provenance, not Lean. The neural LT-207–213 are **speculative hypotheses** (no data). *No near-term kernel obligation;
  the live work here is the engine/routing program in `STATE.md`, not register migration.*

### NS / CFD (minor sixth sector: LT-17, 37, 96, 203a, 204, 205, 206) — 7 entries, 0 migrated
- **Holds:** the Navier-Stokes / Beltrami bridge (LT-17/37), Reynolds-stress closure (LT-96), fluid gauge transport
  + velocity reconstruction (LT-203a/204), near-Beltrami regularity (LT-205/206).
- **Flagship:** LT-205 "NS Near-Beltrami Regularity via Spectral Depletion" — **but labeled "CLAIMED PROOF (AWAITING
  REVIEW)"** and explicitly NOT a Millennium claim; validations unimplemented.
- **Import cost:** **hard PDE beyond mathlib** (Fenichel, harmonic-map heat flow, Beltrami eigenstates) — frontier;
  LT-16's O(h²) continuum limit has a cert candidate but the regularity results are derivation-needed. *Archived
  program per memory (BKT strong-form falsified in the CFD arc); low priority.*

## 3. THE DEMOTION LIST — every stale / overclaimed / refuted / decalibrated entry the auditors flagged

### A. Applied demotions (already recorded in the register / certs / kernel — the honesty ledger holding)
- **canon Thm 7.1** (LT-01's ascent law): **CIRCULAR** (proof cites assumption A10.2) — replaced by the kernel ascent
  law (`kuramoto_converges_to_PLMs`, unconditional).
- **LT-06:** PROVED → **EMPIRICALLY_SUPPORTED** (2026-06-24) — numerical sweep, 100× Euler-Maruyama noise-bug history,
  transient clusters / no permanent gap.
- **LT-214:** PROVED → **HYPOTHESIS, self-tuning REFUTED** (three lines; `certs/clr_repulsion`, drift +0.1192≠0). The
  pinning STATICS survive as the kernel Edge Law; 2/π stays IMPORTED.
- **LT-215:** **FALSIFIED** — Koide cross-section cannot generate the lepton hierarchy (informative negative).
- **LT-194:** **REFUTED_BY_EXPERIMENT** — the seagull −λ·cos(dθ)·cos_frame DESTABILIZES the skyrmion at all λ>0.
- **LT-159, LT-160:** **ARTIFACT_RISK** — non-local K-halo / Dirac-sea back-reaction = polaron collapse artifact.
- **LT-78 Cor 9.2:** **kernel-REFUTED** — "CLR maximizes η·C−λK²" is FALSE (argmax≠CLR fixed point); killed by
  ChannelCapacity.lean `channelCapacity_hasDerivAt` (dC/dK=Kχ, not R₀). Self-annotated in the register.
- **LT-64:** "passed 7/7 numerical tests" is **DRIFT** — the stored artifact records **4/7** (tests 1,5,7 FAILED);
  **Cor 2.2 β→∞=log2π is WRONG** (correct asymptote diverges as ½log(2πβ)−½). Self-annotated.
- **LT-18 §7.3:** the LSI constant is **FALSE as a global statement** (twisted-state counterexample; repaired to local
  Bakry-Émery). Erratum propagated.

### B. NOT-yet-applied demotions (registry still overclaims — the standing errata backlog)
- **LT-03:** still labeled PROVED with **NO honest-status note**, despite **R_crit DISSOLVED** (detector artifact) and
  **τ_PLM decalibrated 0.7 → R₀=0.30320246**. The decalibration lives only in `certs/lt03_decalibration` +
  `LT03_DECALIBRATION_2026-06-24.md` + `NPD_COMPLETE §3` — **it was never propagated back into the register entry.**
- **STALE LITERALS (the R₀ family):** any entry quoting **0.2975** or **0.7** (τ_PLM) or the old **0.3** is flagged —
  canon R₀(K_BKT) = **0.30320246**. NPD source defaults (`canon_metrics.py:293/:546`) still hardcode 0.7; only cert
  call-sites override. `Wilson-holonomy` = DEAD (do-not-repropose).
- **LT-01:** PROVED rounds up the LaSalle-gated ascent law (honest = MIXED: algebra proven, ascent-law core proven,
  driven/amplitude dynamics carried).
- **LT-05, 07, 08, 12, 13, 14, 16, 17:** PROVED → **conditional** (LT_1_20_REVIEW drift flags — each rests on the A9′
  clustering mechanism or an unproven bound). LT-13 additionally: "100% closure" overstates (R_amp≤0 conditional).
- **LT-20:** PROVED but is a **STATUS-MAP mislabeled as a theorem** (~31% partially-proved, ~19% speculative).
- **LT-88, 90, 91, 92, 108:** labeled EMPIRICALLY_SUPPORTED / PLANNED but are **PLANNED / unexecuted** — the label
  overclaims an executed result.
- **LT-95:** the original g<2 hypothesis is **REFUTED** (vector-photon promotion does NOT flip the F₂ sign) — a refuted
  sub-result carried inside an EMPIRICALLY_SUPPORTED node.
- **LT-122:** the CAPSTONE claim ("one-loop g-2 reproduces Schwinger α/2π from first principles") is **CONTRADICTED by
  its own downstream supplemental saga** (LT-147–180, every mechanism failed). The g-2 magnitude is NOT closed.
- **LT-172 (LT-172B convention):** mass = m·σz / m·Γ₀ NEVER m·I; vertex −e²; freq numerator −iω·I — **INVALIDATED the
  82% Schwinger ceiling** (the ceiling claim in the g-2 chain is dead).
- **LT-186:** sub-claims **D1 "K_cross=4/π"** and **D2 "α(K_cross)=1/63"** flagged **WRONG** by `certs/bessel_ratios`
  (K_cross=8/π², α(K_BKT)=1/118 is the neighbor row).
- **LT-187:** "α = 1/137.032 from three axioms, no fitted parameters" — **NOT zero inputs** (2/π IMPORTED + z=4
  SELECTED); 137.032 is the bare-BKT headline (−28.8 ppm); the measured 137.036 needs the still-open VP coefficient.
- **LT-188:** labeled HYPOTHESIS but is effectively **REFUTED** (emergent r* fails — K_BKT is repelling, same mechanism
  as LT-214).
- **LT-205:** labeled **PROVED** but the entry text says **"CLAIMED PROOF (AWAITING REVIEW)"** — should not carry PROVED.
- **LT-216, LT-218:** DERIVED, but LT-216's derivation **depends on the refuted LT-214/215** and both carry **open
  j-value inputs** — the "zero free parameters" framing needs the caveat.
- **LT-219:** DERIVED "**zero free parameters**" is **CONTESTED** — the noise law's D=0 equilibrium presupposes the
  system self-organizes to K_BKT=R₀=0.303, which **LT-214 REFUTED**; it also inherits the τ_PLM decalibration. **NOTE
  (integrity check):** the upstream brief listed "LT-219 no-free-params REFUTED (cert)" — I could **not** confirm a
  cert that names LT-219 (`grep` over `foundation/certs` finds none). The nearest artifact is `certs/clr_repulsion`
  (LT-214), which undercuts LT-219's self-organization premise. Flag as overclaim-to-review, NOT as a cited cert refutation.
- **LT-203:** **DUPLICATE id** — two distinct entries (Fluid Gauge Transport Theorem / Coherence-Loss Bridge
  Conjecture) share LT-203. A register data-integrity error to resolve.
- **LT-76, LT-166:** honest self-labeled NEGATIVES (square-lattice no-Dirac-cone / g-2-diagnostic-does-not-close) —
  not demotions, but they confirm the sector's non-closure; keep as recorded negatives, never migrate as positive.

## 4. Integrity verification — 11 auditor claims checked against the primary source myself (the integrity scar)

Per the standing scar (a founding session fabricated file citations), I re-verified a sample against the register /
Lean / cert text directly rather than trusting the segment summaries:

| # | claim (source) | verdict | evidence |
|---|---|---|---|
| 1 | LT-64 "7/7 tests" is DRIFT (really 4/7) + Cor 2.2 β→∞ wrong (SEG2) | **CONFIRMED** | `theorem_registry.yaml` LT-64 HONEST-STATUS note (4/7, tests 1,5,7 FAILED); kernel `channelCapacity_eq_entropy_deficit` ("β→∞ half is WRONG") |
| 2 | LT-78 Cor 9.2 kernel-REFUTED, self-annotated (SEG3) | **CONFIRMED** | LT-78 HONEST-STATUS note + kernel `channelCapacity_hasDerivAt` ("kernel-refutes LT-78 Cor 9.2") |
| 3 | LT-61 migrated (turan / R0_div_id) but LT_MAP showed — (SEG2) | **CONFIRMED** | BesselTuran.lean + ProjectedAscent.lean cite LT-61; `generated/registry.yaml` `turan`/`R0_div_id_strictAntiOn` = "LT-61 Thm 3"; old LT_MAP full-index row = — |
| 4 | LT-67 / LT-68 partial via ChannelCapacity.lean (SEG3) | **CONFIRMED** | ChannelCapacity.lean cites LT-67/68; kernel `clrPotential_eq_capacity_sub` (LT-67 Thm 3.2) / `renyi2_eq_capacity_add` (LT-68 Cor 4.2b) |
| 5 | LT-77 partial via CodimTwo.lean d=2 case (SEG3) | **CONFIRMED** | CodimTwo.lean cites LT-77/81; kernel `codim_two_dirac_points` |
| 6 | LT-104 = explicit in-file removal / stale-duplicate note (SEG4) | **CONFIRMED** | `theorem_registry.yaml:2155` "# LT-104 REMOVED: was a stale duplicate of LT-102" |
| 7 | LT-06 downgraded PROVED → EMPIRICAL (SEG1) | **CONFIRMED** | inline register comment on the LT-06 `claim_label` + LT_1_20_REVIEW |
| 8 | LT-214 downgraded to HYPOTHESIS, self-tuning REFUTED (SEG6) | **CONFIRMED** | inline register comment + `certs/clr_repulsion/repel_cert.py` |
| 9 | LT-159 / LT-160 = ARTIFACT_RISK (SEG5) | **CONFIRMED** | register `claim_label: ARTIFACT_RISK` on both |
| 10 | LT-82 flags dynamical-selection honestly, **LT-85 does NOT** (SEG3) | **PLAUSIBLE-ONLY / partially DISCONFIRMED** | both register entries carry the SAME "Energy does NOT select … NEGATIVE" note and both label theorems DERIVED; the register text does not show LT-85 being less honest than LT-82. The dynamical-selection-open caveat lives in LT_MAP/kernel, applied evenly. Recorded honestly rather than rubber-stamped. |
| 11 | LT-03 decalibration NOT propagated to the register (SEG1) | **CONFIRMED** | LT-03 register block has PROVED + no honest-status note; the R_crit/τ_PLM decalibration exists only in `certs/lt03_decalibration` + the dated doc + `NPD_COMPLETE §3` |

10 of 11 confirmed; 1 (the LT-82/85 honesty asymmetry) survives only as plausible and is reported as such. The
upstream brief's "LT-219 REFUTED (cert)" was also checked and could not be confirmed as a named cert (§3B, LT-219).
</content>

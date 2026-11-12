# The alpha derivation: what the audits concluded, and what is still open

Research note, 2026-11-12. Read-only pass over the parent corpus (`coherence_lattice`, wayfaring `main` at
149e089a3, 2026-11-10) and the Foundation worktree (`foundation-lean-integrate2`, HEAD 3110f22a9, 2026-11-11),
plus the unmerged Foundation branches `intake/fable-kbulk-fss-20260903` (7aa92e773) and `agent/alpha-readout`
(93bf40208). Scripts and outputs for every number I computed are in
`/Users/parzival/workspace/foundation-runs/research_2026-11-12/alpha_audits/` (listed in section 9).

Abbreviations for paths:

- `PAPER` = `coherence_lattice/papers/publication/coherence_lattice_alpha/paper.tex` (last commit 3db25eb25, 2026-07-05)
- `ALPHADIR` = `coherence_lattice/papers/publication/coherence_lattice_alpha/`
- `LT` = `coherence_lattice/papers/current/lattice_theory/`
- `J` = `coherence_lattice/journal/theory/`
- `FD` = `/Users/parzival/workspace/foundation-lean-integrate2/`
- `FSS` = `git show intake/fable-kbulk-fss-20260903:docs/intake/KBULK_FSS_2026-09-03/` (Foundation repo)
- `B_PHYS` = `FD/docs/reviews/external_review_2026-09-22/foundations/B_physics.md`

Evidence labels: PROVED (Lean or a complete proof, named), MEASURED (data file present and traced), REPRODUCED (by my
own script here), DERIVED (my informal mathematics), ASSERTED (stated in a document, not checked), WRONG (with the
reason), NOT FOUND.

---

## 0. Bottom line

1. The only exact, parameter-free part of the formula is the skeleton 1/R0(2/pi)^4 = 118.323. It is 13.7 % away from
   1/alpha. Lean proves 118.1 < 1/R0(2/pi)^4 < 118.6 (`FD/Foundation/Rung0_Substrate/R0Interval.lean:332`). PROVED.
2. Everything that moves 118.3 to 137.036 is a choice. Every audit from May 2026 on says so, including the
   program's own (the April 2026 NUMEROLOGY_AUDIT was the one favourable exception, and its supports were later
   contradicted, section 3): the base pi/4, the exponent 1/sqrt(e) (and the shell width l = 1 under it), the Schwinger term
   alpha/2pi placed inside the exponent, the cutoff Q_lat = (2/sqrt3) m_e and the crossover coefficient c. The May
   2026 rigor investigation proved that l = 1 cannot be derived from the theory as it stands. The September 2026
   review found that formulas of the same shape hit 137.036 within 29 ppm often enough that the hit carries almost
   no evidential weight.
3. This pass adds one error nobody had raised. The step labelled PROVEN, "base = pi/z, K cancels" (`PAPER:718-722`,
   `:1097`, `:1321`), compares half of the nearest-neighbour phase variance with the full per-e-fold variance. With
   the same convention on both sides the K-free ratio is 2pi/z = pi/2, and the formula then gives 1/alpha = 89.9.
   REPRODUCED. The corpus wrote down both numbers in March 2026 and kept the one that gives 137
   (`J/2026-03-07-exponent-derivation-dw-intensity.md:95-109`;
   `experiments/lattice_theory/scripts/kbulk_derivation.py:472-473`, "WAIT: that gives 2π/z = π/2").
4. The "1.5 ppb" headline cannot stand as written:
   - The paper quotes Morel 2020's uncertainty 1000 times too large.
   - Its table mixes two anchors and two sign conventions.
   - The dumbbell coefficient was judged against a nine-digit truncation, 137.035999.
   - Against the experiments the prediction lies 19 sigma from Morel 2020, 8.7 sigma from CODATA 2022 and 1.9 sigma
     from Parker 2018.
   - Its own convention noise is 56 ppb per 0.1 % of the cutoff, and ppm-sized per O(1) change of the cutoff's
     definition.

   REPRODUCED.
5. The CLR does not enter the alpha number at all. The formula consumes only 2/pi, z = 4 and the structural choices
   (`ALPHADIR/scripts/alpha_137_verification.py:33-63`; `FSS/R_SELECTION_AUDIT.md` §1). The CLR is used only to
   justify why nature would sit at 2/pi and why the exponent takes its endpoint form. Both justifications have
   failed their tests:
   - LT-214 (the CLR self-tunes to 2/pi) was refuted in its single-λ form (2026-05-30).
   - EXP-LT-218 found K_bulk ≈ 16/π² to be a geometric consequence of an r chosen to hit it (2026-09-03).
   - The PLM lemma concerns freezing in time, not position on the RG scale.

On "we were very close": the number is close, and the derivation is not. What is exact is 14 % off. What is close
(29 ppm, ppb) was reached by choosing among options while looking at the target. Section 7 says what would turn
that into evidence.

---

## 1. The formula and its numbers (all REPRODUCED, `a1_alpha_chain_numbers.out`)

`PAPER:892` and `:997`:

    alpha_BKT = R0(2/pi)^4 * (pi/4)^(1/sqrt(e) + alpha/(2 pi))                    (self-consistent)
    1/alpha   = 1/alpha_BKT + (1/3pi) ∫ 6u(1-u) ln(1 + (Q_lat/m_e)^2 e^(-2l) u(1-u)) du,   l = 1 - c R0^4

| quantity | value | note |
|---|---|---|
| R0(2/pi) = I1/I0 | 0.303202461670 | exact Bessel ratio |
| 1/R0^4 (skeleton) | 118.322982 | Lean enclosure (118.1, 118.6) |
| 1/alpha_BKT (paper) | 137.032051 | −28.8 ppm vs CODATA 2022 |
| same, without alpha/2pi | 136.993610 | −309 ppm: the Schwinger term carries 10× the final residual |
| exponent "trajectory integral" (1−e^−1/2)/(1/2) | 143.134 | the "static" value the paper rejects |
| exponent sigma^2 = 1/2 or 1 − 2 eta | 133.552 | rejected in `PAPER:899` |
| exponent eta = 1/4 | 125.727 | rejected |
| base 2pi/z = pi/2 (consistent variance ratio, section 4.1) | 89.902 | |
| shell width l = ln2, 0.935, 1, 1.193, ln4, 2 | 140.40, 137.70, 137.03, 135.19, 133.55, 129.36 | only l = 1 lands; matches `ALPHADIR/CLR_SHARP_SCALE_FRONTIER.md:63-72` |
| exponent needed for exact CODATA 2022 | 0.6078114 | 1/sqrt(e) = 0.6065307; alpha/2pi supplies 0.0011614 of the 0.0012807 gap |
| VP, c = 0 (l = 1) | 137.035808 | −1.4 ppm |
| VP, c = 3 (tree) | 137.035999921 | |
| VP, c = 2.974717 (layer 1) | 137.035998267 | |
| VP, c = 2.985826 (layer 2, paper) | 137.035998993 | |
| d(1/alpha)/dc | 6.54e-5 | 1 ppb needs Δc = 0.0021 |

The z table at `PAPER:849-857` compares unlike things: it prints 1/R0^z (35.9, 390, 1287) for z ≠ 4 but the full
formula (137.03) for z = 4. With the full formula the values are 34.9 (base > 1), 137.03, 517.4 and 1905.7. The
NUMEROLOGY_AUDIT's own table (`ALPHADIR/NUMEROLOGY_AUDIT.md:189-196`) prints 517, so the two documents disagree.
REPRODUCED. This is MINOR.

---

## 2. Every audit, review, no-go and status document found

Only physics-side items about alpha and the lattice-theory arc are listed. The parent's `audits/` folder holds only
transformer and CFD audits (`audits/STATUS.md`, `audits/2026-05-11-cfd-status-audit.md`), so none of it is alpha.

| date | document | who / how | verdict on alpha (short) |
|---|---|---|---|
| 2026-03-01 | `LT/alpha_first_principles_summary.md`, `LT/open_derivations.md` | program, first write-up | "We have an empirical formula … not derived … Balmer before Bohr" (`:134-145`); K_cross = 2K_BKT² EMPIRICAL (`open_derivations.md:14,215`) |
| 2026-03-07 | `J/2026-03-07-exponent-derivation-dw-intensity.md` | program | lists three candidate variances and the 1/alpha each gives (139.3, 137.03, 130.5); keeps the one at 137.03 (`:95-109`) |
| 2026-03-08 | `J/2026-03-08-one-efolding-gap-closed.md` | program | declares the "one e-fold" gap dissolved (later shown false, 2026-05-29) |
| 2026-03-12 | EXP-ALPHA-CORR, EXP-PLAQ (`research_registry/CURRENT_STATE.md:54,56`) | program | every natural correction moves 1/alpha the wrong way; MC on 3D diamond at K = 2/pi is disordered, V_MC = 0.0161 vs R0^4 = 0.00845, σ² = 2.05; "the star graph … IS the formula" |
| 2026-03-13 | `J/2026-03-13-triangular-kcross-mc.md` | program | INFORMATIVE NEGATIVE; "⟨cos dθ⟩ on the lattice is NOT equal to R0(K)" (`:77`) |
| 2026-03-13 | LT-199 (`research_registry/theorem_registry.yaml:3728-3748`), `CURRENT_STATE.md:55,71` | program | "α DERIVATION CLOSED … 0.005 ppm … Zero free parameters"; c_exact = 2.989 back-solved |
| 2026-04-03 | `J/2026-04-03-alpha-derivation-chain-closed.md` | program | "14/14 steps PROVED" |
| 2026-04-05 | `ALPHADIR/NUMEROLOGY_AUDIT.md` | "Claude Opus 4 (independent physics verification)" | 7.5/10 toward "genuine derivation"; R0 step called "EXACT"; rigidity tested only by varying z |
| 2026-05-29 | `ALPHADIR/ALPHA_RIGOR_INVESTIGATION_HANDOFF.md`, `LCE_FRONTIER2_DERIVATION_NOTE.md`, `CLR_SHARP_SCALE_FRONTIER.md`, `VORTEX_VP_SCOPING.md` (committed da2e97488, 2026-07-06) | 16-agent orchestration with adversarial verifiers | 29 ppm is "parameter-free modulo (CLR) + (l = 1 convention) + (Schwinger placement)"; l = 1 proven not derivable; ppb is within-scheme; 4 errata; the hexagon R0^6 is the real VP loop, not the dumbbell |
| 2026-05-30 | `FD/docs/COHERENCE_FIRST_FOUNDATION.md` (spine, added fb651c9a6) | foundation audit | LT-214 refuted (single-λ); "zero free parameters" false; K_bulk ≈ 16/π² an EMPIRICAL-conditional tendency; r* coincidence "GENUINE PARTIAL SUPPORT" (`:461-466`) |
| 2026-06-20 | wayfaring commit 66ad35b50 "Errata propagation" | follow-through of the spine | "zero free parameters" → "no fitted parameters" in PAPER, imported 2/pi and selected z named; LT-214 PROVED → HYPOTHESIS |
| 2026-07-05 | `FD/docs/ALPHA_2PI_ROLE_AUDIT_2026-07-05.md`; `PAPER:773` | in-loop | 2/pi enters in its correct marginality role; the implicit step "frozen local K = vortex stiffness" is named [H-STIFF], status HYPOTHESIS |
| 2026-07-06 | `FD/docs/Z4_KEYSTONE_VERDICT_2026-07-06.md` | frozen protocol | FAIL: z = 4 is not the capital maximiser; capital increases monotonically in z |
| 2026-07-07 | `FD/docs/TWO_OVER_PI_FINAL_STATUS_2026-07-07.md` | synthesis | the value 2/pi as single-vortex marginal stiffness is derived; "marginality = transition" stays imported; L1 form derived, coefficient anchored; "2/π closed" forbidden |
| 2026-07-07 | `FD/docs/Z4_SELECTION_DERIVATION_2026-07-07.md` | theory | z ∈ [4, 5] corridor; the floor z ≥ ⌈π⌉ uses base = π/z; z = 4 "NOT claimed first-principles-derived" |
| 2026-07-09 | `FD/docs/ADVERSARIAL_AUDIT_2026-07-09.md`, `FD/docs/ERRATA_2026-07-09.md` | 5 finders + 5 referees | K1: the CLR repels from 2/pi only on the c = 1 slice; K2: the 2/pi wall is circular; E3: helicity jump only "consistent with" 2/pi (g∞ = 0.504) |
| 2026-07-21 | `FD/docs/Z4_COHERENCE_SELECTION_2026-07-21.md` | Lean lane | z = 4 conditional on z < 6 and homogeneity premises |
| 2026-08-24/28 | branch `agent/alpha-readout`: `docs/ALPHA_READOUT_FORMAL_2026-08-24.md`, `AlphaReadout.lean` | Lean lane | the fixed point of the map exists and is unique; physical identification frontier; blocked by a WIP cap, never merged |
| 2026-09-02 | external review (memory note `external-review-2026-09-02.md`; artifact 51543320… could not be read) | Claude session | "honesty gradient"; the ppb layer is one-loop QED with a CODATA-back-solved weight; the g digits are QED's series |
| 2026-09-03/04 | `FSS/READOUT.md`, `R_SELECTION_AUDIT.md`, `ERRATA_R_2026-09-04.md`, `BULK_ALIGNMENT_2026-09-04.md` | preregistered EXP-LT-218 (Fable 5.1, scout lease) | KBULK-FSS-A-NOCONVERGE-L8; K_bulk = 1.599 ± 0.004 is "a geometric consequence of the chosen r"; 11 procedures for r; five text errata in PAPER |
| 2026-09-22 | `B_PHYS` (committed 731c13b8c, 2026-09-25) | hostile-referee Claude session | FATAL: wrong object; FATAL: thermal marginality inside a frozen state; MAJOR: a 2D constant in 3D; MAJOR: look-elsewhere; FATAL: ppb claim |
| 2026-11-07 | `FD/docs/LEAN_ATLAS_2026-11-07.md` | atlas | K_BKT is the one `assumed` node (`:31`); "CLR provably repels" is a numeric certificate on c = 1 (`:935`) |
| 2026-11-10 | `LT/coherence_landscape_manifold.md:5,45-58` (19d97f0b7, on main) | correction on Michael's word | the 1/sqrt(e) near-identity is about concentrations 4/π and 32/π², and is no longer presented as a result about the alpha formula's K_BKT |

---

## 3. Dated timeline: claimed, found wrong, repaired, left open

### March 2026: the formula and its "closure"

- **2026-03-01, claimed.** α = R0(2/π)^4 (π/4)^(1/√e + α/2π) = 1/137.032. It was honestly labelled empirical:
  "This is empirical, not derived" (K_cross = 0.806 ± 0.01 measured, `LT/alpha_first_principles_summary.md:56`). The
  base π/4 was then K_BKT/K_cross. ASSERTED at the time; it is the most accurate status the formula ever had.
- **2026-03-07/08, claimed.** base = π/z is "PROVEN" as a K-free variance ratio, and the one-e-fold question
  "dissolves" (`J/2026-03-08-one-efolding-gap-closed.md`). The same day's journal shows the exponent chosen by result
  among three variances (`J/2026-03-07-exponent-derivation-dw-intensity.md:95-109`). Section 4.1 shows the variance
  ratio itself is miscomputed. WRONG.
- **2026-03-12, found by the program.** All natural analytic corrections push 1/α the wrong way (EXP-ALPHA-CORR). MC
  on the 3D diamond lattice at K = 2/π shows the lattice disordered, with V_MC(∞) = 0.0161, about twice R0^4.
  Substituted into the formula this "gives 1/α ≈ 72". The program's response: "The star graph is NOT an approximation
  to lattice thermodynamics — it IS the formula" (`research_registry/CURRENT_STATE.md:54`; data
  `experiments/lattice_theory/out/plaquette_correction_alpha_results.json`: V_inf = 0.016064, sigma2_inf = 2.0524).
  MEASURED (the file is present, untracked because `out/` is gitignored). My MC gives ⟨cos dθ⟩ = 0.3233 ± 0.0024 on
  diamond at K = 2/π, against R0 = 0.3032. REPRODUCED.
- **2026-03-13, claimed.** The VP crossover closes the gap: "1/α = 137.036000 … Zero free parameters" (LT-199,
  `theorem_registry.yaml:3745-3748`; `CURRENT_STATE.md:55,71`). Then the two-vertex dumbbell: 1.5 ppb (`PAPER:638`).
  The coefficient that makes it land was back-solved: "c_exact = 2.989" (LT-199), "c_exact = 2.9859 extracted from
  CODATA" (`PAPER:970`). Section 4.2 shows which "CODATA" that was.
- **2026-04-03, claimed.** "Alpha Derivation Chain Closed: 14/14 Steps … PROVED"
  (`J/2026-04-03-alpha-derivation-chain-closed.md`).
- **2026-04-05, internal audit (favourable).** NUMEROLOGY_AUDIT scores the derivation 7.5/10. Three of its supports
  were later contradicted:
  - Step 3 (R0 "EXACT (XY model partition function)") contradicts the program's own EXP-PLAQ and the triangular test.
    B_PHYS:130 calls it wrong.
  - The rigidity argument varies only z, never the structure of the formula. B_PHYS:152-156 measured the structural
    freedom.
  - It accepted "n = 0.787 gives 143" as a CLR prediction rather than as one of several options compared against the
    target.

### May 2026: the rigor investigation (the program's best self-audit)

- **2026-05-29, found wrong** (`ALPHADIR/ALPHA_RIGOR_INVESTIGATION_HANDOFF.md`):
  - Errata (`:32-37`):
    - R0 = 0.2975 in GENERAL_THEORY and LM-23 §82 (should be 0.3032).
    - R_match: 1.80a by exponent matching vs 1.16a from α = V(a/R). Both REPRODUCED: 1.797a and 1.158a.
    - The proof-status table has no rows for l = 1 (CONVENTION) or the Schwinger placement (MODELED).
    - The dumbbell R0² is not the VP loop, and the uniqueness claim ("alternatives 5–2500× off") is overstated.
  - l = 1 cannot be derived: 5-route, A9″ and 5-branch hunts all fail. "l = 1 is robustly, definitively the Wilsonian
    b = e convention" (`CLR_SHARP_SCALE_FRONTIER.md:78`).
  - The ppb is within-scheme. A 0.1 % change in Q_lat moves c by 11× the dumbbell (`LCE_FRONTIER2_DERIVATION_NOTE.md:67-72`).
  - The LCE coefficients are "a model fixed partly by landing on CODATA" (`ALPHA_RIGOR_INVESTIGATION_HANDOFF.md:45`).
  - The 29 ppm "downgrade": it depends on the CLR principle, l = 1 and the Schwinger placement (`:51`, `LCE note:86-91`).
- **2026-05-29, left open:** Route 1 (rewrite the paper with the honest ladder; replace the dumbbell with the
  hexagon), Route 2 (non-perturbative lattice VP; caps at about 1 %), and the open question R0^6 versus R0^4 for the
  vortex core (`:72`). **Not done**: PAPER still leads with 1.5 ppb (`:47-49`, `:638`, `:1204`) and still carries
  R_match = 1.80a (`:888`, `:899`), the uniqueness claim (`:978`), and a proof-status table without the
  l = 1 / Schwinger rows (`:1083-1118`).
- **2026-05-30, found wrong** (spine `FD/docs/COHERENCE_FIRST_FOUNDATION.md`). LT-214, "CLR self-tunes to exactly
  2/π as an autonomous single-λ attractor", is REFUTED. Three reasons: the bulk flow repels, the essential singularity
  gives zero pinning curvature, and a seeded vortex keeps n = 1 while the bulk floods to 2.17 (`:150-162`). The
  headline "137.036 from zero free parameters" is false; the honest form is "one imported critical value plus the
  forced lattice skeleton" (`:178-187`, `:433-435`). **Left open:** "derive a *3D* critical coupling intrinsically
  instead of importing 2/π via the transverse-slice argument … else the α value sits on a 2D constant the 3D theory
  has not earned" (`:540-542`).

### June to August 2026: labels repaired, substance carried

- **2026-06-20, repaired** (66ad35b50):
  - PAPER: "zero free parameters" became "no fitted parameters", with imported 2/π and selected z = 4 named
    (`PAPER:49,604,1033,1204`).
  - LT-214 relabelled HYPOTHESIS (`theorem_registry.yaml:4228`).
  - `FD/certs/alpha_readout/alpha_cert.py:11-17` carries honest labels.

  **Not repaired:**
  - The commit itself defers the "corpus-wide 'zero free parameters' in ~8 other papers".
  - The explorable site source still says "Zero free parameters in the whole chain" and "1.5 ppb … comfortably below
    the experimental uncertainty (±80 ppb)" (`ALPHADIR/explorable/alpha/sections/11-bkt-wall.html`, `15-lce.html`,
    `17-coda.html`; last commit 27a075cc4, 2026-08-19). I did not check whether it is deployed.
  - `CURRENT_STATE.md:55,71` and LT-187/LT-199 notes (`theorem_registry.yaml:3470-3477,3745-3748`) still say "Zero
    free parameters" and "CLOSED".
- **2026-07-05, found and named.** [H-STIFF]: R0 is evaluated at a renormalized stiffness while the CLR state holds
  bare local couplings. On a frozen-J lattice the identification fails, bare β_c ≈ 1.12 (`PAPER:773`;
  `FD/docs/ALPHA_2PI_ROLE_AUDIT_2026-07-05.md:43-61`). Status HYPOTHESIS. **Left open** as link L1.
- **2026-07-06, found wrong.** z = 4 does not maximise capital; capital is monotone in z (`Z4_KEYSTONE_VERDICT:3-18`).
  **Left open:** z = 4 as an active-constraint boundary.
- **2026-07-07, partly answered.** The value 2/π as single-vortex marginal stiffness is derived. The "2" is codim-2,
  independent of dimension. The lattice correction to the log slope is additive, PROVED in
  `VortexMarginality.lean:414,451` (`TWO_OVER_PI_FINAL_STATUS:26-54,120-125`). This answers "where does 2/π come
  from". It does **not** answer why a 2D renormalized number belongs in a 3D formula, or in R0 (sections 6.2 and 6.3).
- **2026-07-09, found wrong** (`ADVERSARIAL_AUDIT_2026-07-09.md:56-87`):
  - The kernel's "CLR provably repels from 2/π" holds only on the c = 1 slice. Bonds near c* ≈ 0.607 are pinned at
    2/π with no wall.
  - "Every rig that 'lands on 2/π' does so against a wall hard-coded at 2/π".
  - The living bulk runs at K_bulk ≈ 1.60 > 2/π, so a per-bond ceiling at 2/π is contradicted.
  - E3: the helicity jump fit gives g∞ = 0.504, only "consistent with" 2/π (`ERRATA_2026-07-09.md:58-66`).
- **2026-08-24/28, formalised then stalled.** `AlphaReadout.lean` proves that the map's fixed point exists and is
  unique on [0,1]. Its own ledger: base π/4, offset 1/√e and slope 1/(2π) are "Model input" (branch
  `agent/alpha-readout`, `docs/ALPHA_READOUT_FORMAL_2026-08-24.md:41-60`). The branch is blocked by a WIP cap
  (handoff 4fadfe8ac) and NOT merged.

### September 2026: the experiment and the hostile review

- **2026-09-03/04, found wrong** (EXP-LT-218 and its audits):
  - The convergence flag cannot fire (about 100 bonds flicker); K_bulk(600k) = 1.599 ± 0.004, κ = 0.986.
  - That number is a −19 % per-bond shift netted against a +17 % selection term.
  - "'K_bulk → 16/π² under the living dynamics' is a geometric consequence of the chosen r plus a −2 % net dynamical
    residual, not a dynamical selection of 16/π²" (`FSS/READOUT.md` §2-§6). MEASURED.
  - r was chosen by the target on both documented routes. The da1 log has six crossings, and the one kept was the
    one nearest the target (`FSS/referee/PREREG_REFEREE_v3.md:18`).
  - Measured bulk alignment c = 0.9511, far from the 0.607 band that would pin bonds at 2/π
    (`FSS/BULK_ALIGNMENT_2026-09-04.md:8`).
  - Five text errata in PAPER and the LT documents (`FSS/ERRATA_R_2026-09-04.md` E1-E5):
    - r_min ≈ 5.90 is false; the true bound is 4.
    - K_bulk = 1.638 ± 0.005 at L = 8 is unreproduced, 4.3 sd above the maximum of 27 frozen-rig runs. With it the
      "bracketing" and the L → ∞ value of 1.625 die.
    - The r* provenance sentence matches no artifact.
    - LT-75's SO(3) r_BKT = 2.35 rests on a wrong Bessel value (true 1.579).
    - LT-106's "0.1 %" is 0.36 %.

  **Not repaired:** all five are still in the parent corpus (`PAPER:186`, `:655`, `:698-708`, `:748`, `:778-788`;
  `LT/bkt_clr_interplay_theorem.md:181,192,194`; `LT/effective_coupling_constant_theorem.md:48,140`). The intake
  branch is not merged into Foundation main. The spine still calls the r* coincidence "GENUINE PARTIAL SUPPORT"
  (`FD/docs/COHERENCE_FIRST_FOUNDATION.md:461-466`).
- **2026-09-22, found wrong** (`B_PHYS:105-164`):
  - "FATAL (wrong object)": R0(2/π) is ⟨cos Δθ⟩ of an isolated bond. 2D XY MC gives 0.3668 at bare K = 2/π and
    0.7225 at K_c = 1.12 (`:123-130`). REPRODUCED here: 0.3670 ± 0.0018 and 0.7225 ± 0.0014.
  - "FATAL (internal contradiction: thermal marginality inside a frozen, non-thermal state)" (`:131-137`).
  - "MAJOR (a 2D constant in 3D)" (`:138-141`).
  - "MAJOR (numerology probability)": 3 hits within 29 ppm among 107,520 formulas, one of them 7× closer;
    P(≥ 1 hit) = 0.65 for random targets (`:152-156`). MEASURED by that reviewer; the script is at
    `~/p89-backups/2026-09-22/session-work/review/lookelsewhere.py`. I did not rerun it.
  - "FATAL (the ppb claim)": Morel's uncertainty misstated by 1000× (`:157-162`).
  - The g digits are not independent (`:162`).

  **Answered later:** none of these, except as below.
- **2026-09-22, owner's stance** (memory `program-priorities-2026-09-22.md:13`): "The alpha work has known flaws … he
  believes a legitimate core remains."

### October and November 2026

- **2026-11-07.** The Lean atlas confirms K_BKT is the single `assumed` node. R0Interval is a 1e-4 enclosure; its
  header aims at 1e-9 (`LEAN_ATLAS_2026-11-07.md:31,658,949`).
- **2026-11-10, repaired.** The landscape paper's 1/√e near-identity is shown to hold only in the code convention
  (concentrations 4/π and 32/π²). The paper no longer presents it as a result about the alpha formula's K_BKT
  (`LT/coherence_landscape_manifold.md:45-58`; commit 19d97f0b7, now on main). This removes one item that had been
  read as independent support for the exponent.
- **2026-11-12 (this pass).** Three new findings: the factor-of-2 error in base (section 4.1), the mixed anchors in
  the LCE table (section 4.2), and the O(1) cutoff convention that carries the ppm closure (section 4.3).

---

## 4. New findings in this pass

### 4.1 "base = π/z" (PROVEN, K cancels) has a factor-of-2 error

The paper's step (`PAPER:718-722`, repeated in A6 at `:1321`):

    base = <Δθ²>_lattice / <Δθ²>_RG = [1/(zK)] / [1/(πK)] = π/z,  with <Δθ²>_nn = G_diff/K = 1/(zK)

**The two variances are on different footings:**

- The XY model expanded to second order is H ≈ (K/2) θᵀLθ, so Cov(θ) = G/K and the nearest-neighbour
  **difference** variance is ⟨(θi − θj)²⟩ = 2(G_ii − G_ij)/K = 2G_diff/K = 2/(zK) (equipartition). The "per e-fold"
  variance 1/(πK) on the other side is also a difference variance:
  ⟨(θ(0) − θ(r))²⟩ = (1/πK) ln r, which is what gives η = 1/(2πK).
- The paper puts **half** of the difference variance on the lattice side and the full one on the RG side.

**Checks on the lattice (REPRODUCED, `a2_variance_ratio_check.out`):**

- Diamond lattice, L = 4 (512 sites), K = 1: ⟨(θi − θj)²⟩_nn = 0.49902 = 2(1 − 1/N)/z. The paper's 1/(zK) is 0.25.
- Square lattice, 256²: D(1) = 0.49999. Slope dD/d ln r = 0.3200 and 0.3167 (expected 1/π = 0.3183). Ratio
  1.579 = 2π/z, against the paper's 0.785.

**Consequences (DERIVED unless marked):**

- With a consistent pair, the K-free ratio is 2π/z = π/2 at z = 4, and the formula gives 1/α = 89.90 (REPRODUCED).
- π/4 does appear as a correct quantity: it is the nearest-neighbour difference variance at K = K_BKT itself,
  2/(z·2/π). That quantity depends on K, so "K cancels" is false under that reading. The formula would then be
  raising a variance in rad² to a power, which needs its own justification. None is given.
- The corpus saw both numbers in March:
  - `J/2026-03-07-exponent-derivation-dw-intensity.md:95-99` tabulates ⟨Δθ²⟩_lattice = π/8 and
    ⟨Δθ²⟩_Villain = 1/(2K) = π/4. The second is the Gaussian nearest-neighbour difference variance for z = 4.
  - `:106-109` reports the 1/α each choice would give.
  - `kbulk_derivation.py:472-473` (commit 69fe4e531, 2026-03-08) writes "WAIT: that gives 2π/z = π/2, not π/z = π/4",
    then switches back to 1/(zK).
  - `diamond_greens_function_3d.py:211,253` (2026-03-13) uses the correct 2/(zK).
- In code, base is not computed from variances at all: `alpha_137_verification.py:43-51` sets
  K_bulk := zK_BKT² (`:43`), K_cross := K_bulk/2 (`:47`), base := K_BKT/K_cross (`:51`). The paper meanwhile derives K_bulk = zK_BKT² from
  base = π/z (`PAPER:712-716`), so the two definitions are circular. `kbulk_derivation.py:468` says so: "But this
  is circular!".
- **Downstream uses that inherit the error:**
  - "K_bulk = z K_BKT² is algebraically forced given marginality" (spine `:456`; `Z4_CONSTRAINED_ASCENT:32`). With
    base 2π/z the same algebra gives K_bulk = 8/π².
  - The z-corridor floor "z ≥ ⌈π⌉ from base = π/z ≤ 1" (`Z4_SELECTION_DERIVATION_2026-07-07.md:26-29`;
    `Z4_CONSTRAINED_ASCENT_2026-07-05.md:152-182`) becomes z ≥ 7 with base = 2π/z. It then contradicts z = 4
    instead of supporting it.
- Raised before? NOT FOUND in any audit (NUMEROLOGY_AUDIT, the May rigor investigation, the spine, the July audits,
  B_PHYS, EXP-LT-218).

### 4.2 The LCE table mixes anchors, and the dumbbell was judged against a truncated CODATA

`ALPHADIR/scripts/two_vertex_lce.py:49` sets `INV_ALPHA_CODATA = 137.035999` (nine digits) and reports
(CODATA − predicted)/CODATA. Recomputing each row of `PAPER:636-639` (REPRODUCED, `a1b_table_anchor.out`):

| row | 1/α | vs the truncated 137.035999 | vs Morel 2020 | paper prints |
|---|---|---|---|---|
| tree c = 3 | 137.035999921 | −6.72 ppb | +5.22 ppb | −6.7 ppb |
| binomial c1 | 137.035998267 | +5.35 ppb | −6.85 ppb | −6.9 ppb |
| dumbbell | 137.035998993 | +0.05 ppb | −1.55 ppb | −1.5 ppb |

- Row 1 uses the truncated anchor with one sign convention; rows 2 and 3 use Morel with the other. The caption says
  every row is "measured against Morel 2020".
- The "c_exact = 2.9859 extracted from CODATA" (`PAPER:970`) and the "Morel 2020 … c = 2.9859" row (`:639`) are the c
  for the truncation. Morel requires c = 2.98907.
- Against the truncation, the dumbbell's δc = 0.0111 closes 99.1 % of the layer-1 gap. Against Morel it closes
  77 %, against CODATA 2018 89 % and against CODATA 2022 80 % (the last two agree with
  `LCE_FRONTIER2_DERIVATION_NOTE.md:55`).
- The explorable chapter says the weight was "selected … by matching … and observing that it fits the measured α to
  1.5 ppb" (`explorable/alpha/sections/15-lce.html`). The fit it saw was to the truncated nine-digit number.

### 4.3 The ppm closure is carried by an O(1) cutoff convention

Q_lat = (2/√3) m_e comes from setting the lattice spacing by an assumed "mass formula"
m_e c² = ħc√(j(j+1))/h (`PAPER:1128-1136`) and taking Q_lat = 1/h rather than π/h (`:921-924`). Other O(1) choices
(REPRODUCED, `a4_qlat_convention.out`):

| Q_lat/m_e | 1/α at c = 0 | ppm vs Morel | 1/α at c = 3 | ppm vs Morel |
|---|---|---|---|---|
| 1 | 137.0348823 | −8.15 | 137.0350274 | −7.09 |
| 2/√3 (paper) | 137.0358083 | −1.39 | 137.0359999 | +0.005 |
| √(3/2) | 137.0362681 | +1.96 | 137.0364826 | +3.53 |
| √2 | 137.0376349 | +11.94 | 137.0379169 | +13.99 |
| π/√3 (zone edge) | 137.0410764 | +37.05 | 137.0415241 | +40.32 |

So the step from 29 ppm to about 1 ppm is set by one O(1) convention, and the ppb by c on top of it. A 0.1 % change in
Q_lat moves the answer by ±56 ppb (`a1_alpha_chain_numbers.out`). This sharpens the scheme-dependence objection of
`LCE_FRONTIER2_DERIVATION_NOTE.md:67-72`.

### 4.4 The prediction against the experiments themselves (REPRODUCED, `a1_alpha_chain_numbers.out`)

The prediction 1/α = 137.035998993 compared with each measurement:

| measurement (values as I recall them; Parker and Fan not re-verified this session) | residual | in units of its σ |
|---|---|---|
| Morel 2020 (Rb), 137.035999206(11), 80 ppt | −1.55 ppb | −19.3 σ |
| Parker 2018 (Cs), 137.035999046(27) | −0.38 ppb | −1.9 σ |
| Fan 2023 (g−2 + QED), 137.035999166(15) | −1.26 ppb | −11.5 σ |
| CODATA 2018, 137.035999084(21) | −0.66 ppb | −4.3 σ |
| CODATA 2022, 137.035999177(21) | −1.34 ppb | −8.7 σ |

- `PAPER:1157` prints Morel as "±0.000 011 (±81 ppb)". The published (11) sits on the ninth decimal, so the
  uncertainty is 81 ppt. WRONG by 10³, first flagged in B_PHYS:159-161 and the 2026-09-22 memory note. Still
  unrepaired in PAPER and in the explorable ("±80 ppb").
- The method's own uncertainty (scheme noise of tens of ppb or more, bookkeeping 1–10 ppb) is far larger than the
  spread between experiments (Rb and Cs differ by about 1.2 ppb). It cannot pick between them. The ppb agreement is
  therefore not a test of the formula.

---

## 5. What Lean actually proves about alpha (main = integrate2 HEAD)

| statement | file:line | what it is |
|---|---|---|
| `R0_two_div_pi_bound`: 0.3031 < R0(2/π) < 0.3033 | `R0Interval.lean:253` | PROVED; 1e-4 enclosure |
| `inv_R0_pow4_skeleton`: 118.1 < 1/R0(2/π)^4 < 118.6 | `R0Interval.lean:332` | PROVED; the only alpha number in the library |
| `K_BKT := 2/π`; `node_K_BKT_imported` | `Rung1_EM_2D/Critical.lean:20,29` | a definition and the one `assumed` node |
| `vortex_marginality`, `two_over_pi_balance` | `VortexMarginality.lean:69,264` | PROVED algebra about `vortexFreeEnergy := (πK − 2) log(R/a)` (`:54`), which is a definition; it says nothing about which K a lattice has |
| `nk_jump_value`, `nelson_kosterlitz_jump` | `NelsonKosterlitz.lean:98,165` | PROVED conditional on the marginality hypothesis |
| `vortex_log_slope_pinned`, `vortex_octave_slope_tail` | `VortexMarginality.lean:414,451` | PROVED: bounded additive core terms cannot change the log slope |
| `vD_sq_ge_third` | `Rung2_Matter_3D/DiracVelocity.lean:74` | PROVED sum of squares; the geometric identity v_D² = (Σw²)/12 is carried, not proved |
| `coherent_spanning_corridor_forces_z4` | `Rung2_Matter_3D/CoherenceSelection.lean` | PROVED under the explicit premise z < 6 |
| fixed point of the alpha map exists and is unique | branch `agent/alpha-readout`, `AlphaReadout.lean` | NOT FOUND on main (never merged) |
| a CLR fixed-point ratio lemma | branch `intake/fable-kbulk-fss-20260903`, `CLRFixedPointRatio.lean` (30a7141d0) | NOT FOUND on main; its titles say "no value of r is derived" |
| `CLRBondCollapse` | — | NOT FOUND (named only in notes; `LEAN_ATLAS_2026-11-07.md:1131-1133` already says so) |

No Lean statement touches the base π/4, the exponent 1/√e, the Schwinger term, Q_lat or c.

---

## 6. OPEN LIST

Each item gives the objection, who raised it and when, whether later work answers it, what would close it, and a
classification:

- **FATAL**: the present formula, as a derivation or as a stated result, cannot survive it.
- **GAP**: a derivation or measurement could fill it.
- **ANSWERED**: resolved, or repaired.

### 6.1 Fatal to the present formula

**O1. The ppb claim and the g digits.**
- Raised: the 2026-05-29 LCE note (within-scheme, coefficients fitted, `:47-72`); the 2026-09-02 external review;
  B_PHYS:157-162 (2026-09-22: Morel misquoted, 18 σ, g not independent). This pass: mixed anchors and the truncated
  target (section 4.2), and the O(1) Q_lat convention (section 4.3).
- Later work: none. PAPER, the explorable and `CURRENT_STATE.md` still carry it.
- What would close it: nothing at ppb within this framework. c is an EFT matching coefficient, and the
  non-perturbative lattice VP tops out at about 1 % (`VORTEX_VP_SCOPING.md:5,28-35`). The honest fix is an edit:
  - drop "1.5 ppb" and "11.4 digits" as results;
  - state the residuals against Morel, Cs and CODATA with their σ;
  - state the scheme noise and the Q_lat convention.
- **FATAL** to the ppb and g-digit claims.

**O2. Wrong object: R0, an isolated-bond function, evaluated at the renormalized 2D stiffness.**
- Raised: the program itself on 2026-03-12/13 (EXP-PLAQ; triangular test `:77`); named as [H-STIFF] on 2026-07-05
  (`ALPHA_2PI_ROLE_AUDIT:43-61`, `PAPER:773`); B_PHYS:123-130 (2026-09-22, FATAL).
- Evidence (REPRODUCED, `a3_xy_bond_mc.out`): ⟨cos Δθ⟩_nn is 0.367 (2D, K = 2/π), 0.7225 (2D, bare K_c) and 0.323
  (3D diamond, K = 2/π), against R0(2/π) = 0.303.
- Later work: L1 stiffness scaling (2026-07-07) derives the *form* of a finite-size bare↔dressed correction with an
  anchored coefficient (`TWO_OVER_PI_FINAL_STATUS:149-153`). That concerns the helicity modulus. It does not make R0
  an observable of any lattice.
- What would close it: a model in which the bonds entering the vertex have a von Mises distribution whose
  concentration is the measured helicity modulus, and that modulus equals 2/π at the vortex-marginal state. Concretely:
  run the noisy CLR lattice at its operating point, measure Υ and the per-bond ⟨cos Δθ⟩ on vertex bonds, and test
  ⟨cos Δθ⟩ = R0(Υ) with Υ = 2/π.
- **FATAL** as written. It becomes a GAP only if such a model is produced.

**O3. Two incompatible regimes inside one chain.**
- The thermal regime supplies the "2" (vortex entropy) and the variance σ² = 1/(πK).
- The frozen, deterministic PLM supplies "endpoint evaluation" and the H-STIFF defence that bare equals renormalized
  as T → 0.
- Raised: B_PHYS:131-137 (2026-09-22, FATAL, for the "2"). This pass adds (DERIVED) that the same objection hits
  σ² = 1/(πK) and therefore the exponent 1/√e: in a frozen PLM there is no thermal phase variance to put in a
  Debye–Waller factor.
- Later work: none. The spine's "Kuramoto not MC" (`J/2026-04-05-kuramoto-not-mc-bkt-operating-point.md`) chooses the
  deterministic regime, which removes the thermal inputs.
- What would close it: redo every step in one regime. For example: noisy CLR at stationarity with T = D, the measured
  Υ, the measured bond distribution, and RG running computed in that ensemble.
- **FATAL** to the chain as written.

**O4. base = π/z rests on a factor-of-2 error** (section 4.1).
- Raised: this pass, 2026-11-12 (REPRODUCED). The corpus noticed the discrepancy on 2026-03-08 and kept the
  convention that gives 137.
- Later work: none. Foundation documents cite base = π/z as PROVEN (`Z4_ASCENT_PREREG_2026-07-06.md:48`,
  `Z4_CONSTRAINED_ASCENT:159`, `Z4_SELECTION_DERIVATION:26-29`).
- What would close it: either (a) a definition of base as a ratio of like quantities that equals π/4, which I do not
  see; or (b) accept 2π/z (the formula fails, 1/α = 89.9); or (c) present π/4 as the nearest-neighbour variance at
  K_BKT and derive why a variance should be raised to a power. Re-examine K_bulk = zK_BKT² and the z ≥ ⌈π⌉ floor.
- **FATAL** to the PROVEN label and to the two algebraic results built on it. As things stand, base is a chosen
  constant.

**O5. A 2D BKT power law used on a 3D lattice.**
- Raised: the LCE note §5d (2026-05-29: "the full 3D correlator saturates … diamond's true (111) layer is honeycomb
  z = 3, η ≈ 0.43", `:101`); the spine `:540-542` (2026-05-30); B_PHYS:138-141 (2026-09-22). REPRODUCED: on 3D
  diamond the Gaussian difference variance saturates (0.80 at graph distance 6, 0.84 at 18), with no logarithm.
- Later work: TWO_OVER_PI_FINAL_STATUS (2026-07-07) shows the "2" is codim-2 and independent of dimension. That is
  correct, and it is about vortex-line marginality, not about a power-law running of the correlator between lattice
  and matching scale, which is what (π/4)^n claims to be (`PAPER:886`). The 3D XY vortex-loop transition has no
  universal 2/π jump (B_PHYS:139-141). At K = 2/π the diamond XY lattice is disordered (EXP-PLAQ, MEASURED).
- What would close it: a proof of the transverse-slice reduction that yields η = 1/4 on the actual diamond geometry.
  The natural slice gives a different η, so this needs new physics.
- **FATAL** to the "BKT power-law running" reading of the base factor.

**O6. The 3 % that matters was selected against the target.**
- The pieces: the exponent form (Debye–Waller e^(−σ²) chosen over σ², η and 1 − 2η, `PAPER:899`); endpoint over
  trajectory (137 vs 143, `:620`); l = 1 (b = e); the Schwinger placement (+281 ppm); then Q_lat and c (section 4.3).
- Raised: the program on 2026-03-07 (the journal table); the rigor investigation 2026-05-29 (l = 1 no-go; Schwinger
  "MODELED"); B_PHYS:145-156 (2026-09-22: "That is selection on the target"; look-elsewhere).
- Later work: the l = 1 frontier was closed as a robust no-go, which confirms the objection
  (`CLR_SHARP_SCALE_FRONTIER.md:45-57,78`). The PLM lemma (`PAPER:724-738`) proves that K_ij(t) converges in time
  at fixed phases. It says nothing about the RG scale variable l, so "evaluate at the endpoint, not along the
  trajectory" does not follow from it (DERIVED). The May investigation's "endpoint form proven given the CLR" is too
  generous.
- What would close it: write down the exponent's derivation, the shell width and the Schwinger placement **before**
  computing α (a preregistered derivation), then compute.
- **FATAL** to the word "derived" for 118 → 137. The 29 ppm match carries little evidence on its own (B_PHYS
  look-elsewhere; the sibling report `alpha_lookelsewhere` covers this).

### 6.2 Gaps a derivation or measurement could fill

**O7. The CLR selects K_BKT (L2) and the K_bulk → 16/π² corroboration.**
- Raised: LT-214 refuted 2026-05-30 (spine `:150-162`); K1/K2 on 2026-07-09; EXP-LT-218 and the r audit on
  2026-09-03/04; B_PHYS:182-215.
- Later work: none. PAPER still lists "CLR selects BKT critical point — PROVEN" (`:1102`) and the 1.638/1.625 table
  (`:698-708`).
- Note: K_bulk and r do not enter the α number (section 0, item 5). With base = 2π/z the algebra would point at
  8/π², not 16/π².
- What would close it:
  - a convergence proof for the coupled CLR, Fiedler and vortex dynamics to a vortex-marginal state (the Edge-Law
    T-PD frontier);
  - an FSS run with a criterion that can fire and a target-free r (the v5 prereg draft, which the referee called FATAL
    twice and which is not frozen);
  - the λ-independence control the spine proposed (`:468-470`).
- **GAP.** The paper itself says that without it the formula is "Wyler's problem" (`:610`).

**O8. z = 4.**
- Raised: z selected, never crystallised (spine `:381`); capital-max FAIL on 2026-07-06; in leg-3 free CLR every
  diamond bond died (B_PHYS:97-101).
- Later work: a conditional theorem under z < 6 (2026-07-21). The corridor floor depends on O4.
- What would close it: EXP_Z4_EMERGENCE, an amorphous initial graph (`FD/docs/EXP_Z4_EMERGENCE_SPEC.md`; spine
  `:527-531`). Not run.
- **GAP.** z remains an input.

**O9. The Schwinger term inside the exponent.**
- Raised: 2026-05-29 (MODELED, +281 ppm).
- Later work: none. AlphaReadout's ledger calls the slope 1/(2π) "Model input, not a derived QED loop calculation".
- What would close it: a derivation of why the one-loop anomalous moment of the electron belongs in the exponent of a
  phase-correlator ratio.
- **GAP**, currently ad hoc.

**O10. The LCE coefficients within a fixed scheme.**
- Raised: 2026-05-29: the dumbbell exponent, the normalization 12 and the coefficient 1 are modeled; the hexagon is of
  the same order; the uniqueness claim is overstated.
- Later work: none.
- What would close it: the connected-cumulant computation and the hexagon Wilson-loop coefficient (`LCE note:59-61`).
  Even done, these close only within-scheme bookkeeping, not O1.
- **GAP** within scheme. Irrelevant to the fatal O1.

**O11. R_match inconsistency, 1.80a vs 1.16a.**
- Raised: 2026-05-29 (erratum 2). REPRODUCED.
- What would close it: choose the single-leg or the z-fold correlator and say which.
- **GAP**, editorial. Unrepaired at `PAPER:888,899`.

**O12. "Marginality = transition" (item 4).**
- Raised: 2026-07-07.
- This is standard BKT physics (Kosterlitz–Thouless, Nelson–Kosterlitz), correctly carried as an import. It is not an
  objection to the formula. The objections are O2, O3 and O5: why that number enters this formula on this lattice.
- **GAP** by design. Keep it carried.

### 6.3 Answered or repaired

| item | raised | answered | where |
|---|---|---|---|
| R0 written as 0.2975 | 2026-05-29 | repaired and guarded: cert plus Lean enclosure | `FD/certs/R0_value/r0_cert.py`; `R0Interval.lean:253`; `FD/AGENT.md:280` |
| "zero free parameters" in PAPER | 2026-05-30 | repaired 2026-06-20 (66ad35b50) | `PAPER:47-49,604,1033,1204`; **not** in the explorable, `CURRENT_STATE.md`, LT-187 or LT-199 |
| LT-214 labelled PROVED | 2026-05-30 | relabelled HYPOTHESIS 2026-06-20 | `theorem_registry.yaml:4228` |
| which role 2/π plays | 2026-07-05 | answered: the marginality role is correct; the open part became O2 | `ALPHA_2PI_ROLE_AUDIT:8-12` |
| where 2/π itself comes from | 2026-07-06/07 | answered for 2D marginality (KERNEL plus carried BKT logic) | `TWO_OVER_PI_FINAL_STATUS:26-58` |
| 1/√e near-identity used as support | 2026-11-10 | repaired: stated in its own convention, not tied to the alpha formula | `LT/coherence_landscape_manifold.md:45-58` |
| l = 1 derivable? | 2026-05-29 | answered **negatively**: no-go | `CLR_SHARP_SCALE_FRONTIER.md:45-80` |

Errata found but **not repaired** in the text (all still at HEAD):

- `PAPER:186` and `:748`: r_min.
- `:655`: r* provenance.
- `:698-708`: 1.638 and the bracketing.
- `:778-788`: an r* table with no generating script.
- `:888,899`: R_match.
- `:978`: uniqueness.
- `:1083-1118`: missing rows, plus "CLR selects BKT: PROVEN".
- `:1157`: Morel.
- `:629-639`: anchors.
- `LT/bkt_clr_interplay_theorem.md:181-194` (2.35).
- `LT/effective_coupling_constant_theorem.md:48,140` (0.1 %).
- Spine `:461-466` (r* "GENUINE PARTIAL SUPPORT").
- Spine `:506` ("never run" for the z = 4 keystone, which ran on 2026-07-06; B_PHYS:221).

---

## 7. What would turn the alpha work into evidence

The audits agree on the diagnosis. Their disagreement is only how charitable to be about the 29 ppm. A route that
could move the needle, given everything above:

1. **Fix the record first.** One commit to PAPER, the explorable and `CURRENT_STATE.md`:
   - state 118.32 as the exact skeleton;
   - list base, exponent, l, Schwinger, Q_lat and c as choices;
   - give the residuals against Morel, Cs and CODATA with σ;
   - drop "1.5 ppb", "11.4 digits" and "zero free parameters";
   - fix the five ERRATA_R items and the four May errata;
   - correct the variance identity (O4).
2. **Choose one physical regime** (O3) and compute the would-be ingredients there as observables of a simulated
   lattice: the helicity modulus Υ, the per-bond ⟨cos Δθ⟩ of the vertex bonds, the actual correlator decay between
   one lattice step and the matching scale, on diamond, at the CLR operating point. If ⟨cos Δθ⟩ = R0(Υ) with
   Υ = 2/π, and the decay over the first shell is (something)^(1/√e), the formula gains a physical reading. If not,
   it stays a numerical coincidence. This is a bounded physics simulation, separate from the organism.
3. **Preregister any structural derivation** (exponent, shell, base) with its 1/α left uncomputed, and require it to
   survive the look-elsewhere family B_PHYS defined.
4. **Predict something unmeasured** with the same constants, as NUMEROLOGY_AUDIT §9 already asked. Nothing in the
   corpus does so today: the g digits are QED's; Koide is Koide's 1981 relation (B_PHYS:175-178); the G hierarchy is a
   nearest-integer-power hit (B_PHYS:168-174).

On the owner's question about the CLR "holding the vortex as a topological knot": nothing CLR-specific enters the α
number. The CLR enters only the justification for sitting at 2/π (O7, refuted in single-λ form and circular in the
rigs) and for the endpoint exponent (O6, a time-versus-scale conflation). Whatever the vortex work shows, it cannot
rescue α without first supplying a model for O2 and O3.

---

## 8. Sources read

**Lead notes:** `external-review-2026-09-02.md`, `foundations-review-2026-09-22.md`,
`program-priorities-2026-09-22.md`, `kbulk-fss-experiment-2026-09-03.md`,
`canon-paper-curvature-correction-2026-11-10.md`. The 2026-09-02 artifact (51543320…) could not be read ("not
found"), so its findings are known only through the memory note.

**Parent corpus:**
- PAPER (sections 5, 5-11, 6.1 and appendices A1, A4, A6, A8).
- `ALPHADIR/{NUMEROLOGY_AUDIT, ALPHA_RIGOR_INVESTIGATION_HANDOFF, LCE_FRONTIER2_DERIVATION_NOTE, CLR_SHARP_SCALE_FRONTIER, VORTEX_VP_SCOPING, README}.md`.
- `ALPHADIR/scripts/{alpha_137_verification.py:25-70, two_vertex_lce.py:48-83}`.
- `explorable/alpha/sections/{11,15,17}`.
- `LT/{alpha_one_page_summary, alpha_first_principles_summary, open_derivations, empirical_findings_summary, coherence_landscape_manifold}.md`.
- `J/2026-03-07-exponent-derivation-dw-intensity.md`, `2026-03-08-one-efolding-gap-closed.md`,
  `2026-03-13-triangular-kcross-mc.md`, `2026-03-13-two-loop-vp-1ppm-limit.md`,
  `2026-04-03-alpha-derivation-chain-closed.md`, `2026-04-05-kuramoto-not-mc-bkt-operating-point.md`.
- `research_registry/{CURRENT_STATE.md, theorem_registry.yaml (LT-187, LT-199, LT-214)}`.
- `experiments/lattice_theory/scripts/{kbulk_derivation.py:440-540, diamond_greens_function_3d.py:195-275, formula_structure_derivation.py:95-125}`.
- `experiments/lattice_theory/out/plaquette_correction_alpha_results.json`.
- Commit 66ad35b50.

**Foundation:**
- `docs/{ALPHA_2PI_ROLE_AUDIT_2026-07-05, TWO_OVER_PI_FINAL_STATUS_2026-07-07, ADVERSARIAL_AUDIT_2026-07-09 (parts), ERRATA_2026-07-09 (E3, E11), Z4_KEYSTONE_VERDICT_2026-07-06, Z4_FREEZE_GATE_REVIEW_2026-07-05, Z4_SELECTION_DERIVATION_2026-07-07 (§0), Z4_COHERENCE_SELECTION_2026-07-21 (§1), COHERENCE_FIRST_FOUNDATION (alpha sections), LEAN_ATLAS_2026-11-07 (alpha rows)}.md`.
- `docs/reviews/external_review_2026-09-22/foundations/B_physics.md` (§0-§5).
- Intake branch: `READOUT.md`, `R_SELECTION_AUDIT.md` (§1-§4), `ERRATA_R_2026-09-04.md` (E1-E5), `BULK_ALIGNMENT` (§0),
  `PREREG_REFEREE_v3.md:18`.
- Branch `agent/alpha-readout`: `docs/ALPHA_READOUT_FORMAL_2026-08-24.md` and the blocked handoff 4fadfe8ac.
- Lean: `R0Interval.lean`, `VortexMarginality.lean`, `NelsonKosterlitz.lean`, `Critical.lean`,
  `DiracVelocity.lean`, `certs/alpha_readout/alpha_cert.py`.
- `experiments/lm_core/nursery_gate_v0/v15/DESIGN.md` (grep only; alpha appears only in the 2026-11-10 "finding B"
  entries around lines 25148-25201 and 26282-26448).

---

## 9. Scripts and outputs (scratch folder `alpha_audits/`)

All are numpy only, run under nice with one thread, and each finished in under 3 s.

| script | output | what it checks |
|---|---|---|
| `a1_alpha_chain_numbers.py` | `a1_alpha_chain_numbers.out` | R0, skeleton, bare formula and variants, l and z tables, required exponent, R_match, VP master equation, residuals and σ against five measurements, Q_lat 0.1 % sensitivity |
| `a1b_table_anchor.py` | `a1b_table_anchor.out` | which anchor and sign each LCE table row used; c needed per anchor; the dumbbell's share of the gap |
| `a2_variance_ratio_check.py` | `a2_variance_ratio_check.out` | Gaussian nearest-neighbour difference variance on diamond (2/(zK), not 1/(zK)); 2D slope 1/(πK); ratio 2π/z; 3D saturation |
| `a3_xy_bond_mc.py` | `a3_xy_bond_mc.out` | Metropolis ⟨cos Δθ⟩: 2D at 2/π and 1.1199, diamond at 2/π, against R0 |
| `a4_qlat_convention.py` | `a4_qlat_convention.out` | the ppm closure under O(1) choices of Q_lat |

Also present in the folder: `alpha_mention_files.txt` and `alpha_mention_files_clean.txt`, the file index used to
find sources.

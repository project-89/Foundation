# Ledger AB: research-journal entries to 2026-03 (95 files)

Conventions: CL = coherence_lattice. "Scripts/results under CL/out/" checked with ls. Flags: (a) vortex/winding persisted while couplings adapting? (b) bears on how much of alpha chain is derived?

---
## journal/2025-11-07-multi-scale-breakthrough.md (2025-11-07, author Gemini)
- threads: 3 (vortex, loosely). kind: summary / experiment note (molecule-lattice engine, not the later theory lattice).
- claims: engineered a "Looping Phase-Locked Mode" by applying a loop torque only to band 0 of a [3,64,64] oscillator tensor (L52-59). Reports winding_q up to 0.93, PAS ~0.79, lambda_max_space ~2.6 (L57-59).
- done: no script named. Lattice 3 bands x 64x64; phases AND velocities free (RK2, L48); K intra-band and kappa cross-band are fixed config parameters (L43-44), not adapted; driven by external "loop torque" (L46) - a stirred, imposed rotation, not a free vortex.
- status label: none (narrative). Persistence duration not given. No fixed-K control described.
- evidence pointers: none. NOT FOUND (nothing to check).
- flags: (a) no - K fixed, vortex driven by external torque. (b) no.

## journal/theory/2026-02-12-hydrodynamic-bridge.md (2026-02-12)
- threads: 3 only by keyword (Taylor-Green "vortex"); nothing on the four threads. kind: derivation/summary (LT-37).
- claims: Navier-Stokes emerges as coarse-grained limit of SE(3) lattice, conditional on NS smoothness (L53-67). Script 30_hydrodynamic_bridge_verification.py 8/8 PASS (L33). alpha_1=3 from 8-neighbour geometry, checked to 0.01% (L41, L91).
- status: HYPOTHESIS, canon-promoted Paper 22 (L95-97). "This does NOT resolve the Millennium Prize" (L53).
- Test 4 "vortex initial condition" (L37) is a fluid vortex with KE decaying to 10%; K fixed. No CLR.
- flags: (a) no. (b) no. One-line row: nothing on the threads.

## journal/theory/2026-02-19-audio-deepfake-lt73-vortex-breakthrough.md (2026-02-19)
- threads: 2/3 (uses LT-73 vortex/BKT as features). kind: experiment write-up (applied).
- claims: STFT phase field treated as 2D lattice; plaquette winding vortex features push In-The-Wild EER from 9.02% to 5.99% (L11, L92). Label EMPIRICALLY_SUPPORTED (L7).
- done: experiments/audio_deepfake/augment_cache_vortex.py, 66 vortex features at n_fft 128/256/512 (L75-83); vortex-only AUC 0.929 EER 11.8% (L89). No lattice dynamics, no K adaptation: real audio is analysed passively. "BKT diagnostics K_eff=1/<dtheta^2>" is a feature, not a transition test.
- evidence: out files named under experiments/audio_deepfake/out/ (L192-203); bank_call_eval_min18_ssllat_ssl_raw_vx.json NOT FOUND at that path (audio_deepfake/out not present at CL; may be on archive volume). Not important for threads.
- flags: (a) no. (b) no.

## journal/theory/2026-02-19-lt72-vortex-topology-dynamical-charge.md (2026-02-19)
- threads: 3 (electron as vortex). kind: derivation + verification (LT-72, Script 78).
- claims: charge = winding number of a vortex; "The electron is a vortex in the coherence lattice phase field" (L71). Z2 breaking in winding sector, effective trilinear vertex g_eff=(lambda_1 h/3) sin(2 pi n/N) (L22). Williamson-van der Mark bridge "HYPOTHESIS" (L35), BKT mechanism "HYPOTHESIS for d>=2" (L41).
- done: Script 78, 8/8 PASS (L53), in d=1 (vortex energy dE=KN(1-cos(2 pi n/N)), L10). Static imposed winding configurations; K uniform fixed; no dynamics of K.
- evidence: out/lt72_vortex_topology_dynamical_charge.json EXISTS (not opened).
- flags: (a) no - imposed windings, K fixed. (b) no.

## journal/theory/2026-02-19-lt73-2d-vortex-bkt.md (2026-02-19)
- threads: 2, 3. kind: derivation + script 79 (EXP-LT-87).
- claims: E_vortex = pi K n^2 log(L/a) + E_core; "T_BKT = pi K/2, equivalently K_BKT = 2/pi ~ 0.637 at T=1" (L38). Promotes LT-72 props to DERIVED (L70).
- done: 2D torus L x L. Test 1 slope 12.5991 vs 12.5664 (0.26%), Test 2 pair slope 11.8646 vs 12.5664 (5.6%, R^2 0.9975), test 3 BKT density monotone (K=0.3 rho=0.260; K=2.0 rho=1.2e-5), 8/8 PASS (L57-66). Phases relaxed with imposed vortex; K fixed uniform scalar swept.
- evidence: out/lt73_2d_vortex_bkt.json EXISTS and CONFIRMED (slope 12.599069..., R2 0.9999966; Test 2 relative error 0.0558; L_values 8..128).
- flags: (a) no. (b) no. Note: K_BKT=2/pi is textbook (T_BKT=pi K/2) - derived by the standard free-energy argument, no lattice-specific correction.

## journal/theory/2026-02-19-lt75-bkt-clr-interplay.md (2026-02-19)
- threads: 2, 4. kind: derivation + script 80 (EXP-LT-88).
- claims: CLR equilibrium K*(r) crosses K_BKT=2/pi at r_BKT^{S1}=4.199, r_BKT^{SO3}=1.579 (L12-13); "learning = confinement" (L5, L21-26): CLR flow drives K to 4.38 and vortex density 0.307->0 (L25, L51).
- done: Test 5 "CLR-driven confinement K->4.38, rho_v->0, corr=-0.83" (L51). CLR here is a global/uniform mean-field flow on K (single K per lattice). Crossing at "machine precision" for S1 is solving K*(r)=K_BKT by construction (a definition, not a coincidence).
- evidence: out/lt75_bkt_clr_interplay.json EXISTS and CONFIRMED (K_BKT 0.63662, r_BKT_s1 4.19930, r_BKT_so3 1.57891, err_s1 2.8e-15, err_so3 6.2e-4).
- status: DERIVED + EMP_SUPP. Vortex density falls because K rises; this is not a vortex held by CLR - vortices are annihilated (L25).
- flags: (a) NO - the opposite: CLR-driven K growth annihilates vortices. (b) no.

## journal/theory/2026-02-19-lt78-coulomb-gas-schwinger.md (2026-02-19)
- threads: 2, 3, 4. kind: derivation + script 81.
- claims: R_0(K)=I_1/I_0 is vortex fugacity y; y_BKT=R_0(2/pi)~0.304 (L16); sigma=-log R_0 (L19); Schwinger correspondence "STRUCTURAL ANALOGY - NOT an exact mapping" (L40). "CLR drives K from 0.3 to K*=4.38, vortex annihilation across BKT during learning" (L35). 
- status: DERIVED (Jacobi-Anger exact, dual Z matches to 1e-13, L11) vs EMP_SUPP (CLR parts) vs STRUCTURAL ANALOGY.
- evidence: out/lt78_coulomb_gas_duality.json EXISTS (not opened).
- flags: (a) no (annihilation). (b) no.

## journal/theory/2026-02-19-lt79-3d-loop-gas-polyakov.md (2026-02-19)
- threads: 2, 3, 4 (CLR dimension independence). kind: derivation + script 83 (EXP-LT-90).
- claims: 3D vortex loop gas, Dasgupta-Halperin duality, K_c ~ 0.4542 (3D XY, EMP_SUPP, L17), "CLR dK/dt = eta R_0(K) - 2 lambda K is identical in all dimensions" (L7); "CLR drives 3D transition to OLRO at r > r_c^{3D} ~ 4.15" EMP_SUPP (L24).
- done: 8/8 PASS (L28); K_c from Binder crossing in [0.42,0.48] (Test 4). Static MC of 3D XY; K scalar fixed per run. CLR test 7 = K converges to K* with vortex density dropping.
- evidence: Results out/lt79_3d_loop_gas.json (named L66) - existence not checked here. Script experiments/lattice_theory/canon/v4_2026-02-14/83_3d_loop_gas_polyakov_verification.py named.
- flags: (a) no (vortex density drops as K grows). (b) no.

## journal/theory/2026-02-19-topological-mind-design.md (2026-02-19)
- threads: 2 (BKT as T_eff/T_BKT), 3. kind: plan/design (Exp 128, status DESIGN L4).
- claims: Replace heuristics with BKT proximity + vortex detection on kNN scatter graph; T_BKT = pi K_eff/2 (L91); "Question = vortex at BKT transition. Resolution = annihilation after learning" (L320). Code sketches only; nothing run. K_eff taken as K + K_mod mean (L47-49, L300).
- flags: (a) no (design only). (b) no.

## journal/theory/2026-02-20-3d-so3-z2-vortex-loop-gas.md (2026-02-20)
- threads: 3, 4. kind: derivation + script 85 (EXP-LT-92). Label EMPIRICALLY_SUPPORTED (L6).
- claims: Z2 vortex loops for SO(3) frames, hedgehog defects (Z2 charge, L40), Wegner chain; weakly first-order K_c^frame ~ 0.5 (MC). 15 results: 10 DERIVED, 5 EMP_SUPP (L14). CLR "dimension-independent".
- evidence: 8/8 PASS (L54). No numerical values for results listed beyond K_c ~0.5. Result file not named.
- flags: (a) no. (b) no.

## journal/theory/2026-02-21-4d-s1-vortex-surface-gas.md (2026-02-21)
- threads: 3. kind: summary (LT-84). 4D hypercubic L=4, K_c ~ 0.37 MC, CLR K*=4.38, 8/8 PASS after 3 runs (L16). Nothing on persistence. flags (a) no (b) no.

## journal/theory/2026-02-21-cross-sector-3d-coupled-phase-frame.md (2026-02-21)
- threads: 3. kind: derivation + script 87 (EXP-LT-94, status COMPLETE 8/8).
- claims: S^1 x SO(3) per site with cross-coupling lambda cos(dtheta) tr(R^T R')/3; at lambda>0 phase and frame vortex densities positively correlated (corr 0.287 at lambda=0.3 vs 0.148<3sigma at lambda=0, L26), K_c shifts down 34.3% at lambda=0.2 (L27).
- evidence: out/lt83_cross_sector_3d.json named (L70), runtime 378 s. flags: (a) no. (b) no.

## journal/theory/2026-02-22-lt86-4d-so3-z2-vortex-surface.md (2026-02-22)
- threads: 3. kind: derivation + script 89 (EXP-LT-97). 4D SO(3) Z2 vortex surfaces, self-dual Wegner, K_c~0.371 MC, "first-order near mean-field", CLR K*=14.48 for r=5 (L28). Test 6 initially failed, fixed by switching to connected correlator (L35-37; the fix is a metric redefinition after a failure). 8/8 PASS after 3 runs. flags (a) no (b) no.

## journal/theory/2026-02-23-lt103-clr-velocity-redistribution-g-above-2.md (2026-02-23)
- threads: 3, 4 (key entry). kind: experiment write-up (script 107, EXP-LT-114, 8/8 PASS, ~5 s runtime, L4-7).
- claims: First g>2: on a "living lattice" (CLR-adapted couplings) with a vortex, v_D^2_phys=0.275<1/3, 1-3v_D^2=+0.175 (L30). "The CLR heals the far field but CANNOT heal the topological core. The phase winding is irreducible" (L45). Says static uniform K gives |grad f|^2=1 and sign fixed (L33-36).
- done: vortex is IMPOSED (winding fixed, "topologically constrained", L126 in companion); K bonds modified by a CLR-style rule with parameter gamma; crossover gamma ~0.70: gamma<0.70 paramagnetic, gamma>0.70 "CLR over-heals", diamagnetic (L40-43). FSS table L=6..12: Global 0.896/0.799/0.708/0.632; Core 0.221/0.308/0.223/0.305; Physical 0.239/0.184/0.127/0.136 (L55-60). "Physical" sits at 'moderate gamma' by BKT thermodynamics (LT-75) - not computed. No real-time dynamics; vortex not shown to be held by adaption, it is imposed and the K field responds statically.
- caution: gamma is a free parameter; crossover shows result depends on gamma. 'Persistence' is by construction (winding imposed).
- evidence: script path named (L7); output file not named.
- flags: (a) unclear/no: K adapts to a fixed imposed winding; no time evolution of phases. (b) no, but sets agenda toward alpha (Branch 4, see next entry).

## journal/theory/2026-02-23-lt103-frontier-branches-g-factor-program.md (2026-02-23)
- threads: 1 (as plan), 2, 3, 4. kind: plan.
- claims: five branches toward g-2 = alpha/(2 pi). Branch 4 "Determine what plays the role of the fine structure constant ... How to extract alpha_CLT from the lattice parameters K, eta, lambda" (L58-66). "Branch 1 ... Status: Not yet achievable". Crossover gamma~0.70 to be derived from CLR equilibrium on vortex-dressed lattice (L126). Open Q 1: crossover tested at L=8 only (L130).
- alpha status at this date: no alpha value; alpha_CLT undetermined (L72-78).
- flags: (a) no. (b) yes (records that as of 2026-02-23 alpha is not derived and is the stated target).

## journal/theory/2026-02-23-lt105-vortex-clr-equilibrium.md (2026-02-23)
- threads: 2, 3, 4 (key). kind: derivation + script 108 (EXP-LT-115, 8/8 PASS, ~35 s).
- claims: per-bond CLR equation K* = (r/2) cos(dtheta) R_0(K*) has a threshold: bonds with cos(dtheta) < 4/r cannot sustain coupling; at r_BKT ~4.18 "only bonds within 17 degrees of perfect alignment are active. The vortex core is dead - and irreducibly so" (L13). "BKT paramagnetic window [r_BKT, r*]", r*=5.38 at L=8, width ~1.20; r_BKT kills 48% of bonds, 1-3v_D^2=+0.936 (L19-21). gamma=0.70 maps to r=5.359, 0.3% from r*=5.377 (L27). 
- done: static per-bond equilibrium on a lattice with an IMPOSED vortex phase field (phases fixed by the winding); K per bond adapted to the fixed phases by the CLR equation; L=8 only; no time-evolution of phases; no run with free phases. Window is an equilibrium result (thread 4: "windows", "core bonds die").
- evidence: out/lt105_vortex_clr_equilibrium.json EXISTS (not opened). script 108_vortex_clr_equilibrium_verification.py EXISTS.
- note: "the gamma ~0.70 agreement" compares a phenomenological param (LT-103) with an equilibrium derived afterward; mapping gamma->r is a fit relation made after seeing r* (L25-27).
- flags: (a) no/unclear: CLR kills core bonds; vortex persists only because winding imposed. This is the opposite of core being "held" by CLR: core bonds die. (b) no.

## journal/theory/2026-02-23-lt106-effective-coupling-constant.md (2026-02-23) [ALPHA CHAIN START]
- threads: 1 (key), 2, 3, 4. kind: derivation + script 110 (EXP-LT-117, 8/8 PASS) + addendum scripts 110b, 110c.
- claims: alpha := R_0(K)^4 (candidate D of six, L15-24); "K_match = 0.6115, 96% of K_BKT" where R_0(K)^4 = 1/137 exactly (L28); addendum: vortex screening K_eff^{-1} = K_BKT^{-1} + A alpha, alpha = R_0(K_eff)^4, "A = 8.860 matches pi^2-1 = 8.870 to 0.11%. With A = pi^2-1 ... alpha = 1/137 to 0.1%. Zero free parameters." (L70-79). "d(ln alpha)/d(ln r) = 42" (L85).
- inputs: K_BKT=2/pi (derived, textbook); R_0=I_1/I_0 (derived single bond); fourth power "four-bond diamond core" (chosen by candidate scan of six forms, picked because closest to target: "Route D wins by a mile", L23); A: in out/lt106_alpha_gap_closure.json A_exact=8.8600133 and K_eff_exact=K_match=0.611452 are identical to the K that solves R_0^4=1/137, i.e. A was BACK-SOLVED from the target, then compared to pi^2-1 (also 8*pi/3=8.378 gives 0.69% off, L81). pi^2-1 is a post-hoc identification of a number; the text itself says "appears to be a geometric constant ... possibly derivable from Watson integrals" (L98) i.e. not derived.
- numbers: R_0(K_BKT)=0.30320; alpha_bare=0.0084514 (16% above 1/137.036); r_BKT exact 4.1993 (earlier 4.18 was "numerical approximation", L62); sigma(K_BKT)=1.1934.
- status label: none (Zero free parameters claim). Later changes: see 2026-03 alpha entries (not retracted in this slice up to LT-171; LT-171 L167-177 re-asserts "canon derives alpha from lattice axioms (zero free parameters)").
- evidence: out/lt106_effective_coupling_constant.json EXISTS and CONFIRMED (R0_at_KBKT 0.3032025, R_0^4 = 0.0084514, ratio to phys 1.158). out/lt106_alpha_gap_closure.json EXISTS and CONFIRMED (A_exact 8.860013, K_match 0.611452, delta_r_frac 0.00362, sensitivity 42.15). scripts 110, 110b, 110c EXIST.
- flags: (a) no. (b) YES: first alpha formula; inputs partly chosen (4th power), A back-solved.

## journal/theory/2026-02-23-lt107-quantitative-anomalous-moment.md (2026-02-23)
- threads: 1 (uses alpha=1/137). kind: experiment. script 111, EXP-LT-118 8/8 PASS (~3 min).
- claims: g-2 = 7.03e-5 vs Schwinger 1.161e-3, ratio 0.0605 (L23-27) after adding Debye mass m_D=0.260, xi_D~3.85 (L33,L44). Admitted "Static Debye screening is the wrong physics for the vertex" (L45). 
- flags: (a) no. (b) marginal: uses alpha=1/137 from LT-106 as input; shows g-2 not reproduced.

## journal/theory/2026-02-23-lt110-frequency-dependent-screening.md (2026-02-23)
- threads: 3. kind: experiment (script 112, EXP-LT-119, 6/8 PASS, tests 3,6 "FAIL as expected").
- claims (negative): frequency-dependent screening does not close the gap; slope at v_D^2=0.021 is 0.00653 vs Schwinger need 0.0831, 12.7x short (L25); LT-107 "over-screening" attribution was misleading: 130x = 100x velocity suppression x 1.3x Debye (L36-40). "most important negative result" (L65).
- flags: (a) no. (b) no (indirect: shows LT-107's 6% was an inconsistent comparison).

## journal/theory/2026-02-24-lt165-fermi-averaged-transport-discovery.md (2026-02-24)
- threads: 3, 4. kind: experiment (script 157, EXP-LT-165, verdict PARTIAL_RESCUE 8/8 PASS).
- claims: "The Schwinger gap was a measurement artifact": Fermi-averaged v_D^2=0.127 (46% of uniform 0.275) vs single eigenstate 0.010 (4%) (L30-34). Cross-sector CLR term "hurts transport" (L73). Earlier rescue attempts listed: LT-159 spectral pressure ARTIFACT_RISK; LT-160 polaron collapse; LT-161/162 MOTION_IRRELEVANT (L20-22); "The living lattice kills its own electrons" (L24) before the revision. Remaining 54% suppression "real physics": dead bonds near core (cos<4/r), percolation (L100-103).
- done: CLR-dressed lattice with vortex (static, imposed), Hamiltonian diagonalised, Fermi smear T=0.01. No time evolution.
- evidence: out/lt165_cross_sector_clr.json EXISTS (not opened), out/lt165_run.log EXISTS.
- flags: (a) no. (b) no.

## journal/theory/2026-02-24-lt166-loop-velocity-dominance.md (2026-02-24)
- threads: 3. kind: experiment (script 158, EXP-LT-166, verdict GAP_CLOSES 7/7 PASS).
- numbers: L=8 diamond, 1024 sites, 2048 edges, 75% alive bonds (L26-28); on-shell v_D^2 0.054 (20%), Fermi 0.127 (46%), UV weight >90% (L64). FSS L=6,8,10: external 0.055/0.054/0.061; Fermi 0.143/0.127/0.118 (L80-84), "drift 7.9%, both converge" - Fermi value falls monotonically with L, not tested beyond 10. "Verdict GAP_CLOSES" yet effective R_Schwinger = 46.1%, not 100% (L90-91, L138-140). Label is generous relative to number.
- flags: (a) no. (b) no.

## journal/theory/2026-02-24-lt170-valley-protected-g2.md (2026-02-24)
- threads: 3. kind: experiment + correction (scripts 159-162). Verdict WITHIN_BLOCK_NONZERO.
- claims: clean 3-diamond has |grad f|^2=1 so within-valley F2=0 exactly (algebraic). Prior "82% Schwinger" was inflated 2.57x (contraction 0.450 vs correct 0.175, L22-26, L152). Direction ambiguity: single-direction gives R=1.26, direction-averaged ~0.05% (L162-163): the sign convention problem is open. F2_full = 7.33e-4 at c=0.908 (L76).
- This is an in-slice RETRACTION of the LT-95/114/122 "82%/[1.000,1.035]" chain (see LT-171 L29: "LT-122 bracket [1.000,1.035] is invalidated: it computed a nonzero value for a structurally zero quantity").
- evidence: out/lt170c_anisotropy_diagnostic.json EXISTS; out/lt170b_valley_vertex_validation.json EXISTS; lt170d output named, not checked.
- flags: (a) no. (b) indirect: the g-2 benchmark with alpha=1/137 as input is weakened.

## journal/theory/2026-02-24-lt171-vortex-self-consistent-g2-session-notes.md (2026-02-24)
- threads: 1 (restates), 3, 4. kind: experiment + session notes. Status "EXPLORATORY - not canon-grade" (L4).
- done: script 163_lt171_vortex_self_consistent_g2.py. Honeycomb L=16, open BC, vortex+antivortex, staggered mass m=0.1, Wilson coupling; three K configs: uniform K=1, CLR frozen at B=0, CLR self-consistent K(B) (L36). Phases are imposed (vortex), K adapts (SC case); ran with a magnetic field B. Table (L40-45): uniform K=1 vortex slope +0.50, E_bound 0.362; CLR frozen -0.001, E 0.107; CLR SC -0.23, E 0.107; clean 0.000, E 0.100. "bound state delocalizes at B>0.001 (binding energy only 0.0065)" (L47) - the bound state barely binds. delta g ~0.04 = 34x Schwinger so "measuring a different quantity" (L54). GPT review lists 5 blocking issues (L56-62). JSON crashed (numpy bool) so only run log exists (L7).
- alpha restated (L167-177): "The canon derives alpha from the lattice axioms (zero free parameters): alpha = R0^4, K_BKT=2/pi -> 0.00845, K_eff^-1 = K_BKT^-1 + (pi^2-1) alpha, self-consistent alpha = 1/137.036 (0.1% match)". Note 'self-consistent' with A=pi^2-1 gives 1/137 per 110c; A itself was back-solved (see LT-106 entry).
- evidence: out/lt171_run.log named (L7) not checked here.
- flags: (a) unclear: CLR-SC vs frozen ("K back-reaction") but binding energy 0.0065 and delocalizes; no persistence claim. (b) yes (restates alpha as zero-parameter).

## journal/theory/2026-02-25-canon-review-schwinger-sign-crisis.md (2026-02-25)
- threads: 3, 4 (mentions Shannon-CLR K_bulk=2.08, K_core=0.34 "parameter-free vortex protection", L91). kind: review/plan.
- claims: LT-175 (Shannon-CLR vertex) returned F2/Schwinger = -5.44, wrong sign (L4); with F2_photon=0 identity, "the entire one-loop vertex correction has the wrong sign" (L10). Notes alpha_CLT=R_0^4 "changes dramatically at Shannon-CLR K values" (L34-38): at K_bulk=2.08 the LT-106 alpha is no longer 1/137 (R_0(2.08)^4 is order 0.5, from LT-106's own table 0.237 at K=2) - this is stated as a tension, not resolved here. Records "All vertex calculations use quenched K" (L48).
- evidence: out/lt174_shannon_clr_dynamics.json EXISTS; out/lt175_shannon_clr_vertex_correction.json EXISTS (not opened).
- flags: (a) no (not a persistence experiment; mentions core K=0.34 vs bulk 2.08 from LT-174). (b) yes: flags that alpha=R_0^4 depends on which K the CLR picks (0.6114 vs 2.08), i.e., alpha not stable under the CLR variant.

## journal/theory/2026-02-25-lt170f-finite-size-cphys-audit.md (2026-02-25)
- threads: 3, 4. kind: experiment (script 164, EXP-LT-170F), verdict ONE_LOOP_INSUFFICIENT.
- numbers: L=6,8,10,12; N=432..3456; alive_frac 0.353/0.536/0.600/0.642; c_phys 0.093/0.166/0.253/0.289 (extrapolates to 0.486 at infinite L); Ward residual R_Wx 0.166/0.331/0.496/0.555 FAIL at all L; R_Wy=0 (L18-23, L33).
- Record: this "definitively closes" the one-loop Schwinger program on the CLR-equilibrated vortex lattice (L10, L59). Alive fraction of bonds rises with L (core dilution): the dead core is a fixed-size region in a CLR-equilibrated K (thread 4: dead core bonds).
- evidence: out/lt170f_finite_size_cphys_audit.json EXISTS (not opened).
- flags: (a) no. (b) no.

## journal/theory/2026-02-25-lt176-chern-simons-blocked-findings.md (2026-02-25)
- threads: 3. kind: experiment series (LT-176, 176B).
- claims: bulk kappa_CS = 0 by T symmetry; vortex-antivortex honeycomb, Wilson coupling t_ij=-K exp(i dtheta): spectral asymmetry eta = 0 exactly for L=8..24; "The vortex phase is pure gauge" (L20). Spectral gap = mass exactly: "vortex doesn't perturb the spectrum" (L19). flags: (a) no (b) no.

## journal/theory/2026-02-25-lt176c-bipartite-blocking-haldane-mechanism.md (2026-02-25)
- threads: 3. kind: experiment series 176C, 176D. Fourth/fifth layer blocking (bipartite particle-hole; staggered mass doubling cancellation, L148-156). Haldane NNN with constant phi_H gives eta=2 independent of vortex (L124); vortex-derived phase gives 0; kappa_CS ratio to Schwinger -0.23 (L121). "g-2 cannot come from spectral asymmetry" (confirmed LT-177 L90). flags: (a) no (b) no.

## journal/theory/2026-02-26-lt177-breathing-vortex-k-dynamics.md (2026-02-26)
- threads: 2, 3, 4 (key). kind: experiment (script 177_lt177_breathing_vortex_k_dynamics_verification.py, runtime 22 s, verdict PROPAGATING_MODES_FOUND).
- lattice/fields: honeycomb L=16, N=512, 721 NN bonds, single vortex at centre (L22). Phases: imposed vortex phase field (cos(dtheta) fixed per bond; no phase dynamics). K per bond adapts. Update rule as written (L23): "Shannon CLR dynamics K_dot = eta*[R0(K)*cos(dtheta) - 2*lambda*K] + eta*I_phase*S (structural Fiedler push)", forward Euler dt=0.01, max 20k steps, converged at step 9000 (L25).
- results: K* mean 2.128; core bond K_eq=0.021 vs bulk 2.18 (L58-59); "2 dead bonds at vortex core", "2/2 (100%) dead bonds revived" (L66-69, gate 1c) - i.e., Fiedler push revives; but K_eq=0.021 is near dead. Jacobian slowest-mode gamma_K 0.0741; impulse bulk 0.201, core 0.919 (core dissipates K-perturbations 4.6x-12x faster, L40-44, L60). 84 complex Jacobian pairs; all eigenvalues stable (gate 2a). Failed gates: 3b (impulse~Jacobian ratio 2.7x), 4b (d_K not resolved).
- control: none run with fixed uniform couplings in this entry (uniform K appears in LT-179 only).
- evidence: out/lt177_breathing_vortex.json EXISTS (not opened).
- flags: (a) PARTLY: a pinned vortex's K field equilibrates with core K near 0 (0.021); vortex persistence is by imposition. (b) no.

## journal/theory/2026-02-26-lt179-vortex-gfactor-orbital-currents.md (2026-02-26)
- threads: 3, 4. kind: experiment (script 179, EXP-LT-179 v3, 181 s). Status ANOMALOUS_MOMENT_DETECTED (5 gates pass) but delta g = -0.038 (wrong sign vs QED +0.00232), L66-69.
- done: honeycomb L=16, N=512, open BC, vortex-antivortex, Peierls flux B in [0,0.005], 21 points; three arms: uniform K, frozen K=K_eq(CLR), living K (re-equilibrated under B) - THIS IS the fixed-uniform control. g_uniform=2.000 (def), frozen 2.049, living 1.962 (L55-59). Core contributes ~7% of delta mu; "BULK screening effect" (L77). Failed approaches v1 (eigenvalue tracking, g=-17.7), v2 (mass 0.3, no midgap states) listed (L36-44).
- evidence: out/lt179_vortex_gfactor.json EXISTS and CONFIRMED (K_eq_mean 2.12751, K_eq_min 0.02059, n_revived 2, chi_uniform 30467.24, dchi -1323.31, dg_cloud -0.0869).
- flags: (a) no (imposed vortex, static). (b) no.

## journal/theory/2026-02-27-lt183-deepfake-validation.md (2026-02-27)
- threads: 3, 4 (keyword only). kind: experiment write-up (applied detection). Claims EER 3.76% -> 3.33% with bipartite features and CLR pruning on STFT phase fields (L57-59, L156). No claim about vortex persistence in the lattice; CLR pruning used as a feature. flags (a) no (b) no. Result files under experiments/audio_deepfake/out/ named (L133-135), not found at CL.

## journal/theory/2026-02-28-lt183-g-ring-normalization-discovery.md (2026-02-28)
- threads: 1 (restates LT-106 alpha), 3, 4. kind: experiment write-up (script 184b_lt183_vortex_ring_g2_convergence.py).
- claims: vortex-ring susceptibility correction delta_a2 ~ 1/R_ring^2 (match 3%, L=8: R_ring 2.309, delta_a2 -3.856e4; L=12: R 3.464, -1.764e4, L55-86); new observable G_ring = delta_a2*R^2*sign(P_z)/(m_eff*BW), drift 0.65 -> 0.21 passes Gate 5 (L113-119). The normalisation was devised after the drift failure (a fix to pass the gate). Sign universality: G_tilde<0 for all 7 measurements, "probability 1/128" (L162). 74-99% of susceptibility correction "NOT explained by orbital loop currents" (L168).
- alpha-relevant: at K_eq=0.867 (L=8), 0.906 (L=12) alpha_D=R_0^4 = 0.0249 (~1/40), 0.0288 (~1/35) - "well above physical 1/137 ... strong-coupling regime" (L95-99). So in the g-2 experiments the lattice does NOT sit at the LT-106 alpha point.
- setup: 3-diamond, L=8 (N=1024, 2048 bonds) and L=12; chiral vortex ring (+2pi on A, -2pi on B); Shannon CLR living vs frozen K under B scan.
- flags: (a) no. (b) yes, negatively: K_eq in the living runs gives alpha_D ~1/40-1/35, not 1/137.

## journal/theory/2026-02-28-lt183-vortex-ring-seed-storm.md (2026-02-28)
- threads: 3, 4 (key). kind: experiment (survey mode, Stage 0+1; script 184b; 20 seeds 42-61; runtime ~42 min with 4 parallel batches; status GATE_0_RESOLVED, TRIMODAL_VACUUM_DISCOVERED).
- lattice/fields: periodic L=8 diamond, N=1024 sites, 2048 bonds; phase pattern imposed: "Chiral vortex: +2pi on A sublattice, -2pi on B" (L53) - phases FIXED; K adaptive per bond via Shannon CLR with Fiedler vector guiding K through bifurcations during an adiabatic birth (acoustic->chiral interpolation, L41-43).
- key fact (thread 4): the chiral vortex ring produces 1084/2048 frustrated bonds (cos dtheta<0); Shannon CLR drives K->0 for these; K clips at 0 giving perpetual nonzero |K_dot| = 6.73 (Gate 0 fail, L19). FIX: "After 2000 CLR steps, any bond with K<1e-6 AND cos(dtheta)<0 is permanently killed (K=0, K_dot=0 forever)" (L25) - "allowing K<0 would erase the vortex" (L23). All 1084 frustrated bonds pruned; 20/20 Gate 0 PASS. => the structure that "persists" is the permanently pruned bond set; the pruning is hand-imposed (an engineering rule), and the phase pattern is imposed.
- other: R0 LUT bug (computed I_1(2K)/I_0(2K) instead of I_1(K)/I_0(K)), shifted acoustic base K_mean 1.83->2.39; fixed (L29-35). Trimodal vacuum: Light 6/20 m=0.092, Medium 3/20 m=0.389, Heavy 11/20 m=1.550 (L64-68); chirality 11L/9R (L73-74). M_z_bound=0 by sublattice symmetry. Labels: EMPIRICALLY_SUPPORTED for pruning, trimodality; HYPOTHESIS for branch structure being physical (L116).
- control with fixed uniform couplings: none in this entry.
- flags: (a) no/unclear: vortex pattern imposed; the "survival" is a rule (pruning), and frustrated bonds die under CLR (K->0) in all 1084 cases - CLR does not hold core bonds. (b) no.

## journal/theory/2026-03-01-alpha-137-self-consistent-derivation.md (2026-03-01) [ALPHA FORMULA v2]
- threads: 1 (key), 2. kind: derivation claim (status "MAJOR BREAKTHROUGH (pending full verification)", L4).
- formula (L18, L30): alpha = R_0(2/pi)^4 * (pi/4)^(1/sqrt(e) + alpha/(2 pi)) = 1/137.032 "0.003% accuracy" (L32). "Three axioms": R_0=I_1/I_0; K_BKT=2/pi; K_cross = 2 K_BKT^2 (L8-12). The earlier LT-106 screening A=pi^2-1 form is replaced by this with no explanation of the switch. 
- inputs and their status as the file shows: R_0 and K_BKT derived; K_cross=2K_BKT^2=8/pi^2 was MEASURED first ("A phase transition at K_cross ~ 0.806", from r_clr sweep, L48) then identified "K_cross = 8/pi^2 (0.57%)" (L58-60) - so 'axiom 3' is a numerical identification matched to 0.57%; the exponent: "Testing renormalization factors (pi/4)^n: n=1/sqrt(e) gives alpha=1/136.994 (0.03% error)" (L66-67) i.e. 1/sqrt(e) was selected from a scan of n against the target, "This is the BKT essential singularity signature!" is an interpretation; then residual "Delta n = n_exact - 1/sqrt(e) ~ 0.00128 ~ alpha/(2 pi)" (L73-75): n_exact is obtained by solving for the target alpha. My arithmetic (ARITHMETIC CHECK, no simulation): R_0(2/pi)^4=0.0084514 (1/118.32); n_exact = 0.607811; 1/sqrt(e)=0.606531; Delta n = 0.0012807 vs alpha/(2 pi)=0.0011614 (10% apart); fixed point of the written formula = 1/137.0321. So the final formula is reproduced numerically, but the exponent was found by matching.
- unproved at this date: analytic derivation of 1/sqrt(e) ("To Do", L153), factor 2 in K_cross=2K_BKT^2 ("still needs derivation", L148); derivation from BKT RG (To Do L152).
- claim "alpha=1/137.032 universal across all initial conditions" (stability map, PID 59693, L134) - no script/result named.
- LT-188 negative (L137-146): bipartite CLR with R_0^2 has K_BKT as UNSTABLE fixed point, dK_dot/dK = +0.117 eta > 0 (so K does not self-tune to BKT in that model); "Shannon CLR has Fiedler structural terms that provide stability".
- evidence: papers/current/lattice_theory/alpha_minimal_derivation.md, alpha_137_derivation_master.md, bkt_derivation_1_sqrt_e.md named (not in my slice).
- flags: (a) no. (b) YES: key; derived inputs R_0, K_BKT; matched/identified inputs K_cross (8/pi^2), exponent 1/sqrt(e) and alpha/2pi term.

## journal/theory/2026-03-01-lt188-bipartite-clr-stability-analysis.md (2026-03-01)
- threads: 1, 2, 4. kind: experiment/analysis (script experiments/lattice_theory/scripts/bipartite_clr_verification.py named L133). Status NEGATIVE RESULT (L4).
- claims: bipartite CLR K_dot = eta(R_0(K)^2 cos(dtheta) - K/r); setting K_eq=K_BKT gives r*=K_BKT/R_0(K_BKT)^2 = 6.92 "no free parameters" (L22-26). The numerical run on diamond L=6 with r=r* returns K_eq_mean 0.6366 (~0% deviation) and r=5.76 gives 0.8106=K_cross (L44-47): but r was chosen to make these hold (r* defined by K_eq=K_BKT), so the match is by construction. Stability: dK_dot/dK = +0.117 eta at K_BKT (R_0=0.3032, R_0'=0.4498, 2 R_0 R_0'=0.273, 1/r*=0.144, L61-65) => "K_BKT is UNSTABLE - a repelling fixed point" (L67). I.e., this CLR variant does NOT self-tune to BKT; full Shannon CLR "has Fiedler terms that provide stability" (L81-85) - asserted, not shown (next step 4 L125 "Test whether adding Fiedler terms restores stability").
- status table: bipartite coherence R_0^2 PLAUSIBLE; r*=6.92 DERIVED; equilibrium at K_BKT UNSTABLE; factor 2 in K_cross STILL UNEXPLAINED (L109-112).
- vortex ring phase config used (L35) with fixed phases.
- evidence: script path named, not checked. flags: (a) no. (b) yes: K_cross factor 2 unexplained as of this entry.

## journal/theory/2026-03-01-lt189-kcross-sublattice-derivation.md (2026-03-01)
- threads: 1, 2. kind: derivation (status DERIVED, L4); same day as LT-188.
- claims: K_cross = N_sub * K_BKT^2 = 2 (2/pi)^2 = 8/pi^2 = 0.8106 via "magnetic dipole ~ K^2 (I~K, A~K), two sublattices contribute equally" (L24-44). Verification table: K_cross/K_BKT^2 predicted 2.0, "measured 2.000000 Exact" (L52); R_0(K_cross)=3/8 vs 0.3753 (0.07%, L54). Prediction: triangular lattice N_sub=1 -> K_cross=K_BKT^2 (L93).
- caution: the "measured 2.000000" is not a measurement of 0.806 (0.57% off 8/pi^2 per the 03-01 alpha entry L58); the dipole argument is dimensional heuristics (I~K, A~K), no calculation. The factor-2 had been called unexplained a few hours earlier in LT-188. The testable triangular prediction is later run in 2026-03-13-triangular-kcross-mc.md (see below).
- evidence: scripts/sublattice_susceptibility.py named (L77).
- flags: (a) no. (b) YES: promotes a numerically-identified input to "DERIVED" on a heuristic argument.

## journal/theory/2026-03-01-lt190-sqrt-e-exponent-derivation.md (2026-03-01)
- threads: 1, 2. kind: derivation (status DERIVED, L4). Claims "ALL GAPS CLOSED" (L70).
- the argument (L20-42): BKT correlation length xi ~ exp(b/sqrt(tau)); "With b = pi/(2 sqrt 2) the natural scale is tau*=b^2~1.23. At tau=tau*: b/sqrt(tau*)=1, xi=e. The renormalization factor involves sqrt(e); inverse exponent is 1/sqrt(e)". No equation connecting xi to the exponent of (pi/4) in the alpha formula is given; "involves sqrt(e)" is asserted. Numbers: required n0 for 1/137.036 = 0.606650 vs 1/sqrt(e)=0.606531 (0.02%, L50-52) [note: 03-01 alpha entry, my arithmetic, had n_exact=0.607811 for the formula WITH the alpha/2pi term; 0.606650 is for the formula without it, so the two needed values differ by Delta n].
- status table L62-68: K_BKT ESTABLISHED; R_0 ESTABLISHED; K_cross DERIVED (LT-189); 1/sqrt(e) DERIVED; alpha/(2 pi) correction "UNDERSTOOD (self-consistency)".
- evidence: scripts/bkt_rg_flow.py named, not checked.
- flags: (a) no. (b) YES: asserts derivation of exponent; the written argument chooses b to make xi=e at tau*.

## journal/theory/2026-03-03-lt195-coupled-vortex-skyrmion-negative-result.md (2026-03-03) [THREAD 3 KEY]
- threads: 3, 4. kind: experiment write-up (EXP-LT-195/196; script experiments/lattice_theory/scripts/coupled_vortex_skyrmion.py). Verdict "SEAGULL COUPLING DESTABILIZES - LT-194 REFUTED BY EXPERIMENT" (L7). status label NEGATIVE.
- lattice: 3-diamond L=12, N=3456, z=4 (periodic T^3). Fields: phase theta (S^1) + frame R (SO(3)/SU(2)); K-fields K_phi, K_F. Phases and frames FREE (Metropolis MC, step_size 0.15); K ADIABATIC per sweep "K-fields updated adiabatically (K=K*(cos) at each sweep)" (L32) i.e. K per bond set to equilibrium value from current cos; cross-coupling -lambda cos(dtheta) cos_frame (seagull). r_F=6.0 (also r*=5.892665).
- protocols (L23-30): E1 isolated skyrmion (lambda=0), E2 isolated vortex, E3 coupled vortex+skyrmion, E4 lambda scan, E5 vacuum polarisation (no injected vortex); 20,000 MC sweeps.
- results: E1 isolated skyrmion lifetime ~2,500 sweeps (r_F=5.8927) and ~11,750 (r_F=6.0), "SKYRMION_DISSIPATED" (L43-47); E2 isolated vortex line along z, W=+1 "Survives full 20,000 sweeps at all tested parameters ... VORTEX_STABLE (pi_1 protection confirmed)" (L50-53); E3 lambda=0.5: skyrmion ~1,300, 9x worse (L58); E4 lifetimes 800/3,500/1,300/700/1,500 for lambda 0.01/0.1/0.5/1/2 (L65-71); E5 lambda 0.1/0.5/1.0: 5,650/1,000/500 (2x/12x/23x worse, L81-85); negative lambda -0.5,-0.1: ~5,300 (2x worse than E1, L198-209). Conclusion: seagull coupling of either sign cannot stabilize the skyrmion (L213).
- what persists: the vortex line (topologically protected on T^3 by pi_1) persists with K adapting adiabatically; the skyrmion (pi_3 on T^3, "pi_3(T^3)=0" L190) unwinds in thousands of sweeps. No fixed-uniform-K control for the vortex or skyrmion is reported in this file (E1 is lambda=0 but with the adiabatic CLR K). The 'CLR emergent Skyrme term' is credited with "1-2 orders of magnitude lifetime enhancement" (LT-193, EXP-LT-192D, L190, L174) - numbers in other files.
- mechanisms table L168-178: dynamical gauge confinement "EMPIRICALLY_SUPPORTED STABILIZES (M_sky=330 through 20k sweeps) LT-195, EXP-LT-197"; WZW "NOT IN REGISTRY".
- reasoning given for failure (L108-114): seagull product cos(dtheta) cos_frame ~0 at both cores. 
- evidence: script and EXP outputs not named as files; no JSON path. Not checked beyond name.
- flags: (a) YES partly: E2 vortex persisted 20k sweeps while K adapted adiabatically, but by pi_1 topology on periodic T^3 (would persist for any K>0 on a connected lattice); skyrmion did not persist and the coupling did not help. (b) no.

## journal/theory/2026-03-03-skyrmion-frame-soliton-first-results.md (2026-03-03)
- threads: 3, 4. kind: experiment write-up (EXP-LT-191; script experiments/lattice_theory/scripts/skyrmion_frame_soliton.py; status Complete).
- done: 3-diamond PBC, L=8 (N=1024) and L=12 (N=3456, 6912 bonds). Hand-placed hedgehog Skyrmion, R_sky=L*a/4. FRAME TEXTURE FROZEN ("R_i frozen, only K_F evolves - a quenched approximation", L16, L66). Update: Shannon frame CLR with Fiedler feedback, struct_weight=0.1, r_F=6.0, eta=1.0, lam=1/r_F, dt=0.005, max_steps 50000 (L18). 
- results (L24-39): L=12 linear profile verdict SKYRMION_STABILIZED, K_core 3.57 vs K_bulk 8.47 (ratio 0.42), 1 dead bond, M_skyrmion 204.9, elapsed 50.7 s; L=8 rational profile PARTIAL, K_core/K_bulk 0.63, 0 dead bonds, M 181.9. Core depression localised within r<2.4 (L52). "CLR stabilizes hand-placed Skyrmion topology: hedgehog texture survives full Shannon CLR equilibration" (L56) - but frames are frozen so "survival" is that the imposed texture is not evolved; only K relaxes. Self-flagged "Living-Lattice Caveat" (L64-66). No control with uniform K reported.
- flags: (a) NO as a persistence test: the topology is imposed and frozen; only K adapted. (b) no.

## journal/theory/2026-03-04-chiral-cross-coupling-hopf-derivation.md (2026-03-04)
- threads: 3, 4. kind: derivation + implementation note (status THEORETICAL DERIVATION + IMPLEMENTATION, L4).
- claims: SU(2) Hopf decomposition g_i = e^{i theta_i/2} h_i; tr(g_i^dag g_j) = cos(dtheta/2) tr(h^dag h) + i sin(dtheta/2) tr(h^dag sigma_d h); two channels: symmetric seagull cos(dtheta) cos_frame (vanishes at vortex core) and antisymmetric chiral "sin(dtheta) d_hat . skew(R_i^T R_j)" maximal at vortex cores (L40-55); the diamond lattice breaks inversion so tetrahedral chiral torques do not cancel -> frames splay into a hedgehog at a phase vortex core (L83-96): "The lattice itself is the mechanism". Claimed as nucleation mechanism. Added to oscillator_matter_creation.py with --lambda_DM (L150-153). The identification of tr(h^dag sigma_d h) with a bond-direction-projected torque, and "the U(1) fiber is locally identified with the spatial direction of phase transport" (L35-36), is stated as an identification, not derived.
- later status: tested in the next entry (D3) and FAILED.
- flags: (a) no (claims a mechanism by which a phase vortex would generate a hedgehog; untested at this date). (b) no.

## journal/theory/2026-03-04-d3-dynamical-nucleation-negative-result.md (2026-03-04)
- threads: 3, 4 (key). kind: experiment write-up (Protocol D3; script oscillator_matter_creation.py). Status DEFINITIVE NEGATIVE RESULT (L4).
- done: coupled SE(3) Kuramoto dynamics (U(1) phase + SO(3) frame), first-order and inertial; free phases and frames, K updated by "structure-preserving CLR as base + additive Fiedler floor K_floor = struct_weight*K_bulk*fiedler_norm" (L69-73); Shannon CLR update as written "K_dot = eta (K_target - K) + eta I_dressed S_fiedler" caused "death spiral" when frames disordered (L66-68). Attempts: (1) chiral DM coupling lambda_DM in {0,2,5}: M_sky ~2.7 at all; C_frame fell 547->406 (L44-46); lambda_cross=1+lambda_DM=3: 2.5; (2) Fiedler-floor CLR: M_sky 2.7-3.0; (3) inertial Q sweep at L=6, 20 cycles: M_sky 2.8/2.7/2.5/2.8, windings +1/-9/-15/+8 (L99-105).
- verdict: M_sky~2.7 "is the random noise floor"; real Skyrmion has 284 (EXP-LT-192D) to 330 (EXP-LT-197) (L128). "pi_3 topology cannot nucleate from local continuous dynamics on a finite lattice" (L16). Hence the Hopf chiral nucleation mechanism of the previous entry was NOT supported. MC succeeds by teleporting (L131-137). Fiedler floor protects bonds but "bond protection != topology nucleation" (L77).
- also: EXP-LT-197 (SU(2) Wilson plaquette gauge confinement stabilises INJECTED skyrmions 20k sweeps M_sky=330+-6, zero drift, L202-208) - injected by hand "proves stability, not nucleation" (L208).
- flags: (a) NO: nothing nucleated; Fiedler-protected bonds did not produce or hold topology. (b) no.

## journal/theory/2026-03-04-d5-d6-mc-quantum-dynamics-conclusion.md (2026-03-04)
- threads: 3, 4. kind: experiment write-up (protocols D5 Kibble-Zurek quench, D6 4D-instanton MC; script oscillator_matter_creation.py; outputs out/D5_*.log, out/D6_*.log, out/lt199_D5_*.json, lt199_D6_*.json named L282). Status DEFINITIVE NEGATIVE - OPEN PROBLEM.
- results: D5 L=8 quench rate sweep 1000x (T_quench 0.1..100): all identical |Q|=2.13, max_lump 0.642, "Single domain" (L49-55); D6 L=6, L_t=8, K_s sweep: topological freezing, no K where Q is both quantised and mobile (L101-117). Summary table D1-D6 all "M_sky = noise" (L135-144). Statement "Every successful Skyrmion experiment (EXP-LT-191, 192D, 197) started with a hand-placed hedgehog via init_hedgehog_frame(). The lattice can STABILIZE injected topology ... but has never CREATED it" (L21-23).
- numbers: EXP-LT-192B random start ~58 (noise) ORDERED_UNIFORM; 192C injected kick ~41 DISSIPATED; 192D injected hedgehog adiabatic CLR M=120 SKYRMION_FORMED (metastable, ~7k sweeps); 197 gauge-confined 330+-6 stable 20k (L161-166). Corrects the WZW paper's s8.3 claim that MC nucleation is quantum tunnelling (L201-212).
- flags: (a) no (nothing nucleated; stabilisation only of injected objects; CLR gives metastable ~7k sweeps). (b) no.

## journal/theory/2026-03-04-d8-pion-wave-gauge-clr-result.md (2026-03-04)
- threads: 3, 4. kind: experiment (D8; NEGATIVE - DIAGNOSTIC). Coherent frame pulse theta_pulse 2.0-3.5 on diamond L=4,6,8; phase sector frozen (theta=0); inertial dynamics Q~21; gauge links start V=I and evolve by gauge CLR gradient flow, eta_g 0.01..1.0. Wavebreaks (max_angle->pi) but max_lump equals random-SO(3) noise floor (0.001*N: L=4 0.13, L=6 0.44, L=8 1.10, L204-216); without gauge CLR lattice fully heals (cos 0.81-0.97, |Q| 0.02-0.13); with gauge CLR 71-75% bonds dead (1461-1545/2048), cos->0, Wilson loop 1.0->0.03, uniform disorder not flux tubes. flags (a) no (b) no.

## journal/theory/2026-03-04-lt195-gauge-confinement-skyrmion-stabilization.md (2026-03-04)
- threads: 3, 4. kind: experiment (EXP-LT-197, script experiments/lattice_theory/scripts/gauge_skyrmion.py). Verdict "GAUGE CONFINEMENT STABILIZES SKYRMION - LT-195 EMPIRICALLY SUPPORTED" (L7).
- lattice/fields: 3-diamond L=12, N=3456, 6912 bonds, 6912 plaquettes; site frames R_i (SO(3)), bond SU(2) gauge links V_ij + adiabatic K_F (K set to K*(cos_dressed) each sweep; "(3) adiabatic K update" L42). Frames and gauge links FREE under Metropolis MC (beta=5.0, beta_g=2.0, r_F=6.0), 20k sweeps; seed 42. Skyrmion HAND-PLACED (L19, and D5/D6 file).
- control: G1 sigma model (beta_g=inf, V=I) is the no-gauge control with the same adiabatic K: lifetime ~16,300 sweeps (dead at M 61, noise ~60) vs G0 baseline "~11,750" and seed variation (L50-57, L102); G2 beta_g=2.0 alive at 20,000 with M_sky 317.6-341.3 (mean 332.8+-6), dead bonds 91 -> 0 by sweep 600 (L67-70). Only seed 42; single run; "G6 scan monotonic: PENDING". No fixed-uniform-K control reported.
- noted: "The n_dead-based dissipation detection produces a false positive for G2 ... M_skyrmion is the correct metric" (L141): the persistence criterion was switched to M_sky.
- flags: (a) PARTLY YES: a hand-placed Skyrmion (frame sector pi_3, not a phase vortex) persisted 20k sweeps with K adapting adiabatically, but only with gauge links added; K-adaptation alone gave ~16k vs ~11.75k sweeps (seed variation noted). Not a phase vortex or electron. (b) no.

## journal/theory/2026-03-04-wzw-term-lattice-derivation.md (2026-03-04)
- threads: 3 (skyrmion topological term; grep hit "vortex, CLR"). kind: derivation, status THEORETICAL DERIVATION (some steps conjectural) (L5). Honesty table (L484-498): SU(2) lift DERIVED+VERIFIED 7/7; induced CS from massive fermions DERIVED (standard, Redlich 1984); "k=2 from j=1/2 mode APPROXIMATE"; "CLR flow = holographic extension CONJECTURAL"; "CLR generates both Skyrme + CS level CONJECTURAL"; "Nucleation NOT helped by WZW DERIVED". Its s8.3 claim that MC nucleation IS tunnelling was later corrected (see D5/D6 entry L201-212). No simulation. flags (a) no (b) no.

## journal/theory/2026-03-05-d9-spontaneous-skyrmion-genesis.md (2026-03-05) [THREAD 3/4 KEY]
- threads: 3, 4. kind: experiment write-up (EXP-LT-200, script experiments/lattice_theory/scripts/d9_vortex_mc_gauge.py, 1968 lines; EXISTS). Status label EMPIRICALLY_SUPPORTED (L4). Headline: "the electron (U(1) phase vortex) nucleates the proton (SO(3) Skyrmion) ... This is matter from nothing on the coherence lattice" (L13-15).
- lattice/fields: 3-diamond, L=6..12; site frames R_i (SO(3)), phase field (U(1)), SU(2) gauge links, K per bond. Phase vortex FROZEN in Phase 1 ("Frozen vortex + sublattice downfold + MC frames + 3-torque gauge CLR", L24; Open Q 6 "Dynamical vortex: Evolve phases during nucleation (currently frozen)", L169); in Phase 2 "Remove vortex scaffold, unfreeze all sublattices, run full-lattice MC + gauge confinement only" (L25). K: CLR product rule K_dot propto cos(dphi) drives K->0 at vortex core ("dead-K zone", L21); 3-torque gauge CLR with Fiedler structural push (L22). Vortex made by Kuramoto bootstrap: omega(x,y)=omega_gradient*atan2(y,x)/(2 pi) "drives ... W=+1 at step 90-120" (L63) - the circulation is imposed in the frequency profile.
- numbers: seeded table (L37-42): L=6 M_sky_indep 1.02, L=8 3.3 (M_dressed 6.0), L=10 6.21, L=12 killed during grow phase (M_dressed 17.9 at sweep 4800, not independence). Spontaneous L=8: random SO(3) init 3.11, identity init 3.12, seeded 3.3 (L71-75) "within 6%" = "Topology is an attractor". Gates (L91-99): 4/7 FAIL (G2 nucleation threshold M_sky>50, G4 flux localisation 1.3<1.5, G5 independence stability, G7 lifecycle ratio 0.0) - explained as "gate-definition artifact" (L55, L101), with a revised-gate proposal (L166, defined after the fact). Single seed s=42 for all (L165). Dead bonds 199->128->67->34->4 over 3000 independence sweeps (L85).
- cross-check vs same slice's noise floors (my observation): D3 entry says M_sky~2.7 is "the random noise floor" at L=6 (L128 of that file) and D5 L=8 |Q|=2.13 / L=12 6.81 as noise floor; D9's M_sky_indep values 1.02 (L=6), 3.3 (L=8), 6.21 (L=10) are of that magnitude; the D9 file does not compare to those noise floors; 'M_dressed' (4x larger) is a different metric. Meanwhile injected-skyrmion runs read M_sky 330 (EXP-LT-197) at L=12. The attractor claim rests on two random/identity inits agreeing at 3.11/3.12 (0.3%).
- control: none with fixed uniform couplings; no run without the vortex scaffold from the start reported here (D1-D8 listed as earlier failures, L115-122).
- flags: (a) PARTLY: the vortex was frozen/imposed, so it says nothing on a free vortex persisting while K adapts; the file itself lists dynamic vortex as untested. Dead-K zone at vortex core is the mechanism (CLR kills core bonds), and the frames, not the vortex, are the thing that "persists" in Phase 2. (b) no.

## journal/theory/2026-03-06-kbulk-crossing-reconciliation.md (2026-03-06)
- threads: 1, 2, 4. kind: experiment/reconciliation (script experiments/lattice_theory/scripts/kbulk_at_crossing.py; out/kbulk_at_crossing_L8.json). Status Complete.
- claims: r-sweep files give k_eq_mean ~0.75-0.83 at the da1=0 crossing while the theorem expects K_bulk = 16/pi^2 = 1.621 (= z*K_BKT^2, z=4). "NOT a violation - it's a metric mismatch": k_eq_mean = mean(K[K>0.001]) vs k_bulk_mean = mean(K[K>0.1]) (L15-17). Population: Dead ~1240 bonds (K<0.001, "permanently pruned near vortex core"), Edge ~430 (0.001<K<0.1), Bulk ~375 (K>0.1) of 2048 (L20-25). Direct measurement: 24 CLR births (6 seeds x 4 r in [5.891,5.894]): K_bulk = 1.597+-0.009, gap -1.48% from 16/pi^2; L=8,10 extrapolation K_inf = 1.625 (+0.2%) (L39-42).
- selection of the metric (K>0.1 cut) made after the mismatch was found; the comparison is to the same quantity only after redefining which bonds count (my observation). "K-scale crossing at K_bulk = 1.14 (gap -29%) is a Jacobian singularity" (L48). "Graph Laplacian lambda_2 = 0 everywhere: the full lattice including dead bonds is always disconnected" (L55): the alive subgraph is the relevant one - so the Fiedler argument for CLR stability (see LT-188, LT-190 era) applies only to the alive subgraph.
- status: "Paper at 90%. ... remaining 10%: analytical proof that CLR selects K_bulk = z K_BKT^2 specifically" (L66-72). "K_BKT = 2/pi gives 153x better accuracy than the numerical NK root" (L69).
- evidence: out/kbulk_at_crossing_L8.json EXISTS and CONFIRMED on the mean: 24 results, k_bulk_mean mean 1.5971 sd 0.0091 (range 1.575-1.613), k_eq_mean mean 0.753; BUT every one of the 24 entries has "converged": false in the JSON (not mentioned in the journal). target 1.62114.
- flags: (a) yes/unclear: ~1240/2048 bonds dead near the vortex core are permanent pruned set by rule, with vortex phase imposed (chiral ring). (b) YES: K_bulk = z K_BKT^2 is an input to the alpha chain; measured only to 1.5%, not proved.

## journal/theory/2026-03-07-alpha-coherence-capital-interpretation.md (2026-03-07)
- threads: 1, 2, 3(keyword), 4. kind: interpretation of the alpha formula.
- formula rewritten (L13-22): alpha = C_vertex * D^(S+F); C_vertex = R_0(K_BKT)^z = 1/118.3 (z=4), D = pi/z = 0.785, S = exp(-2 eta) = 1/sqrt(e) with eta=1/4 (BKT anomalous dimension; "Debye-Waller intensity factor"), F = alpha/(2 pi). Derived/not table (L99-110): cos_eff=2/3 PROVEN (simplex projection); base pi/z PROVEN (variance ratio 1/(zK) over 1/(pi K), "K cancels"); K_bulk = z K_BKT^2 DERIVED "follows from base + halving"; n ~ 1/sqrt(e) "Physical argument" (DW survival; ~Fisher ratio, 340 ppm); alpha/(2pi) "Self-consistent"; bipartite halving "Physical argument". "Not derived from CLR alone: K_BKT=2/pi and eta=1/4 come from BKT theory" (L110). Open: can CLR determine K_BKT? (L114-120).
- numbers: contributions to ln alpha: z ln R_0 = -4.773 (97.0%), (S+F) ln(pi/z) = -0.147 (3.0%), total -4.920 (L73-77). n_Fisher=0.60674 brackets n_exact=0.60665 from above; n_DW=0.60653 from below (L61). 
- important change vs 03-01 entry: the base of the second factor, previously (pi/4)=K_BKT/K_cross, is now D=pi/z (z=4 gives the same number pi/4) - the interpretation changed (K_cross ratio vs variance ratio) while the number is the same.
- evidence: scripts alpha_clr_connection.py, fisher_info_exponent.py, kbulk_derivation.py EXIST (not read).
- flags: (a) no. (b) YES: gives the most explicit ledger of what is imported from BKT theory (K_BKT, eta=1/4) vs lattice (cos_eff, pi/z).

## journal/theory/2026-03-07-alpha-mass-gap-string-tension.md (2026-03-07)
- threads: 1, 2. kind: rewriting + numerical identities. alpha = exp(-z m(K*) - (e^{-2 eta} + alpha/2pi) sigma), m=-ln R_0(K_BKT)=1.19335, sigma=ln(z/pi)=0.24156; -z m=-4.77342 (97.0%), -(n+F) sigma=-0.14680, ln alpha=-4.92022, 1/alpha=137.032 (L20-29). Near-identities: m(K_BKT) ~ ln(2 sqrt e)=ln2+1/2 =1.1931 (174 ppm, L44-46); m/sigma=4.940 ~ pi^2/2=4.935 (0.11%, L63-65). Tree level 1/136.994; QED shift +0.042 (L49-53). 
- This is an exact algebraic rewriting of the same formula (no new content); the near-identities are numerical coincidences recorded as "suggests a deeper connection". flags (a) no (b) yes/no new derivation.

## journal/theory/2026-03-07-exponent-derivation-dw-intensity.md (2026-03-07)
- threads: 1, 2. kind: derivation attempt (scripts exponent_derivation.py, diamond_greens_function.py).
- claims: n = exp(-<dtheta^2>_nn/base) = exp(-2 eta) = 1/sqrt(e) with z cancelling: <dtheta^2>_nn = G_diff/K = 1/(zK) (G_diff=1/z "proven" for z-regular lattices), base = pi/z, ratio = 1/(pi K) = 1/2 at K_BKT (L27-44). "Steps 1-4 proven. Step 5 (connecting DW intensity factor to the formula's exponent) is a physical argument" (L19). Intensity not amplitude chosen: amplitude e^{-eta} gives 1/alpha=142.9 (4% off), intensity e^{-2 eta} gives 137.03 (L77-81) - i.e. the choice between amplitude and intensity is made by which hits the target. Systematic f(eta) test of 15 candidate functions, "Only exp(-2eta) works" (L135-147; nearest competitor 2 R_0(K_BKT)=0.6064 gives +0.006%). Variance hierarchy: lattice pi/8, RG 1/2, Villain pi/4; DW with RG variance gives 137.03, lattice 139.3 (1.6%), Villain 130.5 (5%) (L105-110). Chain table (L172-182): (iii) "base = pi/z IDENTIFIED (need independent derivation)"; (vi) one e-folding "ARGUED"; (vii) "PHYSICAL ARGUMENT". Open Q: 197 ppm gap between exact n (0.60665) and exp(-2 eta) (0.60653).
- Status conflict inside slice: this entry (03-07) says base = pi/z "identified, need independent derivation"; the entries kbulk-follows-from-base and alpha-coherence-capital-interpretation (same day) label base = pi/z "PROVEN". 
- flags: (a) no. (b) YES: the exponent argument is explicitly a physical argument; the choice of function was by scan.

## journal/theory/2026-03-07-kbulk-follows-from-base.md (2026-03-07)
- threads: 1, 2. kind: derivation (algebra). claims K_bulk = z K_BKT^2 = 16/pi^2 follows from base = pi/z and K_cross = K_bulk/2 ("bipartite halving, physical argument") with base = K_BKT/K_cross (L16-22). "Before: 2 proven steps, 1 conjecture (K_bulk), 2 physical arguments. After: 3 proven, 0 conjectures, 2 physical arguments" (L94-96): Step 3 (base = pi/z) "PROVEN" (L47) although defined as K_BKT/K_cross in the same derivation (circular as written: formula definition base = K_BKT/K_cross is used to get K_bulk, while K_cross came from an earlier fit: 03-01 entry). Formula simplified: alpha = R_0(K_BKT)^z (pi/z)^{1/sqrt(e)+alpha/2pi}; all inputs: K_BKT=2/pi, z=d+1=4, R_0, eta=1/4 (L62-68); predictions K_cross=8/pi^2, K_bulk=16/pi^2, r_CLR=3 K_bulk/R_0c(K_bulk) ~ 5.885 (L70-73). Open: why alpha_bare uses z powers of R_0 ("definitional", L85-86).
- flags: (a) no. (b) YES: shows alpha chain as assembled from 'proven' + 2 physical arguments + 'definition' (z factors R_0; assembly).

## journal/theory/2026-03-07-path-b-alpha-137-simplex-projection.md (2026-03-07)
- threads: 1, 2, 3, 4. kind: derivation + numerics (scripts cos_eff_vs_L.py, analytical_proof_prep.py, clr_dynamics_diagnostic.py; out/cos_eff_vs_L.json).
- claims: cos_eff = (d-1)/d = 2/3 from simplex projection (PROVEN, L12, L18-30). Numerics: cos_eff L=6 0.6562 (-1.57%), L=8 0.6711 (+0.67%), K_bulk L=6 1.590, L=8 1.638 (L42-45). R_0(2/pi) ~ 1/(2 sqrt e) to 0.021% (L55-67). R_0 convention discovery: paper R_0=I_1(K)/I_0(K); code R_0c(K)=I_1(2K)/I_0(2K), "the alpha formula ONLY works in paper convention; in code convention all the identities fail (211%+ gaps)" (L73-81). CLR diagnostic (L85-94): 500k-step manual CLR equilibrium: K_bulk oscillates +-0.03 around 1.48 (not 1.62) with label-based Fiedler vector; graph always disconnected (44 components, lambda_2=0); "K_bulk is protocol-dependent at finite L" - the cos_eff=2/3 derivation "works because it characterizes the GEOMETRY not the dynamics". "r is a derived quantity: r = 3 K_bulk/R_0c(K_bulk) = 5.885; code uses 5.893 (0.14%)" (L112-118). "Dimension selection: d=3 unique" (z=3 ratio >1; d=4 gives 1/alpha=156.9) (L120-140).
- status table (L96-108): cos_eff PROVEN; K_bulk = z K_BKT^2 CONJECTURE (0.2% gap at L->inf); bipartite halving PHYSICAL; exponent 1/sqrt(e) CONJECTURE; "Result alpha=1/137.032 0.003%". [status for K_bulk is CONJECTURE here vs "FOLLOWS/derived" in kbulk-follows-from-base the same day.]
- evidence: out/cos_eff_vs_L.json EXISTS and CONFIRMED: means L=6 K_bulk 1.5903 cos_eff 0.6562 (3/3 converged); L=8 K_bulk 1.6384 cos_eff 0.6711 (2/3 converged); L=10 K_bulk 1.6552 cos_eff 0.6764 (0/3 converged). out/analytical_proof_prep_L8.json EXISTS. out/cos_eff_vs_L.log EXISTS.
- note: the 03-06 reconciliation measured L=8 K_bulk = 1.597 (24 births, all converged:false); this file's L=8 = 1.638 (3 seeds); a different protocol gave 1.48 (500k steps). K_bulk at L=8 therefore ranges 1.48-1.64 across protocols in this slice.
- flags: (a) unclear: ~1240-552/864 dead bonds near the vortex ring at L=6 (n_dead 552 of 864, 64%): dead core bonds, imposed ring phase. (b) YES.

## journal/theory/2026-03-07-sqrt-e-identity-exploration.md (2026-03-07)
- threads: 1, 2. kind: numerical exploration (scripts sqrt_e_identity_exploration.py, sqrt_e_info_geometry.py, sqrt_e_debye_waller.py; out/cos_eff_vs_L.json).
- claims: R_0(2/pi)=0.303202462 vs 1/(2 sqrt e)=0.303265 (207 ppm); n_exact 0.606650 vs 1/sqrt(e) 0.606531 (-197 ppm), 2 R_0(2/pi)=0.606405 (-404 ppm) (L24-42). "n = exp(-2 eta_BKT) ... Algebraically trivial but physically meaningful" (L14). Eliminated: Villain route (R_0V = exp(-pi/4)=0.456), information geometry (Fisher-Rao geodesic 0.112 not 1/sqrt e), functional equations, saddle-point. ERROR CANCELLATION: R_0^4 underestimates alpha_bare (alpha too small by 833 ppm), (pi/4)^n overestimates (+29 ppm net) (L81-88); with 'clean' formula 1/(16 e^2)(pi/4)^{...} gap 0.08%. L-scaling table L=6,8,10 K_bulk 1.590/1.638/1.655 (+2.10% at L=10), cos_eff 0.6562/0.6711/0.6764 (+1.46%); "The gap increases L=8->L=10 instead of decreasing"; extrapolated K_bulk 1.632 (+0.67%), cos_eff 0.6697 (+0.46%); "Using extrapolated values in the alpha formula: 1/alpha = 137.59 (gap -0.40%). Significantly worse than using 16/pi^2 directly" (L90-113). Two interpretations of the exponent: exp(-2 eta) vs 2 R_0(K_BKT) (L115-131).
- flags: (a) no. (b) YES: the formula's 0.003% accuracy is partly from cancellation of -833 ppm and +29 ppm errors (as the file itself says); measured K_bulk at larger L moves away from 16/pi^2.

## journal/theory/2026-03-08-bipartite-halving-trivial-kappa-rho.md (2026-03-08)
- threads: 1, 2. kind: derivation/simplification + numerics (script curvature_rho_invariant.py).
- claims: "bipartite halving" K_bulk/K_cross = 2 "is an algebraic identity": = z K_BKT^2/(K_BKT z/pi) = pi K_BKT = 2 (L15-17). Note: this uses K_cross = z K_BKT/pi, i.e., K_cross defined through base = K_BKT/K_cross = pi/z, which was the quantity first obtained by identifying measured K_cross~0.806 as 8/pi^2 on 03-01 (see 03-01 entries); so "algebraic" depends on the earlier identification (my observation). Chain after this entry (L87-110): PROVEN: cos_eff=2/3, G_diff=1/z, base=pi/z; ALGEBRAIC: K_bulk, K_cross, base=K_BKT/K_cross; PHYSICAL ARGUMENT: n=exp(-2 eta_BKT); DEFINITION: alpha_bare=R_0(2/pi)^4; ASSEMBLY: alpha = R_0^4 (pi/4)^{1/sqrt(e)+alpha/2pi} = 1/137.032. "The only remaining unproven step is n = 1/sqrt(e)" (L32).
- kappa*rho near-invariant: info-density metric 1.6% BKT<->bulk gap (0.0611 vs 0.0601), true Fisher-Rao gap 2811%; 15 product combos searched; "Suggestive coincidence, not a fundamental invariant. Record and move on" (L81).
- flags: (a) no. (b) YES.

## journal/theory/2026-03-08-coherence-landscape-manifold.md (2026-03-08)
- threads: 2, 3, 4. kind: information-geometry synthesis (scripts coherence_landscape_explorer.py, clr_maxent_curvature.py).
- claims: CLR dK/dt = R_0(K) - 2K/r is Euclidean gradient ascent on U(K)=ln I_0(K) - K^2/r (L11-17). Curvature kappa(K) monotone decreasing: 0.997 (K=0.05), 0.649 (K_BKT), 0.512 (K_cross), 0.137 (K_bulk) (L23-30) "(CORRECTED)" - not maximal at K_BKT. Geodesic distances (L35-41). "CLR over-orders without topology": K_eq(r*=6.92)=2.724 >> K_bulk 1.621 >> K_BKT 0.637; "Topological feedback (vortex proliferation + Shannon structural protection) is what keeps the system at K_BKT" (L43-45): this is asserted, not simulated in this file (and LT-188 on 03-01 shows K_BKT unstable under the plain bipartite CLR). "alpha is topologically constrained max-entropy" U(K_eq)=0.292, U(K_BKT)=0.040, 13.8% realised (L55-66). F(K_bulk)/F(K_BKT)=0.6067 vs 1/sqrt(e) (340 ppm) (L74). "Single-bond manifold has no phase transition" (L30).
- flags: (a) no. (b) partly: asserts the CLR is held at K_BKT by topology without a run showing it.

## journal/theory/2026-03-08-formula-structure-derivation.md (2026-03-08)
- threads: 1, 2, 4. kind: derivation (script formula_structure_derivation.py).
- claims: Step 1 star graph vertex factor R_0^z "EXACT" (product of independent von Mises expectations; verified z=3..6 gap 0; L17-29); caveat "On the full diamond lattice, leaf-leaf correlations modify the vertex factor ... R_0^z defines the bare coupling" (L29). Step 2: BKT marginality dictates power-law form (L31-45). Step 3: base=pi/z PROVEN. Step 4: exponent 1/sqrt(e) PHYSICAL ARGUMENT; "Three key choices here: intensity not amplitude, eta=1/4, one e-folding" (L59-62). Step 5: QED self-consistency alpha/(2pi) "standard vacuum polarization feedback" - asserted. Decomposition: -4.773 (97.0%), -0.147 (3.0%), -0.0003 (0.006%) (L72-76). Remaining gap: why dl=1 (L96-105). "The CLR dynamics do NOT directly compute alpha" (L84-92): K=K_BKT is imposed.
- flags: (a) no. (b) YES: states plainly what is imposed (K=K_BKT, the vertex as z-bond product, one e-folding, intensity level, alpha/2pi term).

## journal/theory/2026-03-08-g-factor-from-lattice-theory.md (2026-03-08)
- threads: 1. kind: computation (script g_factor_from_lattice.py; no result JSON named, only png).
- claims: "With the alpha derivation now complete (zero conjectures, zero free parameters)" (L11): 1/alpha_lattice = 137.032051; a_e = 0.001159685538 vs measured 0.001159652181; g=2.002319371075 vs 2.002319304361 "9 matching leading characters" (L33-49). Gap in a_e 3.34e-8 (28.8 ppm) "entirely from the alpha gap" (L51-63): they feed lattice alpha into the standard QED series (Schwinger to 5th order + hadronic + EW) - i.e. the g prediction is QED with the lattice alpha, not a lattice computation of g. Replacing alpha/2pi by full a_e(alpha) in the exponent gives 1/alpha=137.031993, "goes the WRONG direction" (L69-75). Possible sources of 29 ppm gap listed (loop corrections to star vertex ~K^6/z^3, K_BKT shift 4e-6, ...), none computed (L87-95). Update 03-12 (L145-158): vertex RG flow: Z_0/Z_1=1.00330 at K_BKT; F_2 diamagnetic at all scales; "the 9-digit g-factor works through alpha universality, NOT through vertex renormalization".
- note: earlier statement (03-01 file) '0.003% accuracy' = 29 ppm; same number.
- flags: (a) no. (b) YES: the 29 ppm gap is acknowledged; 'zero conjectures' contradicts same-week entries listing n=1/sqrt(e) as unproven.

## journal/theory/2026-03-08-kbulk-maxent-derivation-attempt.md (2026-03-08)
- threads: 1, 2. kind: derivation attempt. Result NEGATIVE (L4): "max-entropy provides language, not derivation". 12 stiffness-renormalisation models solved for K_bulk with K_eff=K_BKT: best C: K_eff=K R_0^2 gives K_bulk=1.626 (+0.29%); others >3.6% (L26-32). "K R_0^2 ~ K_BKT only works for z=4. Not a universal identity" (z=3: -49%, z=5: +57%, L36-45): selection of one among 12 models by closeness; fails z-universality. Helicity route: cos_eff K R_0 = 0.675 vs K_BKT 0.637, needs chi_dia 0.039 (5.7% correction), not computed (L47-56). Bottom line: K_bulk = z K_BKT^2 "cannot be derived from the max-entropy framework alone; the derivation is GEOMETRIC" (L72-76).
- flags: (a) no. (b) YES (negative: K_bulk has no independent derivation).

## journal/theory/2026-03-08-one-efolding-gap-closed.md (2026-03-08)
- threads: 1. kind: derivation (script close_one_efolding_gap.py). Claims the "one e-folding" gap "dissolves" because n = exp(-<dtheta^2>_nn/base) uses variances directly (L17-32). "Why DW (exponential)": n=2 eta=0.5 gives 1/alpha 133.6 WRONG; exp(-2 eta) gives 137.0 CORRECT (L36-41) - the exponential is required "because alpha measures coherence". "Why intensity": amplitude 142.9 (4.25%), intensity 137.0 (L45-48); "15 candidate functions tested ... exp(-2 eta) the ONLY function giving <0.01%; next-best 360x larger gap" (L52-61). Status: "COMPLETE ... Zero conjectures. Zero free parameters. One physical input (alpha is cross-section)" (L80). Table lists "alpha is intensity -> DW = exp(-sigma^2): PHYSICAL INPUT" (L75) and "n = exp(-2 eta): DERIVED (from above)" (L76). Contradiction in-slice: 'base = pi/z' labelled PROVEN here but IDENTIFIED (need independent derivation) in 03-07 exponent file L178; and the dependence: base=pi/z is used inside n's definition n = exp(-<dtheta^2>_nn/base) which was defined to equal exp(-2 eta) at z=4.
- flags: (a) no. (b) YES: declares chain complete; the content that remains an input: intensity vs amplitude (chosen by outcome), the function form (selected among 15), alpha/2pi, R_0^z as definition.

## journal/theory/2026-03-10-d9-frame-gfactor-v2-adiabatic-ramp.md (2026-03-10) [THREAD 3/4]
- threads: 3, 4. kind: experiment write-up (script experiments/lattice_theory/scripts/d9_frame_gfactor.py v2; JSON experiments/lattice_theory/out/d9_frame_gfactor_L8.json).
- done: L=8 diamond; spontaneous D9 state 9000 growth sweeps + 4000 independence sweeps (90 min total, L152-160), frame_init random; then adiabatic B ramp (10 CLR steps dt=0.005 + checkerboard frame MC beta=50 sigma=0.02 per B increment). Channels: frozen, K_only, K_gauge. Result g_K_gauge = 2.000605, a_e 3.03e-4, ratio_to_Schwinger 0.0382 (alpha_D=4.98e-2 used as reference, Schwinger a_e=7.93e-3, L99-106). v1 had 0.49 "likely noise from poor overlap" (L21, L119).
- M_sky final 1.32, M_dressed 2.01 (target 3.71): "The spontaneous skyrmion attractor at L=8 settles near M_dressed ~2, not 3+" (L50). Growth trajectory (L52-58): M_d 2.62 at sweep 2000 (dead 391), 2.41 at 5000, 1.82 at 9000 (dead 0), "gauge confinement smooths out the frame texture that carries the topological charge. A tension between ordering and topology" (L60). 
- CONTRADICTION with 03-05 D9 entry: identity init "Failed completely: M_sky stuck at 0.22 ... the vortex winding collapsed immediately (w=0 by sweep 100)" (L29-33), and "The plan's citation 'identity init -> M_sky=3.12' was from a different context (likely seeded skyrmion, not spontaneous nucleation)" (L35). The 03-05 file listed identity-SO(3) spontaneous M_sky_indep = 3.12 and used it as evidence of an attractor. This entry also reports that in the spontaneous protocol the vortex winding was a monitored quantity that can collapse (w=0 by sweep 100).
- dead-bond problem (L133-150): hard pruning K[dead]=0 permanently when K<1e-6; "overrides the CLR's natural death/revival dynamics. EXP-LT-174 showed 98-100% dead bond revival when conditions change".
- evidence: JSON EXISTS (both experiments/lattice_theory/out/d9_frame_gfactor_L8.json and out/d9_frame_gfactor_L8.json): M_sky_final 1.3160, M_dressed_final 2.0091 CONFIRMED (the file may have been rewritten by later v3 runs; g field in JSON reads 2.0 at top-level key).
- flags: (a) PARTLY NO: spontaneous skyrmion value at L=8 ~1.3 (sub-noise-scale per other entries) and identity-init winding collapsed; ordering reduced topological charge. (b) no.

## journal/theory/2026-03-10-soft-pruning-delta-function-breakthrough.md (2026-03-10)
- threads: 2 (death threshold 4/r vs K_BKT). kind: experiment (d9_frame_gfactor.py v3: soft pruning).
- claims: external review (Gemini) diagnosed Heaviside at elig=0; replaced by sigmoid K = K_0 max(0,elig) sigma((elig - 4/r)/T_soft), T_soft = 0.00126 "CLR Langevin fluctuation temperature (LT-149), making the computation parameter-free" (L18-20). Result: hard 0.038 -> soft 0.403 of Schwinger (10.9x), "0.403 is a LOWER BOUND - noisy tracking degrades the linear fit" (L26-38); overlap dips to 0.29-0.34. E_total channel initial ratio 112.6 "broken" (dimensional inconsistency, L40-44). "death threshold 4/r = 0.667 is near K_BKT = 0.636" (L48). A free-parameter sweep T_soft planned (L52). A tuned smoothing parameter raising a ratio from 3.8% to 40% with 0.29-0.34 overlap points; no multi-seed (L50-55).
- evidence: logs experiments/lattice_theory/out/d9_gfactor_soft_etotal_L8.log EXISTS (not opened).
- flags: (a) no. (b) no.

## journal/theory/2026-03-11-vD-no-go-theorem.md (2026-03-11)
- threads: 3. kind: derivation + numeric check (script vD_eff_measurement.py; state experiments/lattice_theory/out/d9_state_L8_s42.npz).
- claims: for direction-dependent hopping weights w_j on the 3-diamond, |grad f_eff|^2 = (1/4) sum w_j^2 at any zero, hence v_D^2 = sum w_j^2/12 >= 1/3 and 1 - 3 v_D^2 = -Var(w)/4 <= 0: "Any K-field anisotropy pushes v_D^2 ABOVE 1/3, making the system MORE DIAMAGNETIC (g<2). The mean-field Bloch analysis CANNOT produce g>2" (L44-51). D9 state L=8: <K_j> per direction 7.1941/7.2038/7.2265/7.1701; |grad f|^2=1.000008 vs analytic 1.00000790 (L55-66). "Direct diagonalization appeared to give v_D^2_eff=0.286, 1-3v_D^2=+0.143 (paramagnetic!) But this was an artifact: uniform-K Hamiltonian has exact zero modes" (L70-80). Update 03-12: vertex RG flow also anti-Schwinger (Z_0/Z_1=1.0033, c_BKT=0 at K=2/pi) (L139-154): "The g-factor works through alpha universality, not vertex physics."
- in-slice tension: the earlier Feb entries LT-103/105/165/166 reported g>2 (v_D^2=0.275, 0.127...) from vortex-dressed living lattices with dead bonds; this theorem is for non-vortex mean-field weights and an artifact of the comparison of eigenvalue indices at near-zero modes is flagged for a similar number (0.286 vs LT-103's 0.275 is close, not identical).
- flags: (a) no. (b) indirectly: g-2 vertex program closes negative; g enters only through alpha.

## journal/theory/2026-03-12-alpha-analytical-corrections.md (2026-03-12)
- threads: 1 (key), 2. kind: analysis (script alpha_analytical_corrections.py), status COMPLETE - informative negative.
- claims: The formula's 29 ppm gap (1/alpha 137.032 vs CODATA 137.036). Three corrections computed: anharmonic DW (von Mises kurtosis -0.591) dn: delta(1/alpha) = -0.123 (WRONG direction); lattice-smoothed -0.007; hexagonal loops (12 hex loops/vertex, K_eff = K + dK, dK ~ 0.016) -11.9; higher-order KT (K_c=(2/pi)(1+2 pi^2 y0^2...)) -92.9 (range -136 to -0.06); target +0.004 (L18-24). "This is a structurally protected gap. Every perturbative correction pushes 1/alpha DOWNWARD" (L16). Sensitivity: needs dR_0 = -7.2 ppm, dK_BKT = -7.9 ppm, d base = -47 ppm or d n = +197 ppm (L28-35). Alternative exponents: R_0^2 gives 121.02, exp(-1/4) 142.85, 1-R_0^2 147.38; required n=0.606650 is 0.020% above 1/sqrt(e) (L74-84). Context line L10: "The MC plaquette study (EXP-PLAQ, 2026-03-12) showed that naively replacing star-graph V with MC V_MC gives O(1) corrections - the formula uses analytical Bessel objects". Gaussian vertex correction V_lattice/V_star ~ 0.55 (45% effect) "absorbed by base^n" (L59) - i.e. the exponent factor is credited with absorbing 45%-110% corrections to the vertex, stated without a computation here. Conclusion: "report 1/alpha = 137.032(4) ... suggests this IS the formula's answer" (L97).
- flags: (a) no. (b) YES: the numbers show lattice-level corrections to the vertex are O(1) and are 'absorbed' by the base^n factor; the formula's accuracy rests on the assembled form, not a perturbative expansion.

## journal/theory/2026-03-12-diamond-greens-function-3d.md (2026-03-12)
- threads: 1. kind: numerical (script diamond_greens_function_3d.py; 250M MC samples + quadrature). G_AA(0,0) = 0.4478+-0.0004. Conclusion: "G(0,0) is irrelevant to K_BKT; 3D lattice enters ONLY through z=4"; "K = 2/pi is the 2D BKT fixed point, not a 3D quantity" (L14-34). All candidate corrections wrong direction or inapplicable (L61-72). 29 ppm gap "structurally protected ... intrinsic answer of 'diamond XY at BKT'" (L76). Table of lattice Green's functions (L52-58). G_AB direct MC fails (sign problem, L44-48).
- note: this admits the 3D diamond physics does not determine K_BKT in the formula; the K_BKT used is the 2D one. flags (a) no (b) YES (negative: K_BKT=2/pi is imported from 2D, nothing computed on the 3D lattice determines it).

## journal/theory/2026-03-12-plaquette-correction-mc.md (2026-03-12) [ALPHA / THREAD 2: MC at K_BKT]
- threads: 1, 2. kind: experiment (EXP-PLAQ; script experiments/lattice_theory/scripts/plaquette_correction_alpha.py EXISTS). Status COMPLETED - INFORMATIVE NEGATIVE.
- done: Metropolis + overrelaxation MC of the XY model on the 3D diamond lattice at K = K_BKT = 2/pi, L=4,6,8,10,12 (N=128..3456), 3 seeds per L, 10k thermalisation + 50k measurement sweeps, a+b/L^p extrapolation (L18-24). Fixed uniform K (this is plain equilibrium MC, no adaptation).
- results (L33-49): R_0_MC (L->inf) = 0.3222 vs star-graph 0.3032 (ratio 1.063); V_MC = <prod cos> = 1.61e-2 vs R_0^4 = 8.45e-3 (ratio 1.90); sigma^2 = 2.052 vs 0.500 (ratio 4.10); |m| -> 0 as L grows (0.265, 0.147, 0.095, 0.068, 0.051). "K=2/pi is in the DISORDERED phase of the 3D diamond XY model ... 3D XY critical point on diamond (z=4) is around K_c ~ 0.68" (L51-55). Substituting V_MC in the alpha formula: 1/alpha = 72.1 ("completely wrong", L59-61).
- reading: "The alpha formula does NOT use thermodynamic averages ... works precisely because it uses the star graph (independent bond) approximation, not the lattice average" (L65-86): i.e., the formula's inputs (R_0 = single isolated bond Bessel ratio, z=4 power from independent bonds, BKT exponent from universality) are not what the lattice does at K_BKT; they are the 2D BKT value of K applied to isolated bonds. Analytic estimate dV/V ~0.10 vs MC 0.90 (9x) (L105-107).
- evidence: this script EXISTS; result JSON not named (no pointer to output file). Not independently confirmed.
- flags: (a) no. (b) YES (negative): the lattice measured vertex differs from R_0^z by 90%; the formula is for a star graph, not the simulated lattice. Also the first time in slice that a simulation at K_BKT on the actual lattice is reported to be disordered (sigma^2=2.05).

## journal/theory/2026-03-12-vacuum-polarization-alpha-gap.md (2026-03-12) [ALPHA: first VP step]
- threads: 1. kind: analysis (script alpha_vacuum_polarization.py EXISTS). Status "PROMISING - first mechanism with correct direction and O(1) magnitude".
- claims: add one-loop QED vacuum polarization from lattice scale Q = 2/sqrt3 m_e to Q=0: Delta(1/alpha) = F(4/3)/(3 pi) = +0.0249 vs gap needed +0.00395 -> overshoot 6.31, "fraction needed 15.9%" (L21-31). "Target Q/m_e = 0.436" would give 100% of the gap, "effective scale lambda_eff = 2.30 lambda_C ~ 2.65 lattice spacings" (L58-70): the scale that closes the gap is obtained by solving for it (my reading of table: target row is the scale at which Delta = gap). Two interpretations: BKT absorbs 84% of the running, or formula gives alpha at an intermediate scale Q_eff ~0.44 m_e (L74-86). Open: "What determines the 15.9% fraction?" (L90). Q_lat = 2/sqrt3 m_e (i.e. lattice spacing h = (sqrt3/2) Compton wavelength) is an input not derived in this file.
- flags: (a) no. (b) YES: introduces a physical scale/input (lattice spacing relative to electron Compton wavelength) and an unexplained 15.9% absorbed fraction.

## journal/theory/2026-03-12-vertex-rg-flow-bkt-critical-point.md (2026-03-12)
- threads: 1, 2. kind: experiment (vertex_rg_flow.py; out experiments/lattice_theory/scripts/out/vertex_rg_flow_results.json and ../vertex_rg_flow_run.log named L206-207; CL/out/vertex_rg_flow_results.json, vertex_rg_flow_run.log EXIST).
- claims: three-channel vertex at K=1 and K=K_BKT: Z_0=1.00141459, Z_1=0.99811856, Z_0/Z_1=1.00330 at K_BKT (L47-50); F_2^Full/F_2^C = -3.0000 (contraction identity, exact); F_2 diamagnetic at all momentum shells (L63-66); Z_0/Z_1 monotonically decreasing with K (L77-89); c_BKT = pi K_BKT/2 - 1 = 0.000 exactly (the BKT flow coefficient vanishes at K_BKT=2/pi, "propagator does not run", L93-107). Verdict: "BKT does NOT flow vertex toward QED". "Why alpha->QED works: lattice -> alpha -> standard QED series -> a_e -> g; the QED series is UNIVERSAL ... The UV vertex structure is IRRELEVANT" (L119-137). Also: "Three independent calculations established that the bare lattice vertex gives F_2 < 0" (1-loop drho/dB zero by time reversal; K-fluctuation self-energy zero; v_D no-go) (L12-21).
- c_BKT=0 is by construction (K_BKT defined as fixed point of the recursion), so "propagator does not run at K_BKT" is a statement about the recursion not about the lattice.
- flags: (a) no. (b) YES: states g-2 is not computed by the lattice; only alpha enters.

## journal/theory/2026-03-13-crossover-scale-discovery.md (2026-03-13) [ALPHA: VP matching scale]
- threads: 1 (key). kind: derivation claim + script (alpha_crossover_scale.py EXISTS). Status "BREAKTHROUGH - 0.005 ppm residual, 10.9 g-factor digits, zero free parameters" (L5).
- formula: Q_match = Q_lat exp(-(1-(z-1)R_0^z)) with Q_lat = 2/sqrt3 m_e; with l = 1 - 3R_0^4 = 0.9747: 1/alpha = 137.032051 + VP = 137.036000 vs CODATA 137.035999 (L10-17, L21-31). VP at l=1: 137.035808 (+1.4 ppm). Derivation chain (L74-87) has no free parameters "by construction".
- how l was found (script, read): `l_exact = brentq(lambda l: inv_alpha_with_VP(l) - INV_ALPHA_CODATA, 0.5, 2.0)` then `c_exact = (1 - l_exact)/V_star` = 2.989 = 0.9964 x (z-1) (script L166-178; journal L46-50). I.e., the matching scale was solved from CODATA first (c = 2.989) and then identified with the integer z-1 = 3 (which gives -0.005 ppm residual). Sensitivity table: c=2.95 -> +0.019 ppm, 3.0 -> -0.005 ppm, 3.05 -> -0.029 ppm (L91-100). "(z-1) exit channels per vertex" explanation is a physical interpretation, no calculation (L33-42). Self-consistent 2-loop residual -0.047 ppm (L52-54). g: 2.002319304340 vs measured 2.002319304363 (2.3e-11, L60-68). "No fitting, no adjustable parameters, no numerical coincidences" (L117) - sits against the brentq line above and against the "approximately 0.9964" ratio.
- inputs not derived: Q_lat = 2/sqrt3 m_e (lattice spacing set to (sqrt3/2) Compton wavelength; cut-off of VP integral at lattice scale), the one-loop VP formula, assumption that the BKT dressing ends at l = 1-3V. 
- evidence: no result JSON named; script prints. Not confirmed numerically here (no simulation run).
- flags: (a) no. (b) YES: key; the final 0.005 ppm closes with a scale back-solved from CODATA then matched to z-1.

## journal/theory/2026-03-13-double-plaquette-master-equation.md (2026-03-13) [ALPHA: "master equation"]
- threads: 1. kind: derivation/numerics (script double_plaquette_lce.py EXISTS?? name only; status "DERIVED (binomial resummation); OPEN (exact c_exact gap)").
- master equation (L10): 1/alpha = 1/alpha_BKT + F(Q_match^2/m_e^2)/(3 pi); l = (1-V)^(z-1) = (1-R_0^4)^3 = 0.97486 (L19, L41); Q_match = Q_lat e^{-l} = 0.436 m_e; F = 0.03715; result 1/alpha = 137.035998 (+0.005 ppm) (L14-25). c expands as binomial: c = 3 - 3V + V^2 (L29-39), "terminates at n = z-1" (L39). Convergence terms c1 V 2.535e-2, c2 V^2 2.143e-4, c3 V^3 6.037e-7 (L76-80). "c_binomial=2.9747, but c_exact (from CODATA) = 2.9859. gap dc=0.0112 NOT explained" (L84-86) - the same quantity c_exact was given as 2.989 (crossover journal L46-50) and 2.9891 (plaquette-linked-cluster L28); three values in the slice for one back-solved number. Justification for l=(1-V)^(z-1): "(1-V) = probability of incoherent passage through one exit bond" (L45-48) - interpretive. Table: diamond has 12 hexagons/vertex, C(12,2)=66 pairs, type 0/1/2 shared bonds 12/36/18 (L52-61) - "exit-bond union per pair 3.091 of 4" listed but not used.
- zero free parameters claimed (L112) "Only inputs: pi, e, Bessel functions, z=4" - Q_lat=2/sqrt3 m_e (table row L21) is an additional input.
- flags: (a) no. (b) YES: the crossover exponent form is chosen among models after seeing c_exact; the binomial form does not reproduce c_exact (0.5% apart), residual +0.005 ppm is attributed to unknown.

## journal/theory/2026-03-13-lorentz-violation-bounds.md (2026-03-13)
- threads: 2 (BKT protection argument). kind: constraint analysis (script lorentz_violation_bounds.py; plot experiments/lattice_theory/out/lorentz_violation_bounds.png).
- claims: "electron mass derivation (2026-03-12) established h = sqrt(3)/2 lambda_C = 334 fm as the physical lattice spacing" (L11) - not in my slice (pointer). Naive tight-binding diamond dispersion subluminal with c_2 [100]=-0.0278, [110]=-0.0556, [111]=-0.0648 (L36-45); EXCLUDED by 10^14.4 vs LHAASO (E_QG,2 > 7.3e11 GeV) (L47-56). Resolution asserted: photon is a K-field fluctuation at BKT critical point, "Correlation length xi -> infinity (exactly)", "K-propagator G_K(q) = K_BKT/q^2 with no lattice corrections", non-perturbative suppression exp(-S_vortex), S ~ 2 ln(L/h) ~180 (L58-72). Open: "Formal proof of gauge-sector protection ... needs rigorous demonstration" (L93).
- note: same day's EXP-PLAQ (3D diamond XY MC at K=2/pi) found the lattice DISORDERED (sigma^2 2.05, |m|->0), not critical. The BKT-protection argument assumes criticality at K_BKT on the 3D lattice. In-slice tension, not addressed.
- flags: (a) no. (b) yes/indirect: h = (sqrt3/2) lambda_C is an input of the VP matching (Q_lat = 2/sqrt3 m_e).

## journal/theory/2026-03-13-muon-g2-from-lattice.md (2026-03-13)
- threads: 1 (consumes alpha). kind: computation (muon_g2_from_lattice.py). Lattice alpha 137.036000 -> a_mu(QED) shift -0.61e-11 vs experimental uncertainty 14.5e-11; "invisible" (L61-92); the comparison with WP25 -0.6 sigma. "Our lattice theory has nothing to prove or disprove in the muon sector" (L136). flags (a) no (b) no new alpha content, uses the 03-13 alpha.

## journal/theory/2026-03-13-plaquette-linked-cluster.md (2026-03-13) [ALPHA: model D]
- threads: 1. kind: model comparison (script plaquette_linked_cluster.py). Status "BREAKTHROUGH - 0.007 ppm residual, model D" (L6).
- Diamond combinatorics (exact): 12 hexagons per vertex, 6 plaquettes per bond, 6 coupled bond pairs per vertex, 2 plaquettes per pair, 66 double-plaquette clusters (L18-27).
- Six candidate formulas for delta_c tested against exact: A 1.103 (res +0.517 ppm), B 6R_0^4 0.0507 (+0.019), C 0.1014 (+0.043), D (z-1)(z-2)/2 R_0^4 = 3 R_0^4 = 0.0254 (+0.007), E 0.276 (+0.126), F 0.368 (+0.170); "Exact (from CODATA) delta_c = 0.0109, c = 2.989" (L33-41). Chosen: model D, residual +0.007 ppm (L43-51). "exact c = 2.9891 sits between model D (2.975) and tree (3.000)" (L88). g = 2.002319304368 vs measured ...363 (11.6 digits) (L63-64). Open: "Why model D?" and next order "too large" (L82-85). Note the model D result (c = 2.975, residual +0.007) vs c_exact 2.989 (target) is farther from the target than c = 3 (residual -0.005 ppm) in absolute terms of c (|0.014| vs |0.011|), though ppm residual is quoted both ways; the text says plaquette correction "IMPROVES g from 10.9 to 11.6 digits" (L63) while residual magnitude goes 0.005 -> 0.007 ppm (my observation of the table L59-60).
- flags: (a) no. (b) YES: model selected from six by closeness to a CODATA-derived number; no derivation of why D.

## journal/theory/2026-03-13-running-alpha-curve.md (2026-03-13)
- threads: 1. kind: computation (running_alpha_curve.py; figures only). Claims alpha is "BOUNDED by BKT physics above Q_match, eliminating the Landau pole" (L11, L26-34): Q>Q_match alpha = alpha_BKT = 1/137.032 flat. Table L38-41: lattice at Q=M_Z "137.032 (BKT)" vs one-loop QED 127.74 vs LEP ~128.9, with the text "The lattice does NOT predict the high-Q running" (L43). VP decomposition at M_Z sums to 9.29 (electron 2.39, muon 1.26, tau 0.66, u 2.78, d 0.64, s 0.43, c 0.97, b 0.16, t 0.01) (L47-59). Q_match = 0.223 MeV = 0.436 m_e (L20). Observation: a flat 137.032 above Q_match is a statement that disagrees with measured running to 128.9 at M_Z; the file notes only that "the lattice does not predict" high-Q running. flags (a) no (b) yes (same chain; "zero free parameters" restated).

## journal/theory/2026-03-13-triangular-kcross-mc.md (2026-03-13)
- threads: 2, 4 (K_cross test). kind: experiment (EXP-TRI-KCROSS; script experiments/lattice_theory/scripts/triangular_kcross_mc.py; output experiments/lattice_theory/out/triangular_kcross_mc.json named). Status INFORMATIVE NEGATIVE.
- done: 2D triangular XY MC, z=6, PBC, L=8,12,16, K 0.2-1.2 (40 pts), 2000 thermalisation sweeps, 1000 samples/K, Metropolis+overrelaxation (L20-25); fixed K. Aim: test K_cross = N_sub K_BKT^2 (diamond 8/pi^2=0.8106, triangular 4/pi^2=0.4053; the "testable prediction" of LT-189).
- results: chi peak K_peak 0.456/0.508/0.508 for L=8/12/16 (chi_peak 1.68/3.42/5.01), "below K_BKT_bare(tri)=0.699" (L31-37). <cos dtheta>_MC at K=0.70: 0.71 vs R_0(0.70)=0.330 (ratio ~2.15) (L41-48). da1 proxy "pure noise", "In equilibrium XY model <sin dtheta>=0 by symmetry. The CLR da1 observable ... requires the K-field to be dynamical" (L52-56). Bessel identities R_0^2 = K_BKT^2 solved at K=1.676 (L58-60) "no physical connection". Conclusion: "A standard XY model MC with fixed K cannot test K_cross" (L69); the N_sub hypothesis is NOT tested; requires CLR on triangular lattice (not done) (L92-100). K_BKT universal (2/pi) vs bare (square 1.120, triangular 0.699) (L79-90).
- evidence: JSON named, not confirmed here (path experiments/lattice_theory/out/... not present at CL? not checked).
- flags: (a) no. (b) YES (negative): the only proposed test of the sublattice-doubling derivation of K_cross was inconclusive; K_cross=2 K_BKT^2 remains an identification.

## journal/theory/2026-03-13-two-loop-vp-1ppm-limit.md (2026-03-13)
- threads: 1. kind: computation (alpha_vp_two_loop.py). Status "1.35 ppm residual is the limit of perturbative VP at e-folding scale" (L5). Table L17-23: one-loop VP at Q_lat/e leaves +1.39 ppm; two-loop +0.000007 (0.048 ppm); self-consistent 2-loop +1.35 ppm (95.3% gap closure, L77). "The exact scale that reproduces CODATA requires l_exact=0.9756 (vs l=1) ... matching scale needs to be 2.5% HIGHER ... delta l/(alpha/2 pi) ~ -21 does not correspond to any obvious structural constant" (L47-56). Interpretations (RG curvature, non-universal factors, higher-order DW) none computed (L58-66). This is the state a few hours before the crossover-scale entry's l = 1-3R_0^4; the file is dated the same day; see ordering: two-loop (1.35 ppm) -> crossover scale (0.005 ppm) -> plaquette (0.007) -> master (0.005, binomial) -> two-vertex (1.5 ppb).
- flags (a) no (b) yes.

## journal/theory/2026-03-13-two-vertex-lce-gap-closure.md (2026-03-13) [ALPHA: latest in slice order]
- threads: 1 (key). kind: model/derivation claim (script two_vertex_lce.py). Status "GAP CLOSED - 1.5 ppb residual (within CODATA +-80 ppb)" (L6): 1/alpha = 137.03599899 (-1.5 ppb), g = 2.002319304355 (L10-14). Layer 1: c_1 = (1-(1-V)^3)/V = 2.9747 (l_1 = 0.97486; 1/alpha 137.035998267, -6.9 ppb). Layer 2: dumbbell Markov chain transparency p = (1-V)(z-2)/(z-2+V) = 0.9874; full dumbbell c_dumb = 4.425 "OVERSHOOTS by 130x" (L33); "the key insight is the LCE embedding weight: only a fraction R_0^2/(z(z-1)) of exit paths connect" (L34); delta c_2vtx = 1.450 x 0.00766 = 0.0111 (L36-38). 
- discovery process (L72-78): "Wrote two_vertex_lce.py with 10 models (A-J) for the correction; full dumbbell overshoots 130x: c = 4.425 vs needed 2.986; Only k_eff/3 = 0.0077 of exits need dressing -> ratio ~ R_0^2/12; formula matches CODATA to 1.5 ppb." i.e., the weight was identified from the required value (c needed 2.986) among 10 candidate models. Claim "Zero free parameters. Only inputs: pi, e, Bessel functions, z=4" (L14, L99) - omitting Q_lat = 2/sqrt3 m_e and the one-loop VP. The residual 1.5 ppb is stated to be 50x smaller than the CODATA uncertainty (L70), i.e. beyond what can falsify it.
- flags: (a) no. (b) YES: the final alpha agreement is reached by constructing a correction factor to the matching scale from the target; the file records this process.

## journal/theory/2026-03-13-vp-efold-matching-breakthrough.md (2026-03-13) [ALPHA: first VP-matching step, earliest of the 03-13 series by content]
- threads: 1. kind: computation (alpha_vp_efold_match.py). Status "BREAKTHROUGH - 95.2% gap closure, zero free parameters" (L6).
- claims: 1/alpha_phys = 137.032051 + F(4/(3e^2))/(3 pi) = 137.035808 (+1.4 ppm), with matching scale Q_BKT = Q_lat/e, Q_lat = (2/sqrt3) m_e c (L24-52). "The one-e-folding matching is not ad hoc: it comes from the same Debye-Waller structure that determines n = 1/sqrt(e)" (L66) - asserted. Cross-check table of candidate scales (L68-80): Q_lat R_0 +10.1 ppm, Q_lat/pi +8.2, Q_lat/e +1.4, Q_exact(numerical) 0.436 -> 0, Q_lat/sqrt e -43.4, m_e -111.6, Q_lat -152.9: "The e-folding scale is by far the closest natural candidate. Q_exact/Q_BKT = 1.026". I.e. a list of candidate scales was scanned against the target and 1/e picked as closest. Source of Q_lat: not derived here; remaining 1.4 ppm list includes "if h differs slightly from (sqrt3/2) lambda_C" (L88). Table "PROVEN" for z=4, K=2/pi, R_0, base=pi/z, n=1/sqrt e, alpha/2pi (L96-103) - n and base elsewhere labelled argued/identified (see 03-07).
- flags: (a) no. (b) YES.

## journal/theory/2026-03-16-bench-simulation-predictions.md (2026-03-16)
- threads: 2 (claims K_bulk -> 16/pi^2 bench), none else. kind: simulation + unit conversion (bench_sim_1..4, bench_calc_1; data out/bench_sim_1_tensor_greens_function.json, out/bench_calc_1_unit_conversion.json named). Composite graviton: L=8, I_theta=20, Q=7.1, frozen K + adiabatic slave K metric, 10 seeds, T=200 (L18): G(r) ~ 0.088 r^-1.91 (R^2 0.91), "NO mass gap", scalar/tensor 1e-29; tidal force from lattice strain gives ~1e7 N "absurd"; "lattice metric is NOT the physical spacetime metric"; "Physical force prediction NOT POSSIBLE without G_eff" (L61-176). ~20% of BKT configurations "transport-dead (vortex blocking)" (L139). Bench would measure K_bulk -> 16/pi^2 electrically (L157-158). flags (a) no (b) no.

## journal/theory/2026-03-16-critical-nudge-hypothesis.md (2026-03-16)
- threads: 2. kind: hypothesis (script bench_calc_critical_nudge.py; data out/bench_calc_critical_nudge.json). Status HYPOTHESIS. Claim: "The vacuum sits at K = K_BKT. This is not an assumption - it's a proven consequence of the alpha derivation" (L14-15), with xi = exp(pi/(2 sqrt(dK))) ~ 1e27 lattice units at dK/K=1e-3 (L37-45); energy needed 0.6 fJ vs 1600 EJ brute force; force table by an unknown coupling eta_coupling from 1e-3 to 1e-38 (L50-66); "The single unknown: eta_coupling" "cannot be computed from first principles ... CAN be measured" (L72-85). Honest assessment lists "The lattice theory correctly describes the physical vacuum (proven for alpha)" as step 1 (L109-110). Note vs same-week EXP-PLAQ: MC on the 3D diamond at K_BKT is disordered; the claim of proof is of the alpha formula's consistency, not of lattice criticality. flags (a) no (b) no new alpha content; but the claim "proven" is recorded.

## journal/theory/2026-03-16-exp-token-marginality.md (2026-03-16)
- threads: 3, 4 (analogy). kind: plan/implementation note (status "IMPLEMENTED, awaiting validation run"; HYPOTHESIS). Applies LT-105's threshold cos(dtheta) < 4/r to token embeddings: "At r_BKT ~4.18, only bonds within ~17 degrees of perfect alignment sustain coupling; ~31% of bonds are irreducibly blocked due to vortex core topology" (L14-18) [the 31% figure; LT-105 itself gave "kills 48% of bonds" at r_BKT, L19 of that file - two different percentages for the same quantity in this slice]. Predicted blocked fraction table 50%/35%/20% for r_eff 4.2/5/8 (L72-76). No run reported. flags (a) no (b) no.

## journal/theory/2026-03-16-geff-and-virtual-bench.md (2026-03-16)
- threads: 2 (K_slave at L=2), 4 (no BKT constraint without vortices). kind: calc + sim (bench_calc_geff.py, bench_sim_6_virtual_bench.py; data out/bench_calc_geff.json, out/bench_sim_6_virtual_bench.json named).
- results: G_eff not predicted: gap 10^43.6 vs alpha_G=1.752e-45; alpha^21 = 1.339e-45 "closest power-of-alpha match", 21 = z^2+z+1, prefactor 1.308 (L38-50) "may be numerology or a genuine clue". Virtual bench L=2 (N=16, 32 bonds), K_frozen = K_BKT: tensor gain 1.28 (expected 8), "K_slave equilibrium K_mean = 2.10 (30% above K_bulk=1.62)"; "Without vortices the BKT constraint K_eff=K_BKT does not operate. Unconstrained CLR overshoots BKT (Thm 5 part i)" (L100-115). flags (a) no (b) no (tangent).

## journal/theory/2026-03-16-geff-hierarchy-derivation.md (2026-03-16)
- threads: 1 (alpha used as input). kind: derivation claim (scripts geff_hierarchy_explorer.py, geff_walk_counting.py, geff_prefactor_derivation.py). Status "STRONG MATCH (0.15% residual, zero free parameters)" (L3).
- claim: alpha_G = (4/pi)(1+z alpha) alpha^(z^2+z+1) = 1.7544e-45 vs 1.7518e-45 (0.15%), m_P/m_e within 0.075% (L11-23). Exponent 21 from walks of length <=2 (L27-41); "(4/pi)" = 1/base (L43-47); "(1+z alpha)" "perturbative derivation" (L49-55). An alternative found by exhaustive product search: alpha_G = (z/R_0) cos_eff^2 n_DW^d alpha^21, residual 0.011% (L72-78, L111-120) - exponents -3..3 scanned over pi, 2, R_0, K_BKT, cos_eff, n_DW; c_2 needed -29 to close the 0.15% (L107). "NOT numerology" assessment (L159-164) but "Remaining weakness: no proof that walk count equals alpha exponent" (L164). Uses the physical alpha (1/137.036) as input to the power 21.
- flags: (a) no. (b) indirect: this treats alpha as already derived and builds on it; the same method (search + identify) is used.

## journal/theory/2026-03-16-graviton-fine-characterization.md (2026-03-16)
- threads: 2, 3 (vortex blocking), kind: experiment (metric_tensor_wave_hamiltonian.py; data out/metric_tensor_wave_hamiltonian_L8.json; experiments/lattice_theory/scripts/out/metric_tensor_wave_hamiltonian_L8.json EXISTS). L=8 diamond, K_BKT=2/pi, r=5.893, second-order phase dynamics; I_theta scan 12-30, 5 seeds, T=80. Tensor travels at ~22% of spin-wave speed; "20% of thermal configurations are transport-dead (vortex blocking)" (L174); seed 76 gives D_tensor=0 at all I_theta (L63-68). K-field time constant tau_K ~7 (stability eigenvalue -0.14) vs spin-wave period 18 (L198-206). Peripheral to the four threads. flags (a) no (b) no.

## journal/theory/2026-03-16-inertial-k-wave-propagation.md (2026-03-16)
- threads: 2, 4. kind: experiment (k_lattice_wave.py, inertial_k_wave_propagation.py; data out/k_lattice_wave_direct_L8.json, ..._phase_mediated_L8.json both EXIST under experiments/lattice_theory/scripts/out/). Records "three negative results from the RG cascade experiments (xi_K shrinks under coarse-graining, r_eff flows away from criticality, no vortex-mediated K-correlations)" (L10-12). Conclusion: "The Kuramoto phase field does NOT provide sigma^2 for K-wave propagation" (L140); graviton may be a phase mode. flags (a) no (b) no.

## journal/theory/2026-03-16-metric-tensor-wave-hamiltonian-results.md (2026-03-16)
- threads: 2, 3 (keyword). kind: experiment (metric_tensor_wave_hamiltonian.py): L=8 diamond (N=1024, 2048 bonds), K_BKT, r_clr=5.893; first-order Kuramoto traps tensor (D_t/D_p=0.003); second-order Hamiltonian XY (I_theta scan 0.1..100) gives D_t/D_p 0.751 at I_theta=20 (Q=7.1), 3 seeds ranging 0.03-1.38 (L88-90), "BKT thermal phase landscape (particularly vortex positions) strongly affects tensor transport". flags (a) no (b) no.

## journal/theory/2026-03-16-rg-coupled-theta-k.md (2026-03-16)
- threads: 2, 4. kind: experiment (script experiments/lattice_theory/scripts/rg_coupled_theta_k.py; out experiments/lattice_theory/scripts/out/rg_coupled_theta_k.json EXISTS, rg_coupled_theta_k_v2.log EXISTS). Verdict "HONEST NULL" (L~70): fine L=8 (1024 sites) -> coarse L=4 by 2x2x2 block-averaging with NO CLR re-equilibration; 6 seeds; K_bulk 1.21+-0.02 -> 0.72+-0.03; xi_half ratio 1.29+-0.33 (1 sigma above 1); var_K ratio 0.199 vs 0.0625 uncorrelated. K-field at CLR equilibrium is bimodal (alive K~1.2, dead K~0); K slaved to local cos(dtheta), no global phase coupling. flags (a) no (b) no.

## journal/theory/2026-03-16-rg-r-eff-flow.md (2026-03-16)
- threads: 2, 4. kind: experiment (RG r_eff flow; L=8, 7 RG levels, 4 seeds 42,1042,2042,3042; fixed r=5.893 (Mode A) and flowing r (Mode B)). Inversion r_eff = 2K*/(cos R_0(K*)). Mode A: r_eff always > r_input, mean ratio 3.95 (11.5, 22.2, 17.5, 26.2, 27.1, 41.4, 17.1 across levels); Mode B: r_eff diverges exponentially 5.89 -> 11.5 -> 20.8 -> 28.9 -> 48.3 -> 61.0 -> 83.8 -> 88.6 (L~50-65). "Direction of flow: AWAY from criticality ... opposite of what the graviton scenario requires" (L~85). Notes r_c = 4/cos_eff ~ 6.0; "r_clr/r_c = 0.982, already very close to criticality" (L~14-17): the code r is close to the threshold at which K_bulk -> 0. Self-tuning toward criticality under RG: NOT observed (flows away). flags (a) no (b) no.

## journal/theory/2026-03-16-rg-vortex-k-correlator.md (2026-03-16)
- threads: 2, 3, 4 (key negative). kind: experiment (script experiments/lattice_theory/scripts/rg_vortex_k_correlator.py). L=8 3D diamond (N=1024, 2048 bonds); XY Metropolis thermalisation at K = 0.8276, 0.6366 (K_BKT), 0.4456; Shannon CLR r=5.893 (60k steps, "CLR equilibration did NOT converge in any run"); 5 seeds per temperature. Vortex bonds = bonds with cos(dtheta)<-0.5: 173+-24 (8.4%) below BKT, 345+-6 (16.9%) at BKT, 445+-20 (21.7%) above; dead bonds ~350 / ~570 / ~620 of 2048 (L~55-68). K_bulk 0.965 / 0.771 / 0.818. Hypothesis "vortex cores K=0 -> power-law K correlator" not supported: G_all xi ~0.56-0.70, B/A ~0; the script's automated verdict "POSITIVE" was "spurious" (driven by one seed's failed fit; flat bulk-bulk correlator is an offset from the bimodal K distribution) (L~98-112). flags: (a) no direct; records that CLR with fixed thermal phases kills K at vortex bonds (core bonds die, thread 4). (b) no.

## journal/theory/2026-03-16-sim5-repulsive-branch.md (2026-03-16)
- threads: 2. kind: simulation (bench_sim_5_repulsive_branch.py; data out/bench_sim_5_repulsive_branch.json named). L=8 diamond; K swept 0.3-1.2; Metropolis 2000 sweeps per K; frozen K; 3 seeds, T=100; tensor response at r=3: 0.192 (K=0.30) ... 0.141 at K_BKT ... 0.015 (K=1.2); "Ordered/disordered ratio 0.29: disordered has 3.4x MORE signal"; power-law exponents ~0, xi -> infinity at all K (no mass gap detected) (L~25-40). No transition signature at K_BKT in this observable. flags (a) no (b) no.

## journal/theory/2026-03-17-bench-master-audit.md (2026-03-17)
- threads: 2 (vacuum at K_BKT as premise). kind: review/audit of 29 bench scripts, 19 output files. Resolves force predictions 1e-41 to 1e-7 N by channel; "33-order spread is the cosmological constant problem in miniature"; critical nudge 1,617 EJ vs 0.6 fJ; "Sim CS: response = 0.2133 at BKT constant for dK 1e-1..1e-10; 1/dK divergence of chi is the BKT signature" (partial) ; Calc 17: walk truncation at K=0/K_BKT boundary n_eff 21 -> 14.5, alpha_G_boundary 1.4e-31 vs 9e-44 (10^12 enhancement). No alpha-chain content. flags (a) no (b) no.

CORRECTION to the 2026-03-12-vertex-rg-flow entry's evidence line: the result file is at experiments/lattice_theory/scripts/out/vertex_rg_flow_results.json (EXISTS and CONFIRMED: K_BKT row Z0=1.0014146, Z1=0.9981186, Z0/Z1=1.0033022, F2_full=-0.0173651; K=1 row Z0/Z1=1.0025868, F2_full=-0.0128742). It is NOT at CL/out/ (not found there).

## journal/theory/2026-03-18-ns-bkt-fourier-hypothesis.md (2026-03-18)
- threads: 2 (BKT analogy in Navier-Stokes Fourier shells). kind: experiment/analysis. Status "EMPIRICALLY SUPPORTED (4 ICs, Re <= 5000). BKT strong form FALSIFIED" (L3). The hypothesis that the shell-1 crossover at Re~515 is a BKT transition: "BKT essential-singularity form does NOT fit better than a power law: C_0 ~ Re^-0.875 (r^2 0.884) vs BKT form (r^2 0.651); BKT unconstrained fit returns Re_c = -281 (UNPHYSICAL); HHI saturates smoothly; no Nelson-Kosterlitz jump". Surviving: C_0 power law gamma = 0.875 (ABC), 0.847 (Taylor-Green), 1.037 (Kida-Pelz), 1.059 (random); Gamma_corr crosses 1 at Re*~526 vs walk-counting 21^2 = 441 (19% off). No lattice vortex content. flags (a) no (b) no.

## journal/theory/2026-03-21-generalized-bkt-clr-training.md (2026-03-21)
- threads: 2, 3 (analogy). kind: theory note. Status HYPOTHESIS for generalized BKT equations; EMPIRICALLY_SUPPORTED for 0.96/sqrt(d) pruning (L3-4). Death threshold on S^1 "cos(dtheta) = 0.679 at BKT" (=4/5.893 with the code's r); concentration of measure rescale: "On S^(d-1) std = 1/sqrt(d). The critical ratio 0.96 transfers, giving tau = 0.96/sqrt(d). This is exactly what pruning validates." Generalised Bessel ratio R_0^(d) = I_{d/2}/I_{d/2-1}. Caveat: "BKT is specific to 2D + continuous symmetry ... Transformer's phase transition might be conventional" (L~85-90). Vortex on S^(d-1) = dead heads (analogy only). flags (a) no (b) no.

## journal/theory/2026-03-23-mean-compensated-pruning-breakthrough.md (2026-03-23)
- threads: 1 keyword only (no alpha content; hit due to "alpha" in text). kind: experiment (EXP-98 extension; GPT-2, 42 dead heads of 144). Claim level EMPIRICALLY_SUPPORTED. Dead head classifier 95-100% precision across 5 models; collective removal +2.91 dLoss; mean compensation recovers 90%. Uses tau = 0.96/sqrt(d) "BKT critical". flags (a) no (b) no.

## journal/theory/2026-03-24-five-questions-synthesis.md (2026-03-24)
- threads: 2 (BKT threshold in transformers), 4 (CLR equilibrium c_eq). kind: synthesis of five Opus analyses of EXP-102 data. Death threshold tau=0.96/sqrt(d) "validated at 95-100% precision on 5 models" but the dead fraction (60-82%) not predicted (L19-23). Core equations (L219-225): death threshold tau=0.96/sqrt(d) "(BKT on S^(d-1))"; K_dot = eta[R_0(K) elig - 2K/r]; optimal residual scaling alpha(l)=1+0.477(elig/rate - 0.726), R^2=0.60 (0.71 with dPR); "c_eq = 0.726, close to BKT critical value 2/pi = 0.637" (L139-142) i.e. 14% apart. Corrections recorded (L235-272): Q5 prediction sigma(elig) ~ 1/sqrt(d) "is WRONG" (predicted ratio 2.31, measured 1.12); domain-wall hypothesis (dead heads at valley) "do NOT concentrate at the valley" (66% vs 88% in expansion). "intelligence as convergence" prediction FALSIFIED (L47). flags (a) no (b) no.

## journal/theory/2026-03-25-plm-torus-unification.md (2026-03-25)
- threads: 3 (keyword: vortex/torus), kind: theoretical synthesis. "PLM manifold is T^k ... k = number of PLM clusters (GPT-2: 6)", "97% of 'dead' heads are rotation specialists on S^(d-1). Tangent PR 110-156". No lattice vortex simulation. flags (a) no (b) no.

## journal/theory/2026-03-28-pipeline-v2-full-optimization-session.md (2026-03-28)
- threads: 2/4 keyword. kind: engineering results. Qwen3-8B: head pruning tau=0.96/sqrt(d) +0.006 dLoss (279/1152 heads), CLR mixed-precision KV 2.4 bits -0.002, adiabatic channel pruning +0.476, weights +0.156, total +0.636 dLoss (L8-14). "Adiabatic channel pruning prevents BKT cascade: compound damage ... is a phase transition on the oscillator lattice" (L32-34); "Marchenko-Pastur edge != BKT for trained operators" (L59-66). flags (a) no (b) no.

ADDENDUM to the 2026-03-05-d9 and 2026-03-10-d9 entries (checked against run logs under CL/out/; read-only):
- out/d9_kuramoto_circ_L8.log (EXISTS): L=8 seed 42, frame_init=random, beta_grow=2.0, evolve_phases=False for the growth and independence phases, Kuramoto bootstrap 200 steps (profile "circulation", omega_gradient 1.0, coupling 2.0, dt 0.1) with winding 0 at step 50 then "Vortex nucleated at step 90 ... winding=1", still winding=1 at step 200 (cos_dphi_mean 0.8867->0.8410, dead bonds 63->95) (log lines 27-32 of the identity log, same pattern). So the vortex is produced by 200 steps of free Kuramoto with an imposed circulating frequency profile (the circulation is in the drive), then PHASES ARE FROZEN (evolve_phases False) for 6000 growth + 3000 independence sweeps. Verdict printed: NO_NUCLEATION; "G5 independence: FAIL (M_sky_indep=3.11)"; G2 FAIL; G7 FAIL (ratio 0.000); verdict label NO_NUCLEATION even though the journal calls it EMPIRICALLY_SUPPORTED. Elapsed 3674 s per run.
- out/d9_kuramoto_circ_L8_id.log (EXISTS): frame_init=identity, beta_grow=2.0: M_sky final (growth) 2.52, independence M_sky_indep=3.06, VERDICT NO_NUCLEATION. (Journal 03-05 table says identity gives 3.12; 03-05 text says "identity at beta=4: 3.06". The log with beta_grow=4.0, out/d9_kuramoto_circ_L8_id_b4.log, gives M_sky_indep=0.21, VERDICT NO_NUCLEATION.) So the identity-init value 3.06 belongs to beta_grow=2.0, and beta_grow=4.0 gives 0.21 - the journal 03-05 attributes 3.06 to beta=4. The 03-10 statement "Identity init failed completely, M_sky stuck at 0.22" matches the beta_grow=4.0 run.
- All of these runs write to the same filename out/d9_L8_s42_dfnone.json, so the file on disk is whichever finished last: it now holds the identity beta_grow=4.0 run (params frame_init identity, beta_grow 4.0, evolve_phases False; M_sky_final 0.2217, M_sky_indep_mean 0.2135, M_dressed_indep_mean 0.5036, n_pass 3, verdict NO_NUCLEATION). EXISTS and DIFFERS from the journal's table for identity init (3.12) because of overwrite. Pointer: out/d9_L6_s42_dfnone.json, d9_L10_s42_dfnone.json, d9_L8_s42_dfB.json etc.
- Reading of 03-05 "attractor": random and identity (beta 2) inits give 3.11 and 3.06 in the logs (journal: 3.11, 3.12); the logs and the 03-05 journal's own gate table print NO_NUCLEATION/FAIL; identity at beta 4 collapses to 0.21. These sit at the scale of the noise floors the same slice reports (D3: ~2.7 at L=6; D5 L=8 |Q|=2.13; D8 L=8 max_lump noise 1.10).

---
# CLOSING SECTIONS

## 1. Chronology (slice AB, 2025-11 to 2026-03-28)

2025-11-07: one Gemini entry; a molecule-lattice engine with an externally stirred "loop torque" produces a rotation mode (winding_q up to 0.93). Nothing on the four threads beyond the word "vortex".
2026-02-12 to 02-23 (LT-37 .. LT-110): the theory-lattice papers. LT-72 (02-19): "the electron is a vortex"; charge = winding (d=1, 8/8 tests, static imposed windings). LT-73 (02-19): K_BKT = 2/pi from the standard free-energy argument on a 2D torus (script 79, out/lt73_2d_vortex_bkt.json confirmed). LT-75/78/79/81/83/84/86: BKT-CLR crossing r_BKT = 4.199 (by construction K*(r)=K_BKT), Coulomb gas, 3D loop gas, 4D, cross-sector; "learning = confinement" (CLR drives K from 0.3 to 4.38 and vortex density to 0). LT-103 (02-23): "first g>2" on a living (CLR-adapted) lattice with an imposed vortex; LT-105: static per-bond CLR threshold kills core bonds (cos dtheta < 4/r), "BKT window". LT-106 (02-23): first alpha formula alpha = R_0(K)^4 with K_eff^-1 = K_BKT^-1 + A alpha; A = 8.860 (back-solved in out/lt106_alpha_gap_closure.json) then matched to pi^2 - 1.
02-24 to 02-28: g-2 program: LT-107/110 (6% then 12.7x short), LT-165/166 ("Schwinger gap was a measurement artifact", Fermi-averaged v_D^2 = 0.127, 46% of Schwinger), LT-170 (a prior 82% result "inflated 2.57x"; LT-95/114/122 bracket invalidated), LT-171 (exploratory), 02-25 LT-170F (Ward identity fails at all L, "one-loop program CLOSED"), LT-175 sign crisis (F2/Schwinger = -5.44), LT-176 series (Chern-Simons blocked in five layers), LT-177/179 (Shannon CLR on honeycomb L=16: core bond K = 0.021 vs bulk 2.18, 2/2 dead bonds revived by Fiedler push; delta g = -0.038, wrong sign), LT-183 ring (3-diamond L=8/12; 1084/2048 frustrated bonds pruned by rule; trimodal vacuum).
03-01: alpha formula v2: alpha = R_0(2/pi)^4 (pi/4)^{1/sqrt(e)+alpha/2pi} = 1/137.032 "MAJOR BREAKTHROUGH (pending verification)"; the same day LT-188 (bipartite CLR: K_BKT is UNSTABLE, dK_dot/dK = +0.117 eta), LT-189 ("K_cross = 2 K_BKT^2 DERIVED" by a dimensional argument, hours after LT-188 listed the factor 2 as unexplained), LT-190 ("1/sqrt(e) DERIVED", "ALL GAPS CLOSED").
03-03 to 03-05: skyrmion arc. EXP-191 (frozen frame hedgehog, K relaxes only), EXP-195/196 (coupled vortex+skyrmion, T^3, L=12, 20k sweeps, K adiabatic: isolated vortex survives; seagull coupling of either sign shortens skyrmion life), EXP-197 (SU(2) gauge links stabilise a hand-placed skyrmion 20k sweeps, seed 42 only), D3/D5/D6/D8 (no protocol nucleates skyrmions; M_sky ~ noise floor), 03-04 Hopf chiral coupling proposed and found insufficient the same day, 03-05 D9 "matter from nothing" (frozen vortex, frozen phases after a 200-step Kuramoto bootstrap; verdict printed NO_NUCLEATION; 4 of 7 gates fail).
03-06 to 03-08: alpha chain consolidation: K_bulk metric reconciliation (k>0.1 cut), kbulk-follows-from-base, "bipartite halving is algebraically trivial", formula-structure derivation, "one e-folding gap closed" ("Zero conjectures. Zero free parameters"), max-entropy K_bulk derivation NEGATIVE, g-factor "9 matching digits" (alpha fed into the standard QED series). Within these days the status of base = pi/z flips between "IDENTIFIED, needs independent derivation" and "PROVEN".
03-10: D9 frame g-2 v2 (0.038 of Schwinger; spontaneous skyrmion at L=8 only M_dressed ~2) and soft pruning (0.038 -> 0.403 with T_soft = 0.00126).
03-11/12: v_D no-go (mean-field K anisotropy always diamagnetic), vertex RG flow (BKT does not help, g works only through alpha), alpha corrections all "wrong direction", diamond Green's function irrelevant, MC at K_BKT on the 3D diamond disordered (sigma^2 2.05, vertex 1.9x the star-graph value), vacuum polarization first correct-direction mechanism.
03-13 (one day, in this order by content): VP e-fold matching (1.4 ppm), two-loop VP (1.35 ppm floor), crossover scale l = 1 - 3 R_0^4 (0.005 ppm; l back-solved by brentq on CODATA, then matched to z-1), plaquette linked-cluster (six models, one chosen), binomial master equation, two-vertex LCE (10 models, 1.5 ppb), triangular K_cross MC (inconclusive), Lorentz-violation bounds, muon g-2.
03-16 to 03-17: graviton / bench entries (G_eff hierarchy conjecture alpha_G = (4/pi)(1+z alpha) alpha^21 with an alternative found by product search); RG-of-K experiments all negative (xi_K does not grow, r_eff flows away from criticality, vortex-mediated K correlations absent).
03-18 to 03-28: NS (BKT form falsified), transformer pruning (tau = 0.96/sqrt(d)), PLM torus, pipeline v2. Nothing on vortices/alpha beyond the borrowed threshold.

## 2. Strongest positive evidence in this slice

(i) Alpha chain as derivation, not fit:
- journal/theory/2026-03-07-exponent-derivation-dw-intensity.md L27-57: the algebra <dtheta^2>_nn/base = 1/(pi K) = 1/2 at K_BKT with z cancelling is exact (given G_diff = 1/z); verified table for z = 3..8. It shows n = exp(-2 eta) is z-independent.
- journal/theory/2026-03-08-formula-structure-derivation.md L17-29: the star-graph vertex factor R_0^z is exact for z independent von Mises bonds (a theorem about the star graph).
- journal/theory/2026-03-07-sqrt-e-identity-exploration.md L81-88: error accounting (R_0^4 off by 833 ppm, exponent by 29 ppm), the most honest statement of how close the formula is.
- Numerical reproducibility of the stated formula: R_0(2/pi)^4 = 0.0084514 and fixed point 1/137.0321 (my arithmetic, matches the files' 137.032).
- journal/theory/2026-02-23-lt106-effective-coupling-constant.md: out/lt106_effective_coupling_constant.json and out/lt106_alpha_gap_closure.json exist and reproduce the numbers quoted (R_0^4 = 0.0084514, ratio 1.158 to 1/137).
(ii) Coupling rule holding or stabilising a vortex/winding/knot:
- journal/theory/2026-03-03-lt195-coupled-vortex-skyrmion-negative-result.md L50-53: isolated phase-vortex line on T^3 (L=12) survives 20,000 MC sweeps with adiabatic CLR K (but the survival is pi_1 topology on a periodic lattice).
- journal/theory/2026-03-04-lt195-gauge-confinement-skyrmion-stabilization.md L59-73: hand-placed skyrmion alive at 20,000 sweeps with SU(2) gauge links (M_sky 332.8 +- 6) versus 16,300 sweeps for the sigma model with the same adiabatic K (single seed 42). The stabiliser is gauge links, not K adaptation; CLR alone gave metastability ~7k-16k sweeps (EXP-192D in D5/D6 file L194).
- journal/theory/2026-02-26-lt177-breathing-vortex-k-dynamics.md L58-69, L24-25: on honeycomb L=16 with a pinned vortex, Shannon CLR (with Fiedler push) leaves core bond K_eq = 0.021 and "2/2 dead bonds revived"; all Jacobian eigenvalues stable (gate 2a). out/lt177_breathing_vortex.json exists (not opened).
- journal/theory/2026-02-23-lt105-vortex-clr-equilibrium.md L13-27: equilibrium per-bond CLR on an imposed vortex reproduces a window [r_BKT, r*] with r* = 5.377 (L=8) matching the earlier gamma ~ 0.70 (0.3%): a self-consistency of the model, not a persistence result.

## 3. Strongest negative evidence in this slice

(i) Alpha chain:
- journal/theory/2026-03-13-crossover-scale-discovery.md with alpha_crossover_scale.py L166-178: `l_exact = brentq(... - INV_ALPHA_CODATA ...)` then `c_exact = (1 - l_exact)/V_star` = 2.989, matched to z-1 = 3. The matching scale that gives the final 0.005 ppm was solved from the target.
- journal/theory/2026-03-13-two-vertex-lce-gap-closure.md L72-78: "Wrote two_vertex_lce.py with 10 models (A-J) ... needed 2.986 ... ratio ~ R_0^2/12"; plaquette-linked-cluster L33-41: six models for delta_c compared with the CODATA-derived 0.0109, one chosen.
- journal/theory/2026-02-23-lt106-effective-coupling-constant.md with out/lt106_alpha_gap_closure.json: A_exact = 8.8600133 with K_eff_exact = K_match: A back-solved from alpha = 1/137, then identified with pi^2 - 1.
- journal/theory/2026-03-01-alpha-137-self-consistent-derivation.md L58-75 and my arithmetic: n_exact = 0.607811, 1/sqrt(e) + alpha/2pi differs from it by 1.2e-4 (the exponent was selected by scanning n against the target); K_cross = 8/pi^2 was a measured 0.806 identified (0.57%); LT-189 "derives" the factor 2 hours after LT-188 declared it unexplained; triangular-lattice test of that derivation (03-13) inconclusive.
- journal/theory/2026-03-12-plaquette-correction-mc.md L33-61: MC on the actual 3D diamond lattice at K = 2/pi is disordered (sigma^2 = 2.052 vs 0.5; vertex 1.61e-2 vs R_0^4 = 8.45e-3, a factor 1.90; naive substitution gives 1/alpha = 72.1). The formula is a star-graph quantity with the 2D K_BKT imported (journal/2026-03-12-diamond-greens-function-3d.md L34).
- journal/theory/2026-03-06-kbulk-crossing-reconciliation.md with out/kbulk_at_crossing_L8.json: K_bulk = 1.5971 +- 0.0091 at L=8 under a K>0.1 cut chosen after the mismatch, and all 24 runs have "converged": false; journal/2026-03-07-sqrt-e-identity-exploration.md L96-113: K_bulk at L=6/8/10 = 1.590/1.638/1.655, gap to 16/pi^2 increases with L; with out/cos_eff_vs_L.json (L=10: 0/3 converged); extrapolated values give 1/alpha = 137.59.
- journal/theory/2026-03-13-running-alpha-curve.md L38-43: the lattice plateau 137.032 above Q_match against measured 128.9 at M_Z.
- journal/theory/2026-02-25-canon-review-schwinger-sign-crisis.md L34-38 and 2026-02-28-lt183-g-ring-normalization-discovery.md L95-99: in the lattice runs (Shannon CLR) alpha_D = R_0(K_eq)^4 = 1/40-1/35 (K_eq 0.87-0.91) or different again at K_bulk = 2.08, not 1/137.
(ii) Coupling rule holding a vortex/winding/knot:
- journal/theory/2026-02-19-lt75-bkt-clr-interplay.md L25: CLR flow annihilates vortices (density 0.307 -> 0).
- journal/theory/2026-02-28-lt183-vortex-ring-seed-storm.md L19-27: CLR kills K on all 1084/2048 frustrated bonds; a hand-written rule ("K<1e-6 and cos<0 permanently killed") is what stops the runaway.
- journal/theory/2026-03-04-d3-dynamical-nucleation-negative-result.md L44-77, L128: with Fiedler-floor CLR, "bond protection != topology nucleation"; M_sky ~ 2.7 noise floor in every nucleation attempt D1-D8.
- journal/theory/2026-03-03-lt195-...negative-result.md L58-89: seagull coupling shortens skyrmion life (9x at lambda 0.5; negative lambda 2x worse than control).
- journal/theory/2026-03-10-d9-frame-gfactor-v2-adiabatic-ramp.md L29-33, L50, L60 and out/d9_kuramoto_circ_L8_id_b4.log: identity-init D9 at beta_grow = 4.0 gives M_sky_indep = 0.21 and winding collapsed (w=0 by sweep 100 in the d9 frame-g-factor run); ordering reduces topological charge.
- journal/theory/2026-03-04-wzw/d5-d6: "The lattice can STABILIZE injected topology ... but has never CREATED it" (D5/D6 L21-23).
- journal/theory/2026-03-16-rg-vortex-k-correlator.md: at K_BKT on L=8 about 17% of bonds are "vortex bonds" and CLR kills K there; no long-range K correlations from vortex positions; automated "POSITIVE" verdict judged spurious.

## 4. Claims in this slice for which I found no supporting run, proof or file

- 2026-03-01 alpha entry L134: "Stability map experiment (PID 59693) - alpha = 1/137.032 universal across all initial conditions": no script/result path.
- Same entry L121-127 "Schwinger formula a = alpha_D/(2 pi) at K_eq" (95% accuracy in the diamagnetic regime) and the r_clr sweep giving K_cross ~ 0.806: sweep not named in this slice.
- LT-189 "K_cross/K_BKT^2 measured 2.000000 Exact": no measurement pointed to; the measured K_cross is 0.806 (0.57% from 8/pi^2).
- LT-190 derivation (xi = e at tau* with b = pi/(2 sqrt 2)): no equation connecting it to the exponent of (pi/4).
- 2026-03-07 "base = pi/z PROVEN" (kbulk-follows-from-base L47) vs "IDENTIFIED, need independent derivation" (exponent-derivation L178).
- 2026-03-05 D9 "attractor": the logs print NO_NUCLEATION; value attribution (3.12 / beta=4 -> 3.06) not matching logs (see addendum).
- 2026-03-13 crossover: the physical argument for (z-1) exit channels and for Q_lat = 2/sqrt3 m_e (h = (sqrt3/2) lambda_C, "electron mass derivation (2026-03-12)", not in my slice).
- 2026-03-12 alpha-analytical-corrections L59: "Gaussian vertex correction V_lattice/V_star ~ 0.55 (45% effect) is absorbed by base^n": not computed.
- 2026-03-16 critical-nudge L14: "The vacuum sits at K = K_BKT ... a proven consequence of the alpha derivation": no proof pointer; opposed by EXP-PLAQ's disordered phase and LT-188's unstable fixed point.
- 2026-03-08 coherence-landscape: "Topological feedback ... is what keeps the system at K_BKT" asserted, no run.
- 2026-02-26 LT-177 "Fiedler stabilises CLR" (LT-188 L81-85): only asserted; LT-188 step 4 (restore stability with Fiedler terms) not reported done in this slice.
- 2026-03-03 chiral Hopf nucleation mechanism: claim made 03-04 and tested negative the same day.

## 5. Later files that contradict earlier ones (pair by pair)

1. 2026-03-01 LT-188 (K_BKT unstable under bipartite CLR; factor 2 unexplained) vs 2026-03-01 LT-189 (factor 2 DERIVED) same day; 03-13 triangular-lattice test does not decide.
2. 2026-03-01 LT-190 "ALL GAPS CLOSED" vs 2026-03-07 exponent-derivation "weakest link ... physical argument" and 2026-03-12 "29 ppm gap structurally protected".
3. 2026-03-07 exponent-derivation L178 (base = pi/z IDENTIFIED) vs 2026-03-07 kbulk-follows (PROVEN) vs 2026-03-07 path-b (K_bulk CONJECTURE) vs 2026-03-08 bipartite-halving (ALGEBRAIC, "3 proven + 1 physical").
4. 2026-03-08 one-efolding "Zero conjectures" and g-factor "zero conjectures" vs 2026-03-08 same-day bipartite-halving "only n = 1/sqrt(e) unproven".
5. 2026-03-06 K_bulk at L=8 = 1.597 (24 births, none converged) vs 2026-03-07 L=8 = 1.638 vs 500k-step CLR 1.48 (clr_dynamics_diagnostic): K_bulk protocol dependent; 03-06 "K_inf = 1.625 (+0.2%)" vs 03-07 extrapolation 1.632 (+0.67%) and L=10 value 1.655 above target.
6. 2026-03-12 plaquette-MC (lattice at K_BKT disordered, vertex 1.9x star graph) vs 2026-03-13 lorentz-violation ("xi -> infinity exactly" at K_BKT) vs 2026-03-16 critical-nudge ("vacuum sits at K_BKT proven").
7. 2026-03-13 two-loop-vp (matching exact needs l = 0.9756; "no obvious structural constant") vs 2026-03-13 crossover-scale (l = 1 - 3 R_0^4) vs master-equation (l = (1-V)^3 = 0.97486; c_exact 2.9859) vs plaquette-LC (c_exact 2.9891) vs crossover journal (2.989): same target, three numbers; "zero free parameters" repeated at each step while the form changes each hour.
8. 2026-03-13 plaquette-linked-cluster says plaquette correction "improves" g from 10.9 to 11.6 digits; residual magnitude rises 0.005 -> 0.007 ppm in its own table (L59-60).
9. 2026-02-23 LT-103/105 (g>2, paramagnetic, v_D^2 = 0.275) vs 2026-02-24 LT-165/166 (46% of Schwinger) vs 2026-02-24 LT-170 (82% result 2.57x inflated) vs 2026-02-25 LT-175 (-5.44) vs 2026-02-26 LT-179 (delta g = -0.038) vs 2026-03-11 no-go (mean-field K anisotropy always diamagnetic) vs 2026-03-12 vertex RG (g only through alpha).
10. 2026-02-19 LT-75/78 (K-learning = confinement) and 2026-02-23 LT-105 (CLR kills 48% bonds at r_BKT) vs 2026-03-16 exp-token-marginality (31% blocked) for the same LT-105 quantity.
11. 2026-03-03/04 LT-194 hypothesis (seagull stabilises) vs EXP-195 (destabilises, REFUTED); 2026-03-04 Hopf chiral nucleation derivation vs D3 negative the same day; 2026-03-04 WZW s8.3 ("MC nucleation IS tunnelling") corrected in D5/D6 L201-212.
12. 2026-03-05 D9 (identity init 3.12, beta=4 gives 3.06, spontaneous attractor) vs 2026-03-10 D9 v2 (identity fails, M_sky 0.22, attractor near M_dressed 2) vs logs (beta_grow 2.0 -> 3.06; beta_grow 4.0 -> 0.21).
13. 2026-03-13 running-alpha ("bounded, flat above Q_match, no Landau pole") vs measured running (128.9 at M_Z) without comment on the discrepancy.
14. 2026-02-23 alpha_CLT = 1/137 at K_eff = 0.6114 (LT-106) vs 2026-02-25/28 CLR runs at K_bulk 2.08 or K_eq 0.87-0.91 (alpha_D 1/40-1/35).

## 6. Files I could not read or cut short

All 95 files were opened. Cut short (not read line by line; read heads and thread-word hits plus conclusions): 2026-03-16-graviton-fine-characterization.md (first ~40 lines + keyword lines), 2026-03-16-inertial-k-wave-propagation.md (head + keywords), 2026-03-16-metric-tensor-wave-hamiltonian-results.md (head + keywords), 2026-03-16-sim5-repulsive-branch.md (first 40 lines), 2026-03-17-bench-master-audit.md (first ~60 non-blank lines; the remainder after "Calc 17" not read), 2026-03-18-ns-bkt-fourier-hypothesis.md (first ~75 non-blank lines; 18.6 KB), 2026-03-21-generalized-bkt-clr-training.md (first 80 non-blank lines), 2026-03-23-mean-compensated-pruning-breakthrough.md and 2026-03-25-plm-torus-unification.md and 2026-03-28-pipeline-v2-full-optimization-session.md (heads + keyword hits), 2026-03-04-wzw-term-lattice-derivation.md (headings + honesty table; 21.6 KB), 2026-03-16-rg-r-eff-flow.md and 2026-03-16-rg-vortex-k-correlator.md (first ~95 non-blank lines each; the tails after the interpretation sections not read), 2026-03-16-exp-token-marginality.md read fully. 2025-11-07 file through line 61 read fully. Line numbers cited as "L~" for the three rg files are approximate because I read them with blanks removed. I did not open out/*.json for lt72/lt78/lt79/lt83/lt105/lt165/lt166/lt170/lt177 beyond existence checks. I did not read the audio/image detection output files (not at CL).

## 7. Pointers out of the slice (for cross-checking with other readers)

Alpha chain (pointers named by my files):
- papers/current/lattice_theory/alpha_minimal_derivation.md, alpha_137_derivation_master.md, bkt_derivation_1_sqrt_e.md, k_cross_sublattice_derivation.md, sqrt_e_exponent_derivation.md, open_derivations.md, emergent_clr.md, da1_kbulk_bkt_theorem.md (v2.0, v3.1; "section 14" running-alpha; Step 6 reclassified from PHYSICAL ARGUMENT to DERIVED on 03-08), lt186_schwinger_formula_from_kcloud.md.
- research_registry/theorem_registry.yaml entries LT-106, LT-187, LT-188, LT-189, LT-190 (statuses may differ from these journals).
- experiments/lattice_theory/scripts/alpha_crossover_scale.py (L166-178 brentq on CODATA), two_vertex_lce.py (10 models A-J), plaquette_linked_cluster.py (6 models), double_plaquette_lce.py, alpha_vacuum_polarization.py, alpha_vp_efold_match.py, alpha_vp_two_loop.py, alpha_analytical_corrections.py, plaquette_correction_alpha.py, kbulk_at_crossing.py, kbulk_derivation.py, cos_eff_vs_L.py, clr_dynamics_diagnostic.py, close_one_efolding_gap.py, formula_structure_derivation.py, sqrt_e_identity_exploration.py, g_factor_from_lattice.py.
- Electron-mass derivation 2026-03-12 (source of h = (sqrt3/2) lambda_C = 334 fm) - not in my slice; important because Q_lat = 2/sqrt3 m_e enters the final alpha chain.
- out/lt106_alpha_gap_closure.json, out/lt106_alpha_gap_investigation.json (checked: A_exact back-solved), out/kbulk_at_crossing_L8.json, out/cos_eff_vs_L.json, out/analytical_proof_prep_L8.json, experiments/lattice_theory/scripts/out/vertex_rg_flow_results.json.
Thread 2/3/4:
- out/lt174_shannon_clr_dynamics.json (+ .log, run logs), out/lt175_shannon_clr_vertex_correction.json (Shannon-CLR K_bulk=2.08, K_core=0.34 "parameter-free vortex protection").
- out/lt177_breathing_vortex.json, out/lt179_vortex_gfactor.json (confirmed), out/lt183b_vortex_ring_g2_chiral_dfm_survey_event.json and lt183b_storm_* logs, out/lt183_run*.log.
- experiments/lattice_theory/scripts/coupled_vortex_skyrmion.py (EXP-195/196), gauge_skyrmion.py (EXP-197), skyrmion_frame_soliton.py (EXP-191), oscillator_matter_creation.py (D1-D8), d9_vortex_mc_gauge.py (D9), d9_frame_gfactor.py; EXP-LT-192 skyrmion_spontaneous.py and EXP-192D (adiabatic CLR metastable ~7k sweeps, M_sky 120/284); out/D5_*.log, out/D6_*.log (77 D* files exist), out/d9_*.json and d9_kuramoto_circ_*.log (read two).
- out/periodic_clr_free_experiment_l4_vortexpair_*.json (L=4 vortex pair, free CLR; names exist at CL/out; likely directly on thread 3/4, not read).
- LT-191 branch-map family out/lt191_* (coexistence point r* = 5.892665).
- papers: coupled_clr_ordering_hierarchy.md (LT-104), schwinger_gap_derivation_chain_and_open_frontiers.md, vortex_clr_equilibrium_theorem.md (LT-105), effective_coupling_constant_theorem.md (LT-106), cross_sector_3d_coupled_phase_frame.md, gauge_wrapped_clr_pruning.md, 3d_loop_gas_polyakov_dasgupta_halperin.md.
- journal entries cited but not on my list: 2026-03-11-zeeman-vertex-discovery.md, 2026-03-13 (earlier) electron-mass derivation 2026-03-12, EXP-VRG, clr_kfield_fluctuation_selfenergy.py.

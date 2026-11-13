# Ledger D2: lattice theory notes (37 files)
CL = /Users/parzival/workspace/oneirocom/project89/wayfaring/06_intelligence/coherence_lattice
All paths below are relative to CL, folder papers/current/lattice_theory/ (abbreviated PCL/ below).
Reading method: whole file for the short ones; header + thread-word grep + full read of matched sections for long ones.
I checked arithmetic with a 4-line scipy calculation (not a corpus script): R0(2/pi)=0.303202; R0^4=0.0084514 (1/118.32); R0^4*(pi/4)^(1/sqrt e)=1/136.9936; self-consistent with alpha/(2pi) in the exponent = 1/137.0321; R0(8/pi^2)=0.37527 (the note says 3/8=0.375).

## BATCH 1

### PCL/sqrt_e_exponent_derivation.md  (LT-190, 2026-03-01)
- threads: 1, 2. kind: derivation. Own status: "DERIVED" (l.3); l.200 "closes the final gap in the alpha = 1/137 derivation".
- claim: the exponent 1/sqrt(e) in alpha = R0(K_BKT)^4 (pi/4)^{1/sqrt(e)+alpha/(2pi)} "arises from the BKT essential singularity xi ~ exp(b/sqrt(tau))" (l.180).
- method, step by step:
  - Steps 1-2 (l.24-51): xi ~ exp(b/sqrt(tau)), b = pi/(2 sqrt2); tau* = b^2 so xi(tau*) = e. Standard textbook form; the choice of tau* = b^2 as "the natural scale" is CHOSEN (it is the point where the exponent equals 1, which is what makes e appear).
  - Step 3 (l.53-67): "Taking the square root of the fundamental scale e gives sqrt(e)". No equation connects xi to a renormalization factor. ASSUMED / asserted.
  - Step 4 (l.69-79): "For this to match the BKT square root structure: n = 1/sqrt(e). This is because the square root ... propagates to the renormalization exponent." No derivation; the exponent is the thing to be matched. ASSUMED.
  - Base pi/4 = K_BKT/K_cross with K_cross = 2 K_BKT^2 = 8/pi^2 (l.131, 154 "DERIVED, LT-189 sublattice doubling"; l.194 "verified to 0.57%"). Not derived in this file.
  - alpha/(2 pi) term: "UNDERSTOOD (self-consistency, Schwinger)" (l.156), not derived here.
- numbers: R0(K_BKT)=0.303202; (pi/4)^(1/sqrt e)=0.863712; self-consistent 1/alpha = 137.032 (l.91-96); "required n0 = 0.606650" to hit 137.036 exactly vs 1/sqrt e = 0.606531, "discrepancy 0.02%" (l.98-106). The required n0 is BACK-SOLVED from the target (l.98 "To achieve exactly 1/alpha = 137.036"). Remaining 0.02% attributed to "higher-order radiative corrections, lattice discretization, K_cross definition" (l.190-196) with no calculation.
- my check: 137.0321 CONFIRMED (arithmetic only).
- evidence pointers: none (no script or result file named).
- flags: (a) vortex persistence under adapting K: no. (b) alpha chain derived: YES; this note is the point where the exponent is declared derived; the file itself shows the step is a matching argument and that the required exponent was solved for from the target.

### PCL/lt186_schwinger_formula_from_kcloud.md  (LT-186, 2026-03-01)
- threads: 1, 2, 3 (vortex-bound state). kind: experiment write-up + conjecture. Own status: "HYPOTHESIS (empirically supported)", label EMPIRICALLY_SUPPORTED (l.3-4). The closing section (l.274-312) nevertheless says "complete first-principles derivation ... No free parameters. No fitting. Just mathematics."
- claim A (l.12-21): g-2 anomaly a = da1/(2 BW^2) ~ alpha_D/(2 pi) with alpha_D = R0(K_eq)^4; "95% match at r_clr = 6.0 (K_eq = 0.87)".
- what was done: vortex-bound state (chiral vortex, +2pi on A, -2pi on B sublattice, l.128) on a diamond lattice; K-field "frozen" vs "living" (CLR dynamic). Script named: experiments/lattice_theory/canon/v4_2026-02-14/184b_lt183_vortex_ring_g2_convergence.py (l.255); logs out/lt183b_r5.5_bscan.log ... r6.0, out/r_clr_sweep_l8_r*.log (l.256-257). Lattice size L=8 implied by log name "l8" (not stated in the text); "Tier C run at L=12, 16 in progress" (l.265). Seeds, run length, update rule: not in the file.
- Control: frozen-K vs living-K IS the control, and it is the result: frozen bound state has zero moment (M_z ~ 1e-17, l.49-55); "K-cloud dynamics create the entire magnetic response". Fixed uniform K gives cancellation by symmetry (l.128-130).
- numbers: da1 = -5.36, BW = 26.7, alpha_D = R0(0.867)^4 = 0.0249 = 1/40, a_measured = 0.00376, a_expected = 0.00396, ratio 0.95 (l.60-68). Sweep table l.97-102: r_clr 6.0/5.9/5.8/5.5 -> K_eq 0.867/0.830/0.799/0.680, da1 -5.4/-40.0/+11.1/+31.8, alpha_D 1/40, 1/48, 1/53, 1/93. Sign flip between r=5.9 and 5.8; "r_clr_cross 5.82, K_cross 0.806" (l.71-78). Note at r=5.9 the ratio to Schwinger is not given; only r=6.0 is reported as matching. Two of four r values (5.9, 5.8) show |da1| not tracking alpha_D/(2pi) BW^2; "response diverges near crossover" (l.93).
- K_cross: measured 0.806 vs 8/pi^2 = 0.8106, "0.57%" (l.84). Section 6 (l.156-162) then calls K_cross = 2 K_BKT = 4/pi, which is 1.273, not 0.81: INTERNAL ERROR (8/pi^2 = 2 K_BKT^2, not 2 K_BKT). l.191 R0(8/pi^2) = 3/8 "to 0.07%": my check 0.37527 vs 0.375 = 0.07% CONFIRMED.
- alpha formula appears here as a "self-consistent equation" (l.199) "Solving iteratively ... 1/137.032 with 0.003% accuracy" (l.203). Origin of the (pi/4)^{1/sqrt e + alpha/2pi} form: not derived here; "the phase transition at K_cross provides the missing renormalization factor" (l.197) is an assertion. l.278: without the alpha/(2pi) term the formula gives 1/136.994 "0.03%" (CONFIRMED: 136.9936). l.284: a = alpha/(2pi) = 0.001161769 vs Schwinger 0.001161410 "0.03%" (this compares alpha with the measured alpha, so it is not an independent test).
- 'paradox' flagged by the file itself (l.120): alpha = 1/137 occurs at K_BKT (paramagnetic regime), but Schwinger works at K_eq > K_cross. Also K_BKT-only alpha = R0^4 = 1/118 (l.111), not 1/137.
- status change: l.3 HYPOTHESIS vs l.276 "CONJECTURE" vs l.312 "derivation ... from first principles": three labels in one file.
- evidence: scripts/logs named; I did not locate them (not in scope to search; CL/out is on an external volume). NOT CHECKED.
- flags: (a) no (vortex state exists but is analysed with K living vs frozen; no persistence-over-time statement). (b) YES: first appearance in my slice of the formula with the Schwinger term inside the exponent.

### PCL/quantitative_anomalous_moment_theorem.md  (LT-107)
- threads: 1, 3. kind: experiment write-up. Own status: "HYPOTHESIS (active)", EMPIRICALLY_SUPPORTED, EXP-LT-118 "8/8 PASS" (l.3-6). Script: experiments/lattice_theory/canon/v4_2026-02-14/111_quantitative_g2_vortex_vertex_verification.py (l.7). No date line (title only).
- claim: g-2 from the vortex-modified vertex with Debye-screened propagator, parameters from LT-95/105/106; result g-2 = 7.03e-5, i.e. 6.05% of Schwinger 1.161e-3 (l.85-89). The gap (16.5x over-screened) is stated openly (l.101, l.217 "16.5x smaller than Schwinger").
- inputs: v_D^2 = 0.021 (LT-105), K_eff = 0.6115, m_D = 0.260 (LT-106), "alpha = 1/137.036 (LT-106) ... zero free parameters" (l.18, l.78-83). m_D^2 = 4 pi K R0(K)^4 (l.38). So here alpha is an INPUT taken from LT-106, with K_eff=0.6115 (not 2/pi). Not derived in this file.
- numbers: slope vs m_D table l.52-63 (0.652 at 0 ... 0.005 at 5); bare slope 0.669 vs 0.652 (2.6% grid); screened slope 0.00503; Schwinger target slope 0.0831 (l.95-99); sensitivity v_D^2 1.08, K 0.75, m_D 0.27; v_D^2 needed for match -7.4 (unphysical, l.117).
- l.158-164 an alternative with the bare slope gives 9.12e-3 = 7.85x Schwinger: also does not match.
- status: negative on quantitative g-2 (gap 16.5x), positive on contraction identity (algebraic). Later file LT-186 (above) claims 95% on a different mechanism (K-cloud), with no vortex-vertex integral.
- flags: (a) no. (b) partly: records that alpha=1/137.036 comes from LT-106 and is used as input; does not derive it.

### PCL/graviton_composite_mode_diamond.md  (EXP-LT-201..210, March 2026; no date line)
- threads: 1 (alpha formula cited), 2, 3 (vortex blocking), 4. kind: experiment write-up. Own label EMPIRICALLY_SUPPORTED.
- alpha statements: l.314 "alpha = R0^4 x (pi/4)^{1/sqrt e + alpha/2pi} = 1/137"; l.535 "This parallels the alpha derivation: BKT (29 ppm) -> binomial LCE (7 ppb) -> 2-vertex LCE (1.5 ppb)" i.e. the formula was later REPLACED by an LCE (loop/cluster expansion) series with ppb accuracy (that paper is not in my slice: papers/publication/coherence_lattice_alpha/paper.tex is cited in resonance_atlas l.408). l.56: "PLM Lemma (proven in the alpha derivation paper) ... rate lambda ~ -0.14". 29 ppm is consistent with 137.032 vs 137.036 (CONFIRMED arithmetic).
- the gravity formula: alpha_G = (4/pi)(1+z alpha) alpha^(z^2+z+1) with z=4 (l.510): 0.15% off, "zero free parameters" (l.514-521); then "search formula" (z/R0)(cos_eff^2)(n_DW^d) alpha^21 matches to 0.011% (l.533, 552). The search formula comes from "Exhaustive formula search for alpha_G" (script geff_hierarchy_explorer.py, EXP-LT-211, l.799) = FITTED by search; l.572 "Deriving ... rigorously is the primary open problem". The same file at l.742 says "G_eff from first principles. RESOLVED to 0.011%".
- simulations (thread 3/4 relevant):
  - EXP-LT-202 (l.132-150): L=8 diamond (N=1024, 2048 bonds); phases thermalised at K_BKT = 2/pi by XY Metropolis, 2000 sweeps; K equilibrated to CLR fixed point (slave K: K-dot = eta[R0(K) cos(dtheta) - 2K/r], l.52); then Kuramoto + CLR coupled, RK4, with a delta-theta=0.1 kick. Purpose: metric tensor response, not vortices.
  - EXP-LT-204 (l.386): L=8, I_theta=20, K frozen at K_BKT with adiabatic slave-K metric, 10 seeds, T=200, dt=0.01.
  - vortex: "seed 76 produces D_tensor=0 at all I_theta ... vortex positions completely block tensor transport ... ~20% dead channel rate" (l.253) = 1 seed of ~5, an anecdote turned into a rate; no vortex counted or tracked.
  - EXP-LT-206 (l.475): L=2, 16 VCOs, K_frozen=K_BKT, 5 seeds: "no BKT physics at L=2"; K_slave=2.10 "(30% above K_bulk=1.62)" (l.486). l.45 "r_eff flows away from criticality: the CLR parameter r does not self-tune"; l.46 "No vortex-mediated K-correlations: topological defects do not induce long-range K coupling" (RG cascade experiments; journal files named l.40-ish: journal/theory/2026-03-16-rg-*.md; not read). This is a NEGATIVE for self-tuning to criticality and for vortices coupling to K.
  - EXP-LT-208 cross-BKT sweep L=8, K 0.3-1.2, 3 seeds, T=100: "No exponential mass gap detected at L = 8", too small (l.453). EXP-LT-209: susceptibility "artifact" (l.611). EXP-LT-210 critical nudge HYPOTHESIS. 
- K_bulk = 16/pi^2 appears l.704; K_bulk=1.62 l.486.
- flags: (a) no: vortices appear only as thermal obstacles in K-frozen or slave-K runs. (b) partial (only restates the formula; shows it was later superseded by LCE; shows the sibling G formula was found by search).

### PCL/u_threshold_bkt_derivation.md  (2026-04-17)
- threads: 2. kind: derivation (engineering). Own status "DERIVED ... Zero free parameters" (l.3).
- claim: freeze/unfreeze thresholds U_FREEZE = 1-R0(1) = 0.5536 and U_UNFREEZE = 1-R0(2/pi) = 0.6968 for a training-run gate.
- what is proved / assumed / chosen: R0 values are arithmetic (R0(2/pi)=0.303202 CONFIRMED). The step "P(t) plays the role of R0(K_eff)" (l.30-57) is an ARGUMENT by analogy ("each factor is itself an order parameter"), not a proof. The choice of K = 1 for the upper threshold (sigma<1) is CHOSEN. K_BKT = 2/pi is taken from da1_kbulk_bkt_theorem.md (not in my slice). l.83-94 "Zero free parameters" but the composite P and the factor "20*dC+0.5" are ad hoc by the file's own admission (l.205-213 "composite-definition issues").
- evidence: prescription for apr20 run (l.177-199); no result given. The previous attempt with R0 applied to L0 I_H "failed" (l.140-166). K_BKT is used as a threshold on a heuristic composite, not measured.
- flags: (a) no. (b) no.

### PCL/r0_attention_unification.md  (LT-R0-ATTN, v1 2026-05-19; erratum 2026-05-31)
- threads: 1 (citation), 2, 4. kind: derivation + engineering + empirical. Status: "v1 DERIVED 2026-05-19; pending LM-27 empirical validation" (l.3); later l.501 "LM-27 v1 PASS_PRIMARY" (softmax final train PPL 4.001, R0*cos 4.237, ratio 1.06); l.766 "Honest LM-27 STRONG PASS" with LM-29 backward kernel.
- BKT content: K_bulk = z K_BKT^2 = 16/pi^2 = 1.62 (l.22, 40); CLR r = 5.885 "derived from K_bulk = z K_BKT^2 = 16/pi^2 and R0^(c)(K_bulk)" (l.40) i.e. r is calibrated TO K_bulk, not independent; K* = (r/2) R0(K*) c -> K* ~ 2.0 for c=1 (l.38-42); "Shannon-CLR's Fiedler redistribution (LT-174) bringing bulk edges to K_bulk ~ 1.62" (l.44) (assertion, thread 4). The shipped clamp K_slow <= 2 K_BKT = 1.27 is called "engineering, not physics" (l.12). Erratum l.148: R0(K_BKT)=0.303202 had been mis-printed 0.2975. R0(4/pi)=0.5523 (l.151).
- l.305: "the alpha=1/137.036 derivation (da1_kbulk_bkt_theorem.md section 8.1) expresses alpha as a Wilson loop with perimeter law (mass gap m = -ln R0) and area law" -- a LATER form of the alpha derivation (Wilson loop), cited not shown. Pointer.
- flags: (a) no. (b) no (cites). K_BKT/K_bulk statements are inherited.

### PCL/resonance_atlas_universal_isomorphism.md  (March 2026)
- threads: 1 (citation only). kind: summary. Status "SYNTHESIS OF PRIOR WORK + OPEN EXPERIMENT (LT-201)".
- cites: "CLR on diamond lattice (2026) -> alpha = 1/137.036 (1.5 ppb); G = 6.674e-11 (6.7 ppm)" (l.16, 63, 289-291); points to papers/publication/coherence_lattice_alpha/paper.tex (l.408). Text-molecule cosine >= 0.91 (paired) vs 0.088 (grand atlas) (l.30ish). Nothing on vortex/CLR-at-vortex. 
- flags: (a) no. (b) no (only an echo of the 1.5 ppb claim).

### PCL/transformer_oscillator_unified_theory.md  (2026-03-23)
- threads: 2 (BKT constant 0.96, cos_crit=0.679, K_BKT=2/pi listed as PROVED LT-75, l.580). "alpha" in this file = alpha_layer (absorption capacity), NOT the fine-structure constant. Status "THEORETICAL FRAMEWORK". Open item l.821: "Can c_eq = 0.726 be derived from BKT (is it 2/pi with a correction)?" Empirical items are on GPT-2/SmolLM2 (alpha_crit ~15-20). Nothing on vortices.
- flags: (a) no. (b) no.

### PCL/quantum_em_bridge_theorem.md  (LT-69, 2026-02-18, claim_label DERIVED)
- threads: 1 (negative). The Proposition 9.2 "Fine structure constant" is labelled HYPOTHESIS (l.35, 98, 1123): alpha_lattice = nu/(24 hbar c); l.1140-1143: "nu = 24 hbar c/137 ... This is a constraint on lattice parameters, not a derivation. The fine structure constant value 1/137 is not explained by the lattice structure". Also "the lattice has no charged matter (electrons)" (l.1145). Dated before the 2026-03 formula. Useful dated baseline: as of 2026-02-18 alpha was NOT derived.
- flags: (a) no. (b) yes (negative: dated statement that alpha is not derived).

### PCL/ns_bridge_theorem.md
- threads 1,3 keyword hits only. alpha-hits: see below in batch 2 if more.

### PCL/ns_bridge_theorem.md
- threads: none relevant. Fluid-dynamics bridge (Navier-Stokes vorticity direction field, "vortex tubes" = coherent PLM regions). Keyword hits "alpha" = cluster index, "vortex" = fluid vortex tubes. No lattice phase vortex, no BKT numbers. Nothing recorded further.
- flags: (a) no. (b) no.

### PCL/lt183_vortex_ring_g2_event_spec.md  (LT-183; SPEC with Appendix A, B dated 2026-02-28)
- threads: 3, 4. kind: plan + appendices with results. Own status "SPEC" (l.3); appendices report partial results.
- what was done (Appendix A l.295-338): script experiments/lattice_theory/canon/v4_2026-02-14/184b_lt183_vortex_ring_g2_convergence.py; seeds 42-61 (20 seeds); ~42 min total, 8.4 min/seed; 3-diamond periodic, L in {8,12,16} planned, L=8 and L=12 run; Shannon-CLR (LT-174): K adapts PER BOND; phases: a chiral vortex ring is imposed as an initial phase pattern; spec l.47 says "no static phase freeze for main verdict path", but A.1 and the observables (frozen vs living K scans, B-field scan) mean the phase pattern is a prescribed initial/background field and K is what relaxes. The update rule is not quoted in the file (it is "Shannon-CLR LT-174 form, same parameter set as latest validated runs", l.41). Seeds only change thermal noise 1e-6 on initial K (l.330).
- CLR at a vortex (thread 4): "Chiral vortex ring produces 1084/2048 frustrated bonds (cos(dtheta)<0). Shannon CLR drives K to 0 for these" (l.304); fix = after 2000 CLR steps "permanently kill bonds with K<1e-6 AND cos(dtheta)<0"; convergence metrics use alive bonds only. 20/20 Gate 0 PASS with |Kdot| 0.040-0.042 vs threshold 0.05 (l.308). i.e. the rule KILLS the frustrated core bonds (more than half of all bonds) and the vortex is held by prescription, not by the rule. Gate 1 (ring topology persistence, l.135-140) result is NOT reported in the appendices.
- control: frozen vs living K (the observable itself); no uniform-fixed-K control for vortex persistence.
- numbers: trimodal vacuum branches (A.2): light 6/20 (m_eff 0.092), medium 3/20 (0.389), heavy 11/20 (1.550) (l.312-316); M_z_bound=0 universally (l.322); chirality 11 left / 9 right; L=12 seed 42 m=0.49 vs 0.42 at L=8 (l.335); delta a2 medium ~ -4e4, heavy ~ -5e5 (ratio ~13, "lattice analog of electron/muon hierarchy", l.337); "super-extensive scaling" delta a2(L=8)/delta a2(L=12)=2.19 (l.352); area law delta a2 ~ 1/R_ring^2 "verified to 3%" from two sizes: delta a2*R^2 = -2.056e5 (L=8, R=2.309) vs -2.117e5 (L=12, R=3.464), ratio 0.971 (l.375-382) (two points, so an agreement not a fit-free law); G_ring drift 0.65 -> 0.21 so "Gate 5 changes from FAIL to PASS" (l.397) after the observable was redefined (G_event -> G_tilde -> G_ring) specifically to pass the drift gate: defined AFTER seeing the drift (l.346-397). The R0 look-up table had a factor-2 bug (I1(2K)/I0(2K)) fixed (l.329). Bound-state finder changed to score = localisation x min(|E|,1) after it picked zero modes (l.411-415): selection rule tuned after seeing results.
- B.5 (l.401): "LT-106 derived alpha = R0(K)^4 = 1/137 at K_BKT with zero free parameters"; here K_eq ~0.87-0.91, alpha_D 1/40-1/35.
- evidence checked: CL/out/lt183_vortex_ring_g2_event.json EXISTS (4899 bytes, Feb 26 2026): Tier A, L=8, 2 seeds, verdict CLASSICAL_LOOP_DOMINATED, gates 0,1,2 true, gate 3 false, gates 5,6 false; run 0: K_eq_mean 1.83, n_alive 2042/2048, n_core_bonds 316, K_core_mean 1.503 vs K_bulk_mean 1.913, collapsed false. This DIFFERS from Appendix A's 1084 frustrated bonds: different script version/ring (this JSON is the earlier ring run). Log CL/out/lt183b_chiral_dfm_tier_b.log EXISTS: final verdict INSUFFICIENT_SIZE_EVIDENCE, "[FAIL] gate5_finite_size ... sign_same=False, drift=1.857", runtime 22852.7 s; several L=12 seeds fail Gate 0. So the file's own Tier B log does not show Gate 5 passing under the original G_event; the G_ring redefinition is what the appendix cites. out/lt183b_r5.5_bscan.log: other named logs (r6.0) NOT FOUND under those names (see LT-186).
- flags: (a) UNCLEAR/mostly no: topology persistence gate defined, tier A reports gate1 true (R_eff 2.165, collapsed false) but this is within an equilibration with K adapting per bond and ~half the bonds killed; no long-time persistence measurement, no uniform-K control reported. (b) no.

### PCL/lt191g_gauge_dressed_electron_spec.md  and  PCL/lt191g_gauge_dressed_vortex_spec.md  (LT-191g; SPEC, undated)
- threads: 3, 4, 2. kind: plan. Status "SPEC (no code yet)" (electron spec l.3); vortex spec "SPEC".
- content: proposes to test whether a gauge-dressed K-channel shifts the "LT-191 coexistence saddle" K*; K-dot_ij = eta[R0(K) cos(dphi) cos_dressed - 2 lambda K] + eta I_dressed S_ij (electron spec l.33-36), with S the Shannon/Fiedler structural push. Tiers A (recovery control, V=I), B (frozen dressing profile cos_dressed = 1 - eps_g(1-|cos dtheta|), l.100: a PRESCRIBED parametrisation), C (imported D9 snapshots), D (quasistatic gauge relaxation). Decision table l.170-175. Phase 0 perturbative estimate "30 min".
- important statements about the evidence base: "LT-196/197/198 scripts use LT-191's calibrated r* = 5.892665 as input. They cannot serve as independent derivation" (l.7); "these snapshots are not independent evidence for LT-191 because those scripts currently use an LT-191-calibrated default r_*" (vortex spec l.163). Section 9 table (l.417-421): "LT-191 L=8 K* = 0.805-0.806 (-0.68% from 8/pi^2); L=10 0.796 (-1.76%); target 0.810569"; "The finite-size trend is downward (L=8 to L=10), away from target" (l.423). So r* was CALIBRATED (to make the coexistence K* land near 8/pi^2) and the K* shift with size goes the wrong way.
- no results in either file. Registered outputs not found: CL/out/lt191g_gauge_dressed_branchmap.json NOT FOUND.
- flags: (a) no. (b) no (but documents that K_cross = 8/pi^2 target is matched through a calibrated r*).

### PCL/gauge_dressed_coherence_capital.md  (Status: DERIVED sections 1-7,10; CONJECTURED 8-9; undated, ~March 2026)
- threads: 3 (skyrmion), 4. kind: derivation.
- claim: extends coherence capital to gauge links V in SO(3); gauge CLR dV = V eta_g[K tau_matter + beta_g tau_plaq + I S_gauge]; 16 proved items + 1 definition (l.525-552); open: existence/uniqueness of equilibrium, joint capital ascent (conjecture), 3-timescale (l.553-575). Section 0 (l.11): "Protocols D1-D8 for dynamical Skyrmion nucleation on the 3-diamond produced uniformly negative results ... gauge CLR creates uniform disorder instead of localized flux tubes" -- an explicit NEGATIVE record for skyrmion nucleation.
- thread 4 claims: Prop 7.4 "Automatic Skyrmion core protection" (l.415-423): at a frozen baseline, core bonds have maximal Fiedler sensitivity, "Confirmed numerically in LT-174 Experiment 169: ratio ~1e25 for dead bridging bonds"; so S_gauge >> 0 at core bonds. The argument is: large (v2_i - v2_j)^2 => large structural push. It is a heuristic about a frozen skyrmion; Prop 9.4 (Fiedler cut identifies core) is labelled NUMERICAL and "gauge-sector version requires separate numerical verification" (l.491-496). Not derived: beta_g, eta_g, plaquette geometry (l.570ish "Not derived (calibration)").
- flags: (a) no (a frozen-baseline argument; no dynamic persistence run). (b) no.

### PCL/gauge_wrapped_clr_pruning.md  (2026-03-10; "DERIVATION (pending verification)")
- threads: 4. kind: derivation + plan. Death criterion from linearising CLR near K=0: "K* = 0 unstable (bond revives) iff cos(dtheta) > 4/r" (l.45-60, from LT-105 Result 3.1). Proposed "death timer" per bond, K_seed 1e-4, eps_death 0.01 (l.189-330). Prediction (l.361-371): for D9 vortex, elig ~0.9 bulk, r~6 -> death threshold 4/6=0.667; O(1) of 2048 bonds marginal at B=1e-3, "small but nonzero effect on g-2". No run reported. l.402: "alpha formula (BKT theorem) uses analytical K_bulk=16/pi^2, not numerical".
- flags: (a) no. (b) no.

### PCL/frequency_dependent_vortex_screening_theorem.md  (LT-110; Feb 2026; journal 2026-02-23)
- threads: 1 (negative), 3. kind: experiment write-up. Status "EMPIRICALLY_SUPPORTED (6/8 PASS, EXP-LT-119)".
- claim (l.16-21): frequency-dependent screening "cannot produce the Schwinger value ... maximum g-2 ... only 7.86% of Schwinger"; gap decomposed 7.85 (dimension) x 0.0100 (v_D suppression) x 0.770 (Debye) = 0.0605 (l.146-152); it corrects LT-107's attribution ("This attribution was incorrect", l.34): screening is only 23% of the reduction. Hypothesis that a running v_D(q) closes the gap (ledger #722-723 HYPOTHESIS, l.215-216).
- tables: Omega_c scan l.88-95; candidates l.118-125 (best 0.0673).
- evidence: CL/out/lt110_frequency_dependent_screening_vertex.json EXISTS: n_pass 6, n_total 8, all_pass False: CONFIRMED. Follow-ups present: out/lt111_running_velocity_vertex.json, lt112_split_velocity_vertex.json, lt113_ward_identity..., lt114_self_consistent_ward_g2.json, lt115_asymptotic_photon_ceiling.json (not in my slice; pointers).
- flags: (a) no. (b) no (g-2 side, input alpha = 1/137.)

### correction to the LT-107 entry (batch 1): result file CL/out/lt107_quantitative_g2_vortex_vertex.json EXISTS and DIFFERS: JSON says n_pass 5, n_total 8, all_pass False (Tests 1, 2, 6 FAIL: bare reproduction, Debye mass scan, UV convergence); the note says "EXP-LT-118 (8/8 PASS)" (l.6) and lists UV convergence and bare reproduction as results (l.44-49, 103-108). 

### PCL/one_loop_anomalous_moment_theorem.md  (LT-94, EXP-LT-105, script 98_one_loop_g2_d_diamond_verification.py; ~Feb 2026)
- threads: 3 (vortex gap/charge inputs), not alpha. Status HYPOTHESIS, "8/8 PASS" (internal numerical checks). Claim: with a SCALAR lattice boson the one-loop F2(0) is NEGATIVE (g<2), F2/alpha_eff constant to 15 digits over a factor 9 in alpha_eff (l.209); coupling alpha_eff = e_eff^2/(4 pi v_D), e_eff from vortex winding (LT-72). The sign mismatch with Schwinger (+alpha/2pi) is stated openly (l.20, 136). Later work (LT-95/103/105) repairs sign via (1-2 v_D^2); see LT-107 above. No alpha derivation.
- flags: (a) no. (b) no.

## BATCH 3

### PCL/schwinger_gap_derivation_chain_and_open_frontiers.md  (2026-02-24; "Synthesis / Supplemental")
- threads: 3, 4 (and 1 by context: g-2 side only; alpha enters as input 1/137.036). kind: summary/audit of the g-2 programme, written after LT-170C. This is the most candid file in my slice about what failed.
- what it records (all quoted from the file's own tables; the underlying runs are LT-95...LT-170C, not in my slice):
  - LT-103 (l.273-335): a single imposed n=1 vortex on the 3-diamond; K uniform = 1 (or K = K0(1 + gamma cos dtheta), gamma a hand-set healing parameter, l.305-315). Wavefunction-weighted v_D^2 = 0.275 (l.296). "CLR can heal the far field but CANNOT unwrap the vortex core (the 2 pi winding is topologically protected)" (l.319-321): this is an ASSERTED argument, in a setting where the phases are imposed/frozen and K is a prescribed function, not evolved.
  - Finite size table l.325-331: L=6,8,10,12; physical v_D^2 = 0.254, 0.272, 0.291, 0.288 (stays under 1/3). Global v_D^2 -> 1/3.
  - Quantitative chain (l.336-396): LT-107 6% of Schwinger; LT-114 ceiling ~82%; LT-115 81.8% (+-0.001); LT-117 +7% to 87.6%; LT-120 RQED 12.3%; LT-122 "closure bracket [1.000, 1.035]", "Zero fitted parameters" (l.392); Phase 1 Richardson extrapolation (gap 18% -> 4.2%), Phase 2 "constrained counterterm" (4.2% -> 2.0%) where "c_log fixed from small-mass asymptotics" = a fitted/chosen functional form, Phase 3 cumulant.
  - Then retraction (l.398-461, 463-534): LT-169 "regime mixing": legacy 0.80, consistent K=1 0.70, consistent K_eff 0.55, consistent per-bond CLR **0.35** (table l.426-431); "the 82% ceiling was built on regime mixing" (l.433). LT-170C: "Within-block F_2 = 0 exactly on clean lattice" (exact identity, l.467-478); "velocity mapping error ... 2.57x inflation" (l.497-513); LT-122 "closure ... computed a nonzero value for a quantity that is structurally zero" (l.395ish caveat; l.515-523).
  - THREAD 4 core: "Picture B -- per-bond CLR equilibrium (LT-153): v_D^2 ~ 0.01 (25x smaller), 46% dead bonds (K<1e-10), 110 disconnected clusters at L=8, R_Schwinger ~ 4%" (l.411-415); "Picture C annealed (LT-154): ... at physical T_eff = 0.00126: v_D^2 ~ 0.01; full closure needs D_K = 0.553 = 439x T_eff" (l.417-419); LT-160 variational polaron: "alive fraction drops 0.536 -> 0.220, v_D^2 -> 0, IPR = 1024 (full localization), 0/950 bonds revived" (l.449-452); "The theory is missing a mechanism that prevents CLR from killing bonds" (l.585-587, section 13.4). I.e. with per-bond K adapting at a vortex the rule DEGRADES the vortex neighbourhood (kills about half the bonds) rather than holding it.
  - 13.1 (l.537-547): g-2 calculation "treats them as separate: frozen vortex background and a test electron"; "The electron IS the vortex -- but the calculation separates them".
  - Section 15 (l.690-730): "What is established" items 1-9 (diamond selection, Dirac propagator, g=2 tree, sign, valley v_D^2=1/3, vortex crosses threshold at K=1, LT-170C identity) vs "What is in tension" items 1-9; "What is missing" 1-6 including "Quantum K floor preventing percolation death".
- status labels: LT-103 EMP_SUPP; LT-170C within-valley identity DERIVED; the quantitative closure is explicitly NOT established.
- evidence pointers: scripts/results for LT-103/107..122/153/154/160/169/170C are not named with paths in the portions I read; this file cites by LT number. Out files that exist (checked): CL/out/lt110..lt119 *.json. LT-153/154/160/169/170C result files not located by me (not searched).
- flags: (a) YES, and negative/unfavourable: per-bond adaptive K near an imposed vortex kills ~46% of bonds and fragments the lattice (LT-153) and localises/collapses (LT-160); the "vortex persists" (2 pi winding irreducible) statement concerns an imposed phase field and is argued topologically, not measured over a run with K adapting. (b) partly yes: shows alpha = 1/137.036 is an input to g-2 chain (from LT-106 with K_eff = 0.6115), not output.

### PCL/wvdm_bridge_closure.md  (LT-74, 2026-02-20, claim_label DERIVED)
- threads: 3 (electron model), 2. kind: derivation/audit. Claim: 14-entry Williamson-van der Mark bridge table; "Electron = vortex + frame -> DERIVED" by "structural uniqueness argument" (Thm 3.1, l.18-20 abstract) = charge only from vortex winding pi_1(S^1)=Z, spin-1/2 only from SU(2) frame, coupling at cores; "Self-confinement -> DERIVED" by citing LT-73 Thm 9.3 (BKT below T_BKT = pi K/2, l.73); "g-factor ~ 2 -> OPEN PROBLEM": a structural obstruction PROVED, lattice gives scalar QED not Dirac QED (Thm 5.1, l.21-22, 196-215); Compton wavelength and mass CONDITIONAL on LT-41 Conj 7.1. Scoring: "10 DERIVED + 2 CONDITIONAL + 1 OPEN + 1 unchanged" (l.208).
- The "uniqueness" argument is exclusion by listing lattice degrees of freedom (no run). Dated 2026-02-20; superseded 4 days later by the Dirac-diamond chain (LT-89 etc.) per the Schwinger gap note (g=2 tree DERIVED LT-80) -> an internal reversal: "g = 2 not derivable" (2026-02-20) vs "g=2 at tree level from Clifford algebra" (summary 2026-02-24; LT-80 cited as earlier!). NOTE LT-80 is also listed as "established g = 2 exactly" in LT-94 (one_loop_anomalous_moment). The two papers disagree about whether Dirac structure exists.
- flags: (a) no. (b) no.

### PCL/l0_lattice_differentiation_canonical.md  (LT-185, 2026-04-28; status PREDICTED)
- threads: 2, 4. kind: engineering diagnosis. Claim (l.14, 127-138): the training substrate runs supercritical "mean coupling K-bar ~ 2.2 ~ 3.5 K_BKT" with K_BKT = 2/pi, so heads synchronise ("dynamical symmetry"); prescribes lowering coupling_scale toward K_BKT, per-head A9' cycling; l.199 "intelligence lives at the BKT critical line" is stated as a canonical paradigm item. l.263-273: canonical operating regime K in [K_BKT, 2 K_BKT]; inter-PLM bridges -> K_BKT "(LT-174 + Mechanism A' BKT-pin)"; "The L0 K_slow lock ... is anti-canonical: LT-220/LT-78 derive the canonical attractor at K_BKT". Eq (3.3) K* = (r/2) cos(dtheta) R0(K*). Live-training validation "pending apr61". Status PREDICTED.
- This note and r0_attention (2026-05-19) disagree on the regime: here the canonical attractor is at K_BKT and K ~ 2.2 is a pathology; there "Canonical CLR equilibrium is supercritical ... K* ~ 2.0 ... bulk 1.62 ... is the correct operating point" and the clamp at 1.27 is "engineering, not physics". Pair noted.
- flags: (a) no. (b) no.

### PCL/generalized_vector_kuramoto_bkt_critical_point.md  (2026-03-21, author Codex, "HYPOTHESIS")  and  PCL/universal_mode_death_on_coupled_oscillator_networks.md (2026-03-22, "HYPOTHESIS WITH INITIAL STRONG EMPIRICAL SUPPORT")
- threads: 2, 4. Claim: tau_death(d) = 0.96/sqrt(d) as large-d law. The constant: "scalar CLR death threshold at the critical point chi_death = 0.679" (cos threshold 4/r with r=5.885, i.e. 4/5.885 = 0.6797); "normalizing by 1/sqrt 2 gives chi_c = 0.679/(1/sqrt2) = 0.96" (generalized l.264-273; mode-death l.85-98). Hypothesis H1 (l.277-286) explicitly "not yet the exact vector-BKT theorem". The note itself says pi_1(S^(d-1)) = 0 for d>2 so XY vortex unbinding does not transfer (l.53-56). 
- CHECK (my arithmetic): 4/5.885 = 0.6797 CONFIRMED; but r = 5.885 as "derived from K_bulk = z K_BKT^2 = 16/pi^2" (r0_attention l.40) does not follow from r = 2K/R0(K) at K = 16/pi^2, which gives 5.19 (R0(16/pi^2)=0.6247). Also LT-191's r* = 5.892665 is "calibrated" (lt191g spec l.7). So the 0.679 comes from a calibrated r, not from the BKT point alone. The note says "at the diamond-lattice BKT point this gives elig_crit = 0.679" (mode-death l.91-93) -- I cannot reproduce that from K_BKT: 4/r with r=2K/R0(2/pi)=4.199 would give 0.9526.
- flags: (a) no. (b) no.

### PCL/one_loop_renormalization_theorem.md (LT-47, 2026-02-14), uniform_borel_continuum_theorem.md (LT-55, 2026-02-14), frame_entropy_spectrum_correspondence_theorem.md (LT-58, 2026-02-15)
- threads: none (keyword "bkt"/"2/pi" matches are integral coefficients, e.g. S_1(N) ~ (2/pi) ln N; Wilson-Fisher; Peter-Weyl). one_loop_renormalization: HYPOTHESIS label, Test 1 coefficient 0.636682 vs 2/pi = 0.636620, rel err 9.81e-5 (l.692) (a numerical sum, unrelated to K_BKT). No vortex / alpha / CLR content. Not read further.
- flags: (a) no. (b) no.

## BATCH 4 (remaining files, shorter entries)

### PCL/unified_lattice_learning_guide.md  (v1.0, 2026-03-27, "REFERENCE DOCUMENT")
- threads: 4. kind: summary. l.371-392: "Vortex core bonds (bridging disconnected components) have Fiedler sensitivity approximately 1e25 times bulk bonds. This is what provides automatic structural protection." "Vortex protection (VERIFIED, Exp 169): Dead bridging bonds nucleate to K* > 0. 98-100% dead bond revival across all tested conditions (L=16,24,32; r=5,6,8,12)." Status "[VERIFIED] LT-174, Experiment 169: 6/6 gates pass" (l.396).
- check: CL/out/lt174_shannon_clr_dynamics.json EXISTS: primary L=32, r=6.0, 6/6 gates pass; dead bonds 108/2048, revived 106 (frac 0.9815), K_dead mean 0.336, converged, final |Kdot| 0.0236. CONFIRMED. Caveat: the 108 "dead" bonds are bonds started at K_seed = 1e-8 in a lattice with an imposed pattern (log: "Dead bonds: 108/2048 K_seed=1.0e-08"); the output records no winding number, so whether this is a vortex or a set of bridging bonds between disconnected components is not stated in the JSON/log I read. "L=32" with 2048 bonds does not match L=8's 2048 bonds in LT-183 (naming of L differs). This is revival of seeded bonds, not persistence of a winding. It is the K-only result that later notes (LT-183 Appendix A, LT-153) contrast with: in LT-183 the Shannon rule kills frustrated bonds and a hard "permanently kill K<1e-6 and cos<0" step is added.
- flags: (a) unclear/no (revival of dead bonds, no winding tracked). (b) no.

### PCL/plaquette_coherence_analysis.md  (2026-03-24, "ANALYSIS")
- threads: 4 (pinned bottleneck argument). l.320-332: "concentrated curvature (vortex tubes) reduces rho_dressed through the spectral-gap bottleneck, and the CLR structural push redistributes K-resources to heal the bottleneck"; l.154 "honest negative" on monotonicity of I_plaq; l.270-281 vortex tubes at small lattice sizes. Argument chain by Cheeger inequality; no simulation. "vortex" here = concentrated gauge curvature, not a phase winding.
- flags: (a) no. (b) no.

### PCL/fluid_gauge_transport_theorem.md  (LT-203, 2026-03-21, Status DERIVED)
- threads: 4 marginal. Derives SO(3) gauge-link evolution reproducing the vorticity transport equation in the continuum limit; l.388-392, 590-592: death threshold K_c gives a "viscosity cutoff"; l.762 numerical verification listed as TO DO ("Numerical verification. The predictions ... "). Fluid vortex stretching, no lattice phase vortex.
- flags: (a) no. (b) no.

### PCL/hydrodynamic_bridge_theorem.md  (LT-37?, Feb 2026; 69 KB)
- threads: 3 marginal. Test 4 (l.1208-1210): "Rankine vortex initial condition, all observables bounded, KE decreases to 10% of initial via dissipation, no NaN, no collisions. PASS". That is a fluid-sim vortex, particles on a lattice; the vortex decays (KE 10%), i.e. it does not persist. l.1194 "Remark 8.14 ... preliminary evidence ... Test 4 does not systematically probe..." and l.1186-ish "Status: HEURISTIC" for the energy-accumulation argument. No BKT / alpha content.
- flags: (a) no (a decaying Rankine vortex; no K adapting per bond). (b) no.

### PCL/furry_theorem_trilinear_obstruction.md  (LT-71, 2026-02-18, PROVED)
- threads: 3 marginal. Proves odd-photon amplitudes vanish via Z2 charge conjugation theta -> -theta (l.19-33, 81-88); Thm 5.1 states vortex sectors respect Z2 (non-perturbative extension). Used downstream: vortex Wilson coupling breaks Furry (LT-72). flags: (a) no. (b) no.

### PCL/honeycomb_dirac_propagator.md  (LT-77, Feb 2026, "DERIVED (partial positive)")
- threads: 3 marginal. States obstructions: "(a) wrong flux quantum: the vortex core carries 2 pi flux, not the pi flux required" (l.26), (b) localisation of spin-orbit at the vortex core; (c) geometry-dependent, resolved on honeycomb. Prop 6.3: vortex sector has Wilson coupling (Furry broken). flags: (a) no. (b) no.

### PCL/geometry_selection_theorem.md  (LT-81; Pillar A DERIVED, B EMPIRICALLY_SUPPORTED, C HYPOTHESIS)
- threads: 3 marginal, 2 numbers. Thm 3.1 vortex needs z >= 3. l.151-170: vortex core energy E_core = -z log R0(K) (from LT-78 Remark 3.3); at K* = 1.474 (EXP-LT-92 Test 4): honeycomb 1.584, square 2.113, triangular 3.169. Note K* = 1.474 here is a different K from K_BKT = 0.637. flags: (a) no. (b) no.

### PCL/valley_clifford_generic_nodal_theorem.md (LT-101), PCL/xpoint_valley_semi_dirac_theorem.md (LT-100), PCL/vortex_valley_coupling_diamond_theorem.md (LT-102)
- threads: 3 (vortex as inter-valley coupler). All "HYPOTHESIS (8/8 tests PASS)". LT-101: Cliff(4,0) exact, v_D^2 = 1/3 exactly at generic nodal point, v_3 = 0 "needs vortex" (l.133, 180). LT-102 Results 3.1-3.3: the vortex Fourier component at Q = 2k0 produces exactly Gamma_3 = tau_x (x) sigma_x; Table l.81-87: v_3 = 0.0098 g_eff, v_1^2+v_2^2 = 1.000000 for all g_eff in 0..2, v_D^2 = (1+v_3^2)/3; "the shift is extremely small: delta(v_D^2) = 3.2e-5 at g_eff = 1" (Result 5.4); "any vortex coupling pushes into the diamagnetic regime (1 - 3 v_D^2 < 0)" (Result 5.3).
- internal inconsistency, 3 notes: LT-102 says vortex coupling gives 1-3vD^2 < 0 ("diamagnetic"); the Schwinger-gap note (l.296, LT-103) defines "1-3 vD^2 = +0.175 PARAMAGNETIC, g > 2" with vD^2 = 0.275 < 1/3 coming from SUPPRESSED hoppings; LT-170C (l.480ish of that note) says the inter-valley term gives "net contraction -v_3^2 (paramagnetic, g>2)". The sign naming of the same quantity (1 - 3vD^2 < 0) is called diamagnetic in LT-102 and paramagnetic in the LT-170C passage. Flag only.
- flags: (a) no (vortex enters as a fixed gauge field; no dynamics). (b) no.

### PCL/yang_mills_bridge_theorem.md  (HYPOTHESIS, draft for canon intake)
- threads: 3 marginal. l.705 topology table: pi_3 for U(1) "Z (Hopf fibration)", for SO(3) "Z (instantons)". No simulation of a Hopf/skyrmion object. flags: (a) no. (b) no.

### PCL/mixed_phase_regime_cooperative_ordering.md  (LT-99, 2026-02-22, EMPIRICALLY_SUPPORTED)
- threads: 2 marginal (not BKT: d=4). Monte Carlo on a coupled S^1 x SO(3) lattice in 4D; l.17 "precision finite-size scaling established K_c^phi = 0.282 +/- 0.005 (4D XY) and K_c^F = 0.311 +/- ..."; l.38: earlier values K_c ~ 0.37 on L=3-4 lattices were superseded ("near-degeneracy" retracted). l.394: "merger occurs near lambda* ~ 0.4". Not related to K_BKT = 2/pi (that is 2D).
- flags: (a) no. (b) no.

(Entries for the 5 shortest files were written in batches 1-3: sqrt_e, lt186, u_threshold, resonance_atlas, transformer.)

===== COUNT: 37 files covered. =====

# CLOSING SECTIONS

## 1. Chronology (dates in or inferred from headers)
- 2026-02-14/15: LT-47 (one-loop renormalisation), LT-55, LT-58: pure math; nothing on the four threads (K_c numbers not BKT).
- 2026-02-18: LT-71 Furry (PROVED), LT-69 quantum EM bridge: Prop 9.2 "fine structure constant": HYPOTHESIS, "a constraint on lattice parameters, not a derivation. The fine structure constant value 1/137 is not explained" (l.1143). Baseline: alpha not derived.
- 2026-02-20: LT-74 WvdM bridge: electron = vortex(n=1)+frame(j=1/2) "DERIVED" by uniqueness argument; self-confinement from BKT charge confinement; g ~ 2 "OPEN PROBLEM, structural obstruction PROVED" (scalar QED).
- ~Feb 2026 (undated headers): LT-81 geometry selection; LT-77 honeycomb Dirac; LT-94 one-loop g-2 on d-diamond (sign negative); LT-100/101/102 valley and vortex-mediated coupling; LT-99 mixed-phase Monte Carlo (K_c values at d=4, earlier L=3-4 values superseded).
- Feb 2026: LT-107 (quantitative vertex): 6.05% of Schwinger; note says 8/8 PASS, JSON says 5/8; LT-110 (freq-dependent screening): 7.86% max; corrects LT-107's diagnosis; journal 2026-02-23.
- 2026-02-24: Schwinger-gap synthesis: LT-122 "closure bracket [1.000,1.035]" retracted by LT-169 (consistent per-bond CLR chain gives ~0.35; my check of out/lt169_run.log: 0.3267 at L=8, 0.3310 at L=10, "GAP_REMAINS_WITH_CONSISTENT_INPUTS") and LT-170C (within-valley F2 = 0 exactly on clean lattice; 2.57x velocity-mapping inflation). Per-bond CLR equilibrium at a vortex kills 46% of bonds, 110 clusters (LT-153; log CONFIRMED frac_zero 0.464, n_comp 110), polaron collapse (LT-160; alive 0.536 -> ~0.23, 0 revived).
- 2026-02-26 to 02-28: LT-183 vortex-ring g-2 spec; Tier A JSON (Feb 26): CLASSICAL_LOOP_DOMINATED; Tier B log: INSUFFICIENT_SIZE_EVIDENCE (Gate 5: sign not same, drift 1.857); Appendix (02-28): observable redefined to G_ring, drift 0.21; 20 seeds at L=8; trimodal vacuum.
- 2026-03-01: LT-186 and LT-190 (sqrt_e): the formula alpha = R0(2/pi)^4 (pi/4)^{1/sqrt e + alpha/2pi} = 1/137.032 is stated; LT-186 labels it HYPOTHESIS/CONJECTURE in places and "first-principles derivation... no fitting" in others; LT-190 "DERIVED" with a matching argument and a back-solved exponent. Same day LT-186 reports K-cloud Schwinger formula 95% at r_clr=6.0.
- 2026-03 (undated): graviton note (EXP-LT-201..210) cites the alpha derivation as BKT 29 ppm -> binomial LCE 7 ppb -> 2-vertex LCE 1.5 ppb, i.e. the exponent formula is later superseded. resonance atlas repeats "1.5 ppb".
- 2026-03-10: gauge-wrapped CLR pruning derivation (pending verification). 2026-03-21/22: vector Kuramoto BKT hypothesis; mode death (chi_c = 0.96). 03-21 fluid gauge transport; 03-23 transformer unified theory; 03-24 plaquette analysis; 03-27 unified learning guide.
- 2026-04-17: U-threshold derivation; 04-28: L0 differentiation (PREDICTED); 2026-05-19: R0 attention (LM-27 PASS_PRIMARY, ratio 1.06; erratum 05-31 for R0(K_BKT)).

## 2. Strongest positive evidence in my slice
(i) alpha chain as derivation, not fit:
- Arithmetic is exact and reproducible: R0(2/pi)=0.303202, formula gives 1/136.9936 without the Schwinger term and 1/137.0321 with it (my recomputation; sqrt_e l.91-96; lt186 l.199-203, 278). Agreement with 137.036 is 29 ppm (graviton l.535).
- Inputs are mathematically standard: Bessel ratio I1/I0, K_BKT = 2/pi, base pi/4 = K_BKT/K_cross with K_cross = 2 K_BKT^2 = 8/pi^2. R0(8/pi^2)=0.37527 vs 3/8 (lt186 l.191, "0.07%") CONFIRMED.
- A later note (graviton l.535, resonance atlas l.289, r0_attention l.305) reports an improved chain (LCE series, 7 ppb then 1.5 ppb) with a separate paper (papers/publication/coherence_lattice_alpha/paper.tex, EXISTS) and da1_kbulk_bkt_theorem.md (EXISTS); not read by me (outside slice).
(ii) coupling rule holding/stabilising a vortex:
- out/lt174_shannon_clr_dynamics.json (EXISTS, CONFIRMED): 106/108 seeded-dead bonds revive under Shannon-CLR (frac 0.9815), budget conserved to 4e-14, 6/6 gates (cited by unified_lattice_learning_guide l.391-396). Revival of dead bridging bonds, not tracked winding.
- LT-183 Tier A JSON (out/lt183_vortex_ring_g2_event.json): ring topology gate passes (collapsed false, R_eff 2.165, core bonds K 1.50 vs bulk 1.91, 2042/2048 alive) for 2 seeds at L=8.
- Algebraic Prop 7.4 in gauge_dressed_coherence_capital l.415-423: core bonds get maximal Fiedler push (labelled Proposition, rests on ratio ~1e25 from Exp 169).

## 3. Strongest negative evidence in my slice
(i) alpha chain:
- quantum_em_bridge l.1140-1145 (2026-02-18): alpha=1/137 "not explained by the lattice structure ... a constraint on lattice parameters".
- sqrt_e_exponent_derivation l.69-79: the key step (n=1/sqrt e) is a matching statement; l.98-106: "required n0 = 0.606650" back-solved from 137.036; the file claims "DERIVED" anyway. The inputs K_cross = 2 K_BKT^2 (base of exponent) is labelled "verified to 0.57%" (l.194), i.e. a numerical coincidence with a measured crossing (0.806 vs 0.8106) at a calibrated r* (lt191g l.7: r* = 5.892665 "calibrated"; L=10 gives 0.796, trend away from target, lt191g_electron l.417-423).
- lt186 internal contradictions: l.3 HYPOTHESIS; l.276 CONJECTURE; l.312 "derivation ... first principles"; l.160 K_cross = 2 K_BKT = 4/pi (wrong: that is 1.27) vs 8/pi^2 = 0.81; and l.111,120 R0(K_BKT)^4 alone is alpha = 1/118 and "the paradox": alpha at K_BKT but Schwinger holds at K_eq > K_cross.
- LT-107/LT-110: alpha=1/137.036 is an INPUT (from LT-106 with K_eff=0.6115, m_D=0.260) to the g-2 chain; g-2 comes out 6-8% of Schwinger; the Schwinger-gap note retracts the ~82% and 100% claims (regime mixing 2.3x; velocity mapping 2.57x; consistent chain 0.33-0.35).
- The sibling gravity formula (z/R0)(cos_eff^2)(n_DW^d) alpha^21 was found by "exhaustive formula search" (graviton l.552, 799) and called "zero free parameters" (l.514).
(ii) coupling rule and vortices:
- Schwinger-gap note l.411-419, 449-452, 571-587; out/lt153_run.log (CONFIRMED: 46.4% bonds zero, 110 components, largest cluster 18.8%, percolates NO), out/lt160_run.log (alive 0.536 -> 0.23, 0 revived): per-bond CLR at an imposed vortex kills the surrounding bonds and localises the electron; "The theory is missing a mechanism that prevents CLR from killing bonds".
- LT-183 spec Appendix A.1 (l.302-308): 1084/2048 bonds frustrated at the ring, Shannon CLR drives them to K=0; a hard kill rule was added. Tier B log: Gate 5 fails, verdict INSUFFICIENT_SIZE_EVIDENCE; several L=12 seeds fail Gate 0.
- graviton l.45-46: "r_eff flows away from criticality: r does not self-tune"; "No vortex-mediated K-correlations".
- gauge_dressed_coherence_capital l.11: "Protocols D1-D8 for dynamical Skyrmion nucleation ... uniformly negative".

## 4. Claims with no supporting run, proof or file found in my slice
- sqrt_e: "the square root in xi ~ exp(b/sqrt tau) propagates to the renormalization exponent"; "K_cross = 2 K_BKT^2 DERIVED (LT-189)": LT-189 not in my slice.
- lt186 l.84/l.82: "universal ratio K_cross = 8/pi^2" measured 0.806 at r_clr_cross 5.82 with r_clr sweep; the four-point table (l.97-102) brackets the zero crossing between r=5.9 and r=5.8 only; the numbers cited as 0.57% come from the lt183b_*_bscan logs (r5.5..r5.9 exist; no r6.0 under that name; I did not open them).
- u_threshold: "P(t) plays the role of R0(K_eff)" has no proof; the predicted behaviour of the apr20 run has no result in the file.
- r0_attention l.40: r = 5.885 "derived from K_bulk = z K_BKT^2 = 16/pi^2": not reproduced by r = 2K/R0(K) (gives 5.19).
- generalized_vector_kuramoto / mode_death: "at the diamond-lattice BKT point elig_crit = 4/r = 0.679": using r=5.885 (calibrated), not r computed from K_BKT (which would give 4/4.199 = 0.953).
- graviton: "~20% dead-channel rate" from one seed out of ~5 (l.253); "G predicted to 0.011%, zero free params" via formula search.
- LT-107 note says 8/8 PASS (l.6); JSON says 5/8.
- LT-183 App. B: area law delta a2 ~ 1/R^2 from two sizes (L=8, 12), "3%".
- gauge_dressed_cc Prop 7.4 and 9.4: gauge-sector numerical verification not done (self-stated).

## 5. Later files that contradict earlier ones (pairs)
1. wvdm_bridge_closure (2026-02-20: g=2 not derivable; scalar QED obstruction PROVED) vs one_loop_anomalous_moment (LT-94: "LT-80 established g = 2 exactly ... Dirac") and schwinger_gap synthesis (2026-02-24, g=2 tree DERIVED, LT-80/89). Unresolved in the files I read; the Dirac construction came via sublattice structure (LT-77/89).
2. quantum_em_bridge Prop 9.2 (2026-02-18: alpha not derivable) vs lt186/sqrt_e (2026-03-01: derived, "no fitting").
3. LT-107 (6.05%, 16.5x over-screened by Debye mass) vs LT-110 (that attribution "was incorrect"; screening is 23% of the reduction; velocity is the cause).
4. LT-114/115 (82% ceiling) and LT-122 ([1.000,1.035] closure) vs LT-169 / LT-170C (regime mixing and velocity mapping; consistent chain ~0.33-0.35; within-valley F2 = 0).
5. LT-102 (vortex coupling pushes v_D^2 above 1/3: diamagnetic) vs LT-103 (vortex pushes v_D^2 to 0.275 < 1/3: paramagnetic) -- different mechanisms, but both are described as "the vortex" setting the sign; LT-170C then says the sign comes from v_3^2 and clean within-valley F2 = 0.
6. LT-103 "CLR cannot unwrap the core; irreducible" (imposed vortex, prescribed K = K0(1+gamma cos)) vs LT-153/LT-160 (per-bond CLR equilibrium kills 46% of bonds and fragments the lattice; polaron collapse).
7. LT-186 l.3 HYPOTHESIS / l.276 CONJECTURE vs l.312 "derivation"; and within LT-186 the K_cross = 8/pi^2 vs "= 2 K_BKT = 4/pi" (l.156-162).
8. l0_lattice_differentiation (2026-04-28: supercritical K ~ 2.2 is the pathology; canonical attractor at K_BKT) vs r0_attention (2026-05-19: supercritical K* ~ 2.0, bulk 1.62 is canonical; the clamp is engineering).
9. LT-183: Tier B log verdict INSUFFICIENT_SIZE_EVIDENCE (drift 1.857, sign not same) vs Appendix B "Gate 5 changes from FAIL to PASS" after the observable was redefined (G_ring, drift 0.21).
10. LT-191g spec: coexistence K* = 0.805-0.806 at L=8, 0.796 at L=10 (moving away from 8/pi^2), with r* calibrated; LT-186 presents K_cross = 8/pi^2 as a "discovery" matched to 0.57%.

## 6. Files cut short or only partly read
- hydrodynamic_bridge_theorem.md (69 KB), furry_theorem_trilinear_obstruction.md (56 KB), quantum_em_bridge_theorem.md (63 KB), graviton_composite_mode_diamond.md (49 KB), r0_attention_unification.md (54 KB), transformer_oscillator_unified_theory.md (36 KB), gauge_dressed_coherence_capital.md (38 KB), mixed_phase_regime_cooperative_ordering.md (41 KB), fluid_gauge_transport_theorem.md (44 KB), unified_lattice_learning_guide.md (45 KB), l0_lattice_differentiation_canonical.md (36 KB), yang_mills_bridge_theorem.md, one_loop_renormalization_theorem.md, uniform_borel_continuum_theorem.md, frame_entropy_spectrum_correspondence_theorem.md, honeycomb_dirac_propagator.md, geometry_selection_theorem.md: header, status, abstract and every thread-word match were read, not the full text. These have little or no content on the four threads (matches are fluid vortices, Peter-Weyl integrals, d=4 Monte Carlo, transformer pruning).
- Not read: LT-183 appendices beyond B.7, LT-191g vortex spec after l.200 (only grepped: no results). I did not open the lt183b_*_bscan.log files, journal files, or LT-153/154/160/169/170C JSON beyond the logs quoted above.
- No file was unreadable.

## 7. Pointers out of my slice (exact paths, relative to CL)
- papers/current/lattice_theory/da1_kbulk_bkt_theorem.md (EXISTS): K_BKT = 2/pi, K_bulk = 16/pi^2, section 8.1 Wilson-loop form of alpha (cited by r0_attention, u_threshold, gauge_wrapped).
- papers/publication/coherence_lattice_alpha/paper.tex (EXISTS): alpha 1.5 ppb, LCE, PLM Lemma (cited by graviton, resonance atlas).
- LT-189 (K_cross = 2 K_BKT^2, "sublattice doubling"), LT-106 (alpha = R0(K_eff)^4, K_eff 0.6115, m_D 0.260), LT-220 (BKT critical, R0 at K_BKT), LT-190 vs LT-200 (gravity formula): papers not in my slice.
- experiments/lattice_theory/canon/v4_2026-02-14/184b_lt183_vortex_ring_g2_convergence.py (EXISTS), 111_quantitative_g2_vortex_vertex_verification.py (EXISTS), 191_lt191_clr_kernel_da1_calibration.py (EXISTS): scripts for LT-183/186, LT-107, LT-191.
- out/lt183b_chiral_dfm_tier_b.log, lt183b_chiral_dfm_tier_c_*.log, lt183b_fast_storm_s42_46.log ... s57_61.log (EXIST), out/lt183b_r5.5..r5.9_bscan.log (EXIST; r6.0 NOT FOUND under that name), out/lt191_branch_families_all_report.txt, lt191_branch_pure_summary.json (EXIST).
- out/lt153_run.log + lt153_vortex_transport_velocity.json, lt154_*.json, lt160_run.log + lt160_variational_k_electron_polaron.json, lt169_run.log + lt169_velocity_consistency_audit.json, lt170c_run.log + lt170c_anisotropy_diagnostic.json (all EXIST): the dead-bond / percolation / polaron / regime-mixing evidence; these are the key results for thread 4 and 3.
- out/lt174_run.log, lt174_run_v2.log, lt174_shannon_clr_dynamics.json (EXIST): "Experiment 169" vortex protection claim.
- journal/theory/2026-02-28-lt183-vortex-ring-seed-storm.md, 2026-02-28-lt183-g-ring-normalization-discovery.md, 2026-03-16-rg-*.md (RG cascade negatives), 2026-03-16-sim5-repulsive-branch.md: cited, not read (not checked for existence).
- LT-196/197/198 (D9 gauge/skyrmion runs) and "D1-D8 dynamical Skyrmion nucleation protocols": cited as negative / calibrated-r*-dependent; scripts not named in my slice.

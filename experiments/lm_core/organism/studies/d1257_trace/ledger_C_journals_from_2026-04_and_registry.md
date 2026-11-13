# Ledger C: journals from 2026-04 and registry (reader C)

CL = /Users/parzival/workspace/oneirocom/project89/wayfaring/06_intelligence/coherence_lattice
Paths relative to CL. Order: journal by date first, then papers/docs, then registry.
Flags: (a) vortex/winding/knot persisted while couplings adapting; (b) bears on how much of alpha chain is derived.

## Part 1: journal 2026-04-03 and 2026-04-04

### journal/theory/2026-04-03-alpha-derivation-chain-closed.md (2026-04-03)
- Threads 1,2,3,4. Kind: summary/session note. Status label: "Claim level: PROVED (all 14 steps)" (l.5), LT-214.
- Claims: "α ... is derived from zero free parameters through a 14-step chain where every step is either proved, derived from proved components, or standard textbook physics" (l.84). Result "1/α = 137.035999 (1.5 ppb), g = 2.002319304355" (l.43).
- Table l.26-41, own labels per step: 1 diamond selected (5 filters) PROVED; 2 cos_eff=2/3 PROVED; 3 G_diff=1/z PROVED; 4 base=pi/z PROVED; 5 sigma^2=1/2 PROVED; 6 n=1/sqrt(e) DERIVED; 7 V=R0(2/pi)^4 EXACT; 8 CLR -> K_BKT (vortex-dressed SOC) PROVED (Thm + Fiedler Prop); 9 K_bulk=16/pi^2 PROVED; 10 alpha_BKT formula DERIVED; 11 c1 binomial LCE DERIVED; 12 delta c2 dumbbell LCE DERIVED; 13 VP integral STANDARD; 14 QED->g STANDARD.
- Step 8 "closed today through the Fiedler sensitivity-weight anticorrelation bound" (l.84): F_core/F_bulk ~ (w0/eps)^2, "Verified numerically over 4 decades on bottleneck graphs" (l.20). A proposition about a weighted graph Laplacian eigenvector, not a simulation of a vortex.
- "Dual attractor" (l.53-57): Shannon-only CLR K -> K_eq ~ 2.10 on all lattices; Shannon+Fiedler K -> 16/pi^2 ~ 1.62 "in the vortex sector". Source scripts named (l.62-70): alpha paper scripts clr_bkt_convergence.py (2D square lattice), diamond_clr_convergence.py (3D diamond), fiedler_proof.py, alpha_137_verification.py. Companion paper papers/publication/clr_bkt_soc/.
- 5th diamond filter: "vortex persistence requires d>=3. In 2D, point vortices annihilate by diffusion (confirmed: all vortices gone within 1000 steps on square lattice)" (l.51). Combined with d<=3 -> d=3.
- R0(2/pi) ~ 1/(2 sqrt e): "gap = 207 ppm. NOT an identity. NOT used in derivation" (l.59-60).
- No inputs listed as fitted/chosen in this file; it does not discuss which inputs are measured vs chosen. LCE steps 11-12 (c1 binomial, delta c2 dumbbell) are labelled DERIVED; the file does not say whether the numbers were found numerically first and then matched (see 04-04 koide-status-honest l.58 which says the alpha LCE was "understood analytically AFTER the numerical value pointed to the binomial structure").
- Evidence pointers: scripts exist in papers/publication/clr_bkt_soc/scripts (clr_bkt_convergence.py, diamond_clr_convergence.py, fiedler_drain_analysis.py, fiedler_proof.py): EXISTS (not opened; outside my slice). Registry LT-214 (see registry section).
- Flag (a): no (the 2D annihilation statement is a claim about persistence without CLR; the 3D "vortex sector" K result has no persistence record here). Flag (b): YES (this is the file asserting 14/14).

### journal/theory/2026-04-04-koide-BREAKTHROUGH-22ppm.md (2026-04-04)
- Threads 1,2. Kind: derivation/hypothesis note. Label: HYPOTHESIS.
- Claims Koide Q to 22 ppm: "Q = 0.666681 (physical 0.666660)" (l.116, gap l.117). Formula M(j) ~ exp(-pi/sqrt(R0^2 j(j+1)/K_BKT)) * (R0^2 j(j+1)/K_BKT)^(z R0^4) (l.96); j=(1/2,3/2) e, mu; "j-mixing (52% j=9/2, 48% j=11/2) for tau" (l.108). mu/e 206.72 vs 206.77; "tau 3477.2 ... 0.00% (by mixing)" (l.113) i.e. tau matched by choosing the mixing fraction (fitted/back-solved). Leading term alone mu/e=195.8 (5.3% error) (l.127).
- Open questions (l.131-135): what selects tau mixing; sub-leading exponent z R0^4 "needs a rigorous derivation ... compelling but not a proof".
- No scripts named. Flag (a) no. Flag (b) no (lepton masses, but reuses R0, K_BKT, V from alpha chain as inputs and claims the same constants: "The same lattice constants that determine alpha also determine the lepton mass ratios" l.149).

### journal/theory/2026-04-04-koide-bkt-amplification-positive.md (2026-04-04)
- Threads 2,3. Kind: experiment-style note (inline computation). Label: HYPOTHESIS.
- One-parameter model M(j) ~ exp(-pi/sqrt(eps j(j+1)/K_BKT)), "eps = 0.0921 (the frame dressing strength)" which "Currently ... is fitted" (l.201). j=(1/2,3/2,11/2): mu 194.6 (-5.9%), tau 3477.7 (+0.01%), Q=0.672 (l.164-172). "j = 11/2 for the tau is unexpected and needs explanation" (l.191).
- Mentions vortex core SU(2) gauge links and Skyrmion (LT-197) as possible mechanisms; no vortex simulation. Related: LT-215 (falsified cross-section).
- Scripts: koide_d9_protocol.py; "Fine scan: inline computation (to be extracted into script)" (l.222): no script for the numbers in table.
- Flag (a) no. (b) no.

### journal/theory/2026-04-04-koide-cross-section-negative.md (2026-04-04)
- Threads 2,3,4. Kind: experiment write-up. Label: INFORMATIVE NEGATIVE.
- Experiment koide_d9_protocol.py, "3D diamond lattice L=8 (N=1024, 2048 bonds)" (l.227). Two phases: Kuramoto bootstrap (LT-196) "circulation omega ~ atan2(y,x)/(2 pi) nucleates pi1 vortex with W=1 at step 90-120"; then Shannon+Fiedler CLR "co-evolves K-field around established vortex topology" (l.238-242). Tested axes x,y,z.
- Numbers (l.250-252): axis x W=2 K_bulk 2.023 dead 0.0% Q 0.333; y W=1 K_bulk 1.978 dead 1.4% Q 0.334; z W=1 K_bulk 2.027 dead 0.3% Q 0.333; theta_K ~ 90 deg vs physical 61.1; masses 1:1:1. Verdict: cross-section K_eff identical; "The isotropy is too perfect" (l.265). Rules out K_eff-projection generation mechanism.
- Code check (I read the script, did not run it): papers/publication/coherence_lattice_alpha/scripts/koide_d9_protocol.py. Stage 0 kuramoto_bootstrap: phases free, fixed driven frequencies omega = omega_gradient*arctan2(dy,dx)/(2pi), coupling 2.0 (fixed uniform K), dt 0.1, 300 steps; update `theta = (theta + dt * (omega + torque)) % (2*np.pi)`. Stage 1 clr_coevolve: phases free with omega still applied (`torque += omega`, `theta = (theta + dt_phase * torque) % (2 * np.pi)`), K adapted PER BOND by `K_dot = mod.shannon_clr_Kdot(K_arr, cos_dth, ei, ej, N, v_2, lambda_2, degree, eta, lam, fiedler_sens=fiedler_ema, dead_mask=dead_mask)`, `K_arr = np.clip(K_arr + dt_K * K_dot, 0.0, 100.0)`; starts K=0.01 uniform; eta=1.0, lam=eta/r_clr, r_clr=5.893; 20000 steps, prune after 3000 (K<1e-6 and cos<0 -> dead). L=8. NO winding measurement after Stage 1 in the script (final winding is returned only from bootstrap, l.169). So whether the vortex survived the 20000 CLR steps is not measured. No fixed-uniform-K control run in this script for the CLR phase.
- Result file papers/publication/coherence_lattice_alpha/scripts/out/koide_d9_measurement.json: EXISTS and CONFIRMED (L=8, r_clr 5.893; axis0 W=2 step_nucleated 70 K_bulk 2.0232 n_dead 0 Q 0.33334; axis1 W=1 n_dead 29 (=1.4% of 2048) K_bulk 1.9776; axis2 W=1 step 90 n_dead 6). The note cites `scripts/out/koide_d9_measurement.json` (relative to the alpha paper dir): that is the same file.
- Flag (a): unclear (vortex nucleated by driven frequency profile; the omega drive persists during CLR so it is a driven vortex; no post-CLR winding measured). (b) no.

### journal/theory/2026-04-04-koide-epsilon-equals-R0-squared.md (2026-04-04)
- Threads 1,2. Label: HYPOTHESIS (strong numerical signal). Depends LT-214, 215, 43, 196.
- Claim: "eps = R0^2 = I1(2/pi)^2/I0(2/pi)^2 = 0.09193. Fitted value was 0.0921. Gap 0.18%" (l.14-15). Predicts mu 195.8 (-5.3%), tau(j=11/2) 3510 (+0.9%), Q=0.6726 (l.31-37). Notes "Every quantity is derived. No fitting" (l.27) while j-values are chosen (j=11/2 "needs explanation" l.68). Compares to the alpha pipeline: "0th order 1/alpha_BKT = 137.032 (29 ppm); c1 binomial -> 6.9 ppb; delta c2 dumbbell -> 1.5 ppb" (l.56-58) -- the only place in this batch giving the intermediate alpha numbers: tree R0^4; 1/alpha_BKT=137.032 (29 ppm); +c1 -> 6.9 ppb; +delta c2 -> 1.5 ppb.
- Scripts: koide_d9_protocol.py (phase sector, "FALSIFIED"); "Inline computation for BKT amplification scan (to be extracted)". 
- Flag (a) no. (b) yes, slightly: records the stage-wise alpha numbers 29 ppm -> 6.9 ppb -> 1.5 ppb.

### journal/theory/2026-04-04-koide-j-equals-5-tau.md (2026-04-04)
- Threads 2. Status: HYPOTHESIS. Full formula with sub-leading exponent z R0^4; j=(1/2,3/2,5). mu 206.72 (-0.02%), tau 3503 (+0.75%), Q=0.66743 (+1144 ppm) (l.19-22). Exact j_tau 4.97 so integer 5 chosen "nearest INTEGER" (l.26); table compares triplets (l.38-40). "ALL from diamond lattice geometry: eps=R0^2=0.09193, alpha_sub = z R0^4 = 0.03381, K_BKT=2/pi, z=4" (l.44-48). No script. Flag (a) no; (b) no.

### journal/theory/2026-04-04-koide-muon-gap-is-fundamental.md (2026-04-04)
- Threads 2,3. Status: OPEN. Muon 5.3% gap cannot be closed by j_tau, uniform eps, polynomial j (l.10-14); exact j_tau=5.12 in this note vs 4.97 in j-equals-5 note (internal inconsistency between two same-day notes). Proposes BKT sub-leading term c2*sqrt(dK) (l.30-36). "D9 Confirmation: cos_dressed = 0.6661 ~ 2/3" (l.50-52). Scripts: measure_vortex_mj.py ("D9 run, vortex nucleated but state not fully saved") and "out/d9_L8_s42_dfB.json".
- Evidence: out/d9_L8_s42_dfB.json EXISTS (not opened, CL/out/ path). Flag (a) unclear ("vortex nucleated but state not fully saved"). (b) no.

### journal/theory/2026-04-04-koide-status-honest.md (2026-04-04, end of session)
- Threads 2. Status: OPEN. Honest assessment: eps=R0^2 "Derived, not fitted. Matched to 0.18%" (l.10); tau 0.9%; Q 0.673 (l.14); list of seven ruled-out muon-gap mechanisms (l.26-32); core problem: single parameter eps, two ratios (l.36-42). "The situation is analogous to where the alpha derivation was BEFORE the LCE ... The LCE corrections (binomial, dumbbell) closed it to 1.5 ppb ... the α LCE was understood analytically AFTER the numerical value pointed to the binomial structure" (l.56-58). This is a direct statement that the alpha LCE structure was inferred from the numerical value. Flag (a) no. (b) YES (process statement about LCE steps 11-12).

### journal/theory/2026-04-04-koide-three-generations-from-diamond-paths.md (2026-04-04)
- Threads 3 (minor). Status: HYPOTHESIS (topological selection rule). Generation = j_max = n/2 for path class with n bonds: 1 bond (j 1/2), 3 bonds (3/2), double plaquette n=10 (j 5), 4th n=14 (j 7). Weights R0^n (l.14-17). Says suppression between gen 3 and 4 is R0^4=V (l.31). Rule fits j=(1/2,3/2,5) after the j=5 note the same day. No script. Flag (a) no. (b) no.

## Part 2: journal 2026-04-05 and 2026-04-06

### journal/theory/2026-04-05-diamond-chemistry-vision.md (2026-04-05)
- Threads 2,3,4 (minor). Kind: plan/vision. Label: "VISION + EXPERIMENTAL PLAN". Registry LT-217 (D9 protocol, EMPIRICALLY_SUPPORTED), LT-218 (proton mass from hedgehog, DERIVED, 4.9 ppm) (l.117-118).
- Claims chain "(proven this session)" l.7-20: z=4,d=3 -> K_BKT=2/pi, R0=0.303, V=R0^4 -> alpha=1/137.036 (1.5 ppb); m_mu/m_e=206.72 (229 ppm); m_p/m_e=1836.16 (4.9 ppm); m_tau/m_e=3478 (156 ppm); Q=2/3 (46 ppm); G=6.674e-11 (6.7 ppm). "All from two integers. Zero free parameters." (l.20).
- Vortex claims: "Vortex nucleates INDIVIDUAL Skyrmions" (l.31); "Hydrogen = D9 ... Vortex (electron) nucleates Skyrmion (proton). They're co-located"; "Independence = ionization" (l.33-36); "Deuterium = vortex-antivortex pair ... M_sky(deuterium) = 1.92 x M_sky(single)" (l.38-41). A9' transmutation protocol (noise/anneal) is a plan, not run here.
- Binaries named: lattice_engine/src/bin/hydrogen.rs, deuterium.rs EXIST (ls of src/bin). No run parameters here (see master journal).
- Flag (a): unclear (claims Skyrmion survives noise because of gauge confinement; no run in this file). (b) no (re-lists chain numbers).

### journal/theory/2026-04-05-kuramoto-not-mc-bkt-operating-point.md (2026-04-05)
- Threads 2,3. Label: CRITICAL INSIGHT. Kind: experiment note / methodological finding.
- Claim: Phase MC (Metropolis) gives I_phase 0.76, cos_dr 0.89, K_frame 5.4, and a "topological CONDENSATE: M_sky/N = 0.027 regardless of seeds ... Confirmed at L=8,12,16,24,48" (l.16-18, 62-71). Kuramoto "circulation frequencies enforce vortex winding" gives I_phase -> R0 = 0.303, cos_dr -> 2/3, K_frame = K0*0.303*0.667 = 1.62 = K_bulk = 16/pi^2 (l.21-25). Key line: "The BKT transition requires the vortex to PERSIST -- Kuramoto enforces this via omega_i" (l.34); "Without persistent vortex, phases over-order and K_frame >> K_bulk" (l.35).
- The four "self-consistency equations" (l.41-46): K_phi = 2/pi; I_phase = R0(K_BKT)=0.303; cos_dr = 2/3; K_frame = K0*I_phase*cos_dr = 16/pi^2. "These four equations are NOT independent -- they're the self-consistent BKT solution" (l.48). Note K_bulk = 16/pi^2 is stated here as K0 x 0.303 x 0.667 with K0 = 8 implicit (0.303*0.6667*8 = 1.617); K0 is not defined in this file.
- Evidence (l.53-60): cos_dr measurements at L=8 sweeps 200-2000: 0.809, 0.702, 0.673, 0.607 ("overshooting"), final "cos_dressed = 0.668 ~ 2/3". Only one sample list; the run drifted through and past 2/3 (0.607) before the quoted value.
- Persistence: here vortex persistence is by fixed driven frequencies omega_i, not by the coupling rule. Flag (a): YES in a negative sense (documents that persistence was enforced by external drive; no K-adaptation-only persistence). (b) no (K_bulk=16/pi^2 appears as an outcome of an operating-point equation set, with the 2/3, R0 inputs from theory).
- Cited script lattice_engine/src/bin/proton_mass.rs: not checked in this reading (Rust source outside my slice). `ls lattice_engine/src/bin` list I printed was truncated at 50 lines; hydrogen.rs, deuterium.rs, genesis.rs present.

### journal/theory/2026-04-06-derived-noise-bkt-feedback.md (2026-04-06)
- Threads 2,3. Label: DERIVED (proposed LT-219). Kind: derivation.
- Formula D(t) = pi * K_eff(t) * Phi(I_phase), Phi = max(0,(I_phase - R0)/(1-R0)), R0=I1(K_BKT)/I0(K_BKT)=0.303202. "Zero free parameters. All inputs measured from current state or derived from BKT" (l.18). Steps: E_pair = pi K; D_BKT = pi K_BKT = 2.0 "exactly" (l.37); Phi is a chosen linear interpolation ("Smooth interpolation between" l.62; no derivation of its form -- CHOSEN); feedback loop description. Numeric table at K_eff=4.0 (l.100-108): Phi=0.139 at I=0.4, D=1.75 etc.
- Claims noise formula "gives" A9' cycling; "Topology protection: S1 no barriers vortices disrupt easily; SO(3) frame barriers 0.02-0.43 Bessel units -> Skyrmions survive" (l.70-74) -- asserted, no run here.
- No script named ("to be added to transmutation binary"). Flag (a): no. (b) no.

### journal/theory/2026-04-06-lattice-visualizer.md (2026-04-06)
- Threads 3 (minor). Kind: tool description. Three.js visualizer lattice_engine/viz/index.html, L=8 1024 nodes, frames from `universe --dump`. Shows phase hue winding, K brightness. Nothing on results. Flag (a) no (only mentions "Vortex core detection" as next step). (b) no.

### journal/theory/2026-04-06-session-master-journal.md (2026-04-05 to 06; status LANDMARK SESSION; LT-217..221)
- Threads 1,2,3,4. Kind: summary + some run results.
- Rust D9 bug fixes (l.29-50): (1) rotation sampling (accept 20%->50%); (2) gauge link V_ji = V_ij^T -- "cos_dressed was systematically biased high. After fix, equilibrium cos_dressed drops to the theoretically predicted 2/3" (l.41) (i.e. a bug fix is credited with bringing 2/3 about; fix decided in light of target); (3) Wilson term beta_W=2.0 added, "<W> ~ 0.62".
- Phase 3 mass spectrum (l.86-119): proton = hedgehog j(j+1)_eff = z*j_mu(j_mu+1) + z*V*(1+K_BKT*eps) = 15.000 + 0.0338 + 0.0020 = 15.036; m_p/m_e 1836.16 vs 1836.15 (4.9 ppm). Table: muon 3.75 -> 206.72 (229 ppm), tau 29.72 -> 3478 (156 ppm), Q 2/3+46 ppm. Note the table's tau j(j+1)=29.72, whereas the chain (l.438-ish) says "Tau mass: j=5". j=5 gives j(j+1)=30; 29.72 is the value that fits (same number as "needed 29.72" in the 04-04 j-equals-5 note). Script papers/publication/mass_spectrum_diamond/scripts/mass_spectrum_verification.py: EXISTS; I read lines 1-125: formula M(j)=exp(-pi/sqrt(t)) * t^(z R0^4), t = eps*jj_eff/K_BKT, tau entry ("tau", 5.0, 10, 1, "double plaquette (shared vertex)", 3477.23) and `jj_eff = jj * (1 - n_shared * eps / n_bonds)` for n_shared=1, n_bonds=10, i.e. 30*(1-0.0919/10)=29.72: a shared-bond shrink applied to the tau only, added after the unshifted j=5 gave +0.75% (see 04-04 j-equals-5 note). The "PDG" reference values are hard-coded in the script. So tau 156 ppm uses a correction not mentioned in the 04-04 notes.
- Phase 7 Genesis (l.199-258): "Clean lattice (all phases = 0, frames = identity, gauge links = identity) + BKT noise formula + CLR dynamics. No seeds." L=48 (N=221,184 sites), 10000 steps (table l.207-217). M_sky -10382 at step 1, crosses zero at step 5000, 5125 at step 10000; cos_dr 1.0 -> 0.702 (step 10000, "5.3% above 2/3", l.228), Wilson 1.0 -> 0.661. 53 "real" particles with |Q|>1; "16,339 particle candidates (|Q|>0.05)" (l.241-243). Claim: "Matter nucleates spontaneously from a clean lattice through BKT physics alone" (l.248). Binary genesis.rs EXISTS; output lattice_engine/out/genesis_l48_enhanced/ : NOT FOUND at that path (CL/lattice_engine/out/genesis_l48_enhanced/ does not exist; may be on the external archive). I did not look for it elsewhere.
- Phase 8 transmutation (4 H on L=16): D=0, "M_sky grew 2.36x WITHOUT noise" (l.268-277). transmutation.rs: not seen in my src/bin listing (listing truncated at 50 lines; not confirmed).
- Phase 4/5: hydrogen "Electron = vortex (W=+-1)", "Proton = Skyrmion nucleated by gauge CLR at vortex core ... co-located: the dead-K zone at the vortex core nucleates the Skyrmion there" (l.126-129). "Independence = ionization: removing the vortex (turning off circulation frequency) tests whether the Skyrmion survives alone. It does, thanks to gauge confinement" (l.131). This is a persistence claim for the SKYRMION (SO(3) frame sector) after the vortex drive is removed, not for the vortex. "Binding energy ... not directly simulated" (l.133). Deuterium M_sky = 1.92 x single (l.148).
- Phase 10 protein folding: constant K with gauge dressing TM=0.043 vs 0.017; Rust full D9 TM=0.062 (l.330-338). Not on threads.
- Proven vs In progress (l.455-480): "PROVEN (from first principles, no free parameters): alpha = 1/137.035999 (1.5 ppb) via BKT + LCE; g ...; All lepton masses + proton mass (< 230 ppm each); Newton's constant G (6.7 ppm); lattice spacing h = 334 fm; BKT noise formula". EMPIRICALLY SUPPORTED: D9 protocol, Skyrmion survival after independence, cos_dr=2/3 at operating point, Wilson <W>~0.62, Genesis, Deuterium, Transmutation.
- Flag (a): unclear/mostly no for K-adapting persistence: vortices in D9/hydrogen runs are held by circulation frequencies (l.64). Genesis has no seeded vortex; its topology is Skyrmion charge M_sky. (b) yes: it repeats the chain claim as "PROVEN", and the lepton tau entry carries an added correction.

## Part 3: journal 2026-04-07 to 2026-04-09, 2026-04-22, 2026-05-29

(The 2026-04-07 to 2026-04-09 entries are almost entirely about transformer/LLM compression. BKT, R0 and "alpha" appear there as analogy or as a name for a threshold. I read each; rows are short.)

### journal/theory/2026-04-07-clr-spectral-deployment-session.md (2026-04-07)
- Threads: keyword hit only (BKT, CLR as pipeline names). Kind: summary of LLM compression/deployment work (SpectralQuant, REAP 21B, MoE memory). Claims "Their Mean Resultant Length R = our BKT order parameter R0" (l.48) and "QK-norm keeps system near BKT transition (by design)" (l.51). No lattice, vortex, alpha or K_bulk content. Flags (a) no, (b) no.

### journal/theory/2026-04-07-variance-is-not-information.md (2026-04-07)
- Threads: keyword only. LLM KV-quantization follow-up; BKT used as analogy ("Softmax = BKT criticality", l.35). Flags no/no.

### journal/theory/2026-04-08-clr-repair-full-session-results.md and 2026-04-08-clr-repair-validated-results.md (2026-04-08)
- Threads 4 only by name (CLR = "Shannon-CLR repair" applied to transformer heads, GPT-2 12x12). Label EMPIRICALLY_SUPPORTED on GPT-2 (6-head prune + 10 CLR steps: delta -0.0302, "125.9% recovery"; adiabatic 3+3+3+3: round 4 diverged). Uses K_dot = -eta*(grad - mean_grad), eta=2.0, lam=0.05. Cites noise formula LT-219 as motivation (validated-results l.56-60). Not a lattice vortex/BKT experiment. Flags (a) no, (b) no.

### journal/theory/2026-04-08-coupling-manifold-corrected-synthesis.md (2026-04-08)
- Threads 2 by analogy. Label CORRECTED. Records a bug: weight assignment via getattr silently failed, earlier "88.9% lossless" results invalid (l.6-18) -- an instance of a retracted result inside the corpus. Defines "BKT-safe" directions via C(K) = -log I0(K) + K R0(K) > C(K_BKT)=0.094 bits (l.52-53); "R0 power hierarchy (Suggestive)" table l.81-86: measured ratios 0.031, 0.043, 0.193, 0.199 expressed as R0^2.9, 2.6, 1.4, 1.35 -- non-integer powers, "Suggestive". Flags (a) no, (b) no.

### journal/theory/2026-04-08-outstanding-experiments.md and 2026-04-08-pipeline-improvements-from-manifold.md (2026-04-08)
- Threads: keyword only (BKT capacity threshold for pruning). Plans. Flags no/no.

### journal/theory/2026-04-08-vector-kuramoto-coupling-manifold-breakthrough.md (2026-04-08, 27 KB)
- Threads 1 (one paragraph) and 2 (analogy). Label BREAKTHROUGH. Joint attention d_eff 1.6-7.5 on GPT-2 (12x64). Only thread content: section "Connection to the alpha=1/137 Derivation" l.161-175: "The BKT framework that predicts d_eff ~ 4 ... also predicts the fine structure constant ... If d_eff_joint ~ 5 is universal ... may be another manifestation ... This is speculative" (l.170-173; "5 = 4 + 1 a coincidence?"). I read lines 1-60 and 150-185 in full and grep-checked the rest (grep for alpha/137/vortex/K_bulk/16/pi/2/pi returned only l.161-164 and 533). Flags (a) no, (b) no (speculative analogy).

### journal/theory/2026-04-09-continuous-clr-sculpting.md, 2026-04-09-dead-head-skip-design.md, 2026-04-09-fiber-bundle-compression-session.md (2026-04-09)
- Threads: keyword only; LLM compression design/results. Read headers and grep hits (l.22, 60, 105 / 83-107 / 48, 93, 162 for BKT). No alpha, vortex or K_bulk content. Flags no/no. (Not read line-by-line in full: judged off-thread after header + keyword grep.)

### journal/theory/2026-04-09-full-context-handoff.md (2026-04-09)
- Threads 1 (one table row) and 2 by analogy. Handoff for compression work. Contains a mapping table "Lattice Physics | Transformer" with row "alpha = R0^4 x ... = 1/137 | d_eff/total ~ R0^3 | BKT at every scale" (l.35) and "The transformer IS a lattice field theory. Not analogous. IS" (l.23). Records bug getattr/accelerate (l.198-200) and broken eligibility-based CLR (l.94-98). R0 power hierarchy repeated (l.215-224). Flags (a) no, (b) no.

### journal/theory/2026-05-29-gravity-prefactor-rigor-investigation.md (2026-05-29)
- Threads 1 (important cross-reference), 3 (one sentence). Kind: review/audit of the gravity prefactor, with statements about the alpha chain. Label DERIVED_AS_CONVENTION for the gravity prefactor alpha_G=(z/R0) cos_eff^2 n_DW^d (1+2 alpha^2) alpha^21 (l.13).
- Statements bearing on the alpha chain (from the "alpha session"): (l.18) "the alpha session is **ahead**: they retired the dumbbell R0^2 for the forced **hexagon R0^6** and proved the l=1 matching-scale no-go. My 'we forward-derived alpha's w_2' was *overstated* -- only the R0^2 ingredient is forced." (l.23-ish) "Both sessions independently converged on the same rigor structure (forced skeleton + conventions/model for the precision digits)" (l.29). Also: "the published prefactor alpha_G ... was *search-found*" (l.13) -- G chain's prefactor was found by search, not derived; and a confirmed erratum "R0(K_BKT) = I1/I0 = 0.3032, not 0.2975 ... in GENERAL_THEORY.md" (l.18). 
- On electron/vortex: "(the Coherence Theorem Cdot>=0 is nearly immediate from L3; E=hbar omega, Maxwell, electron-as-vortex are postulates/hypotheses; the rigorous core is the saturation theorem and CLR-as-SGA)" (l.7).
- Gravity numbers: spin-2 TT contraction 4/15 "exact + 50 sigma"; 1/R0 "measurably absent (vertex weight ~0.355, 37x short; frozen-K control machine-zero)"; hexagon test null "at 41 orders (R0^6*4/15 = 2.07e-4 vs alpha_G = 1.75e-45)" (l.16-19). 
- Evidence pointers: papers/publication/coherence_lattice_gravity/GRAVITY_RIGOR_INVESTIGATION_HANDOFF.md EXISTS (not opened); papers/publication/coherence_lattice_alpha/ALPHA_RIGOR_INVESTIGATION_HANDOFF.md EXISTS (not opened; out of slice but crucial); NUMEROLOGY_AUDIT.md and LCE_FRONTIER2_DERIVATION_NOTE.md also EXIST in that folder (ls).
- Flag (a) no. (b) YES: this file says the dumbbell R0^2 LCE term (step 12 of the 04-03 chain) was retired for a hexagon R0^6 term in a later alpha session, and that the "precision digits" rest on "conventions/model".

### journal/2026-04-22-session-signoff.md (2026-04-22)
- Threads 1 (one sentence). Kind: personal reflection; compression/transfer experiments (Phase 4.6/4.7 plateaus, Living Mind). Contains "Today the program has: 1/alpha = 137.035999 to 1.5 ppb, g-2 to 11.4 digits, Newton G to 6.7 ppm (physics branch)" (l.183-185). Notable epistemic remark: "I had a couple of moments where I pattern-matched too fast ... The difference between 'paradigm-consistent hypothesis' and 'empirically established fact' is work" (l.139-146). Flags (a) no, (b) no (restates the headline).

## Part 4: registry state file

### research_registry/CURRENT_STATE.md (header "Last Updated (UTC) 2026-08-13T19:25:29Z"; body entries dated Feb to 2026-04-19; 262 lines, read in full except the ~100 lines of "Known-good commands" which are command lists)
- Threads 1,2,3,4. Kind: summary / operational snapshot ("not a theorem source of truth", l.~250). Own labels vary per item (below).
- THREAD 1 (alpha), items in order of appearance:
  - EXP-VRG (l.53, journal 2026-03-12): "Z0/Z1 = 1.00330 at K_BKT"; "c_BKT = pi K_BKT/2 - 1 = 0 exactly" (BKT flow coefficient vanishes at K=2/pi, so K_ren(q) = K_BKT: no running at criticality); verdict "BKT does NOT produce emergent Lorentz invariance". Says "29 ppm gap was in the alpha derivation -- now CLOSED by VP crossover scale (LT-199): 1/alpha = 137.036000, 0.005 ppm residual". EMPIRICALLY_SUPPORTED.
  - EXP-PLAQ (l.54, 2026-03-12) INFORMATIVE NEGATIVE: Monte Carlo XY on 3D diamond at K=2/pi, L=4..12, 3 seeds: "V_MC(inf) = 0.0161 vs V_star = R0^4 = 0.00845 -- 90% enhancement"; R0_MC = 0.322 vs 0.303; sigma^2 = 2.05 >> 0.5 (disordered phase); |m| -> 0 with L; substituting V_MC gives 1/alpha ~ 72. Own conclusion: "The alpha formula uses analytical Bessel function objects, not thermodynamic MC averages. The star graph ... IS the formula."
  - LT-199 / EXP-VP-CROSSOVER (l.55 and l.71, 2026-03-13): "BKT formula gives alpha at intermediate scale; QED vacuum polarization runs it to Q=0. Matching scale Q_match = (Q_lat/e) x exp((z-1)R0^z) ... 1/alpha = 137.036000 +- 0.000001 (0.005 ppm from CODATA). g = 2.002319304340 (10.9 matching digits, measured 2.002319304363). Zero free parameters." Chain: diamond(z=4) -> BKT(K=2/pi) -> R0 -> V=R0^4 -> sigma^2=1/2 -> n=1/sqrt(e) -> l = 1-(z-1)V -> VP -> alpha -> QED series -> g. "Coefficient c_exact = 2.989, z-1 = 3 (99.6% match)" (l.55, l.71): the exponent coefficient was extracted from the data (2.989) and then identified with z-1=3; i.e. the closure term was identified after being back-solved, matching 99.6%. Scripts alpha_crossover_scale.py, alpha_vp_efold_match.py, alpha_vp_two_loop.py EXIST; journals 2026-03-13-crossover-scale-discovery.md and 2026-03-13-vp-efold-matching-breakthrough.md EXIST (not opened; pre-April, out of slice). Label EMPIRICALLY_SUPPORTED.
  - EXP-ALPHA-CORR (l.56, 2026-03-12) INFORMATIVE NEGATIVE: three analytic corrections (anharmonic Debye-Waller; character expansion 12 hex loops/vertex; higher-order KT) all push 1/alpha DOWN (-0.007 to -0.12; -11.9; -93), need UP; "Sensitivity: need dR0/R0 = -7 ppm or dn/n = +200 ppm"; "Required n - 1/sqrt(e) = +1.2e-4"; "No natural exponent expression matches better than 1/sqrt(e)".
  - Note: CURRENT_STATE (2026-03 content) closes the 29 ppm gap with the VP e-fold matching scale (LT-199); the 2026-04-03 journal closes it with c1 binomial + delta c2 dumbbell LCE (14 steps). The two are different closure mechanisms with different final residuals (0.005 ppm vs 1.5 ppb). This file does not mention c1/delta c2.
  - Mass: LT-70/LT-39/LT-41 (l.57) "h = sqrt(3)/2 lambda_C = 334 fm ... needs ONE input (m_e)".
  - Re-tiering: two Living Mind items carry "[RE-TIERED 2026-07-09 by adversarial audit: HYPOTHESIS ... see foundation/docs/ADVERSARIAL_AUDIT_2026-07-09.md]" (l.59-60). The audit file EXISTS at foundation/docs/ADVERSARIAL_AUDIT_2026-07-09.md (not opened; pointer). No alpha item in this file is marked re-tiered.
- THREAD 2 (BKT): LT-73 (l.123) "Log vortex energy E = pi K n^2 log(L/a) verified 0.26% error (R^2=0.9999966) ... BKT: vortex density drops sharply at K_BKT~0.637 ... vortex density 0.260 (K=0.3) to 1.2e-5 (K=2.0) with free charge ratio 19951:1" (l.~250). LT-75 (l.125): r_BKT^{S1}=4.20, r_BKT^{SO3}=1.58, "learning = confinement (Thm 7.1: K*(r) > K_BKT iff confinement)". LT-94 (l.140): 4D K_c^phi = 0.2821+-0.0048 (Binder, L=4..10) vs K_c^F = 0.3109+-0.0003 (L=4,6,8), distinct at 6.0 sigma. LT-79 K_c=0.4542 (3D XY). Shannon-only CLR: K_bulk = 2.08 on the vortex-dressed lattice (LT-174/175, l.39-40), versus 16/pi^2 = 1.62 used in the 04-03 chain: this file does not state K_bulk = 16/pi^2 anywhere.
- THREAD 3 (vortex/skyrmion/electron):
  - LT-72 (l.122): "charge = winding number q=ne ... WvdM bridge (vortex = confined photon, HYPOTHESIS)". LT-74 (l.124): "Electron = vortex + frame -> DERIVED (structural uniqueness, Thm 3.1)"; "g-factor structural obstruction PROVED (Thm 5.1): lattice is scalar QED, g=2 requires Dirac equation". LT-76 NEGATIVE RESULT (vortex gives no Dirac cone). LT-77 honeycomb gives Dirac propagator (PARTIAL POSITIVE).
  - LT-174 (l.39) "Shannon-CLR vortex protection -- VERIFIED: Parameter-free structural correction K_dot += eta*I_phase*(d rho/dK - <d rho/dK>). Dead bond revival 98-100%, K_bulk = 2.08, K_core = 0.34. 19/20 pass 6/6 gates. Seed-independent." (no lattice size or run length in this line).
  - LT-177/178 (l.41-42): honeycomb L=16; 84 complex eigenvalue pairs; core dissipates 12x faster than bulk.
  - LT-179/180 (l.43-44) g-factor from K-cloud: L=16 +0.038, L=24 -0.009, L=32 -0.036; extrapolated delta g (L->inf) = -0.108 "strongly diamagnetic" (LT-179 "SUPERSEDED by LT-180 size scaling").
  - LT-183 (l.45) vortex ring on 3D diamond with Shannon CLR: "20/20 Gate 0 PASS; M_z_bound=0 universally; delta a2 ~ 1/R_ring^2 verified to 3%; 7/7 G_tilde < 0".
  - EXP-LT-191 (l.46) "SKYRMION_STABILIZED: hand-placed pi_3(SU(2)) hedgehog on 3-diamond. CLR (Shannon + Fiedler + dead-bond pruning): K_core/K_bulk = 0.42 (L=12), 0.63 (L=8). M_skyrmion = 204.9 (L=12), 181.9 (L=8). **Caveat: R_i frozen (quenched frame texture)**." Journal 2026-03-03-skyrmion-frame-soliton-first-results.md EXISTS (not opened).
  - LT-192/193 / EXP-LT-192 (l.47) "METASTABLE_SKYRMION": co-evolving R_i and K_F; (C) thermal CLR + kick DISSIPATED at all beta; (D) adiabatic CLR + kick: SKYRMION_FORMED at L=12 beta=5, "14 dead bonds in 7 clusters, M_skyrmion=120, metastable for ~7000 MC sweeps"; "Metastable lifetimes scale with beta (500->18000 sweeps). Eventually dissipates on T^3 torus (pi_3(T^3)=0)".
  - LT-194 / EXP-LT-195 (l.48) REFUTED_BY_EXPERIMENT: seagull cross-sector coupling DESTABILIZES skyrmion: E1 baseline ~11,750 sweeps; coupled lambda=0.5 ~1,300 sweeps (9x worse); vacuum polarization ~1,000 (12x worse). Journal 2026-03-03-lt195-coupled-vortex-skyrmion-negative-result.md EXISTS.
  - LT-195 / EXP-LT-197 (l.49) "SU(2) Gauge Confinement Stabilizes Skyrmion -- CONFIRMED": G1 (sigma model control) skyrmion dissipates at sweep ~16,300 (M_sky 258 -> 61); G2 (gauge, beta_g = 2.0) "M_sky = 330+-6 through ALL 20,000 sweeps -- ZERO DRIFT"; 6/7 gates PASS; n_dead=0 in G2 (gauge dressing smooths K_F profile). This is a skyrmion (SO(3) frame field) stabilised by an added gauge sector, not by the K-coupling rule alone.
  - LT-196/197/198 / EXP-LT-200 D9 (l.51): "Both seeded and spontaneous protocols succeed. Seeded L=6 M_sky_indep=1.0, L=8 3.3, L=10 6.2, L=12 M_dressed 17.9. SPONTANEOUS (Kuramoto bootstrap, no frame seed): L=8 random M_sky_indep=3.11, identity=3.12 -- topology is an ATTRACTOR; M_dressed ~ 4x M_bare; dead bonds heal 300 -> 3 during independence." Open item: "D9 results are single-seed (s=42). Need 5-10 seed ensemble" (l.64). Journal 2026-03-05-d9-spontaneous-skyrmion-genesis.md EXISTS.
  - D9 g v2 (l.52): g_K_gauge = 2.000605, ratio to Schwinger 0.038; "Identity frame init FAILS (no skyrmion texture develops, M_sky stuck at 0.22); random init required".
  - EXP-LT-198 (l.50) spontaneous matter creation: "PENDING" in this file.
- THREAD 4 (CLR at vortex / BKT):
  - LT-103 (l.120): "Real vortex makes effective hoppings non-uniform ... v_D^2_phys = 0.275 ... PARAMAGNETIC ... Self-consistent CLR: core K suppressed (1.72 vs far 3.02) ... Topological irreducibility: CLR heals far field but cannot unwrap vortex core".
  - LT-153 (l.147): "Lattice does NOT percolate at CLR equilibrium: 46.4% zero bonds, 110 disconnected components (L=8), largest cluster 18.8%. ... LT-103 value of 0.275 specific to uniform K=1, not physical CLR equilibrium." LT-154 (l.148): thermal K-annealing ruled out by 2+ orders of magnitude (D_K needed 0.553, 439x T_eff_mid).
  - LT-159/159B (l.33) ARTIFACT_RISK (spectral pressure; "K-injection not redistribution"). LT-160 (l.34) ARTIFACT_RISK: variational K-electron polaron collapse: "alive 0.536 -> 0.220 ... 0/950 bonds revived". LT-161 (l.38) DYNAMICS_DISTINCT, mean_K drift 16-17%.
  - LT-175 (l.40) K_bulk = 2.08, F2/Schwinger = -5.44 (wrong sign). LT-170 (l.37) F2_photon = 0 to machine precision at L=6..12 (earlier F2/Schwinger ~5.7 was "an ARTIFACT of the broken propagator").
  - LT-75 (l.125) "CLR-driven vortex annihilation".
- Flag (a): For the 2D/3D vortex+CLR items: this file records a vortex protected with core K_core=0.34 and bulk K 2.08 (LT-174) and K_core/K_bulk for a quenched-frame skyrmion (EXP-LT-191), a skyrmion that dissipated when co-evolving frames/thermal CLR (EXP-LT-192 C, kick-formed metastable ~7000 sweeps) and which is "rock stable" 20,000 sweeps only with an added SU(2) gauge sector (EXP-LT-197). No item in this file records a vortex winding persisting under K adaptation with a matched fixed-uniform-K control, except the sigma-model control G1 for the skyrmion (dissipates at ~16,300 sweeps). "CLR heals far field but cannot unwrap vortex core" (LT-103) is the only direct statement about a vortex surviving CLR; the vortex is imposed (frozen/driven). Verdict flag: YES for the skyrmion data above (see rows), unclear for vortices.
- Flag (b): YES (alpha closure items, with 0.005 ppm VP closure, back-solved c_exact 2.989 vs z-1).

## Part 5: research_registry markdown files (non-YAML)

My own arithmetic check (small python, not a corpus script): R0 = I1(2/pi)/I0(2/pi) = 0.303202462; V = R0^4 = 0.00845144; alpha_BKT = V (pi/4)^(1/sqrt(e)) gives 1/alpha = 136.9936; with the self-consistent exponent (n + alpha/(2 pi)) it gives 1/alpha = 137.03205 (CODATA 137.035999, i.e. 28.8 ppm low). So the formula quoted in apr29 l.114 does reproduce the "29 ppm" stage; the remaining 29 ppm is what the LCE terms (04-03 chain) or the VP e-fold match (LT-199 in CURRENT_STATE) are said to close. 16/pi^2 = 1.62114.

### research_registry/apr29_mechanism_search_2026-04-23.md (2026-04-23)
- Threads 1,2,4. Kind: literature-mining report on a Living Mind run (apr29). Label: "COMPLETE" with per-finding "Status: PROVED".
- Finding 1.1 (l.30-57): LT-105 per-bond threshold: "K*_ij = (r/2) cos(dtheta_ij) R0(K*_ij)"; non-trivial K*>0 "only when cos(dtheta) > 4/r"; at r_BKT ~4.18 "cos > 0.957"; "At the BKT window ~48% of all bonds are below threshold. In the vortex core (r<0.5), 100% of bonds go to K*=0 -- the core is topologically dead by CLR design" (l.52). (Capsule LT-105 says 70% of core bonds below threshold, K*_core 0.179; this report says 100%: discrepancy between the two.) Status given: PROVED (Lemma 2.1; 8/8 tests EXP-LT-115).
- Finding 1.3 (l.88-114): "alpha = R0(2/pi)^4 (pi/4)^(1/sqrt(e) + alpha/(2 pi)) = 1/137.035999, matching CODATA to 1.5 ppb" (l.114) labelled PROVED; "K_bulk = 16/pi^2 = 1.6211 ... applies to a fully equilibrated system with fixed vortex topology, zero growth, r_clr at BKT window" (l.102-105). It says the living-mind run does not reach 1.62 (K_mean 0.181).
- Finding 4.1 (l.217-242): "Shannon CLR protects lambda_2 when K decays (LT-174 Thm 4.2)", "Status PROVED" but also "apr29's lambda_2 DOES decline (2.93 at 55K from 3.34 at 30K) ... graph disconnection becomes a risk". Evidence pointers CL/journal/theory/2026-04-21-session5-weighted-fiedler-fix.md: NOT FOUND (ls of that exact path); CL/journal/theory/2026-04-22-session7-alpha-inter-and-metal-kernels.md: NOT FOUND. papers/current/lattice_theory/vortex_clr_equilibrium_theorem.md EXISTS; experiments/lattice_theory/canon/v4_2026-02-14/108_vortex_clr_equilibrium_verification.py EXISTS.
- Cross-branch synthesis (l.388-401): "Electron derivation (vacuum CLR) -> K equilibrates at BKT critical point (K = 2/pi) with vortex topology locking K spatially (dead core)" vs K_bulk=16/pi^2 elsewhere in the same report: the report states both 2/pi and 16/pi^2 as the equilibrium K without reconciling (2/pi=0.637 is the phase coupling K_BKT; 16/pi^2 = 1.62 is K_bulk of the CLR coupling; the 04-05 journal calls K_frame = K0*0.303*0.667 = 16/pi^2).
- Flag (a): no (no vortex run; theory summary). (b) yes: restates 1.5 ppb as PROVED; states the closed formula.

### research_registry/L1_PHYSICS_SWEEPS_2026-04-24.md (2026-04-24)
- Threads: keyword (vortex). Kind: sweep report on Living Mind L1 (cluster_lockin_probe, 50+ sims, 5 minutes). "Gauge sector ALONE produces +30.7% K_ratio gain at 50K steps" (l.~14); K_ratio_max falls with lattice size: L=2 1.467, L=4 1.041, L=6 1.028. Proposes "Vortex pinning (NEW priority): pre-plant topological defects ... per LT-105" (l.146) and "sweep-vortex-density" (l.159) as plans only; not run. Own comment: "Gauge engagement ... consistent with LT-105 vortex CLR: dead-zone bonds get K->0" (l.73) -- an interpretation without a vortex in the run. Flags (a) no. (b) no.

### research_registry/LT05_NUMERICAL_PREDICTIONS_2026-04-24.md (2026-04-24)
- Threads: keyword (vortex pinning). Kind: derived-number note. Headline: "R_crit for our actual L=4 cubic substrate is 83.78 (m=2) ... the ~2.5 we've been chasing is from a different graph topology" (l.8-14), computed by lattice_engine/src/bin/predict_lt05.rs in 180 ms. Mentions "Topological pinning (gauge sector, vortex defects)" as a route (l.110) and "vortex pinning would also work: pre-planted dead-zone bonds (LT-105 cos > 4/r) give K=0" (l.148). Plan/prediction. Flags (a) no. (b) no. (Note a correction of the apr29 report's own R_crit~2.5 figure: contradiction between this file and apr29 l.75-82 which used ~2.5.)

### research_registry/NAVIER_STOKES_AND_CLR_FLUID_FULL_CHAIN_2026-07-17.md (2026-07-17; status audit-draft; author Codex)
- Threads: keyword. Kind: audit ledger for the Navier-Stokes/CLR fluid programs. Thread-relevant lines: falsified/superseded claims list includes "7. BKT/destructive shell-RG explanations contradicted by their controls" (l.461) and "9. Any journal language declaring the classical proof unconditional" (l.462) (contradicts the CURRENT_STATE l.30 heading "NS regularity program -- UNCONDITIONAL"). l.633: "Generated CLR/gauge/skyrmion states did not become near-Beltrami; corrected delta_B stayed near one in the relevant mature probe." I did not read the other ~900 lines (fluid dynamics, Lean, CFD), only grep hits and 450-470, 620-645. Flags (a) no; (b) no.

### research_registry/theorem_experiment_matrix.md (undated)
- Threads 3,4. Kind: summary table. Lists confidence per theorem; for LT-174: "EXP-LT-174 (19/20 pass 6/6: dead bond revival 98-100%, ... K_bulk=2.08, K_core=0.34)... High (EMPIRICALLY_SUPPORTED)". LT-193: "SKYRMION_FORMED at L=12 beta=5 ... Metastable lifetimes: beta=1 ~500, beta=5 ~7000, beta=20 ~18000 MC sweeps". LT-194 "REFUTED" and LT-195 "CONFIRMED ... G2 M_sky=330+-6 through ALL 20,000 sweeps". LT-196 "circulation omega ~ atan2(y,x)/(2pi) -> W=+1 at step 90-120 from uniform/random phases. Verified at L=6,8". LT-197 "Spontaneous L=8: random=3.11, identity=3.12 -- ATTRACTOR". The matrix has no rows (by my grep) for LT-199, LT-214, LT-215, LT-217, LT-218. Flags (a) as CURRENT_STATE; (b) no.

### research_registry/conceptual_dependency_graph/query_examples.md (2026-05-07)
- Generated traversal examples (depends_on listings) e.g. "LT-174: Shannon-Sensitive CLR Dynamics (Parameter-Free Vortex Protection)", "LT-214: Self-Organized BKT Criticality via the Coherence Learning Rule" (l.116-123). No claims. Flags no/no.

### docs/research_atlas/topic_atlas.md (2026-05-07; "prototype", author Hermes Agent)
- Static clustering of documents ("navigation layer, not a canon-promotion layer"). No derivation content. Notes it "does not model dynamical K-field updates". Flags no/no. (grep of bkt/alpha/vortex showed only titles; I read the header and the grep hits, not all 438 lines.)

### Agent capsules (research_registry/agent_capsules/), February 2026 content
Dates are in capsule headers. These are capsules (summaries by "claude-opus") of papers in `papers/current/lattice_theory`; each lists artifacts. I did not open the papers.
- theory-LT-105-vortex-clr-equilibrium.md (2026-02-23, 8/8 PASS): threshold cos(dtheta) > 4/r; r_c^{S1}=4.0 exact DERIVED; at r_BKT~4.18 "48.2% below threshold", "Core (r<0.5) below threshold 70%", "K* core 0.179", "K* far 0.255", "v_D^2 at r_BKT 0.021", "Crossover r* (L=8) 5.377", FSS r*(L=6..12) = 5.89, 5.38, 5.10, 4.95 (17.6% variation, "r* thermodynamic limit" open); gamma=0.70 maps to r=5.359. Method: per-bond algebraic self-consistent solver on a given phase pattern (solver residual < 2.2e-16): not a dynamical co-evolution. Registry note: "Theorem registry: LT-105 planned -> HYPOTHESIS/active". result out/lt105_vortex_clr_equilibrium.json EXISTS: CONFIRMED (n_pass 8/8; table A: K_star = 0 for cos<=0.95, 0.0228 at 0.957, 0.160 at 0.96; threshold matches 4/r). Thread 4 key: "core dead".
- theory-LT-106-effective-coupling-constant.md (2026-02-23): alpha_CLT = R0(K)^4; K_match (R0^4 = 1/137) = 0.6115 = 96% of K_BKT; gap closure by "vortex vacuum polarization K_eff^{-1} = K_BKT^{-1} + A alpha; screening coefficient A = 8.860 matches pi^2-1 = 8.870 to 0.11%" -- "Zero-Parameter Derivation ... alpha = 1/137.036 (0.1% accuracy)". Open problem #1 "Is A = pi^2-1 exact? Derive from Watson integrals". A_exact is measured/solved (8.860), pi^2-1 is an identification after the fact. Result files out/lt106_effective_coupling_constant.json and out/lt106_alpha_gap_closure.json EXIST: CONFIRMED (K_match 0.61145, A_exact 8.86001, alpha_bare 0.00845144, r_alpha 4.18409, r_BKT 4.19930). Another alpha closure route, different from both LCE (04-03) and VP e-fold (LT-199). Flag (b) yes.
- theory-LT-103-clr-velocity-redistribution.md (2026-02-23): v_D^2_phys = 0.275 (wavefunction-weighted), "1-3 v_D^2 = +0.175 PARAMAGNETIC"; "Self-consistent CLR: core K suppressed (1.72 vs far 3.02)"; "Vortex winding +1 confirmed"; "Topological irreducibility: CLR can't unwrap core -- HYPOTHESIS". Later contradicted: CURRENT_STATE l.147 LT-153 says 0.275 holds only for uniform K=1, CLR-equilibrium v_D^2 ~ 0.010.
- theory-LT-107-quantitative-anomalous-moment.md (2026-02-23): g-2 = 7.03e-5 = 6.05% of Schwinger; Debye screening m_D=0.260 "over-suppresses by ~16.5".
- theory-LT-75-bkt-clr-interplay.md (undated capsule; paper 75, 2026-02-19 journal): "learning = confinement" DERIVED; "Physics Correction During Verification: Original paper predicted dR0<0 ... MC showed dR0>0 ... Paper and tests corrected to match actual physics" (a prediction reversed after test).
- theory-LT-73-2d-vortex-bkt.md (2026-02-19, 8/8): log vortex energy slope 12.5991 vs 12.5664 (0.26% error, R^2 0.9999966); pair potential slope 11.8646 vs 12.5664 (5.6%, R^2 0.9975); "BKT vortex density vs T: K=0.3 rho=0.260, K=2.0 rho=1.2e-5"; free-charge ratio 19951:1; "Registry: LT-73 EMPIRICALLY_SUPPORTED". result out/lt73_2d_vortex_bkt.json EXISTS (not opened).
- theory-LT-72-vortex-topology-dynamical-charge.md (2026-02-19, 8/8): "Z2 breaking in winding sector n=1: 172 sigma"; "BKT-like pair binding Spearman 1.0"; registry label DERIVED; open item "BKT transition in d>=2 (hypothesis, not proved)" and "Fine structure constant value (alpha=1/137 matching condition)". out/lt72_vortex_topology_dynamical_charge.json EXISTS.
- theory-LT-78-coulomb-gas-schwinger.md: "Critical fugacity y_BKT = R0(2/pi) ~ 0.304 DERIVED" (item 379), "Essential singularity xi ~ exp(b/sqrt(K_BKT-K)) EMP_SUPP", Schwinger correspondence "structural analogy, not exact mapping".
- theory-LT-79-3d-loop-gas-polyakov.md (2026-02-20): 3D XY K_c ~0.4542, nu ~0.672; "CLR drives 3D transition K*(r) > K_c for r > r_c^{3D} ~ 4.15 (S1)" EMP_SUPP.
- theory-LT-60-3d-so3-z2-vortex-loop-gas.md (is LT-81), theory-LT-60-cross-sector-3d-coupled-phase-frame.md (is LT-83), theory-LT-61-4d-s1-vortex-surface-gas.md (is LT-84), theory-LT-86-4d-so3-z2-vortex-surface.md: 3D/4D loop and surface gas results (equilibrium MC and duality; no CLR vortex-persistence runs). File names and in-file titles disagree for three capsules.
- theory-LT-98-spin-orbit-4component-dirac.md: PARTIAL POSITIVE, "1-3v_D^2 = -14.1" deeply diamagnetic; theory-LT-100, LT-101, LT-102: valley/Clifford construction on the 3-diamond; LT-102: vortex-valley coupling V12 is pure Gamma_3 but "Vortex does NOT redistribute velocities ... diamagnetic (g<2) at every nonzero vortex coupling". Threads: keyword hits only (alpha for LT-98; vortex as an imposed perturbation in LT-102).
- Flags for capsules: (a) no for all (analytic/static or equilibrium solvers; LT-103 uses a vortex imposed with a self-consistent per-bond K "core K 1.72 vs far 3.02" but its own HYPOTHESIS is "CLR can't unwrap core"); (b) yes for LT-106 only.

## Part 7: registry tables (every entry matching a thread word)

Matching rule: I loaded each YAML with PyYAML (read only) and kept every entry whose full text matched any of: alpha, fine structure, 137, BKT, Kosterlitz, 2/pi (or 2/π), K_bulk, K_cross, vortex, skyrmion, hedgehog, knot, winding, Hopf, electron, CLR at a vortex (case-insensitive). 'alpha' and 'electron' and '137' hits are often incidental (a parameter alpha, an electron-sector calculation, the number 137 as a ledger item) so the matched-word column shows why each entry matched. theorem_registry.yaml has 189 entries (last_updated field 2026-04-06; file mtime 2026-07-05), 90 matched; experiment_registry.yaml has 236 entries (mtime 2026-09-23), 71 matched. The registry's own claim_label enum is PROVED / EMPIRICALLY_SUPPORTED / HYPOTHESIS (schema block), but the file also contains DERIVED, FALSIFIED, REFUTED_BY_EXPERIMENT, ARTIFACT_RISK, PLANNED, INFORMATIVE_NEGATIVE, PENDING outside that enum. Entries have no date field; dates exist only inside notes.

### theorem_registry.yaml: id | title | claim_label | status | matched words

| id | title (truncated) | claim_label | status | matched |
|---|---|---|---|---|
| LT-10 | Winding Law Empirical Closure | EMPIRICALLY_SUPPORTED | active | winding |
| LT-11 | Winding Law Formal | EMPIRICALLY_SUPPORTED | active | winding |
| LT-26 | L1-Guided CLR Joint Training Formalization | EMPIRICALLY_SUPPORTED | active | alpha |
| LT-28 | Continuous Mode-Policy Improvement in WordMind | EMPIRICALLY_SUPPORTED | active | alpha |
| LT-37 | Hydrodynamic Bridge Theorem: Euler and Navier-Stokes from the SE(3) Co | EMPIRICALLY_SUPPORTED | active | vortex |
| LT-38 | Gravity Bridge Theorem: General Relativity from the SE(3) Coherence La | EMPIRICALLY_SUPPORTED | active | bkt |
| LT-41 | Action Scale from the SE(3) Coherence Lattice: Euclidean Path Integral | EMPIRICALLY_SUPPORTED | active | winding |
| LT-47 | One-Loop Renormalization of the SE(3) Coherence Lattice phi-4 Theory | EMPIRICALLY_SUPPORTED | active | 2/pi |
| LT-52 | Gauge Sector Borel Summability on the Finite Lattice | PROVED | active | 137 |
| LT-70 | Electron-Photon Coupling Theorem from SE(3) Cross-Sector Interaction | EMPIRICALLY_SUPPORTED | active | electron |
| LT-72 | Vortex Topology and Dynamical Origin of Charge | EMPIRICALLY_SUPPORTED | active | vortex, winding |
| LT-73 | 2D Vortex Physics, BKT Transition, and Vector-Photon Boundary | EMPIRICALLY_SUPPORTED | active | 2/pi, bkt, vortex |
| LT-74 | WvdM Bridge Closure and Scalar-QED Boundary | PROVED | active | bkt, vortex |
| LT-75 | BKT-CLR Interplay Theorem | EMPIRICALLY_SUPPORTED | active | 2/pi, bkt |
| LT-76 | Emergent Dirac Structure at Vortex Cores (Negative Result) | PROVED | active | vortex |
| LT-78 | Coulomb Gas Duality, Bessel String Tension, and Schwinger Model Corres | EMPIRICALLY_SUPPORTED | active | vortex |
| LT-79 | 3D Vortex Loop Gas, Polyakov Confinement, and Dasgupta-Halperin Dualit | EMPIRICALLY_SUPPORTED | active | vortex, winding |
| LT-81 | 3D SO(3) Frame Sector, Z₂ Vortex Loop Gas, and Wegner Duality | EMPIRICALLY_SUPPORTED | active | hedgehog, vortex |
| LT-82 | 3D Geometry Selection — Why the Diamond Emerges | PROVED | active | vortex, winding |
| LT-83 | Cross-Sector 3D Analysis: Coupled Phase-Frame (S^1 x SO(3)) Lattice | EMPIRICALLY_SUPPORTED | active | vortex |
| LT-84 | 4D S¹ Vortex Surface Gas on the 4-Torus | EMPIRICALLY_SUPPORTED | active | vortex, winding |
| LT-85 | d-Dimensional Geometry Selection — The Simplex Diamond Hierarchy | PROVED | active | vortex, winding |
| LT-86 | 4D SO(3) Frame Sector, Z_2 Vortex Surfaces, and Self-Dual Wegner Duali | EMPIRICALLY_SUPPORTED | active | vortex, winding |
| LT-88 | Dimensional Reduction Tower — d-Diamond to (d-1)-Diamond Under Compact | EMPIRICALLY_SUPPORTED | active | vortex |
| LT-89 | d-Dimensional Dirac Equation on the d-Diamond | EMPIRICALLY_SUPPORTED | active | winding |
| LT-90 | Information-Theoretic Complexity Selection Formalization | EMPIRICALLY_SUPPORTED | active | vortex |
| LT-92 | d-Diamond Winding Number and Topological Invariants | EMPIRICALLY_SUPPORTED | active | winding |
| LT-93 | 4D Cross-Sector Coupled Phase-Frame Lattice on the 4-Torus | EMPIRICALLY_SUPPORTED | active | vortex |
| LT-95 | Vertex Structure and Geometric Origin of g<2 on the d-Diamond | EMPIRICALLY_SUPPORTED | active | alpha |
| LT-98 | Spin-Orbit Coupling and 4-Component Dirac Equation on the 3-Diamond | EMPIRICALLY_SUPPORTED | active | alpha |
| LT-100 | X-Point Valley Structure and Semi-Dirac Crossing on the 3-Diamond | EMPIRICALLY_SUPPORTED | active | winding |
| LT-101 | Valley Clifford Algebra at Generic Nodal Line Points on the 3-Diamond | EMPIRICALLY_SUPPORTED | active | alpha, vortex |
| LT-103 | CLR Velocity Redistribution on the Vortex-Dressed 3-Diamond | EMPIRICALLY_SUPPORTED | active | vortex |
| LT-105 | Vortex CLR Equilibrium from BKT Thermodynamics | EMPIRICALLY_SUPPORTED | active | bkt, vortex |
| LT-106 | Effective Coupling Constant and Vortex Propagator | EMPIRICALLY_SUPPORTED | active | 137, 2/pi, alpha, bkt, fine structure, vortex |
| LT-107 | Quantitative Anomalous Magnetic Moment from Vortex-Modified Vertex | EMPIRICALLY_SUPPORTED | active | vortex |
| LT-108 | X-Point Vortex on the Living Lattice | PLANNED | planned | vortex |
| LT-110 | Frequency-Dependent Vortex Screening and the Physical Vertex Propagato | EMPIRICALLY_SUPPORTED | active | vortex |
| LT-122 | Schwinger Gap Closure via CLR-Predicted Dynamical K-Mode | EMPIRICALLY_SUPPORTED | active | 137, alpha |
| LT-152 | Data-Driven K-Dependent Velocity in One-Loop g-2 (Schwinger Supplement | EMPIRICALLY_SUPPORTED | active | 137, electron |
| LT-153 | Vortex-Core Transport Velocity on CLR-Dressed 3-Diamond (Schwinger Sup | EMPIRICALLY_SUPPORTED | active | 137, electron, vortex |
| LT-154 | Annealed Spectral Quasiparticle Velocity (Schwinger Supplemental) | EMPIRICALLY_SUPPORTED | active | vortex |
| LT-159 | Non-Local CLR with Spectral Pressure (K-Halo Mechanism) | ARTIFACT_RISK | active | vortex |
| LT-160 | Variational K-Electron Transport Closure (Dirac Sea Back-Reaction) | ARTIFACT_RISK | active | electron, vortex |
| LT-161 | Non-Equilibrium Transport Closure via Dynamic-to-g2 Bridge (Schwinger  | EMPIRICALLY_SUPPORTED | active | alpha, electron, vortex |
| LT-162 | Non-Equilibrium Transport Closure via Moving Vortex Dynamics (Schwinge | EMPIRICALLY_SUPPORTED | active | alpha, electron, vortex |
| LT-163 | Pauli-Blocking Electron Back-Reaction on K-Field (Schwinger Supplement | EMPIRICALLY_SUPPORTED | active | electron |
| LT-164 | Nodal Line Tangent Direction as K-Coupling Degree of Freedom (Schwinge | EMPIRICALLY_SUPPORTED | active | electron, vortex |
| LT-165 | Cross-Sector CLR with Electron Coherence Capital (Schwinger Supplement | EMPIRICALLY_SUPPORTED | active | electron, vortex |
| LT-167 | Ward-Kernel Velocity Attribution on LT-162 Geometry (Schwinger Supplem | EMPIRICALLY_SUPPORTED | active | bkt |
| LT-169 | Velocity Consistency Audit for the Schwinger Chain (Regime-Locked) | EMPIRICALLY_SUPPORTED | active | vortex |
| LT-170 | Valley-Protected g=2: Algebraic Identity on 3-Diamond | HYPOTHESIS | active | electron, vortex |
| LT-174 | Shannon-Sensitive CLR Dynamics (Parameter-Free Vortex Protection) | EMPIRICALLY_SUPPORTED | active | k_bulk, vortex |
| LT-175 | Schwinger Vertex Correction on Shannon-CLR K-Profile | EMPIRICALLY_SUPPORTED | active | k_bulk |
| LT-177 | Breathing Vortex: K-Field Propagator from Living Lattice Dynamics | EMPIRICALLY_SUPPORTED | active | electron, vortex |
| LT-178 | K-Field Normal Mode Spectrum on Breathing Vortex Lattice | EMPIRICALLY_SUPPORTED | active | vortex |
| LT-179 | Vortex g-factor from Lattice-Native Orbital Currents | EMPIRICALLY_SUPPORTED | active | alpha, vortex |
| LT-180 | Size Scaling & Mode Anatomy of the Anomalous Moment | EMPIRICALLY_SUPPORTED | active | vortex |
| LT-183 | Vortex-Ring g-2 Event on the 3-Diamond (Ward-Gated, Mode-Attributed) | HYPOTHESIS | active | alpha, vortex |
| LT-184 | Running Fine Structure Constant from Vortex-Ring Susceptibility | HYPOTHESIS | draft | 137, alpha, bkt, fine structure, vortex |
| LT-185 | Finite-Size Scaling from Coherence Capital | HYPOTHESIS | draft | vortex |
| LT-186 | Schwinger Formula from K-Cloud Dynamics | EMPIRICALLY_SUPPORTED | active | bkt, k_cross, vortex |
| LT-187 | Self-Consistent Formula for the Fine Structure Constant | EMPIRICALLY_SUPPORTED | active | 137, 2/pi, 2/π, alpha, bkt, fine structure, k_cross, kosterlitz, vortex |
| LT-188 | Bipartite CLR and Emergent r* | HYPOTHESIS | active | bkt, k_cross |
| LT-189 | K_cross = 2K_BKT² from Sublattice Doubling | HYPOTHESIS | active | bkt, k_cross |
| LT-190 | 1/√e Exponent from BKT Essential Singularity | HYPOTHESIS | active | 137, 2/π, bkt |
| LT-191 | N_sub Universality: K_cross = N_sub × K_BKT² | HYPOTHESIS | active | 137, bkt, k_cross |
| LT-192 | Thermal CLR: Coherence Learning at Finite Temperature | EMPIRICALLY_SUPPORTED | active | skyrmion |
| LT-193 | Adiabatic CLR and Emergent Skyrme Term from Nonlinear K*(cos) | EMPIRICALLY_SUPPORTED | active | skyrmion |
| LT-194 | Coupled Topological Stabilization: Vortex-Skyrmion Binding via Cross-S | REFUTED_BY_EXPERIMENT | complete | skyrmion, vortex, winding |
| LT-195 | Gauge Confinement Stabilization of Topological Solitons via Wilson Pla | EMPIRICALLY_SUPPORTED | complete | skyrmion |
| LT-196 | Kuramoto Vortex Bootstrap: Circulation Frequency Profile Spontaneously | EMPIRICALLY_SUPPORTED | active | skyrmion, vortex, winding |
| LT-197 | Spontaneous Skyrmion Genesis via Vortex-Gauge Coupling | EMPIRICALLY_SUPPORTED | active | hedgehog, skyrmion, vortex |
| LT-198 | Gauge Topology Reservoir and Confinement Transfer | EMPIRICALLY_SUPPORTED | active | skyrmion, vortex |
| LT-199 | Vacuum Polarization Crossover Scale and α = 1/137.036 | EMPIRICALLY_SUPPORTED | active | 137, alpha, bkt |
| LT-200 | G_eff Hierarchy Formula: α_G = (4/π)(1+zα) × α^(z²+z+1) | EMPIRICALLY_SUPPORTED | active | 137, 2/π, alpha, bkt |
| LT-201 | Universal Isomorphism: Cross-Domain Coherence on the Shared Manifold | HYPOTHESIS | active | 137 |
| LT-204 | Velocity Reconstruction Theorem on the Diamond Coherence Lattice | PROVED | active | 137, alpha, bkt |
| LT-209 | Neural Mode Death from BKT Criticality | HYPOTHESIS | active | bkt |
| LT-210 | Cross-Modal CLR Coupling for Neural-Linguistic Basin Convergence | HYPOTHESIS | active | k_cross |
| LT-211 | Neural Gauge Curvature from Scalp Electrodes | HYPOTHESIS | active | alpha |
| LT-213 | Tangent-Space Neural Dynamics and PLM Torus Decoding | HYPOTHESIS | active | alpha, winding |
| LT-214 | Self-Organized BKT Criticality via the Coherence Learning Rule | HYPOTHESIS | active | 2/pi, 2/π, alpha, bkt, k_bulk, kosterlitz, vortex |
| LT-215 | Koide Cross-Section Hypothesis: Informative Negative | FALSIFIED | closed | alpha, bkt, skyrmion, vortex |
| LT-216 | Koide Formula from Diamond Lattice Frame Dressing | DERIVED | active | 137, alpha, bkt, kosterlitz |
| LT-217 | D9 Protocol: Gauge-Dressed Vortex-Skyrmion Dynamics on Diamond Lattice | EMPIRICALLY_SUPPORTED | active | bkt, skyrmion, vortex |
| LT-218 | Proton Mass from Skyrmion Hedgehog on Diamond Lattice | DERIVED | active | 137, bkt, hedgehog, skyrmion |
| LT-219 | Derived BKT Noise Formula: Zero Free Parameters | DERIVED | active | bkt, vortex |
| LT-220 | Genesis: Spontaneous Matter from Clean Lattice via BKT Noise | EMPIRICALLY_SUPPORTED | active | bkt |
| LT-221 | Diamond Chemistry: Tetrahedral Bonding, Shell Structure, and Nucleosyn | HYPOTHESIS | active | bkt, electron, skyrmion, vortex, winding |

### experiment_registry.yaml: id | primary_path (basename) | claim_label | status | matched words

| id | primary_path | claim_label | status | matched |
|---|---|---|---|---|
| EXP-LT-17 | 17_winding_empirical_closure.py | EMPIRICALLY_SUPPORTED | active | winding |
| EXP-LT-30 | 30_hydrodynamic_bridge_verification.py | EMPIRICALLY_SUPPORTED | active | vortex |
| EXP-LT-61 | 49_one_loop_renormalization_verification.py | EMPIRICALLY_SUPPORTED | active | 2/pi |
| EXP-PF-26 | 26_inertial_viscous_coupling.py | EMPIRICALLY_SUPPORTED | active | winding |
| EXP-EEG-04 | eeg04_living_shared_lattice.py | HYPOTHESIS | active | k_cross |
| EXP-EEG-05 | eeg05_gauge_curvature.py | HYPOTHESIS | active | alpha |
| EXP-EEG-08 | eeg08_neural_plm_torus.py | HYPOTHESIS | active | alpha, winding |
| EXP-LT-89 | 81_coulomb_gas_duality_verification.py | EMPIRICALLY_SUPPORTED | active | bkt, vortex |
| EXP-LT-90 | 83_3d_loop_gas_polyakov_verification.py | EMPIRICALLY_SUPPORTED | active | vortex |
| EXP-LT-92 | 85_3d_so3_z2_loop_gas_verification.py | EMPIRICALLY_SUPPORTED | active | vortex |
| EXP-LT-93 | 86_3d_geometry_selection_verification.py | EMPIRICALLY_SUPPORTED | active | vortex, winding |
| EXP-LT-94 | 87_cross_sector_3d_analysis_verification.py | EMPIRICALLY_SUPPORTED | active | vortex |
| EXP-LT-95 | 88_4d_s1_vortex_surface_gas_verification.py | EMPIRICALLY_SUPPORTED | active | vortex |
| EXP-LT-96 | 90_d_dim_geometry_selection_verification.py | EMPIRICALLY_SUPPORTED | active | vortex, winding |
| EXP-LT-97 | 89_4d_so3_z2_vortex_surface_gas_verification.py | EMPIRICALLY_SUPPORTED | active | vortex |
| EXP-LT-103 | 96_d_diamond_winding_law_verification.py | HYPOTHESIS | needs_audit | winding |
| EXP-LT-104 | 97_4d_cross_sector_coupling_verification.py | EMPIRICALLY_SUPPORTED | active | vortex |
| EXP-LT-107 | 99_vector_photon_g2_sign_flip_verification.py | HYPOTHESIS | active | alpha |
| EXP-LT-108 | 100_dirac_velocity_renormalization_verification.py | HYPOTHESIS | active | alpha |
| EXP-LT-109 | 101_spin_orbit_4component_dirac_verification.py | HYPOTHESIS | active | alpha |
| EXP-LT-114 | 107_clr_velocity_redistribution_verification.py | HYPOTHESIS | active | vortex, winding |
| EXP-LT-115 | 108_vortex_clr_equilibrium_verification.py | HYPOTHESIS | active | bkt, vortex |
| EXP-LT-117 | 110_effective_coupling_constant_verification.py | HYPOTHESIS | active | 137, 2/pi, alpha, bkt, vortex |
| EXP-LT-118 | 111_quantitative_g2_vortex_vertex_verification.py | EMPIRICALLY_SUPPORTED | active | vortex |
| EXP-LT-119 | 112_frequency_dependent_screening_vertex_verification.py | EMPIRICALLY_SUPPORTED | active | vortex |
| EXP-LT-145 | 137_lt145_diagrammatic_clr_kmode_matching_verification.py | EMPIRICALLY_SUPPORTED | active | 137 |
| EXP-LT-152 | 144_lt152_data_driven_k_velocity_g2_verification.py | EMPIRICALLY_SUPPORTED | active | 137 |
| EXP-LT-153 | 145_lt153_vortex_transport_velocity_verification.py | EMPIRICALLY_SUPPORTED | active | 137, electron, vortex |
| EXP-LT-154 | 146_lt154_annealed_spectral_quasiparticle_velocity_verificat | EMPIRICALLY_SUPPORTED | active | vortex |
| EXP-LT-158 | 150_lt158_vacuum_polarization_screening_verification.py | EMPIRICALLY_SUPPORTED | active | alpha |
| EXP-LT-159 | 151_lt159_nonlocal_clr_spectral_pressure_verification.py | EMPIRICALLY_SUPPORTED | active | electron, vortex |
| EXP-LT-159B | 152_lt159b_nonlocal_clr_hard_gate_verification.py | ARTIFACT_RISK | active | vortex |
| EXP-LT-160 | 153_lt160_variational_k_electron_polaron_verification.py | ARTIFACT_RISK | active | electron |
| EXP-LT-165 | 157_lt165_cross_sector_clr_verification.py | EMPIRICALLY_SUPPORTED | active | alpha, electron, vortex |
| EXP-LT-166 | 158_lt166_schwinger_velocity_decomposition_verification.py | EMPIRICALLY_SUPPORTED | active | vortex |
| EXP-LT-167 | 159_lt167_ward_kernel_velocity_attribution_verification.py | EMPIRICALLY_SUPPORTED | active | bkt |
| EXP-LT-169 | 161_lt169_velocity_consistency_audit_verification.py | EMPIRICALLY_SUPPORTED | active | vortex |
| EXP-LT-170D | 162_lt170d_velocity_scaling_test.py | PROVED | complete | vortex |
| EXP-LT-161 | 154_lt161_nonequilibrium_transport_closure_verification.py | HYPOTHESIS | complete | alpha, electron, vortex |
| EXP-LT-170G | 166_lt170g_central_diff_ward_isotropic_verification.py | EMPIRICALLY_SUPPORTED | complete | electron |
| EXP-LT-174 | 169_shannon_clr_dynamics_verification.py | EMPIRICALLY_SUPPORTED | complete | alpha, k_bulk |
| EXP-LT-175 | 170_lt175_shannon_clr_vertex_correction_verification.py | EMPIRICALLY_SUPPORTED | complete | k_bulk |
| EXP-LT-177 | 177_lt177_breathing_vortex_k_dynamics_verification.py | EMPIRICALLY_SUPPORTED | complete | vortex |
| EXP-LT-178 | 178_lt178_kfield_normal_mode_spectrum_verification.py | EMPIRICALLY_SUPPORTED | complete | vortex |
| EXP-LT-179 | 179_lt179_vortex_gfactor_lattice_native_verification.py | EMPIRICALLY_SUPPORTED | complete | vortex |
| EXP-LT-180 | 180_lt180_size_scaling_mode_anatomy_verification.py | EMPIRICALLY_SUPPORTED | complete | vortex |
| EXP-LT-183 | 184b_lt183_vortex_ring_g2_convergence.py | EMPIRICALLY_SUPPORTED | in_progress | alpha, vortex |
| EXP-LT-187 | stability_map_alpha137.py | EMPIRICALLY_SUPPORTED | in_progress | 137, alpha |
| EXP-LT-188 | bipartite_clr_verification.py | HYPOTHESIS | complete | bkt, k_cross |
| EXP-LT-189 | sublattice_susceptibility.py | HYPOTHESIS | complete | bkt, k_cross |
| EXP-LT-190 | bkt_rg_flow.py | HYPOTHESIS | complete | 137, bkt |
| EXP-LT-191 | skyrmion_frame_soliton.py | EMPIRICALLY_SUPPORTED | active | hedgehog, k_bulk, skyrmion |
| EXP-LT-192 | skyrmion_spontaneous.py | EMPIRICALLY_SUPPORTED | complete | skyrmion |
| EXP-LT-195 | coupled_vortex_skyrmion.py | REFUTED_BY_EXPERIMENT | complete | skyrmion, vortex, winding |
| EXP-LT-196 | coupled_vortex_skyrmion.py | REFUTED_BY_EXPERIMENT | complete | skyrmion, vortex |
| EXP-LT-197 | gauge_skyrmion.py | EMPIRICALLY_SUPPORTED | complete | skyrmion |
| EXP-LT-198 | spontaneous_matter_creation.py | PENDING | active | skyrmion |
| EXP-LT-200 | d9_vortex_mc_gauge.py | EMPIRICALLY_SUPPORTED | complete | skyrmion, vortex |
| EXP-LT-203 | metric_tensor_wave_hamiltonian.py | EMPIRICALLY_SUPPORTED | active | bkt, vortex |
| EXP-LT-205 | bench_sim_3_coherent_array.py | INFORMATIVE_NEGATIVE | active | bkt |
| EXP-LT-206 | bench_sim_6_virtual_bench.py | INFORMATIVE_NEGATIVE | active | bkt, k_bulk |
| EXP-LT-208 | bench_sim_5_repulsive_branch.py | INFORMATIVE_NEGATIVE | active | bkt |
| EXP-LT-209 | bench_sim_critical_susceptibility.py | INFORMATIVE_NEGATIVE | active | bkt |
| EXP-LT-210 | bench_calc_critical_nudge.py | HYPOTHESIS | active | bkt |
| EXP-LT-211 | geff_hierarchy_explorer.py | EMPIRICALLY_SUPPORTED | active | bkt |
| EXP-LT-213 | geff_prefactor_derivation.py | EMPIRICALLY_SUPPORTED | active | bkt |
| EXP-LT-214 | geff_gravity_lce.py | EMPIRICALLY_SUPPORTED | active | alpha |
| EXP-LT-215 | geff_convergence.py | EMPIRICALLY_SUPPORTED | completed | alpha, bkt |
| EXP-LT-216 | geff_prefactor_refinement.py | EMPIRICALLY_SUPPORTED | completed | alpha |
| EXP-CH-103-UGATE | train_metal.rs | EMPIRICALLY_SUPPORTED | active | bkt |
| EXP-LT-218 |  | INFORMATIVE_NEGATIVE | active | bkt, k_bulk |
## Part 6: registry entries read in detail (narrative; tables above in Part 7)

### research_registry/theorem_registry.yaml (288,626 bytes; header last_updated 2026-04-06)
Entries read in full for: LT-105, 106, 174, 184, 186-191, 192-198, 199, 200, 204, 214-221 (alpha chain, BKT, vortex/skyrmion, CLR); with notes read for LT-10, 38, 47, 52, 70, 72-76, 108, 122, 153, 154, 170, 183, 185. Others matched only incidentally (see table).

- LT-214 (HYPOTHESIS, active; primary_doc papers/publication/clr_bkt_soc/paper.tex; verification_artifacts empty list). Title "Self-Organized BKT Criticality via the Coherence Learning Rule". The 2026-04-03 journal records "LT-214 registered as PROVED"; the registry label is HYPOTHESIS. Notes record, in this order: the original claim (CLR self-tunes K_eff to K_BKT=2/pi; "K_BKT is the unique stable attractor"); the Fiedler anticorrelation F_core/F_bulk ~ (w0/eps)^2 "proved analytically, verified 4 decades"; "5th diamond filter: vortex persistence requires d>=3"; "Dual attractor: Shannon-only -> K_eq=2.10, Shannon+Fiedler -> K_BKT=1.62"; then (a) "(OVERCLAIM, corrected 2026-06-20 -- does NOT close it.) The K_bulk -> 16/pi^2 step in the alpha derivation remains OPEN: the value is algebraically forced GIVEN vortex marginality (K_eff = K_BKT = 2/pi), but marginality is itself the open dynamical question, so the conjectural step is relocated, not closed" and (b) "STATUS CORRECTION (2026-06-20, foundation audit). The headline 'CLR self-tunes to exactly K_BKT = 2/pi as an autonomous single-lambda attractor' is REFUTED, proof-grade, by three independent lines: (i) the bulk/Shannon gradient flow provably REPELS from K_BKT (normalized logslope +0.91; deterministic from all K_init); (ii) the RG-derived vortex free energy carries the BKT essential singularity ... exactly zero pinning curvature, and the Kosterlitz cliff is wrong-signed; (iii) a seeded-vortex 2D sim (L=24, 20k steps) keeps n_vortex=1 but orders to cos_bulk=0.9995 with a FLAT radial K profile (2.17 core-to-edge). The published stability margin covertly used two inconsistent values of lambda. WHAT SURVIVES: the vortex is NECESSARY (one-sided wall below K_BKT) = PROVEN; and K_bulk ~ 16/pi^2 as a CONSTRAINED operating point (CLR drive ^ marginality cap) is EMPIRICAL-conditional (~1.5% low in the living Kuramoto/PLM regime; converged:false in the saved L=8 artifacts). The 'overshoot to 2.1' is the thermal/no-vortex channel = WRONG dynamics ... Net: K_BKT = 2/pi is IMPORTED (Kosterlitz vortex-marginality), not a CLR dynamical output. Refs: foundation/docs/COHERENCE_FIRST_FOUNDATION.md sec.3 and sec.8; certs out/keystone2_*.py, clr_vortex_kbulk_cert.py, diag2.py"; and (c) HONEST-STATUS 2026-07-05: "[H-STIFF] the frozen-PLM local coupling K_eff equals the stiffness K in the vortex free energy ... HYPOTHESIS (unproven link L1); on a frozen-J (non-dynamical) lattice this identification FAILS (bare beta_c ~ 1.12 vs renormalized jump 2/pi, measured EDGE_MEMORY_TEST_2026-07-05)" and "beta = 2/pi is disordered BULK on the honest 2D-XY lattice ... per-L crossings beta*(L) -> 1.08 (L=32), 1.10 (48), 1.12 (64), 1.21 (96)".
  Evidence check: foundation/docs/COHERENCE_FIRST_FOUNDATION.md EXISTS (not opened); out/keystone2_bulk_repulsion_repro.py, keystone2_dressed_clr_test.py, keystone2_fiedler_clr_attractor_test.py, keystone2_stability_check.py EXIST; out/clr_vortex_kbulk_cert.py and out/diag2.py NOT FOUND at those paths (ls). out/keystone2_dressed_results.json EXISTS and I opened it: "fixed_points_SOC_lambda": [] for all three cliff models; "converge_from": all initial K go to 0.0; "lambda_to_pin_KBKT_exact_boundvortex": 0.0722; "exact_pin_is": "UNSTABLE/repelling"; LAM_SOC=0.1444 (twice the exact-pin value). This agrees with the registry's correction (EXISTS and CONFIRMED in direction; the specific figures "logslope +0.91", "cos_bulk=0.9995", "2.17" were not located in that json). foundation/docs/EDGE_MEMORY_V2_VERDICT_2026-07-05.md, EDGE_MEMORY_TEST_2026-07-05.md, EDGE_LAW_PINNING_2026-07-04.md, ALPHA_2PI_ROLE_AUDIT_2026-07-05.md EXIST (not opened).
  Flag (a): yes, negative/mixed: records a seeded 2D vortex that keeps n_vortex=1 for 20k steps while K adapts but with flat K profile (no localized core). Flag (b): YES, strongly: it relocates step 8 (CLR -> K_BKT) from PROVED to HYPOTHESIS with 2/pi "IMPORTED".

- LT-187 (EMPIRICALLY_SUPPORTED, active). "MAJOR FINDING: alpha = 1/137.032 from three axioms with 0.003% accuracy. Axiom 3: Magnetic critical point K_cross = 2 x K_BKT^2 ... Theorem: alpha = R0(K_BKT)^4 x (K_BKT/K_cross)^[1/sqrt(e) + alpha/(2 pi)] ... Simplifies to alpha = R0(2/pi)^4 (pi/4)^[1/sqrt(e) + alpha/(2 pi)]". "Key relationship: K_cross = 2 x K_BKT^2 (needs theoretical justification)." So the formula's base pi/4 = K_BKT/K_cross rests on K_cross = 8/pi^2 which is an observed number (LT-186: "Phase transition discovered at K_cross = 8/pi^2 ~ 0.8106: diamagnetic vs paramagnetic. K_cross/K_BKT = 4/pi (verified to 0.57%). R0(K_cross) = 3/8 (verified to 0.07%)"), and LT-189 "K_cross/K_BKT^2 = 2.0 observed in simulation (0.56% accuracy)... HYPOTHESIS: Factor of 2 comes from N_sub = 2 sublattices". Primary_doc papers/current/lattice_theory/alpha_minimal_derivation.md EXISTS; scripts/verify_alpha_137.py EXISTS. I reproduce the 137.0320 (28.8 ppm low) value (above). 
- LT-190 (HYPOTHESIS): "1/sqrt(e) exponent from BKT essential singularity. Numerical match: Required n0 = 0.606650, 1/sqrt(e) = 0.606531, discrepancy 0.02%. GAP: Need explicit RG calculation." The exponent was back-solved from the target (n0 = 0.606650 is the value that gives exactly 137.036 from the formula) and compared with 1/sqrt(e). In EXP-LT-190 (experiment registry, claim_label HYPOTHESIS, status complete) the note says "DERIVED: the 1/sqrt(e) exponent arises from BKT essential singularity ... THIS CLOSES THE FINAL GAP in the alpha = 1/137 derivation" while the theorem entry LT-190 labels it HYPOTHESIS with "derivation INCOMPLETE": own status inconsistent between theorem and experiment entries (theorem label HYPOTHESIS; experiment note says DERIVED).
- LT-188 (HYPOTHESIS, NEGATIVE RESULT): bipartite CLR "K_dot = eta (R0(K)^2 cos(dtheta) - K/r)"; "Emergent r* = K_BKT/R0(K_BKT)^2 ~ 6.92"; "Simple R0^2 CLR is UNSTABLE at K_BKT -- dK_dot/dK = +0.117 > 0. K_BKT is a repelling fixed point, not an attractor" (EXP-LT-188 confirms). Script experiments/lattice_theory/scripts/bipartite_clr_verification.py named.
- LT-191 (HYPOTHESIS): K_cross = N_sub K_BKT^2; "TESTABLE ... triangular lattice K_cross = 0.405 ... AWAITING EXPERIMENTAL TEST"; claims "If universe were non-bipartite, alpha ~ 1/90".
- LT-199 (EMPIRICALLY_SUPPORTED): VP crossover closure to 0.005 ppm; "Exact coefficient c = 2.989 vs z-1 = 3 (99.6% match)"; closing line "physical derivation of why c = z-1 pending formal proof". primary_doc journal/theory/2026-03-13-crossover-scale-discovery.md EXISTS. Different mechanism from the 04-03 LCE chain. Registry does not link the two.
- LT-106 (EMPIRICALLY_SUPPORTED, "Route D: R0(K_BKT)^4 = 0.00845, within 16% of 1/137"; K_match = 0.6115). EXP-LT-117 (HYPOTHESIS label): same numbers. Results out/lt106_effective_coupling_constant.json CONFIRMED (above).
- LT-184 (HYPOTHESIS, draft, "STATUS: PENDING"): running alpha from vortex-ring susceptibility; "LT-183 operates at K_eq ~ 0.87-0.91 (r_clr=6.0), giving alpha_D ~ 1/40".
- LT-186 (EMPIRICALLY_SUPPORTED): "Schwinger formula a = alpha/(2 pi) emerges from K-cloud dynamics ... with 95% accuracy at r_clr=6.0. The frozen bound state has ZERO magnetic moment"; K_cross findings. Artifacts out/lt183b_r5.5_bscan.log etc. (not checked).
- LT-200 (EMPIRICALLY_SUPPORTED): gravity prefactor alpha_G = (4/pi)(1+z alpha) alpha^(z^2+z+1), later refined to (z/R0) cos_eff^2 n_DW^d (1+2 alpha^2) "6.7 ppm"; assumptions: "walk-count exponent: each walk of length <= 2 contributes one power of alpha"; notes list "OPEN: prove walk-to-coupling mapping", "OPEN: derive (z/R0)(cos_eff^2)(n_DW^d) from first principles", "Exhaustive search over 280k product combinations confirms n=21 uniquely best" (a search-found formula). Later (journal 2026-05-29, in my slice) re-labelled DERIVED_AS_CONVENTION.
- LT-216 (claim_label DERIVED, status active; outside the three-value enum): Koide: "Shared-bond correction: j(j+1)_eff = j(j+1) x (1 - R0^2/n) for double plaquette"; "Results: mu/e 206.72 (0.02%), tau/e 3477.8 (0.02%), Q = 0.66670 (46 ppm)"; "Discovery path: LT-215 (cross-section FALSIFIED) -> BKT amplification -> eps = R0^2 -> zV sub-leading -> j=5 from paths -> shared-bond -> 46 ppm" (a documented search path in which the tau correction was added to reach the target). Journals of 04-04 call the same formula HYPOTHESIS; registry says DERIVED. open_validations: "Rigorous proof that zV replaces eta=1/4 from the Kosterlitz RG", "D9 numerical measurement of M_dressed(j)".
- LT-215 (FALSIFIED, closed): matches 04-04 negative; JSON CONFIRMED. LT-217 (EMPIRICALLY_SUPPORTED): "cos_dressed converges to 2/3 within 5% at L=8,12,16,24 (0.668, 0.632, 0.658, 0.672)" -- values scatter by 6% (0.632 deviates 5.2% from 0.6667). LT-218 (DERIVED): proton hedgehog 15.036; open validation "D9 simulation measurement of Skyrmion mass gap to confirm j(j+1)_eff ~ 15.036", "Prove Casimir addition". LT-219 (DERIVED; "Verify noise formula stabilizes I_phase at R0 across multiple lattice sizes" still open). LT-220 (EMPIRICALLY_SUPPORTED): Genesis; verification_artifacts lattice_engine/out/genesis_l48_enhanced/run.log: NOT FOUND (directory lattice_engine/out does not contain it; lattice_engine/out exists with other apr_* files). LT-221 (HYPOTHESIS).
- LT-174 (EMPIRICALLY_SUPPORTED): notes quoted above. I checked result file out/lt174_shannon_clr_dynamics.json EXISTS and CONFIRMED: primary L=32, r=6.0, 6/6 gates, K_alive_mean 2.0826 (K_bulk_ref 2.1365, frac 0.975), dead bonds 108, revived 106 (98.1%), K_dead_mean 0.336, final lambda_2 0.0509, converged true; r=4.5 run: 5/6, "converged false". Script experiments/lattice_theory/canon/v4_2026-02-14/169_shannon_clr_dynamics_verification.py: I read header and lines 537, 581: it is a 2D lattice (section "# 2D Lattice (vectorized)", n_active 2048 = 2*32^2 bonds) with a vortex-antivortex pair imposed as a fixed phase pattern, `theta = make_vortex_pair(L, [L//4, L//2], [3*L//4, L//2])`; dynamics "K_dot_ij = eta[R0(K) cos(dtheta0) - 2 lambda K] + eta I_phase S_ij" with Delta theta_0 the fixed (frozen) phase differences. So "vortex protection" means core bonds revive (K_dead_mean 0.34) with phases FROZEN; no winding persistence measured. Its K_bulk 2.08 is under Shannon CLR at r=6, not 16/pi^2.
- LT-192/193 (EMPIRICALLY_SUPPORTED): thermal CLR and emergent Skyrme term: "E_eff(x) = -8.46 + 17.51 x - 9.05 x^2", "SKYRMION_FORMED at L=12 beta=5 ... Eventually dissipates: T^3 torus has pi_3(T^3) = 0". Result out/skyrmion_spontaneous_D_L12_s42.json EXISTS (not opened).
- LT-194 (REFUTED_BY_EXPERIMENT, complete) and LT-195 (EMPIRICALLY_SUPPORTED, complete): see below for the files I opened. LT-196 (EMPIRICALLY_SUPPORTED): "Kuramoto Vortex Bootstrap ... omega ~ atan2(y,x)/(2 pi) ... nucleates winding W=+1 at step 90-120 from uniform/random phases ... W=+1 achieved at L=6,8" (frequency drive supplies the winding; this is not self-organisation by K). EXP-LT-196 (a different thing, same number) is "REFUTED_BY_EXPERIMENT", the negative-lambda follow-up of EXP-LT-195 -- the registry reuses "LT-196/EXP-LT-196" for two different subjects.
- LT-197/198 (EMPIRICALLY_SUPPORTED): D9; "SPONTANEOUS L=8: M_sky_indep = 3.11 (random init), 3.12 (identity init)"; M_dressed ~ 4x M_bare. All single-seed (CURRENT_STATE l.64).

Result files opened for thread 3/4 (outside the YAML, cited by registry entries):
- out/gauge_skyrmion_G2_L12_bg2.0_s42.json (EXP-LT-197 G2, cited by LT-195): EXISTS. Fields: L=12, N=3456, n_bonds 6912, seed 42, beta=5.0 (frame MC temperature), beta_g=2.0, r_F 6.0, n_mc_steps 20000, n_equil 2000, hedgehog kick_strength 1.0 radius 2.598. CONFIRMED M_skyrmion: 507.8 (sweep 100) -> 430.8 (200) -> 409.1 (300) -> 380.5 (400) -> 332.2 (600) -> 327.9 (1100) -> 326.9 (10100) -> 329.3 (19900) -> 330.3 (20000); n_dead_frame: 41 (sweep 100), 12 (400), 0 from sweep 600 on; mean_plaquette 0.943. Registry's "M_sky = 330 +- 6 through ALL 20,000 sweeps -- ZERO DRIFT" is true after sweep ~600; in the first 600 sweeps M_sky fell from 508 to 332. The file's own "verdict" field reads SKYRMION_DISSIPATED with dissipation_sweep 600 (the script defines verdict = SKYRMION_SURVIVED if n_dead_final > 0, l.1324: i.e. dead-bond count, not M_sky) while the registry labels it CONFIRMED on M_sky: two metrics, opposite labels.
- out/gauge_skyrmion_G1_L12_bginf_s42.json (sigma-model control): EXISTS and CONFIRMED: M_sky 334.6 (sweep 100) -> 259.1 (10100) -> 60.7 (19900) -> 59.7 (20000); n_dead 63 -> 0, dissipation_sweep 16300, verdict SKYRMION_DISSIPATED.
- Update rule in experiments/lattice_theory/scripts/gauge_skyrmion.py (I read l.1425-1475): frames R_i (SO(3)) free (Metropolis MC at beta=5), gauge links V (SU(2), G2 only) free (MC at beta_g), K_F per bond adiabatically set each sweep: `cos_dressed = gauge_dressed_frame_alignment(R, V_so3, ei, ej)` then `K_F[:] = kstar_lut.evaluate_K(cos_dressed)`; a hedgehog is injected by hand ("Inject hedgehog Skyrmion", rotation by f_val = kick_strength*pi*max(1 - r/kick_radius,0)); run 20000 sweeps after n_equil 2000. Controls: G1 (no gauge dynamics, same adiabatic K). No control with fixed uniform K_F in this script.
- out/coupled_vortex_skyrmion_E2_L12_s42.json (EXP-LT-195 E2 "Isolated vortex control", cited by registry EXP-LT-195 as "(E2) Isolated vortex: pi_1 stable, W=+1 survives 20k sweeps"): EXISTS and DIFFERS from the registry sentence. L=12, N=3456, n_bonds 6912, beta=5.0, r_phi 5.8927, 20000 sweeps (n_equil 2000), initial_winding 1, **final_winding 0, verdict VORTEX_DISSIPATED, final n_dead_phase 0**. Winding history (records every 100 sweeps): W=1 at sweep 100; W=0 at 1200; then it fluctuates (2, 0, 1, 2, 0, -1, 1, 0, 1, -4, 6, -2) up to sweep 2700 and is 0 from sweep 2800 to 20000; cos_dth_mean rises from 0.90 (sweep 100) to 0.991 (sweep 20000); K_phi_mean 2.04 -> 2.07. The L=6 file out/coupled_vortex_skyrmion_E2_L6_s42.json (N=432, 500 sweeps) says VORTEX_STABLE (W 1, 2, 1 at records 50/300/500; n_dead_phase 106). Update rule in coupled_vortex_skyrmion.py protocol_e2 (read l.1236-1296): phases free (Metropolis phase MC at beta=5 with effective energy), K per bond adiabatic: `cos_dth = phase_bond_alignment(theta, ei, ej)` then `K_phi[:] = kstar_lut.evaluate_K(cos_dth)`; vortex injected by `theta = init_vortex_line_phase(positions, center, axis=2)`. No fixed-uniform-K control inside E2. So in the registry's own isolated-vortex control at L=12 with adaptive K the winding was lost within ~2800 of 20000 sweeps. Flag (a) for this entry: YES, against persistence at L=12 (with adaptive per-bond K and free phases at beta=5); the L=6 run shows persistence only for 500 sweeps.
- out/lt105_vortex_clr_equilibrium.json (LT-105) CONFIRMED (threshold at cos 0.957); out/lt106_alpha_gap_closure.json CONFIRMED (A_exact 8.8600).

### research_registry/experiment_registry.yaml (228,169 bytes; mtime 2026-09-23)
Matched entries (71) are in the Part 7 table. Entries read in detail: EXP-LT-117, 115, 114, 174, 175, 183, 187-191, 195-200, 203, 205, 206, 208-211, 213-216, 218, 161, 170D, 61. Highlights not already given above:
- EXP-LT-187 (EMPIRICALLY_SUPPORTED, in_progress, "STATUS: IN_PROGRESS (PID 59693)"): "Stability Map alpha = 1/137: tests 5 initial K-field distributions x 4 seeds x 3 lattice sizes (L=4,6,8). ALL configurations converge to alpha = 1/137.032 (0.0029% error). K_eq varies (4.1-4.5) ... but alpha formula gives constant result. This demonstrates alpha is a UNIVERSAL ATTRACTOR." Because the formula R0(2/pi)^4 (pi/4)^(...) contains no K_eq at all, the constancy is of a closed formula. Script experiments/lattice_theory/scripts/stability_map_alpha137.py named; result out/stability_map_full.json: not checked.
- EXP-LT-218 (INFORMATIVE_NEGATIVE, active, 2026-09-03; primary_path experiments/fss/): preregistered K_bulk finite-size scaling "frozen-phase 191-birth Shannon-CLR protocol": "K_bulk(600k) = 1.599 +- 0.004 (cold), kappa = 0.986 ... Matched shuffled-cos null lands 5.3% lower. Established before dynamics: r selected by the target on both documented routes; static per-bond fixed point alone gives kappa_geom = 0.9965 +- 0.0012 (L=16..64); random phases give the same band; K_BKT enters nowhere; the stage-0c Fiedler channel is the disconnected-graph fallback for 1249/1250 calls. ... The da1 co-evolution protocol is a different, L-erratic object (2.075/1.268/1.943 at L=6/8/10). DEVELOPMENT tier; no claim credit". Terminal token KBULK-FSS-A-NOCONVERGE-L8 (0/16 L=8 runs converged). experiments/fss/results/REPORT.md EXISTS: CONFIRMED (line 10 terminal token; anchor runs K_bulk 1.5993, 1.5992, kappa 0.9865, 0.9864; 16/pi^2 = 1.6211 so these are 1.35% low). Note on r: r = 5.893 is the same r_clr used in koide_d9_protocol.py (journal 04-04) and in the fss anchor runs. My own check (small python): the cos=1 per-bond fixed point K* = (r/2) R0(K*) is 2.104 at r=5.893 (matching the '2.10' Shannon-only K_eq of the 04-03 note) and 2.172 at r=6.0; the r that would put the cos=1 fixed point exactly at 16/pi^2 = 1.6211 is r = 5.190. So the 1.599 measured here is not a product of r alone; the registry note's own phrase 'r selected by the target on both documented routes' is not something I verified. Flag (b): yes (K_bulk step of the chain); flag (a): the protocol is "frozen-phase" (phases frozen).
- EXP-LT-174 (complete): "4-phase protocol: primary (L=32, r=6), r-sweep (4.5-12), grid convergence (L=16-32), seed sensitivity ... r=4.5 intrinsic limit cycle at 7e-3".
- EXP-LT-191: "Frame texture frozen (quenched approximation -- only K_F evolves, R_i fixed)". EXP-LT-200 (D9): "Phase 1 (NUCLEATION) frozen vortex + sublattice downfold + MC frames + 3-torque gauge CLR; Phase 2 (INDEPENDENCE) remove vortex, full-lattice MC + gauge confinement" -- vortex frozen in nucleation (flag (a): the vortex is not tested for persistence; it is removed on purpose in phase 2; the Skyrmion is what persists).
- EXP-LT-114/115 (labels HYPOTHESIS though the theorem entries are EMPIRICALLY_SUPPORTED): "8/8 PASS" ledger tests of LT-103/105. EXP-LT-117 label HYPOTHESIS. 
- EXP-LT-153/154: ruled out thermal annealing; EXP-LT-159B and EXP-LT-160 ARTIFACT_RISK; EXP-LT-161 HYPOTHESIS "unreliable due to cadence instability" (while theorem entry LT-161/162 are EMPIRICALLY_SUPPORTED: label mismatch).
- EXP-LT-205/206/208/209 INFORMATIVE_NEGATIVE: bench simulations at L=8, L=2, L=6: "No BKT physics -- 16 sites too small" (EXP-LT-206), "ARTIFACT: tensor response is CONSTANT regardless of delta_K ... Apparent chi divergence is 1/delta_K artifact" (EXP-LT-209). EXP-LT-210 HYPOTHESIS.
- EXP-LT-211/213/214/215/216: G_eff search and refinement (see LT-200).
- EXP-CH-103-UGATE (EMPIRICALLY_SUPPORTED per registry, but CURRENT_STATE re-tiered the same result to HYPOTHESIS on 2026-07-09 by adversarial audit): the experiment registry label was not updated.

## Part 8: papers/opus_45 and the skipped graph file

### papers/opus_45/coherence_energy_matter.md (file dated Dec 2025; "Version 2.0 -- Foundations")
- Threads 1 (definition only), 3 (electron hypothesis). Kind: first-principles foundation paper. Read lines 940-1056 (Part V, section 15) and keyword hits.
- Hypothesis 15.1 (l.945-958): "The electron is a topologically stable PLM ... toroidal topology; toroidal winding n=1 (charge); poloidal winding m=1/2 (spin) ... **Status**: This is a hypothesis, not a theorem." Proposition 15.1 (spin from poloidal winding): the text derives e^{i pi/2} = i, writes "Wait, this gives i, not -1. Let me reconsider", and ends "**Honest Statement**: The toroidal model with m = 1/2 is consistent with spin-1/2 behavior, but proving the full spin-statistics theorem requires QFT machinery beyond this framework." Definition 15.3 (l.1041-1049): alpha = e^2/(4 pi eps0 hbar c) ~ 1/137.036 is given as the defining physical constant, not derived; "alpha measures the strength of coherence coupling ... that alpha << 1 means weak coupling". Theorem 15.1 charge conservation from winding invariance (topological argument, "Proof" lists four ways winding could change).
- No simulation. Flags (a) no. (b) no (alpha is an input here, December 2025: the lattice alpha derivation had not begun in this paper).

### papers/opus_45/coherence_origin_of_spacetime.md (Dec 2025)
- Threads 3. Read Chapter 4 (l.205-290). "Mass is locked coherence" (l.~215); "An electron is a phase vortex on T^2" after citing Williamson and van der Mark (1997) toroidal-photon model (l.238-246); particle table: electron T^2 (1,1), proton "More complex (knot?)", neutrino "(1,0)?" (l.275-280). Status: proposal. No run. Flags no/no.

### papers/opus_45/experimental_coherence_physics.md (Dec 2025)
- Threads 3 (plan). Section 9.3 "Experiment: Topological Defects as Particles" (l.660-690): protocol to create a vortex and check persistence, inertia, interaction; "Expected results: Persistence: yes (topologically protected) ... Interaction: should attract (opposite winding) or repel (same winding)". It is a pre-registration-like plan with expected outcomes; no results in this file. Flags (a) no; (b) no.

### papers/opus_45/coherence_papers_combined.md (Dec 8 2025; 269,932 bytes)
- Compilation of the opus_45 papers. Keyword hits (alpha, 137, toroidal, winding, vortex) fall in: Part V (l.540-630: same as coherence_energy_matter section 15, incl. Definition 15.3 alpha at l.625-628), l.1538 ("Electromagnetic charge = winding number"), l.1815, l.2556-2572 (toroidal topology of coherence manifold), l.4111-4127 (same experiment 9.3 plan as above). There is no mention of BKT, Kosterlitz, 2/pi, skyrmion, hedgehog, or Hopf in the file (grep). I read the hit regions, not the whole file. Flags no/no. The BKT/diamond-lattice work appears in none of these papers.

### research_registry/conceptual_dependency_graph/graph.json
- Skipped by instruction (brief). Not read.

## Part 9: closing sections

### 1. Chronology (my slice, in date order)
- Dec 2025 (papers/opus_45, files dated Dec 1 to Dec 10): electron proposed as toroidal phase vortex (Hypothesis, with "Honest Statement" that spin-1/2 is not derived); alpha = 1/137.036 taken as the measured defining constant; planned (not run) vortex-persistence experiment 9.3.
- Feb 2026 (agent capsules; registry notes): LT-72/73 (vortex charge = winding, 2D BKT energy check 0.26%), LT-75 (learning = confinement), LT-79/81/83/84/86 (3D/4D loop and surface gas), LT-103 (vortex velocity redistribution 0.275), LT-105 (per-bond CLR threshold cos > 4/r, core dead), LT-106 (alpha_CLT = R0^4, K_eff screening A = 8.860 ~ pi^2-1), LT-107 (g-2 6% of Schwinger).
- Mar 2026 (registry/CURRENT_STATE items; journals outside my slice): EXP-PLAQ (MC V = 0.0161 vs R0^4 = 0.00845), EXP-ALPHA-CORR (all corrections wrong direction), LT-199 (VP e-fold match closes 29 ppm to 0.005 ppm; coefficient 2.989 identified with z-1=3), LT-187..191 (alpha = R0^4 (pi/4)^(1/sqrt e + alpha/2pi); K_cross = 2 K_BKT^2 observed), LT-191/192/193 skyrmion CLR (frames quenched; thermal CLR; metastable ~7000 sweeps), LT-194 seagull refuted, LT-195 gauge confinement (M_sky 330 flat after sweep 600), LT-196/197/198 D9.
- 2026-04-03: "alpha derivation chain closed: 14/14 steps PROVED" (LT-214 registered PROVED); 1.5 ppb; Fiedler proposition; dual attractor 2.10 vs 1.62; 5th diamond filter.
- 2026-04-04 (8 journals): Koide ladder: leading BKT amplification fits tau (j=11/2), eps = R0^2, muon gap fundamental, "honest status" (single-parameter), j_tau = 5 integer, three generations from path classes, 22 ppm via tau mixing; D9 cross-section falsified (Q = 1/3, masses 1:1:1; LT-215 FALSIFIED).
- 2026-04-05/06: Kuramoto not phase MC (persistence of vortex requires omega_i drive), proton hedgehog 15.036 (4.9 ppm), tau with shared-bond correction (156 ppm), derived BKT noise formula, Genesis L=48 10000 steps (M_sky 5125), hydrogen/deuterium/transmutation, session master journal "PROVEN" list.
- 2026-04-07 to 04-09: transformer-compression journals (BKT only as analogy); one-paragraph speculation linking d_eff~5 to alpha; one bug report (getattr weight assignment invalidated earlier "88.9% lossless" results).
- 2026-04-22: sign-off reflection (compression ceiling; Living Mind path); restates 1/alpha to 1.5 ppb.
- 2026-04-23/24: Living Mind K-collapse mining report (restates alpha formula "PROVED", K_bulk 16/pi^2 only for static vortex lattice; vortex pinning as plan); L1 sweeps; LT-05 R_crit = 84 not 2.5.
- 2026-05-29: gravity prefactor rigor investigation: G chain prefactor "search-found" -> DERIVED_AS_CONVENTION; alpha session "ahead": dumbbell R0^2 retired for hexagon R0^6; R0 erratum 0.2975 -> 0.3032.
- 2026-06-20 (registry note): foundation audit REFUTES the "CLR self-tunes to K_BKT" headline (LT-214) as proof-grade; 2/pi "IMPORTED".
- 2026-07-05 (registry notes): [H-STIFF] hypothesis; 2/pi is disordered bulk on the honest 2D-XY lattice (bare beta_c ~ 1.12); alpha_2pi_role audit. 2026-07-09: adversarial audit re-tiers Living Mind items. 2026-07-17: NS ledger lists "BKT/destructive shell-RG explanations contradicted by their controls".
- 2026-08-13: CURRENT_STATE header updated (body mostly unchanged since Feb to April).
- 2026-09-03: EXP-LT-218 K_bulk FSS: 1.599 (not 1.621); "K_BKT enters nowhere"; no convergence in 16/16 runs.

### 2. Strongest positive evidence in my slice
(i) Alpha chain as derivation, not fit:
- research_registry/theorem_registry.yaml LT-187 notes: closed formula alpha = R0(2/pi)^4 (pi/4)^[1/sqrt(e) + alpha/(2 pi)], "involves only pi, e, and Bessel functions"; I reproduced 1/alpha = 137.03205 from it (28.8 ppm low) with no free parameter in the formula as written (my python, see Part 5).
- journal/theory/2026-04-03-alpha-derivation-chain-closed.md l.26-43 (14-step table; 1/alpha = 137.035999, 1.5 ppb) and l.59-60 (R0(2/pi) ~ 1/(2 sqrt e) coincidence is explicitly "NOT used").
- journal/theory/2026-05-29-gravity-prefactor-rigor-investigation.md l.18 and 37-38: an independent session's character-series calculation "forces" the shared-bond power p=2 (R0^2 tree-exact); "Both sessions independently converged on the same rigor structure (forced skeleton + conventions/model for the precision digits)".
- research_registry/CURRENT_STATE.md l.54 (EXP-PLAQ): own MC check showed the formula is built from analytic Bessel objects, not MC averages (an explanation, not a test).
(ii) Coupling rule holding or stabilising a vortex/winding/knot:
- out/lt174_shannon_clr_dynamics.json (EXISTS and CONFIRMED): L=32 2D lattice, 2048 bonds, imposed vortex-antivortex pair, Shannon-CLR revives 106 of 108 dead core bonds (K_dead_mean 0.336), K_alive_mean 2.083 (phases frozen).
- out/gauge_skyrmion_G2_L12_bg2.0_s42.json (EXISTS and CONFIRMED): skyrmion (frame field, not phase winding) with adaptive per-bond K and free SU(2) gauge links keeps M_sky = 326.9-332.2 from sweep 600 to 20000 (vs G1 control 334.6 -> 59.7, dissipation at 16300). The stabiliser is the added gauge sector, and the K rule is adiabatic per bond.
- out/coupled_vortex_skyrmion_E2_L6_s42.json: VORTEX_STABLE for 500 sweeps at L=6 (short, small).
- research_registry/agent_capsules/theory-LT-105 + out/lt105_vortex_clr_equilibrium.json: per-bond equilibrium has K = 0 in the vortex core (threshold cos > 4/r): a statement that the CLR kills core bonds, not that it holds the winding.
(There is no item in my slice where a phase winding persisted for long with K adapting, other than the seeded 2D L=24 20k-step run quoted in the LT-214 correction note, where n_vortex=1 persisted but with a flat radial K profile.)

### 3. Strongest negative evidence in my slice
(i) Against alpha chain being derivation:
- theorem_registry.yaml LT-214 notes: step 8 (CLR -> K_BKT) "REFUTED, proof-grade" (2026-06-20 audit): "K_BKT = 2/pi is IMPORTED ... not a CLR dynamical output"; label HYPOTHESIS vs the 2026-04-03 "PROVED". out/keystone2_dressed_results.json (EXISTS): fixed_points [], exact pin UNSTABLE/repelling; EXP-LT-188 (K_BKT repelling fixed point).
- LT-187 notes (2026-07-05 audit): bare beta_c ~ 1.12 vs 2/pi; "2/pi is disordered BULK on the honest 2D-XY lattice"; [H-STIFF] "unproven link L1".
- LT-190 / EXP-LT-190: required exponent n0 = 0.606650 vs 1/sqrt(e) = 0.606531 (0.02%): back-solved then identified; LT-189/191: K_cross = 2 K_BKT^2 observed 0.56%, "needs theoretical justification".
- LT-199 notes and CURRENT_STATE l.55: "Exact coefficient c = 2.989 vs z-1 = 3 (99.6% match)"; "physical derivation of why c = z-1 pending formal proof". LT-106 A = 8.860 vs pi^2-1 = 8.870.
- journal/theory/2026-04-04-koide-status-honest.md l.58: "the alpha LCE was understood analytically AFTER the numerical value pointed to the binomial structure".
- journal/theory/2026-05-29-gravity-prefactor-rigor-investigation.md l.13, 18: G prefactor "search-found"; dumbbell R0^2 retired for hexagon R0^6 in a later alpha session; "precision digits" rest on conventions/model.
- EXP-LT-218 (2026-09-03): K_bulk = 1.599 (REPORT.md CONFIRMED), "K_BKT enters nowhere", "random phases give the same band", "r selected by the target".
- CURRENT_STATE l.55-56: EXP-ALPHA-CORR corrections all in wrong direction; EXP-PLAQ MC value V_MC = 0.0161 gives 1/alpha ~ 72.
(ii) Against the coupling rule holding a vortex/winding/knot:
- out/coupled_vortex_skyrmion_E2_L12_s42.json (EXISTS; DIFFERS from registry sentence): isolated vortex, free phases + adaptive per-bond K, L=12, 20000 sweeps: final winding 0, VORTEX_DISSIPATED, winding lost by sweep ~1200-2800.
- LT-194/EXP-LT-195/196 REFUTED_BY_EXPERIMENT (seagull coupling destabilises skyrmion: 11,750 -> 1,300 sweeps; negative lambda 5,300).
- LT-192/193: skyrmion "eventually dissipates"; thermal CLR + kick DISSIPATED; metastable ~7000 sweeps at beta=5.
- EXP-LT-191: skyrmion CLR result is with frames frozen (quenched).
- LT-105 and apr29 report: "In the vortex core 100% (capsule: 70%) of bonds go to K*=0": CLR removes coupling at the core.
- LT-153: at CLR equilibrium 46.4% of bonds zero, 110 disconnected components (largest 18.8%); LT-160 polaron collapse (alive 0.536 -> 0.220, 0/950 revived).
- journal 2026-04-04 koide-cross-section-negative: the D9 vortex was nucleated by a driven frequency profile; no post-CLR winding measured. 2026-04-05 Kuramoto journal: "The BKT transition requires the vortex to PERSIST -- Kuramoto enforces this via omega_i": persistence supplied by external drive.

### 4. Claims made in my slice for which I found no supporting run, proof or file
- 2026-04-03 journal: "Fiedler ... Verified numerically over 4 decades on bottleneck graphs" and "confirmed: all vortices gone within 1000 steps on square lattice" (scripts named, exist, not opened by me); the K -> 16/pi^2 "vortex sector" result in the dual-attractor table has no run record in the journal (and the 06-20 audit says K_bulk 16/pi^2 is empirical-conditional, ~1.5% low).
- 2026-04-04 koide-BREAKTHROUGH: tau "by mixing" (52%/48%) -- no script; "inline computation (to be extracted)" in bkt-amplification note; j-selection rules not derived.
- Master journal Genesis (L=48, 10000 steps) and 2.36x transmutation, 1.92x deuterium: output lattice_engine/out/genesis_l48_enhanced/ NOT FOUND (also cited by LT-219/LT-220). transmutation.rs not seen in my partial listing.
- 2026-04-06 derived noise formula: Phi (linear departure function) chosen; no run verifying I_phase stays at R0 across sizes (LT-219 open_validations).
- apr29 report: cites CL/journal/theory/2026-04-21-session5-weighted-fiedler-fix.md and 2026-04-22-session7-alpha-inter-and-metal-kernels.md: NOT FOUND at those paths; "LT-174 Theorem 4.2" PROVED status stated, I did not locate the theorem text.
- LT-214 correction note cites out/clr_vortex_kbulk_cert.py and out/diag2.py: NOT FOUND at those paths.
- LT-187 / EXP-LT-187 "ALL configurations converge to alpha=1/137.032 ... universal attractor": experiment status "IN_PROGRESS (PID 59693)"; the quantity is a closed formula, and I did not locate out/stability_map_full.json.
- CURRENT_STATE l.45: LT-183 numbers G_ring (2026-02-28) not checked; the journal named there is outside my slice.

### 5. Later files that contradict earlier ones (pairs)
- 2026-04-03 journal "LT-214 PROVED, 14/14" vs theorem_registry.yaml LT-214 label HYPOTHESIS with "REFUTED, proof-grade ... K_BKT IMPORTED" (2026-06-20) and "[H-STIFF] unproven" (2026-07-05).
- 2026-04-03 journal / master journal (K_bulk = 16/pi^2 = 1.62 "PROVED") vs EXP-LT-218 (2026-09-03): K_bulk(600k) = 1.599; and vs LT-174/175 (Feb-Mar): K_bulk = 2.08.
- 2026-04-03 chain closes alpha via c1 (binomial) + delta c2 (dumbbell) LCE (1.5 ppb) vs CURRENT_STATE/LT-199 (March) closing it via VP e-fold matching (0.005 ppm) vs LT-106 (Feb) closing by vortex screening A = pi^2-1 (0.1%): three different closure mechanisms recorded for the same number; the 2026-05-29 note says the dumbbell R0^2 was retired for hexagon R0^6.
- 04-04 notes: koide-muon-gap says exact j_tau = 5.12; koide-j-equals-5 says 4.97 (same day).
- 04-04 koide notes label HYPOTHESIS; theorem_registry LT-216 label DERIVED (with a shared-bond tau correction not in the 04-04 notes); master journal "PROVEN" list includes "All lepton masses + proton mass (< 230 ppm each)".
- LT-103 (Feb) v_D^2_phys = 0.275 paramagnetic vs LT-153 (CURRENT_STATE l.147): "LT-103 value of 0.275 specific to uniform K=1, not physical CLR equilibrium" (0.010).
- LT-179 (L=16 anomalous moment) superseded by LT-180 (sign flips with L).
- LT-170 F2/Schwinger ~5.7 (170G) is "an ARTIFACT of the broken propagator" per 170H.
- EXP-LT-195 registry note "(E2) Isolated vortex ... W=+1 survives 20k sweeps" vs out/coupled_vortex_skyrmion_E2_L12_s42.json: final_winding 0, VORTEX_DISSIPATED.
- LT-195 registry "Skyrmion CONFIRMED stable 20k sweeps" vs same JSON's "verdict: SKYRMION_DISSIPATED, dissipation_sweep 600" (dead-bond criterion).
- apr29 report "R_crit ~ 2.5" vs LT05_NUMERICAL_PREDICTIONS (2026-04-24) "R_crit is 84 for L=4 cubic, not 2.5".
- apr29 report says vortex-core bonds 100% dead; LT-105 capsule says 70% of core bonds below threshold.
- CURRENT_STATE l.30 "NS regularity program -- UNCONDITIONAL" vs NS full-chain ledger (2026-07-17): "Any journal language declaring the classical proof unconditional" listed under falsified or superseded claims.
- Registry reuse of "LT-196/EXP-LT-196": theorem LT-196 (Kuramoto vortex bootstrap, EMPIRICALLY_SUPPORTED) vs EXP-LT-196 (negative-lambda seagull follow-up, REFUTED).
- EXP-LT-114/115/117 labelled HYPOTHESIS vs theorem entries EMPIRICALLY_SUPPORTED; EXP-LT-190 note "DERIVED ... closes the final gap" vs LT-190 HYPOTHESIS; EXP-CH-103-UGATE EMPIRICALLY_SUPPORTED vs CURRENT_STATE re-tier to HYPOTHESIS (2026-07-09).

### 6. Files I could not read or cut short
- research_registry/conceptual_dependency_graph/graph.json: skipped by instruction.
- research_registry/CURRENT_STATE.md: read all prose lines (1-262); skipped the roughly 100 "Known-good commands" lines (l.151-180 shown, remainder only listed commands; I used grep -v).
- research_registry/NAVIER_STOKES_AND_CLR_FLUID_FULL_CHAIN_2026-07-17.md (947 lines): header, grep hits and lines 450-470, 620-645 only.
- journal/theory/2026-04-08-vector-kuramoto-coupling-manifold-breakthrough.md (27 KB): lines 1-60, 150-185 and grep; not the 500+ lines of compression experiments.
- journal/theory/2026-04-09-continuous-clr-sculpting.md, 2026-04-09-dead-head-skip-design.md, 2026-04-09-fiber-bundle-compression-session.md, 2026-04-08-outstanding-experiments.md, 2026-04-08-pipeline-improvements-from-manifold.md: headers and keyword hits only (compression engineering; no thread content found).
- journal/theory/2026-04-07 and 2026-04-08 CLR-repair files: read in full.
- research_registry/theorem_registry.yaml and experiment_registry.yaml: all matching entries listed in tables; full narrative read only for the entries named in Part 6; the other ~60 matching entries (mostly incidental alpha/electron/137 hits in Schwinger-supplement and EEG entries) were read as title + labels + a keyword view, not line by line.
- papers/opus_45/*: only thread-word sections.
- Evidence files I did not open (existence only): papers/publication/coherence_lattice_alpha/{ALPHA_RIGOR_INVESTIGATION_HANDOFF.md, NUMEROLOGY_AUDIT.md, LCE_FRONTIER2_DERIVATION_NOTE.md}, foundation/docs/{ALPHA_2PI_ROLE_AUDIT_2026-07-05.md, COHERENCE_FIRST_FOUNDATION.md, EDGE_MEMORY_V2_VERDICT_2026-07-05.md, ADVERSARIAL_AUDIT_2026-07-09.md}, the March journals named in CURRENT_STATE.

### 7. Pointers out of my slice (important, to check against other readers' lists)
- papers/publication/coherence_lattice_alpha/ALPHA_RIGOR_INVESTIGATION_HANDOFF.md (hexagon R0^6 replacing dumbbell; l=1 matching-scale no-go), NUMEROLOGY_AUDIT.md, LCE_FRONTIER2_DERIVATION_NOTE.md, paper.tex (Section 5.5 three-part proof sketch cited by LT-214), scripts/alpha_137_verification.py.
- papers/publication/clr_bkt_soc/paper.tex and scripts (clr_bkt_convergence.py, diamond_clr_convergence.py, fiedler_proof.py, fiedler_drain_analysis.py): evidence for 2026-04-03 step 8.
- foundation/docs/COHERENCE_FIRST_FOUNDATION.md sec.3 and sec.8; foundation/docs/ALPHA_2PI_ROLE_AUDIT_2026-07-05.md; EDGE_MEMORY_V2_VERDICT_2026-07-05.md; EDGE_LAW_PINNING_2026-07-04.md; EDGE_MEMORY_TEST_2026-07-05.md; ADVERSARIAL_AUDIT_2026-07-09.md.
- out/keystone2_*.py (4 scripts) and out/keystone2_dressed_results.json (the refutation of the K_BKT attractor).
- out/coupled_vortex_skyrmion_E2_L12_s42.json and experiments/lattice_theory/scripts/coupled_vortex_skyrmion.py (isolated-vortex control: winding lost).
- out/gauge_skyrmion_G1/G2 JSON and experiments/lattice_theory/scripts/gauge_skyrmion.py (skyrmion stabilised by gauge links; adiabatic K).
- experiments/lattice_theory/canon/v4_2026-02-14/169_shannon_clr_dynamics_verification.py (2D L=32 imposed vortex pair; K only evolves) and 108_vortex_clr_equilibrium_verification.py.
- experiments/lattice_theory/scripts/alpha_crossover_scale.py, alpha_vp_efold_match.py, alpha_vp_two_loop.py; journals 2026-03-13-crossover-scale-discovery.md, 2026-03-13-vp-efold-matching-breakthrough.md, 2026-03-12-plaquette-correction-mc.md, 2026-03-12-alpha-analytical-corrections.md, 2026-03-12-vertex-rg-flow-bkt-critical-point.md.
- journal/theory/2026-03-03-skyrmion-frame-soliton-first-results.md, 2026-03-03-lt195-coupled-vortex-skyrmion-negative-result.md, 2026-03-04-lt195-gauge-confinement-skyrmion-stabilization.md, 2026-03-05-d9-spontaneous-skyrmion-genesis.md (and papers/current/lattice_theory/spontaneous_skyrmion_genesis.md).
- experiments/fss/ (README.md, results/REPORT.md, kbulk_fss.py, _run_birth_ref.py, FREEZE.json) and journal/theory/2026-09-03-exp-lt-218-kbulk-fss-noconverge.md.
- papers/current/lattice_theory/alpha_minimal_derivation.md, alpha_137_derivation_master.md, scripts/verify_alpha_137.py (LT-187 evidence); papers/publication/mass_spectrum_diamond/paper.tex; papers/publication/koide_frame_dressing/scripts/koide_verification.py (LT-216).
- lattice_engine/src/bin/genesis.rs, hydrogen.rs, deuterium.rs, proton_mass.rs, transmutation.rs (check transmutation.rs exists); lattice_engine/out/genesis_l48_enhanced/ (NOT FOUND at CL path; may be on the archive volume).

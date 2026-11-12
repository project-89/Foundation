# Vortex map: every vortex, skyrmion, knot and "electron" run in the coherence_lattice corpus

Researcher report, 2026-11-12. Read-only on every repository. No organism runs. Three small numpy scripts of my own
(scratch folder below), each run under a minute.

Paths used below:
- `CL` = `/Users/parzival/workspace/oneirocom/project89/wayfaring/06_intelligence/coherence_lattice`
- `CL/out` is a symlink to `/Volumes/WOVEN/p89-archive/wayfaring/06_intelligence/coherence_lattice/out`. Most result
  files for this work live there, not in `experiments/.../out`.
- `FD` = the Foundation checkout at `CL/foundation`, branch `claude/driven-lattice` (commits `d451edabc`, `eeff67237`,
  2026-09-29; not on main).
- `FW` = `/Users/parzival/workspace/foundation-lean-integrate2`
- `S` = `/Users/parzival/workspace/foundation-runs/research_2026-11-12/vortex_map/` (my scripts, JSON outputs and summary `.txt` files)

Labels: **PROVED** (Lean, named theorem), **MEASURED** (a result file present in the corpus that I opened and traced
to its script; I also use it for facts read directly from code, cited as path:line), **REPRODUCED** (my own script in
`S`), **DERIVED** (informal mathematics), **ASSERTED** (stated with no backing file), **WRONG** (with the reason),
**NOT FOUND**.

---

## 0. Answer in brief

1. **No run in the corpus shows the CLR holding a vortex in the topological sense, as a knot that fixed uniform
   couplings could not hold.** The one direct test the corpus ran is EXP-LT-195 Protocol E2: phases free, couplings
   adapting, no pin, no drive. Its only saved 20,000-sweep run lost the vortex by about sweep 2,800. The journal and
   registry report the opposite. I reproduced E2 and added the uniform-coupling control it never had. The vortex dies
   under the CLR and **survives with fixed uniform couplings** (L = 12, 2 of 2 seeds). **MEASURED + REPRODUCED.**
2. **The CLR can hold a vortex in one way only: by pinning it in holes it has cut.** The plain CLR has an exact
   absorbing state at K = 0, because R₀(0) = 0. Bonds across a vortex core go dead, and a dead bond acts as a vacancy,
   which pins a vortex. A fixed lattice with the same bonds removed by hand holds the vortex just as well (3 of 3
   seeds). The faster the CLR adapts, the faster the vortex dies: η = 1 kills a 2D pair faster than fixed couplings
   do. **REPRODUCED.** This is the mechanism behind the corpus's best evidence FOR (the Foundation driven-lattice arm
   `current_clr`, §5).
3. **The Shannon and Fiedler terms work against holding.** Wherever the structural term is allowed to act (no
   permanent pruning), it revives the dead core bonds (LT-174: 106 of 108 revived), and so it removes the pinning
   holes. The runs that keep dead bonds dead do it by an explicit pruning rule (184b, da1), not through the Fiedler
   term. On free phases with the
   Fiedler term, the pair still annihilates (L = 16). "The Fiedler channel saves the vortex" (alpha paper, `paper.tex:208`) means it
   saves the graph's connectivity on frozen phases, not the vortex. **MEASURED + REPRODUCED.**
4. **Almost every "vortex/electron" run froze the phases.** The roughly 30 frozen-phase scripts (§2a) include LT-105,
   LT-174, LT-177 to LT-180, LT-171, LT-183 and the g−2 family. The D9 proton-nucleation lineage and every Rust "matter" binary
   (genesis, hydrogen, deuterium, transmutation, universe, proton_mass) evolve phases with **fixed uniform** coupling.
   `proton_mass.rs:8-11` says so in its own header: "No CLR operates on the phase coupling K".
   - D9 and the hydrogen, deuterium, transmutation and proton_mass binaries impose the winding with a circulation
     frequency drive; D9 then freezes it.
   - genesis and universe start from a clean lattice and inject noise.
   **MEASURED (code).**
5. **Several written claims contradict their own data files.**
   - E2 "VORTEX_STABLE at all tested parameters" (journal and registry) vs the stored dissipation.
   - The alpha paper's "vortices are not hand-seeded… random phases" vs `da1_spontaneous_vortex.py`, which seeds
     atan2 phases plus an atan2 frequency drive. Its own log shows the L = 6 vortex lost and 71% of bonds dead at L = 10.
   - D9 "topology is an attractor" vs the run's own verdict, NO_NUCLEATION with 3 of 7 gates passing.
   - **WRONG** as written (§6).
6. **"Knot": NOT FOUND as a simulated object.** No script computes a Hopf invariant, a linking number or a knotted
   vortex line. "Knot" appears only in essays and chats. The nearest real objects are frame-sector π₃ hedgehogs
   ("skyrmions"). Under the adiabatic CLR they dissipate in most saved runs. In the SU(2) Wilson-gauge run, a
   capital-deficit "mass" stays at about 330 for 20,000 sweeps, but that file's own verdict is SKYRMION_DISSIPATED
   and it records no topological charge. **MEASURED.**

---

## 1. The coupling rules actually used (as written in the code)

| Tag | Rule | Where |
|---|---|---|
| CLR | K̇ᵢⱼ = η [R₀(Kᵢⱼ) cos Δθᵢⱼ − 2λKᵢⱼ], λ = 1/r, R₀ = I₁/I₀; Euler step, clipped at 0 | `169_shannon_clr_dynamics_verification.py:346`, `clr_vortex_kbulk_cert.py:236`, `diamond_clr_convergence.py:103-106` |
| CLR* (static) | K* = (r/2) cos Δθ R₀(K*), solved per bond, no time. K* > 0 iff cos Δθ > 4/r | `108_vortex_clr_equilibrium_verification.py:138-210` |
| Adiabatic CLR | K = K*(cos Δθ) at every sweep, from a lookup table; phase MC uses E_eff = −K*(c)·c, which is **flat (zero force) for c < 4/r** | `coupled_vortex_skyrmion.py:635-668` (E2/E3), `skyrmion_spontaneous.py`, `gauge_skyrmion.py`, `spontaneous_matter_creation.py` |
| Shannon CLR | CLR + η I_phase Sᵢⱼ, Sᵢⱼ = gᵢⱼ − ⟨g⟩, gᵢⱼ = N_act[B_fb/E_act + K̄ (v₂ᵢ − v₂ⱼ)²/d_max], B_fb = λ₂/d_max; on a disconnected graph v₂ is replaced by centred component labels and λ₂ = 0 | `169_...py:221-278`, `184b_lt183_vortex_ring_g2_convergence.py:331-448` (fallback `:358-363`) |
| Pruning | after N steps, any bond with K < 1e-6 and cos < 0 is set to 0 for ever | `184b_...py:461-474`, `da1_spontaneous_vortex.py:255-259` |
| Product coupling (not a CLR) | K = K₀ · max(0, cos Δφ · cos_dressed), recomputed each sweep, used only for frames | `d9_vortex_mc_gauge.py:678-682`, `genesis.rs:160` |
| Gauge CLR | a 3-torque update on the SU(2) gauge links V (not on phase couplings) | `d9_vortex_mc_gauge.py:398-450`, `gauge_clr.rs` |
| Scalar CLR | one global K driven by mean-field R₀(K) or by the mean cos | `80_bkt_clr_interplay_verification.py:672-687`, `clr_vortex_equilibrium.py:150-178` |
| EP complex couplings | k e^{iψ}; equilibrium-propagation teacher writes ψ; CLR on k | FD `experiments/lm_core/theory/driven_lattice/ep_lattice.py` |

**DERIVED:** K = 0 is an exact fixed point of the CLR for every cos Δθ, because R₀(0) = 0. With Euler steps clipped
at 0, a bond that reaches exactly 0 can never revive. In continuous time the decay is only exponential, at rate
η(2λ − c/2). This one property is the whole "holding" mechanism found in §4.

---

## 2. Table of all runs

Columns:
- **Free?** Did the phases move?
- **Adapt?** Did the couplings adapt per bond?
- **Beyond uniform?** Did a vortex persist that would not have persisted with fixed uniform couplings? (✗ = no or
  untested.)

### 2a. Phase vortices: frozen phase fields (phases never move)

| # | Run (script; date) | Lattice / BC | Initial field | Couplings | Duration | Measured → result (data) | Free? | Adapt? | Beyond uniform? | Label |
|---|---|---|---|---|---|---|---|---|---|---|
| A1 | LT-105 vortex CLR equilibrium (`canon/v4_2026-02-14/108_vortex_clr_equilibrium_verification.py`; 2026-02-23/25) | 3-diamond, periodic, L = 6–12 | hand-placed vortex/antivortex lines (atan2 per core, minimum image, `:333-371`) | CLR* static | none (algebraic) | dead-bond census, v_D²(r). The paper reports 48.2% dead at r = 4.18 and a "paramagnetic window". File present: 8/8 ALL PASS (`CL/out/lt105_vortex_clr_equilibrium.json`, 2026-02-23); I did not re-trace the 48.2% into it | no | static only | ✗ | MEASURED (static). The v_D² < 1/3 reading was later closed by the no-go (`vD_sq_ge_third`, per the earlier pass) |
| A2 | Shannon-CLR vortex probe (`probe_shannon_clr_vortex.py`; 2026-02-25) | 2D square, periodic | LT-174 pair ansatz | CLR* + static Fiedler sensitivity | none | Fiedler sensitivity of dead bonds; λ₂ counterfactual | no | static | ✗ | MEASURED (code) |
| A3 | **LT-174 Shannon-CLR dynamics** (`169_shannon_clr_dynamics_verification.py`; 2026-02-25/03-01) | 2D square, periodic, L = 16, 24, 32 | `make_vortex_pair` (`:141-152`): cores on sites, minimum image. My check: **4 + 4 plaquette windings**, not one pair (`S/lt174_ansatz.out`) | Shannon CLR, K only; `cos_dth0` computed once (`:298`), θ never updated | ≤ 20,000–40,000 Euler steps, time-averaged | 106 of 108 dead bonds revived, λ₂ = 0.051, K_dead 0.34 vs K_alive 2.08 (`CL/out/lt174_shannon_clr_dynamics.json`) | **no** | yes | ✗ (phases frozen) | MEASURED; windings REPRODUCED |
| A4 | LT-177/178 breathing vortex, K normal modes (`177_...py`, `178_...py`; 2026-02-26) | honeycomb, **open BC** (`177:190-191`), L = 16 | frozen vortex/antivortex (`177:300-301`) | Shannon CLR, K only; Jacobian | 9,000 steps | all 721 Jacobian eigenvalues stable; 84 complex pairs; 58 vortex-bound K-modes (`CL/out/lt177_breathing_vortex.json`, `lt178_kfield_normal_modes.json`) | no | yes | ✗ | MEASURED |
| A5 | LT-179/180 vortex g-factor (`179_...py`, `180_...py`; 2026-02-26) | honeycomb, open, L = 16/24/32 | frozen (`179:381-382`, `180:442-443`) | uniform, frozen-K and living-K arms under a Peierls B-scan | 21-point B-scan | δg_living = −0.087 (L = 16); sign flips with L; extrapolated −0.108 (`CL/out/lt179_vortex_gfactor.json`, `lt180_size_scaling_mode_anatomy.json`) | no | yes | ✗ (it does have a uniform arm, but measures g, not persistence) | MEASURED |
| A6 | LT-171 vortex self-consistent g−2 (`163_lt171_vortex_self_consistent_g2.py`) | honeycomb | frozen (`:321-322`) | static | — | `CL/out/lt171_vortex_g2.json` | no | static | ✗ | MEASURED (code) |
| A7 | LT-102/107/152/153/160 vortex vertex, transport, polaron (`105_`, `111_`, `144_`, `145_`, `153_...py`; 2026-02-25) | 3-diamond | frozen vortex pair | CLR* or K iterated against a fixed θ | — | v_D², F2, polaron closure (`CL/out/lt102_*.json`, `lt107_*`, `lt152_*`, `lt153_*`, `lt160_*`) | no | static/iterated | ✗ | MEASURED (code; zero θ updates by grep) |
| A8 | LT-157 moving vortex + K-cloud (`149_...py`; 2026-02-25) | 3-diamond | vortex pair **translated by hand** each macro-step (`:528-541`) | per-bond CLR Langevin | macro-steps × 30 micro | v_qp² of the moving cloud (`CL/out/lt157_moving_vortex_kcloud_transport.json`) | driven by hand | yes | ✗ | MEASURED |
| A9 | LT-176b–f vortex Chern–Simons (`172_` to `176_...py`) | honeycomb / 3-diamond | frozen vortex | static or living K | — | spectral asymmetry (`CL/out/lt176*_*.json`) | no | some | ✗ | MEASURED (code) |
| A10 | LT-182/183/184/191 line, ring and chiral-ring family (`182_`, `183_`, `184_`, `184b_`, `185_`, `191_`, `191g_...py`, `kbulk_at_crossing.py`, `da1_vs_*`; 2026-02-28 to 03-13) | 3-diamond, periodic | frozen vortex line/ring; "chiral ring" puts more than half the bonds anti-aligned (1,084/2,048 at L = 8: `journal/theory/2026-02-28-lt183-vortex-ring-seed-storm.md`) | Shannon CLR + permanent pruning | up to tens of thousands of steps | B-scans, da1, K_bulk (`CL/out/lt183*`, `lt191_*`, `lt184_*`) | no | yes | ✗ | MEASURED (code). The journal (same file) says pruning was needed because "allowing K < 0 would erase the vortex" |
| A11 | LT-75/76 emergent Dirac at a vortex core (`81_emergent_dirac_vortex_verification.py`) | 2D | frozen vortex | fixed | — | negative: no Dirac cone (`papers/current/lattice_theory/emergent_dirac_vortex_core.md`) | no | no | ✗ | MEASURED/DERIVED (honest negative) |

### 2b. Phase vortices: phases free, couplings fixed and uniform (no CLR on the phase sector)

| # | Run | Lattice / BC | Initial field | Free / pinned / driven | Couplings | Duration | Result (data) | Free? | Adapt? | Beyond uniform? | Label |
|---|---|---|---|---|---|---|---|---|---|---|---|
| B1 | LT-72 charge as winding (`78_...py`; 2026-02-20) | 1D ring | fixed winding sector | MC within a sector | uniform K | 10,000 sweeps | L = n (`canon/v4.../out/lt72_vortex_topology_dynamical_charge.json`) | yes | no | n/a | MEASURED (standard XY) |
| B2 | LT-73 2D vortex BKT (`79_...py`) | 2D torus | thermal | MC | uniform K | 10,000–25,000 sweeps | BKT physics (`CL/out/lt73_run*.log`) | yes | no | n/a | MEASURED |
| B3 | `rg_vortex_k_correlator.py`, `topological_clr_alpha.py` (2026-03-08/30) | 2D/3D | thermal | Metropolis at uniform K; per-bond K computed afterwards, statically | uniform | 1,200 sweeps | K–vortex correlator (`scripts/out/rg_vortex_k_correlator.json`) | yes | no (static after) | n/a | MEASURED |
| B4 | **D9 "electron nucleates proton"** (`scripts/d9_vortex_mc_gauge.py`; 2026-03-05/06) | 3-diamond, periodic (rhombohedral cell), L = 6–12 | (a) atan2 line or (b) a "Kuramoto bootstrap" with ω = atan2/(2π), documented as "guaranteed single vortex" (`:927-928`, `:944-948`) | the phase vortex is **frozen** in Phase 1 of the Kuramoto run (`CL/out/d9_kuramoto_circ_L8.log:38` "Vortex (Kuramoto) frozen"; `evolve_phases=False`), or phase MC at **uniform** K_φ = 4 (`:1306`); removed in Phase 2 (`:1633`) | phases: uniform; frames: product coupling; links: gauge CLR + Wilson | 6,000–12,000 sweeps | frame "M_sky" stays positive after the vortex is removed. Verdicts: **NO_NUCLEATION**, 3 of 7 gates (`d9_kuramoto_circ_L8.log`, end) | frozen / uniform | gauge only | ✗ | MEASURED |
| B5 | Rust `lattice_engine` genesis, hydrogen, deuterium, transmutation, universe, proton_mass (`src/bin/*.rs`; 2026-04-05/06) | 3-diamond L³, periodic | clean (genesis) or circulation-ω vortices | Kuramoto with **`CouplingField::uniform`** (`genesis.rs:105`; hydrogen `:226/270`; deuterium `:183/220`; transmutation `:175/207`; universe `:225`; proton_mass `:181/234`); genesis adds "BKT noise" D = πK·max(0, (I − R₀)/(1 − R₀)) | phases uniform; frames product; gauge CLR | 5,000–10,000 steps | genesis "M_sky 5125, 53 particles with \|Q\| > 1" (journal `2026-04-06-session-master-journal.md:190-245`); cited outputs `lattice_engine/out/genesis_l48_enhanced/` **NOT FOUND** | yes | gauge only | ✗ | ASSERTED (no data); "no CLR on the phase coupling" MEASURED (code, `proton_mass.rs:8-11`) |
| B6 | D9 derivatives: `skyrmion_seed_catalysis.py`, `d9_frame_gfactor.py`, `papers/publication/koide_frame_dressing/measure_vortex_mj.py` | as B4 | circulation-drive vortex | as B4 | as B4 | — | seed catalysis: bare M_sky about 0.07–0.14; "dressed" M_skyrmion **598 in the background before any dynamics** (`CL/out/seed_catalysis_product_L6_s42_seed_emergent_gclr_full_R2p5_noseed_kuramoto_auto_circulation.json`) | as B4 | gauge | ✗ | MEASURED |

### 2c. Phases free, one global (scalar) coupling under a CLR

| # | Run | Setup | Result | Beyond uniform? | Label |
|---|---|---|---|---|---|
| C1 | LT-75 BKT–CLR interplay (`80_...py:660-690`; 2026-02-20) | 2D torus, random phases; scalar K driven by mean-field R₀(K), not by the configuration; MC phases | vortex density falls as K rises (standard XY) | ✗ (no per-bond adaptation) | MEASURED |
| C2 | `clr_vortex_equilibrium.py` (2026-03-02/06) | 2D square, atan2 vortex, scalar K, floor 0.01 | K_eq 0.536 at r = 2.5, no vortex count recorded (`CL/out/clr_vortex_square_20260302_002359.json`) | ✗ | MEASURED |

### 2d. Phases free AND couplings adapting per bond (the only runs that bear on the question)

| # | Run (date) | Lattice / BC | Initial field | Pinned / driven? | Rule | Duration | Result (data) | Beyond uniform? | Label |
|---|---|---|---|---|---|---|---|---|---|
| D1 | **LT-195 E2, isolated vortex control** (`scripts/coupled_vortex_skyrmion.py:1181-1310`; 2026-03-03) | 3-diamond, periodic, rhombohedral cell, L = 6 and 12 | atan2 vortex "line" along Cartesian z on raw positions (`:701-717`) | nothing pinned, no drive; Metropolis β = 5, step 0.15 | adiabatic CLR, r = 5.892665 | L = 12: 20,000 sweeps; L = 6: **500 sweeps only** | L = 12: W = 1 until about 1,100, flickers, **W = 0 from about 2,800**, all bonds alive, cos → 0.991; verdict **VORTEX_DISSIPATED** (`CL/out/coupled_vortex_skyrmion_E2_L12_s42.json`). L = 6: winding reads 1, 2, −1, 0, 1 in 500 sweeps | **No: dies.** My control (§4.2): the same vortex **survives** with fixed uniform K | MEASURED; REPRODUCED |
| D2 | LT-195 E3–E5 / LT-196 vortex + skyrmion, seagull λ (same script; 2026-03-03) | as D1, r = 6 | vortex + hedgehog | none | adiabatic CLR + λ cos Δθ cos_frame | 20,000 sweeps | skyrmion dissipates at all λ. E3 (λ = −0.1): phase dead-bond count frozen at 358 from about sweep 2,800, cos 0.89; the winding readout jumps between −11 and +9 (`..._E3_L12_s42.json`) | undetermined (no usable winding readout, no control) | MEASURED |
| D3 | clr_bkt_soc cert MAIN (`papers/publication/clr_bkt_soc/clr_vortex_kbulk_cert.py`; 2026-07-06) | 2D square torus, L = 16 | atan2 vortex + jitter | **core pinned every substep** (`:230-231`). Docstring: "pin_core keeps a single isolated vortex from annealing away" (`:188`) | CLR, η = 0.01, Kuramoto phases, noise 0.2 | 6,000 steps (quick mode) | flat K profile; k_bulk 2.161 vs no-vortex control 2.172; count 1 → 3 (`clr_vortex_kbulk_cert_results.json`) | ✗ (pinned) | MEASURED |
| D4 | same file, LT-214 thermal arms (no pin) | 2D L = 16 | random | noise 0.3, nothing pinned | CLR η = 0.005 | 6,000 steps | K_init = 0.01: **2 vortices remain, 24% bonds dead**; K_init = 0.05–1.0: **0 vortices**, 2–6% dead (`lt214` block) | maybe, by dead bonds; no control | MEASURED |
| D5 | LT-214 2D convergence (`clr_bkt_soc/scripts/clr_bkt_convergence.py`; 2026-04-04) | 2D L = 16 | random, K_init small | noise | CLR | 20,000 steps | vortices 80 → 0–6, K → 2.15, not 2/π (`data/convergence_run2.log:15-35`) | ✗ | MEASURED |
| D6 | 3D diamond CLR convergence (`clr_bkt_soc/scripts/diamond_clr_convergence.py`; 2026-04-04) | 3-diamond L = 6, 8 | random phases, ω ~ N(0, 0.1) | none | CLR (no Fiedler) | 20,000–30,000 steps | **71–94% bonds dead**, alive bonds perfectly aligned (I = 1.0), K_bulk 2.10. **No vortex is ever measured**, though the docstring says "vortex lines persist" (`data/diamond_clr_convergence.json`) | ✗ (not measured) | MEASURED |
| D7 | **alpha paper "spontaneous vortex"** (`scripts/da1_spontaneous_vortex.py`; 2026-03-09/13; cited in `paper.tex:1524`) | 3-diamond, periodic, L = 6, 8, 10 | **θ = atan2 vortex** (`:188-190`) | **driven** by ω = atan2/(2π) (`:162-168`, `:193`) + permanent pruning (`:255-259`) | Shannon CLR + Kuramoto | 30,000 steps | L = 6: vortex lost (0 dead, 0 anti-aligned, K = 2.075 uniform). L = 8: 270 dead. L = 10: **2,840 / 4,000 dead (71%)**; da1 changes sign with L (`scripts/out/da1_coevolve_vortex.log:20-30, 128-135, 485-497`). An earlier variant (`da1_spontaneous_vortex.log`) formed no vortex at any L | ✗ | MEASURED |
| D8 | LT-198 S4 hot-start anneal, phase + frame (`spontaneous_matter_creation.py`; 2026-03-06) | 3-diamond L = 6, 8 | random | anneal β 0.1 → 8 | adiabatic/Shannon CLR | 10–80 β steps | final **648/864 (75%)** and 892/2,048 bonds dead. "Winding" −8 / −1, read on a mostly dead lattice (`CL/out/lt198_S4_L6_s42.json`, `_L8_`) | ✗ (a frozen tangle, no control) | MEASURED |
| D9 | LT-199 D3 full SE(3) Kuramoto (`oscillator_matter_creation.py:3131-3470`; 2026-03-04) | 3-diamond L = 3–6 | random or atan2 | **phase frequencies ω ~ N(0, 2.0)** (`omega_theta_sigma` 2.0 in the JSON), A9 noise/anneal cycles, optional "DM" chiral term | Shannon CLR (adiabatic + Fiedler) | 20 cycles (t = 2,000) | 250–360 of 864 plaquettes carry vortices at the end. **Seeded and unseeded runs are indistinguishable** (284 vs 311). Final winding 0 for the seeded run (`CL/out/lt199_D3_L6_s42_lam0.0_vortex.json` vs `..._lam0.0.json`) | ✗ (a turbulent tangle) | MEASURED |
| D10 | **Foundation driven lattice** (FD `.../driven_lattice/driven_lattice.py`, `.log`; 2026-09-29) | 2D, L = 24, periodic in y, open in x | equilibrium | the left/right columns are rotated (a phase current), then the drive is switched off | CLR (η 0.5, r 6.92) **vs couplings frozen** | 200 + 200 time units | after the drive stops: **CLR arm keeps 5.3 vortices (4.3% bonds pruned); fixed-coupling arm keeps 0** | **yes: the only corpus run with this contrast** (§5) | MEASURED (one seed) |
| D11 | **Foundation EP lattice, `clr_only` arm** (FD `.../driven_lattice/ep_lattice.py`, `.log`; 2026-09-29) | 2D, L = 16, open | **starts AT a perfect single vortex**, k = 2.7 | Langevin T = 0.05, no drive | CLR on k | 30,000 steps | **vortex dies**: fidelity 0.993 → 0.071 (episode 150) → 0.027; vortex count 0 (`ep_lattice.log:1-5`). The EP-teacher arms store the vortex as a learned flux quantum in ψ (README §3), which is a different mechanism | ✗ | MEASURED |
| D12 | Living Mind L1 vortex detection (`scripts/vortex_k_correlation.py`, commit `9a5ecaad1`; 2026-04-24) | organism L1 | living dynamics | — | — | one checkpoint | K on vortex loops 15% lower (as reported in the earlier pass) | ✗ (correlation, not persistence) | not re-checked by me |

### 2e. Frame-sector "skyrmions" (π₃ hedgehogs; the nearest thing to a knot)

| # | Run | Free? | Rule | Result (data) | Label |
|---|---|---|---|---|---|
| E1 | LT-191 hand-placed hedgehog (`skyrmion_frame_soliton.py`; 2026-03-03) | frames **frozen** (quenched) | K_F CLR only | core K_F depressed; "stabilized" means K settled around a frozen texture (`CL/out/skyrmion_L8_s42.json`, `_L12_`) | MEASURED |
| E2s | LT-192 A–D (`skyrmion_spontaneous.py`) | MC frames | adiabatic CLR | saved verdicts: B ORDERED_UNIFORM (L = 8, 12); C DISSIPATED (L = 8, 12); D (5,000 sweeps) SKYRMION_FORMED for L = 12 seed 42 only, DISSIPATED for L = 12 seed 99 and L = 8 (`CL/out/skyrmion_spontaneous_*`). The registry's lifetimes (about 500 / 7,000 / 18,000 at β = 1 / 5 / 20) are not in these 5,000-sweep files | MEASURED (verdicts); lifetimes ASSERTED |
| E3s | LT-195 E1 isolated skyrmion | MC | adiabatic CLR | dissipates: about 2,500 sweeps at r* = 5.89, about 11,750 at r = 6 (`..._E1_L12_s42.json`: M 197 → 60) | MEASURED |
| E4s | LT-197 gauge confinement (`gauge_skyrmion.py`) | MC frames + SU(2) links | adiabatic CLR + Wilson β_g = 2 | G2 (L = 12): M_skyrmion 508 → about 330, flat from sweep 5,100 to 20,000. Dead frame bonds 41 → 0 by 5,100. **File verdict SKYRMION_DISSIPATED** (rule `n_dead_final > 0`, `gauge_skyrmion.py:1482`). M_skyrmion is a coherence-capital deficit (`:328-340`), not a topological charge, and no charge is recorded. G1 (no links): M 197 → 60, DISSIPATED (`CL/out/gauge_skyrmion_G2_L12_bg2.0_s42.json`, `_G1_L12_bginf_s42.json`) | MEASURED. The stabilized quantity is a gauge-dressed capital deficit. No fixed-K control |
| E5s | LT-199 D1/D2/D4–D8 frame dynamics (`oscillator_matter_creation.py`) | Kuramoto SO(3) | Shannon CLR, A9 cycles | no integer charge anywhere: max lump \|Q\| 0.08–2.1; verdicts TRANSIENT / LUMPY / SEEDS / FAT_TAILS (`CL/out/lt199_D*`) | MEASURED |
| E6s | "Hopf" chiral cross-coupling (`journal/theory/2026-03-04-chiral-cross-coupling-hopf-derivation.md`; implemented as λ_DM in D3) | — | sin Δθ · d̂ torque | no hedgehog produced (D3 DM runs end with vortex tangles). The claim that the "diamond lattice breaks inversion symmetry … zinc blende" (§3.3–3.4) is **WRONG**: the diamond crystal (Fd-3m) is centrosymmetric, with an inversion centre at every bond midpoint, and Moriya's rule forbids a DM vector on such a bond. Only zinc blende (two species) breaks it | MEASURED / WRONG |

### 2f. Documents only (no simulation)

| Item | What it is | Label |
|---|---|---|
| `papers/chat_insights/skyrmion_chat.md` (2025-11-12) | chat about magnetic skyrmions as memory; "a knot of magnetism" | ASSERTED (chat) |
| `papers/roadmap/skyrmion_overview.md`, `papers/sketches/d1-skyrmoin-tile.md` (2025-11) | hardware blueprints for magnetic-skyrmion computing | proposal |
| `papers/opus_45/coherence_origin_of_spacetime.md:210-283` (2025-12-03) | "Mass as Coherence Knot"; electron = phase vortex on T² (Williamson–van der Mark); "Proton: more complex (knot?)" | ASSERTED (essay) |
| `FW/docs/HARMONIC_SECTOR_FRONTIER_2026-07-04.md:111` | quotes "Electrons are topological knots in frame and phase" and recasts it as harmonic π₁ circulation | ASSERTED (reframing) |
| alpha paper `papers/publication/coherence_lattice_alpha/paper.tex` | §2.3b "The Fiedler channel saves the vortex" (`:208`); §4.1 "Spontaneous Vortex Generation… not hand-seeded… random phases" (`:468-475`); 2D point vortices "annihilate within ~1000 CLR steps" (`:292`) | see §6 |
| `FW/Foundation/Rung0_Substrate/VortexMarginality.lean` | `vortex_marginality` (`:69`), `vortex_free_energy_binding` (`:117`), `vortex_azimuthal_gradient` (`:316`), `vortex_energy_minimizing` (`:341`): vortex statics at a fixed K; [H-STIFF] (K = CLR coupling) flagged unproven in the header | PROVED (statics only) |
| `FW/Foundation/Rung0_Substrate/Fiedler.lean:26` `fiedler_sum_zero` | the structural term sums to zero | PROVED (trivial) |
| Foundation skyrmion native substrate v2 (commits `dcb235f7f` to `494483388`, 2026-08-19/20) | an engineering specification (T0–T4); no simulation | spec only |

---

## 3. Run-by-run answers to the three questions

**Did the phases move freely?**
- No: every run in 2a, E1, and the Phase-1 vortex of D9 (B4). MEASURED (code).
- Yes but driven or pinned: A8 (moved by hand), D3 (core pinned), D7 and B4/B5 (circulation frequency drive), D9
  (ω spread 2.0).
- Yes and undriven: B1–B3, C1–C2, D1, D2, D4, D5, D6, D8, D11, and the 2D tests in D10 after the drive stops.

**Did the couplings adapt per bond?** Yes in the 2a dynamics runs (but on frozen phases), D1–D11, and E1–E5s. No in
B1–B6. In the D9/Rust lineage only the gauge links adapt; the phase coupling is uniform (`proton_mass.rs:8-11`).
MEASURED (code).

**Did a vortex persist that would not have persisted with fixed uniform couplings?** Only one corpus run has the
uniform control: D10, `current_fixed` vs `current_clr`. There the CLR arm keeps vortices after the drive stops and the
fixed arm does not. The CLR arm also has 4.3% of its bonds pruned to k ≈ 0. My tests (§4) show that pruned or dead
bonds pin vortices, and that a fixed lattice with the same holes holds them equally well. So the persistence in D10
is vacancy pinning by CLR-cut holes, not a topological hold.

Every other free-phase, adaptive run either lost its vortex (D1, D5, D7 at L = 6, D11, D4 at K_init ≥ 0.05) or froze
into a disordered, mostly dead tangle (D6, D7 at L = 10, D8, D9) with no single defect to follow. **MEASURED.**

---

## 4. My reproduction tests (scratch, numpy only)

### 4.1 Test 1: a 2D vortex pair, free phases, CLR vs fixed couplings (`S/vm_pair_2d.py`)

This is lead 4 of the earlier pass. Setup:
- **Lattice:** 2D periodic square lattice, L = 32.
- **Initial field:** +1/−1 cores at plaquette centres, 16 apart. The seam was relaxed with the 8 core sites clamped,
  and then released, so the start is exactly 1 + 1 windings.
- **Phases:** free overdamped Langevin, θ̇ = Σ K sin(θⱼ − θᵢ) + √(2T) ξ, dt = 0.05, r = 6.
- **Fixed control:** uniform K = K*(1) = 2.1725, which matches the corpus value 2.1724
  (`clr_vortex_kbulk_cert_results.json`, control) and validates my R₀.
- **Readout:** the first step at which the plaquette winding count reaches 0 (recorded every 50 steps).

T = 0.1, seeds 1/2/3, 30,000 steps (`S/pair2d_L32_seeds_summary.txt`, `pair2d_L32_holes_summary.txt`,
`pair2d_L32_floor_summary.txt`, `pair2d_L32_holes_positions.txt`):

| Arm | Pair annihilated at step | Held 30,000? |
|---|---|---|
| fixed uniform K | 1,100 / 1,050 / 1,300 | no |
| CLR η = 1 (start at K*(c₀): 9–10 core bonds exactly 0) | 750 / 700 / 800 | no (faster than fixed) |
| CLR η = 0.1 | 3,200 / 3,200 / 3,900 | no |
| CLR η = 0.01 | 26,450 / 25,850 / 27,650 | no |
| CLR η = 0.001 | — | **yes**, 3/3. For seed 1 (positions checked) the vortices sit on their starting plaquettes (15,7) and (15,23) |
| CLR, no exact zeros (floor 1e-12, dead bonds seeded at 1e-8 as in LT-174) | same as the CLR rows (750/700, 3,200/3,200, 26,450/25,850, held at 0.001) | same |
| **fixed uniform K with the same 9–10 core bonds set to 0 by hand** | — | **yes**, 3/3; seed 1 pinned on the starting plaquettes. Also held at T = 0.3, where plain fixed K annihilates at 1,150 |

Also:
- **T = 0, seed 1:** fixed 2,400; CLR η = 1: 800; η = 0.1: 3,600; CLR with 184b pruning: 800 (`S/pair2d_L32_s1_summary.txt`).
- **Shannon CLR at L = 16** (separation 8, Fiedler from a dense eigh every 20 steps, 2,001 calls, 0 disconnected
  fallbacks): annihilates at ≤ 600 (T = 0) and ≤ 400 (T = 0.1), against ≤ 200 for fixed and plain CLR. It revives all
  dead bonds (n_dead 10 → 0) (`S/pair2d_L16_s1_summary.txt`).

**Conclusions** (REPRODUCED; mechanism DERIVED):
- (i) The CLR never holds a 2D pair through adaptation.
- (ii) For η ≤ 0.1 the lifetime grows roughly as 1/η (× 8 from η = 0.1 to 0.01): the pair lives about as long as
  the CLR is too slow to reshape the couplings around the holes it cut at the start.
- (iii) A fixed lattice with those holes held the pair in every case run, at least as well as the slowest CLR. The
  "hold" is vacancy pinning.
- (iv) A fast CLR destabilizes the pair relative to fixed couplings.
- (v) The Shannon/Fiedler term delays but does not prevent annihilation, and it heals the holes.

### 4.2 Test 2: EXP-LT-195 E2 replicated, with the missing controls (`S/vm_e2_diamond.py`)

The lattice, initial line, Metropolis (β = 5, ±0.15), LUT and annulus-winding readout copy
`coupled_vortex_skyrmion.py`. I added a local winding readout (0.5 < ρ < 2.5, |z − z_c| < 1.5) because the original
readout sorts sites at all heights by angle and is noisy. 20,000 sweeps (`S/e2diamond_L6_summary.txt`,
`e2diamond_L12_summary.txt`, `e2diamond_L12_r6_summary.txt`):

| L, r | Adiabatic CLR (E2 as run) | Fixed uniform K = K*(1) | Fixed K + holes at injection |
|---|---|---|---|
| 12, 5.89, seed 42 | gone by 3,400; all bonds alive, cos 0.9915 | **persists** (local W ≠ 0 in 100% of the last half; cos 0.933) | persists |
| 12, 5.89, seed 1 | gone by 1,800; cos 0.9912 | **persists** (100%) | persists |
| 12, 6.0, seed 42 | gone by 4,200; cos 0.9917 | defect persists (cos 0.934; annulus W ≠ 0 in 79%) but drifted off the central slab | not run |
| 6, 5.89, seeds 42/1/2 | gone by 700 / 300 / 400 (seeds 1, 2 freeze into a frustrated state, cos 0.75, 110 sub-threshold bonds) | gone at 1,300 / **persists** / **persists** | persists 3/3 |

My adiabatic-CLR arm at L = 12 matches the corpus's stored E2 file: W → 0 by about 2,800, all bonds alive,
cos 0.991. **REPRODUCED.**

On the corpus's own protocol, the CLR loses the vortex that fixed couplings keep. The reason (DERIVED): the adiabatic
CLR's bond energy −K*(c)·c is exactly zero for c < 4/r. Strongly twisted bonds therefore exert no restoring torque
and cost no energy, which lowers the barrier for the defect to unwind and leave through the dead seams of the
rhombohedral cell. Dead bonds that revive (adiabatic CLR) do not pin; dead bonds that stay dead (pruning, slow CLR,
holes) do.

### 4.3 Test 3: the LT-174 phase field (`S/vm_lt174_ansatz.py`, `S/lt174_ansatz.out`)

`make_vortex_pair` (copied verbatim) gives **4 positive and 4 negative plaquette windings** at L = 16, 24 and 32, not
one pair. The bonds below 4/6 number 60, 84 and 108. These are exactly the "dead bond" counts in LT-174's grid
(`lt174_shannon_clr_dynamics.json`: 108 at L = 32). **REPRODUCED.** It independently supports the earlier pass's seam
finding.

---

## 5. Best evidence FOR and AGAINST

**Best FOR: Foundation driven lattice, `current_clr` vs `current_fixed`**
(FD `experiments/lm_core/theory/driven_lattice/driven_lattice.py`, `driven_lattice.log:2-3`; 2026-09-29).
- Same lattice, same phase current. After the drive is switched off, the CLR arm keeps 5.3 vortices with 4.3% of its
  bonds pruned; the fixed-coupling arm relaxes to 0 vortices.
- It is the only run anywhere with phases free, couplings adaptive, and a fixed-coupling control in which the
  adaptive arm retains defects the fixed arm loses. **MEASURED.**
- The nearest parent-corpus analogue is D4: K_init = 0.01 keeps 2 vortices with 24% of bonds dead, while every run
  with few dead bonds keeps none.

What it lacks:
- One seed, 24 × 24, unregistered, not on main.
- The vortices are disordered scars of a drive, not a placed electron.
- No count of how many sit on pruned bonds.
- No "fixed + the same cuts" control. My Test 1 shows that control holds vortices equally well, so the most this run
  can support is "the CLR cuts holes that pin vortices", not "the CLR holds a knot".

**Best AGAINST: EXP-LT-195 E2 at L = 12** (`CL/out/coupled_vortex_skyrmion_E2_L12_s42.json`, 2026-03-03).
- It is the corpus's own direct test: a single vortex line, phases free, adaptive CLR, nothing pinned, no drive,
  20,000 sweeps.
- The vortex is gone by about 2,800 sweeps and the lattice orders fully. **MEASURED.**
- With the control the corpus never ran, fixed uniform couplings keep the same vortex for all 20,000 sweeps in 2 of 2
  seeds. **REPRODUCED.**
- Corroborated by FD `ep_lattice.log:1-5`: a perfect vortex under CLR alone dies (fidelity 0.993 → 0.027).

What it lacks:
- One saved seed in the corpus. My replication adds 2 seeds at L = 12 and 3 at L = 6.
- The original winding readout is unreliable.
- The cell is rhombohedral and the "line" is written with raw atan2, so its ends sit on seams, not on a closed loop.
  A seam-free closed vortex loop under the true ODE CLR (not the adiabatic one) in 3D has not been run by anyone.

---

## 6. Claims that contradict their own code or data (WRONG as written)

| Claim | Where | Contradiction |
|---|---|---|
| "E2: Survives full 20,000 sweeps at all tested parameters. VORTEX_STABLE (π₁ protection confirmed)" | `journal/theory/2026-03-03-lt195-coupled-vortex-skyrmion-negative-result.md:49-53`; `research_registry/experiment_registry.yaml:3613` ("W=+1 survives 20k sweeps") | the only 20k file says VORTEX_DISSIPATED (W = 0 from about 2,800). The L = 6 file ran 500 sweeps. I reproduced the dissipation |
| "Vortices are **not** hand-seeded… random phases θ ∈ [0, 2π), small uniform K" | alpha `paper.tex:470-475`, cites `da1_spontaneous_vortex.py` (`:1524`) | the script seeds θ = atan2 (`:188-190`) and drives ω = atan2/(2π) (`:193`); its docstring says "No hand-placed geometry anywhere" (`:13`). Its log: L = 6 vortex lost; L = 10 has 71% of bonds dead (`da1_coevolve_vortex.log`) |
| "binary K-field ~68% dead … produced by the CLR dynamics from arbitrary initial conditions" | `paper.tex:614, 708` | 68–71% dead is a fragmented graph (D6: 71–94%; D7: 71%), not a vortex core, and it comes from the driven, pruned protocol |
| "on 3D diamond, vortex LINES persist (unlike 2D point vortices)" | `clr_bkt_soc/scripts/diamond_clr_convergence.py:9-11`; `paper.tex:292` | that script never measures a vortex; 71–94% of bonds die. The only 3D free-phase test (E2) lost its line |
| "Topology is an attractor" (D9 spontaneous, M_sky_indep 3.11) | `papers/current/lattice_theory/spontaneous_skyrmion_genesis.md:11, 170-172` | the run's own verdict is NO_NUCLEATION, 3 of 7 gates (G2, G4, G5, G7 fail) (`CL/out/d9_kuramoto_circ_L8.log`, end), relabelled "gate-definition artifact" (`:244`). M_sky grows with volume (1.0 / 3.3 / 6.2 at N = 432 / 1,024 / 2,000; per site 0.0023–0.0032), as a thermal background would; max lump \|Q\| ≈ 0.6 at L = 8. `CL/out/d9_L8_s42_dfnone.json` was overwritten by a later run (now M_sky_indep 0.21) |
| Kuramoto bootstrap "self-organize into phase vortex from uniform initial conditions" | `d9_vortex_mc_gauge.py:1203-1204` | its own docstring: the circulation profile is a "guaranteed single vortex" (`:927-928`). The winding is the drive's |
| "G2 (gauge confinement): Skyrmion survives ALL 20,000 sweeps with M_sky = 330 ± 6, ZERO DRIFT" | `research_registry/experiment_registry.yaml:3673-3679` (EXP-LT-197) | the file's own verdict is SKYRMION_DISSIPATED (all dead bonds gone by sweep 5,100). "M_sky" there is a capital-deficit number, not a topological charge; none is recorded (`CL/out/gauge_skyrmion_G2_L12_bg2.0_s42.json`; `gauge_skyrmion.py:328-340, 1482`) |
| Diamond lattice "breaks inversion symmetry … zinc blende … DMI" | Hopf journal 2026-03-04 §3.3–3.4 | the diamond (Fd-3m) crystal is centrosymmetric; NN bond midpoints are inversion centres where Moriya's rules forbid DM |
| LT-174 cores "are the sole bridges between graph components" | `shannon_sensitive_clr_theorem.md:16` | the field has 4 + 4 windings and seam lines (§4.3; earlier pass §2.2) |

---

## 7. Agreement and disagreement with the earlier quick pass

I read `/Users/parzival/workspace/foundation-runs/workers_2026-11-11/corpus_vortex_vacuum.md` only after building
§2–§5.

**Agree:**
- No run shows the CLR holding a vortex as a topological object.
- LT-174 and LT-105 act on frozen phases. My 4 + 4 winding count and the 60/84/108 dead bonds support its seam finding.
- In D9 the drive puts the winding in and then freezes it; 4 of 7 gates fail.
- The cert MAIN run is pinned and its K profile flat.
- LT-220 genesis has no artifacts in the corpus.
- "Splash": NOT FOUND (my grep agrees).
- Lean has nothing on vortices under the CLR, beyond statics (`VortexMarginality`) and budget neutrality (`fiedler_sum_zero`).

**Disagree or correct:**
1. **Data presence.** It lists LT-105 and LT-174 as "no saved output found" and LT-177 as "NOT FOUND / ASSERTED". All
   three are in `CL/out` (the archive symlink): `lt105_vortex_clr_equilibrium.json` (2026-02-23),
   `lt174_shannon_clr_dynamics.json` + `.log` (2026-02-25), `lt177_breathing_vortex.json`, `lt178_*`, `lt179_*`,
   `lt180_*` (2026-02-26). LT-177 should be MEASURED.
2. **It missed the one direct test, E2 (D1).** It is the only corpus run with free phases, adaptive couplings, no pin
   and no drive. Its stored data contradict the journal and registry, and fixed couplings outperform the CLR on it (§4.2).
3. **"In every run where a vortex persists, it was frozen, pinned site by site, or imposed by a drive" is incomplete.**
   Vortices also persist where the CLR has cut bonds: D4 (K_init 0.01, 24% dead), D10 (`current_clr`), and the tangles
   in D8/D9. The mechanism is vacancy pinning, which the earlier pass did not identify. My fixed-with-holes control
   holds them identically.
4. **Missed sources:**
   - the alpha paper's own statement that 2D point vortices annihilate within about 1,000 CLR steps (`paper.tex:292`);
   - the no-pin LT-214 arms in the same cert JSON (vortices vanish whenever few bonds die);
   - the da1 co-evolution log (L = 6 vortex lost, L = 10 71% dead);
   - the Foundation driven-lattice and EP experiments (D10, D11), including `clr_only` starting at a perfect vortex
     and dying;
   - the Rust binaries' uniform phase coupling, with `proton_mass.rs:8-11` stating it.
5. **D9 skyrmion "persistence MEASURED".** I would qualify this. The bare M_sky is extensive (constant per site across L), no lump reaches an integer
   (max \|Q\| 0.6 at L = 8), the "dressed" M_skyrmion is about 598 in the background before any dynamics (seed
   catalysis), and the L = 8 JSON was overwritten. The persistence of a positive number is measured; the persistence
   of a skyrmion is not established.
6. **Its lead 4 (seam-free pair, free phases, CLR ± Fiedler vs fixed K) is now run (§4.1).** The answer is negative
   for holding, positive for pinning by holes.

---

## 8. What would settle the remaining question

The cheapest decisive test: a seam-free closed vortex loop or ring in 3D on a cubic (not rhombohedral) periodic cell,
with phases free and the ODE CLR (not adiabatic). Four arms:
- (a) fixed uniform K;
- (b) fixed K with the CLR's initial holes;
- (c) CLR at η = 1, 0.1, 0.01;
- (d) Shannon CLR.

Readout: plaquette winding counts and loop length over time, 3 seeds. My prediction from §4: (b) ≥ (a) > (c, fast);
(c) approaches (b) as η → 0; (d) is closest to (a). If any CLR arm outlives both (a) and (b), that would be the first
evidence of a hold beyond pinning.

A genuine "knot" would need a different observable: the Hopf invariant of a frame or phase texture, or the linking
number of vortex loops. No such code exists in the corpus (NOT FOUND).

The Foundation's own finding (FD README §3) points elsewhere. A world-coupled plasticity channel stores a vortex as a
learned flux quantum in complex couplings, and this held after teaching stopped: fidelity 0.94, one vortex, one
quantized plaquette flux (`ep_lattice_strong.log`, per the README). That is the only demonstrated mechanism that
"holds" a vortex in the couplings, and it is not the CLR.

---

## Files

Scripts:
- `S/vm_pair_2d.py` (+ `S/run_pair2d.sh`)
- `S/vm_e2_diamond.py` (+ `S/run_e2.sh`)
- `S/vm_lt174_ansatz.py`

Outputs:
- `S/pair2d_*.json` (one per arm/L/T/η/seed; the latest run of each name is the one kept; the summary `.txt` files
  list every run)
- `S/e2diamond_*.json`
- `S/*_summary.txt`
- `S/lt174_ansatz.out`

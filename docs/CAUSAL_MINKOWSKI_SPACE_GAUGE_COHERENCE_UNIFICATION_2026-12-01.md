# Causal Minkowski Spacetime, Space $\oplus$ Gauge Coherence Capital, and Deterministic Particle Genesis

*Canonical theory & formalization blueprint (`2026-12-01`). Unifies Lean 4 Rung-0 **Module 25** ([`GaugeCoherenceCapitalAndMetriplecticDynamics.lean`](../Foundation/Rung0_Substrate/GaugeCoherenceCapitalAndMetriplecticDynamics.lean), merged at `ba83b3b50`) and **Wave 16-A** ([`TimeAsDepthAndAdaptiveSettling.lean`](../Foundation/Rung0_Substrate/TimeAsDepthAndAdaptiveSettling.lean)) with the earlier physics bridge papers (`LT-35` Inertial Extension, `LT-38` Gravity Bridge, `LT-39` Lorentz Covariance Bridge), 3D diamond defect studies (`D9 / LT-196–198`, `LT-183`, `EXP-LT-201–210`), and the verified open seams of the $\alpha$ derivation (`PHY-ALPHA-CHAIN`, [`OPEN_PROBLEMS.md`](../OPEN_PROBLEMS.md) §4). Written to be formalized cleanly in Lean 4 and tested deterministically on the 3D diamond lattice.*

> **Authority rule:** Prose never grants credit. Compiled Lean status lives in [`generated/registry.yaml`](../generated/registry.yaml) and machine program status in [`generated/program_status.md`](../generated/program_status.md). Every claim below is tagged with the ecosystem's six-tier evidence scale (`PROVEN (Lean 4)`, `ALGEBRAIC IDENTITY`, `MEASURED (Audited)`, `PRELIMINARY / EXPLORATORY`, `HYPOTHESIS`, `FALSIFIED / RETIRED`).

---

## 0. Epistemic Status Ledger (Strict Boundaries)

| Layer | Core Mathematical Object / Claim | Evidence Tier | Source Reference |
|---|---|---|---|
| **Rung 0 — Substrate & Unified Capital** | `MotherPrimitive`, `Capital`, `UniversalCoherenceProduction`, Wave 16-A `TimeAsDepthAndAdaptiveSettling`, Module 25 (6 theorems: 3 `.rooted`, 3 `.mathematics` — Metriplectic Split, Frustrated `SU(2)` Holonomy, Gauge-Sector Capital, `I ⊕ Q` Folding, Unified Space $\oplus$ Gauge $\widehat{\mathcal{C}}_p(\lambda)$, $I = d\widehat{\mathcal{C}}_p/dt \ge 0$, Jacobi–Noether $I = 0$ boundary) | **`PROVEN (Lean 4)`** (`0 sorry`, axioms $\subseteq$ `[propext, Classical.choice, Quot.sound]`, merged @ `ba83b3b50`) | [`GaugeCoherenceCapitalAndMetriplecticDynamics.lean`](../Foundation/Rung0_Substrate/GaugeCoherenceCapitalAndMetriplecticDynamics.lean), [`TimeAsDepthAndAdaptiveSettling.lean`](../Foundation/Rung0_Substrate/TimeAsDepthAndAdaptiveSettling.lean) |
| **Rung 2 — Diamond & Dirac Algebra** | Bipartite chiral grading `{\Gamma, H} = 0`, Clifford anticommutator (`g = 2` root), Peierls velocity exclusion, tetrahedral $v_D^2 \ge 1/3$ bound | **`PROVEN (Lean 4)`** | [`Dirac.lean`](../Foundation/Rung2_Matter_3D/Dirac.lean), [`DiracVelocity.lean`](../Foundation/Rung2_Matter_3D/DiracVelocity.lean), [`Diamond.lean`](../Foundation/Rung2_Matter_3D/Diamond.lean) |
| **Inertial Wave Limit & Emergent Minkowski** | Second-order local lattice $\to \partial_t^2 \theta = c^2 \Delta \theta$, $c = \sqrt{\nu/\rho_I}$, $\eta_{\mu\nu} = \mathrm{diag}(-c^2, 1, \dots, 1)$, light cone $|x - x_0| \le ct$, $O(h^2)$ dispersion | **`HYPOTHESIS`** *(paper derivation + 8/8 numerical checks PASS; not yet in Lean 4)* | `papers/current/lattice_theory/inertial_kuramoto_extension.md` (`LT-35`), `papers/current/lattice_theory/lorentz_covariance_bridge.md` (`LT-39`) |
| **Emergent Gravity & Composite Spin-2 Mode** | $K$-weighted edge covariance $g_{ij}(x)$, weak-field metric $ds^2 \approx -(c^2 + 2\Phi)dt^2 + g_{ij}dx^i dx^j$, spin-2 traceless metric perturbation carried by second-order phase spin waves | **`PRELIMINARY / EXPLORATORY`** & **`HYPOTHESIS`** *(`EXP-LT-201..210`, T1 sign audit; not yet in Lean 4)* | `papers/current/lattice_theory/gravity_bridge_theorem.md` (`LT-38`), `papers/current/lattice_theory/graviton_composite_mode_diamond.md`, `papers/publication/coherence_lattice_gravity/T1_FORCE_SIGN_ADJUDICATION_2026-07-06.md` |
| **$\alpha = 1/137.036$ & Skyrmion Genesis (`D9`)** | Rigid $V = R_0(2/\pi)^4 \to 118.3$, PLM endpoint $137.032$ (29 ppm given CLR + $l=1$ convention + Schwinger placement), forced hexagon VP loop $R_0^6$; `D9` Skyrmion survival | **`PRELIMINARY / EXPLORATORY`** *(rigor-audited: $l=1$ scale no-go, $K_{\rm BKT} = 2/\pi$ imported & $z=4$ selected, `D9` manual scaffold, open entropy bath; 2024 circular $d(I_\phi\rho)/dt \ge 0$ **`FALSIFIED / RETIRED`**)* | [`COHERENCE_FIRST_FOUNDATION.md`](COHERENCE_FIRST_FOUNDATION.md), `papers/publication/coherence_lattice_alpha/paper.tex`, `papers/publication/coherence_lattice_alpha/ALPHA_RIGOR_INVESTIGATION_HANDOFF.md`, `papers/current/lattice_theory/spontaneous_skyrmion_genesis.md`, `papers/current/vacuum_entropy_sink.md` |
| **Causal Coherence 4-Current & Deterministic Kibble–Zurek Genesis** | Relativistic Coherence 4-current $\partial_\mu J_{\mathcal{C}}^\mu \ge 0$, covariant inertial metriplectic wave PDE, scaffold-free deterministic vortex-ring / Skyrmion nucleation on 3D diamond, Kibble–Zurek freeze-out scale $\xi_{\text{KZ}}$ | **`HYPOTHESIS`** *(falsifiable design + Lean 4 queue below)* | This document (§5–§8) |

---

## 1. The Unified Picture in Plain English

The Coherence Lattice paradigm folds into **one master physical split** across space, ordered trajectories (clock/sequence time), irreversible crystallization (the arrow of time), and relativistic causal structure:

```mermaid
flowchart TD
    P["Primitives: Oscillators U_i, Couplings K_ij, Links R_ij"] --> M["MotherPrimitive Energy H_G(U)"]
    M --> S["Spatial Coherence Capital C_S (Static Relational Geometry, +)"]
    M --> G["Gauge-Sector Coherence Capital C_G (Non-Abelian Curvature [Omega_a, Omega_b], +)"]
    S --> U["Unified Density Matrix rho_total(lam) = (1-lam)rho_S (+) lam*rho_G (Module 25 Thm 6)"]
    G --> U
    U --> MP["Global Metriplectic Law: z_dot = eta*grad(C_p) + Omega*z"]
    MP --> I1["Irreversible Arrow: I = dC/dt >= 0 (Settling / Crystallization)"]
    MP --> I0["Reversible Sequence Boundary: I = 0 (Jacobi-Noether Gauge Transport)"]
    I0 --> IN["Add Local Lattice Spacing h + Second-Order Inertia (LT-35)"]
    IN --> MK["Wave Equation d_t^2 phi = c^2 Delta phi -> Emergent Minkowski (-,+,+,+) & c (LT-39)"]
    I1 --> C4["Local Relativistic Upgrade: d_mu J_C^mu >= 0 Inside Light Cones"]
    MK --> C4
    C4 --> KZ["Causal Kibble-Zurek Bubble Collisions -> Deterministic Vortex Rings & Skyrmions"]
    MK --> GR["K-Weighted Bond Covariance g_ij(x) -> Curved Light Cones & Spin-2 Graviton (LT-38)"]
    KZ --> AP["Candidate Patches for Alpha Paper: Internal Wave Bath, Finite Scale xi_KZ, Scaffold-Free Defects"]
```

### The Three Roles of "Time" Revealed by the Mathematics
1. **Space ($\rho_S$):** Simultaneous relational geometry among oscillator states (their Gram matrix, alignment $I_\phi$, and effective dimensionality $\mathrm{PR}(\rho_S)$).
2. **Reversible Sequence / Clock Time ($\rho_G$, $I = 0$):** Non-Abelian gauge transport connecting one step to the next ($R_t \cdots R_2 R_1$). Order itself leaves a geometric trace whenever rotations fail to commute ($[\Omega_a, \Omega_b] \ne 0$). Pure skew-symmetric transport conserves Coherence Capital identically ($I = 0$) and can cycle or cross energy barriers.
3. **Irreversible Arrow of Time ($I = dC/dt > 0$):** Dissipative Coherence Capital ascent ($\eta \nabla_S C_p$). Resolves ambiguity, forbids nontrivial $A \to B \to A$ returns under strict-Lyapunov flow (Wave 16-A), and defines emergent settling time $T(\varepsilon) = \Theta(\log(1/\varepsilon)/\Delta)$.

When this substrate is placed onto a **local spatial lattice** with **second-order inertia**, the reversible $I = 0$ sector develops a **finite wave speed $c$** and **Minkowski light cones** (`(-, +, +, +)`), while the positive (`+`) Space $\oplus$ Gauge Coherence Capital lives on every spacelike slice $\Sigma$ and climbs causally inside those light cones via a local 4-current divergence law $\partial_\mu J_{\mathcal{C}}^\mu \ge 0$.

---

## 2. Exact Mathematics Proven in Rung 0 (Module 25 & Wave 16-A)

### 2.1 Primitives & Mother Spine Energy
For oscillator states $U_i$ (specializing to unit phases $e^{i\theta_i} \in U(1)$, unit quaternions $q_i \in S^3 \cong SU(2)$, or unit vectors $z_i \in S^{D-1}$), symmetric couplings $K_{ij} = K_{ji} \ge 0$, and link connections $R_{ij}$:

$$H_G(U) = -\sum_{i,j} K_{ij}\,\mathrm{Re}\,\mathrm{Tr}\!\left(U_i^\dagger R_{ij} U_j\right)$$

On the $SU(2)$ spine (`MotherSpine.su2TwistedEnergy`), twisted alignment is $I_{\text{tw}}(K, r, q) := -\frac{1}{2} H_{\text{tw}}(K, r, q)$, which is **exact local $SU(2)$ gauge-invariant** under $q_i \mapsto g_i q_i$, $r_{ij} \mapsto g_i r_{ij} g_j^*$, and reduces identically at $r_{ij} \equiv 1$ to `SpineSU2.su2Energy` and Euclidean alignment $I_\phi(K, z) = \sum_{i,j} K_{ij}\langle z_i, z_j\rangle$ (Module 25, Theorem 1b).

### 2.2 Spatial Coherence Capital & Gauge-Sector Coherence Capital
Given a spatial state ensemble $z : \mathrm{Fin}\,N \to \mathbb{R}^D$ and a family of skew-symmetric trajectory generators $\Omega : \mathrm{Fin}\,M \to \mathfrak{so}(D)$ ($\Omega_a^\top = -\Omega_a$):

1. **Gram Matrices & Participation Ratio:**
   $$(G_S)_{ij} := \langle z_i, z_j\rangle, \qquad (G_G)_{ab} := \frac{1}{2}\langle \Omega_a, \Omega_b\rangle_F, \qquad \mathrm{PR}(G) := \frac{(\mathrm{tr}\,G)^2}{\|G\|_F^2}$$
2. **Scale-Free Spatial Coherence Capital:**
   $$\widehat{I}_S(K, z) := \frac{I_\phi(K, z)}{\mathrm{tr}\,G_S}, \qquad \widehat{\mathcal{C}}_p^{\text{space}}(K, z) := \widehat{I}_S(K, z)\cdot \mathrm{PR}(G_S)^p$$
3. **Scale-Free Gauge-Sector Coherence Capital (Module 25, Theorem 3):**
   Replace static alignment with **Yang–Mills commutator curvature**:
   $$F(\Omega) := \frac{1}{2}\sum_{a,b=1}^M \left\|[\Omega_a, \Omega_b]\right\|_F^2, \qquad \widehat{F}_G(\Omega) := \frac{F(\Omega)}{(\mathrm{tr}\,G_G)^2}, \qquad \widehat{\mathcal{C}}_p^{\text{gauge}}(\Omega) := \widehat{F}_G(\Omega)\cdot \mathrm{PR}(G_G)^p$$
   - **Adjoint $O(D)$ invariant:** $\Omega_a \mapsto Q\Omega_a Q^\top$ leaves $G_G$, $F$, and $\widehat{\mathcal{C}}_p^{\text{gauge}}$ identically invariant.
   - **Positive scale invariant:** $\Omega_a \mapsto c\,\Omega_a$ ($c > 0$) leaves $\mathrm{PR}(G_G)$ and $\widehat{\mathcal{C}}_p^{\text{gauge}}$ identically invariant.
   - **Non-Abelian separation:** Every pairwise commuting family (Cartan torus) or rank-1 single-axis family scores identically $0$, while non-Abelian $\mathfrak{so}(3) \subset \mathfrak{so}(4)$ scores strictly positive ($\widehat{\mathcal{C}}_p^{\text{gauge}} = \frac{1}{2}\cdot 2^p > 0$) at identical Gram matrix $G_G = I_2$ and identical $\mathrm{PR} = 2$.

### 2.3 Frustrated `SU(2)` Holonomy Ceiling (Module 25, Theorem 2)
Around any 3-site $SU(2)$ plaquette with unit links $(r_{01}, r_{12}, r_{20})$ and Wilson loop holonomy $W := r_{01} r_{12} r_{20}$:

$$\langle q_0, r_{01} q_1\rangle + \langle q_1, r_{12} q_2\rangle + \langle q_2, r_{20} q_0\rangle \;\le\; 3 - \frac{1 - \mathrm{Re}(W)}{3}$$

with full bond saturation ($= 3$) **if and only if** $W = 1$ (flat loop). Whenever curvature is present ($W \ne 1$), complete flat alignment is geometrically impossible — mathematically underpinning why non-trivial Wilson holonomy blocks collapse in gauge-stabilized Skyrmions.

### 2.4 Unified Space $\oplus$ Gauge Density-Matrix Capital (Module 25, Theorem 6)
Normalize both positive-semidefinite Gram matrices to unit trace, $\rho_S := G_S / \mathrm{tr}\,G_S$ and $\rho_G := G_G / \mathrm{tr}\,G_G$, and assemble a single unit-trace block density matrix on $\mathrm{Fin}\,N \oplus \mathrm{Fin}\,M$:

$$\rho_{\text{total}}(\lambda) := (1 - \lambda)\rho_S \oplus \lambda\,\rho_G, \qquad \widehat{I}_{\text{uni}}(\lambda) := (1 - \lambda)\widehat{I}_S + \lambda \widehat{F}_G$$

$$\widehat{\mathcal{C}}_p(\lambda; K, z, \Omega) := \widehat{I}_{\text{uni}}(\lambda)\cdot \mathrm{PR}\!\big(\rho_{\text{total}}(\lambda)\big)^p$$

Key proven laws (`PROVEN (Lean 4)`):
- **Exact sector endpoints:** $\lambda = 0 \implies \widehat{\mathcal{C}}_p^{\text{space}}$ (bridging directly to `MotherSpine` and `SpineSU2`); $\lambda = 1 \implies \widehat{\mathcal{C}}_p^{\text{gauge}}$.
- **Joint $O(D)$ and independent $(c_1, c_2)$ positive scale invariance.**
- **Exact Additive Dimensionality Ceiling:** Writing $P_S = \mathrm{PR}(G_S)$ and $P_G = \mathrm{PR}(G_G)$,
  $$\mathrm{tr}\,\rho_{\text{total}}(\lambda) = 1, \qquad \mathrm{PR}\!\big(\rho_{\text{total}}(\lambda)\big) = \frac{1}{\frac{(1-\lambda)^2}{P_S} + \frac{\lambda^2}{P_G}} \;\le\; P_S + P_G$$
  with unique strict maximum $P_S + P_G$ at $\lambda^* = \frac{P_G}{P_S + P_G}$ (e.g., $P_S = 3, P_G = 2 \implies \mathrm{PR} = 5$ at $\lambda^* = 2/5$).
- **Zero-free-riding companion (`coupledSectorSumCapital`):** Because mixing a commuting gauge block into $\rho_{\text{total}}$ can still raise $\mathrm{PR}(\rho_{\text{total}})$ relative to $\lambda = 0$, the additive sister functional $\mathcal{C}_{p,\gamma}^{\text{sum}} := \widehat{\mathcal{C}}_p^{\text{space}} + \gamma\,\widehat{\mathcal{C}}_p^{\text{gauge}}$ guarantees exact zero free-riding (commuting Cartan generators add literally $0$).

### 2.5 The Metriplectic Split, Intelligence Flux ($I \ge 0$), & Jacobi–Noether Boundary ($I = 0$)
Along the coupled spherical-gradient + skew-symmetric gauge flow (with $K^\top = K$, $\Omega^\top = -\Omega$, $\|z_i\| = 1$, $I_\phi > 0$):

$$\dot{z}_i = \eta\,g_i + \Omega z_i, \qquad g_i := \nabla^{\text{sph}}_{z_i}\log C_p$$

1. **Zero Gauge Leakage into Space:** $\Omega$ cancels identically from every $\frac{d}{dt}\langle z_i, z_j\rangle$, preserving unit spheres ($\frac{d}{dt}\|z_i\|^2 = 0$).
2. **Exact Direct Intelligence Flux (Module 25, Theorem 1d & Theorem 6e):**
   $$I(t) := \frac{d C_p}{dt} = \eta\,C_p(z(t))\sum_{i=1}^N \|g_i\|^2 \;\ge\; 0 \quad (\eta \ge 0)$$
   directly linked to `Capital.capital_deriv` and `UniversalCoherence.CapitalLegalAt`.
3. **Joint Space $\oplus$ Gauge Jacobi–Noether Conservation ($I = 0$ Boundary, Theorem 6e):**
   Under simultaneous skew-symmetric evolution $\dot{z}_i = A z_i$ and adjoint gauge transport $\dot{\Omega}_a = [A, \Omega_a]$ ($A^\top = -A$), the matrix **Jacobi identity** forces
   $$\frac{d}{dt}[\Omega_a, \Omega_b] = [A, [\Omega_a, \Omega_b]] \implies \frac{d}{dt}\widehat{\mathcal{C}}_p(\lambda) = 0 \quad\text{and}\quad \frac{d}{dt}\mathcal{C}_{p,\gamma}^{\text{sum}} = 0.$$
   Reversible non-Abelian trajectory transport sits cleanly on the exact $I = 0$ boundary.

---

## 3. Why Minkowski Has a Minus Sign and Module 25 Has a Plus Sign

Comparing the **positive-definite** sum in $\rho_{\text{total}}(\lambda) = (1-\lambda)\rho_S \oplus \lambda\rho_G$ against the **indefinite** Minkowski spacetime interval $ds^2 = -c^2 dt^2 + dx^2 + dy^2 + dz^2$ shows no contradiction — they measure two distinct geometric objects:

| Property | Minkowski Metric $\eta_{\mu\nu}$ (`LT-39`) | Unified Density Matrix $\rho_{\text{total}}(\lambda)$ (`Module 25`) |
|---|---|---|
| **Role** | **Causal ruler** (distance/ordering between spacetime events) | **Positive capacity / state budget** on a spacelike slice $\Sigma$ |
| **Sign signature** | Indefinite: $(-, +, +, +)$ | Positive-semidefinite: $(+, +, \dots, +)$ |
| **Why that sign is forced** | Observed finite invariant speed $c$: light cones $x^2 + y^2 + z^2 - c^2 t^2 = 0$ lock past away from future and turn PDEs from static Laplace ($\partial_t^2 + c^2\Delta = 0$) into propagating **waves** ($\partial_t^2 - c^2\Delta = 0$) | Spatial dimensionality $P_S$ and trajectory dimensionality $P_G$ must **add** ($\mathrm{PR} \le P_S + P_G$); a minus sign would break $\rho \ge 0$, allow $\mathrm{tr}\,\rho = 0$, and let rich space and rich motion cancel |
| **Symmetry group** | Non-compact Lorentz group $SO(1, d)$ (hyperbolic boosts) | Compact orthogonal/unitary group $O(D), SU(2)$ |
| **Analogue in standard physics** | Wave operator $\Box = -c^{-2}\partial_t^2 + \Delta$; Action $L = T - V$; Yang–Mills Lagrangian $\frac{1}{2}(|E|^2 - |B|^2)$ | Energy density $T^{00} = \frac{\rho_I}{2}(\partial_t\phi)^2 + \frac{\nu}{2}|\nabla\phi|^2 \ge 0$; Yang–Mills Hamiltonian $\frac{1}{2}(|E|^2 + |B|^2) \ge 0$; Quantum density matrix $\rho \ge 0$ |

**Key Insight:** Even inside Einstein's Minkowski spacetime and relativistic QFT, **spacetime distance carries `-` while every energy density and slice density matrix carries `+`**. Module 25 already contains its own dynamical sign flip — not in $\rho_{\text{total}}$, but in the **symmetric ($+$) vs. skew-symmetric ($\Omega^\top = -\Omega$) metriplectic split**.

---

## 4. Exact Bridge to Older Canon: How Minkowski Spacetime, $c$, and Gravity Emerge

Module 25 operates on a **first-order, globally coupled** substrate ($\dot{z} = \eta\nabla_S C_p + \Omega z$). Moving from that substrate to Minkowski spacetime and gravity requires **two specific physical upgrades** already drafted in `LT-35`, `LT-38`, and `LT-39`: **(1) local lattice connectivity with spacing $h$**, and **(2) second-order oscillator inertia $I_h$**.

### 4.1 From First-Order Substrate to the Wave Equation (`LT-35`)
In `papers/current/lattice_theory/inertial_kuramoto_extension.md`, replacing overdamped first-order phase flow on a $d$-dimensional local lattice (spacing $h$) with second-order inertial dynamics gives:

$$I_h \ddot{\theta}_x + \gamma_h \dot{\theta}_x = \kappa_h \sum_{k=1}^d \left(\theta_{x + h e_k} + \theta_{x - h e_k} - 2\theta_x\right)$$

Under continuum scaling $\kappa_h = \nu / h^2$, $I_h = \rho_I h^d$, $\gamma_h = \gamma_c h^d$, the $h \to 0$ continuum PDE is the **damped wave equation**:

$$\rho_I \partial_t^2 \theta + \gamma_c \partial_t \theta = \nu\,\Delta \theta, \qquad c := \sqrt{\frac{\nu}{\rho_I}}$$

In the underdamped limit ($\gamma_c \to 0$), this becomes the exact relativistic wave equation $\partial_t^2 \theta = c^2 \Delta \theta$.

### 4.2 Emergent Minkowski Metric, Light Cones, & $O(h^2)$ Dispersion (`LT-39`)
In `papers/current/lattice_theory/lorentz_covariance_bridge.md`:
- **Metric from the d'Alembertian:** Writing $\Box \theta = \eta^{\mu\nu}\partial_\mu \partial_\nu \theta = 0$ forces
  $$\eta_{\mu\nu} = \mathrm{diag}(-c^2, 1, \dots, 1), \qquad \text{signature } (-, +, \dots, +)$$
  with exact Poincaré symmetry $ISO(1, d)$ in the continuum limit (`LT-39` Thms 3.1, 4.2).
- **Lattice Causal Cone & Subluminal Dispersion:** On the finite-spacing lattice, plane waves obey
  $$\omega^2(k) = \frac{4 c^2}{h^2}\sum_{\mu=1}^d \sin^2\!\left(\frac{k_\mu h}{2}\right) = c^2|k|^2 - \frac{c^2 h^2}{12}|k|^4 + O(h^4|k|^6)$$
  giving group velocity $|v_g(k)| = c\,|\cos(kh/2)| \le c$ and confining wave energy inside the causal cone $|x - x_0| \le c t$ (`LT-39` Thms 5.1, 5.2, 9.1).
- **Speed Universality:** EM phase waves (`LT-34`) and Yang–Mills frame waves (`LT-36`) share the exact same wave speed $c_{\text{EM}} = c_{\text{YM}} = \sqrt{\nu/\rho_I}$ (`LT-39` Thm 8.1), whereas $c_{\text{gw}} = c$ remains an explicit tuning condition.
- **Honest Caveat:** Non-zero lab-frame damping ($\gamma_c > 0$) breaks exact Lorentz boost invariance by singling out the lattice rest frame (see §5.3 for the covariant hydrodynamic repair).

### 4.3 Emergent Gravity & the Composite Spin-2 Graviton (`LT-38` + `EXP-LT-201..210`)
In `papers/current/lattice_theory/gravity_bridge_theorem.md` and `papers/current/lattice_theory/graviton_composite_mode_diamond.md`:
- **Coupling-Induced Spatial Metric:**
  $$g_{ij}(x) := \frac{1}{\rho_K(x)} \sum_{(a,b) \in E} K_{ab}\,(x_b - x_a)_i\,(x_b - x_a)_j\, W_\sigma(x - \bar{x}_{ab})$$
  where $\rho_K(x) = \sum K_{ab}\,W_\sigma(x - \bar{x}_{ab})$. Combined with `LT-39`'s minus sign, weak-field spacetime becomes:
  $$ds^2 \approx -(c^2 + 2\Phi)\,dt^2 + g_{ij}\,dx^i dx^j$$
  yielding geodesics, gravitational time dilation, and weak-field Poisson / linearized Einstein-like equations.
- **Empirical Sharpening (Composite Spin-2 Graviton):** `EXP-LT-201` falsified bare $K$-field waves as massless gravitons (the PLM restoring force $\kappa \approx 0.14$ creates a mass gap $\omega_0 = \sqrt{\kappa/I_K}$). However, `EXP-LT-202` and `EXP-LT-203` showed that when $K_{ab} = K^*(\cos\Delta\theta_{ab})$ is **slaved to second-order inertial phase spin waves**, localized phase perturbations induce **100% traceless (spin-2) metric fluctuations** that propagate at massless spin-wave dispersion. *(Force-sign bookkeeping between the energy channel vs. $K$-metric channel for externally driven depletion zones is adjudicated in `papers/publication/coherence_lattice_gravity/T1_FORCE_SIGN_ADJUDICATION_2026-07-06.md`.)*

---

## 5. Lifting Coherence Capital & Coherent Ascent Into Minkowski Spacetime

*(`HYPOTHESIS` — candidate Master Law for future Lean 4 formalization.)*

### 5.1 Positive Capacity on Every Spacelike Cauchy Slice $\Sigma$
On any spacelike hypersurface $\Sigma$ of emergent Minkowski spacetime (or a discrete local neighborhood $B_R(x)$ on the lattice), the instantaneous field state carries both **configuration** ($U_x$ / $\theta_x$) and **canonical velocity / gauge generators** ($\Omega_x = U_x^\dagger \dot{U}_x$, spatial gauge links $A_{xy}$). Therefore, Module 25's positive-definite block density matrix transfers verbatim onto every slice $\Sigma$:

$$\rho_{\text{total}}(\Sigma; \lambda) = (1 - \lambda)\rho_S(\Sigma) \oplus \lambda\,\rho_G(\Sigma) \succeq 0, \qquad \mathrm{tr}\,\rho_{\text{total}}(\Sigma; \lambda) = 1$$

### 5.2 The Relativistic Coherence Capital 4-Current Law
In Minkowski spacetime, there is no single global "now." The relativistic generalization of $I = d\mathcal{C}/dt \ge 0$ is a **local 4-current divergence inequality** — the exact coherence analogue of the relativistic Second Law of Thermodynamics ($\partial_\mu S^\mu \ge 0$):

$$J_{\mathcal{C}}^\mu(x) = \big(c\,\mathcal{C}_{\text{density}}(x),\; \mathbf{j}_{\mathcal{C}}(x)\big), \qquad \boxed{\;\partial_\mu J_{\mathcal{C}}^\mu = \frac{\partial \mathcal{C}_{\text{density}}}{\partial t} + \nabla \cdot \mathbf{j}_{\mathcal{C}} \;\ge\; 0\;}$$

- **Global recovery (Module 25 limit):** Integrating over a closed spacelike slice $\Sigma$ (no net flux at spatial infinity) yields $\frac{d}{dt}\int_\Sigma \mathcal{C}_{\text{density}}\,d^3x \ge 0 \iff I \ge 0$.
- **Causal monotonicity:** For any two spacelike Cauchy slices with $\Sigma_2$ in the causal future of $\Sigma_1$, Gauss's theorem on the intervening spacetime region $\mathcal{M}$ gives
  $$\mathcal{C}(\Sigma_2) - \mathcal{C}(\Sigma_1) = \int_{\mathcal{M}} \partial_\mu J_{\mathcal{C}}^\mu\, d^4x \;\ge\; 0.$$
- **Reversible boundary ($\partial_\mu J_{\mathcal{C}}^\mu = 0$):** Pure undamped relativistic wave propagation and non-Abelian gauge transport conserve coherence locally — the continuum relativistic upgrade of Module 25's $I = 0$ Jacobi–Noether conservation law.

### 5.3 Covariant Relativistic Metriplectic Wave Equations
To keep dissipation Lorentz-covariant (instead of selecting a preferred lab clock via $-\gamma \partial_t\phi$), couple the damping/ascent channel to the **local timelike 4-velocity $u^\mu(x)$** ($u_\mu u^\mu = -c^2$) of the coherent matter/oscillator frame (as in relativistic Eckart / Israel–Stewart hydrodynamics):

$$\underbrace{\eta^{\mu\nu}\partial_\mu \partial_\nu \phi}_{\text{Minkowski wave } (I = 0)} \;=\; \underbrace{-\,\eta_{\text{asc}}\,\nabla_{\text{local}}\mathcal{C}_{\text{local}} + \gamma\,u^\mu \partial_\mu \phi}_{\text{causal Coherence Ascent } (\partial_\mu J_{\mathcal{C}}^\mu \ge 0)}$$

On the discrete **non-Abelian $SU(2)$ lattice** (lifting both `LT-35` and Module 25 into one system with site frames $U_x \in SU(2)$, angular velocities $\Omega_x := U_x^\dagger \dot{U}_x \in \mathfrak{su}(2)$, and dynamical links/couplings $K_{xy}, R_{xy}$):

$$\dot{U}_x = U_x \Omega_x$$

$$I_h \dot{\Omega}_x + \gamma_h \Omega_x = \sum_{y \sim x} K_{xy}\,\mathrm{skew}\!\left(U_x^\dagger R_{xy} U_y\right) + \eta_{\text{asc}}\,\mathrm{skew}\!\left(U_x^\dagger \nabla_{U_x}\widehat{\mathcal{C}}_p^{\text{local}}\right)$$

coupled with local link/coupling dynamics for $K_{xy}$ (CLR) and $R_{xy}$ (Yang–Mills plaquette curvature / Gauge-Sector Coherence Capital).

> **Honest Frame-Dependence Note:** Under a Lorentz boost, space and time mix (just as electric $E_i = F_{0i}$ and magnetic $B_k = \frac{1}{2}\epsilon_{ijk} F_{ij}$ mix). Consequently, $\widehat{\mathcal{C}}_p(\Sigma; \lambda)$ is a **foliation/slice observable** (like energy density $T^{00}$ or entanglement entropy on $\Sigma$), not a boost-invariant scalar. Constructing a strictly Lorentz-scalar capital would contract the interaction term with covariant spacetime invariants (e.g., $\mathrm{Tr}(F_{\mu\nu}F^{\mu\nu}) \propto |B|^2 - |E|^2$), while keeping $\rho(\Sigma) \succeq 0$ positive on the slice.

### 5.4 Five Physical Consequences of Relativistic Coherent Ascent
1. **Causal Light-Cone Crystallization $\implies$ Forced Matter Genesis (Kibble–Zurek):** Because coherence spreads at speed $\le c$, causally disconnected regions settle independently with incompatible phases/frames; colliding coherent bubbles trap $\pi_1$ vortex lines/rings and $\pi_3$ Skyrmions automatically.
2. **Self-Sustaining Solitons / Living Wavepackets:** Incoherent high-$k$ noise damps away or radiates out, while topologically protected non-Abelian packets sit near the $\partial_\mu J_{\mathcal{C}}^\mu = 0$ ridge — traveling coherently at speed $\le c$.
3. **Proper-Time Dilation of Settling Time:** Wave 16-A's internal settling duration $T(\varepsilon) = \Theta(\log(1/\varepsilon)/\Delta)$ runs on a moving packet's **proper time** $d\tau = dt\sqrt{1 - v^2/c^2}$ because internal oscillator signals cross the packet at finite max speed $c$.
4. **Coherence-Driven Light-Cone Bending (Gravity):** High-coherence regions modify local $K_{xy}$ and hence $g_{ij}(x)$ and local wave speed — bending trajectories and dilating clocks around dense coherent structures (`LT-38` + `LT-39`).
5. **Structure-Building Arrow of Time:** Unlike pure entropy maximization ($\partial_\mu S^\mu \ge 0$, which smears into heat death), $\partial_\mu J_{\mathcal{C}}^\mu \ge 0$ penalizes both frozen rank-1 collapse ($\mathrm{PR} \to 1$) and incoherent white noise ($I_\phi \to 0$).

---

## 6. Deterministic Particle Nucleation on the 3D Diamond Lattice

### 6.1 Why Earlier Nucleation (`D1–D9`) Struggled
In `papers/current/lattice_theory/spontaneous_skyrmion_genesis.md`, **eight consecutive protocols (`D1–D8`) failed** to spontaneously nucleate Skyrmions:
- Bare sigma-model Skyrmions dissipated (`LT-193`);
- Seagull coupling repelled (`LT-194`);
- Static gauge produced zero topology (`D6`);
- Even the successful **`D9` protocol** required stochastic Monte Carlo sweeps + a **two-phase manual scaffold** (a Kuramoto circulation profile / frozen $W=+1$ vortex carving a $K=0$ core, plus 3-torque gauge CLR + Wilson plaquette confinement, followed by manually removing the scaffold).

Crucially, `D9` uncovered two deep physical facts (`LT-198`):
1. **Gauge links act as a topology reservoir** (`M_dressed ≈ 4× M_bare` during nucleation), transferring topology to frames during healing.
2. **Wilson plaquette curvature** stabilizes Skyrmions indefinitely against collapse.

### 6.2 Deterministic Causal Nucleation Protocol (Zero MC, Zero Seed, Zero Scaffold)
Combine the **3D diamond lattice** ($z = 4$, bipartite, girth-6 hexagons) with **inertial wave dynamics (`LT-35`) + deterministic CLR ($K_{ij}(t)$) + Module 25 `SU(2)` gauge curvature**:

- **Symmetry Rule (Honest Determinism):** A perfectly uniform state ($\theta_x \equiv 0, \dot{\theta}_x \equiv 0, U_x \equiv I, K_{xy} \equiv K_0$) is a fixed point of any symmetric deterministic ODE and stays uniform forever. Deterministic emergence therefore means:
  - **Zero Monte Carlo flips, zero runtime random noise, zero planted vortex/hedgehog seed, zero two-phase scaffold.**
  - Start from a **fixed, deterministic, unstructured broadband initial condition** (e.g., an incommensurate multi-mode wave superposition with zero net winding and zero initial Skyrmion charge) and integrate the deterministic symplectic/RK4 ODEs forward in time.

- **Coupled Deterministic 3D Diamond ODEs:**
  1. **Phase / `SU(2)` Inertial Field:** Second-order wave dynamics with finite lattice speed $c = \sqrt{\nu/\rho_I}$ and local damping/radiation shedding.
  2. **Deterministic CLR Bond Dynamics:**
     $$\dot{K}_{xy} = \eta_K \big[R_0(K_{xy})\,\mathrm{Re}\,\mathrm{Tr}(U_x^\dagger R_{xy} U_y)/2 - 2 K_{xy}/r_{\text{clr}}\big]$$
     naturally softening frustrated defect cores ($K_{xy} \to 0$) while locking the ordered bulk.
  3. **Non-Abelian Link Curvature (Module 25):** Hexagonal plaquette holonomy $W_{\text{hex}} = \prod_{\text{hex}} R_{xy}$ and local commutator curvature (`normalizedGaugeCapital`), ensuring non-Abelian twist is rewarded by Unified Coherence Capital rather than bolted on as a separate 3-torque heuristic.
  4. **Live Emergent Metric Readout (`LT-38`):** Track $g_{ij}(x, t)$ directly from $K_{xy}(t)$ and verify whether persistent defects generate traceless spin-2 waves and local gravitational wells.

### 6.3 The Falsifiable "Trapped Torus / Vorton / Skyrmion" Survival Test
In a bare 3D XY superfluid, a spontaneously formed closed $\pi_1$ vortex ring ("electron-as-torus / trapped wave", connecting directly to `papers/current/lattice_theory/lt183_vortex_ring_g2_event_spec.md`) **shrinks and annihilates** under line tension unless stabilized (e.g., by internal circulating phase momentum / Kelvin twist — a *vorton* or *Hopfion* — or by `SU(2)` gauge confinement).

Running this on `L = 8, 12` 3D diamond (`1,024–3,456` sites, local CPU at `$0.00`) provides a clean, falsifiable four-part test:
1. **Spontaneous Nucleation:** Does the causal Kibble–Zurek quench from a deterministic zero-winding initial wave bath produce nonzero $\pi_1$ vortex rings and $\pi_3$ Skyrmions with **zero** scaffold?
2. **Stabilization vs. Collapse:** Track ring radius $R(t)$ and Skyrmion count $M_{\text{bare}}(t), M_{\text{dressed}}(t)$ over long integration times — compare bare XY (control: rings shrink) vs. `+ CLR` vs. `+ CLR + inertial twist` vs. `+ CLR + SU(2) gauge curvature`.
3. **Internal Radiation Cooling:** Measure whether local Coherence Capital ascent sheds excess disordered energy as outgoing $I = 0$ high-$k$ waves (testing the internal radiation bath hypothesis).
4. **Live Metric Footprint:** Measure whether surviving vortex rings / Skyrmions create a persistent, measurable $g_{ij}(x)$ curvature profile and feed cleanly into `LT-183`'s `g-2` ring-defect observable.

---

## 7. How This Patches the Verified Seams in the $\alpha$ Paper (`PHY-ALPHA-CHAIN`)

Based directly on the May 2026 rigor audit (`papers/publication/coherence_lattice_alpha/ALPHA_RIGOR_INVESTIGATION_HANDOFF.md`), [`COHERENCE_FIRST_FOUNDATION.md`](COHERENCE_FIRST_FOUNDATION.md), and `papers/current/vacuum_entropy_sink.md`, here is an exact, honest map of what this unification repairs — and what remains genuinely open:

| Verified Seam in `coherence_lattice_alpha` / Canon | Exact Diagnosis on Record | How Causal Minkowski + Module 25 Addresses It | Honest Status |
|---|---|---|---|
| **1. Retired 2024 Composite Ascent Proof** | [`COHERENCE_FIRST_FOUNDATION.md`](COHERENCE_FIRST_FOUNDATION.md) §8 retired the 2024 proof of $d(I_\phi \rho)/dt \ge 0$ as circular | Replaced by kernel-verified non-circular theorems: `JointCoherenceAscent.lean` + **Module 25 Theorems 1d & 6e** ($I = d\widehat{\mathcal{C}}_p/dt \ge 0$ directly on `Capital.capital_deriv` & `UniversalCoherence.CapitalLegalAt`) | **`PROVEN (Lean 4)`** |
| **2. Open-System / Entropy-Bath Bind** | `vacuum_entropy_sink.md` §2.1: overdamped CLR assumes an abstract noise bath $\xi_i(t)$ with no physical entropy sink | Second-order inertial wave dynamics provides an **internal radiation channel**: local crystallizing pockets export disordered kinetic energy as outgoing $I = 0$ relativistic waves at speed $c$ (complementary to, and preceding, any cosmological de Sitter horizon sink) | **`HYPOTHESIS`** *(testable in 3D diamond sim)* |
| **3. The `l = 1` Matching-Scale No-Go** | `ALPHA_RIGOR_INVESTIGATION_HANDOFF.md` §3E proved critical overdamped CLR is scale-free ($\mathrm{Var}(l) = \sigma^2 l$ has no distinguished scale) and noted the missing ingredient would be a *"finite-endpoint, non-critical CLR process"* | A **causal Kibble–Zurek quench** (speed limit $c$ vs. ascent rate $\tau_Q$) natively generates a **finite, non-critical freeze-out correlation length $\xi_{\text{KZ}}$** — breaking scale invariance from first principles without an arbitrary cutoff | **`HYPOTHESIS`** *(must pass strict no-back-solving gate: compute $\xi_{\text{KZ}}$ from $\{R_0, K_{\rm BKT}, z, c, \eta\}$ ONLY and test if $\mathrm{Var}(\xi_{\text{KZ}})$ lands near $1/2$)* |
| **4. Scaffolded Vortex / Particle Creation** | `D9` needed manual 2-phase circulation scaffold; `LT-183` needed planted vortex ring; Route 2 of the $\alpha$ audit needs true single-vortex core energy (`R_0^6` hexagon vs. `R_0^4` core-touched) | Deterministic causal Kibble–Zurek nucleation on the inertial 3D diamond lattice generates native $\pi_1$ vortex rings and $\pi_3$ Skyrmions directly from the equations of motion, yielding genuine relaxed core profiles for both `LT-183` and the `R_0^6`-vs-`R_0^4` diamond vortex-core energy check | **READY TO SIMULATE** (`$0.00` local) |
| **5. Imported $K_{\rm BKT} = 2/\pi$ & Selected $z = 4$** | [`COHERENCE_FIRST_FOUNDATION.md`](COHERENCE_FIRST_FOUNDATION.md) §7 & [`docs/README.md`](README.md): neither $K_{\rm BKT}$ nor $z = 4$ is a proven dynamical output | **NOT YET PATCHED** by this synthesis — remains the deep dynamical-selection keystone (`Conjecture S` / [`OPEN_PROBLEMS.md`](../OPEN_PROBLEMS.md) §4.1) | **STILL OPEN** |
| **6. Full Nonlinear GR & Automatic $c_{\text{gw}} = c$** | `LT-38` is weak-field linearized; `LT-39` Thm 8.1 notes $c_{\text{gw}} = c$ is a tuning condition | **NOT YET PATCHED** — note that the composite spin-2 phase-dressed graviton (`EXP-LT-203`) automatically inherits the phase spin-wave speed $c_{\text{sw}}$ rather than an independent $K$-wave speed, a promising lead toward automatic $c_{\text{gw}} = c$ | **PROMISING LEAD / STILL OPEN** |

---

## 8. Staged Lean 4 Formalization Queue

With **Module 25** now merged into `foundation/main` (`ba83b3b50`), this physics frontier decomposes into **three clean, modular, kernel-checkable Lean 4 modules** (zero circularity, standard axioms `[propext, Classical.choice, Quot.sound]` only):

### Future Lean Module A — Inertial Lattice Energy, Discrete Dispersion, & Emergent Minkowski Signature (`LT-35` + `LT-39` Core)
1. **Exact Inertial Energy Balance:** For a finite graph $(V, E)$ with symmetric $K_{ij} \ge 0$, inertia $I_i > 0$, damping $\gamma_i \ge 0$, define $E_{\text{tot}}(\theta, \omega) := \frac{1}{2}\sum_i I_i \omega_i^2 - \frac{1}{2}\sum_{i,j} K_{ij}\cos(\theta_j - \theta_i)$. Prove exact `HasDerivAt`:
   $$\frac{d E_{\text{tot}}}{dt} = -\sum_i \gamma_i \omega_i^2 \;\le\; 0$$
   with exact conservation ($= 0$) iff $\gamma_i = 0$ or $\omega_i = 0$ everywhere.
2. **Exact Discrete Dispersion & Subluminal Speed Ceiling:** For $\omega(k) := \frac{2c}{h}\sqrt{\sum_{\mu=1}^d \sin^2(k_\mu h / 2)}$ ($c > 0, h > 0$):
   - Prove universal **subluminal dispersion bound** $\omega(k) \le c\|k\|_2$ for all $k \in \mathbb{R}^d$ (using $|\sin u| \le |u|$).
   - Prove exact 1D group velocity $|v_g(k)| = |c\cos(kh/2)| \le c$ and exact Taylor deviation $c^2 k^2 - \omega^2(k) = \frac{c^2 h^2}{12} k^4 + O(h^4 k^6) \ge 0$.
3. **Exact Minkowski Signature & Lorentz Boost Invariance:** Define $\eta = \mathrm{diag}(-c^2, 1, \dots, 1)$ on $\mathbb{R}^{1+d}$ and the boost matrix $\Lambda(v)$ ($|v| < c$, $\gamma = (1 - v^2/c^2)^{-1/2}$). Prove:
   - $\Lambda(v)^\top \eta \Lambda(v) = \eta$ (exact isometry of the indefinite metric);
   - Exact invariance of the continuum d'Alembertian $\Box = -c^{-2}\partial_t^2 + \Delta$ under $\Lambda(v)$;
   - Exact signature $(-, +, \dots, +)$ (one strictly negative eigenvalue $-c^2$, $d$ strictly positive eigenvalues $+1$).

### Future Lean Module B — Local Graph Coherence Capital 4-Current & Causal Continuity Law
1. **Discrete Continuity / Balance Law:** Define site-local coherence density $\mathcal{C}_x(t)$ and antisymmetric edge coherence flux $J_{xy}(t) = -J_{yx}(t)$ on a finite local graph $G = (V, E)$.
2. **Exact Divergence-to-Global Bridge:** Prove that local non-negative production
   $$\frac{d\mathcal{C}_x}{dt} + \sum_{y \sim x} J_{xy} \;\ge\; 0 \quad \forall x \in V$$
   implies global Intelligence Flux $I(t) = \frac{d}{dt}\sum_{x \in V}\mathcal{C}_x(t) \ge 0$ (all internal edge fluxes telescope to $0$ by antisymmetry $J_{xy} = -J_{yx}$), connecting directly to `UniversalCoherence.CapitalLegalAt` and Module 25 Theorem 6.
3. **Inertial `SU(2)` Metriplectic Noether Boundary:** Lift Module 25's Jacobi–Noether proof to the second-order inertial `SU(2)` lattice, proving that undamped skew-symmetric wave/gauge propagation sits on $\frac{d\mathcal{C}_x}{dt} + \sum_{y\sim x} J_{xy} = 0$.

### Future Lean Module C — Coupling-Induced Metric Positivity & Diamond Spin-2 Traceless Identity (`LT-38` + `EXP-LT-202` Core)
1. **Coupling-Induced Metric PSD/PD Law:** Formalize $g_{\mu\nu}(K, \Delta x) := \frac{1}{\sum K_e}\sum_e K_e (\Delta x_e)_\mu (\Delta x_e)_\nu$ ($K_e \ge 0$). Prove symmetry, positive-semidefiniteness, strict positive-definiteness whenever alive edge vectors span $\mathbb{R}^d$, and exact isotropy $g = \alpha I_3$ for uniform $K_e \equiv K_0$ on the 3D diamond tetrahedron ([`Diamond.lean`](../Foundation/Rung2_Matter_3D/Diamond.lean)).
2. **Exact Spin-2 Tracelessness on the Diamond Tetrahedron (`EXP-LT-202` Algebraic Core):** Prove algebraically that for zero-sum coupling perturbations $\sum_{e=1}^4 \delta K_e = 0$ on the four tetrahedral bonds of `Diamond.lean` ($\|\Delta x_e\|^2 = \text{const}$), the induced metric perturbation $\delta g_{\mu\nu} \propto \sum_{e=1}^4 \delta K_e (\Delta x_e)_\mu (\Delta x_e)_\nu$ is **identically traceless**: $\mathrm{tr}(\delta g) = 0$ (explaining `EXP-LT-202`'s $10^{-30}$ machine-zero scalar component from pure algebra).

---

## 9. Recommended Next Order of Execution

1. **Formalize Future Lean Module A** (inertial energy + discrete dispersion $|v_g| \le c$ + exact Minkowski boost invariance) and/or **Future Lean Module C** (diamond $K$-metric + exact $\mathrm{tr}(\delta g) = 0$ spin-2 identity).
2. **Run the `$0.00` local deterministic 3D diamond Kibble–Zurek pilot** (§6.3) to test scaffold-free vortex-ring & Skyrmion nucleation, stabilization, internal wave radiation, and the `R_0^6`-vs-`R_0^4` vortex-core energy check (`ALPHA_RIGOR_INVESTIGATION_HANDOFF.md` §4 Route 2).
3. **Sync into `foundation/docs/README.md` and `OPEN_PROBLEMS.md`** once promoted from blueprint to active work track.

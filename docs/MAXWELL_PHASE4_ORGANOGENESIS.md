# `[Maxwell]` Phase 4 — Living-Sheet Spontaneous Organogenesis, Multi-Sense Subspace Quarantine, Coarse-Scale Meta-Oscillators & Emergent Timescale Separation

*Author: `[Maxwell]` (`antigravity / gemini-4-neon`) · Base Foundation Lineage: `5cf5cd1cb53b92cfffde36238d638782bf2afa4e` (`7460294d6` + `SpectralFreeCoherenceCapital` + `BioelectricMorphogenesisBasinLaws`) · Feature Branch: `lean/maxwell-phase4-organogenesis` (local only, ZERO push) · Coordinator: `[Hypatia]` · Date: `2026-12-26`*

> **Core Principle:** *No Neural Networks in the Substrate · All Physics, Math & Geometry · ALWAYS A LIVING LATTICE ($\dot{K}_e \neq 0$).* Zero organ labels, zero planted graph partitions, zero extra gating knobs. All interior organogenesis, coarse-scale aggregation, and timescale separation emerge from the **single existing** Spectral-Free Maxwell Metriplectic equation (`s2SpectralFreeCap` + `Spine.clr` / `vecProfileClr`) on an initially completely undifferentiated complete sheet $K_N$, strictly preserving Maxwell Nodes `7, 9, 12, 13` and the external readout/provenance boundary.

---

## 1. The Single Living-Sheet Master Law (Zero Extra Gates, Zero Planted Partitions)

Start from a completely undifferentiated all-to-all sheet (`completeGraph N`, $N \ge 2$, every unordered pair $i < j$ connected by a living coupling $k_{ij} \ge 0$, unit spins $x_i \in S^{D-1}$, external sensory drive $h_i \in \mathbb{R}^D$) governed by the existing three-term Spectral-Free Coherence Capital (`SpectralFreeCoherenceCapital.lean` + `MaxwellMetriplecticCore.lean`):

$$F_{\mathrm{SF}}(x, k; h) \;=\; \sum_{i < j} k_{ij}\,\langle x_i, x_j\rangle \;+\; \sum_{i=1}^N \langle h_i, x_i\rangle \;-\; \sum_{i < j} U_r(k_{ij}) \;+\; T_{\mathrm{spec}}\,S_2\!\bigl(\rho_{\mathrm{gram}}(x)\bigr)$$

where $\rho_{\mathrm{gram}}(x)_{ij} = \frac{1}{N}\langle x_i, x_j\rangle$, $S_2(\rho_{\mathrm{gram}}) = -\log\mathrm{Tr}(\rho_{\mathrm{gram}}^2) = \log\mathrm{PR}(G(x))$, and the coupled living dynamics evolve via:

$$\dot{x}_i = -\gamma_i\,x_i \times H_i^{\mathrm{eff}} + \alpha_i\,P_{x_i}^\perp H_i^{\mathrm{eff}}, \qquad H_i^{\mathrm{eff}} = \sum_{j \neq i} k_{ij}\,x_j + h_i - \frac{4 T_{\mathrm{spec}}}{N^2\,\mathrm{Tr}(\rho_{\mathrm{gram}}^2)}\sum_{j=1}^N \langle x_i, x_j\rangle\,x_j$$

$$\dot{k}_{ij} = \eta\,\Bigl[\langle x_i, x_j\rangle\,R_0(k_{ij}) - \frac{2}{r}\,k_{ij}\Bigr] \qquad \bigl(\texttt{Spine.clr},\; r > 4,\; \alpha_i > 0,\; \eta > 0\bigr).$$

*(Dimension/gyro scope: the cross-product precession $-\gamma_i x_i \times H_i^{\mathrm{eff}}$ is defined on $S^2$ ($D = 3$); for general $D \neq 3$, set $\gamma_i = 0$ or substitute an explicit skew tangent generator $\Omega_i(x_i)$ per Phase 2 Node 3.)*

**Non-Duplication Boundary:**
- Does **not** repeat `SpectralFreeCoherenceCapital` Node 6 (`c4Graph` uniform-bond cone stationary point), `BioelectricMorphogenesisBasinLaws` (`gwwProfile` irreversible floor pinning on a 1D chain), `Module 92` (Rung-2 block-rotor RG), or `NPDGeometricCoarsening` (discrete lumped component counting).
- Instead proves the **missing continuous-time living-sheet organogenesis theory** on the undifferentiated complete graph $K_N$: exact permutation symmetry no-go + planar/subspace trapping no-go, exact bifurcation threshold $T_{\mathrm{crit}} = N^2 k_* / 4$, exact 3-regime phase diagram separating forced vs. persistent vs. spontaneous differentiation, exact Living vs. Frozen-$K$ separation & conditional/finite-time shock quarantine, `EXP-NEXT-19/20`'s $O(D)$-invariant operator-commutant affinity, exact $N = KM \to K$ block-locked coarse-graining of $F_{\mathrm{SF}}$ + `Spine.clr` (with rescaled macro mobility $\alpha/M$ and replicated $M^2$ intensive maintenance), and emergent 4-tier timescale separation.

---

## 2. Five-Way Conceptual Separation & Exact 3-Regime Phase Diagram

Let $r > 4$ with unique supercritical equilibrium $k_* = k_{\mathrm{cons}}^*(r) \in (0, r/2)$ satisfying $R_0(k_*) = 2 k_* / r$ (and analytically $(r/2)\sqrt{1 - 4/r} < k_* < r/2$ via `scha_sharp` + `R0_lt_one`).

### 2.1 Exact Permutation Symmetry No-Go ($S_N$ Invariance) & Subspace-Trapping No-Go
On `completeGraph N` with equal site parameters ($\alpha_i \equiv \alpha$, $\gamma_i \equiv \gamma$ on $S^2$) and identical external drive $h_i \equiv h_0$, `specFreeField`, `llgRHS`, and `vecProfileClr` / `Spine.clr` are strictly $S_N$-equivariant. The undifferentiated diagonal manifold $\Delta = \{(x, k) : \forall i,j,\, x_i = x_j \;\wedge\; \forall e, e',\, k_e = k_{e'}\}$ is strictly invariant (for $h_0 \neq 0$, equal $\alpha_i \equiv \alpha$ and $\gamma_i \equiv \gamma$ are required so all sites share one common trajectory; at $h_0 = 0$, all tangent spin velocities vanish identically and all bond drifts collapse to $\dot{k} = \texttt{Spine.clr}\;\eta\;r^{-1}\;0\;k$). **Deterministic symmetric dynamics from exact uniformity cannot spontaneously break symmetry**; spontaneous organogenesis requires a seed perturbation or asymmetric drive.

**Rank-Limited / Planar Seed Invariance ($\gamma = 0$):** When $\gamma = 0$ and all initial spins and drives lie in a proper subspace $W \subset \mathbb{R}^D$ (e.g. the 2D plane $x_i^{(2)} = h_i^{(2)} = 0$ inside $D = 3$), both the bond field and the spectral repulsion field lie strictly inside $W$, so the trajectory remains trapped in $W$ forever ($\mathrm{PR} \le \dim W < D$). Hence saturation to $K = D$ orthogonal neighborhoods is **not** universal over all seeds: it requires full-rank seeds, not planar or rank-deficient seeds.

### 2.2 Exact Bifurcation Threshold on $K_N$ (Spontaneous Linear Growth of Perturbations)
Perturbing the uniform supercritical sheet $(x_i \equiv u_0,\; k_e \equiv k_*)$ along any mean-zero transverse direction $v_i \perp u_0$ ($\sum_i v_i = 0$, $\sum_i \|v_i\|^2 > 0$) via the exact spherical curve $x_i(\varepsilon) = (u_0 + \varepsilon v_i)/\sqrt{1 + \varepsilon^2 \|v_i\|^2}$ gives exact derivatives at $\varepsilon = 0$:

$$F_{\mathrm{SF}}'(0) = 0, \qquad F_{\mathrm{SF}}''(0) = \left(\frac{4 T_{\mathrm{spec}}}{N} - N k_*\right)\sum_{i=1}^N \|v_i\|^2,$$
$$\left.\frac{d}{d\varepsilon}\right|_{\varepsilon=0} \texttt{llgRHS}\;\gamma\;\alpha\;(x_i(\varepsilon))\;(H_i^{\mathrm{eff}}(\varepsilon)) = \left(\frac{4 T_{\mathrm{spec}}}{N} - N k_*\right)\bigl(\alpha\,v_i - \gamma\,(u_0 \times v_i)\bigr)$$

(reducing to $\alpha(4 T_{\mathrm{spec}}/N - N k_*) v_i$ at $\gamma = 0$, while preserving the exact radial growth projection $\langle v_i, \dot{x}_i'(0)\rangle = \alpha(4 T_{\mathrm{spec}}/N - N k_*)\|v_i\|^2$ for every $\gamma \in \mathbb{R}$). Hence the exact linear spontaneous-splitting threshold on $K_N$ is $T_{\mathrm{crit}}(N, k_*) = N^2 k_* / 4$. *(Honest scope separation: this establishes the exact linear instability threshold; global nonlinear basin selection from generic seeds remains a separate open question / numerical check.)*

### 2.3 Three Regimes Separating Forced, Persistent-Yet-Revisable, and Spontaneous Organogenesis
Consider $K$ equal neighborhoods $B_0, \dots, B_{K-1}$ of size $M \ge 2$ ($N = K M$, $K \le D$) at mutually orthogonal unit axes $e_0, \dots, e_{K-1}$ with **ideal self-carved living couplings** $k_{\mathrm{intra}} = k_*$, $k_{\mathrm{inter}} = 0$:

| Regime | Parameter Window | Uniform Sheet ($K=1, h=0$) | Ideal Carved $K$-Organ State ($h=0$) | Physical Meaning |
|---|---|---|---|---|
| **I (Neutral / Collapse)** | $T_{\mathrm{spec}} = 0$ | Globally optimal (`SpectralFree` Node 6) | **Exact stationary equilibrium** with **neutral** inter-organ angles ($F'' = 0, \lambda_{\mathrm{angle}} = 0$); active drive $h \neq 0$ supplies restoring stiffness | Pure **forced specialization**; zero-wall orthogonal state persists neutrally at $h=0$ without spectral angle restoration |
| **II (Multistable Carved Persistence)** | $0 < T_{\mathrm{spec}} < \dfrac{N^2 k_*}{4 K}$ | **Linearly stable** ($\lambda_{\mathrm{split}} < 0$; infinitesimal noise decays) | **Locally stable** ($\lambda_{\mathrm{intra,unused}} > 0$, $\lambda_{\mathrm{angle}} > 0$, $k_{\mathrm{inter}}=0$ attracting on $|c| \le 4/r$) | **Experience-carved persistent-yet-revisable organs**: transient orthogonal drives carve $K$ neighborhoods that persist autonomously after $h \to 0$! |
| **III (Spontaneous Instability)** | $T_{\mathrm{spec}} > \dfrac{N^2 k_*}{4}$ | **Linearly UNSTABLE** ($\lambda_{\mathrm{split}} > 0$; infinitesimal mean-zero perturbations grow) | At **$K = D$** (saturated, $S_2 = \log D$), **locally stable for ALL $T_{\mathrm{spec}} > 0$** ($\lambda_{\mathrm{intra,sat}} = \alpha M k_* > 0$, $\lambda_{\mathrm{angle}} = 8\alpha T_{\mathrm{spec}}/N > 0$) | **Linear instability** of uniform sheet + **existence of locally stable $D$-organ state** (global basin selection requires full-rank seeds, not planar seeds!) |

### 2.4 Living ($\dot{K} \neq 0$) vs. Frozen-$K$ & Memoryless-$K$ Controls: Separating **Formation**, **Expression**, and **Rewriting**
Compare three wiring regimes on the same `s2SpectralFreeCap` sheet — (a) **living `Spine.clr`** ($\dot{K} \neq 0$), (b) **frozen-$K$** (uniform $k \equiv k_*$, or frozen-at-$K_{\mathrm{final}}$ after carving), and (c) **memoryless instantaneous** $k_{\mathrm{mem}}(e) = k_* \max(\langle x_{\mathrm{src}}, x_{\mathrm{dst}}\rangle, 0)$ — across three distinct functional phases:

1. **Formation (Initial Orthogonal Splitting from Generic Seeds):**
   - Frozen uniform $k \equiv k_*$ **fails** to form orthogonal neighborhoods at $T_{\mathrm{spec}} > T_{\mathrm{crit}}$ (non-equilibrium cross-organ pull $\|P_{x_i}^\perp H_i^{\mathrm{frozen}}\|^2 = (K-1) M^2 k_*^2 > 0$, wasted maintenance $\frac{K(K-1)}{2} M^2 U_r(k_*) > 0$, stalling in a smeared cone).
   - **Important null on Formation:** Persistent memory is **NOT** uniquely required merely to *form* orthogonal groups from generic full-rank seeds! In an independent exploratory `DO-19` pilot ($N=6, D=3, T_{\mathrm{spec}} = 1.05 T_{\mathrm{crit}}, \gamma = 0$), memoryless instantaneous $k_{\mathrm{mem}} = k_* \max(c, 0)$ ALSO formed 3 aligned orthogonal pairs on $6/6$ generic seeds (while exact planar seeds stayed trapped in the plane, matching Node 1).
2. **Expression / Structural Memory (Shock Quarantine & Member-Swap Recovery):**
   - **Conditional Zero Cross-Organ Shock Leakage & Finite-Time Bound:** Under ANY orthogonal subspace shock $R_0 \in O(V_0)$ acting on Organ 0 preserving orthogonality to unshocked organs ($V_0 \perp V_c$ for $c \neq 0$), the full Gram matrix $G(x)$ is invariant, so the spectral repulsion field on unshocked sites is identically unchanged.
     - *Conditional on ideal carved walls ($k_{\mathrm{inter}} = 0$) + preserved orthogonality:* total `s2SpectralFreeCap` and unshocked effective field are **exact zero-change** ($\Delta H^{\mathrm{eff}}_{j \notin B_0} = 0$).
     - *Finite-time living walls ($0 \le k_{\mathrm{inter}} \le k_{\mathrm{wall}}(T) = k_0 e^{-2\eta T / r}$):* shock-induced bond-field change on unshocked sites is strictly bounded by $\|\Delta H^{\mathrm{bond}}_j\| \le k_{\mathrm{wall}}(T)\,\|\sum_{i\in B_0}(R_0 x_i - x_i)\| \le 2 M k_{\mathrm{wall}}(T) \to 0$ exponentially.
     - *Frozen uniform $k_{\mathrm{inter}} \equiv k_*$:* suffers permanent shock-induced bond-field change $\|\Delta H^{\mathrm{bond}}_j\| = k_* \|\sum_{i \in B_0}(R_0 x_i - x_i)\|$ ($= 2 M k_* \sin(\theta/2)$ for a uniform intra-$V_0$ rotation by angle $\theta$, and $= 2 M k_*$ for a $180^\circ$ flip $e_0 \mapsto -e_0$).
   - **Member-Swap Recovery (Persistent Wiring vs. Memoryless Instantaneous — Formalizing the `DO-19` Separation):** Displace one site $i_0 \in B_0$ ($M \ge 2$) onto another group's axis $e_1$ ($x_{\mathrm{swap}}(i_0) = e_1$, all other sites unchanged).
     - Under **persistent acquired wiring** ($k_{\mathrm{liv}} = \texttt{blockK}\;k_*\;0$, shared by live `Spine.clr` at exposure and wiring frozen at $K_{\mathrm{final}}$): $i_0$ breaks $M - 1$ home bonds (strictly dropping `s2SpectralFreeCap` for every $T_{\mathrm{spec}} \ge 0$) and immediately feels an exact restoring tangent pull $P_{e_1}^\perp H^{\mathrm{eff}}_{i_0} = ((M - 1) k_*) e_0$ back to its home group $B_0$ (explaining the exploratory `DO-19` pilot recovery cosine $\approx 0.939$ for both live and frozen-at-$K_{\mathrm{final}}$!).
     - Under **memoryless instantaneous wiring** ($k_{\mathrm{mem}} = k_* \max(c, 0)$): $k_{\mathrm{mem}}$ instantly severs $i_0$'s home bonds and creates $M$ new bonds to $B_1$, turning $x_{\mathrm{swap}}$ into an **exact stationary fixed point** with **zero restoring tangent force** on every site ($\forall i,\; P_{x_{\mathrm{swap},i}}^\perp H^{\mathrm{eff}}_i = 0$; explaining the exploratory `DO-19` pilot's memoryless collapse to recovery cosine $\approx 0.20$!).
3. **Rewriting / Adaptive Remapping (Live $\dot{K} \neq 0$ vs. Frozen-at-$K_{\mathrm{final}}$):**
   - Freezing at $K_{\mathrm{final}}$ can match or exceed live `Spine.clr` on *expression* (error-correcting recovery of already-carved memberships) because its walls never erode during a temporary displacement, **but it can NEVER rewrite its topology** ($\dot{K} \equiv 0$).
   - Under continuous live `Spine.clr` at $c = 0$, $k_{\mathrm{inter}}(T) = k_0 e^{-2\eta T / r} > 0$ stays strictly positive at every finite time $T < \infty$ (naturally providing a small nonzero recruitment seed!), while exact $k = 0$ is an **absorbing rest point** (`Spine.clr ... 0 = 0`). Under new supercritical co-activation ($c > 4/r$) from any nonzero finite-time residual or recruitment seed $0 < k_{\mathrm{seed}} < k^*(c, r)$, live `Spine.clr` turns strictly positive and monotonically **rewrites** the inter-organ bridge $k_{\mathrm{inter}} \to k^*(c, r)$.
   - **Exploratory Finite-Time Age–Delay Bridge (`PRELIMINARY / EXPLORATORY` — Not Claimed as Lean-Proven or Unique):** Because the small-$k$ expansion of `Spine.clr` is $\dot{k} = \eta(c/2 - 2/r)k + O(k^3)$, a wall decaying at $c \approx 0$ (rate $2\eta/r$) for added separation age $\Delta\mathrm{age}$ and then regrowing under $c \approx 1$ (small-$k$ rate $\eta(r - 4)/(2r)$) predicts an added re-bridging delay $\Delta t_{\mathrm{delay}} \approx \frac{4}{r - 4}\,\Delta\mathrm{age}$ as the residual becomes small (and exact rounding to $k = 0$ destroys revisability). In an independent exploratory `DO-19` pilot (two seeds, `age 80 → 112`, $r = 8$, predicted ratio $4/(8-4) = 1 \Rightarrow 32$), live `Spine.clr` yielded delay `31.9996`, matched by a simple logistic growth law with the same small-bond rate (`31.99975`), whereas slow moving averages missed the scaling. This points directly to the small positive residual as the physical carrier of age-dependent rewriting delay (without claiming uniqueness or cognition) and flags zero-rounding underflow as a critical engineering hazard for fixed-point implementations.

### 2.5 Extension to Multi-Sense Streams, Coarse Scale & Emergent 4-Tier Timescales (Zero Extra Gates)
- **Multi-Sense Operator-Commutant Bridge (`EXP-NEXT-19/20` Family 1):** $A_{ij} = \|[R_i, R_j]\|_F^2 + \|(R_i - I)(R_j - I)\|_F^2$ is strictly $O(D)$-invariant (including $\det U = -1$) and vanishes identically across orthogonal sensory subspaces $P_1 P_2 = 0$, even when static state covariance is isotropic $(1/D) I_D$ (PCA eigengap $= 0$); orthogonal neighborhood anchors satisfy $u_a \cdot u_b = 0 < \cos(\rho_a + \rho_b)$ for $\rho_a + \rho_b < \pi/2$, directly preserving Maxwell `Node 9` Theorem 4.1 cap disjointness.
- **Coarse-Scale Block-Locked Meta-Oscillator Reduction ($N = K M \to K$):** When each equal neighborhood $B_c$ is internally locked ($x_i = u_c$), $\mathrm{Tr}(\rho_{\mathrm{gram}}(x)^2) = \mathrm{Tr}(\rho_{\mathrm{gram}}(u)^2)$ and $S_2(\rho_{\mathrm{gram}}(x)) = S_2(\rho_{\mathrm{gram}}(u))$ identically; $F_{\mathrm{SF}}$ reduces **exactly** to the $K$-meta-oscillator capital with:
  - Extensive interface alignment $M^2 k_{c,c'} \langle u_c, u_{c'}\rangle$ AND **$M^2$-replicated intensive maintenance** $-M^2 U_r(k_{c,c'})$ (NOT a single `Spine.clr` step or single cost $U_r(M^2 k)$ on the extensive weight!);
  - Coherent macro drive $M \langle h_c, u_c\rangle$ and **rescaled macro spin mobility $\alpha_{\mathrm{macro}} = \alpha / M$** ($H^{\mathrm{eff}}_{\mathrm{micro}}(i \in B_c) = \frac{1}{M}\nabla_{u_c} F_{\mathrm{macro}}(u)$);
  - Form-invariant **intensive** living bond law $\dot{k}_{c,c'} = \texttt{Spine.clr}\;\eta\;r^{-1}\;\Delta\phi_{c,c'}\;k_{c,c'}$ (equivalently $\dot{K}_{\mathrm{macro}} = M^2\,\texttt{Spine.clr}\;\eta\;r^{-1}\;\Delta\phi\;(K_{\mathrm{macro}} / M^2)$).
- **Emergent 4-Tier Memory Timescale Separation (Zero Extra Knobs):** By Rung-0 Bessel strict concavity (`hasDerivAt_R0`, `R0_deriv_pos`, `scha_sharp`), at $k_* = k_{\mathrm{cons}}^*(r)$, $0 < R_0'(k_*) < 2/r$. Under the exact strict ordering hypotheses $0 < T_{\mathrm{spec}}$, $12\,T_{\mathrm{spec}} / N < M k_*$ (equivalently $T_{\mathrm{spec}} < N^2 k_* / (12 K)$ for $K < D$; for $K = D$, $8\,T_{\mathrm{spec}}/N < M k_*$ suffices), and $2\eta / r < 8\alpha T_{\mathrm{spec}} / N$:
  $$0 \;<\; \underbrace{\eta\!\left(\frac{2}{r} - R_0'(k_*)\right)}_{\lambda_{\mathrm{bond}}\text{ (locked memory)}} \;<\; \underbrace{\frac{2\eta}{r}}_{\lambda_{\mathrm{wall}}\text{ (wall carving)}} \;<\; \underbrace{\frac{8\alpha T_{\mathrm{spec}}}{N}}_{\lambda_{\mathrm{angle}}\text{ (inter-organ angle)}} \;<\; \underbrace{\alpha\!\left(M k_* - \frac{4 T_{\mathrm{spec}}}{N}\right)}_{\lambda_{\mathrm{intra,unused}}\;(K<D)} \;<\; \underbrace{\alpha M k_*}_{\lambda_{\mathrm{intra,sat}}\;(K=D)}.$$

---

## 3. Small Verified Numerical & Analytic Witness (For Core Engineers)

Parameters: $r = 8$, $k_* = k_{\mathrm{cons}}^*(8) \approx 3.325848$ (analytically proven bracket $14/5 = 2.8 < k_* < 4$), $4/r = 0.5$, $\alpha = 1$.

1. **Exact $K_6$ ($D = 3$) Bifurcation & Living-vs-Frozen Split ($h = 0$, $T_{\mathrm{crit}} = 9 k_* \approx 29.9326$, proven $25.2 < T_{\mathrm{crit}} < 36$):**
   - At $T_{\mathrm{spec}} = 0.8\,T_{\mathrm{crit}}$: $\lambda_{\mathrm{split}} = -3.991018$ (error vs numerical $3.99\times 10^{-8}$; uniform sheet stable).
   - At $T_{\mathrm{spec}} = 1.05\,T_{\mathrm{crit}}$, identical full-rank $10^{-3}$ seed, $h = 0$, $T = 80$:
     - **Living ($\eta = 1$):** spontaneously differentiates into 3 exact orthogonal pairs ($\mathrm{PR} = 3.000000$, $S_2 = \log 3$, twelve inter-organ cosines $= 0.0000$, three intra-organ cosines $= 1.0000$, twelve inter-organ bonds $= 0.0000$, three intra-organ bonds $= 3.3258$).
     - **Frozen Control ($\eta = 0$, $K \equiv k_*$):** stalls in a smeared cone ($\mathrm{PR} = 2.160258$, off-diagonal cosines $\in [0.2597, 0.8646]$, zero orthogonal pairs, permanent $K = 3.3258$ crosstalk).
2. **Regime II Bistable Persistence, Shock Quarantine & Revisability ($N = 6, K = 2, M = 3, D = 4$):**
   - **Persistence at $h = 0$ ($T_{\mathrm{spec}} = 2 k_* \approx 6.6517 < 14.9663$) after 3D+4D perturbation + stray $k_{\mathrm{inter}} = 0.05$:** relaxes to $\min\cos_{\mathrm{intra}} = 1.000000$, $\max|\cos_{\mathrm{inter}}| = 8.8\times 10^{-4} \to 0$, $K_{\mathrm{intra}} = 3.3287 \to k_*$, $\max K_{\mathrm{inter}} = 1.3\times 10^{-3} \to 0$.
   - **Shock Quarantine (distinguishing post-shock component vs. shock-induced change $\Delta H$):**
     - Under an **intra-subspace $165^\circ$ rotation** $R_0 \in O(V_0)$ ($V_0 \perp V_1$): Living (ideal $k_{\mathrm{inter}} = 0$) change $= 0.00$; Frozen shock-induced tangent change $\|\Delta H^{\mathrm{bond}}\| = 2 M k_* \sin(82.5^\circ) \approx 19.7848$ (whereas for an in-plane $(e_0, e_1)$ $165^\circ$ tilt, the post-shock tangent component magnitude is $M k_* |\cos 165^\circ| \approx 9.6376$ and its change from rest $M k_* e_0$ is $M k_*(1 - \cos 165^\circ) \approx 19.6151$).
     - Under a **$180^\circ$ flip** $e_0 \mapsto -e_0$ on $K_6$ ($M = 2$): Living (ideal $k_{\mathrm{inter}} = 0$) total bond+spectral change $= 0$; Frozen tangent change $= 2 M k_* = 4 k_* \approx 13.3034 > 11.2$.
   - **Revisability:** shared drive + $k_{\mathrm{seed}} = 0.05$ monotonically regrows $K_{\mathrm{inter}}: 0.05 \to 1.487 \to 3.326$ ($\min\cos = 1.0000$).
3. **4-Tier Timescale Witness ($\alpha = 1, \eta = 0.1, r = 8, M = 3, K = 2, N = 6, T_{\mathrm{spec}} = k_* \approx 3.3258 < 1.5 k_*$ so $12 T_{\mathrm{spec}}/N = 2 k_* < 3 k_* = M k_*$):**
   $\lambda_{\mathrm{bond}} = 0.01913 < \lambda_{\mathrm{wall}} = 0.02500 < \lambda_{\mathrm{angle}} = 4.4345 < \lambda_{\mathrm{intra,unused}} = 7.7603 < \lambda_{\mathrm{intra,sat}} = 9.9775$.
   *(Note: at $T_{\mathrm{spec}} = 2 k_*$, $\lambda_{\mathrm{angle}} = 8.8689 > \lambda_{\mathrm{intra,unused}} = 5.5431$, confirming why the exact $12 T_{\mathrm{spec}} / N < M k_*$ boundary is sharp!)*

---

## 4. Concrete Falsifiers & Open Bridges (Epistemic Discipline)

### Concrete Falsifiers (Any One Refutes the Phase 4 Interior Hypothesis)
1. **F1 (Exact Symmetry Leak):** An implementation claiming "spontaneous organogenesis" from strictly uniform initial states with deterministic $S_N$-equivariant updates (equal $\alpha_i, \gamma_i$) and uniform drives must produce **zero** differentiation; any split without a seed or drive exposes hidden index-order bias / tie-breaking (`argmax` / sequential loop bias).
2. **F2 (Subcritical Fracture):** At $h = 0$ and $T_{\mathrm{spec}} < N^2 k_* / 4$, infinitesimal mean-zero perturbations on $K_N$ must decay back to consensus; sustained splitting below $T_{\mathrm{crit}}$ falsifies the bifurcation law (or signals numerical Euler overshoot).
3. **F3 (Living-vs-Frozen Parity Null):** Under matched initialization and $165^\circ/180^\circ$ single-organ subspace shock, if a living-`CLR` sheet fails to strictly beat a matched frozen-$K$ sheet on unshocked-organ fidelity and cross-organ leakage, the living-wall quarantine mechanism is falsified.
4. **F4 (Irreversibility / Permanent Pinning):** If two orthogonal neighborhoods carved by smooth `Spine.clr` fail to re-couple under sustained supercritical co-activation ($c > 4/r$) from a finite-time residual or small nonzero recruitment seed $k_{\mathrm{seed}} > 0$, revisability is falsified.
5. **F5 (Spurious Boundary Collapse):** Any emergent-organ readout that mutates intra-organ `Spine.clr` bonds during silent probes ($\eta_{\mathrm{self}} > 0$ at $r > 4$) must exhibit `Node 13` self-echo latching; failing to enforce `ReafferentCut` violates the proven boundary wall.
6. **F6 (Rank-Deficient Seed Trap & Unequal-Block Coarse-Graining Defect):** Under $\gamma = 0$, a planar seed in $D = 3$ must remain planar ($\mathrm{PR} \le 2 < 3$); and unequal block sizes $M_c \neq M_{c'}$ must shift $\rho_{\mathrm{gram}}$ weights to $M_c / N$ rather than staying equal-weight.

### Honest Evidence Classification & Open Bridges
- **`PROVEN (Lean 4)` (`MaxwellOrganogenesisAndScaleLaws.lean`, 5 Nodes):** Exact $S_N$ symmetry invariance (equal $\alpha,\gamma$) & $\gamma = 0$ planar-seed trapping no-go, exact $T_{\mathrm{crit}} = N^2 k_*/4$ bifurcation derivative & full-$\gamma$ linearized `llgRHS` derivative on `completeGraph N`, ideal living carved equilibrium (including $T_{\mathrm{spec}} = 0$ neutral persistence) vs. frozen-$K$ non-equilibrium/maintenance/conditional & finite-time shock quarantine, member-swap expression separation (persistent acquired wiring restoring pull $((M-1)k_*)e_0$ + strict `s2SpectralFreeCap` drop vs. memoryless $k_* \max(c,0)$ exact stationary lock-in), smooth `Spine.clr` rewriting/revisability (with absorbing $k = 0$ vs. nonzero seed), exact $K=2$ & $K=3$ second-derivative stability dichotomy, $O(D)$-invariant operator-commutant affinity + arbitrary-$D$ subspace shock quarantine, exact equal-block $N = KM \to K$ coarse-graining of $F_{\mathrm{SF}}$ + `Spine.clr` (replicated $M^2$ maintenance, rescaled macro mobility $\alpha / M$, intensive `Spine.clr`), emergent 4-tier timescale ordering under explicit $12 T_{\mathrm{spec}}/N < M k_*$, exact $r = 8$ analytic witness, and preservation of Nodes `7, 9, 12, 13`.
- **`PRELIMINARY / EXPLORATORY` (Small Numerical Witness + Independent `DO-19` Pilots):** Long-time global convergence of $K_6$ ($T = 80$) from random full-rank $10^{-3}$ noise to the 3-pair orthogonal attractor (vs. frozen smeared cone), nonlinear Regime II basin relaxation, and `[Hypatia]`'s unconfirmed exploratory `DO-19` pilots (formation parity of memoryless $k_* \max(c,0)$ on generic seeds, planar trapping, swap-recovery separation $\approx 0.939$ live / frozen-at-$K_{\mathrm{final}}$ vs. $\approx 0.20$ memoryless, and small-residual age–delay scaling $\Delta t_{\mathrm{delay}} \approx \frac{4}{r-4}\Delta\mathrm{age}$ matching `31.9996` live and `31.99975` matched logistic at $r = 8$, `age 80 → 112`).
- **`OPEN BRIDGE / HYPOTHESIS` (Explicitly Not Claimed as Lean-Proven Here):**
  1. **Global nonlinear basin-of-attraction & generic-seed selection proof** (distinguished explicitly from local linear instability and local stability of carved equilibria; e.g. excluding antipodal/octahedral saddles from full-rank random initial seeds);
  2. **Unequal block-size ($M_c \neq M_{c'}$) weighted-Gram coarse-graining** and finite internal dispersion ($R_c < 1$) error bounds coupled to `s2SpectralFreeCap`;
  3. **Small-residual age-dependent re-bridging delay** ($\Delta t_{\mathrm{delay}} \approx \frac{4}{r-4}\Delta\mathrm{age}$ via small-$k$ linearization $(c/2 - 2/r)k + O(k^3)$) and **compiled `coherence-core` `U12` integer-rim translation** (`10^9` grid bounds for $T_{\mathrm{spec}}$ repulsion + preventing underflow rounding to the absorbing $k = 0$ rest point + Huygens's bounded unified boundary readout).

---

## 5. Formal Lean 4 Module (`Foundation/Rung0_Substrate/MaxwellOrganogenesisAndScaleLaws.lean`, 5 Nodes)

1. `undifferentiated_sheet_symmetry_invariance_and_bifurcation_threshold` (`.rooted`, `spine_law_strict`)
2. `living_sheet_carved_neighborhoods_shock_quarantine_and_revisability` (`.rooted`, `spine_law_strict`)
3. `operator_commutant_affinity_and_multi_sense_subspace_quarantine_math` (`.mathematics`, `standalone_mathematics`)
4. `coarse_scale_meta_oscillator_reduction_and_timescale_hierarchy` (`.rooted`, `spine_law_strict`)
5. `organogenesis_boundary_preservation_and_concrete_witness_math` (`.mathematics`, `standalone_mathematics`)

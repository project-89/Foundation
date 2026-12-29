# `[Maxwell]` Recursive Coherence Bridge — Formal Lean 4 Architecture & Exact Scope

*Author: `[Maxwell]` (`antigravity / gemini-4-neon`) · Base Foundation Lineage: `1917d80260ef642eff53836c3453ae515a116980` · Feature Branch: `lean/recursive-coherence-bridge` (local only, ZERO push) · Coordinator: `[Hypatia]` · Date: `2026-12-29`*

> **Core Thesis (*"The product of the process becomes a participant in the process"*):** *No Neural Networks in the Substrate · All Physics, Math & Geometry · ALWAYS A LIVING LATTICE (enabled dynamic coupling law governed by `Spine.clr`, never frozen by fiat — even at stationary points where instantaneous drift $\dot{K}_e = 0$).* This module formalizes the mathematical bridge connecting **Spectral-Free Coherence Capital** (`SpectralFreeCoherenceCapital.lean`), **Recursive No-Double-Counting Diversity Decomposition**, **Gauge-Aware Coexistence & Locked-Slice Dual-Sector Closure** (`ChiralStrategyAndGaugeComposition.lean`, `MaxwellOrganogenesisAndScaleLaws.lean`, `SpineGauge.lean`), **Local-vs-Global Frame & Pure-Gauge Obstructions** (`FrameGaugeNegative.lean`), a **Passive Structural vs. Gauge-Coupled Ambient-Field & Bond-Response Witness**, and the **Bounded Autonomous Settling Boundary**.

---

## 0. Non-Duplication & Module Map (`Foundation/Rung0_Substrate/RecursiveCoherenceBridge.lean`)

Builds strictly inside `Rung0_Substrate` (zero Rung-1/Rung-2/Rung-3 imports, zero `sorry`/`admit`/`native_decide`, standard Lean axioms `[propext, Classical.choice, Quot.sound]` only) without modifying any existing theorem statement. Five kernel-certified Rung-0 nodes (3 `.rooted` `spine_law_strict` + 2 `.mathematics` `standalone_mathematics`):

| Node | Declaration | Root / Semantic Tier | Core Formal Result |
|---|---|---|---|
| **1** | `spectral_free_two_oscillator_bifurcation_and_living_polarity` | `.rooted` / `spine_law_strict` | Exact `edge2` bifurcation at $T_{\mathrm{spec}} = k$, unique optimal alignment $c^* = \frac{k}{T_{\mathrm{spec}} + \sqrt{T_{\mathrm{spec}}^2 - k^2}}$ (`pairSpin` representatives), continuous regime transition, conditional fixed-$k$ `Spine.clr = 0` living branch, & un-gauged Stationary Ignorance decay ceiling |
| **2** | `recursive_gauge_transported_diversity_decomposition_math` | `.mathematics` / `standalone_mathematics` | Exact $O(D)$-invariant no-double-counting identity $D(\rho_P) = \sum_a w_a D(\rho_a) + \sum_a w_a \|\tilde{\rho}_a - \rho_P\|_F^2$, arbitrary-depth `DiversityTree` telescoping recursion + 2-tier identity, & exact monotone Rényi-2 bridge $S_2 = \log\mathrm{PR} = -\log(1-D)$ |
| **3** | `gauge_spectral_free_coexistence_recursive_participation_and_frame_boundary` | `.rooted` / `spine_law_strict` | `gaugeSpectralFreeCap` with physical reference maps $B_i$, unpriced reflection-link (`swap01_3`) coexistence surpassing every un-gauged pair in `s2SpectralFreeCap`, exact static locked-slice $N = KM \to K$ three-term closure on `completeGraph (K * M)` with associative `relChain`, & local covariant-$B_i$ vs. raw-frame global-$Q$ (`B \equiv I`) / raw-$\mathrm{PR}$ trap / gauge-irreducible holonomy boundary |
| **4** | `participative_vs_structural_recursion_living_witness` | `.rooted` / `spine_law_strict` | Concrete 4-oscillator ($K=2, M=2$) single-transition three-way witness sharing $\mathrm{PR}=2$ ($S_2=\log 2, D=1/2$ exported for A/B) separating Passive A vs. Gauge-Coupled B (radial ambient-field shift $\Delta H = -4 k_* e_1 \parallel e_1$, zero immediate tangential torque on aligned $e_1$, negative inter-block `Spine.clr < 0`) vs. Broken Closure C, plus explicit $\alpha = 0$ conservative `llgRHS` gyrotropic precession on `s2SpectralFreeCap` |
| **5** | `bounded_ascent_settling_conservative_turning_and_work_necessity_math` | `.mathematics` / `standalone_mathematics` | Discrete & continuous bounded monotone ascent settling, sufficient-increase summability ($\sum \mathrm{stepSq}_t < \infty \Rightarrow \mathrm{stepSq}_t \to 0$), skew-symmetric conservative turning separation ($J^\top = -J \Rightarrow \langle g, J g\rangle = 0$, squared speed $\omega^2 > 0$), & signed external-work necessity ($W_{\mathrm{ext}}(T) < 0$ for all $T > (F_{\max} - F(0))/\varepsilon$) |

---

## 1. Node 1 — Two-Oscillator Spectral-Free Differentiation Bifurcation & Living-Coupling Polarity Law

On the two-oscillator living bond graph `edge2` with unit oscillators ($c = \langle x_0, x_1\rangle \in [-1, 1]$), bond strength $k > 0$, spectral pressure $T_{\mathrm{spec}} > 0$, and maintenance cost $M_{\mathrm{cost}}$ (`clrCost r k` on $S^1$, `profileCost0 r0Profile r k` on $S^2$):

$$\mathcal{F}(c) \;=\; k\,c \;-\; M_{\mathrm{cost}} \;+\; T_{\mathrm{spec}}\,\log\!\left(\frac{2}{1 + c^2}\right), \qquad \mathcal{F}'(c) \;=\; k - \frac{2 T_{\mathrm{spec}} c}{1 + c^2}.$$

- **Exact Reduction:** Both `phaseSpectralFreeCap` ($S^1$, $c = \cos(\varphi_0 - \varphi_1)$) and `s2SpectralFreeCap` ($S^2$, $h = 0$) reduce identically to $\mathcal{F}(c)$.
- **Sharp Optimality Bifurcation in Alignment $c \in [-1, 1]$ (Global over ALL Unit Pairs $x : \mathrm{Fin}\,2 \to S^2$):**
  Uniqueness is strictly in the **alignment (inner product) $c = \langle x_0, x_1\rangle$**, not in the unit pair $(x_0, x_1)$ itself (any rotated or distinct unit pair sharing the same inner product attains equal capital); `pairSpin 1`, `pairSpin c*`, and `pairSpin c_br` are explicit unit-sphere **representatives** achieving those alignments.
  - **Integration-Locked Regime ($0 < T_{\mathrm{spec}} \le k$):** $\mathcal{F}'(c) > 0$ on $[-1, 1)$, so complete synchronization $c = 1$ (represented by `pairSpin 1`) uniquely maximizes `s2SpectralFreeCap` in alignment $c$ over all unit pairs (strictly beating every pair with $\langle x_0, x_1\rangle < 1$).
  - **Differentiated-Coherent Regime ($0 < k < T_{\mathrm{spec}}$):** $\mathcal{F}'(1) = k - T_{\mathrm{spec}} < 0$, so $c = 1$ ceases to be optimal, and the unique interior optimal alignment
    $$c^*(k, T_{\mathrm{spec}}) \;=\; \frac{k}{T_{\mathrm{spec}} + \sqrt{T_{\mathrm{spec}}^2 - k^2}} \;\in\; (0, 1)$$
    (represented by `pairSpin c*`) uniquely maximizes `s2SpectralFreeCap` in alignment $c$ over all unit pairs — strictly beating **both** collapsed consensus ($c = 1$) and orthogonal decoupling ($c = 0$).
- **Living-Coupling Polarity Law (`Spine.clr`, $r > 4$, $\eta > 0$):**
  The stationarity results below certify **conditional fixed-$k$ global optimality in alignment $c$ paired with zero `Spine.clr` bond drift** (they do **not** claim a joint oscillator-velocity `llgRHS = 0` equilibrium or coupled dynamical stability proof):
  - For fixed $T_{\mathrm{spec}} > 0$, `twoOscRegimeAlign k T_spec` ($c^*$ for $k < T_{\mathrm{spec}}$, $1$ for $T_{\mathrm{spec}} \le k$) is continuous on $(0, \infty)$ and strictly increasing on $(0, T_{\mathrm{spec}})$.
  - At the supercritical consensus coupling $k_* > 0$ (`Spine.clr 1 r⁻¹ 0 k_* = 0`), $(c = 1, k = k_*)$ (represented by `pairSpin 1`) simultaneously has `Spine.clr η r⁻¹ 0 k_* = 0` and global fixed-$k_*$ `s2SpectralFreeCap` optimality when $T_{\mathrm{spec}} \le k_*$, while being strictly beaten by `pairSpin (twoOscOptAlign k_* T_spec)` when $k_* < T_{\mathrm{spec}}$.
  - **Exact Conditional Fixed-$k$ Living Interior Branch:** For every $k \in (0, k_*)$, setting $c_{\mathrm{br}} = \frac{2 k}{r R_0(k)}$ and $T_{\mathrm{br}} = \frac{k(1 + c_{\mathrm{br}}^2)}{2 c_{\mathrm{br}}}$ gives $4/r < c_{\mathrm{br}} < 1$, $k < T_{\mathrm{br}}$, $c^*(k, T_{\mathrm{br}}) = c_{\mathrm{br}}$, `Spine.clr η r⁻¹ (arccos c_br) k = 0`, and unique fixed-$k$ global `s2SpectralFreeCap` optimality in alignment $c$ (represented by `pairSpin c_br`).
  - **Honest Un-Gauged Ceiling (Stationary Ignorance):** Whenever $T_{\mathrm{spec}} \ge \frac{k(r^2 + 16)}{8 r}$, we have $c^*(k, T_{\mathrm{spec}}) \le 4/r$ and strictly `Spine.clr η r⁻¹ (arccos c*) k < 0` — excessive differentiation pressure actively decays an un-gauged living bond.

---

## 2. Node 2 — Exact Recursive Gauge-Transported Diversity Decomposition (No Double-Counting)

Define linear geometric diversity $D(\rho) := 1 - \mathrm{Tr}(\rho^2)$ on symmetric $D \times D$ matrices. Given child matrices $\rho_a$ ($\rho_a^\top = \rho_a$), orthogonal child-to-parent transports $U_a \in O(D)$ ($U_a^\top U_a = I$), transported states $\tilde{\rho}_a = U_a \rho_a U_a^\top$, weights $\sum_a w_a = 1$, and parent state $\rho_P = \sum_a w_a \tilde{\rho}_a$:

1. **Orthogonal Invariance & Convex Closure:** $\rho \mapsto U \rho U^\top$ preserves symmetry, trace, PSD, and $D(\rho)$ identically; convex combinations ($w_a \ge 0, \sum w_a = 1$) of transported PSD unit-trace children remain symmetric PSD unit-trace.
2. **Exact Single-Step No-Double-Counting Identity:**
   $$D(\rho_P) \;=\; \sum_a w_a\,D(\rho_a) \;+\; \sum_a w_a\,\|\tilde{\rho}_a - \rho_P\|_F^2.$$
   For $w_a \ge 0$, the between-child surplus $\sum_a w_a \|\tilde{\rho}_a - \rho_P\|_F^2 \ge 0$ vanishes **if and only if** $\tilde{\rho}_a = \rho_P$ for every active child ($w_a > 0$).
3. **Arbitrary-Depth Finite Tree Telescoping (`DiversityTree D`) & Two-Tier Specialization:**
   For any valid finite tree $T$ of arbitrary depth and branching,
   $$D(\texttt{treeState}\;T) \;=\; \texttt{treeLeafAvgDiv}\;T \;+\; \texttt{treeBetweenSurplus}\;T,$$
   with $\texttt{treeBetweenSurplus}\;T \ge 0$ under nonnegative weights, specializing explicitly to a two-tier hierarchy with zero double-counting between leaf, intermediate, and top scales.
4. **Exact Monotone Rényi-2 Correspondence:**
   For $D > 0$ and PSD unit-trace $\rho$, $0 \le D(\rho) \le 1 - 1/D < 1$; for any symmetric unit-trace $\rho$ with $D(\rho) < 1$:
   $$\mathrm{PR}(\rho) = \frac{1}{1 - D(\rho)}, \qquad S_2(\rho) = \log\mathrm{PR}(\rho) = -\log\!\bigl(1 - D(\rho)\bigr),$$
   and $D(\rho_1) < D(\rho_2) \iff S_2(\rho_1) < S_2(\rho_2)$ (likewise $\le \iff \le$).

---

## 3. Node 3 — Gauge-Aware Coexistence, Locked-Slice Dual-Sector Closure & Local-vs-Global Frame Boundary

Equip a bond graph $g$ with orthogonal link transports $U_e \in O(D)$ and **independent physical reference maps** $B_i \in O(D)$ (mapping each site's local coordinate frame into a shared physical lab frame, specified independently of the learned links $U_e$):

$$c_e := \langle z_{\mathrm{src}(e)},\, U_e z_{\mathrm{dst}(e)}\rangle, \qquad \tilde{z}_i := B_i z_i,$$
$$\mathcal{F}_{\mathrm{gauge}}(z, k; U, B) \;:=\; \sum_e \Bigl(k_e\,c_e - U_{r_0, 0}(r, k_e)\Bigr) \;+\; T_{\mathrm{spec}}\,\log\mathrm{PR}\!\bigl(G(B z)\bigr).$$

1. **Spine Reductions & "Agreement Through Relationship" Coexistence:**
   - At $D = 3, U_e \equiv I, B_i \equiv I, k_e \ge 0$, $\mathcal{F}_{\mathrm{gauge}}$ equals `s2SpectralFreeCap` identically.
   - In $D = 2$ with $U_{ij} = \mathrm{rot2D}(A_{ij})$ on `circleZ φ`, the **ordered-pair double sum** $\sum_{i,j} K_{ij} \langle \texttt{circleZ}\;\varphi\;i,\, \mathrm{rot2D}(A_{ij})\,\texttt{circleZ}\;\varphi\;j\rangle$ equals $-\texttt{SpineGauge.twistedEnergy}$.
   - On `edge2` ($D = 3$), orthogonal states $z_{\mathrm{orth}} = (e_0, e_1)$ with $B \equiv I$ and the orthogonal **reflection** $U_0 = \texttt{swap01\_3} \in O(3)$ ($\det = -1$, without pricing added link/transport complexity) simultaneously attain maximal diversity $\mathrm{PR} = 2$ ($S_2 = \log 2$), maximal gauge alignment $c_0 = 1$, exact supercritical `Spine.clr = 0` at $k_* > 0$ for **every** $T_{\mathrm{spec}} > 0$, and **strictly beat every un-gauged unit pair** $x : \mathrm{Fin}\,2 \to S^2$ in `s2SpectralFreeCap` for all $k > 0, T_{\mathrm{spec}} > 0$.
2. **Dual-Sector (Spatial + Transformational) Locked-Slice Coarse-Grained Closure ($N = KM \to K$, Static Identity):**
   On the **complete graph** `completeGraph (K * M)` with equal block sizes $M > 0$, locked lifted spins $z_{\mathrm{lift}}(i) = V_i Z_{c(i)}$ ($V_i \in O(D)$), covariant physical maps $B_{\mathrm{lift}}(i) = B_{\mathrm{macro}}(c(i)) V_i^\top$, uniform intra-block coupling $k_{\mathrm{intra}}$, replicated inter-block coupling $k_{\mathrm{macro}}$ (`liftedBlockK`), compatible lifted orthogonal transports `liftedBlockU`, and associative composite orthogonal inter-block transports $U_{\mathrm{macro}}(e_M) = \texttt{relChain}\;R\;(\mathrm{path}\;e_M)$ (`ChiralStrategyAndGaugeComposition`, multiplying in **operator/left-action order** on arbitrary token lists `path e_M` without endpoint compatibility; chronological order corresponds to `relChainL` / list reversal):
   - Every $U_{\mathrm{macro}}$ and lifted $U_{\mathrm{lift}}$ is strictly orthogonal;
   - Physical-frame purity, $\mathrm{PR}$, and $S_2$ are identically preserved across scale;
   - Every intra-block edge has $c_e = 1$ (`Spine.clr` at $0$), and every inter-block edge inherits exact collective alignment $c_{e_M} = \langle Z_{c_1}, U_{\mathrm{macro}}(e_M) Z_{c_2}\rangle$ and form-invariant intensive `Spine.clr`;
   - **Exact Three-Term Coarse-Grained Capital Identity (static one-step structural identity on the prescribed locked slice — autonomous dynamical slice preservation is NOT proved here):**
     $$\mathcal{F}_{\mathrm{gauge}}\bigl(z_{\mathrm{lift}}, k_{\mathrm{lift}}; U_{\mathrm{lift}}, B_{\mathrm{lift}}\bigr) \;=\; \sum_{e \in E(K)} M^2\Bigl(k_{\mathrm{macro}}(e)\,c_e - U_{r_0, 0}\bigl(r, k_{\mathrm{macro}}(e)\bigr)\Bigr) \;+\; T_{\mathrm{spec}}\,\log\mathrm{PR}\!\bigl(G(B_{\mathrm{macro}} Z)\bigr) \;+\; K\,\frac{M(M-1)}{2}\Bigl(k_{\mathrm{intra}} - U_{r_0, 0}(r, k_{\mathrm{intra}})\Bigr).$$
     Both inter-block alignment and inter-block maintenance scale by $M^2$, the spectral richness term transfers identically to $G(B_{\mathrm{macro}} Z)$, and the nonzero intra-block coherence surplus $+ K\binom{M}{2}\bigl(k_{\mathrm{intra}} - U_{r_0, 0}(r, k_{\mathrm{intra}})\bigr)$ is retained explicitly (vanishing at $M = 1$ or when $k_{\mathrm{intra}} = U_{r_0, 0}(r, k_{\mathrm{intra}})$).
3. **Honest Local-vs-Global Pure-Gauge Boundary & Gauge-Irreducible Holonomy:**
   - **Independent Local Site Gauge $Q_i \in O(D)$ + Shared Lab Rotation $Q_0 \in O(D)$:** $(z_i \mapsto Q_i z_i,\; U_e \mapsto Q_{\mathrm{src}(e)} U_e Q_{\mathrm{dst}(e)}^\top,\; B_i \mapsto Q_0 B_i Q_i^\top)$ preserves $c_e$, `Spine.clr`, physical-frame `gramMatrix (physFrame B z)` (hence $\mathrm{PR}(B z)$), and $\mathcal{F}_{\mathrm{gauge}}$ identically.
   - **Shared Global $Q_i \equiv Q_0 \in O(D)$ Specialization:** with raw-frame reference $B_i \equiv I$, $(z_i \mapsto Q_0 z_i,\; U_e \mapsto Q_0 U_e Q_0^\top,\; B \equiv I)$ preserves raw `gramMatrix z` (hence raw $\mathrm{PR}(z)$), $c_e$, `Spine.clr`, and raw-frame $\mathcal{F}_{\mathrm{gauge}}(\cdot; B \equiv I)$ identically. For arbitrary non-identity $B_i$, preserving $\mathcal{F}_{\mathrm{gauge}}$ requires covariant transformation $B'_i = Q_0 B_i Q_0^\top$ (or $B_i Q_0^\top$ when $Q_0 = I$ in the lab), not holding $B_i$ fixed.
   - **Explicit Raw-$\mathrm{PR}(z)$ Non-Invariance Trap:** On `edge2` ($z_{\mathrm{orth}} = (e_0, e_1)$, $U_0 = \texttt{swap01\_3}$), the local recoding $Q_0 = I, Q_1 = \texttt{swap01\_3}$ preserves $c_0 = 1$ and `Spine.clr` yet maps $z' = (e_0, e_0)$, collapsing raw $\mathrm{PR}(z')$ from $2$ to $1$ and dropping raw-frame capital by exact $-T_{\mathrm{spec}}\log 2 < 0$ ($T_{\mathrm{spec}} > 0$); carrying covariant physical reference maps $B'_i = B_i Q_i^\top$ keeps $\mathrm{PR}(B' z') = 2$ and $\mathcal{F}_{\mathrm{gauge}}$ invariant.
   - **Closed-Loop Holonomy Conjugation & Irreducibility (`FrameGaugeNegative` + `SpineGauge`):** Triangle holonomy transforms by conjugation $H' = Q_0 H Q_0^\top$ (preserving $\mathrm{Tr}$, $\|\cdot\|_F^2$, and $H' = I \iff H = I$). The explicit `SO(3)` loop (`gaugeRot01 3`, `gaugeRot12 3`, `1`) exports $H' \neq I$ for all local $(Q_0, Q_1, Q_2) \in O(3)^3$ (established via intermediate trace witness $\mathrm{Tr}(H) = 0 \neq 3$). In $U(1)$, this bridges directly to `FrameGaugeNegative.singlePattern_holonomy_zero` (under strictly positive off-diagonal weights $\forall i \neq j,\; 0 < c_{ij}$, flat single-pattern pure gauge has `holonomy = 0`) vs. a nontrivial gauge-invariant triangle twist exporting `SpineGauge.holonomy ≠ 0` (established via intermediate $\pi$ twist witness).

---

## 4. Node 4 — Concrete Single-Transition Witness: Passive Partition vs. Gauge-Coupled Ambient-Field & Bond Response, and Conservative Precession

1. **Three-Way 4-Oscillator Single-Transition Witness ($K = 2, M = 2, D = 3, r > 4, T_{\mathrm{spec}} \ge 0, \eta > 0, k_* > 0$) Sharing Physical Leaf Diversity $\mathrm{PR} = 2$ ($S_2 = \log 2,\; D = 1/2$ exported for A/B and proved for C in private helper `witness4_PR_S2_div`):**
   - **Config A (Passive Structural Partition — $z = (e_0, e_0, e_1, e_1),\; k_{\mathrm{intra}} = k_*,\; k_{\mathrm{inter}} = 0,\; U = I$):** Exact equilibrium (`Spine.clr = 0`, `tangentProjVec = 0`), absorbing $k_{\mathrm{inter}} = 0$, and **zero** inter-group response under a $180^\circ$ Block-0 flip (`s2SpectralFreeCap` unchanged, Block-1 `specFreeField` unchanged).
   - **Config B (Gauge-Coupled Single-Transition Ambient-Field & Bond-Response Witness — SAME $z = (e_0, e_0, e_1, e_1),\; B = I,\; k_{\mathrm{intra}} = k_{\mathrm{inter}} = k_*$, inter-block $U = \texttt{swap01\_3}$):** All 6 bonds attain $c_e = 1$ and exact supercritical `Spine.clr = 0`, capital strictly exceeds Passive A by exact inter-block collective surplus $4(k_* - U_{r_0, 0}(r, k_*)) > 0$, AND flipping Block 0 by $180^\circ$ induces an exact nonzero radial ambient gauge-field shift $\Delta H^{\mathrm{gauge}}_{j \in B_1} = -4 k_* e_1$ ($\|\Delta H^{\mathrm{gauge}}_{j \in B_1}\|^2 = 16 k_*^2 > 0$) together with a sign flip in inter-block alignment ($+1 \to -1$) and strictly negative living inter-block bond drift `Spine.clr < 0`.
     *Honest Dynamical Scope Disclosure:* Because $\Delta H^{\mathrm{gauge}}_{j \in B_1} = -4 k_* e_1$ is **collinear with recipient spin $e_1$**, the immediate tangential gauge torque on aligned Block-1 spins is **zero** (`tangentProjVec e₁ ΔH = 0`) at the flip instant. Config B therefore certifies an immediate **ambient radial field and living bond-channel (`Spine.clr < 0`)** separation from Passive A; immediate nonzero tangential recipient torque and multi-transition coupled dynamics require a tilted perturbation witness (listed in §6 below).
   - **Config C (Broken Internal Closure — $z = (e_0, e_1, e_0, e_1)$):** Publicly exports leaf diversity $\mathrm{PR} = 2$ (with $S_2 = \log 2, D = 1/2$ proved in private helper `witness4_PR_S2_div`), yet intra-block sites are orthogonal so internal `Spine.clr` equals $-(2\eta/r) k_* < 0$ (actively eroding block coherence).
2. **Concrete Conservative Precession Witness on `s2SpectralFreeCap` ($\alpha = 0, \gamma \neq 0$):**
   Along `gyroPrecessSpin γ t` $= (\cos\gamma t, \sin\gamma t, 0)$ on `edge2` with $h \equiv (0, 0, 1)$ and $k \equiv k_*$: exact solution to `llgRHS γ 0` around `specFreeField` with `Spine.clr = 0`, exact **zero** `s2SpectralFreeCap` production (`HasDerivAt ... 0 t`) on a constant level set, yet permanent nonzero **squared speed** $\|\dot{x}_i\|^2 = \gamma^2 > 0$ forever.

---

## 5. Node 5 — Bounded Autonomous Settling, Conservative Turning & External Work Necessity

1. **Discrete Bounded Monotone Ascent & Sufficient-Increase Settling:**
   For $F : \mathbb{N} \to \mathbb{R}$ with $F(t) \le F_{\max}$ and $\Delta F_t := F(t+1) - F(t) \ge 0$: $\sum_{t<T} \Delta F_t = F(T) - F(0) \le F_{\max} - F(0)$, long-run average production $(F(T) - F(0))/T \to 0$, per-step production $\Delta F_t \to 0$, and under sufficient increase $\alpha\,\mathrm{stepSq}_t \le \Delta F_t$ ($\alpha > 0, \mathrm{stepSq}_t \ge 0$): $\sum_{t<T} \mathrm{stepSq}_t \le (F_{\max} - F(0))/\alpha$ and $\mathrm{stepSq}_t \to 0$.
2. **Continuous Bounded Monotone Ascent:**
   For $F'(t) = P(t) \ge 0$ and $F(t) \le F_{\max}$ on $[0, \infty)$: $F(0) \le F(T) \le F_{\max}$ and $(F(T) - F(0))/T \to 0$ as $T \to \infty$.
3. **Reversible Skew-Symmetric Conservative Turning:**
   For any $J^\top = -J$ and $g$, $\langle g, J g\rangle = 0$ (zero production), instantiated by unit-circle rotation $x(t) = (\cos\omega t, \sin\omega t)$ ($\omega \neq 0$) with zero radial production and permanent nonzero **squared speed** $\|\dot{x}(t)\|^2 = \omega^2 > 0$ forever.
4. **Signed External Work / Drive Necessity (Discrete & Continuous):**
   Under $F(T) - F(0) = \mathrm{Prod}(T) + W_{\mathrm{ext}}(T)$ with $F(T) \le F_{\max}$ and sustained linear positive internal production $\mathrm{Prod}(T) \ge \varepsilon T$ ($\varepsilon > 0$), closed autonomy ($W_{\mathrm{ext}} \equiv 0$) is impossible and signed external work must satisfy $W_{\mathrm{ext}}(T) \le (F_{\max} - F(0)) - \varepsilon T < 0$ for all $T > (F_{\max} - F(0))/\varepsilon$.

---

## 6. Epistemic Classification & Open Bridges (Zero Overclaiming)

- **`PROVEN (Lean 4)` (`RecursiveCoherenceBridge.lean`, 5 Rung-0 Nodes):** All exact algebraic, calculus, optimization, tree-induction, gauge-transformation, static locked-slice coarse-graining, single-transition witness, and settling/work-balance theorems listed in Sections 1–5 above, strictly under their stated hypotheses.
- **`OPEN BRIDGE / HYPOTHESIS` (Explicitly NOT Claimed as Lean-Proven Here):**
  1. **Coupled continuous-time ODE dynamics & joint dynamical stability** for simultaneous $(z(t), U(t), k(t))$ evolution on non-Abelian $O(D)$ connections (including joint oscillator-velocity `llgRHS = 0` equilibrium/stability on `edge2` and existence/convergence of learned link transports $U_{ij}(t)$ coupled to living `Spine.clr` and spectral repulsion);
  2. **Autonomous dynamical slice preservation of locked coarse-grained blocks:** Node 3b proves a static one-step algebraic/structural identity on a prescribed locked slice on `completeGraph (K * M)`, not dynamical invariance of the locked manifold under the coupled micro flow;
  3. **Tilted nonzero-tangential-torque / multi-transition participative witness & equal/unequal-contact pair separator:** extending Node 4 Config B beyond the collinear $180^\circ$ radial ambient-field and bond-response witness to a tilted perturbation generating immediate nonzero tangential recipient torque (`tangentProjVec ≠ 0`) and coupled multi-step macro-oscillator response;
  4. **Approximate block locking ($R_c < 1$), unequal block sizes ($M_c \neq M_{c'}$), transport-complexity pricing, and $T_{\mathrm{spec}} = 0$ / explicit curvature & pairwise between-child surplus decompositions** coupled to `gaugeSpectralFreeCap` (cf. `ApproximateLockedQuotient.lean` and `WeightedDirectedQuotient.lean` in the directed $U(1)$ phase setting);
  5. **Continuous limit convergence of $F(T)$ and production-integral bound $\int_0^T P(t)\,dt \le F_{\max} - F(0)$:** Node 5 establishes $F(0) \le F(T) \le F_{\max}$ and $(F(T) - F(0))/T \to 0$ directly from `HasDerivAt` without importing measure-theoretic integration;
  6. **Concrete non-autonomous open-system exchange protocols** (time-varying sensory drives $h(t)$ and environmental work budgets) sustaining persistent developmental flux across recursive levels while remaining bounded above.

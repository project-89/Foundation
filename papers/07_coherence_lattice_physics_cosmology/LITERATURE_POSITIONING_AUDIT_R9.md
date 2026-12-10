# Paper 07 R9-R2 Prior-Research & 2022–2026 Literature Positioning Audit

**Scope:** Verified primary-source literature positioning audit for *Coherence-Lattice Framework for Four-Dimensional Simplicial Gravity, Standard Model Structure, and Early-to-Late Cosmology* (Paper 07 R9-R2; audited against the existing 165 entries in `references.bib` and the exact claims, equations, and numerical receipts of `EXP-LP-068` through `EXP-LP-074`, Lean 4 Modules 70–78).  
**Verification Standard:** Every arXiv identifier, DOI, journal volume/page, published equation, and numerical benchmark below was directly retrieved and verified from primary arXiv PDFs/metadata and the OpenAlex scholarly database (`literature-search-arxiv` and `literature-search-openalex` skills; zero citations or formulas quoted from memory).

---

## 1. Executive Summary: Genuine Novelty vs. Established Prior Art Across All Five Domains

Paper 07 R9-R2 already carries a strong, audited bibliography (165 verified entries), but the audit reveals **four critical positioning gaps** and **one exact technical correction** that must be integrated before R10 or journal submission:

1. **Domain 1 (4D CDT, $\mathrm{Riem}^2$ Regge Stiffness, Triple Point & QRC — Settling Panel 1 M1/M3/M9):**
   - **Exact Published-Convention Correction (M1):** Paper 07 Section 2.7 (`sec2_gravity_bh.tex`) currently attributes the $\sim 2.5\times$ difference between our `EXP-LP-069` $G_N/a^2 = 0.575$ and AJL 2008's $G \approx 0.23\,a^2$ to an "$N_4$-based vs. $N_{41}$-slice convention." Primary-source verification of AJL 2008 PRD 78 (`0807.4481`, Eqs. 4–5, 19, 21, 33, 47) and Görlich's thesis (`1111.6938`, Eqs. 4.7, 4.13–4.19, p. 65) proves that **both our code and AJL use the exact same $N_{41}$ formula** $G = a^2\sqrt{\tilde{C}_4}\,\tilde{s}_0^2/(3\sqrt{6}\,k_1)$. The exact $2.50\times$ factor comes from two concrete, quantifiable differences:
     1. **Equilateral $\tilde{\alpha}=1$ vs. Regge $\tilde{\alpha}(\Delta=0.6)=0.5858$ four-simplex volume:** `EXP-LP-069/072B` use equilateral $C_4^{\mathrm{reg}}=\sqrt{5}/96$ ($\tilde{C}_4 = 0.0524$), whereas AJL/Görlich evaluate Eq. (4) at $\tilde{\alpha}=0.5858$ right above the Wick bound $7/12$, giving $\tilde{C}_4 = 0.01586$ ($C_4^{\mathrm{Gor}} = 2\tilde{C}_4 = 0.0317$). This accounts for a exact factor $\sqrt{0.0524/0.01586} = \mathbf{1.82\times}$ in $G_N/a^2$ ($\mathbf{1.35\times}$ in $\ell_{\mathrm{Pl}}/a$).
     2. **Symmetric-denominator ($g_1$) vs. single-slice ($k_1$) kinetic coefficient + finite volume:** Our raw off-diagonal estimator `k1_V3_raw` $= -v_{\mathrm{pair}} P_{a,a+1} = 0.0500$ ($0.0447$ Hartlap-debiased) directly matches Görlich's $g_1 = 0.038 \pm 0.002$ within $1\sigma$–$1.5\sigma$, whereas dividing by 2 to form `k1_N41_raw` $= 0.0250$ introduces the remaining $\sim 1.38\times$–$1.52\times$ factor ($1.82 \times 1.38 = 2.51\times$).
   - **Bibliographic Correction on 2014 RG Paper:** `1402.5015` is an unrelated condensed-matter paper (*Entanglement in low-energy states of the random-hopping model*); the true 2014 CDT RG flow paper is **Ambjørn, Görlich, Jurkiewicz, Kreienbuehl, and Loll, CQG 31 (2014) 165003 (`1405.4585`)** (already correctly cited in `references.bib`, with **Kreienbuehl**, not Klitgaard).
   - **Exact $d_S(\sigma)$ Resolution (M3):** AJL 2005 (`hep-th/0505113`, Eq. 11) obtains $D_S(\sigma) = 4.02 - 119/(54+\sigma)$ out to $\sigma_{\max}=400$ and **extrapolates** $D_S(\infty) = 4.02 \pm 0.1$ ($D_S(0) = 1.80 \pm 0.25$). Directly evaluated at $\sigma \in [40, 200]$, AJL's own curve averages only $3.25$ ($2.75$ at $\sigma=40$, $3.55$ at $\sigma=200$). Our `EXP-LP-069/070` cut off diffusion at `half_steps = 110–120` ($\sigma \le 218$–$238$) and average raw $d_S$ over $\sigma \in [40, 200]$ without rational extrapolation, directly explaining why $d_S^{\mathrm{IR}} \approx 2.66$–$2.91$ and $d_S^{\max} \approx 2.92$–$3.17$ sit below $4.02$.
   - **Exact $C_{\mathrm{dS}}$–$C_b$ Line $\Delta_c(\kappa_0=2.2)$ (M9):** Ambjørn, Coumbe, Gizbert-Studnicki, and Görlich (`1704.04373`, PRD 95, 124029, 2017; following `1510.08672` and `1610.05245`) measure $\Delta_{\mathrm{crit}}(\kappa_0=2.2) \approx 0.22$ ($N_{4,1}=40\mathrm{k}$), $0.34$ ($140\mathrm{k}$), $0.36$ ($160\mathrm{k}$), scaling as $\Delta_{\mathrm{crit}}(N_{4,1}) = \Delta_{\mathrm{crit}}(\infty) - \alpha N_{4,1}^{-1/\gamma}$ with higher-order exponent $\gamma = 2.71 \pm 0.34$ (extrapolating to $\Delta_{\mathrm{crit}}(\infty) \approx 0.4$–$0.5$). This confirms our finite-size caution at $N_{4,1}=4\mathrm{k}$–$16\mathrm{k}$ and explains why small-volume orthogonal Ray A hit $\Delta_c \approx -0.075$.
   - **2022–2026 CDT Frontier:** Essential uncited papers directly adjacent to Section 2 include **Klitgaard & Loll 2020 (`2006.06263`)** (4D CDT QRC), **Loll 2020 Review (`1905.08669`)**, **Loll & Silva 2023 (`2302.10256`)**, **van der Duin & Loll 2024 (`2404.17556`)** (connected QRC curvature correlators in 2D CDT), **Ambjørn, Gizbert-Studnicki, Görlich, Németh 2024 (`2408.07808`, PRD 110, 126006)** (CDT vs. FRG asymptotic safety and UV scaling near the $A$–$C_{\mathrm{dS}}$ / triple-point boundary!), **Clemente, D'Elia, Németh, Simonetti 2026 (`2411.12668`, PRD 113, 034511)** (Yang–Mills topology on 4D CDT triangulations!), and **Ambjørn & Loll 2026 (`2604.05641`)**.

2. **Domain 2 (5D Anisotropic Lattice Gauge Theory, Fu–Nielsen Layering, Irges–Knechtli Orbifolds & Adaptive Couplings):**
   - **Established Prior Art:** Extensive 5D anisotropic LGT work exists for static couplings ($\dot{K}_e \equiv 0$): **Fu & Nielsen (1984)** ($U(1)$ layer phase), **Ejiri, Kubo & Murata (2000, `hep-ph/0006217`)** and **Ejiri, Fujimoto & Kubo (2002, `hep-lat/0204022`)**, **Dimopoulos, Farakos, Kehagias & Koutsoumbas (2000–2008, 2020)** ($U(1)$ and $SU(2)$ adjoint-Higgs layered localization), **de Forcrand, Kurkela & Panero (2010, `1003.4643`)** (canonical 5D $SU(2)$ anisotropic phase diagram & dimensional reduction), **Irges, Knechtli, Luz, Rago, Yoneyama, Alberti & Moir (2006–2018)** (5D $SU(2)$ orbifold mean-field boundary softening, bulk transition, and non-perturbative Gauge-Higgs Unification), and continuum brane-localized kinetic terms (**Carena, Pontón, Tait & Wagner 2003, `hep-ph/0212307`**).
   - **Genuine Novelty Verified:** **Zero prior papers** in the arXiv/OpenAlex lattice gauge theory literature couple dynamical, self-adjusting link stiffnesses ($\dot{K}_e = \eta[c_e R_G(K_e) - 2 K_e / r_e]$, `CliffordCLR`) to gauge-invariant touching-plaquette staples (`Mode L2`) to induce **inward first-order boundary peeling avalanches** across higher-rank gauge groups ($SU(5)$ vs. $SO(10)$ vs. $SO(11)$), nor do prior works combine exact constructive `Matrix.det` 1st/2nd Kirchhoff Matrix-Tree warped KK cancellation theorems with live 4-Diamond ($A_4$ root dual) NSPT + gradient-flow 2-loop/3-loop matching.

3. **Domain 3 (2022–2026 Modular $S_4 \times SU(5)$ Flavor Models & Zero-SUGRA $\tau$ Stabilization):**
   - **Severe Citation Gap:** `references.bib` currently cites **zero** modular $SU(5)$ GUT papers and **zero** 2023–2026 non-holomorphic / radiative $\tau$-stabilization papers.
   - **Head-to-Head Positioning Breakthrough:** Across 7 verified published modular $SU(5)$ GUTs (2021–2026), Paper 07's Living 5D $SU(5) \times S_4$ Models C1/C2 (`17` raw / `16` Kähler flavor inputs for `19` observables, $\chi^2 = 0.835/0.863$) stand out sharply:
     - **Parameter parsimony:** Strictly beats every published 2021–2026 modular $SU(5)$ model (`20`–`30+` real inputs) except tying **Zhao & Zhang (2021, `2101.02266`)** at `17` real inputs (Model C1) and beating it by `-1` at Model C2 (`16`).
     - **Unique Zero-Explicit-CP Status:** Every single published $S_4/S'_4/A_4 \times SU(5)$ GUT benchmark uses **3 to 15+ explicit Lagrangian CP phases**. Our Model C1/C2 is the **only** construction in the table achieving **0 explicit CP phases** across quarks, leptons, and baryon-asymmetry sign $\mathrm{sgn}(\eta_B)\cdot\mathrm{sgn}(\sin\delta_{\mathrm{CP}}^\ell)$ simultaneously from one interior $\tau_*$.
     - **JUNO 2025/2026 First-Result Alignment:** **Petcov & Titov (2026, PLB 874, 140295, `2511.19408`)** show that JUNO's first reactor measurement ($\sin^2\theta_{12} = 0.3088^{+0.0067}_{-0.0066}$ in NuFIT 6.1) already eliminates 2 of 5 previously viable discrete flavor symmetry patterns at $>3\sigma$; our Model C1/C2 prediction $\sin^2\theta_{12} = 0.3093$ sits within **$0.07\sigma$** of JUNO.
     - **Non-SUSY Modular Frontier:** **Qu & Ding (2024, `2406.02527`)**, **Ding, Lu, Petcov & Qu (2025, `2408.15988`)**, **Loualidi, Miskaoui & Nasri (2025, `2503.12594`)**, and **Zhang & Reyimuaji (Nov 2026, `2611.11241`, non-holomorphic $S'_4 \times SU(5)$ + PQ + leptogenesis)** establish **non-holomorphic (polyharmonic Maaß form) modular flavor symmetry without SUSY**—directly pointing to how Paper 07 R10 can eventually resolve its disclosed holomorphic-Yukawa vs. non-SUSY tension. Meanwhile, **Higaki, Kawamura & Kobayashi (2024, `2402.02071`)**, **Knapp-Perez et al. (2023, `2304.14437`)**, **Leedom, Righi & Westphal (2023, `2212.03876`)**, and **Higaki, Kobayashi, Nasu & Otsuka (2024, `2405.18813`)** establish radiative/matter-coupled $\tau$ stabilization, confirming that our zero-SUGRA Casimir + competing-$S_4$-norm interior CP-breaking potential sits right at the 2024–2026 frontier (while still honestly constrained by its $0.370\%$ $R$-window).

4. **Domain 4 (Clifford Algebra `SU(5)`/`SO(10)` Minimal Left Ideals):**
   - **Critical Omission:** `references.bib` currently contains **zero** Clifford-GUT / division-algebra particle-physics citations!
   - **Honest Credit vs. Novelty Split:** Realizing one SM generation as the exterior algebra / minimal left ideal $\Lambda^\bullet(\mathbb{C}^5) \cong \mathbf{1}\oplus\mathbf{10}\oplus\bar{\mathbf{5}}$ inside $\mathbb{C}\ell(10)$ (or $\mathbb{C}\ell(6)\otimes\mathbb{C}\ell(4)$) is **well-established mathematical physics** pioneered by **Georgi–Glashow (1974)**, **Chisholm & Farwell (1987, 1999)**, **Dixon (1993–1994)**, **Baez & Huerta (2010, `0904.1556`)**, **Furey (2012–2026)**, **Stoica (2018, `1702.04336`)**, **Todorov & Drenska (2018, `1805.06739`)**, **Gresnigt (2020–2026)**, and **Lasenby (2022–2023, `2202.06733`)**. Paper 07 must explicitly credit this literature and frame its **genuine novelty** accurately: (i) unifying $U(1)/SU(2)/\mathrm{Spin}(Q)$ lattice dynamics into a single **dynamical coupled-rotor Hamiltonian** (`CliffordMotherPrimitive`) with machine-checked Lean 4 gauge/holonomy invariance and self-adjusting `CliffordCLR` link-stiffness relaxation; (ii) pairing the exterior-grade $SU(5)$ multiplet with **living 5D non-perturbative `CliffordCLR` peeling** that dynamically selects $SU(5)$ over $SO(10)/SO(11)$ at minimal thickness; and (iii) mechanizing the complete $SU(5) \times S_4$ exterior-grade, Georgi–Jarlskog, and living-DWF hierarchy inequalities in Lean 4 Module 78 (49/49 conjuncts).

5. **Domain 5 (2022–2026 Post-Inflationary QCD Axion $N_{\mathrm{DW}}=1$ String/Wall Window & Warped $SU(5)$ Proton Decay):**
   - **Major Constructive Discovery on Axion Mass & PQ Quality:** High-resolution 2022–2025 AMR and static-lattice simulations (**Buschmann et al. 2022, Nature Commun. 13, 1049**: $40$–$180\,\mu\mathrm{eV}$; **Saikawa et al. 2024, JCAP 10 (2024) 043**: $95$–$450\,\mu\mathrm{eV}$; **Benabou, Buschmann, Foster & Safdi 2025, PRL 134, 241003**: $45$–$65\,\mu\mathrm{eV}$ from pre-QCD strings alone, rising up to $\sim 300\,\mu\mathrm{eV}$ once string-domain-wall collapse is included) shift Paper 07's post-inflationary $N_{\mathrm{DW}}=1$ axion target **out of ADMX ($3.5$–$40\,\mu\mathrm{eV}$) and squarely into MADMAX / ALPHA / BREAD ($40$–$450\,\mu\mathrm{eV}$)**. Crucially, lowering $f_a$ from $1.6\times 10^{12}\,\mathrm{GeV}$ to $1.3\times 10^{10}$–$1.4\times 10^{11}\,\mathrm{GeV}$ **simultaneously relaxes Paper 07's PQ quality requirement from $d_{\min}=14$–$15$ down to $d_{\min}\approx 10$–$12$**, automatically closing the quality gap highlighted in Section 5!
   - **Proton Decay Status (2020–2026):** Super-Kamiokande's published $p \to e^+\pi^0$ limit remains $\tau/B > 2.4 \times 10^{34}\,\mathrm{yr}$ (90% CL, Takenaka et al. 2020, PRD 102, 112011; 2024–2026 SK publications target subleading channels $p\to e^+\eta$ [`2409.19633`], $p\to e^+\pi^0\pi^0$ [`2604.10975`], and $p\to \ell^+ X$ [`2608.30361`]), while **Bhattiprolu, Martin & Wells (2023, PRD 107, 055016, `2210.07735`)** provide modern statistical Hyper-K projections ($\sim 10^{35}\,\mathrm{yr}$). Paper 07 must also cite the foundational warped-$SU(5)$ proton-decay literature (**Gopalakrishna 2002**, **Goldberger, Nomura & Smith 2003**, **Agashe & Servant 2004, 2005**) that established UV-brane localization and orbifold baryon-number protection decades before `EXP-LP-074`.

### At-a-Glance Novelty vs. Prior-Art Matrix

| Domain | Established Prior Art (Must Credit) | Genuine Novelty in Paper 07 R9-R2 | Primary Risk / Gap to Fix in R10 |
| :--- | :--- | :--- | :--- |
| **1. 4D CDT / QRC / $\mathrm{Riem}^2$ / RG** | AJL 2004–2008 (`0712.2485`, `0807.4481`), Görlich 2011, AGJKL 2014 (`1405.4585`), $C_b$ line (`1610.05245`, `1704.04373`), Klitgaard–Loll QRC (`2006.06263`), CDT+YM (`2411.12668`), CDT–FRG (`2408.07808`), Hamber–Williams 1984 | Quenched $(5,7)$ Amos–Riccati Phase-$C_{\mathrm{dS}}$ map; dual-zero-mode-free (`c_vol+c_COM`) 4-derivative covariance inversion (Method A/B); directional QRC anisotropy ($Q_{\mathrm{quad}}$) + white-noise $\Delta_{\mathrm{cov}}^{-1}$ null proof; live 5D Shamir DWF + $\mathrm{Riem}^2$ dislocation unpinning on 4D CDT | Fix `sec2` explanation of $2.5\times$ $G_N/a^2$ factor ($\tilde{\alpha}=1$ vs. $0.5858$ + $g_1/k_1$); note finite-$\sigma$ $d_S$ truncation; cite `0712.2485`, `1704.04373`, `2006.06263`, `2408.07808`, `2411.12668` |
| **2. 5D Anisotropic LGT & Peeling** | Fu–Nielsen 1984; Ejiri–Kubo–Murata/Fujimoto 2000–2002; Farakos et al. 2001–2020; de Forcrand–Kurkela–Panero 2010; Irges–Knechtli–Alberti–Moir 2006–2018; Carena et al. 2003 BLKT | **First** coupling of self-adjusting `CliffordCLR` link stiffnesses ($\dot{K}_e \neq 0$) to 5D touching-plaquette staples (Mode L2), inducing 1st-order inward bulk peeling ($SU(5)$ $N_5^{\mathrm{crit}}=9$ vs. $SO(10)/SO(11)$); constructive `Matrix.det` 1st/2nd Kirchhoff theorems; 4-Diamond ($A_4$) NSPT+GF 2L/3L matching | Add missing 5D LGT citations (`1003.4643`, `1110.4210`, `1206.4907`, `1506.06035`, `hep-lat/0204022`, `hep-ph/0212307`); clearly separate Irges–Knechtli static boundary softening from living peeling |
| **3. $S_4\times SU(5)$ Flavor & $\tau$ Stabilization** | Modular $SU(5)$ GUTs (`2101.02266`, `2103.02633`, `2103.16311`, `2309.15901`, `2312.09010`); non-holomorphic non-SUSY (`2406.02527`, `2408.15988`, `2503.12594`, `2611.11241`); radiative/matter $\tau$ fixing (`2212.03876`, `2304.14437`, `2402.02071`, `2405.18813`); JUNO test (`2511.19408`) | **16–17 flavor inputs for 19 observables with 0 explicit CP phases** across $q$, $\ell$, and $\mathrm{sgn}(\eta_B)\cdot\mathrm{sgn}(\sin\delta_{\mathrm{CP}}^\ell)$; living 5D DWF sharpening ($221$–$972\times$); zero-SUGRA Casimir + competing-$S_4$-norm interior CP-breaking potential; $0.07\sigma$ match to JUNO $\sin^2\theta_{12}$ | Add full Head-to-Head table; cite 2021–2026 modular $SU(5)$ & non-holomorphic literature; flag polyharmonic Maaß forms as the concrete R10 path to close the holomorphic-vs.-non-SUSY gap |
| **4. Clifford `SU(5)`/`SO(10)` Ideals** | Georgi–Glashow 1974; Chisholm–Farwell 1987/1999; Dixon 1993; Baez–Huerta 2010; Furey 2012–2026; Stoica 2018; Todorov–Drenska 2018; Gresnigt 2020–2026; Lasenby 2023 | Embedding Clifford rotors into a **dynamical lattice Hamiltonian** (`CliffordMotherPrimitive`) with alignment-coupled `CliffordCLR` relaxation, dynamical $SU(5)$ selection via 5D peeling, and Lean 4 Module 78 mechanization | Add complete Clifford-GUT citation block (currently 0 citations in `references.bib`!) and explicitly delineate algebraic prior art from dynamical lattice novelty |
| **5. Post-Infl. Axion & Warped Proton Decay** | Gorghetto–Hardy–Villadoro 2021; Buschmann et al. 2022; Saikawa et al. 2024; Benabou et al. 2025; Super-K 2020–2026; Bhattiprolu–Martin–Wells 2023; Gopalakrishna 2002; Goldberger–Nomura–Smith 2003; Agashe–Servant 2004–2005 | Unified Track 1A spontaneous-CP + modular PQ axion + discrete/warped quality audit ($d_{\min}$); geometry-resolved proton-decay audit across 3 explicit 5D sub-models | Update post-inflationary $N_{\mathrm{DW}}=1$ mass window to $40$–$450\,\mu\mathrm{eV}$ (MADMAX/ALPHA, shifting out of ADMX) and highlight the **bonus relaxation of PQ quality to $d_{\min}\approx 10$–$12$** |

---

## 2. Exact AJL 2008 / 2014 / 2017 / 2024 Published Convention & Number Verification Table (Settling Panel 1 M1, M3, M9)

All published formulas and numbers below were verified directly against the downloaded PDFs of:
- **AJL 2005 PRL:** Ambjørn, Jurkiewicz, Loll, *Phys. Rev. Lett.* **95**, 171301 (2005) [`hep-th/0505113`].
- **AJL 2008 PRL:** Ambjørn, Görlich, Jurkiewicz, Loll, *Phys. Rev. Lett.* **100**, 091304 (2008) [`0712.2485`].
- **AJL 2008 PRD:** Ambjørn, Görlich, Jurkiewicz, Loll, *Phys. Rev. D* **78**, 063544 (2008) [`0807.4481`].
- **Görlich 2011 PhD:** Görlich, Jagiellonian Univ. thesis [`1111.6938`].
- **AGJKL 2014 CQG:** Ambjørn, Görlich, Jurkiewicz, Kreienbuehl, Loll, *Class. Quant. Grav.* **31**, 165003 (2014) [`1405.4585`]. *(Note: arXiv `1402.5015` is an unrelated condensed-matter random-hopping paper and must NOT be cited; the fourth author of `1405.4585` is A. Kreienbuehl, not N. Klitgaard.)*
- **ACGJ 2017 PRD:** Ambjørn, Coumbe, Gizbert-Studnicki, Görlich, *Phys. Rev. D* **95**, 124029 (2017) [`1704.04373`], extending `1510.08672` (JHEP 02 (2016) 144) and `1610.05245` (EPJC 77, 152, 2017).
- **AGGN 2024 PRD:** Ambjørn, Gizbert-Studnicki, Görlich, Németh, *Phys. Rev. D* **110**, 126006 (2024) [`2408.07808`].

### 2.1 Master Convention & Numerical Verification Table

| Quantity / Observable | Published Primary Value & Exact Equation | Our Paper 07 R9-R2 Value (`EXP-LP-069/070/072B`) | Exact Reconciliation & Resolution of Panel 1 M1/M3/M9 |
| :--- | :--- | :--- | :--- |
| **Bare 4D CDT Action** | `0807.4481` Eq. (3) / `1704.04373` Eq. (2): $S = -(\kappa_0+6\Delta)N_0 + (\kappa_4+\Delta)(N_{4,1}+N_{3,2}) + \Delta N_{4,1}$, i.e., $K_4 \equiv \kappa_4+\Delta$. At $(2.2, 0.6)$: $K_4^{\mathrm{crit}} = 0.922$, $\xi = N_{32}/N_{41} = 1.26$–$1.30$ (`1111.6938` p. 65). | `EXP-LP-069` (`ajl08_eq_gorlich`, Mod. 71): exact identical action. At $(2.2, 0.6)$: $K_4^c = 0.9185$–$0.921$, $N_{32}/N_{41} = 1.22$–$1.28$. | **Exact match** ($<0.3\%$ in $K_4^c$; exact algebraic equivalence proven in Lean 4 Module 71). |
| **Droplet Profile $s_0, \tilde{s}_0$** | `0807.4481` Eqs. (12)–(13), (48): $N_3^{\mathrm{cl}}(i) = \frac{N_4^{(4,1)}}{2}\frac{3}{4\tilde{s}_0 (N_4^{(4,1)})^{1/4}}\cos^3\!\left(\frac{i}{\tilde{s}_0(N_4^{(4,1)})^{1/4}}\right)$, with $s_0 \approx 0.59$ and $\tilde{s}_0 = s_0(1+\xi)^{1/4} \approx 0.724$ at $(2.2,0.6)$ ($N_{4,1}=20\mathrm{k}$–$160\mathrm{k}$). | `EXP-LP-069` AJL $8\mathrm{k}$ cov: $s_0^{(N_4)} = 0.555$, $\tilde{s}_0^{(N_{41})} = 0.680$; $32\mathrm{k}$: $s_0 = 0.631, \tilde{s}_0 = 0.775$. `EXP-LP-072B` AJL $16\mathrm{k}$: $s_0 = 0.714, \tilde{s}_0 = 0.872$. | **Consistent** within finite-volume scatter across $8\mathrm{k}$–$32\mathrm{k}$. |
| **Discrete Kinetic Constant $k_1$ vs. $g_1$** | **PRL (`0712.2485` Eq. 5, p. 7):** $S = k_1\sum\frac{(\Delta N_3)^2}{N_3}+\dots \implies \mathbf{k_1 \approx 0.016}$ *(preliminary; footnote 10 of `0807.4481` notes revised $N_4/N_{4,1}$ accounting)*.<br>**PRD (`0807.4481` Eqs. 19, 33, p. 29):** $S = k_1\sum\frac{(\Delta N_3)^2}{N_3}$, $P_{i,i+1} = -2k_1/\bar{N}_3(i) \implies \mathbf{k_1 = 0.038}$.<br>**Görlich (`1111.6938` Eqs. 4.7, 4.13–4.14, p. 61):** $S = g_1\sum\frac{(\Delta N_3)^2}{N_3(i)+N_3(i+1)}$, $-P_{i,i+1} \approx g_1/v_{\mathrm{pair}} \implies \mathbf{g_1 = 0.038 \pm 0.002}$. | `EXP-LP-069` AJL $8\mathrm{k}$ cov: `k1_V3_raw` $= -v_{\mathrm{pair}} P_{a,a+1} = \mathbf{0.0500}$ (`0.0447` Hartlap-debiased); `k1_N41_raw` $= \frac{1}{2}\text{k1\_V3} = \mathbf{0.0250 \pm 0.0052}$ (`0.0224` debiased).<br>`EXP-LP-072B` AJL $16\mathrm{k}$: naive `k1_V3` $= 0.0533 \pm 0.0167$, Method A `k1_V3_phys` $= 0.0438 \pm 0.0373$ (`k1_N41` $= 0.0219$), 2-deriv `k1_V3_2d` $= 0.0678 \pm 0.0138$ (`k1_N41` $= 0.0339$). | **CRITICAL FINDING (Panel 1 M1):** Our `k1_V3` ($-v_{\mathrm{pair}}P_{a,a+1} = 0.0447$–$0.0533$) is the **exact** Görlich $g_1$ estimator ($0.038 \pm 0.002$, consistent within $\sim 1\sigma$), while `k1_N41` $= \frac{1}{2}$`k1_V3` ($0.0250$ at $8\mathrm{k}$; $0.0339$ 2-deriv at $16\mathrm{k}$) is the AJL `0807.4481` Eq. (33) $k_1$ estimator ($0.038$). Dividing `k1_V3` by 2 accounts for a $0.038/0.0250 = 1.52\times$ factor ($1.12\times$ at $16\mathrm{k}$ 2-deriv) relative to AJL's $0.038$. |
| **Effective 4-Simplex Volume $\tilde{C}_4(\tilde{\alpha})$** | `0807.4481` Eqs. (4)–(5) & `1111.6938` p. 65: $V_4 = \frac{\sqrt{8\tilde{\alpha}-3}}{96}N_{4,1}a^4 + \frac{\sqrt{12\tilde{\alpha}-7}}{96}N_{3,2}a^4 \equiv \tilde{C}_4 N_{4,1}a^4$. At $(2.2,0.6)$: **$\tilde{\alpha} = 0.5858$** (just above Wick bound $7/12 = 0.5833$), giving **$\tilde{C}_4 = 0.01586$** ($C_4^{\mathrm{Gor}} = 2\tilde{C}_4 = \mathbf{0.0317}$ per spatial tetrahedron) and $R = 3.1\,a$ at $N_{4,1}=160\mathrm{k}$. | `EXP-LP-069/072B` (`C4_REG_4SIMP = sqrt(5)/96 = 0.02329`): sets **equilateral $\tilde{\alpha} = 1.0$** regardless of $\Delta$, giving $\tilde{C}_4 = (1+\xi)\frac{\sqrt{5}}{96} = \mathbf{0.0524}$ at $\xi=1.25$. | **PRIMARY CAUSE OF $2.5\times$ SHIFT (Panel 1 M1):** Setting $\tilde{\alpha}=1$ instead of $\tilde{\alpha}(\Delta=0.6)=0.5858$ inflates $\tilde{C}_4$ by **$3.30\times$**, inflating $\sqrt{\tilde{C}_4}$ and $G_N/a^2$ by an exact factor of **$\mathbf{1.82\times}$** ($1.35\times$ in $\ell_{\mathrm{Pl}}/a$). **Paper 07 line 437's text attributing the $2.5\times$ shift to "$N_4$-based vs. $N_{41}$-slice convention" must be corrected in R10!** |
| **Newton's Constant $G_N/a^2$ & $\ell_{\mathrm{Pl}}/a$ at $(2.2,0.6)$** | Both `0807.4481` Eq. (21)/(47) and `1111.6938` Eq. (4.19): $G = \frac{a^2\sqrt{\tilde{C}_4}\,\tilde{s}_0^2}{3\sqrt{6}\,k_1}$.<br>• `0712.2485` (PRL): **$G \approx 0.22\,a^2$, $\ell_{\mathrm{Pl}} \approx 0.47\,a$** ($a/\ell_{\mathrm{Pl}} \approx 2.13$, size $17$–$28\,\ell_{\mathrm{Pl}}$).<br>• `0807.4481` (PRD): **$G \approx 0.23\,a^2$, $\ell_{\mathrm{Pl}} \approx 0.48\,a$** ($a/\ell_{\mathrm{Pl}} \approx 2.08$, size $12$–$21\,\ell_{\mathrm{Pl}}$); at $(3.6,0.6)$: **$\ell_{\mathrm{Pl}} \approx 0.83\,a$** ($a/\ell_{\mathrm{Pl}} \approx 1.20$).<br>• `1111.6938` (Görlich): **$a \approx 1.9\,\ell_{\mathrm{Pl}}$** ($\ell_{\mathrm{Pl}} \approx 0.53\,a$, size $\sim 20\,\ell_{\mathrm{Pl}}$ at $160\mathrm{k}$). | `EXP-LP-069` AJL $8\mathrm{k}$: **$G_N/a^2 = 0.575$** ($0.643$ debiased), $a/\ell_{\mathrm{Pl}} = 1.32$ ($1.25$ debiased).<br>`EXP-LP-072B` AJL $16\mathrm{k}$: Method A 2-deriv $G_N/a^2 = 0.694$, $a/\ell_{\mathrm{Pl}} = 1.200 \pm 0.119$; Method A 4-deriv $a/\ell_{\mathrm{Pl}} = 0.965 \pm 0.442$. | **EXACT ARITHMETIC CLOSURE:** Replacing equilateral $\tilde{C}_4=0.0524$ with Görlich's $\tilde{C}_4(0.5858)=0.01586$ in our `EXP-LP-069` $8\mathrm{k}$ receipt immediately lowers $G_N/a^2$ from $0.575 \to 0.316$ ($\ell_{\mathrm{Pl}}/a = 0.56\,a$, $a/\ell_{\mathrm{Pl}} = 1.78$), and using `k1_N41` at $16\mathrm{k}$ ($0.0339$) with AJL's $\tilde{s}_0=0.724$ gives **$G_N/a^2 = 0.265$ ($\ell_{\mathrm{Pl}}/a = 0.51\,a$, $a/\ell_{\mathrm{Pl}} = 1.94$)**—matching Görlich's $a \approx 1.9\,\ell_{\mathrm{Pl}}$ and AJL's $a \approx 2.08\,\ell_{\mathrm{Pl}}$ to **$<7\%$**! *(Note: in `072B` Route #2 diagonal sweeps where $\Delta \to 0.10$, $\tilde{\alpha}(\Delta)$ increases toward $1$, so keeping $\tilde{\alpha}=1$ actually overestimates $a/\ell_{\mathrm{Pl}}$ reduction unless $\tilde{\alpha}(\Delta)$ is tracked!)* |
| **Spectral Dimension $d_S(\sigma)$** | `hep-th/0505113` Eq. (11), (14)–(15) ($N_4 = 181\mathrm{k}$, $T=80$, dual 4-simplex diffusion from peak slice, $\sigma \in [40, 400]$): **$D_S(\sigma) = 4.02 - \frac{119}{54+\sigma}$**, extrapolating to **$D_S(\infty) = 4.02 \pm 0.1$** and **$D_S(0) = 1.80 \pm 0.25$**. At finite $\sigma$: $D_S(40)=2.75$, $D_S(100)=3.25$, $D_S(200)=3.55$, $D_S(400)=3.76$. | `EXP-LP-069/070` ($31\mathrm{k}$–$215\mathrm{k}$, `half_steps = 110–120`, i.e., $\sigma \le 218$–$238$): raw mean $d_S(\sigma \in [40,200]) = 2.61$–$2.91$, $d_S^{\max} = 2.92$–$3.17$, UV $d_S(4) = 2.24$. | **RESOLVED (Panel 1 M3):** Paper 07 called $d_S^{\max} \approx 2.92$–$3.17 < 4.0$ an "unresolved dimensional discrepancy," but AJL 2005 **never observed a flat plateau at $4.0$** on $\sigma \in [40,200]$—even at $N_4=181\mathrm{k}$, AJL's curve reaches only $3.55$ at $\sigma=200$ and $3.76$ at $\sigma=400$, reaching $4.02$ only via the 3-parameter extrapolation $a - b/(c+\sigma)$. Our lower raw average over $[40,200]$ reflects (i) stopping at $\sigma\approx 220$ without asymptotic extrapolation and (ii) sourcing from the broad core (`V3 >= 0.4 Vmax`) rather than exclusively the maximal slice (exposing earlier finite-volume zero-mode turnover). |
| **$C_{\mathrm{dS}}$–$C_b$ Bifurcation Line $\Delta_c(\kappa_0=2.2)$** | `1704.04373` Figs. 4–5 & 8 (and `1510.08672`, `1610.05245`): susceptibility peak of $OP_2 = \frac{1}{2}[|O_{\max}(t_0)-O_{\max}(t_0+1)| + |O_{\max}(t_0)-O_{\max}(t_0-1)|]$ at $\kappa_0=2.2$ gives **$\Delta_{\mathrm{crit}} = 0.22$ ($N_{4,1}=40\mathrm{k}$), $0.34$ ($140\mathrm{k}$), $0.36$ ($160\mathrm{k}$)**, scaling as $\Delta_{\mathrm{crit}}(N_{4,1}) = \Delta_{\mathrm{crit}}(\infty) - \alpha N_{4,1}^{-1/\gamma}$ with **$\gamma = 2.71 \pm 0.34$** (higher-order, $>99\%$ CL from $\gamma=1$), extrapolating to **$\Delta_{\mathrm{crit}}(\infty) \approx 0.4$–$0.5$**. (The lower $B$–$C_b$ line at $\kappa_0=2.2$ lies at $\Delta \approx 0.05$; `1111.6938` Fig. 4.7.) | `EXP-LP-069`: AJL Fig. 3 $(2.2, 0.2)$ at $4\mathrm{k}$ shows a droplet; `sec2` line 438 states "around $\Delta \approx 0.3$–$0.4$." `EXP-LP-070` Ray A at $\kappa_0=3.127$ hits apparent boundary at $\Delta_c \approx -0.075$ at small volume. | **VERIFIED & SHARPENED (Panel 1 M9):** Our qualitative range $\Delta \approx 0.3$–$0.4$ matches `1704.04373`'s finite-volume measurements at $N_{4,1}=140\mathrm{k}$–$160\mathrm{k}$ ($0.34$–$0.36$), while the $N_{4,1}\to\infty$ extrapolation reaches $\sim 0.4$–$0.5$ and small-volume ($4\mathrm{k}$–$16\mathrm{k}$) pseudo-critical shifts pull $\Delta_{\mathrm{crit}}$ downward by $N_{4,1}^{-1/2.71}$—confirming that $O_{\max}/N_4$ alone is insufficient and future R10 work should evaluate the staggered odd/even slice order parameter $OP_2$. |
| **RG Flow & Triple-Point Continuum Limit** | **AGJKL 2014 (`1405.4585`):** Lines of constant physics $(\omega, \Gamma)$ in $(\kappa_0,\Delta)$ run parallel to the 2nd-order $B$–$C$ transition and do not hit it except possibly at the **triple point** (later refined to a quadruple point once $C_b$ was identified in `1610.05245`).<br>**AGGN 2024 (`2408.07808`, PRD 110, 126006):** Links CDT $(\omega, \Gamma)$ to foliated FRG via $\omega^2\Gamma/(\omega_0^2\sqrt{N_4}) \simeq 1.63\,\lambda_k g_k$; shows $\omega^2\Gamma$ stays bounded at the 2nd-order $C_b$–$C_{\mathrm{dS}}$ line, whereas **$\omega^2\Gamma \to \infty$ as the $A$–$C_{\mathrm{dS}}$ transition is approached**, requiring $\alpha - 2\beta \ge 2\nu_{\mathrm{UV}}$ along a tuned path $\kappa_0(N_4) \to \kappa_0^{\mathrm{UV}}$! | `EXP-LP-070` (orthogonal rays stall at $a/\ell_{\mathrm{Pl}} \ge 1.12$) and `EXP-LP-072B` Route #2 (diagonal sweep toward the $A$–$C_b$–$C_{\mathrm{dS}}$ boundary lowers fixed-volume $a/\ell_{\mathrm{Pl}}$ from $1.101 \to 0.300$ [$8\mathrm{k}$, entering crossover] and $0.939 \to 0.706$ [$16\mathrm{k}$, $1.3\sigma$]). | **DIRECT 2024 FRONTIER ALIGNMENT:** `2408.07808` (Ambjørn et al. 2024) independently explains BOTH our `EXP-LP-070` negative result on Ray A (moving toward $C_b$ keeps $\omega^2\Gamma$ bounded!) AND why our `EXP-LP-072B` Route #2 contraction occurs specifically when steering toward the **$A$–$C_{\mathrm{dS}}$ / triple-point** boundary where $\Gamma \propto 1/k_1$ diverges! Furthermore, `2408.07808` explicitly cautions (p. 2) that unitary CDT is unlikely to match a naive $R + R^2$ continuum action—echoing our own spin-2 ghost caveat on $\mathrm{Riem}^2$ stiffness. |

### 2.2 Additional 2020–2026 CDT, QRC & Gauge-Coupled Triangulation Literature to Cite

1. **4D CDT Quantum Ricci Curvature (QRC) & Curvature Correlators:**
   - **Klitgaard & Loll (2020, EPJC 80, 990, `2006.06263`):** *How round is the quantum de Sitter universe?* — The direct 4D CDT QRC precursor to our `EXP-LP-069` Part 3 (measuring $q_\delta$ at $(2.2, 0.6)$ and matching a round $S^4$ de Sitter sphere). Paper 07 cites `KlitgaardLoll2018a/b` (the definition papers) but omits this 4D CDT application!
   - **Loll & Silva (2023, PRD 107, 086013, `2302.10256`):** *Measuring the Homogeneity (or Otherwise) of the Quantum Universe* — uses integrated QRC curvature profiles (following **Brunekreef & Loll 2021, PRD 104, 126024** and **2023, PRD 107, 026011**) to quantify homogeneity of 4D CDT de Sitter slices.
   - **van der Duin & Loll (2024, `2404.17556`):** *Curvature Correlators in Nonperturbative 2D Lorentzian Quantum Gravity* — the first published connected QRC–QRC two-point correlator study in CDT (in 2D), directly validating the methodological motivation behind our 4D connected QRC correlator $G_{\mathrm{QRC}}(r)$ and directional anisotropy $Q_{\mathrm{quad}}$ in `EXP-LP-069/070`!
   - **Loll (2020, CQG 37, 013002, `1905.08669`)** & **Ambjørn & Loll (2026, `2604.05641`)**: authoritative CDT review and 2026 status update.
2. **Non-Abelian Yang–Mills Fields Coupled to 4D CDT Triangulations:**
   - **Candido, Clemente, D'Elia & Rottoli (2021, JHEP 04 (2021) 184, `2010.15714`)**, **Clemente & D'Elia (2023, `2307.04547`)**, and **Clemente, D'Elia, Németh & Simonetti (2026, PRD 113, 034511, `2411.12668`)** (*Yang–Mills topology on four-dimensional triangulations*) — the closest active lattice program coupling compact $SU(N)$ Yang–Mills gauge fields (and cooling/smearing/topology) onto live 4D CDT triangulations, directly adjacent to our `EXP-LP-071/072` live $SU(2)/SU(3)$ + APE smearing + 5D Shamir DWF studies on 4D CDT droplets!
   - **Higher-Curvature / Asymptotic Safety Bridge:** **Bonanno, Denz, Pawlowski & Reichert (2022, SciPost Phys. 12, 001, `2102.02217`)** and **Ambjørn et al. (2024, `2408.07808`)** frame the continuum higher-derivative / FRG comparison cleanly.

---

## 3. Domain-by-Domain Deep Literature Audit (Domains 2, 3, 4, and 5)

### 3.1 Domain 2: 5D Anisotropic Lattice Gauge Theory, Fu–Nielsen Layering, Irges–Knechtli Orbifolds & Adaptive Couplings

**Established Prior Art (Static Couplings, $\dot{K}_e \equiv 0$):**
- **Fu & Nielsen (1984, NPB 236, 167)** *(already cited)* introduced the anisotropic 5D $U(1)$ layer phase where weak transverse coupling $\beta_5 \ll \beta_4$ decouples 4D Coulomb layers.
- **Dimopoulos, Farakos, Kehagias, Koutsoumbas, Nicolis & Vrentzos (2000–2008, 2020):** Mapped the 5D anisotropic $U(1)$ and $SU(2)$ adjoint-Higgs phase diagrams (`hep-th/0007079`, `hep-lat/0111047`, `hep-lat/0607033`, `0801.3722`), establishing 4D Coulomb-law localization in the layer phase and later extending gauge localization to linear-dilaton warped backgrounds (`2004.14856`, PLB 807, 135549, 2020).
- **Ejiri, Kubo & Murata (2000, PRD 62, 105025, `hep-ph/0006217`)** and **Ejiri, Fujimoto & Kubo (2002, PRD 66, 036002, `hep-lat/0204022`):** Demonstrated the first-order 5D $SU(2)$ bulk transition and finite-temperature/compactification dimensional reduction ($g_4^2 = g_5^2 / L_5$).
- **de Forcrand, Kurkela & Panero (2010, JHEP 06 (2010) 050, `1003.4643`):** Canonical non-perturbative mapping of the compactified 5D $SU(2)$ Yang–Mills phase diagram $(\beta_4, \beta_5, N_5)$, locating the first-order bulk transition, dimensional-reduction crossover, and showing that a pure non-Abelian 5D Yang–Mills theory has no massless 4D Coulomb layer phase (a point Paper 07 rightly echoes in Section 3.9).
- **Irges, Knechtli, Luz, Rago, Yoneyama, Alberti, Moir & Koutroulis (2006–2018):** Building on `IrgesKnechtli2007` (`hep-lat/0609045`, currently the only Irges–Knechtli paper cited in Paper 07), this program established:
  - **Mean-field 5D torus & orbifold theory** (`0905.2757`, NPB 822, 2009; `1206.4907`, NPB 865, 2012), showing analytically that **orbifold boundary walls carry reduced link coordination and softer boundary plaquettes**, driving localized spontaneous symmetry breaking ($A_5$ Higgsing) near the 5D bulk transition (`1110.4210`, NPB 856, 2012; `1212.5514`, PLB 722, 2013; `1312.3142`, JHEP 06 (2014) 070);
  - **SM-like spectrum and lines of constant physics** in 5D orbifold $SU(2)$ Gauge-Higgs Unification (`1506.06035`, JHEP 09 (2015) 159; `1609.07004`; `1804.06306`, NPB 937, 2018).
- **Brane-Localized Kinetic Terms (BLKTs):** Continuum warped/orbifold BLKTs were established by **Carena, Pontón, Tait & Wagner (2003, PRD 67, 096006, `hep-ph/0212307`)** (and Georgi–Grant–Hailu 2001), predicting boundary gauge-coupling renormalization $\Delta(\alpha^{-1})_{\mathrm{BLKT}}$ whose non-perturbative 5D $SU(5)$ lattice value we directly measure in `EXP-LP-073`.

**Exhaustive Novelty Check on Dynamical/Self-Adjusting Couplings ($\dot{K}_e \neq 0$):**
A targeted search across arXiv (`hep-lat`, `hep-th`, `hep-ph`) and OpenAlex confirms that **no prior published paper** couples dynamical, self-adjusting link stiffnesses ($\dot{K}_e = \eta[c_e R_G(K_e) - 2 K_e/r_e]$, `CliffordCLR`) to 5D Wilson plaquette staples (`Mode L2`) to induce **collective inward first-order boundary peeling avalanches** across higher-rank compact groups ($SU(5)$ vs. $SO(10)$ vs. $SO(11)$). The closest classical precedents—static anisotropic orbifold mean-field boundary softening in Irges–Knechtli (`1206.4907`) and 4D $SU(2)$ coupled to dynamical Regge gravity (Berg–Krishnan 1993, `hep-lat/9306006`)—either hold bare gauge couplings strictly static ($\dot{\beta}=0$) or vary spacetime geometry rather than per-link gauge stiffnesses via Haar-Bessel alignment feedback. Likewise, our constructive Lean 4 `Matrix.det` proofs of the 1st and 2nd Kirchhoff Matrix-Tree warped KK cancellation theorems (Modules 74, 76) and our live 4-Diamond ($A_4$ root dual) NSPT + gradient-flow 2-loop/3-loop matching (`EXP-LP-071F`) have no direct prior counterpart.

---

### 3.2 Domain 3: Head-to-Head Published $S_4 \times SU(5)$ & Modular-Stabilization Benchmark Table

Every row below is verified directly from the primary published PDFs (Section 3.10 of Paper 07 vs. the 7 sharpest 2021–2026 modular $SU(5)$ GUTs):

| Model / Reference | Symmetry & SUSY | Flavor Real Inputs | Explicit CP Phases | Observables Fitted (Best $\chi^2$) | $\sum m_\nu$ [meV] / $\delta_{\mathrm{CP}}^\ell$ / $\sin^2\theta_{12}$ | $\tau$ Stabilization Mechanism |
| :--- | :--- | :---: | :---: | :---: | :---: | :--- |
| **Zhao & Zhang (2021)**<br>JHEP 03 (2021) 002 [`2101.02266`] | $S_4 \times SU(5)$ Adjoint ($24_F$, Type I+III), **SUSY** ($\tan\beta=35$) | **17** | **3** | 19 ($q+\ell$)<br>($\chi^2 \simeq 1.6$: $0.45_q + O(1)_\ell$) | NO favored; free $\tau = 0.477 + 0.929\,i$ | **None** (free $\tau$ scanned) |
| **King & Zhou (2021)**<br>JHEP 04 (2021) 291 [`2103.02633`] | Twin $S_4^F \times S_4^N \times SU(5)$ + 2 weightons, **SUSY** ($\tan\beta=5$) | **$>26$** (22 $q$ real + $\epsilon_{1,2}$ + $\nu$) | **$\ge 11$** | 19 ($q+\ell$)<br>($\chi^2_q=0.001, \chi^2_\ell=4.52$) | TM1-like; NO/IO viable | **Fixed by hand** at stabilizers (no potential) |
| **Ding, King & Yao (2021)**<br>PRD 104, 055034 [`2103.16311`] | $S_4 \times SU(5)$ + weighton ($\tilde{\phi}=0.1$) + 2RHN CSD($1+\sqrt{6}$), **SUSY** ($\tan\beta=10$) | **25** (+ fixed $\tilde{\phi}$) | **11** | 18 ($m_1=0$)<br>($\chi^2_{\min}=2.41\times 10^{-5}$) | $58.8$ / $197^\circ$ / $0.3040$ | **Fixed by hand** at multiple stabilizers |
| **Varzielas, King & Levy (2024)**<br>JHEP 05 (2024) 203 [`2309.15901`] | $S_4^3 \times SU(5)$ + 2 weightons ($\epsilon_{T,F}$) + Littlest Seesaw, **SUSY** | **$>30$** (20 complex Yukawas + $\epsilon_{T,F}$ + $\nu$) | **$\ge 15$** | 18 ($m_1=0$)<br>($\chi^2_\ell \sim 1.9$, $\chi^2_q \approx 0$) | LMS $n=1+\sqrt{6}$ | **Fixed by hand** ($\tau_B = -\frac{3}{2}+\frac{i}{2}, \tau_C=\omega$) |
| **de Anda & King (2024)**<br>PRD 109, 095046 [`2312.09010`] | 10D Orbifold $S_4^3 \times SU(5)$ + 2 weightons, **SUSY** ($\tan\beta=10$) | **$>25$** ($O(1)$ complex coeffs) | **$\ge 10$** | 18 ($m_1=0$)<br>($\chi^2_\ell = 1.56$–$6.3$) | LMS-like ($\tilde{\xi}_F=0.22, \tilde{\xi}_T=0.41$) | **Fixed by hand** at orbifold stabilizers |
| **Loualidi, Miskaoui & Nasri (2025)**<br>PRD 112, 015008 [`2503.12594`] | **Non-holomorphic** $A_4 \times SU(5)$ ($5_H+45_H+24_H$), **Non-SUSY** | **21** (explicit in text, incl. $\mathrm{Re}\,\tau, \mathrm{Im}\,\tau$) | **$\ge 6$** (complex phases in $[0,2\pi]$) | 16 dimless + 3 scales = 19<br>($\chi^2=0.911$ [I], $1.014$ [II]) | NO favored ($<0.12\,\mathrm{eV}$); Model II allows IO | **None** (free $\tau$ scanned) |
| **Zhang & Reyimuaji (Nov 2026)**<br>arXiv [`2611.11241`] | **Non-holomorphic** $S'_4 \times SU(5)$ + $U(1)_{\mathrm{PQ}}$ + leptogenesis, **Non-SUSY** | **20** (3 real + 6 complex + 3 scales + $\tau$) | **6** | 15 dimless + 3 scales = 18<br>($\chi^2=0.919$ NO / $1.135$ IO) | $60.94$ / $310.2^\circ$ / $0.3087$ (+ $\eta_B=6.12\times 10^{-10}$) | **None** (free $\tau = 0.338 + 0.994\,i$) |
| **Paper 07 R9-R2 (Model C1)**<br>`EXP-LP-074`, Mod. 78 | Living 5D $SU(5)\times S_4$ ($5_H+45_H$, raw holo $Y_k$, $Y_u=Y_u^T$)* | **17** ($\mathrm{dof}=2$) | **0 (pure gCP!)** | **19** ($q+\ell$, + DESI & $\eta_B$ sign)<br>($\chi^2 = \mathbf{0.835}$) | **$59.52$ / $239.2^\circ$ / $0.3093$** ($0.07\sigma$ vs. JUNO) | **Zero-SUGRA** Casimir + $S_4$-norm $V_{\mathrm{eff}}(\tau)$ ($100/100$ flows to $\pm\tau_*$; $0.370\%$ $R$-window) |
| **Paper 07 R9-R2 (Model C2)**<br>`EXP-LP-074`, Mod. 78 | Living 5D $SU(5)\times S_4$ ($5_H+45_H$, Kähler $\hat{Y}_k$, $Y_u=Y_u^T$)* | **16** ($\mathrm{dof}=3$) | **0 (pure gCP!)** | **19** ($q+\ell$, + DESI & $\eta_B$ sign)<br>($\chi^2 = \mathbf{0.863}$, max pull $0.32\sigma$) | **$59.52$ / $239.2^\circ$ / $0.3093$** ($0.07\sigma$ vs. JUNO) | **Zero-SUGRA** Casimir + $S_4$-norm $V_{\mathrm{eff}}(\tau)$ ($100/100$ flows to $\pm\tau_*$; $0.370\%$ $R$-window) |

*\*Honest disclosure preserved from Paper 07: Models C1/C2 retain holomorphic $Y(\tau)$ modular forms (carrying an open high-scale SUSY/non-holomorphic UV matching caveat), use non-nested texture conditions for C2's $-1$ input reduction over C1, inherit a $0.370\%$ $R$-tuning window ($\Delta V_{\mathrm{bdry}}=2.21\times 10^{-8}$) in $V_{\mathrm{eff}}(\tau)$, and sit inside a 37–42 union EFT count when gravity, inflation, and dark energy are tallied.*

**Published Precedents for Non-SUGRA / Radiative / Matter-Coupled $\tau$ Stabilization (2020–2026):**
- **Boundary-Pinning Baseline (already cited):** **Kobayashi & Otsuka (2020, `2004.04518`)**, **Ishiguro, Kobayashi & Otsuka (2021, JHEP 03 (2021) 161, `2011.09154`)**, and **Novichkov, Penedo & Petcov (2022, `2201.02020`)** showed that standard SUGRA modular potentials overwhelmingly pin $\tau$ on the CP-conserving boundary ($\tau = i, \omega, |\tau|=1$) or within $|\delta\tau| \lesssim 0.024$ of $\omega$.
- **Breaking Off the Boundary into Interior Spontaneous CP (2022–2026, MUST CITE):**
  1. **Leedom, Righi & Westphal (2023, JHEP 02 (2023) 209, `2212.03876`)** & **2026 (`2605.05322`)**: Showed that non-perturbative Shenker-like / Kähler corrections in heterotic $SL(2,\mathbb{Z})$ potentials can uplift vacua and displace $\tau$ off the CP-conserving boundary into the interior.
  2. **Knapp-Perez, Liu, Nilles, Ramos-Sánchez & Ratz (2023, PLB 844, 138106, `2304.14437`)**: *"Matter matters in moduli fixing and modular flavor symmetries"* — proved that coupling matter multiplets to the modulus shifts stabilized vacua away from fixed points, directly paralleling our competing $S_4$-matter-norm terms $\lambda_{3'}\|Y_2^{(\mathbf{3}')}\|^2 + \lambda_2\|Y_2^{(\mathbf{2})}\|^2$.
  3. **Kobayashi, Nasu, Sakuma & Yamada (2023, `2310.15604`)** & **Higaki, Kawamura & Kobayashi (2024, JHEP 04 (2024) 147, `2402.02071`)**: *"Finite modular axion and radiative moduli stabilization"* — stabilized $\tau$ purely via a **1-loop Coleman–Weinberg potential** (no tree-level modulus superpotential!) coupled to vector-like quarks, simultaneously generating a high-quality QCD axion from $\mathrm{Re}\,\tau$! This is the closest published radiative/non-superpotential cousin to our Eq. (zero-SUGRA Casimir + $S_4$-norm) + modular PQ axion framework.
  4. **Higaki, Kobayashi, Nasu & Otsuka (2024, JHEP 09 (2024) 024, `2405.18813`)**, **Wang & Zhang (2026, PRD 114, 035011, `2601.09542`, Jordan-frame SUGRA)**, and **Hernandez-Segura, Liu, Nilles & Ramos-Sánchez (Nov 2026, `2611.23381`, $Sp(4,\mathbb{Z})$)**: Establish the active 2024–2026 stabilization frontier for spontaneous CP violation.
- **Non-Holomorphic (Zero-SUSY) Modular Flavor Breakthrough (2024–2026, MUST CITE):**
  - **Qu & Ding (2024, JHEP 08 (2024) 136, `2406.02527`)**, **Ding, Lu, Petcov & Qu (2025, JHEP 01 (2025) 191, `2408.15988`)**, **Qu, Lu & Ding (2025, JHEP 11 (2025) 140, `2506.19822`)**, and **Ding & King (2024, Rep. Prog. Phys. 87, 084201, `2311.09282`)** proved that modular flavor symmetry does **not** require supersymmetry once holomorphic modular forms are generalized to **polyharmonic Maaß forms** (as already applied to $SU(5)$ GUTs by `2503.12594` and `2611.11241`). Citing these papers immediately converts Paper 07's "holomorphic $Y(\tau)$ requires high-scale SUSY" vulnerability into a concrete, published non-SUSY R10 upgrade path!

---

### 3.3 Domain 4: Clifford Algebra `SU(5)` / `SO(10)` Minimal Left Ideals (`Cl(6)`, `Cl(10)`)

**What Is Established Clifford-GUT Mathematics (Currently Uncited — Must Credit Explicitly):**
Realizing one Standard Model fermion generation via fermionic creation/annihilation Witt-basis ladder operators inside $\mathbb{C}\ell(6)$ and $\mathbb{C}\ell(10)$, giving the exterior-algebra minimal left ideal $\Lambda^\bullet(\mathbb{C}^5) \cong \mathbf{1} \oplus \mathbf{10} \oplus \bar{\mathbf{5}}$ ($1 + 10 + 5 = 16$ Weyl states of $SU(5) \subset \mathrm{Spin}(10)$), is a celebrated, well-developed body of mathematical physics:
- **Georgi & Glashow (1974)** *(already cited)* introduced $SU(5)$ $\bar{\mathbf{5}}\oplus\mathbf{10}$; **Georgi (1975)** and **Fritzsch & Minkowski (1975)** embedded it in $\mathrm{Spin}(10)$ $\mathbf{16}$.
- **Chisholm & Farwell (1987, J. Phys. A 20, 6561; 1999, J. Phys. A 32, 2805)** formulated electroweak and unified spin-gauge theories directly inside Clifford algebras with idempotent projectors.
- **Dixon (1993, `hep-th/9303039`; 1994 book, Kluwer)** constructed $\mathbb{R}\otimes\mathbb{C}\otimes\mathbb{H}\otimes\mathbb{O}$ spinor spaces encoding one SM generation.
- **Baez & Huerta (2010, Bull. AMS 47, 483, `0904.1556`)** gave the canonical mathematical exposition of $\Lambda^\bullet(\mathbb{C}^5)$ for $SU(5)$, $\mathrm{Spin}(10)$, and $G_{\mathrm{SM}}$ (including exact hypercharge quantization and $\sin^2\theta_W = 3/8$).
- **Furey (2012, PRD 86, 025024 [`1002.1497`]; 2014–2018 [`1405.4601`, `1603.04078`, `1611.09182`, `1806.00612`, `1910.08395`]; Furey & Hughes 2022–2025 [`2209.13016`, `2210.10126`, `2409.17948`]; Furey 2023–2026 [`2312.12377`, `2505.07923`, `2607.18450`])** systematically built SM and $\mathrm{Spin}(10)$ states as minimal left ideals of $\mathbb{C}\ell(6)$ and $\mathbb{C}\ell(10)$ from division-algebraic ladder operators, extending to three generations via $\mathrm{Spin}(8)$ triality and $\mathbb{Z}_2^5$-graded superalgebras.
- **Stoica (2018, Adv. Appl. Clifford Algebras 28, 52, `1702.04336`)** reconstructed leptons, quarks, and SM gauge symmetries directly from $\mathbb{C}\ell(6)$ ideals; **Todorov & Drenska (2018, `1805.06739`)** and **Todorov (2023, Universe 9, 222, `2206.06912`)** connected $\mathbb{C}\ell(10)$ ideals to octonionic Jordan algebras ($J_3^8$, $F_4$, $E_6$); **Gillard & Gresnigt (2019, EPJC 79, 446, `1904.03186`)** and **Gresnigt (2020, EPJC 80, 583, `2003.08814`; 2023–2026 [`2306.13098`, `2604.24795`, `2609.10569`])** constructed SM multiplets and $S_3$ three-generation structures from $\mathbb{C}\ell(6)\otimes\mathbb{C}\ell(4) \cong \mathbb{C}\ell(10)$ and sedenions; and **Lasenby (2023, Math. Meth. Appl. Sci. 47, 1471, `2202.06733`)** embedded octonions and $SU(3)$ inside 4D spacetime geometric algebra $\mathrm{Cl}(1,3)$.

**What Paper 07 (`CliffordMotherPrimitive` + Lean 4 Module 78 + Living `CliffordCLR`) Adds That Is Genuinely New:**
None of the algebraic Clifford-GUT papers above formulate a **non-perturbative dynamical lattice field theory** or **dynamical gauge-group selection mechanism**. Paper 07's genuine contributions beyond established $\Lambda^\bullet(\mathbb{C}^5)$ algebra are specifically:
1. **Dynamical Coupled-Rotor Lattice Primitive (`CliffordMotherPrimitive`):** Elevating $\mathrm{Spin}(Q) \subset \mathrm{Cl}^+(V,Q)$ rotors into a single gauge- and holonomy-invariant lattice Hamiltonian $H_G^{\mathrm{Cl}} = -\sum_e K_e \langle\tilde{\psi}_i R_e \psi_j\rangle_0$ (proven in Lean 4 to unify $U(1)$ Kuramoto and $SU(2)$ quaternion transport) driven by the **living alignment-coupled `CliffordCLR` relaxation equation** ($\dot{K}_e \neq 0$).
2. **Dynamical Group Selection ($SU(5)$ vs. $SO(10)/SO(11)$):** Whereas purely algebraic $\mathbb{C}\ell(10)$ programs leave the choice between $G_{\mathrm{SM}}$, $SU(5)$, Pati–Salam, and $\mathrm{Spin}(10)$ to algebraic subgroup intersections, our living 5D `CliffordCLR` peeling dynamics (`EXP-LP-073/073B`) dynamically collapse tested $SO(10)/SO(11)$ slabs below $N_5=14$–$17$ while stabilizing $SU(5)$ at minimal thickness $N_5^{\mathrm{crit}}=9$ (subject to the disclosed $\xi_{\mathrm{UV}}\ge 8$–$10$ and cold-start conditions).
3. **Formal Lean 4 Mechanization + Non-Perturbative 5D DWF Flavor Coupling:** Module 78 provides the first machine-checked Lean 4 formalization linking $\Lambda^\bullet(\mathbb{C}^5)$ exterior-grade multiplet counting, anomaly cancellation, Georgi–Jarlskog $45_H$ eigenvalues, $A_4$-simplex $S_5\to S_4$ breaking, and living 5D Shamir DWF hierarchy-sharpening inequalities inside a unified `SubstrateSpec` bridge.

---

### 3.4 Domain 5: 2022–2026 Post-Inflationary QCD Axion ($N_{\mathrm{DW}}=1$) Mass Window & Warped $SU(5)$ Proton Decay

**2022–2026 Post-Inflationary QCD Axion ($N_{\mathrm{DW}}=1$) String + Domain-Wall Frontier:**
Paper 07 Section 4 (`sec4_cosmology_t0_to_today.tex`) and Section 5 correctly identify that our inflationary Hubble scale $H_*/(2\pi) \approx 2.4 \times 10^{12}\,\mathrm{GeV} > f_a$ rules out pre-inflationary free-$\theta_i$ PQ breaking via Planck isocurvature, forcing **post-inflationary PQ breaking ($N_{\mathrm{DW}}=1$)** where axion strings and domain walls dominate relic production. The verified 2021–2026 simulation frontier establishes:

| Simulation Study | Method & Dynamic Range | Predicted $N_{\mathrm{DW}}=1$ QCD Axion Mass $m_a$ | Corresponding $f_a$ [GeV] | Required PQ Quality $d_{\min}$ ($\Delta\bar{\theta}<10^{-10}$, $\bar{M}_{\mathrm{Pl}}$) |
| :--- | :--- | :---: | :---: | :---: |
| **Gorghetto, Hardy & Villadoro (2021)**<br>SciPost Phys. 10, 050 [`2007.04990`] | Static lattice; logarithmic scaling violation in string emission | $\gtrsim 500\,\mu\mathrm{eV}$ (lower bound from extrapolated string scaling) | $\lesssim 1.1\times 10^{10}$ | $d_{\min} \approx 10$ |
| **Buschmann et al. (2022)**<br>Nature Commun. 13, 1049 [`2108.05368`] | First Adaptive Mesh Refinement (AMR); scale-invariant spectrum to $\sim 5\%$ | **$40$–$180\,\mu\mathrm{eV}$** | $3.2\times 10^{10}$–$1.4\times 10^{11}$ | $d_{\min} = 11$–$12$ |
| **Saikawa, Redondo, Vaquero & Kaltschmidt (2024)**<br>JCAP 10 (2024) 043 [`2401.17253`] & `2502.02398` | Massively parallel static lattice ($11{,}264^3$ sites); IC & discretization audit | **$95$–$450\,\mu\mathrm{eV}$** | $1.3\times 10^{10}$–$6.0\times 10^{10}$ | $d_{\min} = 10$–$11$ |
| **Benabou, Buschmann, Foster & Safdi (2025)**<br>PRL 134, 241003 [`2412.08699`] | Precision AMR ($262{,}144^3$-equivalent); scale-invariant to $1\%$ + prelim. DW collapse | **$45$–$65\,\mu\mathrm{eV}$** (pre-QCD strings) **up to $\sim 300\,\mu\mathrm{eV}$** (w/ string-wall collapse) | $1.9\times 10^{10}$–$1.3\times 10^{11}$ | $d_{\min} = 11$–$12$ |
| **Paper 07 R9-R2 Current Band** (Eq. `eq:pq_axion_band`) | Anharmonic misalignment only ($\theta_i \in [0.5, 2.5]$, no strings/walls) | $3.48$–$82.95\,\mu\mathrm{eV}$ | $6.87\times 10^{10}$–$1.64\times 10^{12}$ | $d_{\min} = 12$–$15$ |

- **Two Crucial Strategic Takeaways for Paper 07 R10:**
  1. **Haloscope Re-Targeting:** Under the 2022–2025 $N_{\mathrm{DW}}=1$ consensus ($m_a \in 40$–$450\,\mu\mathrm{eV}$), the lower half of Paper 07's misalignment-only band ($3.5$–$40\,\mu\mathrm{eV}$, ADMX) is **superseded**; the active post-inflationary falsification target shifts squarely onto **MADMAX, ALPHA, BREAD, and ORGAN** ($40$–$450\,\mu\mathrm{eV}$). *(Also note **Benabou et al. 2025 [`2505.15884`]** arguing that string-theory/GUT compactifications typically favor sub-$\mu\mathrm{eV}$ axions—sharply contrasting our post-inflationary modular PQ prediction against generic string axiverses!)*
  2. **Automatic PQ Quality Relief:** Because string+wall production increases $\Omega_a h^2$ at fixed $f_a$, matching $\Omega_{\mathrm{CDM}} h^2 = 0.1200$ pushes $f_a$ down into $1.3\times 10^{10}$–$1.4\times 10^{11}\,\mathrm{GeV}$—**relaxing Paper 07's top-of-band PQ quality requirement from $d_{\min} = 14$–$15$ down to $d_{\min} = 10$–$12$**, which Module 73's discrete $\mathbb{Z}_N$ / warped-throat protection ($d_{\min} = 12$) already comfortably clears!

**Latest Super-Kamiokande / Hyper-Kamiokande & Warped $SU(5)$ Proton Decay Positioning:**
- **Experimental Limits (2020–2026):** Super-Kamiokande's latest published peer-reviewed $p \to e^+\pi^0$ limit remains **$\tau/B(p \to e^+\pi^0) > 2.4 \times 10^{34}\,\mathrm{yr}$ (90% CL)** (Takenaka et al. 2020, PRD 102, 112011, `2010.16098`, already cited; preliminary $0.45\,\mathrm{Mton\cdot yr}$ ICHEP proceedings did not yet supersede the PRD bound, while 2024–2026 SK PRD papers focused on $p\to e^+\eta$ [`2409.19633`], $p\to e^+\pi^0\pi^0$ [`2604.10975`], and $p\to \ell^+ + \text{invisible}$ [`2608.30361`]). For Hyper-Kamiokande, **Bhattiprolu, Martin & Wells (2023, PRD 107, 055016, `2210.07735`)** provide rigorous modern discovery/exclusion significance curves around $10^{35}\,\mathrm{yr}$ alongside `HyperK2018`.
- **Warped $SU(5)$ Prior Art (Currently Missing from `references.bib`):** Paper 07 cites `Pomarol2000`, `RandallSchwartz2001`, and `HuberShafi2001`, but omits the dedicated warped-$SU(5)$ proton-decay papers: **Gopalakrishna (2002/2004, PRD 66, 024011; Err. PRD 69, 089901, `hep-ph/0202075`)**, **Goldberger, Nomura & Smith (2003, PRD 67, 075021, `hep-ph/0209158`)**, and **Agashe & Servant (2004, PRL 93, 231805, `hep-ph/0403143`; 2005, JCAP 02 (2005) 002, `hep-ph/0411254`)**, as well as **Nomura (2002, PRD 65, 085036, `hep-ph/0108170`)**. Citing these properly contextualizes Paper 07's honest proton-decay dichotomy (raw $c_1=0.777$ excluded on warped $kL=14.84$, vs. Hyper-K window $c_1\in[0.823, 0.839]$ or orbifold splitting) within the classic warped-GUT proton-stability literature.

---

## 4. Verified Ready-to-Paste BibTeX Block of Must-Add Missing References

Every entry below is **verified absent** from the current 165-entry `references.bib`, and **100% verified** against arXiv and OpenAlex metadata (exact authors, titles, journals, volumes, pages, DOIs, and arXiv IDs):

```bibtex
% =============================================================================
% R10 Additions: 4D CDT (AJL PRL 2008, Bifurcation Cb, 4D QRC, CDT+YM, CDT-FRG)
% =============================================================================

@article{AmbjornGorlichJurkiewiczLoll2008PRL,
  author        = {Ambj{\o}rn, J. and G{\"o}rlich, A. and Jurkiewicz, J. and Loll, R.},
  title         = {Planckian Birth of the Quantum de {S}itter Universe},
  journal       = {Phys. Rev. Lett.},
  volume        = {100},
  pages         = {091304},
  year          = {2008},
  doi           = {10.1103/PhysRevLett.100.091304},
  eprint        = {0712.2485},
  archivePrefix = {arXiv},
  primaryClass  = {hep-th}
}

@article{CoumbeGizbertStudnickiJurkiewicz2016,
  author        = {Coumbe, D. N. and Gizbert-Studnicki, J. and Jurkiewicz, J.},
  title         = {Exploring the new phase transition of {CDT}},
  journal       = {JHEP},
  volume        = {02},
  pages         = {144},
  year          = {2016},
  doi           = {10.1007/JHEP02(2016)144},
  eprint        = {1510.08672},
  archivePrefix = {arXiv},
  primaryClass  = {hep-th}
}

@article{AmbjornGizbertStudnicki2017Cb,
  author        = {Ambj{\o}rn, J. and Gizbert-Studnicki, J. and G{\"o}rlich, A. and Jurkiewicz, J. and Klitgaard, N. and Loll, R.},
  title         = {Characteristics of the new phase in {CDT}},
  journal       = {Eur. Phys. J. C},
  volume        = {77},
  pages         = {152},
  year          = {2017},
  doi           = {10.1140/epjc/s10052-017-4710-3},
  eprint        = {1610.05245},
  archivePrefix = {arXiv},
  primaryClass  = {hep-th}
}

@article{AmbjornCoumbe2017HigherOrder,
  author        = {Ambj{\o}rn, J. and Coumbe, D. and Gizbert-Studnicki, J. and G{\"o}rlich, A. and Jurkiewicz, J.},
  title         = {New higher-order transition in causal dynamical triangulations},
  journal       = {Phys. Rev. D},
  volume        = {95},
  pages         = {124029},
  year          = {2017},
  doi           = {10.1103/PhysRevD.95.124029},
  eprint        = {1704.04373},
  archivePrefix = {arXiv},
  primaryClass  = {hep-th}
}

@article{Loll2020Review,
  author        = {Loll, R.},
  title         = {Quantum gravity from causal dynamical triangulations: a review},
  journal       = {Class. Quant. Grav.},
  volume        = {37},
  pages         = {013002},
  year          = {2020},
  doi           = {10.1088/1361-6382/ab57c7},
  eprint        = {1905.08669},
  archivePrefix = {arXiv},
  primaryClass  = {hep-th}
}

@article{KlitgaardLoll2020,
  author        = {Klitgaard, N. and Loll, R.},
  title         = {How round is the quantum de {S}itter universe?},
  journal       = {Eur. Phys. J. C},
  volume        = {80},
  pages         = {990},
  year          = {2020},
  doi           = {10.1140/epjc/s10052-020-08569-5},
  eprint        = {2006.06263},
  archivePrefix = {arXiv},
  primaryClass  = {hep-th}
}

@article{LollSilva2023,
  author        = {Loll, R. and Silva, A.},
  title         = {Measuring the homogeneity of the quantum universe},
  journal       = {Phys. Rev. D},
  volume        = {107},
  pages         = {086013},
  year          = {2023},
  doi           = {10.1103/PhysRevD.107.086013},
  eprint        = {2302.10256},
  archivePrefix = {arXiv},
  primaryClass  = {hep-th}
}

@misc{vanderDuinLoll2024,
  author        = {van der Duin, J. and Loll, R.},
  title         = {Curvature Correlators in Nonperturbative {2D} {L}orentzian Quantum Gravity},
  year          = {2024},
  eprint        = {2404.17556},
  archivePrefix = {arXiv},
  primaryClass  = {hep-th}
}

@article{AmbjornGizbertStudnickiGorlichNemeth2024,
  author        = {Ambj{\o}rn, Jan and Gizbert-Studnicki, Jakub and G{\"o}rlich, Andrzej and N{\'e}meth, D{\'a}niel},
  title         = {Is Lattice Quantum Gravity Asymptotically Safe? Making contact between Causal Dynamical Triangulations and the Functional Renormalization Group},
  journal       = {Phys. Rev. D},
  volume        = {110},
  pages         = {126006},
  year          = {2024},
  doi           = {10.1103/PhysRevD.110.126006},
  eprint        = {2408.07808},
  archivePrefix = {arXiv},
  primaryClass  = {hep-th}
}

@article{ClementeDEliaNemethSimonetti2026,
  author        = {Clemente, Giuseppe and D'Elia, Massimo and N{\'e}meth, D{\'a}niel and Simonetti, Gianmarco},
  title         = {{Y}ang--{M}ills topology on four-dimensional triangulations},
  journal       = {Phys. Rev. D},
  volume        = {113},
  pages         = {034511},
  year          = {2026},
  doi           = {10.1103/ljx7-qpqp},
  eprint        = {2411.12668},
  archivePrefix = {arXiv},
  primaryClass  = {hep-lat}
}

@misc{AmbjornLoll2026,
  author        = {Ambj{\o}rn, J. and Loll, R.},
  title         = {Causal Dynamical Triangulations: New Lattice Theory of Quantum Gravity},
  year          = {2026},
  eprint        = {2604.05641},
  archivePrefix = {arXiv},
  primaryClass  = {hep-th}
}

% =============================================================================
% R10 Additions: 5D Anisotropic Lattice Gauge Theory, Orbifolds & BLKTs
% =============================================================================

@article{EjiriKuboMurata2000,
  author        = {Ejiri, Shinji and Kubo, Jisuke and Murata, Michika},
  title         = {A Study on the Non-perturbative Existence of {Y}ang--{M}ills Theories with Large Extra Dimensions},
  journal       = {Phys. Rev. D},
  volume        = {62},
  pages         = {105025},
  year          = {2000},
  doi           = {10.1103/PhysRevD.62.105025},
  eprint        = {hep-ph/0006217},
  archivePrefix = {arXiv}
}

@article{EjiriFujimotoKubo2002,
  author        = {Ejiri, Shinji and Fujimoto, Shouji and Kubo, Jisuke},
  title         = {Scaling Laws and Effective Dimension in Lattice {$SU(2)$} {Y}ang--{M}ills Theory with a Compactified Extra Dimension},
  journal       = {Phys. Rev. D},
  volume        = {66},
  pages         = {036002},
  year          = {2002},
  doi           = {10.1103/PhysRevD.66.036002},
  eprint        = {hep-lat/0204022},
  archivePrefix = {arXiv}
}

@article{DimopoulosFarakosKoutsoumbas2002,
  author        = {Dimopoulos, P. and Farakos, K. and Koutsoumbas, G.},
  title         = {The Phase Diagram for the Anisotropic {$SU(2)$} Adjoint {H}iggs Model in {5D}: Lattice Evidence for Layered Structure},
  journal       = {Phys. Rev. D},
  volume        = {65},
  pages         = {074505},
  year          = {2002},
  doi           = {10.1103/PhysRevD.65.074505},
  eprint        = {hep-lat/0111047},
  archivePrefix = {arXiv}
}

@article{CarenaPontonTaitWagner2003,
  author        = {Carena, Marcela and Pont{\'o}n, Eduardo and Tait, Tim M. P. and Wagner, C. E. M.},
  title         = {Opaque Branes in Warped Backgrounds},
  journal       = {Phys. Rev. D},
  volume        = {67},
  pages         = {096006},
  year          = {2003},
  doi           = {10.1103/PhysRevD.67.096006},
  eprint        = {hep-ph/0212307},
  archivePrefix = {arXiv}
}

@article{deForcrandKurkelaPanero2010,
  author        = {de Forcrand, Philippe and Kurkela, Aleksi and Panero, Marco},
  title         = {The phase diagram of {Y}ang--{M}ills theory with a compact extra dimension},
  journal       = {JHEP},
  volume        = {06},
  pages         = {050},
  year          = {2010},
  doi           = {10.1007/JHEP06(2010)050},
  eprint        = {1003.4643},
  archivePrefix = {arXiv},
  primaryClass  = {hep-lat}
}

@article{KnechtliLuzRago2012,
  author        = {Knechtli, Francesco and Luz, Magdalena and Rago, Antonio},
  title         = {On the phase structure of five-dimensional {$SU(2)$} gauge theories with anisotropic couplings},
  journal       = {Nucl. Phys. B},
  volume        = {856},
  pages         = {74--94},
  year          = {2012},
  doi           = {10.1016/j.nuclphysb.2011.11.001},
  eprint        = {1110.4210},
  archivePrefix = {arXiv},
  primaryClass  = {hep-lat}
}

@article{IrgesKnechtliYoneyama2012,
  author        = {Irges, Nikos and Knechtli, Francesco and Yoneyama, Kyoko},
  title         = {Mean-Field Gauge Interactions in Five Dimensions {II.} The Orbifold},
  journal       = {Nucl. Phys. B},
  volume        = {865},
  pages         = {541--567},
  year          = {2012},
  doi           = {10.1016/j.nuclphysb.2012.08.011},
  eprint        = {1206.4907},
  archivePrefix = {arXiv},
  primaryClass  = {hep-lat}
}

@article{AlbertiIrgesKnechtliMoir2015,
  author        = {Alberti, Maurizio and Irges, Nikos and Knechtli, Francesco and Moir, Graham},
  title         = {Five-Dimensional Gauge--{H}iggs Unification: A {S}tandard {M}odel-Like Spectrum},
  journal       = {JHEP},
  volume        = {09},
  pages         = {159},
  year          = {2015},
  doi           = {10.1007/JHEP09(2015)159},
  eprint        = {1506.06035},
  archivePrefix = {arXiv},
  primaryClass  = {hep-lat}
}

% =============================================================================
% R10 Additions: 2021-2026 Modular S4 x SU(5), Non-Holomorphic & tau Stabilization
% =============================================================================

@article{ZhaoZhang2021,
  author        = {Zhao, Ya and Zhang, Hong-Hao},
  title         = {Adjoint {$SU(5)$} {GUT} model with Modular {$S_4$} Symmetry},
  journal       = {JHEP},
  volume        = {03},
  pages         = {002},
  year          = {2021},
  doi           = {10.1007/JHEP03(2021)002},
  eprint        = {2101.02266},
  archivePrefix = {arXiv},
  primaryClass  = {hep-ph}
}

@article{KingZhou2021,
  author        = {King, Stephen F. and Zhou, Ye-Ling},
  title         = {Twin Modular {$S_4$} with {$SU(5)$} {GUT}},
  journal       = {JHEP},
  volume        = {04},
  pages         = {291},
  year          = {2021},
  doi           = {10.1007/JHEP04(2021)291},
  eprint        = {2103.02633},
  archivePrefix = {arXiv},
  primaryClass  = {hep-ph}
}

@article{DingKingYao2021,
  author        = {Ding, Gui-Jun and King, Stephen F. and Yao, Chang-Yuan},
  title         = {Modular {$S_4 \times SU(5)$} {GUT}},
  journal       = {Phys. Rev. D},
  volume        = {104},
  pages         = {055034},
  year          = {2021},
  doi           = {10.1103/PhysRevD.104.055034},
  eprint        = {2103.16311},
  archivePrefix = {arXiv},
  primaryClass  = {hep-ph}
}

@article{IshiguroKobayashiOtsuka2021,
  author        = {Ishiguro, Keiya and Kobayashi, Tatsuo and Otsuka, Hajime},
  title         = {Landscape of Modular Symmetric Flavor Models},
  journal       = {JHEP},
  volume        = {03},
  pages         = {161},
  year          = {2021},
  doi           = {10.1007/JHEP03(2021)161},
  eprint        = {2011.09154},
  archivePrefix = {arXiv},
  primaryClass  = {hep-ph}
}

@article{LeedomRighiWestphal2023,
  author        = {Leedom, Jacob M. and Righi, Nicole and Westphal, Alexander},
  title         = {Heterotic de {S}itter Beyond Modular Symmetry},
  journal       = {JHEP},
  volume        = {02},
  pages         = {209},
  year          = {2023},
  doi           = {10.1007/JHEP02(2023)209},
  eprint        = {2212.03876},
  archivePrefix = {arXiv},
  primaryClass  = {hep-th}
}

@article{KnappPerez2023,
  author        = {Knapp-Perez, Victor and Liu, Xiang-Gan and Nilles, Hans Peter and Ramos-S{\'a}nchez, Sa{\'u}l and Ratz, Michael},
  title         = {Matter matters in moduli fixing and modular flavor symmetries},
  journal       = {Phys. Lett. B},
  volume        = {844},
  pages         = {138106},
  year          = {2023},
  doi           = {10.1016/j.physletb.2023.138106},
  eprint        = {2304.14437},
  archivePrefix = {arXiv},
  primaryClass  = {hep-ph}
}

@article{DingKing2024Review,
  author        = {Ding, Gui-Jun and King, Stephen F.},
  title         = {Neutrino mass and mixing with modular symmetry},
  journal       = {Rept. Prog. Phys.},
  volume        = {87},
  pages         = {084201},
  year          = {2024},
  doi           = {10.1088/1361-6633/ad52a3},
  eprint        = {2311.09282},
  archivePrefix = {arXiv},
  primaryClass  = {hep-ph}
}

@article{VarzielasKingLevy2024,
  author        = {de Medeiros Varzielas, Ivo and King, Stephen F. and Levy, Miguel},
  title         = {A modular {$SU(5)$} littlest seesaw},
  journal       = {JHEP},
  volume        = {05},
  pages         = {203},
  year          = {2024},
  doi           = {10.1007/JHEP05(2024)203},
  eprint        = {2309.15901},
  archivePrefix = {arXiv},
  primaryClass  = {hep-ph}
}

@article{deAndaKing2024,
  author        = {de Anda, Francisco J. and King, Stephen F.},
  title         = {Orbifold Modular {GUT} of Flavour},
  journal       = {Phys. Rev. D},
  volume        = {109},
  pages         = {095046},
  year          = {2024},
  doi           = {10.1103/PhysRevD.109.095046},
  eprint        = {2312.09010},
  archivePrefix = {arXiv},
  primaryClass  = {hep-ph}
}

@article{HigakiKawamuraKobayashi2024,
  author        = {Higaki, Tetsutaro and Kawamura, Junichiro and Kobayashi, Tatsuo},
  title         = {Finite modular axion and radiative moduli stabilization},
  journal       = {JHEP},
  volume        = {04},
  pages         = {147},
  year          = {2024},
  doi           = {10.1007/JHEP04(2024)147},
  eprint        = {2402.02071},
  archivePrefix = {arXiv},
  primaryClass  = {hep-ph}
}

@article{HigakiKobayashiNasuOtsuka2024,
  author        = {Higaki, Tetsutaro and Kobayashi, Tatsuo and Nasu, Kaito and Otsuka, Hajime},
  title         = {Spontaneous {CP} violation and partially broken modular flavor symmetries},
  journal       = {JHEP},
  volume        = {09},
  pages         = {024},
  year          = {2024},
  doi           = {10.1007/JHEP09(2024)024},
  eprint        = {2405.18813},
  archivePrefix = {arXiv},
  primaryClass  = {hep-ph}
}

@article{QuDing2024NonHolo,
  author        = {Qu, Bu-Yao and Ding, Gui-Jun},
  title         = {Non-holomorphic modular flavor symmetry},
  journal       = {JHEP},
  volume        = {08},
  pages         = {136},
  year          = {2024},
  doi           = {10.1007/JHEP08(2024)136},
  eprint        = {2406.02527},
  archivePrefix = {arXiv},
  primaryClass  = {hep-ph}
}

@article{DingLuPetcovQu2025,
  author        = {Ding, Gui-Jun and Lu, Jun-Nan and Petcov, S. T. and Qu, Bu-Yao},
  title         = {Non-holomorphic modular {$S_4$} lepton flavour models},
  journal       = {JHEP},
  volume        = {01},
  pages         = {191},
  year          = {2025},
  doi           = {10.1007/JHEP01(2025)191},
  eprint        = {2408.15988},
  archivePrefix = {arXiv},
  primaryClass  = {hep-ph}
}

@article{LoualidiMiskaouiNasri2025,
  author        = {Loualidi, Mohamed Amin and Miskaoui, Mohamed and Nasri, Salah},
  title         = {Nonholomorphic {$A_4$} modular invariance for fermion masses and mixing in {$SU(5)$} {GUT}},
  journal       = {Phys. Rev. D},
  volume        = {112},
  pages         = {015008},
  year          = {2025},
  doi           = {10.1103/1py2-cmfx},
  eprint        = {2503.12594},
  archivePrefix = {arXiv},
  primaryClass  = {hep-ph}
}

@article{PetcovTitov2026JUNO,
  author        = {Petcov, S. T. and Titov, A. V.},
  title         = {Viability of {$A_4$}, {$S_4$} and {$A_5$} Flavour Symmetries in Light of the First {JUNO} Result},
  journal       = {Phys. Lett. B},
  volume        = {874},
  pages         = {140295},
  year          = {2026},
  doi           = {10.1016/j.physletb.2026.140295},
  eprint        = {2511.19408},
  archivePrefix = {arXiv},
  primaryClass  = {hep-ph}
}

@misc{ZhangReyimuaji2026,
  author        = {Zhang, Xianshuo and Reyimuaji, Yakefu},
  title         = {An {$SU(5)$} {GUT} with non-holomorphic modular {$S'_4$} symmetry: fermion masses, mixing and leptogenesis},
  year          = {2026},
  eprint        = {2611.11241},
  archivePrefix = {arXiv},
  primaryClass  = {hep-ph}
}

% =============================================================================
% R10 Additions: Clifford Algebra SU(5) / SO(10) Minimal Left Ideals
% =============================================================================

@article{ChisholmFarwell1987,
  author        = {Chisholm, J. S. R. and Farwell, Ruth S.},
  title         = {Electroweak spin gauge theories and the frame field},
  journal       = {J. Phys. A},
  volume        = {20},
  pages         = {6561--6580},
  year          = {1987},
  doi           = {10.1088/0305-4470/20/18/052}
}

@article{ChisholmFarwell1999,
  author        = {Chisholm, J. S. R. and Farwell, Ruth S.},
  title         = {Gauge transformations of spinors within a {C}lifford algebraic structure},
  journal       = {J. Phys. A},
  volume        = {32},
  pages         = {2805--2823},
  year          = {1999},
  doi           = {10.1088/0305-4470/32/15/009}
}

@misc{Dixon1993,
  author        = {Dixon, Geoffrey},
  title         = {Division Algebras, {$(1,9)$}-Space-Time, Matter-Antimatter Mixing},
  year          = {1993},
  eprint        = {hep-th/9303039},
  archivePrefix = {arXiv}
}

@article{BaezHuerta2010,
  author        = {Baez, John C. and Huerta, John},
  title         = {The Algebra of Grand Unified Theories},
  journal       = {Bull. Amer. Math. Soc.},
  volume        = {47},
  pages         = {483--552},
  year          = {2010},
  doi           = {10.1090/S0273-0979-10-01294-2},
  eprint        = {0904.1556},
  archivePrefix = {arXiv},
  primaryClass  = {hep-th}
}

@article{Furey2012Ideals,
  author        = {Furey, C.},
  title         = {Towards a unified theory of ideals},
  journal       = {Phys. Rev. D},
  volume        = {86},
  pages         = {025024},
  year          = {2012},
  doi           = {10.1103/PhysRevD.86.025024},
  eprint        = {1002.1497},
  archivePrefix = {arXiv},
  primaryClass  = {hep-th}
}

@article{Furey2018EPJC,
  author        = {Furey, C.},
  title         = {{$SU(3)_C \times SU(2)_L \times U(1)_Y (\times U(1)_X)$} as a symmetry of division algebraic ladder operators},
  journal       = {Eur. Phys. J. C},
  volume        = {78},
  pages         = {375},
  year          = {2018},
  doi           = {10.1140/epjc/s10052-018-5844-7},
  eprint        = {1806.00612},
  archivePrefix = {arXiv},
  primaryClass  = {hep-ph}
}

@article{FureyHughes2022OneGen,
  author        = {Furey, N. and Hughes, M. J.},
  title         = {One generation of standard model {W}eyl representations as a single copy of {$\mathbb{R}\otimes\mathbb{C}\otimes\mathbb{H}\otimes\mathbb{O}$}},
  journal       = {Phys. Lett. B},
  volume        = {827},
  pages         = {136959},
  year          = {2022},
  doi           = {10.1016/j.physletb.2022.136959},
  eprint        = {2209.13016},
  archivePrefix = {arXiv},
  primaryClass  = {hep-ph}
}

@article{FureyHughes2025Triality,
  author        = {Furey, N. and Hughes, M. J.},
  title         = {Three Generations and a Trio of Trialities},
  journal       = {Phys. Lett. B},
  volume        = {865},
  pages         = {139473},
  year          = {2025},
  doi           = {10.1016/j.physletb.2025.139473},
  eprint        = {2409.17948},
  archivePrefix = {arXiv},
  primaryClass  = {hep-ph}
}

@article{Stoica2018Cl6,
  author        = {Stoica, Ovidiu Cristinel},
  title         = {The {S}tandard {M}odel Algebra -- Leptons, Quarks, and Gauge from the Complex {C}lifford Algebra {$\mathbb{C}\ell_6$}},
  journal       = {Adv. Appl. Clifford Algebras},
  volume        = {28},
  pages         = {52},
  year          = {2018},
  doi           = {10.1007/s00006-018-0869-4},
  eprint        = {1702.04336},
  archivePrefix = {arXiv},
  primaryClass  = {hep-th}
}

@article{TodorovDrenska2018,
  author        = {Todorov, Ivan and Drenska, Svetla},
  title         = {Octonions, exceptional {J}ordan algebra and the role of the group {$F_4$} in particle physics},
  journal       = {Adv. Appl. Clifford Algebras},
  volume        = {28},
  pages         = {82},
  year          = {2018},
  doi           = {10.1007/s00006-018-0899-y},
  eprint        = {1805.06739},
  archivePrefix = {arXiv},
  primaryClass  = {hep-th}
}

@article{GillardGresnigt2019,
  author        = {Gillard, Adam B. and Gresnigt, Niels G.},
  title         = {Three fermion generations with two unbroken gauge symmetries from the complex sedenions},
  journal       = {Eur. Phys. J. C},
  volume        = {79},
  pages         = {446},
  year          = {2019},
  doi           = {10.1140/epjc/s10052-019-6967-1},
  eprint        = {1904.03186},
  archivePrefix = {arXiv},
  primaryClass  = {hep-ph}
}

@article{Gresnigt2020Ideals,
  author        = {Gresnigt, Niels G.},
  title         = {The {S}tandard {M}odel particle content with complete gauge symmetries from the minimal ideals of two {C}lifford algebras},
  journal       = {Eur. Phys. J. C},
  volume        = {80},
  pages         = {583},
  year          = {2020},
  doi           = {10.1140/epjc/s10052-020-8141-1},
  eprint        = {2003.08814},
  archivePrefix = {arXiv},
  primaryClass  = {hep-ph}
}

@article{Lasenby2023Octonions,
  author        = {Lasenby, Anthony},
  title         = {Some recent results for {$SU(3)$} and octonions within the geometric algebra approach to the fundamental forces of nature},
  journal       = {Math. Meth. Appl. Sci.},
  volume        = {47},
  pages         = {1471--1491},
  year          = {2024},
  doi           = {10.1002/mma.8934},
  eprint        = {2202.06733},
  archivePrefix = {arXiv},
  primaryClass  = {math-ph}
}

% =============================================================================
% R10 Additions: Post-Inflationary QCD Axion (N_DW=1) & Warped SU(5) Proton Decay
% =============================================================================

@article{GorghettoHardyVilladoro2021,
  author        = {Gorghetto, Marco and Hardy, Edward and Villadoro, Giovanni},
  title         = {More Axions from Strings},
  journal       = {SciPost Phys.},
  volume        = {10},
  pages         = {050},
  year          = {2021},
  doi           = {10.21468/SciPostPhys.10.2.050},
  eprint        = {2007.04990},
  archivePrefix = {arXiv},
  primaryClass  = {hep-ph}
}

@article{Buschmann2022AMR,
  author        = {Buschmann, Malte and Foster, Joshua W. and Hook, Anson and Peterson, Adam and Willcox, Don E. and Zhang, Weiqun and Safdi, Benjamin R.},
  title         = {Dark matter from axion strings with adaptive mesh refinement},
  journal       = {Nature Commun.},
  volume        = {13},
  pages         = {1049},
  year          = {2022},
  doi           = {10.1038/s41467-022-28669-y},
  eprint        = {2108.05368},
  archivePrefix = {arXiv},
  primaryClass  = {astro-ph.CO}
}

@article{Saikawa2024Axion,
  author        = {Saikawa, Ken'ichi and Redondo, Javier and Vaquero, Alejandro and Kaltschmidt, Mathieu},
  title         = {Spectrum of global string networks and the axion dark matter mass},
  journal       = {JCAP},
  volume        = {10},
  pages         = {043},
  year          = {2024},
  doi           = {10.1088/1475-7516/2024/10/043},
  eprint        = {2401.17253},
  archivePrefix = {arXiv},
  primaryClass  = {hep-ph}
}

@article{Benabou2025AMR,
  author        = {Benabou, Joshua N. and Buschmann, Malte and Foster, Joshua W. and Safdi, Benjamin R.},
  title         = {Axion Mass Prediction from Adaptive Mesh Refinement Cosmological Lattice Simulations},
  journal       = {Phys. Rev. Lett.},
  volume        = {134},
  pages         = {241003},
  year          = {2025},
  doi           = {10.1103/6v21-d6sj},
  eprint        = {2412.08699},
  archivePrefix = {arXiv},
  primaryClass  = {hep-ph}
}

@article{Gopalakrishna2002WarpedProton,
  author        = {Gopalakrishna, Shrihari},
  title         = {Proton Decay due to bulk {$SU(5)$} gauge bosons in the {R}andall--{S}undrum Scenario},
  journal       = {Phys. Rev. D},
  volume        = {66},
  pages         = {024011},
  year          = {2002},
  doi           = {10.1103/PhysRevD.66.024011},
  note          = {Erratum: Phys. Rev. D 69, 089901 (2004), doi:10.1103/PhysRevD.69.089901},
  eprint        = {hep-ph/0202075},
  archivePrefix = {arXiv}
}

@article{GoldbergerNomuraSmith2003,
  author        = {Goldberger, Walter D. and Nomura, Yasunori and Smith, David R.},
  title         = {Warped supersymmetric grand unification},
  journal       = {Phys. Rev. D},
  volume        = {67},
  pages         = {075021},
  year          = {2003},
  doi           = {10.1103/PhysRevD.67.075021},
  eprint        = {hep-ph/0209158},
  archivePrefix = {arXiv}
}

@article{AgasheServant2004,
  author        = {Agashe, Kaustubh and Servant, G{\'e}raldine},
  title         = {Warped Unification, Proton Stability, and Dark Matter},
  journal       = {Phys. Rev. Lett.},
  volume        = {93},
  pages         = {231805},
  year          = {2004},
  doi           = {10.1103/PhysRevLett.93.231805},
  eprint        = {hep-ph/0403143},
  archivePrefix = {arXiv}
}

@article{BhattiproluMartinWells2023,
  author        = {Bhattiprolu, Prudhvi N. and Martin, Stephen P. and Wells, James D.},
  title         = {Statistical significances and projections for proton decay experiments},
  journal       = {Phys. Rev. D},
  volume        = {107},
  pages         = {055016},
  year          = {2023},
  doi           = {10.1103/PhysRevD.107.055016},
  eprint        = {2210.07735},
  archivePrefix = {arXiv},
  primaryClass  = {hep-ph}
}
```

---

## 5. Top-10 Concrete Literature Integration Recommendations for Paper 07 R10 (and the 3-Paper Journal Trilogy)

1. **Fix the $2.5\times$ $G_N/a^2$ Explanation in Section 2.7 (`sec2_gravity_bh.tex` L437) [High Priority — Paper I: Gravity/CDT]:**
   Replace the inaccurate "$N_4$-based vs. $N_{41}$-slice convention" remark with the exact verified decomposition: equilateral $\tilde{\alpha}=1$ ($\tilde{C}_4=0.0524$) vs. AJL/Görlich's $\tilde{\alpha}(\Delta=0.6)=0.5858$ ($\tilde{C}_4=0.01586$, exact factor $1.82\times$) plus the `k1_V3` ($g_1$) vs. `k1_N41` ($k_1$) kinetic factor and finite-volume $8\mathrm{k}$ shift ($\sim 1.38\times$). Also note in Route #2 (`EXP-LP-072B`) that as $\Delta \to 0.10$, $\tilde{\alpha}(\Delta)$ rises toward $1$, so tracking $\tilde{\alpha}(\Delta)$ is required for absolute $a/\ell_{\mathrm{Pl}}$ scaling.
2. **Resolve the $d_S(\sigma)$ "Discrepancy" in Section 2.8 (`sec2_gravity_bh.tex` L500) [Paper I]:**
   Explicitly compare our raw $\sigma \in [40, 200]$ mean ($2.66$–$2.91$) against AJL 2005's exact curve $D_S(\sigma)=4.02 - 119/(54+\sigma)$ evaluated on the same window ($2.75 \to 3.55$, mean $3.25$), clarifying that $4.02 \pm 0.1$ in `hep-th/0505113` is an asymptotic $\sigma \to \infty$ extrapolation from $\sigma_{\max}=400$ starting exclusively on the peak slice.
3. **Anchor Route #2 & Higher-Curvature Discussion to Ambjørn et al. (2024, `2408.07808`) & Clemente et al. (2026, `2411.12668`) [Paper I]:**
   Cite `2408.07808` to show that our `EXP-LP-070` Ray A stall (toward $C_b$, where $\omega^2\Gamma$ remains bounded) vs. `EXP-LP-072B` Route #2 contraction (toward $A$–$C_{\mathrm{dS}}$, where $\omega^2\Gamma \to \infty$) matches the 2024 CDT–FRG scaling theory directly. Cite `2006.06263`, `2302.10256`, `2404.17556`, and `2411.12668` to position our 4D QRC correlators and live $SU(2)/SU(3)$ + DWF on CDT droplets squarely inside the 2024–2026 lattice quantum gravity frontier.
4. **Add Exact $C_b$ Bifurcation Citations & $OP_2$ Benchmark (`1510.08672`, `1610.05245`, `1704.04373`) [Paper I]:**
   Quote $\Delta_{\mathrm{crit}}(\kappa_0=2.2) = 0.22$ ($40\mathrm{k}$) $\to 0.36$ ($160\mathrm{k}$) with $\gamma = 2.71 \pm 0.34$ directly in Section 2.7/2.8, and flag implementing $OP_2$ (odd/even slice vertex-order staggering) as the definitive test of $C_{\mathrm{dS}}$ vs. $C_b$ for the $(5,7)$ trajectory.
5. **Integrate the Full 5D Anisotropic LGT Prior-Art Lineage in Section 3.9 [Paper II: Living 5D Gauge & Flavor]:**
   Cite `EjiriKuboMurata2000`, `EjiriFujimotoKubo2002`, `DimopoulosFarakosKoutsoumbas2002`, `CarenaPontonTaitWagner2003`, `deForcrandKurkelaPanero2010`, `KnechtliLuzRago2012`, `IrgesKnechtliYoneyama2012`, and `AlbertiIrgesKnechtliMoir2015`. Explicitly distinguish static orbifold boundary softening (Irges–Knechtli 2012) from our **genuinely novel dynamical `CliffordCLR` link-stiffness relaxation ($\dot{K}_e \neq 0$) inducing inward first-order peeling avalanches across $SU(5)$ vs. $SO(10)/SO(11)$**.
6. **Insert the Head-to-Head Published $S_4 \times SU(5)$ Benchmark Table into Section 3.10 [Paper II]:**
   Embed Section 3.2's table contrasting Models C1/C2 against `2101.02266`, `2103.02633`, `2103.16311`, `2309.15901`, `2312.09010`, `2503.12594`, and `2611.11241`. Highlight our two unmistakable differentiators: **0 explicit CP phases** (unique in the table) and **16–17 flavor inputs for 19 observables** with a dynamical zero-SUGRA $\tau$ potential.
7. **Connect Zero-SUGRA Flavor Directly to 2024–2026 Non-Holomorphic Modular Symmetry & JUNO First Results [Paper II]:**
   Cite **Qu & Ding (2024, `2406.02527`)**, **Ding, Lu, Petcov & Qu (2025, `2408.15988`)**, **Loualidi et al. (2025, `2503.12594`)**, and **Zhang & Reyimuaji (2026, `2611.11241`)** to show that replacing holomorphic $Y(\tau)$ with polyharmonic Maaß forms provides an exact non-SUSY UV completion for our zero-SUGRA potential; cite **Higaki, Kawamura & Kobayashi (2024, `2402.02071`)** and **Knapp-Perez et al. (2023, `2304.14437`)** for radiative/matter-driven $\tau$ stabilization; and cite **Petcov & Titov (2026, `2511.19408`)** noting that our $\sin^2\theta_{12} = 0.3093$ matches JUNO's first result ($0.3088 \pm 0.0067$) to **$0.07\sigma$**.
8. **Add Full Clifford-GUT Attribution Paragraph in Sections 1.4 & 3.10 [Paper II]:**
   Add `ChisholmFarwell1987`, `ChisholmFarwell1999`, `Dixon1993`, `BaezHuerta2010`, `Furey2012Ideals`, `Furey2018EPJC`, `FureyHughes2022OneGen`, `FureyHughes2025Triality`, `Stoica2018Cl6`, `TodorovDrenska2018`, `GillardGresnigt2019`, `Gresnigt2020Ideals`, and `Lasenby2023Octonions`. Explicitly credit $\Lambda^\bullet(\mathbb{C}^5) \cong \mathbf{1}\oplus\mathbf{10}\oplus\bar{\mathbf{5}}$ to this lineage while isolating `CliffordMotherPrimitive` + `CliffordCLR` + Lean 4 Module 78 + 5D peeling selection as our original dynamical contribution.
9. **Update Post-Inflationary $N_{\mathrm{DW}}=1$ Axion Window & Highlight PQ-Quality Relief in Sections 3.7, 4.4 & 5 [Paper III: Cosmology]:**
   Cite `GorghettoHardyVilladoro2021`, `Buschmann2022AMR`, `Saikawa2024Axion`, and `Benabou2025AMR` to update the active post-inflationary QCD axion target from misalignment-only $3.5$–$83\,\mu\mathrm{eV}$ to **$40$–$450\,\mu\mathrm{eV}$** (MADMAX/ALPHA/BREAD), and explicitly spotlight the major theoretical dividend: lowering $f_a$ to $1.3\times 10^{10}$–$1.4\times 10^{11}\,\mathrm{GeV}$ drops the Planck-suppressed PQ quality bound from $d_{\min}=14$–$15$ to **$d_{\min}=10$–$12$**, resolving the quality tension within Module 73's existing discrete/warped protection!
10. **Position Warped $SU(5)$ Proton Decay Properly & Prepare Clean 3-Paper Trilogy Split:**
    Cite `Gopalakrishna2002WarpedProton`, `GoldbergerNomuraSmith2003`, `AgasheServant2004`, and `BhattiproluMartinWells2023` in Section 3.10 alongside `SuperK2020` and `HyperK2018`. If splitting Paper 07 into a 3-paper journal trilogy, the literature naturally partitions into: **(Paper I — PRD/CQG)** 4D CDT de Sitter, directional QRC, $\mathrm{Riem}^2$ stiffness & curved 5D DWF; **(Paper II — JHEP/PRD)** Living 5D `CliffordCLR` $SU(5)$ peeling, 4-Diamond NSPT+GF/Kirchhoff matching & zero-CP $SU(5)\times S_4$ modular flavor; and **(Paper III — JCAP/PRD)** Early-to-late cosmology, post-inflationary modular PQ axion ($40$–$450\,\mu\mathrm{eV}$), leptogenesis sign lock & Jordan-frame dark energy.

---

## 6. Literature Search Skill Attribution & Source URLs

This audit was executed using the **`literature-search-arxiv`** skill (arXiv API terms: https://info.arxiv.org/help/api/index.html) and **`literature-search-openalex`** skill (OpenAlex terms: https://help.openalex.org/). Always verify the license of retrieved papers for reuse restrictions. Primary sources verified and used:

- **Domain 1 (4D CDT / QRC / RG):** https://arxiv.org/abs/hep-th/0505113 | https://arxiv.org/abs/0712.2485 | https://arxiv.org/abs/0807.4481 | https://arxiv.org/abs/1111.6938 | https://arxiv.org/abs/1405.4585 | https://arxiv.org/abs/1510.08672 | https://arxiv.org/abs/1610.05245 | https://arxiv.org/abs/1704.04373 | https://arxiv.org/abs/1905.08669 | https://arxiv.org/abs/2006.06263 | https://arxiv.org/abs/2102.02217 | https://arxiv.org/abs/2110.11100 | https://arxiv.org/abs/2208.12718 | https://arxiv.org/abs/2302.10256 | https://arxiv.org/abs/2404.17556 | https://arxiv.org/abs/2408.07808 | https://arxiv.org/abs/2411.12668 | https://arxiv.org/abs/2604.05641 *(plus verified non-CDT ID https://arxiv.org/abs/1402.5015)*.
- **Domain 2 (5D Anisotropic LGT / Orbifolds / BLKT):** https://arxiv.org/abs/hep-ph/0006217 | https://arxiv.org/abs/hep-lat/0111047 | https://arxiv.org/abs/hep-lat/0204022 | https://arxiv.org/abs/hep-ph/0212307 | https://arxiv.org/abs/1003.4643 | https://arxiv.org/abs/1110.4210 | https://arxiv.org/abs/1206.4907 | https://arxiv.org/abs/1212.5514 | https://arxiv.org/abs/1312.3142 | https://arxiv.org/abs/1506.06035 | https://arxiv.org/abs/1804.06306 | https://arxiv.org/abs/2004.14856 | https://arxiv.org/abs/hep-lat/9306006.
- **Domain 3 (Modular $S_4\times SU(5)$ & $\tau$ Stabilization):** https://arxiv.org/abs/2011.09154 | https://arxiv.org/abs/2101.02266 | https://arxiv.org/abs/2101.12724 | https://arxiv.org/abs/2103.02633 | https://arxiv.org/abs/2103.16311 | https://arxiv.org/abs/2212.03876 | https://arxiv.org/abs/2304.14437 | https://arxiv.org/abs/2309.15901 | https://arxiv.org/abs/2310.15604 | https://arxiv.org/abs/2311.09282 | https://arxiv.org/abs/2312.09010 | https://arxiv.org/abs/2402.02071 | https://arxiv.org/abs/2405.18813 | https://arxiv.org/abs/2406.02527 | https://arxiv.org/abs/2408.15988 | https://arxiv.org/abs/2503.12594 | https://arxiv.org/abs/2506.19822 | https://arxiv.org/abs/2511.19408 | https://arxiv.org/abs/2601.09542 | https://arxiv.org/abs/2611.11241 | https://arxiv.org/abs/2611.23381.
- **Domain 4 (Clifford `SU(5)`/`SO(10)` Ideals):** https://doi.org/10.1088/0305-4470/20/18/052 | https://doi.org/10.1088/0305-4470/32/15/009 | https://arxiv.org/abs/hep-th/9303039 | https://arxiv.org/abs/0904.1556 | https://arxiv.org/abs/1002.1497 | https://arxiv.org/abs/1702.04336 | https://arxiv.org/abs/1805.06739 | https://arxiv.org/abs/1806.00612 | https://arxiv.org/abs/1904.03186 | https://arxiv.org/abs/2003.08814 | https://arxiv.org/abs/2202.06733 | https://arxiv.org/abs/2206.06912 | https://arxiv.org/abs/2209.13016 | https://arxiv.org/abs/2210.10126 | https://arxiv.org/abs/2306.13098 | https://arxiv.org/abs/2312.12377 | https://arxiv.org/abs/2409.17948 | https://arxiv.org/abs/2604.24795 | https://arxiv.org/abs/2607.18450 | https://arxiv.org/abs/2609.10569.
- **Domain 5 (Post-Inflationary Axions & Proton Decay):** https://arxiv.org/abs/2007.04990 | https://arxiv.org/abs/2108.05368 | https://arxiv.org/abs/2401.17253 | https://arxiv.org/abs/2412.08699 | https://arxiv.org/abs/2502.02398 | https://arxiv.org/abs/2505.15884 | https://arxiv.org/abs/2608.27553 | https://arxiv.org/abs/hep-ph/0108170 | https://arxiv.org/abs/hep-ph/0202075 | https://arxiv.org/abs/hep-ph/0209158 | https://arxiv.org/abs/hep-ph/0403143 | https://arxiv.org/abs/hep-ph/0411254 | https://arxiv.org/abs/2210.07735 | https://arxiv.org/abs/2409.19633 | https://arxiv.org/abs/2604.10975 | https://arxiv.org/abs/2608.30361.

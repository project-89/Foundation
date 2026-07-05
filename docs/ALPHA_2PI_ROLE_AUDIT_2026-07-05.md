# THE α 2/π ROLE-AUDIT — bare coupling or renormalized jump? (2026-07-05)

*Executes the adjudication's α-audit task (EDGE_ADJUDICATION_SPLIT §Adjudication): read WHERE and in
WHICH ROLE 2/π enters the existing α derivation, deciding whether the RG bridge is a REPAIR
(role-error) or a NEW CONNECTION (derivation intact). Done in-loop (read-only; agents unavailable —
spend cap). Evidence = file:line from the α paper + rigor notes. No relabeling is performed here.*

## VERDICT: ROLE-CONSISTENT IN STRUCTURE — 2/π enters in the MARGINALITY role (the universal
## condition), applied to DYNAMICAL couplings via an IMPLICIT identification that is exactly the
## prize's link L1, present but unstated as a hypothesis. The RG bridge is therefore NOT a repair
## of the value and NOT a wholly new connection: it is the EXPLICIT DISCHARGE of an identification
## the derivation already uses implicitly. Plus one discovery (§4).

## 1. The role 2/π actually plays at the skeleton's entry point

The load-bearing entry is the theorem at `paper.tex:741` with proof at `:751-765`:

- **The condition is Kosterlitz vortex MARGINALITY, not a bare-coupling assignment:** the
  vortex-pair free energy `F(R) = (πK_eff − 2)ln(R/a)` (`:753`), with the three-regime analysis —
  confined (K_eff > 2/π), proliferating (K_eff < 2/π), **marginal at K_eff = 2/π: "F = 0 for all R…
  the unique coupling consistent with a single, isolated, stable vortex"** (`:759`). In RG language
  this IS the universal-jump condition — the stiffness value at which a free vortex is marginal.
  **2/π is used in its correct, universal role** — the condition, not somebody's bare lattice number.
- **What it is applied TO is the substrate's own frozen dynamical couplings:** "every bond coupling
  K_ij is then frozen at its unique equilibrium… The BKT free energy is evaluated at these frozen
  couplings" (`:763`, via the PLM-freezing lemma). The paper's K_eff is the actual (bare-local)
  coupling field of the CLR equilibrium — driven TO the marginality value by the dynamics.
- The paper's own honest caveat (`:49`) labels 2/π "the imported Kosterlitz vortex-marginality
  value" — marginality role, again. And the corpus already cites Nelson–Kosterlitz 1977 explicitly
  (`NUMEROLOGY_AUDIT.md:29`; `references.bib:32` "Universal jump in the superfluid density…"), and
  the non-perturbative route **computed the jump**: the Coulomb-gas dielectric "reproduces the
  Nelson–Kosterlitz jump (K_R → 2/π)" (`ALPHA_RIGOR_INVESTIGATION_HANDOFF.md:55`), with
  `VORTEX_VP_SCOPING.md:35` attributing the 29-ppm headline to "the exact R₀⁴(π/4)^… algebra and
  the universal Nelson–Kosterlitz jump."

**So the derivation is NOT naively treating 2/π as a frozen-J lattice's bare critical coupling.**
The v1 edge-memory Column-B result (a frozen-J XY lattice's window excludes 2/π; its bare edge is
≈1.12) does NOT contradict the α derivation — a frozen-J lattice has nothing driving its couplings;
the α claim is specifically about a substrate whose couplings are DYNAMICAL and CLR-driven.

## 2. The precise gap — L1, located exactly

The implicit identification (used, never stated as a hypothesis): **"the frozen local coupling
K_eff that CLR produces IS the stiffness K appearing in the continuum vortex free energy
πK − 2."** The K in `F(R) = (πK − 2)ln(R/a)` is, in the source physics, the RENORMALIZED
(spin-wave-and-pair-dressed) stiffness; the paper evaluates it at the bare-local frozen mean. On a
thermally fluctuating lattice these differ (that is the whole bare-1.12-vs-jump-2/π gap v1
measured). The derivation's implicit defense — available but unmade — is that the CLR equilibrium
is a FROZEN PLM (T→0 / consolidate-phase evaluation), where thermal spin-wave dressing vanishes and
bare ≈ renormalized. **Making that argument precise — under A9′ cycling, at the operating D, with
the vortex present — is exactly link L1 of the prize** (β = K/D, or here K_eff, is an effective
STIFFNESS), now located to a specific equation and a specific missing lemma:
*"stiffness renormalization of the frozen PLM state is O(small) at the operating point."*

## 3. Consequence for the RG bridge + the caveat lines

- **Not a repair:** no role-error erratum is warranted; the marginality role is the right role.
- **Not wholly new:** the bridge DISCHARGES an existing implicit step. The derivation should carry
  one added named hypothesis at `paper.tex:753/763` (and mirrored in the registry LT entries feeding
  it): **[H-STIFF] the frozen-PLM local coupling equals the vortex-free-energy stiffness up to
  corrections small at the operating point** — status HYPOTHESIS until L1 is proven.
- **The guard holds:** "2/π is universal" does NOT bleed into "α is universal" — the chain's own
  opens (l=1 no-go, Wilsonian conventions, LCE matching; per the α-rigor investigation) are
  untouched by the input's role status.

## 4. DISCOVERY (the audit's bonus): the α paper already CONTAINS the Edge Law

`paper.tex:763`: "Since the unconstrained CLR drives K_eff above K_BKT (part i), and the
topological constraint requires K_eff ≤ K_BKT for the vortex to exist (part ii), **the CLR
equilibrium in the single-vortex sector is at the constraint boundary.**" This is — verbatim in
structure — the constrained-ascent pinning this week formalized: CLR-repels (part i = the repel
cert's +0.1192 drift), the legality/topological ceiling (part ii = the band edge / marginality
line), equilibrium ON the boundary (= the KKT boundary branch, μ > 0). **`EDGE_LAW_PINNING_2026-07-04`
+ `KKT.lean` + `BandEdge.lean` are the FORMALIZATION of the α paper's own §(iii) argument** — the
two programs converged on the same law from opposite ends without noticing: the α paper derived it
informally for the single-vortex sector months ago; the foundation kernel-certified its skeleton
this week from the learning side. The unification the adjudication scoped (the homeostat and α
sharing one anchor) is not a speculative bridge between two programs — it is the SAME theorem,
already written twice. What remains is what was always missing from both: L1 (stiffness
identification) and L2 (the dynamics half / T-PD convergence).

## 5. Status ledger

| item | status |
|---|---|
| 2/π's role at the α skeleton entry | MARGINALITY / universal-jump condition — CORRECT ROLE (`paper.tex:753-765`) |
| applied to | CLR-frozen dynamical couplings (PLM-freezing lemma) — the substrate's own K |
| the implicit step | [H-STIFF]: frozen-local K = vortex stiffness — UNSTATED HYPOTHESIS = link L1, now located |
| repair needed? | NO role-error; ADD the named hypothesis line + registry mirror |
| v1 Column-B vs α | CONSISTENT — frozen-J lattice ≠ dynamical-coupling substrate; v1 measured exactly the difference |
| the Edge Law | ALREADY IN THE α PAPER (`:763`) — this week's kernel work formalizes it; L1+L2 remain the two open links |
| α-universality bleed guard | HELD — chain opens (l=1, conventions, LCE) untouched |

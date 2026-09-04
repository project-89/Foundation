# How r has been fixed, and whether it can fall out — an audit (2026-09-03)

- Companion to `READOUT.md` (EXP-LT-218). Reviewer-authored (Claude Fable 5.1, `foundation-intake-scout` lease). DEVELOPMENT tier; no credit.
- Method: four readers over the theorem registry and canon, the pre-protocol journals and sweep scripts, the α paper and its scripts, and the Lean/cert layer; one adversarial refuter completed (the claim "no kernel-checked statement derives r" survived at high confidence); two refuters and the synthesis were cut off by the session limit, so this synthesis is the author's, built from the four reader reports (`referee/r_audit_reader_1..4.md`) and one static computation (`referee/r_candidates_static.txt`).
- Prompted by the lead: "our zero free parameters philosophy means we should not tune r; it should fall out."

## 1. The one thing that is clean: α itself does not use r

Every stage of the α formula, 1/α = R₀(2/π)⁻⁴·(π/4)^{1/√e + α/2π} plus the VP/LCE terms, consumes only K_BKT = 2/π and z = 4 (`paper.tex:865, 1033`; `scripts/alpha_137_verification.py:33-63`; `living_vs_static_alpha.py` contains no r at all). r enters the program in two other places: the CLR simulations that produce the vortex K-field, and the empirical corroboration "K_bulk ≈ 16/π²," which is the consistency condition K_bulk = z·K_BKT² that says the dynamical bulk coupling agrees with the imported K_BKT. That corroboration is what EXP-LT-218 tested, and it is where r matters.

## 2. Every r on record

Nine distinct procedures fix r in the registry and canon; only three are parameter-free Bessel results, and none of those three is an operating point.

| Value | Name and source | How it is fixed | Imports a target? | Status |
|---|---|---|---|---|
| 1.528 | r_c saddle-node (LT-60 Thm 4.1, LT-62/63) | pure SO(3) Bessel geometry | no | PROVED; a phase boundary, not an operating point |
| 2 | tricritical / threshold crossing (LT-60 4.1d) | pure Bessel | no | PROVED |
| 4 | S¹ existence threshold (LT-61 Thm 3.3) | c·R₀(K)·r/2 > 1 needs r > 4 at c=1 | no | PROVED; the code's per-bond 4/r cutoff |
| 4.199 | r_BKT (LT-75 Thm 2.1): mean-field fixed point at K_BKT with full alignment, r = 2K_BKT/R₀(K_BKT) | algebra once K* = K_BKT and c = 1 are assumed | K_BKT (imported) | quoted as 4.18 in LT-105/106/184; exact 4.1993 |
| 4.184 | r_match (LT-106 Route D) | brentq of R₀(K)⁴ = 1/137.036, then r = 2K/R₀ | **1/137.036 (CODATA)** | superseded; the "0.1% coincidence" with 4.18 is 0.36% against 4.1993 at a point where d ln α / d ln r = 42 |
| 5.377 | v_D² = 1/3 crossover r* (LT-105) | numeric, L=8 | no | L-dependent: 5.889 / 5.377 / 5.103 / 4.949 at L = 6 / 8 / 10 / 12, all `converged:false`; 1/L extrapolation ≈ 4.0, 1/L² ≈ 4.65 |
| ≈ 5.82 | first da₁ = 0 crossing (2026-03-01 coarse sweep) | linear interpolation between r = 5.8 and 5.9 | K_cross compared to 8/π² | superseded; the same day's fine logs put the sign change in (5.89, 5.90) |
| 5.8927 | da₁ = 0 crossing, LT-191 dense branch map | spectral ΔΩ zero-crossing at L=8 | no direct target | the only target-free operating point; a cluster (5.8927 / 5.892721 / 5.892665 / 5.893138) across files; `paper.tex:655`'s provenance statement matches no artifact |
| 5.905 | thermodynamic r* (`paper.tex:778-788`) | bisect r until ⟨K⟩_bulk on the chiral profile = 16/π² | **16/π² (hence K_BKT)** | no generating script or log found; the table first appears in commit 306a099c4 |
| 5.885 | "r_derived" (`alpha_137_verification.py` Step 7) | from K_bulk = 16/π² and cos_eff = 2/3 | **16/π²** | computed after α; conflicts with both 5.893 and 5.905 |
| 6.0 | LT-183 / 186 / 184b canon default | legacy knob from the g-2 era | no | the r at which K_eq ≈ 0.87–0.91 |
| 6.925 | "emergent r*" (LT-188, Bipartite CLR) | defined as K_BKT/R₀(K_BKT)² by **setting** K_eq = K_BKT in a bipartite R₀² drive | K_BKT by construction | LT-188 is a **negative** result (K_BKT is not an attractor there); the cert hardcodes 6.92 |
| ≈ 5.90 | r_min existence bound (`paper.tex:186`) | "2 / max(R₀/K) with max ≈ 0.339 at K ≈ 0.97" | circular | **erratum candidate**: R₀(K)/K decreases monotonically from 1/2, so r_min = 4 (the paper's own line 203); 0.339 = 2/5.905 |

Two document-level inconsistencies deserve their own line. K_bulk at the crossing at the same L, r, and threshold is 1.597 ± 0.009 in the 2026-03-06 reconciliation and 1.638 ± 0.005 in the paper and theorem document. And LT-75's SO(3) r_BKT = 2.35 rests on a mis-evaluated Bessel value (I₁(4/π) written as 0.5908; true 0.7746); its own script gives 1.579.

## 3. The two "parameter-free" formulas, and why they disagree

Both are the same algebra. The bulk CLR fixed point is c·R₀(K) = 2K/r, so r = 2K*/(c·R₀(K*)). Everything is in which alignment c the load-bearing bonds are assumed to have and which K* they are required to sit at:

| Alignment assumption | r at K* = K_BKT | Where it appears |
|---|---|---|
| c = 1 (fully aligned) | 4.199 | LT-75 r_BKT |
| c = 2·R₀(K_BKT) = 0.606 | 6.925 | LT-188 "emergent r*", `CLR.lean` header c* ≈ 0.6068 |
| c = R₀(K_BKT) (singly annealed) | 13.85 | the "R₀² drive" of LT-214, self-consistently unstable |
| c = R₀(K_BKT)² (doubly noisy channel, T5) | 45.7 | never written down |
| c = cos_eff = 2/3 with K_bulk = 16/π² | 5.885 | `alpha_137_verification.py` Step 7 |

None of these is a derivation of r. Each is a definition of r given a chosen (c, K*), and K* = K_BKT is itself the program's single imported node. The Lean layer says exactly this: r is a universally quantified real in `clrDrift` and `vonMisesPotential` (`CLR.lean:33-44`); the only r-to-K relation in any statement is a hypothesis binder `hFP : R0 K = 2*K/r` (`ChannelCapacity.lean:139-141`); the literals 6.92, 4.199, 5.905, 5.893, 5.38 occur only in a docstring; and the spine axioms A_H, A_φ, A_K are not Lean declarations at all (`AXIOM_ALLOWLIST.txt:12-19`, comments only). So "r falls out of the axioms" cannot currently be stated in Lean, because the axioms do not exist there to fall out of.

## 4. What each candidate does to the consistency condition

Static per-bond fixed point on the chiral-ring profile, K_bulk over K > 0.1, no dynamics (`referee/r_candidates_static.txt`):

| r | κ = K_bulk / (z·K_BKT²) at L = 8 / 12 / 16 |
|---|---|
| 4.184 / 4.199 | 0.32 / 0.31 / 0.30 and 0.33 / 0.32 / 0.31 |
| 5.38 | 0.84 / 0.84 / 0.84 |
| 5.893 | 1.005 / 0.994 / 0.997 |
| 5.905 | 1.010 / 0.999 / 1.000 |
| 6.0 | 1.03 / 1.03 / 1.03 |
| 6.925 | 1.27 / 1.27 / 1.27 |

The condition holds in a window about 0.1 wide around r ≈ 5.9. The two formulas that carry "no free parameters" in the record miss it by a factor of three on one side and by 27% on the other. The one r that lands it was found by bisecting to the target, and the one target-free r (the da₁ crossing) lands it too, at L = 8, but the LT-105 analogue of that crossing drifts from 5.89 at L = 6 to 4.95 at L = 12 with every run unconverged, and EXP-LT-218 showed the reference convergence flag is structurally unreachable, so its L-stability is unestablished.

## 5. What "r falls out" would require

The logical shape is: a principle P must supply (i) the alignment c of the bond class that carries the coupling and (ii) the coupling K* that class must occupy. The kernel can then prove only the trivial algebra clrDrift = 0 ⇔ r = 2K*/(c·R₀(K*)). The substance is P. Candidates on record:

- **(f1) r as the KKT dual price of a hard coupling budget** (a design-tier note): would make r an output of A_bound, but no statement exists and the only number quoted (6.92) is the LT-188 definition.
- **(f2) Conjecture S, maximize sustainable coherence capital**: the keystone conjecture; evaluated at K = K_BKT, so it imports the node it would need to derive.
- **(f3) Maximum-entropy derivation of K_bulk**: closed negative; reduces to K_BKT marginality.
- **(f4) Stability or existence boundary**: kernel-provable (r_c = 1.528, r = 2, r = 4) and target-free, but these are boundaries of regimes, not the operating point; nothing in the program places the operating point at a boundary except by assumption.
- **(d) da₁ = 0 spectral marginality**: the one target-free operating criterion; empirical at L ≤ 8, L-dependence unresolved, no theorem.

The honest statement is that the program has no principle P written down that selects r without either importing K_BKT (itself imported) or 16/π² (the target). Under the zero-free-parameter philosophy, that makes r a third import alongside 2/π and z = 4, until P exists.

## 6. Recommendation

1. **Write the conditional theorem, not the number.** A Lean node `clr_fixedPoint_ratio : (hFP : c * R0 K = 2 * K / r) → r = 2 * K / (c * R0 K)` with c and K as explicit hypotheses, registered as the only thing the kernel can say about r today. It is trivial, and that is the point: it makes visible that every r on record is this lemma with (c, K*) supplied by hand.
2. **Make the alignment c an observable, not an assumption.** The five candidate c's differ by a factor of 75 in r. EXP-LT-218's run files already contain the per-bond cos Δθ on the dynamic bulk set; the mean alignment of the bulk bonds at the fixed point is measurable and would immediately say which row of the table the dynamics is actually on. That is a one-day, registration-worthy experiment.
3. **Discriminating test for the target-free candidate.** The da₁ = 0 crossing is the only operating criterion that does not look at 16/π². Its L-dependence (the LT-105 analogue drifts 5.89 → 4.95 by L = 12) must be measured under a convergence criterion that can actually fire (the v5 readout recommendation). If r*_da₁(L) drifts, there is no target-free operating point and r is an import; if it plateaus, the plateau value is a prediction the static table can test against κ = 1 without any bisection.
4. **The sentence for the α paper.** "r is not derived. The da₁ = 0 crossing at L = 8 gives r ≈ 5.893, and the thermodynamic value 5.905 is obtained by bisection to 16/π²; the two agree at the 0.2% level at L = 8, and the L-dependence of the crossing is open. Until a selection principle exists, r is an input on the same footing as z = 4 and K_BKT = 2/π."
5. **Errata to file** (text-level, no new physics): `paper.tex:186` r_min ≈ 5.90 (should be 4); the 1.597 versus 1.638 K_bulk discrepancy at the crossing; `paper.tex:655`'s provenance line; LT-75's SO(3) Bessel value; the LT-106 "0.1% coincidence" wording.

On the lead's framing: the philosophy is right, and the record shows the program has felt its pull, since it wrote down the r = 2K/R₀ formula, the bipartite formula, and the KKT idea at different times. What it has not done is choose one and let it be wrong. The static table gives the fastest way to be wrong: any derived r lands κ somewhere in that table, and only one narrow window reproduces the α consistency condition.

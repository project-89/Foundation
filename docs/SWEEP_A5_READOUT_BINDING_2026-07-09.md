# SWEEP A5 — READOUT, MOUTH & BINDING (hostile stage audit)

**HEAD audited:** `8ca17ed` (`git rev-parse HEAD`). **Kernel:** 166 nodes (166 `node_… : NodeMeta`
declarations under `Foundation/`; see §0). **Mode:** read-only. Every factual line is `file:line`-cited
and verified against disk, not against commit messages or the orchestrator's brief (INTEGRITY SCAR).

A stage audit that finds no risk in its stage is a failed audit. This stage carries risk. The headline:
**the readout is not the bottleneck — but the binding token is SUSPECT, the "readout is fine" verdict is
toy-scoped and dependency-fragile, the mouth isomorphism is a demotion wearing a unification's clothes,
and the orchestrator's own DOF number is wrong.**

---

## 0. Integrity pre-checks (disk vs brief)

| claim (brief) | disk | verdict |
|---|---|---|
| kernel 166 | 166 `node_…:NodeMeta` decls (`grep -c`), STATE.md says **122** (stale, refs old HEAD `2749b80`, `STATE.md:6,95`) | **brief right, STATE.md stale** |
| passive-kernel `J0/J1/J2/J3 = 0.379/0.126/0.368/0.854`, chance 0.040, g=1.000 | `out_passive_kernel.log`; `passive_kernel_results.json:VERDICT` — exact | **CONFIRMED** |
| "matched ACTUAL DOF **36/36/36/36**" | `passive_kernel_results.json` per-arm `mouth_dof = 35` all arms; `csp_mouth_dof=(2·B_BAND+1)·M`, feat_dim=6 → **35** | **BRIEF WRONG — it is 35, not 36** |
| ‖ΔK‖=0.274 on ‖K‖=19.156, loss 3.019→2.965 | `medium_training` seed0: dK_norm 0.2738, w_init_norm 19.156, 3.0192→2.9655 | **CONFIRMED** |

The "36/36/36/36" is a misremembered number in the brief. The rig is honest (35, asserted from the actual
trained mouths at `passive_kernel.py:1097,1113`); the summary that quotes it is not. Flag per discipline —
this is exactly the SAME-VALUE-WRONG-OBJECT / unverified-number failure mode the program keeps catching.

---

## (a) READOUT-LEARNED-LINEAR-CEILING — verified, and what actually beats J0

### The token holds (78863ea)
- Forced/physical candidates C1 codeword-direction, C2 matched-filter, C3 eigenmode = **0.487/0.487/0.487**
  at Δ=1, sitting at the parameter-free floor 0.508 ≈ chance; a **learned linear** map reads **0.979**
  (commit `78863ea` body; `READOUT_DIAGNOSIS_2026-07-08.md:91` `lin 0.977`, floor `emg 0.508`).
- **Δ_nl = +0.000** at Δ=1 (`READOUT_DIAGNOSIS:91`): a 14×-parameter nonlinear MLP on the same features
  adds nothing. **The ceiling is NOT nonlinearity** — the discriminating projection must be *fit*, not
  *derived*. Verified.

### The mouth cannot explain J3>J0 — the MEDIUM does
Every passive-kernel arm gets its **own, separately-EP-fit, matched-capacity (DOF 35)** mouth
(`score_headroom_arm`, `passive_kernel.py:1051-1061`; `assert_matched_capacity_headroom` :1112-1114 hard-
asserts identical DOF). The readout is held identical in class and separately optimized per arm, so it
**cannot** be the source of J3(0.854) ≫ J0(0.379). The only variable is the **medium's settled features**:

> A generic random reservoir (swept ρ) produces higher-dimensional, more **linearly separable** settled
> features for the joint-CSP readout than the critical trained Kuramoto lattice, which **over-contracts**
> (participation ratio ≈ 4.4 of 12, `READOUT_DIAGNOSIS:91`; G_emp ≈ 0.055 ≈ 18× contraction,
> `w2_separation_diagnosis_results.json:S2_Gemp_mean`) onto a near-consensus that destroys constraint
> structure. **J3>J0 is a representational-geometry gap in the medium, quantified by the trade-off law
> (§d).** The lattice binds so hard it separates worse than noise.

---

## (b) Mouth-as-lattice isomorphism (2.22e-15) and δ-EP-trainable — verified; what they buy

- **Isomorphism EXACT:** `mouth_lattice_results_smoke.json:mouth_seed0` — `iso_residual = 0.0`
  (argmax level), `iso_logit_residual = 2.220446049250313e-15`. It is the algebraic identity
  `Re⟨W,[cosθ,sinθ]⟩ = Re⟨c,e^{iθ}⟩` (`MOUTH_AS_LATTICE_2026-07-08.md:105`), scale-free, so machine-eps
  residual is expected. **CAVEAT: this is a SMOKE run** (A=2, N_R=5, seed 0 only; the mouth's own accuracy
  ceiling is 0.675, barely off chance 0.5). No full verdict grid committed.
- **δ EP-trainable:** `cc2df87` + `DELTA_QUESTION_2026-07-08.md:18-35` + `delta_ep_check.py` —
  "δ is OUTSIDE EP" is **REFUTED**. Directed real coupling cancels (`DIRECTED_CANCELS`, :131), a Hermitian
  phase `J·e^{iδ}` survives; ∂E/∂δ = −J·sin(ψ−θ−δ) is a genuine derivative, so `finiteTempEP`'s covariance
  identity trains δ exactly as it trains J. Also fixed in STANDING ERRATA. Verified.
- Mouth gradcheck: fd_residual 4.49e-12, twophase 3.68e-11, null_grad 0.0 (`mouth_lattice_smoke`).

**What they buy given PHYSICS-DECORATIVE:** conceptual unification only — one EP law for substrate + mouth
+ ear, magnitudes AND phases. **Zero functional advantage.** The exact-to-2.22e-15 identity is precisely
the statement that the "output-oscillator lattice mouth" *reduces byte-for-byte to a plain fitted linear
head* — the 0.979 ceiling is read "by identity" (`MOUTH_AS_LATTICE:150,408`). Given that a random reservoir
does the settle's native task 2.25× better (PHYSICS-DECORATIVE), the isomorphism is a **demotion dressed
as a unification**: it certifies the mouth as a legitimate EP-trained *linear head*, not that its lattice
nature computes anything. Load-bearing for the narrative ("same matter, one law"); decorative for capability.

---

## (c) RECONCILING THE ARC'S ONE POSITIVE WITH ITS WORST NEGATIVE — binding is SUSPECT

**Are they the same task?** YES. The passive-kernel HEADROOM task is the binding task, verbatim: "the
binding rig's domain … Task construction reproduced from `BINDING_BY_RELAXATION_PREREG:182-231`"
(`PASSIVE_KERNEL_PREREG_2026-07-09.md:100-101,132`). Both are the G2 disjunctive-joint CSP on the L=10
torus with EQUAL/SHIFT bonds, decode free slots, joint-satisfaction scoring, greedy-unsolvable core.

**Are they consistent?** YES, on the thing binding actually measured. Binding's positive = *joint relaxation
beats a fair sequential router* (JOINT_LIFT +0.133, `binding_verdict.log`). Passive-kernel reproduces
exactly this: the settle beats no-settle, N0 0.379 vs N1 0.126, settle_gap +0.253
(`passive_kernel_results.json:flags`). The negative does **not** contradict the lift.

**Was binding ever run against a random-medium null?** **NO.** `grep -niE "reservoir|random.?medium|
random.?coupl" binding_by_relaxation.py` → **NONE FOUND**. Its controls are: `arm_sequential` (fair router,
:487), `shuffle_instance` (destroys task STRUCTURE, keeps couplings, :538), G0 factorized, and an op-point
sweep K∈{0.30,0.90,3.00}. Both arms settle on the *same* `build_scaffold(inst,L,K_int,smap)` medium
(:481,:489). **The medium physics is never nulled against a generic random reservoir.**

**Does the positive survive a random-coupling null?** The passive-kernel IS that null — same task, plus the
N3 reservoir arm binding lacked ("would ANY reservoir do (N0≈N3)? That is the new content",
`PASSIVE_KERNEL_PREREG:123`). **The reservoir wins 2.25×** (J3 0.854 vs J0 0.379), every seed, and — this is
stronger than the headline — **at every ρ**: the reservoir's *worst* sweep point (ρ=1.1, J=0.72) still
crushes N0 (0.36) on all three seeds (`passive_kernel_results.json` per-seed sweeps). So the settle's
joint-constraint-satisfaction is **medium-generic**, not lattice-special.

**VERDICT (per the brief's own rule): FLAG BINDING SUSPECT.** It was never tested against a random-medium
null; the de-facto null (passive-kernel) says a random medium does the *same task better*. The binding
positive survives ONLY as "relaxation > sequential (on ~any recurrent medium)". Its implicit attribution to
the critical/lattice physics — the whole point of the arc — is **refuted by transitivity** through the shared
task. Two independent corroborations that the medium was never the star:
- Binding's own op-point sweep uses a *uniform* Kuramoto (scalar K_int) — its "critical is best" claim is a
  claim about K on one uniform medium, and even that is undercut: N3 at ρ*=0.6 (a *random* reservoir near
  its edge) beats the critical Kuramoto. Criticality-of-Kuramoto is not privileged.
- N2 (shuffled TRAINED K) 0.368 ≈ N0 0.379, ep_gap +0.011: the learned placement/training is itself inert.

**The Lean binding atom is also conditional.** `binding_omegaLimit_subset_critical` /
`kuramoto_binding_omegaLimit_subset_critical` (`BindingRelaxation.lean:112,150`) ride `hflow` — "the standing
Flow-construction frontier", unproven; `binding_unique_critical_of_strictMonoGrad` (:148) is conditional on
`StrictMonoGradOn` (a named convexity binder, "never globally"). So binding is weak on BOTH ends: the formal
convergence is conditional, and the empirical positive is AMBIGUOUS (at critical, G1 lift = **−0.173** —
sequential *beats* joint on one coupled family; `binding_verdict.log`) and now SUSPECT.

---

## (d) The trade-off law reconciles "settle degrades decode while it computes"

Facts (verified from raw JSON, not docs):
- Settle DEGRADES supervised decode **0.986→0.575** (−0.411, 3/3 seeds) and unsupervised recovery
  **0.814→0.053** (`w2_intervention_results.json:means/m1_drive/decode 0.9861`, `m1/decode 0.5747`,
  `m1_drive/recovery 0.8137`, `m1/recovery 0.0527`).
- Settle COMPUTES: on the joint-CSP task it is **3.0× no-settle** (N0/N1 = 0.379/0.126 = 3.01).
- Settle IS a contraction: G_emp ≈ 0.055 (~18×), all op-points (`w2_separation_diagnosis_results.json`).

**Trade-off law** (DERIVED, IFT on Hessian blocks, `BINDING_VS_SEPARATION_2026-07-08.md:98,107-108`):
`G = ‖(H_FF)⁻¹H_FS‖`, `λ_bind = −λ_min(H_FF)`, and **`|λ_bind|·G ≈ ‖H_FS‖`** — binding rate × separation
gain is pinned. The SAME contraction (large λ_bind) that pulls the free slots onto the joint-consistent
fixed point (binding → 3× on CSP) drives G→0 (separation → the −0.411 decode collapse). One operation,
opposite sign, by reciprocity: the settle **spends separation to buy binding**. On a binding-rewarding task
(joint CSP) it wins; on a separation-rewarding task (held-out identity decode) it loses. Consistent.

**But the law does not save the lattice — it convicts it.** The reservoir (N3) does the binding task *better*
while (by its higher PR / lower contraction) sitting at a **better point on the bind–separate frontier**. The
trade-off law explains *why the lattice loses*: the critical Kuramoto operates at an **over-contracted** point
(18×, PR≈4.4), the worst place on the frontier for a task that ultimately needs separable readout. This ties
(d)→(e): the loss is upstream, in the medium's operating point, not in the readout.

---

## (e) BOTTLENECK RISK — is the readout fine and everything upstream broken?

**Direction: yes — the readout stage is not the bottleneck; the medium is.** A learned linear readout
extracts everything *present* (0.979 by identity when info is one hop away); what is missing is that the
settle destroyed the separable structure *before the readout sees it* (0.986→0.575), and a random reservoir
would not have. But this stage still carries three in-stage risks (a punt upstream is not an audit):

1. **"Readout is fine (learned linear suffices)" is SCOPED-TO-TOY.** Δ_nl≈0 is MEASURED at N=28, A=2; the
   derivation doc itself flags that Δ_nl>0 at scale "would reopen the hard fork" (`READOUT_DERIVATION:340-341`).
   Given the program's five scale-sensitivity woundings, "the readout is solved" is a plausible **false
   all-clear**, not a closed wall.
2. **Even at toy scale the readout only works at Δ=1.** The learned-linear *ceiling itself* decays
   0.979→0.877→0.721 as dependency length grows, and at Δ=3 the forced candidates fall to chance
   (`78863ea` body; Δ=3 → UNRESOLVED-INFO-ABSENT). The readout's success tracks the ~1-step passive-carry
   horizon — it is dependency-fragile, not robust.
3. **The mouth-isomorphism / δ results are being used to signal "principled/derived" while they demote the
   mouth to a fitted linear head** (§b), and the isomorphism is single-seed smoke. Risk: an architectural
   coherence claim doing rhetorical work a functional result should do.

**Where the real bottleneck sits (upstream, but named precisely):** the medium over-contracts. Evidence
converges — G_emp≈0.055/18× (W2), PR≈4.4/12 (readout diagnosis), N3≫N0 at joint CSP (passive-kernel), settle
net-lossy 0.986→0.575 (THE BAR). W2_DIAGNOSIS localizes it as rank-1 INPUT-MAP-BOUND + CONTRACTION, requiring
the **ordered** phase (`S3_optimum_is_edge = False`), meaning-gated capacity (`S4_capacity_meaning_gated =
True`, golden Δacc −0.0017). The fix is not a better readout; it is a medium that does not collapse to
consensus.

---

## Divergence touching this stage (DERIVED vs MEASURED)

**The trade-off law's EDGE-LAW corollary is CONTRADICTED by the measured operating point.** The derivation
(`BINDING_VS_SEPARATION:153-159`) places the bind-AND-separate optimum at the **marginal edge** λ_min→0⁺
(under [DRIVE-SOFT-ALIGNMENT]). The W2 measurement finds the optimum in the **stiff ORDERED phase, NOT the
edge** (`w2_separation_diagnosis_results.json:S3_optimum_is_edge = False`; `W2_DIAGNOSIS §5`). The reciprocity
(bind↑⟹separate↓) is confirmed; the *placement* corollary is refuted at toy scale — the [DRIVE-SOFT-ALIGNMENT]
hypothesis appears to fail empirically. This is a live DERIVED-vs-MEASURED gap, not a closed result.

## Disclosed-but-real asymmetry

N3's ρ is swept over {0.6,0.9,1.1,1.3} and `best_rho` is selected by argmax on the **reported test set**
(`passive_kernel.py:1677`, keyed on `n3_sweep[r]["J"]` where J = held-out J from `g2_te` at :1675); N0 is
pinned at K_CRIT=0.90 by doctrine. Pre-registered (`PASSIVE_KERNEL_PREREG` N3 row), so honest — but it gives
the reservoir a test-selected hyperparameter sweep the lattice does not get, inflating the "2.25×" point
estimate. **Direction robust** (reservoir wins at every ρ, §c); **magnitude optimistic.**

## Medium-training near-inertness

N0's "critical trained lattice" moved **1.4%** (‖ΔK‖ 0.274 / ‖K‖ 19.156; loss −1.8%). So PHYSICS-DECORATIVE
is, precisely, "a *barely-trained* near-critical Kuramoto ≤ a tuned reservoir." Cuts both ways: it weakens
"trained lattice" as the refuted object, but N2≈N0 shows training/placement is inert regardless.

---

## Ledger of verified facts (file:line)

| fact | source |
|---|---|
| HEAD 8ca17ed; 166 nodes; STATE.md stale at 122 | `git rev-parse HEAD`; `grep -c node_…:NodeMeta`; `STATE.md:6,95` |
| J 0.379/0.126/0.368/0.854, chance 0.040, g 1.000; DOF **35** | `out_passive_kernel.log`; `passive_kernel_results.json` |
| N3 wins every ρ; worst ρ 0.72≫N0; best_rho test-selected | `passive_kernel_results.json` sweeps; `passive_kernel.py:1674-1678` |
| readout forced 0.487 / learned 0.979 / Δ_nl 0.000; decays 0.979→0.877→0.721 | `78863ea`; `READOUT_DIAGNOSIS:91-92` |
| iso_logit_residual 2.22e-15 (SMOKE, A=2, ceiling 0.675) | `mouth_lattice_results_smoke.json` |
| δ EP-trainable (REFUTED "outside EP") | `cc2df87`; `DELTA_QUESTION:18-35`; `delta_ep_check.py:131` |
| decode 0.9861→0.5747; recovery 0.8137→0.0527 | `w2_intervention_results.json:means` |
| golden 0.1181 vs simprep 0.5382 (Δ 0.4201); G_emp 0.055; edge False | `w2_separation_diagnosis_results.json` |
| trade-off `|λ_bind|·G ≈ ‖H_FS‖` (IFT) | `BINDING_VS_SEPARATION:98,107-108` |
| binding J 0.556, lift +0.133, chance 0.123, AMBIGUOUS; G1 lift −0.173 | `binding_verdict.log` |
| binding has NO reservoir null; both arms same medium | `grep` NONE; `binding_by_relaxation.py:481,489` |
| passive HEADROOM = binding task + N3 null | `PASSIVE_KERNEL_PREREG:100-101,123,132` |
| Lean binding conditional (hflow; StrictMonoGradOn) | `BindingRelaxation.lean:112,148,150` |

**Read-only run. No commits, no lake, no verdict fired.**

# FRESH-CONTEXT REFEREE — the three 2026-07-17 N2 substrate-multistability probes

**Date:** 2026-07-17 · **Role:** adversarial fresh-context referee (no part in producing the
reviewed work). · **Scope:** the three development-tier probes on the N2 steering-substrate thread —
`LM-N2-C9-CONTINUATION` (`continue_c9.py`), `LM-N2-SUBSTRATE-SEARCH` (`substrate_search.py`),
`LM-N2-DYNK-MULTISTABILITY` (`dynk_multistability.py`). · **Mandate:** break the claims where they can
be broken; state precisely what survives. This report emits **NO frozen token** and changes no STATE
verdict — it is the fresh-context referee pass the STATE N2 thread lists as outstanding for all three
`proposed` packets.

All three scripts were re-run from scratch on CPU with their pinned seeds
(`../.venv/bin/python <script> --run`), progress/results files moved aside first so nothing resumed
from cache. **Reproduction is bit-exact.**

---

## Probe 1 — C9 continuation (`continue_c9.py`) · Claim: 4 Lean branches persist as strict minima but merge to ≤2 decoder-distinct basins

### (a) Reproduction — EXACT
Re-ran fresh (wall <2 s). Every one of the 32 continuations converged (`‖g‖∞<1e-7`). Basin table,
λ_min, decoded value-tuples all reproduce to machine precision:

| K_int | intact basins | strict-min | dec-clean | λ_min (intact) | Gershgorin | cut ablation |
|---|---|---|---|---|---|---|
| 0.3 | **2** | 4/4 | 4/4 | 0.0215–0.0243 | −0.30…−0.19 | 1 |
| 0.9 | **0** | 4/4 | 0/4 | 0.0508 | −0.079 | 1 |
| 1.5 | **1** | 4/4 | 4/4 | 0.0777 | ~0 | 1 |
| 3.0 | **1** | 4/4 | 4/4 | 0.1441 | ~0 | 1 |

The doc table is faithful. Cut-edge (tree) ablation collapses to 1 basin at every K_int — reproduced.

### (b) Method attacks
- **Decoder-distinctness metric.** The count is `min(distinct_value_tuples, certified_phase_clusters)`
  — a conservative intersection. Crucially, at K=0.3 the *phase-cluster* count is also 2 (the merge is
  visible in continuous wrapped-phase space at `DISTINCT_PHASE_TOL=0.30 rad`, **before** decoder
  quantisation). So the ≤2 conclusion is **not** a decoder-resolution artifact; a finer decoder cannot
  rescue basins that have already merged in phase. For a *negative* (doomed) claim this is the safe
  direction — the risk a decoder introduces is over-*merging*, and even so the phase clustering
  independently confirms the merge. **Survives.**
- **Float eigvalsh / negative Gershgorin.** The honest-ceiling caveat (Gershgorin −0.19…−0.30 cannot
  certify positivity; only non-interval `eigvalsh` does) is **not load-bearing for this probe's
  conclusion.** The verdict is "too *few* basins," and strictness only helps *count* them; a missed
  near-zero eigenvalue would at worst demote a strict min to non-strict, lowering the count further —
  it cannot manufacture the missing basins. Moreover λ_min here (0.02–0.14) sits 4–5 orders above
  `EIG_TOL=1e-6` and ~14 orders above float noise on a 97×97 O(1) matrix, so the float certificate is
  in fact *far* more trustworthy than the doc's self-deprecation implies **for these comfortable
  gaps**. The instrument ceiling matters for *positive* feasibility claims, not for this negative one.
- **Seeding.** `continue_c9.py` uses exactly **one** unconstrained-site seed per branch
  (`UNCON_SEED+q+5`); no reps. This means "≤2" is scoped to *the four analytic branches*, not "the
  torus has ≤2 basins total" — the script never searches for non-winding basins. This is the correct
  scope for the N2 question (the vehicle IS the analytic branch set), and under-seeding can only
  *undercount*, reinforcing the negative verdict. **Survives, with scope noted.**

### (c) Interpretation
"The 4 branches merge (q∈{−1,0} → one basin, q∈{+1,+2} → another; all four at K≥1.5)" is supported by
both phase-cluster and value-tuple collapse. The cut-edge control cleanly rules out band/medium
artifact. No overreach: the doc explicitly labels this DOOMED-LOOKING, development-tier, no token.

### Verdict: **SOUND** (development-tier, as labeled).
- Strongest surviving claim: the four Lean-proven winding branches merge to ≤2 phase-*and*-decoder-
  distinct full-torus basins — robust because it is a negative result whose one instrument weakness
  (float positivity) points the safe way.
- Most load-bearing weakness: single unconstrained seed per branch and no proof the 4 analytic branches
  exhaust the basin set — correctly scoped, but a frozen negative token should still add ≥5 reps to
  show the ≤2 count is not seed-fragile.

---

## Probe 2 — Substrate search (`substrate_search.py`) · Claim: single rings cap at 3–4 non-robust; two anchored rings give 7–8 robust basins

### (a) Reproduction — EXACT
Re-ran all 30 cells fresh (wall ~90 s). **0/30 basin-count or robust-combo mismatches.** Headline
cells: `axisP_2ring` = 7 basins (3/4 robust combos), `axisP_2ring_K09` = 8 basins (7/9 robust),
`axisP_3ring` = 13 (1/1). Single-ring K-sweep reproduces (4 at K=0.02, 4 at K=0.1, 2 at K=0.3, …).

### (b) Method / interpretation attacks — this probe needs repairs
1. **The headline basin count double-counts non-robust basins.** `n_certified_distinct_basins` is
   computed over **all 50 roots (both reps pooled)**, so a value-tuple that appears in only one of the
   two reps still increments the "7"/"8". The robustness-checked quantity is a *separate* counter,
   `n_combos_certified_robust_across_reps` = **3/4 at K=0.3** and 7/9 at K=0.9. A robust combo maps to
   ~one reproduced basin. **Therefore the robust two-ring basin count is ≤3 at K=0.3 — below the ≥4
   bar** — and only K=0.9 (7 robust) actually clears ≥4 robustly. The readout's "7–8 certified robust
   basins … at two different K_int values (0.3 and 0.9 — i.e. not fine-tuned)" **overstates K=0.3**:
   the raw 7 is not robust; only 3 basins survive both reps there. The genuinely-robust-≥4 result rests
   on **one** coupling (K=0.9), not two.
2. **Topology-vs-size/sampling confound (the strongest attack).** The two-ring cell changes *three*
   things at once versus the single-ring baseline: torus L (10→22, i.e. 100→484 sites), free-var count
   (9→18), and effective seed budget (~4 analytic → 50 continuations). There is **no single-ring
   control at L=22 with 50 seeds**, and no genuinely-decoupled control (two separate tori, or
   K_bridge=0 between the rings' rows). The binding-by-relaxation program's own "~44% of settles land
   in defect basins" (cited in the scout) shows this torus family generically produces many metastable
   states once you have more sites and more seeds. So "topology moves the needle" is **not yet
   distinguished from "a bigger torus with more seeds finds more generic metastable basins."** The doc
   honestly discloses the shared-medium caveat but does not run the control that would attribute the
   jump to topology.
3. **Strict-positivity IS load-bearing here, and it is marginal.** Unlike Probe 1, this is a *positive*
   feasibility signal, so the float-certificate ceiling bites. Two-ring `lambda_min_range` =
   **[0.001, 0.0056]** (K=0.3) and [0.0042, 0.0138] (K=0.9) — the deepest-certified basins have λ_min as
   low as **1e-3**, ~50–100× shallower than the single-ring 0.02–0.14, and `gershgorin_all_positive =
   False` on every cell. 1e-3 is still ~13 orders above float noise, but the margin between "certified
   strict min" and "marginal saddle" is now thin enough that the interval-certification obligation is
   real for these cells specifically (see §Interval feasibility).
4. **Decoder-clean fraction is low** (17/50, 28/50): most seeded combos do not decode cleanly. The doc
   discloses this; it is not fatal (the surviving ones are what is counted) but it means the "basin"
   population is a minority of a heavily-filtered sample.
5. **Minor:** the readout's "every single-ring axis tops out at 3–4 *non-robust*" is imprecise —
   K=0.02 gives 4 basins at **5/5 robust** and K=0.1 gives 4 at 4/5. These are robust-ish 4s. The doc's
   own decode-margin-near-decoupling-limit explanation (K_int=0.02 ≪ K_CONS=2.0) is a *reasonable*
   reason to exclude them as the K→0 free-body limit, but "non-robust" is the wrong word for them; they
   are robust-but-trivial-coupling.

### Verdict: **SOUND-WITH-REPAIRS.**
Reproduction is exact and the single-ring low-multiplicity reconfirmation is solid. The positive
two-ring claim is **real but overstated and unattributed**: (R1) restate as "robust ≥4 at K=0.9 only;
K=0.3 gives 7 raw / 3 robust"; (R2) run the size/sampling and decoupling controls before crediting
"topology"; (R3) interval-certify the marginal (λ_min~1e-3) two-ring minima before any positive token.
- Strongest surviving claim: on this specific L=22 instance, **two anchored rings yield ≥4 robust
  decoder-distinct strict minima at K=0.9 (7 robust combos)** — the first configuration in either
  search to clear ≥4 robustly at all.
- Most load-bearing weakness: no control isolates *topology* from *torus-size + seed-budget*; the "two
  couplings" robustness is really one (K=0.9), and the certified minima are 50–100× shallower than the
  single-ring ones, precisely where the float certificate is weakest.

---

## Probe 3 — DynK multistability (`dynk_multistability.py`) · Claim: Hebbian → 0 basins; gated → 3; prediction (dynK rescues single ring) NOT supported

### (a) Reproduction — EXACT
Re-ran all 9 cells fresh (wall ~40 s). **0/9 mismatches.** Hebbian 0 basins in all 4 cells; gated 3
(K=0.3, both etas) / 2 (K=0.9); two-ring check 3. Faithful to the doc table.

### (b) Attacks
- **Perturb-and-return proxy adequacy.** The instrument change (perturb-and-return replaces the
  free-Hessian certificate, which is ill-posed once K is dynamical) is correctly justified in the
  prereg. The proxy is *weaker* (3 kicks, `THETA_KICK_STD=0.05 rad`, ±10% K, `MAX_OUTER=4000`) — it can
  only *over*-credit stability (miss slow instabilities). Since the result is a *negative* (gated tops
  at 3 < 4), a generous stability proxy makes the negative verdict **stronger**, not weaker: even
  crediting every kick-return, the count is 3. **The negative conclusion survives the weak instrument**
  — same logical structure as Probe 1.
- **Hebbian=0 is confounded by the K_max normalization.** The Hebbian target is `K_max·cos(d)` with
  `K_max = K_CONS = 2.0`, i.e. medium bonds are allowed to grow to full constraint strength. This is
  the maximally-homogenizing choice; "Hebbian destroys all basins" is partly a property of letting K
  saturate at K_CONS, not of Hebbian plasticity per se. The direction (naive alignment-plasticity →
  runaway synchronization) is textbook and plausible, but the *0/8-decoder-clean* magnitude should be
  read as "Hebbian with K_max=K_CONS," not "Hebbian, universally." Flag, not fatal — the probe's live
  conclusion is the gated result, not the Hebbian one.
- **Two-ring under dynK = 3 (vs static 7–8).** Disclosed as under-sampled (8 seeds vs up to 50). The
  `hash((kind,sid))` in the perturb RNG seed (line 221) is Python-salted-hash — non-deterministic
  across interpreter sessions in principle; here `PYTHONHASHSEED` was evidently unset yet results
  reproduced bit-exactly, so in practice the perturb RNG did not affect the *counts* (perturb-return is
  robust to which specific kicks). Worth a note: that one line is not seed-pinned the way the rest of
  the rig is; a frozen rig should replace `hash(...)` with an explicit deterministic hash. **Minor
  clean-rig blemish, no effect on the reported counts.**

### Verdict: **SOUND** (negative, as labeled).
- Strongest surviving claim: adaptive single-ring K does **not** rescue multistability to ≥4 with
  either concrete rule; the gated ceiling is 3 < 4 — robust because it is a negative under a *generous*
  stability proxy.
- Most load-bearing weakness: the Hebbian=0 magnitude is confounded by `K_max=K_CONS` (aggressive
  saturation); and one perturb-RNG seed uses Python's salted `hash()` rather than a pinned stream
  (cosmetic here, but a frozen rig must fix it).

---

## Interval-certification feasibility (the memo's step-6 obligation)

The memo demands an interval-Newton / Krawczyk / exact-LDLᵀ enclosure in place of float `eigvalsh`;
`certs/n2_strict_minima/check.py` fails-closed on `full-n1-continuation` by design. Concrete assessment:

- **Matrix sizes are small.** Free-Hessian is (L²−n_clamp): single ring L=10 → **97×97**; two-ring
  L=22 → **~478×478**; three-ring L=32 → ~1018×1018. All trivially within reach of verified linear
  algebra (verified Cholesky / Rump's `isspd`, INTLAB-style, routinely certifies 10³–10⁴).
- **Two sub-tasks.** (1) **Verified enclosure of the stationary point θ\***: interval-Newton /
  Krawczyk on the 97-dim gradient system. The Jacobian is exactly the Hessian; GD already reaches
  ‖g‖∞<1e-7 with a comfortable spectral gap, which is precisely the regime where a Krawczyk contraction
  closes cheaply. (2) **Verified positive-definiteness** of the interval Hessian evaluated over that
  θ\*-enclosure, with `cos(d_e)` propagated through interval arithmetic (standard). Cost is O(n³) with
  a ~4–10× interval constant — **sub-second at 97×97, seconds at 478×478.**
- **Where it is load-bearing vs not.** For the **negative** verdicts (Probe 1 ≤2, Probe 3 ≤3),
  interval certification is **not needed** — those conclusions do not rest on strict positivity, and
  the single-ring gaps (λ_min 0.02–0.14) are enormous relative to any roundoff. For the **positive**
  two-ring result it **is** the gating step, and it is genuinely non-trivial there because the
  certified minima are shallow (λ_min down to **1e-3**): a rigorous enclosure must show the interval
  Hessian's smallest eigenvalue is bounded **above zero** with the θ\*-uncertainty folded in. Still
  feasible (1e-3 ≫ float noise), but this is the one place the float→interval upgrade could in
  principle flip a marginal basin.
- **Bottom line: FEASIBLE and cheap** (compute is not the blocker; matrices are ≤10³). The blocker is
  **engineering**: wiring a verified-Newton enclosure of θ\* into `check.py` and swapping `eigvalsh`
  for a verified SPD test. Estimated a few hundred lines + a verified-arithmetic dependency (mpmath
  interval / INTLAB-equivalent); **hours-to-days, not weeks.** Recommended order: certify the two-ring
  K=0.9 minima first (that is the only positive result worth freezing), not the negatives.

---

## Costed upgrade list (to reach frozen-token-ready)

| # | Probe | Fix | Cost |
|---|---|---|---|
| U1 | C9 | Add ≥5 unconstrained-site reps per branch; confirm ≤2 count is seed-stable | ~10 min compute (script already deterministic; add rep loop) |
| U2 | C9 | State scope explicitly: "≤2 *among the 4 analytic branches*," not "torus has ≤2 basins" | doc edit |
| U3 | Substrate | **Restate headline: robust ≥4 at K=0.9 only (7 robust); K=0.3 = 7 raw / 3 robust (< bar)** | doc edit — highest priority |
| U4 | Substrate | Single-ring-at-L=22-with-50-seeds control + decoupled (K_bridge=0 / two-tori) control, to attribute the jump to topology vs size/sampling | ~10 min compute each (reuse rig) |
| U5 | Substrate | Raise `N_REPS` to ≥5 on the two-ring cells; report robust-basin count as the headline, not pooled-tuple count | ~5 min compute |
| U6 | Substrate | Interval-certify the two-ring K=0.9 minima (λ_min~1e-3) | engineering, hours–days (see above) |
| U7 | DynK | Re-run Hebbian with `K_max < K_CONS` (e.g. 0.5, 1.0) to separate "Hebbian" from "K saturates at K_CONS" | ~5 min compute |
| U8 | DynK | Replace the `hash((kind,sid))` perturb-RNG seed (line 221) with a pinned deterministic hash | 1-line fix |

---

## Summary of verdicts

| Probe | Verdict | Reproduction |
|---|---|---|
| 1 · C9 continuation | **SOUND** (development-tier negative, as labeled) | bit-exact |
| 2 · Substrate search | **SOUND-WITH-REPAIRS** (U3, U4, U6) | bit-exact (30/30 cells) |
| 3 · DynK multistability | **SOUND** (development-tier negative, as labeled) | bit-exact (9/9 cells) |

None of the three claims to be more than a disclosed development readout; all three honor that scope,
emit no token, and reproduce exactly. The **negative** probes (1, 3) are the more secure — their one
shared instrument weakness (float strictness) points the harmless way for a negative. The **positive**
probe (2) is where the load is: its ≥4-robust result is genuine but rests on **one** coupling (K=0.9),
on shallow (λ_min~1e-3) minima where float certification is weakest, and is **not yet controlled**
against the mundane explanation that a bigger torus with more seeds simply finds more generic
metastable basins.

*Referee reproduction artifacts (bit-exact reruns + diffs) retained in the session scratchpad. This
report follows the standalone-doc practice of `docs/referee_transcripts/`; it changes no STATE.md
verdict, per the referee/author separation.*

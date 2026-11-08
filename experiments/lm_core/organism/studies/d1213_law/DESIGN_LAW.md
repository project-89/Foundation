<!-- The depth law's design, drafted 2026-11-08 02:00-03:30 by a design agent (workflow wf_20a66abc-b48) from three
maps (the code, the Lean canon, the measured data; kept in foundation-runs/d1213/maps). Reviewed and AMENDED by DESIGN
11.214, which is the preregistration: where this file and 11.214 differ, 11.214 rules (registers 128, PER_COMBO up to
256, the domain 16-32 without the edge cell, 8 fresh seeds x 1 path, levers deferred). -->

# d1213 design: the depth law, its certificate, and the ladder that tests it (stage 2 closure, DESIGN 11.213)

Written 2026-11-08 ~02:00-03:30 MST, read-only. Nothing was simulated, committed or pushed; nothing under foundation-organism,
foundation-runs or Rung0_Substrate was written. Inputs: the three maps in this folder (map_code.md, map_canon.md,
map_data.md), checked against the code, the Lean source and DESIGN where it mattered (section 5). One new light,
single-thread numpy pass over SAVED traces (folder `design_work/`, section 5) adds the measurement the design turns on.

Paths: `org/` = /Users/parzival/workspace/foundation-organism/experiments/lm_core/organism/; `DESIGN` =
/Users/parzival/workspace/foundation-organism/experiments/lm_core/nursery_gate_v0/v15/DESIGN.md; `Lean/` =
/Users/parzival/workspace/foundation-lean-integrate2/Foundation/Rung0_Substrate/ at HEAD 5e2b7fcfd (2026-11-07 22:57).
A bare `NNNN` is a line of org/organism.py. `File.lean:N` is the declaration line (map_canon.md, spot-checked: section 5.3).

---------------------------------------------------------------------------------------------------------------------
## 0. Summary

1. **The chain.** accuracy >= q * P(winner is a right-class home) [definitional]; P(right-class winner) from each home's
   onset match through the bar map's plateaus and the two-racer probit with a union bound [NEW, from RaceLead,
   RaceNoise, EvidenceGatedScaling]; each home's mean match from an EXACT two-mode law of a delta row on K contexts with
   a shared part [NEW]: contrast own - other = `meanMatch (eta s0/K) 2 k`, slow rate per write eta s^2/(K-1) with s^2 the
   between-context share; the match noise from the NLMS energy relation, resting excess error `RowAveraging.varFixed eta
   J_min` = eta J_min/(2-eta) [NEW]; the reading's reach from `AdaptationHorizon.per_band_reach` and one band per factor 3
   of depth [NEW corollary of `BellTransport.horizon_logspaced`].
2. **New measurement (saved traces, 47 runs).** The LMS mean of a class row trained on the organism's OWN evaluation
   readings learns at 0.92-1.00 x eta s^2/(K-1) in every K-family cell (FCXP0K, FCXP0KB, FCXPB1; 32-128 back): the
   two-mode rate holds on real readings (L1 -> L2 validated). The organism's rows reach the contrast that mean reaches in
   only eps = 4-14% of their available writes, and eps falls x0.60-0.69 per doubling of depth at the fixed budget
   (P = 96), while the share falls only x0.79-0.91. Accuracy is close to one function of the rows' learned fraction u
   across depths: acc = 0.27 + 1.34 u over 28 plain-race V16 runs (Spearman +0.83, residual sd 0.092 ~ the path noise);
   adding log2 D lowers the residual only to 0.087.
3. **So the law's training axis is P*(D) = L / (8 eps(D) eta s^2(D)/(K-1)), and beta = 2(a + a_eps)** with a the share's
   exponent (2a = 0.14-0.31 measured, K family) and a_eps the efficiency's (0 if eps depends only on the stage of
   learning; ~0.3 if on depth). Prior, written now: beta = 0.55 +- 0.25; P*(64) for 0.80 = 190 (140-280) per combination.
4. **Regimes, as built** (section 1.9): the rows' mean convergence binds (at P = 96 from D ~ 19 for 0.80); the gain floor
   is a LAG, not a cap (the right home leaves the floor at u = 0.13-0.26, i.e. P_lag ~ 50-100 at 64 back); the fixed-step
   noise floor sets the ASYMPTOTE, not a depth cost (sigma_inf = sqrt(J_min/3) = 0.27-0.31 for FCXP0K, 0.20-0.23 for
   FCXP0KB; J_min flat in depth 32-128); slots sit at the edge (53-63 of 64) at every depth in V16; the wall: FCX and
   FCXP0 read nothing of a <= 6-floor strike at D >= 180 (exact), FCXP0K/KB are guaranteed to D = 304 (cap 871).
5. **The closed arm FCX cannot scale** (the wall, whatever the training, step and registers; FCXP0 already reads chance
   at 128 back). **Smallest change: per-band slow averages (adapt_clock 1/3) with the read prior off = FCXP0K** (two
   constants of audited physical forms); its reach law is `bands_for_depth`. Within the 6-band reach the as-built
   readout scales polynomially; beyond D = 304 it needs one band per x3 of depth.
6. **Certificate** (section 1.8): bands B(D) = max(6, 1 + ceil(log3((D-1)/1.25))); eta = 1/2 while sigma_inf stays below the
   lift headroom; R = 64 fixed in V16 (registers are not a monotone resource here); P(D) = ceil(L/(8 x(D))) ~ D^beta;
   answer writes per home >= n_ans*. The Lean bound is conservative (single right home, sub-Gaussian): P_cert = 3.3 x
   P_emp at the as-built constants; both scale as D^beta.
7. **Correction to DESIGN 11.213's "Why".** `ReadingBudget.as_built_cost` (>= 3x the writes) needs s64 <= s32/3; the arms
   actually run at 64 back have s^2 ratio 0.87-0.89 (FCXP0KB R128 32->64; FCXP0K 64->128). Their shortfall at P = 96 is
   the training efficiency eps, not the share.
8. **Ladder.** Arm FCXP0K (justified in 3.1; needs a new audit judge: judge_c6p385.py requires read_pool_prior 0.5);
   vocabulary world V16; R = 64; depths 16, 24, 32 (law domain) + 8 (edge); one P = 384 run per (depth, seed, noise tag)
   evaluated at checkpoints P = 24, 48, 96, 192, 384; seeds 105, 106 x noise tags 0, 1, 2; levers at D16 (row_rate 1/4,
   128 registers, read prior 0.5); a checkpoint-validity check; confirmation at 64 back at the fitted P* (dev 105-106 x 3
   tags, + 2 P* bracket, + the existing P96 runs as a free retrodiction), then fresh seeds 1301-1304 x 3 tags; optional
   128 back.
9. **Cost** (measured 0.102 s per training presentation at R64): closure-critical 277 lane-h (~35 h on 8 lanes); levers
   64; guards 20; optional 128 back 111. Order: one noise path of every ladder cell first (full surface by ~16:30), then
   paths 1-2, fit ~03:00 11-09, dev confirmation ~10:00 11-09, fresh ~01:30 11-10.

---------------------------------------------------------------------------------------------------------------------
## 1. THE LAW

### 1.0 Setting and the as-built constants (FCXP0K; FCX where it differs)

| quantity | value | source |
|---|---|---|
| world | K = 8 contexts, T = 2 targets, 4 answer classes (k mod 4), chance 1/4; PER_COMBO P trials per (context, target); 8P target trials per target | org/worlds.py:171-190; map_code 0 |
| V16 fillers | ONE fixed sequence per seed, the same on every trial; depth D uses its first D - 1 positions; distinct items (seeds 105/106): D8 6/7, D16 9/12, D24 13/13, D32 16/14, D64 16/15 | studies/d388_vocab/history_world_vocab.py:1-40; design_work/vocab_distinct.out |
| row rule | delta, W <- W + eta (y - W.a) a on the unit onset tag (own bells zeroed), eta = row_rate 1/2, y = +-1 | 3233-3296 (checked) |
| labels | family credit: every sure (c >= 0.4, key match >= bar) family member: +1 if its answer = the rewarded action, -1 if rewarded and not; on a failure -1 only if its answer = the produced action; never a wrong label | 1886-1887, 2230-2262; `FamilyCredit.label_exact` (FamilyCredit.lean:71) |
| bar gain | g(m) = 0.85 + 0.55 clip((m-0.15)/0.15) - 0.25 clip((-m-0.15)/0.15): floor 0.60 (m <= -0.30), neutral 0.85 (\|m\| <= 0.15), lift 1.40 (m >= 0.30) | 3112-3127 (checked) |
| race | drive ~ D0 k g, D0 = 31.5, key match k ~ 0.71 (siblings 1-2% apart); winner = argmax of window-mean amplitude; lit rate mu in (9, 9.1), sigma^2 = 4T = 1/5 | 3574-3611, 3755-3761 (checked); `SiblingFold.organism_ceiling` (:50); `RaceNoise.lit_rate_at_threshold` (:510) |
| reading | pooled, floored (3 thermal sd), prior 0 (FCX: 0.5), per-band slow average alpha_b = min(1/100, r_b/6) per onset (FCX: 1/100 shared) | 2973-2998, 3063-3081 (checked) |
| bands | 6, nominal rates 3^-b per presentation, effective e-fold 2 x 3^b onsets | org 1045, 1121; `AdaptationHorizon.as_built_slowest_band` (:266) |
| registers | 64 (bank 384) | CORE |

### 1.1 The chain and what is new

```
 L1  reading: share s^2(D) at TRAINING target onsets; walls; bands      [canon walls + NEW bands_for_depth; s^2 measured]
      |  x = eps . eta . s^2/(K-1)   (eps = training efficiency, measured)
 L2  rows: u(P,D) = 1 - (1 - x)^(8P)  own = -1/2 + (3/2) u (+fast mode), other <= -(1+u)/2 (+fast mode)   [NEW twoMode]
      |  noise: resting excess error eta J_min/(2-eta) = RowAveraging.varFixed eta J_min                  [NEW energy]
 L3  bar gain plateaus -> drive gap -> race: P(winner in R) >= 1 - F_R - F_W - F_race                       [NEW, canon race]
 L4  acc >= q(n_ans) . P(winner in R)                                                [definitional; q measured (G7 open)]
```
Depth enters ONLY through s^2(D), eps(D) and the walls; registers through n_W (wrong homes) and eps; step size through x
and the noise; training through 8P. Section 5 shows the data support depth acting through u.

### 1.2 Definitions (G0, G9; definitional)

```lean
namespace Foundation.Rung0.DepthLaw                       -- proposed file Lean/DepthLaw.lean (NEW)
open Foundation.Rung0

/-- The bar gain, organism.py:3118-3120. -/
noncomputable def barGain (θ w n up g m : ℝ) : ℝ :=
  n + (1 + up - n) * min 1 (max 0 ((m - θ) / w)) - (n - (1 - g)) * min 1 (max 0 ((-m - θ) / w))
/-- As built: gain_bar = gain_ramp = 3/20, neutral 17/20, gain_up = context_gain = 2/5. -/
noncomputable def gainAB : ℝ → ℝ := barGain (3/20) (3/20) (17/20) (2/5) (2/5)

/-- The LMS MEAN of a delta row with contexts drawn uniformly (ReadingBudget's matchStep, all directions at once). -/
noncomputable def meanRow {E : Type*} [NormedAddCommGroup E] [InnerProductSpace ℝ E] {K : ℕ}
    (η : ℝ) (a : Fin K → E) (y : Fin K → ℝ) : ℕ → E
  | 0 => 0
  | k + 1 => meanRow η a y k + (η / K) • ∑ c, (y c - ⟪meanRow η a y k, a c⟫_ℝ) • a c

/-- Training bookkeeping (G9): a home sure from the first trial gets one labelled write per target trial: 8 P. -/
def availWrites (P : ℕ) : ℕ := 8 * P
```

### 1.3 Link L1: the reading

Canon (used as is):
- `AdaptationHorizon.as_built_horizon` (AdaptationHorizon.lean:222): with the shared clock alpha = 1/100 no strike of at
  most 6 floors is readable at onset >= 179. **FCX and FCXP0 read nothing of such a strike at D >= 180** (the 6-floor
  bound is the file's receipt; the cliff moves as log(A/theta)/alpha with the strike-to-floor ratio).
- `AdaptationHorizon.per_band_reach` (:240): a band with its own average alpha = r/c reads every n with
  n r (1+c) < c (1 - theta/A); readable n obey r n <= log(A/theta) and r n <= c log(A/theta).
- `AdaptationHorizon.as_built_slowest_band` (:266): FCXP0K/KB readable at every onset <= 303 (strike >= 6 floors).
- `BellTransport.horizon_logspaced` (BellTransport.lean:120): the next slower band's horizon is rho times longer.
- `PooledReading.pooled_share_ge` (PooledReading.lean:57) with `SoftCeilingBank.orbit_norm_le` (:85) and
  `AdaptationHorizon.dev_ge` (:200): a positive lower bound on the deciding bell's pooled share (map_canon B2). It is a
  guarantee of positivity, far from tight (bell ceiling 16 ~ 120 thermal units); the law uses the MEASURED share.

**NEW `bands_for_depth`** (derivable; 30 lines):
```lean
theorem bands_for_depth {A θ : ℝ} (hθ : 0 < θ) (hA : 6 * θ ≤ A) {B D : ℕ} (hB : 1 ≤ B)
    (hD : ((D : ℝ) - 1) < 5 / 4 * 3 ^ (B - 1)) :
    θ < AdaptationHorizon.dev A (Real.exp (-(1 / (2 * 3 ^ (B - 1))))) ((1 / (2 * 3 ^ (B - 1))) / 3) (D - 1)
```
Proof: `per_band_reach` with r = 1/(2 3^(B-1)), c = 3: the guarantee n r 4 < 3 (5/6) is n < (5/4) 3^(B-1); A >= 6 theta
gives 1 - theta/A >= 5/6. B = 6 gives n <= 303 (= `as_built_slowest_band`). Hence the certificate's bands
**B(D) = max(6, 1 + ceil(log3((D - 1)/1.25)))**: 6 bands to D = 304, 7 to 912, 8 to 2,734. Necessary side (same theorem):
any readable strike has n <= 2 3^(B-1) log 6 (871 at B = 6).

**Hypothesis H1 (measured, per cell): s^2(D) >= s2_0 (D/D_0)^(-2a)**, s^2 the between-context power share of the
reading at TRAINING target onsets (what the rows learn from). Measured so far only at evaluation onsets: K family
2a = 0.14 (FCXP0K 64->128), 0.31 (FCXP0KB R64 64->128), 0.24 (FCXP0KB R128 32->64); pooled a = 0.13 [0.06, 0.20]
(map_data 5.4). FCXP0 (shared clock) 2a = 0.51 (32->64), 2.25 (64->128: the wall). The reading at 8-24 back in this arm
is unmeasured (no trace).

### 1.4 Link L2: the rows

**NEW `twoMode_mean` (the key new theorem; derivable, ~150 lines).**
```lean
variable {E : Type*} [NormedAddCommGroup E] [InnerProductSpace ℝ E] {K : ℕ}
theorem twoMode_mean (hK : 0 < K) (η Γ s0 : ℝ) (hΓ : 0 ≤ Γ) (hs : 0 ≤ s0) (e : E) (u : Fin K → E)
    (he : ⟪e, e⟫_ℝ = 1) (heu : ∀ c, ⟪e, u c⟫_ℝ = 0) (hu : ∀ c c', ⟪u c, u c'⟫_ℝ = if c = c' then 1 else 0)
    (y : Fin K → ℝ) (c : Fin K) (k : ℕ) :
    let a : Fin K → E := fun c => Real.sqrt Γ • e + Real.sqrt s0 • u c
    let ybar := (∑ c', y c') / K
    ⟪meanRow η a y k, a c⟫_ℝ = ybar * (1 - (1 - η * (Γ + s0 / K)) ^ k) + (y c - ybar) * (1 - (1 - η * s0 / K) ^ k)
```
Proof sketch. (i) Gram: ⟪a c, a c'⟫ = Gamma + s0 [c = c'] (bilinearity; cf. `MarkingSpread.shared_overlap`, :80).
(ii) m_k(c) := ⟪meanRow k, a c⟫ obeys m_{k+1}(c) = m_k(c) + eta Gamma (ybar - mbar_k) + (eta s0/K)(y c - m_k c).
(iii) Averaging over c: mbar_{k+1} = matchStep (eta (Gamma + s0/K)) ybar mbar_k, so by `ReadingBudget.matchStep_iterate`
(ReadingBudget.lean:102) mbar_k = ybar (1 - (1 - eta(Gamma + s0/K))^k). (iv) d_k(c) = m_k(c) - mbar_k obeys
d_{k+1} = matchStep (eta s0/K) (y c - ybar) d_k, hence d_k = (y c - ybar)(1 - (1 - eta s0/K)^k). (v) m = mbar + d. Exact
for every eta (no smallness); it converges iff 0 < eta (Gamma + s0/K) < 2. **i.i.d. version (`twoMode_mean_iid`, NEW):**
for readings a = sqrt(Gamma) e + sqrt(s0) u_c + xi, contexts i.i.d. uniform, xi independent, mean zero and orthogonal to
span{e, u}, the expected row E[W_k] obeys the same recursion exactly (W_k is independent of the k-th reading), so the
formula holds for E⟪W_k, a_c⟫. The xi part only adds to the noise (below).

**NEW `twoMode_classes` and `lift_writes` (corollaries).** K = 8, labels +1 on the home's 2 contexts, -1 on the 6 others
(ybar = -1/2; y - ybar = 3/2 or -1/2); write r_f = 1 - eta(Gamma + s0/8), r_s = 1 - eta s0/8, u_k = 1 - r_s^k:
```lean
theorem twoMode_classes ... :
    own k - other k = ReadingBudget.meanMatch (η * s0 / 8) 2 k ∧
    (0 ≤ r_f → r_f ≤ 1 → -1/2 + ReadingBudget.meanMatch (η * s0 / 8) (3/2) k ≤ own k) ∧
    other k = -1 + (r_f ^ k + r_s ^ k) / 2
theorem lift_writes {θ : ℝ} (h1 : -1/2 < θ) (h2 : θ < 1) (hx0 : 0 < η * s0 / 8) (hx1 : η * s0 / 8 < 1) (hf : 0 ≤ r_f ∧ r_f ≤ 1)
    (k : ℕ) (hk : ReadingBudget.writesNeeded (3/2) (θ + 1/2) (η * s0 / 8) ≤ k) : θ ≤ own k
```
Proof: substitute ybar into `twoMode_mean`; `lift_writes` from `ReadingBudget.writesNeeded_iff` (:165). Consequences:
the wrong homes' mean starts at -1/2 and falls to -1 (always on the floor once r_f^k <= 2/5, i.e. after ~3 writes at
Gamma ~ 0.7); the right home's mean rises from -1/2 to +1 and **reaches the lift edge 3/10 after
writesNeeded (3/2) (4/5) x = log(15/7)/(-log(1 - x)) ~ 0.762/x writes**, x = eta s0/8 (152 writes, 19 per context, at
s0 = 0.08, eta = 1/2). As k -> infinity own -> +1 at ANY s0 > 0: **the gain floor delays, it does not cap**.

**NEW `betweenShare_eq` (definitional algebra).** For unit readings of this form with uniform contexts the between-context
power share (map_data's s2, info_phase.py `power_split`) is s^2 = ((K-1)/K) s0, so **x = eta s0/K = eta s^2/(K-1)**.
Validated on the organism's own readings (section 5.1): the held-out LMS-mean rate x_read = (0.92-1.00) eta s^2/7 in
FCXP0K, FCXP0KB and FCXPB1 at 32-128 back; 0.92-1.05 in FCXP0 above its wall (V16 32 and 64 back, the 32-item world);
1.13 at FCXP0's wall (128 back, s^2 0.013); only the degenerate FC64 (prior 0.5, chance) is far off (0.49). Complex rows (FCXP0KB) learn at the same rate per unit share: `PhaseRead.complex_lms` (PhaseRead.lean:518).

**NEW `nlms_energy` and `nlms_steady` (G3; derivable, ~40 lines).**
```lean
theorem nlms_energy (W Wstar a : E) (η y : ℝ) (ha : ‖a‖ = 1) :
    let ea := ⟪Wstar - W, a⟫_ℝ; let v := y - ⟪Wstar, a⟫_ℝ
    ‖Wstar - MarkingSpread.deltaStep W a η y‖ ^ 2 = ‖Wstar - W‖ ^ 2 - 2 * η * (ea + v) * ea + η ^ 2 * (ea + v) ^ 2
theorem nlms_steady {η m c J : ℝ} (h0 : 0 < η) (h2 : η < 2)
    (hstat : 0 = -2 * η * (m + c) + η ^ 2 * (m + 2 * c + J)) (horth : c = 0) :
    m = RowAveraging.varFixed η J          -- = η J / (2 - η)
```
`nlms_energy` is exact algebra (W* - W' = (W* - W) - eta(ea + v) a). `nlms_steady` is its expectation at stationarity
(m = E ea^2 the a-priori excess error, c = E[ea v], J = E v^2 = J_min): the delta rule's resting excess error **equals**
`RowAveraging.varFixed eta J_min` (RowAveraging.lean:49), which bridges RowAveraging's leaky-average model to the delta
rule (map_canon c5's "two row models"). As built (eta = 1/2): sigma_inf^2 = J_min/3. Measured J_min (held-out batch
least squares on evaluation readings): FCXP0K 0.23-0.33, FCXP0KB 0.08-0.17, flat from 32 to 128 back (section 5.1).

**Hypothesis H2 (the efficiency; measured per cell).** The organism's mean contrast follows the two-mode law at the
rate x_org = eps . eta s^2/(K-1) per available write (8P per home): u(P) = C(P)/C_inf = 1 - (1 - x_org)^(8P), C_inf the
held-out asymptote of the reading (1.6-1.7 measured). Measured eps (section 5.1): 0.04-0.14 in the K family (FCXP0K R64
D64 0.074, D128 0.049; FCXP0KB R64 D64 0.106, D128 0.074; FCXP0KB R128 D32 0.136, D64 0.094). Its parts (not separable
on existing traces): unsure family members are not written (family_unsure ~ 6,300-9,500 per run against 3,500-15,000
written, all cues together: run JSON stats); +1 writes only on rewarded trials (yield ~ training accuracy); the training reading vs the
evaluation reading (items take 19 TU of bell time in training against 17 in evaluation: band-4 power x0.91 at 64 back,
x0.83 at 128, map_code 1.1); non-stationarity (homes born late). **H2-strong: eps depends on the stage u only** (then
beta = 2a); **H2-weak: eps = eps_0 (D/D_0)^(-2 a_eps) at matched u** (beta = 2a + 2a_eps). The P96 cross-depth drop
(x0.60-0.69 per doubling) mixes both; the ladder separates them.

### 1.5 Link L3: gain and race

**NEW `barGain_plateaus` (derivable, case analysis):** `Monotone gainAB` and gainAB m = 7/5 (m >= 3/10), 17/20 (|m| <= 3/20),
3/5 (m <= -3/10).

**NEW `drive_gap_of_plateaus`:**
```lean
theorem drive_gap_of_plateaus {D0 klo khi kr kw mr mw : ℝ} (hD : 0 < D0) (hk : 0 ≤ klo) (hr : klo ≤ kr) (hw : kw ≤ khi) :
    (3/10 ≤ mr → mw ≤ 3/20 → D0 * (7/5 * klo - 17/20 * khi) ≤ D0 * kr * gainAB mr - D0 * kw * gainAB mw) ∧
    (-3/20 ≤ mr → mw ≤ -3/10 → D0 * (17/20 * klo - 3/5 * khi) ≤ D0 * kr * gainAB mr - D0 * kw * gainAB mw)
```
(the quantitative form of `ContextGain.floor_two_sided`, ContextGain.lean:151).

**NEW `winner_not_wrong` (deterministic):** if for every wrong home w the right home r has the larger drive at all times
and a fair start, `RaceLead.lead_of_common` (RaceLead.lean:172; pairwise, any common inhibition signal; lit-only laws via
`RaceLead.race_diff_factor`, :284) gives r(t) > w(t) for all t > 0, so the window-mean amplitude of r exceeds w's and the
argmax winner (organism.py:3755-3761) is never w.

**NEW `wrong_wins_le` (thermal, linearized):** P(winner in W | plateau order) <= n_W Phi(-fairRatio delta_min mu sigma),
from the pairwise two-racer law `RaceNoise.flip_prob_continuum` (RaceNoise.lean:440; exact discrete law
`RaceNoise.flip_prob_eq_Phi`, :245), monotone in the gap (`RaceNoise.ratio_mono_gap`, :463), and the union bound
`EvidenceGatedScaling.union_le_card_mul` (EvidenceGatedScaling.lean:56). As built (mu = 9, sigma^2 = 1/5, so
fairRatio(delta) = delta sqrt(10/9), `RaceNoise.organism_race_odds`, :553; k = 0.71): lift vs <= neutral, delta =
31.5 x 0.71 x 0.55 = 12.3, ratio 12.97, Phi < 1e-37; neutral vs floor, delta = 5.59, ratio 5.89, Phi < 2e-9
(`RaceNoise.Phi_neg_le_tail`, :791). **A plateau step decides the race; ties on a plateau are coin flips** (11.206).

**NEW `plateau_order_fails_le`:** with each home's onset match m_h = mu_h + nu_h, nu_h sigma-sub-Gaussian (no
independence needed): P(no right home at the lift or some wrong home above neutral) <=
exp(-(mu_r - 3/10)^2/(2 sigma^2)) + n_W exp(-(3/20 - mu_w)^2/(2 sigma^2)); each tail by
`OrganismStatisticalTests.identity_test_false_block_le` (OrganismStatisticalTests.lean:52) with k = 1, union by
`union_le_card_mul`.

### 1.6 Link L4: the answer

**G0 `acc_ge`:** acc = sum_h P(h wins) q_h >= P(winner in R) . min_{h in R} q_h (definitional). **Hypothesis H4:** q, the
probability that a right-class winner answers right, depends on its rewarded answer writes n_ans (wins x reward per home),
not on depth. Data: 15-20 rewarded writes per home at 64 back give losses after the right home of -0.16/-0.08; homes
with >= 80 writes answer 0.87-0.98 (DESIGN 11.207 (a), lines 19430-19450). **G7 (`answer_ge_of_writes`) stays open**: the
canon has only ceilings and the first write (`AnswerBalance`, `EPWriteGrowth.firstWrite_equilibrium_ratio`); the law
uses q as a measured, depth-independent function (proposed form q(n) = q_inf - (q_inf - 1/4) e^(-n/n_q), fitted).

### 1.7 The composed law (NEW `depth_law`)

```lean
theorem depth_law (K := 8) {η Γ s2 ε σ q δmin μ σr : ℝ} {nW P : ℕ} (H1 H2 H3 H4 : ...)  :
    let x := ε * η * s2 / (K - 1); let rf := 1 - η * (Γ + s2 / (K - 1)); let uP := 1 - (1 - x) ^ (8 * P)
    let μown := -1/2 + 3/2 * uP; let μoth := -1 + (rf ^ (8 * P) + (1 - uP)) / 2
    acc ≥ q * (1 - Real.exp (-(μown - 3/10) ^ 2 / (2 * σ ^ 2)) - nW * Real.exp (-(3/20 - μoth) ^ 2 / (2 * σ ^ 2))
               - nW * RaceNoise.Phi (-RaceNoise.fairRatio δmin μ σr))
```
(stated for mu_own >= 3/10 and mu_oth <= 3/20; outside that range the tail bounds are vacuous). Proof:
`twoMode_classes` (under H2) gives mu_own, mu_oth;
`plateau_order_fails_le`, `drive_gap_of_plateaus`, `wrong_wins_le`, `acc_ge`. H1 enters through s2, H3 = the linearized
two-racer race with sub-Gaussian match noise sigma, H4 = q.

### 1.8 The certificate (NEW `depth_certificate`, `budget_scaling`)

```lean
theorem depth_certificate {Astar εR εW εrace q σ η : ℝ} {nW : ℕ} (s2 ε : ℕ → ℝ) (P B : ℕ → ℕ)
    (hB : ∀ D, 1 + Nat.ceil (Real.logb 3 ((D - 1) / (5/4))) ≤ B D)               -- reading reaches D (bands_for_depth)
    (hhead : 3/10 + σ * Real.sqrt (2 * Real.log (1 / εR)) < 1)                     -- noise below the lift headroom
    (hW : nW * Real.exp (-(3/20 + 1/2) ^ 2 / (2 * σ ^ 2)) ≤ εW)                     -- wrong homes stay <= neutral
    (hrace : nW * RaceNoise.Phi (-RaceNoise.fairRatio (31.5 * 0.71 * (11/20)) 9 (Real.sqrt (1/5))) ≤ εrace)
    (hsplit : εR + εW + εrace ≤ 1 - Astar / q)
    (hP : ∀ D, ReadingBudget.writesNeeded (3/2) (3/10 + σ * Real.sqrt (2 * Real.log (1/εR)) + 1/2)
                 (ε D * η * s2 D / 7) ≤ 8 * P D) :
    ∀ D, Astar ≤ accLower (s2 D) (ε D) η σ nW q (P D)
theorem budget_scaling {x0 β D0 : ℝ} (hx : ∀ D ≥ D0, x0 * (D / D0) ^ (-β) ≤ x D) (hx1 : x0 < 1) (L : ℝ) :
    ∀ D ≥ D0, Pstar D ≤ L / (8 * x0) * (D / D0) ^ β + 1
```
`budget_scaling` is Chain A (map_canon B2): `ReadingBudget.writesNeeded_anti` (:157) and the upper half of
`writesNeeded_bounds` (:177), with x(D) = eps(D) eta s^2(D)/7 >= x0 (D/D0)^(-beta), **beta = 2(a + a_eps)**.

**Resource schedules (the certificate's content).**

| resource | schedule | why |
|---|---|---|
| bands B(D) | max(6, 1 + ceil(log3((D-1)/1.25))) | `bands_for_depth`; FCX/FCXP0 have no schedule: the wall is at D = 180 for any B |
| training P(D) | ceil(L / (8 x(D))) ~ D^beta, L = log(3/(2(1 - theta_R))), theta_R = 0.3 + sigma sqrt(2 ln(1/eps_R)) | `lift_writes`, `budget_scaling` |
| step eta | 1/2 while sigma_inf = sqrt(eta J_min/(2 - eta)) satisfies `hhead`; else eta(D) <= 2 sigma*^2/(J_min(D) + sigma*^2), which costs P ~ J_min(D)/s^2(D) (the D^(4a) wedge of map_canon c5) | `nlms_steady` |
| registers | R fixed (V16: 64): homes needed V + K + T = 26 plus families; families grow into spares (8.5 -> 11.5 homes per target at R 64 -> 128, 11.201 (a)), so R enters through n_W and eps, not monotonically. Long world: R(D) >= D + 30-60 | data map 6.4; map_canon c9 |
| answers | n_ans per right home >= n_ans* with q(n_ans*) >= q*; n_ans ~ 2 P . acc/(homes per class) grows with P, so deep cells (larger P) are never answer-bound before row-bound | H4 |

**Numbers at the as-built constants** (sigma = 0.20, the measured sigma_m at P96; q = 0.90; n_W = 8; eps_R = 0.10): theta_R
= 0.73, L = 1.71, eps_W = 0.04, eps_race ~ 0: **the Lean certificate certifies A* = 0.77 at P_cert(D) = 1.71/(8 x(D))**.
The empirical law (accuracy 0.80 at u* = 0.40, from acc = 0.27 + 1.34 u) needs P_emp(D) = 0.511/(8 x(D)): **P_cert =
3.3 P_emp**, the price of a single right home and sub-Gaussian tails (the organism has ~3 right homes per class and
lighter tails). With sigma = 0.30 (FCXP0K's sigma_inf) the single-home bound certifies only A* ~ 0.65 (eps_R = 0.24 so
theta_R = 0.81, and the wrong-home term then needs the u-dependent bound mu_oth <= -(1 + u)/2 of `twoMode_classes`, not
-1/2): the K arm's asymptote is noise-limited in the conservative bound, not in the data (prior A_inf 0.85-0.96). At D64
(x_org = 0.000347, FCXP0K R64 at P96): P_emp(64) = 184 per combination, P_cert(64) = 616.

**The predicted exponent from measurable inputs:** beta = 2a + 2a_eps, a from the training-onset share (prior from the
evaluation share: 2a = 0.14-0.31), a_eps from eps at matched u (prior 0 to 0.35). Long world: the pooled share falls like
1/N_b ~ 1/D (map_canon B2) so a >= 1/2 there, and R ~ D. Total compute ~ P(D)(D + 1) R B(D) ~ D^(1+beta) log D.

### 1.9 Which regime binds, and from what depth (as built, FCXP0K, V16, R64)

| regime | condition | as-built value | binds from | evidence |
|---|---|---|---|---|
| rows' mean convergence | 8P x(D) < L(A*) | x = eps eta s^2/7; s^2 ~ 0.07; eps ~ 0.07 (D64, P96) | at P = 96: D ~ 19 for A* = 0.80 (prior P*(D) = 190 (D/64)^0.55); most deep runs are still rising at P96 (64 back: FCXP0KB 8 of 8, FCXP0K 5 of 8; 128 back: 4 of 4 K/KB) | map_data 1, 6.2; section 5 |
| gain floor (lag) | u < u_floor = (-0.30 - ybar)/(1 - ybar) | 0.13 (ybar = -1/2) to 0.26 (ybar = -0.85 measured) | every depth, as a chance-level prefix: P_lag ~ 0.14-0.30/(8 x) = 50-100 at 64 back, 25-50 at 32 | chance first halves of the 64-back curves |
| fixed-step noise floor | sigma_inf > (mu_inf - 0.30)/z | sigma_inf = sqrt(J_min/3): 0.27-0.31 (K), 0.20-0.23 (KB); mu_inf ~ +0.8 (held-out asymptote) | the asymptote, at every depth: one right home sits below the lift ~5% of onsets at sigma 0.30, so A_inf ~ 0.88-0.95; no depth cost in 32-128 (J_min K 0.29 -> 0.26, KB 0.125 -> 0.155); for KB at +24% per doubling the single-home 2-sigma headroom (sigma 0.25) is reached near ~240 back | section 5.1 |
| slots | in use -> R | 53-63 of 64 at P96 at every depth 32-128 | at the edge at every depth (not depth-driven); long world (homes ~ D + 30-60) R64 binds near D ~ 30, R128 near 64 (the 64-item world at R128 used 121-128 slots, 11.188) | map_data 4, 6.4 |
| wall | D - 1 >= 179 (shared clock), >= 1.25 3^(B-1) (per band) | alpha = 1/100; B = 6, c = 3 | FCX, FCXP0: D = 180 (exact; FCXP0 V16 reads chance at 128: band 4 never above the barrier); FCXP0K/KB: guaranteed to 304, cap 871 | 1.3 |
| answers | q(n_ans) < A*/P_R | 15-20 rewarded writes per home at 64 back, P96 | sets the ceiling at shallow depth; at depth it follows the rows | 11.207 (a) |
| evidence gate (splits) | outcomes of one slot within 414 TU | surprise leak 264 TU, line 6/5 | off from D ~ 21; splits are 0-2 per run even at D2-D8 (d385 JSONs), so negligible | `ClockInvariance.depth32_closed` (:225) |

### 1.10 Can the as-built readout scale? (plainly)

- **The closed arm FCX: no.** `as_built_horizon` puts a wall at D = 180 whatever the training, step size and registers,
  and its read prior 0.5 makes the share fall with 2a ~ 1.1 (the K family's states re-read with the prior; 2a ~ 2.2
  for FCXP0's; map_data 5.4).
  FCXP0 (the same clock, prior 0) reads chance at 128 back in V16 (0.258, 0.250; band-4 storage 0.00).
- **The gain floor is not the obstacle.** In the two-mode law the right home's mean tends to +1 at any share; the floor
  only delays (`lift_writes`). It caps only through noise, and the fixed-step noise is below the headroom inside the bank.
- **Smallest change that lets it scale: adapt_clock 1/3 with read_pool_prior 0 (FCXP0K).** Both are constants of
  physical forms d385's C6 already audits (the slow average, LEDGER.md:124 "relative to its own slow average"; the
  read synapses' band weights). Its law: `per_band_reach` + `bands_for_depth`: guaranteed reach 1.25 3^(B-1) onsets,
  one band per factor 3 beyond D = 304. Within the bank FCXP0K's share is nearly flat (2a = 0.14) and the budget grows as
  D^beta with beta < 1 (prior), i.e. polynomially.
- **If the ladder finds beta > 1 or a depth-falling asymptote**, the next smallest changes, each with its law: (a) family
  credit to unsure members too (sure line 0.4 -> 0; raises eps; FamilyCredit's labels stay exact); (b) eta(D) from
  `nlms_steady` (noise-limited case); (c) phase bells (FCXP0KB: previous trial's context scaled by cos((D+1) theta_b),
  `PhaseBellSeparation.separation`, :286) if the training share's interference is what falls.

### 1.11 What is proven and what is assumed (flags where the organism may violate)

| item | status | the organism may violate it because |
|---|---|---|
| two-mode mean law | theorem (exact, any eta) | contexts not orthogonal, not equal power; contexts not i.i.d. (shuffled order, previous trial's context in the reading); W not independent of the reading under non-stationarity. **Measured transfer: x_read = 0.92-1.00 eta s^2/7** |
| x = eta s^2/(K-1) | algebra | the share measured at evaluation, not training onsets (19 vs 17 TU per item) |
| efficiency eps (H2) | hypothesis, measured | depends on the stage (ignition) and on depth; unsure homes; late births; label yield ~ accuracy |
| energy relation | theorem (one step); steady state = hypothesis | rows never stationary while homes form; E[ea v] = 0 fails if the noise correlates with the error |
| plateau race | theorem (deterministic, common signal) | keys differ between homes (not traced); the incumbent's head start after the gap; within-slot bonds |
| thermal race | limit theorem, linearized at constant mu | mu varies along the trajectory (near zero below threshold); the many-unit race is a union of pairwise events |
| sub-Gaussian match noise | hypothesis | heavy tails from imprints (a newborn's W = a matches ~0.7 everywhere) |
| q depends on n_ans only (H4) | hypothesis; G7 open | the mouth's settle and co-lit siblings' answers |
| share power law (H1) | hypothesis, measured | V16's vocabulary fills only by D ~ 24-32 (distinct fillers 6-7 at D8); adding bands beyond 6 dilutes the share ~ 6/B(D) |

---------------------------------------------------------------------------------------------------------------------
## 2. WHAT TO MEASURE, per link (each validated on its own, then end to end)

### 2.1 Quantities, how, and the line each tests

| link | quantity | from | in traces today? | tests |
|---|---|---|---|---|
| L1 storage | context home's bell above the barrier, bands 3-5 | z_eval, m_eval, reading, pres | yes (eval only) | storage >= 0.80 in band 4 or 5 (H-LINK1) |
| L1 share | s^2 at TRAINING target onsets (every 4th) and at evaluation; per band; with the prior counterfactual | `reading` at training onsets | **no: add** (0.6-2.4 MB per run at R64) | H1, a |
| L1 -> L2 | x_read: held-out LMS-mean rate on readings (design_work/row_rate.py `model`); J_min | readings | yes (eval) | x_read/(eta s^2/7) in [0.85, 1.10] (H-LINK2) |
| L2 rows | per home and traced onset: match (match_all), class, own/other -> C, beta, u = C/C_inf, sigma_m | match_all, roles, tgt_int | yes | twoMode trajectory; sigma_m <= sqrt(J_min/3) + 0.05 (H-LINK3) |
| L2 efficiency | per home per target trial: family-credit label (+1/-1/none) and sure flag | delta of ctx_w . tag across learn_from_reward; filing.confidence | **no: add** (read-only snapshot) | splits eps into yield x sure x share ratio x rest |
| L3 gain | applied input gain per slot at traced onsets | substrate.input_gain (3143-3144) | **no: add** | gain = gainAB(match) (check of the bar map) |
| L3 race | per-slot window-mean amplitude of each competition (the race's drive outcome) | hook `_winner(samples)` (3755) | **no: add** | P(right wins given a plateau step >= 1/4) >= 0.98; ties = coin flips (H-LINK4) |
| L3 families | homes per target and per class over training; births by path; slots in use at every presentation | pres, tgt_int, filing.in_use | partly (no slots over time): add | n_W, slot validity |
| L4 answer | produced action per evaluation target; rewarded answer writes per home | Response.action (1166-1170) | **no: add** (trace keeps the slot only) | q(n_ans) depth-independent (H-LINK5) |
| time | elapsed bell time per presentation | substrate.elapsed | **no: add** | train/eval share ratio |
| paths | noise_tag | run JSON | add to `meta` | |
| end to end | accuracy, nulls, contexts, fillers at each checkpoint | checkpoint evaluation | **new** | the fit |

### 2.2 Trace and checkpoint implementation (for the run step; not written here)

A new study script (e.g. studies/d1213_law/probe_law.py) = probe_trace2.py's read-only hooks (studies/d378_long/
probe_trace2.py:1-143) on the vocabulary world, plus the additions marked above, plus CHECKPOINTS: at sequence 16 P_k
(P_k = 24, 48, 96, 192) deep-copy the organism and run history_world.main's evaluation (normal, shuffled, frozen;
studies/d369_history/history_world.py `evaluate`, with its own per-presentation rngs) on the copy, record its metrics and
an evaluation trace, discard the copy. Bit-identity checks before the ladder: (i) the probed P = 384 run's final JSON
(minus `seconds`) equals an unprobed run's, on a short config (D8, P24); (ii) the CV runs below. If (i) fails the ladder
uses separate runs per budget (+40 lane-h).

---------------------------------------------------------------------------------------------------------------------
## 3. THE LADDER

### 3.1 The arm: FCXP0K, and the physics rule (11.102; LEDGER.md)

FCXP0K = FCX (BASE + studies/d385_fcx_claims/decision_d385.json "extra", over CORE) + read_pool_prior 0 + adapt_clock 1/3
+ count_births (counters only, organism.py:646-649). Checked: the saved extras of FCXP0K_V16_D64_105 (d1197c) and
FCXP0K_R128_D64_105 (d1201) differ from decision_d385.json only in these three keys, BASE's keys and the size.
- Why not FCX or FCXP0: the wall at D = 180 (`as_built_horizon`) makes them uncertifiable at depth, and FCXP0 already
  fails at 128 back. Why not FCXP0KB: it adds an unaudited mechanism (a turning phase row, a per-onset pacemaker turn,
  complex phase-reading synapses) and costs x1.45 per run; its 64-back edge (+0.18 at R64) is in the efficiency, which
  the law measures anyway. FCXP0KB can be the law's second-arm test later (predict its 64-back budget from its own
  measured constants).
- Physics: every primary mechanism of FCXP0K is one of FCX's audited forms (d385 C6, judge_c6p385.py: delta rows,
  bar gain, sibling search, family credit as a local three-factor rule, write gate "bells", the pooled reading), with two
  constants changed: the read synapses' band weights (prior 0: equal), and the slow average's time constant per band
  (the adaptation already classed PHYSICS, LEDGER.md:124; stepped at onsets, a broadcast clock; the 1/n warm-up is a global
  schedule). No addressed computed decision is added.
- Owed before claims: **judge_c6k.py** (judge_c6p385.py requires read_pool_prior = 0.5 from decision_d385.json, so
  FCXP0K FAILS it as written) requiring read_pool_prior 0 and adapt_clock 1/3 as the physical forms; and LEDGER.md entries
  for the bar rule, family credit, the sibling search, the pooled reading and per-band averages (LEDGER.md:126 still
  describes the distance gain; map_code 0). Knock-out: per-band averages are primary at depth (FCXP0's 128-back collapse
  is the knock-out); they are physics, so the rule holds.
- Guards (recommended, development; S): FCXP0K on the K = 32 world (seeds 105-108; >= 0.90 on 4 of 4) and the Gate
  (R1-R5 on 4 of 4, seeds 101-104), so the law's arm does not break stage 2's claims (which stay closed with FCX, 11.213).

### 3.2 Cells

- **World:** V16 (studies/d388_vocab; HISTORY_VOCAB 16). Homes needed do not grow with depth; the K-family share is flat
  32-128. Caveat: its vocabulary fills only by D ~ 24-32 (distinct fillers: D8 6-7, D16 9-12, D24 13, D32 14-16).
- **Depths:** law domain {16, 24, 32} (the vocabulary recurring; the context in the slow bands); edge cell 8 (reported,
  tested for joining the law, not fit). The confirming point 64 is a full doubling beyond the top.
- **Budgets:** one run per (depth, seed, tag) at PER_COMBO 384 (6,144 sequences), evaluated at checkpoints
  P = 24, 48, 96, 192 and at the end (384). Prior P*(D) lies inside the grid at every depth (3.4).
- **Registers:** 64 (bank 384), as the best 64-back runs and the retrodiction points. Validity (new, for this ladder,
  written now): nulls <= 0.35; contexts and fillers >= 0.95; slots in use <= 62 of 64 at the end (the sibling search needs
  spares; runs over 60 are reported, since 11.200's line was 60).
- **Seeds and paths:** development seeds 105, 106 x noise tags 0, 1, 2 (11.177's rule: 3 paths per seed per arm).
  Seeds 107-108 are the second wave if beta's 90% interval is wider than +-0.25 after the fit.
- **Levers (D16, 2 seeds x 3 tags unless noted):** Leta = row_rate 1/4 (P_max 384); LR = 128 registers (P_max 192); Ls =
  read_pool_prior 0.5 (2 seeds x tag 0; P_max 384; moved to D32 if the offline re-read of L16's readings predicts a
  share change < x1.5).
- **CV (checkpoint validity):** separate PER_COMBO 48 and 96 runs at D16, seeds 105-106, tag 0 (a different training
  order, so each pair differs like two paths, sd ~0.1): the mean of the 4 differences (separate minus the P = 384 run's
  checkpoint) within +-0.07, i.e. no systematic offset like the +0.07..+0.19 of the three older pairs (map_data 6.1).
  If it fails, the ladder's budgets become separate runs (+40 lane-h).

### 3.3 The fit (written before the runs)

Model for every evaluation (4 depths x 5 budgets x 6 runs): acc(D, P) = 1/4 + (A_inf - 1/4) / (1 + 2^(-k (log2 P - c -
beta log2(D/16)))), shared (A_inf, k, c, beta), weighted least squares on cell means (weights = 6 / between-run variance);
domain fit on D in {16, 24, 32}; intervals by a paired bootstrap over (seed, tag) across depths. P*(D; A*) = 2^(c -
(1/k) log2((A_inf - A*)/(A* - 1/4))) (D/16)^beta. The same procedure on u (from match_all at each checkpoint's
evaluation, C_inf from that checkpoint's readings) gives beta_rows; beta_read = log2 of the x_read ratio per doubling.

### 3.4 Predictions written before any run (prior; the lines use the fitted law)

- beta = 0.55 +- 0.25 (curve rescaling of the existing 64/128-back runs 0.42-0.58; reading alone 0.14-0.31; P96
  contrast 0.77-0.84). Strong form (beta = 2a ~ 0.25) and weak form (beta ~ 0.8) are the two alternatives.
- P*(0.80): 16 back 89 [45, 130]; 24 back 111; 32 back 130 [80, 200]; 64 back 190 [140, 280]; 128 back 277. A_inf 0.90
  [0.85, 0.96] at 8-24 back by P = 384.
- Prior accuracy table (k = 2.2, A_inf = 0.90, P* above):

| D \ P | 24 | 48 | 96 | 192 | 384 |
|---|---|---|---|---|---|
| 8 (edge; P* 61) | 0.52 | 0.75 | 0.86 | 0.89 | 0.90 |
| 16 | 0.40 | 0.63 | 0.81 | 0.88 | 0.90 |
| 24 | 0.35 | 0.55 | 0.77 | 0.87 | 0.89 |
| 32 | 0.33 | 0.50 | 0.73 | 0.85 | 0.89 |
| 64 (confirm) | - | - | 0.61 (observed 0.536, 4 seeds) | 0.80 at 190 | 0.87 at 380 |
| 128 | - | - | 0.48 (observed 0.447, 2 seeds) | - | - |

- Links: x_read/(eta s^2/7) in [0.85, 1.05] in every cell; sigma_m <= sqrt(J_min/3) + 0.05; RACE - GAIN within +-0.04;
  slots 50-62 of 64; homes per target 9-14. The acc-on-u depth coefficient: the existing one-path data give -0.087 per
  doubling (28 runs, section 5.2), at the edge of H-LINK's +-0.06; written down as a known risk, not a prediction.
- Levers: Leta shifts the curve right by x2 [1.5, 2.6] in P with an asymptote no lower (noise sigma x0.65); LR: P* x1.18
  [1.0, 1.4], homes per target +20-50%; Ls: P* x (x_read(prior 0)/x_read(prior 0.5)) measured on the run's own readings.
- Retrodictions (free, existing runs, tag 0): FCXP0K V16 R64 D64 P96 (105-108) mean 0.536 within the fit's interval;
  D128 P96 (105-106) 0.447.

### 3.5 Decision lines (written before the runs)

- **H-STRUCT** (domain 16-32): shared-shape fit chi^2/dof <= 2; the free per-depth shifts monotone, and the 16->24 and
  24->32 shifts per doubling differ by <= 0.5 (curvature); A_inf free per depth differs by <= 0.06 between 16 and 32
  (else the noise floor binds: report, and the law's eta(D) clause applies). Fails -> no single power law in this range.
- **H-EDGE** (reported, no line): D8's shift within 0.3 log2 units of the domain fit's extrapolation.
- **H-EXP:** |beta_acc - beta_rows| <= 0.25 (the rows carry the depth cost). Reported: beta_read and which form holds
  (strong if |beta_acc - beta_read| <= 0.15; weak if beta_acc - beta_read > 0.15 with eps at matched u falling).
- **H-LINK1-5:** storage >= 0.80 (band 4 or 5) in every cell; x_read/(eta s^2/7) in [0.85, 1.10]; sigma_m <= sqrt(J_min/3)
  + 0.05 at P = 384; with plateau step >= 1/4, the right home wins >= 0.98 and (top gain, ties split) matches the
  right-class winner share within +-0.04; q at matched n_ans bins differs across depths by <= 0.06. Plus acc regressed on
  u has a depth coefficient within +-0.06 per doubling (depth acts through the rows).
- **H-CONFIRM-dev (64 back):** P_c = P*(64; 0.80) rounded up to a multiple of 8, from the domain fit, committed with its
  90% prediction interval before C64d launches. C64d (105-106 x tags 0-2 at P_c): mean inside the interval and >= 0.70
  (prior interval [0.70, 0.90]); C64u (2 P_c, tag 0): mean >= min(0.80, A_inf - 0.05); the P96 retrodiction inside the
  fit's interval at P96; every run valid.
- **H-CONFIRM-fresh:** C64f (seeds 1301-1304 x tags 0-2 at P_c; these four appear nowhere in DESIGN or run file names,
  checked 02:40; registry to be checked at preregistration): mean inside the dev interval and >= 0.72; >= 9 of 12 runs
  >= 0.65; validity as above (more than 3 of 12 over the slot line fails the register clause, not the depth law).
- **The law holds** iff H-STRUCT, H-EXP, H-LINK1-5, H-CONFIRM-dev and H-CONFIRM-fresh hold, with judge_c6k passing on
  every run. With the Lean (sections 1.3-1.8) kernel-checked on standard axioms, that is 11.213's closure. C128 (optional:
  105-106 x 3 tags at the fitted P*(128)) strengthens "scales up" by a second doubling beyond the ladder.

### 3.6 Cost (lane-hours; 0.102 s per training presentation at R64, x1.9 at R128, an evaluation = half; design_work/cost_schedule.py)

| block | runs | h each | lane-h |
|---|---|---|---|
| L32 ladder (checkpoints) | 6 | 8.44 | 50.6 |
| L24 | 6 | 6.39 | 38.4 |
| L16 | 6 | 4.35 | 26.1 |
| L8 (edge) | 6 | 2.30 | 13.8 |
| CV | 2 | 1.66 | 3.3 |
| C64d (P_c ~ 190) | 6 | 6.66 | 40.0 |
| C64u (2 P_c) | 2 | 12.26 | 24.5 |
| C64f (fresh) | 12 | 6.66 | 79.9 |
| **closure-critical** | | | **277** (~35 h on 8 lanes) |
| Leta / LR / Ls levers | 6 / 6 / 2 | 4.35 / 4.93 / 4.35 | 64 |
| S guards (K32 3.1 h measured; Gate lives ~2 h, unknown) | 8 | ~2.55 | ~20 |
| C128 optional (P ~ 280) | 6 | 18.48 | 111 |

### 3.7 Order (most information first; from 08:00 2026-11-08 if the 11.212 runs have freed the lanes)

1. 08:00: slice tag 0, seeds 105-106, all four depths (8 runs): the whole depth x budget surface on one path by ~16:30
   (D8 at 10:20, D16 12:20, D24 14:25, D32 16:26); a preliminary fit, not decisive.
2. As lanes free (10:20-16:30): slice tag 1, longest first (D32, D24, D16, D8): two paths of everything by ~18:45.
3. ~18:45: slice tag 2 + CV + Leta in the gaps: ladder complete ~03:00 11-09. The domain fit, P_c and its interval
   committed before C64d launches.
4. ~03:00 11-09: C64d (6) + C64u (2); judged ~10:00 11-09 (C64u ~16:00).
5. On C64d holding: C64f (12) on every free lane, ~10:00 11-09 -> ~01:30 11-10.
6. LR, Ls, S in the remaining gaps (~06:30 11-10). C128 after C64d if wanted (+~14 h wall).

---------------------------------------------------------------------------------------------------------------------
## 4. RISKS: how the law could fail, and what each failure would mean

| # | failure | what it would mean |
|---|---|---|
| R1 | curves at different depths do not share one shape (H-STRUCT a) | depth changes the dynamics, not just the rate (e.g. the lag scales differently from the rise); the law needs a depth-dependent shape and the 64 prediction falls back to the nearest depth |
| R2 | 16->24 and 24->32 shifts differ (curvature) | beta varies with depth; likely the V16 vocabulary still filling (13 -> 16 distinct items) or the context moving to slower bands; extrapolation to 64 unreliable; run D48 |
| R3 | D8 off the law (H-EDGE) | the shallow regime (distinct fillers, context in fast bands, D < 21 where the evidence gate can open) is different; the law's domain is D >= 16 and the closed 2-16-back claims stay outside it |
| R4 | beta_acc != beta_rows (H-EXP) | depth costs something outside the rows (answers, family growth with P, the race's ties); the link model misses a term |
| R5 | strong form fails (eps falls with depth at matched u) | the training reading or the families degrade with depth: the share at training onsets must be in the law (bell time 19 vs 17 TU), or unsure homes must be written |
| R6 | A_inf falls with depth | the fixed-step noise floor binds: eta(D) must shrink and the budget becomes ~D^(4a) (map_canon c5) |
| R7 | x_read/(eta s^2/7) outside [0.85, 1.10] | the two-mode theorem's rate does not transfer at these depths (context directions overlap); the Lean L2 then needs the general Gram matrix (one rate per eigenvalue) |
| R8 | slots exceed 62 of 64 at large P | registers bind (families grow with training); the register clause fails; rerun the affected depth at R 128 (x1.9 cost) |
| R9 | CV fails (checkpoints differ from separate runs) | the schedule length matters (order or composition effects); use separate runs (+40 lane-h) |
| R10 | C64d outside the interval, low | the extrapolation is wrong: eps falls faster near the slowest band's timescale, or the previous trial's context crowds the slow bands at 64 back |
| R11 | C64d inside but C64f fails | seed effects (the law's constants eps, n_W vary by seed, e.g. the fresh seeds' V16 sequences fill differently: 1301 has 11 distinct items at D32); the law holds on dev only |
| R12 | path variance > 0.08 | the intervals widen; add seeds 107-108 (the second wave) |
| R13 | judge_c6k or the S guards fail | the arm cannot close stage 2 even if the law holds; the law then certifies a development arm |
| R14 | Lean: twoMode/energy/race lemmas prove but the composed bound is vacuous at the measured constants | the certificate is too conservative (P_cert = 3.3 P_emp now); a sharper L3 needs the best-of-c right homes with a correlation model |
| R15 | G7 (answers) stays unproven | the law is conditional on q(n_ans); acceptable only if H-LINK5 holds (q depth-independent) |
| R16 | bands beyond 6 dilute the share (~6/B) or are never built | "scales up" beyond D = 304 rests on `bands_for_depth` and an untested share assumption |
| R17 | 11.212 still holds lanes at 08:00; machine load | the schedule slips; the order above is unchanged |

---------------------------------------------------------------------------------------------------------------------
## 5. The measurement behind sections 1.4, 1.8 and 1.9 (new; saved traces only; design_work/)

### 5.1 The reading's learnability against the organism's rows (design_work/row_rate.py -> row_rate.out, rate_summary.out)

For each traced run (map_data's 55, minus the pre-FC pooled runs): (a) the organism's contrast C = mean match of a family
home on its own-class contexts minus on others, at every traced onset (match_all; class = mode of ctx mod 4 over its
rewarded second-half trials; a home counts from its first use); (b) the exact LMS mean of one class row (eta = 1/2,
from 0, labels +-1) on i.i.d. draws of half the run's evaluation readings, tested on the other half (10 splits, both
targets, 4 classes): C_model(k), its asymptote C_inf, the half-life k_half -> x_read = ln 2/k_half; (c) J_min = held-out
MSE of batch least squares (ridge 1e-3 of the mean eigenvalue). u = C_eval/C_inf; x_org = -ln(1 - u)/(8 x 96).

| cell (V16 unless noted) | runs | acc | s^2 | x_read/(eta s^2/7) | u | x_org | eps = x_org/x_read | J_min | sigma_m org | sqrt(J/3) |
|---|---|---|---|---|---|---|---|---|---|---|
| FCXP0 R64 D32 | 2 | 0.846 | 0.112 | 0.92 | 0.366 | 5.9e-4 | 0.081 | 0.21 | 0.19 | 0.26 |
| FCXP0 R64 D64 | 2 | 0.688 | 0.073 | 0.99 | 0.331 | 5.3e-4 | 0.102 | 0.27 | 0.17 | 0.30 |
| FCXP0 R64 D128 | 2 | 0.258 | 0.013 | 1.13 | 0.034 | 4.5e-5 | 0.041 | 0.79 | 0.08 | 0.51 |
| FCXP0K R64 D64 | 4 | 0.536 | 0.070 | 0.92 | 0.232 | 3.5e-4 | 0.074 | 0.29 | 0.18 | 0.31 |
| FCXP0K R64 D128 | 2 | 0.447 | 0.062 | 0.94 | 0.145 | 2.0e-4 | 0.049 | 0.26 | 0.17 | 0.29 |
| FCXP0K R128 D64 | 4 | 0.563 | 0.071 | 0.94 | 0.208 | 3.1e-4 | 0.063 | 0.23 | 0.17 | 0.27 |
| FCXP0KB R64 D64 | 4 | 0.714 | 0.064 | 0.95 | 0.298 | 4.7e-4 | 0.106 | 0.13 | 0.16 | 0.20 |
| FCXP0KB R64 D128 | 2 | 0.479 | 0.051 | 0.97 | 0.181 | 2.6e-4 | 0.074 | 0.16 | 0.15 | 0.23 |
| FCXP0KB R128 D32 | 2 | 0.818 | 0.072 | 1.00 | 0.415 | 7.2e-4 | 0.136 | 0.15 | 0.21 | 0.22 |
| FCXP0KB R128 D64 | 4 | 0.640 | 0.063 | 0.98 | 0.272 | 4.2e-4 | 0.094 | 0.12 | 0.16 | 0.20 |
| FCXP0 R128 D32 (32-item world) | 3 | 0.90-0.94 (DESIGN 11.191) | 0.185 | 1.05 | 0.573 | 1.1e-3 | 0.080 | 0.11 | 0.21 | 0.19 |
| FC (prior 0.5) R256 D64 (64-item) | 2 | 0.243 | 0.009 | 0.49 | 0.015 | 2.0e-5 | 0.056 | 0.62 | 0.22 | 0.46 |

(x_read/(eta s^2/7) computed from the table's means: e.g. FCXP0K R64 D64 0.00460/(0.5 x 0.0699/7) = 0.92.)

Per doubling (same arm, world, registers): s^2 x0.89 / x_read x0.91 / x_org x0.59 / eps x0.65 (FCXP0K 64->128);
x0.79 / x0.81 / x0.56 / x0.69 (FCXP0KB R64 64->128); x0.87 / x0.85 / x0.58 / x0.68 (FCXP0KB R128 32->64);
x0.79 / x0.80 / x0.48 / x0.60 (FCXPB1 32->64); x0.65 / x0.70 / x0.89 / x1.27 (FCXP0 32->64); x0.18 / x0.21 / x0.08 /
x0.40 (FCXP0 64->128, the wall). Reading: **x_read tracks s^2 in every cell (the share sets the rows' attainable rate),
and the organism's rate falls faster than the reading's** in the per-band-average arms.

### 5.2 Accuracy against u (design_work/acc_vs_u.out): 28 plain-race V16 runs (FCXP0, FCXP0K, FCXP0KB; 32-128 back)

acc = 0.270 + 1.337 u (residual sd 0.092); with log2 D: 0.885 + 0.979 u - 0.087 log2 D (residual sd 0.087); Spearman
(acc, u) +0.83, (residual, log D) -0.30. acc = 0.80 at u = 0.40. Single path per run: the residual is about the path
noise (0.07-0.09), so depth acts mainly through u, with a possible residual depth term the ladder's H-LINK line tests.

### 5.3 Checks against the sources (this step)

- Lean signatures re-read in the source at HEAD 5e2b7fcfd: ReadingBudget.writesNeeded_iff (:165), meanMatch (:99),
  matchStep_iterate (:102), RowAveraging.snr_fixed (:115), RaceNoise.flip_prob_continuum (:440), RaceLead.lead_of_common
  (:172), EvidenceGatedScaling.union_le_card_mul (:56), AdaptationHorizon.per_band_reach (:240), BellTransport.
  horizon_logspaced (:120), PooledReading.pooled_share_ge (:57), PhaseRead.complex_lms (:518). No misadjustment or
  multi-context LMS theorem exists (grep: RowAveraging only mentions misadjustment in its header, :12-13).
- Code re-read: the reading 2940-3082, the bar gain and its application 3108-3147, the delta row 3233-3296, _compete
  3574-3611, _winner 3755-3761, Response 1166-1170; history_world.py main and evaluate (the checkpoint plan);
  history_world_vocab.py (the fixed filler sequence); judge_c6p385.py (read_pool_prior required at 0.5).
- DESIGN re-read: 11.213 (20128-20155), 11.102 (10349-), 11.189 (16758-16884), 11.200 (18100-18200), 11.207 (a)
  (19405-19490).

### 5.4 Files (all in this folder; scripts read saved files only, single thread, -I -B)

design_work/row_rate.py, row_rate.out, row_rate.json; rate_summary.py, rate_summary.out, rate_summary.json;
acc_vs_u.out; vocab_distinct.out; cost_schedule.py, cost_schedule.out, cost_schedule5.out (the D24 schedule).

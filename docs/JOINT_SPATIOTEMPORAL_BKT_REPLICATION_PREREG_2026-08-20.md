# JOINT SPATIAL-TEMPORAL BKT REPLICATION PREREGISTRATION V3

**Preregistration ID:** `LM-BKT-ST-JOINT-2026-08-20-V3`

**Date:** 2026-08-20

**Status:** **DRAFT - UNEXECUTED - EXECUTION NOT AUTHORIZED**

**Machine contract:**
`experiments/lm_core/critical_memory_bkt/joint_prereg.json`

**Closed top-level schema:**
`experiments/lm_core/critical_memory_bkt/joint_prereg.schema.json`

**Semantic checker:**
`experiments/lm_core/critical_memory_bkt/check_prereg.py`

The machine JSON is authoritative if this narrative disagrees with it. The JSON schema rejects
unknown top-level fields. The checker exact-closes every nested key and frozen load-bearing value,
verifies a canonical whole-prereg digest, and validates provenance, the seed census, semantic
invariants, and mutation tests. It neither runs nor authorizes the experiment.

### Prospective V3 correction before execution

V3 replaces mathematically impossible V2 gates before any scientific RNG initialization or
scientific-output examination. `POWER_WITH_OFFSET`, defined by `A*d^(-eta)+c`, exactly contains
`POWER` at `c=0`. `POWER_WITH_CUTOFF` also contains `POWER` on the zero-cutoff boundary when written
as `A*d^(-eta)*exp(-kappa*d)` or `A*(1+t/t0)^(-alpha)*exp(-kappa*t)`, with `kappa=0`.
Requiring the smaller model to beat either nested extension by `Delta AICc>=6` is therefore not a
coherent general gate: even a noiseless power law can incur only the finite AICc parameter penalty,
which is below six for ordinary window sizes. No threshold was chosen from BKT data; none has been
generated.

The prospective replacement is frozen as follows:

- retain `Delta AICc>=6` against the three genuinely nonnested alternatives in each channel;
- fit `POWER_WITH_OFFSET` in every window and require its paired 90% bootstrap interval for `c` to
  lie wholly inside `[-0.03,0.03]`, with full width at most `0.04`;
- before unblinding, require a planted `c=0` power to pass and planted `c=+/-0.06` powers to fail
  equivalence with their fitted intervals entirely on the planted side of zero;
- reparameterize each power-with-cutoff family by `kappa>=0`; require the paired 90% interval for
  dimensionless end-window attenuation (`kappa*d_max` or `kappa*t_max`) to lie wholly inside
  `[0,0.03]`, with full width at most `0.04`; require planted attenuations `0.08` and `0.16` to fail
  with lower interval bounds above `0.03`;
- require fresh preregistration, software, and execution-governance seals for V3. All V2 seals are
  obsolete for execution.

The same pre-execution static audit also closes three previously implicit choices without looking
at BKT output: beta-level channel flags require at least four passing size cells of five over all
nine betas; `Z_RESOLVED_V2` uses all stationarity/gauge-admissible temporal sizes independently of
channel POWER labels; and numerical nonconvergence emits a typed unresolved false predicate rather
than being confused with a custody/provenance `RUN_INVALID` failure.

This is a same-chain finite-size test of whether spatial algebraic order, signed temporal
persistence, critical slowing, and a free-amplitude helicity fingerprint coexist in the same
physical trajectories. It tests the dynamic-scaling relation only after independent estimation. It
does not equate carrier autocorrelation with semantic memory, bare coupling with stiffness, or a
finite-size compatibility interval with a rigorous BKT theorem.

---

## 1. Purpose and hypothesis bindings

The existing record contains separate temporal, helicity, and analytic results. Separate runs
cannot show that their signals occur at the same bare coupling, on the same samples, under the same
censoring decision. This run binds the following already registered hypotheses without creating or
mutating governance:

- `LMHYP-0006`: critical temporal retention carrier;
- `LMHYP-0020`: spatial BKT/QLRO bridge;
- `LMHYP-0021`: spatial-temporal dynamic-scaling bridge.

The testable relation is

\[
\delta_{\rm dyn}=\alpha-\frac{\eta}{z}.
\]

It is never imposed in a spatial, temporal, or relaxation fit.

---

## 2. Claim ceiling

A successful run may report finite-size evidence for colocated spatial and signed temporal
algebraic envelopes, paired-bootstrap equivalence of `alpha` and `eta/z`, and empirical
compatibility of a freely fitted helicity amplitude with `2/pi`.

It may not claim:

- a rigorous BKT transition, an infinite-volume XY lower bound, or the exact
  Nelson-Kosterlitz jump;
- that bare `beta`, the typed Green-envelope coefficient, and renormalized helicity response are
  the same physical object;
- that autocorrelation or a connected task signal is semantic or protected memory;
- unbounded capacity in finite matter, protected-rank growth, novelty acquisition, or task
  generalization;
- that NPD or effective rank increased, or caused persistence.

The formal finite-torus result remains conditional on its Green-envelope premise. The missing
logarithmic Green estimate and interacting contour-shift receipt remain explicit analytic seams.

---

## 3. Provenance and exhaustive freshness census

The frozen predecessor table is:

| Artifact | SHA256 | Bytes | Prior result seeds |
|---|---|---:|---|
| `docs/EDGE_MEMORY_V2_PREREG_2026-07-05.md` | `321accc9f861ee1ebe082c9af5e35bb7c2a1785a202f7495683dad182c90dadd` | 22343 | - |
| `docs/EDGE_MEMORY_V2_VERDICT_2026-07-05.md` | `c28567fdd203e49eda8b6b180fb1ec6bbd9a60708b11cf7280321efd62189313` | 3853 | - |
| `docs/HELICITY_V3_PREREG_2026-07-05.md` | `1e01927ea2a0719c54ebcf675572bd3ffe0f992f8bbb446faf2cae1a83d71c17` | 17982 | - |
| `docs/HELICITY_V4_PREREG_2026-07-08.md` | `810b1f014805b98acc41dacce7f0a3053bc5980b2c62555bf0c003ac986e9cc1` | 23365 | - |
| `experiments/ep_kuramoto/edge_memory_v2.py` | `3c5f4c571058ca37c4139d1f8a6dec7c5b3dbf9aaddfe717de63b322f02f3422` | 63559 | - |
| `experiments/ep_kuramoto/helicity_v3.py` | `467c7c3cf5b1e60437c692c7e611446a28f31f4bec2afe93dcab81e60e33c279` | 37084 | - |
| `experiments/ep_kuramoto/helicity_v4.py` | `9f654763375654237715d8f79995625bd347b012b2f1d644b9759ce3a3793720` | 49538 | - |
| `experiments/ep_kuramoto/edge_memory_v2_results.json` | `6401396fa5e2298f333cb82eff68f32473de7c37d275540059054bb2029b01af` | 117703 | `101,102,103` |
| `experiments/ep_kuramoto/helicity_v3_results.json` | `8573695d6bd509eb02c77070ca9766139359d7c5fcaf81390703697e7a3270f3` | 126403 | `101,102,103` |
| `experiments/ep_kuramoto/helicity_v4_results.json` | `8cd674a9e451fbd986a81c2ded85c508933f2d4b7d55afcb65ae853c1e044f40` | 518673 | `101,102,103,104` |

The exhaustive predecessor census binds all ten artifacts, not only result-file `seed` keys. For
documentation it verifies every declared numeric seed literal. For each Python runner it parses
every `default_rng(...)` argument and every `seed=...` call. The distinct literal universe is

```text
0,1,2,3,7,42,43,44,101,102,103,104,801,802,803,
1001,1002,1003,1040,1070,1100,1160,1250,1401,1402,1403,
1601,1602,1603,1604,9999,20260708
```

The process-salted legacy expression `2000 + abs(hash(kind)) % 1000` is conservatively expanded
to every integer in `2000...2999`. Thus the predecessor universe contains 1,032 distinct values;
the SHA256 of its compact sorted JSON array is
`3063cb26fd6a554f5b0df6d997503fcba448e8309d919f32727833f65435ed37`.

Fresh unit seeds are `{271,277,281,283}`. Ordered/disordered initialization codes are `0/1`;
anneal/production stream codes are `1/2`; every trajectory seed is

\[
1000\,s_{\rm unit}+100\,c_{\rm init}+c_{\rm stream}.
\]

The JSON enumerates all 16 trajectory seeds, six analysis seeds `99082001...99082006`, and ten
synthetic seeds `880001...880010`: 36 new seed values in all. The SHA256 of the canonical object
containing the expanded predecessor universe and the complete new manifest is
`0ab8931f96fbb101a1218a4d45b0bc967d243cd7cc7e7794e8646c14296a4896`; exhaustive collision count
is zero. No unlisted seed may be previewed, rejected, substituted, or derived by another formula.

---

## 4. Typed physical dictionary

| Object | Role | Forbidden identification |
|---|---|---|
| `beta` with `D=1` | bare simulation knob, so `K_bare=beta` | not automatically a Green or renormalized stiffness |
| `XYGreenStiffness` | typed coefficient in the conditional finite-torus Green envelope | not automatically bare `beta` |
| `g=beta*Upsilon_tilde=Upsilon/D` | measured renormalized helicity response | not automatically the Green coefficient |
| `2/pi` | post-fit compatibility comparator | never a fit target, prior, parameter bound, or theorem premise |
| `eta` | equal-time spatial-envelope exponent | distinct from `alpha` and `z` |
| `alpha` | signed temporal-envelope exponent | distinct from task behavior |
| `z` | shared finite-size relaxation exponent | resolved only by `Z_RESOLVED_V2` |
| connected task signal | observed held-out score minus matched permutation-null score | not semantic memory, protected rank, novelty, or capacity |
| NPD/effective/protected rank | optional, separately measured coordinates | none may be inferred from another coordinate |

Any scalarization of heterogeneous richness axes requires explicit normalization and units in its
weights. No raw sum receives an intrinsic interpretation.

---

## 5. Fresh physical cohort and same-chain covenant

The model is the periodic two-dimensional cosine XY lattice with overdamped Langevin
Euler-Maruyama dynamics, `D=1`, and `dt=0.02`.

- `L={32,48,64,96,128}`;
- `beta={0.80,0.95,1.05,1.10,1.12,1.14,1.18,1.30,1.60}`;
- critical window `{1.10,1.12,1.14,1.18}`;
- fresh unit seeds `{271,277,281,283}`;
- ordered and disordered starts for every cell;
- 30,000 anneal steps;
- burns `{80k,120k,180k,300k,480k}` by increasing `L`;
- 12,000 production samples at stride 10.

Both starts must independently pass stationarity and endpoint agreement. Their admitted samples
are pooled within the unit seed; the ordered/disordered pair is the resampling unit.

Every admitted trajectory emits, from identical samples, `G_L(r)`, signed `C_L(t)`, all crossing
times, helicity, energy, vortex density, global order, and magnetization magnitude. If a trajectory
is censored, every channel from it is censored. Cherry-picking one observable from rejected matter
is forbidden.

---

## 6. Stationarity and the low-magnetization gauge gate

Each trajectory has four production blocks. Energy, vortex density, helicity, global order, and
magnetization magnitude must satisfy the frozen split-half, drift, rank-normalized `R-hat`, bulk
ESS, and ordered/disordered endpoint thresholds in the JSON. At least three of four unit-seed pairs
must survive for an `(L,beta)` cell.

The instantaneous circular-mean phase is defined at a temporal endpoint only when magnetization
magnitude is at least `r_gauge_min=0.1`. Every explicitly evaluated lag requires at least 80%
gauge-valid origins. Failure emits `GAUGE-CENSORED` for that cell and enters the same
critical-window censor cap.

Temporal correlation is signed. Negative values and sign crossings are retained in place. Dropping,
clipping, reflecting, or taking absolute values is forbidden.

---

## 7. Correlated-error contract

Time dependence is handled by a stationary moving-block bootstrap inside each trajectory, followed
by paired unit-seed resampling. Block length is
`ceil(2*tau_int_max/sample_stride)`, clipped to `[20,floor(production_samples/10)]` and frozen before
model comparison. `tau_int` is recorded in Euler-Maruyama integration-step units, so division by
the stride converts it back to stored-sample units.

Temporal estimation uses exactly 47 preregistered integer lags from 0 through 3,000, listed in the
JSON. Fits use only listed lags inside each window; crossing intervals join consecutive listed lags
without interpolation onto an unregistered dense grid. Moving blocks resample the original
per-origin signed site-mean contributions at each lag, preserving each physical endpoint
separation. Concatenating phase blocks and scoring correlations across artificial joins is
forbidden. A paired replicate draws block starts on the full-record origin coordinate and maps
each start to a lag's actual origin domain by `floor(start*n_lag/n_full)` before circular blocking.
Thus every lag gets a proper contiguous contribution-series bootstrap while the normalized starts
remain paired across lags.

For the spatial channel, the implementation computes the signed all-site/two-axis correlation
vector once for each original physical frame. Moving blocks resample and average those exact
per-frame sufficient statistics. This is algebraically identical to recomputing every site-pair
cosine after resampling, but removes the catastrophic bootstrap replicate multiplier; mixing or
approximating the per-frame vectors is forbidden.

For each observable/window, one bootstrap covariance matrix is used unchanged for every competing
model. The fixed regularizer is

\[
\Sigma_{\rm reg}=\Sigma+10^{-8}\frac{\operatorname{tr}(\Sigma)}{p}I.
\]

A nonfinite or non-positive-definite regularized covariance makes the fit unresolved. All fits use
original-scale generalized least squares. Diagonal fits, independent-point AIC, and opportunistic
log transforms are forbidden.

---

## 8. Spatial channel

The signed equal-time observable and torus chord are

\[
G_L(r)=\langle\cos(\theta_x-\theta_{x+r})\rangle,
\qquad
d_L(r)=\frac{L}{\pi}\sin\frac{\pi r}{L}.
\]

The frozen windows are `PRIMARY: 2...floor(L/4)`, `INNER: 2...floor(L/5)`, and
`OUTER: 3...floor(L/4)`, with 7, 5, and 6 minimum points respectively. Six free-amplitude families
compete: power, exponential, stretched exponential, power with cutoff, exponential with offset,
and power with offset.

No nonpositive point is removed. Power is ineligible unless its simultaneous 95% lower confidence
band is strictly positive at every distance in the relevant fit window. A spatial power flag
requires, in all three windows, power beating each of the three genuinely nonnested alternatives by
`Delta AICc>=6`; passing the separate nested `POWER_WITH_OFFSET` and `POWER_WITH_CUTOFF`
equivalence gates above; 2,000 bootstrap replicates with at least 90% valid; `eta` in
`[0.02,0.50]`; and maximum cross-window `eta` difference `0.08`.

That rule classifies one `(L,beta)` cell. A beta-level spatial POWER flag is then true iff at
least four of the five frozen size cells pass it. This quantifier is evaluated at all nine frozen
betas, including the report-only hot and cold control locations.

---

## 9. Signed temporal channel

The gauge-qualified co-rotating observable is

\[
C_L(t)=\left\langle
\cos\big((\theta_i(s+t)-\phi(s+t))-(\theta_i(s)-\phi(s))\big)
\right\rangle.
\]

Every lag uses its exact number of gauge-valid origins: no zero padding and no fixed-denominator
tail. The frozen windows are `PRIMARY` from lag 2 through one quarter record, `EARLY` from lag 2
through one eighth record, and `LATE` from lag 4 through one quarter record, with the frozen
minimum-origin counts in the JSON.

Five families compete on signed original-scale data: power, exponential, stretched exponential,
power with cutoff, and damped cosine. Power is ineligible if the simultaneous 95% lower band is
nonpositive anywhere in a window. A temporal power flag requires power to beat the three genuinely
nonnested alternatives by `Delta AICc>=6` in every window; pass the separate zero-cutoff boundary
equivalence gate above; retain at least 90% of 2,000 bootstrap replicates; keep `alpha` in
`[0.01,1.25]`; and limit the cross-window `alpha` difference to `0.10`.

That rule classifies one `(L,beta)` cell. A beta-level temporal POWER flag is true iff at least
four of the five frozen size cells pass it, again over all nine frozen betas.

Before unblinding, calibration must distinguish planted powers, exponentials, and signed damped
cosines; preserve negative values; recover planted low-magnetization gauge failures; attain absolute
power-exponent error at most `0.05`; attain correct-family rate at least `0.90`; and keep the
time-shuffle false-power rate at most `0.10`.

---

## 10. One relaxation predicate and a capped censor budget

For `q={0.8,0.6,e^-1}`, `tau_q` is the first bracket in which signed `C_L(t)` crosses downward
through `q*C_L(0)`. Absence of a crossing is right-censored at the last admitted lag; replacing it
with the cap as an exact time is forbidden.

There is exactly one resolution predicate: `Z_RESOLVED_V2`. It fits

\[
\tau_q(L)=a_qL^z
\]

with one shared `z`, free `a_q`, joint interval/right-censored likelihood, and paired bootstrap. The
critical window contains 20 `(L,beta)` cells. At most five cells, and at most 25%, may be censored.
Failure of that cap is `INVALID-CENSOR-CAP`.

`Z_RESOLVED_V2` uses every stationarity/gauge-admissible temporal cell at the beta; it is not
conditioned on either spatial or temporal POWER classification. The later dynamic-equivalence
contrast uses only sizes where the independently classified spatial and temporal POWER flags
colocate.

`Z_RESOLVED_V2` additionally requires a critical-window beta, at least four admissible sizes, at
least three exact-crossing sizes and four exact-or-right-censored sizes for every `q`, convergence,
2,000 bootstraps with at least 90% valid, a `z` interval within `[0.25,6]` of width at most `1.0`, and
every q-specific estimate within `0.35` of the shared estimate. No second size or censor rule may be
used anywhere.

If spatial and temporal flags colocate but this sole predicate is false, that beta enters the
`unresolved_colocation_beta` set. It earns `Z-CENSORED` only if no beta in the critical domain
passes the full joint test. Thus an unresolved beta cannot mask a different beta that earns
`JOINT-COMPATIBLE`. If the critical censor cap itself fails, the run is invalid.

---

## 11. Paired dynamic-scaling equivalence

The same unit-seed/start pairs and within-trajectory blocks are resampled jointly across `G`, `C`,
and `tau`. Every one of 2,000 replicates refits `eta`, `alpha`, and `z`, then computes
`delta_dyn=alpha-eta/z`. At least 90% of replicates must be valid.

When four or five colocated sizes are admitted at one beta, the replicate uses the equal-weight
arithmetic mean of its independently refitted `eta` values across those sizes and the equal-weight
arithmetic mean of its independently refitted `alpha` values across exactly the same sizes. Its
registered contrast is therefore `alpha_mean-eta_mean/shared_z`; no size weighting is fitted or
chosen after inspection.

Equivalence passes only when the paired 90% bootstrap interval lies wholly inside `[-0.08,0.08]`
and has full width at most `0.10`. Spatial and temporal estimates must be at the same beta; helicity
colocation tolerance is `|Delta beta|<=0.04`. A standard-error plug-in approximation is not the
primary test.

---

## 12. Free-amplitude helicity compatibility

The same samples yield the renormalized response `g(L,beta)=beta*Upsilon_tilde`. The primary surface
is

\[
g(L,\beta)=A_{\rm crit}\left(1+\frac{1}{2(\log L+C)}\right)
+S(\beta-\beta_c)+Q(\beta-\beta_c)^2,
\]

with `Acrit,C,S,Q,beta_c` all free under the broad frozen bounds in the JSON. `2/pi` is not used to
locate, fit, constrain, or initialize the surface. At least four sizes and 2,000 paired-unit
bootstrap replicates with at least 90% valid are required.

The helicity stationarity series centers both lattice-current components by their full-trajectory
means before forming each frame's fluctuation contribution. Its series mean therefore equals the
reported finite-temperature helicity exactly; a bond-cosine-only or uncentered-current proxy cannot
admit a trajectory.

The exact label is `HELICITY-COMPATIBLE-WITH-2PI`. It is earned only when the free `Acrit` 95%
interval contains `2/pi` and has full width at most `0.12`. Synthetic amplitudes
`{0.50,2/pi,0.80}` test against snapping. Interval containment is compatibility, not confirmation,
equivalence, or proof of the universal jump.

---

## 13. Optional connected task signal

Raw task score does not define a persistence horizon. If an optional task channel is run, it uses a
preregistered held-out score paired with the identical-query, identical-seed, identical-lag,
identical-readout label-permutation null:

\[
S_{\rm task}(k)=S_{\rm observed}(k)-S_{\rm null}(k).
\]

A `ConnectedTaskSignal` receipt exists only if the paired simultaneous 95% lower band is
nonnegative at every preregistered lag. Clipping and absolute values are forbidden. Otherwise the
signed observations remain in the record, the token is `NO-CONNECTED-TASK-SIGNAL`, and no
task-signal horizon is computed. This optional channel never enters the primary adjudication.

Even a valid connected-signal horizon is observer- and task-specific. It is not semantic memory,
protected retention, rank growth, novelty, capacity, or generalization.

---

## 14. Controls

Hot cells `beta={0.80,0.95}` should favor non-power alternatives when gauge-admissible; low
magnetization is gauge censoring, not manufactured exponential evidence. Cold cells
`beta={1.30,1.60}` may remain algebraic throughout QLRO and are not transition-negative controls.

Instrument controls are time-origin block shuffling of signed `C`, site permutation of signed `G`,
planted exponentials and signed damped oscillations, and planted low-magnetization failures. Their
outcomes are reported verbatim and never relabelled.

---

## 15. Closed record semantics and hostile mutants

The primary key contains prereg, code, and environment hashes plus `L`, `beta`, unit seed,
initialization, anneal seed, and production seed. Raw records must include the sample-chunk hash
chain, sample count/stride, all diagnostic series, helicity moments, signed spatial/temporal
correlations, and gauge-valid origin counts. Adjudication records admit exactly the 17 frozen
fields in the JSON: four by-beta maps, the two beta sets and their deterministic witnesses, the
three global channel flags, censor counts, invalid reasons, helicity locations, the seven-entry
truth map, and one terminal token. Missing, duplicate, or additional adjudication fields fail
closed.

Eleven receipts are mandatory: provenance, seed census, same-chain, stationarity, gauge, coupled
censor, model comparison, `Z_RESOLVED_V2`, paired dynamic equivalence, helicity compatibility, and
adjudication. Unknown adjudication fields, duplicate or missing primary keys, and nonfinite numeric
values map to `INVALID-SCHEMA`.

The cohort analysis carries an exact eleven-entry receipt index. The first ten entries resolve to
embedded analysis records; the eleventh resolves only to the separately sealed
`adjudication.json`. Both valid and invalid adjudications retain exactly the frozen 17 fields. An
invalid record sets all seven scientific predicate values false, so diagnostic channel values
cannot leak scientific credit through a validity failure.

The checker must reject all 32 frozen semantic mutants: unauthorized execution, prior-seed
collision, trajectory-formula mismatch, census-digest mismatch, nonpositive-point deletion,
absolute-valued ACF, disabled gauge, cap imputation, a second z predicate, widened dynamic margin,
helicity confirmation language, clipped task signal, a missing receipt, a changed terminal-map
value, an unknown nested override, weakened helicity compatibility, exact imputation of an absent
crossing, permission to claim a rigorous BKT theorem, overlapping multi-beta scientific tokens,
and a dropped adjudication field, plus eight V3 guards covering a hidden prospective correction,
reintroduction of nested extensions into the nonnested AICc gate, dropped or widened spatial-offset
equivalence, dropped or widened spatial-cutoff equivalence, and dropped or widened temporal-cutoff
equivalence, plus changes to the temporal lag grid, artificial block-join correlations, replacement
of the interval/right-censored likelihood by point SSE, and a helicity optimizer initialized at
`2/pi`.

---

## 16. Deterministic outcomes

Invalid reasons are checked first, in this exact order:

1. `INVALID-SCHEMA`
2. `INVALID-PROVENANCE`
3. `INVALID-SEED`
4. `INVALID-CALIBRATION`
5. `INVALID-SAME-CHAIN`
6. `INVALID-STATIONARITY`
7. `INVALID-CENSOR-CAP`

Otherwise the checker forms two sets over the exact critical domain
`{1.10,1.12,1.14,1.18}`:

- `joint_passing_betas`: spatial and temporal power colocate, `Z_RESOLVED_V2` passes, paired dynamic
  equivalence passes, and a helicity-compatible location lies within `|Delta beta|<=0.04`;
- `unresolved_colocation_betas`: spatial and temporal power colocate but `Z_RESOLVED_V2` is false.

`JOINT-COMPATIBLE` is true iff the first set is nonempty; its witness is the smallest numeric beta
in that set. `Z-CENSORED` is true iff the joint set is empty and the unresolved set is nonempty;
its witness is the smallest numeric unresolved beta. Only when both sets are empty do the global
spatial (`S`), temporal (`T`), and helicity (`H`) flags partition the outcome into
`SPATIAL-ONLY`, `TEMPORAL-ONLY`, `HELICITY-ONLY`, `NULL`, or `PARTIAL`. `PARTIAL` requires at least
two of `S,T,H`; the three single-channel cases require exactly their named flag; `NULL` requires
none. The checker exhaustively evaluates all 32 Boolean combinations and requires exactly one of
the seven predicates to be true. There is no scientific first-match priority to hide overlap.
Here `S` and `T` range over the beta-level flags across all nine frozen betas, not only the four
critical-window entries retained in the joint-colocation maps.

---

## 17. Custody and stopping rule

The successor runner must refuse before output creation or RNG construction unless a governed
pre-unblinding calibration receipt is already PASS and an exact prospective execution request has
been Git-bound by a distinct engineering Candidate, independently software-reviewed, and closed by
an external COMPLETE Living Mind v2 authorization Decision. The request binds the execution-ready
scientific WorkSpec/Candidate, V3 preregistration and checker, successor contract, authorization
schema, runner, analysis, result validator, Foundation closure inputs, calibration receipt,
environment, output volume, and one-shot lease request. The later envelope and trusted lease repeat
those identities exactly. A COMPLETE scientific Decision is deliberately post-run because v2
requires it to follow the RunReceipt and result Reviews; it is never used circularly to authorize
its own experiment. The request's volume identifier is derived only from identities already fixed
before that request: the authorization work ID, scientific WorkSpec/Candidate, execution ID, and
nonce digest. The later engineering Decision is bound independently by the envelope, lease, and
spent global claim; putting its digest into the pre-Decision volume hash is forbidden as circular.

An authorized execution must produce append-only raw chunks and a cryptographic chunk chain,
complete provenance and seed census, per-trajectory stationarity/gauge/coupled-censor receipts,
correlated-error model receipts, the sole z receipt, paired dynamic and helicity receipts, and the
frozen token plus every secondary diagnostic.

This package has not executed the experiment. Its load-bearing contribution is a falsifiable bridge:
space, signed time, slowing, and stiffness must survive together on the same matter under one
auditable censor law. If one plank breaks, the record says exactly which plank broke. The rest of
the castle does not get to borrow the missing beam.

### Prospective implementation-scale receipt

The V3 successor projects 360 trajectories, 137,520,000 Euler-Maruyama lattice steps,
1,200,844,800,000 site updates, 17,280 raw chunks, and a minimum of 212.585 GiB of phase payload.
The independent validator deterministically repeats all 137,520,000 steps, so execution plus
validation requires 2,401,689,600,000 site updates before counting analysis. Under the
all-cells-admitted upper envelope, execution plus full validator replay also evaluates
13,468,583,682,048 signed spatial/temporal site-pair terms and performs up to 229,632,000,000
spatial, 564,929,040,000 temporal, and 8,640,000,000 helicity-record bootstrap aggregations.

Those are exact operation-count receipts, not a runtime claim. A simulator-throughput input may
project only the dynamics portion; no official wall-clock claim is available without a separately
measured analysis benchmark. The engineering authorization must judge the disclosed operation
counts and bind an environment/resource plan capable of both the run and its full replay. Synthetic
development tests receive no runtime or empirical credit, and no frozen science seed may be
instantiated merely to obtain a benchmark.

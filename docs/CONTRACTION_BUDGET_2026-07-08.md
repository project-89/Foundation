# THE CONTRACTION BUDGET + THE SOFT-MODE READOUT — the design equation, done honestly

*Foundation theory note, 2026-07-08 · R3 (theory; NO lake, NO verdict rig, NO git write — `foundation/`
is a NESTED repo, the orchestrator commits). Own NEW files: this doc +
`experiments/ep_kuramoto/contraction_budget_check.py` (a deterministic in-vitro of the theorem's
convention, `default_rng` only, no raw `hash()`, <2 s — the same tier as `delta_ep_check.py`, NOT a
verdict). Every `file:line` was opened on disk this session before being cited (INTEGRITY SCAR); no
number is remembered — each is produced by the algebra/check below or read from a frozen token at its
line.*

**Tiers (never rounded up).** `PROVEN-KERNEL` [Lean, blessed-three `{propext, Classical.choice,
Quot.sound}`, no `sorry`] · `PROVEN-PAPER` · `DERIVED` [algebra shown here] · `MEASURED` [frozen token+sha
OR this session's deterministic in-vitro] · `CARRIED` [imported/standard] · `HYPOTHESIS` [what the Build
rig would test] · `REFUTED`.

**Inherits the standing errata (`docs/ERRATA_2026-07-09.md`, `c827103`).** W2 is a **GATING** wall, not
"the only wall"; W3 is RESOLVED-BY-CONCESSION / scoped-to-toy; the "criticality is the unique
bind+separate regime" conjecture is **REFUTED** (separation is best DEEP-ORDERED, not the edge, not
`2/π`); GROWTH placement is UNRESOLVED (quantization), not null; δ **IS** EP-trainable
(`docs/DELTA_QUESTION_2026-07-08.md`, `delta_ep_check.py` — `Mouth.lean:20` still carries the stale claim).
Nothing below over-rides those. `2/π` / `R₀=0.30320246` (`R0Interval.lean:253`) is IMPORTED and appears in
**no** derivation here (anti-circularity).

---

## VERDICT (one line, and it corrects the brief's own framing)

**The isotropic-vs-anisotropic dichotomy is NOT the decisive axis.** A deterministic linear settle
`y=J·d`, however anisotropic, is **Fisher-SNR-NEUTRAL** for a rotatable (learned) readout when its noise
co-transforms and `J` is invertible — the Mahalanobis distance is a linear invariant (§2.1, DERIVED +
MEASURED check A). Over-separation is therefore **unnecessary against the deterministic contraction alone.**
What makes anisotropy fatal is a **POST-SETTLE FLOOR** — a second noise source (finite-T thermal, readout
resolution `ρ`, or — in the actual `T=0` rig — the **nuisance/context** imprint the settle folds into the
readout) that is **NOT** co-transformed by `J`. Against that floor the per-mode surviving Fisher is
`Δd_k²/(σ_d² + T·λ_k)` (§2.3): class content on **SOFT** modes (small `λ`) survives; on **STIFF** modes it
is crushed `∝1/λ_k`. This is exactly the brief's "stiff→crushed / soft→survives" — but the crush is a
**floor** effect, not a deterministic-contraction effect, and that is why **`G_emp≈0.05` does NOT track
`λ_min(H_FF)`** (§2.4): survival is a *distributed soft/stiff placement* property, not the single softest
eigenvalue. And it is exactly why **W2-STANDS**: the anisotropic settle **preserves** linear/Fisher
decodability (`m1` decode `0.575 > ` chance `0.125`) while **destroying** the Euclidean-metric
clusterability the unsupervised ruler keys on (`m1` recovery `0.053 ≈ 0`) — the Mahalanobis-survives /
Euclidean-dies signature (§2.5, MEASURED check C + `out_w2_intervention.log`).

**The soft-mode readout is FORCED (it is the Fisher-optimal discriminant), and the learned-linear ceiling
IS it — but it is NOT literally "the soft-mode projector."** The optimal readout `w*=Σ_y⁻¹Δy` is the
*whitened* class-mean difference; it shares the **soft SUBSPACE** with a naive soft-projector (both read
above chance where a stiff-projector is at chance, §3, MEASURED check D) but additionally whitens within it
(second-order). So "is the mouth's fitted δ just the soft-mode projector?" → **NO, verified** — it is the
whitened Fisher discriminant, soft-*subspace*-supported. That still unifies the readout verdict with the
contraction budget: the learned-linear ceiling is the **Fisher ceiling = the surviving soft-mode
information** (§3.3).

---

## 1. Setup — the settle is a LINEAR remap, and the object is a MATRIX

**The settle is (to first order) a linear map, MEASURED.** `docs/READOUT_DIAGNOSIS_2026-07-08.md §5` isolated
it against four alternatives: the settle's transformation of the drive imprint is *"a plain **general linear
remap**"* — **not** nonlinear (P1 `Δ_nl=0`), **not** a global gauge rotation (P2), **not** a low-variance
hide (P3: signal in the **top / high-variance** modes, `u_lowvar_energy=0.004`, top-3-PC ablation collapses
`0.95→0.69`), **not** high-dimensional (P4: participation ratio ≈4). A **learned linear head** recovers it
(`0.98` at Δ=1); a codeword-pinned template cannot. So the linear-response object below is not a
convenience — it is the measured shape of the settle.

**The settle map and its two derivatives (CARRIED from `docs/BINDING_VS_SEPARATION_2026-07-08.md`,
kernel-anchored).** Clamp the drive sites `S` at `d`, let the free sites `F` descend the restricted
Kuramoto energy (`BindingRelaxation.lean:90` `restrictedEnergy_hasGradientAt`, `:164`
`kuramoto_binding_omegaLimit_subset_critical`, `:148` `binding_unique_critical_of_strictMonoGrad` — the
settle `Φ:d↦y*(d)` is a **function of the drive alone** on the convex branch, PROVEN-KERNEL leg-iii cond.).
Its two Jacobians:

- binding (state contraction): `H_FF := Hess_y H_S(y*)`, rate `λ_bind = −λ_min(H_FF)`
  (`BINDING_VS_SEPARATION §2.1`);
- separation (drive sensitivity, the settle Jacobian): **`J := ∂y*/∂d = −(H_FF)⁻¹ H_FS`**
  (`§2.2`, IFT), operator-norm gain `G = ‖J‖ = ‖(H_FF)⁻¹H_FS‖`.

The trade-off law is `|λ_bind|·G ≈ ‖H_FS‖` (`§2.3`, DERIVED). **The brief's key instruction — "G is a
MATRIX, so the right object is the ratio of projections onto the settled directions, NOT a scalar" — is
correct and is the whole point of §2:** we must carry `J` as an operator and ask what it does to *signal*
and *noise* separately, not multiply a scalar `G` onto a `d′`.

**The design equation under test (`DRIVE_MAPS_2026-07-08.md §2.4`, DERIVED there):** to first order the
settled gap is `‖Φ(E(m))−Φ(E(m'))‖ ≈ G·‖E(m)−E(m')‖`, and with `G_emp≈0.05` (18× contraction) *"the drive
map must over-separate concepts by ~20× the readout resolution to survive the settle."* §2 below shows this
inequality is **conditional** — it bites only against a floor, and is scalar-`G` reasoning that the matrix
analysis corrects.

---

## 2. (a) THE POST-SETTLE SNR CONDITION — matrix, not scalar

### 2.1 The Mahalanobis theorem — anisotropic contraction is Fisher-SNR-NEUTRAL (DERIVED + MEASURED)

Between-class drive separation `Δd`, within-class drive noise `Σ_d = σ_d² I`. Settle `y=J·d`. The signal
and the noise pass through the **same** `J`:

```
settled signal:  Δy   = J·Δd
settled noise:   Σ_y  = J Σ_d Jᵀ = σ_d² J Jᵀ            (drive noise co-transformed)
```

The Fisher-optimal (LDA/Bayes) separability is the Mahalanobis distance
`d′²_settled = Δyᵀ Σ_y⁻¹ Δy`. Substitute:

```
d′²_settled = (JΔd)ᵀ (σ_d² JJᵀ)⁻¹ (JΔd)
            = (1/σ_d²) Δdᵀ Jᵀ (JJᵀ)⁻¹ J Δd
            = (1/σ_d²) Δdᵀ Δd                          ⟸  Jᵀ(JJᵀ)⁻¹J = I  for invertible J
            = d′²_drive .                                                          ∎ (DERIVED)
```

**For ANY invertible `J` — isotropic `J=G·I` OR fully anisotropic — the Fisher SNR is EXACTLY preserved.**
An invertible linear map is a change of coordinates; Fisher information / Mahalanobis distance is invariant
under it. The brief's option "isotropic ⇒ SNR preserved ⇒ over-separation unnecessary" is **true but the
converse is false**: anisotropy alone does *not* cost SNR. **MEASURED** (check A, `contraction_budget_check.py`):
with `cond(H_FF)=60` and `J=−(H_FF)⁻¹` (maximally anisotropic, gains `1/λ ∈ [0.017,1.0]`), the optimal
decode is `drive=0.459`, `settled(Jd)=0.459`, `|diff|=0.000`.

**Corollary — the brief's decisive question, re-answered.** The isotropic/anisotropic distinction is **not**
decisive. Three things (and only these) can make the settle cost SNR, and they are what the rest of §2
prices:

1. **a POST-SETTLE FLOOR** not co-transformed by `J` (thermal, readout `ρ`, or nuisance) — §2.3;
2. **DEGENERACY** — `J` singular in the class direction (the class info was never injected, or is
   annihilated) — the rank-1 golden-hash finding, and `CONTRACTION_COROLLARY_DESIGN §5` branch (ii);
3. **a FIXED (non-rotatable) readout** — then the anisotropic rotation of the class direction is lost;
   `READOUT_DIAGNOSIS §5`'s "wrong linear map" (the emergent codeword template).

### 2.2 Why a scalar `G` is the wrong object (and where `0.05` and `0.98` both come from)

`W2_DIAGNOSIS §4` reports **two** different "gains", and §2.1 explains why they diverge:

- the **operator norm** `‖(H_FF)⁻¹H_FS‖_{R,C} ≈ 0.98` — an `O(1)` map, **not** a strong contraction. This
  is `‖J‖`, and by §2.1 a map of norm ~1 (or any norm) is SNR-neutral for the optimal readout.
- the **empirical nuisance-invariant semantic gain** `G_emp ≈ 0.05` (~18× compression), *"~18× larger than"*
  the operator norm would predict for the specific semantic, context-invariant direction.

The 18× gap between `‖J‖≈0.98` and `G_emp≈0.05` is **not deterministic contraction** (that is SNR-neutral,
§2.1). `W2_DIAGNOSIS §4`'s own words: *"the settle preserves generic drive-sensitivity but **scrambles the
specific semantic, context-invariant direction** ~18× harder than the worst-case linear bound — a measured
'the medium scrambles the phases' (GAUGE-FAILS flavor), on top of pure contraction."* "Scramble" = a
**rotation** of the class direction into a subspace + a **floor** competing on the readout — i.e. escapes
(1) and (3), not scalar magnitude. DERIVED reading of a MEASURED token.

### 2.3 The floor is the wall — the per-mode Fisher (DERIVED + MEASURED)

Add a post-settle floor `Σ_th` **independent of and not co-transformed with** the class signal. The
physically clean instance is finite-T equipartition of the free sites, `⟨δy_k²⟩ = T/λ_k`
(`BINDING_VS_SEPARATION §4:264`, CARRIED), i.e. `Σ_th = T·(H_FF)⁻¹`. (In the actual `T=0` rig the floor is
**not** thermal — it is the per-context init + per-input **distractor** golden clamp the settle mixes into
`R` (`w2_intervention.py:236` `cl_dist`); same math — a floor not co-transformed with the class — different
origin. Flagged, not hidden.) In the `ω`-channel `H_FS=I ⇒ J=−(H_FF)⁻¹`, in the eigenbasis of `H_FF`:

```
signal_k      = Δd_k / λ_k                 drive-noise_k = σ_d²/λ_k²        thermal-noise_k = T/λ_k
per-mode Fisher  =  (Δd_k/λ_k)² / (σ_d²/λ_k² + T/λ_k)  =  Δd_k² / (σ_d² + T·λ_k) .          ∎ (DERIVED)
```

**The deterministic contraction cancels** (both `signal` and `drive-noise` carry `1/λ`); the surviving
per-mode Fisher `Δd_k²/(σ_d²+T·λ_k)` is:

- **SOFT modes** (`λ_k` small): `T·λ_k → 0`, Fisher `→ Δd_k²/σ_d²` — **preserved, no over-separation
  needed.**
- **STIFF modes** (`λ_k` large): `T·λ_k ≫ σ_d²`, Fisher `→ Δd_k²/(T·λ_k)` — **crushed `∝ 1/λ_k`.**

**MEASURED** (check B): class on the 3 softest modes (`⟨λ⟩=1.5`) → settled decode `0.316`
(per-mode-Fisher~1.82); class on the 3 stiffest (`⟨λ⟩=43`) → `0.144 ≈` chance (Fisher~0.10). The brief's
"stiff→crushed / soft→survives" is confirmed — **as a floor effect on `H_FF`'s spectrum, exactly as the
brief anticipated it is testable from that spectrum.**

### 2.4 Interpreting "G_emp does NOT track λ_min(H_FF)" (the brief's decisive clue)

`W2_DIAGNOSIS §4` measured: as `g` sweeps the operating point, `λ_min(H_FF)` runs `0.66→16.6` (a 25× swing)
but `G_emp` barely moves (`0.053→0.058`). Two readings, both DERIVED, both consistent with §2.3:

1. **The discriminating direction is NOT the softest mode.** If the class lived on the single softest mode,
   `G_emp ∝ 1/λ_min` and would swing 25× with `g`. It does not. So the class direction is **distributed over
   non-soft (bulk/stiff-ish) modes** — precisely where the `T·λ_k` floor crushes it. Survival is a
   *placement* property (which modes the class occupies), **not** `λ_min`. This is the brief's own inference,
   confirmed: "the discriminating direction is NOT the softest mode."
2. **The flatness in `g` points AWAY from a pure-thermal floor, TOWARD alignment/rank.** A pure thermal
   penalty `T·λ_class` would itself scale with `g` (`λ∝g`), so a thermal-only account predicts `G_emp∝1/g` —
   **refuted** by the flatness. What *is* `g`-flat is a **rotation/alignment** loss: pure scaling of `H_FF`
   leaves its **eigenvectors** fixed, so the overlap of the class direction with the (fixed-readout /
   context-invariant) measurement direction is `g`-independent — flat. So the 18× `G_emp` is dominated by
   **the class direction being rotated off the readout and onto non-soft modes** (a "scramble"), reinforcing
   §2.2. The floor and the misalignment stack; the flatness fingerprints the misalignment.

### 2.5 W2-STANDS, mechanically EXPLAINED — Mahalanobis survives, Euclidean dies (MEASURED)

The frozen **W2-STANDS** verdict (`4412682`, `out_w2_intervention.log`, `w2_intervention_results.json`) on
the M-1 similarity-preserving map, same substrate, deep-ordered `g=3.0`:

| arm | eigvec-recovery (unsupervised, PRIMARY) | supervised held-out decode | note |
|---|---|---|---|
| golden (DG-FAILS anchor) | `0.026` | `0.109 ≈` chance | standing negative |
| **m1 (intervention)** | **`0.053`** (`recov_lift_ok=False`) | **`0.575`** (`sup_lift_ok=True`) | the split |
| scramble (cap ctrl) | `0.010` | `0.115` | mechanism control |
| m1_drive (CEILING) | `0.814` | `0.986`, `d′=7.42` | the info at the drive |

The token's own note (`w2_intervention.py:522`): *"a trained probe reads the settled readout (a
W3-decodability effect) but the settle DESTROYS the unsupervised-clusterable GEOMETRY — the SEPARATION (W2)
wall stands EVEN THOUGH THE INFO IS LINEARLY PRESENT."* **§2.1 + §2.3 is the mechanism:**

- The **supervised decode** (`0.575 >` chance `0.125`) is a **Fisher/Mahalanobis** read — it whitens, so it
  recovers the surviving soft-mode Fisher (the invertible settle preserved it, §2.1; the floor degraded the
  stiff part, §2.3). It sits *below* the drive ceiling `0.986` because the stiff-mode class content was
  crushed by the floor.
- The **eigvec-recovery** ruler (`w2_intervention.py:312` NJW spectral clustering: `_standardize` →
  **Euclidean** affinity → Laplacian → clusters) is a **Euclidean-metric** read. The anisotropic `J` warps
  between-vs-within Euclidean distances non-uniformly — clustering **collapses** (`0.053 ≈ 0`).

**MEASURED** (check C): floor + anisotropic `J`, class on a soft+stiff mix → learned Fisher decode
`drive 0.666 → settled 0.300` (still `>` chance) while Euclidean clusterability `drive 0.867 → settled
0.598` (collapsing toward the no-structure value `1.0`). **This is the W2-STANDS pattern reproduced from
first principles:** the anisotropic settle is a **metric-warp** that kills unsupervised (Euclidean)
separability without killing the (Fisher/linear) information. The W2 PRIMARY ruler was, by design
(`w2_intervention.py:33` "capacity-IMMUNE... a supervised probe can exploit weak nuisance dims; clustering
cannot"), the exact ruler the anisotropic contraction defeats.

> **The honest re-statement of "W2-STANDS":** it is *not* that the information is destroyed (it is linearly
> present, `0.575`). It is that the **unsupervised-Euclidean geometry** is destroyed by the anisotropic
> metric-warp — which is a statement about the **readout metric**, exactly the `CONTRACTION_COROLLARY_
> DESIGN §5` warning: *"Distinct fixed points ≠ `d′`-separable fixed points... A contraction can keep images
> distinct yet push inter-class separation below intra-class noise."* The corollary named this; §2 quantifies
> it.

---

## 3. (b) THE SOFT-MODE READOUT — forced, and it is (subspace-wise) the learned map

### 3.1 The Fisher-optimal readout is FORCED, not an arbitrary fit

The readout that maximizes settled separability is the Bayes-optimal linear discriminant
`w* = Σ_y⁻¹ Δy` — **forced** (no linear readout beats it; it is the unique argmax of `d′²`). In the
eigenbasis, with the §2.3 floor, its per-mode weight is
`w*_k = Δy_k / (σ_d²/λ_k² + T/λ_k) · (…)`, and its achieved separability is the per-mode-Fisher sum
`Σ_k Δd_k²/(σ_d²+T·λ_k)` — the soft-mode-dominated survivor. So "the readout that keys on the near-zero
eigendirections" is **forced as the Fisher-optimal solution *in the presence of a floor*** — and it is
*value-free* (carries no `2/π`).

But "keys on soft modes" needs a precise object. Two different things are true and must not be conflated:

- the **surviving-information SUBSPACE** is the soft modes (§2.3) — DERIVED + MEASURED (check B, D);
- the **optimal weight VECTOR** `w*=Σ_y⁻¹Δy` is the **whitened** discriminant. Whitening `Σ_y⁻¹` *divides
  by the noise*, and the soft modes are the **noisiest** (`Σ_th,k=T/λ_k` largest for small `λ`), so `w*`
  **de-weights** the raw soft directions relative to a naive projector. `w*` is therefore **NOT literally a
  projector onto the near-zero eigendirections of `H_FF`.**

### 3.2 Is the learned map "just the soft-mode projector"? — NO, verified (MEASURED)

The brief asked to *verify, not assert*, whether the mouth's fitted projection is the soft-mode projector.
**It is not** — but the two share the readable subspace. **MEASURED** (check D), class on soft modes,
floor on:

```
learned whitened LDA (full space) = 0.287     soft-mode projector = 0.341     stiff-mode projector = 0.134  (chance 0.125)
```

- **soft-projector (`0.341`) ≫ stiff-projector (`0.134 ≈` chance)** → the readable information lives on the
  **soft subspace**, from the readout side (this is the READOUT-side twin of §2.3's decode-side result, and
  of `READOUT_DIAGNOSIS P3`: "signal in the top / high-variance modes" = soft modes by equipartition
  `⟨δy_k²⟩∝T/λ_k`).
- **soft-projector (`0.341`) actually BEATS full whitened LDA (`0.287`)** here — because projecting onto the
  soft subspace *discards the thermally-crushed, finite-sample-noisy stiff modes* (a regularizer). So the
  literal soft-projector is a **good, sometimes better** practical readout — but its win over full-LDA is
  **finite-sample / regime dependent** and I do **not** promote an ordering. The invariant is: **both live
  on the soft subspace; the learned map fits the whitened version, which is soft-subspace-supported with a
  second-order in-subspace whitening.**

So: *"is the fitted δ just the soft-mode projector?"* → **NO** (it is the whitened Fisher discriminant).
*"is the fitted δ the rotation onto the surviving directions?"* → **YES, at the subspace level** — it keys
on the soft (surviving) subspace, which is the load-bearing content.

### 3.3 This UNIFIES the readout verdict with the contraction budget (with the caveat kept)

`READOUT_DIAGNOSIS §5` (MEASURED): the settle is "a plain general linear remap"; the emergent readout fails
because it templates against the **input codeword** `c_v` (the "wrong linear map"); a **learned linear
head** recovers `0.98`. §2–§3 identify that head: it is the **whitened Fisher discriminant**, which (a) by
§2.1 recovers all SNR the invertible settle preserved, and (b) by §2.3 is dominated by the soft-mode
survivors the floor spared. **The READOUT-LEARNED-LINEAR-CEILING = the Fisher ceiling = the surviving
soft-mode information.** The fitted δ (`docs/DELTA_QUESTION_2026-07-08.md`: the whole complex readout
coupling `c=Je^{iδ}` is EP-trained, `Mouth.lean:92` `mouthCouplingEP_affine`) is EP learning **exactly
this rotation onto the surviving directions** — the two verdicts are one object. The unification is real;
the one honest correction to the brief's tentative form is §3.2: it is the whitened discriminant, *not* the
naive soft projector. VERIFIED, not asserted.

---

## 4. (c) THE THREE ROUTES, priced honestly

### Route 1 — OVER-SEPARATE AT INJECTION (~20×): capacity-bounded, and CEI-1 tension is REAL but subtle

Scaling the between-class drive separation `Δd → s·Δd` lifts **every** mode's Fisher by `s²`
(`s²·Δd_k²/(σ_d²+T·λ_k)`), so it *does* beat the floor — it can push crushed stiff-mode classes back above
`ρ`. Cost, priced on the two things the brief named:

- **Does over-separating break CEI-1 metric fidelity?** A **global** scale `s` is a similarity transform: it
  preserves *ratios* of distances, so pure over-separation does **NOT** break the metric — it **consumes
  dynamic range.** The substrate is a **torus** (phases mod `2π`): `s·Δd` **wraps** once class separations
  exceed the range, and CEI-1 breaks *catastrophically* (aliasing) at wrap. So the ceiling is **CAPACITY**,
  not fidelity: with `C` concepts each needing `s×` margin, `s·(inter-class angle)·C ≲ 2π` — over-separation
  is free for small `C`, impossible for real vocab. (`w2_intervention.py:214` `gain` is exactly this knob;
  `DRIVE_MAPS §2.4`: "enough gain that between-concept clears `ρ/G`, not so much that within-concept wraps.")
- **The genuine tension (similar-close vs classes-far).** The *useful* over-separation is **NOT** a global
  scale — it is boosting between-class margin **while holding within-class jitter small** (else within-class
  also grows past `ρ/G`). That is a **contrastive** transform (contract within, expand between), which is
  **not an isometry**: it **flattens fine-grained within-class similarity by design.** So the honest exchange
  is: *pure* over-sep = capacity-bounded, fidelity-preserving, blunt (lifts even the soft modes that did not
  need it); *margin-boosting* over-sep = the effective kind, and it **does** trade fine similarity fidelity
  for class margin. The brief's tension is real and lands on the margin-boosting variant. DERIVED.

### Route 2 — REDUCE CONTRACTION: exchange rate `|λ_bind|·G ≈ ‖H_FS‖`, and it is NET-NEGATIVE where measured

To raise `G` by factor `f` (less contraction), the trade-off law forces `λ_min(H_FF) ↓` by `f` (reciprocal,
`BINDING_VS_SEPARATION §2.3`). The exchange rate is `‖H_FS‖` (constant): **binding-margin traded for
separation-gain at unit price `‖H_FS‖`.** Effect on the §2.3 floor: softer `λ_k` shrinks the penalty
`T·λ_k` — *helps* a stiff-mode class **iff the floor is thermal.** But:

- at `λ_min→0` the fixed point folds → the isometry breaks (similar drives jump basins, `DRIVE_MAPS §2.5`),
- and in the **measured** (nuisance-dominated, not thermal) regime, stiffer coupling **cleans** the
  nuisance/context imprint faster (consensus suppresses it) — so **W2 §5 measured the optimum DEEP-ORDERED /
  STIFF, not soft** (`g*≈3.3`, `λ_min≈10`), refuting "reduce contraction to separate."

**Net:** Route 2's exchange rate is DERIVED (`|λ_bind|·G≈‖H_FS‖`); the *sign* of its net benefit is
**regime-dependent** — positive only if the floor is thermal, **negative in the measured nuisance regime**
(W2 §5, MEASURED). It fights binding and, where it was actually tried, lost. Do not lead with it.

### Route 3 — KEY ON SOFT MODES: free for discrimination; lossy only for stiff-mode STABLE STORAGE

Reading the soft subspace recovers the surviving Fisher `Σ_{soft} Δd_k²/σ_d²` and **discards** the
stiff-mode components. Is that free, or does it discard bound information?

- **For the discrimination task: FREE.** The stiff-mode class components were already crushed below the
  floor (§2.3) — soft-keying discards only *already-dead* class information. Check D: soft-projector `0.341`
  loses nothing to (in fact beats) the full read. FREE.
- **The one thing it DOES discard: stiff-mode STABLE STORAGE.** Binding-as-memory writes deep/stable content
  on **stiff** modes (deep basins = `λ` large = long-lived). Soft-keying drops those. So Route 3 is free for
  *separation* but lossy for *reading a deep stored memory* — this is the **binding⊥separation trade
  reappearing at the readout**: you cannot both store a memory in a deep (stiff) basin **and** read its
  class identity after the floor (which lives on soft modes). The soft-mode readout reads exactly the
  **separable** part — which is the part binding did **not** crush — a consistent, not free-lunch, story.
  DERIVED.

**Relation of the three:** Route 3 (soft-key) is the **surgical** version of Route 1 (over-separate): over-sep
lifts *all* modes uniformly (wasteful — soft modes did not need it, and it burns torus capacity); soft-key
just reads the modes that survived. Route 2 is orthogonal and, measured, counter-productive. **Ranked:
soft-key (free) ≻ over-separate at injection into the soft subspace (`H_FS=I` ω-channel drives every mode
incl. soft, `DRIVE_MAPS §2.4` — CEI-2 automatic) ≻ reduce contraction (fights binding).**

---

## 5. (d) PREDICTIONS before the Build fires, + per-route falsifiers

**End-to-end pipeline prediction (HYPOTHESIS).** With the `DRIVE_MAPS` recommended build (JL meaning→`ω` on
the native channel `H_FS=I`, deep-ordered, learned-linear readout):

- The learned-linear readout will recover the **soft-mode-localized** surviving Fisher and land **above** the
  W2 floor (supervised decode `> 0.575`), **below** the drive ceiling (`0.986`) by the stiff-mode class
  content the floor crushes. The **unsupervised** (Euclidean) recovery will stay **low** unless the map keeps
  the class **entirely** on soft modes (a metric-warp cannot be undone unsupervised).
- The `ω`-channel (`H_FS=I`) drives **every** mode incl. the softest, so it should place more class content
  on soft modes than a phase-subset clamp → **exceed** the phase-clamp floor. Prediction: `OMEGA-MAP` ≥
  `JL-FLOOR`, approaching the ceiling **only** to the extent the class lands soft.
- **Over-separation** (Route 1) will show **rising-then-collapsing** decode in the gain `s`: up while stiff
  classes clear the floor, collapse at torus wrap. Non-monotone.
- **Deep-ordered** stays optimal (Route 2 counter-productive), reproducing W2 §5.

**Falsifiers (two-sided, each stated so the data can kill the route):**

| route | FALSIFIED if | CONFIRMED if |
|---|---|---|
| **1 over-separate** | held-out decode is **FLAT** in gain `s` (then either Fisher already preserved — no floor — or a **degeneracy** scaling cannot fix; over-sep is not the lever) | decode rises with `s` then **collapses** at wrap (floor beaten, torus-bounded) |
| **2 reduce contraction** | softer coupling **IMPROVES** held-out decode (⇒ floor is **thermal**, not nuisance; contradicts W2 §5) | stiffer improves / softer folds the isometry (W2 §5 stands) |
| **3 soft-key** | reading soft modes gives **NO lift** over reading all/random modes (⇒ class **not** on soft modes — DRIVE-SOFT-ALIGNMENT false; this is the `SOFT-MODE-ALIGN-RECOVERS` token, `DRIVE_MAPS §4`) | soft-mode read `≫` stiff-mode read at the same operating point (check D pattern on the engine) |

**The single most informative Build experiment** is Route-3's falsifier = `DRIVE_MAPS`'s
`SOFT-MODE-ALIGN-RECOVERS` = `BINDING_VS_SEPARATION §5` P-KEY: inject the class along the soft eigenvectors of
`H_FF` and check the lift. If it fires, the 18× is recoverable by **aiming** (soft-key), and the whole
contraction budget reduces to a **placement** obligation on the drive map, not a magnitude problem. If it
does not, the class direction is **degenerate at the drive** (Route-1/3 both dead — a rank problem, back to
the golden-hash rank-1 wall).

**A cross-cutting falsifier of this entire note.** If, on the engine, an anisotropic settle **also** kills
the *supervised/Fisher* decode (not only the unsupervised clustering) — i.e. `m1` supervised decode drops to
chance — then §2.1's Mahalanobis-invariance does **not** transfer (the settle is **not** an invertible
linear remap at scale, contradicting `READOUT_DIAGNOSIS §5`'s `Δ_nl=0`), and the "floor + rotation, not
degeneracy" diagnosis is wrong — it would be a genuine **degeneracy** (Route (2) of §2.1's corollary). The
W2-STANDS split (`sup_lift_ok=True` while `recov_lift_ok=False`) is currently the evidence that it is a
**metric-warp, not a degeneracy** — the whole edifice rests on that one measured split, and I flag it as the
load-bearing datum.

---

## 6. Tier ledger + honest gaps

| # | statement | tier | basis |
|---|---|---|---|
| 1 | settle is a first-order **linear remap** `y=J·d`, `J=−(H_FF)⁻¹H_FS` (`Δ_nl=0`) | **MEASURED** (frozen) + **DERIVED** | `READOUT_DIAGNOSIS §5`; `BINDING_VS_SEPARATION §2.2` |
| 2 | **anisotropic** deterministic contraction is **Fisher-SNR-neutral** (Mahalanobis invariance) | **DERIVED** + **MEASURED** (check A) | §2.1; `contraction_budget_check.py` A |
| 3 | iso/aniso is NOT decisive; the **floor** (thermal/`ρ`/nuisance) is | **DERIVED** | §2.1 corollary, §2.3 |
| 4 | per-mode surviving Fisher `Δd_k²/(σ_d²+T·λ_k)`: soft survives, stiff crushed | **DERIVED** + **MEASURED** (check B) | §2.3; check B (soft 0.316 vs stiff 0.144) |
| 5 | `G_emp` flat in `g` ⇒ class NOT the softest mode, and dominated by a **rotation** (not pure thermal) | **DERIVED** reading of **MEASURED** | §2.4; `W2_DIAGNOSIS §4` |
| 6 | **W2-STANDS = Mahalanobis-survives / Euclidean-dies** (metric-warp, not info-loss) | **DERIVED** + **MEASURED** (check C + frozen log) | §2.5; `out_w2_intervention.log` |
| 7 | soft-mode readout is the **forced** Fisher discriminant; NOT literally the soft projector (whitened) | **DERIVED** + **MEASURED** (check D) | §3.1–3.2 |
| 8 | learned-linear ceiling = Fisher ceiling = surviving soft-mode info (unifies with the readout verdict) | **DERIVED** | §3.3; `READOUT_DIAGNOSIS §5`; `DELTA_QUESTION` |
| 9 | Route 1: capacity-bounded (torus wrap), margin-boosting variant breaks fine similarity | **DERIVED** | §4 |
| 10 | Route 2: `|λ_bind|·G≈‖H_FS‖`, net-negative in the measured nuisance regime | **DERIVED** + **MEASURED** (W2 §5) | §4; `BINDING_VS_SEPARATION §2.3`; `W2_DIAGNOSIS §5` |
| 11 | Route 3: free for discrimination, lossy for stiff-mode stable storage | **DERIVED** | §4 |
| 12 | end-to-end predictions + falsifiers | **HYPOTHESIS** (rig NOT fired) | §5 |

**Honest gaps (what this does NOT show).**
- **Linear-response only.** §2's algebra is the settle's **first-order** map. It is MEASURED-valid on the toy
  (`READOUT_DIAGNOSIS §5` `Δ_nl=0`); at large drive / near the fold it is **not** linear (the isometry breaks,
  §4 Route 2). The Mahalanobis-invariance (row 2) holds **only** while `J` is invertible and the settle is
  linear — the §5 cross-cutting falsifier is exactly the test that this transfers to the engine.
- **The floor's physical origin is not thermal in the `T=0` rig.** Checks B/C use a thermal `Σ_th=T(H_FF)⁻¹`
  as the clean analytic stand-in; the actual W2 floor is the **nuisance/context** injection (`w2_intervention.py:236`)
  + finite readout resolution. The **structure** (a floor not co-transformed with the class) is what the math
  needs; the identification of the *specific* floor on the engine is untested. Flagged.
- **`contraction_budget_check.py` is a synthetic in-vitro**, not the engine and not a verdict (no prereg
  gate; it asserts structural linear-algebra identities the way `delta_ep_check.py` does). `C=8`, `D=12`,
  Gaussian classes, diagonal-spectrum `H_FF`. The magnitudes are toy; the **directional** claims (A–D)
  transfer, the absolute decodes do not.
- **`H_FS=I` (ω-channel) is the generous case.** A phase-subset clamp (`H_FS≠I`, what W2 actually tested)
  couples through a sparse boundary block that may be soft-mode-orthogonal — **worse** alignment. The ω-case
  is the upper bound; §5's OMEGA prediction is the untested transfer.
- **DRIVE-SOFT-ALIGNMENT remains a HYPOTHESIS** (`BINDING_VS_SEPARATION §6`) — check D shows the readable
  subspace *is* soft *when the class is planted there*; whether a **real** meaning→drive map lands the class
  on soft modes is the `SOFT-MODE-ALIGN-RECOVERS` experiment, unfired.
- **Nothing here is Lean-blessed.** The kernel nodes cited (`BindingRelaxation.lean:90,148,164`;
  `FiniteTempEP.lean:206`; `Mouth.lean:81,92`; `Growth.lean:163,233`) frame the settle and the readout as
  PROVEN-KERNEL; the SNR analysis is DERIVED/MEASURED on top. No `2/π`/`R₀`/`z=4` enters any step.

---

## 7. Provenance (every `file:line` opened this session)

| claim | tier | source (read this session) |
|---|---|---|
| settle = plain general linear remap, `Δ_nl=0`, signal in top/high-variance modes, learned-linear recovers | MEASURED | `docs/READOUT_DIAGNOSIS_2026-07-08.md §5`, P3 `:123-130`, P5 `:138` |
| `J=−(H_FF)⁻¹H_FS`, `G=‖J‖`, `|λ_bind|·G≈‖H_FS‖`, equipartition `⟨δy²⟩∝T/λ`, DRIVE-SOFT-ALIGNMENT | DERIVED / CARRIED | `docs/BINDING_VS_SEPARATION_2026-07-08.md §2.1-2.3,§4:264,§5,§6` |
| `G_emp≈0.05` ~18×, flat in `g`, operator norm `0.98`, "scrambles the phases", optimum deep-ordered not edge not 2/π | MEASURED (frozen) | `docs/W2_DIAGNOSIS_2026-07-08.md §4,§5` |
| W2-STANDS surface (golden 0.026/0.109, m1 0.053/0.575, m1_drive 0.814/7.42/0.986; recov_lift_ok=False, sup_lift_ok=True) + the note | MEASURED (frozen `4412682`) | `experiments/ep_kuramoto/out_w2_intervention.log`; `w2_intervention_results.json`; rig `w2_intervention.py:33,312,522` |
| design equation `‖Δd‖≷ρ/G`, over-sep ~20×, `H_FS=I` ω-channel ⇒ CEI-2 automatic, deep-ordered not edge | DERIVED (carried) | `docs/DRIVE_MAPS_2026-07-08.md §2.3,§2.4,§2.5,§4` |
| branch (i)/(ii) fork; "distinct fixed points ≠ d′-separable"; same-value/wrong-object trap; settle=fn(drive) | DERIVED / PROVEN-KERNEL (scope) | `docs/CONTRACTION_COROLLARY_DESIGN_2026-07-08.md §5,§1` |
| whole readout coupling `c=Je^{iδ}` EP-trained (δ IS EP-trainable) | DERIVED / MEASURED | `docs/DELTA_QUESTION_2026-07-08.md`; `delta_ep_check.py` |
| binding atom (settle=fn of drive on convex branch); `H_FF`, `λ_bind`, `differentiation_separates` | PROVEN-KERNEL (leg-iii cond.) | `Foundation/Rung0_Substrate/BindingRelaxation.lean:90,137,148,164`; `Growth.lean:163,233` |
| `kuramotoEnergy`/`kuramoto_bddBelow`/`kuramotoGrad` (the substrate) | PROVEN-KERNEL | `Foundation/Rung0_Substrate/Kuramoto.lean:36,51,69` |
| `finiteTempEP` general `ι`/`u`, no cosine; `mouthCouplingEP_affine`, `mouth_bond_hasDerivAt` (learned readout EP-trained) | PROVEN-KERNEL | `Foundation/Rung0_Substrate/FiniteTempEP.lean:206`; `Mouth.lean:81,92` (`:20` carries the stale δ claim) |
| errata: W2 gating-not-only; W3 scoped-to-toy; criticality-unique REFUTED; placement UNRESOLVED | CARRIED | `docs/ERRATA_2026-07-09.md E1,E5` |
| Mahalanobis invariance (A); per-mode Fisher soft/stiff (B); W2-STANDS Mahalanobis-vs-Euclidean (C); readable subspace = soft (D) | MEASURED (this session, in-vitro) | `experiments/ep_kuramoto/contraction_budget_check.py` (A/B/C/D all PASS, `default_rng`, deterministic) |

*Discipline: no scoring verdict fired; the only NEW files are this `.md` and `contraction_budget_check.py`
(a deterministic theorem-convention in-vitro, not a verdict rig — no prereg gate, same tier as
`delta_ep_check.py`). Read-only respected: `w2_intervention.py`, `mouth_lattice.py`, the Lean kernel nodes
(cited, not edited). No lake, no git, no engine. `2/π`/`R₀=0.30320246`/`z=4` appear in NO derivation
(anti-circularity). One sentence: the deterministic anisotropic contraction is Fisher-SNR-neutral, so
over-separation is unnecessary against it — the wall is a post-settle FLOOR that crushes class content on
STIFF modes `∝λ`, which is why W2-STANDS is a Mahalanobis-survives/Euclidean-dies metric-warp, why `G_emp`
does not track `λ_min`, and why the forced soft-mode (whitened Fisher) readout — the learned-linear ceiling
— reads the surviving soft-subspace information, discarding only what the floor already killed.*

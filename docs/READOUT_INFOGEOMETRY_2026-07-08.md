# The info-geometry of the phase→token map (the READOUT)

*Foundation theory note, 2026-07-08. Sets the diagnosis-phase agenda for the readout/Mouth bottleneck.
Own new file (R6). No edits to `experiments/ep_kuramoto/rolling_ep.py` or
`docs/ROLLING_EP_PREREG_2026-07-08.md` (live-agent collision — both READ-ONLY). No lake, no git write.*

**Tiers used** (per program discipline): PROVEN-KERNEL / PROVEN-PAPER / DERIVED / MEASURED[commit or
frozen-token+sha] / CARRIED / HYPOTHESIS / REFUTED. Every cited number was read on disk; file:line given.

---

## 0. The question, stated precisely

The **readout** (a.k.a. the **Mouth**) maps a *settled* lattice state — the readout-site phases
$\theta_R$ (equivalently `last_phase_delta`, or the coupling-manifold position) — to a discrete
**token**. It is the program's indicted bottleneck (`LIVING_MIND_ARCHITECTURE_2026-07-06.md:130`, row 18:
"2-layer MLP on `last_phase_delta`", **HYPOTHESIS(bottleneck), indicted**, 0.510 win / ~10% PPL).

Rolling-EP made the indictment sharp and, crucially, **changed its type**. When the substrate is actually
trained by finite-$T$ EP to say the next token, the discriminating information is **present in the settled
readout sites** — a learned head decodes it — while the **emergent (physical) readout misses it**:

> build-time disclosure, `rolling_ep.py:573-576`: *"the exact-gradient BPTT ceiling caps ~0.6-0.7 here — the
> EMERGENT READOUT is the bottleneck (MLP head reads 0.825 at Δ=1 where emergent decode reads 0.70)."*
> committed smoke, `rolling_ep_results_smoke.json` (`arms_seed0.q3`): **emergent 0.125 vs learned-head 0.750,
> chance 0.500** (A=2, tiny/undertrained; smoke only, NOT a verdict).

So the decisive framing is **not** "is the info there?" (on this task it is) but **what is the *geometry* of
the token-discriminating information in the settled state, such that a learned readout finds it and a
physical/linear/order-parameter readout does not?** This note answers that with four measurable geometry
hypotheses and a cheap two-sided-guarded probe for each, and it corrects the framing with two facts read
directly off the rig.

**Scope fence (do not conflate two regimes).** This note is about the **info-PRESENT** regime (rolling-EP
next-token grammar, where EP writes the target into $K$). It is *distinct* from the **info-ABSENT** regime of
the routing matrix — `DG-FAILS-INFO-ABSENT` (`062cd39`; even the supervised upper bound cannot lift $d'$ off
~1.0 at the L1 readout, `HANDOFF_JUDGMENT_2026-07-06.md:249` line 5), `SUBSTRATE-NOT-READOUT` (`9b9b6d9`;
best structured family $0.155$ vs flat $0.119$, $\Delta{+}0.036 \ll 0.15$, `LIVING_MIND_ARCHITECTURE:2127`),
and `SETTLE-TIMECOURSE` (`38d8d39`; $d'{=}10.85$ at the L0 **drive**, absent in the L1 reservoir at every
settle depth, `HANDOFF_JUDGMENT:249` line 7). On *those* (paraphrase-invariance / content-routing) tasks the
information is genuinely **not written into** the reservoir, and the **cancellation theorem** (§2) says why.
The two problems have different fixes: the routing regime needs a *write* mechanism (a fast non-gradient
overlay); the rolling regime needs a *better readout of information that is already there*. **R6 is the
second problem.**

---

## 1. Two facts read straight off the rig that reframe the whole question

### 1.1 The emergent decode IS a fixed-weight linear classifier on the first harmonic

`decode_verb` (`rolling_ep.py:242-248`) scores each candidate verb $v$ by
$\text{cost}_v = \sum_{r\in R}\bigl(1-\cos(\theta_r - c_{v,r})\bigr)$ and returns $\arg\min_v$. Expand the
cosine of a difference:

$$-\text{cost}_v + N_R \;=\; \sum_r \cos\theta_r\cos c_{v,r} + \sin\theta_r\sin c_{v,r}
\;=\; \bigl\langle\, [\cos\theta_R,\ \sin\theta_R]\,,\ [\cos c_v,\ \sin c_v]\,\bigr\rangle .$$

So $\arg\min_v \text{cost}_v = \arg\max_v \langle \phi(\theta_R),\, w_v\rangle$ with feature
$\phi(\theta_R)=[\cos\theta_R,\sin\theta_R]$ and **class weight $w_v=[\cos c_v,\sin c_v]$ frozen to the input
codeword**. **The emergent readout is a linear classifier on the first harmonic whose weights are pinned to
the codebook.** [DERIVED, from the two cited code blocks.]

The "MLP" head (`MLPHead`, `rolling_ep.py:423-444`) reads the **same** feature
$[\cos\theta_R,\sin\theta_R,1]$ and returns $\arg\max_v (\phi\cdot W)_v$ with $W$ a **ridge-learned**
multinomial. It is the *identical linear family* — only the class directions are learned, not pinned.
(Despite the name it has **no hidden layer**; it is not the deployed 2-layer Mouth.)

**Consequence.** The rolling-EP 0.70→0.825 (smoke 0.125→0.750) gap is entirely a **learned-vs-fixed
class-direction** gap *inside one linear-on-first-harmonic family*. It is **not** evidence for nonlinearity,
**not** for high dimensionality (same $N_R$ sites, same features), and **not** for a mean-field cancellation
(both readouts already use per-site phase). The settled readout phases carry the class along a direction
**different from the input codeword direction**; a learned head finds that direction, the pinned template
cannot. This is the single most localizing datum we have, and it points at **alignment (H-C)** and/or
**low-variance dilution (H-A)** and *against* **H-B (nonlinear)** and **H-D (high-dim)** — see §3.

### 1.2 The smoke emergent decode is *below chance* — the template is actively mis-pointed

Emergent $= 0.125$ with only $A=2$ classes (chance $0.5$). A readout that merely *lacked* the signal would
sit at $\sim$chance; one that sits *well below* chance is **systematically pointed at the wrong class** — the
settled phases are rotated/offset so that the nearest fixed codeword is, on average, the *wrong* one. That is
the fingerprint of a **coherent mis-alignment** (a global/relative phase twist the fixed template does not
know about), not of missing or scrambled information. [MEASURED, smoke `rolling_ep_results_smoke.json`;
single seed, undertrained — directional, not a verdict.]

### 1.3 The *deployed* Mouth is strictly worse than either: it is phase-blind

The deployed Mouth reads `last_phase_delta` = a single $|\Delta\theta|$ per node — **magnitude only, sign and
phase discarded** (`living_mind.rs:72` "single `|Δθ|` per node"; `phase_momentum.rs:1-12`
$\text{hidden}=\mathrm{relu}(\Delta\theta\,W_{in}+b);\ \text{bias}=\text{hidden}\,W_{out}+b$). It is *not even
in the first-harmonic family*: rectifying $|\Delta\theta|$ throws away the ring's $U(1)$ structure before any
head sees it. So there are **two stacked gaps**: (i) `last_phase_delta`→$[\cos\theta,\sin\theta]$ (recover the
phase at all — the biggest, cheapest fix), and (ii) fixed-template→learned-direction (align it). The winding
ladder's `F1 = [cos θ, sin θ]` rung (`LIVING_MIND_ARCHITECTURE:2115`) is exactly gap-(i); on the info-ABSENT
routing task it did not rescue (info wasn't there), but on the info-PRESENT rolling regime gap-(i) is the
whole ballgame.

---

## 2. The existing load-bearing theory, and what it does and does not cover

**The cancellation theorem** (`LIVING_MIND_ARCHITECTURE:2209-2241`, S2, **DERIVED**). For any energy
$H_A=-\sum_{ij}A_{ij}\cos(\theta_i-\theta_j)$, the force is
$\partial H_A/\partial\theta_i=\sum_j (A_{ij}+A_{ji})\sin(\theta_i-\theta_j)$ — it depends **only on the
symmetric part** $A_{ij}+A_{ji}$; the antisymmetric part cancels identically. Directed (query$\neq$key)
association therefore **cannot live inside any energy**, which is why the substrate cannot content-route and
why routing must be a fast non-gradient overlay.

**What it covers:** the *write/route* side — why a directed binding cannot be *installed into* the reservoir
by gradient dynamics. This is the info-ABSENT regime (§0 fence).

**What it does not cover:** the *read* side once EP **has** written a symmetric target into $K$ and the settle
**has** placed a discriminable pattern on $\theta_R$. That is R6. The relevant "cancellation" for the readout
is a **different object of the same flavour** — a *projection that annihilates the discriminating component* —
and it has (at least) two concrete instances, both physical:

- **Order-parameter cancellation.** The canon dial $R_0=I_1/I_0=\langle\cos(\theta-\psi)\rangle$
  (`R0Interval.lean`, table row 2) is a **mean over sites**. Any token pattern living in the site-fluctuation
  (spatially high-frequency) modes is orthogonal to the uniform mode and **sums to $\approx 0$** under this
  readout. A "physical / order-parameter readout" sees $(R,\psi)$ — two scalars — and is blind to the rest.
  This is **H-A** below, in its purest physical form.
- **Absolute-phase / gauge cancellation.** $H$ is $U(1)$-invariant; the settle fixed point is defined only up
  to global rotation except insofar as the clamp on $S$ pins it. If the class information is carried in
  **relative** phases (gauge-invariant differences) while the settle leaves a per-example **absolute** offset,
  an absolute-phase template (the emergent decode) is rotated off. This is **H-C** below, and it is exactly
  what §1.2's below-chance signature predicts.

So the existing cancellation theorem is the write-side spine; §3 supplies the **read-side** geometry it does
not reach.

---

## 3. Four geometry hypotheses, each a cheap two-sided-guarded probe

Notation: settled readout state $\theta_R\in\mathbb T^{N_R}$; first-harmonic feature
$\phi=[\cos\theta_R,\sin\theta_R]\in\mathbb R^{2N_R}$; class label $y\in\{1..A\}$; chance $=1/A$. A *linear
probe* is a ridge multinomial on $\phi$; an *MLP probe* is a 1-hidden-layer net on $\phi$ at matched DOF.
Every probe reuses the settled $(\theta_R, y)$ pairs the rolling-EP scorer already emits (`score_heldout`
returns `feats = [(theta_free[R], label)]`, `rolling_ep.py:417`) — **read-only**; the diagnosis phase writes a
**new** probe file, imports nothing writable. All probes are seeded `numpy.default_rng` only, held-out split,
and sized to run in **< 2 min** (a few hundred settles at smoke $N$).

**Mandatory metric pre-cert (build the guard in by construction — the program has been bitten three times by
scale-sensitivity).** *Before* any probe scores real states, it must pass a two-sided synthetic gate: a
**planted signal of the probe's own type is DETECTED**, and a **planted null (i.i.d., no signal) is
REJECTED** (scores at chance), at the probe's scale. A probe that cannot see its own planted effect, or that
"detects" a null, is disqualified. Each probe below names its planted-positive and planted-null.

### H-A — LOW-VARIANCE / high-frequency direction, destroyed by mean-field averaging (the cancellation)

**Geometry.** The discriminating direction lies in the **low-variance / spatially high-frequency**
fluctuation modes of $\theta_R$; the state's variance is dominated by a class-independent common mode (the
bulk coherent phase). A learned head up-weights the low-variance discriminating sites and cancels the common
mode; an order-parameter readout (mean over sites) and, to a lesser degree, a uniform-weight fixed template,
**dilute it toward zero** — the readout-side cancellation of §2.

**Why a learned head finds it, a physical readout doesn't.** Mean-field / $R_0$ readout projects onto the one
uniform mode and is *by construction* orthogonal to fluctuation modes. A learned linear head has a weight per
$(\text{site}\times\text{harmonic-quadrature})$ and can place mass on low-variance directions.

**Probe A (order-parameter-vs-per-site + variance spectrum).**
1. *Order-parameter decode:* reduce each state to $(R\cos\psi, R\sin\psi)$ with $Re^{i\psi}=\frac1{N_R}\sum_r
   e^{i\theta_r}$; linear-probe on those **2 features**. Call it $A_{\text{OP}}$.
2. *Per-site linear:* linear-probe on full $\phi$ ($2N_R$ features). Call it $A_{\text{lin}}$.
3. *Fisher/variance overlap:* compute the LDA/logistic direction $\hat u$ on $\phi$; PCA $\phi$; report
   $\rho = $ (energy of $\hat u$ in the bottom-half-variance PCs) and the **top-$k$ PC ablation** curve
   $A_{\text{lin}}(\text{project out top }k)$.

**Discriminating prediction.** H-A ⇔ $A_{\text{OP}}\approx$ chance **while** $A_{\text{lin}}\gg$ chance, **and**
$\hat u$ concentrated in low-variance PCs ($\rho$ high), **and** top-PC ablation *preserves* accuracy. If
instead accuracy collapses when the top PCs are removed, the signal is in **high**-variance directions and
H-A is out.

**Two-sided guard.** Positive: synthetic states = common-mode $+$ small class-dependent high-frequency
imprint → $A_{\text{OP}}$ at chance, $A_{\text{lin}}$ high, ablation-robust. Null: pure common-mode, label
random → both at chance.

**Prior (from §1):** *plausible as a secondary effect.* The learned-linear head already recovers the info on
the **same** sites, so the info is not *fully* cancelled by per-site uniform weighting; but the below-chance
emergent number is consistent with partial dilution. Rank behind H-C.

### H-B — NONLINEAR (XOR-like across sites): needs the hidden layer (the hard negative)

**Geometry.** The class is an XOR-like (parity / product) function of two or more sites' phases — no linear
functional of $\phi$ separates it; a hidden layer is required. **If true this is a hard negative**: no
physical / linear / order-parameter readout can ever suffice, and the whole "just read it better" program on
this task is capped by whatever nonlinearity the settle itself supplies.

**Why a 2-layer MLP would be needed.** Only a nonlinear map can realize XOR; linear probes and template
matches are $\le$ chance on a balanced XOR.

**Probe B (matched-capacity linear-vs-MLP gap).** On the **same** settled $\phi$: linear-probe accuracy
$A_{\text{lin}}$ vs 1-hidden-layer MLP accuracy $A_{\text{MLP}}$ at **matched DOF** (equal parameter budget,
same ridge/weight-decay, same held-out split). Report $\delta_{\text{nl}}=A_{\text{MLP}}-A_{\text{lin}}$.

**Discriminating prediction.** H-B ⇔ $\delta_{\text{nl}} \gg$ margin (e.g. $>0.10$) **and** $A_{\text{lin}}
\approx$ chance. **Current evidence contradicts this:** the learned *linear* ridge already reads
0.825 (smoke 0.750) $\gg$ emergent, and the exact-gradient BPTT ceiling is only ~0.6-0.7
(`rolling_ep.py:573-576`) — a linear readout is at or above the dynamics' own ceiling, leaving no room for a
hidden layer to help. So **H-B is DISFAVORED**; Probe B is run precisely to *rule out* the hard negative, not
because we expect it.

**Two-sided guard (this is the metric pre-cert that makes a null trustworthy).** Positive: planted
XOR-of-two-sites dataset → MLP $\gg$ linear (the instrument *can* see nonlinearity). Null: planted purely
linear direction → MLP $\approx$ linear (no spurious nonlinear "detection"). A $\delta_{\text{nl}}\approx0$ on
real states is only meaningful once the positive fires.

**Prior:** *disfavored.* But it is the cheapest possible hard-negative check and must be run first (§4).

### H-C — RELATIVE phases (gauge-invariant differences), not absolute: the absolute readout cancels

**Geometry.** The class is carried in **relative** phases $\theta_r-\theta_{r'}$ (gauge-invariant), while the
settle leaves a per-example **absolute** offset $\psi$ that is class-*independent* (or class-correlated but
nuisance). An **absolute-phase fixed template** (the emergent decode) compares $\theta_r$ to $c_{v,r}$ and is
rotated off by $\psi$; a learned linear head absorbs the rotation (a $2\times2$ block on
$[\cos,\sin]$ *is* a rotation$+$scale), and a relative-phase readout is invariant to $\psi$ by construction.

**Why a learned head finds it, the emergent template doesn't.** Exactly §1.1–1.2: the pinned codeword lives at
a fixed absolute angle; the settled pattern is the codeword *rotated by the settle's systematic twist*. Learn
the twist (or quotient it out) and the same linear family jumps from below-chance to well-above.

**Probe C (absolute vs gauge-fixed vs relative, plus the rotation read).**
1. Linear-probe three feature sets on the same states: **(Abs)** $[\cos\theta_r,\sin\theta_r]$; **(Gauge)**
   $[\cos(\theta_r-\psi),\sin(\theta_r-\psi)]$ with $\psi$ the per-example circular mean; **(Rel)**
   $[\cos(\theta_r-\theta_{r_0})]$ for a fixed anchor $r_0$.
2. *Template-after-gauge-fix:* re-run the **fixed** emergent decode on gauge-fixed states — does it climb from
   0.125/0.70 toward the learned-linear level?
3. *Rotation read:* fit the learned $W$ and test $W \approx \mathrm{Rot}(\varphi)\cdot C$ for the codeword
   matrix $C$ (report the residual after the best single global $\varphi$).

**Discriminating prediction.** H-C ⇔ gauge-fixing (or relative features) **lifts the fixed-template decode
substantially toward the learned level**, **and** $W$ is well-approximated by a single global rotation of $C$
(small residual). If gauge-fixing does *not* help and $W$ is *not* a rotation of $C$, the mis-alignment is
richer than a global twist → fall back to H-A/H-D.

**Two-sided guard.** Positive: take real settled states, inject a **known** random per-example global rotation
→ the Abs probe drops, Gauge/Rel probes are invariant, and template-after-gauge-fix recovers. Null: states
with genuinely absolute (gauge-broken by the clamp) info → gauge-fixing does **not** change decodability
(so we don't credit H-C spuriously when the clamp already fixes the gauge).

**Prior (from §1.1–1.2):** *leading hypothesis.* The below-chance emergent decode is the direct signature of a
coherent global/relative twist, and a learned linear head — which can realize a rotation — is exactly what
closes it. If confirmed, the **fix is a learned linear readout on $[\cos\theta,\sin\theta]$ (optionally
gauge-fixed), no hidden layer** — a cheap, physical, strong-positive outcome.

### H-D — DISTRIBUTED / high-dimensional: only a high-dim projection separates (liquid-state separation)

**Geometry.** The class is a low-margin direction smeared over **many** sites (the liquid-state / reservoir
*separation property*): each site contributes weakly, only their high-dimensional combination separates. A
low-dimensional physical readout (few sites, or a rank-1 imprint assumption) cannot see it; a
high-dimensional projection followed by a linear read (what a wide learned head is) can.

**Why a learned head finds it, a physical readout doesn't.** A physical/order-parameter readout is effectively
rank-1–2; separation needs $\Theta(\text{many})$ dimensions of $\phi$.

**Probe D (accuracy-vs-width / effective dimension).** Random-project $\phi$ to dimension $m$ (or subsample
$m$ readout sites); linear-probe accuracy $A_{\text{lin}}(m)$ vs $m$. Report the saturation width $m^\star$
and the **participation ratio** of the LDA direction $\hat u$, $\mathrm{PR}(\hat u)=(\sum u_i^2)^2/\sum u_i^4$.

**Discriminating prediction.** H-D ⇔ $A_{\text{lin}}(m)$ **rises steadily and needs large $m$** to reach
plateau, **and** $\mathrm{PR}(\hat u)$ is large (mass spread over many coordinates). If instead $A_{\text{lin}}(m)$
saturates at $m=1$–$2$ and $\mathrm{PR}$ is small → the signal is **low-dimensional** (a rank-1 imprint) and
H-D is out.

**Two-sided guard.** Positive: planted sum-of-many-weak-features → needs large $m$. Null: planted rank-1
imprint → saturates at $m=1$.

**Prior (from §1.1):** *disfavored.* The learned linear head recovers the info on the **same** $N_R$ readout
sites (smoke $N_R{=}5$) that the emergent decode already uses — so a wide projection is not what's buying the
gain. But $A_{\text{lin}}(m)$ is a cheap sanity curve and pins the effective dimension for the fix's sizing.

---

## 4. The diagnosis-phase agenda (decision tree)

Run in this order; each step is a few-hundred-settle probe (< 2 min) on the rolling-EP settled states, with
its metric pre-cert firing first.

1. **Probe B first — clear the hard negative.** If (guard fires and) $\delta_{\text{nl}}\gg$ margin with
   $A_{\text{lin}}\approx$ chance → **H-B holds, hard negative**: the settle's own nonlinearity is required,
   escalate to "does the substrate compute the nonlinearity or must the Mouth?" and stop treating this as a
   readout-alignment problem. *Expected (from §1): $\delta_{\text{nl}}\approx 0$ → H-B rejected, continue.*
2. **Probe C — test the leading alignment hypothesis.** If gauge-fixing/relative features lift the
   fixed-template decode toward the learned level and $W\approx\mathrm{Rot}(\varphi)C$ → **H-C holds**: the
   fix is a **learned (or gauge-fixed) linear readout on $[\cos\theta,\sin\theta]$**, no hidden layer. This is
   the strong-positive branch — a physical, cheap Mouth.
3. **Probe A — if C is partial, test low-variance dilution.** $A_{\text{OP}}$ vs $A_{\text{lin}}$ + top-PC
   ablation localizes whether the residual gap is a mean-field cancellation (up-weight low-variance sites).
4. **Probe D — size the fix.** $A_{\text{lin}}(m)$ and $\mathrm{PR}(\hat u)$ set how many sites/quadratures
   the readout needs; confirms low-dim (expected) or flags distributed (escalate width).
5. **Always report the deployed-Mouth delta.** Compare `last_phase_delta` (magnitude-only) vs
   $[\cos\theta,\sin\theta]$ on the identical states — gap-(i) of §1.3 — since that is the largest,
   most-deployable single fix regardless of which of A/C/D dominates.

**Predicted synthesis (HYPOTHESIS, to be confirmed by the probes above).** The rolling-EP evidence localizes
the bottleneck as **learned-vs-fixed alignment inside the linear-first-harmonic family (H-C), plus phase
recovery for the deployed magnitude-only Mouth (§1.3)** — *not* nonlinearity (H-B) and *not* high dimension
(H-D). If that holds, the readout fix is a **small learned/gauge-fixed linear head on $[\cos\theta,\sin\theta]$
of the readout sites** — physical, hidden-layer-free, and consistent with the order-parameter machinery
already in the kernel. The diagnosis phase's job is to confirm or overturn this with the four two-sided-guarded
probes; the *hard-negative* outcome to watch for is a firing Probe B.

---

## 5. Provenance table (every row read on disk)

| Claim | Tier | Source (file:line / commit) |
|---|---|---|
| Readout = Mouth = 2-layer MLP on `last_phase_delta`, indicted bottleneck | HYPOTHESIS | `LIVING_MIND_ARCHITECTURE_2026-07-06.md:130` |
| Emergent readout 0.70 vs learned head 0.825 at Δ=1 (build-time) | CARRIED (build-probe) | `experiments/ep_kuramoto/rolling_ep.py:573-576` |
| Smoke: emergent 0.125 vs learned head 0.750, chance 0.500 | MEASURED (smoke, e9b33aa) | `experiments/ep_kuramoto/rolling_ep_results_smoke.json` (`arms_seed0.q3`) |
| Emergent decode = fixed-weight linear on `[cosθ,sinθ]`; head = learned linear, no hidden layer | DERIVED | `rolling_ep.py:242-248` vs `:423-444` |
| Deployed Mouth input = single `|Δθ|` per node (phase-blind) | MEASURED | `living_mind.rs:72`; `phase_momentum.rs:1-12` |
| Cancellation theorem: force uses only symmetric part of coupling | DERIVED | `LIVING_MIND_ARCHITECTURE:2209-2241` |
| Order-parameter dial $R_0=I_1/I_0$ = mean over sites | PROVEN-KERNEL | `R0Interval.lean`; table row 2 (`:114`) |
| SUBSTRATE-NOT-READOUT: F1–F5 ladder, best 0.155 vs 0.119, Δ+0.036≪0.15 | MEASURED | `9b9b6d9`; `LIVING_MIND_ARCHITECTURE:2109-2145` |
| DG-FAILS-INFO-ABSENT: supervised UB can't lift $d'$ off ~1.0 at L1 | MEASURED | `062cd39`; `HANDOFF_JUDGMENT_2026-07-06.md:249` (line 5) |
| SETTLE-TIMECOURSE: $d'{=}10.85$ at L0 drive, absent in L1 reservoir | MEASURED | `38d8d39`; `HANDOFF_JUDGMENT:249` (line 7) |
| WORLD_I: paraphrase-invariant meaning in L0 manifold, sep $+0.092\,[+0.060,+0.124]$, discarded by histogram key | MEASURED (LLM) | `DG_KEY_ENCODER_PREREG_2026-07-06.md:33`; `HANDOFF_JUDGMENT:137` |

*Kernel to build the diagnosis probes on:* `BindingRelaxation.lean` (settle = clamped relaxation),
`R0Interval.lean` (the order-parameter dial), `ModeMap.lean` / `EntropySpectrum.lean` (mode decomposition for
Probe A/D), `Fiedler.lean` ($\lambda_2$ projection). All probes are numpy instruments outside Lean; no lake
touched by this track.

# 6. Computation: The Routing Frontier

> *The honest open problem. The previous sections earned three verbs for the substrate — it
> **learns** (FiniteTempEP: the spatial gradient is exact, no backprop), it **remembers**
> (`EDGE_MEMORY_V2`: power-law memory in the QLRO critical phase, CONFIRMED), and the homeostat
> **holds** it at criticality (Edge Law + `TPD_THEOREM`). This section confronts the fourth verb, the
> one the whole "living mind" thesis rests on and the one we cannot yet claim: does the substrate
> **compute** — specifically, does it do the content-based routing a transformer's attention does, or
> only learn and remember? The answer this section reports is a measured **no** for the fixed-coupling
> substrate, delivered twice by two independent instruments, together with a first-principles theory of
> **why** and a live experiment testing the one escape that survives the theory. It is written as a
> negative result with a frontier, not a win — and the negative is the load-bearing content.*

**Shared notation.** Phases `θ_i` on the circle; symmetric learned coupling `K_ij` (`K_ij = K_ji`);
Kuramoto/XY energy `H = −Σ K_ij cos(θ_i − θ_j)`; noise / program temperature `D`, with the
program-scale ratio `β = K/D` (LT-18); BKT edge `K_BKT = 2/π ≈ 0.6366` (program units); von Mises mean
resultant `R₀(K) = I₁(K)/I₀(K)`, with the PLM threshold `τ* = R₀(K_BKT) = 0.30320246`; order parameter
`r`; EP nudge strength `β_n` (symmetric ±); Fiedler value `λ₂`; QLRO = the critical
quasi-long-range-ordered phase.

**Tier vocabulary** (every claim carries one): **PROVEN-KERNEL** (Lean, blessed-three axioms) /
**PROVEN-PAPER** (rigorous derivation, pinned citations) / **MEASURED** (frozen-token verdict, cite the
commit) / **DERIVED** (from proven pieces) / **CARRIED** (standard physics imported, named) /
**HYPOTHESIS** / **REFUTED** (cite the frozen FAIL) / **IN-FLIGHT** (gate commit cited).

---

## 6.1 What routing *is* — and why it is not memory

Content-addressed routing is the operation attention exists to perform: given a query and a set of
stored key→value bindings, **retrieve the value bound to the queried key by its content, not its
position**. Formally the substrate distinguishes two operations whose difference is a single word —
*query-conditioning* [DESIGN-CHOICE, frozen, `ROUTING_EXPERIMENT_PREREG_2026-07-05.md §1.1`]:

- **Memory** (already CONFIRMED): the state at time `t` retains a fading, *query-independent*
  superposition of the past — `out(t) = f(recent inputs)` with `f` not conditioned on any query. A
  fading-memory reservoir with a fixed readout computes this and nothing more.
- **Routing** (the open question): `retrieve(query, {(k_p, v_p)}) = v_{p*}` with
  `p* = argmax_p sim(query, k_p)` — a **query-conditioned, multiplicative selection**. This is the
  induction-head / associative-recall primitive (MQAR).

The separator is query-conditioning: routing needs the dynamics (or the readout) to *select which past
binding to emit, keyed on the query*. A generic fading-memory reservoir with a fixed readout provably
cannot do this — the classical reservoir ceiling on multiplicative / flip-flop / binding tasks. This is
why "the substrate remembers" (Section on `EDGE_MEMORY_V2`) does **not** entail "the substrate routes,"
and why the experiments below are designed to be *memorization-proof*: per-context random bijective
bindings (no global map to memorize), interior queries (recency and primacy carry zero information),
and distinct values with `N_VAL = R` (value-frequency carries zero information about the target). Held-out
accuracy above chance is then equivalent to genuine within-context content retrieval
[DERIVED, `routing_check.py` anti-cheat battery §6.3].

---

## 6.2 The attention ⇄ coupling correspondence — the honest partial map

The reason routing is *plausibly* substrate-native is a real, cited chain of reductions from the
deployed transformer down to a coupled phase lattice. We state it as an **honest partial map** — where
it holds exactly and where it breaks loudly — never as a forced identity. The same-word guard is
paramount: "attention ≈ coupling" is a rhyme until there is an exact map `Q,K,V ⇄` lattice objects with
a stated domain and stated break points [`ATTENTION_CORRESPONDENCE_PREREG_2026-07-05.md §2.6`].

### The ladder of reductions [CARRIED, per rung]

| # | rung | reduction | tier | citation |
|---|---|---|---|---|
| R0 | Transformer (finite depth `L`) | the deployed object | — | — |
| R1 | Universal Transformer (weight-tied: one map iterated over depth = "depth is time") | untie→tie is an architectural restriction | CARRIED | Dehghani et al., *Universal Transformers*, arXiv 1807.03819 (ICLR 2019) |
| R2 | Deep Equilibrium Model (iterate the tied map to a fixed point = ∞-depth) | if the map contracts, its fixed point *is* the ∞-depth weight-tied net | CARRIED | Bai, Kolter, Koltun, *Deep Equilibrium Models*, arXiv 1909.01377 (NeurIPS 2019) |
| R3 | Interacting-particle mean-field (one attention layer = one Euler step of `ẋ_i = P_{x_i}(Σ_j A_ij V x_j)`) | residual update = forward-Euler of a gradient flow on the sphere | CARRIED | Geshkovski, Letrouit, Polyanskiy, Rigollet, arXiv 2312.10794 (Bull. AMS 2025); 2305.05465 (NeurIPS 2023) |
| R4 | Kuramoto / XY (phases `θ_i`, symmetric `K_ij`, gradient flow of `H = −Σ K_ij cos(θ_i − θ_j)`) | on the circle (`d=2`) R3 reduces *exactly* to graph-weighted Kuramoto; the softmax affinity is the coupling weight | CARRIED (map) + HYPOTHESIS (our operator) | 2312.10794 §7.2 *"the case β=0 is exactly the Kuramoto model"*; Nunley, arXiv 2606.11585 (2026), Lemma 2 |

The two arrows the guard protects: R3→R4 (attention ⇄ Kuramoto) is a **published reduction of the
attention operator** — Geshkovski et al. and Nunley did this work; we do not assert it. What remains
**HYPOTHESIS** is the *identification of the resulting Kuramoto with our substrate* — that the `K_ij` in
R4 is L1's EP-learned coupling, and that the operating point our homeostat maintains is the one that
routes content rather than collapses. **That identification is the whole program; it is not yet
earned.**

### The exact map, its domain, and its break points

The full-strength identity — **one attention layer (tangential part) = one Kuramoto coupling step** —
holds in a narrow domain and is CARRIED (Nunley Lemma 2: *"the value update is exactly a Kuramoto
coupling step for fixed attention weights,"* `a_i = Σ_j A_ij sin(θ_j − θ_i)`) plus MEASURED in that
domain (below):

> **`d = 2` (a single circle / one band) · `V = I` · the on-manifold (tangential) component only ·
> affinity `A` held fixed for the step.**

Outside it, the map degrades through six named break points [DERIVED,
`ATTENTION_CORRESPONDENCE_PREREG §2.4`]:

- **B1 — normalization vs sign-changing coupling.** Attention's `A_ij` is row-stochastic (convex,
  purely *attractive*). Kuramoto's effective bond `w_ij = K_ij cos(Δθ_ij)` is un-normalized and
  **negative (repulsive) for `|Δθ_ij| > π/2`**. *Attention cannot repel; the lattice can.* The
  un-normalized, sign-changing coupling is a genuine object attention does not have — and, we will see,
  it is exactly the object the anti-collapse mechanism needs.
- **B2 — chord vs tangent.** The attention pull is a chord toward the attended mean; the Kuramoto step
  moves along the tangent by `Σ A_ij sin(Δθ)`. They agree only to first order. **≈ 40% of the raw
  attention update is tangential** (the Kuramoto part); the remaining ≈ 60% is a radial normalization
  remainder with no lattice analog [MEASURED, §4 probe below].
- **B3 — the value projection `W_V`.** For a single scalar phase there is **no analog**; `V = I` is
  forced. This is the map's weakest link (quantified below).
- **B4 — content-routing mechanism (the crux).** Attention recomputes the *entire* affinity from
  content via learned `W_Q, W_K` **every layer** — full, fast, input-dependent. The lattice's per-step
  routing is only the `cos(Δθ_ij)` reweighting of a **slowly** EP-learned, otherwise fixed `K_ij`.
  Whether phase-alignment gating has the same routing *power* as Q–K content comparison is exactly the
  open question this whole section tests.
- **B5 — sphere vs torus.** Geshkovski's collapse theorems live on `S^{d−1}` (`d>2`); our substrate and
  Nunley's map live on the torus. The one geometry where both the collapse theorem *and* the exact
  per-step map hold is the circle (`d=2`).
- **B6 — depth-clock vs settle-clock.** R2/R3 read "time" as depth; L1 reads it as within-token
  settling. The DEQ fixed-point limit (R2) is the clean bridge, but identifying transformer-depth with
  lattice-settle-depth is not automatic.

### The numeric sanity probe [MEASURED, EXPLORATORY — licenses no verdict]

A pre-committed probe (`attention_correspondence_probe.py`, 20 seeds, `n=64` tokens) drove *both* sides
with the *same* softmax affinity and compared the attention update against a Kuramoto step
[`ATTENTION_CORRESPONDENCE_PREREG §4`, `attention_correspondence_probe_results.json`]:

| geometry | `V` | cos(Δx_attn, Δx_kuramoto) | tangential fraction | cos(tangential-part, Δx_kuramoto) |
|---|---|---|---|---|
| circle | **I** | +0.400 ± 0.136 | 0.400 | **+1.000 ± 0.000** |
| circle | orthogonal | +0.009 ± 0.308 | 0.440 | +0.032 ± 0.600 |
| circle | Gaussian | +0.023 ± 0.252 | 0.304 | −0.030 ± 0.735 |

Once the radial component (B2) is projected off, the attention update **is** the Kuramoto step —
`cos = 1.000 ± 0.000`, numerically reproducing Nunley Lemma 2. And **`V ≠ I` collapses everything to
noise** (`±0.03`, sd spanning `[−1,1]`): the value projection is the map's off-switch (B3 quantified).
The map is exact in its narrow domain and empty outside it — which is precisely why the honest
pre-registered expectation for the content-routing verdict was **PARTIAL** (the affinity-and-phase map
holds; the value-projection / full-QK-routing gap is load-bearing), with **RHYME-ONLY** frozen as the
falsifier pole.

### The escape logic — and the same-value guard on `2/π`

Geshkovski et al. **prove** (CARRIED): depth → ∞ ⇒ clustering; on the circle, `ψ(t) →` a Dirac mass =
total synchronization = order parameter `r → 1`. **Clustering to a point is collapse is information
death** — every token becomes the same token. There are two escapes: the transformer escapes by
**truncation** (finite depth `L`, reading out partway down the synchronizing trajectory where
metastable partial clusters still exist — the Hopfield metastable regime, Ramsauer et al. 2008.02217);
the critical lattice escapes by **operating at the edge** — running the flow forever at the coupling
where collapse does not complete.

**⚠ Same-value / wrong-object guard (this is a *structural* rhyme, not a value-identity).** Our edge is
`K_BKT = 2/π` as a **2D BKT vortex-confinement / QLRO threshold** — a critical *phase*. Geshkovski's is
a **mean-field synchronization *point*** at "some critical threshold," and classical Kuramoto's
`K_c = 2/(π·g(0))` is frequency-distribution-dependent, *not* universally `2/π`. Different mechanism
(vortex unbinding vs mean-field sync), different geometry (2D lattice vs all-to-all sphere), coincident
only in the three-regime *structure*. The qualitative claim (a critical operating point between
no-binding and collapse, held there by the homeostat) is shared; the quantitative `2/π` is **ours**
(BKT), not imported. This guard is one of six logged instances of the program's "same value, wrong
object" failure mode, and it is caught here explicitly [`ATTENTION_CORRESPONDENCE_PREREG §3.2`].

The correspondence conjecture is thus **staged, not asserted**: iterating the tied map to its fixed
point is the DEQ / deep-transformer ∞-depth limit; that limit collapses; the transformer avoids
collapse by finite depth; the critical lattice *conjecturally* avoids it by operating at the QLRO edge,
where clustering-without-collapse would be native content routing. The next two subsections report what
happened when we measured it.

---

## 6.3 The two convergent negatives (the spine)

Two independent instruments were run against the same fixed-coupling critical substrate. Both returned a
negative. Their agreement — from opposite methodological directions — is the section's spine.

### Negative I — SUBSTRATE-NOT-READOUT [MEASURED, commit `9b9b6d9`]

The first instrument tested the long-standing "§12.8 readout-is-the-killer" hypothesis: that L1's
computation lives in its PLM-torus winding / holonomy / multi-cluster structure but is thrown away by
the deployed *readout* — a 2-layer MLP whose input is `last_phase_delta`, a single `|Δθ|` per node
(magnitude-only, phase-blind; `phase_momentum.rs:2-10`). The rig held the substrate constant and varied
only the readout, feeding it a theory-justified **feature ladder** — F1 raw `[cos θ, sin θ]`; F2 QLRO
low-`|k|` phase-field modes; F3 the LM-05 PLM fingerprint (self-retrieval 1.000); F4 plaquette winding
numbers + toroidal holonomy; F5 Fiedler (`λ₂`) mode projections; `F_all` their concatenation
[DESIGN, `WINDING_READOUT_DESIGN_2026-07-05.md §2`]. Frozen grid: 3 seeds `{101,102,103}`, `L_INT=10`
(`N_INT=100`), `N_SETTLE=60`, 4000/2000 train/held-out contexts, `T=0` settle (D=0); the phase *label*
certified by the finite-T instrument. Runtime 2983 s.

The anti-confound gate is what makes the finding sound: a `SUBSTRATE-NOT-READOUT` token can fire **only
when no feature family — not even raw θ or Fiedler — clears chance**, i.e. when the routing signal is
demonstrably *not in the representation*. On the **routing task** it fired
[`winding_readout_proto_results.json`, adjudication.routing]:

- best structured family `F_all` = **0.155** vs the flat `last_phase_delta`-MLP baseline = **0.119**;
  `Δ_kill = +0.036` (≪ the `KILL_MARGIN = 0.15`); anti-confound witness `max_family(acc − ch) = 0.031`
  (< `ABOVE_CHANCE = 0.10`) → **gate FAIL**;
- leave-one-out over all three seeds: `SUBSTRATE-NOT-READOUT`, `SUBSTRATE-NOT-READOUT`,
  `SUBSTRATE-NOT-READOUT` (no seed-removal flip).

The winding / PLM / Fiedler features do **not** rescue routing — the routing information is **not in the
representation**. The comfortable "just build a better readout" story is **REFUTED** for routing.

The same instrument on the **memory-control task** (position-addressed, fixed lag `MEM_CTRL_LAG=4`,
where the signal is provably present via T-MEM / `EDGE_MEMORY_V2`) returned **PARTIAL**: best structured
= **0.252** vs flat-MLP = **0.124**, `Δ_kill = +0.128`, witness = 0.138 (gate PASS) — the theory-designed
features **double** the baseline but miss the 0.15 margin. So the readout story is *half-right, for
memory*: the flat summary was genuinely discarding recoverable structure the features recover. The
`EP_VEHICLE` branch-4 whisper reproduced cleanly on the same grid — **ridge ≫ EP on memory** (+0.116, EP
under-extracts) and **ridge ≈ EP on routing** (+0.023) — and the routing-vs-memory dissociation was
**CONSISTENT** (interaction `Δ_kill(routing) − Δ_kill(mem) = −0.0915`). The F1-plateau autopsy splits:
memory was partly a readout problem; **routing is a substrate-representation problem — nothing reads out
what is not written in.**

### Negative II — ROUTING-FAILS [MEASURED, commit `7560544`]

The second instrument attacked from the mechanism side, holding the *readout* fair and varying the
*operating point*, with a referee-mandated 2×2 that dissociates routing from the QLRO memory the arc
already proved (§6.6). Three arms share one reservoir per seed and differ only in `K_int`: **disordered**
`K_DIS = 0.30`, **critical** `K_CRIT = 0.90`, **ordered** `K_ORD = 3.00`. (Note the same-value
discipline: `K_CRIT = 0.90` is the *finite-size* QLRO marginal edge on the `L_INT=10` torus, certified
by `r`/`τ_e`; it is **not** the thermodynamic renormalized jump `2/π = 0.6366` — a different object
[`WINDING_READOUT_DESIGN §0.1`].)

Pre-verdict gates passed cleanly [`routing_check_results.json`]:

- **anti-cheat A0 PASS** — the four shortcut oracles at chance (last = first = 0.000, freq = prior =
  0.12 vs chance 0.125); the contractive fading-memory ESN control **fails** routing (0.139 < ceiling
  0.225) — a positive cannot be the memory result re-run;
- **phases land as forced** — disordered `r = 0.125` (`τ_e ≈ 0.59`); critical `r = 0.604` (`τ_e ≈ 26`,
  marginal); ordered `r = 0.924` (`τ_e = 600`, capped); critical strictly between the off arms;
- the **attention oracle** (a single induction head, `β_attn = 30`) routes the task **perfectly**
  (`acc = 1.000` at every query-to-binding distance) — the task is solvable, the ceiling is real; and
  the memory-only ESN **succeeds** on the position-addressed memory task (0.663) while **failing**
  routing (0.157), confirming the task genuinely requires content-routing.

The frozen routing metric is the **interaction** (memory held constant), not the main effect:
`ROUTING := [acc_crit(routing) − acc_offcrit(routing)] − [acc_crit(mem-ctrl) − acc_offcrit(mem-ctrl)]`.
The measured numbers [`routing_check_results.json`, VERDICT]:

- routing task, EP readout: crit **0.133**, ord **0.126**, dis **0.126** — critical advantage
  **+0.007** (≈ chance 0.125);
- memory task, EP readout: crit 0.129, ord 0.131, dis 0.136 — advantage **−0.008**;
- **INTERACTION = +0.0148 ≪ margin 0.225.** No routing-specific signal appears at criticality.
- leave-one-out over all three seeds: `ROUTING-FAILS`, `ROUTING-FAILS`, `ROUTING-FAILS`.

Runtime 8869 s (~2.4 h). **The critical substrate cannot content-route** — and the failure is not the
disordered or ordered arm doing better; *no* operating point clears the routing margin.

### The triangulation — the certified statement

The two negatives converge from independent directions. Negative I used the **rich readout**
(windings / PLM / Fiedler) and found routing **not in the representation**. Negative II **dissociated
memory** and found **no routing-specific advantage at criticality**. Two instruments, two methods, one
answer:

> **Fixed-K, symmetric-cosine Kuramoto at criticality REMEMBERS (certified) but does NOT
> CONTENT-ROUTE.** — MEASURED twice (`9b9b6d9`, `7560544`).

**Honest caveat, kept in view.** The routing rig's *absolute* readouts are low on both tasks
(~0.13–0.16, near chance). The primary evidence is therefore the **interaction / dissociation
structure**, not any single accuracy: the substrate shows the same near-chance behavior on routing at
every phase while the attention oracle sits at 1.000 and the memory instrument shows a clean
memory-side PARTIAL. The negative is robust to seed removal on both instruments; it is not robust to the
absolute-accuracy scale being read as anything but "at chance." This is the honest boundary of the
claim.

---

## 6.4 The theory of *why* — the assembled scouts

A measured null is only half a result; the other half is understanding *why*, in a way that predicts
what could change it. Three design-level scouts, run the same day the routing verdict landed, assemble
into one coherent theory. Each is web-verified and in-tree-anchored; none is a build. Together they
explain the fail three times over and rank the escape routes.

### S2 — the cancellation theorem: attention-asymmetry and EP-hostility are the *same object* [DERIVED]

This is the mathematical spine. Attention's affinity `A_ij = φ(q_i)·φ(k_j)` is an **asymmetric** outer
product (`W_Q ≠ W_K`, so `A_ij ≠ A_ji`); "attention is fast weights" is a textbook equivalence (Schlag,
Irie, Schmidhuber 2021, arXiv 2102.11174 — CARRIED). Ask what happens when such an asymmetric coupling
`A` enters our cosine interaction energy `H_A = −Σ_{i,j} A_ij cos(θ_i − θ_j)`. Differentiating
[`ROUTING_SCOUT_FASTWEIGHT_2026-07-06.md §1.3`]:

> `∂H_A/∂θ_i = Σ_j (A_ij + A_ji) sin(θ_i − θ_j)` ⇒ force `f_i = Σ_j (A_ij + A_ji) sin(θ_j − θ_i)`.

**The force depends only on the *symmetric* part `A_ij + A_ji`. The antisymmetric part
`A⁻_ij = (A_ij − A_ji)/2` cancels identically. ∎** [DERIVED]

The corollary is the whole story. A *directed* association ("present key ⇒ emit value" that is *not*
"present value ⇒ emit key") requires `A_ij ≠ A_ji` to **act** — the antisymmetric part must survive into
the force. By the theorem that is impossible for *any* energy; the only way to inject genuine query≠key
asymmetry is to add `Σ_j A_ij sin(θ_j − θ_i)` with `A_ij ≠ A_ji` **directly to `θ̇`**, which is `−∇H` of
nothing. This is precisely the object EP's `k_eff`-reciprocity guard is built to *forbid* during
learning (`EP_GAP_LEDGER §App A`): a non-reciprocal force carries **no EP certificate**. Hence:

> **Attention-ness (query≠key asymmetry) and EP-hostility (non-reciprocity) are the same object.** The
> asymmetry that makes it attention is exactly the asymmetry that breaks the gradient/energy structure
> EP needs.

Two consequences follow with force. First, this **unifies** correspondence breaks B1/B3/B4: the missing
piece of the honest map — the un-normalized, sign-changing coupling (B1), the value projection with no
scalar-phase analog (B3), the content-routing mechanism that was only a rhyme (B4) — is one object, the
antisymmetric fast overlay, and it lives *outside* the energy. Second, and most important for the
architecture: **the two-timescale split is forced, not chosen.** Learning *must* be an
equilibrium/gradient process on a **slow symmetric** `K` (EP-certified); routing *must* be a **fast,
non-gradient** overlay computed at inference and never learned by EP. The living-mind architecture — a
slow symmetric substrate that learns by equilibrium plus a fast content overlay that computes by flow —
is not a design preference. It is what the cancellation theorem *requires*.

The fast-weight itself (QK^T laid over the substrate as a transient state-computed coupling) is the
**most direct** transcription of attention — it *is* the same equation as linear attention — but it is
the **least native** and carries the **highest chaos prior** (a non-reciprocal coupling injects a
persistent current; the `OMEGA_VEHICLE` PINNED→CHAOS precedent generalizes). Its bench position: the
named fallback if the native channels fail [§6.5].

### S1 — the unification: gauge and resonance are one axis, two corners [DERIVED]

The second scout collapses two apparently-distinct routing candidates into **one axis — the edge phase
offset `A_ij`** — with the driven and static corners being exactly the non-gradient and gradient corners
[`ROUTING_SCOUT_GAUGE_2026-07-06.md §5`]. Minimal coupling replaces the bare phase difference by a
gauge-covariant one, `H_A = −Σ K_ij cos(θ_j − θ_i − A_ij)`, so that a content-dependent `A_ij` routes
**with `|K|` untouched** (only the *preferred phase relation* on each bond changes). Writing
`Ŵ_ij = K_ij e^{iA_ij}`, the force is a gradient iff `Ŵ` is Hermitian, i.e. iff `A_ji = −A_ij` — the
antisymmetric-offset convention the engine already carries and tests (`em.rs::gauge_potential`,
`em.rs:405-413`).

- **Resonance** = the **time-linear, curl-free, driven** corner: encoding the key as a per-site natural
  frequency gives an induced edge offset `A_ij(t) = (ω_j − ω_i)·t` — a *time-dependent* gauge field, a
  harmonic 1-form, **non-gradient** (EP-broken), chaos-risk, requiring sustained limit cycles.
- **Static gauge** = the **time-independent, equilibrium** corner: freeze the time-dependence and the
  harmonic 1-form vanishes — gradient flow, a fixed point, **EP-clean by derivation**. Every EP theorem
  the substrate has survives *verbatim* on `H_A` because each is a statement about a Hamiltonian and `A`
  merely re-parameterizes it: FiniteTempEP (kernel-certified, `∂_K u = −cos(θ_j − θ_i − A_ij)` still an
  even symmetric bond kernel), `k_eff`-reciprocity (the antisymmetric `A` keeps the dressed force
  reciprocal), E1 nondegeneracy, and the CLR gradient-flow identity all hold [DERIVED,
  `ROUTING_SCOUT_GAUGE §3.2`]. And it **cannot chaos** — the curl-free offset can be gauged away from the
  energetics, changing only the readout alignment of superposed traces.

So static gauge occupies the corner resonance vacates — the one that **removes both of resonance's named
failure modes** (chaos and EP-non-certification) while keeping the identical address/interference
structure. A 2-key analytic toy makes the payoff concrete: with `A ≡ 0` the output relaxes to the sum of
*all* values — the global average — which under distinct/bijective values carries no single value ⇒
chance. **This reproduces ROUTING-FAILS analytically.** Query-configured offsets `A_p − A_q` rotate the
matched trace to 0 and spread the mismatched ones around the circle, turning the global-average fixed
point into single-pattern retrieval. Engine audit: the SU(2) gauge sector is **built but default-OFF**,
and `gauge_clr_step` does **not** call `symmetrize` (`frame.rs:265`) — exactly the App-A EP break path,
which is why U(1) static offset (scalar, curl-free, EP-clean) is the right first cut and SU(2) is
over-machined for a scalar-phase task. A pre-test is a `settle_gauge` drop-in on the existing rigs
(≈ 2.8 h) [DESIGN].

### S3 — the capacity ceiling: the fail explained a *third* time [REFUTED-BY-ANALYSIS + DERIVED]

The third scout asked the seductive question: is exponential-capacity content-addressing already
**latent** in the substrate free energy? Our energy contains a log-sum-exp — `log I₀(K) = log ∫ exp(K
cos θ) dθ`, the von Mises partition function, kernel-certified (`Bessel.lean:23,87`,
`d/dK log I₀ = R₀`, PROVEN-KERNEL). Ramsauer's exponential Hopfield capacity comes from an lse; if ours
already has one, perhaps something just needs to read it. **REFUTED-BY-ANALYSIS**
[`ROUTING_SCOUT_I0SOFTMAX_2026-07-06.md §1.3`]: the `log I₀` lse sums over the **continuum of one site's
angle θ** (the normalizer of a *single* oscillator's marginal), **not** over the **stored patterns**.
Exponential capacity (Krotov–Hopfield 1606.01164) requires the exp gain to be *per pattern*; pairwise
`cos(θ_i − θ_j)` coupling has a **degree-2 (quadratic)** energy ⇒ **classical** capacity, and for
*continuous-phase* (phasor) patterns the constant is `α_c ≈ 0.038` — *below* binary Hopfield's 0.138
(Noest 1988; Cook 1989). `R₀ = I₁/I₀` is a **saturating** nonlinearity (bounded in `[0,1)`), a
sharpening squash, **not** a per-pattern exponential amplifier: putting `log I₀` in the coupling does not
lift capacity, and would move the BKT fixed point pinned via `τ* = R₀(K_BKT)`, endangering the memory
phase for no gain.

The arithmetic then explains the fail **from first principles**: the routing load is `R = 8` bindings
that must coexist in an `N = 100` reservoir, whose classical phasor capacity is `α_c·N ≈ 3.8` — the load
exceeds capacity by ~2×. An in-session probe running the *actual* T=0 XY settle on a Hebbian phasor
memory found the retrieval-overlap knee at `α ≈ 0.038`, with overlap already collapsed to 0.331 at
`α = 0.08` (the `R = 8` load) — **classical, not exponential**, and separation held throughout
(`Δ ≈ 0.77`, well-separated, so separation is *not* the blocker) [EXPLORATORY]. So ROUTING-FAILS is
**over-determined**: (i) no mechanism writes the bindings into `K` at all (addressable capacity ≈ 0);
(ii) even with the obvious Hebbian write, `R = 8 > α_c·N ≈ 3.8`; (iii) the static all-pairs table is
under-provisioned anyway (`24 × 8 = 192 > 100`). The exp-capacity mechanism is real and worth building —
a fast Hebbian key⊗value write makes one settle *equal* one Hopfield update — but it is **IMPORTED**
(fast weights / dense associative memory), **not latent** in the fixed-K free energy.

### The synthesis

The three scouts are not three guesses; they are three independent derivations converging on the same
diagnosis. **S2** says the substrate *cannot* carry attention's asymmetry inside any energy — so routing
must be a fast non-gradient overlay, and the two-timescale architecture is forced. **S1** says the space
of such overlays is one axis with two corners, and pinpoints the EP-clean, chaos-free corner (static
gauge) that removes resonance's failure modes. **S3** says that even with a mechanism, the additive
classical form re-hits the `α_c ≈ 0.038` reservoir ceiling, so capacity past the load requires importing
the exp-kernel. The fixed-K negative is thus explained by the energy structure (S2), located on a map of
escapes (S1), and bounded by capacity arithmetic (S3). This is what a measured null buys when it is taken
seriously: not a dead end, but a ranked frontier.

---

## 6.5 The live frontier

### Resonance-routing — the mechanism EXISTS on the substrate [IN-FLIGHT, gate commit `a90d643`]

The lead candidate is the most substrate-native escape: encode the **key** in a natural frequency `ω`
and the **value** in phase. Frequency-matched oscillators phase-lock (Arnold tongue, `|Δω| ≤ 2K`);
mismatched ones drift; at query, `ω_q` forms a transient coherent channel with — and only with — the
stored key at matching `ω`, and the bound value phase transports along it. This is
communication-through-coherence (Fries 2005/2015, CARRIED as a design frame with a precise mechanical
core): routing = **selective coherence**, with one new ingredient (`ω`), the same task, the same readout
grid. The 3-phase prediction is mechanistically specific: selectivity wants keys *outside* each other's
tongues (`Δω_addr > 2K_eff`) while transport wants the query *inside* the matched trace's tongue — only a
**marginal / critical** `K_eff` can satisfy both; ordered over-syncs (loses selectivity), disordered
loses transport [HYPOTHESIS, `RESONANCE_ROUTING_PREREG_2026-07-06.md §2.1`].

The **operator insight** is the payoff of the whole EP arc, and it decides the rig. Learning is an
**anchored, equilibrium settle** (the PD-anchored T=0 map EP differentiates); memory and routing are
**free-running critical dynamics**. *The settle computes gradients; the flow computes.* The frequency
channel therefore lives in the **FREE-RUNNING finite-T noisy-Kuramoto operator** —
`θ ← θ + dt·(ω − grad_coupling(W, θ)) + √(2 D dt)·ξ`, no onsite anchor, `D = 0.3` — the *same* operator
(`em.grad_H_dense`) that certified the memory edge `τ_e = 60`. The value band is clamped; the key band
carries the address and is never anchored; internal+output run free and acquire frequency only by
entrainment (guard: the association forms *through the dynamics*, not by hand-wiring).

**Mechanism-existence EXHIBITED (the pre-gate deliverable, 36-cell sweep,
`resonance_routing_results_smoke.json`).** On the free operator, at the critical arm, a clean lock
appears at the edge:

| `K_int` | `Ω_SCALE` | addr `|ω|` | `D` | window | frac_locked | `|`running rate`|` | FTLE | verdict |
|---|---|---|---|---|---|---|---|---|
| **0.90 (critical)** | **1.0** | **[2.5, 3.5]** | **0.30** | **600** | **1.00** | **2.10** | **−0.19** | **LOCKS + EDGE** |
| 0.90 critical | 1.0 | [2.5, 3.5] | 1.0 | 600 | 0.50 | 1.80 | **+0.10** | chaotic (VOID) |
| 0.30 disordered | 1.0 | [2.5, 3.5] | 1.0 | 600 | 0.75 | 1.80 | **+0.28** | chaotic (VOID) |

`frac_locked = 1.00` at `FTLE = −0.19` (the edge — non-chaotic, and neither the `−1.3` contraction of
the discarded anchored operator nor chaos). The chaos guard is genuinely **two-way real**: locking
requires resolvable addresses (`|ω| ≥ 2.5`), low noise (`D = 0.3`; `D = 1.0` chaoses many cells with
positive FTLE), and a long-enough window (~600 free-running steps) — so *critical-not-chaotic* is a real
certification, not a guaranteed contraction. The same-word guard is structurally clean: the readout
features are frequency-label-invariant (max feature difference under label permutation = **0.0**). The
2-oscillator Arnold-tongue spot-check is `ALL_PASS` (matched pair PLV 1.000, `φ* = arcsin(Δω/2K)` exact,
drift within 0.3% of Adler, query→matched PLV 0.993 / query→mismatched PLV 0.086 —
`resonance_arnold_demo_results.json`). **The mechanism the full rig is built on is LIVE.** (Locking
*existence* is not the verdict: the smoke shows the ordered arm also locks — expected, "everything
syncs" — and the gated verdict tests *selectivity*, i.e. whether only the critical arm routes and only at
the query-matched frequency.)

**[VERDICT-SLOT — resonance-routing]** *At assembly time, fill from disk. As of writing, the prereg is
git-committed clean (gate OPEN, commit `a90d643`) and the pre-freeze smoke PASSED (mechanism exists on
the free operator), but the frozen verdict grid (3 seeds, ~3.3 h projected, tokens
RESONANCE-ROUTES-AT-CRITICALITY / RESONANCE-FLAT / RESONANCE-FAILS / RESONANCE-DESTROYS-CRITICALITY /
PARTIAL, `RESONANCE_ROUTING_PREREG §7`) has **not yet run** — no `resonance_routing_results.json` exists;
the subsequent commits (`72a613a`, `a1c44e3`) advanced other work (z=4 ascent). Status: **IN-FLIGHT**.
The assembler should check `foundation/experiments/ep_kuramoto/resonance_routing_results.json` for a
landed verdict and replace this slot with the fired token, its interaction gains
(`RESONANCE_GAIN`, `ROUTING`), the per-arm `r`/`τ_e`/FTLE certificates, and the leave-one-out
robustness. If still absent, report IN-FLIGHT against `a90d643`.*

### The ranked bench

The scouts do not merely explain the fail; they **rank the escapes**, so the next build starts the moment
resonance reports:

1. **Resonance (LEAD, in flight)** — most native (`ω` is textbook Kuramoto), parameter-cheap, keeps `K`
   symmetric and EP-clean; risk is OMEGA-CHAOS (the drive can chaos the edge) and capacity (linear /
   Arnold-tongue-limited).
2. **Static gauge (NEXT)** — the pre-scoped successor that fires *the moment resonance reports chaos*
   (`RESONANCE-DESTROYS-CRITICALITY`): it removes the exact cause (the drive) while keeping the identical
   address/interference structure, and its two hardest constraints — **EP-clean and chaos-free** — are
   **DERIVED**, not hoped (S1). A `settle_gauge` drop-in on the existing rigs.
3. **Fast-weight (FALLBACK)** — the direct transcription (QK^T literally), to build when resonance
   returns `RESONANCE-FAILS`: it is the constructive completion of B1/B3/B4, but least native and highest
   chaos prior, and its bare additive form re-hits the classical `α_c` ceiling (S3). Its most informative
   outcome is `FASTWEIGHT-FAILS` or `DESTROYS-CRITICALITY`: a *direct* asymmetric-outer-product transplant
   failing would be strong evidence that content-routing is **substrate-irreducible** on a critical
   Kuramoto lattice — the correspondence conjecture's `RHYME-ONLY` pole made load-bearing.
4. **I₀-softmax / fast Hebbian write (the capacity lens)** — closes the "exp-latent?" question for the
   whole bench (already reads *no* at `N = 100`) and names the minimal **imported** mechanism that would
   route with exponential capacity (one Hebbian KV write = one Hopfield update), on the nativity ×
   capacity-ceiling axis against which whatever resonance returns is judged.

The bench order is itself a derived object: run the most native, cheapest, gradient-preserving corner
first; escalate along the axis S1 mapped, toward the imported operator S2 says is *forced* if the native
channels cannot carry the asymmetry.

---

## 6.6 The referee catches — methodology as content

The tokens above are meaningful only because two **pre-doomed rigs were caught before they produced
misleading verdicts** — both in a single day. This is not incidental; it is the discipline that makes a
measured null a result rather than an artifact.

**Catch 1 — the memory/routing confound (winding-readout §11).** The referee flagged that the critical
arm has *both* better memory *and* conjectured routing, while the off-critical arms co-vary memory with
routing — so "critical wins" is confounded with the QLRO memory the arc already proved. The fix, folded
into the frozen design before the gate fired, is the **2×2 dissociation**: a position-addressed
memory-control task on the same arms, with the pre-registered metric being the **interaction** (the extra
critical advantage on routing *beyond* its advantage on memory), not the main effect. Without this catch,
`ROUTING-FAILS` would have been reported as a criticality win that was really memory
[`ROUTING_EXPERIMENT_PREREG §11`].

**Catch 2 — the pre-doomed operator (resonance amendment).** The original resonance rig injected `ω` into
the **T=0 PD-anchored settle** — a contraction map (measured FTLE ≈ **−1.3**, `frac_locked = 0.00` at
*every* `Ω_SCALE`) that damps oscillation by construction. The positive token gated on `frac_locked ≥
0.5`, so it was **unreachable by construction**: a grid guaranteed to return `RESONANCE-FAILS` regardless
of the physics. The referee caught it before any verdict run. The fix re-targets the frequency channel
into the **free-running** operator (the same one that certified the memory edge), where a limit cycle can
*sustain* and where chaos is a genuine possibility — so the chaos guard is a real both-way certification,
not a foregone contraction. This is also the catch that surfaced the operator insight (§6.5): learning is
the anchored settle, computing is the free flow [`RESONANCE_ROUTING_PREREG` amendment banner].

Two pre-doomed rigs caught in one day. The lesson generalizes: a both-way falsifier is only honest if
*both* poles are physically reachable, and the referee's job is to prove they are before the freeze.

**Honest negatives are first-class content — the section, and the paper, derive their credibility from
the refutations as much as the wins.** The routing frontier alone contributes `ROUTING-FAILS`
(`7560544`) and `SUBSTRATE-NOT-READOUT` (`9b9b6d9`); the surrounding arc contributes the capital-max
`z=4` FAIL, the holonomy = backprop refutation, the harmonic-memory chaos null (`OMEGA_VEHICLE`), and the
basin-credit null. Each is a claim we tried to make and could not, reported at its true tier with a
frozen commit. The composite statement this section can defend — and defend precisely — is not "the
substrate computes like a transformer." It is the sharper, harder-won one:

> **A fixed-coupling, symmetric-cosine Kuramoto lattice at criticality LEARNS (FiniteTempEP) and
> REMEMBERS (QLRO / `EDGE_MEMORY_V2`) but does NOT content-route (MEASURED twice); routing requires a
> fast, non-gradient, content-dependent overlay that the cancellation theorem shows is forced to be a
> two-timescale object; the native, EP-clean escape (resonance / static gauge) is under test, and the
> mechanism provably EXISTS on the operator (`frac_locked = 1.00` at the edge) with the routing verdict
> IN-FLIGHT.**

That is the frontier: not the absence of a result, but the exact location, mechanism, and ranked path of
the one thing the living mind cannot yet do.

---

*Every quantitative claim above carries a commit SHA or a `file:line` provenance; every claim carries a
tier. Nothing is rounded up. The two negatives are frozen (`7560544`, `9b9b6d9`); the correspondence map
is CARRIED (published) in its narrow domain and HYPOTHESIS for our operator; the cancellation theorem, the
gauge/resonance unification, and the two-timescale necessity are DERIVED; the capacity ceiling is
REFUTED-BY-ANALYSIS with an EXPLORATORY numeric corroboration; the resonance mechanism-existence is
EXHIBITED and its routing verdict is IN-FLIGHT against `a90d643`.*

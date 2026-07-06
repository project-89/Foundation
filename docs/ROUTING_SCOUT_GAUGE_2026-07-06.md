# ROUTING SCOUT — THE GAUGE-FIELD CHANNEL (2026-07-06)

**Scout S1 of the routing bench.** Design-level scoping only — no build, no verdict run. Sibling docs:
`RESONANCE_ROUTING_PREREG_2026-07-06.md` (the LEAD candidate, in flight) and
`ROUTING_EXPERIMENT_PREREG_2026-07-05.md` (the fixed-K ROUTING-FAILS baseline this bench answers).

**THE ONE-LINE THESIS.** *In lattice gauge theory the link field sets parallel transport — HOW a value
moves from site j to site i is a DYNAMICAL field, not a fixed weight. Attention's affinity `a_ij` is a
**connection**: content-dependent transport. The substrate already carries the U(1) connection
(`em.rs`, `A_ij = −(θ_j − θ_i)`) and an SU(2) one (`frame.rs`/`gauge_ext.rs`, default OFF). The
routing hypothesis: **a query CONFIGURES the connection so that transport is constructive ONLY along
the matched-key channel — the graph becoming a function of content, with |K| untouched.***

**Honest-label vocabulary (house discipline):** STANDARD-lit / DERIVED-STANDARD / DERIVED / EMPIRICAL /
DESIGN-CHOICE / CONJECTURAL / HYPOTHESIS. **Never round up. A NULL is a result.** Both-way falsifier
frozen in §4 before any run. All engine claims carry `file:line`.

**THE HEADLINE FINDING OF THIS SCOUT (the collapse check, §5).** Gauge phase-offset routing and
resonance frequency-matching routing are **NOT two mechanisms — they are two corners of ONE axis**:
edge-phase-offset routing `A_ij`. Resonance is the **time-linear, curl-free, DRIVEN** corner
(`A_ij(t) = (ω_j − ω_i)·t`); static gauge is the **time-independent, curl-capable, EQUILIBRIUM**
corner. The difference is exactly *driven vs static*, which is exactly *non-gradient vs gradient*,
which is exactly *EP-broken + chaos-risk vs EP-clean + chaos-free*. **Static gauge occupies the corner
resonance vacates — and it is the corner that removes resonance's two named failure modes**
(`RESONANCE-DESTROYS-CRITICALITY`, and the EP-non-certification of the ω-driven readout). The bench
should therefore treat gauge not as an independent third try but as **the pre-scoped successor that
fires the moment resonance reports chaos** (§5).

---

## §0 CONTEXT — the two established facts this scout serves

1. **ROUTING-FAILS on fixed K** (`ROUTING_EXPERIMENT_PREREG`, committed baseline; verdict rule §5).
   The critical fixed-coupling Kuramoto substrate does not content-route: attention baseline
   `1.000`, substrate interaction near zero. Break point 1 of that prereg — *"coupling is
   data-dependent in attention, static in vanilla Kuramoto"* — is diagnosed as load-bearing (§6, §2.3).
2. **SUBSTRATE-NOT-READOUT** (`RESONANCE_ROUTING_PREREG` §0; `winding_readout_proto_results.json`,
   commit `9b9b6d9`): even the best structured readout (winding/PLM/Fiedler) does not recover routing
   from the fixed-topology state — best-struct `0.155` vs flat `0.119`, gate FAIL. The routing signal
   is **not in the representation** of a content-independent graph.

Joint diagnosis (the reframe both preregs adopt): **memory = state on a fixed graph** (certified,
QLRO, `EDGE_MEMORY_V2`); **routing = the graph/transport becoming a function of content.** A routing
mechanism must add a *new degree of freedom that makes the effective coupling content-dependent* while
(i) keeping |K| symmetric for EP-learnability, (ii) staying at criticality, (iii) leaving the readout
seeing phase state only. The gauge connection is the candidate that makes *transport itself* the new
degree of freedom.

---

## §1 (a) THE MECHANISM MADE PRECISE

### 1.1 U(1) first — the XY model in a gauge field (the superconductor analogy) [DERIVED-STANDARD]

The substrate bond energy is `H = −Σ_⟨ij⟩ K_ij cos(θ_j − θ_i)`. Minimal coupling — the textbook way a
gauge field enters a phase system — replaces the bare phase difference by a **gauge-covariant** one:

&nbsp;&nbsp;&nbsp;`H_A = −Σ_⟨ij⟩ K_ij cos(θ_j − θ_i − A_ij)`,&nbsp;&nbsp; `A_ij ∈ (−π, π]` a phase offset on each directed edge.

This is **exactly the XY model in a vector potential** = the lattice model of a superconductor /
Josephson-junction array in a magnetic field (Fazio–van der Zant, standard). `A_ij` is the Peierls
phase; `∮_plaquette A = 2π f` is the enclosed flux / frustration; `f = 0` recovers the bare model.
Two facts make this the right primitive here:

- **It routes without touching `|K|`.** The magnitudes `K_ij` (the EP-learned slow parameter) are
  untouched; only the *preferred phase RELATION* on each bond changes: the coupling now wants
  `θ_j − θ_i = A_ij` rather than `= 0`. Content-dependent `A_ij` = content-dependent preferred phase
  relations = **graph routing carried entirely in the connection, not the weights**. This is the
  reframe's requirement realized in the cleanest variable.
- **The reverse-edge convention makes it a genuine potential.** With `A_ji = −A_ij` (antisymmetric),
  the bond energy is single-valued on the undirected edge (`cos(θ_i − θ_j − A_ji) = cos(θ_j − θ_i −
  A_ij)`), and the force is reciprocal (Newton's third law on the bond). The engine already carries
  and *tests* this antisymmetry: `em.rs::gauge_potential` computes `A_ij = −(θ_j − θ_i)`
  (`em.rs:48–58`) and the unit test asserts `A_ij + A_ji = 0` to `1e-5` (`em.rs:405–413`). **This
  antisymmetry is the linchpin of the EP result in §3.**

**Compact form (the anchor to attention / softmax).** Write `z_i = e^{iθ_i}` and the *twisted
adjacency* `Ŵ_ij = K_ij e^{iA_ij}`. Then the gradient force is `θ̇_i = −Im(z̄_i (Ŵ z)_i)`, and `Ŵ`
is **Hermitian iff `K_ji = K_ij` (already true) and `A_ji = −A_ij`** (the em.rs convention). Gauge
routing is precisely the statement "make the (Hermitian) coupling operator `Ŵ` content-dependent
through its PHASES, not its magnitudes." The output oscillator's settled state is the argument of a
coherent von-Mises sum `Σ_p e^{i(v_p − A_q + A_p)}` — the **continuous softmax**: its free energy is
`−K log I₀(K R)` with `R` the resultant length, and `d/dK log I₀ = R₀` is the **kernel-certified**
von-Mises Bessel identity (`CLR.lean:26–47`, `Bessel.hasDerivAt_log_I0`). log I₀ IS a log-sum-exp over
angle (a continuous softmax); the gauge offsets are the logits' *phases*. This is the Ramsauer
modern-Hopfield read (C3 in `ROUTING_EXPERIMENT_PREREG` §0.1) rendered in phase variables.

### 1.2 Can `A_ij` be computed FROM the local state? — the fast rule `A_ij = f(phases)` [DERIVED]

Yes, and the engine's own primitive names `f`. Give each key class `k` a phase **address** on a
dedicated KEY sub-band: `φ^(k)` (a von-Mises phase code, the `PHI_KEY` idiom
`routing_check.py:152`). The fast rule is the **key-band phase gradient across the edge**:

&nbsp;&nbsp;&nbsp;`A_ij := φ_key(j) − φ_key(i)`&nbsp;&nbsp; ( = `−em.rs::gauge_potential` restricted to the key sub-band ).

Properties that make it work and keep it clean:

- **Local & fast.** Depends only on the two endpoints' current key-band phases; recomputed once per
  stream event (when the active key changes); NO learning, NO stored per-context weight.
- **Antisymmetric for free.** `A_ji = φ_key(i) − φ_key(j) = −A_ij` — the em.rs invariant holds by
  construction ⇒ Hermitian twist ⇒ gradient system (⇒ §3 EP survives).
- **Write/read as a difference.** At WRITE of `(k_p, v_p)` the driven key `k_p` imprints offset
  `φ^(k_p)`; at READ the query `k_q` imprints `φ^(k_q)`. The offset the coupling *effectively* sees on
  a stored trace is the **difference** `A_eff = φ^(k_p) − φ^(k_q)`: **zero for the matched key
  (constructive transport), nonzero for mismatched keys (destructive).** `f` is exactly "align the
  transport to the query's key address."

**What `f` makes retrieval work — the design window.** Retrieval succeeds iff the mismatched offsets
`{φ^(k) − φ^(k_q) : k ≠ k_q}` are **spread around the circle** so their von-Mises contributions sum to
≈ 0 while the matched term (offset 0) survives. This is the *interference* condition; it is the exact
static analog of resonance's Arnold-tongue separation `Δω_addr > 2K_eff` (`RESONANCE_ROUTING_PREREG`
§2.1). Too-small address spacing ⇒ keys unresolved ⇒ chance; the spacing is a SWEPT axis, not a
tuned knob (§4), mirroring the resonance `Ω_SCALE` sweep.

**Honest subtlety (the pure-gauge guard).** With `A_ij = φ_j − φ_i` the connection is **exact**
(curl-free, `∮A = 0`): it can be gauged away by `θ_i → θ_i − φ_key(i)`, so it does **not** change the
energetics (criticality, order parameter magnitude) — which is *why it cannot chaos the lattice*
(§3, §5). It changes only the **readout alignment** of the superposed traces: the matched trace is
rotated to 0, mismatched traces to key-dependent angles that interfere away in the coherent output
sum. Routing is done BY THE PHYSICS (the query's clamped key-band phase propagating through the FIXED
coupling), not by a hand-set table — the readout never sees `φ_key` or the key index (guard inherited
verbatim: `substrate_features` reads only internal+output sites, `routing_check.py:343`). The
**curl-capable** extension (`∮A ≠ 0`, real frustration / vortex address) is the escalation, not the
first test (§4, §5).

### 1.3 SU(2) — the engine machinery that already exists (audit; default OFF) [in-tree, file:line]

The engine carries the **non-abelian** generalization of the same idea: per-node SO(3) frames `R_i`
and per-edge SU(2) links `V_ij`, with the bond signal `cos(θ) → cos_dressed = (1/3) tr(R_iᵀ V_ij R_j)`.

| object | what it is | `file:line` | default |
|---|---|---|---|
| U(1) connection `A_ij = −(θ_j − θ_i)` | Peierls phase / gauge potential; flux `∮A = −2πn` | `em.rs:48–58`, `em.rs:35–41` | computed on demand; **not in the settle loop** |
| U(1) antisymmetry `A_ij + A_ji = 0` | reverse-edge = inverse (the reciprocity linchpin) | `em.rs:405–413` (test) | invariant, tested |
| SU(2) link `V_ij ∈ SO(3)` (rep of SU(2)) | parallel transport on each bond | `frame.rs:11`, `frame.rs:226–229` | identity init (`GaugeField::identity`, `frame.rs:234`) |
| dressed cosine `(1/3)tr(RᵀVR)` | gauge-dressed bond alignment (replaces bare `cos Δθ`) | `frame.rs:72–79`, `gauge_ext.rs:162–169` | active only if gauge ≠ None |
| reverse-link symmetrizer `V_ji ← V_ijᵀ` | **the SU(2) reciprocity primitive** (EP condition) | `frame.rs:265–273` (`symmetrize`) | EXISTS; not called inside `gauge_clr_step` |
| three-channel gauge CLR (matter+plaquette+Fiedler) | learns/evolves `V`, `R` via torques | `gauge_clr.rs:146–260` (`compute_*_torque`) | off with gauge |
| gauge extension struct + step | wires cos_dressed into CLR drift + MC sweep | `gauge_ext.rs:93–104`, `gauge_ext.rs:194` | — |
| **enable hook** | `enable_gauge_sector(cfg)` | `parallel.rs:5051`, `living_step_fast.rs:222` | — |
| **default state** | `gauge: None` (all four hooks no-ops) | `living_step_fast.rs:213`, `parallel.rs:1354,1739` | **OFF** |
| CLI flag `--gauge-sector` | default `false`; sets `cfg.gauge_sector=true`; builds ext | `train_metal.rs:1503` (default), `:1870` (parse), `:3646` (build) | **OFF by default** |

**Audit reading.** The full non-abelian gauge sector is BUILT and reachable but **default-OFF and
per-directed-edge** in its CLR evolution (`compute_matter_torque` operates on `gauge[e]` per directed
edge, `gauge_clr.rs:146–172`). The reciprocity primitive `symmetrize` (`frame.rs:265–273`) exists but
is *not* invoked by `gauge_clr_step`, so the current gauge CLR can **desymmetrize** `V` — this is
exactly the EP break path named in `EP_GAP_LEDGER` App A(1): *"gauge sector — `cos_dressed` symmetric
only if `V_ji = V_ijᵀ`; default `gauge=None`"* (`EP_GAP_LEDGER_2026-07-03.md:204–205`). For routing,
**U(1) is the right first cut** (scalar offset, the em.rs primitive, curl-free, EP-clean by §3); SU(2)
is over-machined for a scalar-phase task (each oscillator has one phase; a 3×3 frame per site has no
scalar-phase readout payload — the same "V=I forced" collapse as attention's `W_V` break B3,
`ATTENTION_CORRESPONDENCE_PREREG_2026-07-05.md:97,127–132`). SU(2) becomes relevant only in a
multi-band substrate where the frame carries cross-band structure — flagged, not scoped here.

---

## §2 (b) THE ROUTING CLAIM — worked to a minimal 2-key toy

**Claim.** A stored `(key, value)` pair writes a gauge pattern (the key's offset imprinted on its
edges, the value carried as phase); a query **configures** the connection (sets `A_eff = A_stored −
A_query`) so that transport is **constructive only along the matched-key channel**; the bound value
phase transports to the readout, mismatched channels interfere away.

### 2.1 The minimal instance (analytic; the "does gauge succeed where fixed-K failed" crux)

Output oscillator `O` coupled with equal magnitude `K` to `R` store oscillators `S_1..S_R`; store `p`
holds value phase `v_p`; edge `(O, S_p)` carries offset `A_p = φ^(k_p)` (its key's address). Query
`k_q` configures the readout reference so the *effective* per-edge offset is `A_p − φ^(k_q)`. The
output relaxes (gradient descent on `H_O`) to the **coherent sum**

&nbsp;&nbsp;&nbsp;`R_O e^{iθ_O*} = Σ_p e^{i( v_p + φ^(k_p) − φ^(k_q) )}` , &nbsp; decode = nearest value phase to `θ_O*`.

- **Matched key** `k_p = k_q`: its term is `e^{i v_q}` (offset 0) — it points at the answer.
- **Mismatched keys**: terms `e^{i(v_p + Δφ_p)}` with `Δφ_p = φ^(k_p) − φ^(k_q)` key-dependent. If the
  address code spreads `{Δφ_p}` around the circle, `Σ_{p≠q} ≈ 0`. ⇒ `θ_O* ≈ v_q`. **Retrieval.**

**Fixed-K is the `A ≡ 0` special case, and it fails exactly as observed.** With no gauge (`A_p ≡ 0`),
`R_O e^{iθ_O*} = Σ_p e^{i v_p}` = the sum of ALL values. Under the bijective/DISTINCT-value design
(`routing_check.py` §1.3) this is the global average (Ramsauer type-i fixed point) → carries no single
value → chance `1/R`. **This is the ROUTING-FAILS result reproduced analytically**, and the gauge
offset `A_p − A_q` is precisely the ingredient that turns the type-i (global-average) fixed point into
a type-iii (single-pattern) retrieval. The 2-key toy (`R = 2`) is the smallest case where "matched
survives, mismatched cancels" is non-trivial, and it is the cheapest possible discriminator: fixed-K →
0.5-blur/chance; gauge-configured → `v_q`.

### 2.2 Why this is content-routing and not a lookup (the same-word guard, pre-committed)

- The offset `A_ij` is **computed from the clamped key-band phase** (state), never handed the key
  index; the query re-configures `A_eff` by driving its key phase through the FIXED coupling.
- The readout sees only the FREE internal+output phase field (`substrate_features`,
  `routing_check.py:343`); it is offset/key-blind. A held-out win ⟺ the *dynamics* aligned the matched
  trace — the MQAR per-context-random guarantee (`routing_check.make_context:173`) is inherited whole.
- The selection is by **destructive interference of mismatched channels** (the softmax/`log I₀`
  read of §1.1), i.e. it addresses break point 2 of the routing prereg (*"no softmax normalization"*)
  by supplying the selection via coherent-sum cancellation rather than row-normalization.

---

## §3 (c) EP-COMPATIBILITY — the cleanest of the three candidates

**The result: static U(1) gauge routing preserves EVERY EP theorem the substrate has, exactly.**
This is stronger than resonance (whose ω-drive is conceded non-gradient,
`RESONANCE_ROUTING_PREREG` §9) and is the scout's main EP finding.

### 3.1 The two-timescale split, done with both pieces clean [DERIVED]

- **FAST (inference):** the connection `A_ij` is a **quenched external field** set by content
  (§1.2's `f`), frozen for the duration of a settle and of the ±β EP nudge. It is **not** learned by
  EP.
- **SLOW (learning):** the symmetric magnitudes `K_ij = |Ŵ_ij|` are the EP-learned parameter,
  descending the θ-averaged free energy (the `EP_GAP_LEDGER` decision (b): EP is L1's continual rule).

The linchpin: with `A_ji = −A_ij` (em.rs, guaranteed by the §1.2 rule), the twisted operator `Ŵ =
K ⊙ e^{iA}` is **Hermitian**, so `H_A[θ; K, A] = −Σ K_ij cos(θ_j − θ_i − A_ij)` is a genuine real
potential and the settle is **gradient flow** (`θ̇ = −∇_θ H_A`). A fixed point exists; there is no
persistent current, no drive, no non-equilibrium 1-form.

### 3.2 Which EP theorems survive — item by item [DERIVED, tied to the kernel nodes]

For each settle, `A` merely re-parameterizes the Hamiltonian; every EP statement is *about* a
Hamiltonian and therefore holds verbatim on `H_A`:

1. **FiniteTempEP (Gap 2, ✔ CLOSED, kernel-certified).** `∂_K⟨L⟩_free = −∂_λ|₀⟨∂_K u⟩_nudged`
   (`FiniteTempEP.lean`; `EP_GAP_LEDGER` Gap 2). Holds with `u = H_A` because the theorem is a
   derivative identity for *any* smooth energy in `K`; `A` enters `u` as a fixed parameter, `∂_K u =
   −cos(θ_j − θ_i − A_ij)` is still an even, symmetric bond kernel. **SURVIVES exactly.**
2. **Gap-1 reciprocity (the k_eff symmetry precondition).** The reader acts on `k_eff` per directed
   edge with no symmetrization (`parallel.rs:5038,5074`), so EP-validity rests on writer discipline
   (`EP_GAP_LEDGER` App A). The gauge routing keeps `K` symmetric AND, via `A_ji = −A_ij`, keeps the
   **dressed force reciprocal** — so both the `k_total` and the `k_eff` reciprocity checks of the App A
   guard pass. **SURVIVES**, *conditional on the antisymmetry being enforced* (it is, by construction
   of `f`; the App A guard's `|k_eff(e) − k_eff(rev e)| < ε` `debug_assert` at `parallel.rs:4487` is
   the shipped tripwire).
3. **E1 / fixed-point nondegeneracy (Gap 3, state-half theorem).** `H_A` is smooth with an isolated
   minimum for generic `A` (the twist shifts the minimum, does not remove the coherence+grounding
   nondegeneracy); the `E1_DISCHARGE` condition is on the Hessian, which `A` conjugates but does not
   make singular. **SURVIVES** (same status: state-half theorem, trajectory-half open — unchanged by `A`).
4. **CLR gradient-flow identity (`CLR.lean:36`).** The bulk CLR descends the von-Mises potential
   `−c log I₀(K) + K²/r`; with gauge, `c = cos(θ_j − θ_i − A_ij)` (the *dressed* alignment) — still a
   bond constant in `K`. The gradient identity `clrDrift = −∇_K V` is unchanged. **SURVIVES.**

### 3.3 Where it would break, and the guard [honest]

EP breaks **iff** `A` is made **asymmetric** (`A_ji ≠ −A_ij`) OR **learned by EP** (then it is not a
fast external field and its non-gradient variation enters the force). Both are avoidable by design:
the `f` of §1.2 is antisymmetric and unlearned. The SU(2) sector's current CLR *can* desymmetrize `V`
(`gauge_clr.rs` never calls `symmetrize`, §1.3) — so if SU(2) were used, the guard is: call
`GaugeField::symmetrize` (`frame.rs:265–273`) after each gauge step, or (U(1) route) never store `A`
as a free parameter at all. **Net: the U(1) static-offset variant is EP-clean with zero new
obligations beyond the antisymmetry the engine already tests.**

---

## §4 (d) THE MINIMAL PRE-TEST + THE BOTH-WAY FALSIFIER

**Design goal: the cheapest experiment that kills or advances the gauge channel — days, not weeks —
reusing the resonance/routing rigs so the ONLY new ingredient is the static connection.**

### 4.1 The cheapest first cut — the analytic interference toy (hours; numpy-only) [DESIGN-CHOICE]

Mirror `resonance_arnold_demo.py` (deterministic, RNG-free spot-check). Implement the §2.1 coherent
sum on a TINY hand-built graph (1 output, `R` stores, no torus): verify

- (i) `A ≡ 0` ⇒ output locks to the value-mean ⇒ chance (reproduce ROUTING-FAILS in miniature);
- (ii) query-configured `A_p − A_q` ⇒ output locks to `v_q` (retrieval), for `R = 2` then `R = 8`;
- (iii) sweep address spacing `a` (the offset-spread) ⇒ a **working window** where mismatched
  channels cancel (the interference analog of the Arnold tongue); report where it opens/closes;
- (iv) **EP-clean certificate** (the thing resonance fails): the settle is gradient descent on `H_A`
  — energy monotone non-increasing, `‖θ̇‖ → 0` (fixed point reached), no persistent current. This is
  the positive control that the mechanism is equilibrium, not drive.

Passing (i)–(iv) proves the mechanism is LIVE and EP-clean before touching the lattice — the exact
role `resonance_arnold_demo.py` §10 plays for resonance.

### 4.2 The lattice pre-test — a `settle_gauge` drop-in on the frozen routing rig [DESIGN-CHOICE]

Reuse `routing_check.py` + `winding_readout_proto.py` VERBATIM (task, arms `K_DIS/K_CRIT/K_ORD =
0.30/0.90/3.00` `routing_check.py:83–85`, anti-cheat battery, attention/memory comparators, the frozen
margins witness ≥ 0.10 / Δ_kill ≥ 0.15, the 2×2 memory dissociation). The **only** new code:

- `grad_theta_gauge(W, θ, A)`: replace `s*(W@c) − c*(W@s)` (`ep_vehicle.py:163`) with the twisted
  form `Im(z̄ ⊙ (Ŵ z))`, `Ŵ = W ⊙ e^{iA}` — i.e. `cos(θ_j−θ_i) → cos(θ_j−θ_i−A_ij)` in the bond sum.
- `A` computed once per event from the clamped key-band phase gradient (§1.2 `f`), antisymmetric,
  frozen during the ±β nudge. `run_to_query_gauge` threads `A` exactly where
  `run_to_query`(`routing_check.py:329`) is verbatim otherwise.
- The A/B control is **`A ≡ 0`** = literally the committed fixed-K ROUTING-FAILS run — so the pre-test
  is a clean before/after with a *known* control value, exactly the resonance A/B design
  (`RESONANCE_ROUTING_PREREG` §3.2).

This is a `settle_omega`-magnitude change (resonance's rig is the same shape, `resonance_routing.py`)
and inherits the whole anti-cheat/dissociation apparatus — **≈ the resonance rig's ~2.8 h verdict
budget**, most of it reused.

### 4.3 THE BOTH-WAY FALSIFIER (frozen before any run)

Let `g_gauge := [best_struct_crit(A = key-gradient) − ch] − [best_struct_crit(A ≡ 0) − ch]` (the
static-connection interaction, fixed-K subtracted), `I` = the memory-held-constant interaction
(`routing_check §11`), `c` = crit best-struct acc.

- **GAUGE-ROUTES-AT-CRITICALITY** — witness ≥ 0.10 AND Δ_kill ≥ 0.15 (clears the fixed-K-FAILED
  margins) AND `c − max(ord,dis) ≥ 0.15` AND `g_gauge > 0.10` (the connection moved it) AND `I > 0.10`
  (memory dissociated) AND `acc_attn − c ≤ 0.15`. ⇒ *Content-routing has a NATIVE, EP-clean,
  drive-free physical solution: transport-as-connection. The reframe (routing = content-dependent
  graph) is realized in the gauge variable with |K| untouched.*
- **GAUGE-FAILS** — the static connection does not move the margins beyond fixed-K (`g_gauge ≤ 0`; the
  interference window is empty on this substrate — mismatched channels don't cancel because the torus
  coupling smears the offsets before the readout). ⇒ *Honest negative: the SELECTOR (coherent-sum
  cancellation) is insufficient without normalization; escalate to softmax/normalized selection
  (break point 2) or learned-asymmetric K.* Distinct from resonance's failure: gauge cannot chaos, so
  a GAUGE-FAILS is a pure *selectivity* null, not a stability null.
- **GAUGE-FLAT** — routes but not criticality-peaked (`c − ch ≥ 0.10`, `c − max(o,s) < 0.15`), OR the
  win equals the QLRO memory (`I ≤ 0.10`). ⇒ *Not the criticality mechanism.*
- **PARTIAL** — peaks at criticality, clears margins, but `acc(d)` decays to chance for far bindings
  (`Δfar ≥ 0.15`). ⇒ *Capacity/range ceiling of static-offset addressing.*

**The decisive cross-scout falsifier (the collapse test, §5).** Run `A ≡ 0` STATIC-offset (gauge,
Ω = 0) vs `Ω ≠ 0` DRIVEN (resonance) on the **same rig, same address codes, same margins**:

- Static-Ω=0 gauge **routes** ⇒ the drift/rotation was never needed; the selection is interference,
  not drift; **gauge-static dominates** (EP-clean, chaos-free, cheaper). Resonance's ω is surplus risk.
- Static gauge **fails** but driven resonance **routes** ⇒ the DRIFT (mismatched keys winding *out of
  lock*) is load-bearing; static frustration is insufficient; **resonance is genuinely distinct** and
  its drive earns its chaos-risk.
- Both fail ⇒ edge-offset routing (either corner) is not the mechanism; the bench moves to
  learned-asymmetric-K / normalized selection (routing prereg's declared escalation).

This single comparison empirically adjudicates the §5 unification — it is the highest-information
experiment on the whole bench and costs one extra arm.

---

## §5 (e) TIER + THE COMPARISON AXIS vs RESONANCE — the collapse check, carefully

### 5.1 Are gauge and resonance the SAME mechanism? — worked out [DERIVED]

**Resonance in gauge variables.** Resonance writes the key as a per-site natural frequency `ω_i`
(`RESONANCE_ROUTING_PREREG` §1.2). Over a settle the key-band phase advances linearly, `φ_key,i(t) =
ω_i t`, so the induced edge offset is

&nbsp;&nbsp;&nbsp;`A_ij(t) = φ_key,j − φ_key,i = (ω_j − ω_i)·t`.

That is a **time-linear, curl-free (pure-gradient) gauge field** — `Ω_ij = ω_j − ω_i` is exact
(`∮Ω = 0`, a site potential). Substituting `ψ = (θ_j − θ_i) − A_ij(t)` sends the driven Adler
equation to the static-offset Adler equation: **resonance IS time-dependent gauge with a curl-free
spatial part.** The resonance rig even says so in its own code — the ω term *"adds the harmonic
1-form … NOT a gradient descent"* (`resonance_routing.py:186–194`). Time-dependence = the harmonic
1-form = non-gradient.

**Static gauge as the other corner.** Freeze the time-dependence (`A` static) and the harmonic 1-form
vanishes: gradient flow, fixed point, equilibrium. So the two candidates are **one axis — edge phase
offset `A_ij` — in two corners:**

| axis: edge offset `A_ij` | RESONANCE | STATIC GAUGE |
|---|---|---|
| time dependence | driven, `A(t) ∝ t` (rotating) | static, `A` const |
| gradient structure | **non-gradient** (harmonic 1-form) | **gradient** (Hermitian twist) |
| spatial content | curl-FREE only (`Ω = dω`) | curl-free OR **curl-capable** (`∮A ≠ 0`, flux address) |
| selection mechanism | Arnold-tongue: mismatched **drift out of lock** | interference: mismatched **cancel in the coherent sum** |
| EP-learnability | ω-driven readout NOT EP-certified (§9 of its prereg) | **EP-clean, all theorems survive (§3)** |
| criticality risk | can chaos the lattice (OMEGA-CHAOS precedent) | **cannot chaos** (energetics unchanged, §1.2) |
| capacity ceiling | frequency channel (1 scalar/site) | offset channel + optional flux/holonomy sectors |

**Verdict on the collapse:** they are the **SAME mechanism in different variables** in the precise
sense that resonance = time-linear curl-free gauge. They are **NOT interchangeable**: static gauge
reaches a corner (equilibrium + curl) resonance cannot, and resonance reaches a corner (drift-based
selection) static gauge cannot. The §4.3 Ω=0-vs-Ω≠0 experiment is exactly the test of which corner
actually routes on this substrate.

### 5.2 Tier [honest]

- **Routing-works claim: HYPOTHESIS** (same tier as resonance — the interference window may be empty;
  GAUGE-FAILS is a real pre-registered outcome).
- **EP-clean + chaos-free claim: DERIVED** (not hypothesis — these are consequences of the
  antisymmetric-`A` Hermitian-twist structure, which is STANDARD-lit frustrated-XY / lattice gauge,
  plus the kernel-certified FiniteTempEP and CLR nodes). **This is gauge's structural edge over
  resonance:** its two hardest constraints are *derived*, not hoped.
- **SU(2)/curl-flux capacity: CONJECTURAL** (over-machined for scalar-phase; deferred).

### 5.3 Where gauge sits on the bench [decisive recommendation]

Gauge is **not an independent third try** — it is resonance's equilibrium/curl-capable sibling on one
axis. So its priority is *conditional on resonance's verdict*, and the routing preregs already name it
as the fallback (`RESONANCE_ROUTING_PREREG` §7 RESONANCE-FAILS: *"a gauge/vortex channel"*):

1. **If resonance → RESONANCE-DESTROYS-CRITICALITY** (every key-resolving `Ω_SCALE` chaoses the
   critical arm): **run static gauge next, immediately.** It removes the *exact cause* — the drive —
   while keeping the identical address/interference structure. **Highest-value successor.**
2. **If resonance → RESONANCE-FAILS** (interference/selection window empty even with drive): static
   gauge is a **weaker bet** (same window problem, minus the drift that at least gave drive-selection).
   Escalate instead to normalized selection / learned-asymmetric-K. Run gauge only as the cheap Ω=0
   arm of the §4.3 collapse test to *confirm* the window is empty in both corners.
3. **If resonance → RESONANCE-ROUTES:** gauge's role is the **curl/holonomy capacity extension** (a
   flux-sector address dimension resonance cannot carry) — lower priority, a scaling question.
4. **Regardless:** the §4.3 Ω=0-vs-Ω≠0 arm is worth adding to the resonance verdict grid itself (one
   extra arm) because it adjudicates the §5.1 unification empirically and localizes whether *drift* or
   *interference* is the working selector — information neither prereg currently extracts.

---

## §6 ANCHOR AUDIT — one-line ledger (file:line)

| anchor | claim used | `file:line` | tier |
|---|---|---|---|
| U(1) connection | `A_ij = −(θ_j − θ_i)`, flux `∮A = −2πn` | `lattice_engine/src/em.rs:35–58` | in-tree, DERIVED-STANDARD |
| U(1) antisymmetry (EP linchpin) | `A_ij + A_ji = 0` tested to 1e-5 | `lattice_engine/src/em.rs:405–413` | in-tree, tested |
| SU(2) links + dressed cosine | `V_ij`, `(1/3)tr(RᵀVR)` | `lattice_engine/src/frame.rs:11,72–79,226–229` | in-tree |
| SU(2) reciprocity primitive | `V_ji ← V_ijᵀ` (exists, uncalled in CLR) | `lattice_engine/src/frame.rs:265–273` | in-tree |
| gauge default-OFF | `gauge: None`; `--gauge-sector` default false | `living_step_fast.rs:213`; `train_metal.rs:1503,1870` | in-tree |
| EP break path (1) = gauge | cos_dressed symmetric only if `V_ji=V_ijᵀ` | `EP_GAP_LEDGER_2026-07-03.md:204–205` | in-tree finding |
| Gap-1 k_eff reciprocity guard | reader acts per directed edge; guard = the two ε-checks | `EP_GAP_LEDGER` App A; `parallel.rs:4487,5038,5074` | in-tree finding |
| FiniteTempEP (survives on `H_A`) | `∂_K⟨L⟩ = −∂_λ⟨∂_K u⟩` | `FiniteTempEP.lean`; `EP_GAP_LEDGER` Gap 2 | KERNEL-CERTIFIED |
| von-Mises softmax anchor | `V = −c log I₀(K)+K²/r`; `d/dK log I₀ = R₀` | `CLR.lean:26–47`; `Bessel.hasDerivAt_log_I0` | KERNEL-CERTIFIED |
| `W_V` = weakest attention anchor (B3) | scalar phase ⇒ V=I forced | `ATTENTION_CORRESPONDENCE_PREREG_2026-07-05.md:97,127–132` | in-tree, DERIVED |
| fixed-K ROUTING-FAILS | attention 1.000, substrate ~0 | `ROUTING_EXPERIMENT_PREREG_2026-07-05.md` §5 | in-tree, EMPIRICAL |
| SUBSTRATE-NOT-READOUT | best-struct 0.155 vs flat 0.119, gate FAIL | `RESONANCE_ROUTING_PREREG` §0; commit `9b9b6d9` | in-tree, EMPIRICAL |
| resonance = harmonic-1-form (non-gradient) | ω term "NOT a gradient descent" | `resonance_routing.py:186–194` | in-tree |
| rig reuse surface | task/arms/settle/features | `routing_check.py:83–85,173,329,343`; `ep_vehicle.py:163,174` | in-tree |

---

## §7 SCOPE / NON-CLAIMS [honest]

This SCOUTS and SCOPES; it does not run a verdict and does not prove routing. The routing-works claim
is HYPOTHESIS at the same tier as resonance. The EP-clean / chaos-free claims are DERIVED from the
antisymmetric-`A` Hermitian-twist structure + kernel-certified nodes — they are the mechanism's genuine
structural advantage, but "advantage on EP/stability" is not "routes": a mechanism can be perfectly
EP-clean and still return GAUGE-FAILS if the interference window is empty. The 2-key toy (§2) is
analytic and exact but is a *finite, hand-built* instance; the lattice pre-test (§4.2) is where the
torus coupling's smearing is put at risk. SU(2)/curl-flux is CONJECTURAL and deferred (scalar-phase =
V=I forced, break B3). The unification (§5) is DERIVED (resonance = time-linear curl-free gauge) but
its *empirical* consequence — which corner routes on THIS substrate — is precisely the §4.3
experiment, not settled here. No git commit; every engine claim carries `file:line`; nothing rounded
up.

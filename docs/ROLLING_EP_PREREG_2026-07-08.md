# ROLLING-EP PREREG — the substrate learns to say the next word (2026-07-08)

**STATUS: PRE-REGISTRATION DRAFT. Design only. No rig code, no run, no lake, no Lean edit, no
kernel node touched, no heavy compute, no git commit.** This document freezes — BEFORE any run —
the mechanism, the three both-way verdict tokens, the controls, the scoring rule, and the
anti-smuggling guards for the FIRST rig that asks the coherence substrate to **learn to emit the
next token from its own settled state** — the unification of *EP-learning-over-time* (the
backprop-free learning rule, kernel-certified as an equilibrium gradient) with *rolling-relaxation
generation* (autoregression = binding iterated). The orchestrator reviews and commits; `foundation/`
is a nested repo — no `git add` from the parent, no commit from this agent.

**Provenance discipline (INTEGRITY SCAR honored).** Every `file:line` below was opened and read
this session (kernel at **137 nodes**, `generated/registry.yaml:4`, HEAD `bacf75a`). Nothing is
attributed to a source not on disk. The one external anchor (Karmakar–Bhatnagar two-timescale SA)
is cited **as supplied by the task brief**, and is flagged NOT-re-verified-against-the-web in this
session — it names the standard-lit convergence frame; it is not re-derived here and nothing below
depends on having read it.

**Tier legend (never rounded up; a NULL is a result).**
`PROVEN-KERNEL` (a named Lean theorem, blessed-three axiom basis `{propext, Classical.choice,
Quot.sound}`) · `PROVEN-PAPER` (standard or kernel-adjacent result carried at paper level) ·
`DERIVED` (elementary math under stated assumptions) · `CARRIED` (used, not derived) · `MEASURED`
(read from a fired rig, scale + caveat stated) · `HYPOTHESIS` (the thing this rig tests) · `OPEN`
(named, unearned). **The discipline running through the whole prereg: the two-timescale adiabatic
theorem (T4) is OPEN — this rig tests whether the MECHANISM works empirically BEFORE the theorem
that would guarantee it does.**

---

## §0 THE ONE-SENTENCE CLAIM UNDER TEST

> A continuously-coupled coherence substrate, driven by a stream of tokens and taught by a slow
> EP-descended coupling flow, can **learn a sequential dependency and then generate** — say the next
> token from its own carried state by rolling relaxation — where the past lives in the STATE (settled
> phases + slow K), not in a re-read window.

Three sub-claims, each frozen both-way in §4: **(Q1)** the slow K-flow assigns credit *across time*;
**(Q2)** the trained substrate *generates* above a frequency baseline; **(Q3)** the *emergent*
readout is not the bottleneck.

---

## §1 THE MECHANISM — stated precisely

A **stream** of tokens `t_1, t_2, …, t_T`. There is **no context window**: the substrate re-reads
nothing. The entire history enters through two carriers of state — the **settled phases** `θ` (fast)
and the **slow coupling field** `K` — and through nothing else. This is the "medium = memory, not
wire" thesis made into a learning rule (`STATE.md:20`, routing matrix conclusion; the nine
static-address routes all failed because they treated the medium as a wire).

**One step `k` of the rolling loop** (fast timescale θ; slow timescale K):

```
  (drive/clamp)  apply token t_k as a boundary condition on the substrate:
                 encode_token_drive(t_k) → clamp/drive on a subset S_k of sites
  (settle)       the FREE sites F_k = V∖S_k relax to the joint fixed point:
                 θ*_{F_k} = argmin_{θ_F} H(θ_F ; θ_{S_k}, K)     — ONE clamped relaxation
  (readout)      emit the predicted next token   t̂_{k+1} = readout(θ*)
  (slow K-nudge) accumulate the EP two-phase contrast toward the OBSERVED next token t_{k+1};
                 the slow K descends the stream-averaged free energy tilted by the next-token loss
  (carry)        θ* and K persist into step k+1 — the ONLY carriers of the past
```

**The settle IS the kernel binding atom.** Each token step is one clamped relaxation — exactly
`BindingRelaxation.lean`: clamp a subset (`clampEmbed`, leg i), the free sites descend the RESTRICTED
functional `H_S(y) = H(e₀ + Ly)` with gradient `L†(∇H(ι y))`
(`restrictedEnergy_hasGradientAt`, `BindingRelaxation.lean:90`, PROVEN-KERNEL), and the clamped flow
converges to the joint critical set (`kuramoto_binding_omegaLimit_subset_critical`,
`BindingRelaxation.lean:164`, PROVEN-KERNEL modulo the standing `hflow` Flow-construction frontier).
Generation = this atom **iterated** under a clamp set that accretes one committed output per step;
binding = the atom **arrested** (one settle, static clamp) — `GENERATION_AS_ROLLING_RELAXATION §3`
(`CONJECTURE-ours`, its own tier).

**The two-timescale split (the object being learned).**
- **Fast θ = inference.** Within a step the clamp is FIXED; the free phases settle. Under the
  quasi-static clamp schedule this per-window settle is a fixed-clamp equilibrium contrast, which is
  exactly what licenses per-token EP (`ADIABATIC_SPEEDLIMIT_2026-07-04.md:236-244`, Hypothesis QS).
- **Slow K = learning.** `K` descends the θ-averaged free energy `F̄` tilted by the next-token loss.
  The per-step gradient is the finite-temperature EP contrast: `∂_K⟨L⟩_free = −(∂_λ)|₀⟨∂_K u⟩_nudged
  = β·Cov_free(L, ∂_K u)` — run the settle free and output-nudged, difference the LOCAL thermal
  averages of `∂_K u`, and that IS the exact loss gradient, no backprop, no adjoint
  (`finiteTempEP`, `FiniteTempEP.lean:206`, PROVEN-KERNEL — GAP 2 of the ledger CLOSED). The nudge is
  the OBSERVED next token (teacher-forcing at learning time; §6 makes this honest).

**The past is in the STATE.** A token committed `Δk` steps ago influences the token forming now only
through its residue in `θ*` and `K`. There is no buffer to re-scan. Whether that residue actually
carries the *credit* needed to learn a sequential dependency is the crux (Q1).

**Drive encoding — primary and variant.** The toy rig uses the **Dirichlet clamp** (phase pinned on
`S_k`, zeroed gradient on clamped sites — `ep_toy.py:138`, `binding_by_relaxation.py:431-450` per
`CAPACITY_GENERATION_MATH_2026-07-08.md:276`) as the primary encoding, because it is the exact object
the kernel binding atom proves about. The engine's deployed encoding is the **soft ω-drive**
(`encode_token_drive(token_ids…) → self.l1.omega[i] = drive[i]`, `lattice_engine/src/organism.rs:25,
267,273`); it is carried as a robustness arm, not the primary vehicle. (Precedent: the ω-drive T1
question-drive gave a real but PARTIAL monotone PLV lift, `STATE.md:73`.) The two encodings are the
soft/hard forms of "apply the token as a boundary condition"; the honest note that ω≠0 turns fixed
points into rotating limit cycles with a marginal Floquet phase is carried
(`EP_GAP_LEDGER_2026-07-03.md:174-188`, the harmonic-sector reframe) and does not bind the clamp rig.

---

## §2 WHERE EP STANDS — the inherited ledger (verified on disk)

This rig is the pre-registered next step of the EP/learning line. What it inherits, tiered:

- **GAP 1 (symmetric vs directed) — RESOLVED, option (b).** EP is L1's continual-learning rule; the
  symmetric always-on substrate is where EP is valid; L0 stays frozen
  (`EP_GAP_LEDGER_2026-07-03.md:23-46`). The α_inter/k_eff reciprocity guard ships with any EP-on-L1
  run (Appendix A, `:192-224`). This rig lives on the symmetric substrate by construction.
- **GAP 2 (finite-T EP theorem) — CLOSED, KERNEL-CERTIFIED.** `finiteTempEP` +
  `gibbsTilt_hasDerivAt` + `gibbsLossGrad_hasDerivAt` (`FiniteTempEP.lean:103,150,206`): the two-phase
  contrast of local thermal averages is the EXACT loss gradient at finite ensemble, sign convention
  compiler-verified (loss-penalizing tilt `u ↦ u − λL`). **The learning rule this rig runs is a
  proven gradient oracle — per settle.**
- **GAP 3 (fixed-point convergence) — HALF-CLOSED.** STATE half is a theorem under the
  coherence+grounding check (`E1_DISCHARGE_2026-07-04.md`; `kuramoto_coherent_critical_strict`,
  `GroundedLaplacian.lean:377`, PROVEN-KERNEL: a coherent grounded clamped critical point is a strict
  local minimum). TRAJECTORY half (reaching such a point) stays OPEN — carried as E1; the rig gates
  each EP measurement on the runtime coherence certificate (`EP_GAP_LEDGER:264-276`).
- **GAP 4 (the two bounds) — DERIVED + MEASURED.** Finite-settling bias `|EP_N − EP_∞| ≤ C·e^{−μτN}`
  and the `1/√P` variance separation, referee-reproduced (`EP_BOUNDS_2026-07-03.md`, 5/5). Two hard
  build constraints inherited: **symmetric ±β nudging is mandatory** (one-sided is destroyed at
  truncated settling) and **settling depth `N*(μ,τ,β)` is a certified accuracy knob**
  (`EP_GAP_LEDGER:96-106, 238-240`).

**THE OPEN FRONTIER this rig targets (`EP_GAP_LEDGER_2026-07-03.md:110-135`).**
1. **The two-timescale adiabatic theorem (T4) — OPEN.** Fast θ = inference, slow K descends the
   θ-averaged `F̄`, `λ` = timescale ratio. Theorem A(i) — per-step descent-in-expectation — is
   PROVEN-PAPER (`ADIABATIC_SPEEDLIMIT_2026-07-04.md:197-214`); Theorem A(ii) — adiabatic tracking +
   a.s. convergence — is THEOREM-STATED + PROOF-SKETCH, its route being **Borkar-style two-timescale
   stochastic approximation with the fast chain as CONTROLLED MARKOV NOISE** (the fast state carries
   memory, so it is not martingale-difference — `:216-234`). The σ̇ instrument is BUILT + validated
   5/5 (`SIGMA_DOT_INSTRUMENT`), supplying the measurable side; **the theorem itself is open.** The
   external convergence frame for the controlled-Markov-noise case is **Karmakar & Bhatnagar,
   *Two-Timescale Stochastic Approximation with Controlled Markov Noise and Off-Policy Temporal
   Difference Learning*, Math. of Op. Research 43(1):130-151 (2018), arXiv:1503.09105** — cited as the
   theory anchor supplied by the task, **NOT re-verified against the web this session; not re-derived
   here** (`ADIABATIC_SPEEDLIMIT:222-224` flags that this exact citation had to be pinned before proof
   work — the task pins it). **This rig does not wait for T4; it measures whether the mechanism the
   theorem would license actually learns.**
2. **The carry-localized BPTT deficit — the exact target of Q1.** EP nails WITHIN-settle credit (the
   equilibrium theorem is CONFIRMED to 10 digits, all seeds). CROSS-block / cross-time temporal credit
   is OUTSIDE the equilibrium theorem (`EP_GAP_LEDGER:129-135`). This rig asks whether the physical
   state-carry closes it.

**The both-way idiom to reuse (`experiments/ep_kuramoto/ep_toy.py`).** The toy already DEMONSTRATED
EP-as-a-learning-rule at 20 oscillators: descending the EP estimate learns the task (V3, cost
`→ <0.25×` initial), while a **matched-magnitude sign-scrambled control (`g ← |g|·random_sign`,
matched update magnitude, direction randomized) does NOT** (`ep_toy.py:356-431`, verdicts `V1..V4`).
That matched-magnitude control is the template
for the shuffled-time control here (§5b): the signal must survive only when the temporal structure is
intact.

**THE STANDING PRIOR — the EP-vehicle verdict (`EP_VEHICLE_VERDICT_2026-07-04.md`).** This is the
strongest, most honest prior on Q1 and it must be stated up front, unsoftened. On a recurrent
streaming vehicle (P=468, a 12-token grammar, T=0), the frozen rule fired **BRANCH 4: EP
UNDERPERFORMS BPTT** (held-out 0.637 vs 0.720), stable across leave-one-out. Triage cleared both
suspects (N* held; β clean). The mechanism was localized: **the deficit is the RECURRENT CARRY** —
carry ablation shrank the gap 0.083 → 0.028, and, tellingly, **EP got BETTER when the carry was reset
(0.637 → 0.663), while BPTT got worse (0.720 → 0.691)** (`EP_VEHICLE_VERDICT:52-73`). BPTT's edge is
exact backprop-through-time on the carried state; EP's local equilibrium estimator does not capture
it. **The prior therefore leans toward TEMPORAL-CREDIT-FAILS.** Two things keep Q1 genuinely open
rather than settled (§8 develops this): (i) that vehicle's grammar did not *require* long-range
memory, so the carry was a burden, not a resource — this rig **plants a dependency the carry is
necessary for**; (ii) the EP-vehicle used per-block EP updates, not the two-timescale
*stream-averaged* K accumulation this rig isolates. The prior is real; it is not a foregone
conclusion; the token is frozen both ways.

**ENGINE PRECEDENT (the readout prior for Q3).** `lattice_engine/src/l0_clr.rs:11-12`: EXP-103
achieved **−46% PPL with backprop OFF** and CanonCLR firing every 5 steps — a bp-off learning rule
MOVED a real language metric — but the gain then **regressed at the readout** (the marginality
localizes to the readout; `MEMORY.md` living-mind ledger, "thin-MLP Mouth" physics gap). **The
readout is the known bottleneck.** Q3 is designed to test exactly this.

---

## §3 BUILD-ON — the kernel and the frame this rig stands on

- **The binding atom (the settle).** `BindingRelaxation.lean` (legs i/ii/iii): clamping commutes with
  the gradient, the clamped flow converges to the joint critical set, and on the aligned convex branch
  the joint fixed point is UNIQUE (`binding_unique_critical_of_strictMonoGrad`, `:148`, CONDITIONAL).
  Each token step IS one binding step.
- **Growth — the continual-capacity partner (rig running now).** `Growth.lean`: SPAWN-IS-DESCENT
  (`localSpawnEnergy_ge`, `:112` — a new node lands at the neighbour-consensus argmin),
  PRUNE-IS-EXACT-RESTRICTION (`kuramoto_prune_energy`, `:187`), and DIFFERENTIATION strictly separates
  a collided pair (`differentiation_separates`, `:233`). The collision-driven-spawn verdict is
  spec-frozen + smoke-clean and NOT yet fired (`GROWTH_DIFFERENTIATION_PREREG_2026-07-08.md`;
  `growth_differentiation.py`, gate REFUSES `--run` until the prereg is committed). Rolling-EP and
  growth are the two halves of a continually-learning substrate — this prereg does not couple them;
  growth is named as the partner, not a dependency.
- **Generation = rolling relaxation.** `GENERATION_AS_ROLLING_RELAXATION_2026-07-08.md`: iterated
  clamped relaxation under accumulating token-forces; the depth/sequence seam closes on a
  continuously-coupled medium (`§2`, CONJECTURE-ours); the clustering→collapse theorem does double
  duty — long context grips harder (deeper well) and, run to its limit, collapses to one token (`§3`).
  THIS RIG is that iteration **made to learn**.
- **The stream stability math.** `CAPACITY_GENERATION_MATH_2026-07-08.md` Part B: one settle contracts
  iff the clamp coherently grounds the free set (rate `λ_min(L_FF)`, resting on
  `kuramoto_clamped_hessian_posdef`, `GroundedLaplacian.lean:349`, PROVEN-KERNEL); the stream is stable
  only at the marginal-`λ_min` **edge** (`λ_min` too large → COLLAPSE; `λ_min→0`/ungrounded → NO-GRIP;
  marginal → the QLRO edge); working-memory decays as the grounded Green's function `G = L_FF^{-1}` —
  power-law `Δk^{-η}` at the edge (no hard window), exponential `e^{-Δk/ξ}` off it (a window of size ξ).
  **Working memory is a physical decay rate, not a window** (`B.4`). This supplies the contraction /
  stability guard token (§5d).
- **The drive.** `encode_token_drive → ω` (`organism.rs:267,273`); Dirichlet clamp for the toy
  (`ep_toy.py:138`).

---

## §4 THE THREE QUESTIONS — each frozen both-way, BEFORE any run

Verdicts fire against the **held-out stream** (temporal generalization, §6), 3+ seeds, with the frozen
decision rule applied verbatim to the seed means and required **stable across leave-one-out** (the
EP-vehicle idiom, `EP_VEHICLE_VERDICT:12`). Absolute margins are pinned here and committed with the
rig; a smoke run may only *widen* a margin toward more-conservative, never narrow one.

### Q1 — TEMPORAL-CREDIT (the crux)

**Does rolling-EP assign credit ACROSS TIME?** Concretely: on a stream whose correct continuation at
some positions depends on a token emitted several steps back (a planted long-range dependency, §7),
can the slow stream-averaged K-flow learn that dependency, which a WITHIN-SETTLE-ONLY EP update — one
that carries no state and accumulates no cross-time K — provably cannot?

Let `A_roll`, `A_within`, `A_shuf` be held-out next-token accuracies of rolling-EP, within-settle-only
EP (§5a), and shuffled-time rolling-EP (§5b); `A_carry` the θ-carry-on / cross-time-K-off arm (§5e);
`A_bptt` the BPTT ceiling (§5c). `MARGIN_T = 0.05` (held-out accuracy, and required `> 3·sem`).

| token | frozen condition |
|---|---|
| **ROLLING-EP-LEARNS-TIME** | `A_roll − A_within ≥ MARGIN_T` **AND** `A_roll − A_shuf ≥ MARGIN_T` (the advantage is destroyed by shuffling time — it is genuinely temporal), leave-one-out stable |
| **TEMPORAL-CREDIT-FAILS** | `|A_roll − A_within| < MARGIN_T` (rolling ties within-settle-only — the carry-localized deficit bites; EP cannot cross time without BPTT), OR `A_roll` beats `A_within` but `A_roll − A_shuf < MARGIN_T` (the "advantage" is not temporal) |
| **UNRESOLVED** | the run does not separate the arms decisively (e.g. the vehicle is below the informativeness gate `A_bptt < 0.35` above chance, or seeds disagree under leave-one-out) — a null on the instrument, not on the hypothesis |

*Mechanistic decomposition (sub-read — fires ONLY on a ROLLING-EP-LEARNS-TIME; it SPLITS a win, it
never creates or overturns one).* The within-settle-only baseline (§5a) kills BOTH temporal carriers
at once — settled-state persistence `θ*` AND stream-accumulated cross-time K — so a bare
ROLLING-EP-LEARNS-TIME cannot say WHICH carrier earned the credit. The θ-carry-on / cross-time-K-off
arm `A_carry` (§5e) keeps the state carrier and kills only the stream-averaged K, isolating the two:

| sub-read | frozen condition |
|---|---|
| **CREDIT-RIDES-STREAM-K** | `A_roll − A_carry ≥ MARGIN_T` — full rolling-EP beats carry-on/K-off: the gain rides the STREAM-AVERAGED CROSS-TIME K (the specific novelty over per-block EP, §8 pt 2), not mere state-persistence |
| **CREDIT-IS-STATE-PERSISTENCE** | `A_roll − A_carry < MARGIN_T` — carry-on/K-off already captures the win: the credit is the physical persistence of the settled state (which basin the carry sits in), NOT the stream-averaged K accumulation (corroborated by `A_carry − A_within`, carry-on's own lift over the both-carriers-off baseline) |

The sub-read is descriptive, not gating: whichever way it falls, the primary Q1 token stands
unchanged. It exists so a WIN names its own mechanism instead of being read as "the K did it" by
default; the two conditions partition the `A_roll − A_carry` axis exhaustively and both-way.

*Honest scope of a ROLLING-EP-LEARNS-TIME.* The bridge test showed the *smooth* cross-block gradient
is exponentially negligible (‖Φ‖≈1e-5) and the real carry memory is a **discrete basin flip** (a
π₀-like attractor-selection quantity, not a smooth π₁ holonomy;
`EP_GAP_LEDGER_2026-07-03.md:157-171`). So a WIN here means the credit flows through the **physical
persistence of the settled state** (which basin the carry sits in) plus K accumulation — NOT
backprop-through-time. The rig should therefore expect to learn *categorical / basin-selection*
long-range dependencies before *smooth-integration* ones; this is stated so the token is not
over-read.

### Q2 — GENERATION (the first time the substrate SAYS something)

**Does the trained substrate GENERATE?** After training, run the loop FREE (no teacher forcing, §6):
seed with a prompt, then at each step commit the substrate's own readout as the next clamp and
re-settle. A free roll DIVERGES from any fixed true continuation, so "next-token accuracy against a
gold string" is ill-defined once the roll leaves the true prefix. **Score the roll against the
GRAMMAR, not a frozen gold string:** `S_roll` = the **constraint-satisfaction rate** — at each
constraint-bearing position, does the emitted token satisfy the grammar's agreement constraint GIVEN
THE ROLL'S OWN HISTORY (the agreement feature the roll itself emitted upstream), scored
self-consistently on the roll's own trajectory, never against a fixed gold continuation. The baseline
`A_uni` is the frequency-matched strawman's constraint-satisfaction rate (a roll that samples the
marginal satisfies the agreement constraint only at chance). `MARGIN_G = 0.05`. `H_collapse =
0.05·H_unigram` is FROZEN before any run (`H_unigram` = the unigram/marginal entropy of the grammar's
token distribution; the collapse floor shares the `0.05` margin idiom).

| token | frozen condition |
|---|---|
| **GENERATES** | free-roll constraint-satisfaction `S_roll ≥ A_uni + MARGIN_G`, leave-one-out stable — the substrate produces next tokens that honor the grammar from its own state above chance: it says something coherent |
| **NO-BETTER-THAN-BASELINE** | `S_roll < A_uni + MARGIN_G` (on a non-collapsed roll — see precedence) — the trained state carries no generative signal beyond the marginal |
| **DEGENERATE-COLLAPSE** | emitted-token entropy `< H_collapse` (`= 0.05·H_unigram`, frozen before any run) — every committed token snaps to (near-)one token: the clustering/collapse failure mode, the free roll synchronizes to a Dirac mass (`GENERATION_AS_ROLLING_RELAXATION §3` pt 2; `CAPACITY_GENERATION_MATH §B.3` COLLAPSE). A distinct, named outcome, NOT swept into NO-BETTER-THAN-BASELINE |

*Q2 verdict precedence (frozen).* Evaluate the collapse guard FIRST: if emitted-token entropy `<
H_collapse` (`= 0.05·H_unigram`) the verdict is **DEGENERATE-COLLAPSE** and the
constraint-satisfaction-vs-baseline comparison is NOT evaluated. Only on a non-collapsed roll
(entropy `≥ H_collapse`) do GENERATES / NO-BETTER-THAN-BASELINE apply. This ordering guarantees a
collapsed roll — which can itself score at or below baseline — is caught as collapse and never
mislabeled NO-BETTER-THAN-BASELINE.

### Q3 — READOUT (is the readout the bottleneck?)

**Does an EMERGENT-FROM-SETTLE readout beat a BOLTED-ON MLP head at matched capacity?** The emergent
readout: the next token is a **coordinate of the relaxed state** — `t̂ = decode(θ*_s)` for a
designated free slot `s` (the commit step of `CAPACITY_GENERATION_MATH §B.1`), carrying no parameters
of its own beyond the fixed codebook. The bolted-on readout: a small MLP head reading `θ*` at
**matched parameter/capacity budget** (the head gets whatever DOF the emergent codebook implicitly
uses; matched-DOF asserted numerically, the `growth_differentiation.py` matched-budget idiom). Same
trained substrate, same settles; only the readout differs. `MARGIN_R = 0.05`.

| token | frozen condition |
|---|---|
| **EMERGENT-WINS** | emergent held-out accuracy `≥ MLP + MARGIN_R` — the settle already contains the answer; a learned head is not needed and does not help |
| **MLP-TIES** | `|emergent − MLP| < MARGIN_R` — the readout is not the bottleneck at this scale; the settle exposes the answer as readily to a coordinate as to a head |
| **BOTH-FAIL** | both `< A_uni + MARGIN_G` — neither readout extracts a next token above baseline: the bottleneck is UPSTREAM of the readout (the settle does not carry the prediction), which redirects effort off the readout and onto the substrate/learning |

---

## §5 CONTROLS — decisive, each isolating one confound

- **(a) WITHIN-SETTLE-ONLY EP — isolates temporal credit.** Identical rig, but the state does NOT
  carry (`θ` reset to a fixed init each step) AND K accumulates NO cross-step term — each step is an
  independent fixed-clamp EP update on that step's one-token loss. This ablates every carrier of the
  past. If the planted dependency requires token `k−Δ`, within-settle-only *provably cannot* solve it
  (the past is gone by step `k`). It is the exact analog of the EP-vehicle's carry-reset ablation
  (`EP_VEHICLE_VERDICT:59-66`), here made the *baseline* Q1 compares against. Rolling-EP beating it
  (and beating shuffle) is the whole content of ROLLING-EP-LEARNS-TIME.
- **(b) SHUFFLED-TIME — the signal must be temporal.** Same tokens, same marginal statistics, but the
  stream order is permuted to destroy the sequential dependency (the long-range agreement is broken;
  the token multiset is preserved). Rolling-EP **must LOSE its advantage** here
  (`A_roll − A_shuf < MARGIN_T`), or the apparent temporal credit is a non-temporal artifact
  (frequency capture, position leakage). This is the matched-magnitude sign-scramble control of
  `ep_toy.py:356-379` (`g ← |g|·random_sign`) lifted to the time axis.
- **(c) BPTT CEILING — the honest yardstick.** Exact backprop-through-time on the *same* substrate,
  same settles, same readout — the oracle that gets both within-settle and cross-time credit. Rolling-EP
  should **APPROACH** it; the residual `A_bptt − A_roll` is the honestly-quantified carry-localized
  deficit (the EP-vehicle's 0.083, `EP_VEHICLE_VERDICT:64`), reported as a NUMBER, not a failure.
  Doubles as the informativeness gate: `A_bptt` must clear chance by the frozen margin (Gate V,
  `EP_VEHICLE_VERDICT:27`) or Q1 is UNRESOLVED (the vehicle, not the rule, is uninformative).
- **(d) CONTRACTION / STABILITY GUARD — the stream must not diverge or collapse.** The stream is
  monitored against `CAPACITY_GENERATION_MATH §B.3`: on the compact torus divergence-to-infinity is
  impossible (harmonic extension has operator norm ≤ 1), so the real failure modes are **COLLAPSE**
  (`λ_min(L_FF)` too large → the free field snaps to the clamp mean → repeated token) and **NO-GRIP**
  (`λ_min→0`/ungrounded → committed token independent of context). The edge is held by the A9′ noise
  homeostat (`ATTRACTOR_2PI_PREREG:59`, CARRIED; that the loop actually converges to the `2/π` edge is
  OPEN L2). **RUNAWAY** and **COLLAPSE** are real tokens the stream can return, not artifacts swept
  away: a Q1/Q2 result on a diverged or collapsed stream is VOID, not a verdict. (This reuses the
  N-homeostat stable/runaway/collapse idiom of `GROWTH_DERIVATIONS §1.3` /
  `growth_differentiation.py` RUNAWAY.)
- **(e) θ-CARRY-ON / CROSS-TIME-K-OFF — decomposes the crux (state-persistence vs stream-K).** The
  THIRD ablation, sitting BETWEEN full rolling-EP and within-settle-only (a): the settled state `θ*`
  DOES persist across steps (carry ON — the basin the past selected rides forward), but `K` is NOT
  stream-accumulated (per-step / within-block K only — no slow cross-time descent of the
  stream-averaged `F̄`). Where (a) kills BOTH temporal carriers at once (θ-persistence AND cross-time
  K), (e) kills exactly ONE — the stream-averaged cross-time K, the specific novelty this rig isolates
  over per-block EP (§8 pt 2) — and keeps the state carrier. So a ROLLING-EP-LEARNS-TIME win can be
  MECHANISTICALLY DECOMPOSED (the Q1 sub-read): credit that already survives into `A_carry` is mere
  state-persistence; credit that needs full rolling-EP over `A_carry` rides the stream-averaged K.
  This arm adds NO primary Q1 token and weakens none — it only splits a win.

---

## §6 SCORING + ANTI-SMUGGLING + METRIC PRE-CERTIFICATION

**Scoring — temporal generalization, not stream-fit.** Every verdict is scored on **held-out stream
positions** the K-flow never nudged against (a disjoint slice of the same grammar, or held-out
sequences) — next-token prediction on unseen positions, NOT training-stream fit. Fitting the training
stream is the smuggle this rules out (the `growth_differentiation.py §3` HELD-OUT discipline: score
median-held, never train-pair).

**Anti-smuggling guards (all frozen):**
1. **The readout may not peek ahead.** `readout(θ*)` at step `k` sees only the settled state produced
   by tokens `≤ k`; it has no access to `t_{k+1}` or any future site. The causal clamp order enforces
   this (future tokens have not arrived — the Gap-1(b) non-leak construction,
   `EP_GAP_LEDGER:228-240`).
2. **The slow-K nudge uses only the OBSERVED next token.** The loss `L` at step `k` is computed
   against `t_{k+1}` as it actually occurred; the nudge tilt is `u ↦ u − λL` with that observed target
   (`FiniteTempEP.lean:34`). No oracle continuation, no future leakage into the gradient.
   Teacher-forcing is honest **for learning** (you are allowed to know the training target).
3. **Generation (Q2) must run FREE, scored against the GRAMMAR.** At generation/scoring time for Q2
   there is **no teacher forcing**: the substrate commits its OWN readout as the next clamp and must
   survive its own mistakes. A Q2 GENERATES scored under teacher forcing is void — the distinction
   between "predicts the next token given the true prefix" (Q1, teacher-forced, honest) and "generates
   a continuation from its own state" (Q2, free) is load-bearing and must not be blurred. Because the
   free roll diverges from any fixed true continuation, Q2 is scored by CONSTRAINT-SATISFACTION
   `S_roll` — does each emitted token satisfy the grammar's agreement constraint given the roll's OWN
   emitted history (§4 Q2) — never exact-match to a frozen gold string. And COLLAPSE is checked FIRST:
   emitted-token entropy `< H_collapse` (`= 0.05·H_unigram`, frozen pre-run) returns
   DEGENERATE-COLLAPSE before the `S_roll`-vs-`A_uni` comparison, so a collapsed roll is never
   mislabeled NO-BETTER-THAN-BASELINE.
4. **Symmetric ±β nudging + certified settling depth** are mandatory (GAP-4 hard constraints,
   `EP_GAP_LEDGER:96-106`); each EP measurement gated on the runtime coherence certificate (GAP-3
   E1). One-sided nudging at truncated settling is forbidden (destroyed, cos 0.006).

**Metric pre-certification (the antidote to the AMBIGUOUS-shape trap, `CAPACITY_GENERATION_MATH
§A.5.3`, §C).** BEFORE the verdict run, the scoring pipeline must pass a two-sided positive control on
synthetic data with a KNOWN answer:
- **Planted-dependency positive control.** A stream with a *hard-coded* long-range dependency
  (deterministic agreement across a fixed distractor gap) MUST be detected: the metric must score
  ROLLING-EP-LEARNS-TIME-eligible when the dependency is really there and really learnable. If the
  metric cannot see a planted dependency, it cannot be trusted to report a real one.
- **i.i.d.-null negative control.** A stream with NO temporal dependency (tokens i.i.d. from the
  marginal) MUST score at baseline — rolling-EP `≈` within-settle-only `≈` unigram. If the metric
  reports temporal credit on an i.i.d. null, it is manufacturing signal and the rig is disqualified
  until fixed.

Both controls are run and logged as a GATE; the verdict run is refused until they pass (the
`flash_routing.py:531` / `growth_differentiation.py` `prereg_committed()` house idiom — the verdict is
GATED and this agent does not fire it).

---

## §7 THE VEHICLE — toy-scale FIRST, honestly

**Scale, stated plainly.** The first rig is **toy-scale**: a small synthetic grammar on ~20–100
oscillators (the `ep_toy.py` / `ep_vehicle.py` regime, `ep_toy.py:50-51`, N=20; the EP-vehicle P=468),
numpy-only, no engine. This is NOT language scale and NOT the engine; it is the clean, confound-free
half where the mechanism can be isolated.

**The task — a planted long-range dependency.** A small synthetic grammar with a KNOWN long-range
dependency: **agreement across distractors** (e.g. a "subject" token near the start fixes an agreement
feature that a "verb" token several positions later must match, with filler/distractor tokens in
between carrying no information about the agreement). This is the minimal task that (i) within-settle-only
EP provably cannot solve (the subject is gone from a reset state by the time the verb must be
predicted), (ii) shuffling time destroys (the agreement pair is broken), and (iii) has an exact,
plantable, controllable dependency length for the metric pre-cert. The dependency gap is a swept
parameter; the honest expectation from `CAPACITY_GENERATION_MATH §B.4` is that learnability fades with
gap as the working-memory Green's function decays (power-law at the edge, exponential off it) — the
gap-sweep is itself a measurement of the physical working-memory length.

**Language-scale is a LATER gate.** Language-scale rolling-EP is **V14 Phase-1** (the engine port,
`EP_ENGINE_PORT_SPEC_2026-07-05.md`, already GATED on the carry question, `STATE.md:121`, Next #7).
This prereg does NOT authorize it. A toy verdict here — in either direction — is the gate that decides
whether language-scale is worth the effort: a TEMPORAL-CREDIT-FAILS at toy scale would say the physical
state-carry does not deliver temporal credit even where it is isolatable and the engine port should NOT
proceed as a naive bet (`EP_VEHICLE_VERDICT:106-108`); a ROLLING-EP-LEARNS-TIME would earn the scale-up.

---

## §8 THE PRIOR AND WHY Q1 IS STILL OPEN (honest)

The EP-vehicle verdict (§2) is the strongest prior and it leans **against** ROLLING-EP-LEARNS-TIME:
on a recurrent streaming vehicle, EP underperformed BPTT with a carry-localized deficit, and EP even
improved when the carry was ablated. Read naively, that predicts TEMPORAL-CREDIT-FAILS. Three honest
reasons the token is nonetheless frozen both ways and worth running:

1. **The EP-vehicle's grammar did not REQUIRE the carry.** Its carry was a burden EP paid without a
   commensurate reward (hence carry-reset *helped* EP). This rig plants a dependency the carry is
   **necessary** for — so a within-settle-only baseline is at floor, and any carry-borne signal shows
   up as a *gain over floor*, not a *loss against an oracle*. Different question, different sign
   structure.
2. **The two-timescale stream-averaged K is a distinct object from per-block EP.** The EP-vehicle ran
   per-block EP updates; this rig isolates the SLOW K descending the *stream-averaged* `F̄` (Theorem A,
   `ADIABATIC_SPEEDLIMIT §1.5`), whose descent-in-expectation is PROVEN-PAPER even though the a.s.
   convergence is only stated. Whether that stream-averaging plus the physical carry captures credit
   the per-block estimator missed is untested.
3. **The credit route is discrete, and discrete credit is not what BPTT-vs-EP measured.** The bridge
   test located the real carry memory in a discrete basin flip, not a smooth gradient
   (`EP_GAP_LEDGER:157-171`). EP's known deficit is in the *smooth* cross-block gradient (which is
   exponentially negligible anyway); the physical state-carry may deliver *basin-selection* credit that
   the smooth-gradient comparison never probed. If ROLLING-EP-LEARNS-TIME fires, this is why — and if
   it fails, the honest conclusion is that even discrete carry credit does not survive EP's local
   estimator, sharpening the frontier further.

The rig is built to report whichever of these the data supports, with the frozen tokens applied
verbatim.

---

## §9 HONEST TIERS — what is proven, carried, and being tested

**PROVEN-KERNEL (leaned on directly).** `finiteTempEP` / `gibbsTilt_hasDerivAt` /
`gibbsLossGrad_hasDerivAt` (`FiniteTempEP.lean:103,150,206`) — the per-settle EP gradient is exact.
`restrictedEnergy_hasGradientAt`, `kuramoto_binding_omegaLimit_subset_critical`
(`BindingRelaxation.lean:90,164`) — the settle IS the binding atom. `kuramoto_clamped_hessian_posdef`,
`kuramoto_coherent_critical_strict` (`GroundedLaplacian.lean:349,377`) — the single-settle contraction.
`kuramoto_converges_to_PLMs` (`KuramotoFlowGlobal.lean:338`) — convergence to the critical set. The
growth ops (`Growth.lean`) — the continual-capacity partner.

**PROVEN-PAPER / DERIVED (carried into the design).** Theorem A(i) per-step descent-in-expectation
(`ADIABATIC_SPEEDLIMIT §1.5`); the GAP-4 bounds (`EP_BOUNDS`); the stream-stability edge condition and
the working-memory Green's-function decay law (`CAPACITY_GENERATION_MATH §B`, DERIVED on the kernel PD
node).

**MEASURED (the priors).** The EP-vehicle BRANCH-4 verdict (`EP_VEHICLE_VERDICT`, boundary-honest,
toy P=468); the `ep_toy` learning + matched-magnitude-control demonstration; the l0_clr −46% bp-off
PPL + readout regression (`l0_clr.rs:11-12`); the DEPTH-NEUTRAL retention verdict
(`CAPACITY_GENERATION_MATH §A.5`, boundary-grade, shapes AMBIGUOUS).

**OPEN (named, unearned — and honest about it).**
- **T4, the two-timescale adiabatic theorem** — a.s. convergence is THEOREM-STATED + PROOF-SKETCH; the
  controlled-Markov-noise SA anchor (Karmakar–Bhatnagar 2018) is cited-as-supplied, not re-verified,
  not re-derived. **This rig tests the mechanism before the theorem.**
- **E1 reachability** — the settle is a strict min but the dynamics is not proven to reach it
  (`GroundedLaplacian.lean:376` docstring); gated at runtime, not assumed.
- **The edge is an attractor** — OPEN L2; `2/π` stays IMPORTED (`ITEM4_RIGOROUS_STATUS §V-JUMP`).
- **B4 routing power** — whether rolling relaxation has the content-routing power a transformer's
  per-layer QK recomputation has is the deepest unearned risk (`GENERATION §4`; `CAPACITY §B.5`).
- **Generation⟷binding unification** — `CONJECTURE-ours` (`GENERATION_AS_ROLLING_RELAXATION §5`); the
  six break points B1–B6 stand; this rig loosens none of them.
- **Q1/Q2/Q3 themselves** — HYPOTHESIS. That is what the rig is for.

---

## §10 DISCIPLINE LEDGER

No lake, no Lean edit, no kernel node touched — kernel stays **137 nodes** (`generated/registry.yaml:4`,
HEAD `bacf75a`), gate untouched. No rig code, no run, no heavy compute, no git commit — the orchestrator
reviews and commits; `foundation/` is a nested repo (no `git add` from the parent). This is a
**pre-registration**: the three both-way tokens, the five controls, the scoring rule, the anti-smuggling
guards, and the metric pre-cert are FROZEN here, BEFORE any run, so the verdict is fixed blind and
adversarial verification substitutes for human blind-approval (`STATE.md:139-141`, the keystone-work =
pre-registration discipline). Every `file:line` cited was opened this session; the one external anchor
is cited as supplied by the task and flagged not-re-verified; nothing is attributed to a source not on
disk (INTEGRITY SCAR honored). Honest tiers throughout; the EP-vehicle prior is reported at full
strength, not softened.

*Nothing above is claimed proven or measured beyond the named kernel nodes, the carried paper-level
results, and the fired priors (EP-vehicle BRANCH-4, ep_toy, l0_clr −46%, DEPTH-NEUTRAL). The
generation⟷binding unification is CONJECTURE-ours; T4 is OPEN; the edge is assumed; `2/π` IMPORTED;
B1–B6 stand. This is the FIRST rig that asks the substrate to learn to say the next word — it authorizes
the DESIGN only, no code, no run, no lake, no commit.*

---

## §A AMENDMENT (2026-07-09) — INFORMATIVENESS DIAGNOSIS → VEHICLE-INFEASIBLE-AT-TOY-SCALE

**Legality (verdict has NEVER scored).** The verdict grid has never been fired (the gate refuses
`--run` without `--confirm-verdict` AND a committed prereg; no `rolling_ep_results.json` exists). No
frozen token, margin, control, or the informativeness gate is changed by this amendment. This is a
DISCLOSED amendment to a never-scored prereg, made before any verdict run — the pre-registration
remains intact. Evidence is reproducible from `experiments/ep_kuramoto/rolling_ep_diagnose.py`
(read-only on the frozen rig; it never touches the verdict path). Numbers below are 2–3-seed means
at the primary gap (Δ=2, gap=1) on the verdict config unless stated; the exact-gradient (BPTT)
ceiling is finite-difference-verified to 9.5e-9 and is trusted as the honest ceiling.

**THE BLOCK (builder-disclosed, verified honest).** On the toy vehicle the exact-gradient BPTT
ceiling caps at ~0.5–0.7 under the EMERGENT readout and does NOT clear the informativeness gate
(`A_bptt − chance ≥ 0.35`, i.e. `A_bptt ≥ 0.85` at A=2; `rolling_ep.py:671`). If even exact
backprop-through-time cannot learn the planted dependency through Q1's readout, then rolling-EP vs
its ablations is a comparison of NOISE and Q1 would freeze UNRESOLVED — a token about the instrument,
not about temporal credit. This amendment root-causes that block.

**DIAGNOSIS — the four hypotheses separated (numbers, not guesses).**

| axis | probe | result | verdict |
|---|---|---|---|
| **(a) readout decode** | emergent nearest-codeword vs a fitted linear head on the SAME BPTT-settled states | emergent **0.48–0.72** (best combined, unstable 0.52–0.98) vs head **0.75–0.98**; a learned class-template (circular mean) decode also sits **~chance (0.42–0.65)** | **THE BOTTLENECK** — the class signal is site-DISCRIMINATIVE; no equal-weight parameter-free decode reads it |
| **(b) substrate capacity** | N_R 6→12→24, N_H 16→32→64 | emergent flat **0.45–0.54**; head rises to **0.98** (N_R=12) | substrate CARRIES the signal; free-settle R is only weakly controllable → emergent flat |
| **(c) optimization** | bptt_epochs 40→300, bptt_lr 0.03→0.3, settle_iter 12→50 | emergent never clears **~0.72**; head climbs 0.75→0.89 (0.98 combined) | lifts the HEAD toward the gate, never the emergent decode |
| **(d) task difficulty** | gap 1/2/4, A 2→4 | head **0.71/0.51/0.51** across gap; A=4 drops both to ~0.33 | learned advantage gone by gap 2; working memory ≈ **1 step** |

**ROOT CAUSE — the planted dependency is solved by PASSIVE physical state-carry with ZERO learning.**
An UNTRAINED substrate (K = K0, random) + θ-carry + a fitted linear head already reads the gap=1
dependency **above chance**, and it is ENTIRELY the carry (with-carry ≫ chance; no-carry = chance):

| gap (Δ) | untrained K0 + CARRY | untrained K0 + NO-CARRY | chance |
|---|---|---|---|
| 1 (Δ2) | **0.708** | 0.475 | 0.500 |
| 2 (Δ3) | 0.592 | 0.408 | 0.500 |
| 3 (Δ4) | 0.600 | 0.508 | 0.500 |
| 4 (Δ5) | 0.533 | 0.575 | 0.500 |

Two facts follow, and together they are the trap: (i) at gap=1 an UNTRAINED substrate already reads
0.708 — **learning is NOT necessary** to score the planted dependency, passive physical carry alone
does it; (ii) the *learned* head's advantage over chance collapses by gap=2 (row (d): head
0.71→0.51→0.51 across gap 1/2/4) — **the substrate cannot hold a learnable dependency past ~1 step.**
So there is NO gap where learned K is both necessary (passive carry insufficient) AND sufficient
(substrate can hold it). The informativeness gate was meant to certify the vehicle can *learn* the
dependency; at toy scale `A_bptt` certifies passive-carry-**readability**, not learnability — the gate
cannot do its job here regardless of which readout is used.

**ROUTE ATTEMPTS (Route A preferred; both fail).**
- **Route A — strengthen the EMERGENT decode itself (parameter-free), keep Q3 a fair contest.**
  Tried: gauge-invariant decode (removing the free-settle's global-phase gauge), learned class-template,
  low-dimensional "commit-slot" geometry (N_R=1: **0.43**, unstable), and best combined optimization
  (lr=0.1 + settle=50 + epochs=150: emergent **0.717**, seeds 0.52–0.98, fails leave-one-out).
  **Every variant stays below 0.85.** The equal-weight nearest-codeword decode fundamentally cannot
  read a site-discriminative signal; BPTT cannot sculpt the free-settle R onto arbitrary codewords at
  the marginal-λ_min stable edge (§5d). **Route A is UNREACHABLE at toy scale.**
- **Route B — a fixed strong readout used across all arms; Q3 scored independently.** A fitted linear
  head *can* push `A_bptt` past 0.85, but only by reading passive carry, which is K-independent and NOT
  destroyed by the shuffled/within ablations (they ablate LEARNED credit, not free physical carry).
  **The decisive finding: gate-clearance and shuffled-collapse are ANTI-CORRELATED** — whatever
  strengthens the readout enough to clear the gate also lifts the shuffled arm (it reads more passive
  carry), so no config satisfies both:
  - **naive fixed head (identical, fit on correct data, all arms):** SHUFFLED **rises to 0.56–0.67**
    (base 0.667, N_R=12 0.558) → **VOIDS the Q1-neutrality shuffled-time check** (per §5b, if shuffled
    rises the task is solvable without temporal structure).
  - **honest per-arm head (steelman: within RESETS carry; shuffled's head fit on its OWN scrambled
    supervision):** at a **weak** readout (settle=12) shuffled COLLAPSES (**0.433**, neutral ✓) but
    `A_bptt` **MISSES** the gate (**0.775**); at a **strong** readout (settle=50, lr=0.1, ep=150)
    `A_bptt` **CLEARS** (**0.975**) but shuffled **RISES to 0.600** (voids neutrality) — and full
    (0.792) ≈ carry (0.667) so even the "win" is passive STATE-PERSISTENCE, not the slow K-flow.
    within is a true floor (0.475) throughout. A per-arm-adapted head is also NOT the "identical fixed
    readout" §4/Route B specifies. **No config clears the gate AND keeps shuffled at baseline.**

**WHY THIS IS STRUCTURAL (the sharpened Q3 thesis).** Q1 asks whether the slow K-FLOW assigns credit.
To isolate the K-flow, the readout must not itself be able to learn the task — otherwise the readout,
not the K-flow, does the learning. A fixed non-learnable readout that is immune to passive carry is
exactly the EMERGENT codeword decode (it only reads what K SHAPED onto the free settle) — and it is
too weak to clear the gate. Any readout strong enough to clear the gate is a fitted head that reads
free passive carry and thus cannot separate learned credit from physics. **An informative readout and
a K-flow-isolating readout are mutually exclusive on this vehicle.** This is the l0_clr / living-mind
"readout is the bottleneck" prior (§2 ENGINE PRECEDENT) sharpened from "the emergent decode is weak"
to "the two requirements are structurally incompatible at toy scale."

**WHICH READOUT Q1 USES + VERDICT.** Q1's readout is UNCHANGED — the EMERGENT codeword decode
(§4 Q3 emergent), the only readout that isolates the K-flow. Route B (a fixed head) is REJECTED for
Q1 because it reads passive carry and voids neutrality. Q3 remains its own separate matched-capacity
contest (emergent vs bolted-MLP on the full arm) and does NOT feed Q1. **No Q1-neutral vehicle clears
the informativeness gate at reachable toy scale → the frozen adjudicator's `Q1 = UNRESOLVED` (the
informativeness gate holding) is the CORRECT verdict, now root-caused rather than merely disclosed.**
Per §7 this is the honest toy-scale outcome: the engine-port scale-up (`EP_ENGINE_PORT_SPEC`) is NOT
earned as a naive bet; the readout, not the learning rule, is the wall — and the wall is the
substrate's inability to expose a learned prediction to a passive-carry-immune readout at this size.
The gate was NOT weakened and A_bptt's bar was NOT lowered; the vehicle remains able to return
TEMPORAL-CREDIT-FAILS/UNRESOLVED cleanly. Language-scale substrate + a passive-carry-immune emergent
readout (a commit-slot the K-flow must actively write) is the named frontier this null hands off.

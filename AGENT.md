# AGENT.md — Operating Protocol for the Coherence-First Foundation

> **Quick orientation (2026-12-05):** Start at [`AGENTS.md`](AGENTS.md) for the
> current 1-page repository map, live **3,022-node / 532-file** Lean 4 counts,
> zero-free-parameter substrate canon (`MotherPrimitive` + `Spine.clr` + `Coherence
> Capital` + Living Dynamic Vacuum; **Nov 2025 `CGAT` is RETIRED**), and all
> active research tracks (`Foundation/`, `experiments/lm_core/organism/`,
> `experiments/lattice_physics/`, indexed in [`experiments/README.md`](experiments/README.md)
> and [`docs/INDEX.md`](docs/INDEX.md)). This file (`AGENT.md`) remains the full
> governance handbook, Directive #0, errata catalogue (E1–E11), and control-plane
> discipline; note that §6's `189`-node ledger below is a preserved July 2026
> baseline snapshot (always check [`generated/registry.yaml`](generated/registry.yaml)
> for live counts).

*This is the full Foundation governance and scientific-method checklist. Read it
in full for authority, formal-registry, evidence-promotion, or control-plane
work. For one ordinary toy, engineering, or focused formal experiment, read the
routing block below and follow the shorter Research agent guide; consult the
relevant scientific controls here rather than loading every historical scar.*

> **Living Mind work has one doorway:** read [`LIVING_MIND.md`](LIVING_MIND.md)
> before searching, designing, or reporting. It routes each question to its
> authoritative machine source and to the all-ref discovery audit. A negative
> search of one checkout is not a Foundation-wide finding.

> **Ordinary experiments have a shorter doorway:** read
> [`experiments/lm_core/RESEARCH_AGENT_GUIDE.md`](experiments/lm_core/RESEARCH_AGENT_GUIDE.md)
> and use `researchctl`. Toy, engineering, and focused formal work do not require
> studying activation recovery, the legacy MCP broker, or authority-epoch design.
> Those are control-plane maintenance concerns, not experiment prerequisites.

> **→ Then read [`docs/HANDOFF_JUDGMENT_2026-07-06.md`](docs/HANDOFF_JUDGMENT_2026-07-06.md)** — the
> distilled *judgment* (recurring traps, synthesis insights, roadmap, how to work with Michael). The
> facts live in `git HEAD` + `generated/` + `program/`; that letter preserves judgment across contexts.

> **→ Then run `./foundationctl status` and `./foundationctl sessions`.** `STATE.md` is the compact
> scientific synthesis; `program/` is the machine-checked claim/work/architecture graph; chat sessions
> are never the only copy of a decision. Before writing, claim one packet and a non-overlapping path
> lease from a branch/worktree. Full protocol: [`program/README.md`](program/README.md).

---

## §0. THE PRIME DIRECTIVE — SYMMETRIC SELECTION BUDGET

**In any comparison, either BOTH arms get their hyperparameters / operating point swept on held-out
data, or NEITHER does.**

- Never let one arm tune on the score it is graded on.
- Never pin an arm at a constant imported from a different rig.
- State the **selection budget of every arm in the prereg, before the run** — how each arm's operating
  point was chosen, and on what data.

**Why this is Directive #0 (verified on disk today):**
- `experiments/ep_kuramoto/passive_kernel.py:1677` — `best_rho = max(n3_sweep, key … "J")`, then `:1678`
  `arms["N3"] = n3_sweep[best_rho]`. The competitor arm **selected its spectral radius by maximizing
  the score it was graded on** — no held-out selection. (ERRATA §E8 cites the print at `:1682`; the
  mechanism is `:1677–1682`.)
- `passive_kernel.py:477` — `K_CRIT = 0.90  # critical medium op-point (routing_check.py:83 K_CRIT)`.
  Our arm was **pinned at a constant calibrated for a different substrate** (routing_check's 2D-XY
  torus edge). **N0 was never at criticality.**
- The original `binding_by_relaxation.py` rig had only the joint/sequential arms and no random-medium
  null. The matched 2026-07-10 follow-up supplied that missing control and binding survived. Preserve
  both facts: the first vehicle was under-controlled; the repaired verdict is the clean organ positive.

**THE SYMMETRY (the finding that matters most): the same flaw manufactured the strongest positive AND
the strongest negative. The bias has no direction — it points wherever the asymmetry points.** We were
not fooling ourselves optimistically; we were fooling ourselves in whichever direction the controls
happened to be uneven. Both today's celebration and today's despair were premature.

**The falsifier RAN (2026-07-10):** both N0's medium coupling and N3's ρ were swept by symmetric
nested CV. The arms tied inside the frozen margin, so the old `PHYSICS-DECORATIVE` result is an
artifact-confirmed verdict, not evidence against structure. Binding then faced its missing random-medium
null and survived: the first clean organ-level positive. The control asymmetry remains Directive #0
because it manufactured both of the earlier opposite framings.

---

## §0.1 THE ANTI-PATTERN CATALOGUE — each with its canonical example and its detector

- **same-value / wrong-object** (bitten ≥9 times). *Example:* `2/π` bare-vs-renorm-jump; codim-2-vs-d−1;
  `K_CRIT` label imported from a different substrate. *Detector:* before importing ANY number/word, ask
  **which object** — bare/renorm · form/instance · static/dynamic · model-scope. Every catch went deeper.
- **smuggling** (a derived value hidden inside a hypothesis binder). *Example:* the NK-jump conditional —
  the guard is that **no hypothesis may contain `2/π` or `1/4`** (`Foundation.Rung0.nelson_kosterlitz_jump`,
  grep-asserted). *Detector:*
  grep the hypotheses of any conditional for the target value; if it's in the premises, the theorem is circular.
- **passing-by-refusing** (an agent changes the instrument until the gate passes). *Example:* the rolling-EP
  fix agent **declined** to force a pass and reported VEHICLE-INFEASIBLE instead (verdict path byte-identical
  `e9b33aa`→`043ad39`) — the *correct* behavior. *Detector:* any metric swap **after** a gate fires must be
  adjudicated by an agent that did NOT author the rig, and the abort log must be committed as evidence.
- **metric-shape error** (wrong functional form of the ruler). *Example:* the readout ceiling measured on
  cos-overlap (shape dilutes with depth) vs eigvec-recovery. *Detector:* validate the ruler on a **planted
  signal** the metric must DETECT and a **null** it must REJECT, before scoring.
- **metric SCALE-sensitivity** (the ruler's answer changes with system size). *Bitten FIVE times:*
  PPL-blindness · eigengap-closure · cos-overlap dilution · an **n=8 below-chance** artifact · a raw-Hungarian
  **+0.167 up-bias**. *Detector:* run the anti-PPL / anti-null pre-cert **at verdict scale**, and check the
  ruler's quantum (a `B−C=0.000` on a ruler quantized at 0.0625 is UNRESOLVED, not NULL — E1).
- **controls-not-certified-at-scale.** *Example:* a rig passed its own smoke while all three of its nulls
  were hobbled. *Detector:* certify the **controls** at verdict scale, not just the treatment.
- **STRAWMAN NULLS — adversarial SCORING is not adversarial CONTROLS.** *Example:* the first passive-kernel
  run passed two-sided pre-cert, EP gradcheck (1.7e-11), and a six-token self-test while **all three nulls
  were strawmen** (empty-medium reservoir); de-strawmanning FLIPPED the verdict (`3f4aedf`→`8ca17ed`).
  *Detector:* for every favorable result, name the specific missing null and ask **"can this null BEAT me?"**
  If not, it is a strawman.
- **REFEREE THEATER.** *Example:* ~21 referee invocations, **100% PASS, ZERO fatal kills** — until re-prompted,
  after which referees killed two rigs in one day. *Fix (mandatory):* every referee prompt MUST carry
  **"a review that finds nothing is a FAILED review,"** and a referee that cannot return **FATAL** must be
  re-prompted until it can.
- **THE AESTHETIC-INFERENCE PRIOR.** Attractive interpretations in this program have repeatedly failed,
  narrowed, or turned out to name the wrong object. Eight canonical corrections:
  1. criticality-is-beautiful → use one imported operating point — **unsupported**; the arm was never at
     criticality, and the evidence now requires a multiphase map rather than one universal point.
  2. 2/π-is-exact → name the helicity token "converges" — **down-tiered to CONSISTENT-WITH** (point estimate
     g_∞=0.504≈½, c_fit pinned at its −1 bound).
  3. bipartite-fixed-the-vortex → bipartite-fixes-routing — **refuted**; reciprocity is the axis, and a
     non-reciprocal K inside −∇H STILL cancels (`kuramotoGrad_eq_symPart`).
  4. δ-is-outside-EP — **refuted**; a Hermitian phase inside a cosine survives while a directed real coupling cancels.
  5. placement / dentate-gyrus buys something — **a quantization artifact** on a ruler quantized at 0.0625.
  6. the-settle-organizes → **it contracts** — **refuted as stated**: that comparison mixed drive-space
     and phase-space; verdict-scale depth decode rose 0.116→0.575→0.752 and was still rising.
  7. W2-was-the-wrong-ruler — **refuted by a control already sitting in the frozen JSON**.
  8. criticality-is-the-wrong-op-point — **the arm was never at criticality** ("the gradient is not dead").

  **Treat beauty as evidence of nothing, and as a signal to go look for the missing null.**

---

## §0.2 REPORTABILITY GATE

**A positive result is not reportable until its strongest null has been named IN THE PREREG and RUN.**
No exceptions. "The rig passed" is not a result; "the rig beat the null that could have beaten it" is.

---

## §1. The state of the two theses (read before touching anything)

**These two claims have been borrowing each other's credibility. Separate them. Evidence for one is not
evidence for the other.**

**(i) "The finite-T two-phase contrast can supply a local learning identity." — PROVEN FORMAL CORE,
RUNTIME OPEN.** `finiteTempEP` (`FiniteTempEP.lean:206`) is exact for any Fintype/energy/β: **IF the
settled state is Gibbs, THEN the contrast IS the exact loss gradient.** CLR is a proven gradient flow
(`CLR.lean:36`). EP's K-face is LT-21's score identity with TASK COST in place of I_H
(`FiniteTempEP.lean:28`) — one identity, two objectives. Gradcheck 1.7e-11. This does **not** prove
finite-depth engine parity, physical settling accuracy, scheduler isolation, or continual learning.
**Caveat you must not drop:** T=0 EP is **Scellier–Bengio's envelope-theorem form**, carried not proven
here (`FiniteTempEP.lean:48`) — **EP IS NOT OURS**; ours is the certified **finite-T** statement.
*Untouched by everything below.*

**(ii) "Coupled oscillators supply a causally useful body for a mind." — FRONTIER.** The stronger
one-operating-point/criticality doctrine is retired. The program has one clean organ-level positive
(binding survives a random-medium null), many negative/VOID routing and vehicle tokens, and no causal
demonstration of a complete continually learning mind. Do not let one organ borrow the status of the whole.

**(iii) The physics-of-nature sector (α / BKT / gravity)** is a claim about a lattice as a model of
**NATURE** and is **untouched** by any claim about minds. Do **not** conflate the three.

**THE HONEST SCOREBOARD (verify by grep):** 9 routing negatives · DOOR-STAYS-CLOSED · DEPTH-NEUTRAL +
DEPTH-IRRELEVANT-TO-ROUTING · multiband UNRESOLVED-BOTH-AT-FLOOR + TRIVIAL-COPY · GROWTH-HELPS(coarse) /
PLACEMENT-UNRESOLVED · READOUT-LEARNED-LINEAR-CEILING · two rolling/ear-mouth vehicle infeasibilities ·
W2-STANDS · passive-kernel **ARMS-TIE / old negative artifact confirmed** · binding
**BINDING-SURVIVES-RESERVOIR (first clean positive)**.
The one end-to-end positive (**−46% PPL, backprop-off**) is a **Python prototype**
(`lattice_engine/src/l0_clr.rs:11–12`, in the PARENT engine repo — not foundation/); the Rust port
**"plateaus at F1 ≈ 0.025 because the entire frozen-branch CLR pathway was absent"** (`:16–17`) —
**never replicated in the engine.**

**CURRENT N2/ARCHITECTURE LEDGER:** the chain vehicle is formally VOID; the short-cycle amendment is
retired; the C9 theory packet is a quarantined scout. Living Mind V3 is a synthesis-only declaration
at version `3.5.1-scout-profile-semantic-seal`, with 18 organs, 77 interfaces, 10 gaps, and 54 open/0
closed rungs. The capability-profile audit first returned FATAL on shape-only bindings; a canonical
32-binding semantic seal later received static PASS. Its five profile orphan counts are `9/7/0/7/9`,
but this proves no controller trace, finite budget, capability or autonomy. No complete mind,
continual-language, or agency verdict exists.

**CURRENT SEMANTIC EAR/MOUTH LEDGER:** preserve the whole failed-design chain. v1 is immutable FATAL
(F1-F8); v1.1 is immutable FATAL (remaining F1-F6); v1.2 is immutable FATAL (missing planted bytes,
non-executable gradient ruler, incomplete settle census, undefined I/O/timing boundary, ambiguous
loss/ties, and a false token). Exact v1.3 preregistration and canonical fixture bytes received a fresh
PASS. Its later 14/14 machinery rig received a built-rig FATAL because production geometry ignored
frozen weights and checkpoint accounting omitted canonical JSON; attempted repair then exposed an exact
weighted-sum versus `np.mean` contradiction, so v1.3 was not patched in place. Narrow v1.4 preserved all
thresholds/seeds/arms/budgets, received a fresh prereg PASS and atomic freeze, then exact source commit
`0651e0366fd949aacff3c0ed13d05ad357a857b1` passed F1/F2 audits, 14/14 machinery checks, 132/132
mutations, independent adjudication, and a fresh hostile built-rig review. The packet is
`ready_to_fire`; all scientific gates/tokens remain null and no calibration, training, verdict, organ
token, or rung closure exists. Even a later joint v1.4 verdict PASS is scoped to one finite synthetic
one-step episode: three simultaneous symbols, two objects, and one externally requested action. It says
nothing by itself about natural language, sequence memory, continual learning, thought, agency, or a mind.
The code-reviewed future closure contracts for `EAR-2`, `SEPARATION-2`, and `MOUTH-3` are permissions,
not closures: each requires its own exact positive organ token inside the committed shared result plus a
distinct claim-bound receipt. A negative or partial composite cannot drag any positive rung closed.

**THE CENTRAL FINDING — ASYMMETRIC OPTIMIZATION OF CONTROLS ("who gets swept").** See §0. Its frozen
follow-ups are now inherited facts: passive-kernel arms tie at matched selection budget; binding survives
the reservoir null; and "the gradient is dead" remains rejected. These repair the two old labels without
establishing the larger coherence-first thesis.

**THE SECOND STRUCTURAL FACT.** `K_BKT = 2/π` remains the **only `kind: assumed` node in all 189**.
`CLR.lean` proves repulsion only on the named `c=1` certificate slice; the later reconciliation shows the
renormalized `c*≈0.607` bonds can pin at 2/π. Never collapse bare coupling, renormalized jump, memory edge,
and task-optimal operating point into one object: the symmetric falsifier killed bare-2/π as the optimum
for its computation task while the renormalized-jump memory reading remains only CONSISTENT-WITH.

---

## §2. The mission (why this repo exists)

**Rigorous re-DERIVATION that CLOSES gaps — not mere consolidation.** Restart the program with enough
rigor that the full chain from the primitives (an **oscillator** carrying phase + amplitude, and a
**coupling**) actually exists. The honest migration of the parent corpus (~189 LT theorems + a vast
unnumbered hinterland) is the **method, not the ceiling**: it exposes unforgeably which links are real
and which are broken — the precondition for *closing* the broken ones. A claim enters `foundation/` only
when re-verified at its mode and migrated at its **honest** status (usually a downgrade from the source
paper). The ledger is the backlog; you empty it by migrating bottom-up. Where a `frontier` node has a
genuine gap (z=4 emergence, K_BKT pinning), the job is to **close it by derivation**, not to leave it
labelled. The label is the honest name for unfinished work — never permission to stop.

**Four modes:** Lean where provable (goal: as much Lean as possible) · standalone numeric/empirical
`cert` where numeric · honest `IMPORTED / REFUTED / FRONTIER` label where neither.

---

## §3. Load order (every session)

Authoritative sources, in order. **When prose and the compiler disagree, the compiler wins.**

1. Run **`./foundationctl check --strict`**, `status`, and `sessions`; inspect exact `git HEAD`.
   Final integration review must use the fused detached transaction in
   [`docs/REVIEW_GATE_PROTOCOL.md`](docs/REVIEW_GATE_PROTOCOL.md). Never rerun
   `ci/check.sh` by hand until it turns green: one review id and candidate get
   one expensive certification attempt.
2. Read **`generated/registry.yaml`**, `generated/program_status.md`, and the assigned packet/claims.
   These are the compiled proof ledger and machine-checked work graph.
3. For Living Mind work, read **`LIVING_MIND.md`** and follow its authority
   order. Read **`STATE.md`** only as dated synthesis, never as authority over
   machine records.
4. **`docs/COHERENCE_FIRST_FOUNDATION.md`** — the axiomatic spine (two primitives, the substrate axioms,
   the one proven law, the constant-to-rung map, the epistemic ledger). If you read one theory file, this.
5. **`docs/METHODOLOGY.md`** — the core loop + the four validation modes. Read once.
6. **`ARCHITECTURE.md`** and **`SCAFFOLD_STATUS.md`** — repo rules and compiler-confirmed scaffold.
7. **The dated errata + reconciliation docs** — `docs/ERRATA_2026-07-09.md` (both parts, E1–E11),
   `docs/SWEEP_RECONCILIATION_2026-07-09.md`, `docs/ARC_REVIEW_2026-07-09.md`. **Inherit these; never repeat them.**
8. **Only then**, surface the specific prior work your task needs — from the index docs, not a blank grep:
   `docs/LT_MAP.md` (the 189-LT inventory + honest_status) · `docs/MIGRATION_STRATEGY.md` (the ordered
   Lean queue + next-10) · `docs/OPEN_DERIVATIONS.md` (the gap ledger: kind-A formalization vs kind-B physics).

**Navigating the parent corpus:** use `foundationctl record-import`; it resolves the canonical nested
repository even when a linked worktree lives elsewhere. Never hard-code `../`. Parent
`research_registry/theorem_registry.yaml` labels have drifted — trust `LT_MAP.md` honest status.
The dated journal is often the real story behind a polished paper. Surface on demand; do not pre-load it.

---

## §4. Surfacing prior work without loading everything

1. Start from the spine's ledger, not a blank search.
2. Fan out a read-only search over `journal/theory/`, `papers/`, `out/`. The dated journals record what
   was *actually found*, including walk-backs the papers omit — the dated trail usually beats the paper.
3. **Read the actual artifact, not a summary.** If a claim rests on a number, open the file that holds it.
4. Cross-check the polished claim against the saved data — papers here have stated "DERIVED / N-of-N
   converged" over data that is `converged:false`. The data directory is ground truth; the abstract is a claim.
5. When you spawn sub-agents, treat their output like a paper: **verify their file/number claims** — a
   sub-agent in this program cited result files that did not exist while reporting numbers from another file.

---

## §5. The discipline (non-negotiable — scar tissue, not theory)

**Verify before you assert:**
- **Before citing any file, confirm it exists** (`ls` / `test -f` / actually Read it). Never write a
  filename from memory. Broken repeatedly; each time the substance was roughly right — which is why it was dangerous.
- **Before attributing a claim to a source, read the source.** Synthesizing X from a paper + your
  expectation and presenting it as the source's words is fabrication even when X is true.
- **Before reporting a number, run the computation or open the file.** Reproduce; do not transcribe.
- **Check, don't remember.** A recalled fact about this program is a hypothesis to verify — even
  (especially) when it appears in a `<system-reminder>` memory block.

**INTEGRITY SCAR:** an instance once **fabricated file citations** in this repo (caught + reverted, ×3 in
one session). Only `ls` / `test -f` / loading caught it. **Never cite what you have not read.**

**Label with the honest taxonomy — never round a label up:** `PROVEN` (kernel-certified) · `EMPIRICAL`
(numerically validated — state the conditions) · `IMPORTED` (a value from established physics, not derived
here) · `REFUTED` (a finding — log it, don't bury it) · `FRONTIER` (honestly open). "Roughly right" is not "proven."

**Calibrate, don't oscillate.** Over-correction is also a failure mode. Before flipping PROVEN↔REFUTED,
confirm you measured **the same object** — same dynamics, same metric, same regime. Two documented traps:
Thermal-MC vs Kuramoto/PLM regime (K_bulk≈2.1 not 1.6 — a category error that happened here); `k_eq`
(diluted by dead bonds ≈0.8) vs `k_bulk` (the physical coupling ≈1.6).

**Known errata — do not reintroduce (inherit, never repeat):**
- `R₀(2/π) = 0.30320246`, **NOT** 0.2975/0.7 (stale literals survive in `research_registry/` + several
  `papers/current/lattice_theory/*.md` — re-grep before fixing any named file).
- `K_BKT = 2/π` is **IMPORTED** (Kosterlitz marginality), not a CLR output. α is "137.036 from one
  imported critical value + the forced skeleton," *not* "zero free parameters."
- "CLR self-tunes to 2/π as an autonomous attractor" is **REFUTED** (LT-214's `PROVED` tag is wrong).
- `K_bulk → 16/π²` is **EMPIRICAL-conditional**, not "DERIVED, 3/3 converged."
- **The 2026-07-09 down-tiers (ERRATA E1–E11):** GROWTH placement **UNRESOLVED** (quantization on a
  0.0625 ruler), not null; W3 = **RESOLVED-BY-CONCESSION + SCOPED-TO-TOY**, not "closed"; W2 = a GATING
  wall, not "the only wall"; the cancellation lemma reproduces ROUTING-FAILS and is **silent** on
  RESONANCE/GAUGE-FAILS (it does NOT "explain the nine"); helicity = **CONSISTENT-WITH-2/π**, not "converges";
  multiband Q1 = **UNRESOLVED-BOTH-AT-FLOOR**; "δ is outside EP" is **REFUTED**. The E8/E9 provisional
  labels are superseded by the 2026-07-10 frozen controls: passive-kernel **ARMS-TIE / artifact confirmed**;
  binding **BINDING-SURVIVES-RESERVOIR**.
- **A FALSE commit message is a scar too.** `74746eb` claimed margins "strictly WIDENED / everything else
  identical" while omitting that `GEN_GAP_TOL` was **LOOSENED 0.04→0.0625** — the constant that licensed
  "the gain generalizes." State verified-vs-claimed in every commit; report the constants that hurt your framing.

---

## §6. Kernel state + methodology verdict (verify against disk)

> **Historical snapshot note (2026-12-05):** The `189`-node breakdown below is
> preserved verbatim from the July 2026 reconciliation arc; live compiled status
> (currently **3,022 nodes** = 3,021 `proven` + 1 `.assumed` `K_BKT`, zero
> `sorry`, rung-clean) lives in [`generated/registry.yaml`](generated/registry.yaml).
> To regenerate views at 3,000+ nodes, run the compiled native binary
> `lake --no-cache exe gen_views` rather than interpreted `lake env lean --run`.

**KERNEL (July 2026 baseline):** **189 nodes**, `node_count: 189`, allowlist
`{propext, Classical.choice, Quot.sound}` (some nodes use a 2-axiom subset — legal), **no `sorry`**,
rung-clean. 188 `proven` + 1 `assumed` (= `K_BKT`). Lean build, GenViews, and strict graph checks are
green; only an exact clean `bash ci/check.sh` receipt covers the complete gate for later bytes.
- Files landed this arc: `Cancellation.lean` (`antisym_dsum_symm_zero` — graph-independent;
  `kuramotoGrad_eq_symPart`) · `BindingRelaxation.lean` (`binding_omegaLimit_subset_critical` **CONDITIONAL
  on the unproven `hflow`**; uniqueness **CONDITIONAL on a named convexity hypothesis, NEVER global**) ·
  `BindingContraction.lean` · `Growth.lean` (`localSpawnEnergy_ge` = consensus is GLOBAL argmin;
  `differentiation_separates` = 2-site minimal ONLY) · `Mouth.lean` (`mouth_bond_hasDerivAt` :81; EP-trainable
  readout :92) · `Zeeman.lean` (`zeemanEnergy_bddBelow` :78, `drivenEnergy_bddBelow` :107 — the phase-clamp
  ear is **EP-clean**) · `EngineRuntimeBridge.lean` (seven conditional contract nodes: runtime
  carrier/reciprocity, `K_Lean = K_runtime/2` drift normalization, centered finite-EP accounting,
  settle-error bound, scheduler specification, and `K_fast`-only update ownership). These bridge
  declarations do **not** certify the current Rust sparse/f32 trace or its grounded-eigenvalue telemetry.
- **Two exact Rust defects are now pinned.** `ep_grounded_lambda2` computes the full active-graph Fiedler
  value, not the clamped free-Hessian minimum: a three-node unit chain gives `1` versus
  `(3-sqrt(5))/2 ≈ 0.382` when one endpoint is grounded. The resulting `N*` is computed after the free
  settle, stored as telemetry, and never controls or certifies any free/plus/minus settle depth. Do not
  cite its name as a depth certificate.
- **The engine's ω-drive at `organism.rs:272` is NOT EP-clean** (`self.l1.omega[i] = drive[i]`): the tilt
  energy is **unbounded-below and multivalued on the torus**, so EP's Gibbs premise fails. The frozen
  fair-gain channel test nevertheless found ω and clamp equally informative for inference; this is now an
  EP-legality-of-learning defect, not an information-transmission defect. Live EP training still needs the clamp.
- `Foundation.Bessel.band_edge_is_KBKT` pins **WHERE** the BKT edge sits, not 2/π itself.
  `Foundation.Rung0.nelson_kosterlitz_jump` is **CONDITIONAL, not the missing physics premise**;
  **2/π stays IMPORTED** and no hypothesis contains 2/π or 1/4.

**C9 SCOPE FIREWALL.** Thirteen nodes now include `windingResidual_closure`,
`anchoredUniformCycleHessian_posDef`, `c9StrictBranches_card`,
`c9Principal_cos_pos_iff_mem`, `c9ConstraintBranchHessian_posDef`,
`c9StrictIndex_cos_pos`, `isolationBoundary_of_globalQuadraticLower`,
`c9ReplicatedStrictBranches_card`, `c9ReplicatedDiagonal_card`,
`c9ReplicatedOffDiagonal_card`, `c9CoordinatePartition_exact`,
`c9BackgroundBasis_mem_hessianKernel`, and `c9ZeroMediumHessian_not_injective`. They prove only a
constraint-subsystem analytic skeleton plus exact `64 = 4 + 60` branch and
`100 = 3 + 27 + 70` coordinate accounting. Only four synchronized products are covered and seventy
background coordinates make the zero-medium endpoint singular. They do **not** construct a concrete
`Fin 9` root, prove persistence in full N1, certify four basins, or supply a path-crossing barrier. The
exact-rational C9 checker in CI is an instrument regression with negative countermodels, not vehicle
feasibility or steering evidence.

**METHODOLOGY VERDICT (`docs/ARC_REVIEW_2026-07-09.md` §5, ERRATA E7):**
- **The automated HARD GATES are LOAD-BEARING.** The anti-PPL pre-cert genuinely aborted a false token at
  verdict scale (planted 0.400 < 0.60); the informativeness gate held rolling-EP at UNRESOLVED and its agent
  **declined** to force a pass. Keep these; they earned their keep.
- **The REFEREE PERSONA was THEATER** (~21 invocations, 100% PASS, 0 fatal kills) until re-prompted with
  "a review that finds nothing is a FAILED review" — after which referees killed two rigs in one day.
- **ADVERSARIAL SCORING IS NOT ADVERSARIAL CONTROLS:** a rig passed its own smoke, two-sided pre-cert, EP
  gradcheck (1.7e-11), and a six-token self-test while ALL THREE of its nulls were hobbled. Certify the controls.

---

## §7. How to contribute (and not create drift)

- **Lean proofs** (`Foundation/`): real `theorem`s on the mathlib-only spine. A node is `proven` only if
  `#print axioms` shows its basis ⊆ `AXIOM_ALLOWLIST.txt` with no `sorryAx`.
- **Numeric/empirical certs** (`certs/`): self-contained `numpy+scipy` a stranger runs with only this repo +
  a toolchain, wired into `ci/check.sh`. **No dependency on the Rust `lattice_engine`** — it is a research
  instrument, not a verification dependency; where engine-scale compute is needed, also ship a standalone repro.
- **Prereg + frozen both-way tokens:** keystone/verdict work is **pre-registered** — the verdict is fixed
  blind, reachable **both ways** (the null must be able to win), and fired against a **pinned commit**.
  Adversarial verification substitutes for human blind-approval. **Name the strongest null in the prereg and
  run it** (§0.2). State every arm's selection budget (§0).
- **Referee reports are committed evidence:** finalize and commit the report with the exact candidate tree,
  then run `record-referee` at that HEAD. Never record a receipt from untracked or dirty report bytes, and
  never edit the report after recording it; a correction is a new committed report and a new receipt.
- **Artifact status is event-sourced:** never hand-edit `frozen`, `superseded` or `verified`. One lawful
  review-bound transition seals an exact complete receipt cohort plus every status delta; only strictly
  older causal cohorts may be superseded. Historical validation replays that immutable snapshot rather
  than interpreting today's packet status. Post-anchor event commits must be ancestry-merged or
  fast-forwarded, never cherry-picked onto unrelated history.
- **The spine doc:** when you change a claim, change its *label* and cite the *verified* source. Unverified ⇒
  mark provisional and say what is unverified.
- **`SCAFFOLD_STATUS.md`:** keep it honest. Uncompiled Lean is `unverified-pending-build`, not done.

**Repo hygiene (mechanical, load-bearing):**
- **Foundation is its own git repository.** The primary checkout is nested in wayfaring; linked worktrees
  may live elsewhere. **Never stage Foundation from the parent** — you can capture it as a blob and corrupt state.
- **ONE lake user at a time.** `lake build` / `ci/check.sh` hold a build lock; do not launch concurrent lake
  builds. At 3,000+ nodes, prefer the compiled native binary `lake --no-cache exe gen_views` over interpreted
  `lake env lean --run Tools/GenViews.lean` (which stalls on large environments).
- **The gate is machine-enforced:** `bash ci/check.sh` runs build · axiom gate · generated-purity · certs.
  A sorry'd `proven` node or a cross-rung leak turns it red. The standalone workflow is installed at
  `.github/workflows/foundation-ci.yml`; local full-gate receipts remain authoritative until a remote run exists.
- **Provider-neutral coordination is machine-enforced:** `./foundationctl check --strict` validates claim,
  packet, organ, evidence, role-separation, dependency, transition, and WIP invariants. `session-start`
  refuses overlapping write scopes; durable mutations write content-addressed events that must be
  committed with the work. The Codex/Fable/Hermes bus is cooperative local storage, not an automatic
  network wakeup service: harnesses must poll or install an adapter. Fresh provider/model context is
  procedural separation, never independent scientific replication.

---

*Read the spine. Surface the specifics. Verify before you assert. State every arm's selection budget before
the run, name the strongest null before you report, and treat beauty as a signal to look for the missing null.
If it drifts, it doesn't compile — and until the compiler enforces that everywhere, you are the compiler.*

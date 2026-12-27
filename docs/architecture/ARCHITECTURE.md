# `foundation/` — The Coherence-First Formalization Flow

*Draft v0.1 — 2026-05-30. The durable, drift-proof home for formalizing the entire
Coherence Lattice derivation chain. Separate from the (crammed) `lattice_theory/` folder by
design: this is a NEW flow whose job is to **order the whole program** — every LT node, every
constant, every paper — into one machine-checked dependency structure, and to formalize that
structure Lean-style, growing toward full proof as the tooling allows.*

Companion: `papers/current/lattice_theory/COHERENCE_FIRST_FOUNDATION.md` (the axiomatic spine
this flow formalizes).

---

## 0. The problem this solves

The program has ~200 LT theorems, hundreds of papers, and 18 months of agent work. The
existing `theorem_registry.yaml` **has drifted** (pinned to the Feb canon, last touched
2026-04-06, while the corpus moved to LT-221). This is not a one-off: **documents and YAML
have no immune system.** Thousands of agents editing over months *will* erode any structure
that is merely *recorded* rather than *enforced*. We have already lost rigor exactly where it
was not enforced.

**The fix is architectural, not clerical.** The ordering structure must live in an artifact
that **fails loudly when it drifts.** A Lean build compiles or it does not. *The compiler is
the anti-drift mechanism.* That — not the prestige of formal proof — is why this flow is
Lean-style.

---

## 1. The anti-drift invariant (the core design)

> **The Lean project is the single source of truth for the dependency structure.
> Every other view (the YAML registry, the rung index, the paper map) is GENERATED from it,
> never hand-edited.**

Why this kills drift: in Lean, if node `LT_34`'s *statement* references `LT_16`'s
definitions, the dependency edge is **unforgeable**. You cannot rename, weaken, or delete
`LT_16` without `LT_34` failing to compile. A dependency is not a string in a YAML file that
an agent can silently break — it is a typed reference the kernel checks on every build. The
"X references Y but Y was never established" class of error becomes a **compile error**, not a
thing a human has to notice.

The old YAML registry is **regenerated** from the Lean build on every CI run, so it can never
diverge from reality. It is a report, not a source.

### 1a. The research-program graph (2026-07-11)

Lean remains the only authority for formal dependency/proof status. A second, deliberately thinner
machine graph handles objects that are not Lean declarations: exact scientific claims, empirical
campaign lifecycle, role separation, artifacts, Living Mind organs, and multi-provider ownership.

- `program/claims/*.json` points to Lean declarations/certs/evidence without restating whether they pass.
- `program/packets/*.json` tracks SCOUT→REFEREE→FREEZE→BUILD→FIRE→ADJUDICATE transitions.
- `program/architecture/living_mind.json` makes organ assumptions/interfaces/experiment ladders explicit.
- `foundationctl` validates these records, renders `generated/program_*`, guards overlapping write leases,
  and provides a local provider-neutral inbox/handoff bus shared through the git common directory.

Thus there are two non-competing truths: the kernel says what is formally proven; the program graph
says what exact claim is being tested, by whom, against which null, and which artifact could promote it.
CI cross-checks every claim's referenced Lean declaration against the generated kernel registry.

---

## 2. Node taxonomy (all drift-proof)

Every LT node is a Lean declaration. There are exactly four kinds, and CI enforces the
distinction so the build always tells the literal truth about the program's rigor state:

| Kind | Lean form | Meaning | CI rule |
|---|---|---|---|
| **Proven** | `theorem` with a real proof | Logically established from stated deps | Must compile, no `sorry` |
| **Axiom** | `axiom` on the allowlist | An honest modeling assumption (e.g. A_H, A_φ) | Must be in `AXIOM_ALLOWLIST`; adding one elsewhere fails CI |
| **Empirical** | `axiom` + `@[empirical "script.py"]` | Validated numerically/in simulation, not proved | CI runs the linked artifact; tag carries the result |
| **Numeric** | `axiom` + `@[numeric_cert "cert"]` | A constant value (α, G, g) backed by interval arithmetic | CI **re-runs the certificate** and checks the value (this would have caught the 0.2975 erratum) |

**Frontier discipline.** `sorry` is permitted ONLY inside the declared `Frontier` set (the
honestly-open nodes, e.g. Conjecture S). An *undeclared* `sorry` fails CI. So at every commit
the build emits the exact ledger: proven / assumed / empirical / numeric / open — and no agent
can quietly turn an open problem into a fake theorem.

---

## 3. Substrate: mathlib-only spine (grounding-corrected 2026-05-30)

**Decision (live-verified, overrides the earlier "build on PhysLean" plan): mathlib-only.
NO PhysLean hard dependency. NO in-Lean interval library. Pin `leanprover/lean4:v4.31.0-rc1`
+ mathlib master at a frozen rev (commit `lake-manifest.json`; never float `master`).**

The reason is a hard toolchain fact, not a preference: **lake resolves exactly ONE mathlib
for the whole build**, so any dependency transitively pins the entire toolchain to *its*
cadence — and the candidates are mutually incompatible:

| Library | Pinned Lean (live) | Verdict |
|---|---|---|
| mathlib master | **v4.31.0-rc1** | **the spine** |
| physlib (PhysLean) | v4.29.1 | reject as hard dep |
| girving/interval | v4.27.0-rc1 (4 minors behind) | reject as hard dep |

- **PhysLean contains none of our spine** (no coupled oscillators, no CLR, no LaSalle, no
  BKT, no gauge sector — only a single damped HO, a tight-binding chain, a Lorentz algebra).
  Its real value is the **design idiom** — law-as-`Prop`, the informal→formal ladder, and its
  `TODO_to_yml`/`stats` meta-programs, which are *literally* our "registry generated from
  Lean" invariant. **We copy the idiom; we do not import the code.**
- **Numeric certs (α, G, g, R₀) run OUTSIDE Lean:** Numeric tag = a Lean `axiom` + an external
  repro script + an interval/tolerance check in CI (Gate 4), keyed to the existing
  `coherence_lattice_alpha/scripts/*.py` and `coherence_lattice_gravity/scripts/`. Simpler
  than in-Lean interval arithmetic, dodges the v4.27 version clash, and is exactly the check
  that catches the 0.2975→0.3032 R₀ erratum. (Revisit `girving/interval` only if/when it
  catches up to our pinned Lean.)
- Where mathlib is *honestly* missing what we need, we **contribute it upstream** rather than
  `axiom`/`sorry` around it. Known gaps (now live-confirmed):
  - **LaSalle invariance principle** — *needed for the Coherence Theorem (Theorem L), the
    program's central law.* This is the highest-value upstream target.
  - **Fenichel / geometric singular perturbation theory** — the PLM slow-manifold (LT-14).
  - **Modified Bessel ratio monotonicity** `R_0(K)=I_1/I_0` — needed for the CLR fixed point.
  - BKT/RG, OS reconstruction, Borel summability — deep, deferred.
- **Formalizable-now kernel (~12 nodes)** from the audit: LT-89 (chiral grading
  `σ_z H + H σ_z = 0`, particle-hole symmetry), LT-80 (`g=2` from the Clifford
  anticommutator), the α-skeleton algebraic identities (`σ²=2/z`, `zη=1`, `V=R_0^z`,
  `base=π/z`), the diamond graph facts (girth, coordination), LT-01 (capital product),
  finite trig sums (LT-47). These get **real Lean proofs** first.

### 3a. Proofs vs scripts vs the research engine (the reproducibility decision)

The repository must be **verifiable by a stranger with only the repo + a toolchain** — that
is the precondition for ever opening it to the community. That forces a clean split:

- **Proofs → Lean, mathlib-only.** Self-contained; the pin (`lake-manifest.json`) is the
  only external reference.
- **Numeric/empirical certs → standalone scripts** in `certs/` (Python/numpy — the existing
  α/G/R₀ scripts and the keystone-2 repros are already this). Each `numeric`/`empirical` node
  links its cert; CI re-runs it (Gates 4/5). **No dependency on the Rust `lattice_engine`.**
- **The Rust `lattice_engine` is a research instrument, NOT a verification dependency.** It is
  where new physics is discovered at scale. When a certified result genuinely needs
  engine-scale compute, the engine is pinned at a recorded commit (optional submodule) *and*
  the node ships a standalone, possibly smaller-scale, reproduction so the foundation repo
  self-verifies. A hard Rust dependency would re-import the very mess this repo escapes.

Rationale in one line: **research happens in Rust; certification happens in Lean + standalone
scripts.** The foundation repo carries only what it can independently check.

---

## 4. The rung structure as the module hierarchy

The escalation grid from `COHERENCE_FIRST_FOUNDATION.md` becomes the Lean namespace tree, so
the *file layout itself* encodes the derivation order:

```
foundation/
  ARCHITECTURE.md            ← this file
  Foundation/
    Rung0_Substrate/         oscillator, coupling, free capital (product C retired), CLR (A_K), Coherence Theorem (L)
    Rung1_EM_2D/             BKT K=2/π, R_0=0.3032, U(1) photon, Maxwell, Coulomb   (α-root)
    Rung2_Matter_3D/         vortex-line persistence, Dirac, z=4, α readout, g=2
    Rung3_Strong_Frame/      S¹→SO(3), SU(2) links, Yang-Mills, Skyrmion, Koide
    Rung4_Gravity_DynK/      K as dynamical field, metric, G
    Frontier/                Conjecture S, A_K=∇_K C reduction, l=1, the open keystones
    Certificates/            numeric certs (α, G, g) — interval arithmetic
  papers/                    RungN_* — migrated PUBLIC exposition, node-cited, gated on proof (§5)
  generated/                 AUTO-GENERATED, do not edit:
    registry.yaml            ← regenerated from the Lean build (replaces the drifted one)
    dependency_graph.dot     ← the DAG
    rung_index.md            ← nodes by rung
    paper_map.md             ← papers ↔ nodes
  lakefile.lean / lakefile.toml
  lean-toolchain
```

A node lives in the file of its **birth rung**; its dependencies (Lean references) may only
point to same-or-lower rungs. A cross-rung *upward* reference = a **cleanness violation**, caught
by the **gen_views RUNG GATE** (live since 2026-06-20): the gate walks each node's
constant-dependency graph and exits 1 if any node transitively depends on a *higher*-rung node.
*(Honest mechanism: an upward `import`/reference compiles **fine** in Lean — the kernel has no rung
concept — so the enforcement is the gen_views gate, not the Lean build per se. `ci/rung_negative_test.sh`
proves it bites.)* This is how "EM is genuinely Rung-1 2D" stops being prose and becomes a checked
property: if a `Rung1_EM_2D` node ever depends on a `Rung2` node, the gate turns red (RUNG LEAK, exit 1).

---

## 5. Papers: the public exposition layer (migrated rung-native, gated on proof)

**Revised 2026-06-20 — the Foundation is the intended PUBLIC repository.** The parent corpus
stays private (messy, huge, commercially sensitive). So the Foundation must carry not only the
machine-checked spine but the **human-readable exposition** — otherwise the public sees only
proofs and certs. Papers therefore DO live in the Foundation, but **migrated, not raw-imported**,
under the same anti-drift discipline as every other node:

- **Rung-filed, result-sized — not LT-native, and not rigidly one-per-rung.** Papers live under
  `foundation/papers/RungN_*/` but are sized to natural *result clusters*, not forced one-per-rung
  (Rung 2 alone — vortex-persistence + Dirac + z=4 + α + g=2 — is naturally ~2–3 papers). The rung
  is the organizing namespace; each paper is a coherent publishable unit citing its own nodes.
  Order-of-ten honest papers consolidate the ~200 messy LTs + their drafts — a *reduction* in
  surface area, not an expansion.
- **Gated on proof (this keeps the Lean work primary).** A rung paper is written only when its
  Lean/cert spine is substantial. It narrates the proven chain and **cites the node/cert IDs
  backing each claim**, and states the open frontiers honestly. You cannot write the paper before
  the proofs exist — so the exposition layer can never preempt the verification layer.
- **Mined, not imported.** The old papers are a *quarry*: pull the surviving physical intuition,
  figures, worked numbers, and still-valid derivation prose; drop the overclaims and the references
  to private/messy code. The migrated paper is rewritten to honest standard — every claim
  status-labeled (proven / empirical / imported / frontier) — and is usually *shorter* than the draft.
- **Foundation = source of truth.** Once a paper is canonical here, the private draft is
  archived/superseded — never two diverging copies.
- **Two layers, one repo.** Spine = Lean + standalone certs (independently checkable; §3a holds).
  Exposition = these papers, *grounded in* the spine. The papers are documentation backed by the
  checkable nodes, NOT a verification dependency.
- **Public/private boundary.** Commercial applications, the Rust engine, and unvalidated frontier
  stay private by default; crossing into the Foundation is an explicit, validated act. The
  Foundation is a *curated* public subset, not a mirror.

`generated/paper_map.md` is still auto-generated from the nodes' `paper` fields (papers ↔ nodes ↔
rungs), flagging orphan papers (claim a node that doesn't exist) and orphan nodes (no paper). The
DAG remains the index.

---

## 6. Build sequence (how we actually proceed)

1. **Scaffold** the Lean project (lakefile, toolchain, PhysLean+mathlib deps, the rung
   namespace skeleton). [this flow]
2. **Kernel first:** the ~12 formalizable-now nodes as real proofs — proves the pipeline end
   to end (Lean → generated registry → CI gate).
3. **Ledger-complete:** every remaining LT node declared (axiom/empirical/numeric/frontier
   with deps), so the *whole* program is ordered and connected even before it's all proven.
   The dependency graph and gap report fall out.
4. **Upstream contributions:** LaSalle first (unlocks the Coherence Theorem), then Bessel
   monotonicity, then Fenichel.
5. **Promote:** as tooling lands, frontier/axiom nodes become proven theorems; the ledger
   updates itself.
6. **Sort papers** against the completed DAG (§5).

---

## 7. Status

*Original May 2026 design checklist preserved below; as of 2026-12-26,
the Lean 4 project (`Foundation/`, 626 files, 3,919 registered nodes: 3,918 proven + 1 assumed `K_BKT`, zero `sorry`,
zero custom axioms), generated registry (`generated/registry.yaml`), rung-leak &
root-flag gates (`Tools/GenViews.lean`), standalone `certs/`, and `program/` control
graph are all live. See [`README.md`](../../README.md), [`AGENTS.md`](../../AGENTS.md), and
[`generated/program_status.md`](../../generated/program_status.md) for live status.*

- [x] Architecture defined (this doc)
- [x] Grounding: mathlib-only spine pinned, CI anti-drift design, kernel node Lean statements
- [x] Lean project scaffold (`Foundation/`, `lakefile.toml`, `lake-manifest.json`)
- [x] Kernel nodes proven (`3,918` proven, `1` assumed `K_BKT`, zero `sorry`, rung-clean)
- [x] Generated views wired (`Tools/GenViews.lean`, `./foundationctl render`)
- [ ] Full legacy LT paper map & consolidation of remaining standalone Lean islands (`147` zero-import modules)

*The durability guarantee, in one line: **if it drifts, it doesn't compile.***

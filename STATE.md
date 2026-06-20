# STATE — Live Tracker (single source of truth for current work)

*Updated IN PLACE every session. Not a per-session handoff — this file IS the handoff. Keep it
tight (~150 lines); archive history, don't accrete it. Read AGENT.md first, then this.*

- **Last updated:** 2026-06-20
- **Updated by:** Claude (Opus 4.8) — errata pass + first Rung-0 Lean migration (LT-01 capital algebra)

---

## ⇄ SESSION PROTOCOL — read at start, run at end (do this every session)

**ON START:** read `AGENT.md` (load order), then this file top-to-bottom. Pick a task from
"Next actions" / open frontiers / errata. That is your whole onboarding — do not load the corpus.

**ON CLOSE (before you stop — this is not optional; nothing else enforces it yet):**
1. **Update this file IN PLACE** — bump `Last updated` + `Updated by`; move done items out of
   "Next actions"; add what you discovered; re-rank. STATE drifts the moment this is skipped.
2. **Verify before you wrote anything down** — every file you cited exists (`ls`/Read it); every
   number you reported was actually run, not remembered. (This program's lived failure mode is
   citing/quoting from memory — see "Process note" at the bottom. Re-grep named files.)
3. **Update the ledger** — any claim you proved/reproduced/refuted updates its status + cert in
   `docs/COHERENCE_FIRST_FOUNDATION.md` (and `generated/registry.yaml` once `gen_views` exists).
4. **Commit** — message states what was *verified* vs *claimed*; end with the Co-Authored-By line.

*Until `gen_views` + CI land (P0 #1), this checklist is the only thing keeping STATE current —
it is self-reported, not enforced. The launcher should remind the agent of step ON-CLOSE.*

---

## Current focus

**Founding the Foundation program**: the repo, the spine, the methodology, and the first
verified findings are in place. Near-term focus is (a) wiring the anti-drift machine
(`gen_views` + CI) so the discipline stops being manual, and (b) closing the first concrete
physics frontier (the K_bulk FSS run) while the errata get propagated into the source papers.

## Last verified state (what is actually true, with receipts)

- **Lean scaffold builds green.** Lean v4.31.0-rc1 + mathlib @`d568c8c` (pinned in committed
  `lake-manifest.json`). `lake build` = exit 0. 3 seed proofs in
  `Foundation/Rung2_Matter_3D/Diamond.lean` (diamond simplex: bond·dot=−1, |δ|²=3, zero centroid).
  `#print axioms` (really run) = `[propext, Classical.choice, Quot.sound]`, no `sorryAx`.
- **α skeleton reproduced exact** (scipy): `R₀(2/π)=0.30320246`, `1/V=118.323`, full formula
  `137.032` (−28.8 ppm, full formula vs CODATA — distinct from the "29 ppm" scheme-free bare-BKT
  figure in spine §8; both correct, different objects). The `0.2975` value is a confirmed erratum
  for R₀(2/π); grep-verified live to live in `papers/current/lattice_theory/{RESTRUCTURED_
  FOUNDATIONS_v3.md, r0_attention_unification.md}`, `research_registry/theorem_registry.yaml`, and
  several `papers/publication/coherence_lattice_alpha/*.md` handoffs. **NB: `GENERAL_THEORY.md`
  does NOT contain it (it uses the correct 0.3032 at line 141) — do not re-introduce that
  mis-citation.**
- **K_bulk→16/π²**: EMPIRICAL-conditional. Living (Kuramoto+vortex) regime: `1.597±0.009` at L=8
  (24-run grid, `out/kbulk_at_crossing_L8.json`), −1.5% from 16/π²; algebraically forced *given*
  vortex marginality; 0.2% independent r* spectral coincidence (`out/lt191_overnight_report.txt`,
  verbatim: `files=136`, `delta_omega_zero_cross_r=5.892721` [dense grid] vs the BKT-target r*=5.905).
  All runs `converged:false`; L=10/12 never converged
  (Python budget). The "overshoot to 2.1" was MC-thermal WRONG dynamics, not a refutation.
- **Errata audit (2026-06-20) — verdicts updated by re-grep + context-read, not memory.** R₀=0.2975
  is **ALREADY resolved corpus-wide** (GENERAL_THEORY.md + LM-23 correct; STATE-named files held
  already-corrected notes or a `C_v=0.297` false positive) — old P0#2 bullet 1 was stale. LT-214
  PROVED→**HYPOTHESIS** (not FALSIFIED — calibrated to keep the surviving K_bulk tendency) is done
  in registry + `clr_bkt_soc` abstract + `RESTRUCTURED_FOUNDATIONS_v3:318` + `nodes.jsonl:976` mirror
  + 2 `koide` labels. α "zero free parameters"→"no fitted parameters + 2 structural inputs" done in
  `coherence_lattice_alpha/paper.tex`. **Adversarially verified: 8/8 edits faithful, not
  over-corrected** (workflow `wf_75e11e23`). All **staged, NOT committed** (parent repo).

## Next actions (ranked)

> **Re-ranked 2026-06-20 per user direction:** *migration into `foundation/` (as much **Lean** as
> possible, the rest validated by **scripts/certs**) is now the lead workstream.* The old P0#2
> errata pass is largely done (see "Errata propagated" below).

1. **P0 — Migration (Lean-max), IN PROGRESS.** First Rung-0 lap **DONE**: the two primitives +
   the LT-01 **capital algebra** are kernel-certified (see Last verified state). The grounded
   20-node plan + dependency order + open questions live in **`docs/MIGRATION_PLAN.md`** — work it
   bottom-up. **DONE (all proven, no axiom):** primitives · capital algebra · Bessel `R₀` & `R₀′`
   (from scratch, diff-under-integral + IBP) · **N-CLR-GRAD** (`clrDrift = −∇_K V`) · **N-CLR-REPEL**
   (cert + the now-proven `R₀′`) · **N-CLR-FIEDLER** (`Σ S_ij=0`) · **K_BKT=2/π imported label** +
   `π·K_BKT=2` + the **R₀(2/π) value cert** (the 0.2975 guard). **Next:** **N-LT82-ZBOUND** (`z≥4` —
   harder, real graph theory) · the LT-01 conditional-ascent / Theorem-L frontier nodes · then the
   strategic pivot to **`gen_views`+CI (P0 #2)** to start ENFORCING all of this (it is hand-verified
   today). STATE is now ~185 lines — **compact it next session** (archive the dated bullets).
   Frontier/deferred: **Theorem L** (gated on LaSalle→mathlib), **N-LT01-ASCENT** (conditional on
   A1–A10), **Conjecture S** (the never-run crystallization experiment). The gauge-dressed CLR
   (Rung 3) is mixed: geometric lemmas Lean-able, but its "preserves α" claim is ASSERTED/deferred
   and inherits the imported 2/π. **Human decisions pending: `MIGRATION_PLAN.md` §"Open questions".**
2. **P0 — Build `gen_views` + wire CI.** (Was #1; the enforcement keystone.) Scan env for `NodeMeta`,
   `collectAxioms`, emit `generated/`; CI gates (undeclared-`sorry` fails, allowlist diff,
   `proven`-is-real, generated/-pure) + the negative test. Converts discipline manual→enforced AND
   turns the R₀ cert into a live 0.2975 guard. See `ARCHITECTURE.md` §2, `SCAFFOLD_STATUS.md`.
3. **P1 — Build `kbulk_fss.rs` + run the FSS.** Spec `docs/EXP_KBULK_FSS_SPEC.md`; step-0 gate:
   reproduce the Python 1.597 anchor @ L=6,8 before trusting L=10,12. Closes the empirical half of
   K_bulk→16/π² (feeds the empirical node in #1).
4. **P1 — Errata long tail (author/user decisions, not unilateral).** (a) `clr_bkt_soc` **BODY**
   prose still asserts the refuted thesis (~11 spots: lines 60-82/108-116/700-722/744-748) — needs
   an author-level reframe/retract call (abstract already flagged). (b) corpus-wide "zero free
   parameters" in ~8 OTHER papers (koide, general_theory, coherence_lattice_bench, diamond_chemistry,
   mass_spectrum_diamond) — user decision (some concern G, different input structure). (c) adjacent
   "Diamond selection PROVED" labels (z=4 is soft-selected) — different erratum family.
5. **P2 — Submodule + remote.** Register `foundation/` as a submodule once a remote URL is decided.
6. **P2 — Upstream LaSalle to mathlib** → promotes Theorem L(ii) frontier → proven (mathlib has
   Flow/OmegaLimit/Grönwall; only LaSalle is missing).

## Open frontiers (the two deepest — = the program's keystones)

- **Graph crystallization.** Does z=4/d=3 *emerge* from the dynamics, or is it hand-fed? Every
  experiment (incl. `genesis.rs`) runs on a hard-coded diamond. z=4 is currently SOFT-SELECTED
  (3-route adversarial: Route C metastable-band refuted; Route A simplex forces only z≥3). The
  decisive experiment: CLR on an amorphous initial graph → does z→4 crystallize? Falsifier: if
  nothing near diamond crystallizes, z=4 is permanently an input.
- **Criticality pinning (the marginality mechanism).** Why does the vortex pin K at exactly
  K_BKT=2/π? Bulk CLR provably repels; the single-λ Lyapunov self-tuning is REFUTED (essential-
  singularity flatness + wrong-sign cliff). Open: derive the vortex free-energy cost from the
  Kosterlitz RG and show a one-λ functional with the BKT value as its minimum — or confirm 2/π is
  irreducibly imported. See `COHERENCE_FIRST_FOUNDATION.md` §3, §8, §9.

## Errata propagated (2026-06-20 pass — staged in parent repo, NOT committed)

The "4 named errata" pass ran; the real picture was more nuanced than recorded. Done this session:
- **R₀=0.2975 → 0.3032 — ALREADY DONE corpus-wide** (re-grep + context). No live R₀=0.2975 statement
  remains; the STATE-named files held already-corrected notes or `C_v=0.297` (false positive); the
  alpha/gravity handoff "fix GENERAL_THEORY.md" flags were stale (that file is correct). Marked the
  `RESTRUCTURED_FOUNDATIONS_v3:319` tracking note resolved. *(Engine hardcodes `a9.rs:325` /
  `parallel.rs:5301`=0.297485 remain — tracked separately, queued to avoid a mid-run rebuild.)*
- **LT-214 PROVED → HYPOTHESIS — DONE** (calibrated, not FALSIFIED): `theorem_registry.yaml:4197`
  (+ key_claim + scoping note), `clr_bkt_soc` abstract note, `RESTRUCTURED_FOUNDATIONS_v3:318`,
  `nodes.jsonl:976` mirror, `koide_frame_dressing` paper:227 + script:158.
- **α "zero free parameters" → "no fitted parameters + 2 structural inputs" — DONE** in
  `coherence_lattice_alpha/paper.tex` (×4 incl. the abstract "only inputs" framing). K_bulk α §5-4
  was already honest ("(Empirical)"); the "universal convergence" overclaim was in the `clr_bkt_soc`
  abstract (now flagged).
- **Verification:** adversarial workflow `wf_75e11e23` — 8/8 edits faithful, not over-corrected;
  HYPOTHESIS-not-FALSIFIED confirmed; completeness critic found the koide + `nodes.jsonl` misses
  (now fixed). **Pre-existing bug surfaced:** `clr_bkt_soc/paper.tex` undefined `assumption` env
  (body ~609/622), unrelated to these edits.
- **First Lean migration landed (2026-06-20).** `Rung0_Substrate/Primitives.lean` (oscillator +
  coupling) + `Capital.lean` (LT-01 capital `C=I_φ·ρ` def + **3 PROVEN theorems**: both-required,
  product-rule `deriv_mul`, saturation). `lake build` green (8498 jobs); `#print axioms` on all
  three = `[propext, Classical.choice, Quot.sound]`, no `sorryAx`. Honest scope: the capital
  *algebra* is kernel-certified; the conditional ascent law (LT-01 Thm 7.1 / Theorem L) is a
  separate frontier node (LaSalle-gated). Grounded by a citation-verified corpus sweep →
  **`docs/MIGRATION_PLAN.md`** (the 20-node DAG + honest statuses + 5 open questions).
- **Bessel built FROM SCRATCH, no axiom (2026-06-20).** `Rung0_Substrate/Bessel.lean`: I₀,I₁ via the
  von Mises integral, R₀=I₁/I₀, and the CLR-gradient-flow identity **`d/dK log I₀(K) = R₀(K)`** proven
  by differentiation-under-the-integral (`I₀′=I₁`). Full build green (8499 jobs); `#print axioms` =
  `[propext, Classical.choice, Quot.sound]`, no `sorryAx`. This **resolves MIGRATION_PLAN open-Q #1**
  (we proved it, didn't axiomatize it — per the prove-don't-axiom ethos). **N-CLR-GRAD is now also
  PROVEN** (`Rung0_Substrate/CLR.lean`: bulk Shannon CLR drift `K̇=η[c·R₀−2K/r] = −∇_K V`,
  `V=η[−c·log I₀+K²/r]`; axioms ⊆ allowlist, no sorryAx — no axiom anywhere in the chain).
- **N-CLR-REPEL repulsion CERTIFIED (2026-06-20).** `certs/clr_repulsion/repel_cert.py` (standalone
  numpy+scipy, no engine dep — establishes `foundation/certs/`): reproduces `d K̇/dK=+0.143>0` at
  K_BKT=2/π, bulk well at K≈2.72 ≫ 2/π → the bulk Shannon CLR REPELS from 2/π, confirming 2/π is
  IMPORTED not a dynamical output (the numeric twin of LT-214-refuted + N-CLR-GRAD). The cert also
  validates the `R₀′ = 1−R₀²−R₀/K` closed form to 1.4e-9.
- **Lean R₀′ now PROVEN, no axiom (2026-06-20).** `Rung0_Substrate/BesselDeriv.lean`: `I₁′=I₀−I₁/K`
  proven by **integration-by-parts** (`∫ e·sin²θ = (1/K)∫ e·cosθ`, boundary vanishes since
  `sin 0=sin π=0`), then `R₀′=1−R₀²−R₀/K` by the quotient rule. `#print axioms` ⊆ allowlist, no
  `sorryAx`. **The entire Bessel→CLR→repulsion chain is now axiom-free** (primitives · capital ·
  `R₀` · `R₀′` · N-CLR-GRAD all proven; N-CLR-REPEL = those + the interval-value cert).
- **Remaining (deferred to author/user — see Next actions #4):** `clr_bkt_soc` body reframe;
  corpus-wide "zero free parameters" in ~8 papers; the z=4-selection "PROVED" labels.

## Recent decisions

- **Mathlib-only Lean spine.** No PhysLean hard dep (version conflict: PhysLean pins 4.29.1,
  mathlib 4.31; lake resolves one mathlib). Copy PhysLean's idiom, not its code. Numeric certs
  run outside Lean in CI. (`ARCHITECTURE.md` §3.)
- **Rust is a research instrument, never a verification dependency.** Foundation certs must be
  reproducible from the repo + a toolchain alone. Where engine-scale compute is needed, pin the
  engine commit AND ship a standalone reproduction.
- **Four validation modes** (Lean / numeric cert / reproduced run / imported label), not
  "Lean everything." Most of the corpus is not theorem-shaped. (`METHODOLOGY.md` §2.)
- **Foundation migrates at honest status**, downgrading overclaims. The grand-synthesis docs'
  "PROVED / zero parameters" framing is the *parent program's claim*, not Foundation truth.
- **Errata-pass conventions (2026-06-20):** (1) downgrade to the *calibrated* label — LT-214 →
  HYPOTHESIS not FALSIFIED, because the node bundles a refuted strong form AND a surviving
  empirical K_bulk tendency; FALSIFIED would wrongly nuke the survivor. (2) For source-paper prose
  whose *central claim* is refuted (`clr_bkt_soc`), use a **non-destructive correction note**
  (flag + preserve the original) and leave the body reframe to the author — don't silently rewrite
  someone's manuscript. (3) "zero free parameters" → "no **fitted** parameters" is the precise fix
  (nothing is fit-to-data; two **structural inputs** remain: imported 2/π + selected z=4). (4) The
  completeness sweep matters: the 4 named errata had propagated into ~10 extra locations; only a
  grep-the-whole-corpus pass (+ an adversarial critic) caught them.

## Process note (carried for the next agent)

The founding session fabricated file citations **3+ times** (journal filenames, a results-file
with invented fields) — each time the substance was roughly right, which is exactly why it was
dangerous; only `ls`/`test -f`/loading-the-file caught it. This is the failure the whole program
exists to prevent, demonstrated from the inside. **Rule: verify a file exists before citing it;
read a source before attributing to it.** It is rule #1 in AGENT.md and METHODOLOGY.md §3.

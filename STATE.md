# STATE — Live Tracker (single source of truth for current work)

*Updated IN PLACE every session. Not a per-session handoff — this file IS the handoff. Keep it
tight (~150 lines); archive history, don't accrete it. Read AGENT.md first, then this.*

- **Last updated:** 2026-05-31
- **Updated by:** Claude (Opus 4.8) — Foundation founding session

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

## Next actions (ranked)

1. **P0 — Build `gen_views` + wire CI.** Implement the registry generator (scan env for
   `NodeMeta`, run `collectAxioms`, emit `generated/`) and the CI gates (undeclared-`sorry` fails,
   axiom-allowlist diff, `proven`-is-real, generated/-is-pure). Run the negative test: a
   deliberately-`sorry`'d `proven` node MUST turn CI red. *This converts the discipline from
   manual to enforced — the whole point.* See `ARCHITECTURE.md` §2, `SCAFFOLD_STATUS.md`.
2. **P0 — Propagate the 4 errata into the source papers/registry** (currently they live only in
   the Foundation doc; the source papers still overclaim):
   - `R₀=0.2975 → 0.30320246` — fix wherever grep finds `0.2975` (verified live: `papers/current/
     lattice_theory/RESTRUCTURED_FOUNDATIONS_v3.md`, `r0_attention_unification.md`,
     `research_registry/theorem_registry.yaml`, several `coherence_lattice_alpha/*.md` handoffs).
     Re-grep at fix time; do NOT trust a named file without confirming it holds the value.
   - `LT-214 claim_label: PROVED → HYPOTHESIS/REFUTED` in `research_registry/theorem_registry.yaml`
     + the `clr_bkt_soc` abstract's "universal convergence to K_BKT" overclaim.
   - α "zero free parameters / closes the single conjectural step" → "one imported critical value
     (2/π) + forced skeleton" in `papers/publication/coherence_lattice_alpha/paper.tex`.
   - `clr_bkt_soc` + α §5-4 "DERIVED, 3/3 converged" → "EMPIRICAL-conditional".
3. **P1 — Build `kbulk_fss.rs` + run the FSS.** New Rust bin (no Rust K_bulk validation exists
   today — verified). Spec: `docs/EXP_KBULK_FSS_SPEC.md`. Step-0 gate: reproduce the Python 1.597
   anchor at L=6,8 before trusting L=10,12. Closes the empirical half of K_bulk→16/π².
4. **P1 — Begin the migration backlog** (the core loop, `METHODOLOGY.md` §1): start at Rung 0,
   place + certify the foundational nodes (LT-01 capital, the CLR, Theorem L) into the ledger at
   honest status. Each becomes a Lean node, a cert, or a labeled axiom.
5. **P2 — Submodule + remote.** Register `foundation/` as a submodule of the parent repo once a
   remote URL is decided (public/private + GitHub org — user's call). Until then it is a complete
   standalone local repo.
6. **P2 — Upstream LaSalle to mathlib** → promotes Theorem L(ii) frontier → proven. mathlib has
   Flow/OmegaLimit/Grönwall; only LaSalle itself is missing.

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

## Errata to propagate (recorded here; NOT yet fixed in the source papers)

See "Next actions" P0 #2 — the four are: R₀=0.3032, LT-214→refuted, α "one imported constant",
K_bulk "empirical-conditional". Until propagated, the source papers (`coherence_lattice_alpha`,
`clr_bkt_soc`, `GENERAL_THEORY.md`, `theorem_registry.yaml`) still carry the overclaims.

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

## Process note (carried for the next agent)

The founding session fabricated file citations **3+ times** (journal filenames, a results-file
with invented fields) — each time the substance was roughly right, which is exactly why it was
dangerous; only `ls`/`test -f`/loading-the-file caught it. This is the failure the whole program
exists to prevent, demonstrated from the inside. **Rule: verify a file exists before citing it;
read a source before attributing to it.** It is rule #1 in AGENT.md and METHODOLOGY.md §3.

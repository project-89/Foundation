# Retiring composite C in the Foundation repository: worklist

Worker report, 2026-11-11. Read-only sweep of `/Users/parzival/workspace/foundation-lean-integrate2`. I started at
`bbc80ba55`; HEAD moved to `b73683e05` while I worked. Between the two commits only `v15/DESIGN.md` (entry 11.242 was
appended) and `generated/living_mind_inventory.json` changed, so every line number below holds at `b73683e05`.
- I edited nothing in any repository, made no git writes, and ran no Lean build and no dynamics.
- The only files I wrote are this report and two helper files in `workers_2026-11-11/compositeC_foundation/`:
  `ctx.py`, a grep-with-context helper, and `files.txt`, the list of files the first grep hit.
- I did not open `foundation-runs/d1235`. I did no literature search; none was needed for this task.

**The ruling.** v15 `DESIGN.md:27949-27959` (entry 11.242, item 5) records it:
- composite C (`C = I_phase × ρ`, `ρ = N_active·K̄·B_fb·(1+β·NPD)`) is not the program's capital of record, and no new
  claim rests on it;
- the capital of record is free capital;
- nothing is deleted.

**Labels used below.**
- PROVED: a Lean statement.
- MEASURED: I computed it from files, for example the import graph, sha256 values or grep counts.
- DERIVED: my reading of text, not checked by a tool.
- ASSERTED: a file says it without support.
- WRONG: a statement contradicted by another file.
- NOT FOUND: I searched and found nothing.

---

## 1. Main findings

1. **Retire by marking, not by deleting (MEASURED).**
   - 119 of the 396 Lean files under `Foundation/` import `Foundation/Rung0_Substrate/Capital.lean`, directly or
     through other modules. I computed the import closure from the `import` lines.
   - Two capital-of-record files are in that closure, through the chain `Capital → UniversalCoherenceProduction →
     CertifiedCoherenceGrowth → CoherenceCapitalThermodynamics → FiniteNoisyOscillatorThermodynamics`:
     - `ThermalJointCoherenceAscent` (`thermal_joint_coherence_ascent`, root `rooted`);
     - `SpineNoise` (`thermalCapital_eq_spine`, root `spine`).
   - A grep finds no product-capital name in `ThermalJointCoherenceAscent.lean` or
     `FiniteNoisyOscillatorThermodynamics.lean` (DERIVED: the dependency looks build-only). Even so, deleting or
     renaming `Capital.lean`, `capital` or `UniversalCoherenceProduction` would break the build of the thermal
     free-capital ascent.
   - `program/living_mind/work_registry.json:993` cites `Foundation.Rung0.capital_both_required` by name.
   - `JointCoherenceAscent`, `SpineCoherenceAscent` and `FiniteNudge` are not in the closure.

2. **"Ascent is never proved for the product" is too strong as worded (PROVED counter-instances).** Lean proves the
   product's ascent under premises that supply the sign of the richness rate, or freeze richness:

   | theorem | file:line | how ρ's sign is handled |
   |---|---|---|
   | `capital_deriv_nonneg_of_sector_rates` | `UniversalCoherenceProduction.lean:185` | both sector rates ≥ 0, assumed |
   | `pasCapital_monotone_of_kuramotoFlow` (root `rooted`) | `UniversalCoherenceProduction.lean:404` | richness assumed nonnegative and nondecreasing |
   | `OscillatoryCapitalProductionRealization.declaredCapitalMonotone` | `OscillatoryCoherenceCapitalGrowth.lean:387` | richness fixed for the epoch, so the product is a constant times the energy reserve |
   | `npdBoundary_capitalNondecreasing` | `OscillatoryStructuralCapitalGrowth.lean` (node at :369) | depth rises at a supplied quotient boundary that has an energy receipt |
   | `CompensatedRichnessReceipt.capital_nondec` | `PersistenceQualifiedRichness.lean` (node at :210) | an explicit compensation receipt |

   What is true:
   - no ascent is proved without conditions (`positive_capital_does_not_force_nonnegative_derivative`,
     `UniversalCoherenceProduction.lean:215`);
   - none is derived from the program's dynamics;
   - the canon's own proof is circular (canon paper `01_coherence_capital_product_theorem.md:740`, "Item (1) is exactly
     assumption (A10.2)").

   DESIGN 11.242 (`DESIGN.md:27955`) says "the ascent is nowhere proved for the product". It should be qualified in a
   later entry; 11.242 itself should not be edited.

3. **The counterexample the ruling cites is not a registry node (MEASURED).**
   `positive_capital_does_not_force_nonnegative_derivative` has no `NodeMeta` and does not appear in
   `generated/registry.yaml`. `docs/LEAN_OUTSTANDING_2026-10-15.md:190` already flagged this. Three places cite it by
   name:
   - DESIGN 11.242;
   - `docs/COHERENCE_FIRST_FOUNDATION.md:210`;
   - `docs/LEAN_ATLAS_2026-11-07.md:924`.

   Registering it is optional (O1).

4. **Nothing frozen blocks the edits (MEASURED).**
   - The only frozen Lean modules are the four listed in `Foundation/FrozenRootFlags.lean:9-12`: `EngineRuntimeBridge`,
     `CycleWinding`, `CycleBarrier` and `FluidPacket`. They are pinned in program/packets, and none mentions the
     product.
   - No product-capital Lean file has a sha256 in `program/packets/*.json`.
   - Every sha256 pin of a capital-family Lean file in Work specs is already stale against the current tree. I checked
     6 pins in 5 Works. Works are judged on Git blobs at their own commits (`foundationctl:4135-4143`), not on the
     working tree.
   - No registry claim (`program/claims`, 21 files) and no organ (`program/architecture/living_mind.json`) mentions
     capital.
   - No v15/v14/v05 organism code computes the product. The only `capital` hit in the organism directories I grepped
     is `v05/canon_metrics.py`.

5. **Where the product is still presented as the capital of record or as climbing (ASSERTED; one WRONG):**

   | file:line | statement |
   |---|---|
   | `Capital.lean:4-6` | "the quantity the whole program ascends" |
   | `CertifiedCoherenceGrowth.lean:135-136` | "the canonical coherence capital `C = Iphi * rho`" |
   | `Ascent.lean:22-23` | lists the product's capital-ascent as STILL FRONTIER |
   | `COHERENCE_FIRST_FOUNDATION.md:195-202` | §4 Definition, and Theorem L stated for the product |
   | `COHERENCE_FIRST_FOUNDATION.md:404, 406` | ledger rows |
   | `OPEN_DERIVATIONS.md:88-90` | **WRONG**: calls the product ascent "PROVEN-CONDITIONAL on A1–A10", contradicting the circularity on record |
   | `README.md:75`, `ARCHITECTURE.md:153` | "capital C" |
   | Lab `physics.js:228` | the product is labelled "coherence capital" |
   | `living_mind_paper/02:70-75`, `03:93-97` | "the functional the substrate climbs" |

   `02_substrate_physics.md:72-73` also overstates: it says `capital_deriv` and `capital_le_of_le` show "the product is
   monotone in each" factor. `capital_deriv` is the product rule. Monotonicity in one factor needs the other factor
   to be nonnegative, and `capital_le_of_le` is a bound.

6. **Five research-backlog items build on compensated product capital and cannot be marked (MEASURED).**
   - The items are RSCH-01dd821b0ee0dffeb653 (P0), RSCH-3ece630d13f4df636e15 (P0), RSCH-f8179b7bb8196d87ec69 (P0),
     RSCH-5f2932d5c9d0881f12e7 (P0) and RSCH-097da0f4fb49c53453f1 (P1).
   - Each record's `content_sha256` covers the whole record, and `proposal_id` is derived from that hash
     (`experiments/lm_core/command_center/research_backlog.py:74-87`).
   - The schema fixes `status` to the single value `queued_for_scoping` (`program/schema/research_backlog.schema.json:22`).
   - So retiring them needs an owner decision on process (O3).

---

## 2. What "capital of record" should point to

All rows are PROVED; `generated/registry.yaml` line numbers are given where the declaration is a node.

| role | Lean name | file:line | registry |
|---|---|---|---|
| free capital, definition | `Foundation.Rung0.JointCoherenceAscent.freeCapital` (Σ k cosΔφ − ΣU) | `JointCoherenceAscent.lean:214` | spine-rooted object (`Tools/GenViews.lean`, spineRootedObjects) |
| rooting to the spine | `SpineCoherenceAscent.freeCapital_eq_spine` (free capital = −A_H − ΣU) | `SpineCoherenceAscent.lean:64` | root `spine`, :7950 |
| ascent law | `JointCoherenceAscent.joint_coherence_ascent` | `JointCoherenceAscent.lean:222` | root `rooted`, :3806 |
| ascent on the spine | `SpineCoherenceAscent.coherence_ascent_on_spine` | `SpineCoherenceAscent.lean:98` | root `spine`, :7934 |
| thermal free capital | `ThermalJointCoherenceAscent.thermalCapital` (⟨A⟩ + T·S − ΣU) | `ThermalJointCoherenceAscent.lean:95` | via `SpineNoise.thermalCapital_eq_spine` (`SpineNoise.lean:590`, root `spine`, :8558) |
| thermal ascent | `ThermalJointCoherenceAscent.thermal_joint_coherence_ascent` | `ThermalJointCoherenceAscent.lean:198` | root `rooted`, :9734 |
| amplitude and driven forms | `AmplitudeJointCoherenceAscent.slFreeCapital` (:367), `slDrivenCapital` (:417); `sl_driven_capital_balance` (:424) | `AmplitudeJointCoherenceAscent.lean` | rooted by `SpineStuartLandau.slFreeCapital_eq_spine` (root `spine`, :9286) and `driven_capital_balance_on_spine` (root `rooted`, :9118) |
| reward setting (idealised) | `FiniteNudge.nudgeCapital` (:138), `oneCapital` (:466); `finite_nudge_ascent` (:178), `one_ascent` (:490) | `FiniteNudge.lean` | root `mathematics` (:3126, :3206): **not rooted to the spine** |
| bounds and ledger | `freeCapital_le`, `joint_capital_tendsto` (`JointCoherenceConvergence`); `thermalCapital_le_equilibrium` (`ThermalJointCoherenceAscent.lean:276`, not a node); `thermalCapital_eq_equilibrium_sub_negentropy` (node :9718); `FiniteNudge.Phi_eq_held_add_entropy` | | |

**Caveats to carry with the pointer (from the files' own scope notes).**
- Free capital is a relaxation Lyapunov function: "ASCENT IS NOT SURVIVAL" (`ThermalJointCoherenceAscent.lean:52-56`).
- The deterministic law covers only:
  - phase-only units with identical frequencies;
  - the bulk CLR channel;
  - couplings that stay positive (a hypothesis; `JointCoherenceAscent.lean:29-35`).
- `nudgeCapital` and `oneCapital` are exact Gibbs averages on a finite state set. They carry the `mathematics` flag,
  not `rooted`, and are untested on the organism (DESIGN 11.241).
- The negentropy-calibrated capital of `CoherenceCapitalThermodynamics` is a different quantity, the counter-arrow.
  It is capital-agnostic: any real `capitalChange`, no product (`CoherenceCapitalThermodynamics.lean:40-70`).
- Free capital's first term is "total coupling × coupling-weighted alignment" (`JointCoherenceAscent.lean:25-26`;
  `COHERENCE_FIRST_FOUNDATION.md:219-221`). The retirement therefore retires the composite ρ form, not the idea of
  "alignment × richness".

---

## 3. What must not be broken

| gate or constraint | evidence | what it means for the worklist |
|---|---|---|
| `lake build` (Gate 0, `ci/check.sh:107`) | 119 modules import `Capital.lean`, directly or indirectly (MEASURED) | never delete or rename `Capital.lean`, `capital`, the `UniversalCoherence` names or the downstream modules; doc-comment edits are safe |
| `lake exe gen_views` + root-flag gate (Gates 1-3; `Tools/GenViews.lean:255-268`) | `spine`/`rooted` nodes must reach a spine object; `mathematics`, `controller`, `scaffold` and `unrooted` are unchecked; `FrozenRootFlags` entries must name real nodes without in-file flags | needed only if a `NodeMeta` changes (title, root flag, new node). Comment-only edits leave `registry.yaml` unchanged |
| `foundationctl render`, then `render --check` (Gate 7, `ci/check.sh:125-137`) | `generated/living_mind_inventory.json` records sha256 per file for 22,828 paths. It covers all of `Foundation/`, `experiments/lm_core/` and `program/`, `LIVING_MIND.md`, `STATE.md`, `docs/living_mind_paper/*` and 96 `docs/` files in all. It does not cover `docs/COHERENCE_FIRST_FOUNDATION.md`, `README.md` or `ARCHITECTURE.md` (MEASURED) | after any edit in those trees, re-render and commit the views; run `render --check` regardless |
| `foundationctl check --strict` | event `content_sha256` is verified (`foundationctl:7723-7725`); registry declarations are parsed (`foundationctl:2841-2856`) and cited by the work registry | do not edit `program/events/*` or work objects; keep the declaration name `capital_both_required` |
| hypothesis definitions | `definition_sha256` covers id, domain, kind, statement, claim_ceiling, strongest_falsifier and the parent/competing ids (`command_center/research_hypotheses.py:30-39,151`) | LMHYP-0031/0044/0045/0046 stay as they are |
| research backlog | `content_sha256` and a derived `proposal_id` (`command_center/research_backlog.py:74-87`) | the 5 product-capital items cannot be edited |
| frozen modules | `FrozenRootFlags.lean:4-12` | none is in the product family; nothing to do |
| vendored, sha-checked instruments | `v03/canon_metrics.py` sha `ab6c26c1…`, asserted by `v03/smoke_test.py:20`, `thesis_capital/quotient_capital.py:43` and `replay_v03.py:93` / `replay_v05.py:108`; `substrate_hybrid/.../rust/src/fields.rs` pinned in `source_pins.json:16` (matches) | do not touch. The Lab imports `quotient_capital`, so a `canon_metrics.py` edit would break the Lab too |
| content-addressed Work objects | `program/living_mind/work_objects/<work>/<kind>/<sha>.json` | LEAVE |

---

## 4. Retirement worklist

**Standard MARK wording (Markdown):**

> **Retired 2026-11-11 (v15 DESIGN 11.242).** The product C = I_φ·ρ is not the program's capital of record, and no new
> claim rests on it. The capital of record is free capital (`JointCoherenceAscent.freeCapital`; on the spine
> `SpineCoherenceAscent.freeCapital_eq_spine`; thermal form `thermalCapital`), whose ascent is proved
> (`joint_coherence_ascent`, `coherence_ascent_on_spine`, `thermal_joint_coherence_ascent`).

**Standard MARK wording (Lean, one line inside the module's header block comment, placed after its title line):**

```
RETIRED 2026-11-11 (v15 DESIGN 11.242): the product `C = I_φ·ρ` used in this file is not the program's capital of
record and no new claim rests on it; the capital of record is free capital (`JointCoherenceAscent.freeCapital`,
`ThermalJointCoherenceAscent.thermalCapital`). The statements here stay true as stated.
```

### 4a. Lean (`Foundation/Rung0_Substrate/`)

| # | file:line | kind | action | proposed text / note |
|---|---|---|---|---|
| L1 | `Capital.lean:2-6` | doc statement (capital of record) | **REWORD** | see 4f, text 1 |
| L2 | `Capital.lean:23-26` | doc statement (product ascent called frontier) | **REWORD** | see 4f, text 2 |
| L3 | `Capital.lean:34-36` | definition `capital` | **REWORD** (docstring only; keep the name) | old: ``/-- Coherence capital `C = I_φ · ρ`: phase alignment times structural richness.`` new: ``/-- The canon product `C = I_φ · ρ`: phase alignment times structural richness (retired as capital of record 2026-11-11, v15 DESIGN 11.242).`` |
| L4 | `Capital.lean:41, 45, 50, 61`; nodes `:69-82` | theorems `capital_eq_zero_iff`, `capital_both_required`, `capital_deriv`, `capital_le_of_le` | **LEAVE** | true algebra; `capital_both_required` is cited by `work_registry.json:993`. Optional root reflag: O2 |
| L5 | `UniversalCoherenceProduction.lean:1-4` | doc statement (module header) | **MARK** | Lean standard line, inserted after line 2 |
| L6 | `UniversalCoherenceProduction.lean:49-67` | definitions `depthMultiplier`, `nestedStructuralRichness`, `npdStructuralRichness`, `nestedCapital`, `npdCapital` | **LEAVE** | header mark covers them |
| L7 | `UniversalCoherenceProduction.lean:142-225, 379-427`; nodes `:545-578` | conditional product-ascent theorems | **LEAVE** | correctly scoped as conditional (finding 2) |
| L8 | `UniversalCoherenceProduction.lean:215` | theorem `positive_capital_does_not_force_nonnegative_derivative` | **LEAVE**; optionally register (O1) | the ruling's main citation; not a node |
| L9 | `UniversalCoherenceProduction.lean:543` | stale comment | **REWORD** (housekeeping, not retirement) | old: `/-! ## Bounded theorem-DAG proposals (not registered by this scratch artifact) -/` new: `/-! ## Theorem-DAG nodes (registered; see generated/registry.yaml) -/`. They are registered: `registry.yaml:10078-10126` |
| L10 | `Ascent.lean:22-23` | doc statement (product ascent listed as STILL FRONTIER) | **REWORD** | see 4f, text 3 |
| L11 | `CertifiedCoherenceGrowth.lean:135-136` | definition docstring of `stateCapital` ("canonical coherence capital") | **REWORD** | old (lines 135-136): ``/-- Lift arbitrary phase-alignment and structural-richness state observables to the canonical`` / ``coherence capital `C = Iphi * rho`. -/`` new: ``/-- Lift arbitrary phase-alignment and structural-richness state observables to the canon product`` / ``` `C = Iphi * rho` (retired as capital of record 2026-11-11, v15 DESIGN 11.242). -/``` |
| L12 | `CertifiedCoherenceGrowth.lean:5-7` | doc statement (header: "owns ... coherence capital") | **MARK** | Lean standard line after line 3 |
| L13 | `OscillatoryCoherenceCapitalGrowth.lean:1-5` | doc statement + product ascent with fixed richness (nodes `:731, :739`, "SYSTEM CAPITAL ASCENT") | **MARK** | Lean standard line, plus: `With richness fixed per epoch the product is a constant times the energy reserve, so its ascent here is the energy descent.` |
| L14 | `OscillatoryStructuralCapitalGrowth.lean:1-3` | doc statement + product ascent law at NPD boundaries (nodes `:369, :378`) | **MARK** | Lean standard line |
| L15 | `PersistenceQualifiedRichness.lean:1-3, 12-13` | doc statement + compensated product law (node `:210`) | **MARK** | Lean standard line |
| L16 | `OscillatorLearningRealizationBridge.lean:20-22, 192-196` | definition `coherenceCapital` (product of energy reserve and nested richness) + node `:578` ("derived nondecreasing coherence capital") | **MARK** | Lean standard line in the header |
| L17 | `ThermalEpochCapitalLegality.lean:1-5` | doc statement (product-rule compensation legality) | **MARK** | Lean standard line |
| L18 | `ProtectedSubspaceGrowth.lean:10-13` (node `:279`); `NurseryGrowthCertificate.lean:233, 243`; `PhysicalNurseryGrowthRefinement.lean:126-131, 252, 315, 505` (node `:1346`); `CalibratedDeviceLearningBridge.lean:447`; `OscillatorySystemRealization.lean:770-803` | product via `stateCapital` used as the "physical capital" in the Nursery commit legality (controller/scaffold layer) | **LEAVE**; optional header MARK | conditional interfaces, not wired to the organism (`lean_correspondence/G5_successor/test_ThermalEpochCapitalLegality.py:314-319`) |
| L19 | `OscillatoryPrimitiveGeneration.lean:198-203` | theorem re-exporting the counterexample | **LEAVE** | supports the retirement |
| L20 | `JointCoherenceAscent.lean:3-5, 29-32`; `ThermalJointCoherenceAscent.lean:51`; `JointCoherenceAscentExtensions.lean:62`; `FiniteNudge.lean` header | doc statements that already exclude the composite | **LEAVE** | optional: append "(retired as capital of record 2026-11-11)" after "NOT the canon composite" at `JointCoherenceAscent.lean:29` |
| L21 | `LaSalle.lean:72-73` | editorial note (`I_φ ↔ −H`) | **LEAVE** | |
| L22 | `PhaseAlignmentInstantiation.lean`; `NestedDepth.lean`; `NestedDepthProgress.lean` | factors (I_phase, NPD) | **LEAVE** | still valid observables; not capital |
| L23 | `CoherenceCapitalThermodynamics.lean` | capital-agnostic second-law ledger | **LEAVE** | not the product |
| L24 | `AmplitudeJointCoherenceAscent.lean:467`; `JointCoherence*.lean` node `paper :=` fields citing "§4 Theorem L" | citations | **LEAVE** | stay valid if §4 is reworded as in D2; changing them would regenerate `registry.yaml` |

### 4b. Program registry (`program/`)

| # | path:line | kind | action |
|---|---|---|---|
| P1 | `program/claims/*.json` (21), `program/architecture/living_mind.json` (organs), `program/living_mind/{evidence,formal_candidates,intake}.json`, `program/policy.json` | — | NOT FOUND: no mention of capital; nothing to do |
| P2 | `program/packets/LM-CORE-RIG.json:110-128` | packet scope path list (`UniversalCoherenceProduction.lean`, `CertifiedCoherenceGrowth.lean`, `ThermalEpochCapitalLegality.lean` …; no sha) | **LEAVE** |
| P3 | `program/events/*` (10 events mention capital: QC-1 and SSC registration, reviews, decisions) | historical record, content-hashed | **LEAVE** |
| P4 | `program/living_mind/work_objects/**` (QC-1 lmw2-7429dc4b…; meter v2 lmw2-8f4f3e1a…; NPDP lmw2-8ac6a0b4…; SSC lmw2-79f10c9b… / lmw2-a2813026…; v03 lmw2-9ffaf12f…; joint ascent lmw2-dcf6172a…; extensions lmw2-40d6f0a1…; amplitude lmw2-80be22fc…; universal coherence lmw2-a0b6ff15…; lmw2-05195ba3…, lmw2-49942a79…, lmw2-d8550cec…) | registered Works and Decisions, content-addressed | **LEAVE** |
| P5 | `program/living_mind/work_registry.json:993` | registry entry citing `Foundation.Rung0.capital_both_required` | **LEAVE**; keep the declaration name |
| P6 | `program/research_backlog/RSCH-01dd821b0ee0dffeb653.json:41-42,54`; `RSCH-3ece630d13f4df636e15.json:29,45,57-58`; `RSCH-f8179b7bb8196d87ec69.json:69`; `RSCH-5f2932d5c9d0881f12e7.json:13,34,37`; `RSCH-097da0f4fb49c53453f1.json:40` | queued proposals whose success criteria are compensated product-capital laws ("hostile-test the case where rho rises but I times rho falls") | **LEAVE** (cannot edit); owner decision O3 |
| P7 | `program/imports/living_mind/**` | historical custody | **LEAVE** |

### 4c. Documents

| # | file:line | kind | action | proposed text |
|---|---|---|---|---|
| D1 | `docs/COHERENCE_FIRST_FOUNDATION.md:195-198` | doc statement (§4 Definition: the product is "coherence capital") | **REWORD** | see 4f, text 4 |
| D2 | `docs/COHERENCE_FIRST_FOUNDATION.md:200-202` | doc statement (Theorem L stated for the product) | **REWORD** | see 4f, text 5 |
| D3 | `docs/COHERENCE_FIRST_FOUNDATION.md:404` | ledger row | **REWORD** | old status cell: `**OPEN** — the 2024 proof is circular (A10.2)` new: `**RETIRED 2026-11-11** (not the capital of record; not pursued; the 2024 proof is circular, A10.2)` |
| D4 | `docs/COHERENCE_FIRST_FOUNDATION.md:406` | ledger row | **REWORD** | old: `the Fiedler channel and a gradient of the canon composite remain **open**` new: `the Fiedler channel remains **open**; a gradient of the retired canon composite is not pursued` |
| D5 | `docs/COHERENCE_FIRST_FOUNDATION.md:509-511` (§9, "native coherence capital ($I_\varphi$ / PLV / capital)") | doc statement | **MARK** | after the quoted block: `*(2026-11-11: the product capital named here is retired as capital of record; z = 4 as the capital maximum was refuted on 2026-07-06, docs/living_mind_paper/10_validation_ledger.md:56.)*` |
| D6 | `docs/COHERENCE_FIRST_FOUNDATION.md:207-224, 253-254` | status bullets (already "NOT PROVEN", "Not covered: the canon composite") | **LEAVE** | consistent |
| D7 | `docs/OPEN_DERIVATIONS.md:88-90` | doc statement, **WRONG** | **REWORD** | see 4f, text 6 |
| D8 | `docs/LT_MAP.md:58` | register map row (LT-01 "PROVED … master chain") | **MARK** | append to the summary cell: ` — product retired as capital of record 2026-11-11; Thm 7.1 ascent circular` |
| D9 | `docs/MIGRATION_PLAN.md:32-33` | plan rows N-THM-L / N-LT01-ASCENT ("proven-on-paper", "proven-CONDITIONAL", ⏳) | **MARK** | status cell of both rows: `RETIRED 2026-11-11 for the product (Thm 7.1 circular); free-capital form PROVEN: joint_coherence_ascent` |
| D10 | `docs/LEAN_ATLAS_2026-11-07.md:85` | doc statement | **REWORD** | old: ``**capital** (`Capital`: C = I_φ·ρ;`` new: ``**capital** (`Capital`: C = I_φ·ρ, retired as capital of record 2026-11-11;`` |
| D11 | `docs/LEAN_ATLAS_2026-11-07.md:388` | file table row | **REWORD** | scope cell old: `a definition; header dated 2026-07-02` new: `a definition; retired as capital of record 2026-11-11 (DESIGN 11.242)` |
| D12 | `docs/ROOTING_STATUS_2026-10-14.md:127` | rooting plan (CAPITAL family "rootable after capital C = I_φ·ρ is stated over `State`") | **REWORD** | status cell new: `product capital retired 2026-11-11 (DESIGN 11.242): rooting of the product family is not owed; CoherenceCapitalThermodynamics (capital-agnostic) stays rootable` |
| D13 | `docs/LEAN_OUTSTANDING_2026-10-15.md:329` | action item ("it also unlocks the canon capital C = I_phi * rho") | **REWORD** | old: `(it also unlocks the canon capital C = I_phi * rho)` new: `(the canon product C = I_phi * rho it would also unlock is retired, 2026-11-11)` |
| D14 | `docs/LEAN_OUTSTANDING_2026-10-15.md:190` | finding (counterexample unregistered) | **LEAVE** | supports O1 |
| D15 | `docs/living_mind_paper/02_substrate_physics.md:22, 70-75, 294`; `03_theorem_stack.md:23, 93-97, 229`; `04_learning_ep.md:28`; `05_memory_criticality.md:6`; `07_drive_forces.md:6, 285`; `08_architecture.md:34`; `10_validation_ledger.md:38, 56` | paper draft: notation lines and "the functional the substrate climbs" | **MARK** the top of 02 and 03 (standard Markdown line); leave the rest for the paper pass the owner announced. Also note 02:72-73 for the paper pass (finding 5) | |
| D16 | `README.md:75` | doc statement | **REWORD** | old: `oscillator, coupling, capital C, CLR, coherence ascent` new: `oscillator, coupling, free capital (product C retired), CLR, coherence ascent` |
| D17 | `ARCHITECTURE.md:153` | doc statement | **REWORD** | old: `oscillator, coupling, capital C, CLR (A_K), Coherence Theorem (L)` new: `oscillator, coupling, free capital (product C retired), CLR (A_K), Coherence Theorem (L)` |
| D18 | `ARCHITECTURE.md:112-113, 120` | design rationale (LaSalle "needed for Theorem L"; "LT-01 (capital product)") | **LEAVE** | historical; LaSalle is now built (`LaSalle.lean`) |
| D19 | `SCAFFOLD_STATUS.md:33, 65, 67` | 2026-06-20 status snapshot | **LEAVE** (optional standard MARK at the top) | |
| D20 | `docs/LIVING_MIND_ARCHITECTURE_2026-07-06.md:253, 374-379, 598, 789, 899, 928, 3980`; `docs/EXP_Z4_EMERGENCE_SPEC.md`; `docs/Z4_*`; `docs/KEYSTONE_Z4_PREREG_DRAFT_2026-06-24.md`; `docs/NPD_*`; `docs/LT_1_20_REVIEW.md:18, 57`; `docs/reviews/**`; `docs/intake/**`; other dated docs in `files.txt` | historical record | **LEAVE** | |

### 4d. Experiments (`experiments/lm_core/`)

| # | path:line | kind | action | proposed text |
|---|---|---|---|---|
| E1 | `nursery_gate_v0/v15/DESIGN.md:27920-27980` (11.242) | historical record (the ruling) | **LEAVE** | qualify ":27955 'nowhere proved'" in a later entry (O4) |
| E2 | `nursery_gate_v0/lab/web/js/views/physics.js:228` | meter display label | **REWORD** | old: `["C = I_phase · ρ", c.full_C, "coherence capital"]` new: `["C = I_phase · ρ", c.full_C, "canon product (retired as capital of record)"]` |
| E3 | `nursery_gate_v0/lab/web/js/explain.js:90` | doc statement in the Lab | **REWORD** | old: `and <strong>capital C = I_phase · ρ</strong> (the product rule is proven; β = 0.1 is a postulate)` new: `and the canon's product <strong>C = I_phase · ρ</strong> (retired as the capital of record on 2026-11-11; the product rule is proven; β = 0.1 is a postulate)` |
| E4 | `nursery_gate_v0/lab/web/learn/07-clr.md:59` | doc statement | **REWORD** | old: `- the capital C = I_phase · ρ.` new: `- the canon's product C = I_phase · ρ (retired as the capital of record on 2026-11-11; the program's capital is free capital, Σ K cos Δθ − Σ U(K)).` |
| E5 | `lab/engine/observables.py:11-14, 26`; `lab/server.py:256-257`; `lab/web/js/views/observatory.js:415, 451`; `lab/README.md:61`; `07-clr.md:61-69` | meter code and honest notes | **LEAVE** | data keys and existing caveats |
| E6 | `nursery_gate_v0/thesis_capital/**` (QC-1 instrument + artifacts) | meter code, registered | **LEAVE** | |
| E7 | `meter_v2/**` | meter code, registered | **LEAVE** | |
| E8 | `ssc/**` | registered instrument (not the product; cites it as background, `PREREG.md:8-12`) | **LEAVE** | |
| E9 | `nursery_gate_v0/v03/canon_metrics.py:13, 500-613`; `v04/`, `v05/canon_metrics.py`; `v03/{instrument,gate,smoke_test}.py`; `v03/DESIGN.md`; `PROVENANCE.md` | meter code, vendored and sha-checked | **LEAVE** | |
| E10 | `substrate_hybrid/rr03_b15_oscillator_readout_v1/rust/src/fields.rs:905-930` (CAG gate on a product-capital proxy) | frozen vendored code (sha pin matches) | **LEAVE** | |
| E11 | `theory/joint_ascent/README.md:14-16, 36-46` | theory record | **LEAVE** | already separates free capital from the composite |
| E12 | `nursery_gate_v0/lean_correspondence/G5_successor/test_ThermalEpochCapitalLegality.py:318` + `rows_*.json` | audit artifact ("Capital C = I_phi * rho (canon)") | **LEAVE** | editing the generator without re-running would desync it from the recorded rows |
| E13 | `hypotheses/LMHYP-0031.json:75`; `LMHYP-0044/0045/0046.json:15` | hypothesis records (already exclude the composite) | **LEAVE** | sha-bound |
| E14 | `research_manifests/*.json`; `reconciliation/v2_receipts/**`; `formalization/**`; `reviews/PAS_FORMAL_BRIDGE_REFEREE_2026-08-11.md`; `intake/OSCILLATORY_SYSTEM_REALIZATION_2026-08-27.md` | historical record | **LEAVE** | |
| E15 | `nursery_gate_v0/README.md:51` | historical description of v0.3 | **LEAVE** | |

### 4e. Generated views and certs

| path | action |
|---|---|
| `generated/registry.yaml` (product nodes at :774, :4718-4870, :5158, :5494-5542, :5702, :9710, :10078-10126, :10518-10534) | **LEAVE**: auto-generated ("DO NOT EDIT", line 1); changes only through gen_views |
| `generated/living_mind_inventory.json`, `living_mind_status.md`, `program_status.md`, `program_graph.json` | **LEAVE**: regenerate with `foundationctl render` |
| `certs/z4_capital/**` | **LEAVE**: historical (z = 4 capital-max refuted) |

### 4f. Exact old and new text for the longer rewordings

**1. `Capital.lean:2-6`**

Old:
```
Rung 0 (substrate) — Coherence capital  C = I_φ · ρ  (the LT-01 product structure).

This is the quantity the whole program ascends — phase alignment `I_φ` ("how synchronized") times
structural richness `ρ` ("how much structure sustains it"). It is the bottom of the derivation
chain (the CLR is the mechanism that climbs it).
```
New:
```
Rung 0 (substrate) — the LT-01 product  C = I_φ · ρ  (RETIRED as capital of record, 2026-11-11).

The canon's product of phase alignment `I_φ` ("how synchronized") and structural richness `ρ`
("how much structure sustains it"). RETIRED 2026-11-11 (v15 DESIGN 11.242): it is not the program's
capital of record and no new claim rests on it. The capital of record is free capital
(`JointCoherenceAscent.freeCapital`, on the spine `SpineCoherenceAscent.freeCapital_eq_spine`; thermal
form `ThermalJointCoherenceAscent.thermalCapital`), whose ascent is proved (`joint_coherence_ascent`,
`coherence_ascent_on_spine`, `thermal_joint_coherence_ascent`). The algebra below stays true and stays
in the build: many modules import this file.
```

**2. `Capital.lean:23-26`**

Old:
```
  unconditionally on the real Kuramoto system (`kuramoto_converges_to_PLMs`, axiom basis = the
  blessed three, no sorryAx). What keeps the CAPITAL form frontier is NOT LaSalle: it is the
  `I_φ ↔ −H` bridge + the composite ρ spectral machinery + the amplitude/drive sectors under the
  A1–A10 legality conditions (canon Thm 7.1 itself was found CIRCULAR — see Ascent.lean/STATE.md).
```
New:
```
  unconditionally on the real Kuramoto system (`kuramoto_converges_to_PLMs`, axiom basis = the
  blessed three, no sorryAx). The CAPITAL form for this product is no longer a frontier: the product
  was retired as capital of record on 2026-11-11 (v15 DESIGN 11.242) and its ascent is not pursued
  (canon Thm 7.1 is CIRCULAR, see Ascent.lean; positivity alone forces nothing,
  `positive_capital_does_not_force_nonnegative_derivative`). Ascent is proved for free capital.
```

**3. `Ascent.lean:22-23`**

Old:
```
PLM-convergence is UNCONDITIONAL for the real system. STILL FRONTIER: (iii) the `I_φ ↔ −H` bridge
turning energy-descent into CAPITAL-ascent (the composite ρ machinery + amplitude/drive sectors).
```
New:
```
PLM-convergence is UNCONDITIONAL for the real system. NOT PURSUED: (iii) the `I_φ ↔ −H` bridge to
the product C = I_φ·ρ, retired as capital of record 2026-11-11 (v15 DESIGN 11.242). The capital that
ascends is free capital (`JointCoherenceAscent.joint_coherence_ascent`).
```

**4. `COHERENCE_FIRST_FOUNDATION.md:195-198`**

Old:
```
**Definition.** Coherence capital $C = I_\varphi \cdot \rho$, where $I_\varphi$ is the
amplitude-weighted phase alignment ("how synchronized") and $\rho$ is the structural
richness ("how much structure sustains it"). Both are required: a synchronized but
disconnected system has $C=0$; a richly connected but incoherent one has $C=0$.
```
New:
```
**Definition (capital of record, from 2026-11-11).** Free coherence capital
$\mathcal C=\sum_e K_e\cos\Delta\varphi_e-\sum_e U(K_e)$ (`JointCoherenceAscent.freeCapital`; on the spine
$-A_H-\sum_e U(K_e)$, `freeCapital_eq_spine`), with thermal form $\langle A\rangle+TS-\sum U$ (`thermalCapital`).
Its first term is total coupling times coupling-weighted alignment: alignment × richness, net of a
maintenance cost.

*Retired (v15 DESIGN 11.242, 2026-11-11):* the canon product $C = I_\varphi \cdot \rho$ ($I_\varphi$ the
amplitude-weighted phase alignment, $\rho = N_{\rm active}\bar K B_{fb}(1+\beta\,\mathrm{NPD})$) is not the capital of
record, and no new claim rests on it. Its algebra (`Capital.lean`) stays proved.
```

**5. `COHERENCE_FIRST_FOUNDATION.md:200-202`**

Old:
```
**Theorem L (Coherence ascent).** Under legality (coherence floor, drift ceiling, energy
descent, noise bound), $\dfrac{dC}{dt} \geq 0$, and legal trajectories converge to
**phase-locked modes (PLMs)** — the attractors.
```
New:
```
**Theorem L (Coherence ascent).** Along the joint phase + bulk-CLR flow with positive couplings,
$d\mathcal C/dt \geq 0$ for the free capital (`joint_coherence_ascent`, `coherence_ascent_on_spine`; with noise
`thermal_joint_coherence_ascent`), and the phase flow converges to **phase-locked modes (PLMs)**, the
attractors. The canon's statement for the retired product, under legality conditions A1–A10, is
circular as proved (below).
```
This restates the spine's headline law, so the owner should approve it. The status bullets that follow (lines 204-254)
already say all of this, so nothing else in §4 needs to change.

**6. `OPEN_DERIVATIONS.md:88-90`**

Old:
```
- **The ascent law `dC/dt ≥ 0`** (Theorem L / LT-01 Thm 7.1) — PROVEN-CONDITIONAL on A1–A10 + S1 +
  near-synchrony, and Lean-gated on **LaSalle** (not yet in mathlib). The unconditional version is a
  frontier. *This is why `Capital.lean` proves only the algebra and leaves the ascent law frontier.*
```
New:
```
- **The ascent law `dC/dt ≥ 0`.** For the canon product (LT-01 Thm 7.1) the 2024 proof is CIRCULAR
  (A10.2 assumes it), and the product is RETIRED as capital of record (2026-11-11, v15 DESIGN 11.242).
  For free capital it is PROVEN in Lean (`joint_coherence_ascent`, `coherence_ascent_on_spine`,
  `thermal_joint_coherence_ascent`); LaSalle is built in-tree (`LaSalle.lean`).
```

---

## 5. Decisions for the owner (optional, each with its gate cost)

- **O1. Register the counterexample as a node.** Add a `NodeMeta` for
  `positive_capital_does_not_force_nonnegative_derivative` in `UniversalCoherenceProduction.lean`, with `kind := .proven`
  and `root := .mathematics`: it is pure real algebra.
  - The ruling's main citation would then be in the registry.
  - Cost: `registry.yaml` node_count goes from 1,671 to 1,672; run gen_views and render.
- **O2. Reflag six pure-algebra product nodes from `.unrooted` to `.mathematics`.**
  - The nodes: `capital_both_required`, `capital_deriv`, `capital_le_of_le` (`Capital.lean:70, 75, 80`) and
    `capital_deriv_nonneg_of_sector_rates`, `nestedCapital_mono`, `weightedAggregate_deriv_nonneg`
    (`UniversalCoherenceProduction.lean:546, 551, 576`).
  - Their statements are real algebra over `capital := Iφ * ρ`.
  - `unrooted` means "rooting OWED (the worklist)" (`Foundation/Meta.lean:43-44`), which the retirement removes.
  - The root-flag gate does not check `.mathematics`.
  - Cost: gen_views and render.
  - The other 11 product-family nodes flagged `unrooted` are realization interfaces. I would leave their flags and
    mark ROOTING_STATUS instead (D12).
- **O3. The five P0/P1 research-backlog proposals on compensated product capital** (P6). They cannot carry a
  retirement mark under the current schema and hash rules. Options:
  - (a) leave them and note in a DESIGN entry that they must not be scoped on the product;
  - (b) a schema change that allows a `withdrawn` status;
  - (c) a superseding record kind.
- **O4. Qualify DESIGN 11.242's wording in a later entry.** Change "the ascent is nowhere proved for the product" to
  "the product's ascent is proved only under premises that supply the richness rate's sign (or freeze it); it is not
  proved without conditions (`positive_capital_does_not_force_nonnegative_derivative`) nor from the program's
  dynamics". Finding 2 lists the five theorems.

---

## 6. Contradictions and misses

| item | label |
|---|---|
| `OPEN_DERIVATIONS.md:88-90` calls the product ascent "PROVEN-CONDITIONAL on A1–A10". `Ascent.lean:4-8` and the canon paper `01_coherence_capital_product_theorem.md:740` show the proof assumes the ascent (A10.2) | WRONG |
| `MIGRATION_PLAN.md:32-33` lists Thm 7.1 as "proven-CONDITIONAL" and Theorem L as "proven-on-paper", awaiting LaSalle. LaSalle is built in-tree, and Thm 7.1 is circular | stale (ASSERTED) |
| `living_mind_paper/02_substrate_physics.md:72-73`: "the product is monotone in each" factor, from `capital_deriv` / `capital_le_of_le` | overstated |
| `UniversalCoherenceProduction.lean:543` says its nodes are "not registered"; they are (`registry.yaml:10078-10126`) | stale comment |
| `positive_capital_does_not_force_nonnegative_derivative` is cited in the ruling, the spine doc and the atlas, but is not a registry node | MEASURED |
| `thermal_joint_coherence_ascent` (capital of record) is downstream of `Capital.lean` in the import graph | MEASURED; logical use NOT FOUND by grep |
| No registry claim, packet statement, organ, mechanism (`experiments/lm_core/mechanisms.json`) or evidence ledger treats the product as capital | NOT FOUND |

## 7. What I did not do

- I did not build Lean. "Build-only dependency" in finding 1 is from grep, not from `#print axioms` or a
  declaration-use extraction.
- I did not run `foundationctl check --strict` or `render --check`. The gate notes come from reading `foundationctl`,
  `ci/check.sh` and `Tools/GenViews.lean`.
- I did not sweep the parent corpus. The other retirement worker covers the papers. For reference, the canon
  definition is at `.../papers/current/lattice_theory/canon/v4_2026-02-14/01_coherence_capital_product_theorem.md:186`
  (Def 2.1) and :725-743 (Thm 7.1 and its proof), and the original meter is
  `.../coherence_lattice/metrics/canon_metrics.py`.
- I did not check every dated doc in `files.txt` (78 paths outside the inventory, plus 221 others) line by line. They
  are classified LEAVE as historical by filename date and location.

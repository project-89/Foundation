/-
gen_views — regenerates `generated/registry.yaml` from the COMPILED environment, and ENFORCES the
anti-drift invariant: every `proven` node's transitive axiom basis must be ⊆ AXIOM_ALLOWLIST.txt
with no `sorryAx`. The YAML registry is a *report*, never a source (ARCHITECTURE.md §1).

  1. import Foundation → every node module is in the Environment.
  2. scan the env for constants of type `Foundation.Meta.NodeMeta`; evalExpr each.
  3. `Lean.collectAxioms node.decl` → transitive axiom basis; flag hasSorry / offlist.
  4. emit `generated/registry.yaml` (sorted by decl for byte-stability).
  5. GATE: if any `proven` node has a sorry or an off-allowlist axiom → exit 1 (CI red).
  6. GATES: rung-monotonicity (no cross-rung leaks) and root flags (every node flagged; `spine`/`rooted` claims
     reach a spine-rooted object).

CI then runs `lake exe gen_views && git diff --exit-code generated/`: a hand-edit, a Lean change
without regenerating, or a fake `proven` all fail the build.
-/
import Lean
import Foundation
open Lean Meta

namespace GenViews

/-- non-comment, non-empty lines of the allowlist, as `Name`s. -/
def parseAllowlist (s : String) : List Name :=
  s.splitOn "\n" |>.filterMap fun line =>
    let t := line.trim
    if t.isEmpty || t.startsWith "#" then none else some t.toName

def rootStr : Foundation.Meta.Root → String
  | .spine => "spine" | .rooted => "rooted" | .controller => "controller"
  | .mathematics => "mathematics" | .scaffold => "scaffold" | .unrooted => "unrooted"
  | .unflagged => "unflagged"

def kindStr : Foundation.Meta.NodeKind → String
  | .proven => "proven" | .assumed => "assumed" | .empirical => "empirical"
  | .numeric => "numeric" | .frontier => "frontier"

structure NodeRow where
  decl : Name
  rung : Nat
  kind : String
  title : String
  axioms : List Name
  hasSorry : Bool
  offlist : Bool
  root : String := "unflagged"
  imports : List String := []
  /-- The flag written in the node's own module (before the frozen-module table). -/
  inFileRoot : String := "unflagged"

/-- evalExpr the `NodeMeta` value of a registered node. -/
unsafe def getNodeMeta (n : Name) : MetaM Foundation.Meta.NodeMeta :=
  evalExpr Foundation.Meta.NodeMeta (mkConst ``Foundation.Meta.NodeMeta) (mkConst n)

/-- scan the environment for all `NodeMeta` constants and compute their axiom bases. -/
unsafe def scan (allow : List Name) : MetaM (List NodeRow) := do
  let env ← getEnv
  let mut rows : List NodeRow := []
  for (n, ci) in env.constants.toList do
    if (`Foundation).isPrefixOf n && ci.type.isConstOf ``Foundation.Meta.NodeMeta then
      let nm ← getNodeMeta n
      -- skip the `Inhabited`-default record (no real decl); real nodes always name a decl.
      if nm.decl != Name.anonymous then
        let ax ← collectAxioms nm.decl
        let axList := ax.toList
        let hasSorry := axList.contains ``sorryAx
        let offlist := axList.any fun a => !allow.contains a
        -- A node in a FROZEN module takes its root flag from `Foundation.Meta.frozenRootFlags`.
        let root := match nm.root, Foundation.Meta.frozenRootFlags.lookup nm.decl with
          | .unflagged, some r => rootStr r
          | r, _ => rootStr r
        rows := { decl := nm.decl, rung := nm.rung, kind := kindStr nm.kind,
                  title := nm.title, axioms := axList, hasSorry, offlist,
                  root, imports := nm.imports, inFileRoot := rootStr nm.root } :: rows
  return rows

/-! ### Rung-monotonicity gate

A node `N` at rung `r_N` may only DEPEND ON nodes at the SAME-OR-LOWER rung. A transitive
dependency on a HIGHER-rung node is a *cross-rung leak* — the rung ordering is a strict escalation
grid (`Foundation.Meta.Rung`), so a lower-rung result silently borrowing a higher-rung one breaks
the foundational ordering and must fail CI. We walk the constant-dependency graph from each node's
`.decl`, PRUNING at any constant not under the `Foundation` namespace (mathlib/core never reference
our nodes, so there is no path back into a node through them — this also bounds the walk). -/

/-- BFS-walk the constant-dependency graph of `start`, collecting every transitively-referenced
constant under the `Foundation` namespace (recursion pruned at non-`Foundation` constants).
`start` itself is not included. Termination: `seen` never revisits a constant. -/
partial def foundationDeps (env : Environment) (start : Name) : NameSet :=
  let rec go (frontier : List Name) (seen : NameSet) (acc : NameSet) : NameSet :=
    match frontier with
    | [] => acc
    | n :: rest =>
      match env.find? n with
      | none => go rest seen acc
      | some ci =>
        let used := ci.getUsedConstantsAsSet
        let (frontier', seen', acc') :=
          used.foldl (init := (rest, seen, acc)) fun (fr, sn, ac) m =>
            if sn.contains m then (fr, sn, ac)
            else
              let sn := sn.insert m
              if (`Foundation).isPrefixOf m then (m :: fr, sn, ac.insert m)
              else (fr, sn, ac)
        go frontier' seen' acc'
  go [start] (NameSet.empty.insert start) NameSet.empty

/-- A single cross-rung leak: node `decl` (at `rung`) reaches `dep` (at `depRung > rung`). -/
structure RungLeak where
  decl    : Name
  rung    : Nat
  dep     : Name
  depRung : Nat

/-- All cross-rung leaks: a transitive Foundation dependency `dep` of node `N` that is itself a node
decl with `rung(dep) > rung(N)`. -/
def rungLeaks (env : Environment) (rows : List NodeRow) : List RungLeak :=
  let rungOf : NameMap Nat := rows.foldl (init := {}) fun m r => m.insert r.decl r.rung
  rows.foldl (init := []) fun acc r =>
    let leaks := (foundationDeps env r.decl).toList.filterMap fun m =>
      if m != r.decl then
        match rungOf.find? m with
        | some depRung => if depRung > r.rung then some { decl := r.decl, rung := r.rung, dep := m, depRung } else none
        | none => none
      else none
    leaks ++ acc

/-! ### Root-flag gate (rooting program 2026-10-14)

Every node carries an explicit `root` flag (`Foundation.Meta.Root`). A node flagged `spine` or `rooted` claims its
STATEMENT is about the spine. The gate checks the claim: the statement's type must reach, through Foundation
definitions, a SPINE-ROOTED OBJECT, i.e. a Primitive, a spine law, or an object a rooting lemma identifies with one. -/

/-- The spine-rooted objects, each with the rooting lemma that identifies it with a spine law. -/
def spineRootedObjects : List Name := [
  ``Foundation.Rung0.Oscillator, ``Foundation.Rung0.Coupling,                      -- the Primitives
  ``Foundation.Rung0.Spine.energy, ``Foundation.Rung0.Spine.phaseDrift, ``Foundation.Rung0.Spine.clr,
  ``Foundation.Rung0.Spine.ampDrift, ``Foundation.Rung0.Spine.withinCapacity,
  ``Foundation.Rung0.Spine.originalAmpDrift,                                       -- the spine laws
  ``Foundation.Rung0.kuramotoEnergy,                   -- Spine.energy_unit_eq_kuramoto
  ``Foundation.Rung0.Spine.canonPhaseFlow,              -- canon A_φ (directed part included)
  ``Foundation.Rung0.kuramotoGrad,                     -- Spine.phaseDrift_unit_eq_neg_kuramotoGrad
  ``Foundation.Rung0.directPhaseComponent,             -- Spine.canonPhaseFlow_unit_eq_direct
  ``Foundation.Rung0.clrDrift,                         -- Spine.clr_eq_clrDrift
  ``Foundation.Rung0.vonMisesPotential,                -- Spine.clr_is_gradient
  ``Foundation.Rung0.JointCoherenceAscent.energy,      -- SpineCoherenceAscent.energy_unit_eq_bondEnergy
  ``Foundation.Rung0.JointCoherenceAscent.phaseGrad,   -- SpineCoherenceAscent.phaseDrift_unit_eq_neg_phaseGrad
  ``Foundation.Rung0.JointCoherenceAscent.freeCapital, -- SpineCoherenceAscent.freeCapital_eq_spine
  ``Foundation.Rung0.SpineFamiliarity.registerEnergy,  -- SpineFamiliarity.star_energy_eq_register
  ``Foundation.Rung0.localSpawnEnergy,                 -- SpineFamiliarity.localSpawnEnergy_eq_star
  ``Foundation.Rung0.SpineEP.gridUtility,              -- SpineEP.gridUtility_eq_neg_energy
  ``Foundation.Rung0.zeemanEnergy,                     -- SpineDrive.energy_clamp_eq_driven
  ``Foundation.Rung0.zeemanGrad,                       -- SpineDrive.phaseDrift_clamp_free
  -- noise (SpineNoise; tree objects rooted on K >= 0, unit amplitude)
  ``Foundation.Rung0.SpineNoise.boltzmannWeight,
  ``Foundation.Rung0.SpineNoise.gridPartition,
  ``Foundation.Rung0.SpineNoise.gibbsLaw,
  ``Foundation.Rung0.SpineNoise.jumpRate,
  ``Foundation.Rung0.SpineNoise.jumpRates,
  ``Foundation.Rung0.SpineNoise.singleSiteRate,
  ``Foundation.Rung0.SpineNoise.singleSiteRates,
  ``Foundation.Rung0.SpineNoise.edgeRate,
  ``Foundation.Rung0.SpineNoise.gridEdgeRate,
  ``Foundation.Rung0.SpineNoise.cyclicNoiseRates,
  ``Foundation.Rung0.SpineNoise.langevinGenerator,
  ``Foundation.Rung0.SpineNoise.canonLangevinGenerator,
  ``Foundation.Rung0.SpineNoise.gridGenerator,
  ``Foundation.Rung0.SpineNoise.probabilityCurrent,
  ``Foundation.Rung0.SpineNoise.gibbsDensity,
  ``Foundation.Rung0.SpineNoise.thermalCapital,
  ``Foundation.Rung0.SpineNoise.meanClr,
  ``Foundation.Rung0.SpineNoise.torusGibbsLaw,
  ``Foundation.Rung0.SpineNoise.pushedGibbsLaw,
  ``Foundation.Rung0.FiniteNoisyOscillatorThermodynamics.finiteNoisyKuramotoRates,
  ``Foundation.Rung0.SparseNoisyOscillatorThermodynamics.sparseNoisyKuramotoRates,
  ``Foundation.Rung0.FinitePhaseGridGeneratorConsistency.cyclicGridSparseKuramotoRates,
  ``Foundation.Rung0.FinitePhaseGridGeneratorConsistency.finiteGridKuramotoEdgeRate,
  ``Foundation.Rung0.FiniteNoisyOscillatorThermodynamics.finiteKuramotoEnergy,
  ``Foundation.Rung0.DyadicKuramotoGeneratorDynkinBinding.realKuramotoEnergy,
  ``Foundation.Rung0.DyadicKuramotoGeneratorDynkinBinding.periodicKuramotoEnergy,
  ``Foundation.Rung0.SparseKuramotoGibbsLimitBinding.torusKuramotoEnergy,
  ``Foundation.Rung0.SparseKuramotoGibbsLimitBinding.torusKuramotoGibbsPotential,
  ``Foundation.Rung0.SparseKuramotoGibbsLimitBinding.torusHaarKuramotoGibbsLaw,
  ``Foundation.Rung0.SparseKuramotoGibbsLimitBinding.pushedFiniteKuramotoGibbsLaw,
  -- Stuart-Landau (SpineStuartLandau; tree objects rooted on K >= 0, V = Landau; generic-E objects excluded)
  ``Foundation.Rung0.SpineStuartLandau.landau,
  ``Foundation.Rung0.SpineStuartLandau.landauGain,
  ``Foundation.Rung0.SpineStuartLandau.landauEnergy,
  ``Foundation.Rung0.SpineStuartLandau.slSpineEnergy,
  ``Foundation.Rung0.SpineStuartLandau.slLaw,
  ``Foundation.Rung0.SpineStuartLandau.slCanonFlow,
  ``Foundation.Rung0.AmplitudeJointCoherenceAscent.ampAlign,
  ``Foundation.Rung0.AmplitudeJointCoherenceAscent.slEnergy,
  ``Foundation.Rung0.AmplitudeJointCoherenceAscent.slFreeCapital,
  ``Foundation.Rung0.AmplitudeJointCoherenceAscent.slDrivenCapital,
  ``Foundation.Rung0.AmplitudeJointCoherenceAscent.slGradX,
  ``Foundation.Rung0.AmplitudeJointCoherenceAscent.slGradY,
  ``Foundation.Rung0.AmplitudeJointCoherenceAscent.bondPull,
  ``Foundation.Rung0.AmplitudeJointCoherenceAscent.sitePlane,
  ``Foundation.Rung0.slFlow,
  ``Foundation.Rung0.slPotential,
  ``Foundation.Rung0.slPotentialGrad,
  ``Foundation.Rung0.slRadialPotential,
  ``Foundation.Rung0.slRadialGradient,
  ``Foundation.Rung0.slCouplingPotential,
  ``Foundation.Rung0.slCouplingGradient,
  ``Foundation.Rung0.slNormSq,
  ``Foundation.Rung0.slJ,
  ``Foundation.Rung0.rotationResidual,
  ``Foundation.Rung0.directedDiffusiveResidual,
  ``Foundation.Rung0.slResidual,
  ``Foundation.Rung0.slResidualPower,
  ``Foundation.Rung0.slDirectedDiffusiveComponent,
  ``Foundation.Rung0.amplitudeCarrier,
  ``Foundation.Rung0.slQuarterTurn,
  -- SU(2) (SpineSU2; slice-only tree objects excluded)
  ``Foundation.Rung0.SpineSU2.SU2Oscillator,
  ``Foundation.Rung0.SpineSU2.su2Energy,
  ``Foundation.Rung0.SpineSU2.su2Flow,
  ``Foundation.Rung0.SpineSU2.su2CanonFlow,
  ``Foundation.Rung0.SpineSU2.su2Drive,
  ``Foundation.Rung0.SpineSU2.su2WithinCapacity,
  ``Foundation.Rung0.loheRHS,
  -- gauge (SpineGauge; tree objects rooted on unit amplitude, k >= 0; U(1)-image-only objects excluded)
  ``Foundation.Rung0.SpineGauge.Twist,
  ``Foundation.Rung0.SpineGauge.twistedEnergy,
  ``Foundation.Rung0.SpineGauge.twistedPhaseDrift,
  ``Foundation.Rung0.SpineGauge.canonTwistedFlow,
  ``Foundation.Rung0.SpineGauge.holonomy,
  ``Foundation.Rung0.SpineGauge.cartesianEnergy,
  ``Foundation.Rung0.SpineInhibition.inhEnergy,       -- spine law A_inh (admitted 2026-10-19; SpineInhibition.inhEnergy_grad_eq_organism)
  ``Foundation.Rung0.SpineTriad.triEnergy,            -- spine law A_T (admitted 2026-10-19; SpineTriad.triEnergy_grad_eq_force)
  ``Foundation.Rung0.twistedBondEnergy,
  ``Foundation.Rung0.bondH,
  ``Foundation.Rung0.bondArg,
  ``Foundation.Rung0.bondPhasor]

/-- Does any constant in `start` reach a spine-rooted object through Foundation definitions? -/
partial def reachesSpine (env : Environment) (start : List Name) : Bool :=
  let rec go (frontier : List Name) (seen : NameSet) : Bool :=
    match frontier with
    | [] => false
    | c :: rest =>
      if spineRootedObjects.contains c then true
      else if seen.contains c || !(`Foundation).isPrefixOf c then go rest seen
      else
        match env.find? c with
        | some (.defnInfo d) =>
          go (d.value.getUsedConstants.toList ++ d.type.getUsedConstants.toList ++ rest) (seen.insert c)
        | _ => go rest (seen.insert c)
  go start {}

/-- Root-flag violations: a node with no flag, or flagged `spine`/`rooted` with a statement that reaches no
spine-rooted object. -/
def rootFlagViolations (env : Environment) (rows : List NodeRow) : List (Name × String) :=
  -- the frozen-module table must name real nodes that carry no in-file flag
  let tableBad := Foundation.Meta.frozenRootFlags.filterMap fun (d, _) =>
    match rows.find? (·.decl == d) with
    | none => some (d, "frozenRootFlags entry names no registered node")
    | some r => if r.inFileRoot != "unflagged" then some (d, "flagged both in-file and in frozenRootFlags") else none
  tableBad ++ rows.filterMap fun r =>
    if r.root == "unflagged" then some (r.decl, "no root flag")
    else if r.root == "spine" || r.root == "rooted" then
      match env.find? r.decl with
      | some ci =>
        if reachesSpine env ci.type.getUsedConstants.toList then none
        else some (r.decl, s!"flagged {r.root}, but its statement reaches no spine-rooted object")
      | none => some (r.decl, "decl not found")
    else none

def escapeYamlDoubleQuoted (s : String) : String :=
  ((((s.replace "\\" "\\\\").replace "\"" "\\\"").replace "\n" "\\n").replace "\r" "\\r").replace "\t" "\\t"

def renderRow (r : NodeRow) : String :=
  let axStr := String.intercalate ", " (r.axioms.map toString)
  let impStr := String.intercalate ", " (r.imports.map fun i => s!"\"{escapeYamlDoubleQuoted i}\"")
  s!"  - decl: {r.decl}\n    rung: {r.rung}\n    kind: {r.kind}\n    axiom_basis: [{axStr}]\n    sorry: {r.hasSorry}\n    title: \"{escapeYamlDoubleQuoted r.title}\"\n    root: {r.root}\n    imports: [{impStr}]\n"

def renderYaml (rows : List NodeRow) : String :=
  let header :=
    "# AUTO-GENERATED by `lake exe gen_views` — DO NOT EDIT.\n" ++
    "# Source of truth: the compiled Foundation environment.\n" ++
    "# A `proven` node here is kernel-certified: axiom_basis ⊆ AXIOM_ALLOWLIST.txt, sorry: false.\n" ++
    s!"node_count: {rows.length}\nnodes:\n"
  header ++ String.intercalate "" (rows.map renderRow)

unsafe def main : IO UInt32 := do
  initSearchPath (← findSysroot)
  let env ← importModules #[{ module := `Foundation }] {} (trustLevel := 1024)
  let allow := parseAllowlist (← IO.FS.readFile "AXIOM_ALLOWLIST.txt")
  -- maxHeartbeats 0 = unlimited: this is a TOOL, not a proof; collectAxioms over heavier nodes
  -- (e.g. the InnerProductSpace simplex theorems) can exceed the default 200k-heartbeat budget.
  let ctx : Core.Context := { fileName := "<gen_views>", fileMap := default, maxHeartbeats := 0 }
  let (rows, _) ← ((scan allow).run').toIO ctx { env }
  let rows := (rows.toArray.qsort fun a b => a.decl.toString < b.decl.toString).toList
  IO.FS.writeFile "generated/registry.yaml" (renderYaml rows)
  let violations := rows.filter fun r => r.kind == "proven" && (r.hasSorry || r.offlist)
  for v in violations do
    IO.eprintln s!"GATE FAIL: proven node `{v.decl}` has a non-allowlisted basis \
      (sorry={v.hasSorry}, offlist={v.offlist}); axioms = {v.axioms}"
  -- RUNG-MONOTONICITY GATE: a node may only depend on same-or-lower-rung nodes.
  let leaks := rungLeaks env rows
  for l in leaks do
    IO.eprintln s!"RUNG LEAK: node {l.decl} (rung {l.rung}) depends on {l.dep} (rung {l.depRung} > {l.rung})"
  -- ROOT-FLAG GATE: every node is flagged, and every `spine`/`rooted` claim reaches a spine-rooted object.
  let rootBad := rootFlagViolations env rows
  for (d, why) in rootBad do
    IO.eprintln s!"ROOT FLAG: node {d}: {why}"
  if violations.isEmpty && leaks.isEmpty && rootBad.isEmpty then
    IO.println s!"gen_views OK — {rows.length} nodes; all `proven` nodes ⊆ allowlist, no sorry; rung-clean (no cross-rung leaks); root flags checked."
    return 0
  else
    IO.eprintln s!"gen_views FAILED — {violations.length} proven node(s) violate the axiom gate; \
      {leaks.length} cross-rung leak(s); {rootBad.length} root-flag violation(s)."
    return 1

end GenViews

unsafe def main : IO UInt32 := GenViews.main

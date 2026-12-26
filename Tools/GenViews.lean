/-
gen_views — regenerates `generated/registry.yaml`, `generated/bridge_audit.json`, and
`generated/BRIDGE_AUDIT.md` from the COMPILED environment, and ENFORCES the anti-drift invariant:
every `proven` node's transitive axiom basis must be ⊆ AXIOM_ALLOWLIST.txt with no `sorryAx`.
The YAML registry is a *report*, never a source (ARCHITECTURE.md §1).

  1. import Foundation → every node module is in the Environment.
  2. scan the env for constants of type `Foundation.Meta.NodeMeta`; decode each (fast Expr decode
     with `evalExpr` fallback).
  3. `collectAxiomsCached` → memoized transitive axiom basis across the entire scan, cross-checked
     on 10 proven nodes (spanning Rungs 0, 1, 2) against native `Lean.collectAxioms`.
  4. emit `generated/registry.yaml` (sorted by decl for byte-stability).
  5. audit semantic root tiers, top-level conjunction piggybacking, and typed EFT bridge interfaces,
     emitting `generated/bridge_audit.json` and `generated/BRIDGE_AUDIT.md`.
  6. GATE: if any `proven` node has a sorry or an off-allowlist axiom → exit 1 (CI red).
     This allowlist gate is intentionally scoped to `proven` theorem nodes: `AXIOM_ALLOWLIST.txt`
     governs kernel axiom bases. Non-proven nodes are still scanned and emitted with their
     `kind` in both `registry.yaml` and the audit (e.g. the Rung-1 `def Foundation.Rung1.K_BKT`
     tagged `kind: assumed`); they are not custom Lean axioms and are not allowlist entries.
  7. GATES: rung-monotonicity (no cross-rung leaks) and root flags (every node flagged; `spine`/`rooted`
     claims reach a spine-rooted object).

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
    let t := line.trimAscii.toString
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

/-! ### Memoized Axiom Collector (`collectAxiomsCached`)

Mirrors `Lean.CollectAxioms.collect` faithfully while sharing a persistent
`Std.HashMap Name (Array Name)` cache across all ~3,114 registered nodes so Mathlib
is traversed at most once instead of once per node. -/

structure AxiomCache where
  seen   : Std.HashMap Name (Array Name) := {}
  axioms : NameSet := {}

abbrev AxiomM := ReaderT Environment (StateM AxiomCache)

private def insertAxiomArray (s : NameSet) (axs : Array Name) : NameSet :=
  axs.foldl (init := s) fun acc ax => acc.insert ax

private partial def collectAxiomsCore (c : Name) : AxiomM Unit := do
  let s ← get
  if let some axs := s.seen[c]? then
    modify fun s => { s with axioms := insertAxiomArray s.axioms axs }
    return
  let env ← read
  let savedAxioms := s.axioms
  -- Sentinel prevents infinite recursion on mutually recursive inductives/constructors.
  modify fun s => { s with axioms := {}, seen := s.seen.insert c #[] }
  let collectExpr (e : Expr) : AxiomM Unit := e.getUsedConstants.forM collectAxiomsCore
  match env.checked.get.find? c with
  | some (.axiomInfo v)  =>
      modify fun s => { s with axioms := s.axioms.insert c }
      collectExpr v.type
  | some (.defnInfo v)   => collectExpr v.type *> collectExpr v.value
  | some (.thmInfo v)    => collectExpr v.type *> collectExpr v.value
  | some (.opaqueInfo v) => collectExpr v.type *> collectExpr v.value
  | some (.quotInfo _)   => pure ()
  | some (.ctorInfo v)   => collectExpr v.type
  | some (.recInfo v)    => collectExpr v.type
  | some (.inductInfo v) => collectExpr v.type *> v.ctors.forM collectAxiomsCore
  | none                 => pure ()
  let collected := (← get).axioms
  let result := collected.toArray.qsort Name.lt
  modify fun s => { s with
    seen   := s.seen.insert c result
    axioms := insertAxiomArray savedAxioms result
  }

/-- Collect the sorted, deduplicated transitive axiom set of `c`, updating and reusing `cache`. -/
def collectAxiomsCached (env : Environment) (cache : AxiomCache) (c : Name) : Array Name × AxiomCache :=
  let (_, st) := (collectAxiomsCore c).run env |>.run { cache with axioms := {} }
  let axs := st.seen[c]?.getD #[]
  (axs, { st with axioms := {} })

/-! ### Fast `NodeMeta` kernel-Expr decoder (with `evalExpr` fallback) -/

private partial def decodeNat (e : Expr) : Option Nat :=
  match e.consumeMData with
  | .lit (.natVal n) => some n
  | .const ``Nat.zero _ => some 0
  | .app (.const ``Nat.succ _) x => (decodeNat x).map (· + 1)
  | .app (.app (.app (.const ``OfNat.ofNat _) _) n) _ => decodeNat n
  | _ => none

private partial def decodeString (env : Environment) (e : Expr) : Option String :=
  match e.consumeMData with
  | .lit (.strVal s) => some s
  | .app (.app (.const ``String.append _) a) b => do
    return (← decodeString env a) ++ (← decodeString env b)
  | .const n _ =>
    match env.find? n with
    | some (.defnInfo d) => decodeString env d.value
    | _ => none
  | _ => none

private partial def decodeName (env : Environment) (e : Expr) : Option Name :=
  let e := e.consumeMData
  let fn := e.getAppFn.consumeMData
  let args := e.getAppArgs
  match fn with
  | .const ``Lean.Name.anonymous _ => if args.isEmpty then some .anonymous else none
  | .const ``Lean.Name.str _ =>
    if args.size == 2 then do
      return .str (← decodeName env args[0]!) (← decodeString env args[1]!)
    else none
  | .const ``Lean.Name.num _ =>
    if args.size == 2 then do
      return .num (← decodeName env args[0]!) (← decodeNat args[1]!)
    else none
  | .const ``Lean.Name.mkStr1 _ | .const ``Lean.Name.mkStr2 _ | .const ``Lean.Name.mkStr3 _
  | .const ``Lean.Name.mkStr4 _ | .const ``Lean.Name.mkStr5 _ | .const ``Lean.Name.mkStr6 _
  | .const ``Lean.Name.mkStr7 _ | .const ``Lean.Name.mkStr8 _ =>
    args.foldlM (init := Name.anonymous) fun acc a => do
      return .str acc (← decodeString env a)
  | _ => none

private def decodeNodeKind (e : Expr) : Option Foundation.Meta.NodeKind :=
  match e.consumeMData with
  | .const ``Foundation.Meta.NodeKind.proven _ => some .proven
  | .const ``Foundation.Meta.NodeKind.assumed _ => some .assumed
  | .const ``Foundation.Meta.NodeKind.empirical _ => some .empirical
  | .const ``Foundation.Meta.NodeKind.numeric _ => some .numeric
  | .const ``Foundation.Meta.NodeKind.frontier _ => some .frontier
  | _ => none

private partial def decodeRoot (env : Environment) (e : Expr) : Option Foundation.Meta.Root :=
  match e.consumeMData with
  | .const ``Foundation.Meta.Root.spine _ => some .spine
  | .const ``Foundation.Meta.Root.rooted _ => some .rooted
  | .const ``Foundation.Meta.Root.controller _ => some .controller
  | .const ``Foundation.Meta.Root.mathematics _ => some .mathematics
  | .const ``Foundation.Meta.Root.scaffold _ => some .scaffold
  | .const ``Foundation.Meta.Root.unrooted _ => some .unrooted
  | .const ``Foundation.Meta.Root.unflagged _ => some .unflagged
  | .const n _ =>
    match env.find? n with
    | some (.defnInfo d) => decodeRoot env d.value
    | _ => none
  | _ => none

private partial def decodeStringList (env : Environment) (e : Expr) : Option (List String) :=
  match e.consumeMData with
  | .app (.const ``List.nil _) _ => some []
  | .app (.app (.app (.const ``List.cons _) _) hd) tl => do
    return (← decodeString env hd) :: (← decodeStringList env tl)
  | .const n _ =>
    match env.find? n with
    | some (.defnInfo d) => decodeStringList env d.value
    | _ => none
  | _ => none

private def decodeNodeMeta? (env : Environment) (ci : ConstantInfo) : Option Foundation.Meta.NodeMeta := do
  let .defnInfo d := ci | none
  let val := d.value.consumeMData
  let fn := val.getAppFn.consumeMData
  guard (fn.isConstOf ``Foundation.Meta.NodeMeta.mk)
  let args := val.getAppArgs
  guard (args.size == 9)
  return {
    decl    := ← decodeName env args[0]!
    rung    := ← decodeNat args[1]!
    kind    := ← decodeNodeKind args[2]!
    title   := ← decodeString env args[3]!
    paper   := ← decodeString env args[4]!
    cert    := ← decodeString env args[5]!
    script  := ← decodeString env args[6]!
    root    := ← decodeRoot env args[7]!
    imports := ← decodeStringList env args[8]!
  }

/-- Decode the `NodeMeta` value of a registered node directly from its kernel Expr,
falling back to `evalExpr` if non-literal. -/
unsafe def getNodeMeta (env : Environment) (n : Name) (ci : ConstantInfo) : MetaM (Foundation.Meta.NodeMeta × Bool) :=
  match decodeNodeMeta? env ci with
  | some nm => return (nm, false)
  | none => return (← evalExpr Foundation.Meta.NodeMeta (mkConst ``Foundation.Meta.NodeMeta) (mkConst n), true)

/-- scan the environment for all `NodeMeta` constants and compute their axiom bases using a shared cache. -/
unsafe def scan (allow : List Name) : MetaM (List NodeRow × Nat × Nat × Nat) := do
  let env ← getEnv
  let privateEnv := env.setExporting false
  let allowSet : Std.HashSet Name := allow.foldl (init := {}) fun s a => s.insert a
  let frozenMap : Std.HashMap Name Foundation.Meta.Root :=
    Foundation.Meta.frozenRootFlags.foldl (init := {}) fun m (d, r) => m.insert d r
  let tDec0 ← IO.monoMsNow
  let nodeConsts : Array (Name × ConstantInfo) :=
    env.constants.fold (init := #[]) fun acc n ci =>
      if (`Foundation).isPrefixOf n && ci.type.isConstOf ``Foundation.Meta.NodeMeta then
        acc.push (n, ci)
      else acc
  let mut metas : Array Foundation.Meta.NodeMeta := #[]
  let mut fallbacks : Nat := 0
  for (n, ci) in nodeConsts do
    let (nm, fb) ← getNodeMeta env n ci
    if fb then fallbacks := fallbacks + 1
    if nm.decl != Name.anonymous then
      metas := metas.push nm
  let tAx0 ← IO.monoMsNow
  let mut cache : AxiomCache := {}
  let mut rows : List NodeRow := []
  for nm in metas do
    let (ax, cache') := collectAxiomsCached privateEnv cache nm.decl
    cache := cache'
    let axList := ax.toList
    let hasSorry := axList.contains ``sorryAx
    let offlist := axList.any fun a => !allowSet.contains a
    -- A node in a FROZEN module takes its root flag from `Foundation.Meta.frozenRootFlags`.
    let root := match nm.root, frozenMap[nm.decl]? with
      | .unflagged, some r => rootStr r
      | r, _ => rootStr r
    rows := { decl := nm.decl, rung := nm.rung, kind := kindStr nm.kind,
              title := nm.title, axioms := axList, hasSorry, offlist,
              root, imports := nm.imports, inFileRoot := rootStr nm.root } :: rows
  let tAx1 ← IO.monoMsNow
  return (rows, fallbacks, tAx0 - tDec0, tAx1 - tAx0)

/-- Select up to 10 registered `proven` nodes spanning Rungs 0, 1, 2 for the native `Lean.collectAxioms`
equivalence self-check. -/
def selectAxiomCheckSample (rows : List NodeRow) : List NodeRow :=
  let proven := rows.filter fun r => r.kind == "proven"
  let r0 := (proven.filter fun r => r.rung == 0).take 4
  let r1 := (proven.filter fun r => r.rung == 1).take 3
  let r2 := (proven.filter fun r => r.rung == 2).take 3
  let picked := r0 ++ r1 ++ r2
  let pickedSet : Std.HashSet Name := picked.foldl (init := {}) fun s r => s.insert r.decl
  let extra := (proven.filter fun r => !pickedSet.contains r.decl).take (10 - picked.length)
  (picked ++ extra).take 10

/-- Cross-check `collectAxiomsCached` results against native `Lean.collectAxioms` on sampled nodes. -/
def verifyAxiomEquivalence (sample : List NodeRow) : MetaM (List (Name × Array Name × Array Name)) := do
  let mut mismatches : List (Name × Array Name × Array Name) := []
  for r in sample do
    let nativeAx := (← Lean.collectAxioms r.decl).qsort Name.lt
    let cachedAx := r.axioms.toArray.qsort Name.lt
    if cachedAx != nativeAx then
      mismatches := (r.decl, cachedAx, nativeAx) :: mismatches
  return mismatches.reverse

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

/-- Single-pass graph indices extracted from `Foundation` constants in `env.constants`. -/
structure FoundationGraphs where
  /-- Reverse graph of all `Foundation` → `Foundation` constant references (for `rungLeaks`). -/
  revAll   : Std.HashMap Name (Array Name)
  /-- Reverse graph of `Foundation` `.defnInfo` references (for `reachesSpine` / `reachesSpineLaw`). -/
  revDefn  : Std.HashMap Name (Array Name)
  /-- All constants matching `typedBridgeInterfaces` by prefix. -/
  bridgeSeeds : List Name

/-- Typed EFT bridge interface names (matched by prefix so this compiles cleanly even before
`UnifiedPhysicsInterface` is imported into `Foundation.lean`). -/
def typedBridgeInterfaces : List Name := [
  `Foundation.Rung2.UnifiedPhysicsInterface.SubstrateSpec,
  `Foundation.Rung2.UnifiedPhysicsInterface.ContinuumBridgeAssumptions,
  `Foundation.Rung2.UnifiedPhysicsInterface.DerivedPhysics
]

/-- Build both reverse graphs and typed-bridge seeds in ONE pass over `env.constants`. -/
def buildFoundationGraphs (env : Environment) : FoundationGraphs :=
  let (revAll, revDefn, bridgeSeeds) :=
    env.constants.fold (init := (({} : Std.HashMap Name (Array Name)), ({} : Std.HashMap Name (Array Name)), typedBridgeInterfaces))
      fun (rAll, rDefn, bSeeds) c ci =>
        let bSeeds :=
          if typedBridgeInterfaces.any fun iface => iface.isPrefixOf c then c :: bSeeds
          else bSeeds
        if !(`Foundation).isPrefixOf c then
          (rAll, rDefn, bSeeds)
        else
          let rAll :=
            ci.getUsedConstantsAsSet.foldl (init := rAll) fun acc u =>
              if (`Foundation).isPrefixOf u then
                acc.insert u ((acc[u]?.getD #[]).push c)
              else acc
          let rDefn :=
            match ci with
            | .defnInfo d =>
              let (acc', _) := d.value.getUsedConstants.foldl (init := (rDefn, ({} : Std.HashSet Name))) fun (acc, seen) u =>
                if seen.contains u then (acc, seen)
                else (acc.insert u ((acc[u]?.getD #[]).push c), seen.insert u)
              let (acc'', _) := d.type.getUsedConstants.foldl (init := (acc', ({} : Std.HashSet Name))) fun (acc, seen) u =>
                if seen.contains u then (acc, seen)
                else (acc.insert u ((acc[u]?.getD #[]).push c), seen.insert u)
              acc''
            | .inductInfo ind =>
              let (acc', seen') := ind.type.getUsedConstants.foldl (init := (rDefn, ({} : Std.HashSet Name))) fun (acc, seen) u =>
                if seen.contains u then (acc, seen)
                else (acc.insert u ((acc[u]?.getD #[]).push c), seen.insert u)
              let (acc'', _) := ind.ctors.foldl (init := (acc', seen')) fun (acc, seen) ctorName =>
                match env.find? ctorName with
                | some (.ctorInfo ctor) =>
                  ctor.type.getUsedConstants.foldl (init := (acc, seen)) fun (a, s) u =>
                    if s.contains u then (a, s)
                    else (a.insert u ((a[u]?.getD #[]).push c), s.insert u)
                | _ => (acc, seen)
              acc''
            | _ => rDefn
          (rAll, rDefn, bSeeds)
  { revAll, revDefn, bridgeSeeds }

/-- All cross-rung leaks: a transitive Foundation dependency `dep` of node `N` that is itself a node
decl with `rung(dep) > rung(N)`. Uses reverse-graph BFS per rung to skip leak-free nodes in O(1),
and falls back to exact `foundationDeps` for any candidate node with a potential leak. -/
def rungLeaks (env : Environment) (rev : Std.HashMap Name (Array Name)) (rows : List NodeRow) : List RungLeak := Id.run do
  let rungOf : NameMap Nat := rows.foldl (init := {}) fun m r => m.insert r.decl r.rung
  let mut distinctRungs : List Nat := []
  for r in rows do
    if r.rung > 0 && !distinctRungs.contains r.rung then
      distinctRungs := r.rung :: distinctRungs
  let mut maxDepRung : Std.HashMap Name Nat := {}
  for targetRung in distinctRungs do
    let mut frontier : Array Name := #[]
    let mut visited : Std.HashSet Name := {}
    for r in rows do
      if r.rung == targetRung then
        for parent in rev[r.decl]?.getD #[] do
          if !visited.contains parent then
            visited := visited.insert parent
            frontier := frontier.push parent
    let mut idx := 0
    while idx < frontier.size do
      let cur := frontier[idx]!
      idx := idx + 1
      let prev := maxDepRung[cur]?.getD 0
      if targetRung > prev then
        maxDepRung := maxDepRung.insert cur targetRung
      for parent in rev[cur]?.getD #[] do
        if !visited.contains parent then
          visited := visited.insert parent
          frontier := frontier.push parent
  let mut allLeaks : List RungLeak := []
  for r in rows do
    let needsExact := !(`Foundation).isPrefixOf r.decl || maxDepRung[r.decl]?.getD 0 > r.rung
    if needsExact then
      let leaks := (foundationDeps env r.decl).toList.filterMap fun m =>
        if m != r.decl then
          match rungOf.find? m with
          | some depRung => if depRung > r.rung then some { decl := r.decl, rung := r.rung, dep := m, depRung } else none
          | none => none
        else none
      allLeaks := leaks ++ allLeaks
  return allLeaks

/-! ### Root-flag gate & Strict Semantic Bridge / Conjunction Auditor

Every node carries an explicit `root` flag (`Foundation.Meta.Root`). A node flagged `spine` or `rooted`
claims its STATEMENT is about the spine. The root-flag gate checks that the statement's type reaches,
through Foundation definitions, a SPINE-ROOTED OBJECT (`spinePrimitiveOnly ++ spineLawObjects`).

The strict semantic auditor separates bare Primitives (`Oscillator`, `Coupling`) from actual Spine laws
(`spineLawObjects`), inspects top-level `And` conjuncts of the conclusion to detect conjunction
piggybacking, and recognizes typed EFT bridge interfaces (`UnifiedPhysicsInterface`). -/

/-- Bare Rung-0 Primitives (mentioning these alone without a Spine law is `primitive_mention_only`). -/
def spinePrimitiveOnly : List Name := [
  ``Foundation.Rung0.Oscillator,
  ``Foundation.Rung0.Coupling
]

/-- Actual Spine laws & energy/flow/CLR/gauge/capital objects (excluding bare `Oscillator` and `Coupling`). -/
def spineLawObjects : List Name := [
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
  ``Foundation.Rung0.bondPhasor
]

/-- All spine-rooted objects (Primitives + Spine laws) for the existing root-flag gate. -/
def spineRootedObjects : List Name := spinePrimitiveOnly ++ spineLawObjects

/-- Reverse-BFS from `seeds` through `Foundation` `.defnInfo` reverse edges.
A constant `c` is in the returned set iff `c` reaches some element of `seeds` through
`Foundation` definitions (100% equivalent to forward DFS, cycle-safe, O(1) lookup). -/
def buildReachableSet (revDefn : Std.HashMap Name (Array Name)) (seeds : List Name) : Std.HashSet Name := Id.run do
  let mut visited : Std.HashSet Name := {}
  let mut frontier : Array Name := #[]
  for s in seeds do
    if !visited.contains s then
      visited := visited.insert s
      frontier := frontier.push s
  let mut idx := 0
  while idx < frontier.size do
    let cur := frontier[idx]!
    idx := idx + 1
    for parent in revDefn[cur]?.getD #[] do
      if !visited.contains parent then
        visited := visited.insert parent
        frontier := frontier.push parent
  return visited

/-- Does any constant in `start` reach a target in `targets` through Foundation definitions? -/
partial def reachesTargets (env : Environment) (targets : List Name) (start : List Name) : Bool :=
  let rec go (frontier : List Name) (seen : NameSet) : Bool :=
    match frontier with
    | [] => false
    | c :: rest =>
      if targets.contains c then true
      else if seen.contains c || !(`Foundation).isPrefixOf c then go rest seen
      else
        match env.find? c with
        | some (.defnInfo d) =>
          go (d.value.getUsedConstants.toList ++ d.type.getUsedConstants.toList ++ rest) (seen.insert c)
        | _ => go rest (seen.insert c)
  go start {}

/-- Does any constant in `start` reach a spine-rooted object through Foundation definitions? -/
def reachesSpine (env : Environment) (start : List Name) : Bool :=
  reachesTargets env spineRootedObjects start

/-- Does any constant in `start` reach an actual Spine law (excluding bare Primitives)? -/
def reachesSpineLaw (env : Environment) (start : List Name) : Bool :=
  reachesTargets env spineLawObjects start

/-- Strip outer `forallE` binders (hypotheses) to reach the conclusion body. -/
partial def stripForalls (e : Expr) : Expr :=
  match e.consumeMData with
  | .forallE _ _ body _ => stripForalls body
  | other => other

/-- Recursively split top-level `And` (`App (App (Const ``And _) lhs) rhs`) into leaf conjuncts. -/
partial def splitConjuncts (e : Expr) : List Expr :=
  match e.consumeMData with
  | .app (.app (.const ``And _) lhs) rhs => splitConjuncts lhs ++ splitConjuncts rhs
  | other => [other]

/-- Count `(totalConjuncts, spineLawConjuncts)` in conclusion `e` using precomputed `spineLawReachable`. -/
def auditConjunctionsWithSet (spineLawReachable : Std.HashSet Name) (e : Expr) : Nat × Nat :=
  let body := stripForalls e
  let conjuncts := splitConjuncts body
  let total := conjuncts.length
  let spineCount := conjuncts.foldl (init := 0) fun acc c =>
    if c.getUsedConstants.any spineLawReachable.contains then acc + 1 else acc
  (total, spineCount)

/-- Count `(totalConjuncts, spineLawConjuncts)` in conclusion `e` directly against `env`. -/
def auditConjunctions (env : Environment) (e : Expr) : Nat × Nat :=
  let body := stripForalls e
  let conjuncts := splitConjuncts body
  let total := conjuncts.length
  let spineCount := conjuncts.foldl (init := 0) fun acc c =>
    if reachesSpineLaw env c.getUsedConstants.toList then acc + 1 else acc
  (total, spineCount)

def allSemanticTiers : List String := [
  "spine_law_strict",
  "spine_conjunction_bundle",
  "primitive_mention_only",
  "eft_interface_bridged",
  "standalone_mathematics",
  "controller",
  "scaffold",
  "unrooted"
]

structure AuditRow where
  decl              : Name
  rung              : Nat
  kind              : String
  root              : String
  title             : String
  semanticTier      : String
  reachesSpineLaw   : Bool
  reachesPrimitive  : Bool
  usesTypedBridge   : Bool
  totalConjuncts    : Nat
  spineLawConjuncts : Nat

def classifySemanticTier
    (root : String)
    (reachesLaw : Bool)
    (reachesPrim : Bool)
    (usesBridge : Bool)
    (totalConj : Nat)
    (spineConj : Nat) : String :=
  if usesBridge then
    "eft_interface_bridged"
  else if root == "spine" || root == "rooted" then
    if reachesLaw then
      if spineConj == totalConj then "spine_law_strict"
      else "spine_conjunction_bundle"
    else if reachesPrim then
      "primitive_mention_only"
    else
      "unrooted"
  else if root == "mathematics" then
    "standalone_mathematics"
  else if root == "controller" then
    "controller"
  else if root == "scaffold" then
    "scaffold"
  else
    "unrooted"

/-- Audit every registered node into its exact machine-audited semantic tier. -/
def runSemanticAudit
    (env : Environment)
    (graphs : FoundationGraphs)
    (rows : List NodeRow) : List AuditRow := Id.run do
  let spineLawReachable := buildReachableSet graphs.revDefn spineLawObjects
  let primReachable := buildReachableSet graphs.revDefn spinePrimitiveOnly
  let bridgeReachable := buildReachableSet graphs.revDefn graphs.bridgeSeeds
  let isBridgeConst (c : Name) : Bool :=
    bridgeReachable.contains c || typedBridgeInterfaces.any fun iface => iface.isPrefixOf c
  return rows.map fun r =>
    match env.find? r.decl with
    | some ci =>
      let used := ci.type.getUsedConstants
      let reachesLaw := used.any spineLawReachable.contains
      let reachesPrim := used.any primReachable.contains
      let usesBridge := used.any isBridgeConst
      let (totalConj, spineConj) := auditConjunctionsWithSet spineLawReachable ci.type
      let tier := classifySemanticTier r.root reachesLaw reachesPrim usesBridge totalConj spineConj
      { decl := r.decl, rung := r.rung, kind := r.kind, root := r.root, title := r.title,
        semanticTier := tier, reachesSpineLaw := reachesLaw, reachesPrimitive := reachesPrim,
        usesTypedBridge := usesBridge, totalConjuncts := totalConj, spineLawConjuncts := spineConj }
    | none =>
      { decl := r.decl, rung := r.rung, kind := r.kind, root := r.root, title := r.title,
        semanticTier := "unrooted", reachesSpineLaw := false, reachesPrimitive := false,
        usesTypedBridge := false, totalConjuncts := 0, spineLawConjuncts := 0 }

/-- Root-flag violations: a node with no flag, or flagged `spine`/`rooted` with a statement that reaches no
spine-rooted object. -/
def rootFlagViolations
    (env : Environment)
    (spineReachable : Std.HashSet Name)
    (rows : List NodeRow) : List (Name × String) :=
  let rowByDecl : Std.HashMap Name NodeRow :=
    rows.foldl (init := {}) fun m r => m.insert r.decl r
  -- the frozen-module table must name real nodes that carry no in-file flag
  let tableBad := Foundation.Meta.frozenRootFlags.filterMap fun (d, _) =>
    match rowByDecl[d]? with
    | none => some (d, "frozenRootFlags entry names no registered node")
    | some r => if r.inFileRoot != "unflagged" then some (d, "flagged both in-file and in frozenRootFlags") else none
  tableBad ++ rows.filterMap fun r =>
    if r.root == "unflagged" then some (r.decl, "no root flag")
    else if r.root == "spine" || r.root == "rooted" then
      match env.find? r.decl with
      | some ci =>
        if ci.type.getUsedConstants.any spineReachable.contains then none
        else some (r.decl, s!"flagged {r.root}, but its statement reaches no spine-rooted object")
      | none => some (r.decl, "decl not found")
    else none

/-! ### Report renderers (`registry.yaml`, `bridge_audit.json`, `BRIDGE_AUDIT.md`) -/

def escapeYamlDoubleQuoted (s : String) : String :=
  ((((s.replace "\\" "\\\\").replace "\"" "\\\"").replace "\n" "\\n").replace "\r" "\\r").replace "\t" "\\t"

def escapeMdCell (s : String) : String :=
  (((s.replace "|" "\\|").replace "\n" " ").replace "\r" " ").trimAscii.toString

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

private def countTier (rows : List AuditRow) (tier : String) : Nat :=
  rows.foldl (init := 0) fun acc r => if r.semanticTier == tier then acc + 1 else acc

private def tierCountsJson (rows : List AuditRow) : Json :=
  Json.mkObj (allSemanticTiers.map fun t => (t, Json.num (countTier rows t)))

private def sortedRungs (rows : List AuditRow) : List Nat :=
  let uniq := rows.foldl (init := ([] : List Nat)) fun acc r =>
    if acc.contains r.rung then acc else r.rung :: acc
  (uniq.toArray.qsort (· < ·)).toList

def renderBridgeAuditJson (auditRows : List AuditRow) : String :=
  let rungs := sortedRungs auditRows
  let summaryByRung := rungs.map fun rg =>
    let sub := auditRows.filter fun r => r.rung == rg
    Json.mkObj [
      ("rung", Json.num rg),
      ("total", Json.num sub.length),
      ("by_semantic_tier", tierCountsJson sub)
    ]
  let primOnly := auditRows.filter fun r => r.semanticTier == "primitive_mention_only"
  let bundles := auditRows.filter fun r => r.semanticTier == "spine_conjunction_bundle"
  let eftBridged := auditRows.filter fun r => r.semanticTier == "eft_interface_bridged"
  let rung2Rows := auditRows.filter fun r => r.rung == 2
  let primOnlyJson := primOnly.map fun r =>
    Json.mkObj [
      ("decl", Json.str r.decl.toString),
      ("rung", Json.num r.rung),
      ("kind", Json.str r.kind),
      ("root", Json.str r.root),
      ("title", Json.str r.title)
    ]
  let bundlesJson := bundles.map fun r =>
    Json.mkObj [
      ("decl", Json.str r.decl.toString),
      ("rung", Json.num r.rung),
      ("kind", Json.str r.kind),
      ("root", Json.str r.root),
      ("spine_conjuncts", Json.num r.spineLawConjuncts),
      ("total_conjuncts", Json.num r.totalConjuncts),
      ("title", Json.str r.title)
    ]
  let eftBridgedJson := eftBridged.map fun r =>
    Json.mkObj [
      ("decl", Json.str r.decl.toString),
      ("rung", Json.num r.rung),
      ("kind", Json.str r.kind),
      ("root", Json.str r.root),
      ("spine_conjuncts", Json.num r.spineLawConjuncts),
      ("total_conjuncts", Json.num r.totalConjuncts),
      ("title", Json.str r.title)
    ]
  let rung2NodesJson := rung2Rows.map fun r =>
    Json.mkObj [
      ("decl", Json.str r.decl.toString),
      ("kind", Json.str r.kind),
      ("root", Json.str r.root),
      ("semantic_tier", Json.str r.semanticTier),
      ("reaches_spine_law", Json.bool r.reachesSpineLaw),
      ("reaches_primitive", Json.bool r.reachesPrimitive),
      ("uses_typed_bridge", Json.bool r.usesTypedBridge),
      ("spine_conjuncts", Json.num r.spineLawConjuncts),
      ("total_conjuncts", Json.num r.totalConjuncts),
      ("title", Json.str r.title)
    ]
  let doc := Json.mkObj [
    ("schema_version", Json.num 1),
    ("node_count", Json.num auditRows.length),
    ("totals_by_semantic_tier", tierCountsJson auditRows),
    ("summary_by_rung", Json.arr summaryByRung.toArray),
    ("primitive_mention_only_nodes", Json.arr primOnlyJson.toArray),
    ("spine_conjunction_bundle_nodes", Json.arr bundlesJson.toArray),
    ("eft_interface_bridged_nodes", Json.arr eftBridgedJson.toArray),
    ("rung2_breakdown", Json.mkObj [
      ("total", Json.num rung2Rows.length),
      ("by_semantic_tier", tierCountsJson rung2Rows),
      ("nodes", Json.arr rung2NodesJson.toArray)
    ])
  ]
  doc.pretty ++ "\n"

def renderBridgeAuditMd (auditRows : List AuditRow) : String := Id.run do
  let rungs := sortedRungs auditRows
  let primOnly := auditRows.filter fun r => r.semanticTier == "primitive_mention_only"
  let bundles := auditRows.filter fun r => r.semanticTier == "spine_conjunction_bundle"
  let eftBridged := auditRows.filter fun r => r.semanticTier == "eft_interface_bridged"
  let rung2Rows := auditRows.filter fun r => r.rung == 2
  let mut lines : Array String := #[
    "# Semantic Bridge & Conjunction Audit (generated)",
    "",
    "Do not edit. Auto-generated by `lake exe gen_views` directly from the compiled Lean 4 kernel environment.",
    "",
    s!"- Total registered nodes: **{auditRows.length}**",
    s!"- `spine_law_strict`: **{countTier auditRows "spine_law_strict"}**",
    s!"- `spine_conjunction_bundle`: **{bundles.length}**",
    s!"- `primitive_mention_only`: **{primOnly.length}**",
    s!"- `eft_interface_bridged`: **{eftBridged.length}**",
    s!"- `standalone_mathematics`: **{countTier auditRows "standalone_mathematics"}**",
    s!"- `controller`: **{countTier auditRows "controller"}**",
    s!"- `scaffold`: **{countTier auditRows "scaffold"}**",
    s!"- `unrooted`: **{countTier auditRows "unrooted"}**",
    "",
    "## Summary by Rung and Semantic Tier",
    "",
    "| Rung | Total | `spine_law_strict` | `spine_conjunction_bundle` | `primitive_mention_only` | `eft_interface_bridged` | `standalone_mathematics` | `controller` | `scaffold` | `unrooted` |",
    "|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|"
  ]
  for rg in rungs do
    let sub := auditRows.filter fun r => r.rung == rg
    let cells := allSemanticTiers.map fun t => toString (countTier sub t)
    lines := lines.push s!"| {rg} | {sub.length} | {String.intercalate " | " cells} |"
  let totalCells := allSemanticTiers.map fun t => toString (countTier auditRows t)
  lines := lines.push s!"| **Total** | **{auditRows.length}** | {String.intercalate " | " (totalCells.map fun c => s!"**{c}**")} |"
  lines := lines.push ""
  lines := lines.push s!"## Primitive-Mention-Only Nodes (`primitive_mention_only`: {primOnly.length})"
  lines := lines.push ""
  if primOnly.isEmpty then
    lines := lines.push "_None._"
  else
    lines := lines.push "| Rung | Root | Decl | Title |"
    lines := lines.push "|---:|---|---|---|"
    for r in primOnly do
      lines := lines.push s!"| {r.rung} | `{r.root}` | `{r.decl}` | {escapeMdCell r.title} |"
  lines := lines.push ""
  lines := lines.push s!"## Spine Conjunction Bundles (`spine_conjunction_bundle`: {bundles.length})"
  lines := lines.push ""
  if bundles.isEmpty then
    lines := lines.push "_None._"
  else
    lines := lines.push "| Rung | Root | Spine / Total Conjuncts | Decl | Title |"
    lines := lines.push "|---:|---|---:|---|---|"
    for r in bundles do
      lines := lines.push s!"| {r.rung} | `{r.root}` | {r.spineLawConjuncts} / {r.totalConjuncts} | `{r.decl}` | {escapeMdCell r.title} |"
  lines := lines.push ""
  lines := lines.push s!"## Typed EFT Interface Bridged Nodes (`eft_interface_bridged`: {eftBridged.length})"
  lines := lines.push ""
  if eftBridged.isEmpty then
    lines := lines.push "_None._"
  else
    lines := lines.push "| Rung | Root | Spine / Total Conjuncts | Decl | Title |"
    lines := lines.push "|---:|---|---:|---|---|"
    for r in eftBridged do
      lines := lines.push s!"| {r.rung} | `{r.root}` | {r.spineLawConjuncts} / {r.totalConjuncts} | `{r.decl}` | {escapeMdCell r.title} |"
  lines := lines.push ""
  lines := lines.push s!"## Rung-2 Semantic Breakdown ({rung2Rows.length} nodes)"
  lines := lines.push ""
  lines := lines.push "| Semantic Tier | Count |"
  lines := lines.push "|---|---:|"
  for t in allSemanticTiers do
    let c := countTier rung2Rows t
    if c > 0 then
      lines := lines.push s!"| `{t}` | {c} |"
  lines := lines.push ""
  let r2NonMath := rung2Rows.filter fun r => r.semanticTier != "standalone_mathematics"
  lines := lines.push s!"### Rung-2 Non-Mathematics Nodes ({r2NonMath.length} nodes)"
  lines := lines.push ""
  if r2NonMath.isEmpty then
    lines := lines.push "_None._"
  else
    lines := lines.push "| Semantic Tier | Root | Spine / Total Conjuncts | Decl | Title |"
    lines := lines.push "|---|---|---:|---|---|"
    for r in r2NonMath do
      lines := lines.push s!"| `{r.semanticTier}` | `{r.root}` | {r.spineLawConjuncts} / {r.totalConjuncts} | `{r.decl}` | {escapeMdCell r.title} |"
  return String.intercalate "\n" lines.toList ++ "\n"

unsafe def main : IO UInt32 := do
  let t0 ← IO.monoMsNow
  initSearchPath (← findSysroot)
  let env ← importModules #[{ module := `Foundation }] {} (trustLevel := 1024)
  let t1 ← IO.monoMsNow
  let allow := parseAllowlist (← IO.FS.readFile "AXIOM_ALLOWLIST.txt")
  -- maxHeartbeats 0 = unlimited: this is a TOOL, not a proof; collectAxioms over heavier nodes
  -- (e.g. the InnerProductSpace simplex theorems) can exceed the default 200k-heartbeat budget.
  let ctx : Core.Context := { fileName := "<gen_views>", fileMap := default, maxHeartbeats := 0 }
  let ((rows, fallbacks, decodeMs, axiomsMs, selfCheckMs, sample, mismatches), _) ← (do
    let (rawRows, fallbacks, decodeMs, axiomsMs) ← scan allow
    let sortedRows := (rawRows.toArray.qsort fun a b => a.decl.toString < b.decl.toString).toList
    let sample := selectAxiomCheckSample sortedRows
    let tChk0 ← IO.monoMsNow
    let mismatches ← verifyAxiomEquivalence sample
    let tChk1 ← IO.monoMsNow
    return (sortedRows, fallbacks, decodeMs, axiomsMs, tChk1 - tChk0, sample, mismatches)
  ).run'.toIO ctx { env }
  let t2 ← IO.monoMsNow
  if !mismatches.isEmpty then
    for (d, cachedAx, nativeAx) in mismatches do
      IO.eprintln s!"AXIOM SELF-CHECK FAIL on `{d}`: cached={cachedAx.toList}, native={nativeAx.toList}"
    IO.eprintln s!"gen_views FAILED — collectAxiomsCached disagreed with native Lean.collectAxioms on {mismatches.length}/{sample.length} sampled proven node(s)."
    return 1
  IO.FS.writeFile "generated/registry.yaml" (renderYaml rows)
  let graphs := buildFoundationGraphs env
  let spineReachable := buildReachableSet graphs.revDefn spineRootedObjects
  let auditRows := runSemanticAudit env graphs rows
  IO.FS.writeFile "generated/bridge_audit.json" (renderBridgeAuditJson auditRows)
  IO.FS.writeFile "generated/BRIDGE_AUDIT.md" (renderBridgeAuditMd auditRows)
  let t3 ← IO.monoMsNow
  -- The axiom-allowlist gate is intentionally `proven`-only: it enforces the kernel axiom basis
  -- of theorem nodes. `assumed` rows (such as the Rung-1 `def Foundation.Rung1.K_BKT`) are
  -- registry assumption tags rather than Lean `axiom`s, and are retained in `rows` and in the
  -- emitted registry/audit with their kind — never silently dropped by this filter.
  let violations := rows.filter fun r => r.kind == "proven" && (r.hasSorry || r.offlist)
  for v in violations do
    IO.eprintln s!"GATE FAIL: proven node `{v.decl}` has a non-allowlisted basis \
      (sorry={v.hasSorry}, offlist={v.offlist}); axioms = {v.axioms}"
  -- RUNG-MONOTONICITY GATE: a node may only depend on same-or-lower-rung nodes.
  let leaks := rungLeaks env graphs.revAll rows
  for l in leaks do
    IO.eprintln s!"RUNG LEAK: node {l.decl} (rung {l.rung}) depends on {l.dep} (rung {l.depRung} > {l.rung})"
  -- ROOT-FLAG GATE: every node is flagged, and every `spine`/`rooted` claim reaches a spine-rooted object.
  let rootBad := rootFlagViolations env spineReachable rows
  for (d, why) in rootBad do
    IO.eprintln s!"ROOT FLAG: node {d}: {why}"
  let t4 ← IO.monoMsNow
  if violations.isEmpty && leaks.isEmpty && rootBad.isEmpty then
    let sampleRungs := sortedRungs (sample.map fun r =>
      { decl := r.decl, rung := r.rung, kind := r.kind, root := r.root, title := r.title,
        semanticTier := "", reachesSpineLaw := false, reachesPrimitive := false,
        usesTypedBridge := false, totalConjuncts := 0, spineLawConjuncts := 0 })
    IO.println s!"gen_views OK — {rows.length} nodes; axiom cache self-check PASSED ({sample.length} proven nodes across rungs {sampleRungs}); all `proven` nodes ⊆ allowlist, no sorry; rung-clean (no cross-rung leaks); root flags checked; emitted generated/bridge_audit.json and generated/BRIDGE_AUDIT.md [import={t1 - t0}ms, decode={decodeMs}ms (evalExpr_fallbacks={fallbacks}), axioms={axiomsMs}ms, selfcheck={selfCheckMs}ms, audit+emit={t3 - t2}ms, gates={t4 - t3}ms, total={t4 - t0}ms]."
    return 0
  else
    IO.eprintln s!"gen_views FAILED — {violations.length} proven node(s) violate the axiom gate; \
      {leaks.length} cross-rung leak(s); {rootBad.length} root-flag violation(s)."
    return 1

end GenViews

unsafe def main : IO UInt32 := GenViews.main

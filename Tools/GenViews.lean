/-
gen_views — regenerates `generated/registry.yaml` from the COMPILED environment, and ENFORCES the
anti-drift invariant: every `proven` node's transitive axiom basis must be ⊆ AXIOM_ALLOWLIST.txt
with no `sorryAx`. The YAML registry is a *report*, never a source (ARCHITECTURE.md §1).

  1. import Foundation → every node module is in the Environment.
  2. scan the env for constants of type `Foundation.Meta.NodeMeta`; evalExpr each.
  3. `Lean.collectAxioms node.decl` → transitive axiom basis; flag hasSorry / offlist.
  4. emit `generated/registry.yaml` (sorted by decl for byte-stability).
  5. GATE: if any `proven` node has a sorry or an off-allowlist axiom → exit 1 (CI red).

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
  | .mathematics => "mathematics" | .unflagged => "unflagged"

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
        rows := { decl := nm.decl, rung := nm.rung, kind := kindStr nm.kind,
                  title := nm.title, axioms := axList, hasSorry, offlist,
                  root := rootStr nm.root, imports := nm.imports } :: rows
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

def renderRow (r : NodeRow) : String :=
  let axStr := String.intercalate ", " (r.axioms.map toString)
  let impStr := String.intercalate ", " (r.imports.map fun i => s!"\"{i}\"")
  s!"  - decl: {r.decl}\n    rung: {r.rung}\n    kind: {r.kind}\n    axiom_basis: [{axStr}]\n    sorry: {r.hasSorry}\n    title: \"{r.title}\"\n    root: {r.root}\n    imports: [{impStr}]\n"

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
  if violations.isEmpty && leaks.isEmpty then
    IO.println s!"gen_views OK — {rows.length} nodes; all `proven` nodes ⊆ allowlist, no sorry; rung-clean (no cross-rung leaks)."
    return 0
  else
    IO.eprintln s!"gen_views FAILED — {violations.length} proven node(s) violate the axiom gate; \
      {leaks.length} cross-rung leak(s)."
    return 1

end GenViews

unsafe def main : IO UInt32 := GenViews.main

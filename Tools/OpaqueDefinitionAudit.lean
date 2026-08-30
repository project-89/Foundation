/-
OpaqueDefinitionAudit -- emit the compiled semantic half of the fail-closed
opaque-definition audit.

This tool does not certify an audit and does not bless a manifest.  It imports
the exact fresh root named by the manifest and inventories the scoped modules
reachable from it.  It computes audited transitive dependencies,
external direct Foundation dependencies, and kernel axiom bases, and writes a
canonical JSON report.  The stdlib Python validator owns comparison and the
provisional/sealed state machine.

Run directly (it is intentionally not a Lake/CI target yet):

  lake env lean --run Tools/OpaqueDefinitionAudit.lean -- \
    --manifest <manifest.json> --output <semantic-report.json>
-/
import Lean
import Lean.Linter.EnvLinter.Basic
import Lean.Meta.Constructions.CtorIdx

open Lean Meta

namespace OpaqueDefinitionAudit

/-! ## JSON schema shared with the stdlib validator -/

structure SourceBinding where
  bytes : Nat
  git_blob_oid : String
  path : String
  sha256 : String
  deriving FromJson, ToJson

structure Exemption where
  declaration : String
  reason : String
  deriving FromJson, ToJson

structure AuditScope where
  exemptions : Array Exemption
  «module» : String
  «namespace» : String
  source_path : String
  deriving FromJson, ToJson

structure AuditDeclaration where
  expected_audited_dependencies : Array String
  expected_external_foundation_dependencies : Array String
  forbidden_dependencies : Array String
  kind : String
  name : String
  required_dependencies : Array String
  deriving FromJson, ToJson

structure AuditCard where
  causal_stage : Nat
  code : String
  declarations : Array AuditDeclaration
  opaque_description : String
  reveal : String
  role : String
  deriving FromJson, ToJson

structure KernelTheorem where
  declaration : String
  expected_axioms : Array String
  deriving FromJson, ToJson

structure Placeholder where
  id : String
  reason : String
  deriving FromJson, ToJson

structure Manifest where
  audit_id : String
  cards : Array AuditCard
  fresh_build_target : String
  kernel_theorems : Array KernelTheorem
  kind : String
  load_bearing_source_paths : Array String
  placeholders : Array Placeholder
  role_vocabulary : Array String
  schema_version : Nat
  scopes : Array AuditScope
  source_bindings : Array SourceBinding
  status : String
  deriving FromJson, ToJson

structure ReportScope where
  declarations : Array String
  «module» : String
  «namespace» : String
  deriving ToJson

structure ReportCard where
  code : String
  declarations : Array String
  role : String
  deriving ToJson

structure ReportDeclaration where
  audited_transitive_dependencies : Array String
  axioms : Array String
  external_direct_foundation_dependencies : Array String
  kind : String
  name : String
  deriving ToJson

structure SemanticReport where
  audit_id : String
  cards : Array ReportCard
  declarations : Array ReportDeclaration
  fresh_build_target : String
  kind : String
  load_bearing_source_paths : Array String
  schema_version : Nat
  scopes : Array ReportScope
  source_bindings : Array SourceBinding
  deriving ToJson

/-! ## Deterministic rendering -/

def spaces : Nat → String
  | 0 => ""
  | n + 1 => " " ++ spaces n

partial def renderCanonical (indent : Nat) : Json → String
  | .null => "null"
  | .bool true => "true"
  | .bool false => "false"
  | .num value => value.toString
  | .str value => Json.renderString value
  | .arr values =>
      if values.isEmpty then
        "[]"
      else
        let rendered := values.toList.map fun value =>
          spaces (indent + 2) ++ renderCanonical (indent + 2) value
        "[\n" ++ String.intercalate ",\n" rendered ++
          "\n" ++ spaces indent ++ "]"
  | .obj fields =>
      if fields.isEmpty then
        "{}"
      else
        let pairs :=
          (fields.toList.toArray.qsort fun left right => left.1 < right.1).toList
        let rendered := pairs.map fun (key, value) =>
          spaces (indent + 2) ++ Json.renderString key ++ ": " ++
            renderCanonical (indent + 2) value
        "{\n" ++ String.intercalate ",\n" rendered ++
          "\n" ++ spaces indent ++ "}"

def canonicalJson [ToJson α] (value : α) : String :=
  renderCanonical 0 (toJson value) ++ "\n"

/-! ## Compiled declaration inventory -/

def nameLess (left right : Name) : Bool := left.toString < right.toString

def sortedNames (names : List Name) : Array String :=
  (names.toArray.qsort nameLess).map toString

def moduleOf? (env : Environment) (declaration : Name) : Option Name :=
  match env.getModuleIdxFor? declaration with
  | none => none
  | some index => env.header.moduleNames[index.toNat]?

/-- Transitive dependency closure inside the audited modules.  Imports are
acyclic, so once a dependency leaves these modules it cannot re-enter them.
Compiler auxiliaries inside a scoped module remain traversable.  The start
declaration is excluded. -/
partial def foundationDependencies (scopedModules : NameSet)
    (env : Environment) (start : Name) : NameSet :=
  let rec visit (frontier : List Name) (seen result : NameSet) : NameSet :=
    match frontier with
    | [] => result
    | current :: rest =>
        match env.find? current with
        | none => visit rest seen result
        | some info =>
            let (next, seen, result) :=
              info.getUsedConstantsAsSet.foldl
                (init := (rest, seen, result)) fun (next, seen, result) dependency =>
                  if seen.contains dependency then
                    (next, seen, result)
                  else
                    let seen := seen.insert dependency
                    match moduleOf? env dependency with
                    | some moduleName =>
                        if scopedModules.contains moduleName then
                          (dependency :: next, seen, result.insert dependency)
                        else
                          (next, seen, result)
                    | none => (next, seen, result)
            visit next seen result
  visit [start] (NameSet.empty.insert start) NameSet.empty

def declarationKind? (env : Environment)
    (name : Name) (info : ConstantInfo) : Option String :=
  if name.isInternal || env.isProjectionFn name || Meta.isMatcherCore env name then
    none
  else
    match info with
    | .axiomInfo _ => some "axiom"
    | .defnInfo value =>
        if Meta.isInstanceCore env name then
          some "instance"
        else if value.hints.isAbbrev then
          some "abbrev"
        else
          some "def"
    | .thmInfo _ => some "theorem"
    | .opaqueInfo _ => some "opaque"
    | .inductInfo _ =>
        if isClass env name then
          some "class"
        else if isStructure env name then
          some "structure"
        else
          some "inductive"
    | .quotInfo _ | .ctorInfo _ | .recInfo _ => none

structure ScannedDeclaration where
  name : Name
  kind : String
  info : ConstantInfo

def isSupportedDerivedInstanceInfo (env : Environment) (info : ConstantInfo) : Bool :=
  let body := info.type.getForallBody
  match body.getAppFn.constName? with
  | some className =>
      if className != ``DecidableEq && className != `Fintype &&
          className != ``Repr then
        false
      else
        body.getAppArgs.any fun argument =>
          match argument.getAppFn.constName? with
          | some typeName =>
              match env.find? typeName with
              | some (.inductInfo _) => true
              | _ => false
          | none => false
  | none => false

/-- Mathlib's `deriving Fintype` elaborator creates these two declarations as
side effects of `proxy_equiv%`.  Recognize only the exact documented suffixes
under an inductive parent; source-authored declarations are excluded by the
caller and must still appear in the manifest inventory. -/
def isSupportedFintypeProxyAuxiliary (env : Environment) : Name → Bool
  | .str parent suffix =>
      if suffix != "proxyType" && suffix != "proxyTypeEquiv" then
        false
      else
        match env.find? parent with
        | some (.inductInfo _) => true
        | _ => false
  | _ => false

partial def hasSupportedDerivedInstanceAncestor (env : Environment) : Name → Bool
  | .anonymous => false
  | .str parent _ =>
      match env.find? parent with
      | some info =>
          isSupportedDerivedInstanceInfo env info ||
            hasSupportedDerivedInstanceAncestor env parent
      | none => hasSupportedDerivedInstanceAncestor env parent
  | .num parent _ =>
      match env.find? parent with
      | some info =>
          isSupportedDerivedInstanceInfo env info ||
            hasSupportedDerivedInstanceAncestor env parent
      | none => hasSupportedDerivedInstanceAncestor env parent

def isDerivedDecEqAuxiliary (env : Environment) (name : Name) : Bool :=
  match name with
  | .str parent "ofNat_ctorIdx" =>
      match env.find? parent with
      | some (.inductInfo _) => true
      | _ => false
  | _ => false

def isCompilerGenerated (env : Environment) (name : Name)
    (info : ConstantInfo) (sourceAuthored : Bool) : MetaM Bool := do
  if (← Lean.Linter.EnvLinter.isAutoDecl name) ||
      name.isInternal || env.isProjectionFn name || Meta.isMatcherCore env name ||
      isAuxRecursor env name || isNoConfusion env name || isSparseCasesOn env name ||
      Meta.Match.isMatchEqnTheorem env name || (← Meta.isEqnThm name) ||
      (Meta.declFromEqLikeName env name).isSome ||
      isDerivedDecEqAuxiliary env name ||
      (!sourceAuthored &&
        (isSupportedDerivedInstanceInfo env info ||
          isSupportedFintypeProxyAuxiliary env name ||
          hasSupportedDerivedInstanceAncestor env name)) then
    return true
  if (← isCtorIdx? name).isSome then
    return true
  return match info with
    | .quotInfo _ | .ctorInfo _ | .recInfo _ => true
    | _ => false

def scanScope (env : Environment) (requested : List Name)
    (scope : AuditScope) : MetaM (List ScannedDeclaration) := do
  let moduleName := scope.«module».toName
  let namespaceName := scope.«namespace».toName
  let requestedSet := requested.foldl (init := {}) NameSet.insert
  let exemptionNames := scope.exemptions.toList.map fun row => row.declaration.toName
  let exemptionSet := exemptionNames.foldl (init := {}) NameSet.insert
  let mut rows : List ScannedDeclaration := []
  let mut observedRequested : NameSet := {}
  let mut observedExemptions : NameSet := {}
  let mut unrequested : List Name := []
  let mut unexemptedGenerated : List Name := []
  for (name, info) in env.constants.toList do
    if moduleOf? env name == some moduleName &&
        namespaceName.isPrefixOf name && name != namespaceName then
      if exemptionSet.contains name then
        if !(← isCompilerGenerated env name info (requestedSet.contains name)) then
          throwError "explicit exemption {name} is not compiler-generated"
        observedExemptions := observedExemptions.insert name
      else if (← isCompilerGenerated env name info (requestedSet.contains name)) then
        unexemptedGenerated := name :: unexemptedGenerated
      else
        if requestedSet.contains name then
          if !namespaceName.isPrefixOf name || name == namespaceName then
            throwError "requested declaration {name} lies outside scope {namespaceName}"
          match declarationKind? env name info with
          | none =>
              throwError "requested declaration {name} is compiler-generated or unsupported"
          | some "axiom" =>
              throwError "audited module {moduleName} contains unsupported axiom {name}"
          | some kind =>
              rows := { name, kind, info } :: rows
              observedRequested := observedRequested.insert name
        else
          unrequested := name :: unrequested
  let missingRequested := requested.filter fun name => !observedRequested.contains name
  if !missingRequested.isEmpty then
    throwError "requested declarations absent from compiled module {moduleName}: {sortedNames missingRequested}"
  let missingExemptions := exemptionNames.filter fun name => !observedExemptions.contains name
  if !missingExemptions.isEmpty then
    throwError "explicit compiled exemptions absent from module {moduleName}: {sortedNames missingExemptions}"
  if !unrequested.isEmpty then
    throwError "unclassified primary declarations in compiled module {moduleName}: {sortedNames unrequested}"
  if !unexemptedGenerated.isEmpty then
    throwError "unexempted compiler-generated declarations in compiled module {moduleName}: {sortedNames unexemptedGenerated}"
  return rows.toArray.qsort (fun left right => nameLess left.name right.name) |>.toList

def directExternalDependencies (scopedModules auditedNames : NameSet)
    (env : Environment) (row : ScannedDeclaration) : List Name :=
  row.info.getUsedConstantsAsSet.toList.filter fun dependency =>
    (`Foundation).isPrefixOf dependency &&
      !auditedNames.contains dependency &&
      match moduleOf? env dependency with
      | some moduleName => !scopedModules.contains moduleName
      | none => true

def reportDeclaration (scopedModules auditedNames : NameSet)
    (env : Environment) (row : ScannedDeclaration) : MetaM ReportDeclaration := do
  let auditedDependencies :=
    (foundationDependencies scopedModules env row.name).toList.filter auditedNames.contains
  let externalDependencies :=
    directExternalDependencies scopedModules auditedNames env row
  let axioms := (← collectAxioms row.name).toList
  return {
    audited_transitive_dependencies := sortedNames auditedDependencies
    axioms := sortedNames axioms
    external_direct_foundation_dependencies := sortedNames externalDependencies
    kind := row.kind
    name := row.name.toString
  }

def auditedManifestNames (manifest : Manifest) : NameSet :=
  manifest.cards.foldl (init := {}) fun names card =>
    card.declarations.foldl (init := names) fun names declaration =>
      names.insert declaration.name.toName

def reportCard (card : AuditCard) : ReportCard := {
  code := card.code
  declarations := card.declarations.map (·.name)
  role := card.role
}

def requestedNamesForScope (env : Environment) (manifest : Manifest)
    (scope : AuditScope) : List Name :=
  let namespaceName := scope.«namespace».toName
  let moduleName := scope.«module».toName
  let classified := manifest.cards.foldl (init := []) fun names card =>
    card.declarations.foldl (init := names) fun names declaration =>
      let name := declaration.name.toName
      if namespaceName.isPrefixOf name && moduleOf? env name == some moduleName then
        name :: names
      else
        names
  classified

def buildReport (manifest : Manifest) : MetaM SemanticReport := do
  let env ← getEnv
  let auditedNames := auditedManifestNames manifest
  let scopedModules := manifest.scopes.foldl (init := {}) fun modules scope =>
    modules.insert scope.«module».toName
  let mut reportScopes : Array ReportScope := #[]
  let mut scannedRows : List ScannedDeclaration := []
  for scope in manifest.scopes do
    let scanned ← scanScope env (requestedNamesForScope env manifest scope) scope
    reportScopes := reportScopes.push {
      declarations := scanned.toArray.map fun row => row.name.toString
      «module» := scope.«module»
      «namespace» := scope.«namespace»
    }
    scannedRows := scanned ++ scannedRows
  let mut declarationRows : List ReportDeclaration := []
  for row in scannedRows do
    declarationRows :=
      (← reportDeclaration scopedModules auditedNames env row) :: declarationRows
  let sortedDeclarationRows :=
    declarationRows.toArray.qsort fun left right => left.name < right.name
  return {
    audit_id := manifest.audit_id
    cards := manifest.cards.map reportCard
    declarations := sortedDeclarationRows
    fresh_build_target := manifest.fresh_build_target
    kind := "opaque_definition_audit_semantic_report"
    load_bearing_source_paths := manifest.load_bearing_source_paths
    schema_version := 2
    scopes := reportScopes
    source_bindings := manifest.source_bindings
  }

/-! ## Standalone entry point -/

structure Config where
  manifest : System.FilePath
  output : System.FilePath

def parseArgs : List String → Except String Config
  | "--" :: rest => parseArgs rest
  | ["--manifest", manifest, "--output", output] =>
      return { manifest, output }
  | ["--output", output, "--manifest", manifest] =>
      return { manifest, output }
  | _ => throw "expected exactly --manifest <path> --output <path>"

def readManifest (path : System.FilePath) : IO Manifest := do
  let text ← IO.FS.readFile path
  let json ← match Json.parse text with
    | .ok value => pure value
    | .error error => throw <| IO.userError s!"invalid manifest JSON: {error}"
  match fromJson? json with
  | .ok manifest => pure manifest
  | .error error => throw <| IO.userError s!"manifest schema mismatch: {error}"

unsafe def run (config : Config) : IO UInt32 := do
  let manifest ← readManifest config.manifest
  initSearchPath (← findSysroot)
  -- Import only the exact freshly built root.  Every scoped module must be in
  -- this root's compiled dependency environment; otherwise `scanScope` fails.
  -- Importing scopes independently could load an unrelated stale olean.
  let env ← importModules
    #[{ module := manifest.fresh_build_target.toName }]
    {} (trustLevel := 1024)
  let context : Core.Context := {
    fileName := "<opaque-definition-audit>"
    fileMap := default
    maxHeartbeats := 0
  }
  let (report, _) ← ((buildReport manifest).run').toIO context { env }
  IO.FS.writeFile config.output (canonicalJson report)
  IO.println s!"opaque-definition semantic report: wrote {report.declarations.size} declarations to {config.output}"
  return 0

unsafe def main (args : List String) : IO UInt32 := do
  match parseArgs args with
  | .ok config => run config
  | .error error =>
      IO.eprintln s!"opaque-definition semantic report: FAIL: {error}"
      return 2

end OpaqueDefinitionAudit

unsafe def main (args : List String) : IO UInt32 :=
  OpaqueDefinitionAudit.main args

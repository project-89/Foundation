/-
Foundation.Meta — the node-metadata layer that makes the dependency structure
un-driftable.

Design (grounding-corrected, robust-to-write-without-a-compiler variant):
instead of a custom *parametric attribute* (fiddly metaprogramming), each LT node
is recorded as an ordinary `def _ : NodeMeta` whose `decl` field is a NAME LITERAL
(``theoremName``). Name literals are resolved at elaboration time, so a node that
references a renamed/deleted theorem FAILS TO COMPILE — that is the unforgeable
dependency edge we want. `gen_views` scans the environment for constants of type
`NodeMeta`, runs `Lean.collectAxioms` on each `.decl`, and emits generated/registry.yaml.

STATUS: unverified-pending-build (no Lean toolchain at scaffold time, 2026-05-30).
-/
import Lean
open Lean

namespace Foundation.Meta

/-- The rigor kind of a node. CI enforces the distinction (see ARCHITECTURE.md §2).

`NodeKind` is a registry/epistemic tag, NOT itself a Lean `axiom` declaration:
- `.proven` is the only kind whose kernel axiom basis (`collectAxioms`) is gated against
  `AXIOM_ALLOWLIST.txt` (and which may not use `sorryAx`);
- `.assumed` marks an imported modeling assumption or external value. It is usually a `def`
  or hypothesis, not a Lean `axiom`, and therefore is not an `AXIOM_ALLOWLIST.txt` entry
  (the sole current example is the Rung-1 `def K_BKT : ℝ := 2 / Real.pi`, tagged `.assumed`
  in `Rung1_EM_2D/Critical.lean`);
- `.empirical` / `.numeric` mark external-script or interval-cert backed values, which an
  external gate reruns (Gate 5 / Gate 4);
- `.frontier` is honestly open and the only kind permitted to carry `sorry`. -/
inductive NodeKind where
  | proven      -- a real `theorem`; collectAxioms basis ⊆ allowlist, no sorryAx
  | assumed     -- imported assumption (typically a `def`, e.g. K_BKT); registry tag, not a Lean `axiom` or allowlist entry
  | empirical   -- externally validated value/assumption (Gate 5 reruns the script)
  | numeric     -- a constant backed by an interval cert (Gate 4 reruns it)
  | frontier    -- honestly open; the ONLY kind permitted to carry `sorry`
  deriving Repr, DecidableEq, Inhabited

/-- Birth-rung on the escalation grid (COHERENCE_FIRST_FOUNDATION.md §6).
    0 substrate · 1 EM/2D · 2 matter/3D · 3 strong/SO(3) · 4 gravity/dyn-K. -/
abbrev Rung := Nat

/-- Where a node stands relative to the substrate SPINE (`Foundation.Rung0_Substrate.Spine`; rooting program
2026-10-14). The flag is a declaration of intent that a reviewer checks against the node's imports; it is not
enforced by the kernel. -/
inductive Root where
  | spine        -- states a spine law over the Primitives, or a rooting lemma identifying a representation with one
  | rooted       -- proved about an object a rooting lemma identifies with a spine object (derived from the spine)
  | controller   -- a digital-controller mechanism (gate, bookkeeping, statistical test): no substrate content
  | mathematics  -- general mathematics the program uses (probability, algebra): no substrate content
  | scaffold     -- a learning/memory mechanism stated over a digital representation (linear bank, register table)
                 --   that the substrate vision intends to replace with oscillator dynamics: rooting OWED
  | unrooted     -- substrate or higher-rung physics stated over its own representation, with no rooting lemma
                 --   to the spine yet: rooting OWED (the worklist)
  | unflagged    -- not yet classified (the default for nodes registered before the rooting program)
  deriving Repr, DecidableEq, Inhabited

/-- One node of the derivation DAG. `decl` is a name literal → unforgeable edge. -/
structure NodeMeta where
  decl   : Name
  rung   : Rung
  kind   : NodeKind
  title  : String := ""
  paper  : String := ""   -- source doc establishing this node
  cert   : String := ""   -- numeric: path to interval/repro cert (Gate 4)
  script : String := ""   -- empirical: path to verification artifact (Gate 5)
  root   : Root := .unflagged      -- relation to the spine (see `Root`)
  imports : List String := []      -- EXTERNAL results the node takes as hypotheses (receipts, imported constants,
                                   -- modelling correspondences), each flagged by name; empty = none
  deriving Repr, Inhabited

end Foundation.Meta

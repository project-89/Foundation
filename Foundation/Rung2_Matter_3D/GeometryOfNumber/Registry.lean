import Foundation.Meta
import Foundation.Rung2_Matter_3D.GeometryOfNumber.Ascent
import Foundation.Rung2_Matter_3D.GeometryOfNumber.Rephasing

/-! Public geometry-of-number declarations for the Foundation registry. -/

namespace Foundation.GeometryOfNumber

open Foundation.Meta

/-! ## Ascent -/

def node_product_clr : NodeMeta :=
  { decl := ``product_clr, rung := 2, kind := .proven, root := .rooted,
    title := "Aligned Clifford drift equals spine CLR at the signed row angle" }

def node_cycle_clr : NodeMeta :=
  { decl := ``cycle_clr, rung := 2, kind := .proven, root := .rooted,
    title := "A unit cube root gives the zero-mismatch spine coupling law" }

def node_triangle_clr : NodeMeta :=
  { decl := ``triangle_clr, rung := 2, kind := .proven, root := .rooted,
    title := "Triangle rephasing preserves the live spine coupling update" }

def node_product_ascent : NodeMeta :=
  { decl := ``product_ascent, rung := 2, kind := .proven, root := .rooted,
    title := "Exact instantaneous capital balance along differentiable product and bond motion" }

def node_product_ascent_nonneg : NodeMeta :=
  { decl := ``product_ascent_nonneg, rung := 2, kind := .proven, root := .rooted,
    title := "Product capital has nonnegative derivative at positive strength and nonnegative rate" }

/-! ## Rephasing -/

def node_productBond_drift_rephase : NodeMeta :=
  { decl := ``productBond_drift_rephase, rung := 2, kind := .proven, root := .mathematics,
    title := "Product rephasing preserves a common net score and the aligned drift" }

def node_triangle_rephase : NodeMeta :=
  { decl := ``triangle_rephase, rung := 2, kind := .proven, root := .mathematics,
    title := "The triangle rephasing preserves net score and drift away from solutions" }

end Foundation.GeometryOfNumber

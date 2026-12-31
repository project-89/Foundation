/-
Foundation Rung 4 (`gravity/dyn-K`) — Coherence Bridge Core Trunk-Intake Aggregator.
Imports strictly the 24 reusable `Core/` living-lattice physics modules
(`18` CB-001..CB-011 modules + `6` CB-012B..CB-016 frontier modules;
`312` public theorem/lemma decls + `17` private helpers = `329` total;
`124` registered public `NodeMeta` nodes in `Core/`; zero imports from `SlabControl/`).
Intended entry point for `[FND]` Foundation Lean Steward Mode B trunk deduplication.
-/

import Foundation.Rung4_Gravity_DynK.CoherenceBridge.Core.ActiveGravityControl
import Foundation.Rung4_Gravity_DynK.CoherenceBridge.Core.Clock
import Foundation.Rung4_Gravity_DynK.CoherenceBridge.Core.Dispersion
import Foundation.Rung4_Gravity_DynK.CoherenceBridge.Core.Feedback
import Foundation.Rung4_Gravity_DynK.CoherenceBridge.Core.MicroscopicInertia
import Foundation.Rung4_Gravity_DynK.CoherenceBridge.Core.RecoilBalance
import Foundation.Rung4_Gravity_DynK.CoherenceBridge.Core.Response
import Foundation.Rung4_Gravity_DynK.CoherenceBridge.Core.Slab
import Foundation.Rung4_Gravity_DynK.CoherenceBridge.Core.SpatialMetric
import Foundation.Rung4_Gravity_DynK.CoherenceBridge.Core.Spin2SingleField
import Foundation.Rung4_Gravity_DynK.CoherenceBridge.Core.Stiffness
import Foundation.Rung4_Gravity_DynK.CoherenceBridge.Core.Storage
import Foundation.Rung4_Gravity_DynK.CoherenceBridge.Core.SurfingThermodynamics
import Foundation.Rung4_Gravity_DynK.CoherenceBridge.Core.TransferClock
import Foundation.Rung4_Gravity_DynK.CoherenceBridge.Core.TwoChannel
import Foundation.Rung4_Gravity_DynK.CoherenceBridge.Core.UnifiedSU2Substrate
import Foundation.Rung4_Gravity_DynK.CoherenceBridge.Core.UniversalityMetric
import Foundation.Rung4_Gravity_DynK.CoherenceBridge.Core.WallBound

-- Post-07H Frontier Campaign (CB-012B..CB-016, 6 modules, 59 public theorems + 5 lemmas)
import Foundation.Rung4_Gravity_DynK.CoherenceBridge.Core.LivingBondThermodynamics
import Foundation.Rung4_Gravity_DynK.CoherenceBridge.Core.Living5DBulkWall
import Foundation.Rung4_Gravity_DynK.CoherenceBridge.Core.GaplessSpin2LivingGravity
import Foundation.Rung4_Gravity_DynK.CoherenceBridge.Core.IntrinsicFluidizedSpin2Emergence
import Foundation.Rung4_Gravity_DynK.CoherenceBridge.Core.LivingTensionSphereAndMetricBridge
import Foundation.Rung4_Gravity_DynK.CoherenceBridge.Core.ResonantCouplingEnergyBridge

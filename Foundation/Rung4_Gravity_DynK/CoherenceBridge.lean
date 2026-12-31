/-
Foundation Rung 4 (`gravity/dyn-K`) — Coherence Bridge Unified Aggregator.
Imports `CoherenceBridgeCore` (24 `Core` trunk modules: 18 CB-001..CB-011 + 6 CB-012B..CB-016)
plus all 43 `SlabControl` / exploratory keep-local companions
(49 lock-introduced + 17 post-lock + 1 exploratory = 67 modules;
578 public theorem/lemma decls + 30 private helpers = 608 total;
171 registered Rung-4 `NodeMeta` nodes: 124 `Core` + 47 `SlabControl`).
-/

-- Core reusable living-lattice physics & response-geometry aggregator (24 modules)
import Foundation.Rung4_Gravity_DynK.CoherenceBridgeCore

-- Slab-control, pulse/corridor bookkeeping & exploratory audit companions (43 keep-local modules)
import Foundation.Rung4_Gravity_DynK.CoherenceBridge.SlabControl.Bias
import Foundation.Rung4_Gravity_DynK.CoherenceBridge.SlabControl.BlockMemory
import Foundation.Rung4_Gravity_DynK.CoherenceBridge.SlabControl.BridgeAudit
import Foundation.Rung4_Gravity_DynK.CoherenceBridge.SlabControl.CadencePulse
import Foundation.Rung4_Gravity_DynK.CoherenceBridge.SlabControl.ClockPulse
import Foundation.Rung4_Gravity_DynK.CoherenceBridge.SlabControl.CommonShift
import Foundation.Rung4_Gravity_DynK.CoherenceBridge.SlabControl.CorridorBalance
import Foundation.Rung4_Gravity_DynK.CoherenceBridge.SlabControl.CorridorOccupancy
import Foundation.Rung4_Gravity_DynK.CoherenceBridge.SlabControl.CorridorResidual
import Foundation.Rung4_Gravity_DynK.CoherenceBridge.SlabControl.CrossMargin
import Foundation.Rung4_Gravity_DynK.CoherenceBridge.SlabControl.DriftPartition
import Foundation.Rung4_Gravity_DynK.CoherenceBridge.SlabControl.DriveAveraging
import Foundation.Rung4_Gravity_DynK.CoherenceBridge.SlabControl.ElasticHistory
import Foundation.Rung4_Gravity_DynK.CoherenceBridge.SlabControl.Endpoint
import Foundation.Rung4_Gravity_DynK.CoherenceBridge.SlabControl.ExchangeReturn
import Foundation.Rung4_Gravity_DynK.CoherenceBridge.SlabControl.ExchangeWork
import Foundation.Rung4_Gravity_DynK.CoherenceBridge.SlabControl.FilterWork
import Foundation.Rung4_Gravity_DynK.CoherenceBridge.SlabControl.GapBudget
import Foundation.Rung4_Gravity_DynK.CoherenceBridge.SlabControl.IndividualReturn
import Foundation.Rung4_Gravity_DynK.CoherenceBridge.SlabControl.InteriorWrite
import Foundation.Rung4_Gravity_DynK.CoherenceBridge.SlabControl.LoadWindow
import Foundation.Rung4_Gravity_DynK.CoherenceBridge.SlabControl.MatchedKick
import Foundation.Rung4_Gravity_DynK.CoherenceBridge.SlabControl.MovingWall
import Foundation.Rung4_Gravity_DynK.CoherenceBridge.SlabControl.ObserverPulse
import Foundation.Rung4_Gravity_DynK.CoherenceBridge.SlabControl.PeakBalance
import Foundation.Rung4_Gravity_DynK.CoherenceBridge.SlabControl.RateFilter
import Foundation.Rung4_Gravity_DynK.CoherenceBridge.SlabControl.ReciprocalGap
import Foundation.Rung4_Gravity_DynK.CoherenceBridge.SlabControl.ReciprocalTangent
import Foundation.Rung4_Gravity_DynK.CoherenceBridge.SlabControl.ReleaseBalance
import Foundation.Rung4_Gravity_DynK.CoherenceBridge.SlabControl.RepeatDrift
import Foundation.Rung4_Gravity_DynK.CoherenceBridge.SlabControl.RepeatHold
import Foundation.Rung4_Gravity_DynK.CoherenceBridge.SlabControl.SlopeLedger
import Foundation.Rung4_Gravity_DynK.CoherenceBridge.SlabControl.SoftSide
import Foundation.Rung4_Gravity_DynK.CoherenceBridge.SlabControl.SteadyGradient
import Foundation.Rung4_Gravity_DynK.CoherenceBridge.SlabControl.StrengthPulse
import Foundation.Rung4_Gravity_DynK.CoherenceBridge.SlabControl.SupportHandoff
import Foundation.Rung4_Gravity_DynK.CoherenceBridge.SlabControl.SupportSecant
import Foundation.Rung4_Gravity_DynK.CoherenceBridge.SlabControl.SurpriseChoice
import Foundation.Rung4_Gravity_DynK.CoherenceBridge.SlabControl.TimingWindow
import Foundation.Rung4_Gravity_DynK.CoherenceBridge.SlabControl.WallLoad
import Foundation.Rung4_Gravity_DynK.CoherenceBridge.SlabControl.WallRatio
import Foundation.Rung4_Gravity_DynK.CoherenceBridge.SlabControl.WallTurn
import Foundation.Rung4_Gravity_DynK.CoherenceBridge.SlabControl.WindowMargin

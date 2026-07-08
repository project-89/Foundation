-- foundation/ root aggregator. Importing `Foundation` pulls every node module,
-- so `gen_views` (and CI) see the whole environment.
-- STATUS: unverified-pending-build (no toolchain at scaffold time). See SCAFFOLD_STATUS.md.
import Foundation.Meta
import Foundation.Rung0_Substrate.Primitives
import Foundation.Rung0_Substrate.Capital
import Foundation.Rung0_Substrate.Bessel
import Foundation.Rung0_Substrate.BesselDeriv
import Foundation.Rung0_Substrate.EntropySpectrum
import Foundation.Rung0_Substrate.R0Monotone
import Foundation.Rung0_Substrate.BesselFamily
import Foundation.Rung0_Substrate.CLR
import Foundation.Rung0_Substrate.Fiedler
import Foundation.Rung0_Substrate.R0Interval
import Foundation.Rung0_Substrate.BandEdge
import Foundation.Rung0_Substrate.VortexMarginality
import Foundation.Rung0_Substrate.McBryanSpencer
import Foundation.Rung0_Substrate.Ascent
import Foundation.Rung0_Substrate.LaSalle
import Foundation.Rung0_Substrate.GibbsEntropy
import Foundation.Rung0_Substrate.HellmannFeynman
import Foundation.Rung0_Substrate.FiniteTempEP
import Foundation.Rung0_Substrate.KKT
import Foundation.Rung0_Substrate.ChannelCapacity
import Foundation.Rung0_Substrate.ModeMap
import Foundation.Rung0_Substrate.Kuramoto
import Foundation.Rung0_Substrate.GroundedLaplacian
import Foundation.Rung0_Substrate.KuramotoFlow
import Foundation.Rung0_Substrate.KuramotoFlowGlobal
import Foundation.Rung0_Substrate.ProjectedAscent
import Foundation.Rung0_Substrate.BesselTuran
import Foundation.Rung0_Substrate.NestedDepth
import Foundation.Rung1_EM_2D.Critical
import Foundation.Rung2_Matter_3D.Diamond
import Foundation.Rung2_Matter_3D.Dirac
import Foundation.Rung2_Matter_3D.BravaisBound
import Foundation.Rung2_Matter_3D.CodimTwo
import Foundation.Rung2_Matter_3D.Simplex

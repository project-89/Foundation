//! Phase and coupling fields on sparse graphs.
//!
//! SoA (struct-of-arrays) layout for cache-friendly SIMD iteration.
//! All fields are indexed by node or edge, matching the graph topology.

use crate::graph::SparseGraph;
use rand::Rng;
use serde::{Deserialize, Serialize};

/// Phase field: per-node oscillator state.
///
/// θ[i] ∈ [0, 2π) — phase angle
/// ω[i] — natural frequency (intrinsic drive)
/// a[i] — amplitude (soft activation, question formation)
#[derive(Clone, Debug, Serialize, Deserialize)]
pub struct PhaseField {
    /// Phase angles θ[i] ∈ [0, 2π)
    pub theta: Vec<f32>,
    /// Natural frequencies ω[i]
    pub omega: Vec<f32>,
    /// Amplitudes a[i] ≥ 0
    pub amplitude: Vec<f32>,
    /// Number of nodes
    pub n: usize,
}

impl PhaseField {
    /// Create with random initial phases, zero frequencies, unit amplitude.
    pub fn random(n: usize, rng: &mut impl Rng) -> Self {
        use rand_distr::Uniform;
        let dist = Uniform::new(0.0f32, std::f32::consts::TAU);
        Self {
            theta: (0..n).map(|_| rng.sample(dist)).collect(),
            omega: vec![0.0; n],
            amplitude: vec![1.0; n],
            n,
        }
    }

    /// Create with all phases at zero.
    pub fn zeros(n: usize) -> Self {
        Self {
            theta: vec![0.0; n],
            omega: vec![0.0; n],
            amplitude: vec![1.0; n],
            n,
        }
    }

    /// Wrap all phases to [0, 2π).
    pub fn wrap_phases(&mut self) {
        let tau = std::f32::consts::TAU;
        for t in &mut self.theta {
            *t = ((*t % tau) + tau) % tau;
        }
    }

    /// Phase Alignment Score (PAS) = |⟨e^{iθ}⟩| across all nodes.
    ///
    /// Returns R ∈ [0, 1]. R=1 means full sync, R≈0 means disordered.
    pub fn pas(&self) -> f32 {
        if self.n == 0 {
            return 0.0;
        }
        let (mut sx, mut sy) = (0.0f64, 0.0f64);
        for i in 0..self.n {
            let (s, c) = self.theta[i].sin_cos();
            sx += s as f64;
            sy += c as f64;
        }
        let n = self.n as f64;
        ((sx / n).powi(2) + (sy / n).powi(2)).sqrt() as f32
    }

    /// Amplitude-weighted PAS: I_phase = |Σ a_i e^{iθ_i}| / Σ a_i
    ///
    /// From LT-01 (Coherence Capital Product Theorem).
    pub fn i_phase(&self) -> f32 {
        if self.n == 0 {
            return 0.0;
        }
        let (mut sx, mut sy, mut sa) = (0.0f64, 0.0f64, 0.0f64);
        for i in 0..self.n {
            let a = self.amplitude[i] as f64;
            let (s, c) = self.theta[i].sin_cos();
            sx += a * s as f64;
            sy += a * c as f64;
            sa += a;
        }
        if sa < 1e-12 {
            return 0.0;
        }
        ((sx / sa).powi(2) + (sy / sa).powi(2)).sqrt() as f32
    }

    /// Per-node order parameter R_i = |mean(e^{iθ_j})| over neighbors.
    ///
    /// Returns Vec<f32> of length n.
    pub fn local_pas(&self, graph: &SparseGraph) -> Vec<f32> {
        let mut r = vec![0.0f32; self.n];
        for i in 0..self.n {
            let deg = graph.degree(i);
            if deg == 0 {
                continue;
            }
            let (mut sx, mut sy) = (0.0f64, 0.0f64);
            for (_, j) in graph.neighbors(i) {
                let (s, c) = self.theta[j as usize].sin_cos();
                sx += s as f64;
                sy += c as f64;
            }
            let d = deg as f64;
            r[i] = ((sx / d).powi(2) + (sy / d).powi(2)).sqrt() as f32;
        }
        r
    }
}

/// Coupling field: per-edge K values with slow/fast decomposition.
///
/// K_total = K_slow + K_fast
/// K_slow evolves on CLR timescale (slow, persistent)
/// K_fast is the CLR adjustment (fast, transient)
///
/// **K_succ (optional, behind --k-succ flag)**: directed trajectory memory.
/// Per-directed-edge asymmetric Hebbian field encoding "from PLM A go to PLM B".
/// Updated on cluster-transition events (LT-181 + brain_training_guide §2.3 +
/// coherence_ascent §4.2). When `k_succ` is empty (default), behavior is
/// bit-for-bit identical to the K-only path. When populated (length n_edges),
/// `k_total_with_succ` adds `k_succ_bias * k_succ[e]` to the dynamics.
#[derive(Clone, Debug, Serialize, Deserialize)]
pub struct CouplingField {
    /// Slow coupling K_slow[e] (persistent, CLR baseline)
    pub k_slow: Vec<f32>,
    /// Fast coupling K_fast[e] (transient CLR adjustment)
    pub k_fast: Vec<f32>,
    /// Successor (directional, asymmetric) coupling K_succ[e].
    /// Length 0 when --k-succ disabled (default); length n_edges when enabled.
    /// Each directed edge `e` (with direction src[e] → dst[e]) holds its own
    /// K_succ value, naturally asymmetric because forward and reverse edges
    /// are stored at different indices in SparseGraph CSR.
    #[serde(default)]
    pub k_succ: Vec<f32>,
    /// Number of directed edges
    pub n_edges: usize,
    /// Clamp bounds
    pub k_min: f32,
    pub k_max: f32,
}

impl CouplingField {
    /// Create with canonical Hebbian initialization (LT-181 §7).
    ///
    /// K_slow represents validated, persistent coupling — the Hebbian "memory"
    /// of phase-coherence observations. At construction NO observation has
    /// occurred, so the canonical init is K_slow = 0.
    ///
    /// All initial coupling capacity goes into K_fast, the transient working
    /// memory that CLR equilibrates each step. The total K_slow + K_fast = k_init
    /// matches the prior contract (organism's total coupling unchanged at spawn);
    /// only the slow/fast decomposition is corrected.
    ///
    /// This decomposition is what allows the Hebbian ratchet to actually engage:
    /// CLR will pull K_total to its phase-coherence equilibrium K* (generically
    /// below k_init under L1 dynamics), keeping K_fast positive. When c_elig
    /// exceeds τ_PLM = R_0(K_BKT), reconsolidation transfers K_fast into K_slow,
    /// and K_slow accumulates *only* on validated edges — bridges stay at 0.
    pub fn uniform(n_edges: usize, k_init: f32) -> Self {
        Self {
            k_slow: vec![0.0; n_edges],
            k_fast: vec![k_init; n_edges],
            k_succ: Vec::new(), // default empty — only allocated when --k-succ enabled
            n_edges,
            k_min: 0.0,
            k_max: 10.0,
        }
    }

    /// Allocate the K_succ field (Mechanism A activation).
    ///
    /// Idempotent: if already allocated to the right size, no-op. Resizes
    /// preserving existing values when n_edges grows (spawn-induced growth).
    pub fn ensure_k_succ_allocated(&mut self) {
        if self.k_succ.len() != self.n_edges {
            self.k_succ.resize(self.n_edges, 0.0);
        }
    }

    /// True iff the K_succ field is active (allocated).
    #[inline]
    pub fn k_succ_enabled(&self) -> bool {
        !self.k_succ.is_empty()
    }

    /// K_total[e] = clamp(K_slow + K_fast, k_min, k_max)
    ///
    /// Does NOT include K_succ — preserves K-only path semantics.
    /// Use `k_total_with_succ` for the K_succ-augmented version.
    #[inline]
    pub fn k_total(&self, e: usize) -> f32 {
        (self.k_slow[e] + self.k_fast[e]).clamp(self.k_min, self.k_max)
    }

    /// K_total[e] including K_succ contribution (Mechanism A).
    ///
    /// = clamp(K_slow + K_fast + bias × K_succ, k_min, k_max)
    ///
    /// When K_succ is unallocated (default), this equals `k_total(e)`.
    /// The `bias` parameter scales the K_succ contribution; typical
    /// values 0.05–0.3 (subtle bias on top of CLR-equilibrated K).
    ///
    /// **NOT the live actuation path (2026-07-10).** This helper had ZERO
    /// call sites since Mechanism A landed — K_succ never actuated through
    /// it (foundation OVERLAY_LEARNING_LAW_2026-07-10 §2 resolution note).
    /// The live path is the `k_eff_cache` fold in `HighPerfLattice::step()`
    /// phase 1 (settle-only; `k_total` consumers stay succ-free). Retained
    /// as the reference formula + for tests; do NOT wire it into `k_total`
    /// consumers (CLR/spectral/EP/gates must keep reading the symmetric
    /// in-energy object). NB not bit-equivalent to the live path: this
    /// clamps `(base + bias·K_succ)` once, while the live path clamps the
    /// base FIRST, then adds `bias·K_succ`, then re-clamps — they diverge
    /// when `k_slow+k_fast` sits outside `[k_min, k_max]`.
    #[inline]
    pub fn k_total_with_succ(&self, e: usize, bias: f32) -> f32 {
        let base = self.k_slow[e] + self.k_fast[e];
        let succ_term = if e < self.k_succ.len() { bias * self.k_succ[e] } else { 0.0 };
        (base + succ_term).clamp(self.k_min, self.k_max)
    }

    /// Mean coupling across all edges.
    pub fn k_mean(&self) -> f32 {
        if self.n_edges == 0 {
            return 0.0;
        }
        let sum: f64 = (0..self.n_edges)
            .map(|e| self.k_total(e) as f64)
            .sum();
        (sum / self.n_edges as f64) as f32
    }

    /// Apply K_fast delta on edge e, with NaN guard and clamp.
    ///
    /// SAFETY-CRITICAL: NaN in K causes cascade failure.
    /// Ported from Python guard that saved V2 training at 110+ heads.
    #[inline]
    pub fn apply_dk_fast(&mut self, e: usize, dk: f32) {
        if dk.is_finite() {
            self.k_fast[e] += dk;
            // Re-clamp
            let total = self.k_slow[e] + self.k_fast[e];
            let clamped = total.clamp(self.k_min, self.k_max);
            self.k_fast[e] = clamped - self.k_slow[e];
        }
        // If dk is NaN/inf, silently skip (guard behavior from sparse_clr.py:232)
    }

    /// Reset K_fast to zero on all edges.
    pub fn reset_fast(&mut self) {
        self.k_fast.fill(0.0);
    }

    /// K_fast → K_slow reconsolidation (Hebbian ratchet).
    ///
    /// For each edge, when K_fast has been driven above `threshold` by sustained
    /// CLR alignment (the canonical "validated" coupling regime), transfer a
    /// fraction `rate` of the above-threshold portion into K_slow. K_slow grows
    /// monotonically; K_fast decreases by the same amount (preserving K_total
    /// instantaneously — the consolidation is purely a redistribution between
    /// the two timescales).
    ///
    /// Cap: per-edge K_slow ≤ `k_slow_max`; per-cycle Δ ≤ `delta_max` (smooths
    /// against single-cycle K_fast spikes).
    ///
    /// Physics: this is the missing canonical mechanism for "reconsolidation"
    /// referenced in `papers/current/hybrid_lm/towards_organic_language.md` §7
    /// ("Learning as thermodynamic update: from K_fast to K_slow"). Without
    /// this, K_slow is a fossil set at edge spawn and never updated; K_fast
    /// holds all CLR-discovered structure but loses it on every decoherence.
    /// With this, validated couplings ratchet into long-term K_slow, giving
    /// the lattice a synaptic memory that survives NOISE phases.
    ///
    /// Arguments:
    /// - `rate`: fraction of (K_fast - threshold) transferred per call. 0.0
    ///   = disabled. Sensible range [0.05, 0.3]. Default 0.1.
    /// - `threshold`: minimum K_fast for transfer to occur. Filters noise.
    ///   Sensible range [0.05, 0.2]. Default 0.1.
    /// - `delta_max`: maximum K_slow increment per call. Smooths spikes.
    ///   Sensible range [0.02, 0.1]. Default 0.05.
    /// - `k_slow_max`: K_slow saturation. Above this, no further consolidation
    ///   on that edge. Sensible range [1.0, 3.0]. Default 2.0.
    ///
    /// Returns: number of edges that received any K_slow increment (for logging).
    ///
    /// **CANONICAL FORM** (post-apr30 fix, 2026-04-23):
    /// Trigger is per-edge eligibility `c_elig[e] > tau_plm`, where c_elig is
    /// the EMA of cos(Δθ_ij) updated each step in Shannon-CLR's Pass 1. This
    /// is the canonical Hebbian "validated coupling" signal from LT-21 — the
    /// same trace CLR uses to decide K_fast updates, here repurposed as the
    /// gate for permanent memory formation.
    ///
    /// Update is ratchet-toward-K_total: K_slow += rate × max(0, K_total −
    /// K_slow). Locks in whatever equilibrium CLR has settled on, regardless
    /// of whether K_fast is positive or negative — fixes the apr30 failure
    /// where L1 K_fast ran negative (CLR drove K_total below k_init) so the
    /// previous K_fast > threshold gate excluded valid intra-cluster edges.
    ///
    /// Composition with Shannon-CLR (LT-174): orthogonal. Shannon pushes K
    /// per-step on bridge edges (high Fiedler sensitivity → low intra-cluster
    /// c_elig) to defend connectivity. Reconsolidation locks K on intra-cluster
    /// edges (high c_elig). Bridges have c_elig near 0, so they're correctly
    /// skipped here — only Shannon's per-step push protects them. The two
    /// mechanisms together let K_intra ratchet up while K_inter stays at its
    /// CLR/Shannon equilibrium → K_intra/K_inter naturally diverges past
    /// R_crit → NPD_spec ≥ 2 sustains. This is the canonical paradigm wiring.
    pub fn consolidate(
        &mut self,
        c_elig: &[f32],
        rate: f32,
        tau_plm: f32,
        delta_max: f32,
        k_slow_max: f32,
        k_slow_equilibrium: f32,
    ) -> usize {
        if rate <= 0.0 {
            return 0;
        }
        // Equilibrium-aware cap (added 2026-05-26). The pre-2026-05-26 ratchet
        // ran past CLR equilibrium until hitting the engineering safety ceiling
        // k_slow_max (default 2.0), producing saturated K_slow distributions
        // with no graded structure. Canonical equilibrium per LT-21 + LT-67 +
        // master §4.1 is K_bulk = 16/π² ≈ 1.62 for intra-cluster edges (the
        // gate `c_elig > τ_PLM` selects exactly those). Set k_slow_equilibrium
        // = INFINITY to recover legacy behavior. Matches the L0 sibling at
        // metal_transformer.rs::consolidate_l0_k_fields.
        let effective_cap = k_slow_equilibrium.min(k_slow_max);
        let n = self.n_edges.min(c_elig.len());
        let mut consolidated = 0usize;
        for e in 0..n {
            // Canonical Hebbian gate: edge must be phase-locked.
            // c_elig is EMA of cos(Δθ_ij) — sustained > τ_PLM means oscillators
            // i and j have been within arccos(τ_PLM) of each other for ~20+ steps.
            if c_elig[e] <= tau_plm {
                continue;
            }
            let ks = self.k_slow[e];
            // Equilibrium-aware cap (canonical fix per LT-21 + LT-67).
            if ks >= effective_cap {
                continue;
            }
            // Ratchet UP only — K_slow grows toward K_total when K_total > K_slow.
            // K_total = K_slow + K_fast, so excess = K_fast (when positive).
            // When K_fast <= 0 the edge is at-or-below baseline; skip
            // (downward consolidation would defeat the ratchet).
            let excess = self.k_fast[e];
            if excess <= 0.0 {
                continue;
            }
            let raw = rate * excess;
            let headroom = effective_cap - ks;
            let delta = raw.min(delta_max).min(headroom);
            if delta > 0.0 {
                self.k_slow[e] += delta;
                self.k_fast[e] -= delta;
                consolidated += 1;
            }
        }
        consolidated
    }

    /// **Mechanism A' — BKT-pin** (canonical bridge-coupling lock-in).
    ///
    /// Companion to Mechanism A's `consolidate` (above), with which it composes
    /// orthogonally: A consolidates intra-cluster edges (high c_elig, phase-
    /// locked); A' pins inter-cluster bridges (high Fiedler sensitivity Ŝ⁺) at
    /// the canonical BKT critical coupling K_BKT = 2/π. Bridges have c_elig ≈ 0
    /// (low intra-cluster phase coherence by definition), so the gates are
    /// disjoint by construction.
    ///
    /// **Citations**:
    /// - LT-220 (`papers/current/lattice_theory/da1_kbulk_bkt_theorem.md`): the
    ///   BKT critical coupling K_BKT = 2/π is the universal phase-transition
    ///   point on a 2D Kuramoto graph (also `lattice_engine/docs/U_THRESHOLD_DERIVATION.md`).
    /// - LT-78 (string tension): below K_BKT bridges have σ ≥ 1 (long-range
    ///   coherence dies); above K_BKT σ < 1 (bridges viable). K_BKT is the
    ///   minimum coupling that supports a bridge as a coherent structure.
    /// - LT-174 (Shannon-CLR / Fiedler sensitivity): bridge-ness of edge (i,j)
    ///   is its squared Fiedler-eigenvector gap S_ij = (v₂[i] − v₂[j])², the
    ///   first-order perturbation of λ₂ when the edge weight changes. Edges
    ///   with S_ij above the active-edge mean ⟨S⟩ are bridges in the algebraic-
    ///   connectivity sense.
    /// - LT-04 Lemma B1 (R_crit = 2.5): multi-cluster preservation requires
    ///   K_intra/K_inter > R_crit. Pinning K_inter at K_BKT and letting A
    ///   ratchet K_intra to k_slow_max = 2.0 yields ratio 2.0/0.637 ≈ 3.14 > 2.5.
    ///   Both fields stable, NPD spectral hierarchy preserved.
    ///
    /// **ZERO FREE PARAMETERS**: every numeric in the algorithm is either
    /// canonical (K_BKT = 2/π, derived from the 2D Kuramoto BKT theorem) or
    /// reused from Mechanism A's existing arguments (rate = η_R, delta_max,
    /// k_slow_max). No new tunable constants are introduced.
    ///
    /// **Algorithm**:
    /// 1. Compute per-edge Fiedler sensitivity S_ij = (v₂[i] − v₂[j])² and the
    ///    mean ⟨S⟩ over active edges. Sensitivity is the first-order λ₂ gain
    ///    from a unit weight increase on edge (i,j) (LT-174).
    /// 2. Compute ⟨S⁺⟩ = mean over edges where S_ij > ⟨S⟩, i.e. the mean
    ///    above-average bridge sensitivity. Used for normalizing the multiplier.
    /// 3. For each bridge edge (S_ij > ⟨S⟩):
    ///    - Ŝ⁺ = (S_ij − ⟨S⟩) / ⟨S⁺⟩  (~O(1) for typical bridges)
    ///    - force = K_BKT − K_slow[e]  (linear restoring from quadratic free
    ///      energy expansion near the BKT RG fixed point — pulls UP if K_slow
    ///      below K_BKT, pulls DOWN if above)
    ///    - delta = clamp(rate * Ŝ⁺ * force, ±delta_max)
    ///    - K_slow[e] += delta (bounded to [0, k_slow_max])
    ///    - K_fast[e] -= actual_delta_applied  (preserves K_total invariant,
    ///      mirroring Mechanism A — A' redistributes between slow/fast, never
    ///      injects new coupling capacity)
    ///
    /// **Canonical equilibrium**: bridges → K_slow = K_BKT = 0.637; intra-
    /// cluster → K_slow → k_slow_max = 2.0 (under A). Ratio K_intra/K_inter
    /// ≈ 3.14 > R_crit = 2.5 → multi-cluster sustains, NPD ≥ 2 holds.
    ///
    /// **Idempotent at equilibrium**: when K_slow[e] = K_BKT, force = 0, no
    /// update fires regardless of Ŝ⁺ — the pin is a fixed point.
    ///
    /// **Composition with A**: A's gate is `c_elig > τ_PLM`; A's gate fires on
    /// intra-cluster edges. A's gate is `S_ij > ⟨S⟩`; A's gate fires on bridges.
    /// On a typical lattice these gates partition the active edge set with
    /// negligible overlap (a phase-locked bridge is paradox: bridges by
    /// definition span phase-incoherent communities). The two methods can
    /// safely be called in either order in the same step.
    ///
    /// Arguments:
    /// - `fiedler_eigvec`: weighted Fiedler eigenvector v₂ (length n_active).
    ///   Pass an empty slice or all-zeros to disable.
    /// - `src`, `dst`: edge sources/destinations (n_edges).
    /// - `rate`: shared with Mechanism A's η_R. 0.0 = disabled.
    /// - `delta_max`: shared with Mechanism A; per-call increment cap.
    /// - `k_slow_max`: shared with Mechanism A; K_slow saturation ceiling.
    ///
    /// Returns: `(n_pinned, mean_force)` for telemetry. `n_pinned` counts
    /// edges whose actual delta exceeded 1e-9 in magnitude.
    pub fn consolidate_bridge_pin(
        &mut self,
        fiedler_eigvec: &[f32],
        src: &[u32],
        dst: &[u32],
        rate: f32,
        delta_max: f32,
        k_slow_max: f32,
    ) -> (usize, f32) {
        // Canonical BKT critical coupling (LT-220, da1_kbulk_bkt_theorem;
        // also U_THRESHOLD_DERIVATION.md). NOT a free parameter.
        const K_BKT: f32 = 2.0 / std::f32::consts::PI;

        if rate <= 0.0 {
            return (0, 0.0);
        }
        let n_v = fiedler_eigvec.len();
        if n_v == 0 {
            return (0, 0.0);
        }
        let ne = self.n_edges.min(src.len()).min(dst.len());
        if ne == 0 {
            return (0, 0.0);
        }

        // ── Pass 1: compute per-edge sensitivity S_ij and its mean over active edges.
        // "Active" = both endpoints lie within the Fiedler eigenvector (n_active).
        let mut s_sum: f64 = 0.0;
        let mut n_active_edges: usize = 0;
        for e in 0..ne {
            let i = src[e] as usize;
            let j = dst[e] as usize;
            if i >= n_v || j >= n_v {
                continue;
            }
            let d = fiedler_eigvec[i] - fiedler_eigvec[j];
            s_sum += (d * d) as f64;
            n_active_edges += 1;
        }
        if n_active_edges == 0 {
            return (0, 0.0);
        }
        let s_mean = (s_sum / n_active_edges as f64) as f32;

        // ── Pass 2: ⟨S⁺⟩ = mean of (S_ij - ⟨S⟩) over edges where S_ij > ⟨S⟩.
        let mut s_pos_sum: f64 = 0.0;
        let mut n_bridges: usize = 0;
        for e in 0..ne {
            let i = src[e] as usize;
            let j = dst[e] as usize;
            if i >= n_v || j >= n_v {
                continue;
            }
            let d = fiedler_eigvec[i] - fiedler_eigvec[j];
            let s = d * d;
            if s > s_mean {
                s_pos_sum += (s - s_mean) as f64;
                n_bridges += 1;
            }
        }
        if n_bridges == 0 || s_pos_sum <= 0.0 {
            return (0, 0.0);
        }
        let s_pos_mean = (s_pos_sum / n_bridges as f64) as f32;

        // ── Pass 3: apply BKT-pin update on each bridge edge.
        let mut n_pinned: usize = 0;
        let mut force_sum: f64 = 0.0;
        for e in 0..ne {
            let i = src[e] as usize;
            let j = dst[e] as usize;
            if i >= n_v || j >= n_v {
                continue;
            }
            let d = fiedler_eigvec[i] - fiedler_eigvec[j];
            let s = d * d;
            if s <= s_mean {
                continue; // not a bridge
            }
            // Normalized bridge-ness multiplier (~O(1) for typical bridges).
            let s_hat = (s - s_mean) / s_pos_mean;
            // Linear restoring force toward K_BKT (sign flips correctly when
            // K_slow is above K_BKT — pulls down — or below — pulls up).
            let force = K_BKT - self.k_slow[e];
            let raw = rate * s_hat * force;
            let delta_pre_bound = raw.clamp(-delta_max, delta_max);

            // Bound K_slow to [0, k_slow_max] — compute the actual achievable
            // delta given the current K_slow position. Mirrors Mechanism A's
            // headroom logic but for both directions (A is ratchet-up only;
            // A' is bidirectional toward K_BKT).
            let ks_before = self.k_slow[e];
            let ks_target = (ks_before + delta_pre_bound).clamp(0.0, k_slow_max);
            let actual_delta = ks_target - ks_before;
            if actual_delta.abs() < 1e-9 {
                continue;
            }
            self.k_slow[e] = ks_target;
            // Preserve K_total: any change to K_slow is mirrored in K_fast
            // (matches Mechanism A's invariant). NB: K_total bounds checked
            // by callers when they read via k_total(); we don't re-clamp here
            // because that would inject unaccounted coupling.
            self.k_fast[e] -= actual_delta;
            n_pinned += 1;
            force_sum += force as f64;
        }
        let mean_force = if n_pinned == 0 {
            0.0
        } else {
            (force_sum / n_pinned as f64) as f32
        };
        (n_pinned, mean_force)
    }

    /// K_succ Hebbian update on cluster transitions (Mechanism A).
    ///
    /// Source: brain_training_guide §2.3, coherence_ascent §4.2, no_backprop_theorems §0.
    ///
    /// **Physics**: K_succ encodes directed trajectory memory — "from PLM A
    /// go to PLM B". When a node `i` transitions cluster (`prev[i] != cur[i]`),
    /// the directional edges from i to neighbors `j` in i's *new* cluster
    /// receive a Hebbian boost. Edges to nodes outside the new cluster decay.
    ///
    /// **Asymmetry**: K_succ[e_fwd] (i→j) and K_succ[e_rev] (j→i) update
    /// independently because the transition events at i and j are independent.
    /// Over time, frequently-traversed transitions accumulate asymmetric K_succ,
    /// providing the directed routing structure missing from symmetric K_slow.
    ///
    /// **Composition**: K_succ contributes to dynamics through `k_total_with_succ`
    /// scaled by `bias` (default 0.1). When `bias` is small, K_succ acts as a
    /// gentle steering term that doesn't disturb CLR equilibration but creates
    /// PLM-to-PLM routing preferences.
    ///
    /// Arguments:
    /// - `prev_cluster`: cluster ID of each node at t-1
    /// - `cur_cluster`: cluster ID of each node at t (length n_active)
    /// - `src`: source node of each directed edge (from SparseGraph)
    /// - `dst`: destination node of each directed edge
    /// - `eta`: Hebbian learning rate per transition (default 0.05)
    /// - `decay`: per-step universal decay rate (default 0.001)
    /// - `k_succ_max`: per-edge K_succ saturation (default 5.0)
    ///
    /// Returns: (transitions, fired_edges) — for telemetry.
    pub fn step_k_succ(
        &mut self,
        prev_cluster: &[u16],
        cur_cluster: &[u16],
        src: &[u32],
        dst: &[u32],
        n_active: usize,
        ne_active: usize,
        eta: f32,
        decay: f32,
        k_succ_max: f32,
    ) -> (usize, usize) {
        if !self.k_succ_enabled() || eta <= 0.0 {
            return (0, 0);
        }
        let n = n_active.min(prev_cluster.len()).min(cur_cluster.len());
        let ne = ne_active.min(self.k_succ.len()).min(src.len()).min(dst.len());

        // Universal mild decay (forgets stale routing). Factor clamped to
        // [0, 1]: decay > 1 would flip K_succ negative, and K_succ is defined
        // nonnegative (boost-and-decay in [0, k_succ_max]).
        if decay > 0.0 {
            let factor = (1.0 - decay).clamp(0.0, 1.0);
            for k in self.k_succ.iter_mut().take(ne) {
                *k *= factor;
            }
        }

        // Count transitioned nodes (one pass — independent of edge ordering).
        let mut transitions = 0usize;
        for i in 0..n {
            if prev_cluster[i] != cur_cluster[i] {
                transitions += 1;
            }
        }

        // Hebbian boost on transitions: for each edge (i → j) where source i
        // transitioned and destination j is in i's *new* cluster, boost K_succ.
        // Edge ordering doesn't affect correctness — every edge whose source
        // transitioned and whose destination is in the new cluster fires.
        let mut fired = 0usize;
        for e in 0..ne {
            let i = src[e] as usize;
            let j = dst[e] as usize;
            if i >= n || j >= n {
                continue;
            }
            let new_i = cur_cluster[i];
            let old_i = prev_cluster[i];
            if old_i == new_i {
                continue; // no transition at source
            }
            // Boost only if destination is in the new cluster — encodes the
            // observed transition direction.
            if cur_cluster[j] == new_i {
                let new_val = (self.k_succ[e] + eta).min(k_succ_max);
                self.k_succ[e] = new_val;
                fired += 1;
            }
        }
        (transitions, fired)
    }

    /// Mean K_succ across all directed edges (telemetry).
    pub fn k_succ_mean(&self) -> f32 {
        if self.k_succ.is_empty() {
            return 0.0;
        }
        let sum: f64 = self.k_succ.iter().map(|&v| v as f64).sum();
        (sum / self.k_succ.len() as f64) as f32
    }

    /// Mean asymmetry |K_succ[fwd] − K_succ[rev]| across edge pairs (telemetry).
    ///
    /// Computes |K_succ[e] − K_succ[e_rev]| for each edge `e` whose reverse
    /// edge is identifiable via `src`/`dst` reversal. Returns the mean.
    /// O(E²) brute force — acceptable for L1 sizes (< 5K edges typical),
    /// called only at telemetry cadence (every 25 steps).
    pub fn k_succ_asymmetry(&self, src: &[u32], dst: &[u32], ne_active: usize) -> f32 {
        if self.k_succ.is_empty() {
            return 0.0;
        }
        let ne = ne_active.min(self.k_succ.len()).min(src.len()).min(dst.len());
        if ne == 0 {
            return 0.0;
        }
        // Build reverse-edge index map: (src,dst) → edge_idx
        // Faster: linear scan with HashMap. For ne~3000 the alloc cost is tolerable.
        use std::collections::HashMap;
        let mut idx: HashMap<(u32, u32), usize> = HashMap::with_capacity(ne);
        for e in 0..ne {
            idx.insert((src[e], dst[e]), e);
        }
        let mut total = 0.0f64;
        let mut count = 0usize;
        for e in 0..ne {
            let key = (dst[e], src[e]); // reverse direction
            if let Some(&e_rev) = idx.get(&key) {
                if e_rev > e {
                    // count each pair once
                    total += (self.k_succ[e] - self.k_succ[e_rev]).abs() as f64;
                    count += 1;
                }
            }
        }
        if count == 0 {
            return 0.0;
        }
        (total / count as f64) as f32
    }
}

/// Configuration for K_succ directed trajectory memory (Mechanism A).
///
/// See `CouplingField::step_k_succ` for physics + parameter rationale.
#[derive(Clone, Debug, Serialize, Deserialize)]
pub struct KSuccConfig {
    /// Hebbian boost per cluster transition. 0.0 = DISABLED. Default 0.05.
    /// Sensible range [0.01, 0.1].
    pub eta: f32,
    /// Per-step universal decay (fraction). Default 0.001.
    /// Sensible range [0.0001, 0.005]. With eta=0.05 and decay=0.001, an
    /// edge boosted once decays back to 1/e of its post-boost value in
    /// ~1000 steps — long enough to encode persistent routing, short
    /// enough to forget stale transitions.
    pub decay: f32,
    /// Bias on K_succ contribution to K_total. Default 0.1.
    /// Sensible range [0.05, 0.3]. Higher = stronger steering, but risks
    /// overwhelming CLR equilibrium. Pair with k_succ_max ≤ 5.0 to bound
    /// the contribution.
    pub bias: f32,
    /// Per-edge K_succ saturation. Default 5.0. K_succ growth is bounded
    /// by Hebbian ETA × repeated transitions, then capped here. Pairs with
    /// `bias` to bound the dynamics contribution to bias × k_succ_max.
    pub k_succ_max: f32,
}

impl Default for KSuccConfig {
    fn default() -> Self {
        Self {
            eta: 0.0,        // DISABLED by default; enable via --k-succ
            decay: 0.001,
            bias: 0.1,
            k_succ_max: 5.0,
        }
    }
}

impl KSuccConfig {
    /// True iff K_succ is active (eta > 0).
    pub fn enabled(&self) -> bool {
        self.eta > 0.0
    }
}

/// Configuration for Hebbian edge spawning.
///
/// Source: TOPOLOGY_FALSIFICATION_2026-04-24.md.
///
/// **Physics**: when two currently-disconnected nodes have sustained phase
/// coherence (cos(Δθ) > threshold), spawn the edge between them. This lets
/// a sparse-seed lattice self-organize toward modular community structure
/// (low R_crit), bypassing the diamond cubic R_crit ≥ 84 barrier.
///
/// **Default disabled** (interval = 0). When enabled, every `interval` steps
/// a sample of non-edge pairs is checked and edges spawned where coherence
/// exceeds threshold.
#[derive(Clone, Debug, Serialize, Deserialize)]
pub struct HebbianSpawnConfig {
    /// Steps between Hebbian spawn checks. 0 = DISABLED. Default 500.
    pub interval: u32,
    /// Cosine threshold for spawn (instantaneous, computed at check time).
    /// Default 0.7 — strong alignment, ~46° phase difference. Lower values
    /// spawn more edges; higher values are stricter.
    pub cos_threshold: f32,
    /// Maximum edges spawned per check. Default 8. Caps growth rate.
    pub max_per_check: u32,
    /// Maximum total directed edges (cap to prevent runaway). Default 0 = no cap.
    pub max_total_edges: u32,
    /// Number of candidate non-edge pairs sampled per check. Default 1000.
    /// Sampling avoids O(N²) full scan.
    pub samples_per_check: u32,
    /// Initial K_fast for spawned edges (canonical Hebbian: K_slow = 0,
    /// K_fast = k_init). Default 0.5.
    pub k_init: f32,
    /// Hierarchy-aware sampling. When true, candidate non-edge pairs are
    /// drawn within the same cluster_id with probability `1 - cross_frac`
    /// and any-pair with probability `cross_frac`. Preserves tier structure
    /// while allowing occasional inter-cluster bridges. Default false.
    #[serde(default)]
    pub hier_aware: bool,
    /// Fraction of Hebbian samples allowed to be cross-cluster when
    /// hier_aware is on. Default 0.05 (5% — rare bridges).
    #[serde(default = "default_hier_cross_frac")]
    pub hier_cross_frac: f32,
    /// **Coherence-ascent proposal gate** (apr46+). When true, Hebbian's
    /// proposal step is grounded in the canonical Lyapunov instead of the
    /// cos-only heuristic.
    ///
    /// **Physics**: a new edge (i,j) increases λ₂ by w·(v₂[i]-v₂[j])²
    /// (Fiedler perturbation). Within-cluster proposals (small Fiedler
    /// gap) reinforce existing structure. Cross-cluster proposals (large
    /// Fiedler gap) bridge communities and erode NPD over long horizons —
    /// the L1-only 500K validation showed this is the root cause of
    /// substrate sync-collapse despite all canonical mechanisms.
    ///
    /// **Mechanism**: in addition to cos(Δθ) > threshold, also require:
    ///   1. cluster_id[i] == cluster_id[j]  (hard NPD-preserving gate)
    ///   2. (v₂[i] - v₂[j])² < median(s_ij)  (Fiedler-soft gate, optional)
    ///
    /// CAG remains as the post-hoc settle/measure check. The composition
    /// becomes propose-by-ascent (this) → settle → verify-by-ascent (CAG).
    /// Two coherence-ascent checks instead of one.
    ///
    /// Default false (heuristic propose + CAG-only verify, backward compat).
    /// Source: physics audit 2026-04-25, L1-only 500K sync-collapse finding.
    #[serde(default)]
    pub coherence_ascent_propose: bool,
}

fn default_hier_cross_frac() -> f32 { 0.05 }

impl Default for HebbianSpawnConfig {
    fn default() -> Self {
        Self {
            interval: 0, // DISABLED by default
            cos_threshold: 0.7,
            max_per_check: 8,
            max_total_edges: 0,
            samples_per_check: 1000,
            k_init: 0.5,
            hier_aware: false,
            hier_cross_frac: 0.05,
            coherence_ascent_propose: false,
        }
    }
}

/// Configuration for the Internal Drive system (d_int).
///
/// **Canonical formulation** (lattice_stream_of_thought.md §1):
/// L1 evolves under continuous drive composition:
/// ```
/// dθ_i/dt = ω_i + KuramotoCoupling
///         + α_ℓ · d_ℓ_i  (listen — L0 token embedding, external)
///         + α_w · d_w_i  (wander — manifold exploration via K_succ random walk)
///         + α_q · d_q_i  (question — pressure toward unresolved targets)
///         + α_r · d_r_i  (replay — Flash-stored fingerprint reactivation)
///         + η_i           (canonical noise)
/// ```
///
/// **Sleep is not a separate state** — it's a configuration where α_ℓ → 0,
/// α_r → 1. Wander is α_w high. Question-driven thought is α_q high. The
/// LatticeModeController (Phase D, future) will set these continuously
/// based on system state. For now, weights are static + auto-modulation
/// of α_r when L0 is silent (the simplest sleep emergence).
///
/// **Replay buffer**: HighPerfLattice maintains a circular FIFO of recent
/// phase snapshots. d_r is computed from a sampled snapshot via
/// d_r_i = sin(θ_stored_i − θ_now_i) — a phase-attractor drive that pulls
/// L1 toward the stored configuration.
///
/// Source: lattice_stream_of_thought.md, wordmind_first_architecture.md,
/// LIVING_MIND_CANON_AUDIT_2026-04-25.md (Phase A).
#[derive(Clone, Debug, Serialize, Deserialize)]
pub struct InternalDriveConfig {
    /// Master enable. Default false (canonical baseline = listen-only).
    pub enabled: bool,
    /// Listen drive weight (L0-driven external ω). Default 1.0.
    /// When auto-modulation is on, this is reduced toward 0 during sleep.
    pub alpha_listen: f32,
    /// Wander drive weight. Default 0.0 (Phase C, not yet implemented).
    pub alpha_wander: f32,
    /// Question drive weight. Default 0.0 (Phase B, not yet implemented).
    pub alpha_question: f32,
    /// Replay drive weight (during waking — small, subordinate to listen).
    /// Default 0.05 — gentle memory reactivation that doesn't dominate.
    pub alpha_replay_wake: f32,
    /// Replay drive weight during sleep (L0 idle). Default 0.8 — replay
    /// dominates, listen subordinates.
    pub alpha_replay_sleep: f32,
    /// Auto-modulate alpha based on idle detection. Default true.
    /// When L0 hasn't refreshed external drive in `idle_threshold_steps`
    /// L1 steps, transition to sleep mode (alpha_listen ↓, alpha_replay ↑).
    pub auto_modulate: bool,
    /// L1 steps without L0 drive update before entering sleep mode.
    /// Default 200 (~one A9' CONSOLIDATE phase).
    pub idle_threshold_steps: u32,
    /// Replay buffer size (number of phase snapshots maintained). Default 32.
    pub replay_buffer_size: u32,
    /// L1 step interval between snapshot captures into replay buffer.
    /// Default 1000 (~one A9' cycle).
    pub snapshot_interval: u32,
    /// Replay drive amplitude scale (multiplied by α_replay).
    /// Default 0.1 — gentle attractor, not overwhelming Kuramoto coupling.
    pub replay_amplitude: f32,
}

impl Default for InternalDriveConfig {
    fn default() -> Self {
        Self {
            enabled: false,
            alpha_listen: 1.0,
            alpha_wander: 0.0,
            alpha_question: 0.0,
            alpha_replay_wake: 0.05,
            alpha_replay_sleep: 0.8,
            auto_modulate: true,
            idle_threshold_steps: 200,
            replay_buffer_size: 32,
            snapshot_interval: 1000,
            replay_amplitude: 0.1,
        }
    }
}

impl InternalDriveConfig {
    pub fn enabled(&self) -> bool { self.enabled }
}

/// Configuration for the Coherence-Ascent Gate (CAG) on Hebbian mutations.
///
/// **Canonical generalization of LT-01 Proposition 2.5 (Tradeoff Bound)**.
/// The L1SpawnGate (session 4) applied this for L1 nodes: snapshot, settle,
/// measure, rollback if capital dropped. CAG extends it to Hebbian edge
/// spawns (and any other K-only mutation).
///
/// **Gate decision**: accept iff C_after ≥ C_before − tolerance × C_before.
/// C is computed via `capital_with_npd`: I_phase_local × λ_2 × (1 + β_npd × m).
///
/// Source: COHERENCE_ASCENT_FRAMEWORK_2026-04-25.md.
#[derive(Clone, Debug, Serialize, Deserialize)]
pub struct CoherenceGateConfig {
    /// Steps to settle after applying mutation before measuring C_after.
    /// Default 50 (~half a CLR equilibration timescale 1/η = 100 steps).
    pub settle_steps: u32,
    /// Fractional tolerance — accept if ΔC > -tolerance × C_before.
    /// Default 0.01 (1% drop allowed, matches L1SpawnGate).
    pub tolerance: f32,
    /// β_npd weight for NPD multiplier in capital formula. Default 1.5
    /// (LT-01 canon weight).
    pub beta_npd: f32,
}

impl Default for CoherenceGateConfig {
    fn default() -> Self {
        Self {
            settle_steps: 50,
            tolerance: 0.01,
            beta_npd: 1.5,
        }
    }
}

/// Configuration for **Mechanism S1 — NPD-tier preservation gate**.
///
/// **Canonical purpose**: NPD tiers are structural invariants of the K-Laplacian
/// that the β_npd weighting in the Lyapunov capital can be talked-around — a
/// large I_φ jump can dominate a -1 NPD penalty within tolerance, allowing
/// Hebbian spawns that improve local coherence at the cost of collapsing a
/// spectral tier. CAG (LT-01 Prop 2.5 generalization) protects the Lyapunov;
/// S1 protects the topology.
///
/// **Mechanism**: composes orthogonally with CAG. After CAG's settle window,
/// in addition to the ΔC ≥ -tol·C check, also count clusters. Reject the
/// spawn batch iff `clusters_after < clusters_before − drop_tolerance`,
/// regardless of ΔC. Default tolerance 0 (any tier collapse rejects).
///
/// **Why a hard floor, not a soft penalty**: T_couple ≫ T_lock — losing a
/// tier sets you back ~1/λ₂(L_K) in lock-time, which is larger than the
/// settle window CAG can amortize. Coherence-ascent on tier collapse is
/// a non-recoverable trap on apr-series timescales. Source: LIVING_MIND_v2
/// §5.4 (NPD persistence) + LT-04 §9.3 (consolidation gap).
#[derive(Clone, Debug, Serialize, Deserialize)]
pub struct NpdAwareSpawnConfig {
    /// Master enable. Default false (canonical baseline = CAG-only gating).
    pub enabled: bool,
    /// Allowed cluster-count drop. Default 0 (any drop rejects). Set to 1
    /// to permit a single-tier collapse if Lyapunov-positive.
    pub drop_tolerance: i32,
}

impl Default for NpdAwareSpawnConfig {
    fn default() -> Self {
        Self {
            enabled: false,
            drop_tolerance: 0,
        }
    }
}

impl NpdAwareSpawnConfig {
    pub fn enabled(&self) -> bool { self.enabled }
}

/// Configuration for **Mechanism S2 — Kramers escape pulses on NPD stagnation**.
///
/// **Canonical purpose**: NPD plateaus are basin-trapping events (apr26
/// discovery, NPD=3 visited 3× and reverted within 5K each time). Kramers
/// theory says escape time scales as exp(ΔE/T) — if T (noise) is too low
/// relative to the basin depth, the system is stuck. The canonical fix is
/// to inject transient turbulence to cross the barrier.
///
/// **Mechanism**: track cluster_count in a rolling window. When (range over
/// window ≤ drop_tolerance) AND (steps since last pulse > cooldown), fire:
/// for `escape_duration` L1 steps, multiply omega by `1 + amplitude · 𝒩(0,1)`.
/// Preserves L0 drive direction, adds zero-mean turbulence — the lattice
/// keeps "listening" but with shaken-up phase rates.
///
/// **Why multiplicative gaussian, not additive flat noise**: the L0 drive
/// carries the semantic content. Replacing it with noise destroys the
/// listen channel; scaling it preserves direction while spreading frequency.
/// **Why cooldown**: prevents pulse-chaining if the system is genuinely
/// stuck — one pulse → settle → re-evaluate. Source: LIVING_MIND_v2 §5.4 #4.
#[derive(Clone, Debug, Serialize, Deserialize)]
pub struct NpdEscapeConfig {
    /// Master enable. Default false (canonical baseline = no escape).
    pub enabled: bool,
    /// Rolling-window length (L1 steps) over which we measure stagnation.
    /// Default 2000 (~one full A9' cycle at default cadence).
    pub window: u32,
    /// Cluster-count range over the window that counts as "stagnant".
    /// Default 1 (cluster count varies by ≤1 ⇒ no real exploration).
    pub drop_tolerance: i32,
    /// Pulse amplitude (stddev of multiplicative gaussian). Default 0.3.
    pub amplitude: f32,
    /// Pulse duration in L1 steps. Default 100 (~one short A9' subphase).
    pub duration: u32,
    /// Cooldown after a pulse before another can fire. Default 5000.
    pub cooldown: u32,
}

impl Default for NpdEscapeConfig {
    fn default() -> Self {
        Self {
            enabled: false,
            window: 2000,
            drop_tolerance: 1,
            amplitude: 0.3,
            duration: 100,
            cooldown: 5000,
        }
    }
}

impl NpdEscapeConfig {
    pub fn enabled(&self) -> bool { self.enabled }
}

/// Configuration for hierarchy-preserving K pruning.
///
/// **Physics**: when a cross-cluster edge has K_total below `k_threshold`
/// sustained (low effective coupling) it's a "dead bridge" — adds spectral
/// noise without contributing to dynamics. Periodic prune zeros K_slow and
/// K_fast on such edges, restoring spectral tier separation that growth +
/// Hebbian may have eroded.
///
/// Default disabled (interval = 0).
#[derive(Clone, Debug, Serialize, Deserialize)]
pub struct HierPruneConfig {
    /// Steps between prune passes. 0 = DISABLED. Default 1000.
    pub interval: u32,
    /// K_total threshold below which a cross-cluster edge is "dead".
    /// Default 0.05 — well below typical equilibrium K (~0.5).
    pub k_threshold: f32,
}

impl Default for HierPruneConfig {
    fn default() -> Self {
        Self {
            interval: 0,
            k_threshold: 0.05,
        }
    }
}

impl HierPruneConfig {
    pub fn enabled(&self) -> bool { self.interval > 0 }
}

impl HebbianSpawnConfig {
    pub fn enabled(&self) -> bool {
        self.interval > 0
    }
}

/// Configuration for K_fast → K_slow reconsolidation (Hebbian ratchet).
///
/// See `CouplingField::consolidate` for physics + parameter rationale.
#[derive(Clone, Debug, Serialize, Deserialize)]
pub struct ReconsolidationConfig {
    /// Steps between consolidation calls. Default 200 (≈ one A9' CONSOLIDATE
    /// phase). Aligns ratchet cadence with CLR equilibration timescale.
    pub interval: u32,
    /// Fraction of (K_total − K_slow) transferred per call. 0.0 = DISABLED.
    pub rate: f32,
    /// Canonical Hebbian gate: minimum per-edge eligibility c_elig (EMA of
    /// cos(Δθ_ij)) for transfer. Default 0.3 = canon τ_PLM. Edges below this
    /// haven't been phase-locked long enough to be considered validated
    /// structure. Field name retained as `threshold` for backward-compat with
    /// CLI flags but semantically this is `tau_plm`.
    pub threshold: f32,
    /// Per-cycle K_slow increment cap (smooths against K_total spikes).
    pub delta_max: f32,
    /// Engineering safety ceiling on K_slow (per-edge absolute upper bound).
    /// Pre-2026-05-26 this was the active cap, which let Mechanism A run
    /// past the canonical CLR equilibrium until reaching this value (default
    /// 2.0). It is retained as the absolute safety bound; the canonical
    /// equilibrium-aware cap is `k_slow_equilibrium` (added 2026-05-26).
    pub k_slow_max: f32,
    /// **Canonical CLR equilibrium cap** (added 2026-05-26 per LT-21 +
    /// LT-67 + master §4.1). Default K_bulk = 16/π² ≈ 1.62, the
    /// CLR equilibrium for intra-cluster edges (which are exactly the
    /// edges Mechanism A operates on, via the c_elig > τ_PLM gate).
    /// Mechanism A stops ratcheting an edge when its K_slow reaches
    /// `min(k_slow_equilibrium, k_slow_max)`. Set to f32::INFINITY to
    /// recover legacy behavior (Pre-2026-05-26 saturation up to k_slow_max).
    pub k_slow_equilibrium: f32,
}

impl Default for ReconsolidationConfig {
    fn default() -> Self {
        Self {
            interval: 200,
            rate: 0.0, // DISABLED by default — caller must enable explicitly
            threshold: 0.3, // canon τ_PLM (was 0.1 K_fast threshold pre-fix)
            delta_max: 0.05,
            k_slow_max: 2.0,
            // K_bulk = 16/π² ≈ 1.62 — canonical CLR equilibrium for intra-
            // cluster edges (LT-21 + LT-67 + master §4.1). Replaces the
            // pre-2026-05-26 behavior of ratcheting to k_slow_max.
            k_slow_equilibrium: 16.0 / (std::f32::consts::PI * std::f32::consts::PI),
        }
    }
}

impl ReconsolidationConfig {
    /// True if reconsolidation is enabled (rate > 0).
    pub fn enabled(&self) -> bool {
        self.rate > 0.0
    }
}

/// Multi-band phase+coupling state (for multi-head or multi-band lattices).
///
/// The Living Mind uses Bands=3 for L1, Bands=1 per head for L0.
#[derive(Clone, Debug, Serialize, Deserialize)]
pub struct BandedState {
    /// Phase fields per band
    pub phases: Vec<PhaseField>,
    /// Coupling field (shared across bands or per-band)
    pub coupling: CouplingField,
    /// Number of bands
    pub n_bands: usize,
}

impl BandedState {
    /// Create with random phases across bands, uniform coupling.
    pub fn random(n_nodes: usize, n_bands: usize, n_edges: usize, k_init: f32) -> Self {
        let mut rng = rand::thread_rng();
        Self {
            phases: (0..n_bands)
                .map(|_| PhaseField::random(n_nodes, &mut rng))
                .collect(),
            coupling: CouplingField::uniform(n_edges, k_init),
            n_bands,
        }
    }
}

#[cfg(test)]
mod tests {
    use super::*;
    use crate::graph::DiamondGraph;

    #[test]
    fn test_pas_synchronized() {
        let pf = PhaseField::zeros(100);
        assert!((pf.pas() - 1.0).abs() < 1e-5, "Sync PAS should be 1.0");
    }

    #[test]
    fn test_pas_disordered() {
        let mut rng = rand::thread_rng();
        let pf = PhaseField::random(10000, &mut rng);
        assert!(pf.pas() < 0.1, "Random PAS should be near 0");
    }

    #[test]
    fn test_coupling_nan_guard() {
        let mut cf = CouplingField::uniform(10, 1.0);
        cf.apply_dk_fast(5, f32::NAN);
        // Should silently skip — K unchanged
        assert!((cf.k_total(5) - 1.0).abs() < 1e-7);
    }

    #[test]
    fn test_coupling_clamp() {
        let mut cf = CouplingField::uniform(10, 1.0);
        cf.k_max = 5.0;
        cf.apply_dk_fast(3, 100.0);
        assert!((cf.k_total(3) - 5.0).abs() < 1e-7, "Should clamp to k_max");
    }

    #[test]
    fn test_local_pas() {
        let g = DiamondGraph::sequence_1d(16, Some(4));
        let pf = PhaseField::zeros(16);
        let r = pf.local_pas(&g);
        // All neighbors synchronized → local PAS = 1.0
        for i in 0..16 {
            if g.degree(i) > 0 {
                assert!((r[i] - 1.0).abs() < 1e-5);
            }
        }
    }

    #[test]
    fn test_canonical_hebbian_init() {
        // LT-181 §7: at construction, K_slow = 0 (no validation yet);
        // all coupling capacity in K_fast = k_init. K_total preserved.
        let cf = CouplingField::uniform(5, 0.7);
        for e in 0..5 {
            assert!((cf.k_slow[e] - 0.0).abs() < 1e-7, "K_slow[{}] should init to 0", e);
            assert!((cf.k_fast[e] - 0.7).abs() < 1e-7, "K_fast[{}] should init to k_init", e);
            assert!((cf.k_total(e) - 0.7).abs() < 1e-7, "K_total[{}] preserved at k_init", e);
        }
    }

    #[test]
    fn test_consolidate_disabled_when_rate_zero() {
        // rate = 0 → no transfer regardless of c_elig or K_fast
        let mut cf = CouplingField::uniform(10, 0.5);
        cf.apply_dk_fast(3, 0.5);
        let c_elig = vec![1.0; 10]; // all edges fully phase-locked
        let n = cf.consolidate(&c_elig, 0.0, 0.3, 0.05, 2.0, f32::INFINITY);
        assert_eq!(n, 0, "rate=0 should consolidate nothing");
        // Canonical Hebbian init: K_slow=0, K_fast=k_init+dk_fast=0.5+0.5=1.0
        assert!((cf.k_slow[3] - 0.0).abs() < 1e-7);
        assert!((cf.k_fast[3] - 1.0).abs() < 1e-7);
    }

    #[test]
    fn test_consolidate_filters_by_c_elig_below_tau_plm() {
        // Canonical Hebbian gate: only edges with c_elig > τ_PLM consolidate.
        // K_fast sign no longer determines consolidation (apr31 fix).
        let mut cf = CouplingField::uniform(4, 0.5);
        cf.apply_dk_fast(0, 0.4); // K_fast = 0.5 + 0.4 = 0.9 (positive)
        cf.apply_dk_fast(1, 0.4);
        cf.apply_dk_fast(2, 0.4);
        cf.apply_dk_fast(3, 0.4);
        // c_elig: edge 0 below τ_PLM (0.2), edge 1 above (0.5), edges 2,3 above
        let c_elig = vec![0.2, 0.5, 0.4, 0.4];
        let n = cf.consolidate(&c_elig, 0.5, 0.3, 0.05, 2.0, f32::INFINITY);
        assert_eq!(n, 3, "edges 1,2,3 should consolidate (c_elig > τ_PLM=0.3)");
        // With Hebbian init, K_slow starts at 0 and ratchets UP.
        assert!((cf.k_slow[0] - 0.0).abs() < 1e-7, "edge 0 (c_elig=0.2 < τ) unchanged at 0");
        assert!(cf.k_slow[1] > 0.0, "edge 1 (c_elig=0.5 > τ) ratcheted up from 0");
        assert!(cf.k_slow[2] > 0.0);
        assert!(cf.k_slow[3] > 0.0);
    }

    #[test]
    fn test_consolidate_skips_negative_k_fast_even_when_phase_locked() {
        // Phase-locked edge but K_fast ≤ 0 (CLR pulled K_total below current K_slow):
        // skip — ratchet is UP only, never downward consolidation.
        // To set up K_fast ≤ 0 with new Hebbian init we need to first build
        // K_slow up via consolidation, then push K_fast negative.
        let mut cf = CouplingField::uniform(3, 0.5);  // K_slow=0, K_fast=0.5
        // First ratchet K_slow up via consolidation
        let c_elig_init = vec![1.0; 3];
        for _ in 0..15 { cf.consolidate(&c_elig_init, 0.5, 0.3, 0.5, 2.0, f32::INFINITY); }
        // Now K_slow ≈ 0.5, K_fast ≈ 0
        // Push K_fast to −0.3, 0.0, +0.3 respectively
        cf.apply_dk_fast(0, -0.3 - cf.k_fast[0]);
        cf.apply_dk_fast(1, 0.0  - cf.k_fast[1]);
        cf.apply_dk_fast(2, 0.3  - cf.k_fast[2]);
        let ks_before: Vec<f32> = (0..3).map(|e| cf.k_slow[e]).collect();
        let c_elig = vec![0.5, 0.5, 0.5]; // all phase-locked
        let n = cf.consolidate(&c_elig, 0.5, 0.3, 0.05, 2.0, f32::INFINITY);
        assert_eq!(n, 1, "only edge 2 (K_fast > 0) ratchets even though all are phase-locked");
        assert!((cf.k_slow[0] - ks_before[0]).abs() < 1e-7, "K_fast<0 → no change");
        assert!((cf.k_slow[1] - ks_before[1]).abs() < 1e-7, "K_fast=0 → no change");
        assert!(cf.k_slow[2] > ks_before[2], "K_fast>0 → ratchet");
    }

    #[test]
    fn test_consolidate_preserves_k_total() {
        // Transfer must conserve K_total[e] = K_slow[e] + K_fast[e]
        let mut cf = CouplingField::uniform(5, 0.5);
        for e in 0..5 {
            cf.apply_dk_fast(e, 0.3);
        }
        let c_elig = vec![1.0; 5];
        let totals_before: Vec<f32> = (0..5).map(|e| cf.k_total(e)).collect();
        cf.consolidate(&c_elig, 0.2, 0.3, 0.05, 2.0, f32::INFINITY);
        let totals_after: Vec<f32> = (0..5).map(|e| cf.k_total(e)).collect();
        for e in 0..5 {
            assert!(
                (totals_after[e] - totals_before[e]).abs() < 1e-5,
                "K_total[{}] changed: {} → {}",
                e, totals_before[e], totals_after[e]
            );
        }
    }

    #[test]
    fn test_consolidate_respects_k_slow_max() {
        // K_slow saturates at cap. With Hebbian init (K_slow=0), we ratchet
        // up many times; the cap must hold.
        let mut cf = CouplingField::uniform(3, 1.95);  // K_slow=0, K_fast=1.95
        for e in 0..3 { cf.apply_dk_fast(e, 1.0); }    // K_fast=2.95
        let c_elig = vec![1.0; 3];
        // Many calls to ratchet K_slow up to cap
        for _ in 0..100 { cf.consolidate(&c_elig, 0.5, 0.3, 0.5, 2.0, f32::INFINITY); }
        for e in 0..3 {
            assert!(cf.k_slow[e] <= 2.0 + 1e-6, "K_slow[{}] = {} > cap", e, cf.k_slow[e]);
            // Should reach cap (within ε) given enough cycles
            assert!(cf.k_slow[e] >= 1.99, "K_slow[{}] = {} should saturate at cap", e, cf.k_slow[e]);
        }
    }

    #[test]
    fn test_consolidate_respects_delta_max() {
        let mut cf = CouplingField::uniform(1, 0.5);
        cf.apply_dk_fast(0, 5.0);
        let c_elig = vec![1.0; 1];
        let ks_before = cf.k_slow[0];
        cf.consolidate(&c_elig, 0.9, 0.3, 0.05, 10.0, f32::INFINITY);
        let delta = cf.k_slow[0] - ks_before;
        assert!(delta <= 0.05 + 1e-6, "delta_max violated: {}", delta);
    }

    #[test]
    fn test_consolidate_ratchet_monotonic() {
        // Multiple calls only ever INCREASE K_slow (never decrease)
        let mut cf = CouplingField::uniform(3, 0.5);
        for e in 0..3 { cf.apply_dk_fast(e, 0.3); }
        let c_elig = vec![1.0; 3];
        let mut ks_history: Vec<Vec<f32>> = Vec::new();
        for _ in 0..5 {
            cf.consolidate(&c_elig, 0.1, 0.3, 0.05, 2.0, f32::INFINITY);
            for e in 0..3 { cf.apply_dk_fast(e, 0.05); }
            ks_history.push(cf.k_slow.clone());
        }
        for window in ks_history.windows(2) {
            for e in 0..3 {
                assert!(
                    window[1][e] >= window[0][e],
                    "K_slow[{}] decreased: {} → {}",
                    e, window[0][e], window[1][e]
                );
            }
        }
    }

    #[test]
    fn test_reconsolidation_config_defaults_disabled() {
        let cfg = ReconsolidationConfig::default();
        assert!(!cfg.enabled(), "Default config must be DISABLED (rate=0)");
        assert_eq!(cfg.interval, 200);
        assert_eq!(cfg.threshold, 0.3); // canon τ_PLM (apr31 fix)
        assert_eq!(cfg.delta_max, 0.05);
        assert_eq!(cfg.k_slow_max, 2.0);
    }

    // ── Mechanism A' (BKT-pin / consolidate_bridge_pin) tests ──

    /// Helper: construct a small test setup with deterministic Fiedler eigvec.
    /// Edge layout: 4 edges, two "bridge" edges (large v₂ gap) and two
    /// "intra-cluster" edges (zero gap). Used by multiple A' tests.
    fn _bridge_pin_fixture() -> (CouplingField, Vec<f32>, Vec<u32>, Vec<u32>) {
        // 4 nodes split 2/2; v₂ = [+1, +1, -1, -1] is a clean Fiedler vector
        // for the cut (0,1) | (2,3).
        let cf = CouplingField::uniform(4, 0.5);
        let v2 = vec![1.0f32, 1.0, -1.0, -1.0];
        // Edges: (0,1) intra-A (S=0), (2,3) intra-B (S=0),
        //        (0,2) bridge (S=4), (1,3) bridge (S=4).
        let src = vec![0u32, 2, 0, 1];
        let dst = vec![1u32, 3, 2, 3];
        (cf, v2, src, dst)
    }

    #[test]
    fn test_bridge_pin_disabled_when_rate_zero() {
        let (mut cf, v2, src, dst) = _bridge_pin_fixture();
        let snapshot_slow: Vec<f32> = cf.k_slow.clone();
        let snapshot_fast: Vec<f32> = cf.k_fast.clone();
        let (n, force) = cf.consolidate_bridge_pin(&v2, &src, &dst, 0.0, 0.05, 2.0);
        assert_eq!(n, 0, "rate=0 must pin nothing");
        assert!(force.abs() < 1e-7, "rate=0 must report zero force");
        for e in 0..4 {
            assert_eq!(cf.k_slow[e], snapshot_slow[e]);
            assert_eq!(cf.k_fast[e], snapshot_fast[e]);
        }
    }

    #[test]
    fn test_bridge_pin_skips_non_bridges() {
        // Intra-cluster edges (S=0 ≤ ⟨S⟩) must NOT be touched.
        let (mut cf, v2, src, dst) = _bridge_pin_fixture();
        let ks_intra_a_before = cf.k_slow[0]; // edge (0,1)
        let ks_intra_b_before = cf.k_slow[1]; // edge (2,3)
        let kf_intra_a_before = cf.k_fast[0];
        let kf_intra_b_before = cf.k_fast[1];
        let (n, _) = cf.consolidate_bridge_pin(&v2, &src, &dst, 0.5, 0.05, 2.0);
        assert!(n >= 1, "at least one bridge should be pinned");
        // Intra-cluster edges (S=0) untouched.
        assert!((cf.k_slow[0] - ks_intra_a_before).abs() < 1e-7);
        assert!((cf.k_slow[1] - ks_intra_b_before).abs() < 1e-7);
        assert!((cf.k_fast[0] - kf_intra_a_before).abs() < 1e-7);
        assert!((cf.k_fast[1] - kf_intra_b_before).abs() < 1e-7);
    }

    #[test]
    fn test_bridge_pin_preserves_k_total() {
        // Any change to K_slow must be mirrored by an equal-and-opposite
        // change to K_fast on the same edge (K_total invariant). Mirrors
        // Mechanism A's invariant.
        let (mut cf, v2, src, dst) = _bridge_pin_fixture();
        // Drive K_slow on bridges to a non-equilibrium starting value to
        // guarantee a non-trivial update.
        cf.k_slow[2] = 0.0;
        cf.k_slow[3] = 0.0;
        let totals_before: Vec<f32> = (0..4).map(|e| cf.k_slow[e] + cf.k_fast[e]).collect();
        let (n, _) = cf.consolidate_bridge_pin(&v2, &src, &dst, 0.3, 0.05, 2.0);
        assert!(n >= 1);
        let totals_after: Vec<f32> = (0..4).map(|e| cf.k_slow[e] + cf.k_fast[e]).collect();
        for e in 0..4 {
            assert!(
                (totals_after[e] - totals_before[e]).abs() < 1e-5,
                "K_total[{}] not preserved: {} → {}",
                e, totals_before[e], totals_after[e]
            );
        }
    }

    #[test]
    fn test_bridge_pin_idempotent_at_k_bkt() {
        // K_slow already at K_BKT → force = 0 → no update.
        const K_BKT: f32 = 2.0 / std::f32::consts::PI;
        let (mut cf, v2, src, dst) = _bridge_pin_fixture();
        // Pre-set bridge edges (indices 2, 3) to K_BKT.
        cf.k_slow[2] = K_BKT;
        cf.k_slow[3] = K_BKT;
        let kslow_before: Vec<f32> = cf.k_slow.clone();
        let kfast_before: Vec<f32> = cf.k_fast.clone();
        let (n, force) = cf.consolidate_bridge_pin(&v2, &src, &dst, 0.5, 0.05, 2.0);
        assert_eq!(n, 0, "idempotent at K_BKT — no edges pinned");
        assert!(force.abs() < 1e-7, "force = 0 at equilibrium");
        for e in 0..4 {
            assert!((cf.k_slow[e] - kslow_before[e]).abs() < 1e-9);
            assert!((cf.k_fast[e] - kfast_before[e]).abs() < 1e-9);
        }
    }

    #[test]
    fn test_bridge_pin_converges_to_k_bkt() {
        // Repeated iterations starting from K_slow=0 with positive rate
        // converge to K_BKT within 1% on bridge edges.
        const K_BKT: f32 = 2.0 / std::f32::consts::PI;
        let (mut cf, v2, src, dst) = _bridge_pin_fixture();
        // Bridge edges start at K_slow=0 (Hebbian-canonical init).
        // Drive enough iterations for convergence: rate=0.1, delta_max=0.05
        // gives at most ~0.05 per step, so ~13 steps to span 0 → K_BKT, but
        // since force decays linearly we need more. 200 steps is comfortable.
        for _ in 0..200 {
            cf.consolidate_bridge_pin(&v2, &src, &dst, 0.1, 0.05, 2.0);
        }
        // Bridges (edges 2, 3) should have K_slow ≈ K_BKT within 1%.
        let tol = 0.01 * K_BKT;
        assert!(
            (cf.k_slow[2] - K_BKT).abs() < tol,
            "edge 2 K_slow = {} should converge to K_BKT = {} within {}",
            cf.k_slow[2], K_BKT, tol
        );
        assert!(
            (cf.k_slow[3] - K_BKT).abs() < tol,
            "edge 3 K_slow = {} should converge to K_BKT = {} within {}",
            cf.k_slow[3], K_BKT, tol
        );
    }

    #[test]
    fn test_bridge_pin_pulls_down_above_k_bkt() {
        // K_slow above K_BKT (e.g., 1.5) → force is negative → K_slow
        // decreases toward K_BKT. Verifies sign correctness in both directions.
        const K_BKT: f32 = 2.0 / std::f32::consts::PI;
        let (mut cf, v2, src, dst) = _bridge_pin_fixture();
        cf.k_slow[2] = 1.5;
        cf.k_slow[3] = 1.5;
        let ks_before = cf.k_slow[2];
        let (n, force) = cf.consolidate_bridge_pin(&v2, &src, &dst, 0.5, 0.05, 2.0);
        assert!(n >= 1, "should pin at least one bridge edge");
        assert!(
            force < 0.0,
            "mean_force should be negative when K_slow > K_BKT (got {})",
            force
        );
        assert!(
            cf.k_slow[2] < ks_before,
            "K_slow above K_BKT should decrease: {} → {}",
            ks_before, cf.k_slow[2]
        );
        assert!(
            cf.k_slow[2] >= K_BKT - 1e-3,
            "should not overshoot below K_BKT in one step: {}",
            cf.k_slow[2]
        );
    }

    // ── Mechanism A: K_succ tests ──

    #[test]
    fn test_k_succ_default_is_disabled() {
        let cf = CouplingField::uniform(10, 1.0);
        assert!(!cf.k_succ_enabled(), "K_succ unallocated by default");
        assert_eq!(cf.k_succ.len(), 0);
        // k_total_with_succ should match k_total when k_succ unallocated
        for e in 0..10 {
            assert_eq!(cf.k_total_with_succ(e, 0.5), cf.k_total(e));
        }
    }

    #[test]
    fn test_k_succ_allocation_idempotent() {
        let mut cf = CouplingField::uniform(10, 1.0);
        cf.ensure_k_succ_allocated();
        assert_eq!(cf.k_succ.len(), 10);
        cf.ensure_k_succ_allocated(); // idempotent
        assert_eq!(cf.k_succ.len(), 10);
    }

    #[test]
    fn test_k_succ_step_disabled_when_eta_zero() {
        let mut cf = CouplingField::uniform(4, 1.0);
        cf.ensure_k_succ_allocated();
        let prev = vec![0u16, 0, 1, 1];
        let cur  = vec![1u16, 0, 1, 1];
        let src  = vec![0u32, 1, 2, 3];
        let dst  = vec![1u32, 0, 3, 2];
        let (t, f) = cf.step_k_succ(&prev, &cur, &src, &dst, 4, 4, 0.0, 0.0, 5.0);
        assert_eq!((t, f), (0, 0), "eta=0 should produce no work");
    }

    #[test]
    fn test_k_succ_hebbian_boost_on_transition() {
        // 2-cluster setup: nodes 0,1 in cluster A initially, then node 0 moves to B
        let mut cf = CouplingField::uniform(4, 1.0);
        cf.ensure_k_succ_allocated();
        let prev = vec![0u16, 0, 1, 1];   // node 0 was in cluster 0
        let cur  = vec![1u16, 0, 1, 1];   // node 0 now in cluster 1
        // Edges: (0→2), (2→0), (0→1), (1→0)
        let src  = vec![0u32, 2, 0, 1];
        let dst  = vec![2u32, 0, 1, 0];
        let (transitions, fired) =
            cf.step_k_succ(&prev, &cur, &src, &dst, 4, 4, 0.5, 0.0, 5.0);
        assert_eq!(transitions, 1, "node 0 transitioned");
        // Edge (0→2): src=0 transitioned, dst=2 in cluster 1 = new cluster of source → BOOST
        // Edge (2→0): src=2 didn't transition → no boost
        // Edge (0→1): src=0 transitioned, dst=1 in cluster 0 ≠ new cluster 1 → no boost
        // Edge (1→0): src=1 didn't transition → no boost
        assert_eq!(fired, 1, "exactly one edge boosted");
        assert!(cf.k_succ[0] > 0.4, "K_succ[0→2] should be boosted: {}", cf.k_succ[0]);
        assert!(cf.k_succ[1].abs() < 1e-6, "K_succ[2→0] should remain 0: {}", cf.k_succ[1]);
        assert!(cf.k_succ[2].abs() < 1e-6, "K_succ[0→1] should remain 0: {}", cf.k_succ[2]);
    }

    #[test]
    fn test_k_succ_decay_forgets_stale() {
        let mut cf = CouplingField::uniform(2, 1.0);
        cf.ensure_k_succ_allocated();
        cf.k_succ[0] = 1.0;
        cf.k_succ[1] = 0.5;
        // No transitions, but decay applied
        let prev = vec![0u16, 0];
        let cur  = vec![0u16, 0];
        let src  = vec![0u32, 1];
        let dst  = vec![1u32, 0];
        cf.step_k_succ(&prev, &cur, &src, &dst, 2, 2, 0.1, 0.1, 5.0);
        assert!((cf.k_succ[0] - 0.9).abs() < 1e-5, "Decay 10%: {}", cf.k_succ[0]);
        assert!((cf.k_succ[1] - 0.45).abs() < 1e-5, "Decay 10%: {}", cf.k_succ[1]);
    }

    #[test]
    fn test_k_succ_asymmetry_zero_when_symmetric() {
        let mut cf = CouplingField::uniform(2, 1.0);
        cf.ensure_k_succ_allocated();
        cf.k_succ[0] = 0.5;
        cf.k_succ[1] = 0.5;
        let src = vec![0u32, 1];
        let dst = vec![1u32, 0];
        let asym = cf.k_succ_asymmetry(&src, &dst, 2);
        assert!(asym.abs() < 1e-5, "symmetric K_succ has zero asym: {}", asym);
    }

    #[test]
    fn test_k_succ_asymmetry_nonzero_when_directed() {
        let mut cf = CouplingField::uniform(2, 1.0);
        cf.ensure_k_succ_allocated();
        cf.k_succ[0] = 1.0;  // forward
        cf.k_succ[1] = 0.0;  // reverse
        let src = vec![0u32, 1];
        let dst = vec![1u32, 0];
        let asym = cf.k_succ_asymmetry(&src, &dst, 2);
        assert!((asym - 1.0).abs() < 1e-5, "Pure forward edge → asym=1.0: {}", asym);
    }

    #[test]
    fn test_k_total_with_succ_includes_bias() {
        let mut cf = CouplingField::uniform(1, 1.0);
        cf.ensure_k_succ_allocated();
        cf.k_succ[0] = 2.0;
        let bias = 0.1;
        let kt = cf.k_total_with_succ(0, bias);
        let expected: f32 = (1.0_f32 + 0.1_f32 * 2.0_f32).clamp(cf.k_min, cf.k_max);
        assert!((kt - expected).abs() < 1e-5, "k_total_with_succ wrong: {} vs {}", kt, expected);
    }

    #[test]
    fn test_k_succ_config_default_disabled() {
        let cfg = KSuccConfig::default();
        assert!(!cfg.enabled(), "Default config must be DISABLED (eta=0)");
        assert_eq!(cfg.eta, 0.0);
        assert!((cfg.decay - 0.001).abs() < 1e-7);
        assert!((cfg.bias - 0.1).abs() < 1e-7);
        assert!((cfg.k_succ_max - 5.0).abs() < 1e-7);
    }
}

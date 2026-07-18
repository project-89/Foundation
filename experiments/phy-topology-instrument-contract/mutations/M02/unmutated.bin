//! SO(3) frame field and SU(2) gauge links on sparse graphs.
//!
//! The frame sector complements the phase sector (U(1) oscillators)
//! with local rotation degrees of freedom at each site and gauge
//! links on each bond. Together they form the SE(3) coherence lattice.
//!
//! # Physical Content
//!
//! - **Frame R_i ∈ SO(3)**: local reference frame at each site.
//!   Stored as 3×3 rotation matrix (9 floats, row-major).
//! - **Gauge link V_ij ∈ SU(2)**: parallel transport on each bond.
//!   Stored as 3×3 rotation matrix (SO(3) representation of SU(2)).
//! - **Dressed cosine**: cos_dressed_ij = (1/3) tr(R_i^T V_ij R_j).
//!   The gauge-dressed frame alignment between neighbors.
//!
//! # Architecture
//!
//! SoA layout matching [`PhaseField`] and [`CouplingField`]:
//! - `FrameField.r`: Vec<[f32; 9]> indexed by node
//! - `GaugeField.v`: Vec<[f32; 9]> indexed by edge
//!
//! # References
//!
//! - LT-43: Casimir spectrum from SO(3) Peter-Weyl
//! - LT-195: Gauge confinement stabilizes Skyrmions
//! - LT-197: Spontaneous Skyrmion genesis
//! - LT-216: Koide formula from frame dressing
//! - D9: d9_vortex_mc_gauge.py (Python reference implementation)

use crate::graph::SparseGraph;
use rand::Rng;
use serde::{Deserialize, Serialize};

/// A 3×3 matrix stored as [f32; 9] in row-major order.
/// Used for both SO(3) frames and SU(2)/SO(3) gauge links.
pub type Mat3 = [f32; 9];

/// Identity matrix.
pub const MAT3_IDENTITY: Mat3 = [1.0, 0.0, 0.0, 0.0, 1.0, 0.0, 0.0, 0.0, 1.0];

// ───────────────────────────────────────────────────────────────────
// Matrix operations (inline for hot loops)
// ───────────────────────────────────────────────────────────────────

/// Matrix multiply C = A × B (3×3, row-major).
#[inline(always)]
pub fn mat3_mul(a: &Mat3, b: &Mat3) -> Mat3 {
    let mut c = [0.0f32; 9];
    for i in 0..3 {
        for j in 0..3 {
            c[i * 3 + j] =
                a[i * 3] * b[j] + a[i * 3 + 1] * b[3 + j] + a[i * 3 + 2] * b[6 + j];
        }
    }
    c
}

/// Transpose of a 3×3 matrix.
#[inline(always)]
pub fn mat3_transpose(m: &Mat3) -> Mat3 {
    [
        m[0], m[3], m[6], m[1], m[4], m[7], m[2], m[5], m[8],
    ]
}

/// Trace of a 3×3 matrix.
#[inline(always)]
pub fn mat3_trace(m: &Mat3) -> f32 {
    m[0] + m[4] + m[8]
}

/// Gauge-dressed cosine: (1/3) tr(R_i^T V_ij R_j).
#[inline]
pub fn cos_dressed(r_i: &Mat3, v_ij: &Mat3, r_j: &Mat3) -> f32 {
    let rt_i = mat3_transpose(r_i);
    let rt_v = mat3_mul(&rt_i, v_ij);
    let g = mat3_mul(&rt_v, r_j);
    mat3_trace(&g) / 3.0
}

/// Rodrigues rotation: construct SO(3) matrix from axis-angle w = θ n̂.
/// |w| = rotation angle, w/|w| = rotation axis.
pub fn rodrigues(w: &[f32; 3]) -> Mat3 {
    let theta_sq = w[0] * w[0] + w[1] * w[1] + w[2] * w[2];
    if theta_sq < 1e-12 {
        return MAT3_IDENTITY;
    }
    let theta = theta_sq.sqrt();
    let c = theta.cos();
    let s = theta.sin();
    let t = 1.0 - c;
    let nx = w[0] / theta;
    let ny = w[1] / theta;
    let nz = w[2] / theta;
    [
        t * nx * nx + c,
        t * nx * ny - s * nz,
        t * nx * nz + s * ny,
        t * ny * nx + s * nz,
        t * ny * ny + c,
        t * ny * nz - s * nx,
        t * nz * nx - s * ny,
        t * nz * ny + s * nx,
        t * nz * nz + c,
    ]
}

/// Reorthogonalize a 3×3 matrix to nearest SO(3) via polar decomposition.
/// Uses the iterative method: R ← (R + R^{-T})/2 (converges in 2-3 steps).
pub fn reorthogonalize(m: &Mat3) -> Mat3 {
    let mut r = *m;
    for _ in 0..3 {
        // Gram-Schmidt reorthogonalization
        let _rt = mat3_transpose(&r);
        // Average: R ← (R + R^T) / 2 ... actually need (R + (R^T)^{-1})/2
        // Simpler: Gram-Schmidt on rows
        let mut row0 = [r[0], r[1], r[2]];
        let mut row1 = [r[3], r[4], r[5]];
        let mut row2 = [r[6], r[7], r[8]];

        // Normalize row0
        let n0 = (row0[0] * row0[0] + row0[1] * row0[1] + row0[2] * row0[2]).sqrt();
        if n0 > 1e-8 {
            row0[0] /= n0;
            row0[1] /= n0;
            row0[2] /= n0;
        }

        // Orthogonalize row1 against row0
        let d10 = row1[0] * row0[0] + row1[1] * row0[1] + row1[2] * row0[2];
        row1[0] -= d10 * row0[0];
        row1[1] -= d10 * row0[1];
        row1[2] -= d10 * row0[2];
        let n1 = (row1[0] * row1[0] + row1[1] * row1[1] + row1[2] * row1[2]).sqrt();
        if n1 > 1e-8 {
            row1[0] /= n1;
            row1[1] /= n1;
            row1[2] /= n1;
        }

        // row2 = row0 × row1 (cross product, ensures right-handed)
        row2[0] = row0[1] * row1[2] - row0[2] * row1[1];
        row2[1] = row0[2] * row1[0] - row0[0] * row1[2];
        row2[2] = row0[0] * row1[1] - row0[1] * row1[0];

        r = [
            row0[0], row0[1], row0[2], row1[0], row1[1], row1[2], row2[0], row2[1],
            row2[2],
        ];
    }
    r
}

// ───────────────────────────────────────────────────────────────────
// Frame Field
// ───────────────────────────────────────────────────────────────────

/// SO(3) frame field: per-node rotation matrices.
///
/// R\[i\] is a 3×3 rotation matrix (row-major, 9 floats) at site i.
/// Physical meaning: local reference frame orientation at each oscillator.
#[derive(Clone, Debug, Serialize, Deserialize)]
pub struct FrameField {
    /// Per-node SO(3) frames. Length = n_nodes.
    pub r: Vec<Mat3>,
    /// Number of nodes.
    pub n: usize,
}

impl FrameField {
    /// All frames at identity (ferromagnetic initial condition).
    pub fn identity(n: usize) -> Self {
        Self {
            r: vec![MAT3_IDENTITY; n],
            n,
        }
    }

    /// Random SO(3) frames (paramagnetic initial condition).
    pub fn random(n: usize, rng: &mut impl Rng) -> Self {
        use rand_distr::StandardNormal;
        let r: Vec<Mat3> = (0..n)
            .map(|_| {
                let w: [f32; 3] = [
                    rng.sample::<f32, _>(StandardNormal) * std::f32::consts::PI,
                    rng.sample::<f32, _>(StandardNormal) * std::f32::consts::PI,
                    rng.sample::<f32, _>(StandardNormal) * std::f32::consts::PI,
                ];
                rodrigues(&w)
            })
            .collect();
        Self { r, n }
    }

    /// Mean dressed cosine across all edges: ⟨(1/3) tr(R_i^T V_ij R_j)⟩.
    pub fn mean_cos_dressed(&self, gauge: &GaugeField, graph: &SparseGraph) -> f32 {
        let mut sum = 0.0f32;
        let ne = graph.src.len();
        for e in 0..ne {
            let i = graph.src[e] as usize;
            let j = graph.dst[e] as usize;
            sum += cos_dressed(&self.r[i], &gauge.v[e], &self.r[j]);
        }
        sum / ne as f32
    }

    /// Reorthogonalize all frames (call periodically to prevent drift).
    pub fn reorthogonalize_all(&mut self) {
        for r in &mut self.r {
            *r = reorthogonalize(r);
        }
    }
}

// ───────────────────────────────────────────────────────────────────
// Gauge Field
// ───────────────────────────────────────────────────────────────────

/// SU(2) gauge link field: per-edge rotation matrices.
///
/// V\[e\] is a 3×3 rotation matrix (the SO(3) representation of an
/// SU(2) element) on directed edge e. For the reverse direction:
/// V_{ji} = V_{ij}^T (gauge links are unitary).
#[derive(Clone, Debug, Serialize, Deserialize)]
pub struct GaugeField {
    /// Per-edge gauge links. Length = n_edges (directed count).
    pub v: Vec<Mat3>,
    /// Number of edges.
    pub n_edges: usize,
}

impl GaugeField {
    /// All gauge links at identity (trivial connection).
    pub fn identity(n_edges: usize) -> Self {
        Self {
            v: vec![MAT3_IDENTITY; n_edges],
            n_edges,
        }
    }

    /// Random gauge links.
    pub fn random(n_edges: usize, rng: &mut impl Rng) -> Self {
        use rand_distr::StandardNormal;
        let v: Vec<Mat3> = (0..n_edges)
            .map(|_| {
                let w: [f32; 3] = [
                    rng.sample::<f32, _>(StandardNormal) * 0.5,
                    rng.sample::<f32, _>(StandardNormal) * 0.5,
                    rng.sample::<f32, _>(StandardNormal) * 0.5,
                ];
                rodrigues(&w)
            })
            .collect();
        Self { v, n_edges }
    }

    /// Reorthogonalize all gauge links.
    pub fn reorthogonalize_all(&mut self) {
        for v in &mut self.v {
            *v = reorthogonalize(v);
        }
    }

    /// Enforce gauge symmetry: V_{ji} = V_{ij}^T for all edges.
    /// For each forward edge (src < dst), the reverse edge gets V^T.
    pub fn symmetrize(&mut self, graph: &SparseGraph, reverse_edge: &[u32]) {
        let ne = self.n_edges;
        for e in 0..ne {
            let i = graph.src[e] as usize;
            let j = graph.dst[e] as usize;
            if i < j {
                let e_rev = reverse_edge[e] as usize;
                self.v[e_rev] = mat3_transpose(&self.v[e]);
            }
        }
    }
}

// ───────────────────────────────────────────────────────────────────
// Frame MC Sweep
// ───────────────────────────────────────────────────────────────────

/// Configuration for frame Metropolis-Hastings sweep.
#[derive(Clone, Debug, Serialize, Deserialize)]
pub struct FrameMCConfig {
    /// Step size for random rotation proposals.
    pub sigma: f32,
    /// Inverse temperature β for acceptance probability.
    pub beta: f32,
    /// Only update sites in this sublattice (None = all sites).
    pub active_sublattice: Option<u8>,
}

impl Default for FrameMCConfig {
    fn default() -> Self {
        Self {
            sigma: 0.3,
            beta: 2.0,
            active_sublattice: None,
        }
    }
}

/// Generate a small random SO(3) rotation matching the Python D9 convention:
/// random axis (Gaussian→normalize) + uniform angle in [-sigma, sigma].
/// This gives mean rotation ~ sigma/2, NOT sigma*sqrt(3) as axis-angle Gaussian would.
#[inline]
fn random_rotation_small(sigma: f32, rng: &mut impl Rng) -> Mat3 {
    use rand_distr::StandardNormal;
    // Random axis: Gaussian in 3D, then normalize
    let ax: [f32; 3] = [
        rng.sample::<f32, _>(StandardNormal),
        rng.sample::<f32, _>(StandardNormal),
        rng.sample::<f32, _>(StandardNormal),
    ];
    let norm = (ax[0] * ax[0] + ax[1] * ax[1] + ax[2] * ax[2]).sqrt();
    if norm < 1e-15 {
        return MAT3_IDENTITY;
    }
    // Uniform angle in [-sigma, sigma] (matching Python D9 exactly)
    let angle: f32 = rng.gen::<f32>() * 2.0 * sigma - sigma;
    let w = [
        ax[0] / norm * angle,
        ax[1] / norm * angle,
        ax[2] / norm * angle,
    ];
    rodrigues(&w)
}

/// One Metropolis sweep over all (active) frame sites.
///
/// Proposes small random SO(3) rotations at each site, accepts/rejects
/// based on the gauge-dressed energy: E_ij = -K_ij × cos_dressed_ij.
///
/// Rotation proposal matches Python D9: random axis + uniform angle in [-σ, σ].
///
/// Returns the acceptance rate ∈ [0, 1].
pub fn frame_mc_sweep(
    frame: &mut FrameField,
    gauge: &GaugeField,
    coupling: &[f32],  // K_total per edge
    graph: &SparseGraph,
    config: &FrameMCConfig,
    rng: &mut impl Rng,
) -> f32 {
    let n = frame.n;
    let mut accepted = 0u32;
    let mut proposed = 0u32;

    for i in 0..n {
        // Check sublattice filter
        if let Some(sub) = config.active_sublattice {
            if let Some(ref sl) = graph.sublattice {
                if sl[i] != sub {
                    continue;
                }
            }
        }
        proposed += 1;

        // Current energy at site i (sum over neighbor bonds)
        let mut e_old = 0.0f32;
        for (e_idx, j) in graph.neighbors(i) {
            let cd = cos_dressed(&frame.r[i], &gauge.v[e_idx], &frame.r[j as usize]);
            e_old -= coupling[e_idx] * cd;
        }

        // Propose rotation: R_i → δR × R_i (D9-matched sampling)
        let delta_r = random_rotation_small(config.sigma, rng);
        let r_new = mat3_mul(&delta_r, &frame.r[i]);

        // New energy
        let mut e_new = 0.0f32;
        for (e_idx, j) in graph.neighbors(i) {
            let cd = cos_dressed(&r_new, &gauge.v[e_idx], &frame.r[j as usize]);
            e_new -= coupling[e_idx] * cd;
        }

        // Metropolis acceptance
        let de = e_new - e_old;
        if de < 0.0 || rng.gen::<f32>() < (-config.beta * de).exp() {
            frame.r[i] = r_new;
            accepted += 1;
        }
    }

    if proposed > 0 {
        accepted as f32 / proposed as f32
    } else {
        0.0
    }
}

// ───────────────────────────────────────────────────────────────────
// Gauge MC Sweep
// ───────────────────────────────────────────────────────────────────

/// Configuration for gauge link Metropolis sweep.
#[derive(Clone, Debug, Serialize, Deserialize)]
pub struct GaugeMCConfig {
    /// Step size for random gauge link proposals.
    pub sigma: f32,
    /// Inverse temperature β for acceptance.
    pub beta: f32,
    /// Wilson plaquette coupling β_W.
    pub beta_wilson: f32,
}

impl Default for GaugeMCConfig {
    fn default() -> Self {
        Self {
            sigma: 0.1,
            beta: 2.0,
            beta_wilson: 0.5,
        }
    }
}

/// Compute Wilson plaquette trace: (1/3) tr(Π_bonds V_k^{sign_k}).
fn wilson_plaquette_trace(gauge: &[Mat3], bonds: &[usize], signs: &[bool]) -> f32 {
    let mut w = [1.0, 0.0, 0.0, 0.0, 1.0, 0.0, 0.0, 0.0, 1.0f32]; // identity
    for k in 0..bonds.len() {
        let v_link = if signs[k] {
            gauge[bonds[k]]
        } else {
            mat3_transpose(&gauge[bonds[k]])
        };
        w = mat3_mul(&w, &v_link);
    }
    mat3_trace(&w) / 3.0
}

/// Compute Wilson plaquette trace with one bond replaced by v_new.
fn wilson_plaquette_trace_with_replacement(
    gauge: &[Mat3],
    bonds: &[usize],
    signs: &[bool],
    replace_bond: usize,
    v_new: &Mat3,
) -> f32 {
    let mut w = [1.0, 0.0, 0.0, 0.0, 1.0, 0.0, 0.0, 0.0, 1.0f32];
    for k in 0..bonds.len() {
        let v_link = if bonds[k] == replace_bond {
            if signs[k] { *v_new } else { mat3_transpose(v_new) }
        } else {
            if signs[k] { gauge[bonds[k]] } else { mat3_transpose(&gauge[bonds[k]]) }
        };
        w = mat3_mul(&w, &v_link);
    }
    mat3_trace(&w) / 3.0
}

/// One Metropolis sweep over all gauge links (undirected bonds).
///
/// Processes each physical bond once (forward edges where src < dst),
/// and maintains gauge symmetry: V_{ji} = V_{ij}^T.
///
/// The gauge energy includes:
/// - Matter coupling: E_matter = -K × cos_dressed(R_i^T V R_j)
/// - Wilson plaquette: E_wilson = -β_W × Σ_{plaq∋b} tr(W_plaq)/3
///
/// Returns acceptance rate ∈ [0, 1].
pub fn gauge_mc_sweep(
    gauge: &mut GaugeField,
    frame: &FrameField,
    coupling: &[f32],
    graph: &SparseGraph,
    config: &GaugeMCConfig,
    reverse_edge: &[u32],
    plaq_bonds: &[Vec<usize>],
    plaq_signs: &[Vec<bool>],
    btp: &[(usize, usize)],  // flat list: (plaq_idx, position_in_plaq) per bond
    btp_offsets: &[usize],   // btp_offsets[b]..btp_offsets[b+1] = plaquettes for bond b
    rng: &mut impl Rng,
) -> f32 {
    let ne = gauge.n_edges;
    let mut accepted = 0u32;
    let mut proposed = 0u32;

    for e in 0..ne {
        let i = graph.src[e] as usize;
        let j = graph.dst[e] as usize;

        // Only process forward edges (one per physical bond)
        if i >= j {
            continue;
        }
        proposed += 1;

        // ΔE_matter = -K × (cos_new - cos_old)
        let cd_old = cos_dressed(&frame.r[i], &gauge.v[e], &frame.r[j]);
        let delta_v = random_rotation_small(config.sigma, rng);
        let v_new = mat3_mul(&delta_v, &gauge.v[e]);
        let cd_new = cos_dressed(&frame.r[i], &v_new, &frame.r[j]);
        let mut de = -coupling[e] * (cd_new - cd_old);

        // ΔE_wilson = -β_W × Σ_{plaq∋e} (wilson_new - wilson_old)
        // Check plaquettes containing forward edge and its reverse
        let e_rev = reverse_edge[e] as usize;
        let v_new_t = mat3_transpose(&v_new);
        for &target_e in &[e, e_rev] {
            let replacement = if target_e == e { &v_new } else { &v_new_t };
            let start = btp_offsets[target_e];
            let end = btp_offsets[target_e + 1];
            for idx in start..end {
                let (p_idx, _b_pos) = btp[idx];
                let tr_old = wilson_plaquette_trace(
                    &gauge.v, &plaq_bonds[p_idx], &plaq_signs[p_idx],
                );
                let tr_new = wilson_plaquette_trace_with_replacement(
                    &gauge.v, &plaq_bonds[p_idx], &plaq_signs[p_idx],
                    target_e, replacement,
                );
                de += -config.beta_wilson * (tr_new - tr_old);
            }
        }

        // Metropolis acceptance
        if de < 0.0 || rng.gen::<f32>() < (-config.beta * de).exp() {
            gauge.v[e] = v_new;
            gauge.v[e_rev] = mat3_transpose(&v_new);
            accepted += 1;
        }
    }

    if proposed > 0 {
        accepted as f32 / proposed as f32
    } else {
        0.0
    }
}

// ───────────────────────────────────────────────────────────────────
// Phase MC Sweep (XY Metropolis, matching Python D9 phase_mc_sweep)
// ───────────────────────────────────────────────────────────────────

/// One Metropolis sweep over U(1) phases with XY energy.
///
/// E_phase = -K_phi × cos(θ_i - θ_j) per bond.
/// Matching Python D9: propose θ_new = θ_old + Uniform(-σ, σ).
///
/// Returns acceptance rate ∈ [0, 1].
pub fn phase_mc_sweep(
    theta: &mut [f32],
    coupling: &[f32],  // K_phi per edge
    graph: &SparseGraph,
    beta: f32,
    sigma: f32,
    rng: &mut impl Rng,
) -> f32 {
    let n = theta.len();
    let mut accepted = 0u32;

    for i in 0..n {
        // Current energy at site i
        let mut e_old = 0.0f32;
        for (_e_idx, j) in graph.neighbors(i) {
            let j = j as usize;
            e_old -= coupling[_e_idx] * (theta[i] - theta[j]).cos();
        }

        // Propose: θ_i → θ_i + Uniform(-σ, σ)
        let dth: f32 = rng.gen::<f32>() * 2.0 * sigma - sigma;
        let theta_new = theta[i] + dth;

        // New energy
        let mut e_new = 0.0f32;
        for (_e_idx, j) in graph.neighbors(i) {
            let j = j as usize;
            e_new -= coupling[_e_idx] * (theta_new - theta[j]).cos();
        }

        // Metropolis acceptance
        let de = e_new - e_old;
        if de < 0.0 || rng.gen::<f32>() < (-beta * de).exp() {
            theta[i] = theta_new;
            accepted += 1;
        }
    }

    accepted as f32 / n as f32
}

// ───────────────────────────────────────────────────────────────────
// Tests
// ───────────────────────────────────────────────────────────────────

#[cfg(test)]
mod tests {
    use super::*;
    use crate::graph::DiamondGraph;

    #[test]
    fn test_mat3_identity_mul() {
        let a = MAT3_IDENTITY;
        let b = rodrigues(&[0.5, 0.3, -0.2]);
        let c = mat3_mul(&a, &b);
        for i in 0..9 {
            assert!((c[i] - b[i]).abs() < 1e-6, "Identity mul failed at {}", i);
        }
    }

    #[test]
    fn test_rodrigues_small_angle() {
        let r = rodrigues(&[0.001, 0.0, 0.0]);
        // Should be close to identity
        assert!((mat3_trace(&r) - 3.0).abs() < 0.01);
    }

    #[test]
    fn test_rodrigues_orthogonal() {
        let r = rodrigues(&[1.2, -0.5, 0.8]);
        let rt = mat3_transpose(&r);
        let rrt = mat3_mul(&r, &rt);
        // R × R^T should be identity
        for i in 0..3 {
            for j in 0..3 {
                let expected = if i == j { 1.0 } else { 0.0 };
                assert!(
                    (rrt[i * 3 + j] - expected).abs() < 1e-5,
                    "Not orthogonal at ({},{}): {}",
                    i, j, rrt[i * 3 + j]
                );
            }
        }
    }

    #[test]
    fn test_cos_dressed_identity() {
        let r = MAT3_IDENTITY;
        let v = MAT3_IDENTITY;
        let cd = cos_dressed(&r, &v, &r);
        assert!((cd - 1.0).abs() < 1e-6, "cos_dressed of identity: {}", cd);
    }

    #[test]
    fn test_cos_dressed_range() {
        let r1 = rodrigues(&[0.5, 0.3, -0.1]);
        let r2 = rodrigues(&[-0.3, 0.8, 0.2]);
        let v = rodrigues(&[0.1, -0.2, 0.15]);
        let cd = cos_dressed(&r1, &v, &r2);
        assert!(cd >= -1.0 && cd <= 1.0, "cos_dressed out of range: {}", cd);
    }

    #[test]
    fn test_frame_field_identity() {
        let ff = FrameField::identity(10);
        assert_eq!(ff.n, 10);
        assert_eq!(ff.r.len(), 10);
        for r in &ff.r {
            assert!((mat3_trace(r) - 3.0).abs() < 1e-6);
        }
    }

    #[test]
    fn test_mean_cos_dressed_aligned() {
        let g = DiamondGraph::cubic_3d(2);
        let n = g.n_nodes;
        let ne = g.src.len();
        let ff = FrameField::identity(n);
        let gf = GaugeField::identity(ne);
        let cd = ff.mean_cos_dressed(&gf, &g);
        assert!(
            (cd - 1.0).abs() < 1e-5,
            "Aligned frames should give cos_dressed=1, got {}",
            cd
        );
    }

    #[test]
    fn test_frame_mc_sweep_runs() {
        let g = DiamondGraph::cubic_3d(2);
        let n = g.n_nodes;
        let ne = g.src.len();
        let mut ff = FrameField::random(n, &mut rand::thread_rng());
        let gf = GaugeField::identity(ne);
        let k: Vec<f32> = vec![1.0; ne];
        let config = FrameMCConfig::default();
        let ar = frame_mc_sweep(&mut ff, &gf, &k, &g, &config, &mut rand::thread_rng());
        assert!(ar >= 0.0 && ar <= 1.0, "Bad acceptance rate: {}", ar);
    }
}

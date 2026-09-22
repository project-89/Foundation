//! Kuramoto oscillator dynamics on sparse graphs.
//!
//! Euler-Maruyama integrator for the stochastic Kuramoto model:
//!
//!   dθ_i/dt = ω_i + Σ_j K_ij · sin(θ_j − θ_i) + √(2D) · ξ_i(t)
//!
//! where ξ is white noise and D is the noise diffusion coefficient.
//!
//! The coupling is sparse (only edges in the graph contribute).
//! With z=4 diamond topology this is O(4N) per substep, not O(N²).

use crate::fields::{CouplingField, PhaseField};
use crate::graph::SparseGraph;
use rand::Rng;
use rand_distr::{Distribution, Normal};
use serde::{Deserialize, Serialize};

/// Kuramoto solver configuration.
#[derive(Clone, Debug, Serialize, Deserialize)]
pub struct KuramotoConfig {
    /// Integration timestep
    pub dt: f32,
    /// Number of substeps per solver call
    pub substeps: usize,
    /// Global noise diffusion coefficient D
    pub noise_d: f32,
    /// Per-node noise scale override (for A9' per-head cycling).
    /// If set, overrides noise_d for each node.
    pub per_node_noise: Option<Vec<f32>>,
    /// External drive scaling
    pub drive_scale: f32,
}

impl Default for KuramotoConfig {
    fn default() -> Self {
        Self {
            dt: 0.05,
            substeps: 4,
            noise_d: 0.1,
            per_node_noise: None,
            drive_scale: 1.0,
        }
    }
}

/// Kuramoto solver operating on sparse graph.
pub struct KuramotoSolver {
    /// Drift buffer (reused across substeps to avoid allocation)
    drift: Vec<f32>,
    /// Normal distribution for noise
    normal: Normal<f32>,
}

impl KuramotoSolver {
    pub fn new(n_nodes: usize) -> Self {
        Self {
            drift: vec![0.0; n_nodes],
            normal: Normal::new(0.0, 1.0).unwrap(),
        }
    }

    /// Execute one full step (multiple substeps) of Kuramoto dynamics.
    ///
    /// Updates `phase.theta` in-place.
    ///
    /// Optional `drive`: external phase drive [n_nodes] added to dθ/dt.
    /// This is how tokens drive L1 phases (golden-ratio encoding).
    pub fn step(
        &mut self,
        phase: &mut PhaseField,
        coupling: &CouplingField,
        graph: &SparseGraph,
        config: &KuramotoConfig,
        drive: Option<&[f32]>,
        rng: &mut impl Rng,
    ) {
        let n = phase.n;
        let dt = config.dt;
        let sqrt_dt = dt.sqrt();

        // Ensure drift buffer is sized correctly
        if self.drift.len() < n {
            self.drift.resize(n, 0.0);
        }

        for _sub in 0..config.substeps {
            // 1. Compute drift for each node
            for i in 0..n {
                let mut d = phase.omega[i]; // natural frequency

                // Coupling: Σ_j K_ij · sin(θ_j − θ_i)
                for (e, j) in graph.neighbors(i) {
                    let k = coupling.k_total(e);
                    let dtheta = phase.theta[j as usize] - phase.theta[i];
                    d += k * dtheta.sin();
                }

                // External drive
                if let Some(drv) = drive {
                    d += config.drive_scale * drv[i];
                }

                self.drift[i] = d;
            }

            // 2. Euler-Maruyama update: θ += drift·dt + noise·√dt
            for i in 0..n {
                let noise_scale = if let Some(ref per_node) = config.per_node_noise {
                    per_node[i]
                } else {
                    (2.0 * config.noise_d).sqrt()
                };

                let noise = noise_scale * sqrt_dt * self.normal.sample(rng);
                phase.theta[i] += self.drift[i] * dt + noise;
            }
        }

        // Wrap phases to [0, 2π)
        phase.wrap_phases();
    }

    /// Compute coupling energy I_H on the graph.
    ///
    /// I_H = (1/N) Σ_{edges} K_ij · cos(θ_j − θ_i) / K_max
    ///
    /// Returns value in [0, 1] where 1 = perfect phase alignment on all edges.
    pub fn coupling_energy(
        phase: &PhaseField,
        coupling: &CouplingField,
        graph: &SparseGraph,
    ) -> f32 {
        let mut energy = 0.0f64;
        let mut k_sum = 0.0f64;

        for e in 0..graph.n_edges {
            let i = graph.src[e] as usize;
            let j = graph.dst[e] as usize;
            let k = coupling.k_total(e) as f64;
            let cos_d = (phase.theta[j] - phase.theta[i]).cos() as f64;
            energy += k * cos_d;
            k_sum += k.abs();
        }

        if k_sum < 1e-12 {
            return 0.0;
        }
        (energy / k_sum).clamp(0.0, 1.0) as f32
    }
}

/// Amplitude dynamics: da/dt = γ(r_local − a)
///
/// Drives amplitude toward local order parameter.
/// Where a is high and r is low → question formation sites.
pub fn amplitude_step(
    phase: &mut PhaseField,
    graph: &SparseGraph,
    gamma: f32,
    dt: f32,
) {
    let r_local = phase.local_pas(graph);
    for i in 0..phase.n {
        let da = gamma * (r_local[i] - phase.amplitude[i]);
        phase.amplitude[i] = (phase.amplitude[i] + da * dt).max(0.0);
    }
}

#[cfg(test)]
mod tests {
    use super::*;
    use crate::graph::DiamondGraph;

    #[test]
    fn test_sync_from_coupling() {
        // Strong coupling should synchronize random phases
        let g = DiamondGraph::sequence_1d(32, Some(8));
        let mut rng = rand::thread_rng();
        let mut phase = PhaseField::random(32, &mut rng);
        let coupling = CouplingField::uniform(g.n_edges, 2.0);

        let mut solver = KuramotoSolver::new(32);
        let config = KuramotoConfig {
            dt: 0.05,
            substeps: 4,
            noise_d: 0.0, // no noise — pure coupling
            ..Default::default()
        };

        let r_before = phase.pas();

        // Run 200 steps
        for _ in 0..200 {
            solver.step(&mut phase, &coupling, &g, &config, None, &mut rng);
        }

        let r_after = phase.pas();
        assert!(
            r_after > r_before + 0.1,
            "PAS should increase with coupling: {} → {}",
            r_before,
            r_after
        );
    }

    #[test]
    fn test_noise_prevents_full_sync() {
        let g = DiamondGraph::sequence_1d(32, Some(8));
        let mut rng = rand::thread_rng();
        let mut phase = PhaseField::zeros(32); // start synchronized
        let coupling = CouplingField::uniform(g.n_edges, 1.0);

        let mut solver = KuramotoSolver::new(32);
        let config = KuramotoConfig {
            dt: 0.05,
            substeps: 4,
            noise_d: 2.0, // strong noise
            ..Default::default()
        };

        for _ in 0..100 {
            solver.step(&mut phase, &coupling, &g, &config, None, &mut rng);
        }

        let r = phase.pas();
        assert!(r < 0.95, "Strong noise should prevent full sync: PAS={}", r);
    }

    #[test]
    fn test_coupling_energy_sync() {
        let g = DiamondGraph::sequence_1d(16, Some(4));
        let phase = PhaseField::zeros(16);
        let coupling = CouplingField::uniform(g.n_edges, 1.0);
        let ih = KuramotoSolver::coupling_energy(&phase, &coupling, &g);
        assert!((ih - 1.0).abs() < 1e-5, "Sync I_H should be 1.0, got {}", ih);
    }
}

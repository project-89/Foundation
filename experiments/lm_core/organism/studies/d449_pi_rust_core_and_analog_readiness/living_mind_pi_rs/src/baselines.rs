//! Mechanism 5 (`PI` #17 Fair Compiled-Rust Comparators):
//! - `OptimizedCpuEbm`: dense symmetric Hopfield / Modern-Continuous Energy-Based Model
//!   (`W` `D x D` + `M` stored prototypes `P_K, P_V`, iterative gradient-flow settle with
//!   adaptive convergence stopping, exact `f64`, zero-allocation hot loop, compiled in the
//!   SAME `--release` Rust binary as `LivingMindCore`).
//! - `MatchedSmallRecurrent`: fixed-size `D = 64, H = 64` gated tanh recurrent network with
//!   online delta learning and zero-allocation hot loop (`PI-B` continual-learning comparator).
//! - `NoLearningBaseline`: frozen initial readout (`PI-B` null comparator).

use crate::DeterministicRng;

/// Fair compiled-Rust Energy-Based Model comparator (`D = 64`, `M = 64` or `192`).
#[derive(Clone, Debug)]
pub struct OptimizedCpuEbm {
    pub dim: usize,
    pub m_protos: usize,
    /// Dense symmetric Hopfield/Boltzmann coupling `W` (`dim x dim`).
    pub w_sym: Vec<f64>,
    /// Prototype keys (`m_protos x dim`).
    pub proto_keys: Vec<f64>,
    /// Prototype values (`m_protos x dim`).
    pub proto_vals: Vec<f64>,
    pub in_use: Vec<f64>,
    pub beta_temp: f64,
    pub alpha_quad: f64,
    pub gamma_in: f64,
    pub step_eta: f64,
    pub max_steps: usize,
    pub conv_tol_sq: f64,
    // Pre-allocated zero-allocation scratch buffers
    s_state: Vec<f64>,
    q_norm: Vec<f64>,
    logits: Vec<f64>,
    weights: Vec<f64>,
    grad: Vec<f64>,
    y_out: Vec<f64>,
}

impl OptimizedCpuEbm {
    pub fn new(dim: usize, m_protos: usize) -> Self {
        Self {
            dim,
            m_protos,
            w_sym: vec![0.0; dim * dim],
            proto_keys: vec![0.0; m_protos * dim],
            proto_vals: vec![0.0; m_protos * dim],
            in_use: vec![0.0; m_protos],
            beta_temp: 14.0,
            alpha_quad: 1.0,
            gamma_in: 0.60,
            step_eta: 0.50,
            max_steps: 24,
            conv_tol_sq: 1e-4,
            s_state: vec![0.0; dim],
            q_norm: vec![0.0; dim],
            logits: vec![0.0; m_protos],
            weights: vec![0.0; m_protos],
            grad: vec![0.0; dim],
            y_out: vec![0.0; dim],
        }
    }

    pub fn resident_bytes(&self) -> usize {
        let f64_sz = std::mem::size_of::<f64>();
        std::mem::size_of::<Self>()
            + (self.w_sym.capacity()
                + self.proto_keys.capacity()
                + self.proto_vals.capacity()
                + self.in_use.capacity()
                + self.s_state.capacity()
                + self.q_norm.capacity()
                + self.logits.capacity()
                + self.weights.capacity()
                + self.grad.capacity()
                + self.y_out.capacity())
                * f64_sz
    }

    /// Store a prototype `(key, val)` into slot `idx` and incrementally update dense symmetric `W`.
    pub fn write_prototype(&mut self, idx: usize, key: &[f64], val: &[f64]) {
        let d = self.dim;
        debug_assert!(idx < self.m_protos);
        let mut kn2 = 0.0;
        let mut vn2 = 0.0;
        for j in 0..d {
            kn2 += key[j] * key[j];
            vn2 += val[j] * val[j];
        }
        let inv_k = if kn2 > 1e-24 { 1.0 / kn2.sqrt() } else { 0.0 };
        let inv_v = if vn2 > 1e-24 { 1.0 / vn2.sqrt() } else { 0.0 };
        let off = idx * d;
        for j in 0..d {
            self.proto_keys[off + j] = key[j] * inv_k;
            self.proto_vals[off + j] = val[j] * inv_v;
        }
        self.in_use[idx] = 1.0;
    }

    /// Rebuild symmetric hollow Hopfield coupling `W_sym = (0.15 / n_active) * sum P_k P_k^T`.
    pub fn rebuild_symmetric_coupling(&mut self) {
        let d = self.dim;
        for item in self.w_sym.iter_mut() {
            *item = 0.0;
        }
        let mut active = 0.0;
        for m in 0..self.m_protos {
            if self.in_use[m] > 0.5 {
                active += 1.0;
                let row = &self.proto_keys[m * d..(m + 1) * d];
                for i in 0..d {
                    let ri = row[i];
                    let w_off = i * d;
                    for j in 0..d {
                        if i != j {
                            self.w_sym[w_off + j] += ri * row[j];
                        }
                    }
                }
            }
        }
        if active > 0.0 {
            let scale = 0.15 / active;
            for item in self.w_sym.iter_mut() {
                *item *= scale;
            }
        }
    }

    /// Zero-allocation iterative EBM gradient settle minimizing:
    /// `E(s; x) = -(1/beta) log sum_m exp(beta <P_{K,m}, s>) - 0.5 s^T W s + 0.5 alpha ||s||^2 - gamma <x_hat, s>`.
    /// Returns `(readout_slice, steps_executed)`.
    pub fn recall_tick(&mut self, query: &[f64]) -> (&[f64], usize) {
        let d = self.dim;
        let m = self.m_protos;
        debug_assert_eq!(query.len(), d);

        let mut qn2 = 0.0;
        for j in 0..d {
            qn2 += query[j] * query[j];
        }
        let inv_q = if qn2 > 1e-24 { 1.0 / qn2.sqrt() } else { 0.0 };
        for j in 0..d {
            let qj = query[j] * inv_q;
            self.q_norm[j] = qj;
            // Relax genuinely from resting state s(0) = 0 under external cue field -gamma <q_norm, s>
            self.s_state[j] = 0.0;
        }

        let beta = self.beta_temp;
        let alpha = self.alpha_quad;
        let gamma = self.gamma_in;
        let eta = self.step_eta;
        let mut steps_used = 0usize;

        for step in 0..self.max_steps {
            steps_used = step + 1;
            // 1. Prototype Boltzmann probabilities w_m(s) = softmax(beta * <P_K, s>)
            let mut max_logit = f64::NEG_INFINITY;
            for p in 0..m {
                if self.in_use[p] > 0.5 {
                    let row = &self.proto_keys[p * d..(p + 1) * d];
                    let mut dot = 0.0;
                    for j in 0..d {
                        dot += row[j] * self.s_state[j];
                    }
                    let lg = beta * dot;
                    self.logits[p] = lg;
                    if lg > max_logit {
                        max_logit = lg;
                    }
                } else {
                    self.logits[p] = f64::NEG_INFINITY;
                }
            }
            let mut z_sum = 0.0;
            for p in 0..m {
                if self.in_use[p] > 0.5 {
                    let w = (self.logits[p] - max_logit).exp();
                    self.weights[p] = w;
                    z_sum += w;
                } else {
                    self.weights[p] = 0.0;
                }
            }
            let inv_z = if z_sum > 1e-30 { 1.0 / z_sum } else { 0.0 };
            for p in 0..m {
                self.weights[p] *= inv_z;
            }

            // 2. Energy gradient: alpha*s - W_sym*s - gamma*q_norm - sum_m w_m P_{K,m}
            for i in 0..d {
                let w_row = &self.w_sym[i * d..(i + 1) * d];
                let mut ws = 0.0;
                for j in 0..d {
                    ws += w_row[j] * self.s_state[j];
                }
                self.grad[i] = alpha * self.s_state[i] - ws - gamma * self.q_norm[i];
            }
            for p in 0..m {
                let wp = self.weights[p];
                if wp > 1e-12 {
                    let row = &self.proto_keys[p * d..(p + 1) * d];
                    for j in 0..d {
                        self.grad[j] -= wp * row[j];
                    }
                }
            }

            // 3. Gradient descent step with adaptive convergence early stopping
            let mut delta_sq = 0.0;
            for j in 0..d {
                let step_j = eta * self.grad[j];
                self.s_state[j] -= step_j;
                delta_sq += step_j * step_j;
            }
            if delta_sq < self.conv_tol_sq {
                break;
            }
        }

        // Final settled Boltzmann attention readout over prototype values
        let mut max_logit = f64::NEG_INFINITY;
        for p in 0..m {
            if self.in_use[p] > 0.5 {
                let row = &self.proto_keys[p * d..(p + 1) * d];
                let mut dot = 0.0;
                for j in 0..d {
                    dot += row[j] * self.s_state[j];
                }
                let lg = beta * dot;
                self.logits[p] = lg;
                if lg > max_logit {
                    max_logit = lg;
                }
            } else {
                self.logits[p] = f64::NEG_INFINITY;
            }
        }
        let mut z_sum = 0.0;
        for p in 0..m {
            if self.in_use[p] > 0.5 {
                let w = (self.logits[p] - max_logit).exp();
                self.weights[p] = w;
                z_sum += w;
            } else {
                self.weights[p] = 0.0;
            }
        }
        let inv_z = if z_sum > 1e-30 { 1.0 / z_sum } else { 0.0 };
        for item in self.y_out.iter_mut() {
            *item = 0.0;
        }
        for p in 0..m {
            let wp = self.weights[p] * inv_z;
            if wp > 1e-12 {
                let row = &self.proto_vals[p * d..(p + 1) * d];
                for j in 0..d {
                    self.y_out[j] += wp * row[j];
                }
            }
        }
        (&self.y_out, steps_used)
    }
}

/// Fair compiled-Rust fixed-size gated recurrent comparator (`D = 64, H = 64`)
/// with online delta-rule continual updates (`PI-B` comparator).
#[derive(Clone, Debug)]
pub struct MatchedSmallRecurrent {
    pub dim: usize,
    pub hid_dim: usize,
    pub w_xh: Vec<f64>,
    pub w_hh: Vec<f64>,
    pub w_hy: Vec<f64>,
    pub h_state: Vec<f64>,
    pub h_next: Vec<f64>,
    pub y_out: Vec<f64>,
    pub err_y: Vec<f64>,
    pub lr: f64,
    pub weight_decay: f64,
}

impl MatchedSmallRecurrent {
    pub fn new(dim: usize, hid_dim: usize, seed: u64) -> Self {
        let mut rng = DeterministicRng::from_seed_pair(seed, 505);
        let s_xh = 0.5 / (dim as f64).sqrt();
        let s_hh = 0.2 / (hid_dim as f64).sqrt();
        let s_hy = 0.3 / (hid_dim as f64).sqrt();
        Self {
            dim,
            hid_dim,
            w_xh: (0..(hid_dim * dim)).map(|_| rng.standard_normal() * s_xh).collect(),
            w_hh: (0..(hid_dim * hid_dim)).map(|_| rng.standard_normal() * s_hh).collect(),
            w_hy: (0..(dim * hid_dim)).map(|_| rng.standard_normal() * s_hy).collect(),
            h_state: vec![0.0; hid_dim],
            h_next: vec![0.0; hid_dim],
            y_out: vec![0.0; dim],
            err_y: vec![0.0; dim],
            lr: 0.08,
            weight_decay: 0.0005,
        }
    }

    pub fn resident_bytes(&self) -> usize {
        let f64_sz = std::mem::size_of::<f64>();
        std::mem::size_of::<Self>()
            + (self.w_xh.capacity()
                + self.w_hh.capacity()
                + self.w_hy.capacity()
                + self.h_state.capacity()
                + self.h_next.capacity()
                + self.y_out.capacity()
                + self.err_y.capacity())
                * f64_sz
    }

    /// Reset recurrent hidden state between independent evaluation queries.
    pub fn reset_hidden(&mut self) {
        for v in self.h_state.iter_mut() {
            *v = 0.0;
        }
    }

    /// Zero-allocation forward tick: `h_t = 0.65 * tanh(W_xh x + W_hh h_{t-1}) + 0.35 * h_{t-1}`, `y = W_hy h_t`.
    pub fn forward_tick(&mut self, x: &[f64]) -> &[f64] {
        let d = self.dim;
        let h = self.hid_dim;
        for i in 0..h {
            let mut pre = 0.0;
            let row_x = &self.w_xh[i * d..(i + 1) * d];
            for j in 0..d {
                pre += row_x[j] * x[j];
            }
            let row_h = &self.w_hh[i * h..(i + 1) * h];
            for j in 0..h {
                pre += row_h[j] * self.h_state[j];
            }
            self.h_next[i] = 0.65 * pre.tanh() + 0.35 * self.h_state[i];
        }
        self.h_state.copy_from_slice(&self.h_next);

        for o in 0..d {
            let mut acc = 0.0;
            let row_y = &self.w_hy[o * h..(o + 1) * h];
            for i in 0..h {
                acc += row_y[i] * self.h_state[i];
            }
            self.y_out[o] = acc;
        }
        &self.y_out
    }

    /// Online streaming delta-rule update on `(x, y_tgt)` (zero heap allocations).
    pub fn train_step(&mut self, x: &[f64], y_tgt: &[f64]) {
        self.forward_tick(x);
        let d = self.dim;
        let h = self.hid_dim;
        let lr = self.lr;
        let dec = 1.0 - self.weight_decay;

        for o in 0..d {
            self.err_y[o] = self.y_out[o] - y_tgt[o];
        }
        // Update W_hy and back-project one-step local delta to W_xh
        for o in 0..d {
            let eo = self.err_y[o];
            let row = &mut self.w_hy[o * h..(o + 1) * h];
            for i in 0..h {
                row[i] = dec * row[i] - lr * eo * self.h_state[i];
            }
        }
        for i in 0..h {
            let mut dh = 0.0;
            for o in 0..d {
                dh += self.w_hy[o * h + i] * self.err_y[o];
            }
            let dtanh = (1.0 - self.h_state[i] * self.h_state[i]).max(0.05);
            let grad_i = 0.25 * lr * dh * dtanh;
            let row_x = &mut self.w_xh[i * d..(i + 1) * d];
            for j in 0..d {
                row_x[j] = dec * row_x[j] - grad_i * x[j];
            }
        }
    }
}

/// Frozen `NoLearning` null comparator for `PI-B` continual soak.
#[derive(Clone, Debug)]
pub struct NoLearningBaseline {
    pub dim: usize,
    pub w_frozen: Vec<f64>,
    pub y_out: Vec<f64>,
}

impl NoLearningBaseline {
    pub fn new(dim: usize, seed: u64) -> Self {
        let mut rng = DeterministicRng::from_seed_pair(seed, 606);
        let s = 1.0 / (dim as f64).sqrt();
        Self {
            dim,
            w_frozen: (0..(dim * dim)).map(|_| rng.standard_normal() * s).collect(),
            y_out: vec![0.0; dim],
        }
    }

    pub fn forward_tick(&mut self, x: &[f64]) -> &[f64] {
        let d = self.dim;
        for o in 0..d {
            let mut acc = 0.0;
            let row = &self.w_frozen[o * d..(o + 1) * d];
            for j in 0..d {
                acc += row[j] * x[j];
            }
            self.y_out[o] = acc;
        }
        &self.y_out
    }
}

#[cfg(test)]
mod tests {
    use super::*;
    use crate::cosine_sim;

    #[test]
    fn test_optimized_cpu_ebm_recalls_noisy_patterns() {
        let mut rng = DeterministicRng::from_seed(44901);
        let mut ebm = OptimizedCpuEbm::new(64, 64);
        let mut keys = Vec::new();
        let mut vals = Vec::new();
        for m in 0..64 {
            let k = rng.unit_vec(64);
            let v = rng.unit_vec(64);
            ebm.write_prototype(m, &k, &v);
            keys.push(k);
            vals.push(v);
        }
        ebm.rebuild_symmetric_coupling();

        let max_s = ebm.max_steps;
        let mut hits = 0usize;
        for m in 0..64 {
            let q = rng.noisy_unit_query(&keys[m], 0.45);
            let (y, steps) = ebm.recall_tick(&q);
            assert!(steps >= 1 && steps <= max_s);
            if cosine_sim(y, &vals[m]) > 0.90 {
                hits += 1;
            }
        }
        assert!(hits >= 62, "OptimizedCpuEbm noisy recall too low: {hits}/64");
    }
}

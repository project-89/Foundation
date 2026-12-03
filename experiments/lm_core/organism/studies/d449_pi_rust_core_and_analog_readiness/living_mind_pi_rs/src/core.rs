//! Mechanism 1 (`BODY` #2 + `RETENTION` #6): Continuous-Time Reciprocal Body,
//! Pure RK4 Stuart-Landau + Hollow Lateral-Inhibition `C0` Settle,
//! `I_outer ⊕ Q_in` Commit Slots, and Continuous Decoupled `RestingGap` ODE.
//!
//! Strict purity guarantee:
//! - Pure continuous oscillator ODE and power-weighted coherent superposition readout.
//! - Zero discrete index-selection, zero ordering passes, zero heap allocations
//!   inside the hot settle / gap / recall / filler step paths.

use crate::wire::GaugeWire;
use crate::DeterministicRng;

/// Physical constants of the continuous-time Living Mind oscillator core.
#[derive(Clone, Debug)]
pub struct CoreConfig {
    pub dim: usize,
    pub d_outer: usize,
    pub m_outer: usize,
    pub m_fast: usize,
    pub dt: f64,
    pub n_settle_steps: usize,
    pub n_gap_steps: usize,
    pub mu_recall: f64,
    pub mu_rest: f64,
    pub g_drive: f64,
    pub gamma_inh: f64,
    pub inh_sat: f64,
    pub theta_lit: f64,
    pub k_lit: f64,
    pub init_amp: f64,
    pub h_bar_init: f64,
}

impl Default for CoreConfig {
    fn default() -> Self {
        Self {
            dim: 64,
            d_outer: 16,
            m_outer: 16,
            m_fast: 48,
            dt: 0.055,
            n_settle_steps: 22,
            n_gap_steps: 6,
            mu_recall: -0.25,
            mu_rest: -11.0,
            g_drive: 4.0,
            gamma_inh: 6.0,
            inh_sat: 20.0,
            theta_lit: 0.25,
            k_lit: 150.0,
            init_amp: 0.05,
            h_bar_init: 0.15,
        }
    }
}

impl CoreConfig {
    pub fn m_total(&self) -> usize {
        self.m_outer + self.m_fast
    }
}

/// Smooth C^1 rational Hill lit-activation gate:
/// `0` for `p <= theta_lit`, and `(p - theta_lit)^2 / ((p - theta_lit)^2 + eps_lit^2)` for `p > theta_lit`.
/// Zero transcendental calls; strictly C^1 everywhere and auto-vectorizes cleanly on ARM64 NEON.
#[inline]
pub fn smooth_lit_gate(p: f64, theta_lit: f64, k_lit: f64) -> f64 {
    let excess = p - theta_lit;
    if excess <= 0.0 {
        0.0
    } else {
        // eps_lit = 1 / sqrt(k_lit) -> eps_lit^2 = 1 / k_lit (e.g. k_lit = 150.0 => eps_lit ~= 0.0816)
        let e2 = excess * excess;
        e2 / (e2 + (1.0 / k_lit))
    }
}

/// Smooth C^1 Michaelis-Menten rational saturation `inh_sat * u / (inh_sat + u)` for `u = gamma_inh * inh >= 0`.
/// Zero transcendental calls; matches Wave 18 Michaelis-Menten headroom form.
#[inline]
pub fn smooth_sat_inh(gamma_inh: f64, inh: f64, inh_sat: f64) -> f64 {
    let u = if inh > 0.0 { gamma_inh * inh } else { 0.0 };
    if inh_sat <= 0.0 {
        u
    } else {
        inh_sat * u / (inh_sat + u)
    }
}

/// Continuous-time pure-Rust Living Mind Core with pre-allocated zero-allocation scratch buffers.
#[derive(Clone, Debug)]
pub struct LivingMindCore {
    pub cfg: CoreConfig,
    pub m_total: usize,
    /// Associative key bank `K` (row-major `m_total x dim`).
    /// Slots `0..m_outer` are `I_outer` commit slots; `m_outer..m_total` are `Q_in` fast slots.
    pub keys: Vec<f64>,
    /// Associative value bank `V` (row-major `m_total x dim`).
    pub vals: Vec<f64>,
    /// Slot occupancy flag (`1.0` if written/active, `0.0` if dormant).
    pub in_use: Vec<f64>,
    /// Complex oscillator amplitudes `z_i = z_re[i] + i * z_im[i]`.
    pub z_re: Vec<f64>,
    pub z_im: Vec<f64>,
    /// Intrinsic oscillator angular frequencies `omega_i`.
    pub omega: Vec<f64>,
    /// Continuous working-context vector partitioned as `[0..d_outer] ⊕ [d_outer..dim]`.
    pub z_ctx: Vec<f64>,
    /// Current homeostatic background threshold `h_bar`.
    pub h_bar: f64,
    /// Fast ring cursor for streaming writes into `m_outer..m_total`.
    pub fast_cursor: usize,
    /// Outer commit ring cursor for explicit commit events into `0..m_outer`.
    pub outer_cursor: usize,
    /// Pre-allocated scratch buffers for strictly zero-allocation hot loops.
    drives: Vec<f64>,
    eff_drive: Vec<f64>,
    mu_vec: Vec<f64>,
    lit_p: Vec<f64>,
    k1_re: Vec<f64>,
    k1_im: Vec<f64>,
    k2_re: Vec<f64>,
    k2_im: Vec<f64>,
    k3_re: Vec<f64>,
    k3_im: Vec<f64>,
    k4_re: Vec<f64>,
    k4_im: Vec<f64>,
    tmp_re: Vec<f64>,
    tmp_im: Vec<f64>,
    ctx_scratch: Vec<f64>,
    y_out: Vec<f64>,
    pub power_out: Vec<f64>,
}

impl LivingMindCore {
    pub fn new(cfg: CoreConfig, seed: u64) -> Self {
        let m = cfg.m_total();
        let d = cfg.dim;
        let mut rng = DeterministicRng::from_seed_pair(seed, 101);
        let mut omega = vec![0.0; m];
        for i in 0..m {
            // Mild detuning around zero so planar Stuart-Landau phase evolves smoothly.
            omega[i] = 0.05 * ((i as f64) / (m as f64) - 0.5);
        }
        let mut z_re = vec![0.0; m];
        let mut z_im = vec![0.0; m];
        for i in 0..m {
            let phase = rng.uniform(0.0, 2.0 * std::f64::consts::PI);
            z_re[i] = cfg.init_amp * phase.cos();
            z_im[i] = cfg.init_amp * phase.sin();
        }
        let h_bar_init = cfg.h_bar_init;
        Self {
            cfg,
            m_total: m,
            keys: vec![0.0; m * d],
            vals: vec![0.0; m * d],
            in_use: vec![0.0; m],
            z_re,
            z_im,
            omega,
            z_ctx: vec![0.0; d],
            h_bar: h_bar_init,
            fast_cursor: 0,
            outer_cursor: 0,
            drives: vec![0.0; m],
            eff_drive: vec![0.0; m],
            mu_vec: vec![0.0; m],
            lit_p: vec![0.0; m],
            k1_re: vec![0.0; m],
            k1_im: vec![0.0; m],
            k2_re: vec![0.0; m],
            k2_im: vec![0.0; m],
            k3_re: vec![0.0; m],
            k3_im: vec![0.0; m],
            k4_re: vec![0.0; m],
            k4_im: vec![0.0; m],
            tmp_re: vec![0.0; m],
            tmp_im: vec![0.0; m],
            ctx_scratch: vec![0.0; d],
            y_out: vec![0.0; d],
            power_out: vec![0.0; m],
        }
    }

    /// Exact resident memory footprint in bytes of this `LivingMindCore` instance
    /// (struct + all heap-allocated state & scratch buffers).
    pub fn resident_bytes(&self) -> usize {
        let f64_sz = std::mem::size_of::<f64>();
        let vec_f64_bytes = (self.keys.capacity()
            + self.vals.capacity()
            + self.in_use.capacity()
            + self.z_re.capacity()
            + self.z_im.capacity()
            + self.omega.capacity()
            + self.z_ctx.capacity()
            + self.drives.capacity()
            + self.eff_drive.capacity()
            + self.mu_vec.capacity()
            + self.lit_p.capacity()
            + self.k1_re.capacity()
            + self.k1_im.capacity()
            + self.k2_re.capacity()
            + self.k2_im.capacity()
            + self.k3_re.capacity()
            + self.k3_im.capacity()
            + self.k4_re.capacity()
            + self.k4_im.capacity()
            + self.tmp_re.capacity()
            + self.tmp_im.capacity()
            + self.ctx_scratch.capacity()
            + self.y_out.capacity()
            + self.power_out.capacity())
            * f64_sz;
        std::mem::size_of::<Self>() + vec_f64_bytes
    }

    /// Write a unit-normalized key-value pair into an explicit slot `slot_idx`.
    /// Zero allocations.
    pub fn write_slot(&mut self, slot_idx: usize, key: &[f64], val: &[f64]) {
        let d = self.cfg.dim;
        debug_assert!(slot_idx < self.m_total);
        debug_assert_eq!(key.len(), d);
        debug_assert_eq!(val.len(), d);
        let offset = slot_idx * d;

        let mut kn2 = 0.0;
        let mut vn2 = 0.0;
        for j in 0..d {
            kn2 += key[j] * key[j];
            vn2 += val[j] * val[j];
        }
        let inv_k = if kn2 > 1e-24 { 1.0 / kn2.sqrt() } else { 0.0 };
        let inv_v = if vn2 > 1e-24 { 1.0 / vn2.sqrt() } else { 0.0 };
        for j in 0..d {
            self.keys[offset + j] = key[j] * inv_k;
            self.vals[offset + j] = val[j] * inv_v;
        }
        self.in_use[slot_idx] = 1.0;
    }

    /// Reset oscillator amplitudes to resting carrier magnitude `init_amp` at fixed zero phase
    /// (deterministic carrier re-preparation). Zero allocations.
    pub fn set_uniform_carrier(&mut self, amp: f64) {
        for i in 0..self.m_total {
            self.z_re[i] = amp;
            self.z_im[i] = 0.0;
        }
    }

    /// Evaluate the Stuart-Landau + hollow (`j != i`) lateral-inhibition vector field
    /// `dz/dt` at state `(re, im)` into `(out_re, out_im)`. Strictly `O(M)` and zero-allocation!
    #[inline]
    fn rhs_c0(
        m: usize,
        re: &[f64],
        im: &[f64],
        eff_drive: &[f64],
        mu_vec: &[f64],
        omega: &[f64],
        gamma_inh: f64,
        inh_sat: f64,
        theta_lit: f64,
        k_lit: f64,
        lit_p_buf: &mut [f64],
        out_re: &mut [f64],
        out_im: &mut [f64],
    ) {
        let mut total_lit_p = 0.0;
        for i in 0..m {
            let p = re[i] * re[i] + im[i] * im[i];
            let lp = smooth_lit_gate(p, theta_lit, k_lit) * p;
            lit_p_buf[i] = lp;
            total_lit_p += lp;
        }
        for i in 0..m {
            let x = re[i];
            let y = im[i];
            let p = x * x + y * y;
            // Hollow lateral inhibition: excludes self (j != i) identically!
            let inh_raw = total_lit_p - lit_p_buf[i];
            let inh_term = smooth_sat_inh(gamma_inh, inh_raw, inh_sat);
            let radial = mu_vec[i] + eff_drive[i] - p - inh_term;
            let w = omega[i];
            out_re[i] = radial * x - w * y;
            out_im[i] = radial * y + w * x;
        }
    }

    /// Pure RK4 integration of the `C0` Stuart-Landau + hollow lateral-inhibition ODE.
    /// Zero allocations, zero discrete index selection.
    pub fn integrate_c0_ode(&mut self, drives_in: &[f64], n_steps: usize, dt: f64) {
        let m = self.m_total;
        debug_assert_eq!(drives_in.len(), m);
        let g = self.cfg.g_drive;
        let mu_rec = self.cfg.mu_recall;
        let gamma_inh = self.cfg.gamma_inh;
        let inh_sat = self.cfg.inh_sat;
        let theta_lit = self.cfg.theta_lit;
        let k_lit = self.cfg.k_lit;

        for i in 0..m {
            let h_pos = if drives_in[i] > 0.0 { drives_in[i] } else { 0.0 };
            self.eff_drive[i] = g * h_pos * self.in_use[i];
            self.mu_vec[i] = mu_rec;
        }

        let half_dt = 0.5 * dt;
        let sixth_dt = dt / 6.0;

        for _ in 0..n_steps {
            // Stage 1
            Self::rhs_c0(
                m,
                &self.z_re,
                &self.z_im,
                &self.eff_drive,
                &self.mu_vec,
                &self.omega,
                gamma_inh,
                inh_sat,
                theta_lit,
                k_lit,
                &mut self.lit_p,
                &mut self.k1_re,
                &mut self.k1_im,
            );
            for i in 0..m {
                self.tmp_re[i] = self.z_re[i] + half_dt * self.k1_re[i];
                self.tmp_im[i] = self.z_im[i] + half_dt * self.k1_im[i];
            }

            // Stage 2
            Self::rhs_c0(
                m,
                &self.tmp_re,
                &self.tmp_im,
                &self.eff_drive,
                &self.mu_vec,
                &self.omega,
                gamma_inh,
                inh_sat,
                theta_lit,
                k_lit,
                &mut self.lit_p,
                &mut self.k2_re,
                &mut self.k2_im,
            );
            for i in 0..m {
                self.tmp_re[i] = self.z_re[i] + half_dt * self.k2_re[i];
                self.tmp_im[i] = self.z_im[i] + half_dt * self.k2_im[i];
            }

            // Stage 3
            Self::rhs_c0(
                m,
                &self.tmp_re,
                &self.tmp_im,
                &self.eff_drive,
                &self.mu_vec,
                &self.omega,
                gamma_inh,
                inh_sat,
                theta_lit,
                k_lit,
                &mut self.lit_p,
                &mut self.k3_re,
                &mut self.k3_im,
            );
            for i in 0..m {
                self.tmp_re[i] = self.z_re[i] + dt * self.k3_re[i];
                self.tmp_im[i] = self.z_im[i] + dt * self.k3_im[i];
            }

            // Stage 4
            Self::rhs_c0(
                m,
                &self.tmp_re,
                &self.tmp_im,
                &self.eff_drive,
                &self.mu_vec,
                &self.omega,
                gamma_inh,
                inh_sat,
                theta_lit,
                k_lit,
                &mut self.lit_p,
                &mut self.k4_re,
                &mut self.k4_im,
            );

            for i in 0..m {
                self.z_re[i] += sixth_dt
                    * (self.k1_re[i] + 2.0 * self.k2_re[i] + 2.0 * self.k3_re[i] + self.k4_re[i]);
                self.z_im[i] += sixth_dt
                    * (self.k1_im[i] + 2.0 * self.k2_im[i] + 2.0 * self.k3_im[i] + self.k4_im[i]);
            }
        }

        for i in 0..m {
            self.power_out[i] = self.z_re[i] * self.z_re[i] + self.z_im[i] * self.z_im[i];
        }
    }

    /// Continuous decoupled `RestingGap` ODE between cues (`sensory_hidden_scale = 0.0`):
    /// zero external drive and subcritical decay toward resting amplitude floor. Zero allocations.
    pub fn resting_gap_ode(&mut self, n_steps: usize, dt: f64) {
        let m = self.m_total;
        let mu_r = self.cfg.mu_rest;
        let half_dt = 0.5 * dt;
        let sixth_dt = dt / 6.0;
        let r_floor = self.cfg.init_amp;
        let p_floor = r_floor * r_floor;

        for _ in 0..n_steps {
            for i in 0..m {
                let x = self.z_re[i];
                let y = self.z_im[i];
                let w = self.omega[i];

                // Stage 1 (sensory_hidden_scale = 0.0 -> zero drive, uncoupled subcritical decay toward r_floor)
                let p1 = x * x + y * y;
                let r1 = mu_r * (p1 - p_floor) / (p1 + p_floor + 1e-12);
                let k1x = r1 * x - w * y;
                let k1y = r1 * y + w * x;

                // Stage 2
                let x2 = x + half_dt * k1x;
                let y2 = y + half_dt * k1y;
                let p2 = x2 * x2 + y2 * y2;
                let r2 = mu_r * (p2 - p_floor) / (p2 + p_floor + 1e-12);
                let k2x = r2 * x2 - w * y2;
                let k2y = r2 * y2 + w * x2;

                // Stage 3
                let x3 = x + half_dt * k2x;
                let y3 = y + half_dt * k2y;
                let p3 = x3 * x3 + y3 * y3;
                let r3 = mu_r * (p3 - p_floor) / (p3 + p_floor + 1e-12);
                let k3x = r3 * x3 - w * y3;
                let k3y = r3 * y3 + w * x3;

                // Stage 4
                let x4 = x + dt * k3x;
                let y4 = y + dt * k3y;
                let p4 = x4 * x4 + y4 * y4;
                let r4 = mu_r * (p4 - p_floor) / (p4 + p_floor + 1e-12);
                let k4x = r4 * x4 - w * y4;
                let k4y = r4 * y4 + w * x4;

                self.z_re[i] = x + sixth_dt * (k1x + 2.0 * k2x + 2.0 * k3x + k4x);
                self.z_im[i] = y + sixth_dt * (k1y + 2.0 * k2y + 2.0 * k3y + k4y);
            }
        }
        for i in 0..m {
            self.power_out[i] = self.z_re[i] * self.z_re[i] + self.z_im[i] * self.z_im[i];
        }
    }

    /// Full zero-allocation associative recall tick:
    /// 1. Resting gap decay toward uniform carrier,
    /// 2. Squared-cosine drive projection `u_i = max(0, max(0, <K_i, q>)^2 - h_bar)`,
    /// 3. RK4 hollow Stuart-Landau settle,
    /// 4. Continuous power-weighted coherent superposition readout `y_out = sum(p_i V_i) / sum(p_i)`.
    pub fn recall_tick(&mut self, query: &[f64]) -> &[f64] {
        let d = self.cfg.dim;
        let m = self.m_total;
        debug_assert_eq!(query.len(), d);

        // Decoupled resting gap prior to cue onset
        self.resting_gap_ode(self.cfg.n_gap_steps, self.cfg.dt);
        // Normalize query magnitude on the fly without heap allocation
        let mut qn2 = 0.0;
        for &qv in query {
            qn2 += qv * qv;
        }
        let inv_q = if qn2 > 1e-24 { 1.0 / qn2.sqrt() } else { 0.0 };

        let hb = self.h_bar;
        for i in 0..m {
            if self.in_use[i] > 0.5 {
                let row = &self.keys[i * d..(i + 1) * d];
                let mut dot = 0.0;
                for j in 0..d {
                    dot += row[j] * query[j];
                }
                let cos_q = dot * inv_q;
                let pos_cos = if cos_q > 0.0 { cos_q } else { 0.0 };
                let sq = pos_cos * pos_cos - hb;
                self.drives[i] = if sq > 0.0 { sq } else { 0.0 };
            } else {
                self.drives[i] = 0.0;
            }
        }

        // Re-seed low-power oscillators to carrier amplitude smoothly if needed
        let r0 = self.cfg.init_amp;
        let p0 = r0 * r0;
        for i in 0..m {
            let p = self.z_re[i] * self.z_re[i] + self.z_im[i] * self.z_im[i];
            if p < p0 {
                let scale = if p > 1e-24 { r0 / p.sqrt() } else { 0.0 };
                if scale > 0.0 {
                    self.z_re[i] *= scale;
                    self.z_im[i] *= scale;
                } else {
                    self.z_re[i] = r0;
                    self.z_im[i] = 0.0;
                }
            }
        }

        // Copy drives out? No — integrate_c0_ode reads eff_drive directly; let's compute without borrowing conflict!
        let g = self.cfg.g_drive;
        let mu_rec = self.cfg.mu_recall;
        for i in 0..m {
            self.eff_drive[i] = g * self.drives[i] * self.in_use[i];
            self.mu_vec[i] = mu_rec;
        }
        self.integrate_c0_ode_preloaded(self.cfg.n_settle_steps, self.cfg.dt);

        // Continuous power-weighted superposition readout (ZERO discrete index selection!)
        let mut p_sum = 0.0;
        for item in self.y_out.iter_mut() {
            *item = 0.0;
        }
        for i in 0..m {
            let pi = self.power_out[i] * self.in_use[i];
            if pi > 1e-12 {
                p_sum += pi;
                let row = &self.vals[i * d..(i + 1) * d];
                for j in 0..d {
                    self.y_out[j] += pi * row[j];
                }
            }
        }
        let inv_p = if p_sum > 1e-15 { 1.0 / p_sum } else { 0.0 };
        for item in self.y_out.iter_mut() {
            *item *= inv_p;
        }
        &self.y_out
    }

    /// Internal RK4 loop using already-populated `self.eff_drive` and `self.mu_vec`. Zero allocations.
    fn integrate_c0_ode_preloaded(&mut self, n_steps: usize, dt: f64) {
        let m = self.m_total;
        let gamma_inh = self.cfg.gamma_inh;
        let inh_sat = self.cfg.inh_sat;
        let theta_lit = self.cfg.theta_lit;
        let k_lit = self.cfg.k_lit;
        let half_dt = 0.5 * dt;
        let sixth_dt = dt / 6.0;

        for _ in 0..n_steps {
            Self::rhs_c0(
                m,
                &self.z_re,
                &self.z_im,
                &self.eff_drive,
                &self.mu_vec,
                &self.omega,
                gamma_inh,
                inh_sat,
                theta_lit,
                k_lit,
                &mut self.lit_p,
                &mut self.k1_re,
                &mut self.k1_im,
            );
            for i in 0..m {
                self.tmp_re[i] = self.z_re[i] + half_dt * self.k1_re[i];
                self.tmp_im[i] = self.z_im[i] + half_dt * self.k1_im[i];
            }
            Self::rhs_c0(
                m,
                &self.tmp_re,
                &self.tmp_im,
                &self.eff_drive,
                &self.mu_vec,
                &self.omega,
                gamma_inh,
                inh_sat,
                theta_lit,
                k_lit,
                &mut self.lit_p,
                &mut self.k2_re,
                &mut self.k2_im,
            );
            for i in 0..m {
                self.tmp_re[i] = self.z_re[i] + half_dt * self.k2_re[i];
                self.tmp_im[i] = self.z_im[i] + half_dt * self.k2_im[i];
            }
            Self::rhs_c0(
                m,
                &self.tmp_re,
                &self.tmp_im,
                &self.eff_drive,
                &self.mu_vec,
                &self.omega,
                gamma_inh,
                inh_sat,
                theta_lit,
                k_lit,
                &mut self.lit_p,
                &mut self.k3_re,
                &mut self.k3_im,
            );
            for i in 0..m {
                self.tmp_re[i] = self.z_re[i] + dt * self.k3_re[i];
                self.tmp_im[i] = self.z_im[i] + dt * self.k3_im[i];
            }
            Self::rhs_c0(
                m,
                &self.tmp_re,
                &self.tmp_im,
                &self.eff_drive,
                &self.mu_vec,
                &self.omega,
                gamma_inh,
                inh_sat,
                theta_lit,
                k_lit,
                &mut self.lit_p,
                &mut self.k4_re,
                &mut self.k4_im,
            );
            for i in 0..m {
                self.z_re[i] += sixth_dt
                    * (self.k1_re[i] + 2.0 * self.k2_re[i] + 2.0 * self.k3_re[i] + self.k4_re[i]);
                self.z_im[i] += sixth_dt
                    * (self.k1_im[i] + 2.0 * self.k2_im[i] + 2.0 * self.k3_im[i] + self.k4_im[i]);
            }
        }
        for i in 0..m {
            self.power_out[i] = self.z_re[i] * self.z_re[i] + self.z_im[i] * self.z_im[i];
        }
    }

    /// Strict `I_outer ⊕ Q_in` token transition (`RETENTION` #6).
    ///
    /// - When `commit_broadcast == 0.0` (neutral/filler token) and `wire` is `diag(I_{d_outer}, Q_in)`:
    ///   - `z_ctx[0..d_outer]` experiences EXACT `0.0` drift (acted on by `I_{d_outer}` with `0.0` blend),
    ///   - `I_outer` commit slots `0..m_outer` experience EXACT `0.0` drift,
    ///   - `z_ctx[d_outer..dim]` rotates via `Q_in` and blends the filler drive, and fast slots `m_outer..m_total` update.
    /// - When `commit_broadcast > 0.0`:
    ///   - Commits `(key_vec, val_vec)` into `I_outer` commit slots `0..m_outer` and updates `z_ctx[0..d_outer]`.
    pub fn step_context_token(
        &mut self,
        key_vec: &[f64],
        val_vec: &[f64],
        commit_broadcast: f64,
        wire: &GaugeWire,
        wire_op_id: usize,
        write_fast_on_filler: bool,
    ) {
        let d = self.cfg.dim;
        let d_out = self.cfg.d_outer;
        debug_assert_eq!(key_vec.len(), d);
        debug_assert_eq!(val_vec.len(), d);

        // Apply gauge operator R_bg = diag(I_{d_outer}, Q_in) to z_ctx (zero alloc!)
        wire.apply_op(wire_op_id, &self.z_ctx, &mut self.ctx_scratch);

        // Inner subspace always evolves with token energy
        for j in d_out..d {
            self.z_ctx[j] = 0.85 * self.ctx_scratch[j] + 0.15 * key_vec[j];
        }

        if commit_broadcast > 0.0 {
            let alpha = if commit_broadcast > 1.0 {
                1.0
            } else {
                commit_broadcast
            };
            for j in 0..d_out {
                self.z_ctx[j] = (1.0 - alpha) * self.ctx_scratch[j] + alpha * val_vec[j];
            }
            let slot = self.outer_cursor % self.cfg.m_outer;
            self.write_slot(slot, key_vec, val_vec);
            self.outer_cursor += 1;
        } else {
            // Exact 0.0 drift on I_outer: ctx_scratch[0..d_outer] == z_ctx[0..d_outer] identically,
            // and we explicitly do NOT touch self.z_ctx[0..d_outer] or slots 0..m_outer.
            if write_fast_on_filler && self.cfg.m_fast > 0 {
                let slot = self.cfg.m_outer + (self.fast_cursor % self.cfg.m_fast);
                self.write_slot(slot, key_vec, val_vec);
                self.fast_cursor += 1;
            }
        }
    }

    /// Borrow last raw squared-cosine drives (for `DampedSafeBgHbar` homeostat update).
    pub fn last_drives(&self) -> &[f64] {
        &self.drives
    }

    /// Compute non-lit background mean drive and lit match drive without discrete index selection.
    pub fn compute_bg_and_lit_drives(&self) -> (f64, f64, usize) {
        let m = self.m_total;
        let th = self.cfg.theta_lit;
        let mut bg_sum = 0.0;
        let mut bg_cnt = 0usize;
        let mut lit_weighted_drive = 0.0;
        let mut lit_power_sum = 0.0;
        let mut n_lit = 0usize;

        for i in 0..m {
            if self.in_use[i] > 0.5 {
                let p = self.power_out[i];
                let d_raw = self.drives[i] + self.h_bar;
                if p >= th {
                    lit_weighted_drive += p * d_raw;
                    lit_power_sum += p;
                    n_lit += 1;
                } else {
                    bg_sum += d_raw;
                    bg_cnt += 1;
                }
            }
        }
        let bg_mean = if bg_cnt > 0 {
            bg_sum / (bg_cnt as f64)
        } else {
            self.h_bar
        };
        let lit_mean = if lit_power_sum > 1e-12 {
            lit_weighted_drive / lit_power_sum
        } else {
            0.0
        };
        (bg_mean, lit_mean, n_lit)
    }

    /// Check all oscillator states and banks for finite values (no NaN/Inf).
    pub fn is_finite_and_bounded(&self, amp_bound: f64) -> bool {
        let bound_sq = amp_bound * amp_bound;
        for i in 0..self.m_total {
            let re = self.z_re[i];
            let im = self.z_im[i];
            if !re.is_finite() || !im.is_finite() || (re * re + im * im) > bound_sq {
                return false;
            }
        }
        self.h_bar.is_finite() && self.z_ctx.iter().all(|v| v.is_finite())
    }
}

#[cfg(test)]
mod tests {
    use super::*;
    use crate::cosine_sim;

    #[test]
    fn test_hollow_c0_n1_survival_and_n64_winner_take_all() {
        let cfg = CoreConfig::default();
        let mut core = LivingMindCore::new(cfg.clone(), 44901);
        let mut rng = DeterministicRng::from_seed(44901);

        // n_act = 1: hollow lateral inhibition must equal 0 -> single slot survives cleanly!
        let k0 = rng.unit_vec(64);
        let v0 = rng.unit_vec(64);
        core.write_slot(0, &k0, &v0);
        let y0 = core.recall_tick(&k0).to_vec();
        assert!(core.power_out[0] > 1.0, "n=1 single slot failed to light: {}", core.power_out[0]);
        assert!(cosine_sim(&y0, &v0) > 0.999, "n=1 recall cosine too low");

        // Fill all 64 slots and verify winner-take-all recall on noisy query (zero index selection!)
        let mut keys = vec![k0];
        let mut vals = vec![v0];
        for s in 1..64 {
            let ks = rng.unit_vec(64);
            let vs = rng.unit_vec(64);
            core.write_slot(s, &ks, &vs);
            keys.push(ks);
            vals.push(vs);
        }
        let mut hits = 0usize;
        for s in 0..64 {
            let q = rng.noisy_unit_query(&keys[s], 0.45);
            let y = core.recall_tick(&q);
            if cosine_sim(y, &vals[s]) > 0.90 {
                hits += 1;
            }
        }
        assert!(hits >= 62, "expected >= 62/64 clean noisy recalls, got {hits}/64");
    }

    #[test]
    fn test_i_outer_exact_zero_filler_drift() {
        let cfg = CoreConfig::default();
        let mut core = LivingMindCore::new(cfg.clone(), 44902);
        let wire = GaugeWire::new(64, 16, 44902);
        let mut rng = DeterministicRng::from_seed(999);

        // Commit 16 outer items
        for _ in 0..16 {
            let k = rng.unit_vec(64);
            let v = rng.unit_vec(64);
            core.step_context_token(&k, &v, 1.0, &wire, 0, false);
        }

        let outer_ctx_snap = core.z_ctx[0..16].to_vec();
        let outer_keys_snap = core.keys[0..(16 * 64)].to_vec();
        let outer_vals_snap = core.vals[0..(16 * 64)].to_vec();

        // Stream 200 neutral/filler tokens (commit_broadcast = 0.0)
        for step in 0..200 {
            let fk = rng.unit_vec(64);
            let fv = rng.unit_vec(64);
            core.step_context_token(&fk, &fv, 0.0, &wire, step % 4, true);
        }

        let mut max_drift = 0.0_f64;
        for j in 0..16 {
            let d = (core.z_ctx[j] - outer_ctx_snap[j]).abs();
            if d > max_drift {
                max_drift = d;
            }
        }
        for j in 0..(16 * 64) {
            let dk = (core.keys[j] - outer_keys_snap[j]).abs();
            let dv = (core.vals[j] - outer_vals_snap[j]).abs();
            if dk > max_drift {
                max_drift = dk;
            }
            if dv > max_drift {
                max_drift = dv;
            }
        }
        assert_eq!(max_drift, 0.0, "I_outer drift under filler stream must be exact 0.0");
    }

    #[test]
    fn test_resting_gap_decays_to_floor() {
        let cfg = CoreConfig::default();
        let mut core = LivingMindCore::new(cfg.clone(), 44903);
        for i in 0..core.m_total {
            core.z_re[i] = 1.5;
            core.z_im[i] = 0.5;
        }
        core.resting_gap_ode(40, 0.05);
        for i in 0..core.m_total {
            assert!(
                core.power_out[i] < 0.05,
                "resting gap failed to decay slot {i}: {}",
                core.power_out[i]
            );
        }
    }
}

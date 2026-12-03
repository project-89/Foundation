//! Mechanism 3 (`LEARNING` #3 + `MOUTH` #8 + `HOMEOSTAT` #13):
//! - Centered Two-Phase `C1` Equilibrium Propagation `(stat(+beta) - stat(-beta)) / (2 * beta)`
//!   with hard Global Invariant #2 scheduler enforcement (`Err(SchedulerViolation)` if either
//!   `C2` directional overlay or `C4` homeostat is active during `C1`!),
//! - Wave 23 Theorem 1 Local Per-Row Gershgorin Spectral Saturation Cap (`rho(W) <= max_i ||W_i||_1 <= g_max`),
//! - Wave 18 `DampedSafeBgHbar` smooth `C^1` Michaelis-Menten background crowding homeostat
//!   (`EquivarianceBlindSpotAndHomeostaticTailStability.lean` `smoothDampedBgHbarStep`).

use crate::DeterministicRng;

/// Live scheduler flags enforcing Global Invariant #2 (Wave 22 Thm 2 & `EngineRuntimeBridge.lean`).
#[derive(Clone, Copy, Debug, PartialEq, Eq)]
pub struct SchedulerFlags {
    pub c2_directional_overlay_active: bool,
    pub c4_homeostat_active: bool,
}

impl SchedulerFlags {
    /// Legal `C1` EP learning window: both `C2` directional overlay and `C4` homeostat hard-off.
    pub const fn c1_legal() -> Self {
        Self {
            c2_directional_overlay_active: false,
            c4_homeostat_active: false,
        }
    }
}

/// Hard error returned if `C1` EP is invoked while `C2` or `C4` is active.
#[derive(Clone, Copy, Debug, PartialEq, Eq)]
pub enum SchedulerViolation {
    DirectionalOverlayActive,
    HomeostatActive,
    BothActive,
}

impl std::fmt::Display for SchedulerViolation {
    fn fmt(&self, f: &mut std::fmt::Formatter<'_>) -> std::fmt::Result {
        match self {
            Self::DirectionalOverlayActive => {
                write!(f, "Global Invariant #2 violation: C2 directional overlay active during C1 EP")
            }
            Self::HomeostatActive => {
                write!(f, "Global Invariant #2 violation: C4 homeostat active during C1 EP")
            }
            Self::BothActive => {
                write!(f, "Global Invariant #2 violation: both C2 overlay and C4 homeostat active during C1 EP")
            }
        }
    }
}

impl std::error::Error for SchedulerViolation {}

/// Verify hard-off scheduler invariant before any `C1` EP phase.
pub fn enforce_c1_scheduler_hard_off(flags: SchedulerFlags) -> Result<(), SchedulerViolation> {
    match (flags.c2_directional_overlay_active, flags.c4_homeostat_active) {
        (false, false) => Ok(()),
        (true, false) => Err(SchedulerViolation::DirectionalOverlayActive),
        (false, true) => Err(SchedulerViolation::HomeostatActive),
        (true, true) => Err(SchedulerViolation::BothActive),
    }
}

/// Wave 23 Theorem 1: pure-physics **local per-row Gershgorin spectral saturation**.
///
/// 1. Symmetrizes `W` and zeroes its diagonal (`hollow`).
/// 2. Computes each oscillator's local incoming L1 weight sum `r_i = sum_j |W_{ij}|`.
/// 3. Computes local scale `s_i = min(1, g_max / r_i)`.
/// 4. Scales each reciprocal bond `(i, j)` by `min(s_i, s_j)`.
///
/// Guarantees exact symmetry and spectral bound `rho(W) <= max_i r_i <= g_max` with zero eigendecomposition.
pub fn enforce_local_gershgorin_cap(w: &mut [f64], n: usize, g_max: f64) -> f64 {
    assert_eq!(w.len(), n * n);
    assert!(g_max > 0.0, "g_max must be positive");
    // Step 1: exact symmetry + hollow diagonal
    for i in 0..n {
        w[i * n + i] = 0.0;
        for j in (i + 1)..n {
            let avg = 0.5 * (w[i * n + j] + w[j * n + i]);
            w[i * n + j] = avg;
            w[j * n + i] = avg;
        }
    }
    // Step 2: per-row L1 norms & local scales
    let mut scales = vec![1.0; n];
    for i in 0..n {
        let mut row_l1 = 0.0;
        let row_off = i * n;
        for j in 0..n {
            row_l1 += w[row_off + j].abs();
        }
        if row_l1 > g_max {
            scales[i] = g_max / row_l1;
        }
    }
    // Step 3: reciprocal symmetric min(s_i, s_j) scaling
    let mut max_row_l1 = 0.0_f64;
    for i in 0..n {
        let row_off = i * n;
        let si = scales[i];
        let mut r_after = 0.0;
        for j in 0..n {
            let factor = if si < scales[j] { si } else { scales[j] };
            w[row_off + j] *= factor;
            r_after += w[row_off + j].abs();
        }
        if r_after > max_row_l1 {
            max_row_l1 = r_after;
        }
    }
    max_row_l1
}

/// Wave 18 `DampedSafeBgHbar` (`HOMEOSTAT` #13 — `EquivarianceBlindSpotAndHomeostaticTailStability.lean`).
///
/// Smooth `C^1` Michaelis-Menten headroom-damped update over non-lit background registers
/// (`bg_mask = in_use & !lit`), strictly satisfying `h_bar <= min(h_bar_max, h_match_ema - delta_safe)`.
#[derive(Clone, Debug)]
pub struct DampedSafeBgHbar {
    pub h_bar: f64,
    pub h_match_ema: f64,
    pub alpha_bg: f64,
    pub alpha_match: f64,
    pub delta_safe: f64,
    pub h_bar_min: f64,
    pub h_bar_max: f64,
}

impl Default for DampedSafeBgHbar {
    fn default() -> Self {
        Self {
            h_bar: 0.15,
            h_match_ema: 0.85,
            alpha_bg: 0.12,
            alpha_match: 0.10,
            delta_safe: 0.25,
            h_bar_min: 0.05,
            h_bar_max: 0.55,
        }
    }
}

impl DampedSafeBgHbar {
    /// Current safe ceiling `h_cap = max(h_bar_min, min(h_bar_max, h_match_ema - delta_safe))`.
    #[inline]
    pub fn safe_cap(&self) -> f64 {
        let raw_cap = self.h_bar_max.min(self.h_match_ema - self.delta_safe);
        raw_cap.max(self.h_bar_min)
    }

    /// Exact Lean `smoothDampedBgHbarStep` scalar formula (`C^1` smooth in `bg`).
    #[inline]
    pub fn smooth_step_formula(h_bar: f64, alpha: f64, bg: f64, h_cap: f64) -> f64 {
        let headroom = (h_cap - h_bar).max(0.0);
        let up = (bg - h_bar).max(0.0);
        let down = (h_bar - bg).max(0.0);
        let up_term = if headroom > 0.0 {
            alpha * headroom * up / (headroom + up)
        } else {
            0.0
        };
        h_bar + up_term - alpha * down
    }

    /// Update `h_bar` from raw slot drives, occupancy mask, and lit mask (`bg_mask = in_use & !lit`).
    pub fn update_from_masks(
        &mut self,
        drives_raw: &[f64],
        in_use: &[bool],
        lit: &[bool],
    ) -> f64 {
        debug_assert_eq!(drives_raw.len(), in_use.len());
        debug_assert_eq!(drives_raw.len(), lit.len());

        let mut bg_sum = 0.0;
        let mut bg_cnt = 0usize;
        let mut lit_sum = 0.0;
        let mut lit_cnt = 0usize;

        for i in 0..drives_raw.len() {
            if in_use[i] {
                if lit[i] {
                    lit_sum += drives_raw[i];
                    lit_cnt += 1;
                } else {
                    bg_sum += drives_raw[i];
                    bg_cnt += 1;
                }
            }
        }

        if lit_cnt > 0 {
            let h_match = lit_sum / (lit_cnt as f64);
            self.h_match_ema =
                (1.0 - self.alpha_match) * self.h_match_ema + self.alpha_match * h_match;
        }
        let h_cap = self.safe_cap();
        if bg_cnt > 0 {
            let h_bg = bg_sum / (bg_cnt as f64);
            let next = Self::smooth_step_formula(self.h_bar, self.alpha_bg, h_bg, h_cap);
            self.h_bar = next.clamp(self.h_bar_min, h_cap);
        } else if self.h_bar > h_cap {
            self.h_bar = h_cap;
        }
        self.h_bar
    }
}

/// Configuration for the reciprocal `C0/C1` Equilibrium Propagation ear-body-mouth network.
#[derive(Clone, Debug)]
pub struct EpConfig {
    pub in_dim: usize,
    pub hid_dim: usize,
    pub out_dim: usize,
    pub alpha_h: f64,
    pub lambda4_h: f64,
    pub alpha_y: f64,
    pub lambda4_y: f64,
    pub g_mouth: f64,
    pub dt: f64,
    pub n_settle_steps: usize,
    pub beta: f64,
    pub gershgorin_max: f64,
}

impl Default for EpConfig {
    fn default() -> Self {
        Self {
            in_dim: 16,
            hid_dim: 24,
            out_dim: 8,
            alpha_h: 1.35,
            lambda4_h: 0.35,
            alpha_y: 1.25,
            lambda4_y: 0.30,
            g_mouth: 0.45,
            dt: 0.06,
            n_settle_steps: 60,
            beta: 0.25,
            gershgorin_max: 0.82,
        }
    }
}

/// Centered `C1` EP gradient bundle returned by `compute_centered_ep_gradients`.
#[derive(Clone, Debug)]
pub struct EpGradients {
    pub g_k: Vec<f64>,
    pub g_w: Vec<f64>,
    pub g_j: Vec<f64>,
    pub g_bh: Vec<f64>,
    pub g_by: Vec<f64>,
    pub h_free: Vec<f64>,
    pub y_free: Vec<f64>,
    pub h_pos: Vec<f64>,
    pub y_pos: Vec<f64>,
    pub h_neg: Vec<f64>,
    pub y_neg: Vec<f64>,
    pub max_residual: f64,
}

/// Reciprocal Coupled-Oscillator Energy Network supporting exact Centered `+/-beta` EP
/// and Wave 23 local Gershgorin spectral capping.
#[derive(Clone, Debug)]
pub struct ReciprocalEpNetwork {
    pub cfg: EpConfig,
    /// Symmetric hollow recurrent hidden coupling `K_fast` (`hid_dim x hid_dim`).
    pub k_fast: Vec<f64>,
    /// Ear input coupling `W_ear` (`hid_dim x in_dim`).
    pub w_ear: Vec<f64>,
    /// Reciprocal mouth coupling `J_mouth` (`out_dim x hid_dim`).
    pub j_mouth: Vec<f64>,
    pub b_h: Vec<f64>,
    pub b_y: Vec<f64>,
}

impl ReciprocalEpNetwork {
    pub fn new(cfg: EpConfig, seed: u64) -> Self {
        let mut rng = DeterministicRng::from_seed_pair(seed, 303);
        let h = cfg.hid_dim;
        let d_in = cfg.in_dim;
        let d_out = cfg.out_dim;

        let mut k_fast = vec![0.0; h * h];
        let k_scale = 0.14 / (h as f64).sqrt();
        for i in 0..h {
            for j in (i + 1)..h {
                let val = rng.standard_normal() * k_scale;
                k_fast[i * h + j] = val;
                k_fast[j * h + i] = val;
            }
        }
        enforce_local_gershgorin_cap(&mut k_fast, h, cfg.gershgorin_max);

        let w_scale = 0.45 / (d_in as f64).sqrt();
        let w_ear = (0..(h * d_in))
            .map(|_| rng.standard_normal() * w_scale)
            .collect();
        let j_scale = 0.25 / (h as f64).sqrt();
        let j_mouth = (0..(d_out * h))
            .map(|_| rng.standard_normal() * j_scale)
            .collect();

        Self {
            cfg,
            k_fast,
            w_ear,
            j_mouth,
            b_h: vec![0.0; h],
            b_y: vec![0.0; d_out],
        }
    }

    pub fn resident_bytes(&self) -> usize {
        let f64_sz = std::mem::size_of::<f64>();
        std::mem::size_of::<Self>()
            + (self.k_fast.capacity()
                + self.w_ear.capacity()
                + self.j_mouth.capacity()
                + self.b_h.capacity()
                + self.b_y.capacity())
                * f64_sz
    }

    /// Reciprocal scalar energy `E(h, y; x) + (beta / 2) ||y - y_tgt||^2`.
    pub fn total_energy(&self, h: &[f64], y: &[f64], x: &[f64], y_tgt: Option<&[f64]>, beta: f64) -> f64 {
        let hd = self.cfg.hid_dim;
        let id = self.cfg.in_dim;
        let od = self.cfg.out_dim;

        let mut e = 0.0;
        for i in 0..hd {
            let hi = h[i];
            e += 0.5 * self.cfg.alpha_h * hi * hi + 0.25 * self.cfg.lambda4_h * hi * hi * hi * hi;
            e -= self.b_h[i] * hi;
            let mut k_dot = 0.0;
            for j in 0..hd {
                k_dot += self.k_fast[i * hd + j] * h[j];
            }
            e -= 0.5 * hi * k_dot;
            let mut wx = 0.0;
            for j in 0..id {
                wx += self.w_ear[i * id + j] * x[j];
            }
            e -= hi * wx;
        }
        for o in 0..od {
            let yo = y[o];
            e += 0.5 * self.cfg.alpha_y * yo * yo + 0.25 * self.cfg.lambda4_y * yo * yo * yo * yo;
            e -= self.b_y[o] * yo;
            let mut jh = 0.0;
            for i in 0..hd {
                jh += self.j_mouth[o * hd + i] * h[i];
            }
            e -= self.cfg.g_mouth * yo * jh;
        }
        if let Some(yt) = y_tgt {
            if beta != 0.0 {
                let mut mse = 0.0;
                for o in 0..od {
                    let diff = y[o] - yt[o];
                    mse += diff * diff;
                }
                e += 0.5 * beta * mse;
            }
        }
        e
    }

    /// Deterministic Euler gradient-flow settle of `(h, y)` to a stationary point of `E + beta * L`.
    pub fn settle(
        &self,
        x: &[f64],
        y_tgt: Option<&[f64]>,
        beta: f64,
        n_steps: usize,
        h_init: Option<&[f64]>,
        y_init: Option<&[f64]>,
    ) -> (Vec<f64>, Vec<f64>, f64) {
        let hd = self.cfg.hid_dim;
        let id = self.cfg.in_dim;
        let od = self.cfg.out_dim;
        let dt = self.cfg.dt;
        let ah = self.cfg.alpha_h;
        let l4h = self.cfg.lambda4_h;
        let ay = self.cfg.alpha_y;
        let l4y = self.cfg.lambda4_y;
        let gm = self.cfg.g_mouth;

        let mut h = match h_init {
            Some(hi) => hi.to_vec(),
            None => vec![0.0; hd],
        };
        let mut y = match y_init {
            Some(yi) => yi.to_vec(),
            None => vec![0.0; od],
        };

        let mut ear_drive = vec![0.0; hd];
        for i in 0..hd {
            let mut acc = self.b_h[i];
            let row = &self.w_ear[i * id..(i + 1) * id];
            for j in 0..id {
                acc += row[j] * x[j];
            }
            ear_drive[i] = acc;
        }

        let mut dh = vec![0.0; hd];
        let mut dy = vec![0.0; od];

        for _ in 0..n_steps {
            self.eval_grad_flow(&h, &y, &ear_drive, y_tgt, beta, ah, l4h, ay, l4y, gm, &mut dh, &mut dy);
            for i in 0..hd {
                h[i] = (h[i] + dt * dh[i]).clamp(-8.0, 8.0);
            }
            for o in 0..od {
                y[o] = (y[o] + dt * dy[o]).clamp(-8.0, 8.0);
            }
        }
        self.eval_grad_flow(&h, &y, &ear_drive, y_tgt, beta, ah, l4h, ay, l4y, gm, &mut dh, &mut dy);
        let res_sq: f64 = dh.iter().map(|v| v * v).sum::<f64>() + dy.iter().map(|v| v * v).sum::<f64>();
        (h, y, res_sq.sqrt())
    }

    #[inline]
    #[allow(clippy::too_many_arguments)]
    fn eval_grad_flow(
        &self,
        h: &[f64],
        y: &[f64],
        ear_drive: &[f64],
        y_tgt: Option<&[f64]>,
        beta: f64,
        ah: f64,
        l4h: f64,
        ay: f64,
        l4y: f64,
        gm: f64,
        dh: &mut [f64],
        dy: &mut [f64],
    ) {
        let hd = self.cfg.hid_dim;
        let od = self.cfg.out_dim;

        for i in 0..hd {
            let hi = h[i];
            let mut kh = 0.0;
            let krow = &self.k_fast[i * hd..(i + 1) * hd];
            for j in 0..hd {
                kh += krow[j] * h[j];
            }
            let mut jty = 0.0;
            for o in 0..od {
                jty += self.j_mouth[o * hd + i] * y[o];
            }
            dh[i] = -ah * hi - l4h * hi * hi * hi + kh + ear_drive[i] + gm * jty;
        }
        for o in 0..od {
            let yo = y[o];
            let mut jh = 0.0;
            let jrow = &self.j_mouth[o * hd..(o + 1) * hd];
            for i in 0..hd {
                jh += jrow[i] * h[i];
            }
            let mut val = -ay * yo - l4y * yo * yo * yo + gm * jh + self.b_y[o];
            if let Some(yt) = y_tgt {
                if beta != 0.0 {
                    val -= beta * (yo - yt[o]);
                }
            }
            dy[o] = val;
        }
    }

    /// Exact Centered Two-Phase `C1` EP Contrast `(stat(+beta) - stat(-beta)) / (2 * beta)`.
    ///
    /// **Hard Global Invariant #2 check:** rejects immediately with `Err(SchedulerViolation)`
    /// if `flags.c2_directional_overlay_active || flags.c4_homeostat_active`.
    pub fn compute_centered_ep_gradients(
        &self,
        x: &[f64],
        y_tgt: &[f64],
        flags: SchedulerFlags,
        beta_override: Option<f64>,
        n_steps_override: Option<usize>,
    ) -> Result<EpGradients, SchedulerViolation> {
        enforce_c1_scheduler_hard_off(flags)?;

        let beta = beta_override.unwrap_or(self.cfg.beta);
        assert!(beta > 0.0, "EP beta must be strictly positive");
        let steps = n_steps_override.unwrap_or(self.cfg.n_settle_steps);
        let hd = self.cfg.hid_dim;
        let id = self.cfg.in_dim;
        let od = self.cfg.out_dim;
        let gm = self.cfg.g_mouth;

        let (h_free, y_free, r0) = self.settle(x, None, 0.0, steps, None, None);
        let (h_pos, y_pos, rp) = self.settle(x, Some(y_tgt), beta, steps, Some(&h_free), Some(&y_free));
        let (h_neg, y_neg, rm) = self.settle(x, Some(y_tgt), -beta, steps, Some(&h_free), Some(&y_free));

        let inv_2b = 1.0 / (2.0 * beta);

        let mut g_k = vec![0.0; hd * hd];
        for i in 0..hd {
            for j in 0..hd {
                if i != j {
                    let dhh = h_pos[i] * h_pos[j] - h_neg[i] * h_neg[j];
                    g_k[i * hd + j] = -0.5 * inv_2b * dhh;
                }
            }
        }
        let mut g_w = vec![0.0; hd * id];
        for i in 0..hd {
            let dh_i = h_pos[i] - h_neg[i];
            for j in 0..id {
                g_w[i * id + j] = -inv_2b * dh_i * x[j];
            }
        }
        let mut g_j = vec![0.0; od * hd];
        for o in 0..od {
            for i in 0..hd {
                let dyh = y_pos[o] * h_pos[i] - y_neg[o] * h_neg[i];
                g_j[o * hd + i] = -(gm * inv_2b) * dyh;
            }
        }
        let g_bh: Vec<f64> = (0..hd).map(|i| -inv_2b * (h_pos[i] - h_neg[i])).collect();
        let g_by: Vec<f64> = (0..od).map(|o| -inv_2b * (y_pos[o] - y_neg[o])).collect();

        let max_residual = r0.max(rp).max(rm);
        Ok(EpGradients {
            g_k,
            g_w,
            g_j,
            g_bh,
            g_by,
            h_free,
            y_free,
            h_pos,
            y_pos,
            h_neg,
            y_neg,
            max_residual,
        })
    }

    /// Apply centered EP gradient step with uniform isotropic weight decay and
    /// Wave 23 local per-row Gershgorin cap on `K_fast`.
    /// Rejects with `Err(SchedulerViolation)` if `C2` or `C4` is active.
    pub fn apply_c1_step(
        &mut self,
        grads: &EpGradients,
        eta: f64,
        weight_decay: f64,
        flags: SchedulerFlags,
    ) -> Result<f64, SchedulerViolation> {
        enforce_c1_scheduler_hard_off(flags)?;
        let decay = (1.0 - eta * weight_decay).max(0.0);
        for i in 0..self.k_fast.len() {
            self.k_fast[i] = decay * self.k_fast[i] - eta * grads.g_k[i];
        }
        let max_row_l1 = enforce_local_gershgorin_cap(
            &mut self.k_fast,
            self.cfg.hid_dim,
            self.cfg.gershgorin_max,
        );
        for i in 0..self.w_ear.len() {
            self.w_ear[i] = decay * self.w_ear[i] - eta * grads.g_w[i];
        }
        for i in 0..self.j_mouth.len() {
            self.j_mouth[i] = decay * self.j_mouth[i] - eta * grads.g_j[i];
        }
        for i in 0..self.b_h.len() {
            self.b_h[i] = decay * self.b_h[i] - eta * grads.g_bh[i];
        }
        for i in 0..self.b_y.len() {
            self.b_y[i] = decay * self.b_y[i] - eta * grads.g_by[i];
        }
        Ok(max_row_l1)
    }
}

#[cfg(test)]
mod tests {
    use super::*;
    use crate::cosine_sim;

    #[test]
    fn test_scheduler_hard_off_enforcement() {
        let net = ReciprocalEpNetwork::new(EpConfig::default(), 44901);
        let x = vec![0.3; 16];
        let y_tgt = vec![0.5; 8];

        assert_eq!(
            net.compute_centered_ep_gradients(
                &x,
                &y_tgt,
                SchedulerFlags {
                    c2_directional_overlay_active: true,
                    c4_homeostat_active: false,
                },
                None,
                None,
            )
            .unwrap_err(),
            SchedulerViolation::DirectionalOverlayActive
        );
        assert_eq!(
            net.compute_centered_ep_gradients(
                &x,
                &y_tgt,
                SchedulerFlags {
                    c2_directional_overlay_active: false,
                    c4_homeostat_active: true,
                },
                None,
                None,
            )
            .unwrap_err(),
            SchedulerViolation::HomeostatActive
        );
        assert_eq!(
            net.compute_centered_ep_gradients(
                &x,
                &y_tgt,
                SchedulerFlags {
                    c2_directional_overlay_active: true,
                    c4_homeostat_active: true,
                },
                None,
                None,
            )
            .unwrap_err(),
            SchedulerViolation::BothActive
        );
        assert!(net
            .compute_centered_ep_gradients(&x, &y_tgt, SchedulerFlags::c1_legal(), None, None)
            .is_ok());
    }

    #[test]
    fn test_centered_ep_matches_finite_difference_gradient() {
        let mut cfg = EpConfig::default();
        cfg.in_dim = 6;
        cfg.hid_dim = 8;
        cfg.out_dim = 4;
        cfg.n_settle_steps = 220;
        cfg.beta = 0.05;
        let mut net = ReciprocalEpNetwork::new(cfg.clone(), 44905);
        let mut rng = DeterministicRng::from_seed(555);
        let x: Vec<f64> = (0..6).map(|_| rng.standard_normal()).collect();
        let y_tgt: Vec<f64> = (0..4).map(|_| rng.standard_normal()).collect();

        let ep = net
            .compute_centered_ep_gradients(&x, &y_tgt, SchedulerFlags::c1_legal(), Some(0.05), Some(220))
            .unwrap();

        let loss_at = |n: &ReciprocalEpNetwork| -> f64 {
            let (_, y0, _) = n.settle(&x, None, 0.0, 220, None, None);
            let mut s = 0.0;
            for o in 0..4 {
                let d = y0[o] - y_tgt[o];
                s += 0.5 * d * d;
            }
            s
        };

        let eps = 1e-5;
        let mut fd_w = vec![0.0; net.w_ear.len()];
        for idx in 0..net.w_ear.len() {
            let orig = net.w_ear[idx];
            net.w_ear[idx] = orig + eps;
            let lp = loss_at(&net);
            net.w_ear[idx] = orig - eps;
            let lm = loss_at(&net);
            net.w_ear[idx] = orig;
            fd_w[idx] = (lp - lm) / (2.0 * eps);
        }
        let cos_w = cosine_sim(&ep.g_w, &fd_w);
        assert!(cos_w > 0.9999, "EP vs FD W_ear cosine too low: {cos_w}");

        let mut fd_j = vec![0.0; net.j_mouth.len()];
        for idx in 0..net.j_mouth.len() {
            let orig = net.j_mouth[idx];
            net.j_mouth[idx] = orig + eps;
            let lp = loss_at(&net);
            net.j_mouth[idx] = orig - eps;
            let lm = loss_at(&net);
            net.j_mouth[idx] = orig;
            fd_j[idx] = (lp - lm) / (2.0 * eps);
        }
        let cos_j = cosine_sim(&ep.g_j, &fd_j);
        assert!(cos_j > 0.9999, "EP vs FD J_mouth cosine too low: {cos_j}");
    }

    #[test]
    fn test_local_gershgorin_cap_enforces_symmetry_and_row_l1() {
        let mut rng = DeterministicRng::from_seed(888);
        let n = 16;
        let mut w: Vec<f64> = (0..(n * n)).map(|_| 3.5 * rng.standard_normal()).collect();
        let max_l1 = enforce_local_gershgorin_cap(&mut w, n, 0.82);
        assert!(max_l1 <= 0.82 + 1e-12, "row L1 exceeded g_max: {max_l1}");
        for i in 0..n {
            assert_eq!(w[i * n + i], 0.0, "diagonal must be 0");
            for j in 0..n {
                assert!(
                    (w[i * n + j] - w[j * n + i]).abs() < 1e-14,
                    "symmetry broken at ({i},{j})"
                );
            }
        }
    }

    #[test]
    fn test_damped_safe_bg_hbar_never_exceeds_safe_ceiling() {
        let mut hom = DampedSafeBgHbar::default();
        // Extreme adversarial background crowding stream (bg = 5.0 >> h_match = 0.85)
        let drives = vec![0.85, 5.0, 5.0, 5.0, 5.0, 5.0];
        let in_use = vec![true; 6];
        let lit = vec![true, false, false, false, false, false];
        for _ in 0..500 {
            let hb = hom.update_from_masks(&drives, &in_use, &lit);
            let cap = hom.h_bar_max.min(hom.h_match_ema - hom.delta_safe);
            assert!(
                hb <= cap + 1e-12,
                "DampedSafeBgHbar violated safe ceiling: {hb} > {cap}"
            );
        }
    }
}

//! Mechanism 2 (`WIRE` #9): Isometric Non-Abelian `SO(D)` Gauge Wire.
//!
//! Constructs exact proper orthogonal transformations `R in SO(D)` using:
//! - Composed Givens `2x2` plane rotations (`det = +1` by construction),
//! - Composed Householder reflections + parity bit (`O(D) -> SO(D)` ensuring `det = +1`),
//! - Block-diagonal `I_outer ⊕ Q_in` operators (`diag(I_{d_outer}, Q_in) in SO(D)`)
//!   preserving the `I_outer` subspace identically (`0.0` drift),
//! - Reversible cyclic depth push/pop `R_push` and `R_pop = R_push^T`.
//!
//! Zero external crates; zero heap allocation during `apply_vec`.

use crate::DeterministicRng;

/// An exact orthogonal operator `R in SO(D)` stored in row-major `dim x dim` format.
#[derive(Clone, Debug)]
pub struct SoOperator {
    pub dim: usize,
    pub data: Vec<f64>,
}

impl SoOperator {
    /// Identity matrix `I_dim`.
    pub fn identity(dim: usize) -> Self {
        let mut data = vec![0.0; dim * dim];
        for i in 0..dim {
            data[i * dim + i] = 1.0;
        }
        Self { dim, data }
    }

    /// Construct from dense row-major matrix data.
    pub fn from_raw(dim: usize, data: Vec<f64>) -> Self {
        assert_eq!(data.len(), dim * dim, "SoOperator dimension mismatch");
        Self { dim, data }
    }

    /// Apply left-multiplication by a Givens plane rotation in `(i, j)` by angle `theta`:
    /// `[c, -s; s, c]` acting on rows `(i, j)`.
    pub fn apply_givens_left(&mut self, i: usize, j: usize, theta: f64) {
        let d = self.dim;
        let c = theta.cos();
        let s = theta.sin();
        for col in 0..d {
            let ri = self.data[i * d + col];
            let rj = self.data[j * d + col];
            self.data[i * d + col] = c * ri - s * rj;
            self.data[j * d + col] = s * ri + c * rj;
        }
    }

    /// Apply left-multiplication by a Householder reflection `H_u = I - 2 u u^T`
    /// where `u` is a unit vector in `R^dim` (`det(H_u) = -1`).
    pub fn apply_householder_left(&mut self, u: &[f64]) {
        let d = self.dim;
        assert_eq!(u.len(), d);
        let mut norm_sq = 0.0;
        for &val in u {
            norm_sq += val * val;
        }
        if norm_sq <= 1e-24 {
            return;
        }
        let two_over_norm_sq = 2.0 / norm_sq;
        for col in 0..d {
            let mut dot = 0.0;
            for row in 0..d {
                dot += u[row] * self.data[row * d + col];
            }
            let scale = two_over_norm_sq * dot;
            for row in 0..d {
                self.data[row * d + col] -= scale * u[row];
            }
        }
    }

    /// Build a proper `SO(dim)` operator from Givens sweeps + Householder reflections
    /// with explicit parity enforcement (`O(D) -> SO(D)`).
    ///
    /// If `start_idx > 0`, leaves the prefix subspace `0..start_idx` as exact `I_{start_idx}`
    /// (`diag(I_{start_idx}, Q_in)`).
    pub fn from_givens_and_householder(
        dim: usize,
        start_idx: usize,
        givens_angles: &[(usize, usize, f64)],
        householder_vecs: &[Vec<f64>],
    ) -> Self {
        let mut op = Self::identity(dim);
        for &(i, j, theta) in givens_angles {
            assert!(i >= start_idx && j >= start_idx && i < dim && j < dim && i != j);
            op.apply_givens_left(i, j, theta);
        }
        let mut parity_odd = false;
        for u in householder_vecs {
            assert_eq!(u.len(), dim);
            // Enforce exact zero support on 0..start_idx so I_outer is untouched.
            let mut u_masked = u.clone();
            for item in u_masked.iter_mut().take(start_idx) {
                *item = 0.0;
            }
            let mut n2 = 0.0;
            for &val in &u_masked {
                n2 += val * val;
            }
            if n2 > 1e-24 {
                op.apply_householder_left(&u_masked);
                parity_odd = !parity_odd;
            }
        }
        // Parity bit enforcement: O(D) -> SO(D) with exact det = +1.
        if parity_odd {
            assert!(
                dim > start_idx,
                "Cannot enforce SO parity on zero-dimensional active subspace"
            );
            let mut flip = vec![0.0; dim];
            flip[dim - 1] = 1.0;
            op.apply_householder_left(&flip);
        }
        op
    }

    /// Construct a deterministic random `SO(dim)` operator (restricted to `start_idx..dim` if `start_idx > 0`)
    /// using composed Givens sweeps and Householder reflections + parity bit.
    pub fn random_so(dim: usize, start_idx: usize, rng: &mut DeterministicRng, n_sweeps: usize, n_householder: usize) -> Self {
        let sub_d = dim - start_idx;
        let mut givens = Vec::with_capacity(n_sweeps * sub_d);
        for _ in 0..n_sweeps {
            for a in 0..(sub_d.saturating_sub(1)) {
                let b = a + 1 + rng.next_usize(sub_d - 1 - a);
                let theta = rng.uniform(-std::f64::consts::PI, std::f64::consts::PI);
                givens.push((start_idx + a, start_idx + b, theta));
            }
        }
        let mut hvecs = Vec::with_capacity(n_householder);
        for _ in 0..n_householder {
            let mut u = vec![0.0; dim];
            for val in u.iter_mut().skip(start_idx) {
                *val = rng.standard_normal();
            }
            hvecs.push(u);
        }
        Self::from_givens_and_householder(dim, start_idx, &givens, &hvecs)
    }

    /// Reversible cyclic depth push operator `R_push in SO(dim)` acting on `d_outer..dim`:
    /// cyclic shift by 4 coordinates (even permutation of `4k` coords -> `det = +1`) composed with
    /// deterministic intra-block Givens rotations (`det = +1`). Its exact inverse is `transpose()`.
    pub fn cyclic_depth_push(dim: usize, d_outer: usize, twist_angle: f64) -> Self {
        let d_inner = dim - d_outer;
        assert!(d_inner >= 8 && d_inner % 4 == 0, "d_inner must be >= 8 multiple of 4");
        let mut data = vec![0.0; dim * dim];
        for i in 0..d_outer {
            data[i * dim + i] = 1.0;
        }
        // Cyclic shift of inner blocks by 4 coordinates: y[d_outer + (k+4)%d_inner] = x[d_outer + k].
        // This consists of 4 disjoint (d_inner/4)-cycles -> det = ((-1)^(d_inner/4 - 1))^4 = +1!
        for k in 0..d_inner {
            let src = d_outer + k;
            let dst = d_outer + ((k + 4) % d_inner);
            data[dst * dim + src] = 1.0;
        }
        let mut op = Self { dim, data };
        // Compose non-commuting pairwise Givens rotations across the inner subspace.
        let n_blocks = d_inner / 4;
        for b in 0..n_blocks {
            let base = d_outer + 4 * b;
            let a1 = twist_angle * (1.0 + 0.13 * (b as f64));
            let a2 = -0.67 * twist_angle * (1.0 + 0.07 * (b as f64));
            op.apply_givens_left(base, base + 1, a1);
            op.apply_givens_left(base + 2, base + 3, a2);
            op.apply_givens_left(base + 1, base + 2, 0.5 * a1);
        }
        op
    }

    /// Exact transpose `R^T` (which equals `R^{-1}` for `R in SO(dim)`).
    pub fn transpose(&self) -> Self {
        let d = self.dim;
        let mut data = vec![0.0; d * d];
        for i in 0..d {
            for j in 0..d {
                data[j * d + i] = self.data[i * d + j];
            }
        }
        Self { dim: d, data }
    }

    /// Matrix product `self * rhs`.
    pub fn matmul(&self, rhs: &Self) -> Self {
        let d = self.dim;
        assert_eq!(d, rhs.dim);
        let mut out = vec![0.0; d * d];
        for i in 0..d {
            let row_i = i * d;
            for k in 0..d {
                let a_ik = self.data[row_i + k];
                if a_ik != 0.0 {
                    let row_k = k * d;
                    for j in 0..d {
                        out[row_i + j] += a_ik * rhs.data[row_k + j];
                    }
                }
            }
        }
        Self { dim: d, data: out }
    }

    /// Zero-allocation matrix-vector product `out = R * x`.
    #[inline]
    pub fn apply_vec(&self, x: &[f64], out: &mut [f64]) {
        let d = self.dim;
        debug_assert_eq!(x.len(), d);
        debug_assert_eq!(out.len(), d);
        for i in 0..d {
            let row = &self.data[i * d..(i + 1) * d];
            let mut acc = 0.0;
            for j in 0..d {
                acc += row[j] * x[j];
            }
            out[i] = acc;
        }
    }

    /// Zero-allocation transpose matrix-vector product `out = R^T * x`.
    #[inline]
    pub fn apply_transpose_vec(&self, x: &[f64], out: &mut [f64]) {
        let d = self.dim;
        debug_assert_eq!(x.len(), d);
        debug_assert_eq!(out.len(), d);
        for item in out.iter_mut() {
            *item = 0.0;
        }
        for i in 0..d {
            let xi = x[i];
            let row = &self.data[i * d..(i + 1) * d];
            for j in 0..d {
                out[j] += row[j] * xi;
            }
        }
    }

    /// Frobenius orthogonality error `||R^T R - I||_F`.
    pub fn orthogonality_error(&self) -> f64 {
        let d = self.dim;
        let rt = self.transpose();
        let prod = rt.matmul(self);
        let mut sum_sq = 0.0;
        for i in 0..d {
            for j in 0..d {
                let target = if i == j { 1.0 } else { 0.0 };
                let diff = prod.data[i * d + j] - target;
                sum_sq += diff * diff;
            }
        }
        sum_sq.sqrt()
    }

    /// Exact determinant via Gaussian elimination with partial pivoting (verification utility).
    pub fn determinant(&self) -> f64 {
        let d = self.dim;
        let mut a = self.data.clone();
        let mut sign = 1.0;
        for k in 0..d {
            let mut pivot_row = k;
            let mut pivot_abs = a[k * d + k].abs();
            for r in (k + 1)..d {
                let val = a[r * d + k].abs();
                if val > pivot_abs {
                    pivot_abs = val;
                    pivot_row = r;
                }
            }
            if pivot_abs <= 1e-18 {
                return 0.0;
            }
            if pivot_row != k {
                for c in k..d {
                    a.swap(k * d + c, pivot_row * d + c);
                }
                sign = -sign;
            }
            let piv = a[k * d + k];
            for r in (k + 1)..d {
                let factor = a[r * d + k] / piv;
                a[r * d + k] = 0.0;
                for c in (k + 1)..d {
                    a[r * d + c] -= factor * a[k * d + c];
                }
            }
        }
        let mut det = sign;
        for i in 0..d {
            det *= a[i * d + i];
        }
        det
    }

    /// Noether norm conservation error `| ||R v||_2 - ||v||_2 |`.
    pub fn noether_norm_error(&self, v: &[f64]) -> f64 {
        let mut rv = vec![0.0; self.dim];
        self.apply_vec(v, &mut rv);
        let nv = v.iter().map(|&x| x * x).sum::<f64>().sqrt();
        let nrv = rv.iter().map(|&x| x * x).sum::<f64>().sqrt();
        (nrv - nv).abs()
    }

    /// Commutator Frobenius norm `||A B - B A||_F`.
    pub fn commutator_frobenius(a: &Self, b: &Self) -> f64 {
        let ab = a.matmul(b);
        let ba = b.matmul(a);
        let mut sum_sq = 0.0;
        for i in 0..ab.data.len() {
            let diff = ab.data[i] - ba.data[i];
            sum_sq += diff * diff;
        }
        sum_sq.sqrt()
    }
}

/// Isometric Non-Abelian `SO(64)` Gauge Wire (`I_outer ⊕ Q_in` + cyclic push/pop).
#[derive(Clone, Debug)]
pub struct GaugeWire {
    pub dim: usize,
    pub d_outer: usize,
    pub r_a: SoOperator,
    pub r_b: SoOperator,
    pub r_push: SoOperator,
    pub r_pop: SoOperator,
}

impl GaugeWire {
    pub fn new(dim: usize, d_outer: usize, seed: u64) -> Self {
        let mut rng_a = DeterministicRng::from_seed_pair(seed, 901);
        let mut rng_b = DeterministicRng::from_seed_pair(seed, 902);
        let r_a = SoOperator::random_so(dim, d_outer, &mut rng_a, 3, 5);
        let r_b = SoOperator::random_so(dim, d_outer, &mut rng_b, 3, 5);
        let r_push = SoOperator::cyclic_depth_push(dim, d_outer, 0.73);
        let r_pop = r_push.transpose();
        Self {
            dim,
            d_outer,
            r_a,
            r_b,
            r_push,
            r_pop,
        }
    }

    /// Exact resident memory footprint in bytes of all stored wire operators.
    pub fn resident_bytes(&self) -> usize {
        std::mem::size_of::<Self>()
            + (self.r_a.data.capacity()
                + self.r_b.data.capacity()
                + self.r_push.data.capacity()
                + self.r_pop.data.capacity())
                * std::mem::size_of::<f64>()
    }

    #[inline]
    pub fn apply_op(&self, op_id: usize, x: &[f64], out: &mut [f64]) {
        match op_id {
            0 => self.r_a.apply_vec(x, out),
            1 => self.r_b.apply_vec(x, out),
            2 => self.r_push.apply_vec(x, out),
            3 => self.r_pop.apply_vec(x, out),
            _ => out.copy_from_slice(x),
        }
    }
}

#[cfg(test)]
mod tests {
    use super::*;

    #[test]
    fn test_so64_wire_algebraic_invariants() {
        let wire = GaugeWire::new(64, 16, 44901);
        let mut rng = DeterministicRng::from_seed(12345);
        let v = rng.unit_vec(64);

        for op in [&wire.r_a, &wire.r_b, &wire.r_push, &wire.r_pop] {
            let orth = op.orthogonality_error();
            let det = op.determinant();
            let noether = op.noether_norm_error(&v);
            assert!(orth < 1e-13, "orth error too large: {orth}");
            assert!((det - 1.0).abs() < 1e-13, "det != 1: {det}");
            assert!(noether < 1e-13, "noether error too large: {noether}");
            // Exact I_outer block preservation
            for i in 0..16 {
                for j in 0..16 {
                    let expected = if i == j { 1.0 } else { 0.0 };
                    assert_eq!(op.data[i * 64 + j], expected, "I_outer modified at ({i},{j})");
                }
            }
        }

        // Non-Abelian commutator strictly positive
        let comm = SoOperator::commutator_frobenius(&wire.r_a, &wire.r_b);
        assert!(comm > 1.0, "expected non-Abelian commutator > 1.0, got {comm}");

        // Exact reversible depth push/pop round-trip
        let mut pushed = vec![0.0; 64];
        let mut popped = vec![0.0; 64];
        wire.r_push.apply_vec(&v, &mut pushed);
        wire.r_pop.apply_vec(&pushed, &mut popped);
        let max_err = v
            .iter()
            .zip(popped.iter())
            .map(|(a, b)| (a - b).abs())
            .fold(0.0_f64, f64::max);
        assert!(max_err < 1e-13, "push/pop round-trip error {max_err}");
    }

    #[test]
    fn test_full_so64_householder_parity_bit() {
        // Odd number of Householder reflections (3) must flip parity bit so det == +1!
        let mut rng = DeterministicRng::from_seed(777);
        let r = SoOperator::random_so(64, 0, &mut rng, 2, 3);
        assert!(r.orthogonality_error() < 1e-13);
        assert!((r.determinant() - 1.0).abs() < 1e-13);
    }
}

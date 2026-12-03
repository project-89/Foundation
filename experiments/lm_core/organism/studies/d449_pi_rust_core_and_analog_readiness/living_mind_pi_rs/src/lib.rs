//! Standalone zero-dependency pure-Rust Living Mind Core (`PI` #17) and
//! Mixed-Signal Hardware Readiness Emulator (`ANALOG` #18) — Stage S13 (`d449`).
//!
//! Zero external crates: uses Rust `std` only.
//! All continuous oscillator dynamics in `core.rs` are strictly free of
//! discrete index selection, sorting, or ordering comparisons.

pub mod analog_emu;
pub mod baselines;
pub mod core;
pub mod learning;
pub mod vault;
pub mod wire;

/// Deterministic SplitMix64 + Xoshiro256** PRNG (zero external crates).
#[derive(Clone, Debug)]
pub struct DeterministicRng {
    s: [u64; 4],
    spare_normal: Option<f64>,
}

impl DeterministicRng {
    pub fn from_seed(seed: u64) -> Self {
        let mut z = seed;
        let mut splitmix = || -> u64 {
            z = z.wrapping_add(0x9e3779b97f4a7c15);
            let mut x = z;
            x = (x ^ (x >> 30)).wrapping_mul(0xbf58476d1ce4e5b9);
            x = (x ^ (x >> 27)).wrapping_mul(0x94d049bb133111eb);
            x ^ (x >> 31)
        };
        Self {
            s: [splitmix(), splitmix(), splitmix(), splitmix()],
            spare_normal: None,
        }
    }

    pub fn from_seed_pair(seed: u64, stream: u64) -> Self {
        let mixed = seed
            .wrapping_mul(0x9e3779b97f4a7c15)
            .wrapping_add(stream.wrapping_mul(0xbf58476d1ce4e5b9))
            ^ 0x94d049bb133111eb;
        Self::from_seed(mixed)
    }

    #[inline]
    pub fn next_u64(&mut self) -> u64 {
        let result = (self.s[1].wrapping_mul(5)).rotate_left(7).wrapping_mul(9);
        let t = self.s[1] << 17;
        self.s[2] ^= self.s[0];
        self.s[3] ^= self.s[1];
        self.s[1] ^= self.s[2];
        self.s[0] ^= self.s[3];
        self.s[2] ^= t;
        self.s[3] = self.s[3].rotate_left(45);
        result
    }

    /// Uniform float in `[0.0, 1.0)`.
    #[inline]
    pub fn next_f64(&mut self) -> f64 {
        ((self.next_u64() >> 11) as f64) * (1.0 / ((1u64 << 53) as f64))
    }

    /// Uniform float in `[lo, hi)`.
    #[inline]
    pub fn uniform(&mut self, lo: f64, hi: f64) -> f64 {
        lo + (hi - lo) * self.next_f64()
    }

    /// Standard normal `N(0, 1)` via Box-Muller transform.
    #[inline]
    pub fn standard_normal(&mut self) -> f64 {
        if let Some(val) = self.spare_normal.take() {
            return val;
        }
        let u1 = self.next_f64().max(1e-300);
        let u2 = self.next_f64();
        let r = (-2.0 * u1.ln()).sqrt();
        let theta = 2.0 * std::f64::consts::PI * u2;
        self.spare_normal = Some(r * theta.sin());
        r * theta.cos()
    }

    /// Random integer in `[0, bound)`.
    #[inline]
    pub fn next_usize(&mut self, bound: usize) -> usize {
        if bound <= 1 {
            return 0;
        }
        (self.next_u64() as usize) % bound
    }

    /// Unit-norm Gaussian vector of length `dim`.
    pub fn unit_vec(&mut self, dim: usize) -> Vec<f64> {
        let mut v = vec![0.0; dim];
        let mut norm_sq = 0.0;
        for x in &mut v {
            let g = self.standard_normal();
            *x = g;
            norm_sq += g * g;
        }
        let inv = if norm_sq > 1e-24 {
            1.0 / norm_sq.sqrt()
        } else {
            0.0
        };
        for x in &mut v {
            *x *= inv;
        }
        v
    }

    /// Add isotropic tangent-sphere noise of L2 norm `sigma` to unit vector `x` and renormalize.
    pub fn noisy_unit_query(&mut self, x: &[f64], sigma: f64) -> Vec<f64> {
        let d = x.len();
        let mut u = self.unit_vec(d);
        let mut out = vec![0.0; d];
        for i in 0..d {
            out[i] = x[i] + sigma * u[i];
        }
        let _ = &mut u;
        normalize_in_place(&mut out);
        out
    }
}

/// Normalize a vector in place to unit L2 norm; returns original norm.
#[inline]
pub fn normalize_in_place(v: &mut [f64]) -> f64 {
    let mut sum = 0.0;
    for &x in v.iter() {
        sum += x * x;
    }
    let n = sum.sqrt();
    if n > 1e-12 {
        let inv = 1.0 / n;
        for x in v.iter_mut() {
            *x *= inv;
        }
    } else {
        for x in v.iter_mut() {
            *x = 0.0;
        }
    }
    n
}

/// Cosine similarity between two equal-length vectors.
#[inline]
pub fn cosine_sim(a: &[f64], b: &[f64]) -> f64 {
    debug_assert_eq!(a.len(), b.len());
    let mut dot = 0.0;
    let mut na = 0.0;
    let mut nb = 0.0;
    for i in 0..a.len() {
        dot += a[i] * b[i];
        na += a[i] * a[i];
        nb += b[i] * b[i];
    }
    let denom = (na * nb).sqrt();
    if denom <= 1e-15 {
        0.0
    } else {
        dot / denom
    }
}

/// Query host resident set size (peak RSS in bytes) via `getrusage` on Unix, or 0 otherwise.
#[cfg(unix)]
pub fn host_peak_rss_bytes() -> u64 {
    #[repr(C)]
    #[derive(Default)]
    struct Timeval {
        tv_sec: i64,
        tv_usec: i64,
    }
    #[repr(C)]
    #[derive(Default)]
    struct Rusage {
        ru_utime: Timeval,
        ru_stime: Timeval,
        ru_maxrss: i64,
        ru_ixrss: i64,
        ru_idrss: i64,
        ru_isrss: i64,
        ru_minflt: i64,
        ru_majflt: i64,
        ru_nswap: i64,
        ru_inblock: i64,
        ru_oublock: i64,
        ru_msgsnd: i64,
        ru_msgrcv: i64,
        ru_nsignals: i64,
        ru_nvcsw: i64,
        ru_nivcsw: i64,
    }
    extern "C" {
        fn getrusage(who: i32, usage: *mut Rusage) -> i32;
    }
    let mut ru = Rusage::default();
    let rc = unsafe { getrusage(0, &mut ru as *mut Rusage) };
    if rc != 0 || ru.ru_maxrss <= 0 {
        return 0;
    }
    // On macOS, ru_maxrss is already in bytes; on Linux it is in kilobytes.
    #[cfg(target_os = "macos")]
    {
        ru.ru_maxrss as u64
    }
    #[cfg(not(target_os = "macos"))]
    {
        (ru.ru_maxrss as u64) * 1024
    }
}

#[cfg(not(unix))]
pub fn host_peak_rss_bytes() -> u64 {
    0
}

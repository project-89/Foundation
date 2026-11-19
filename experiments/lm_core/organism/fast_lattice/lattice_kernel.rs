// A fast kernel for the Hebbian budget lattice of studies/d1304_hebb_sizes/form_hebb2.py (arms static, hebb,
// hebbfloor), with the same update order. No outside crates (Apple's Accelerate framework for vector maths).
// Qualification: DESIGN 11.319. Build: build.sh (rustc, optimised, this machine's CPU).
//
// usage: lattice_kernel ARM L T ETA K0 DT STEPS SEED IN.bin OUT.bin REC.csv [NOISE.bin]
//   IN.bin / OUT.bin   th, Kx, Ky as 3 L L little-endian f64, row-major (Kx[i][j] joins (i,j),(i,j+1);
//                      Ky[i][j] joins (i,j),(i+1,j))
//   REC.csv            one line per record: step,lam,weak_frac,neg_frac,K_min,K_max,K_mean,cos_mean,budget_ratio
//   NOISE.bin          optional: (STEPS + 1) L L standard normals to use in place of the kernel's own generator
//                      (replay mode, for checking the kernel against the Python instrument step for step)
// One step, as in form_hebb2.py:
//   th += dt (fx - roll(fx, 1 along j) + fy - roll(fy, 1 along i)) + sqrt(2 T dt) z,   fx = Kx sin dx, fy = Ky sin dy
//   dx, dy recomputed;  lam = sum(K cos) / (2 sum K^2);  K += dt eta (cos - 2 lam K);  floor arm: clip to [0, 100];
//   all K rescaled by one factor to hold sum K^2.
use std::env;
use std::fs::File;
use std::io::{BufWriter, Read, Write};

// Apple's vector maths (vForce): sin and cos, log and square root of whole arrays. Last-digit rounding differs from libm.
#[link(name = "Accelerate", kind = "framework")]
extern "C" {
    fn vvsincos(s: *mut f64, c: *mut f64, x: *const f64, n: *const i32);
    fn vvlog(y: *mut f64, x: *const f64, n: *const i32);
    fn vvsqrt(y: *mut f64, x: *const f64, n: *const i32);
}

struct Rng {
    s: [u64; 4],
}

impl Rng {
    fn new(seed: u64) -> Rng {
        let mut z = seed.wrapping_add(0x9E3779B97F4A7C15);
        let mut s = [0u64; 4];
        for k in 0..4 {
            z = z.wrapping_add(0x9E3779B97F4A7C15);
            let mut x = z;
            x = (x ^ (x >> 30)).wrapping_mul(0xBF58476D1CE4E5B9);
            x = (x ^ (x >> 27)).wrapping_mul(0x94D049BB133111EB);
            s[k] = x ^ (x >> 31);
        }
        Rng { s }
    }
    #[inline]
    fn next_u64(&mut self) -> u64 {
        let r = self.s[0].wrapping_add(self.s[3]).rotate_left(23).wrapping_add(self.s[0]);
        let t = self.s[1] << 17;
        self.s[2] ^= self.s[0];
        self.s[3] ^= self.s[1];
        self.s[1] ^= self.s[2];
        self.s[0] ^= self.s[3];
        self.s[2] ^= t;
        self.s[3] = self.s[3].rotate_left(45);
        r
    }
    /// n standard normals by Box-Muller over whole arrays (n even).
    fn normals(&mut self, z: &mut [f64], w: &mut [Vec<f64>; 4]) {
        let h = z.len() / 2;
        for q in 0..h {
            w[0][q] = (((self.next_u64() >> 11) as f64) + 1.0) * (1.0 / 9007199254740992.0);
            w[1][q] = ((self.next_u64() >> 11) as f64) * (2.0 * std::f64::consts::PI / 9007199254740992.0);
        }
        let n = h as i32;
        unsafe {
            vvlog(w[2].as_mut_ptr(), w[0].as_ptr(), &n);
            for q in 0..h {
                w[2][q] *= -2.0;
            }
            vvsqrt(w[0].as_mut_ptr(), w[2].as_ptr(), &n);
            vvsincos(w[2].as_mut_ptr(), w[3].as_mut_ptr(), w[1].as_ptr(), &n);
        }
        for q in 0..h {
            z[q] = w[0][q] * w[3][q];
            z[h + q] = w[0][q] * w[2][q];
        }
    }
}

fn read_f64s(path: &str, n: usize) -> Vec<f64> {
    let mut buf = vec![0u8; 8 * n];
    File::open(path).expect("open").read_exact(&mut buf).expect("file too short");
    buf.chunks_exact(8).map(|c| f64::from_le_bytes(c.try_into().unwrap())).collect()
}

fn main() {
    let a: Vec<String> = env::args().collect();
    assert!(a.len() == 12 || a.len() == 13, "usage: lattice_kernel ARM L T ETA K0 DT STEPS SEED IN OUT REC [NOISE]");
    let arm = a[1].as_str();
    assert!(arm == "static" || arm == "hebb" || arm == "hebbfloor");
    let l: usize = a[2].parse().unwrap();
    let (t, eta, k0, dt): (f64, f64, f64, f64) = (a[3].parse().unwrap(), a[4].parse().unwrap(), a[5].parse().unwrap(), a[6].parse().unwrap());
    let steps: usize = a[7].parse().unwrap();
    let seed: u64 = a[8].parse().unwrap();
    let n = l * l;
    let all = read_f64s(&a[9], 3 * n);
    let (mut th, mut kx, mut ky) = (all[..n].to_vec(), all[n..2 * n].to_vec(), all[2 * n..].to_vec());
    let noise: Option<Vec<f64>> = if a.len() == 13 { Some(read_f64s(&a[12], (steps + 1) * n)) } else { None };
    let mut rng = Rng::new(seed);
    let budget: f64 = kx.iter().map(|k| k * k).sum::<f64>() + ky.iter().map(|k| k * k).sum::<f64>();
    let amp = (2.0 * t * dt).sqrt();
    let rec_every = std::cmp::max(200, steps / 400);
    let mut rec = BufWriter::new(File::create(&a[11]).unwrap());
    writeln!(rec, "step,lam,weak_frac,neg_frac,K_min,K_max,K_mean,cos_mean,budget_ratio").unwrap();
    let (mut sx, mut sy, mut cx, mut cy) = (vec![0.0f64; n], vec![0.0f64; n], vec![0.0f64; n], vec![0.0f64; n]);
    let (mut fx, mut fy) = (vec![0.0f64; n], vec![0.0f64; n]);
    let (mut dx, mut dy) = (vec![0.0f64; n], vec![0.0f64; n]);
    let ni = n as i32;
    let mut trig = |th: &Vec<f64>, sx: &mut Vec<f64>, sy: &mut Vec<f64>, cx: &mut Vec<f64>, cy: &mut Vec<f64>| {
        for i in 0..l {
            let (r, rn) = (i * l, ((i + 1) % l) * l);
            for j in 0..l {
                let jn = if j + 1 == l { 0 } else { j + 1 };
                dx[r + j] = th[r + jn] - th[r + j];
                dy[r + j] = th[rn + j] - th[r + j];
            }
        }
        unsafe {
            vvsincos(sx.as_mut_ptr(), cx.as_mut_ptr(), dx.as_ptr(), &ni);
            vvsincos(sy.as_mut_ptr(), cy.as_mut_ptr(), dy.as_ptr(), &ni);
        }
    };
    let mut zb = vec![0.0f64; n];
    let mut wk: [Vec<f64>; 4] = [vec![0.0; n / 2], vec![0.0; n / 2], vec![0.0; n / 2], vec![0.0; n / 2]];
    assert!(n % 2 == 0);
    trig(&th, &mut sx, &mut sy, &mut cx, &mut cy);
    let mut lam = f64::NAN;
    let learns = arm != "static";
    for step in 0..=steps {
        if step % rec_every == 0 {
            let (mut weak, mut neg, mut kmin, mut kmax, mut ksum, mut csum, mut tot) = (0usize, 0usize, f64::INFINITY, f64::NEG_INFINITY, 0.0, 0.0, 0.0);
            for (k, c) in kx.iter().zip(cx.iter()).chain(ky.iter().zip(cy.iter())) {
                weak += (*k < 0.5 * k0) as usize;
                neg += (*k < 0.0) as usize;
                kmin = kmin.min(*k);
                kmax = kmax.max(*k);
                ksum += k;
                csum += c;
                tot += k * k;
            }
            let m = (2 * n) as f64;
            writeln!(rec, "{},{},{},{},{},{},{},{},{}", step, lam, weak as f64 / m, neg as f64 / m, kmin, kmax, ksum / m, csum / m, tot / budget).unwrap();
        }
        for q in 0..n {
            fx[q] = kx[q] * sx[q];
            fy[q] = ky[q] * sy[q];
        }
        match &noise {
            Some(v) => zb.copy_from_slice(&v[step * n..(step + 1) * n]),
            None => rng.normals(&mut zb, &mut wk),
        }
        for i in 0..l {
            let (r, rp) = (i * l, ((i + l - 1) % l) * l);
            for j in 0..l {
                let jp = if j == 0 { l - 1 } else { j - 1 };
                th[r + j] = th[r + j] + dt * (fx[r + j] - fx[r + jp] + fy[r + j] - fy[rp + j]) + amp * zb[r + j];
            }
        }
        trig(&th, &mut sx, &mut sy, &mut cx, &mut cy);
        if learns {
            let (mut num, mut den) = (0.0f64, 0.0f64);
            for q in 0..n {
                num += cx[q] * kx[q] + cy[q] * ky[q];
                den += kx[q] * kx[q] + ky[q] * ky[q];
            }
            lam = num / (2.0 * den);
            let mut tot = 0.0f64;
            let floor = arm == "hebbfloor";
            for q in 0..n {
                let mut a1 = kx[q] + dt * eta * (cx[q] - 2.0 * lam * kx[q]);
                let mut a2 = ky[q] + dt * eta * (cy[q] - 2.0 * lam * ky[q]);
                if floor {
                    a1 = a1.clamp(0.0, 100.0);
                    a2 = a2.clamp(0.0, 100.0);
                }
                kx[q] = a1;
                ky[q] = a2;
                tot += a1 * a1 + a2 * a2;
            }
            let fix = (budget / tot).sqrt();
            for q in 0..n {
                kx[q] *= fix;
                ky[q] *= fix;
            }
        }
    }
    let mut out = BufWriter::new(File::create(&a[10]).unwrap());
    for v in th.iter().chain(kx.iter()).chain(ky.iter()) {
        out.write_all(&v.to_le_bytes()).unwrap();
    }
}

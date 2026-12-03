//! Mechanism 4 (`ARCHIVE` #12 — Wave 22 Thm 1): Haar-Invariant `PayloadFiber` Binary `R3` Vault
//! and Pure-Rust FIPS 180-4 SHA-256 (ZERO external crates).
//!
//! Product-bundle separation `V_geom ⊕ Sigma_inv`:
//! - Geometric keys/values (`keys_geom`, `vals_geom`) live in IEEE-754 little-endian `<f8` buffers
//!   and transform covariantly under `Q in SO(D)` (`v' = Q v`).
//! - Discrete payload IDs & metadata (`invariant_fiber`, `fiber_tag`) live strictly in the
//!   `SO(D)`-invariant fiber `Sigma_inv` (`100%` bit-exact invariant under arbitrary Haar `Q in SO(64)`).
//!
//! Canonical `R3` Binary Envelope (`LMPI_R3\0`):
//! - Magic: `b"LMPI_R3\0"` (8 bytes)
//! - Header: `version: u32 (3)`, `dim: u32`, `n_pages: u32`, `flags: u32 (0)`, `total_rows: u64`
//! - Pages sorted strictly by `page_id` ascending:
//!   - `page_id: u32`, `n_rows: u32`, `fiber_tag: u64`, `n_fiber_ids: u32`, `reserved: u32 (0)`
//!   - `invariant_fiber`: `n_fiber_ids * u64` (LE)
//!   - `keys_geom`: `n_rows * dim * f64` (LE, `-0.0` canonicalized to `+0.0`)
//!   - `vals_geom`: `n_rows * dim * f64` (LE, `-0.0` canonicalized to `+0.0`)
//! - Trailing 32 bytes: FIPS 180-4 `SHA-256` over all preceding bytes.
//!
//! Produces exact `0`-byte-diff identical `.r3` vaults with Python `d449_py_ref.py`!

use crate::wire::SoOperator;

pub const R3_MAGIC: &[u8; 8] = b"LMPI_R3\0";
pub const R3_VERSION: u32 = 3;

// ============================================================================
// Pure-Rust FIPS 180-4 SHA-256 (ZERO external crates!)
// ============================================================================

const SHA256_K: [u32; 64] = [
    0x428a2f98, 0x71374491, 0xb5c0fbcf, 0xe9b5dba5, 0x3956c25b, 0x59f111f1, 0x923f82a4, 0xab1c5ed5,
    0xd807aa98, 0x12835b01, 0x243185be, 0x550c7dc3, 0x72be5d74, 0x80deb1fe, 0x9bdc06a7, 0xc19bf174,
    0xe49b69c1, 0xefbe4786, 0x0fc19dc6, 0x240ca1cc, 0x2de92c6f, 0x4a7484aa, 0x5cb0a9dc, 0x76f988da,
    0x983e5152, 0xa831c66d, 0xb00327c8, 0xbf597fc7, 0xc6e00bf3, 0xd5a79147, 0x06ca6351, 0x14292967,
    0x27b70a85, 0x2e1b2138, 0x4d2c6dfc, 0x53380d13, 0x650a7354, 0x766a0abb, 0x81c2c92e, 0x92722c85,
    0xa2bfe8a1, 0xa81a664b, 0xc24b8b70, 0xc76c51a3, 0xd192e819, 0xd6990624, 0xf40e3585, 0x106aa070,
    0x19a4c116, 0x1e376c08, 0x2748774c, 0x34b0bcb5, 0x391c0cb3, 0x4ed8aa4a, 0x5b9cca4f, 0x682e6ff3,
    0x748f82ee, 0x78a5636f, 0x84c87814, 0x8cc70208, 0x90befffa, 0xa4506ceb, 0xbef9a3f7, 0xc67178f2,
];

const SHA256_H0: [u32; 8] = [
    0x6a09e667, 0xbb67ae85, 0x3c6ef372, 0xa54ff53a, 0x510e527f, 0x9b05688c, 0x1f83d9ab, 0x5be0cd19,
];

/// Compute FIPS 180-4 SHA-256 digest of `data` in pure `std` Rust.
pub fn sha256(data: &[u8]) -> [u8; 32] {
    let mut h = SHA256_H0;
    let bit_len = (data.len() as u64).wrapping_mul(8);

    // Process full 64-byte blocks directly without copying
    let full_blocks = data.len() / 64;
    for blk_idx in 0..full_blocks {
        let block = &data[blk_idx * 64..(blk_idx + 1) * 64];
        sha256_compress(&mut h, block);
    }

    // Pad final 1 or 2 blocks
    let rem = &data[full_blocks * 64..];
    let mut pad = [0u8; 128];
    pad[..rem.len()].copy_from_slice(rem);
    pad[rem.len()] = 0x80;
    let pad_len = if rem.len() < 56 { 64 } else { 128 };
    pad[pad_len - 8..pad_len].copy_from_slice(&bit_len.to_be_bytes());

    sha256_compress(&mut h, &pad[0..64]);
    if pad_len == 128 {
        sha256_compress(&mut h, &pad[64..128]);
    }

    let mut out = [0u8; 32];
    for i in 0..8 {
        out[i * 4..(i + 1) * 4].copy_from_slice(&h[i].to_be_bytes());
    }
    out
}

#[inline]
fn sha256_compress(h: &mut [u32; 8], block: &[u8]) {
    let mut w = [0u32; 64];
    for i in 0..16 {
        w[i] = u32::from_be_bytes([
            block[i * 4],
            block[i * 4 + 1],
            block[i * 4 + 2],
            block[i * 4 + 3],
        ]);
    }
    for i in 16..64 {
        let s0 = w[i - 15].rotate_right(7) ^ w[i - 15].rotate_right(18) ^ (w[i - 15] >> 3);
        let s1 = w[i - 2].rotate_right(17) ^ w[i - 2].rotate_right(19) ^ (w[i - 2] >> 10);
        w[i] = w[i - 16]
            .wrapping_add(s0)
            .wrapping_add(w[i - 7])
            .wrapping_add(s1);
    }

    let [mut a, mut b, mut c, mut d, mut e, mut f, mut g, mut hh] = *h;
    for i in 0..64 {
        let s1 = e.rotate_right(6) ^ e.rotate_right(11) ^ e.rotate_right(25);
        let ch = (e & f) ^ ((!e) & g);
        let temp1 = hh
            .wrapping_add(s1)
            .wrapping_add(ch)
            .wrapping_add(SHA256_K[i])
            .wrapping_add(w[i]);
        let s0 = a.rotate_right(2) ^ a.rotate_right(13) ^ a.rotate_right(22);
        let maj = (a & b) ^ (a & c) ^ (b & c);
        let temp2 = s0.wrapping_add(maj);

        hh = g;
        g = f;
        f = e;
        e = d.wrapping_add(temp1);
        d = c;
        c = b;
        b = a;
        a = temp1.wrapping_add(temp2);
    }

    h[0] = h[0].wrapping_add(a);
    h[1] = h[1].wrapping_add(b);
    h[2] = h[2].wrapping_add(c);
    h[3] = h[3].wrapping_add(d);
    h[4] = h[4].wrapping_add(e);
    h[5] = h[5].wrapping_add(f);
    h[6] = h[6].wrapping_add(g);
    h[7] = h[7].wrapping_add(hh);
}

/// Lowercase hexadecimal representation of a 32-byte SHA-256 digest.
pub fn sha256_hex(data: &[u8]) -> String {
    let digest = sha256(data);
    let mut s = String::with_capacity(64);
    for b in digest {
        use std::fmt::Write;
        let _ = write!(&mut s, "{b:02x}");
    }
    s
}

// ============================================================================
// Haar-Invariant Product-Bundle `PayloadFiber` Binary `R3` Vault
// ============================================================================

#[derive(Clone, Debug, PartialEq, Eq)]
pub enum VaultError {
    Truncated,
    BadMagic,
    BadVersion(u32),
    Sha256Mismatch,
    LengthMismatch,
    NonFiniteFloat,
}

impl std::fmt::Display for VaultError {
    fn fmt(&self, f: &mut std::fmt::Formatter<'_>) -> std::fmt::Result {
        write!(f, "{self:?}")
    }
}

impl std::error::Error for VaultError {}

/// Single page inside `PayloadFiberVault`: strict `V_geom ⊕ Sigma_inv` separation.
#[derive(Clone, Debug)]
pub struct VaultPage {
    pub page_id: u32,
    pub n_rows: u32,
    /// Discrete page-level metadata in `Sigma_inv` (`SO(D)`-invariant).
    pub fiber_tag: u64,
    /// Discrete per-row/token payload IDs in `Sigma_inv` (`SO(D)`-invariant).
    pub invariant_fiber: Vec<u64>,
    /// Geometric keys in `V_geom = R^(n_rows x dim)` (covariant under `Q in SO(D)`).
    pub keys_geom: Vec<f64>,
    /// Geometric values in `V_geom = R^(n_rows x dim)` (covariant under `Q in SO(D)`).
    pub vals_geom: Vec<f64>,
}

/// Deterministic Haar-invariant `PayloadFiber` binary `R3` vault.
#[derive(Clone, Debug)]
pub struct PayloadFiberVault {
    pub dim: u32,
    pub pages: Vec<VaultPage>,
}

#[inline]
fn canon_f64_bits(v: f64) -> Result<u64, VaultError> {
    if !v.is_finite() {
        return Err(VaultError::NonFiniteFloat);
    }
    let clean = if v == 0.0 { 0.0 } else { v };
    Ok(clean.to_bits())
}

impl PayloadFiberVault {
    pub fn new(dim: u32) -> Self {
        Self {
            dim,
            pages: Vec::new(),
        }
    }

    pub fn add_page(&mut self, page: VaultPage) {
        let expected = (page.n_rows as usize) * (self.dim as usize);
        assert_eq!(page.keys_geom.len(), expected);
        assert_eq!(page.vals_geom.len(), expected);
        self.pages.push(page);
    }

    /// Apply a proper orthogonal gauge transformation `Q in SO(D)` strictly to the
    /// geometric fiber `V_geom`, leaving `Sigma_inv` (`invariant_fiber`, `fiber_tag`) bit-exact!
    pub fn transport_under_so_d(&self, q: &SoOperator) -> Self {
        let d = self.dim as usize;
        assert_eq!(q.dim, d);
        let mut out_pages = Vec::with_capacity(self.pages.len());
        let mut tmp = vec![0.0; d];
        for p in &self.pages {
            let nr = p.n_rows as usize;
            let mut k_rot = vec![0.0; nr * d];
            let mut v_rot = vec![0.0; nr * d];
            for r in 0..nr {
                let off = r * d;
                q.apply_vec(&p.keys_geom[off..off + d], &mut tmp);
                k_rot[off..off + d].copy_from_slice(&tmp);
                q.apply_vec(&p.vals_geom[off..off + d], &mut tmp);
                v_rot[off..off + d].copy_from_slice(&tmp);
            }
            out_pages.push(VaultPage {
                page_id: p.page_id,
                n_rows: p.n_rows,
                fiber_tag: p.fiber_tag,
                invariant_fiber: p.invariant_fiber.clone(),
                keys_geom: k_rot,
                vals_geom: v_rot,
            });
        }
        Self {
            dim: self.dim,
            pages: out_pages,
        }
    }

    /// Serialize into canonical `LMPI_R3\0` binary format with embedded trailing FIPS 180-4 SHA-256.
    pub fn to_r3_bytes(&self) -> Result<Vec<u8>, VaultError> {
        let mut sorted_indices: Vec<usize> = (0..self.pages.len()).collect();
        sorted_indices.sort_by_key(|&idx| self.pages[idx].page_id);

        let total_rows: u64 = self.pages.iter().map(|p| p.n_rows as u64).sum();
        let mut buf = Vec::new();
        buf.extend_from_slice(R3_MAGIC);
        buf.extend_from_slice(&R3_VERSION.to_le_bytes());
        buf.extend_from_slice(&self.dim.to_le_bytes());
        buf.extend_from_slice(&(self.pages.len() as u32).to_le_bytes());
        buf.extend_from_slice(&0u32.to_le_bytes()); // flags
        buf.extend_from_slice(&total_rows.to_le_bytes());

        for idx in sorted_indices {
            let p = &self.pages[idx];
            buf.extend_from_slice(&p.page_id.to_le_bytes());
            buf.extend_from_slice(&p.n_rows.to_le_bytes());
            buf.extend_from_slice(&p.fiber_tag.to_le_bytes());
            buf.extend_from_slice(&(p.invariant_fiber.len() as u32).to_le_bytes());
            buf.extend_from_slice(&0u32.to_le_bytes()); // reserved

            for &fid in &p.invariant_fiber {
                buf.extend_from_slice(&fid.to_le_bytes());
            }
            for &val in &p.keys_geom {
                buf.extend_from_slice(&canon_f64_bits(val)?.to_le_bytes());
            }
            for &val in &p.vals_geom {
                buf.extend_from_slice(&canon_f64_bits(val)?.to_le_bytes());
            }
        }

        let digest = sha256(&buf);
        buf.extend_from_slice(&digest);
        Ok(buf)
    }

    /// Deserialize and verify trailing FIPS 180-4 SHA-256 integrity of an `LMPI_R3\0` vault.
    pub fn from_r3_bytes(raw: &[u8]) -> Result<Self, VaultError> {
        if raw.len() < 32 + 32 {
            return Err(VaultError::Truncated);
        }
        let payload = &raw[..raw.len() - 32];
        let stored_digest = &raw[raw.len() - 32..];
        let calc_digest = sha256(payload);
        if calc_digest != stored_digest {
            return Err(VaultError::Sha256Mismatch);
        }

        if &payload[0..8] != R3_MAGIC {
            return Err(VaultError::BadMagic);
        }
        let version = u32::from_le_bytes(payload[8..12].try_into().unwrap());
        if version != R3_VERSION {
            return Err(VaultError::BadVersion(version));
        }
        let dim = u32::from_le_bytes(payload[12..16].try_into().unwrap());
        let n_pages = u32::from_le_bytes(payload[16..20].try_into().unwrap()) as usize;
        let _flags = u32::from_le_bytes(payload[20..24].try_into().unwrap());
        let expected_total_rows = u64::from_le_bytes(payload[24..32].try_into().unwrap());

        let mut cursor = 32usize;
        let mut pages = Vec::with_capacity(n_pages);
        let mut seen_rows = 0u64;

        for _ in 0..n_pages {
            if cursor + 24 > payload.len() {
                return Err(VaultError::Truncated);
            }
            let page_id = u32::from_le_bytes(payload[cursor..cursor + 4].try_into().unwrap());
            let n_rows = u32::from_le_bytes(payload[cursor + 4..cursor + 8].try_into().unwrap());
            let fiber_tag = u64::from_le_bytes(payload[cursor + 8..cursor + 16].try_into().unwrap());
            let n_fiber_ids =
                u32::from_le_bytes(payload[cursor + 16..cursor + 20].try_into().unwrap()) as usize;
            let _reserved =
                u32::from_le_bytes(payload[cursor + 20..cursor + 24].try_into().unwrap());
            cursor += 24;

            let n_floats = (n_rows as usize) * (dim as usize);
            let page_bytes = n_fiber_ids * 8 + n_floats * 8 * 2;
            if cursor + page_bytes > payload.len() {
                return Err(VaultError::Truncated);
            }

            let mut invariant_fiber = Vec::with_capacity(n_fiber_ids);
            for _ in 0..n_fiber_ids {
                invariant_fiber.push(u64::from_le_bytes(
                    payload[cursor..cursor + 8].try_into().unwrap(),
                ));
                cursor += 8;
            }
            let mut keys_geom = Vec::with_capacity(n_floats);
            for _ in 0..n_floats {
                let v = f64::from_le_bytes(payload[cursor..cursor + 8].try_into().unwrap());
                if !v.is_finite() {
                    return Err(VaultError::NonFiniteFloat);
                }
                keys_geom.push(v);
                cursor += 8;
            }
            let mut vals_geom = Vec::with_capacity(n_floats);
            for _ in 0..n_floats {
                let v = f64::from_le_bytes(payload[cursor..cursor + 8].try_into().unwrap());
                if !v.is_finite() {
                    return Err(VaultError::NonFiniteFloat);
                }
                vals_geom.push(v);
                cursor += 8;
            }

            seen_rows += n_rows as u64;
            pages.push(VaultPage {
                page_id,
                n_rows,
                fiber_tag,
                invariant_fiber,
                keys_geom,
                vals_geom,
            });
        }

        if cursor != payload.len() || seen_rows != expected_total_rows {
            return Err(VaultError::LengthMismatch);
        }
        Ok(Self { dim, pages })
    }
}

/// Negative control (`d440 Neon M1`): naive bit-packing discrete IDs into Euclidean coords.
/// Destroyed immediately under generic Haar `Q in SO(64)`.
pub fn pack_mutant_euclidean(ids: &[u64], dim: usize) -> Vec<f64> {
    const VALID_BIT: u64 = 1u64 << 30;
    let mut row = vec![0.0; dim];
    for (idx, &tid) in ids.iter().take(dim).enumerate() {
        row[idx] = ((tid & 0xFFFF) | VALID_BIT) as f64;
    }
    row
}

pub fn unpack_mutant_euclidean(row: &[f64]) -> Vec<u64> {
    const VALID_BIT: u64 = 1u64 << 30;
    let mut out = Vec::new();
    for &v in row {
        if v > 0.5 && v.is_finite() {
            let code = v.round() as u64;
            if (code & VALID_BIT) != 0 {
                out.push(code & 0xFFFF);
            }
        }
    }
    out
}

#[cfg(test)]
mod tests {
    use super::*;
    use crate::DeterministicRng;

    #[test]
    fn test_nist_fips_180_4_sha256_vectors() {
        assert_eq!(
            sha256_hex(b""),
            "e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855"
        );
        assert_eq!(
            sha256_hex(b"abc"),
            "ba7816bf8f01cfea414140de5dae2223b00361a396177a9cb410ff61f20015ad"
        );
        assert_eq!(
            sha256_hex(b"abcdbcdecdefdefgefghfghighijhijkijkljklmklmnlmnomnopnopq"),
            "248d6a61d20638b8e5c026930c3e6039a33ce45964ff2167f6ecedd419db06c1"
        );
        let million_a = vec![b'a'; 1_000_000];
        assert_eq!(
            sha256_hex(&million_a),
            "cdc76e5c9914fb9281a1c7e284d73e67f1809a48a497200e046d39ccc7112cd0"
        );
    }

    #[test]
    fn test_haar_so64_payload_fiber_invariance_and_r3_roundtrip() {
        let mut rng = DeterministicRng::from_seed(44911);
        let mut vault = PayloadFiberVault::new(64);
        let ids: Vec<u64> = vec![101, 202, 303, 404];
        let mut keys = Vec::new();
        let mut vals = Vec::new();
        for _ in 0..4 {
            keys.extend_from_slice(&rng.unit_vec(64));
            vals.extend_from_slice(&rng.unit_vec(64));
        }
        vault.add_page(VaultPage {
            page_id: 7,
            n_rows: 4,
            fiber_tag: 0xDEAD_BEEF_CAFE_0007,
            invariant_fiber: ids.clone(),
            keys_geom: keys,
            vals_geom: vals,
        });

        // Apply full random SO(64) gauge rotation
        let q = SoOperator::random_so(64, 0, &mut rng, 4, 5);
        assert!(q.orthogonality_error() < 1e-13);
        assert!((q.determinant() - 1.0).abs() < 1e-13);

        let rot_vault = vault.transport_under_so_d(&q);
        // R3 binary serialization + deserialization + tamper detection
        let mut raw = rot_vault.to_r3_bytes().unwrap();
        let decoded = PayloadFiberVault::from_r3_bytes(&raw).unwrap();
        assert_eq!(decoded.pages[0].invariant_fiber, ids);
        assert_eq!(decoded.pages[0].fiber_tag, 0xDEAD_BEEF_CAFE_0007);

        // Verify geometric inner-product preservation (<Q k0, Q k1> == <k0, k1>)
        let dot_before: f64 = vault.pages[0].keys_geom[0..64]
            .iter()
            .zip(vault.pages[0].keys_geom[64..128].iter())
            .map(|(a, b)| a * b)
            .sum();
        let dot_after: f64 = decoded.pages[0].keys_geom[0..64]
            .iter()
            .zip(decoded.pages[0].keys_geom[64..128].iter())
            .map(|(a, b)| a * b)
            .sum();
        assert!((dot_before - dot_after).abs() < 1e-13);

        // Tamper 1 bit -> SHA-256 mismatch
        raw[10] ^= 0x01;
        assert_eq!(
            PayloadFiberVault::from_r3_bytes(&raw).unwrap_err(),
            VaultError::Sha256Mismatch
        );

        // Contrast against d440 Neon M1 bit-packed Euclidean mutant -> destroyed under Q!
        let mut_row = pack_mutant_euclidean(&ids, 64);
        assert_eq!(unpack_mutant_euclidean(&mut_row), ids);
        let mut rot_mut = vec![0.0; 64];
        q.apply_vec(&mut_row, &mut rot_mut);
        let unpacked_after = unpack_mutant_euclidean(&rot_mut);
        assert_ne!(unpacked_after, ids, "mutant bit-packing should break under generic SO(64)");
    }
}

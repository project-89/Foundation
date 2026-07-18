//! Compile-only transcription of the frozen current-meter arithmetic.
//!
//! Identity with the parent source is a future conformance question. Merely
//! compiling this module does not answer it.

pub type Mat3 = [f32; 9];

pub const CUTOFF_WORD: u32 = 0x322b_cc77;

#[derive(Clone, Copy, Debug, PartialEq, Eq)]
pub struct PairIndex {
    pub site: u32,
    pub left_position: u32,
    pub right_position: u32,
}

#[derive(Clone, Copy, Debug)]
pub struct PairTrace {
    pub index: PairIndex,
    pub tr_a: f32,
    pub tr_b: f32,
    pub tr_ab: f32,
    pub numerator: f32,
    pub denominator: f32,
    pub branch_taken: bool,
    pub atan_word: u32,
    pub prefix_word: u32,
}

#[derive(Clone, Debug)]
pub struct CurrentTrace {
    pub pairs: Vec<PairTrace>,
    pub site_words: Vec<u32>,
    pub total_word: u32,
}

#[inline(never)]
fn mul_rn(a: f32, b: f32) -> f32 {
    a * b
}

#[inline(never)]
fn add_rn(a: f32, b: f32) -> f32 {
    a + b
}

#[inline(never)]
fn sub_rn(a: f32, b: f32) -> f32 {
    a - b
}

pub fn transpose(m: &Mat3) -> Mat3 {
    [m[0], m[3], m[6], m[1], m[4], m[7], m[2], m[5], m[8]]
}

pub fn multiply(a: &Mat3, b: &Mat3) -> Mat3 {
    let mut out = [0.0_f32; 9];
    for row in 0..3 {
        for col in 0..3 {
            let p0 = mul_rn(a[row * 3], b[col]);
            let p1 = mul_rn(a[row * 3 + 1], b[3 + col]);
            let p2 = mul_rn(a[row * 3 + 2], b[6 + col]);
            out[row * 3 + col] = add_rn(add_rn(p0, p1), p2);
        }
    }
    out
}

pub fn trace(m: &Mat3) -> f32 {
    add_rn(add_rn(m[0], m[4]), m[8])
}

pub fn scalar_terms(a: &Mat3, b: &Mat3) -> (f32, f32, f32, f32, f32) {
    let ab = multiply(a, b);
    let tr_a = trace(a);
    let tr_b = trace(b);
    let tr_ab = trace(&ab);
    let numerator = sub_rn(
        add_rn(add_rn(sub_rn(tr_ab, mul_rn(tr_a, tr_b)), tr_a), tr_b),
        1.0,
    );
    let denominator = add_rn(add_rn(add_rn(1.0, tr_a), tr_b), tr_ab);
    (tr_a, tr_b, tr_ab, numerator, denominator)
}

fn accepted_branch(denominator: f32) -> bool {
    denominator.abs() > f32::from_bits(CUTOFF_WORD)
}

/// Evaluate the bare path in the frozen site/neighbor order.
///
/// This function is compiled in the builder stage but must not be called until
/// a later execution manifest and actor authorize it.
pub fn characterize_bare(
    frames: &[Mat3],
    neighbors: &[Vec<usize>],
) -> Result<CurrentTrace, String> {
    if frames.len() != neighbors.len() {
        return Err("frames/neighbors length mismatch".to_owned());
    }
    let mut pairs = Vec::new();
    let mut site_words = Vec::with_capacity(frames.len());
    let mut total = 0.0_f32;
    for (site, outgoing) in neighbors.iter().enumerate() {
        let center_t = transpose(&frames[site]);
        let mut local = 0.0_f32;
        for left in 0..outgoing.len() {
            for right in (left + 1)..outgoing.len() {
                let j = outgoing[left];
                let k = outgoing[right];
                if j >= frames.len() || k >= frames.len() {
                    return Err("neighbor index out of range".to_owned());
                }
                let a = multiply(&center_t, &frames[j]);
                let b = multiply(&center_t, &frames[k]);
                let (tr_a, tr_b, tr_ab, numerator, denominator) = scalar_terms(&a, &b);
                let branch_taken = accepted_branch(denominator);
                let contribution = if branch_taken {
                    (numerator / denominator).atan()
                } else {
                    0.0
                };
                local = add_rn(local, contribution);
                total = add_rn(total, contribution);
                pairs.push(PairTrace {
                    index: PairIndex {
                        site: site as u32,
                        left_position: left as u32,
                        right_position: right as u32,
                    },
                    tr_a,
                    tr_b,
                    tr_ab,
                    numerator,
                    denominator,
                    branch_taken,
                    atan_word: contribution.to_bits(),
                    prefix_word: total.to_bits(),
                });
            }
        }
        site_words.push((local / (4.0_f32 * core::f32::consts::PI)).to_bits());
    }
    Ok(CurrentTrace {
        pairs,
        site_words,
        total_word: (total / (4.0_f32 * core::f32::consts::PI)).to_bits(),
    })
}

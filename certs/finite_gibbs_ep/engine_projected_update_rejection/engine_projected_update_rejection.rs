//! Content-pinned witness harness for the current scalar engine writer.
//!
//! The method between the snapshot markers is byte-for-byte the clean
//! `CouplingField::apply_dk_fast` excerpt identified in the certificate.  The small
//! carrier around it exists only to compile that excerpt and expose deterministic
//! binary32 counterexamples.  The separate `ep_window` excerpt is archived only as a
//! hash-checked block comment.  This file is not linked to `lattice_engine` and is
//! rejection evidence rather than a replacement implementation.

/* FOUNDATION-PINNED-EP-CALLSITE-BEGIN
        for e in 0..ne {
            let dk = -eta * m.ep_grad[e];
            self.coupling.apply_dk_fast(e, dk);
            self.ep_fired_edge[e] = true;
        }
        self.ep_fired_this_step = true;
        self.ep_updates += 1;
FOUNDATION-PINNED-EP-CALLSITE-END */

struct CouplingField {
    k_slow: Vec<f32>,
    k_fast: Vec<f32>,
    k_min: f32,
    k_max: f32,
}

impl CouplingField {
// FOUNDATION-PINNED-ENGINE-EXCERPT-BEGIN
    /// Apply K_fast delta on edge e, with NaN guard and clamp.
    ///
    /// SAFETY-CRITICAL: NaN in K causes cascade failure.
    /// Ported from Python guard that saved V2 training at 110+ heads.
    #[inline]
    pub fn apply_dk_fast(&mut self, e: usize, dk: f32) {
        if dk.is_finite() {
            self.k_fast[e] += dk;
            // Re-clamp
            let total = self.k_slow[e] + self.k_fast[e];
            let clamped = total.clamp(self.k_min, self.k_max);
            self.k_fast[e] = clamped - self.k_slow[e];
        }
        // If dk is NaN/inf, silently skip (guard behavior from sparse_clr.py:232)
    }
// FOUNDATION-PINNED-ENGINE-EXCERPT-END
}

fn field(slow: &[f32], fast: &[f32], lower: f32, upper: f32) -> CouplingField {
    CouplingField {
        k_slow: slow.to_vec(),
        k_fast: fast.to_vec(),
        k_min: lower,
        k_max: upper,
    }
}

fn visible_total(coupling: &CouplingField, edge: usize) -> f32 {
    (coupling.k_slow[edge] + coupling.k_fast[edge])
        .clamp(coupling.k_min, coupling.k_max)
}

fn word(value: f32) -> String {
    format!("{:08x}", value.to_bits())
}

fn pair_words(values: &[f32]) -> String {
    format!("{},{}", word(values[0]), word(values[1]))
}

fn main() {
    // Clamping erases the difference between raw fast components 20 and 30.
    // Applying the same finite delta independently then exposes it as 5 versus 10.
    let mut rail_hidden = field(&[0.0, 0.0], &[20.0, 30.0], 0.0, 10.0);
    let rail_pre = [
        visible_total(&rail_hidden, 0),
        visible_total(&rail_hidden, 1),
    ];
    rail_hidden.apply_dk_fast(0, -15.0);
    rail_hidden.apply_dk_fast(1, -15.0);
    let rail_post = [
        visible_total(&rail_hidden, 0),
        visible_total(&rail_hidden, 1),
    ];

    // One half commits; the reverse half silently skips its non-finite delta.
    let mut partial_pair = field(&[0.0, 0.0], &[0.5, 0.5], 0.0, 1.0);
    partial_pair.apply_dk_fast(0, -0.125);
    partial_pair.apply_dk_fast(1, f32::NAN);

    // Checking only dk does not protect a pre-existing non-finite stored field.
    let mut stored_nan = field(&[0.0], &[f32::from_bits(0x7fc0_1234)], 0.0, 1.0);
    stored_nan.apply_dk_fast(0, 0.0);

    // Every input operand is finite, but the first addition overflows.  The method
    // treats the call as accepted and clamps the infinity to the upper rail.
    let mut overflow = field(&[0.0], &[f32::MAX], 0.0, 10.0);
    overflow.apply_dk_fast(0, f32::MAX);

    // The silent non-finite path returns no rejected/applied/changed disposition.
    let mut silent = field(&[0.0], &[0.25], 0.0, 1.0);
    silent.apply_dk_fast(0, f32::NEG_INFINITY);

    println!(
        "ENGINE-PROJECTED-WRITER-WITNESS-V1 rail_pre={} rail_post={} partial_post={} stored_nan={} overflow_post={} silent_post={}",
        pair_words(&rail_pre),
        pair_words(&rail_post),
        pair_words(&partial_pair.k_fast),
        u8::from(stored_nan.k_fast[0].is_nan()),
        word(overflow.k_fast[0]),
        word(silent.k_fast[0]),
    );
}

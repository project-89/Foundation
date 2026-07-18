//! Self-contained compiler harness for the versioned projected-pair adapter v2 patch.
//!
//! The candidate method, total counter successor, clear helper, and commit helper
//! are copied exactly from the v2 patch. The adjacent certificate requires the
//! marked blocks to occur byte-for-byte in that patch before compiling this file.
//! This harness is not the production crate and cannot establish integration.

#[derive(Clone, Copy, Debug, PartialEq, Eq)]
pub enum ProjectedPairReject {
    EmptyBatch,
    Shape,
    Bounds,
    ReverseMap,
    NonFiniteInput,
    SlowAsymmetry,
    FastAsymmetry,
    DeltaAsymmetry,
    NonFiniteIntermediate,
    VisibleTotalOutOfRails,
    ResidualNotRepresentable,
}

#[derive(Clone, Copy, Debug, PartialEq, Eq)]
pub enum ProjectedPairDisposition {
    Rejected(ProjectedPairReject),
    AppliedUnchanged { pairs: usize },
    AppliedChanged { pairs: usize, changed_pairs: usize },
}

impl ProjectedPairDisposition {
    #[inline]
    pub fn applied(self) -> bool {
        !matches!(self, Self::Rejected(_))
    }

    #[inline]
    pub fn changed(self) -> bool {
        matches!(self, Self::AppliedChanged { .. })
    }
}

#[derive(Clone)]
struct CouplingField {
    k_slow: Vec<f32>,
    k_fast: Vec<f32>,
    k_succ: Vec<f32>,
    n_edges: usize,
    k_min: f32,
    k_max: f32,
}

impl CouplingField {
    fn uniform(n_edges: usize, initial_fast: f32) -> Self {
        Self {
            k_slow: vec![0.0; n_edges],
            k_fast: vec![initial_fast; n_edges],
            k_succ: vec![0.75; n_edges],
            n_edges,
            k_min: 0.0,
            k_max: 10.0,
        }
    }

// FOUNDATION-PAIR-ADAPTER-METHOD-BEGIN
    pub fn apply_projected_reciprocal_batch(
        &mut self,
        active_edges: usize,
        reverse: &[u32],
        deltas: &[f32],
    ) -> ProjectedPairDisposition {
        use ProjectedPairDisposition::{AppliedChanged, AppliedUnchanged, Rejected};
        use ProjectedPairReject::*;

        if active_edges == 0 {
            return Rejected(EmptyBatch);
        }
        if active_edges > self.n_edges
            || active_edges > self.k_slow.len()
            || active_edges > self.k_fast.len()
            || active_edges > reverse.len()
            || active_edges > deltas.len()
        {
            return Rejected(Shape);
        }
        if !self.k_min.is_finite()
            || !self.k_max.is_finite()
            || self.k_min >= self.k_max
        {
            return Rejected(Bounds);
        }

        let mut owned = vec![false; active_edges];
        let mut plans: Vec<(usize, usize, f32, bool)> =
            Vec::with_capacity(active_edges / 2);

        for edge in 0..active_edges {
            if owned[edge] {
                continue;
            }
            let reverse_edge = reverse[edge] as usize;
            if reverse_edge >= active_edges
                || reverse_edge == edge
                || reverse[reverse_edge] as usize != edge
                || owned[reverse_edge]
            {
                return Rejected(ReverseMap);
            }

            let slow = self.k_slow[edge];
            let reverse_slow = self.k_slow[reverse_edge];
            let fast = self.k_fast[edge];
            let reverse_fast = self.k_fast[reverse_edge];
            let delta = deltas[edge];
            let reverse_delta = deltas[reverse_edge];
            if !slow.is_finite()
                || !reverse_slow.is_finite()
                || !fast.is_finite()
                || !reverse_fast.is_finite()
                || !delta.is_finite()
                || !reverse_delta.is_finite()
            {
                return Rejected(NonFiniteInput);
            }
            if slow.to_bits() != reverse_slow.to_bits() {
                return Rejected(SlowAsymmetry);
            }
            if fast.to_bits() != reverse_fast.to_bits() {
                return Rejected(FastAsymmetry);
            }
            if delta.to_bits() != reverse_delta.to_bits() {
                return Rejected(DeltaAsymmetry);
            }

            let updated_fast = fast + delta;
            let raw_total = slow + updated_fast;
            if !updated_fast.is_finite() || !raw_total.is_finite() {
                return Rejected(NonFiniteIntermediate);
            }
            let projected_total = raw_total.clamp(self.k_min, self.k_max);
            let planned_fast = projected_total - slow;
            let visible_post_total = slow + planned_fast;
            if !projected_total.is_finite()
                || !planned_fast.is_finite()
                || !visible_post_total.is_finite()
            {
                return Rejected(NonFiniteIntermediate);
            }
            if visible_post_total < self.k_min || visible_post_total > self.k_max {
                return Rejected(VisibleTotalOutOfRails);
            }
            if visible_post_total.to_bits() != projected_total.to_bits() {
                return Rejected(ResidualNotRepresentable);
            }

            let changed = planned_fast.to_bits() != fast.to_bits();
            plans.push((edge, reverse_edge, planned_fast, changed));
            owned[edge] = true;
            owned[reverse_edge] = true;
        }

        if owned.iter().any(|is_owned| !is_owned) {
            return Rejected(ReverseMap);
        }

        let changed_pairs = plans.iter().filter(|plan| plan.3).count();
        let pairs = plans.len();
        for (edge, reverse_edge, planned_fast, _) in plans {
            self.k_fast[edge] = planned_fast;
            self.k_fast[reverse_edge] = planned_fast;
        }

        if changed_pairs == 0 {
            AppliedUnchanged { pairs }
        } else {
            AppliedChanged {
                pairs,
                changed_pairs,
            }
        }
    }
// FOUNDATION-PAIR-ADAPTER-METHOD-END
}

// FOUNDATION-PAIR-ADAPTER-V2-COUNTER-BEGIN
#[inline]
fn ep_counter_next(value: u64) -> u64 {
    value.saturating_add(1)
}
// FOUNDATION-PAIR-ADAPTER-V2-COUNTER-END

#[derive(Clone)]
struct SparseGraph {
    reverse: Vec<u32>,
}

impl SparseGraph {
    fn build_reverse_edge_map(&self) -> Vec<u32> {
        self.reverse.clone()
    }
}

struct EpBoundary {
    graph: SparseGraph,
    coupling: CouplingField,
    ne_active: usize,
    ep_fired_edge: Vec<bool>,
    ep_fired_this_step: bool,
    ep_skips_phase: u64,
    ep_skips_gate: u64,
    ep_updates: u64,
    ep_write_rejections: u64,
    ep_last_write_disposition: Option<ProjectedPairDisposition>,
}

impl EpBoundary {
    fn new(coupling: CouplingField, reverse: Vec<u32>) -> Self {
        let ne_active = coupling.n_edges;
        Self {
            graph: SparseGraph { reverse },
            coupling,
            ne_active,
            ep_fired_edge: vec![false; ne_active],
            ep_fired_this_step: false,
            ep_skips_phase: 0,
            ep_skips_gate: 0,
            ep_updates: 0,
            ep_write_rejections: 0,
            ep_last_write_disposition: None,
        }
    }

// FOUNDATION-PAIR-ADAPTER-V2-CLEAR-BEGIN
    fn ep_clear_current_fire(&mut self) {
        let ne = self.ne_active;
        self.ep_fired_this_step = false;
        if self.ep_fired_edge.len() < ne {
            self.ep_fired_edge.resize(ne, false);
        }
        self.ep_fired_edge[..ne].fill(false);
    }
// FOUNDATION-PAIR-ADAPTER-V2-CLEAR-END

// FOUNDATION-PAIR-ADAPTER-V2-COMMIT-BEGIN
    fn ep_commit_projected_deltas(
        &mut self,
        deltas: &[f32],
    ) -> ProjectedPairDisposition {
        let ne = self.ne_active;
        self.ep_clear_current_fire();

        // Both bounded successors are total and computed before the substrate
        // call. Neither branch can panic or wrap after a successful write.
        let next_updates = ep_counter_next(self.ep_updates);
        let next_write_rejections = ep_counter_next(self.ep_write_rejections);

        let reverse = self.graph.build_reverse_edge_map();
        let disposition = self
            .coupling
            .apply_projected_reciprocal_batch(ne, &reverse, deltas);
        self.ep_last_write_disposition = Some(disposition);
        if disposition.applied() {
            self.ep_fired_edge[..ne].fill(true);
            self.ep_fired_this_step = true;
            self.ep_updates = next_updates;
        } else {
            self.ep_write_rejections = next_write_rejections;
        }
        disposition
    }
// FOUNDATION-PAIR-ADAPTER-V2-COMMIT-END

    fn prime_fire(&mut self) {
        let result = self.ep_commit_projected_deltas(&vec![0.0; self.ne_active]);
        assert!(result.applied());
    }

    fn early_exit_disabled_or_inactive(&mut self) {
        self.ep_clear_current_fire();
        self.ep_last_write_disposition = None;
    }

    fn early_exit_phase(&mut self) {
        self.ep_clear_current_fire();
        self.ep_last_write_disposition = None;
        let next_phase_skips = ep_counter_next(self.ep_skips_phase);
        self.ep_skips_phase = next_phase_skips;
    }

    fn early_exit_gate(&mut self) {
        self.ep_clear_current_fire();
        self.ep_last_write_disposition = None;
        let next_gate_skips = ep_counter_next(self.ep_skips_gate);
        self.ep_skips_gate = next_gate_skips;
    }
}

fn disposition_code(disposition: ProjectedPairDisposition) -> String {
    match disposition {
        ProjectedPairDisposition::Rejected(reason) => format!("R:{reason:?}"),
        ProjectedPairDisposition::AppliedUnchanged { pairs } => format!("U:{pairs}"),
        ProjectedPairDisposition::AppliedChanged {
            pairs,
            changed_pairs,
        } => format!("C:{pairs}:{changed_pairs}"),
    }
}

fn words(values: &[f32]) -> String {
    values
        .iter()
        .map(|value| format!("{:08x}", value.to_bits()))
        .collect::<Vec<_>>()
        .join(",")
}

fn unchanged(before: &[u32], after: &[f32]) -> u8 {
    u8::from(
        before
            .iter()
            .zip(after)
            .all(|(word, value)| *word == value.to_bits()),
    )
}

fn main() {
    let reverse2 = [1, 0];

    let mut safe = CouplingField::uniform(4, 0.5);
    safe.k_max = 1.0;
    let safe_slow = safe.k_slow.clone();
    let safe_succ = safe.k_succ.clone();
    let safe_bounds = (safe.k_min.to_bits(), safe.k_max.to_bits(), safe.n_edges);
    let safe_result = safe.apply_projected_reciprocal_batch(
        4,
        &[1, 0, 3, 2],
        &[-0.125, -0.125, 0.75, 0.75],
    );
    let write_set = u8::from(
        safe.k_slow == safe_slow
            && safe.k_succ == safe_succ
            && (safe.k_min.to_bits(), safe.k_max.to_bits(), safe.n_edges) == safe_bounds,
    );

    let mut no_change = CouplingField::uniform(2, 0.5);
    let no_change_result =
        no_change.apply_projected_reciprocal_batch(2, &reverse2, &[0.0, 0.0]);

    let mut huge = CouplingField::uniform(2, -1.0e30);
    huge.k_min = 0.5;
    huge.k_max = 1.0;
    huge.k_slow.fill(1.0e30);
    let huge_before = huge.k_fast.iter().map(|value| value.to_bits()).collect::<Vec<_>>();
    let huge_result =
        huge.apply_projected_reciprocal_batch(2, &reverse2, &[0.0, 0.0]);

    let mut late_huge = CouplingField::uniform(4, 0.5);
    late_huge.k_min = 0.5;
    late_huge.k_max = 1.0;
    late_huge.k_slow[2..4].fill(1.0e30);
    late_huge.k_fast[2..4].fill(-1.0e30);
    let late_huge_before = late_huge
        .k_fast
        .iter()
        .map(|value| value.to_bits())
        .collect::<Vec<_>>();
    let late_huge_result = late_huge.apply_projected_reciprocal_batch(
        4,
        &[1, 0, 3, 2],
        &[0.25, 0.25, 0.0, 0.0],
    );

    let mut lower = CouplingField::uniform(2, 0.75);
    lower.k_min = 0.5;
    lower.k_max = 1.0;
    let lower_result =
        lower.apply_projected_reciprocal_batch(2, &reverse2, &[-0.5, -0.5]);

    let mut upper = CouplingField::uniform(2, 0.75);
    upper.k_min = 0.5;
    upper.k_max = 1.0;
    let upper_result =
        upper.apply_projected_reciprocal_batch(2, &reverse2, &[0.5, 0.5]);

    let mut in_rail_inexact = CouplingField::uniform(2, 0.0);
    in_rail_inexact.k_min = 0.5;
    in_rail_inexact.k_max = 1.0;
    in_rail_inexact.k_slow.fill(f32::from_bits(0xbf34_6593));
    let in_rail_before = in_rail_inexact
        .k_fast
        .iter()
        .map(|value| value.to_bits())
        .collect::<Vec<_>>();
    let in_rail_result =
        in_rail_inexact.apply_projected_reciprocal_batch(2, &reverse2, &[0.0, 0.0]);

    let mut rail = CouplingField::uniform(2, 0.5);
    rail.k_fast = vec![20.0, 30.0];
    let rail_before = rail.k_fast.iter().map(|value| value.to_bits()).collect::<Vec<_>>();
    let rail_result =
        rail.apply_projected_reciprocal_batch(2, &reverse2, &[-15.0, -15.0]);

    let mut slow_asym = CouplingField::uniform(2, 0.5);
    slow_asym.k_slow[1] = 0.25;
    let slow_result =
        slow_asym.apply_projected_reciprocal_batch(2, &reverse2, &[0.0, 0.0]);

    let mut delta_asym = CouplingField::uniform(2, 0.5);
    let delta_result =
        delta_asym.apply_projected_reciprocal_batch(2, &reverse2, &[-0.125, -0.25]);

    let mut signed_zero = CouplingField::uniform(2, 0.5);
    let signed_zero_result =
        signed_zero.apply_projected_reciprocal_batch(2, &reverse2, &[0.0, -0.0]);

    let mut late = CouplingField::uniform(4, 0.5);
    let late_before = late.k_fast.iter().map(|value| value.to_bits()).collect::<Vec<_>>();
    let late_result = late.apply_projected_reciprocal_batch(
        4,
        &[1, 0, 3, 2],
        &[-0.125, -0.125, 0.25, f32::NAN],
    );

    let mut stored_nan = CouplingField::uniform(2, 0.5);
    stored_nan.k_fast.fill(f32::from_bits(0x7fc0_1234));
    let stored_nan_result =
        stored_nan.apply_projected_reciprocal_batch(2, &reverse2, &[0.0, 0.0]);

    let mut overflow = CouplingField::uniform(2, f32::MAX);
    let overflow_before = overflow.k_fast.iter().map(|value| value.to_bits()).collect::<Vec<_>>();
    let overflow_result = overflow.apply_projected_reciprocal_batch(
        2,
        &reverse2,
        &[f32::MAX, f32::MAX],
    );

    let mut bad_reverse = CouplingField::uniform(2, 0.5);
    let bad_reverse_result = bad_reverse.apply_projected_reciprocal_batch(
        2,
        &[u32::MAX, 0],
        &[0.0, 0.0],
    );

    let mut shape = CouplingField::uniform(2, 0.5);
    let shape_result = shape.apply_projected_reciprocal_batch(2, &reverse2, &[0.0]);

    let mut bounds = CouplingField::uniform(2, 0.5);
    bounds.k_max = 0.0;
    let bounds_result =
        bounds.apply_projected_reciprocal_batch(2, &reverse2, &[0.0, 0.0]);

    let mut telemetry = EpBoundary::new(CouplingField::uniform(2, 0.5), reverse2.to_vec());
    let telemetry_reject = telemetry.ep_commit_projected_deltas(&[-0.125, f32::NAN]);
    let reject_observation = format!(
        "{}:{}:{}:{}",
        disposition_code(telemetry_reject),
        u8::from(telemetry.ep_fired_this_step),
        telemetry.ep_updates,
        telemetry.ep_write_rejections,
    );
    let telemetry_apply = telemetry.ep_commit_projected_deltas(&[-0.125, -0.125]);
    let apply_observation = format!(
        "{}:{}:{}:{}:{}",
        disposition_code(telemetry_apply),
        u8::from(telemetry.ep_fired_this_step),
        telemetry.ep_updates,
        telemetry.ep_write_rejections,
        words(&telemetry.coupling.k_fast),
    );

    let mut disabled_exit =
        EpBoundary::new(CouplingField::uniform(2, 0.5), reverse2.to_vec());
    disabled_exit.prime_fire();
    disabled_exit.early_exit_disabled_or_inactive();
    let disabled_observation = format!(
        "{}:{}:{}",
        u8::from(disabled_exit.ep_fired_this_step),
        u8::from(disabled_exit.ep_fired_edge.iter().all(|fired| !*fired)),
        u8::from(disabled_exit.ep_last_write_disposition.is_none()),
    );

    let mut phase_exit = EpBoundary::new(CouplingField::uniform(2, 0.5), reverse2.to_vec());
    phase_exit.prime_fire();
    phase_exit.early_exit_phase();
    let phase_observation = format!(
        "{}:{}:{}:{}",
        u8::from(phase_exit.ep_fired_this_step),
        u8::from(phase_exit.ep_fired_edge.iter().all(|fired| !*fired)),
        u8::from(phase_exit.ep_last_write_disposition.is_none()),
        phase_exit.ep_skips_phase,
    );

    let mut gate_exit = EpBoundary::new(CouplingField::uniform(2, 0.5), reverse2.to_vec());
    gate_exit.prime_fire();
    gate_exit.early_exit_gate();
    let gate_observation = format!(
        "{}:{}:{}:{}",
        u8::from(gate_exit.ep_fired_this_step),
        u8::from(gate_exit.ep_fired_edge.iter().all(|fired| !*fired)),
        u8::from(gate_exit.ep_last_write_disposition.is_none()),
        gate_exit.ep_skips_gate,
    );

    let mut update_counter =
        EpBoundary::new(CouplingField::uniform(2, 0.5), reverse2.to_vec());
    update_counter.ep_updates = u64::MAX - 1;
    let update_first = update_counter.ep_commit_projected_deltas(&[0.125, 0.125]);
    let update_at_max = update_counter.ep_updates;
    let update_first_fast = update_counter.coupling.k_fast[0].to_bits();
    let update_second = update_counter.ep_commit_projected_deltas(&[0.125, 0.125]);
    let update_boundary = format!(
        "{}:{}:{}:{}:{}",
        u8::from(update_first.applied()),
        update_at_max,
        u8::from(update_second.applied()),
        update_counter.ep_updates,
        u8::from(update_counter.coupling.k_fast[0].to_bits() != update_first_fast),
    );

    let mut rejection_counter =
        EpBoundary::new(CouplingField::uniform(2, 0.5), reverse2.to_vec());
    rejection_counter.ep_write_rejections = u64::MAX - 1;
    let rejection_before = rejection_counter
        .coupling
        .k_fast
        .iter()
        .map(|value| value.to_bits())
        .collect::<Vec<_>>();
    let rejection_first =
        rejection_counter.ep_commit_projected_deltas(&[f32::NAN, f32::NAN]);
    let rejection_at_max = rejection_counter.ep_write_rejections;
    let rejection_second =
        rejection_counter.ep_commit_projected_deltas(&[f32::NAN, f32::NAN]);
    let rejection_boundary = format!(
        "{}:{}:{}:{}:{}",
        u8::from(!rejection_first.applied()),
        rejection_at_max,
        u8::from(!rejection_second.applied()),
        rejection_counter.ep_write_rejections,
        unchanged(&rejection_before, &rejection_counter.coupling.k_fast),
    );

    let mut phase_counter =
        EpBoundary::new(CouplingField::uniform(2, 0.5), reverse2.to_vec());
    phase_counter.ep_skips_phase = u64::MAX - 1;
    phase_counter.prime_fire();
    phase_counter.early_exit_phase();
    let phase_at_max = phase_counter.ep_skips_phase;
    phase_counter.prime_fire();
    phase_counter.early_exit_phase();
    let phase_boundary = format!(
        "{}:{}:{}",
        phase_at_max,
        phase_counter.ep_skips_phase,
        u8::from(
            !phase_counter.ep_fired_this_step
                && phase_counter.ep_fired_edge.iter().all(|fired| !*fired)
        ),
    );

    let mut gate_counter =
        EpBoundary::new(CouplingField::uniform(2, 0.5), reverse2.to_vec());
    gate_counter.ep_skips_gate = u64::MAX - 1;
    gate_counter.prime_fire();
    gate_counter.early_exit_gate();
    let gate_at_max = gate_counter.ep_skips_gate;
    gate_counter.prime_fire();
    gate_counter.early_exit_gate();
    let gate_boundary = format!(
        "{}:{}:{}",
        gate_at_max,
        gate_counter.ep_skips_gate,
        u8::from(
            !gate_counter.ep_fired_this_step
                && gate_counter.ep_fired_edge.iter().all(|fired| !*fired)
        ),
    );

    println!(
        "PAIR-ADAPTER-WITNESS-V2 safe={} safe_fast={} unchanged={} huge={}:{} late_huge={}:{} lower={}:{} upper={}:{} in_rail={}:{} rail={}:{} slow={} delta={} signed_zero={} late={}:{} stored_nan={}:{} overflow={}:{} reverse={} shape={} bounds={} write_set={} telemetry_reject={} telemetry_apply={} early_disabled={} early_phase={} early_gate={} counter_update={} counter_rejection={} counter_phase={} counter_gate={}",
        disposition_code(safe_result),
        words(&safe.k_fast),
        disposition_code(no_change_result),
        disposition_code(huge_result),
        unchanged(&huge_before, &huge.k_fast),
        disposition_code(late_huge_result),
        unchanged(&late_huge_before, &late_huge.k_fast),
        disposition_code(lower_result),
        words(&lower.k_fast),
        disposition_code(upper_result),
        words(&upper.k_fast),
        disposition_code(in_rail_result),
        unchanged(&in_rail_before, &in_rail_inexact.k_fast),
        disposition_code(rail_result),
        unchanged(&rail_before, &rail.k_fast),
        disposition_code(slow_result),
        disposition_code(delta_result),
        disposition_code(signed_zero_result),
        disposition_code(late_result),
        unchanged(&late_before, &late.k_fast),
        disposition_code(stored_nan_result),
        u8::from(stored_nan.k_fast.iter().all(|value| value.is_nan())),
        disposition_code(overflow_result),
        unchanged(&overflow_before, &overflow.k_fast),
        disposition_code(bad_reverse_result),
        disposition_code(shape_result),
        disposition_code(bounds_result),
        write_set,
        reject_observation,
        apply_observation,
        disabled_observation,
        phase_observation,
        gate_observation,
        update_boundary,
        rejection_boundary,
        phase_boundary,
        gate_boundary,
    );
}

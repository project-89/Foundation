//! Self-contained compiler harness for the apply-ready projected-pair adapter patch.
//!
//! The candidate method and EP commit helper are copied exactly from
//! `engine_projected_pair_adapter.patch`. The adjacent certificate requires the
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
            ep_updates: 0,
            ep_write_rejections: 0,
            ep_last_write_disposition: None,
        }
    }

// FOUNDATION-PAIR-ADAPTER-HELPER-BEGIN
    fn ep_commit_projected_deltas(
        &mut self,
        deltas: &[f32],
    ) -> ProjectedPairDisposition {
        let ne = self.ne_active;
        self.ep_fired_this_step = false;
        if self.ep_fired_edge.len() < ne {
            self.ep_fired_edge.resize(ne, false);
        }
        self.ep_fired_edge[..ne].fill(false);

        let reverse = self.graph.build_reverse_edge_map();
        let disposition = self
            .coupling
            .apply_projected_reciprocal_batch(ne, &reverse, deltas);
        self.ep_last_write_disposition = Some(disposition);
        if disposition.applied() {
            self.ep_fired_edge[..ne].fill(true);
            self.ep_fired_this_step = true;
            self.ep_updates += 1;
        } else {
            self.ep_write_rejections += 1;
        }
        disposition
    }
// FOUNDATION-PAIR-ADAPTER-HELPER-END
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

    println!(
        "PAIR-ADAPTER-WITNESS-V1 safe={} safe_fast={} unchanged={} rail={}:{} slow={} delta={} signed_zero={} late={}:{} stored_nan={}:{} overflow={}:{} reverse={} shape={} bounds={} write_set={} telemetry_reject={} telemetry_apply={}",
        disposition_code(safe_result),
        words(&safe.k_fast),
        disposition_code(no_change_result),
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
    );
}

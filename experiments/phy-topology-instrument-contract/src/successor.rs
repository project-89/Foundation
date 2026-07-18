//! Exact finite signed-preimage estimator candidate.
//!
//! This is a combinatorial integer algorithm. No statement here connects it
//! to continuum topology or a physical particle.

#[derive(Clone, Debug, PartialEq, Eq)]
pub struct OrientedCell {
    pub vertices: [u32; 4],
    pub coefficient: i8,
}

#[derive(Clone, Debug, PartialEq, Eq)]
pub struct PreimageTerm {
    pub source_index: u32,
    pub mapped: [u32; 4],
    pub degenerate: bool,
    pub permutation_sign: i8,
    pub contribution: i64,
}

#[derive(Clone, Debug, PartialEq, Eq)]
pub struct DegreeTrace {
    pub terms: Vec<PreimageTerm>,
    pub degree: i64,
}

fn permutation_sign(mapped: [u32; 4], selected: [u32; 4]) -> Option<i8> {
    let mut positions = [0_usize; 4];
    for (index, value) in mapped.iter().enumerate() {
        let position = selected.iter().position(|candidate| candidate == value)?;
        positions[index] = position;
    }
    if positions
        .iter()
        .enumerate()
        .any(|(i, p)| positions[..i].contains(p))
    {
        return None;
    }
    let mut inversions = 0_u32;
    for i in 0..4 {
        for j in (i + 1)..4 {
            if positions[i] > positions[j] {
                inversions += 1;
            }
        }
    }
    Some(if inversions.is_multiple_of(2) { 1 } else { -1 })
}

/// Compute an exact signed-preimage sum for one selected oriented target cell.
///
/// This function is compile-only in the present lifecycle stage.
pub fn signed_preimage_degree(
    source: &[OrientedCell],
    vertex_map: &[u32],
    selected: &OrientedCell,
) -> Result<DegreeTrace, String> {
    if !matches!(selected.coefficient, -1 | 1) {
        return Err("selected coefficient must be +/-1".to_owned());
    }
    let mut terms = Vec::with_capacity(source.len());
    let mut degree = 0_i64;
    for (source_index, cell) in source.iter().enumerate() {
        if !matches!(cell.coefficient, -1 | 1) {
            return Err("source coefficient must be +/-1".to_owned());
        }
        let mut mapped = [0_u32; 4];
        for (slot, vertex) in cell.vertices.iter().enumerate() {
            mapped[slot] = *vertex_map
                .get(*vertex as usize)
                .ok_or_else(|| "source vertex outside simplicial map".to_owned())?;
        }
        let sign = permutation_sign(mapped, selected.vertices);
        let contribution = sign
            .map(|value| {
                i64::from(cell.coefficient) * i64::from(selected.coefficient) * i64::from(value)
            })
            .unwrap_or(0);
        degree = degree
            .checked_add(contribution)
            .ok_or_else(|| "degree sum overflow".to_owned())?;
        terms.push(PreimageTerm {
            source_index: source_index as u32,
            mapped,
            degenerate: sign.is_none(),
            permutation_sign: sign.unwrap_or(0),
            contribution,
        });
    }
    Ok(DegreeTrace { terms, degree })
}

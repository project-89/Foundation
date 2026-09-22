//! Graph topology primitives.
//!
//! Sparse graphs for lattice physics. The diamond bipartite lattice (z=4)
//! is the canonical topology for the coherence lattice, but any sparse
//! graph is supported.
//!
//! ## Diamond Lattice
//!
//! The 3D diamond lattice has two sublattices (A, B) with z=4 bonds per site.
//! For L³ unit cells: 2L³ sites, 4L³ bonds.
//!
//! For sequence-position graphs (Living Mind L0): z=4 per position,
//! local {i-1, i+1} + skip connections {i±stride}.

use serde::{Deserialize, Serialize};

/// Sparse graph in CSR-like format optimized for per-edge iteration.
#[derive(Clone, Debug, Serialize, Deserialize)]
pub struct SparseGraph {
    /// Number of nodes
    pub n_nodes: usize,
    /// Number of directed edges (each undirected edge stored twice)
    pub n_edges: usize,
    /// Source node for each edge
    pub src: Vec<u32>,
    /// Destination node for each edge
    pub dst: Vec<u32>,
    /// Offset into src/dst for each node's outgoing edges
    pub row_ptr: Vec<u32>,
    /// Optional: sublattice assignment (0=A, 1=B for bipartite)
    pub sublattice: Option<Vec<u8>>,
}

impl SparseGraph {
    /// Create an empty graph with N nodes and no edges.
    pub fn empty(n_nodes: usize) -> Self {
        Self {
            n_nodes,
            n_edges: 0,
            src: Vec::new(),
            dst: Vec::new(),
            row_ptr: vec![0; n_nodes + 1],
            sublattice: None,
        }
    }

    /// Build from edge list. Edges are undirected (stored both directions).
    pub fn from_edges(n_nodes: usize, edges: &[(u32, u32)]) -> Self {
        // Count degree per node
        let mut degree = vec![0u32; n_nodes];
        for &(i, j) in edges {
            degree[i as usize] += 1;
            degree[j as usize] += 1;
        }

        // Build row_ptr (prefix sum of degrees)
        let mut row_ptr = vec![0u32; n_nodes + 1];
        for i in 0..n_nodes {
            row_ptr[i + 1] = row_ptr[i] + degree[i];
        }
        let n_edges = row_ptr[n_nodes] as usize;

        // Fill src/dst
        let mut src = vec![0u32; n_edges];
        let mut dst = vec![0u32; n_edges];
        let mut offset = row_ptr[..n_nodes].to_vec();
        for &(i, j) in edges {
            let idx_i = offset[i as usize] as usize;
            src[idx_i] = i;
            dst[idx_i] = j;
            offset[i as usize] += 1;

            let idx_j = offset[j as usize] as usize;
            src[idx_j] = j;
            dst[idx_j] = i;
            offset[j as usize] += 1;
        }

        Self {
            n_nodes,
            n_edges,
            src,
            dst,
            row_ptr,
            sublattice: None,
        }
    }

    /// Degree of node i.
    #[inline]
    pub fn degree(&self, i: usize) -> usize {
        (self.row_ptr[i + 1] - self.row_ptr[i]) as usize
    }

    /// Iterator over neighbors of node i: yields (edge_idx, neighbor_node).
    #[inline]
    pub fn neighbors(&self, i: usize) -> impl Iterator<Item = (usize, u32)> + '_ {
        let start = self.row_ptr[i] as usize;
        let end = self.row_ptr[i + 1] as usize;
        (start..end).map(move |e| (e, self.dst[e]))
    }

    /// Number of undirected edges (n_edges / 2).
    pub fn n_undirected_edges(&self) -> usize {
        self.n_edges / 2
    }

    /// Maximum degree across all nodes.
    pub fn max_degree(&self) -> usize {
        (0..self.n_nodes).map(|i| self.degree(i)).max().unwrap_or(0)
    }

    /// Mean degree.
    pub fn mean_degree(&self) -> f64 {
        if self.n_nodes == 0 {
            return 0.0;
        }
        self.n_edges as f64 / self.n_nodes as f64
    }

    /// Build reverse-edge map: for directed edge e (src→dst),
    /// reverse_edge[e] is the index of the edge (dst→src).
    /// Returns None if the graph is not symmetric.
    pub fn build_reverse_edge_map(&self) -> Vec<u32> {
        let ne = self.n_edges;
        let mut rev = vec![u32::MAX; ne];
        for e in 0..ne {
            if rev[e] != u32::MAX {
                continue;
            }
            let i = self.src[e] as usize;
            let j = self.dst[e] as usize;
            // Find the reverse edge j→i in j's neighbor list
            let start = self.row_ptr[j] as usize;
            let end = self.row_ptr[j + 1] as usize;
            for e2 in start..end {
                if self.dst[e2] as usize == i {
                    rev[e] = e2 as u32;
                    rev[e2] = e as u32;
                    break;
                }
            }
        }
        rev
    }
}

/// 1D Diamond graph for sequence positions (Living Mind L0 attention).
///
/// Each position i connects to:
/// - Local neighbors: i-1, i+1 (when they exist)
/// - Skip connections: i-stride, i+stride (when they exist)
///
/// Total: z ≤ 4 per position. Boundary positions have fewer.
#[derive(Clone, Debug, Serialize, Deserialize)]
pub struct DiamondGraph;

impl DiamondGraph {
    /// Build a 1D diamond graph for T sequence positions.
    ///
    /// `stride` controls the skip connection length (default: T/4 or 16).
    /// Returns z ≤ 4 edges per position.
    pub fn sequence_1d(t: usize, stride: Option<usize>) -> SparseGraph {
        let stride = stride.unwrap_or_else(|| (t / 4).max(2).min(64));
        let mut edges = Vec::new();

        for i in 0..t {
            let i = i as u32;
            // Local: i → i+1
            if (i + 1) < t as u32 {
                edges.push((i, i + 1));
            }
            // Skip: i → i+stride
            if (i as usize + stride) < t {
                edges.push((i, i + stride as u32));
            }
        }

        SparseGraph::from_edges(t, &edges)
    }

    /// Build a 3D diamond lattice with L³ unit cells.
    ///
    /// Two sublattices (A, B) with z=4 bonds per site.
    /// Total: 2L³ sites, 4L³ bonds.
    pub fn cubic_3d(l: usize) -> SparseGraph {
        let n_sites = 2 * l * l * l;
        let mut edges = Vec::new();
        let mut sublattice = vec![0u8; n_sites];

        // Diamond lattice: FCC + 2-atom basis
        // A sites at (0,0,0) + FCC translations
        // B sites at (1/4, 1/4, 1/4) + FCC translations
        // Each A connects to 4 B neighbors and vice versa.
        for ix in 0..l {
            for iy in 0..l {
                for iz in 0..l {
                    let cell = ix * l * l + iy * l + iz;
                    let a = (2 * cell) as u32;       // A sublattice site
                    let b = (2 * cell + 1) as u32;   // B sublattice site

                    sublattice[a as usize] = 0;
                    sublattice[b as usize] = 1;

                    // A→B bond within same cell
                    edges.push((a, b));

                    // A→B bonds to neighboring cells (PBC)
                    // B site in cell (ix-1, iy, iz)
                    let cx = if ix == 0 { l - 1 } else { ix - 1 };
                    let b1 = (2 * (cx * l * l + iy * l + iz) + 1) as u32;
                    edges.push((a, b1));

                    // B site in cell (ix, iy-1, iz)
                    let cy = if iy == 0 { l - 1 } else { iy - 1 };
                    let b2 = (2 * (ix * l * l + cy * l + iz) + 1) as u32;
                    edges.push((a, b2));

                    // B site in cell (ix, iy, iz-1)
                    let cz = if iz == 0 { l - 1 } else { iz - 1 };
                    let b3 = (2 * (ix * l * l + iy * l + cz) + 1) as u32;
                    edges.push((a, b3));
                }
            }
        }

        let mut graph = SparseGraph::from_edges(n_sites, &edges);
        graph.sublattice = Some(sublattice);
        graph
    }
}

#[cfg(test)]
mod tests {
    use super::*;

    #[test]
    fn test_sequence_1d_z4() {
        let g = DiamondGraph::sequence_1d(64, Some(16));
        assert_eq!(g.n_nodes, 64);
        // Interior nodes should have z=4 (left, right, skip-left, skip-right)
        assert_eq!(g.degree(32), 4);
        // First node: right + skip-right = 2
        assert_eq!(g.degree(0), 2);
    }

    #[test]
    fn test_cubic_3d_z4() {
        let g = DiamondGraph::cubic_3d(4);
        assert_eq!(g.n_nodes, 2 * 4 * 4 * 4); // 128 sites
        // Every site should have exactly z=4 (PBC)
        for i in 0..g.n_nodes {
            assert_eq!(g.degree(i), 4, "node {} has degree {}", i, g.degree(i));
        }
    }

    #[test]
    fn test_cubic_3d_bipartite() {
        let g = DiamondGraph::cubic_3d(4);
        let sub = g.sublattice.as_ref().unwrap();
        // Every edge should connect A↔B
        for e in 0..g.n_edges {
            let s = sub[g.src[e] as usize];
            let d = sub[g.dst[e] as usize];
            assert_ne!(s, d, "edge {} connects same sublattice", e);
        }
    }

    #[test]
    fn test_empty_graph() {
        let g = SparseGraph::empty(10);
        assert_eq!(g.n_nodes, 10);
        assert_eq!(g.n_edges, 0);
        assert_eq!(g.degree(5), 0);
    }

    #[test]
    fn test_mean_degree() {
        let g = DiamondGraph::cubic_3d(4);
        assert!((g.mean_degree() - 4.0).abs() < 1e-10);
    }
}

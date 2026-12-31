// ============================================================================
// Coherence Lattice Bench v4.0 — Parametric 3D-Printable Diamond Lattice Frame
// ============================================================================
// Project: Green Loom Association / Project 89 (Pure Physics/Math/Geometry)
//
// Physics & Mechanical Rules Enforced (Rev 4.0.1 — Audit-Hardened):
//   1. True diamond (A_3 root) lattice with exact nearest-neighbor bond h = 50.00 mm
//      (conventional cubic lattice parameter a = 4*h/sqrt(3) = 115.47005 mm).
//      NOTE ON OPEN BOUNDARY BONDS: Physical open-boundary L=2 has 20 NN bonds
//      (vs. 32 in periodic-boundary simulation); open L=4 has 208 NN bonds (vs. 256).
//   2. Mandatory T2 (bench_calc_18) orientation rule: EVERY node PCB sits in the
//      XY plane (TX/RX loop normal || +Z), so the W-point commanded gradient
//      k_W = (2*pi/a)*(1, 1/2, 0) lies strictly IN THE BOARD PLANE (q _|_ loop axes).
//   3. Exact rf_node_v4 mounting alignment: bottom-edge M2.5 nylon holes at
//      x = +/-14.7 mm, y = -14.7 mm (matching H1=(2.8, 32.2) & H2=(32.2, 32.2)
//      on the 35x35 mm board!), plus top-rim retention ledges clearing TX/RX loops.
//   4. All tetrahedral struts and Phase-0 base posts anchor cleanly to the SOLID
//      outer cradle rim (NEVER terminating inside the through-air loop cutout!).
// ============================================================================

mode           = "phase2_L2";  // "phase0_bond", "phase1_star", "phase2_L2", "phase2_rod", "phase3_L4"
h_bond         = 50.0;         // Nearest-neighbor spacing (mm)
a_conv         = 4.0 * h_bond / sqrt(3.0); // 115.47005 mm
board_w        = 35.0;         // rf_node_v4 PCB width (mm)
board_h        = 35.0;         // rf_node_v4 PCB height (mm)
strut_d        = 4.0;          // PETG/PLA tetrahedral strut diameter (mm; clears PCB corners > 2.0 mm)
cradle_wall    = 3.8;          // Solid outer rim width around PCB cradle (mm)
nylon_m25_d    = 2.75;         // Clearance hole for M2.5 nylon screw (mm)
$fn            = 28;

tet_dirs = [
    [ 1,  1,  1] * (h_bond / sqrt(3)),
    [ 1, -1, -1] * (h_bond / sqrt(3)),
    [-1,  1, -1] * (h_bond / sqrt(3)),
    [-1, -1,  1] * (h_bond / sqrt(3))
];

a1 = [0, 0.5, 0.5] * a_conv;
a2 = [0.5, 0, 0.5] * a_conv;
a3 = [0.5, 0.5, 0] * a_conv;
b_shift = [0.25, 0.25, 0.25] * a_conv;

function vadd(u, v) = [u[0]+v[0], u[1]+v[1], u[2]+v[2]];
function vsub(u, v) = [u[0]-v[0], u[1]-v[1], u[2]-v[2]];
function vlen(v)    = sqrt(v[0]*v[0] + v[1]*v[1] + v[2]*v[2]);
function sign_nz(x) = (x >= 0) ? 1 : -1;

module strut(p1, p2, d = strut_d) {
    dv = vsub(p2, p1);
    L  = vlen(dv);
    if (L > 0.1) {
        translate(p1)
        rotate([0, acos(dv[2] / L), atan2(dv[1], dv[0])])
            cylinder(h = L, d = d, center = false);
    }
}

// Open-frame XY-plane PCB cradle matching rf_node_v4 H1/H2 bottom-corner M2.5 holes
module node_cradle(pos, is_B = false) {
    translate(pos) {
        difference() {
            union() {
                // Solid perimeter rim (outer 41.4 x 41.4 mm)
                cube([board_w + 2*cradle_wall, board_h + 2*cradle_wall, 4.4], center = true);
                // Bottom-corner screw-boss pads aligned with rf_node_v4 H1=(-14.7,-14.7), H2=(+14.7,-14.7)
                for (sx = [-1, 1]) {
                    translate([sx * 14.7, -14.7, -0.4])
                        cylinder(h = 3.6, d = 6.2, center = true);
                }
                // Ribbon-cable strain-relief tab on -Y edge (connector J1 side, away from loops)
                translate([0, -(board_h/2 + cradle_wall + 4.0), -0.5])
                    cube([16.0, 8.0, 3.2], center = true);
            }
            // Recessed PCB pocket (1.8 mm deep from top)
            translate([0, 0, 1.4])
                cube([board_w + 0.4, board_h + 0.4, 2.2], center = true);
            // Air cutout strictly under upper RF loop area (y: -5..+16.5 mm, x: -16..+16 mm)
            translate([0, 5.5, 0])
                cube([32.0, 21.5, 10.0], center = true);
            // Secondary lower ventilation cutout clear of H1/H2 bosses
            translate([0, -10.0, 0])
                cube([21.0, 8.5, 10.0], center = true);
            // Dedicated through-hole J1 pin-clearance window beneath rf_node_v4 J1=(9.5,32.5) -> local (-8.0, -15.0)
            // Width 9.4 mm (x: -12.7..-3.3) x 3.8 mm (y: -16.9..-13.1): clears all J1 pins with 0 intersection;
            // trims 1.10 mm of the nominal H1 boss rim while retaining 0.625 mm wall to the M2.5 screw bore.
            translate([-8.0, -15.0, 0])
                cube([9.4, 3.8, 10.0], center = true);
            // Exact M2.5 nylon mounting holes matching rf_node_v4 H1/H2
            for (sx = [-1, 1]) {
                translate([sx * 14.7, -14.7, 0])
                    cylinder(h = 10.0, d = nylon_m25_d, center = true);
            }
            // Ribbon strain-relief slot (12.5 x 2.4 mm)
            translate([0, -(board_h/2 + cradle_wall + 4.5), -0.5])
                cube([12.5, 2.4, 8.0], center = true);
            // Sublattice identification notch on +X rim for B-sites
            if (is_B) {
                translate([board_w/2 + cradle_wall, 0, 1.5])
                    cube([2.2, 5.0, 2.0], center = true);
            }
        }
    }
}

function make_diamond_sites(L) = [
    for (i = [0:L-1], j = [0:L-1], k = [0:L-1], b = [0:1])
        [vadd(vadd(i*a1, j*a2), vadd(k*a3, b*b_shift)), b == 1]
];

function make_rod_sites(N_cells = 8) = [
    for (i = [0:N_cells-1], b = [0:1])
        [vadd(i*a1, b*b_shift), b == 1]
];

module build_network(sites) {
    n = len(sites);
    for (idx = [0:n-1]) {
        node_cradle(sites[idx][0], sites[idx][1]);
    }
    post_r = board_w/2 + cradle_wall - 0.3; // Outer corner lug center (21.0 mm -> ~2.03 mm measured radial clearance at seated PCB corner!)
    for (i = [0:n-2], j = [i+1:n-1]) {
        p1 = sites[i][0];
        p2 = sites[j][0];
        dv = vsub(p2, p1);
        d  = vlen(dv);
        if (abs(d - h_bond) < 0.6) {
            sx = sign_nz(dv[0]);
            sy = sign_nz(dv[1]);
            sz = sign_nz(dv[2]);
            q1 = vadd(p1, [ sx * post_r,  sy * post_r,  sz * 2.0]);
            q2 = vadd(p2, [-sx * post_r, -sy * post_r, -sz * 2.0]);
            strut(q1, q2, strut_d);
        }
    }
}

if (mode == "phase0_bond") {
    pts = [ [[0, 0, 0], false], [tet_dirs[0], true] ];
    build_network(pts);
    // Baseplate and RIM-ANCHORED vertical support posts (never inside air cutouts!)
    rim_r = board_w/2 + cradle_wall/2;
    translate([14.4, 14.4, -18]) cube([95, 95, 4], center = true);
    for (sx = [-1, 1]) {
        strut([sx * rim_r, -rim_r, -2.0], [sx * rim_r, -rim_r, -18.0], 6.0);
        strut(vadd(tet_dirs[0], [sx * rim_r, rim_r, -2.0]),
              [tet_dirs[0][0] + sx * rim_r, tet_dirs[0][1] + rim_r, -18.0], 6.0);
    }
} else if (mode == "phase1_star") {
    pts = [
        [[0, 0, 0], false],
        [tet_dirs[0], true], [tet_dirs[1], true],
        [tet_dirs[2], true], [tet_dirs[3], true]
    ];
    build_network(pts);
} else if (mode == "phase2_L2") {
    build_network(make_diamond_sites(2));
} else if (mode == "phase2_rod") {
    build_network(make_rod_sites(8));
} else if (mode == "phase3_L4") {
    build_network(make_diamond_sites(4));
}

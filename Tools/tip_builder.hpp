#pragma once

#include "elastic_chain.hpp"
#include <cmath>
#include <stdexcept>
#include <string>
#include <vector>

// Blind, ideal heavy-atom templates. Lengths in angstroms and angles in degrees
// are rounded chemical assumptions. No conformer frequencies or archive data.
// The templates fix distal torsions and omit hydrogens, alternate protonation,
// crosslinks and environmental relaxation. They do not decide steric fit.
namespace tips {
struct Atom {
    std::string name;
    V pos;
};

namespace detail {
using elastic_chain::Plane;
using elastic_chain::rad;

inline char residue(int aa) {
    constexpr char alphabet[] = "ACDEFGHIKLMNPQRSTVWY";
    if (aa < 0 || aa >= 20) throw std::out_of_range("tip residue index");
    return alphabet[aa];
}

// Close the proline ring on the actual N. CD lies on the intersection of
// spheres around N and CG. Pucker the outward direction toward the opposite
// face from CG, so chi2 opposes chi1. For N-CA = 1.458 the resulting angles
// at CG, CD and N are about 104, 105 and 111 degrees respectively.
inline V proline_delta(V n, V a, V b, V g, double sign) {
    constexpr double nd = 1.47, gd = 1.50;
    const double d = norm(g-n);
    if (!(d > std::abs(nd-gd) && d < nd+gd))
        throw std::domain_error("cannot close proline ring");
    const V axis = (g-n)/d;
    const double h = (d*d + nd*nd - gd*gd)/(2*d);
    const V center = n + h*axis, away = center - (a+b)*.5;
    const V u = unit(away - dot(away,axis)*axis);
    return center + std::sqrt(nd*nd-h*h) *
        (std::cos(20*rad)*u - sign*std::sin(20*rad)*cross(axis,u));
}

// Local x follows CB->CG. Positive y is the CD1 (or ND1) side of
// the ring. Regular pentagons and hexagons neglect bond alternation.
inline void ring(std::vector<Atom>& atoms, char aa, const Plane& p) {
    const V g = p.origin;
    constexpr double half_height = .86602540378443865;
    if (aa == 'F' || aa == 'Y') {
        const V x = 1.39*p.axis, y = (1.39*half_height)*p.radial;
        atoms.push_back({"CD1", g + .5*x + y});
        atoms.push_back({"CD2", g + .5*x - y});
        atoms.push_back({"CE1", g + 1.5*x + y});
        atoms.push_back({"CE2", g + 1.5*x - y});
        atoms.push_back({"CZ", g + 2*x});
        if (aa == 'Y') atoms.push_back({"OH", g + (2*1.39 + 1.36)*p.axis});
        return;
    }
    const double length = aa == 'W' ? 1.39 : 1.36;
    const V x = length*p.axis, y = length*p.radial;
    const V d1 = g + std::cos(54*rad)*x + std::sin(54*rad)*y;
    const V d2 = g + std::cos(54*rad)*x - std::sin(54*rad)*y;
    const V edge = std::cos(18*rad)*x + std::sin(18*rad)*y;
    const V e2 = d2 + edge, e1 = e2 + y;
    atoms.push_back({aa == 'W' ? "CD1" : "ND1", d1});
    atoms.push_back({"CD2", d2});
    atoms.push_back({aa == 'W' ? "NE1" : "CE1", e1});
    atoms.push_back({aa == 'W' ? "CE2" : "NE2", e2});
    if (aa == 'H') return;

    // The second indole ring shares CD2--CE2 and extends away from CD1.
    const V outward = half_height*(std::sin(18*rad)*x - std::cos(18*rad)*y);
    atoms.push_back({"CE3", d2 - .5*edge + outward});
    atoms.push_back({"CZ2", e2 + .5*edge + outward});
    atoms.push_back({"CZ3", d2 + 2*outward});
    atoms.push_back({"CH2", e2 + 2*outward});
}
} // namespace detail

// Zero-based states. Chi1 varies fastest. For a symmetric terminal group
// sample only a half turn, so swapping equivalent atom names adds no state.
inline int states(int aa) {
    switch (detail::residue(aa)) {
    case 'G': case 'A': return 1;
    case 'P': return 2;
    case 'C': case 'S': case 'T': case 'V': return 3;
    case 'H': case 'N': case 'W': return 12;
    default: return 9;
    }
}

// Uses just N, CA and C, with the same local convention at either terminus.
// Returns CB and beyond in PDB naming order. Glycine has no side heavy atoms.
inline std::vector<Atom> build(const Row& bb, int aa, int state) {
    using elastic_chain::Plane;
    using elastic_chain::rad;
    const char code = detail::residue(aa);
    if (state < 0 || state >= states(aa)) throw std::out_of_range("tip state index");
    if (code == 'G') return {};

    const V n = bb[NIT], a = bb[CA], c = bb[CAR];
    if (!(norm(cross(n-a,c-a)) > 1.e-10))
        throw std::domain_error("degenerate tip backbone frame");
    const V b = code == 'P' ? Plane(c,n,a,-120*rad).place(1.53,103.5*rad)
                            : a + 1.53*elastic_chain::beta_ray(bb,false);
    std::vector<Atom> atoms;
    atoms.reserve(10);
    auto put = [&](const char* name, V pos) {
        atoms.push_back({name,pos});
        return pos;
    };
    put("CB",b);
    if (code == 'A') return atoms;
    if (code == 'P') {
        const double sign = state ? 1. : -1.;
        const V g = put("CG", Plane(n,a,b,sign*30*rad).place(1.50,104*rad));
        put("CD", detail::proline_delta(n,a,b,g,sign));
        return atoms;
    }

    constexpr double staggered[] = {-60,60,180};
    const double chi1 = staggered[state%3];
    const Plane beta(n,a,b,chi1*rad);
    // The negative offset gives the natural CB configurations of Ile and
    // Thr. Val and Leu use the opposite sign for their numbered methyls.
    switch (code) {
    case 'C': put("SG", beta.place(1.81,114*rad)); return atoms;
    case 'S': put("OG", beta.place(1.42,111*rad)); return atoms;
    case 'T':
        put("OG1", beta.place(1.43,109.5*rad));
        put("CG2", Plane(n,a,b,(chi1-120)*rad).place(1.52,111*rad));
        return atoms;
    case 'V':
        put("CG1", beta.place(1.52,111*rad));
        put("CG2", Plane(n,a,b,(chi1+122)*rad).place(1.52,111*rad));
        return atoms;
    }

    const int j = state/3;
    const double quarter_turn = -90 + 90*j;
    if (code == 'F' || code == 'Y' || code == 'H' || code == 'W') {
        const V g = put("CG", beta.place(1.50,114*rad));
        const double chi2 = code == 'F' || code == 'Y' ? -30 + 60*j : quarter_turn;
        detail::ring(atoms,code,Plane(a,b,g,chi2*rad));
        return atoms;
    }
    const V g = put(code == 'I' ? "CG1" : "CG", beta.place(1.52,code == 'I' ? 113*rad : 114*rad));
    if (code == 'D' || code == 'N' || code == 'E' || code == 'Q') {
        const bool long_side = code == 'E' || code == 'Q';
        const bool amide = code == 'N' || code == 'Q';
        const V d = long_side ? put("CD", Plane(a,b,g,staggered[j]*rad).place(1.52,113*rad)) : g;
        // Terminal carboxylate/amide is trigonal. Fix chi3 at 90 for E/Q
        // to keep both branches out of the CB-CG-CD plane.
        const Plane end = long_side ? Plane(b,g,d,90*rad)
                                    : Plane(a,b,g,(amide ? quarter_turn : -60 + 60*j)*rad);
        put(long_side ? "OE1" : "OD1", end.place(amide ? 1.23 : 1.25, amide ? 121*rad : 118*rad));
        const char* other = amide ? (long_side ? "NE2" : "ND2") : (long_side ? "OE2" : "OD2");
        put(other, end.place(amide ? 1.33 : 1.25, amide ? 116*rad : 118*rad,-1.));
        return atoms;
    }
    const double chi2 = staggered[j];
    const Plane gamma(a,b,g,chi2*rad);
    switch (code) {
    case 'I':
        put("CG2", Plane(n,a,b,(chi1-122)*rad).place(1.52,111*rad));
        put("CD1", gamma.place(1.52,114*rad));
        break;
    case 'L':
        put("CD1", gamma.place(1.52,111*rad));
        put("CD2", Plane(a,b,g,(chi2+122)*rad).place(1.52,111*rad));
        break;
    case 'M': {
        const V s = put("SD", gamma.place(1.81,113*rad));
        put("CE", Plane(b,g,s,180*rad).place(1.79,101*rad));
        break;
    }
    case 'K': {
        const V d = put("CD", gamma.place(1.52,112*rad));
        const V e = put("CE", Plane(b,g,d,180*rad).place(1.52,112*rad));
        put("NZ", Plane(g,d,e,180*rad).place(1.49,111*rad));
        break;
    }
    case 'R': {
        const V d = put("CD", gamma.place(1.52,112*rad));
        const V e = put("NE", Plane(b,g,d,180*rad).place(1.46,112*rad));
        const V z = put("CZ", Plane(g,d,e,180*rad).place(1.33,124*rad));
        const Plane end(d,e,z,0.);
        put("NH1", end.place(1.33,120*rad));
        put("NH2", end.place(1.33,120*rad,-1.));
        break;
    }
    default: throw std::logic_error("missing tip geometry");
    }
    return atoms;
}
} // namespace tips

#pragma once

#include "tip_pair.hpp"

namespace fit {
// Local ideal-bond assumptions for heavy bodies, in tips::body polar order.
// Fixed hydrogen offsets and rotor bond lengths are in angstroms. As in
// tips::body, His can use either tautomer locally. No shared proton assignment.
struct Geometry {
    struct Site {
        V h[2]{};
        int fixed = 0;
        double rotor = 0.;
        double accept_cos = std::cos(70.*elastic_chain::rad);
    };
    int i;
    std::vector<Site> sites;
};

inline Geometry geometry(const Row& row, int i, int aa, const std::vector<tips::Atom>& atoms) {
    const char code = tips::detail::residue(aa);
    Geometry g{i,{}};
    g.sites.reserve(5);
    auto pos = [&](const char* name) {
        for (const auto& atom : atoms) if (atom.name==name) return atom.pos;
        throw std::invalid_argument("missing cone anchor");
    };
    auto direction = [](V v) {
        const double d = norm(v);
        if (!(d>1.e-10)) throw std::domain_error("degenerate cone axis");
        return v/d;
    };
    auto single = [&](V ray) -> Geometry::Site& {
        auto& s = g.sites.emplace_back();
        s.h[0] = 1.01*direction(ray);
        s.fixed = 1;
        return s;
    };
    auto bisect = [&](V n,V a,V b) -> Geometry::Site& {
        return single(direction(n-a)+direction(n-b));
    };
    // Trigonal NH2. The other branch at carbon fixes the plane, and
    // both H directions make 120 degrees with the N->C bond.
    auto planar = [&](V n,V c,V other) {
        const V axis = direction(n-c);
        const V t = direction((other-c)-dot(other-c,axis)*axis);
        auto& s = g.sites.emplace_back();
        s.h[0] = 1.01*(.5*axis+std::sqrt(.75)*t);
        s.h[1] = 1.01*(.5*axis-std::sqrt(.75)*t);
        s.fixed = 2;
    };
    if (i && code!='P') single(row[HYD]-row[NIT]);
    g.sites.emplace_back(); // backbone carbonyl
    switch (code) {
    case 'D': case 'E':
        g.sites.emplace_back();
        g.sites.emplace_back();
        break;
    case 'N': case 'Q':
        g.sites.emplace_back();
        if (code=='N') planar(pos("ND2"),pos("CG"),pos("OD1"));
        else planar(pos("NE2"),pos("CD"),pos("OE1"));
        break;
    case 'R':
        bisect(pos("NE"),pos("CD"),pos("CZ"));
        planar(pos("NH1"),pos("CZ"),pos("NE"));
        planar(pos("NH2"),pos("CZ"),pos("NE"));
        break;
    case 'W': bisect(pos("NE1"),pos("CD1"),pos("CE2")); break;
    case 'H':
        bisect(pos("ND1"),pos("CG"),pos("CE1")).accept_cos = std::cos(40.*elastic_chain::rad);
        bisect(pos("NE2"),pos("CD2"),pos("CE1")).accept_cos = std::cos(40.*elastic_chain::rad);
        break;
    case 'K': g.sites.emplace_back().rotor = 1.01; break;
    case 'S': case 'T': case 'Y': {
        auto& s = g.sites.emplace_back();
        s.rotor = .96;
        s.accept_cos = std::cos(75.*elastic_chain::rad);
        break;
    }
    }
    return g;
}

namespace cone {
inline bool passes(const tips::Body::Polar& d,const tips::Body::Polar& a,
                   const Geometry::Site& donor,const Geometry::Site& acceptor) {
    if (!(d.donor && a.accept)) return false;
    const V da = a.pos-d.pos;
    const double r2 = dot(da,da);
    if (r2<2.50*2.50 || r2>=3.50*3.50) return false;

    // dh is D->H. At H require D-H...A >= 140 degrees, and at A
    // require A->H in the outward cone (70 deg, 75 for OH, 40 for His).
    auto accepts = [&](V dh) {
        const V ha = da-dh;
        const double r = norm(ha);
        return r>=1.50 && r<=2.50 &&
               dot(dh,ha)>=std::cos(40.*elastic_chain::rad)*norm(dh)*r &&
               -dot(a.ray,ha)>=acceptor.accept_cos*r;
    };
    for (int k=0;k<donor.fixed;++k) if (accepts(donor.h[k])) return true;
    if (!donor.rotor) return false;

    // OH/NH3: nearest azimuth to A on an ideal tetrahedral cone, per
    // partner. An axial target cannot pass the donor angle at any azimuth.
    const V perp = da-dot(da,d.ray)*d.ray;
    const double t = norm(perp);
    return t>1.e-10 && accepts((donor.rotor/3.)*(d.ray+std::sqrt(8.)*(perp/t)));
}
} // namespace cone

inline double strength(const tips::Body::Polar& p,const tips::Body::Polar& q,
                       const Geometry& ga,const Geometry& gb,int pi,int qi) {
    if (std::abs(ga.i-gb.i)<3) return 0.;
    const double old = tips::detail::contact(p,q);
    // For opposite charges the legacy salt score always dominates or ties
    // the hydrogen score (same radial rise, later fall, no angular gates).
    if (old==0. || p.charge*q.charge<0) return old;
    const auto& a = ga.sites[pi];
    const auto& b = gb.sites[qi];
    return (cone::passes(p,q,a,b) || cone::passes(q,p,b,a)) ? old : 0.;
}

inline tips::PairData measure(const tips::Body& a,const tips::Body& b,
                              const Geometry& ga,const Geometry& gb) {
    auto out = tips::measure(a,b);
    bool any = false;
    for (const auto& row : out.h) for (double h : row) any |= h>0.;
    if (!any) return out;
    // Re-take the maximum over all surviving atoms in each eligible group.
    double kept[3][3]{};
    for (int i=0;i<int(a.polar.size());++i) for (int j=0;j<int(b.polar.size());++j) {
        const auto& p = a.polar[i];
        const auto& q = b.polar[j];
        if (out.h[p.group][q.group]>0.) {
            double& h = kept[p.group][q.group];
            h = std::max(h,strength(p,q,ga,gb,i,j));
        }
    }
    for (int i=0;i<3;++i) for (int j=0;j<3;++j) out.h[i][j] = kept[i][j];
    return out;
}
} // namespace fit

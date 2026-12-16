#pragma once

#include "elastic_contacts.hpp"
#include <cmath>
#include <stdexcept>
#include <utility>
#include <vector>

namespace exchange {

// The inherited quintic can round a few ulps beyond its flat endpoint.
// Project only roundoff-sized excursions and give the flat branch zero slope.
inline env::Gate fraction(env::Gate v) {
    if (!(v.value>=-1.e-12 && v.value<=1.+1.e-12))
        throw std::domain_error("exchange switch outside unit range");
    if (v.value<0.) return {0.,0.};
    if (v.value>1.) return {1.,0.};
    return v;
}
inline env::Gate rise(double x,double lo,double hi) {
    return fraction(env::rising(x,lo,hi));
}
inline env::Gate fall(double x,double lo,double hi) {
    return fraction(env::falling(x,lo,hi));
}

struct Group {
    int i, slot, anchor;
    bool donor, accept;
    double radius;
};

inline std::vector<Group> groups(const elastic::Contacts& model, bool sides) {
    std::vector<Group> out;
    out.reserve((sides ? 3 : 2)*model.n);
    for (int i=0; i<model.n; ++i) {
        if (i>0 && model.aa[i]!=12) out.push_back({i,HYD,NIT,true,false,.55});
        out.push_back({i,OXY,CAR,false,true,1.38});
        if (!sides) continue;
        // Each polar bead or distal W/Y tip is one group, even with both roles.
        for (const auto& s : model.lists[i].atoms) {
            if ((s.slot==SC || s.slot==TIP) && s.polar && (s.donor || s.accept))
                out.push_back({i,s.slot,elastic::origin(s),s.donor,s.accept,s.radius});
        }
    }
    return out;
}

// Bare alignment. The three independent vectors are b-a, a-anchor_a and b-anchor_b.
template<bool deriv>
inline elastic::EdgeValue gate(const Chain& x, Group a, Group b) {
    if (std::abs(a.i-b.i)<3 || !((a.donor && b.accept) || (b.donor && a.accept)))
        return {};

    // Keep the LP099 donor-first product order for backbone bonds.
    const bool backbone = (a.slot==HYD && b.slot==OXY) || (a.slot==OXY && b.slot==HYD);
    const bool reverse = backbone ? a.slot==OXY : a.i>b.i;
    if (reverse) std::swap(a,b);
    const V pa = x[a.i][a.slot], pb = x[b.i][b.slot], r = pb-pa;
    const double d2 = dot(r,r), d0 = a.radius+b.radius+.45;
    const double last = backbone ? 3.60 : d0+4.2;
    if (d2>=last*last || d2<=(backbone ? 1.20*1.20 : 1.e-24)) return {};
    const V va = pa-x[a.i][a.anchor], vb = pb-x[b.i][b.anchor];
    const double la = norm(va), lb = norm(vb);
    if (la==0. || lb==0.) return {};
    const double d = std::sqrt(d2);
    const V u = r/d, na = va/la, nb = vb/lb;
    const double ca = dot(na,u), cb = -dot(nb,u);
    const auto angle = [](int slot, double c) {
        return slot==OXY ? rise(c,.15,.50) : rise(c,.35,.80);
    };
    const auto ha = angle(a.slot,ca), hb = angle(b.slot,cb);
    if (ha.value==0. || hb.value==0.) return {};

    double radial, slope;
    if (backbone) {
        const auto lo = rise(d,1.20,1.65), hi = fall(d,2.25,3.60);
        radial = lo.value*hi.value;
        slope = lo.slope*hi.value+lo.value*hi.slope;
    } else {
        const auto sw = fall(d,d0+1.2,last);
        const double inv = 1./elastic::square(1.55);
        const double bell = std::exp(-.5*elastic::square(d-d0)*inv);
        radial = bell*sw.value;
        slope = bell*(sw.slope-(d-d0)*inv*sw.value);
    }
    const double c = radial*ha.value*hb.value;
    if constexpr (!deriv) return {c,{}};
    const double dr = slope*ha.value*hb.value;
    const double da = radial*ha.slope*hb.value, db = radial*ha.value*hb.slope;
    const V g = u*dr+(na-u*ca)*(da/d)-(nb+u*cb)*(db/d);
    const V ga = (u-na*ca)*(da/la), gb = -(u+nb*cb)*(db/lb);
    if (reverse) return {c,-g,gb,ga};
    return {c,g,ga,gb};
}

} // namespace exchange

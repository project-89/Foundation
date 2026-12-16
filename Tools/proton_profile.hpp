#pragma once
#include "fit_cone.hpp"

namespace proton {
// Compact C1 gate with zero slope at either end.
inline double cubic(double x,double lo,double hi) {
    const double u=std::clamp((x-lo)/(hi-lo),0.,1.);
    return u*u*(3.-2.*u);
}

// A local covalent reference for the pinned azimuth, independent of partners.
inline V anchor(int id,const Row& r,const std::vector<tips::Atom>& atoms) {
    auto pos=[&](const char* name) {
        for (const auto& a:atoms) if (a.name==name) return a.pos;
        throw std::invalid_argument("proton anchor");
    };
    switch (tips::detail::residue(id)) {
    case 'K': return pos("CD")-pos("CE");
    case 'Y': return pos("CE1")-pos("CZ");
    case 'S': case 'T': return r[CA]-pos("CB");
    default: return {};
    }
}

inline double align(const tips::Body::Polar& d,const fit::Geometry::Site& h,
                    V pin,V u,bool flexible) {
    if (!h.rotor) {
        double best=-1.;
        for (int j=0;j<h.fixed;++j) best=std::max(best,dot(unit(h.h[j]),u));
        return best;
    }
    const double t=dot(u,d.ray);
    const V v=u-t*d.ray;
    // Maximize the dot product on the tetrahedral cone per candidate partner.
    double radial=norm(v);
    if (!flexible) {
        const V base=unit(pin-dot(pin,d.ray)*d.ray);
        radial=dot(base,v);
        if (h.rotor>1.) { // NH3 has three pinned azimuths 120 degrees apart.
            const double y=dot(cross(d.ray,base),v);
            radial=std::max(radial,-.5*radial+std::sqrt(.75)*std::abs(y));
        }
    }
    return t/3.+std::sqrt(8.)/3.*radial;
}

inline double weight(const tips::Body::Polar& d,const tips::Body::Polar& a,
                     const fit::Geometry::Site& h,V pin,bool flexible) {
    if (!(d.donor && a.accept)) return 0.;
    const V u=unit(a.pos-d.pos);
    return cubic(align(d,h,pin,u,flexible),.35,.95)*cubic(-dot(a.ray,u),0.,.65);
}

inline tips::PairData measure(const tips::Body& a,const tips::Body& b,
                              const fit::Geometry& ga,const fit::Geometry& gb,
                              V pa,V pb,bool flexible) {
    auto out=tips::measure(a,b);
    bool any=false;
    for (const auto& row:out.h) for (double h:row) any |= h>0.;
    if (!any) return out;
    double kept[3][3]{};
    for (int i=0;i<int(a.polar.size());++i) for (int j=0;j<int(b.polar.size());++j) {
        const auto& p=a.polar[i];
        const auto& q=b.polar[j];
        if (out.h[p.group][q.group]==0.) continue;
        double v=tips::detail::contact(p,q);
        if (v<=0.) continue;
        if (p.charge*q.charge>=0)
            v*=std::max(weight(p,q,ga.sites[i],pa,flexible),weight(q,p,gb.sites[j],pb,flexible));
        double& h=kept[p.group][q.group];
        h=std::max(h,v);
    }
    for (int i=0;i<3;++i) for (int j=0;j<3;++j) out.h[i][j]=kept[i][j];
    return out;
}
} // namespace proton

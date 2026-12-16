#pragma once

#include "tip_builder.hpp"
#include "elastic_contacts.hpp"
#include <algorithm>
#include <cmath>
#include <stdexcept>
#include <vector>

namespace tips {
struct Body {
    struct Site {
        V pos;
        int slot;
        double mass, radius;
    };
    struct Polar {
        V pos, ray;
        int group, charge;
        bool donor, accept;
    };
    int i = 0;
    bool heavy = false, cys = false;
    V cb{}, sg{};
    std::vector<Site> sites;
    std::vector<Polar> polar;
};

struct PairData {
    double clash = 0.;
    double h[3][3]{};  // NH, carbonyl O, side group, in residue order
    double linked_clash = 0.;
    double bridge = 0.;
};

namespace detail {
inline double side_radius(char element) {
    switch (element) {
    case 'C': return 1.70;
    case 'O': return 1.52;
    case 'N': return 1.55;
    case 'S': return 1.80;
    default: throw std::invalid_argument("unknown side atom element");
    }
}
} // namespace detail

// Cache the exclusion sites and outward rays once per candidate pose.
inline Body body(const Row& row, int i, int aa, const std::vector<Atom>& atoms,
                 const std::vector<elastic::Site>& proxy, bool heavy) {
    const char code = detail::residue(aa);
    const int charge = (code=='K' || code=='R') - (code=='D' || code=='E');
    Body out;
    out.i = i;
    out.heavy = heavy;
    out.cys = code=='C';
    out.sites.reserve(heavy ? 4+atoms.size() : proxy.size());
    out.polar.reserve(heavy ? 5 : 3);
    auto add = [&](int group, V pos, V ray, bool donor, bool accept) {
        const double len = norm(ray);
        if (!(len > 1.e-10)) throw std::domain_error("degenerate polar ray");
        out.polar.push_back({pos,ray/len,group,group==2 ? charge : 0,donor,accept});
    };
    if (i && code!='P') add(0,row[NIT],row[HYD]-row[NIT],true,false);
    add(1,row[OXY],row[OXY]-row[CAR],false,true);
    if (!heavy) {
        for (const auto& s : proxy) {
            out.sites.push_back({row[s.slot],s.slot,s.mass,s.radius});
            if (s.polar && (s.donor || s.accept))
                add(2,row[s.slot],row[s.slot]-row[elastic::origin(s)],s.donor,s.accept);
        }
        if (out.cys) { out.cb = row[CB]; out.sg = row[TIP]; }
        return out;
    }

    for (int k=NIT; k<=OXY; ++k)
        out.sites.push_back({row[k],k,1.,elastic::Contacts::rad[k]});
    for (const Atom& a : atoms) {
        // CB and TIP distinguish just the two possible crosslink endpoints.
        const int slot = a.name=="CB" ? CB : a.name=="SG" ? TIP : SC;
        out.sites.push_back({a.pos,slot,1.,detail::side_radius(a.name.at(0))});
    }
    auto pos = [&](const char* name) {
        for (const Atom& a : atoms) if (a.name==name) return a.pos;
        throw std::invalid_argument("missing side atom");
    };
    auto side = [&](const char* name, const char* origin, bool d, bool a,
                    const char* other=nullptr) {
        const V p = pos(name);
        V base = pos(origin);
        if (other) base = .5*(base+pos(other));
        add(2,p,p-base,d,a);
    };
    switch (code) {
    case 'C': out.cb = pos("CB"); out.sg = pos("SG"); break;
    case 'D': side("OD1","CG",0,1); side("OD2","CG",0,1); break;
    case 'E': side("OE1","CD",0,1); side("OE2","CD",0,1); break;
    case 'H': side("ND1","CG",1,1,"CE1"); side("NE2","CD2",1,1,"CE1"); break;
    case 'K': side("NZ","CE",1,0); break;
    case 'N': side("OD1","CG",0,1); side("ND2","CG",1,0); break;
    case 'Q': side("OE1","CD",0,1); side("NE2","CD",1,0); break;
    case 'R':
        side("NE","CD",1,0,"CZ");
        side("NH1","CZ",1,0); side("NH2","CZ",1,0);
        break;
    case 'S': side("OG","CB",1,1); break;
    case 'T': side("OG1","CB",1,1); break;
    case 'W': side("NE1","CD1",1,0,"CE2"); break;
    case 'Y': side("OH","CZ",1,1); break;
    }
    return out;
}

namespace detail {
inline double contact(const Body::Polar& a, const Body::Polar& b) {
    if (!((a.donor && b.accept) || (a.accept && b.donor))) return 0.;
    const V r = b.pos-a.pos;
    const double d2 = dot(r,r);
    if (d2<=2.4*2.4 || d2>=4.*4.) return 0.;
    const double d = std::sqrt(d2);
    const V u = r/d;
    const double radial = env::rising(d,2.4,2.65).value;
    const double hb = radial*env::falling(d,3.15,3.5).value
        *env::rising(dot(a.ray,u),0.,.35).value*env::rising(-dot(b.ray,u),0.,.35).value;
    const double salt = a.charge*b.charge<0 ? radial*env::falling(d,3.5,4.).value : 0.;
    return std::clamp(std::max(hb,salt),0.,1.);
}

inline double bridge_energy(const Body& a, const Body& b) {
    const V r = b.sg-a.sg;
    const double d = norm(r);
    if (d<1.65 || d>2.50) return 0.;
    const auto deviation = [](V arm, V axis) {
        return std::acos(std::clamp(dot(unit(arm),axis),-1.,1.))/rad - 104.;
    };
    const double x = deviation(a.cb-a.sg,r/d), y = deviation(b.cb-b.sg,-r/d);
    if (std::max(std::abs(x),std::abs(y))>30.+1.e-12) return 0.;
    return -4.*std::exp(-.5*(elastic::square((d-2.03)/.2) +
                           elastic::square(x/20.) + elastic::square(y/20.)));
}

// Same exclusions as elastic::Contacts::cutoff. A resolved sulfur uses
// its atomic radius even where the proxy would use the Cys pair override.
inline double cutoff(const Body::Site& a, const Body::Site& b, int sep, bool coarse_cys) {
    const int p = a.slot, q = b.slot;
    if (sep==1) {
        if (((p==CAR || p==OXY) && (q==NIT || q==CA)) || (p==CA && q==NIT)) return 0.;
        return .78*(a.radius+b.radius);
    }
    if (sep>=3 && ((p==NIT && q==OXY) || (p==OXY && q==NIT))) return 2.65;
    if (coarse_cys && p>=SC && q>=SC) return 3.1;
    return a.radius+b.radius;
}
} // namespace detail

// Ordered pair, i < j. Only the caller can decide whether to use the linked
// alternative, since a sulfur may have more than one eligible partner.
inline PairData measure(const Body& a, const Body& b) {
    PairData out;
    const int sep = b.i-a.i;
    const bool cystines = sep>=4 && a.cys && b.cys;
    if (cystines) out.bridge = detail::bridge_energy(a,b);
    for (const auto& p : a.sites) for (const auto& q : b.sites) {
        const double cut = detail::cutoff(p,q,sep,cystines && !a.heavy);
        const V r = q.pos-p.pos;
        const double d2 = dot(r,r);
        if (d2>=cut*cut) continue;
        const double u = 1.-std::sqrt(d2)/cut;
        const double value = 18.*p.mass*q.mass*u*u*u*u;
        out.clash += value;
        if (out.bridge<0. && ((p.slot==TIP && (q.slot==TIP || q.slot==CB)) ||
                              (p.slot==CB && q.slot==TIP))) continue;
        out.linked_clash += value;
    }
    if (sep>=3) for (const auto& p : a.polar) for (const auto& q : b.polar) {
        double& h = out.h[p.group][q.group];
        h = std::max(h,detail::contact(p,q));
    }
    return out;
}
} // namespace tips

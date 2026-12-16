#pragma once
#include "elastic_environment.hpp"
#include <algorithm>
#include <cmath>
#include <vector>

namespace elastic {
enum Kind { HB, SS, SALT, NONPOLAR, DIRECTIONAL, OPPOSITE, MISMATCH, LIKE, KINDS };
enum Chemistry { OLD, SIGNED, FREE, STERIC };
using Vec = std::vector<double>;
struct Site {
    int i, slot;
    double mass, radius;
    bool polar, donor, accept;
};
struct Residue {
    double length, radius, hydro, arom, charge, proximal;
    bool donor, accept, polar_tip;
};
struct Link {
    Site a, b;
    Kind kind;
    double d0;
    int index;
};
struct EdgeValue {
    double c;
    V g;   // derivative with respect to b-a
    V ga{}, gb{};   // extra derivatives of the two outward vectors
    double density = 0.;
};

inline double square(double x) { return x*x; }
inline V point(const Chain& x, Site a) { return x[a.i][a.slot]; }
inline int origin(Site s) { return s.slot == TIP ? CB : CA; }

// The only directional side-chain contacts use polar beads or distal W/Y tips.
template<bool grad>
inline EdgeValue alignment(const Chain& x, const Link& edge, double coop, double dcoop) {
    const auto a = edge.a, b = edge.b;
    const V r = point(x,b)-point(x,a);
    const double d2 = dot(r,r), d0 = edge.d0;
    const Kind role = edge.kind;
    const bool rep = role == LIKE || role == MISMATCH;
    const double last = (role == LIKE || role == SALT || role == OPPOSITE) ? 10. : d0+4.2;
    if (d2 >= last*last) return {rep ? 1. : 0., {}};
    const double d = std::sqrt(d2);
    const V u = d > 1.e-12 ? r/d : V{};
    if (rep) {
        const auto h = env::rising(d,d0,last);
        return {h.value, u*h.slope};
    }
    if (role == SALT || role == OPPOSITE) {
        const auto cut = env::falling(d,6.5,last);
        const double v = .86*std::exp(-.5*square((d-d0)/1.8)-.05*(d-d0));
        return {v*cut.value, u*(v*(cut.slope-cut.value*((d-d0)/square(1.8)+.05)))};
    }
    const bool ss = role == SS;
    const double inv = 1./square(ss ? 1.1 : 1.55);
    const auto sw = env::falling(d, d0+(ss ? 1.5 : 1.2), last);
    const double bell = std::exp(-.5*square(d-d0)*inv);
    const double radial = bell*sw.value, slope = bell*(sw.slope-(d-d0)*inv*sw.value);
    if (ss) return {.90*radial, u*(.90*slope)};
    if (role == NONPOLAR) return {coop*radial, u*(coop*slope), {}, {}, radial*dcoop};
    V va = point(x,a)-x[a.i][origin(a)], vb = point(x,b)-x[b.i][origin(b)];
    const double la = norm(va), lb = norm(vb);
    va = va/la;
    vb = vb/lb;
    const double ca = dot(va,u), cb = -dot(vb,u);
    if (ca <= .35 || cb <= .35) return {0., {}};
    const auto ha = env::rising(ca,.35,.8), hb = env::rising(cb,.35,.8);
    const double ang = ha.value*hb.value;
    if (!grad) return {radial*ang, {}};
    const double da = radial*ha.slope*hb.value, db = radial*hb.slope*ha.value;
    return {radial*ang, u*(slope*ang)+(va-u*ca)*(da/d)-(vb+u*cb)*(db/d),
            (u-va*ca)*(da/la), (-u-vb*cb)*(db/lb)};
}

inline void add(Chain& grad, Site a, Site b, V g) {
    grad[a.i][a.slot] -= g;
    grad[b.i][b.slot] += g;
}

template<bool grad>
inline double exclusion(const Chain& x, Chain& g, Site a, Site b, double cutoff) {
    const V r = point(x,b)-point(x,a);
    const double d2 = dot(r,r);
    if (d2 >= cutoff*cutoff) return 0.;
    const double d = std::sqrt(d2), u = 1-d/cutoff;
    const double factor = 18.*a.mass*b.mass*u*u*u;
    if (grad && d > 1.e-12) add(g,a,b,r*(-4.*factor/(cutoff*d)));
    return factor*u;
}

// Power series in K²/4 on the proved interval K ∈ [0,3].
struct Bessel { double log_i0, response; };
inline Bessel bessel(double k) {
    const double z = .25*k*k;
    double term = 1., i0 = 1., ih = 1.;
    for (int m=1; m<=18; ++m) {
        term *= z/(m*m);
        i0 += term;
        ih += term/(m+1);
        if (term < 1.e-18) break;
    }
    return {std::log(i0), .5*k*ih/i0};
}

inline double optimal_k(double c) {
    if (6.*c <= 4.) return 0.;
    double lo = 0., hi = 3.;
    for (int i=0; i<50; ++i) {
        const double k = (lo+hi)/2.;
        if (c*bessel(k).response > k/3.) lo = k;
        else hi = k;
    }
    return (lo+hi)/2.;
}

inline double minimum(double c) {
    if (6.*c <= 4.) return 0.;
    const double k = optimal_k(c);
    return k*k/6.-c*bessel(k).log_i0;
}

struct Pair { Site a,b; double cutoff; };
struct PairSet {
    std::vector<Site> atoms;
    std::vector<int> tip_links;
    std::vector<Pair> tip_pairs;
};

struct Contacts {
    int n;
    Chemistry chemistry;
    const int* aa;
    std::vector<Residue> param;
    std::vector<PairSet> lists;
    Vec lengths, reach, hydro;
    std::vector<Link> links;
    std::vector<Kind> kind;
    Vec w;
    std::vector<Pair> elec;
    static constexpr double rad[4] = {1.48,1.72,1.62,1.38};

    Contacts(int count, const int* types, const double* data, Chemistry chem)
        : n(count), chemistry(chem), aa(types), lists(n), lengths(n), reach(n), hydro(n) {
        for (int i=0; i<n; ++i) {
            const double* d = data+9*i;
            param.push_back({d[0],d[1],d[2],d[3],d[4],d[5],d[6]>0,d[7]>0,d[8]>0});
            const auto& p = param[i];
            lengths[i]=p.length; hydro[i]=p.hydro;
            auto& s = lists[i].atoms;
            for (int t=0; t<4; ++t) s.push_back({i,t,1.,rad[t],false,false,false});
            if (aa[i]==5) continue;
            if (p.hydro <= .35) {
                s.push_back({i,SC,1.,p.radius,true,p.donor,p.accept});
            } else {
                s.push_back({i,CB,p.proximal,p.radius,false,false,false});
                if (p.proximal < 1.) {
                    reach[i]=(p.length-1.53)/(1.-p.proximal);
                    s.push_back({i,TIP,1.-p.proximal,p.radius,p.polar_tip,
                                 p.polar_tip && p.donor,p.polar_tip && p.accept});
                }
            }
        }
    }

    void link(Site a, Site b, Kind role, double d0, double scale) {
        const int e = static_cast<int>(links.size());
        if (a.slot==TIP) lists[a.i].tip_links.push_back(e);
        if (b.slot==TIP) lists[b.i].tip_links.push_back(e);
        links.push_back({a,b,role,d0,static_cast<int>(w.size())});
        kind.push_back(role);
        w.push_back(scale*a.mass*b.mass);
    }

    double cutoff(Site a, Site b) const {
        const int sep=b.i-a.i;
        if (sep==1) {
            if ((a.slot==CAR || a.slot==OXY) && (b.slot==NIT || b.slot==CA)) return 0.;
            if (a.slot==CA && b.slot==NIT) return 0.;
            return .78*(a.radius+b.radius);
        }
        if (sep>=3 && ((a.slot==NIT && b.slot==OXY) || (a.slot==OXY && b.slot==NIT))) return 2.65;
        if (sep>=4 && a.slot>=SC && b.slot>=SC && aa[a.i]==1 && aa[b.i]==1) return 3.1;
        return a.radius+b.radius;
    }

    void graph(int nh) {
        kind.assign(nh,HB); w.assign(nh,22.);
        for (int i=0; i<n; ++i) for (int j=i+1; j<n; ++j) {
            const int sep = j-i;
            const auto &p=param[i], &q=param[j];
            const double charge=p.charge*q.charge;
            const Site si{i,SC,1.,p.radius,false,false,false};
            const Site sj{j,SC,1.,q.radius,false,false,false};
            const bool legacy=chemistry==OLD || chemistry==STERIC;
            if (sep>=4 && aa[i]==1 && aa[j]==1) link(si,sj,SS,3.60,32.);
            if (legacy && sep>=4 && charge<0.) link(si,sj,SALT,4.2,16.);
            if (legacy && sep>=3 && charge>0.) elec.push_back({si,sj,16.});
            for (auto a: lists[i].atoms) for (auto b: lists[j].atoms) {
                if (a.slot==TIP || b.slot==TIP) {
                    Pair pair{a,b,cutoff(a,b)};
                    if (a.slot==TIP) lists[i].tip_pairs.push_back(pair);
                    if (b.slot==TIP) lists[j].tip_pairs.push_back(pair);
                }
                if (a.slot<SC || b.slot<SC || chemistry==STERIC) continue;
                if (!legacy && sep>=3 && charge>0.) {
                    link(a,b,LIKE,4.2,2.5);
                    continue;
                }
                if (sep<4) continue;
                const double d0 = p.radius+q.radius+.45;
                if (!legacy && charge<0.) link(a,b,OPPOSITE,4.2,16.);
                else if (!legacy && a.polar!=b.polar) {
                    if (chemistry==SIGNED)
                        link(a,b,MISMATCH,d0,18.*(a.polar ? q.hydro : p.hydro));
                } else if (!legacy && ((a.donor && b.accept) || (b.donor && a.accept))) {
                    link(a,b,DIRECTIONAL,d0,22.);
                } else if (legacy ? p.hydro>.35 && q.hydro>.35 : !a.polar && !b.polar) {
                    link(a,b,NONPOLAR,d0,18.*p.hydro*q.hydro*(1.+.8*p.arom*q.arom));
                }
            }
        }
    }
};
} // namespace elastic

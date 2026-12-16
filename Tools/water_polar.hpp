#pragma once

#include "elastic_chain.hpp"
#include "elastic_environment.hpp"
#include <algorithm>
#include <cmath>
#include <vector>

namespace water {

// Backbone desolvation proxy. H-bond satisfaction uses the bare LP099
// alignment, before cooperativity or any coupling weights are applied.
template<bool deriv>
inline double polar(const Chain& x, const int* aa, Chain& grad, double* stats) {
    constexpr double scale = 1.60;
    const int n = static_cast<int>(x.size());
    auto donor = [&](int i) { return i > 0 && aa[i] != 12; };
    struct Group { double unpaired = 1., adj = 0.; };
    struct Bond {
        int i, j;
        double factor, before_d, before_a;
        V ho, nh, co;
    };
    std::vector<Group> donors(n), acceptors(n);
    std::vector<Bond> bonds;
    if constexpr (deriv) bonds.reserve(n);

    for (int i = 1; i < n; ++i) {
        if (!donor(i)) continue;
        const V nh = x[i][HYD]-x[i][NIT];
        for (int j = 0; j < n; ++j) {
            if (std::abs(i-j) < 3) continue;
            const V ho = x[j][OXY]-x[i][HYD];
            const double d2 = dot(ho,ho);
            if (d2 >= 3.60*3.60 || d2 <= 1.20*1.20) continue;
            const double d = std::sqrt(d2);
            const V co = x[j][OXY]-x[j][CAR];
            const double lnh = norm(nh), lco = norm(co);
            const V u = ho/d, a = nh/lnh, b = co/lco;
            const double c1 = dot(a,u), c2 = -dot(u,b);
            if (c1 <= .35 || c2 <= .15) continue;
            const auto lo = env::rising(d,1.20,1.65), hi = env::falling(d,2.25,3.60);
            const auto g1 = env::rising(c1,.35,.80), g2 = env::rising(c2,.15,.50);
            const double sd = lo.value*hi.value;
            const double f = 1.-sd*g1.value*g2.value;
            if constexpr (deriv) {
                const double dr = (lo.slope*hi.value+lo.value*hi.slope)*g1.value*g2.value;
                const double dc1 = sd*g1.slope*g2.value, dc2 = sd*g1.value*g2.slope;
                bonds.push_back({i, j, f, donors[i].unpaired, acceptors[j].unpaired,
                    u*dr + (a-u*c1)*(dc1/d) - (b+u*c2)*(dc2/d),
                    (u-a*c1)*(dc1/lnh), -(u+b*c2)*(dc2/lco)});
            }
            donors[i].unpaired *= f;
            acceptors[j].unpaired *= f;
        }
    }

    // Reuse one group's shell buffer. Only the transition region has a slope.
    struct Neighbor { int j; V slope; };
    std::vector<Neighbor> shell;
    if constexpr (deriv) shell.reserve(n);
    if (stats) std::fill_n(stats, 6, 0.);
    double total = 0.;
    auto measure = [&](int i, int slot, Group& group) {
        if constexpr (deriv) shell.clear();
        double s = 0.;
        for (int j = 0; j < n; ++j) {
            if (std::abs(i-j) < 3) continue;
            const V r = x[j][CA]-x[i][slot];
            const double d2 = dot(r,r);
            if (d2 >= 10.5*10.5) continue;
            if (d2 <= 5.5*5.5) { s += 1.; continue; }
            const double d = std::sqrt(d2);
            const auto gate = env::falling(d,5.5,10.5);
            s += gate.value;
            if constexpr (deriv) shell.push_back({j, r*(gate.slope/d)});
        }
        const double b = s/(6.+s), cost = b*group.unpaired;
        total += cost;
        if (stats) {
            const int k = slot == HYD ? 0 : 1;
            stats[k] += b;
            stats[2+k] += cost;
            stats[4] += b*(1.-group.unpaired);
            stats[5] += 1.;
        }
        if constexpr (deriv) {
            group.adj = scale*b;
            const double w = scale*group.unpaired*6./((6.+s)*(6.+s));
            for (const auto& p : shell) {
                const V g = p.slope*w;
                grad[p.j][CA] += g;
                grad[i][slot] -= g;
            }
        }
    };
    for (int i = 0; i < n; ++i) {
        if (donor(i)) measure(i, HYD, donors[i]);
        measure(i, OXY, acceptors[i]);
    }

    // Reverse both products using the saved prefixes. No division by 1-h,
    // even when one or several partners give perfect alignment.
    if constexpr (deriv) {
        for (auto it = bonds.rbegin(); it != bonds.rend(); ++it) {
            const Bond& p = *it;
            Group& d = donors[p.i];
            Group& a = acceptors[p.j];
            const double w = -(d.adj*p.before_d + a.adj*p.before_a);
            d.adj *= p.factor;
            a.adj *= p.factor;
            grad[p.i][NIT] -= p.nh*w;
            grad[p.i][HYD] += (p.nh-p.ho)*w;
            grad[p.j][CAR] -= p.co*w;
            grad[p.j][OXY] += (p.ho+p.co)*w;
        }
    }
    return scale*total;
}

} // namespace water

#pragma once

#include "elastic_chain.hpp"
#include <algorithm>
#include <cmath>
#include <utility>
#include <vector>

namespace env {

// LP099 quintic switch and its derivative with respect to the input.
struct Gate { double value, slope; };
inline Gate rising(double x, double lo, double hi) {
    if (x <= lo) return {0., 0.};
    if (x >= hi) return {1., 0.};
    const double inv = 1./(hi-lo), u = (x-lo)*inv;
    return {u*u*u*(10.+u*(-15.+6.*u)), 30.*u*u*(1.-u)*(1.-u)*inv};
}
inline Gate falling(double x, double lo, double hi) {
    const Gate g = rising(x, lo, hi);
    return {1.-g.value, -g.slope};
}

// Geometry-dependent pieces of the LP099 background. The energy caller owns
// the actual coupling state. Keep donor and acceptor edge order even when
// an alignment is zero, since the corresponding couplings can still change.
struct Environment {
    int nh = 0;
    std::vector<double> rho;
    double burial = 0., flory = 0.;

private:
    struct HB {
        int i, j, count = 0;
        int neighbor[6] = {};
    };
    struct Active {
        int edge;
        // Bare derivatives with respect to the three relative position vectors.
        V ho, nh, co;
        double factor, feedback;
    };
    int n;
    std::vector<HB> hb;
    std::vector<Active> active;
    std::vector<double> bare, bare_adj, hydro, burial_adj;
    std::vector<int> hydrophobic;
    std::vector<std::pair<int,int>> density_pairs;
    V center{};
    double cap, radial = 0.;

    void bare_term(int e, const Chain& x) {
        const auto& donor = x[hb[e].i];
        const auto& acceptor = x[hb[e].j];
        const V ho = acceptor[OXY]-donor[HYD];
        const double d2 = dot(ho, ho);
        if (d2 >= 3.60*3.60 || d2 <= 1.20*1.20) return;
        const double d = std::sqrt(d2);
        const V nh_vec = donor[HYD]-donor[NIT], co_vec = acceptor[OXY]-acceptor[CAR];
        const double lnh = norm(nh_vec), lco = norm(co_vec);
        const V u = ho/d, a = nh_vec/lnh, b = co_vec/lco;
        const double c1 = dot(a,u), c2 = -dot(u,b);
        if (c1 <= .35 || c2 <= .15) return;
        const Gate lo = rising(d,1.20,1.65), hi = falling(d,2.25,3.60);
        const Gate g1 = rising(c1,.35,.80), g2 = rising(c2,.15,.50);
        const double sd = lo.value*hi.value;
        bare[e] = sd*g1.value*g2.value;
        const double dr = (lo.slope*hi.value+lo.value*hi.slope)*g1.value*g2.value;
        const double dc1 = sd*g1.slope*g2.value, dc2 = sd*g1.value*g2.slope;
        active.push_back({e, u*dr + (a-u*c1)*(dc1/d) - (b+u*c2)*(dc2/d),
                         (u-a*c1)*(dc1/lnh), -(u+b*c2)*(dc2/lco), 0., 0.});
    }

public:
    Environment(int size, const int* aa, const double* h)
        : rho(size), n(size), hydro(h,h+size), burial_adj(size),
          cap(2.2*std::pow(double(size),.38)+1.5) {
        std::vector<int> lookup(n*n,-1);
        for (int i=1; i<n; ++i) {
            if (aa[i] == 12) continue; // No backbone donor on proline.
            for (int j=0; j<n; ++j) {
                if (std::abs(i-j) < 3) continue;
                lookup[i*n+j] = nh++;
                hb.push_back({i,j});
            }
        }
        for (int e=0; e<nh; ++e) {
            HB& bond = hb[e];
            const int i = bond.i, j = bond.j;
            auto add = [&](int k, int l) {
                if (k < 1 || k >= n || l < 0 || l >= n) return;
                const int other = lookup[k*n+l];
                if (other >= 0 && other != e) bond.neighbor[bond.count++] = other;
            };
            if (i-j == 3 || i-j == 4) {
                add(i-1,j-1); add(i+1,j+1);
                if (i-j == 4) { add(i-2,j-2); add(i+2,j+2); }
            } else if (std::abs(i-j) >= 5) {
                add(j,i); add(i-2,j+2); add(i+2,j-2);
                add(j+2,i-2); add(j-2,i+2); add(i+2,j+2);
            }
        }
        active.reserve(nh);
        bare.resize(nh);
        bare_adj.resize(nh);
        for (int i=0; i<n; ++i) {
            if (hydro[i] <= .35) continue;
            hydrophobic.push_back(i);
            for (int j=i+3; j<n; ++j)
                if (hydro[j] > .35) density_pairs.emplace_back(i,j);
        }
    }

    void forward(const Chain& xyz, double* alignment) {
        active.clear();
        std::fill(bare.begin(), bare.end(), 0.);
        for (int e=0; e<nh; ++e) {
            alignment[e] = 0.;
            bare_term(e, xyz);
        }
        for (auto& a : active) {
            const HB& bond = hb[a.edge];
            double sum = 0.;
            for (int k=0; k<bond.count; ++k) sum += bare[bond.neighbor[k]];
            const double t = std::tanh(2.2*sum);
            a.factor = .72+.25*t;
            a.feedback = bare[a.edge]*.25*2.2*(1.-t*t);
            alignment[a.edge] = bare[a.edge]*a.factor;
        }

        center = {};
        for (const Row& p : xyz) center += p[CA];
        center = center/double(n);
        double sum_sq = 0.;
        for (const Row& p : xyz) {
            const V v = p[CA]-center;
            sum_sq += dot(v,v);
        }
        const double rg = std::sqrt(sum_sq/n+1e-12), excess = std::max(0., rg-cap);
        flory = .35*excess*excess;
        radial = 2.*.35*excess/(n*rg);

        std::fill(rho.begin(), rho.end(), 0.);
        for (auto [i,j] : density_pairs) {
            const V d = xyz[j][SC]-xyz[i][SC];
            const double d2 = dot(d,d);
            if (d2 >= 10.5*10.5) continue;
            const double sw = falling(std::sqrt(d2),5.5,10.5).value;
            rho[i] += hydro[j]*sw;
            rho[j] += hydro[i]*sw;
        }
        burial = 0.;
        for (int i : hydrophobic) {
            const double t = std::tanh(.45*rho[i]);
            burial -= 1.60*hydro[i]*t;
            burial_adj[i] = -1.60*hydro[i]*.45*(1.-t*t);
        }
    }

    // Call after forward on the same coordinates. adj contains dE/dalignment,
    // adj_rho holds upstream side-contact gradients and is consumed in place.
    void reverse(const Chain& xyz, const double* adj, double* adj_rho, Chain& grad) {
        std::fill(bare_adj.begin(), bare_adj.end(), 0.);
        for (const auto& a : active) {
            const HB& bond = hb[a.edge];
            bare_adj[a.edge] += adj[a.edge]*a.factor;
            const double neighbor_weight = adj[a.edge]*a.feedback;
            for (int k=0; k<bond.count; ++k) bare_adj[bond.neighbor[k]] += neighbor_weight;
        }
        for (const auto& a : active) {
            const double w = bare_adj[a.edge];
            const HB& bond = hb[a.edge];
            grad[bond.i][NIT] -= a.nh*w;
            grad[bond.i][HYD] += (a.nh-a.ho)*w;
            grad[bond.j][CAR] -= a.co*w;
            grad[bond.j][OXY] += (a.ho+a.co)*w;
        }
        if (radial > 0.)
            for (int i=0; i<n; ++i) grad[i][CA] += (xyz[i][CA]-center)*radial;
        for (int i : hydrophobic) adj_rho[i] += burial_adj[i];
        for (auto [i,j] : density_pairs) {
            const V d = xyz[j][SC]-xyz[i][SC];
            const double d2 = dot(d,d);
            if (d2 <= 5.5*5.5 || d2 >= 10.5*10.5) continue;
            const double r = std::sqrt(d2);
            const double w = adj_rho[i]*hydro[j]+adj_rho[j]*hydro[i];
            const V dv = d*(w*falling(r,5.5,10.5).slope/r);
            grad[i][SC] -= dv;
            grad[j][SC] += dv;
        }
    }
};

} // namespace env

#pragma once

#include "elastic_chain.hpp"
#include <algorithm>
#include <cmath>

namespace twist {

// LP099 eval_energy_and_grad, section B. The inputs are consecutive phi,
// psi, omega blocks in radians. Only interior residues have a local cost.
inline double rama(int n, const int* aa, const double* x, double* g) {
    constexpr double weight = 1.1, pi = 3.14159265358979323846264338327950288;
    // LP099 alphabet ACDEFGHIKLMNPQRSTVWY.
    static constexpr double alpha[20] = {
         .45, -.10, -.15,  .35,  .15, -.35,  .05, -.15,  .25,  .40,
         .30, -.25, -.40,  .30,  .25, -.10, -.20, -.25, -.15, -.15
    };
    static constexpr double beta[20] = {
        -.10,  .20, -.15, -.15,  .30, -.20,  .05,  .40,  .00,  .10,
         .10, -.15, -.20,  .00,  .05,  .05,  .35,  .45,  .35,  .35
    };
    if (g) std::fill_n(g, 2*n, 0.);
    double energy = 0.;
    for (int i = 1; i < n-1; ++i) {
        const double ph = x[i], ps = x[n+i];
        const int a = aa[i];
        if (a == 12) {  // Proline has a separate phi restraint.
            const double dp = ph + 63.*pi/180.;
            const double d1 = ps + 40.*pi/180., d2 = ps - 145.*pi/180.;
            const double e1 = std::exp(-1.5*(1.-std::cos(d1)));
            const double e2 = std::exp(-1.5*(1.-std::cos(d2)));
            const double z = e1+e2+.05;
            energy += 18.*(1.-std::cos(dp));
            energy -= weight*std::log(z);
            if (g) {
                g[i] = 18.*std::sin(dp);
                g[n+i] = weight*(1.5*std::sin(d1)*e1 + 1.5*std::sin(d2)*e2)/z;
            }
            continue;
        }

        double z = 0., dph = 0., dps = 0.;
        auto well = [&](double scale, double k, double dp, double ds) {
            const double v = scale*std::exp(-k*(2.-std::cos(dp)-std::cos(ds)));
            z += v;
            if (g) {
                dph -= k*std::sin(dp)*v;
                dps -= k*std::sin(ds)*v;
            }
        };
        if (a == 5) {  // Glycine
            well(1., 1.2, ph+1.15, ps+.70);
            well(1., 1.2, ph-1.15, ps-.70);
            well(.8, 1., ph+2.40, ps-2.40);
            z += .15;
        } else {
            well(std::exp(alpha[a]), 2.2, ph+1.08, ps+.75);
            well(std::exp(beta[a]), 1.6, ph+2.23, ps-2.36);
            well(.55, 1.6, ph+1.26, ps-2.48);
            z += .05;
        }
        energy -= weight*std::log(z);
        if (g) {
            g[i] = -weight*dph/z;
            g[n+i] = -weight*dps/z;
        }
    }
    return energy;
}

// Translate the downstream moment from pivot to pivot in one reverse pass.
// The projection onto each directed bond adds dE/dangle to the local cost.
inline void torque(const Chain& x, const Chain& grad, double* g) {
    V sum{}, moment{};
    const int n = static_cast<int>(x.size());
    for (int i = n-1; i >= 0; --i) {
        const Row& p = x[i];
        const Row& d = grad[i];
        if (i+1 < n) moment += cross(x[i+1][NIT]-p[CAR], sum);
        // Psi turns O even at the C terminus.
        moment += cross(p[OXY]-p[CAR], d[OXY]);
        const V ca_c = p[CAR]-p[CA];
        g[n+i] += dot(unit(ca_c), moment);
        if (!i) break;  // The initial backbone plane is fixed.

        sum += d[OXY]+d[CAR];
        moment += cross(ca_c, sum);
        // The entire side group rotates with phi. H stays with N.
        moment += cross(p[SC]-p[CA], d[SC]) + cross(p[CB]-p[CA], d[CB])
                + cross(p[TIP]-p[CA], d[TIP]);
        const V n_ca = p[CA]-p[NIT];
        g[i] += dot(unit(n_ca), moment);

        sum += d[SC]+d[CB]+d[TIP]+d[CA];
        moment += cross(n_ca, sum) + cross(p[HYD]-p[NIT], d[HYD]);
        sum += d[HYD]+d[NIT];
    }
}
}  // namespace twist

#pragma once

// Included after return_model.cpp. Reuse the same coarse side frames, contact
// graph and shielding law as funnel_offset. Only the solvent terms are read.
#include "exchange_geometry.hpp"

namespace shell {
struct State {
    fit::Vec b;
    double burial, shielded;
};

class Calculator {
    // The solver owns the graph and working arrays. Its torsion constructor
    // needs initial values, but no torsions or springs enter this calculation.
    fit::Vec zeros;
    water::Solver model;
    std::vector<exchange::Group> sites;

    double exposure_cost(exchange::Group site) const {
        const V point=model.x[site.i][site.slot];
        double sum=0.;
        for (int j=0;j<model.n;++j) if (std::abs(j-site.i)>=3) {
            const V d=model.x[j][CA]-point;
            const double r2=dot(d,d);
            if (r2<10.5*10.5) sum+=exchange::fall(std::sqrt(r2),5.5,10.5).value;
        }
        return sum/(6.+sum);
    }

public:
    Calculator(int n,const int* aa,const double* data)
        : zeros(3*n),model(n,aa,data,zeros.data(),zeros.data(),2,elastic::optimal_k(.88),1,true),
          sites(exchange::groups(model,true)) {}

    State operator()(const Chain& x) {
        if (int(x.size())!=model.n) throw std::invalid_argument("shell length");
        model.x=x;
        for (int i=0;i<model.n;++i) {
            Row& p=model.x[i];
            const V ray=elastic_chain::beta_ray(p,i==0);
            p[SC]=p[CA]+ray*model.lengths[i];
            p[CB]=p[CA]+(i==0 ? unit(ray) : ray)*1.53;
        }
        // The density and its cooperative factor depend on the unsplit
        // centers only. Rebuild them once per geometry, before the phase sum.
        model.environment();
        State result{fit::Vec(3*model.n,-1.),model.envt.burial,0.};
        for (int phase:{2,6,10}) {
            for (int i=0;i<model.n;++i)
                model.x[i][TIP]=tip_at(model.x[i],model.reach[i],phase);
            for (auto site:sites) {
                const int g=3*site.i+(site.slot==HYD ? 0 : site.slot==OXY ? 1 : 2);
                if (site.slot!=TIP) {
                    if (phase==2) result.b[g]=exposure_cost(site);
                } else {
                    if (phase==2) result.b[g]=0.;
                    result.b[g]+=exposure_cost(site)/3.;
                }
            }
            for (const auto& link:model.links) if (link.kind==elastic::NONPOLAR) {
                const int e=link.index;
                model.c[e]=elastic::alignment<false>(model.x,link,model.coop[e],model.slope[e]).c;
            }
            model.measure(false);
            // Each site load receives half the positive reward from each
            // incident link. Summing the loads recovers minus the pair energy.
            double pair=0.;
            for (double z:model.loads) pair-=z;
            result.shielded+=(pair+model.cap)/3.;
        }
        return result;
    }
};
} // namespace shell

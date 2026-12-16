// Local deterministic descent. The numerical worker receives only sequence,
// torsions, global mechanical constants and a starting grid index.
#include "elastic_contacts.hpp"
#include <limits>

namespace elastic {
constexpr int rounds=32;
constexpr double deg=elastic_chain::rad;
struct Model : Contacts {
    env::Environment envt;
    const double *torsions, *spring;
    int m;
    std::vector<int> phase;
    Chain x, grad;
    Vec delta, bend, grad_rho, k, c, adj, velocity, coop, slope, bound;
    double penalty=0., clash=0., debye=0., harmonic=0., step=1.;
    bool ok=true, fixed_local=false;
    Model(int count, const int* types, const double* data, const double* theta,
          const double* stiffness, Chemistry chem, int start, double high)
      : Contacts(count,types,data,chem), envt(n,aa,hydro.data()), torsions(theta),
        spring(stiffness), m(3*n-2), phase(n,start), x(n), grad(n), delta(m),
        bend(m), grad_rho(n), bound(n) {
        graph(envt.nh);
        k.assign(w.size(),high); c.resize(w.size()); adj.resize(w.size());
        velocity.resize(w.size()); coop.resize(w.size()); slope.resize(w.size());
        for (int i=0;i<n;++i)
            bound[i]=std::max(4.3,std::max(lengths[i],1.53+reach[i])+param[i].radius);
        coefficients();
    }

    void coefficients() {
        penalty=0.;
        double previous=-1.;
        Bessel y{};
        for (size_t e=0;e<k.size();++e) {
            const double z=k[e];
            if (!((z>0. || (fixed_local && z==0.)) && z<=3.)) ok=false;
            if (z!=previous) { y=bessel(z); previous=z; }
            adj[e]=-w[e]*y.log_i0;
            velocity[e]=y.response;
            penalty+=w[e]*z*z/6.;
        }
    }
    void construct(const Vec& d) {
        build_chain(n,torsions,d.data(),lengths.data(),reach.data(),phase.data(),x);
    }

    // The density depends on the old unsplit centers, so it is constant in an angular sweep.
    void environment() {
        envt.forward(x,c.data());
        for (const auto& link: links) if (link.kind==NONPOLAR) {
            const int i=link.a.i, j=link.b.i;
            const double th=std::tanh(.35*(envt.rho[i]+envt.rho[j]));
            coop[link.index]=.65+.12*param[i].arom*param[j].arom+.22*th;
            slope[link.index]=.22*.35*(1.-th*th);
        }
    }

    double local(int i) {
        double cost=0.;
        for (auto& p:lists[i].tip_pairs)
            cost+=exclusion<false>(x,grad,p.a,p.b,p.cutoff);
        for (int id:lists[i].tip_links) {
            const auto& a=links[id];
            const int e=a.index;
            cost+=adj[e]*alignment<false>(x,a,coop[e],slope[e]).c;
        }
        return cost;
    }

    int turns(bool reverse) {
        int moved=0;
        for (int t=0;t<n;++t) {
            const int i=reverse ? n-1-t : t;
            if (!reach[i]) continue;
            int winner=0;
            double original=0., low=std::numeric_limits<double>::infinity();
            for (int a=0;a<12;++a) {
                x[i][TIP]=tip_at(x[i],reach[i],a);
                const double v=local(i);
                if (a==phase[i]) original=v;
                if (v<low) { low=v; winner=a; }
            }
            if (low<original-1.e-12) { phase[i]=winner; ++moved; }
            x[i][TIP]=tip_at(x[i],reach[i],phase[i]);
        }
        return moved;
    }

    template<bool deriv>
    double evaluate(const Vec& d) {
        if (deriv) {
            std::fill(grad.begin(),grad.end(),Row{});
            std::fill(grad_rho.begin(),grad_rho.end(),0.);
        }
        environment();
        clash=0.;
        for (int i=0;i<n;++i) for (int j=i+1;j<n;++j) {
            const V diff=x[j][CA]-x[i][CA];
            if (dot(diff,diff)>square(bound[i]+bound[j])) continue;
            for (auto a:lists[i].atoms) for (auto b:lists[j].atoms) {
                const double limit=cutoff(a,b);
                if (limit>0.) clash+=exclusion<deriv>(x,grad,a,b,limit);
            }
        }
        debye=0.;
        for (const auto& p:elec) {
            V r=point(x,p.b)-point(x,p.a);
            double d2=dot(r,r);
            if (d2>=256. || d2<=1.e-12) continue;
            double sep=std::sqrt(d2), u=2.5*std::exp(-sep/10.)/sep;
            const auto sw=env::falling(sep,11.,16.);
            debye+=u*sw.value;
            if (deriv) add(grad,p.a,p.b,r*(u*(sw.slope-sw.value*(.1+1./sep))/sep));
        }
        for (const auto& a:links) {
            const int e=a.index;
            const auto value=alignment<deriv>(x,a,coop[e],slope[e]);
            c[e]=value.c;
            if (deriv) {
                add(grad,a.a,a.b,value.g*adj[e]);
                if (a.kind==DIRECTIONAL) {
                    grad[a.a.i][a.a.slot]+=value.ga*adj[e];
                    grad[a.a.i][origin(a.a)]-=value.ga*adj[e];
                    grad[a.b.i][a.b.slot]+=value.gb*adj[e];
                    grad[a.b.i][origin(a.b)]-=value.gb*adj[e];
                }
                if (a.kind==NONPOLAR) {
                    grad_rho[a.a.i]+=value.density*adj[e];
                    grad_rho[a.b.i]+=value.density*adj[e];
                }
            }
        }
        if (deriv) {
            envt.reverse(x,adj.data(),grad_rho.data(),grad);
            bend_gradient(x,grad,bend.data());
        }
        harmonic=0.;
        for (int j=0;j<m;++j) {
            harmonic+=.5*spring[j%3]*d[j]*d[j];
            if (deriv) bend[j]+=spring[j%3]*d[j];
        }
        return raw();
    }

    double mechanical() const { return harmonic+clash+debye+envt.burial+envt.flory; }
    double raw() const {
        double value=mechanical()+penalty;
        for (size_t e=0;e<w.size();++e) value+=adj[e]*c[e];
        return value;
    }

    double adjust(double before, int& calls) {
        double maximum=0.;
        for (int i=0;i<m;++i)
            maximum=std::max(maximum,std::abs(bend[i])/spring[i%3]);
        if (maximum<1.e-14) return before;
        double alpha=std::min({1.,2.*step,.5*deg/maximum});
        Vec trial(m);
        for (int l=0;l<10;++l) {
            for (int i=0;i<m;++i)
                trial[i]=std::clamp(delta[i]-alpha*bend[i]/spring[i%3],-8.*deg,8.*deg);
            construct(trial);
            ++calls;
            double val=evaluate<false>(trial);
            if (val<before-1.e-11) {
                delta.swap(trial);
                step=alpha;
                return val;
            }
            alpha*=.5;
        }
        step=1.;
        construct(delta);
        return evaluate<false>(delta);
    }

    double advance() {
        double drop=0.;
        for (size_t e=0;e<w.size();++e) {
            if (!(c[e]>=-1.e-13 && c[e]<=1.+1.e-13)) ok=false;
            double change=std::clamp(c[e],0.,1.)*velocity[e]-k[e]/3.;
            k[e]+=change;
            drop+=w[e]*change*change;
        }
        coefficients();
        return (5./6.)*drop;
    }

    // Compare all geometries with the same contact rule at equilibrium. For
    // parity, also retain the prior finite side-contact readout at sweep 32.
    void score(double high, bool frozen, double* metrics) const {
        double match=mechanical(), eq=mechanical(), far[2]={high,high};
        if (!frozen) for (int it=0;it<rounds;++it)
            for (int i=0;i<2;++i) far[i]+=i*bessel(far[i]).response-far[i]/3.;
        double isolated[2]={0.,0.}, optimum[2]={0.,minimum(1.)};
        for (int i=0;i<2;++i) isolated[i]=square(far[i])/6.-i*bessel(far[i]).log_i0;
        std::fill(metrics,metrics+8+KINDS,0.);
        for (size_t e=0;e<w.size();++e) {
            const bool rep=kind[e]==MISMATCH || kind[e]==LIKE;
            const bool signed_side=(chemistry==SIGNED || chemistry==FREE) && kind[e]>=NONPOLAR;
            const double v=minimum(c[e])-(signed_side ? optimum[rep] : 0.);
            const double cost=kind[e]<NONPOLAR ? v :
                square(k[e])/6.-c[e]*bessel(k[e]).log_i0-(signed_side ? isolated[rep] : 0.);
            match+=w[e]*cost;
            eq+=w[e]*v;
            metrics[8+kind[e]]+=w[e]*v;
        }
        metrics[0]=eq; metrics[1]=match; metrics[2]=clash; metrics[3]=harmonic;
        metrics[4]=envt.burial; metrics[5]=envt.flory; metrics[6]=debye;
        metrics[7]=raw();
    }
};
} // namespace elastic

extern "C" int elastic_run(int n, const int* aa, const double* data, const double* torsions,
        const double* spring, int chem, int mode, int start, double high,
        double* delta, int* phases, double* metrics, double* trace, double* coords) {
    using namespace elastic;
    Model model(n,aa,data,torsions,spring,static_cast<Chemistry>(chem),start,high);
    const bool frozen=mode==1 || mode==3, flexible=mode!=0;
    model.construct(model.delta);
    trace[0]=model.evaluate<false>(model.delta);
    if (mode==3) {
        // Additional static control: initialize each strength at the optimum
        // for the initial geometry. Zero edges are absent for the entire trial.
        model.fixed_local=true;
        for (size_t e=0;e<model.w.size();++e) model.k[e]=optimal_k(model.c[e]);
        model.coefficients();
        trace[0]=model.raw();
    }
    for (int i=0;i<rounds;++i) {
        const int moved=model.turns(i%2);
        const double after_turn=flexible ? model.evaluate<true>(model.delta) :
                                           model.evaluate<false>(model.delta);
        int calls=0;
        const double after_bend=flexible ? model.adjust(after_turn,calls) : after_turn;
        const double bound=frozen ? 0. : model.advance();
        const double after_step=model.raw();
        double* out=trace+1+5*i;
        out[0]=after_turn; out[1]=after_bend; out[2]=after_step; out[3]=moved; out[4]=calls;
        if (!(after_turn<=trace[i ? 3+5*(i-1) : 0]+1.e-7 && after_bend<=after_turn+1.e-7 &&
              after_step+bound<=after_bend+1.e-7)) return i+1;
    }
    if (!model.ok) return -1;
    model.score(high,frozen,metrics);
    std::copy(model.delta.begin(),model.delta.end(),delta);
    std::copy(model.phase.begin(),model.phase.end(),phases);
    for (int i=0;i<n;++i) for (int j=0;j<4;++j) {
        const V z=model.x[i][j];
        *coords++=z.x; *coords++=z.y; *coords++=z.z;
    }
    return 0;
}

// Expose a single, prescribed state for synthetic finite-difference checks.
extern "C" double elastic_probe(int n, const int* aa, const double* data, const double* torsions,
        const double* spring, int chem, double high, const double* delta, const int* phases,
        double* gradient, double* coordinates) {
    using namespace elastic;
    Model model(n,aa,data,torsions,spring,static_cast<Chemistry>(chem),0,high);
    std::copy(phases,phases+n,model.phase.begin());
    std::copy(delta,delta+model.m,model.delta.begin());
    model.construct(model.delta);
    const double value=model.evaluate<true>(model.delta);
    std::copy(model.bend.begin(),model.bend.end(),gradient);
    for (const auto& row:model.x) for (const auto& p:row) {
        *coordinates++=p.x; *coordinates++=p.y; *coordinates++=p.z;
    }
    return value;
}

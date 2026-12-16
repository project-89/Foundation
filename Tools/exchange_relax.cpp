// Shared mechanical kernel and the previously locked combined control.
#include "water_relax.cpp"
#include "exchange_geometry.hpp"

namespace exchange {
using namespace water;
constexpr double scale=1.60;
enum Rule { Prior, Backbone, Product, Exact };
enum Schedule { Absent, High, Living, Local };

struct Ledger {
    const Rule rule;
    const Schedule schedule;
    std::vector<Group> sites;
    int count;
    struct PairID { int a,b; };
    std::vector<PairID> pairs;
    struct Bond { int a,b; double pre_a,pre_b; EdgeValue h; };
    std::vector<Bond> active;
    Vec burial, unpaired, strength, log_i0, adjoint, omit;
    std::vector<int> tip;
    double cost=0., lag=0.;

    Ledger(const Contacts& model,Rule kind,Schedule mode,double high)
        : rule(kind),schedule(mode),sites(groups(model,kind!=Backbone)),count(sites.size()),
          burial(count),unpaired(count),strength(count,mode==Absent ? 0. : high),
          log_i0(count,bessel(strength[0]).log_i0),adjoint(count),omit(count),tip(model.n,-1) {
        for (int i=0;i<count;++i) {
            const auto a=sites[i];
            if (a.slot==TIP) tip[a.i]=i;
            for (int j=i+1;j<count;++j) {
                const auto b=sites[j];
                if (std::abs(a.i-b.i)>=3 && ((a.donor && b.accept) || (b.donor && a.accept)))
                    pairs.push_back({i,j});
            }
        }
    }

    double credit(int i) const { return std::min(burial[i],1.-unpaired[i]); }
    double deficit(double b,double u) const {
        return rule==Product ? b*u : std::max(0.,b-(1.-u));
    }

    // The extra strength is attached to a site's aggregate internal replacement.
    // Subtract its equilibrium value so equilibrium scores do not pay twice.
    double residual(int i,double e) const {
        return schedule==Absent ? 0. : square(strength[i])/6.-e*log_i0[i]-minimum(e);
    }
    double site_value(int i,double b,double u) const {
        return scale*(deficit(b,u)+residual(i,std::min(b,1.-u)));
    }

    static double shell(const Chain& x,Group a) {
        double s=0.;
        for (int j=0;j<static_cast<int>(x.size());++j) if (std::abs(a.i-j)>=3) {
            V v=x[j][CA]-x[a.i][a.slot];
            const double d2=dot(v,v);
            if (d2<10.5*10.5) s+=env::falling(std::sqrt(d2),5.5,10.5).value;
        }
        return s/(6.+s);
    }

    template<bool deriv>
    void evaluate(const Chain& x,Chain& g) {
        active.clear();
        std::fill(unpaired.begin(),unpaired.end(),1.);
        for (auto [i,j]:pairs) {
            const auto h=gate<deriv>(x,sites[i],sites[j]);
            if (!h.c) continue;
            if (deriv) active.push_back({i,j,unpaired[i],unpaired[j],h});
            unpaired[i]*=1.-h.c;
            unpaired[j]*=1.-h.c;
        }
        cost=lag=0.;
        for (int i=0;i<count;++i) {
            const auto a=sites[i];
            const double b=burial[i]=shell(x,a), u=unpaired[i], e=credit(i);
            cost+=scale*deficit(b,u);
            lag+=scale*residual(i,e);
            if (!deriv) continue;
            // At the hinge take the covered branch of max(0,B-I).
            const double dl=schedule==Absent ? 0. : bessel(optimal_k(e)).log_i0-log_i0[i];
            const bool unmet=b>1.-u;
            const double db=rule==Product ? u : (unmet ? 1. : dl);
            adjoint[i]=scale*(rule==Product ? b : (unmet ? 1.-dl : 0.));
            if (db==0.) continue;
            const double ds=scale*db*square(1.-b)/6.;
            for (int j=0;j<static_cast<int>(x.size());++j) if (std::abs(a.i-j)>=3) {
                const V v=x[j][CA]-x[a.i][a.slot];
                const double d2=dot(v,v);
                if (d2<=5.5*5.5 || d2>=10.5*10.5) continue;
                const double d=std::sqrt(d2);
                const auto t=v*(ds*env::falling(d,5.5,10.5).slope/d);
                g[j][CA]+=t;
                g[a.i][a.slot]-=t;
            }
        }
        if constexpr (deriv) for (auto it=active.rbegin();it!=active.rend();++it) {
            const auto& h=it->h;
            const int i=it->a,j=it->b;
            const double factor=-(it->pre_a*adjoint[i]+it->pre_b*adjoint[j]);
            adjoint[i]*=1.-h.c;
            adjoint[j]*=1.-h.c;
            const auto a=sites[i], b=sites[j];
            g[a.i][a.slot]+=(h.ga-h.g)*factor;
            g[b.i][b.slot]+=(h.gb+h.g)*factor;
            g[a.i][a.anchor]-=h.ga*factor;
            g[b.i][b.anchor]-=h.gb*factor;
        }
    }

    // For a rotating polar tip, form the product excluding that site once.
    // Neighbor burial uses Cα centers only. Only the turning site's shell moves.
    void prepare(const Chain& x,int k) {
        std::fill(omit.begin(),omit.end(),1.);
        for (auto [i,j]:pairs) if (i!=k && j!=k) {
            const double u=1.-gate<false>(x,sites[i],sites[j]).c;
            omit[i]*=u;
            omit[j]*=u;
        }
    }
    double local(const Chain& x,int k) const {
        if (k<0) return 0.;
        double u=1., effect=0.;
        for (int j=0;j<count;++j) if (j!=k) {
            const double h=gate<false>(x,sites[k],sites[j]).c;
            if (!h) continue;
            effect+=site_value(j,burial[j],omit[j]*(1.-h))-site_value(j,burial[j],omit[j]);
            u*=1.-h;
        }
        return effect+site_value(k,shell(x,sites[k]),u);
    }
    void freeze_initial() {
        for (int i=0;i<count;++i) {
            strength[i]=optimal_k(credit(i));
            log_i0[i]=bessel(strength[i]).log_i0;
        }
    }
    double update(double* stats) {
        if (schedule!=Living) return 0.;
        const double old=lag;
        double change=0.;
        lag=0.;
        for (int i=0;i<count;++i) {
            const double e=credit(i), k=strength[i], step=e*bessel(k).response-k/3.;
            strength[i]+=step;
            log_i0[i]=bessel(strength[i]).log_i0;
            lag+=scale*residual(i,e);
            change+=scale*step*step;
            stats[0]+=step>1.e-10;
            stats[1]+=step< -1.e-10;
            stats[2]=std::max(stats[2],e);
            stats[3]=std::max(stats[3],step);
            stats[4]=std::min(stats[4],step);
        }
        stats[5]+=old-lag;
        return (5./6.)*change;
    }
    void export_rows(double* info,double* rows) const {
        info[0]=count;
        info[1]=cost;
        info[2]=lag;
        for (int i=0;i<count;++i) {
            *rows++=sites[i].i;
            *rows++=sites[i].slot;
            *rows++=burial[i];
            *rows++=1.-unpaired[i];
            *rows++=strength[i];
        }
    }
};

struct Dynamics : Solver {
    Ledger ledger;
    Dynamics(int n,const int* a,const double* data,const double* initial,const double* stiff,
             int start,double high,Rule kind,Schedule mode)
        : Solver(n,a,data,initial,stiff,start,high,1,true),ledger(*this,kind,mode,high) {}

    double total() const { return current()+ledger.cost+ledger.lag; }
    template<bool deriv>
    double energy(const Vec& d) {
        evaluate<deriv>(d);
        measure(deriv);
        ledger.evaluate<deriv>(x,grad);
        local_rama=rama(n,aa,theta.data(),deriv ? torsion_grad.data() : nullptr);
        omega=0.;
        for (int i=1;i<n;++i) {
            const double z=theta[2*n+i]-center[i];
            omega+=.5*stiffness_omega*z*z;
            if (deriv) torsion_grad[2*n+i]=stiffness_omega*z;
        }
        if (deriv) {
            cap_gradient();
            bend_gradient(x,grad,bend.data());
            for (int j=0;j<m;++j) bend[j]+=spring[j%3]*d[j];
            torque(x,grad,torsion_grad.data());
            peptide_gradient(x,grad,torsion_grad.data()+2*n);
        }
        return total();
    }
    int rotate(bool reverse) {

        int moved=0;
        for (int j=0;j<n;++j) {
            const int i=reverse ? n-1-j : j;
            if (!reach[i]) continue;
            const int id=ledger.tip[i];
            if (id>=0) ledger.prepare(x,id);
            int winner=0;
            double old=0., low=std::numeric_limits<double>::infinity();
            for (int a=0;a<12;++a) {
                x[i][TIP]=tip_at(x[i],reach[i],a);
                const double v=local(i)+local_extra(i,false)+ledger.local(x,id);
                if (a==phase[i]) old=v;
                if (v<low) { low=v; winner=a; }
            }
            if (low<old-1.e-12) { phase[i]=winner; ++moved; }
            x[i][TIP]=tip_at(x[i],reach[i],phase[i]);
            local_extra(i,true);
            if (id>=0) ledger.burial[id]=Ledger::shell(x,ledger.sites[id]);
        }
        return moved;
    }


    // Same guarded joint step as water_relax.cpp, using the complete trial energy.
    double move(double before,double* receipt) {
        direction();
        double alpha=1.;
        for (int i=0;i<m+3*n;++i) {
            if (!std::isfinite(q[i])) { ok=false; return before; }
            const double limit=(i<m ? .5 : 2.5)*deg;
            if (std::abs(q[i])>limit) alpha=std::min(alpha,limit/std::abs(q[i]));
        }
        const Vec old=theta;
        Vec trial(m);
        std::vector<V> initial(n);
        for (int i=0;i<n;++i) initial[i]=x[i][CA];
        receipt[4]=receipt[5]=receipt[6]=0.;
        for (int attempt=0;attempt<10;++attempt,alpha*=.5) {
            ++receipt[4];
            for (int j=0;j<m;++j)
                trial[j]=std::clamp(delta[j]+alpha*q[j],-8.*deg,8.*deg);
            for (int j=0;j<2*n;++j) theta[j]=old[j]+alpha*q[m+j];
            if (mobile) for (int i=1;i<n;++i) {
                const int j=2*n+i;
                theta[j]=std::clamp(old[j]+alpha*q[m+j],center[i]-radius[i],center[i]+radius[i]);
            }
            construct(trial);
            V mean{};
            for (int i=0;i<n;++i) mean+=x[i][CA]-initial[i];
            mean=mean/n;
            double peak=0., total=0.;
            for (int i=0;i<n;++i) {
                const V u=x[i][CA]-initial[i]-mean;
                const double d2=dot(u,u);
                peak=std::max(peak,d2);
                total+=d2;
            }
            if (peak>1./64. || total>n/256.) continue;
            const double value=energy<false>(trial);
            if (value<before-1.e-11) {
                delta.swap(trial);
                receipt[5]=std::sqrt(peak);
                receipt[6]=std::sqrt(total/n);
                return value;
            }
        }
        std::copy(old.begin(),old.end(),theta.begin());
        construct(delta);
        return energy<false>(delta);
    }
};
} // namespace exchange

extern "C" int exchange_run(int n,const int* aa,const double* data,const double* input,
        const double* stiffness,int rule,int channel,int contacts,int start,double high,double* delta,
        int* phase,double* metrics,double* trace,double* coords,double* torsions,double* info,double* sites) {
    using namespace exchange;
    if (rule==Prior) {
        const int rc=water_run(n,aa,data,input,stiffness,3,1,2,start,high,delta,phase,metrics,
                               trace,coords,torsions);
        if (rc) return rc;
        // Reprice all prior endpoints under the new equilibrium rule, with no further motion.
        Dynamics fixed(n,aa,data,torsions,stiffness,start,high,Exact,Absent);
        std::copy(phase,phase+n,fixed.phase.begin());
        std::copy(delta,delta+fixed.m,fixed.delta.begin());
        fixed.construct(fixed.delta);
        fixed.ledger.evaluate<false>(fixed.x,fixed.grad);
        fixed.ledger.export_rows(info,sites);
        return 0;
    }
    Dynamics model(n,aa,data,input,stiffness,start,high,Rule(rule),Schedule(channel));
    const bool frozen=contacts!=Living;
    auto& ledger=model.ledger;
    model.construct(model.delta);
    model.energy<false>(model.delta);
    metrics[base_metrics+9]=model.clash;
    if (contacts==Local) {
        model.fixed_local=true;
        for (size_t e=0;e<model.w.size();++e) model.k[e]=optimal_k(model.c[e]);
        model.coefficients();
    }
    if (channel==Local) {
        ledger.freeze_initial();
        ledger.evaluate<false>(model.x,model.grad);
    }
    double last=trace[0]=model.total();
    for (int i=0;i<rounds;++i) {
        double* out=trace+1+7*i;
        out[3]=model.rotate(i%2);
        out[0]=model.energy<true>(model.delta);
        out[1]=model.move(out[0],out);
        const double contact_drop=frozen ? 0. : model.advance();
        const double expected=ledger.update(info+3);
        out[2]=model.total();
        if (!(out[0]<=last+1.e-7 && out[1]<=out[0]+1.e-7 &&
              out[2]+contact_drop+expected<=out[1]+1.e-7 && model.ok)) return i+1;
        last=out[2];
    }
    model.record(high,frozen,metrics);
    ledger.export_rows(info,sites);
    std::copy(model.theta.begin(),model.theta.end(),torsions);
    std::copy(model.delta.begin(),model.delta.end(),delta);
    std::copy(model.phase.begin(),model.phase.end(),phase);
    for (int i=0;i<n;++i) for (int j=0;j<4;++j) {
        const V v=model.x[i][j];
        *coords++=v.x; *coords++=v.y; *coords++=v.z;
    }
    return 0;
}

// Synthetic conformance only. The ledger is priced at a fixed positive strength.
extern "C" double exchange_probe(int n,const int* aa,const double* data,const double* input,
        const double* stiffness,int rule,int channel,double high,const double* delta,double* grad,
        double* info,double* sites) {
    using namespace exchange;
    Dynamics model(n,aa,data,input,stiffness,2,high,Rule(rule),Schedule(channel));
    std::copy(delta,delta+model.m,model.delta.begin());
    model.construct(model.delta);
    const double value=model.energy<true>(model.delta);
    std::copy(model.bend.begin(),model.bend.end(),grad);
    std::copy(model.torsion_grad.begin(),model.torsion_grad.end(),grad+model.m);
    model.ledger.export_rows(info,sites);
    return value;
}

extern "C" double exchange_turn_check(int n,const int* aa,const double* data,const double* input,
        const double* stiffness,int rule,int channel,double high) {
    using namespace exchange;
    Dynamics model(n,aa,data,input,stiffness,2,high,Rule(rule),Schedule(channel));
    model.construct(model.delta);
    model.energy<false>(model.delta);
    auto& l=model.ledger;
    double peak=0.;
    for (int i=0;i<n;++i) if (l.tip[i]>=0) {
        const int k=l.tip[i];
        l.prepare(model.x,k);
        const double old=l.local(model.x,k);
        const double base=l.cost+l.lag;
        for (int j=0;j<12;++j) {
            model.x[i][TIP]=tip_at(model.x[i],model.reach[i],j);
            const double change=l.local(model.x,k)-old;
            l.evaluate<false>(model.x,model.grad);
            peak=std::max(peak,std::abs(change-(l.cost+l.lag-base)));
        }
    }
    return peak;
}

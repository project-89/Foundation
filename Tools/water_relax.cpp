// The archived worker is compiled unchanged for a direct control comparison.
#include "twist_relax.cpp"
#include "water_polar.hpp"

namespace water {
using namespace twist;
constexpr double pi = 3.14159265358979323846;
constexpr double stiffness_omega = 49.768291/2.;
constexpr int base_metrics = 8+KINDS;

// Principal deviation from trans. Use a fixed branch around the initial trans
// center throughout a trial, with a cap at least as wide as its initial state.
inline double offset(double x) { return std::remainder(x-pi,2.*pi); }

// Reverse downstream torque about C[i-1] -> N[i]. The hydrogen on N[i]
// rotates with CA[i]. All proximal sites stay on the upstream side.
inline void peptide_gradient(const Chain& x,const Chain& g,double* out) {
    V sum{}, moment{};
    for (int i=static_cast<int>(x.size())-1;i>0;--i) {
        const V p=x[i][NIT];
        if (i+1<static_cast<int>(x.size())) moment+=cross(x[i+1][NIT]-p,sum);
        for (int a=0;a<8;++a) {
            moment+=cross(x[i][a]-p,g[i][a]);
            sum+=g[i][a];
        }
        out[i]+=dot(unit(p-x[i-1][CAR]),moment);
    }
}

struct Solver : Coupled {
    const bool saturate, balance, mobile;
    Vec loads, cache, slopes, shifts, density_adj, center, radius;
    double cap=0., dry=0., omega=0.;
    double polar_stats[6]{};
    Solver(int count,const int* types,const double* data,const double* initial,
           const double* stiff,int start,double high,int law,bool move)
       : Coupled(count,types,data,initial,stiff,start,high),
         saturate(law&1),balance(law&2),mobile(move),
         loads(n),cache(w.size()),slopes(w.size()),shifts(n),density_adj(n),center(n),radius(n) {
        torsion_grad.resize(3*n);
        q.resize(m+3*n);
        for (int i=1;i<n;++i) {
            const double z=offset(theta[2*n+i]);
            center[i]=theta[2*n+i]-z;
            radius[i]=std::max(15.*deg,std::abs(z));
        }
    }
    // Per-site load is half the incident equilibrium reward. Subtract the
    // duplicated solvent reward once, independently of transient K. The same
    // correction applies to turns, motion, energy acceptance and readout.
    double excess(int i,double z) const {
        return z>0. ? z*z/(1.60*hydro[i]+z) : 0.;
    }
    double slope_excess(int i) const {
        const double z=loads[i], h=1.60*hydro[i];
        return z>0. ? 1.-square(h/(h+z)) : 0.;
    }
    double reward(const Link& link,double a,bool deriv) {
        const int e=link.index;
        if (!deriv) return -.5*w[e]*minimum(a);
        const double root=optimal_k(a);
        const double log=bessel(root).log_i0;
        slopes[e]=.5*w[e]*log;
        return .5*w[e]*(a*log-root*root/6.);
    }
    void measure(bool deriv) {
        std::fill(loads.begin(),loads.end(),0.);
        for (const auto& l:links) if (l.kind==NONPOLAR) {
            const double z=cache[l.index]=reward(l,c[l.index],deriv);
            loads[l.a.i]+=z;
            loads[l.b.i]+=z;
        }
        cap=0.;
        for (int i=0;i<n;++i) cap+=excess(i,loads[i]);
    }
    void cap_gradient() {
        std::fill(density_adj.begin(),density_adj.end(),0.);
        for (const auto& l:links) if (l.kind==NONPOLAR && slopes[l.index]!=0.) {
            const int e=l.index,i=l.a.i,j=l.b.i;
            // Envelope derivative of -min_K V(c,K) is log I0(K*(c)).
            const double factor=slopes[e]*(slope_excess(i)+slope_excess(j));
            const auto value=alignment<true>(x,l,coop[e],slope[e]);
            add(grad,l.a,l.b,value.g*factor);
            density_adj[i]+=factor*value.density;
            density_adj[j]+=factor*value.density;
        }
        // Only the density path of the common environment is needed again.
        for (int i=0;i<n;++i) if (hydro[i]>.35)
            for (int j=i+3;j<n;++j) if (hydro[j]>.35) {
                V r=x[j][SC]-x[i][SC];
                const double r2=dot(r,r);
                if (r2<=5.5*5.5 || r2>=10.5*10.5) continue;
                const double d=std::sqrt(r2);
                const double scale=density_adj[i]*hydro[j]+density_adj[j]*hydro[i];
                V v=r*(scale*env::falling(d,5.5,10.5).slope/d);
                grad[i][SC]-=v;
                grad[j][SC]+=v;
            }
    }
    // Multiple split-site links to the same partner must be accumulated
    // before applying its nonlinear correction.
    double local_extra(int i,bool commit) {
        std::fill(shifts.begin(),shifts.end(),0.);
        for (int id:lists[i].tip_links) {
            const auto& l=links[id];
            if (l.kind!=NONPOLAR) continue;
            const int e=l.index;
            const double a=alignment<false>(x,l,coop[e],slope[e]).c;
            const double z=reward(l,a,false), change=z-cache[e];
            shifts[l.a.i]+=change;
            shifts[l.b.i]+=change;
            if (commit) cache[e]=z;
        }
        double difference=0.;
        for (int j=0;j<n;++j) if (shifts[j]!=0.) {
            const double z=loads[j]+shifts[j];
            difference+=excess(j,z)-excess(j,loads[j]);
            if (commit) loads[j]=z;
        }
        return difference;
    }
    int rotate(bool reverse) {
        if (!saturate) return turns(reverse);
        int moved=0;
        for (int j=0;j<n;++j) {
            const int i=reverse ? n-1-j : j;
            if (!reach[i]) continue;
            int winner=0;
            double old=0., low=std::numeric_limits<double>::infinity();
            for (int a=0;a<12;++a) {
                x[i][TIP]=tip_at(x[i],reach[i],a);
                const double v=local(i)+local_extra(i,false);
                if (a==phase[i]) old=v;
                if (v<low) { low=v; winner=a; }
            }
            if (low<old-1.e-12) { phase[i]=winner; ++moved; }
            x[i][TIP]=tip_at(x[i],reach[i],phase[i]);
            local_extra(i,true);
        }
        return moved;
    }

    double current() const { return raw()+local_rama+omega+cap+dry; }
    template<bool deriv>
    double energy(const Vec& d) {
        evaluate<deriv>(d);
        if (saturate) measure(deriv);
        if (balance) dry=polar<deriv>(x,aa,grad,polar_stats);
        local_rama=rama(n,aa,theta.data(),deriv ? torsion_grad.data() : nullptr);
        omega=0.;
        if (mobile) for (int i=1;i<n;++i) {
            const double z=theta[2*n+i]-center[i];
            omega+=.5*stiffness_omega*z*z;
            if (deriv) torsion_grad[2*n+i]=stiffness_omega*z;
        }
        if (deriv) {
            if (saturate) cap_gradient();
            if (saturate || balance) {
                bend_gradient(x,grad,bend.data());
                for (int j=0;j<m;++j) bend[j]+=spring[j%3]*d[j];
            }
            torque(x,grad,torsion_grad.data());
            if (mobile) peptide_gradient(x,grad,torsion_grad.data()+2*n);
        }
        return current();
    }

    void direction() {
        if (!mobile) { Metric{}.solve(*this,torsion_grad,true,q); return; }
        // Extend the exact scalar elimination in twist_relax.cpp by one
        // additional hinge between each carbonyl and its following nitrogen.
        Metric h;
        h.path.reserve(6*n+3);
        auto open=[&](int slot,V left,V mid,V right) {
            h.pivot(slot,mid,cross(left-mid,right-mid),bend[slot],spring[slot%3]);
        };
        for (int i=n-1;i>=0;--i) {
            const auto& row=x[i];
            const V nit=row[NIT],ca=row[CA],car=row[CAR];
            if (i+1<n) {
                const auto& next=x[i+1];
                open(3*i+2,car,next[NIT],next[CA]);
                const int k=2*n+i+1;
                h.pivot(m+k,next[NIT],next[NIT]-car,torsion_grad[k],stiffness_omega);
                open(3*i+1,ca,car,next[NIT]);
                h.pivot(m+n+i,car,car-ca,torsion_grad[n+i],angular);
            }
            open(3*i,nit,ca,car);
            if (i>0) h.pivot(m+i,ca,ca-nit,torsion_grad[i],angular);
            h.site(ca);
        }
        for (int j=3;j<6;++j) {
            Six axis{};
            axis[j]=1.;
            h.add(-1,axis,0.,0.);
        }
        Six v{};
        for (auto it=h.path.rbegin();it!=h.path.rend();++it) {
            const double z=it->bias+inner(it->response,v);
            if (it->slot>=0) q[it->slot]=z;
            for (int j=0;j<6;++j) v[j]+=it->axis[j]*z;
        }
    }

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
    void record(double high,bool frozen,double* result) {
        score(high,frozen,result);
        // Record both possible charges even for a law in which one is absent.
        if (!saturate) measure(false);
        if (!balance) dry=polar<false>(x,aa,grad,polar_stats);
        result[base_metrics]=local_rama;
        result[base_metrics+1]=cap;
        result[base_metrics+2]=dry;
        std::copy(polar_stats,polar_stats+6,result+base_metrics+3);
    }
};
} // namespace water

extern "C" int water_run(int n,const int* aa,const double* data,const double* input,
        const double* stiffness,int law,int mobile,int mode,int start,double high,double* delta,
        int* phase,double* metrics,double* trace,double* coords,double* torsions) {
    using namespace water;
    Solver model(n,aa,data,input,stiffness,start,high,law,mobile);
    const bool frozen=mode==1 || mode==3;
    model.construct(model.delta);
    model.energy<false>(model.delta);
    metrics[base_metrics+9]=model.clash;
    if (mode==3) {
        model.fixed_local=true;
        for (size_t e=0;e<model.w.size();++e) model.k[e]=optimal_k(model.c[e]);
        model.coefficients();
    }
    double last=trace[0]=model.current();
    for (int i=0;i<rounds;++i) {
        double* out=trace+1+7*i;
        out[3]=model.rotate(i%2);
        out[0]=model.energy<true>(model.delta);
        out[1]=model.move(out[0],out);
        const double drop=frozen ? 0. : model.advance();
        out[2]=model.current();
        if (!(out[0]<=last+1.e-7 && out[1]<=out[0]+1.e-7 &&
              out[2]+drop<=out[1]+1.e-7 && model.ok)) return i+1;
        last=out[2];
    }
    model.record(high,frozen,metrics);
    std::copy(model.theta.begin(),model.theta.end(),torsions);
    std::copy(model.delta.begin(),model.delta.end(),delta);
    std::copy(model.phase.begin(),model.phase.end(),phase);
    for (int i=0;i<n;++i) for (int j=0;j<4;++j) {
        const V v=model.x[i][j];
        *coords++=v.x; *coords++=v.y; *coords++=v.z;
    }
    return 0;
}

extern "C" double water_probe(int n,const int* aa,const double* data,const double* input,
        const double* stiffness,int law,int start,double high,const double* delta,
        double* grad,double* q,double* ca,double* metrics) {
    using namespace water;
    Solver model(n,aa,data,input,stiffness,start,high,law,true);
    std::copy(delta,delta+model.m,model.delta.begin());
    model.construct(model.delta);
    const double value=model.energy<true>(model.delta);
    model.direction();
    std::copy(model.bend.begin(),model.bend.end(),grad);
    std::copy(model.torsion_grad.begin(),model.torsion_grad.end(),grad+model.m);
    std::copy(model.q.begin(),model.q.end(),q);
    for (const auto& r:model.x) {
        *ca++=r[CA].x; *ca++=r[CA].y; *ca++=r[CA].z;
    }
    model.record(high,false,metrics);
    return value;
}

// Compare the incremental turn calculation against full energy enumeration on
// the same geometry. This diagnostic does not return or select a trajectory.
extern "C" double water_turn_check(int n,const int* aa,const double* data,const double* input,
        const double* stiffness,double high) {
    using namespace water;
    Solver fast(n,aa,data,input,stiffness,2,high,3,true);
    Solver full(n,aa,data,input,stiffness,2,high,3,true);
    double peak=0.;
    for (auto* p:{&fast,&full}) {
        p->construct(p->delta);
        p->energy<false>(p->delta);
        p->advance();
    }
    for (int i=0;i<n;++i) if (full.reach[i]) {
        const double prev=full.energy<false>(full.delta);
        const double base=fast.local(i);
        int best=2;
        double low=prev;
        for (int j=0;j<12;++j) {
            fast.x[i][TIP]=full.x[i][TIP]=tip_at(fast.x[i],fast.reach[i],j);
            const double value=full.energy<false>(full.delta);
            const double change=fast.local(i)-base+fast.local_extra(i,false);
            peak=std::max(peak,std::abs(change-(value-prev)));
            if (value<low) { low=value; best=j; }
        }
        fast.x[i][TIP]=full.x[i][TIP]=tip_at(fast.x[i],fast.reach[i],best);
        fast.local_extra(i,true);
    }
    return peak;
}

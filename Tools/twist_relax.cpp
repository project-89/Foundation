// Keep the archived geometry and contact model byte-for-byte unchanged.
#include "elastic_relax.cpp"
#include "twist_torques.hpp"

namespace twist {
using namespace elastic;
using Six = std::array<double,6>;
struct Hinge {
    int slot;  // angle index, or -1 for a free translation
    Six axis, response;
    double bias;
};
constexpr double positional=18., angular=10.;

inline double inner(const Six& a,const Six& b) {
    double y=0.;
    for (int i=0;i<6;++i) y+=a[i]*b[i];
    return y;
}

// Minimize g.q + q.D.q/2 + positional/2 sum_i |J_i q + t|^2.
// A downstream velocity is omega x r + v. Eliminating one scalar hinge
// at a time keeps a 6-by-6 quadratic on the incoming velocity field.
// Three free translations eliminate the mean C-alpha motion.
struct Metric {
    std::array<Six,6> a{};
    Six b{};
    std::vector<Hinge> path;

    void site(V r) {
        const Six j[3]={{0.,r.z,-r.y,1.,0.,0.},{-r.z,0.,r.x,0.,1.,0.},
                        {r.y,-r.x,0.,0.,0.,1.}};
        for (const Six& row:j)
            for (int u=0;u<6;++u) for (int v=0;v<6;++v)
                a[u][v]+=positional*row[u]*row[v];
    }
    void add(int slot,Six axis,double g,double stiffness) {
        Six h{};
        for (int u=0;u<6;++u) h[u]=inner(a[u],axis);
        const double denom=stiffness+inner(axis,h);
        Six response{};
        const double bias=-(g+inner(b,axis))/denom;
        for (int u=0;u<6;++u) {
            response[u]=-h[u]/denom;
            b[u]+=h[u]*bias;
            for (int v=0;v<6;++v) a[u][v]+=response[u]*h[v];
        }
        path.push_back({slot,axis,response,bias});
    }
    void pivot(int slot,V p,V axis,double g,double stiffness) {
        const V w=unit(axis), v=cross(p,w);
        add(slot,{w.x,w.y,w.z,v.x,v.y,v.z},g,stiffness);
    }
    void solve(const Model& model,const Vec& torsion_grad,bool twist_on,Vec& q) {
        const int n=model.n,m=model.m;
        path.reserve(5*n+3);
        auto open=[&](int slot,V left,V center,V right) {
            pivot(slot,center,cross(left-center,right-center),model.bend[slot],model.spring[slot%3]);
        };
        // In reverse order, add all sites reached by a hinge before eliminating it.
        for (int i=n-1;i>=0;--i) {
            const auto& row=model.x[i];
            const V nit=row[NIT],ca=row[CA],car=row[CAR];
            if (i+1<n) {
                const auto& next=model.x[i+1];
                open(3*i+2,car,next[NIT],next[CA]);
                open(3*i+1,ca,car,next[NIT]);
                if (twist_on) pivot(m+n+i,car,car-ca,torsion_grad[n+i],angular);
            }
            open(3*i,nit,ca,car);
            if (twist_on && i>0) pivot(m+i,ca,ca-nit,torsion_grad[i],angular);
            site(ca);
        }
        for (int i=3;i<6;++i) {
            Six s{}; s[i]=1.;
            add(-1,s,0.,0.);
        }
        Six v{};
        for (auto it=path.rbegin();it!=path.rend();++it) {
            const double z=it->bias+inner(it->response,v);
            if (it->slot>=0) q[it->slot]=z;
            for (int i=0;i<6;++i) v[i]+=it->axis[i]*z;
        }
    }
};

struct Coupled : Model {
    Vec theta, torsion_grad, q;
    double local_rama=0.;
    Coupled(int count,const int* types,const double* data,const double* start_x,
            const double* stiffness,int start,double high)
      : Model(count,types,data,start_x,stiffness,FREE,start,high),
        theta(start_x,start_x+3*count),torsion_grad(2*count),q(m+2*count) {
        torsions=theta.data();
    }
    double gradients(bool twist_on) {
        const double base=evaluate<true>(delta);
        local_rama=rama(n,aa,theta.data(),torsion_grad.data());
        torque(x,grad,torsion_grad.data());
        Metric{}.solve(*this,torsion_grad,twist_on,q);
        return base+local_rama;
    }
    // The finite move is checked in Cartesian space. No linear approximation
    // to displacement enters the acceptance rule.
    double search(double before,double* receipt) {
        double alpha=1.;
        for (int i=0;i<m+2*n;++i) {
            if (!std::isfinite(q[i])) { ok=false; return before; }
            const double limit=(i<m ? .5 : 2.5)*deg;
            if (std::abs(q[i])>limit) alpha=std::min(alpha,limit/std::abs(q[i]));
        }
        const Vec old=theta;
        Vec trial(m);
        std::vector<V> initial(n);
        for (int i=0;i<n;++i) initial[i]=x[i][CA];
        receipt[4]=receipt[5]=receipt[6]=0.;
        for (int h=0;h<10;++h,alpha*=.5) {
            ++receipt[4];
            for (int i=0;i<m;++i)
                trial[i]=std::clamp(delta[i]+alpha*q[i],-8.*deg,8.*deg);
            for (int i=0;i<2*n;++i) theta[i]=old[i]+alpha*q[m+i];
            construct(trial);
            V mean{};
            for (int i=0;i<n;++i) mean+=x[i][CA]-initial[i];
            mean=mean/n;
            double peak=0., total=0.;
            for (int i=0;i<n;++i) {
                const V change=x[i][CA]-initial[i]-mean;
                const double d2=dot(change,change);
                peak=std::max(peak,d2);
                total+=d2;
            }
            if (peak>1./64. || total>n/256.) continue;
            const double term=rama(n,aa,theta.data(),nullptr);
            const double value=evaluate<false>(trial)+term;
            if (value<before-1.e-11) {
                delta.swap(trial);
                local_rama=term;
                receipt[5]=std::sqrt(peak);
                receipt[6]=std::sqrt(total/n);
                return value;
            }
        }
        std::copy(old.begin(),old.end(),theta.begin());
        construct(delta);
        return evaluate<false>(delta)+local_rama;
    }
};
} // namespace twist

// mode: 0 damped bend, 1 coupled frozen-high, 2 coupled live, 3 coupled local-frozen.
// The constant omega cost is added by the caller.
extern "C" int twist_run(int n,const int* aa,const double* data,const double* input,
        const double* stiffness,int mode,int start,double high,double* delta,int* phase,
        double* metrics,double* trace,double* coords,double* torsions) {
    using namespace twist;
    Coupled model(n,aa,data,input,stiffness,start,high);
    const bool frozen=mode==1 || mode==3;
    model.construct(model.delta);
    model.evaluate<false>(model.delta);
    metrics[8+KINDS+1]=model.clash;
    if (mode==3) {
        model.fixed_local=true;
        for (size_t e=0;e<model.w.size();++e) model.k[e]=optimal_k(model.c[e]);
        model.coefficients();
    }
    double last=trace[0]=model.raw()+rama(n,aa,input,nullptr);
    for (int i=0;i<rounds;++i) {
        double* out=trace+1+7*i;
        out[3]=model.turns(i%2);
        out[0]=model.gradients(mode!=0);
        out[1]=model.search(out[0],out);
        const double drop=frozen ? 0. : model.advance();
        out[2]=model.raw()+model.local_rama;
        if (!(out[0]<=last+1.e-7 && out[1]<=out[0]+1.e-7 &&
              out[2]+drop<=out[1]+1.e-7 && model.ok)) return i+1;
        last=out[2];
    }
    model.score(high,frozen,metrics);
    metrics[8+KINDS]=model.local_rama;
    std::copy(model.theta.begin(),model.theta.end(),torsions);
    std::copy(model.delta.begin(),model.delta.end(),delta);
    std::copy(model.phase.begin(),model.phase.end(),phase);
    for (int i=0;i<n;++i) for (int j=0;j<4;++j) {
        const auto v=model.x[i][j];
        *coords++=v.x; *coords++=v.y; *coords++=v.z;
    }
    return 0;
}

extern "C" double twist_probe(int n,const int* aa,const double* data,const double* input,
        const double* stiffness,int start,double high,const double* delta,
        double* grad,double* q,double* ca) {
    using namespace twist;
    Coupled model(n,aa,data,input,stiffness,start,high);
    std::copy(delta,delta+model.m,model.delta.begin());
    model.construct(model.delta);
    const double v=model.gradients(true);
    std::copy(model.bend.begin(),model.bend.end(),grad);
    std::copy(model.torsion_grad.begin(),model.torsion_grad.end(),grad+model.m);
    std::copy(model.q.begin(),model.q.end(),q);
    for (auto& r:model.x) {
        *ca++=r[CA].x; *ca++=r[CA].y; *ca++=r[CA].z;
    }
    return v;
}

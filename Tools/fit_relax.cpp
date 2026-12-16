// Use the prior packing grid, proposal order, exchange law and pair masks.
// Rebuild those tables after each accepted joint move. No reference geometry.
#include "fit_hinges.hpp"
#include "proton_profile.hpp"
#include "tip_packing.cpp"
#include <memory>

namespace fit {
using tips::Packing;
using tips::Indices;
struct Pose {
    tips::Body body;
    Geometry cone;
    V pin;
};
inline Pose pose(const Row& r,int i,int a,int s) {
    auto atoms=tips::build(r,a,s);
    return {tips::body(r,i,a,atoms,{},true),geometry(r,i,a,atoms),proton::anchor(a,r,atoms)};
}
inline tips::PairData pair(const Pose& a,const Pose& b,int rule) {
    if (rule>=2) return proton::measure(a.body,b.body,a.cone,b.cone,a.pin,b.pin,rule==3);
    return rule ? measure(a.body,b.body,a.cone,b.cone) : tips::measure(a.body,b.body);
}

// An eligible gated contact is always in the old support. The cached move
// masks may thus overestimate the affected groups, never underestimate them.
void restrict_grid(Packing& p,int rule) {
    std::vector<std::vector<Pose>> grid(p.n);
    for (int i=0;i<p.n;++i) for (int s=0;s<p.counts[i];++s)
        grid[i].push_back(pose(p.frames[i],i,p.aa[i],s));
    for (auto& e:p.edges) for (int k=0;k<int(e.table.size());++k) {
        auto& list=e.table[k].contacts;
        if (list.empty()) continue;
        const auto d=pair(grid[e.i][k/e.width],grid[e.j][k%e.width],rule);
        list.clear();
        for (int u=0;u<3;++u) for (int v=0;v<3;++v)
            if (d.h[u][v]>0.) list.push_back({3*e.i+u,3*e.j+v,1.-d.h[u][v]});
    }
}

std::vector<Pose> current(const Packing& p,const Chain& frame) {
    std::vector<Pose> a;
    a.reserve(p.n);
    for (int i=0;i<p.n;++i) a.push_back(pose(frame[i],i,p.aa[i],p.state[i]));
    return a;
}

// Exact trial cost for fixed conformer labels and field, including newly
// formed contacts and hard angular transitions missed by the local model.
double evaluate(const Packing& p,const Chain& x,int rule,const double* fields=nullptr) {
    if (!fields) fields=p.burial;
    auto a=current(p,x);
    Vec free(3*p.n,1.);
    double cost=0.;
    for (int i=0;i<p.n;++i) for (int j=i+1;j<p.n;++j) {
        auto d=pair(a[i],a[j],rule);
        cost+=d.clash;
        for (int u=0;u<3;++u) for (int v=0;v<3;++v) if (d.h[u][v]>0.) {
            free[3*i+u]*=1.-d.h[u][v];
            free[3*j+v]*=1.-d.h[u][v];
        }
    }
    for (int g:p.active) {
        const double e=std::min(fields[g],1.-free[g]);
        cost+=1.60*((p.omit_polar ? 0. : fields[g]-e)+p.k[g]*p.k[g]/6.-e*p.logs[g]-elastic::minimum(e));
    }
    return cost;
}

struct Adj {
    int i,j;
    double weights[3][3]{};
};

// Differentiate the current smooth pieces with a sparse local stencil.
// A saturated site contributes zero slope. Discontinuities are handled
// by the exact acceptance test, not by treating this proposal as a proof.
Chain gradient(const Packing& p,int rule) {
    auto poses=current(p,p.frames);
    Vec adj(3*p.n);
    for (int g:p.active) {
        double e=1.-p.remaining[g];
        if (e<p.burial[g]) adj[g]=-1.60*((p.omit_polar ? 0. : 1.)+p.logs[g]-
            elastic::bessel(elastic::optimal_k(e)).log_i0)*p.remaining[g];
    }
    std::vector<std::vector<Adj>> neighbors(p.n);
    for (auto& edge:p.edges) {
        auto& c=edge.get(p.state);
        if (c.clash==0. && c.contacts.empty()) continue;
        Adj w{edge.i,edge.j,{}};
        for (auto h:c.contacts) if (h.free>1.e-12)
            w.weights[h.g%3][h.h%3]=(adj[h.g]+adj[h.h])/h.free;
        neighbors[w.i].push_back(w);
        neighbors[w.j].push_back(w);
    }
    Chain result(p.n);
    constexpr double eps=1.e-5;
    for (int i=0;i<p.n;++i) {
        auto local=[&](int k,V v) {
            Row row=p.frames[i]; row[k]+=v;
            auto r=pose(row,i,p.aa[i],p.state[i]);
            double cost=0.;
            for (auto& w:neighbors[i]) {
                auto d=w.i==i ? pair(r,poses[w.j],rule) : pair(poses[w.i],r,rule);
                cost+=d.clash;
                for (int u=0;u<3;++u) for (int v2=0;v2<3;++v2)
                    cost+=w.weights[u][v2]*d.h[u][v2];
            }
            return cost;
        };
        for (int k=0;k<=HYD;++k) {
            auto diff=[&](V v){return (local(k,v)-local(k,-v))/(2.*eps);};
            result[i][k]={diff({eps,0.,0.}),diff({0.,eps,0.}),diff({0.,0.,eps})};
        }
    }
    return result;
}

struct Trial {
    int n;
    const int* aa;
    const double *data,*burial,*spring;
    int rule;
    Vec angles,initial;
    double ref;
    double background_change=0.;
    std::unique_ptr<Packing> p;

    Trial(int size,const int* ids,const double* params,const double* xyz,const double* fields,
          const double* stiff,const double* torsions,int start,int gated):
        n(size),aa(ids),data(params),burial(fields),spring(stiff),rule(gated),
        angles(torsions,torsions+6*n-2),initial(angles),ref(internal(aa,spring,angles)),
        p(new Packing(n,aa,data,xyz,burial,nullptr,start,true,false)) {
        if (rule) restrict_grid(*p,rule);
    }
    double change() const {return internal(aa,spring,angles)-ref;}
    double energy() {return p->full()+change()+background_change;}

    void install(const Chain& x,const Vec& next) {
        Vec xyz;
        xyz.reserve(24*n);
        for (auto& r:x) for (auto v:r) xyz.insert(xyz.end(),{v.x,v.y,v.z});
        auto other=std::make_unique<Packing>(n,aa,data,xyz.data(),burial,nullptr,0,true,false);
        if (rule) restrict_grid(*other,rule);
        other->omit_polar=p->omit_polar;
        other->k=p->k;
        other->state=p->state;
        p=std::move(other);
        angles=next;
    }

    void step(double before,double* receipt) {
        const int m=3*n-2;
        Vec q=direction(p->frames,gradient(*p,rule),angles,aa,spring);
        double alpha=1.;
        for (int j=0;j<int(q.size());++j) {
            if (!std::isfinite(q[j])) throw std::domain_error("nonfinite proposal");
            const double limit=(j<m ? 1. : j<m+2*n ? 3. : 2.)*radian;
            if (std::abs(q[j])>limit) alpha=std::min(alpha,limit/std::abs(q[j]));
        }
        Vec next(angles.size()),delta(next);
        for (int h=0;h<10;++h,alpha*=.5) {
            receipt[0]=h+1;
            for (int j=0;j<int(q.size());++j) {
                next[j]=angles[j]+alpha*q[j];
                if (j<m) {
                    const double cap=std::max(8.*radian,std::abs(initial[j]));
                    next[j]=std::clamp(next[j],-cap,cap);
                } else if (j>m+2*n) {
                    const double center=initial[j]-water::offset(initial[j]);
                    const double cap=std::max(15.*radian,std::abs(water::offset(initial[j])));
                    next[j]=std::clamp(next[j],center-cap,center+cap);
                }
                delta[j]=next[j]-angles[j];
            }
            Chain x=moved(p->frames,delta);
            double distance=peak(p->frames,x);
            if (distance>.4) continue;
            const double value=evaluate(*p,x,rule)+(internal(aa,spring,next)-ref);
            if (!(value<before-1.e-10)) continue;
            install(x,next);
            receipt[1]=distance;
            receipt[2]=before-value;
            if (std::abs(value-energy())>1.e-7) throw std::domain_error("rebuild");
            return;
        }
    }

    template<typename Propose>
    void sweeps(bool living,double* trace,double* steps,Propose propose) {
        trace[0]=energy();
        for (int s=0;s<32;++s) {
            if (s%2) for (auto it=p->moves.rbegin();it!=p->moves.rend();++it) p->turn(*it,s);
            else for (const auto& move:p->moves) p->turn(move,s);
            double* out=trace+1+3*s;
            out[0]=energy();
            if (s%8==3) propose(s/8,out[0],steps+3*(s/8));
            out[1]=energy();
            if (living) for (int g:p->active) {
                double& k=p->k[g];
                k+=p->credit(g)*elastic::bessel(k).response-k/3.;
                if (!(k>=0. && k<=3.)) throw std::domain_error("K");
            }
            out[2]=energy();
        }
    }
    void run(bool mobile,bool living,double* trace,double* steps) {
        sweeps(living,trace,steps,[&](int,double before,double* receipt){
            if (mobile) step(before,receipt);
        });
    }
};

inline int output(Trial& trial,double* values,int* state,double* positions,char* names,
                  double* field,double* bb,double* angles,double* hits) {
    const int n=trial.n;
    const int* aa=trial.aa;
    auto& p=*trial.p;
    values[0]=p.clash; values[1]=p.polar; values[2]=trial.change(); values[3]=p.lag;
    std::copy(trial.angles.begin(),trial.angles.end(),angles);
    for (int i=0;i<n;++i) {
        state[i]=p.state[i];
        for (int j=0;j<=OXY;++j) {
            V v=p.frames[i][j];
            double* w=bb+12*i+3*j;
            w[0]=v.x; w[1]=v.y; w[2]=v.z;
        }
        int slot=10*i;
        auto atoms=tips::build(p.frames[i],aa[i],state[i]);
        if (atoms.size()>10) return 301;
        for (const auto& a:atoms) {
            if (a.name.size()>=5) return 302;
            std::memcpy(names+5*slot,a.name.c_str(),a.name.size()+1);
            double* v=positions+3*slot++;
            v[0]=a.pos.x; v[1]=a.pos.y; v[2]=a.pos.z;
        }
    }
    for (int g:p.active) {
        field[2*g]=1.-p.remaining[g];
        field[2*g+1]=p.k[g];
    }
    for (auto& e:p.edges) for (auto h:e.get(p.state).contacts)
        hits[3*n*h.g+h.h]=1.-h.free;
    return 0;
}
} // namespace fit

extern "C" int fit_run(int n,const int* aa,const double* data,const double* xyz,const double* fields,
                       const double* spring,const double* initial,int start,int gated,int mobile,int living,
                       double* values,int* state,double* positions,char* names,double* field,double* bb,
                       double* angles,double* hits,double* trace,double* steps) {
    try {
        fit::Trial trial(n,aa,data,xyz,fields,spring,initial,start,gated);
        trial.run(mobile,living,trace,steps);
        return fit::output(trial,values,state,positions,names,field,bb,angles,hits);
    } catch (const std::exception&) { return 400; }
}

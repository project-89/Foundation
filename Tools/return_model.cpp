// Four objective-identical motion schedules plus a separate, steric-only
// matching instrument. No geometric reference, sequence distances or panel IDs.
#include "funnel_relax.cpp"
#include "return_crank.hpp"

namespace restore {
using fit::Trial;
using fit::Vec;
using crank::Hinge;

// A single open-chain coordinate controls one phi or psi. Encode psi as
// (i,-2), phi as (i,-1). The comparison crankshafts use two fixed CAs.
inline std::vector<Hinge> windows(const Trial& t,int mode) {
    if (mode!=3) return crank::hinges(t.aa,t.n,mode);
    std::vector<Hinge> out;
    for (int i=1;i<t.n-1;++i) {
        if (t.aa[i]!=12) out.push_back({i,-1});
        out.push_back({i,-2});
    }
    return out;
}

struct Proposal { Chain x; Vec angle; };
Proposal change(const Trial& t,Hinge h,double theta) {
    const Chain& x=t.p->frames;
    if (h.j>0) {
        Chain y=crank::rotate(x,h,theta);
        Vec updated=crank::update(x,y,t.angles,h);
        return {std::move(y),std::move(updated)};
    }
    const int k=3*t.n-2+(h.j==-1 ? 0 : t.n)+h.i;
    Vec delta(t.angles.size()),updated=t.angles;
    delta[k]=theta;
    updated[k]+=theta;
    return {fit::moved(x,delta),std::move(updated)};
}

// Optional solvent response. The parent search uses the original fixed fields.
struct Response {
    virtual double partial(const Trial&,const Chain&)=0;
    virtual double evaluate(const Trial&,const Chain&)=0;
    virtual void commit(Trial&)=0;
    virtual ~Response()=default;
};
void step(Trial& t,int mode,int slot,double before,double* receipt,double* log,
          Response* response=nullptr) {
    const auto options=windows(t,mode);
    const int count=std::min({windows(t,1).size(),windows(t,2).size(),windows(t,3).size()});
    if (!count) throw std::domain_error("empty window list");
    const Chain force=fit::gradient(*t.p,t.rule);
    auto internal=[&](const Vec& q){return fit::internal(t.aa,t.spring,q);};
    double best=0.,amount=0.;
    Hinge pick{-1,-1};
    constexpr double eps=1.e-5;
    // Equal number of directional probes. Sample a stratified subset of
    // the ordered list, advancing the within-stratum offset on each turn.
    for (int k=0;k<count;++k) {
        const Hinge h=options[((8*k+2*slot+1)*options.size())/(8*count)];
        auto a=change(t,h,eps),b=change(t,h,-eps);
        double diff=internal(a.angle)-internal(b.angle);
        for (int i=0;i<t.n;++i) for (int j=0;j<=HYD;++j)
            diff+=dot(force[i][j],a.x[i][j]-b.x[i][j]);
        if (response) {
            const double plus=response->partial(t,a.x);
            diff+=plus-response->partial(t,b.x);
        }
        const double slope=diff/(2.*eps);
        if (!std::isfinite(slope)) throw std::domain_error("tangent");
        // Predict change at a linearized common Cartesian and angular cap.
        double alpha=std::min(.25,.40*2.*eps/std::max(1.e-14,fit::peak(a.x,b.x)));
        for (int i=0;i<int(t.angles.size());++i) {
            const double cap=(i<3*t.n-2 ? 1. : 3.)*fit::radian;
            const double speed=std::abs(a.angle[i]-b.angle[i])/(2.*eps);
            if (speed>0.) alpha=std::min(alpha,cap/speed);
        }
        const double gain=alpha*std::abs(slope);
        if (gain>best) {
            best=gain;
            pick=h;
            amount=-std::copysign(.98*alpha,slope);
        }
    }
    log[0]=pick.i; log[1]=pick.j; log[3]=count;
    if (!best) return;
    for (int k=0;k<10;++k,amount*=.5) {
        receipt[0]=k+1;
        auto q=change(t,pick,amount);
        const double peak=fit::peak(t.p->frames,q.x);
        if (peak>.4 || !crank::allowed(t.initial,t.angles,q.angle)) continue;
        const double external=response ? response->evaluate(t,q.x) : fit::evaluate(*t.p,q.x,t.rule);
        const double score=external+(internal(q.angle)-t.ref);
        if (!(score<before-1.e-10)) continue;
        if (response) response->commit(t);
        t.install(q.x,q.angle);
        if (std::abs(t.energy()-score)>1.e-7) throw std::domain_error("step rebuild");
        log[2]=amount;
        receipt[1]=peak; receipt[2]=before-score;
        return;
    }
}

void breakdown(Trial& t,double* v) {
    t.energy();
    v[0]=t.p->clash; v[1]=t.p->polar; v[2]=t.change(); v[3]=t.p->lag;
}
} // namespace restore

extern "C" int return_comfort(int,const int*,const double*,const double*,double*,int*);

extern "C" int return_run(int n,const int* aa,const double* data,const double* xyz,const double* fields,
                          const double* spring,const double* initial,int start,int gated,int motion,int living,
                          double* values,int* state,double* positions,char* names,double* field,double* bb,
                          double* angles,double* hits,double* trace,double* steps,double* ledger) {
    try {
        fit::Trial t(n,aa,data,xyz,fields,spring,initial,start,gated);
        if (motion==0) {
            // Static readout of exactly the steric state used for matching.
            double costs[3]{};
            if (return_comfort(n,aa,data,xyz,costs,t.p->state.data())) return 413;
            std::fill(trace,trace+97,t.energy());
            return fit::output(t,values,state,positions,names,field,bb,angles,hits);
        }
        if (motion<1 || motion>4) return 410;
        t.sweeps(living,trace,steps,[&](int slot,double before,double* receipt) {
            double* log=ledger+slot*(12+12*n);
            restore::breakdown(t,log+4);
            if (motion==1) t.step(before,receipt);
            else restore::step(t,motion-1,slot,before,receipt,log);
            restore::breakdown(t,log+8);
            double* dest=log+12;
            for (const auto& row:t.p->frames) for (int j=0;j<=OXY;++j) {
                *dest++=row[j].x; *dest++=row[j].y; *dest++=row[j].z;
            }
        });
        return fit::output(t,values,state,positions,names,field,bb,angles,hits);
    } catch (const std::exception&) { return 411; }
}

// Matching does not use the subsequent score. Zero credit makes every
// rotamer comparison a pure all-heavy steric difference. No field update.
extern "C" int return_comfort(int n,const int* aa,const double* data,const double* xyz,
                              double* values,int* state) {
    try {
        const fit::Vec zero(3*n);
        tips::Packing p(n,aa,data,xyz,zero.data(),nullptr,0,true,false);
        p.full();
        for (int s=0;s<4;++s) {
            if (s%2) for (auto it=p.moves.rbegin();it!=p.moves.rend();++it) p.turn(*it,s);
            else for (const auto& mv:p.moves) p.turn(mv,s);
        }
        p.full();
        values[0]=p.clash;
        double local=0.,backbone=0.;
        for (const auto& e:p.edges) if (e.j-e.i<=4) local+=e.get(p.state).clash;
        auto poses=fit::current(p,p.frames);
        for (auto& pose:poses) {
            pose.body.sites.resize(4);
            pose.body.polar.clear();
        }
        for (int i=0;i<n;++i) for (int j=i+1;j<n;++j)
            backbone+=tips::measure(poses[i].body,poses[j].body).clash;
        values[1]=local; values[2]=backbone;
        std::copy(p.state.begin(),p.state.end(),state);
        return 0;
    } catch (const std::exception&) { return 412; }
}

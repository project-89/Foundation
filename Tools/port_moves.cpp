// The existing physical model proposes and grades the fork. Neither the
// oscillator nor any structural reference participates in those calculations.
#include "response_model.cpp"

namespace fork_trial {
using namespace restore;
struct Prepared {};

void snapshot(Trial& t, double* s, double* bb, double* edges) {
    const double e=t.energy();
    const auto& p=*t.p;
    s[0]=e; s[1]=p.lag; s[2]=p.clash; s[3]=p.polar;
    s[4]=t.change(); s[5]=t.background_change;
    for (const auto& row:p.frames) for (int j=0;j<=OXY;++j) {
        *bb++=row[j].x; *bb++=row[j].y; *bb++=row[j].z;
    }
    for (const auto& edge:p.edges)
        for (const auto& c:edge.get(p.state).contacts)
            edges[c.g*(3*t.n)+c.h]=1.-c.free;
}

struct Choice { Hinge h; double turn, cost, peak; };
void prepare(Trial& t,shell::Field& water,double before,double* out) {
    std::vector<Choice> choices;
    for (const auto h:windows(t,2)) if (h.j-h.i==4) for (int sign:{-1,1}) {
        const double turn=sign*.5*fit::radian;
        const auto q=change(t,h,turn);
        const double peak=fit::peak(t.p->frames,q.x);
        if (peak>.4 || !crank::allowed(t.initial,t.angles,q.angle)) continue;
        const double cost=water.evaluate(t,q.x)+fit::internal(t.aa,t.spring,q.angle)-t.ref;
        if (!std::isfinite(cost)) throw std::domain_error("nonfinite fork");
        choices.push_back({h,turn,cost,peak});
    }
    std::stable_sort(choices.begin(),choices.end(),
                     [](Choice a, Choice b){return a.cost<b.cost;});
    int first=-1;
    for (const auto& c:choices) {
        if (first>=0 && std::abs(first-c.h.i)<=4) continue;
        *out++=c.h.i; *out++=c.h.j; *out++=c.turn;
        *out++=c.cost-before; *out++=c.peak;
        if (first>=0) return;
        first=c.h.i;
    }
    throw std::domain_error("no disjoint fork");
}

// branch -1 returns just the pre-move options. Branch 2 spends its first
// opportunity holding still. Other branches install the specified option,
// even for an uphill trial. All then use exactly three inherited block turns.
extern "C" int port_run(int n,const int* aa,const double* data,const double* xyz,
                      const double* fields,const double* spring,const double* initial,
                      int branch,double* choices,double* costs,double* frames,
                      double* contacts,double* trace,double* steps,double* moves) {
    try {
        Trial t(n,aa,data,xyz,fields,spring,initial,0,3);
        shell::Field water(t);
        auto snap=[&](int j) {
            snapshot(t,costs+6*j,frames+12*n*j,contacts+9*n*n*j);
        };
        t.sweeps(true,trace,steps,[&](int slot,double before,double* receipt) {
            if (!slot) {
                if (branch<0) {
                    prepare(t,water,before,choices);
                    throw Prepared{};
                }
                snap(0);
                if (branch!=2) {
                    const double* v=choices+5*branch;
                    const Hinge h{int(v[0]),int(v[1])};
                    auto q=change(t,h,v[2]);
                    const double value=water.evaluate(t,q.x)+fit::internal(aa,spring,q.angle)-t.ref;
                    if (std::abs(value-before-v[3])>1.e-8 ||
                        !crank::allowed(t.initial,t.angles,q.angle) || fit::peak(t.p->frames,q.x)>.4)
                        throw std::domain_error("fork mismatch");
                    water.commit(t);
                    t.install(q.x,q.angle);
                    if (std::abs(value-t.energy())>1.e-7) throw std::domain_error("installation");
                    receipt[0]=1; receipt[1]=v[4]; receipt[2]=before-value;
                }
            } else {
                step(t,2,slot,before,receipt,moves+4*(slot-1),&water);
            }
            snap(slot+1);
        });
        snap(5);
        return 0;
    } catch (const Prepared&) {return 0;}
      catch (const std::exception&) {return 451;}
}
} // namespace fork_trial

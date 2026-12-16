// Hold all non-solvent offsets and the inherited proposal budgets fixed.
// Solvent depends on the backbone and an average over coarse phases. It is
// constant during a heavy rotamer sweep until the next backbone proposal.
#include "return_model.cpp"
#include "response_shell.hpp"

namespace shell {
struct Field final : restore::Response {
    Calculator calc;
    State initial, proposed;
    fit::Vec installed;

    explicit Field(const fit::Trial& t)
        : calc(t.n,t.aa,t.data), initial(calc(t.p->frames)), installed(initial.b) {
        for (int j=0;j<3*t.n;++j)
            if (std::abs(initial.b[j]-t.burial[j])>1.e-8) throw std::domain_error("initial shell");
    }

    double shift(const State& field) const {
        return (field.burial-initial.burial)+(field.shielded-initial.shielded);
    }

    // Central differences of the missing partial at fixed I and K. The
    // Cartesian contact gradient already accounts for dI with B held fixed.
    double partial(const fit::Trial& t,const Chain& x) override {
        const State s=calc(x);
        double value=shift(s);
        const auto& p=*t.p;
        for (int g:p.active) {
            const double b=s.b[g],credit=std::min(b,1.-p.remaining[g]);
            if (!p.omit_polar) value+=1.60*(b-credit);
            value-=1.60*(credit*p.logs[g]+elastic::minimum(credit));
        }
        return value;
    }

    // Line search always evaluates both paths jointly, including crossing a
    // min(B,I) branch or changing a contact. Rejected moves never install B.
    double evaluate(const fit::Trial& t,const Chain& x) override {
        proposed=calc(x);
        return fit::evaluate(*t.p,x,t.rule,proposed.b.data())+shift(proposed);
    }
    void commit(fit::Trial& t) override {
        installed=proposed.b;
        t.burial=installed.data();
        t.background_change=shift(proposed);
    }

    // Save fresh exposure even in the held controls, solely for subsequent
    // fixed-endpoint comparisons. No scoring state is modified here.
    void snapshot(const fit::Trial& t,double* out) {
        const auto& p=*t.p;
        auto s=calc(p.frames);
        out[0]=s.burial;
        out[1]=s.shielded;
        for (int g:p.active) {
            out[2+g]=s.b[g];
            out[2+3*t.n+g]=1.-p.remaining[g];
            out[2+6*t.n+g]=p.k[g];
        }
    }
};
} // namespace shell

extern "C" int response_run(int n,const int* aa,const double* data,const double* xyz,const double* fields,
                            const double* spring,const double* initial,int start,int gated,int motion,int living,
                            double* values,int* state,double* positions,char* names,double* field,double* bb,
                            double* angles,double* hits,double* trace,double* steps,double* ledger,
                            int fresh,int omit,double* history) {
    try {
        if ((motion!=3 && motion!=4) || gated!=3) return 420;
        fit::Trial t(n,aa,data,xyz,fields,spring,initial,start,gated);
        t.p->omit_polar=omit;
        shell::Field water(t);
        t.sweeps(living,trace,steps,[&](int slot,double before,double* receipt) {
            double* log=ledger+slot*(12+12*n);
            auto record=[&](int side) {
                double* v=log+4+4*side;
                restore::breakdown(t,v);
                v[1]+=t.background_change; // split back out for the per-term audit
                water.snapshot(t,history+(2*slot+side)*(2+9*n));
            };
            record(0);
            restore::step(t,motion-1,slot,before,receipt,log,fresh ? &water : nullptr);
            record(1);
            double* dest=log+12;
            for (const auto& row:t.p->frames) for (int j=0;j<=OXY;++j) {
                *dest++=row[j].x; *dest++=row[j].y; *dest++=row[j].z;
            }
        });
        const int error=fit::output(t,values,state,positions,names,field,bb,angles,hits);
        values[1]+=t.background_change;
        return error;
    } catch (const std::exception&) { return 421; }
}

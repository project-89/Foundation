// Validate the sparse force proposal against the full score away from thresholds.
#include "fit_relax.cpp"
#include <iostream>

int main() {
    constexpr int n=16,m=3*n-2;
    const int aa[n]={0,2,3,4,6,7,8,11,12,13,14,15,16,18,19,9};
    double springs[]={250.,345.,230.};
    fit::Vec data(9*n),x(m+3*n),b(3*n,.57),lengths(n,1.8),reach(n),xyz;
    tips::Indices phases(n);
    for (int i=0;i<n;++i) {
        x[m+i]=-1.1+.18*std::sin(i);
        x[m+n+i]=-.65+.11*std::cos(i);
        x[m+2*n+i]=3.12+.08*std::cos(2*i);
    }
    Chain chain;
    build_chain(n,x.data()+m,x.data(),lengths.data(),reach.data(),phases.data(),chain);
    for (const Row& r:chain) for (V v:r) xyz.insert(xyz.end(),{v.x,v.y,v.z});
    for (bool gated:{false,true}) {
        fit::Trial model(n,aa,data.data(),xyz.data(),b.data(),springs,x.data(),1,gated);
        auto& p=*model.p;
        const double before=model.energy();
        const auto grad=fit::gradient(p,gated);
        const auto q=fit::direction(p.frames,grad,x,aa,springs);
        double linear=0.;
        fit::Vec g(x.size()),bend(m);
        fit::internal(aa,springs,x,&g);
        bend_gradient(p.frames,grad,bend.data());
        twist::torque(p.frames,grad,g.data()+m);
        water::peptide_gradient(p.frames,grad,g.data()+m+2*n);
        for (int j=0;j<m;++j) g[j]+=bend[j];
        for (size_t j=0;j<x.size();++j) linear+=g[j]*q[j];
        auto cost=[&](double h) {
            auto a=x,d=q;
            for (size_t k=0;k<x.size();++k) { d[k]*=h; a[k]+=d[k]; }
            return fit::evaluate(p,fit::moved(chain,d),gated)+fit::internal(aa,springs,a)-model.ref;
        };
        const double diff=(cost(1.e-6)-cost(-1.e-6))/2.e-6;
        std::cout<<gated<<" derivative "<<linear<<" vs "<<diff<<" error "<<std::abs(diff-linear)<<'\n';
        if (!(linear<0. && std::abs(diff-linear)<1.e-5*(1.+std::abs(diff)) &&
              std::abs(before-cost(0.))<1.e-7)) return 1;
    }
}

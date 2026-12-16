// Synthetic round trip through the original independent torsion and bend mover.
#include "fit_relax.cpp"
#include "return_crank.hpp"
#include <iostream>

int main() {
    constexpr int n=18,m=3*n-2;
    constexpr double rad=fit::radian;
    int aa[n]{};
    aa[5]=12;
    fit::Vec p(m+3*n),lengths(n,1.8),reach(n);
    tips::Indices phases(n);
    for (int k=0;k<m;++k) p[k]=.04*std::sin(k);
    for (int k=0;k<n;++k) {
        p[m+k]=k==1 ? water::pi-1.e-8 : -1.1+.18*std::sin(k);
        p[m+n+k]=-.65+.11*std::cos(k);
        p[m+2*n+k]=3.12+.08*std::cos(2*k);
    }
    Chain x;
    build_chain(n,p.data()+m,p.data(),lengths.data(),reach.data(),phases.data(),x);

    double worst=0.;
    bool wrapped=false;
    int trials=0;
    for (int mode:{1,2}) {
        const auto all=crank::hinges(aa,n,mode);
        // Interior sequence 1..16 with proline at 5. An internal proline is fine.
        if (all.size()!=(mode==1 ? 12 : 10+7+4)) return 1;
        for (auto h:all) for (double theta:{-1.e-4,1.e-4,-.3,.3}) {
            ++trials;
            const int w=h.j-h.i;
            if (h.i<1 || h.j>n-2 || aa[h.i]==12 || aa[h.j]==12 ||
                (mode==1 ? w!=2 : w!=4 && w!=8 && w!=12)) return 2;
            const Chain y=crank::rotate(x,h,theta);
            auto q=crank::update(x,y,p,h);
            if (std::abs(theta)<.001 && !crank::allowed(p,p,q)) return 3;
            wrapped|=q[m+1]>water::pi;
            for (int k=0;k<int(p.size());++k) {
                q[k]-=p[k];
                if (k!=3*h.i && k!=3*h.j && k!=m+h.i && k!=m+h.j &&
                    k!=m+n+h.i && k!=m+n+h.j && q[k]!=0.) return 4;
            }
            // fit::moved recenters the CA centroid. Undo only this translation.
            const Chain z=fit::moved(x,q);
            const V shift=y[0][CA]-z[0][CA];
            for (int k=0;k<n;++k) for (int a=NIT;a<=HYD;++a) {
                if ((k<h.i || k>h.j || (k==h.i && a<=CA) ||
                     (k==h.j && a>=CA && a<=OXY)) && norm(x[k][a]-y[k][a])!=0.) return 5;
                const double error=norm(y[k][a]-z[k][a]-shift);
                if (!(error<1.e-10)) return 6;
                worst=std::max(worst,error);
            }
        }
    }
    if (!wrapped) return 7;

    // Check each step boundary and the wider caps inherited from strained starts.
    auto allowed=[](int slot,double start,double from,double to) {
        fit::Vec a(m+3*n),b(a),c(a);
        a[slot]=start*rad; b[slot]=from*rad; c[slot]=to*rad;
        return crank::allowed(a,b,c);
    };
    constexpr int omega=m+2*n+1;
    if (!allowed(0,0,7,8) || allowed(0,0,7.5,8.1) || allowed(0,0,0,-1.01) ||
        !allowed(0,-10,-9,-10) || allowed(0,-10,-10,-10.1) ||
        !allowed(m+1,179,179,182) || allowed(m+n+1,0,0,-3.01) ||
        !allowed(omega,-180,-193,-195) || allowed(omega,-180,-194,-195.1) ||
        !allowed(omega,160,162,160) || allowed(omega,160,160,159.9) ||
        allowed(omega,180,180,182.01)) return 8;
    std::cout<<trials<<" crankshaft moves, maximum reconstruction error "<<worst<<'\n';
}

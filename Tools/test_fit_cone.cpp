// Standalone geometric controls. All coordinates here are synthetic.
#include "fit_cone.hpp"
#include <iostream>

namespace {
using elastic_chain::rad;

void check(bool ok, const char* what) {
    if (!ok) throw std::runtime_error(what);
}

Row frame() {
    Row r{};
    r[NIT] = {0,0,0};
    r[HYD] = {1.01,0,0};
    r[CA] = {0,1.458,0};
    r[CAR] = {1.4,2.,0};
    r[OXY] = {2.63,2.,0};
    return r;
}

struct Pose {
    tips::Body b;
    fit::Geometry g;
    Pose(int i,int aa,const Row& r,const std::vector<tips::Atom>& atoms = {}) :
        b(tips::body(r,i,aa,atoms,{},true)), g(fit::geometry(r,i,aa,atoms)) {
        check(b.polar.size()==g.sites.size(),"polar inventory");
    }
};

Pose target(V pos,V ray) {
    Row r = frame();
    r[OXY] = pos;
    r[CAR] = pos-1.23*ray;
    return Pose(4,5,r);
}

double score(const Pose& a,const Pose& b,int group,int other) {
    auto old = tips::measure(a.b,b.b);
    auto out = fit::measure(a.b,b.b,a.g,b.g);
    check(old.clash==out.clash && old.linked_clash==out.linked_clash && old.bridge==out.bridge,
          "unchanged steric and bridge terms");
    double best[3][3]{};
    for (int i=0;i<int(a.b.polar.size());++i) for (int j=0;j<int(b.b.polar.size());++j) {
        const auto& p = a.b.polar[i];
        const auto& q = b.b.polar[j];
        double h = fit::strength(p,q,a.g,b.g,i,j);
        check(h==fit::strength(q,p,b.g,a.g,j,i),"polar order symmetry");
        check(h==0. || h==tips::detail::contact(p,q),"contact subset");
        best[p.group][q.group] = std::max(best[p.group][q.group],h);
    }
    for (int i=0;i<3;++i) for (int j=0;j<3;++j)
        check(out.h[i][j]==best[i][j] && out.h[i][j]<=old.h[i][j],"group maximum");
    return out.h[group][other];
}

void inventory() {
    const Row r = frame();
    for (int aa=0;aa<20;++aa) for (int state=0;state<tips::states(aa);++state) {
        const auto atoms = tips::build(r,aa,state);
        for (int index : {0,1}) {
            const Pose a(index,aa,r,atoms);
            for (int i=0;i<int(a.b.polar.size());++i) {
                const auto& p = a.b.polar[i];
                const auto& s = a.g.sites[i];
                check((s.fixed!=0 || s.rotor>0.)==p.donor,"donor order");
                if (p.accept) {
                    Row d = frame();
                    d[NIT] = p.pos+2.9*p.ray;
                    d[HYD] = d[NIT]-1.01*p.ray;
                    const Pose donor(4,5,d);
                    check(fit::strength(p,donor.b.polar[0],a.g,donor.g,i,0)>0.,"open acceptor");
                }
                for (int k=0;k<s.fixed;++k) {
                    check(std::abs(norm(s.h[k])-1.01)<1.e-12,"fixed bond length");
                    const V u = unit(s.h[k]);
                    const auto q = target(p.pos+2.9*u,-u);
                    check(fit::strength(p,q.b.polar[1],a.g,q.g,i,1)>0.,"fixed hydrogen");
                }
            }
            score(a,Pose(4,aa,r,atoms),2,2);
        }
    }
}

void backbone() {
    const Pose a(1,5,frame());
    auto probe = [&](double d,double donor,double acceptor) {
        Row r = frame();
        r[HYD] = 1.01*V{std::cos(donor*rad),std::sin(donor*rad),0};
        const Pose p(1,5,r);
        const auto q = target({d,0,0},{-std::cos(acceptor*rad),std::sin(acceptor*rad),0});
        check(tips::measure(p.b,q.b).h[0][1]>0.,"legacy positive");
        return score(p,q,0,1);
    };
    check(probe(2.9,0,0)==1. && probe(3.325,0,0)>0.,"linear hydrogen retained");
    check(probe(2.9,25,0)>0. && probe(2.9,30,0)==0.,"angle at hydrogen");
    check(probe(2.9,0,69)>0. && probe(2.9,0,71)==0.,"carbonyl cone");
    check(probe(2.49,0,0)==0. && probe(2.505,0,0)==0.,"short heavy and H distances");
    check(probe(3.45,20,0)==0.,"long hydrogen distance");
    check(score(Pose(2,5,frame()),target({3,0,0},{-1,0,0}),0,1)==0.,"sequence exclusion");
    const Pose acid(4,2,frame(),{{"CG",{4.6,0,0}},{"OD1",{2.5,1.5,0}},{"OD2",{3.325,0,0}}});
    check(tips::measure(a.b,acid.b).h[0][2]==1. &&
          std::abs(score(a,acid,0,2)-.5)<1.e-12,"weaker valid atom survives");
}

void side() {
    const Pose amide(1,11,frame(),{{"CG",{-1.33,0,0}},{"OD1",{-2,1,0}},{"ND2",{0,0,0}}});
    for (double sign : {-1.,1.}) {
        V u{.5,sign*std::sqrt(.75),0};
        check(score(amide,target(3.*u,-u),2,1)>0.,"planar amide pair");
    }
    const V skew{.5,0,std::sqrt(.75)};
    check(score(amide,target(3.*skew,-skew),2,1)==0.,"out of plane");
    const Pose lys(1,8,frame(),{{"CE",{-1.49,0,0}},{"NZ",{0,0,0}}});
    const Pose oh(1,15,frame(),{{"CB",{-1.42,0,0}},{"OG",{0,0,0}}});
    const V tetra{1./3.,0,std::sqrt(8.)/3.};
    for (const Pose& p : {lys,oh}) {
        check(score(p,target(3.*tetra,-tetra),2,1)>0.,"tetrahedral rotor");
        check(score(p,target({3,0,0},{-1,0,0}),2,1)==0.,"impossible axial rotor");
    }
    const Pose his(1,6,frame(),{{"CG",{-1,1,0}},{"ND1",{0,0,0}},{"CE1",{-1,-1,0}},
                               {"CD2",{-3,-1,0}},{"NE2",{-2,-2,0}}});
    auto acceptor = [&](const Pose& p,double angle) {
        const V axis{std::cos(angle*rad),std::sin(angle*rad),0};
        Row r = frame();
        r[NIT] = 3.*axis;
        r[HYD] = 1.99*axis;
        const Pose donor(4,5,r);
        return fit::strength(p.b.polar[2],donor.b.polar[0],p.g,donor.g,2,0);
    };
    check(acceptor(oh,74)>0. && acceptor(oh,76)==0.,"hydroxyl cone");
    check(acceptor(his,39)>0. && acceptor(his,41)==0.,"histidine cone");
    // Only the first OH can donate, the second faces the approach axially.
    const Pose other(4,15,frame(),{{"CB",4.42*tetra},{"OG",3.*tetra}});
    check(score(oh,other,2,2)>0.,"amphoteric pair with one valid direction");
    const Pose acid(4,2,frame(),{{"CG",{2,0,0}},{"OD1",{3.75,0,0}},{"OD2",{3.9,0,0}}});
    check(std::abs(score(lys,acid,2,2)-.5)<1.e-12,"misaligned long salt contact");
    const Pose cys1(0,1,frame(),{{"SG",{0,0,0}},{"CB",{-.4,1.7,0}}});
    const Pose cys2(4,1,frame(),{{"SG",{2.03,0,0}},{"CB",{2.43,1.7,0}}});
    check(tips::measure(cys1.b,cys2.b).bridge<0.,"synthetic bridge");
    score(cys1,cys2,2,2);
}
} // namespace

int main() {
    inventory();
    backbone();
    side();
    std::cout << "fit cone controls passed\n";
}

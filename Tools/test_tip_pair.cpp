// Standalone fixed-pose checks using only synthetic coordinates.
#include "tip_pair.hpp"
#include <cmath>
#include <iostream>
#include <stdexcept>

namespace {
using tips::body;
using tips::measure;
using elastic_chain::rad;

void check(bool ok, const char* what) {
    if (!ok) throw std::runtime_error(what);
}
void near(double actual, double expected, const char* what) {
    check(std::abs(actual-expected)<1.e-12,what);
}

Row frame(double x) {
    Row r{};
    r[CA] = {x,0,0};
    r[NIT] = {x-1.458,0,0};
    r[HYD] = {x-1.458,1,0};
    r[CAR] = {x-1.525*std::cos(111.2*rad),1.525*std::sin(111.2*rad),0};
    r[OXY] = r[CAR]+V{1,0,0};
    return r;
}

void inventory() {
    // Donor and acceptor totals count both roles on amphoteric atoms.
    const int donors[]  = {0,0,0,0,0,0,2,0,1,0,0,1,0,1,3,1,1,0,1,1};
    const int accepts[] = {0,0,2,2,0,0,2,0,0,0,0,1,0,1,0,1,1,0,0,1};
    const Row r = frame(0);
    for (int aa=0; aa<20; ++aa) for (int k=0; k<tips::states(aa); ++k) {
        const auto atoms = tips::build(r,aa,k);
        const auto b = body(r,1,aa,atoms,{},true);
        check(b.sites.size()==atoms.size()+4,"heavy atom count");
        int d = 0, a = 0;
        for (const auto& p : b.polar) if (p.group==2) {
            d += p.donor;
            a += p.accept;
            near(norm(p.ray),1.,"normalized side ray");
        }
        check(d==donors[aa] && a==accepts[aa],"heavy side roles");
    }
}

void polar() {
    Row l = frame(-40), r = frame(40);
    l[NIT] = {0,0,0}; l[HYD] = {1.01,0,0};
    r[OXY] = {2.525,0,0}; r[CAR] = {3.756,0,0};
    auto bb = [&](int i,int aa,int j) {
        return measure(body(l,i,aa,{},{},true),body(r,j,5,{},{},true)).h[0][1];
    };
    near(bb(1,5,4),.5,"NH anchored on N");
    near(bb(0,5,4),0.,"initial nitrogen");
    near(bb(1,12,4),0.,"proline");
    near(bb(1,5,3),0.,"neighbor contact");
    l[HYD] = {-1,0,0};
    near(bb(1,5,4),0.,"reverse hydrogen");
    l[HYD] = {.175,std::sqrt(1.-.175*.175),0};
    near(bb(1,5,4),.25,"partial angular alignment");
    r[OXY] = {3.325,0,0};
    near(bb(1,5,4),.25,"outer radial ramp");

    // Both oxygens aim away from lysine. The stronger ionic hit is shared
    // by the whole carboxylate, and a neutral donor gets no such hit.
    const auto acid = body(r,4,2,{{"CG",{2,0,0}},{"OD1",{3.9,0,0}},{"OD2",{3.75,0,0}}},{},true);
    const auto base = body(l,1,8,{{"CE",{1,0,0}},{"NZ",{0,0,0}}},{},true);
    near(measure(base,acid).h[2][2],.5,"opposite charges and max over side atoms");
    near(measure(body(l,1,15,{{"CB",{-1,0,0}},{"OG",{0,0,0}}},{},true),acid).h[2][2],
         0.,"neutral contact");
    const auto lone = body(r,4,8,{{"CE",{4,0,0}},{"NZ",{3,0,0}}},{},true);
    const auto ring = body(l,1,18,{{"CD1",{-1,5,0}},{"CE2",{-1,-5,0}},{"NE1",{0,0,0}}},{},true);
    near(measure(ring,lone).h[2][2],0.,"two donors");
    r[OXY] = {3,0,0};
    near(measure(ring,body(r,4,5,{},{},true)).h[2][1],1.,"two-anchor ray");
    l[CB] = {-1,0,0}; l[TIP] = {0,0,0}; l[SC] = {10,0,0};
    const auto proxy = body(l,1,18,{},{{1,TIP,.75,2.5,true,true,false}},false);
    near(measure(proxy,body(r,4,5,{},{},false)).h[2][1],1.,"coarse tip ray");
}

void clashes() {
    const int aa[] = {1,2,5,0,1};
    const double data[] = {
        2.,2.,.7,0,0,.25,0,0,0, 2.,2.,.1,0,-1,1.,0,1,0, 0.,0.,0,0,0,1.,0,0,0,
        1.53,1.8,.6,0,0,1.,0,0,0, 2.,2.,.7,0,0,.25,0,0,0
    };
    const elastic::Contacts model(5,aa,data,elastic::FREE);
    Chain x(5), grad;
    for (int i=0; i<5; ++i) {
        x[i] = frame(.2*i);
        x[i][SC] = x[i][CA]+V{0,2,0};
        x[i][CB] = x[i][CA]+V{0,0,1.53};
        x[i][TIP] = x[i][CB]+V{1,0,0};
    }
    auto proxy = [&](int i) { return body(x[i],i,aa[i],{},model.lists[i].atoms,false); };
    for (int i=0; i<5; ++i) for (int j=i+1; j<5; ++j) {
        double expected = 0.;
        for (auto p : model.lists[i].atoms) for (auto q : model.lists[j].atoms)
            expected += elastic::exclusion<false>(x,grad,p,q,model.cutoff(p,q));
        near(measure(proxy(i),proxy(j)).clash,expected,"inherited coarse exclusion");
    }
    Row l = frame(-40), r = frame(40);
    l[CAR] = {0,0,0}; r[NIT] = {.3,0,0};
    const auto a = body(l,0,0,{{"CB",{10,0,0}}},{},true);
    const auto b = body(r,1,0,{{"CB",{11,0,0}}},{},true);
    near(measure(a,b).clash,18.*std::pow(1.-1./(.78*3.4),4),"adjacent heavy and peptide exclusion");
}

void bridges(bool heavy) {
    auto sulfur = [&](int i,double x,double degrees,double sign) {
        Row r = frame(sign*40);
        r[TIP] = {x,0,0};
        r[CB] = r[TIP]+1.81*V{sign*std::cos(degrees*rad),std::sin(degrees*rad),0};
        return body(r,i,1,{{"CB",r[CB]},{"SG",r[TIP]}},
                    {{i,CB,.25,2.,false,false,false},{i,TIP,.75,2.,false,false,false}},heavy);
    };
    auto pair = [&](int sep,double d,double x,double y) {
        return measure(sulfur(0,0,x,1),sulfur(sep,d,y,-1));
    };
    const auto optimal = pair(4,2.03,104,104);
    near(optimal.bridge,-4.,"ideal bridge");
    const double cb = 2.03-2*1.81*std::cos(104*rad);
    const double retained = 18.*(heavy ? 1. : .25*.25)*std::pow(1.-cb/(heavy ? 3.4 : 3.1),4);
    near(optimal.linked_clash,retained,"linked CB-CB exclusion retained");
    check(optimal.clash>retained,"unlinked Cys clash");
    near(pair(4,2.23,84,124).bridge,-4.*std::exp(-1.5),"bridge strain");
    check(pair(4,1.65,74,134).bridge<0. && pair(4,2.50,134,74).bridge<0.,"closed bridge window");
    for (const auto& p : {pair(3,2.,104,104),pair(4,1.64,104,104),pair(4,2.51,104,104),
                          pair(4,2.,73,104),pair(4,2.,104,135)}) {
        check(p.bridge==0. && p.linked_clash==p.clash && p.clash>0.,"invalid bridge exclusion");
    }
}
} // namespace

int main() {
    inventory();
    polar();
    clashes();
    bridges(false);
    bridges(true);
    std::cout << "tip pair screens passed\n";
}

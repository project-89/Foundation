// Standalone synthetic checks. No archive coordinates or scoring inputs.
#include "exchange_geometry.hpp"
#include "water_polar.hpp"
#include <algorithm>
#include <cmath>
#include <iostream>
#include <stdexcept>

namespace {
using exchange::Group;
using exchange::gate;

void check(bool ok, const char* what) {
    if (!ok) throw std::runtime_error(what);
}

void inventory() {
    const int aa[] = {11,18,12,5,2,19,1}; // N W P G D Y C
    const double data[] = {
        2.,1.5,.2,0, 0,1.,1,1,0,
        3.,1.7,.8,1, 0,.3,1,0,1,
        2.,1.5,.7,0, 0,.4,0,0,0,
        0.,0., .1,0, 0,1.,0,0,0,
        2.,1.4,.2,0,-1,1.,0,1,0,
        3.,1.8,.8,1, 0,.4,1,1,1,
        2.,1.6,.7,0, 0,.5,0,0,0
    };
    const elastic::Contacts model(7,aa,data,elastic::FREE);
    for (bool sides : {false,true}) {
        const auto list = exchange::groups(model,sides);
        size_t k = 0;
        auto expect = [&](int i, int slot, int anchor, bool d, bool a, double r) {
            const Group s = list.at(k++);
            check(s.i==i && s.slot==slot && s.anchor==anchor && s.donor==d &&
                  s.accept==a && s.radius==r, "group order, role, anchor or radius");
        };
        for (int i=0; i<7; ++i) {
            if (i!=0 && i!=2) expect(i,HYD,NIT,true,false,.55);
            expect(i,OXY,CAR,false,true,1.38);
            if (!sides) continue;
            if (i==0) expect(i,SC,CA,true,true,1.5);
            if (i==1) expect(i,TIP,CB,true,false,1.7);
            if (i==4) expect(i,SC,CA,false,true,1.4);
            if (i==5) expect(i,TIP,CB,true,true,1.8);
        }
        check(k==list.size(), "extra polar groups");
    }
}

// Independent scalar oracle on the three free vectors, with an expanded
// quintic and no use of the production switches or gradient code.
double ramp(double x, double lo, double hi) {
    const double t = std::clamp((x-lo)/(hi-lo),0.,1.);
    return 10*std::pow(t,3)-15*std::pow(t,4)+6*std::pow(t,5);
}

using Frame = std::array<V,3>;
double scalar(Group a, Group b, Frame f) {
    if (std::abs(a.i-b.i)<3 || !(a.donor && b.accept)) return 0.;
    const auto [r,va,vb] = f;
    const double d = norm(r), peak = a.radius+b.radius+.45;
    const double radial = a.slot==HYD && b.slot==OXY
        ? ramp(d,1.20,1.65)*(1.-ramp(d,2.25,3.60))
        : std::exp(-.5*std::pow((d-peak)/1.55,2))*(1.-ramp(d,peak+1.2,peak+4.2));
    const double p = dot(r,va)/(d*norm(va)), q = -dot(r,vb)/(d*norm(vb));
    return radial*ramp(p,.35,.8)*(b.slot==OXY ? ramp(q,.15,.5) : ramp(q,.35,.8));
}

double worst = 0.;
int checks = 0;

void probe(Group a, Group b, double d, double p, double q) {
    const V axis = unit({2.,-1.,2.}), e = unit({1.,2.,0.});
    const Frame f = {d*axis,1.13*(p*axis+std::sqrt(1.-p*p)*e),
                     1.71*(-q*axis+std::sqrt(1.-q*q)*cross(axis,e))};
    Chain x(5);
    x[a.i][a.anchor] = -f[1];
    x[b.i][b.slot] = f[0];
    x[b.i][b.anchor] = f[0]-f[2];
    const auto ab = gate<true>(x,a,b), ba = gate<true>(x,b,a);
    check(std::abs(ab.c-scalar(a,b,f))<2.e-14, "gate vs scalar");
    check(ab.c==gate<false>(x,a,b).c && ba.c==gate<false>(x,b,a).c, "value-only gate");
    check(ab.c==ba.c && norm(ab.g+ba.g)==0. && norm(ab.ga-ba.gb)==0. &&
          norm(ab.gb-ba.ga)==0., "endpoint reversal");
    const Frame gradient = {ab.g,ab.ga,ab.gb};
    constexpr double h = 2.e-6;
    for (int k=0; k<3; ++k) for (V dir : {V{1,0,0},V{0,1,0},V{0,0,1}}) {
        Frame plus = f, minus = f;
        plus[k] += h*dir;
        minus[k] -= h*dir;
        const double fd = (scalar(a,b,plus)-scalar(a,b,minus))/(2*h);
        const double error = std::abs(fd-dot(gradient[k],dir));
        check(error<5.e-9, "gradient vs scalar differences");
        worst = std::max(worst,error);
        ++checks;
    }
    if (a.slot==HYD && b.slot==OXY && a.i==3 && b.i==0 && d<=5.5) {
        // Only H3/O0 can pair. All CA neighbors are inside the flat inner shell.
        const int aa[] = {0,12,12,0};
        x.resize(4);
        Chain grad(4);
        double stats[6];
        water::polar<true>(x,aa,grad,stats);
        check(std::abs(stats[4]*3.5-ab.c)<1.e-14, "water backbone alignment");
        const double scale = 1.6*2./7.;
        check(norm(grad[3][NIT]-scale*ab.ga)<1.e-13 &&
              norm(grad[0][CAR]-scale*ab.gb)<1.e-13 &&
              norm(grad[0][OXY]+scale*(ab.g+ab.gb))<1.e-13, "water backbone gradient");
    }
}
} // namespace

int main() {
    inventory();
    const double endpoint=.9999999979;
    check(exchange::rise(endpoint,0.,1.).value<=1. &&
          exchange::fall(endpoint,0.,1.).value>=0., "quintic rounding");
    const double ulp=std::nextafter(1.,2.)-1.;
    check(exchange::fraction({1.+ulp,ulp}).value==1. &&
          exchange::fraction({-ulp,ulp}).slope==0., "unit interval endpoints");
    const Group h{3,HYD,NIT,true,false,.55}, o{0,OXY,CAR,false,true,1.38};
    const Group s{3,SC,CA,true,true,1.5}, tip{0,TIP,CB,true,true,1.8};
    const Group accept{0,SC,CA,false,true,1.4}, donor{3,TIP,CB,true,false,1.7};
    for (double d : {1.,1.2,1.42,1.65,2.,2.25,2.89,3.60,4.}) probe(h,o,d,.59,.31);
    probe(h,o,2.,1.,1.);
    for (Group a : {h,s,donor}) for (Group b : {o,tip,accept}) {
        const double peak = a.radius+b.radius+.45;
        for (double t : {-.8,0.,1.2,2.5,4.2,4.5}) probe(a,b,peak+t,.62,.46);
        for (double angle : {.1,.15,.35,.5,.8,.9}) {
            probe(a,b,peak,angle,.91);
            probe(a,b,peak,.91,angle);
        }
    }
    probe(h,{0,TIP,CB,true,false,1.7},2.8,.9,.9);
    probe({3,SC,CA,false,true,1.4},o,3.,.9,.9);
    probe(h,{1,OXY,CAR,false,true,1.38},2.,.9,.9);
    probe(s,{1,TIP,CB,true,true,1.8},3.,.9,.9);
    std::cout << "exchange geometry passed, " << checks
              << " partial derivatives, max absolute error " << worst << '\n';
}

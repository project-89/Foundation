#pragma once
#include "water_relax.cpp"

// Increment the actual input chain, preserving its bond lengths, carbonyl
// geometry and measured or ideal starting frame. All angles are in radians.
namespace fit {
using elastic::Vec;
constexpr double radian = elastic_chain::rad;

inline void rotate(Chain& x,int first,int slot,V center,V axis,double angle) {
    if (!angle) return;
    const V u=unit(axis);
    const double co=std::cos(angle),si=std::sin(angle);
    for (int j=first;j<int(x.size());++j) for (int a=j==first ? slot : 0;a<=OXY;++a) {
        const V v=x[j][a]-center;
        x[j][a]=center+co*v+si*cross(u,v)+((1.-co)*dot(u,v))*u;
    }
}

inline Chain moved(const Chain& original,const Vec& q) {
    Chain x=original;
    const int n=int(x.size()),m=3*n-2;
    // Reverse kinematic order. The carbonyl rotates with psi, staying
    // upstream of its own CA-C-N opening. H is reset in the new peptide plane.
    for (int i=n-1;i>=0;--i) {
        const V a=x[i][NIT],b=x[i][CA],c=x[i][CAR];
        if (i+1<n) {
            const V d=x[i+1][NIT],e=x[i+1][CA];
            rotate(x,i+1,CA,d,cross(c-d,e-d),q[3*i+2]);
            rotate(x,i+1,CA,d,d-c,q[m+2*n+i+1]);
            rotate(x,i+1,NIT,c,cross(b-c,d-c),q[3*i+1]);
            rotate(x,i,OXY,c,c-b,q[m+n+i]);
        }
        rotate(x,i,CAR,b,cross(a-b,c-b),q[3*i]);
        if (i) rotate(x,i,CAR,b,b-a,q[m+i]);
    }
    V shift{};
    for (int i=0;i<n;++i) shift+=original[i][CA]-x[i][CA];
    for (int i=0;i<n;++i) {
        for (int a=0;a<=OXY;++a) x[i][a]+=shift/n;
        const V p=x[i][NIT];
        x[i][HYD]=p;
        if (i) {
            const V u=unit(p-x[i-1][CAR]),v=x[i][CA]-p;
            const V w=unit(v-dot(v,u)*u);
            x[i][HYD]-=1.01*(std::cos(119.2*radian)*u+std::sin(119.2*radian)*w);
        }
    }
    return x;
}

inline double peak(const Chain& a,const Chain& b) {
    double d=0.;
    for (size_t i=0;i<a.size();++i) for (int j=0;j<=OXY;++j)
        d=std::max(d,norm(a[i][j]-b[i][j]));
    return d;
}

// The prior spring, Ramachandran and periodic omega energies are already
// in the archived offset. Only their changes enter the new total.
inline double internal(const int* aa,const double* spring,const Vec& angles,Vec* grad=nullptr) {
    const int n=(int(angles.size())+2)/6,m=3*n-2;
    const double* theta=angles.data()+m;
    double e=twist::rama(n,aa,theta,grad ? grad->data()+m : nullptr);
    for (int j=0;j<m;++j) {
        e+=.5*spring[j%3]*angles[j]*angles[j];
        if (grad) (*grad)[j]=spring[j%3]*angles[j];
    }
    for (int j=m+2*n+1;j<m+3*n;++j) {
        e+=water::stiffness_omega*(1.+std::cos(angles[j]));
        if (grad) (*grad)[j]=-water::stiffness_omega*std::sin(angles[j]);
    }
    return e;
}

inline Vec direction(const Chain& x,const Chain& forces,const Vec& angles,
                     const int* aa,const double* springs) {
    const int n=int(x.size()),m=3*n-2;
    Vec g(angles.size()),q(g.size()),b(m);
    internal(aa,springs,angles,&g);
    bend_gradient(x,forces,b.data());
    for (int j=0;j<m;++j) g[j]+=b[j];
    twist::torque(x,forces,g.data()+m);
    water::peptide_gradient(x,forces,g.data()+m+2*n);
    // Eliminate the linearized CA-motion penalty with free translation,
    // as in water::Solver. Check the exact nonlinear displacement later.
    twist::Metric h;
    auto bend=[&](int j,V left,V center,V right) {
        h.pivot(j,center,cross(left-center,right-center),g[j],springs[j%3]);
    };
    for (int i=n-1;i>=0;--i) {
        const V a=x[i][NIT],b0=x[i][CA],c=x[i][CAR];
        if (i+1<n) {
            const V d=x[i+1][NIT],e=x[i+1][CA];
            bend(3*i+2,c,d,e);
            h.pivot(m+2*n+i+1,d,d-c,g[m+2*n+i+1],water::stiffness_omega);
            bend(3*i+1,b0,c,d);
            h.pivot(m+n+i,c,c-b0,g[m+n+i],twist::angular);
        }
        bend(3*i,a,b0,c);
        if (i) h.pivot(m+i,b0,b0-a,g[m+i],twist::angular);
        h.site(b0);
    }
    for (int r=3;r<6;++r) {
        twist::Six axis{};
        axis[r]=1.;
        h.add(-1,axis,0.,0.);
    }
    twist::Six v{};
    for (auto it=h.path.rbegin();it!=h.path.rend();++it) {
        const double z=it->bias+twist::inner(it->response,v);
        if (it->slot>=0) q[it->slot]=z;
        for (int r=0;r<6;++r) v[r]+=z*it->axis[r];
    }
    return q;
}
} // namespace fit

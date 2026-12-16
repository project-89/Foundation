#pragma once
// Include after fit_relax.cpp. The two CA anchors stay at their input positions.
namespace crank {
struct Hinge { int i,j; };

inline std::vector<Hinge> hinges(const int* aa,int n,int mode) {
    std::vector<Hinge> result;
    constexpr int pro=12;
    for (int width:{2,4,8,12}) {
        if (mode!=(width==2 ? 1 : 2)) continue;
        for (int i=1;i+width<n-1;++i)
            if (aa[i]!=pro && aa[i+width]!=pro) result.push_back({i,i+width});
    }
    return result;
}

inline Chain rotate(const Chain& x,Hinge h,double theta) {
    if (theta==0.) return x;
    const V center=x[h.i][CA],axis=x[h.j][CA]-center;
    if (!(norm(axis)>0.)) throw std::domain_error("undefined crankshaft axis");
    const V u=unit(axis);
    const double co=std::cos(theta),si=std::sin(theta);
    Chain y=x;
    // Both anchors belong to the moving rigid body and are fixed on its axis.
    // Each peptide, including C=O and the following N, moves as one piece.
    for (int k=h.i;k<=h.j;++k) {
        const int first=k==h.i ? CAR : NIT,last=k==h.j ? NIT : OXY;
        for (int a=first;a<=last;++a) {
            const V v=x[k][a]-center;
            y[k][a]=center+co*v+si*cross(u,v)+((1.-co)*dot(u,v))*u;
        }
    }
    // Rebuild H in each affected peptide plane, as in fit::moved.
    for (int k=h.i+1;k<=h.j;++k) {
        const V p=y[k][NIT],b=unit(p-y[k-1][CAR]),v=y[k][CA]-p;
        const V w=unit(v-dot(v,b)*b);
        y[k][HYD]=p-1.01*(std::cos(119.2*fit::radian)*b+std::sin(119.2*fit::radian)*w);
    }
    return y;
}

// At each CA cut, only the N-CA-C opening and the two torsions sharing
// that plane can change. The ideal bend offset cancels in the difference.
inline std::array<double,3> endpoint(const Chain& x,int k) {
    const V a=x[k][NIT]-x[k-1][CAR],b=x[k][CA]-x[k][NIT];
    const V c=x[k][CAR]-x[k][CA],d=x[k+1][NIT]-x[k][CAR];
    const V p=cross(a,b),q=cross(b,c),r=cross(c,d);
    return {std::atan2(norm(q),-dot(b,c)),
            std::atan2(dot(unit(b),cross(p,q)),dot(p,q)),
            std::atan2(dot(unit(c),cross(q,r)),dot(q,r))};
}

inline fit::Vec update(const Chain& x,const Chain& y,const fit::Vec& before,Hinge h) {
    const int n=int(x.size()),m=3*n-2;
    fit::Vec after=before;
    for (int k:{h.i,h.j}) {
        const auto a=endpoint(x,k),b=endpoint(y,k);
        after[3*k]+=b[0]-a[0];
        for (int t=1;t<=2;++t) {
            const double diff=b[t]-a[t];
            after[m+(t-1)*n+k]+=std::atan2(std::sin(diff),std::cos(diff));
        }
    }
    return after;
}

// Enforce fit::Trial's angular bounds without clipping a rigid rotation.
// The caller checks the independent Cartesian guard with fit::peak.
inline bool allowed(const fit::Vec& initial,const fit::Vec& before,const fit::Vec& after) {
    constexpr double slack=1.e-10;
    const int n=(int(initial.size())+2)/6,m=3*n-2;
    if (int(initial.size())!=m+3*n || before.size()!=initial.size() || after.size()!=initial.size())
        return false;
    for (int j=0;j<m+3*n;++j) {
        const double step=(j<m ? 1. : j<m+2*n ? 3. : 2.)*fit::radian;
        if (!(std::abs(after[j]-before[j])<=step+slack)) return false;
        if (j<m) {
            const double cap=std::max(8.*fit::radian,std::abs(initial[j]));
            if (!(std::abs(after[j])<=cap+slack)) return false;
        } else if (j>m+2*n) {
            const double offset=water::offset(initial[j]),center=initial[j]-offset;
            const double cap=std::max(15.*fit::radian,std::abs(offset));
            if (!(std::abs(after[j]-center)<=cap+slack)) return false;
        }
    }
    return true;
}
} // namespace crank

#pragma once

#include <array>
#include <cmath>
#include <vector>

// Points, Cartesian energy derivatives and cross products share the same basis.
struct V {
    double x, y, z;
    V& operator+=(V b) { x += b.x; y += b.y; z += b.z; return *this; }
    V& operator-=(V b) { x -= b.x; y -= b.y; z -= b.z; return *this; }
};
inline V operator+(V a, V b) { return a += b; }
inline V operator-(V a, V b) { return a -= b; }
inline V operator-(V a) { return {-a.x, -a.y, -a.z}; }
inline V operator*(V a, double k) { return {a.x*k, a.y*k, a.z*k}; }
inline V operator*(double k, V a) { return a*k; }
inline V operator/(V a, double k) { return a*(1.0/k); }
inline double dot(V a, V b) { return a.x*b.x + a.y*b.y + a.z*b.z; }
inline V cross(V a, V b) {
    return {a.y*b.z-a.z*b.y, a.z*b.x-a.x*b.z, a.x*b.y-a.y*b.x};
}
inline double norm(V a) { return std::sqrt(dot(a, a)); }
inline V unit(V a) { return a/norm(a); }

using Row = std::array<V, 8>;
using Chain = std::vector<Row>;
enum { NIT=0, CA=1, CAR=2, OXY=3, HYD=4, SC=5, CB=6, TIP=7 };

namespace elastic_chain {
constexpr double rad = 3.14159265358979323846264338327950288/180.0;

// The two atoms leaving a pivot share the same azimuthal plane. The branch
// (O or H) is placed at azimuth + pi with its own unchanged opening angle.
struct Plane {
    V origin, axis, radial;
    Plane(V a, V b, V c, double azimuth) : origin(c), axis(unit(c-b)) {
        const V binormal = unit(cross(b-a, axis));
        radial = cross(binormal, axis)*std::cos(azimuth) + binormal*std::sin(azimuth);
    }
    V place(double length, double angle, double sign = 1.) const {
        return origin + axis*(-length*std::cos(angle)) + radial*(sign*length*std::sin(angle));
    }
};

inline V beta_ray(const Row& p, bool first) {
    const V u = unit(p[NIT]-p[CA]), v = unit(p[CAR]-p[CA]);
    const V z = unit(cross(u, v));
    // The original center uses the literal LP099 first-residue coefficients.
    if (first) return unit(u+v)*(-.57735026919) + z*.81649658093;
    const V tangent = unit(v-u*dot(v, u));
    constexpr double opening = 110.5*rad, offset = -122.68*rad;
    return unit(u*std::cos(opening) +
                (tangent*std::cos(offset) - z*std::sin(offset))*std::sin(opening));
}

inline V side_angular_velocity(const Row& p, V hinge) {
    // At the N terminus the bisector rotates by half the opening angle.
    // The local cone's zero phase is tied to the projected N ray, so the
    // triad also has a spin about its own first axis e.
    const V e = unit(p[CB]-p[CA]), u = unit(p[NIT]-p[CA]);
    const V de = cross(hinge, e)*.5;
    const V proj = u-e*dot(u, e);
    const V b = cross(e, unit(proj));
    const double spin = -dot(u, e)*dot(b, de)/norm(proj);
    return cross(e, de) + e*spin;
}
}  // namespace elastic_chain

// Same local basis and twelve equally spaced angles as side_rotor.py.
inline V tip_at(const Row& p, double reach, int phase) {
    if (reach == 0.) return p[CB];
    const V e = unit(p[CB]-p[CA]), u = unit(p[NIT]-p[CA]);
    const V a = unit(u-e*dot(e, u)), b = cross(e, a);
    const double theta = phase*(30.*elastic_chain::rad);
    const V ray = e/3. + (a*std::cos(theta)+b*std::sin(theta))*(std::sqrt(8.)/3.);
    return p[CB]+ray*reach;
}

// Input bends in radians follow successive triples on N, CA, C, N, ...
// The caller keeps all openings strictly inside (0, pi). Both terminal
// atoms and all 3*n-2 bend slots are defined even for a single residue.
inline void build_chain(int n, const double* torsions, const double* delta,
                        const double* lengths, const double* reach, const int* phases,
                        Chain& xyz) {
    using elastic_chain::rad;
    xyz.resize(n);
    if (!n) return;
    const double* phi = torsions;
    const double* psi = phi+n;
    const double* omega = psi+n;
    auto& first = xyz[0];
    first[HYD] = first[NIT] = {0., 0., 0.};
    first[CA] = {1.458, 0., 0.};
    const double a0 = 111.2*rad+delta[0];
    first[CAR] = first[CA]+V{-1.525*std::cos(a0), 1.525*std::sin(a0), 0.};
    for (int i = 0; i < n; ++i) {
        Row& p = xyz[i];
        const V e = elastic_chain::beta_ray(p, i == 0);
        p[SC] = p[CA]+e*lengths[i];
        // The cone uses a unit ray, including at the first residue.
        p[CB] = p[CA]+(i == 0 ? unit(e) : e)*1.53;
        p[TIP] = tip_at(p, reach[i], phases[i]);
        const elastic_chain::Plane c(p[NIT], p[CA], p[CAR], psi[i]);
        p[OXY] = c.place(1.231, 120.8*rad, -1.);
        if (i+1 == n) break;
        Row& q = xyz[i+1];
        q[NIT] = c.place(1.329, 116.2*rad+delta[3*i+1]);
        const elastic_chain::Plane nitrogen(p[CA], p[CAR], q[NIT], omega[i+1]);
        q[HYD] = nitrogen.place(1.010, 119.2*rad, -1.);
        q[CA] = nitrogen.place(1.458, 121.7*rad+delta[3*i+2]);
        const elastic_chain::Plane alpha(p[CAR], q[NIT], q[CA], phi[i+1]);
        q[CAR] = alpha.place(1.525, 111.2*rad+delta[3*i+3]);
    }
}

// Exact O(n) reverse sweep. At each pivot, project the downstream Cartesian
// moment onto the unit normal directed from the incoming to outgoing ray.
// O stays upstream of its own C hinge. H stays upstream of its N hinge.
// At each noninitial CA the projected N ray and side triad do not move
// with that CA opening, since the plane stays fixed. Add the attached sites
// after measuring that hinge's moment. The first CA is the sole exception.
inline void bend_gradient(const Chain& xyz, const Chain& grad, double* out) {
    V sum{}, moment{};
    const int n = static_cast<int>(xyz.size());
    for (int i = n-1; i >= 0; --i) {
        const Row& p = xyz[i];
        const Row& g = grad[i];
        const V back = p[NIT]-p[CA], ahead = p[CAR]-p[CA];
        if (i+1 < n) {
            const V next = xyz[i+1][NIT]-p[CAR];
            moment += cross(next, sum);
            out[3*i+1] = dot(unit(cross(-ahead, next)), moment);
        }
        moment += cross(p[OXY]-p[CAR], g[OXY]);
        sum += g[CAR]+g[OXY];
        moment += cross(ahead, sum);
        const V hinge = unit(cross(back, ahead));
        out[3*i] = dot(hinge, moment);
        const V side = cross(p[SC]-p[CA], g[SC]) + cross(p[CB]-p[CA], g[CB])
                     + cross(p[TIP]-p[CA], g[TIP]);
        if (!i) {
            out[0] += dot(elastic_chain::side_angular_velocity(p, hinge), side);
            break;
        }
        moment += side;
        sum += g[CA]+g[SC]+g[CB]+g[TIP];
        moment += cross(-back, sum);
        out[3*i-1] = dot(unit(cross(xyz[i-1][CAR]-p[NIT], -back)), moment);
        moment += cross(p[HYD]-p[NIT], g[HYD]);
        sum += g[NIT]+g[HYD];
    }
}

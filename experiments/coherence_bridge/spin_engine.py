"""CB-007 compiled deterministic C99 engine (`-O3 -std=c99`, strict IEEE-754 without `-ffast-math`).

Implements:
  1. Nonlinear 3D bipartite `Spin(3)` bilayer & exact discrete harmonic tangent (`H1, H2, G1, G5`)
     using translation-equivariant Cartesian-component Rodrigues-Strang/Yoshida splitting.
  2. Single staggered 3D cubic `Spin(3)` antiferromagnet & exact tangent (`H3`, dimer-parameter-free).
  3. 4-arm conformal graph rescaling propagator (`H6`, `V2c`: weighted `Z=s`, exact `(w_e, V_i)`,
     minimal KG + `V_i`, pure minimal KG `Z=1`).
  4. Unpinned live 3D XY + Bessel `CliffordCLR` driven by exact microscopic `Spin(3)` Heisenberg
     bond, dimer, and anisotropy derivatives `g_e` (`H5`, `G4`) + live continuing-CLR passage (`G5`).
  5. Resolved 1D `Spin(3)` topological Néel domain-wall relaxer & boosted Rodrigues-Yoshida-4 (`V2a`).
  6. Exact `LP-094` 3D degree-1 `S^3` living-`CliffordCLR` Skyrmion relaxer & 4-diagonal Kuhn audit (`V2b`).
  7. Autonomous 3D (`24^3`) conservative `Spin(3)` + dynamical living-bond `(K_e, Pi_e)` evolution
     via translation-equivariant Cartesian Rodrigues-Yoshida-4 with every-step Lambert Darboux
     momentum, orthogonal spectral partition, continuous canonical translation residual, and
     all-step spectral occupancy + pole-guard accounting (`H7, H8a, H8b, G8, G9`).

Disjoint Philox-4x32-10 namespace: `0xCB07`.
"""
from __future__ import annotations

import ctypes
from hashlib import sha256
import math
from pathlib import Path
import subprocess
from tempfile import TemporaryDirectory
from typing import Any

import numpy as np

PHILOX_NAMESPACE = 0xCB07
R_COORD = 6.0

C99_SRC = r"""
#include <math.h>
#include <stdint.h>
#include <stdlib.h>
#include <string.h>

#ifndef M_PI
#define M_PI 3.14159265358979323846264338327950288
#endif

/* ============================================================================
 * 1. Exact Philox-4x32-10 & Bessel I1/I0 (U(1) CliffordCLR) + R_SU2 (LP-094)
 * ============================================================================ */
typedef struct { uint32_t v[4]; } u4_t;

static inline u4_t philox4x32_10(uint32_t c0, uint32_t c1, uint32_t c2, uint32_t c3,
                                 uint32_t k0, uint32_t k1) {
    uint32_t x0 = c0, x1 = c1, x2 = c2, x3 = c3;
    uint32_t kk0 = k0, kk1 = k1;
    const uint32_t M0 = 0xD2511F53u, M1 = 0xCD9E8D57u;
    const uint32_t W0 = 0x9E3779B9u, W1 = 0xBB67AE85u;
    for (int r = 0; r < 10; ++r) {
        uint64_t p0 = (uint64_t)M0 * (uint64_t)x0;
        uint64_t p1 = (uint64_t)M1 * (uint64_t)x2;
        uint32_t lo0 = (uint32_t)p0, hi0 = (uint32_t)(p0 >> 32);
        uint32_t lo1 = (uint32_t)p1, hi1 = (uint32_t)(p1 >> 32);
        x0 = hi1 ^ x1 ^ kk0;
        x1 = lo1;
        x2 = hi0 ^ x3 ^ kk1;
        x3 = lo0;
        kk0 += W0;
        kk1 += W1;
    }
    u4_t o = {{x0, x1, x2, x3}};
    return o;
}

static inline double u01(uint32_t x) {
    return ((double)x + 0.5) * (1.0 / 4294967296.0);
}

static inline double bessel_R0(double x) {
    if (x <= 0.0) return 0.0;
    if (x < 12.0) {
        double y = 0.25 * x * x;
        double t0 = 1.0, s0 = 1.0;
        double t1 = 0.5 * x, s1 = t1;
        for (int k = 1; k <= 40; ++k) {
            t0 *= y / ((double)k * (double)k);
            s0 += t0;
            t1 *= y / ((double)k * (double)(k + 1));
            s1 += t1;
            if (t0 < 1e-17 * s0 && t1 < 1e-17 * s1) break;
        }
        return s1 / s0;
    }
    double z = 1.0 / x;
    double a0 = 1.0, a1 = 1.0, t0 = 1.0, t1 = 1.0;
    for (int k = 1; k <= 14; ++k) {
        double m = 2.0 * k - 1.0;
        t0 *= (m * m) / (8.0 * k) * z;
        t1 *= ((m * m) - 4.0) / (8.0 * k) * z;
        a0 += t0;
        a1 -= t1;
    }
    return a1 / a0;
}

static inline double bessel_R_SU2(double x) {
    /* Exact I_2(2x) / I_1(2x) = 1 - (1/x) / R_0(2x) = I_0(2x)/I_1(2x) - 1/x?
     * Recurrence: I_0(z) - I_2(z) = (2/z) I_1(z) => I_2(z)/I_1(z) = I_0(z)/I_1(z) - 2/z!
     * For z = 2x: I_2(2x)/I_1(2x) = 1/R0(2x) - 1/x. For small x, series directly! */
    if (x <= 0.0) return 0.0;
    if (x < 0.25) {
        double z = 2.0 * x;
        double y = 0.25 * z * z;
        double t1 = 0.5 * z, s1 = t1;
        double t2 = 0.125 * z * z, s2 = t2;
        for (int k = 1; k <= 20; ++k) {
            t1 *= y / ((double)k * (double)(k + 1));
            s1 += t1;
            t2 *= y / ((double)k * (double)(k + 2));
            s2 += t2;
            if (t2 < 1e-17 * s2) break;
        }
        return s2 / s1;
    }
    double r0 = bessel_R0(2.0 * x);
    return (1.0 / r0) - (1.0 / x);
}

static inline double bessel_F_U1(double K) {
    if (K < 1e-6) return (2.0 / 3.0) + (K * K) / 12.0;
    return K / (3.0 * bessel_R0(K));
}

static inline double bessel_U_loc(double K, double K_eq, double c_inf) {
    static const double X8[8] = {
        0.095012509837637440185, 0.281603550779258913230, 0.458016777657227386342, 0.617876244402643748447,
        0.755404408355003033895, 0.865631202387831743880, 0.944575023073232576078, 0.989400934991649932596
    };
    static const double W8[8] = {
        0.189450610455068496285, 0.182603415044923588867, 0.169156519395002538189, 0.149595988816576732081,
        0.124628971255533872052, 0.095158511682492784810, 0.062253523938647892863, 0.027152459411754094852
    };
    double mid = 0.5 * (K + K_eq), half = 0.5 * (K - K_eq), acc = 0.0;
    for (int i = 0; i < 8; ++i) {
        double dx = half * X8[i];
        acc += W8[i] * ((bessel_F_U1(mid - dx) - c_inf) + (bessel_F_U1(mid + dx) - c_inf));
    }
    return half * acc;
}

static inline double lp094_R_div_K(int cmode, double K) {
    if (K < 1e-4) {
        double K2 = K * K, K4 = K2 * K2;
        double su2 = 0.5 - K2 / 12.0 + (5.0 / 288.0) * K4;
        if (cmode == 1) return su2;
        double u1 = 0.5 - K2 / 16.0 + K4 / 96.0;
        return (u1 + 2.0 * su2) / 3.0;
    }
    if (cmode == 0) return (bessel_R0(K) + 2.0 * bessel_R_SU2(K)) / (3.0 * K);
    return bessel_R_SU2(K) / K;
}

static inline double one_minus_cos(double d) {
    double s = sin(0.5 * d);
    return 2.0 * s * s;
}

/* ============================================================================
 * 2. Exact Cartesian Axis & Rodrigues Vector Rotations on S^2
 *    Convention: dS/dt = S x B (so dS/dt = (-B) x S).
 *    Around axis e_a with B = omega * e_a:
 *      axis 0 (x): dSy = +Sz*w, dSz = -Sy*w => Sy' = Sy c + Sz s, Sz' = -Sy s + Sz c
 *      axis 1 (y): dSz = +Sx*w, dSx = -Sz*w => Sz' = Sz c + Sx s, Sx' = -Sz s + Sx c
 *      axis 2 (z): dSx = +Sy*w, dSy = -Sx*w => Sx' = Sx c + Sy s, Sy' = -Sx s + Sy c
 * ============================================================================ */
static inline void rot_axis_inplace(double *S, double omega, int axis, double h) {
    double a = h * omega;
    double c = cos(a), s = sin(a);
    if (axis == 0) {
        double y = S[1], z = S[2];
        S[1] = y * c + z * s;
        S[2] = -y * s + z * c;
    } else if (axis == 1) {
        double z = S[2], x = S[0];
        S[2] = z * c + x * s;
        S[0] = -z * s + x * c;
    } else {
        double x = S[0], y = S[1];
        S[0] = x * c + y * s;
        S[1] = -x * s + y * c;
    }
}

static inline void rodrigues_inplace(double *S, double bx, double by, double bz, double h) {
    double b2 = bx * bx + by * by + bz * bz;
    if (b2 < 1e-30) return;
    double bn = sqrt(b2);
    double inv = -1.0 / bn; /* k = -B / |B| so k x S = S x (B/|B|) */
    double kx = bx * inv, ky = by * inv, kz = bz * inv;
    double ang = h * bn;
    double c = cos(ang), s = sin(ang), omc = 1.0 - c;
    double sx = S[0], sy = S[1], sz = S[2];
    double kd = kx * sx + ky * sy + kz * sz;
    double cx = ky * sz - kz * sy;
    double cy = kz * sx - kx * sz;
    double cz = kx * sy - ky * sx;
    S[0] = sx * c + cx * s + kx * kd * omc;
    S[1] = sy * c + cy * s + ky * kd * omc;
    S[2] = sz * c + cz * s + kz * kd * omc;
}

static inline int idx3(int x, int y, int z, int Ny, int Nz) {
    return (x * Ny + y) * Nz + z;
}

/* ============================================================================
 * 3. Spectral Derivative D_y (Exact 1D DFT along y with Nyquist = 0)
 * ============================================================================ */
static void build_spec_D_mat(int L, double *D) {
    /* Real skew-symmetric spectral derivative matrix D[i*L + j] for periodic length L (Nyquist = 0). */
    const int half = L / 2;
    const double scale = 2.0 * M_PI / (double)L;
    for (int i = 0; i < L; ++i) {
        for (int j = 0; j < L; ++j) {
            int d = (i - j + L) % L;
            double acc = 0.0;
            for (int m = 1; m < half; ++m) {
                double k = scale * (double)m;
                acc += k * sin(k * (double)d);
            }
            D[i * L + j] = (-2.0 / (double)L) * acc;
        }
    }
}

static void apply_D_axis1(int Nx, int Ny, int Nz, const double *D, const double *in, double *out) {
    for (int x = 0; x < Nx; ++x) {
        for (int z = 0; z < Nz; ++z) {
            for (int y = 0; y < Ny; ++y) {
                const double *row = &D[y * Ny];
                double acc = 0.0;
                for (int y2 = 0; y2 < Ny; ++y2) {
                    acc += row[y2] * in[(x * Ny + y2) * Nz + z];
                }
                out[(x * Ny + y) * Nz + z] = acc;
            }
        }
    }
}

static void apply_D_axis0(int Nx, int Ny, int Nz, const double *D, const double *in, double *out) {
    for (int y = 0; y < Ny; ++y) {
        for (int z = 0; z < Nz; ++z) {
            for (int x = 0; x < Nx; ++x) {
                const double *row = &D[x * Nx];
                double acc = 0.0;
                for (int x2 = 0; x2 < Nx; ++x2) {
                    acc += row[x2] * in[(x2 * Ny + y) * Nz + z];
                }
                out[(x * Ny + y) * Nz + z] = acc;
            }
        }
    }
}

/* Exact Lambert equal-area Darboux coordinates for Spin(3) bilayer:
 * North chart (layer A, Sz ~ +1): uA = sqrt(2/(1+Sz)) Sx, vA = sqrt(2/(1+Sz)) Sy
 * South chart (layer B, Sz ~ -1): uB = sqrt(2/(1-Sz)) Sy, vB = sqrt(2/(1-Sz)) Sx */
static void bilayer_lambert_uv(int N, const double *SA, const double *SB,
                               double *uA, double *vA, double *uB, double *vB,
                               double *min_pA_out, double *min_pB_out) {
    double mpA = 2.0, mpB = 2.0;
    for (int i = 0; i < N; ++i) {
        double pA = 1.0 + SA[3 * i + 2];
        double pB = 1.0 - SB[3 * i + 2];
        if (pA < mpA) mpA = pA;
        if (pB < mpB) mpB = pB;
        double fA = sqrt(2.0 / (pA > 1e-14 ? pA : 1e-14));
        double fB = sqrt(2.0 / (pB > 1e-14 ? pB : 1e-14));
        uA[i] = fA * SA[3 * i + 0];
        vA[i] = fA * SA[3 * i + 1];
        uB[i] = fB * SB[3 * i + 1];
        vB[i] = fB * SB[3 * i + 0];
    }
    if (min_pA_out) *min_pA_out = mpA;
    if (min_pB_out) *min_pB_out = mpB;
}

static void bilayer_lambert_mom_xy(int Nx, int Ny, int Nz,
                                   const double *Dx, const double *Dy,
                                   const double *SA, const double *SB,
                                   double *Px_out, double *Py_out) {
    int N = Nx * Ny * Nz;
    double *uA = (double *)malloc(sizeof(double) * (size_t)N);
    double *vA = (double *)malloc(sizeof(double) * (size_t)N);
    double *uB = (double *)malloc(sizeof(double) * (size_t)N);
    double *vB = (double *)malloc(sizeof(double) * (size_t)N);
    double *tmp = (double *)malloc(sizeof(double) * (size_t)N);
    bilayer_lambert_uv(N, SA, SB, uA, vA, uB, vB, NULL, NULL);
    double px = 0.0, py = 0.0;
    if (Dx && Px_out) {
        apply_D_axis0(Nx, Ny, Nz, Dx, vA, tmp);
        for (int i = 0; i < N; ++i) px += uA[i] * tmp[i];
        apply_D_axis0(Nx, Ny, Nz, Dx, vB, tmp);
        for (int i = 0; i < N; ++i) px += uB[i] * tmp[i];
        *Px_out = px;
    }
    if (Dy && Py_out) {
        apply_D_axis1(Nx, Ny, Nz, Dy, vA, tmp);
        for (int i = 0; i < N; ++i) py += uA[i] * tmp[i];
        apply_D_axis1(Nx, Ny, Nz, Dy, vB, tmp);
        for (int i = 0; i < N; ++i) py += uB[i] * tmp[i];
        *Py_out = py;
    }
    free(uA); free(vA); free(uB); free(vB); free(tmp);
}

/* ============================================================================
 * 4. Pillar I: 3D Nonlinear Spin(3) Bilayer Flying Probe & Exact Tangent
 *    branch: 0 = living (P*s_i, D), 1 = frozen (P, D*s_i), 2 = borrowed (P/s_i, D*s_i^2)
 * ============================================================================ */
static inline void branch_coeffs(int branch, double J_perp, double D_z, double s,
                                 double *P_loc, double *D_loc) {
    if (branch == 0) {
        *P_loc = J_perp * s;
        *D_loc = D_z;
    } else if (branch == 1) {
        *P_loc = J_perp;
        *D_loc = D_z * s;
    } else {
        *P_loc = J_perp / s;
        *D_loc = D_z * s * s;
    }
}

static double bilayer_energy(int Nx, int Ny, int Nz,
                             const double *SA, const double *SB,
                             const double *Kx, const double *Ky, const double *Kz, const double *Ssite,
                             double J_par, double J_perp, double D_z, int branch) {
    double E = 0.0;
    for (int x = 0; x < Nx; ++x) {
        int xp = (x + 1 == Nx) ? 0 : (x + 1);
        for (int y = 0; y < Ny; ++y) {
            int yp = (y + 1 == Ny) ? 0 : (y + 1);
            for (int z = 0; z < Nz; ++z) {
                int zp = (z + 1 == Nz) ? 0 : (z + 1);
                int i = idx3(x, y, z, Ny, Nz);
                int ix = idx3(xp, y, z, Ny, Nz);
                int iy = idx3(x, yp, z, Ny, Nz);
                int iz = idx3(x, y, zp, Ny, Nz);
                const double *a = &SA[3 * i], *b = &SB[3 * i];
                const double *ax = &SA[3 * ix], *bx = &SB[3 * ix];
                const double *ay = &SA[3 * iy], *by = &SB[3 * iy];
                const double *az = &SA[3 * iz], *bz = &SB[3 * iz];
                double dAx = a[0] - ax[0], dAy = a[1] - ax[1], dAz = a[2] - ax[2];
                double dBx = b[0] - bx[0], dBy = b[1] - bx[1], dBz = b[2] - bx[2];
                E += 0.5 * J_par * Kx[i] * (dAx*dAx + dAy*dAy + dAz*dAz + dBx*dBx + dBy*dBy + dBz*dBz);
                dAx = a[0] - ay[0]; dAy = a[1] - ay[1]; dAz = a[2] - ay[2];
                dBx = b[0] - by[0]; dBy = b[1] - by[1]; dBz = b[2] - by[2];
                E += 0.5 * J_par * Ky[i] * (dAx*dAx + dAy*dAy + dAz*dAz + dBx*dBx + dBy*dBy + dBz*dBz);
                dAx = a[0] - az[0]; dAy = a[1] - az[1]; dAz = a[2] - az[2];
                dBx = b[0] - bz[0]; dBy = b[1] - bz[1]; dBz = b[2] - bz[2];
                E += 0.5 * J_par * Kz[i] * (dAx*dAx + dAy*dAy + dAz*dAz + dBx*dBx + dBy*dBy + dBz*dBz);
                double Pl, Dl;
                branch_coeffs(branch, J_perp, D_z, Ssite[i], &Pl, &Dl);
                double sumx = a[0] + b[0], sumy = a[1] + b[1], sumz = a[2] + b[2];
                E += 0.5 * Pl * (sumx*sumx + sumy*sumy + sumz*sumz);
                E += 0.5 * Dl * ((a[0]*a[0] + a[1]*a[1]) + (b[0]*b[0] + b[1]*b[1]));
            }
        }
    }
    return E;
}

static void bilayer_step_S2(int Nx, int Ny, int Nz, double *SA, double *SB,
                            const double *Kx, const double *Ky, const double *Kz, const double *Ssite,
                            double J_par, double J_perp, double D_z, int branch, double h) {
    const int N = Nx * Ny * Nz;
    const double h2 = 0.5 * h;
    /* 1. F_z(h/2) */
    if (D_z != 0.0) {
        for (int i = 0; i < N; ++i) {
            double Pl, Dl;
            branch_coeffs(branch, J_perp, D_z, Ssite[i], &Pl, &Dl);
            rot_axis_inplace(&SA[3 * i], Dl * SA[3 * i + 2], 2, h2);
            rot_axis_inplace(&SB[3 * i], Dl * SB[3 * i + 2], 2, h2);
        }
    }
    /* 2. F_comp(x, y, z; h/2): component alpha is strictly constant across all sites during F_alpha! */
    for (int ax = 0; ax < 3; ++ax) {
        for (int x = 0; x < Nx; ++x) {
            int xm = (x == 0) ? (Nx - 1) : (x - 1);
            int xp = (x + 1 == Nx) ? 0 : (x + 1);
            for (int y = 0; y < Ny; ++y) {
                int ym = (y == 0) ? (Ny - 1) : (y - 1);
                int yp = (y + 1 == Ny) ? 0 : (y + 1);
                for (int z = 0; z < Nz; ++z) {
                    int zm = (z == 0) ? (Nz - 1) : (z - 1);
                    int zp = (z + 1 == Nz) ? 0 : (z + 1);
                    int i  = idx3(x, y, z, Ny, Nz);
                    int imx = idx3(xm, y, z, Ny, Nz), ipx = idx3(xp, y, z, Ny, Nz);
                    int imy = idx3(x, ym, z, Ny, Nz), ipy = idx3(x, yp, z, Ny, Nz);
                    int imz = idx3(x, y, zm, Ny, Nz), ipz = idx3(x, y, zp, Ny, Nz);
                    double wA = J_par * (Kx[i] * SA[3 * ipx + ax] + Kx[imx] * SA[3 * imx + ax]
                                       + Ky[i] * SA[3 * ipy + ax] + Ky[imy] * SA[3 * imy + ax]
                                       + Kz[i] * SA[3 * ipz + ax] + Kz[imz] * SA[3 * imz + ax]);
                    double wB = J_par * (Kx[i] * SB[3 * ipx + ax] + Kx[imx] * SB[3 * imx + ax]
                                       + Ky[i] * SB[3 * ipy + ax] + Ky[imy] * SB[3 * imy + ax]
                                       + Kz[i] * SB[3 * ipz + ax] + Kz[imz] * SB[3 * imz + ax]);
                    rot_axis_inplace(&SA[3 * i], wA, ax, h2);
                    rot_axis_inplace(&SB[3 * i], wB, ax, h2);
                }
            }
        }
    }
    /* 3. F_perp(h): exact dimer rotation around conserved J_i = SA_i + SB_i */
    for (int i = 0; i < N; ++i) {
        double Pl, Dl;
        branch_coeffs(branch, J_perp, D_z, Ssite[i], &Pl, &Dl);
        double bx = -Pl * (SA[3 * i + 0] + SB[3 * i + 0]);
        double by = -Pl * (SA[3 * i + 1] + SB[3 * i + 1]);
        double bz = -Pl * (SA[3 * i + 2] + SB[3 * i + 2]);
        rodrigues_inplace(&SA[3 * i], bx, by, bz, h);
        rodrigues_inplace(&SB[3 * i], bx, by, bz, h);
    }
    /* 4. F_comp(z, y, x; h/2) */
    for (int ax = 2; ax >= 0; --ax) {
        for (int x = 0; x < Nx; ++x) {
            int xm = (x == 0) ? (Nx - 1) : (x - 1);
            int xp = (x + 1 == Nx) ? 0 : (x + 1);
            for (int y = 0; y < Ny; ++y) {
                int ym = (y == 0) ? (Ny - 1) : (y - 1);
                int yp = (y + 1 == Ny) ? 0 : (y + 1);
                for (int z = 0; z < Nz; ++z) {
                    int zm = (z == 0) ? (Nz - 1) : (z - 1);
                    int zp = (z + 1 == Nz) ? 0 : (z + 1);
                    int i  = idx3(x, y, z, Ny, Nz);
                    int imx = idx3(xm, y, z, Ny, Nz), ipx = idx3(xp, y, z, Ny, Nz);
                    int imy = idx3(x, ym, z, Ny, Nz), ipy = idx3(x, yp, z, Ny, Nz);
                    int imz = idx3(x, y, zm, Ny, Nz), ipz = idx3(x, y, zp, Ny, Nz);
                    double wA = J_par * (Kx[i] * SA[3 * ipx + ax] + Kx[imx] * SA[3 * imx + ax]
                                       + Ky[i] * SA[3 * ipy + ax] + Ky[imy] * SA[3 * imy + ax]
                                       + Kz[i] * SA[3 * ipz + ax] + Kz[imz] * SA[3 * imz + ax]);
                    double wB = J_par * (Kx[i] * SB[3 * ipx + ax] + Kx[imx] * SB[3 * imx + ax]
                                       + Ky[i] * SB[3 * ipy + ax] + Ky[imy] * SB[3 * imy + ax]
                                       + Kz[i] * SB[3 * ipz + ax] + Kz[imz] * SB[3 * imz + ax]);
                    rot_axis_inplace(&SA[3 * i], wA, ax, h2);
                    rot_axis_inplace(&SB[3 * i], wB, ax, h2);
                }
            }
        }
    }
    /* 5. F_z(h/2) */
    if (D_z != 0.0) {
        for (int i = 0; i < N; ++i) {
            double Pl, Dl;
            branch_coeffs(branch, J_perp, D_z, Ssite[i], &Pl, &Dl);
            rot_axis_inplace(&SA[3 * i], Dl * SA[3 * i + 2], 2, h2);
            rot_axis_inplace(&SB[3 * i], Dl * SB[3 * i + 2], 2, h2);
        }
    }
}

static void bilayer_step_Y4(int Nx, int Ny, int Nz, double *SA, double *SB,
                            const double *Kx, const double *Ky, const double *Kz, const double *Ssite,
                            double J_par, double J_perp, double D_z, int branch, double h) {
    const double w1 = 1.3512071919596577718181151794854;
    const double w0 = -1.7024143839193155436362303589708;
    bilayer_step_S2(Nx, Ny, Nz, SA, SB, Kx, Ky, Kz, Ssite, J_par, J_perp, D_z, branch, w1 * h);
    bilayer_step_S2(Nx, Ny, Nz, SA, SB, Kx, Ky, Kz, Ssite, J_par, J_perp, D_z, branch, w0 * h);
    bilayer_step_S2(Nx, Ny, Nz, SA, SB, Kx, Ky, Kz, Ssite, J_par, J_perp, D_z, branch, w1 * h);
}

/* Exact continuous-time derivative dS_A/dt, dS_B/dt at site i for exact discrete Poynting flux */
static inline void bilayer_site_Sdot(int x, int y, int z, int Nx, int Ny, int Nz,
                                     const double *SA, const double *SB,
                                     const double *Kx, const double *Ky, const double *Kz, const double *Ssite,
                                     double J_par, double J_perp, double D_z, int branch,
                                     double dSA[3], double dSB[3]) {
    int xm = (x == 0) ? (Nx - 1) : (x - 1), xp = (x + 1 == Nx) ? 0 : (x + 1);
    int ym = (y == 0) ? (Ny - 1) : (y - 1), yp = (y + 1 == Ny) ? 0 : (y + 1);
    int zm = (z == 0) ? (Nz - 1) : (z - 1), zp = (z + 1 == Nz) ? 0 : (z + 1);
    int i   = idx3(x, y, z, Ny, Nz);
    int imx = idx3(xm, y, z, Ny, Nz), ipx = idx3(xp, y, z, Ny, Nz);
    int imy = idx3(x, ym, z, Ny, Nz), ipy = idx3(x, yp, z, Ny, Nz);
    int imz = idx3(x, y, zm, Ny, Nz), ipz = idx3(x, y, zp, Ny, Nz);
    double Pl, Dl;
    branch_coeffs(branch, J_perp, D_z, Ssite[i], &Pl, &Dl);
    double BA[3], BB[3];
    for (int a = 0; a < 3; ++a) {
        BA[a] = J_par * (Kx[i]*SA[3*ipx+a] + Kx[imx]*SA[3*imx+a]
                       + Ky[i]*SA[3*ipy+a] + Ky[imy]*SA[3*imy+a]
                       + Kz[i]*SA[3*ipz+a] + Kz[imz]*SA[3*imz+a])
              - Pl * SB[3*i+a];
        BB[a] = J_par * (Kx[i]*SB[3*ipx+a] + Kx[imx]*SB[3*imx+a]
                       + Ky[i]*SB[3*ipy+a] + Ky[imy]*SB[3*imy+a]
                       + Kz[i]*SB[3*ipz+a] + Kz[imz]*SB[3*imz+a])
              - Pl * SA[3*i+a];
    }
    BA[2] += Dl * SA[3*i+2];
    BB[2] += Dl * SB[3*i+2];
    const double *a = &SA[3*i], *b = &SB[3*i];
    dSA[0] = a[1]*BA[2] - a[2]*BA[1]; dSA[1] = a[2]*BA[0] - a[0]*BA[2]; dSA[2] = a[0]*BA[1] - a[1]*BA[0];
    dSB[0] = b[1]*BB[2] - b[2]*BB[1]; dSB[1] = b[2]*BB[0] - b[0]*BB[2]; dSB[2] = b[0]*BB[1] - b[1]*BB[0];
}

double check_bilayer_poynting_continuity(int L, const double *SA, const double *SB,
                                         const double *Kx, const double *Ky, const double *Kz, const double *Ssite,
                                         double J_par, double J_perp, double D_z, int branch) {
    /* Exact local energy continuity: dE_i/dt + sum_{j~i} J_{i->j} = 0 at every site i */
    int N = L * L * L;
    double *dSA = (double *)malloc(sizeof(double) * (size_t)(3 * N));
    double *dSB = (double *)malloc(sizeof(double) * (size_t)(3 * N));
    for (int x = 0; x < L; ++x)
        for (int y = 0; y < L; ++y)
            for (int z = 0; z < L; ++z) {
                int i = idx3(x, y, z, L, L);
                bilayer_site_Sdot(x, y, z, L, L, L, SA, SB, Kx, Ky, Kz, Ssite,
                                  J_par, J_perp, D_z, branch, &dSA[3*i], &dSB[3*i]);
            }
    double max_res = 0.0, max_scale = 1e-30;
    for (int x = 0; x < L; ++x) {
        int xm = (x == 0) ? (L - 1) : (x - 1), xp = (x + 1 == L) ? 0 : (x + 1);
        for (int y = 0; y < L; ++y) {
            int ym = (y == 0) ? (L - 1) : (y - 1), yp = (y + 1 == L) ? 0 : (y + 1);
            for (int z = 0; z < L; ++z) {
                int zm = (z == 0) ? (L - 1) : (z - 1), zp = (z + 1 == L) ? 0 : (z + 1);
                int i = idx3(x, y, z, L, L);
                int nbs[6] = {idx3(xp,y,z,L,L), idx3(xm,y,z,L,L), idx3(x,yp,z,L,L), idx3(x,ym,z,L,L), idx3(x,y,zp,L,L), idx3(x,y,zm,L,L)};
                double Kb[6] = {Kx[i], Kx[nbs[1]], Ky[i], Ky[nbs[3]], Kz[i], Kz[nbs[5]]};
                double Pl, Dl;
                branch_coeffs(branch, J_perp, D_z, Ssite[i], &Pl, &Dl);
                const double *a = &SA[3*i], *b = &SB[3*i], *da = &dSA[3*i], *db = &dSB[3*i];
                double dEi = Pl * ((a[0]*db[0] + a[1]*db[1] + a[2]*db[2]) + (da[0]*b[0] + da[1]*b[1] + da[2]*b[2]))
                           - Dl * (a[2]*da[2] + b[2]*db[2]);
                double divJ = 0.0;
                for (int d = 0; d < 6; ++d) {
                    int j = nbs[d];
                    const double *aj = &SA[3*j], *bj = &SB[3*j], *daj = &dSA[3*j], *dbj = &dSB[3*j];
                    double w = 0.5 * J_par * Kb[d];
                    dEi -= w * ((da[0]*aj[0]+da[1]*aj[1]+da[2]*aj[2]) + (a[0]*daj[0]+a[1]*daj[1]+a[2]*daj[2])
                              + (db[0]*bj[0]+db[1]*bj[1]+db[2]*bj[2]) + (b[0]*dbj[0]+b[1]*dbj[1]+b[2]*dbj[2]));
                    divJ += w * ((a[0]*daj[0]+a[1]*daj[1]+a[2]*daj[2]) - (da[0]*aj[0]+da[1]*aj[1]+da[2]*aj[2])
                               + (b[0]*dbj[0]+b[1]*dbj[1]+b[2]*dbj[2]) - (db[0]*bj[0]+db[1]*bj[1]+db[2]*bj[2]));
                }
                double r = fabs(dEi + divJ);
                double sc = fabs(dEi) + fabs(divJ);
                if (r > max_res) max_res = r;
                if (sc > max_scale) max_scale = sc;
            }
        }
    }
    free(dSA); free(dSB);
    return max_res / max_scale;
}

void run_spin_bilayer_fly(
    int Nx, int Ny, int Nz,
    const double *SA0, const double *SB0,
    const double *Kx, const double *Ky, const double *Kz, const double *Ssite,
    double J_par, double J_perp, double D_z, int branch, int order4,
    double t0, double dt, int n_steps,
    const int *planes, int y0,
    double *S_out, double *ST_out, double *SY_out,
    double *H0_out, double *He_out, double *Hdrift_out, double *norm_err_out,
    double *Px0_out, double *dPy_out,
    double *SA_end_out, double *SB_end_out
) {
    const int N = Nx * Ny * Nz;
    double *SA = (double *)malloc(sizeof(double) * (size_t)(3 * N));
    double *SB = (double *)malloc(sizeof(double) * (size_t)(3 * N));
    memcpy(SA, SA0, sizeof(double) * (size_t)(3 * N));
    memcpy(SB, SB0, sizeof(double) * (size_t)(3 * N));

    double *Dx = (double *)malloc(sizeof(double) * (size_t)(Nx * Nx));
    double *Dy = (double *)malloc(sizeof(double) * (size_t)(Ny * Ny));
    build_spec_D_mat(Nx, Dx);
    build_spec_D_mat(Ny, Dy);
    double Px0 = 0.0, Py0 = 0.0, Pxe = 0.0, Pye = 0.0;
    bilayer_lambert_mom_xy(Nx, Ny, Nz, Dx, Dy, SA, SB, &Px0, &Py0);

    double H0 = bilayer_energy(Nx, Ny, Nz, SA, SB, Kx, Ky, Kz, Ssite, J_par, J_perp, D_z, branch);
    double max_dH = 0.0, max_nerr = 0.0;
    double S[3] = {0.0, 0.0, 0.0}, ST[3] = {0.0, 0.0, 0.0}, SY[3] = {0.0, 0.0, 0.0};

    for (int step = 0; step < n_steps; ++step) {
        if (order4)
            bilayer_step_Y4(Nx, Ny, Nz, SA, SB, Kx, Ky, Kz, Ssite, J_par, J_perp, D_z, branch, dt);
        else
            bilayer_step_S2(Nx, Ny, Nz, SA, SB, Kx, Ky, Kz, Ssite, J_par, J_perp, D_z, branch, dt);

        double t_cur = t0 + (double)(step + 1) * dt;
        if (planes) {
            for (int p = 0; p < 3; ++p) {
                int x = planes[p];
                int xp = (x + 1 == Nx) ? 0 : (x + 1);
                double f_tot = 0.0, f_y = 0.0;
                for (int y = 0; y < Ny; ++y) {
                    int dy = y - y0;
                    if (dy > Ny / 2) dy -= Ny;
                    if (dy < -Ny / 2) dy += Ny;
                    for (int z = 0; z < Nz; ++z) {
                        int i = idx3(x, y, z, Ny, Nz), j = idx3(xp, y, z, Ny, Nz);
                        double dSAi[3], dSBi[3], dSAj[3], dSBj[3];
                        bilayer_site_Sdot(x, y, z, Nx, Ny, Nz, SA, SB, Kx, Ky, Kz, Ssite, J_par, J_perp, D_z, branch, dSAi, dSBi);
                        bilayer_site_Sdot(xp, y, z, Nx, Ny, Nz, SA, SB, Kx, Ky, Kz, Ssite, J_par, J_perp, D_z, branch, dSAj, dSBj);
                        const double *ai = &SA[3*i], *bi = &SB[3*i], *aj = &SA[3*j], *bj = &SB[3*j];
                        double jx = 0.5 * J_par * Kx[i] * (
                            (ai[0]*dSAj[0] + ai[1]*dSAj[1] + ai[2]*dSAj[2]) - (dSAi[0]*aj[0] + dSAi[1]*aj[1] + dSAi[2]*aj[2])
                          + (bi[0]*dSBj[0] + bi[1]*dSBj[1] + bi[2]*dSBj[2]) - (dSBi[0]*bj[0] + dSBi[1]*bj[1] + dSBi[2]*bj[2])
                        );
                        f_tot += jx;
                        f_y += jx * (double)dy;
                    }
                }
                S[p]  += f_tot * dt;
                ST[p] += f_tot * t_cur * dt;
                SY[p] += f_y * dt;
            }
        }
        if (((step + 1) % 50) == 0 || step + 1 == n_steps) {
            double Hc = bilayer_energy(Nx, Ny, Nz, SA, SB, Kx, Ky, Kz, Ssite, J_par, J_perp, D_z, branch);
            double dh = fabs(Hc - H0) / (fabs(H0) > 1e-30 ? fabs(H0) : 1.0);
            if (dh > max_dH) max_dH = dh;
        }
    }

    for (int i = 0; i < N; ++i) {
        double na = fabs(sqrt(SA[3*i]*SA[3*i] + SA[3*i+1]*SA[3*i+1] + SA[3*i+2]*SA[3*i+2]) - 1.0);
        double nb = fabs(sqrt(SB[3*i]*SB[3*i] + SB[3*i+1]*SB[3*i+1] + SB[3*i+2]*SB[3*i+2]) - 1.0);
        if (na > max_nerr) max_nerr = na;
        if (nb > max_nerr) max_nerr = nb;
    }
    double He = bilayer_energy(Nx, Ny, Nz, SA, SB, Kx, Ky, Kz, Ssite, J_par, J_perp, D_z, branch);
    bilayer_lambert_mom_xy(Nx, Ny, Nz, Dx, Dy, SA, SB, &Pxe, &Pye);

    if (S_out)  for (int p = 0; p < 3; ++p) S_out[p]  = S[p];
    if (ST_out) for (int p = 0; p < 3; ++p) ST_out[p] = ST[p];
    if (SY_out) for (int p = 0; p < 3; ++p) SY_out[p] = SY[p];
    if (H0_out) *H0_out = H0;
    if (He_out) *He_out = He;
    if (Hdrift_out) *Hdrift_out = max_dH;
    if (norm_err_out) *norm_err_out = max_nerr;
    if (Px0_out) *Px0_out = Px0;
    if (dPy_out) *dPy_out = Pye - Py0;
    if (SA_end_out) memcpy(SA_end_out, SA, sizeof(double) * (size_t)(3 * N));
    if (SB_end_out) memcpy(SB_end_out, SB, sizeof(double) * (size_t)(3 * N));

    free(Dx); free(Dy); free(SA); free(SB);
}

/* Exact linearized tangent of run_spin_bilayer_fly around Néel background SA=(0,0,+1), SB=(0,0,-1)
 * using identical Cartesian-component splitting on transverse fluctuations (ax,ay,bx,by)
 * and differentiating wrt eps in K_e = 1 + eps*dK_e! */
static void bilayer_lin_step_S2(
    int Nx, int Ny, int Nz,
    double *ax, double *ay, double *bx, double *by,
    double *dax, double *day, double *dbx, double *dby,
    const double *dKx, const double *dKy, const double *dKz, const double *dSs,
    double J_par, double J_perp, double D_z, int branch, double h
) {
    /* On flat background (s=1), linearizing rot_axis(S, B, ax, dt) around SA=(0,0,+1), SB=(0,0,-1):
     * - F_z(h/2): rotation around z by +h/2 * D_loc * (+1 for A, -1 for B)
     * - F_x(h/2): wA = J_par*sum(K_nb*ax_nb) -> tiny O(a), so d(ay) += +h2 * (+1) * wA?
     *   Check rot_axis(0): Sy' = Sy*c + Sz*s => at Sz=+1, ay' = ay + h2*wA; at Sz=-1, by' = by - h2*wB!
     * - F_y(h/2): rot_axis(1): Sx' = -Sz*s + Sx*c => at Sz=+1, ax' = ax - h2*wA; at Sz=-1, bx' = bx + h2*wB!
     * - F_ex_z(h/2): wA = J_par*sum(K_nb*(+1)) = J_par*d_i (O(1)!) -> exact rotation around z by +h2*wA (A), -h2*wB (B)!
     * - F_perp(h): J = (ax+bx, ay+by, 0), B = -Pl*J -> at Sz=+1: d(ax) = +h*Pl*(ay+by), d(ay) = -h*Pl*(ax+bx)!
     *   Wait: check exact Rodrigues for B = -Pl*(jx, jy, 0) on (0,0,+1):
     *   (0,0,+1) x (-Pl*jx, -Pl*jy, 0) = (+Pl*jy, -Pl*jx, 0)!
     *   And on (0,0,-1): (0,0,-1) x (-Pl*jx, -Pl*jy, 0) = (-Pl*jy, +Pl*jx, 0)!
     *   Check: (ax+bx) and (ay+by) are CONSTANT during F_perp(h)!! So it's a pure linear shear! */
    const int N = Nx * Ny * Nz;
    const double h2 = 0.5 * h;
    const double dP_ds = (branch == 0) ? J_perp : ((branch == 1) ? 0.0 : -J_perp);
    const double dD_ds = (branch == 0) ? 0.0 : ((branch == 1) ? D_z : 2.0 * D_z);

    /* Helper macro for rotating (x, y) by angle phi0 + eps*dphi */
    #define ROT_LIN(X, Y, dX, dY, phi0, dphi) do { \
        double _c = cos(phi0), _s = sin(phi0); \
        double _x = (X), _y = (Y), _dx = (dX), _dy = (dY); \
        (X)  =  _x * _c + _y * _s; \
        (Y)  = -_x * _s + _y * _c; \
        (dX) =  _dx * _c + _dy * _s + (-_x * _s + _y * _c) * (dphi); \
        (dY) = -_dx * _s + _dy * _c + (-_x * _c - _y * _s) * (dphi); \
    } while (0)

    /* 1. F_z(h/2) */
    if (D_z != 0.0) {
        for (int i = 0; i < N; ++i) {
            double phiA = h2 * D_z, dphiA = h2 * dD_ds * dSs[i];
            ROT_LIN(ax[i], ay[i], dax[i], day[i],  phiA,  dphiA);
            ROT_LIN(bx[i], by[i], dbx[i], dby[i], -phiA, -dphiA);
        }
    }
    /* 2a. F_x(h/2): ay += h2*wA, by -= h2*wB */
    for (int x = 0; x < Nx; ++x) {
        int xm = (x==0)?Nx-1:x-1, xp = (x+1==Nx)?0:x+1;
        for (int y = 0; y < Ny; ++y) {
            int ym = (y==0)?Ny-1:y-1, yp = (y+1==Ny)?0:y+1;
            for (int z = 0; z < Nz; ++z) {
                int zm = (z==0)?Nz-1:z-1, zp = (z+1==Nz)?0:z+1;
                int i=idx3(x,y,z,Ny,Nz), imx=idx3(xm,y,z,Ny,Nz), ipx=idx3(xp,y,z,Ny,Nz);
                int imy=idx3(x,ym,z,Ny,Nz), ipy=idx3(x,yp,z,Ny,Nz), imz=idx3(x,y,zm,Ny,Nz), ipz=idx3(x,y,zp,Ny,Nz);
                double wA = J_par*(ax[ipx]+ax[imx]+ax[ipy]+ax[imy]+ax[ipz]+ax[imz]);
                double wB = J_par*(bx[ipx]+bx[imx]+bx[ipy]+bx[imy]+bx[ipz]+bx[imz]);
                double dwA = J_par*(dax[ipx]+dax[imx]+dax[ipy]+dax[imy]+dax[ipz]+dax[imz]
                                  + dKx[i]*ax[ipx]+dKx[imx]*ax[imx]+dKy[i]*ax[ipy]+dKy[imy]*ax[imy]+dKz[i]*ax[ipz]+dKz[imz]*ax[imz]);
                double dwB = J_par*(dbx[ipx]+dbx[imx]+dbx[ipy]+dbx[imy]+dbx[ipz]+dbx[imz]
                                  + dKx[i]*bx[ipx]+dKx[imx]*bx[imx]+dKy[i]*bx[ipy]+dKy[imy]*bx[imy]+dKz[i]*bx[ipz]+dKz[imz]*bx[imz]);
                ay[i] += h2 * wA; day[i] += h2 * dwA;
                by[i] -= h2 * wB; dby[i] -= h2 * dwB;
            }
        }
    }
    /* 2b. F_y(h/2): ax -= h2*wA, bx += h2*wB */
    for (int x = 0; x < Nx; ++x) {
        int xm = (x==0)?Nx-1:x-1, xp = (x+1==Nx)?0:x+1;
        for (int y = 0; y < Ny; ++y) {
            int ym = (y==0)?Ny-1:y-1, yp = (y+1==Ny)?0:y+1;
            for (int z = 0; z < Nz; ++z) {
                int zm = (z==0)?Nz-1:z-1, zp = (z+1==Nz)?0:z+1;
                int i=idx3(x,y,z,Ny,Nz), imx=idx3(xm,y,z,Ny,Nz), ipx=idx3(xp,y,z,Ny,Nz);
                int imy=idx3(x,ym,z,Ny,Nz), ipy=idx3(x,yp,z,Ny,Nz), imz=idx3(x,y,zm,Ny,Nz), ipz=idx3(x,y,zp,Ny,Nz);
                double wA = J_par*(ay[ipx]+ay[imx]+ay[ipy]+ay[imy]+ay[ipz]+ay[imz]);
                double wB = J_par*(by[ipx]+by[imx]+by[ipy]+by[imy]+by[ipz]+by[imz]);
                double dwA = J_par*(day[ipx]+day[imx]+day[ipy]+day[imy]+day[ipz]+day[imz]
                                  + dKx[i]*ay[ipx]+dKx[imx]*ay[imx]+dKy[i]*ay[ipy]+dKy[imy]*ay[imy]+dKz[i]*ay[ipz]+dKz[imz]*ay[imz]);
                double dwB = J_par*(dby[ipx]+dby[imx]+dby[ipy]+dby[imy]+dby[ipz]+dby[imz]
                                  + dKx[i]*by[ipx]+dKx[imx]*by[imx]+dKy[i]*by[ipy]+dKy[imy]*by[imy]+dKz[i]*by[ipz]+dKz[imz]*by[imz]);
                ax[i] -= h2 * wA; dax[i] -= h2 * dwA;
                bx[i] += h2 * wB; dbx[i] += h2 * dwB;
            }
        }
    }
    /* 2c. F_ex_z(h/2): wA = +6*J_par*(1 + dSs), wB = -6*J_par*(1 + dSs) */
    for (int i = 0; i < N; ++i) {
        double phi = h2 * 6.0 * J_par, dphi = h2 * 6.0 * J_par * dSs[i];
        ROT_LIN(ax[i], ay[i], dax[i], day[i],  phi,  dphi);
        ROT_LIN(bx[i], by[i], dbx[i], dby[i], -phi, -dphi);
    }
    /* 3. F_perp(h) */
    for (int i = 0; i < N; ++i) {
        double jx = ax[i] + bx[i], jy = ay[i] + by[i];
        double djx = dax[i] + dbx[i], djy = day[i] + dby[i];
        double dPl = dP_ds * dSs[i];
        double sx = h * (J_perp * jy), sy = h * (J_perp * jx);
        double dsx = h * (J_perp * djy + dPl * jy), dsy = h * (J_perp * djx + dPl * jx);
        ax[i] += sx;  ay[i] -= sy;  dax[i] += dsx; day[i] -= dsy;
        bx[i] -= sx;  by[i] += sy;  dbx[i] -= dsx; dby[i] += dsy;
    }
    /* 4c. F_ex_z(h/2) */
    for (int i = 0; i < N; ++i) {
        double phi = h2 * 6.0 * J_par, dphi = h2 * 6.0 * J_par * dSs[i];
        ROT_LIN(ax[i], ay[i], dax[i], day[i],  phi,  dphi);
        ROT_LIN(bx[i], by[i], dbx[i], dby[i], -phi, -dphi);
    }
    /* 4b. F_y(h/2) */
    for (int x = 0; x < Nx; ++x) {
        int xm = (x==0)?Nx-1:x-1, xp = (x+1==Nx)?0:x+1;
        for (int y = 0; y < Ny; ++y) {
            int ym = (y==0)?Ny-1:y-1, yp = (y+1==Ny)?0:y+1;
            for (int z = 0; z < Nz; ++z) {
                int zm = (z==0)?Nz-1:z-1, zp = (z+1==Nz)?0:z+1;
                int i=idx3(x,y,z,Ny,Nz), imx=idx3(xm,y,z,Ny,Nz), ipx=idx3(xp,y,z,Ny,Nz);
                int imy=idx3(x,ym,z,Ny,Nz), ipy=idx3(x,yp,z,Ny,Nz), imz=idx3(x,y,zm,Ny,Nz), ipz=idx3(x,y,zp,Ny,Nz);
                double wA = J_par*(ay[ipx]+ay[imx]+ay[ipy]+ay[imy]+ay[ipz]+ay[imz]);
                double wB = J_par*(by[ipx]+by[imx]+by[ipy]+by[imy]+by[ipz]+by[imz]);
                double dwA = J_par*(day[ipx]+day[imx]+day[ipy]+day[imy]+day[ipz]+day[imz]
                                  + dKx[i]*ay[ipx]+dKx[imx]*ay[imx]+dKy[i]*ay[ipy]+dKy[imy]*ay[imy]+dKz[i]*ay[ipz]+dKz[imz]*ay[imz]);
                double dwB = J_par*(dby[ipx]+dby[imx]+dby[ipy]+dby[imy]+dby[ipz]+dby[imz]
                                  + dKx[i]*by[ipx]+dKx[imx]*by[imx]+dKy[i]*by[ipy]+dKy[imy]*by[imy]+dKz[i]*by[ipz]+dKz[imz]*by[imz]);
                ax[i] -= h2 * wA; dax[i] -= h2 * dwA;
                bx[i] += h2 * wB; dbx[i] += h2 * dwB;
            }
        }
    }
    /* 4a. F_x(h/2) */
    for (int x = 0; x < Nx; ++x) {
        int xm = (x==0)?Nx-1:x-1, xp = (x+1==Nx)?0:x+1;
        for (int y = 0; y < Ny; ++y) {
            int ym = (y==0)?Ny-1:y-1, yp = (y+1==Ny)?0:y+1;
            for (int z = 0; z < Nz; ++z) {
                int zm = (z==0)?Nz-1:z-1, zp = (z+1==Nz)?0:z+1;
                int i=idx3(x,y,z,Ny,Nz), imx=idx3(xm,y,z,Ny,Nz), ipx=idx3(xp,y,z,Ny,Nz);
                int imy=idx3(x,ym,z,Ny,Nz), ipy=idx3(x,yp,z,Ny,Nz), imz=idx3(x,y,zm,Ny,Nz), ipz=idx3(x,y,zp,Ny,Nz);
                double wA = J_par*(ax[ipx]+ax[imx]+ax[ipy]+ax[imy]+ax[ipz]+ax[imz]);
                double wB = J_par*(bx[ipx]+bx[imx]+bx[ipy]+bx[imy]+bx[ipz]+bx[imz]);
                double dwA = J_par*(dax[ipx]+dax[imx]+dax[ipy]+dax[imy]+dax[ipz]+dax[imz]
                                  + dKx[i]*ax[ipx]+dKx[imx]*ax[imx]+dKy[i]*ax[ipy]+dKy[imy]*ax[imy]+dKz[i]*ax[ipz]+dKz[imz]*ax[imz]);
                double dwB = J_par*(dbx[ipx]+dbx[imx]+dbx[ipy]+dbx[imy]+dbx[ipz]+dbx[imz]
                                  + dKx[i]*bx[ipx]+dKx[imx]*bx[imx]+dKy[i]*bx[ipy]+dKy[imy]*bx[imy]+dKz[i]*bx[ipz]+dKz[imz]*bx[imz]);
                ay[i] += h2 * wA; day[i] += h2 * dwA;
                by[i] -= h2 * wB; dby[i] -= h2 * dwB;
            }
        }
    }
    /* 5. F_z(h/2) */
    if (D_z != 0.0) {
        for (int i = 0; i < N; ++i) {
            double phiA = h2 * D_z, dphiA = h2 * dD_ds * dSs[i];
            ROT_LIN(ax[i], ay[i], dax[i], day[i],  phiA,  dphiA);
            ROT_LIN(bx[i], by[i], dbx[i], dby[i], -phiA, -dphiA);
        }
    }
    #undef ROT_LIN
}

void run_spin_bilayer_tangent(
    int Nx, int Ny, int Nz,
    const double *ax0, const double *ay0, const double *bx0, const double *by0,
    const double *dKx, const double *dKy, const double *dKz, const double *dSs,
    double J_par, double J_perp, double D_z, int branch, int order4,
    double dt, int n_steps,
    double *Px0_out, double *dPy_out
) {
    const int N = Nx * Ny * Nz;
    double *ax = (double *)malloc(sizeof(double) * (size_t)N);
    double *ay = (double *)malloc(sizeof(double) * (size_t)N);
    double *bx = (double *)malloc(sizeof(double) * (size_t)N);
    double *by = (double *)malloc(sizeof(double) * (size_t)N);
    double *dax = (double *)calloc((size_t)N, sizeof(double));
    double *day = (double *)calloc((size_t)N, sizeof(double));
    double *dbx = (double *)calloc((size_t)N, sizeof(double));
    double *dby = (double *)calloc((size_t)N, sizeof(double));
    memcpy(ax, ax0, sizeof(double) * (size_t)N);
    memcpy(ay, ay0, sizeof(double) * (size_t)N);
    memcpy(bx, bx0, sizeof(double) * (size_t)N);
    memcpy(by, by0, sizeof(double) * (size_t)N);

    double *Dx = (double *)malloc(sizeof(double) * (size_t)(Nx * Nx));
    double *Dy = (double *)malloc(sizeof(double) * (size_t)(Ny * Ny));
    double *tmp = (double *)malloc(sizeof(double) * (size_t)N);
    build_spec_D_mat(Nx, Dx);
    build_spec_D_mat(Ny, Dy);
    double Px0 = 0.0;
    apply_D_axis0(Nx, Ny, Nz, Dx, ay, tmp);
    for (int i = 0; i < N; ++i) Px0 += ax[i] * tmp[i];
    apply_D_axis0(Nx, Ny, Nz, Dx, bx, tmp);
    for (int i = 0; i < N; ++i) Px0 += by[i] * tmp[i];

    const double w1 = 1.3512071919596577718181151794854;
    const double w0 = -1.7024143839193155436362303589708;
    for (int step = 0; step < n_steps; ++step) {
        if (order4) {
            bilayer_lin_step_S2(Nx, Ny, Nz, ax, ay, bx, by, dax, day, dbx, dby, dKx, dKy, dKz, dSs, J_par, J_perp, D_z, branch, w1 * dt);
            bilayer_lin_step_S2(Nx, Ny, Nz, ax, ay, bx, by, dax, day, dbx, dby, dKx, dKy, dKz, dSs, J_par, J_perp, D_z, branch, w0 * dt);
            bilayer_lin_step_S2(Nx, Ny, Nz, ax, ay, bx, by, dax, day, dbx, dby, dKx, dKy, dKz, dSs, J_par, J_perp, D_z, branch, w1 * dt);
        } else {
            bilayer_lin_step_S2(Nx, Ny, Nz, ax, ay, bx, by, dax, day, dbx, dby, dKx, dKy, dKz, dSs, J_par, J_perp, D_z, branch, dt);
        }
    }
    /* First-order linearized Lambert momentum delta P_y = <dax, Dy ay> + <ax, Dy day> + <dby, Dy bx> + <by, Dy dbx> */
    double dPy = 0.0;
    apply_D_axis1(Nx, Ny, Nz, Dy, ay, tmp);  for (int i = 0; i < N; ++i) dPy += dax[i] * tmp[i];
    apply_D_axis1(Nx, Ny, Nz, Dy, day, tmp); for (int i = 0; i < N; ++i) dPy += ax[i] * tmp[i];
    apply_D_axis1(Nx, Ny, Nz, Dy, bx, tmp);  for (int i = 0; i < N; ++i) dPy += dby[i] * tmp[i];
    apply_D_axis1(Nx, Ny, Nz, Dy, dbx, tmp); for (int i = 0; i < N; ++i) dPy += by[i] * tmp[i];
    *Px0_out = Px0;
    *dPy_out = dPy;
    free(ax); free(ay); free(bx); free(by);
    free(dax); free(day); free(dbx); free(dby);
    free(Dx); free(Dy); free(tmp);
}

/* ============================================================================
 * 5. Pillar I (Independent): Single Staggered 3D Cubic Spin(3) Antiferromagnet
 *    H = sum_<ij> J_c * s_{ij} * (1 + S_i . S_j) + (D_c/2) sum_i (1 - S_{iz}^2)
 *    ZERO bilayer, ZERO separate dimer parameter!
 * ============================================================================ */
static double cubic_afm_energy(int Nx, int Ny, int Nz, const double *S,
                               const double *Kx, const double *Ky, const double *Kz,
                               double J_c, double D_c) {
    double E = 0.0;
    for (int x = 0; x < Nx; ++x) {
        int xp = (x + 1 == Nx) ? 0 : (x + 1);
        for (int y = 0; y < Ny; ++y) {
            int yp = (y + 1 == Ny) ? 0 : (y + 1);
            for (int z = 0; z < Nz; ++z) {
                int zp = (z + 1 == Nz) ? 0 : (z + 1);
                int i = idx3(x, y, z, Ny, Nz);
                int ix = idx3(xp, y, z, Ny, Nz), iy = idx3(x, yp, z, Ny, Nz), iz = idx3(x, y, zp, Ny, Nz);
                const double *s = &S[3*i], *sx = &S[3*ix], *sy = &S[3*iy], *sz = &S[3*iz];
                double ux=s[0]+sx[0], uy=s[1]+sx[1], uz=s[2]+sx[2];
                E += 0.5 * J_c * Kx[i] * (ux*ux + uy*uy + uz*uz);
                ux=s[0]+sy[0]; uy=s[1]+sy[1]; uz=s[2]+sy[2];
                E += 0.5 * J_c * Ky[i] * (ux*ux + uy*uy + uz*uz);
                ux=s[0]+sz[0]; uy=s[1]+sz[1]; uz=s[2]+sz[2];
                E += 0.5 * J_c * Kz[i] * (ux*ux + uy*uy + uz*uz);
                E += 0.5 * D_c * (s[0]*s[0] + s[1]*s[1]);
            }
        }
    }
    return E;
}

static void cubic_afm_step_S2(int Nx, int Ny, int Nz, double *S,
                              const double *Kx, const double *Ky, const double *Kz,
                              double J_c, double D_c, double h) {
    const int N = Nx * Ny * Nz;
    const double h2 = 0.5 * h;
    if (D_c != 0.0) {
        for (int i = 0; i < N; ++i) rot_axis_inplace(&S[3*i], D_c * S[3*i+2], 2, h2);
    }
    for (int ax = 0; ax < 3; ++ax) {
        double dt_a = (ax == 2) ? h : h2;
        for (int x = 0; x < Nx; ++x) {
            int xm = (x==0)?Nx-1:x-1, xp = (x+1==Nx)?0:x+1;
            for (int y = 0; y < Ny; ++y) {
                int ym = (y==0)?Ny-1:y-1, yp = (y+1==Ny)?0:y+1;
                for (int z = 0; z < Nz; ++z) {
                    int zm = (z==0)?Nz-1:z-1, zp = (z+1==Nz)?0:z+1;
                    int i=idx3(x,y,z,Ny,Nz), imx=idx3(xm,y,z,Ny,Nz), ipx=idx3(xp,y,z,Ny,Nz);
                    int imy=idx3(x,ym,z,Ny,Nz), ipy=idx3(x,yp,z,Ny,Nz), imz=idx3(x,y,zm,Ny,Nz), ipz=idx3(x,y,zp,Ny,Nz);
                    /* Antiferromagnetic exchange: B_i = -J_c * sum K_{ij} S_j */
                    double w = -J_c * (Kx[i]*S[3*ipx+ax] + Kx[imx]*S[3*imx+ax]
                                     + Ky[i]*S[3*ipy+ax] + Ky[imy]*S[3*imy+ax]
                                     + Kz[i]*S[3*ipz+ax] + Kz[imz]*S[3*imz+ax]);
                    rot_axis_inplace(&S[3*i], w, ax, dt_a);
                }
            }
        }
    }
    for (int ax = 1; ax >= 0; --ax) {
        for (int x = 0; x < Nx; ++x) {
            int xm = (x==0)?Nx-1:x-1, xp = (x+1==Nx)?0:x+1;
            for (int y = 0; y < Ny; ++y) {
                int ym = (y==0)?Ny-1:y-1, yp = (y+1==Ny)?0:y+1;
                for (int z = 0; z < Nz; ++z) {
                    int zm = (z==0)?Nz-1:z-1, zp = (z+1==Nz)?0:z+1;
                    int i=idx3(x,y,z,Ny,Nz), imx=idx3(xm,y,z,Ny,Nz), ipx=idx3(xp,y,z,Ny,Nz);
                    int imy=idx3(x,ym,z,Ny,Nz), ipy=idx3(x,yp,z,Ny,Nz), imz=idx3(x,y,zm,Ny,Nz), ipz=idx3(x,y,zp,Ny,Nz);
                    double w = -J_c * (Kx[i]*S[3*ipx+ax] + Kx[imx]*S[3*imx+ax]
                                     + Ky[i]*S[3*ipy+ax] + Ky[imy]*S[3*imy+ax]
                                     + Kz[i]*S[3*ipz+ax] + Kz[imz]*S[3*imz+ax]);
                    rot_axis_inplace(&S[3*i], w, ax, h2);
                }
            }
        }
    }
    if (D_c != 0.0) {
        for (int i = 0; i < N; ++i) rot_axis_inplace(&S[3*i], D_c * S[3*i+2], 2, h2);
    }
}

static inline void cubic_site_Sdot(int x, int y, int z, int Nx, int Ny, int Nz, const double *S,
                                   const double *Kx, const double *Ky, const double *Kz,
                                   double J_c, double D_c, double dS[3]) {
    int xm=(x==0)?Nx-1:x-1, xp=(x+1==Nx)?0:x+1;
    int ym=(y==0)?Ny-1:y-1, yp=(y+1==Ny)?0:y+1;
    int zm=(z==0)?Nz-1:z-1, zp=(z+1==Nz)?0:z+1;
    int i=idx3(x,y,z,Ny,Nz), imx=idx3(xm,y,z,Ny,Nz), ipx=idx3(xp,y,z,Ny,Nz);
    int imy=idx3(x,ym,z,Ny,Nz), ipy=idx3(x,yp,z,Ny,Nz), imz=idx3(x,y,zm,Ny,Nz), ipz=idx3(x,y,zp,Ny,Nz);
    double B[3];
    for (int a = 0; a < 3; ++a)
        B[a] = -J_c * (Kx[i]*S[3*ipx+a] + Kx[imx]*S[3*imx+a]
                     + Ky[i]*S[3*ipy+a] + Ky[imy]*S[3*imy+a]
                     + Kz[i]*S[3*ipz+a] + Kz[imz]*S[3*imz+a]);
    B[2] += D_c * S[3*i+2];
    const double *s = &S[3*i];
    dS[0] = s[1]*B[2] - s[2]*B[1];
    dS[1] = s[2]*B[0] - s[0]*B[2];
    dS[2] = s[0]*B[1] - s[1]*B[0];
}

/* Staggered Lambert momentum on single cubic AFM (even sites use north chart, odd sites use south chart;
 * uses stride-2 same-sublattice spectral derivative so opposite-sublattice parity stays decoupled!) */
static void cubic_afm_mom_xy(int Nx, int Ny, int Nz, const double *Dx2, const double *Dy2,
                             const double *S, double *Px_out, double *Py_out) {
    /* On even/odd checkerboard, x+2 and y+2 stay on the SAME sublattice!
     * Dx2 has size (Nx/2)x(Nx/2) with physical spacing dx = 2 (so D_phys = 0.5 * D_unit). */
    const int Hx = Nx / 2, Hy = Ny / 2;
    double px = 0.0, py = 0.0;
    double *u = (double *)malloc(sizeof(double) * (size_t)(Nx * Ny * Nz));
    double *v = (double *)malloc(sizeof(double) * (size_t)(Nx * Ny * Nz));
    for (int x = 0; x < Nx; ++x)
        for (int y = 0; y < Ny; ++y)
            for (int z = 0; z < Nz; ++z) {
                int i = idx3(x, y, z, Ny, Nz);
                if (((x + y + z) & 1) == 0) {
                    double p = 1.0 + S[3*i+2];
                    double f = sqrt(2.0 / (p > 1e-14 ? p : 1e-14));
                    u[i] = f * S[3*i+0]; v[i] = f * S[3*i+1];
                } else {
                    double p = 1.0 - S[3*i+2];
                    double f = sqrt(2.0 / (p > 1e-14 ? p : 1e-14));
                    u[i] = f * S[3*i+1]; v[i] = f * S[3*i+0];
                }
            }
    if (Dx2 && Px_out) {
        for (int y = 0; y < Ny; ++y)
            for (int z = 0; z < Nz; ++z)
                for (int par = 0; par < 2; ++par)
                    for (int a = 0; a < Hx; ++a) {
                        int xa = 2 * a + par;
                        double acc = 0.0;
                        for (int b = 0; b < Hx; ++b)
                            acc += Dx2[a * Hx + b] * v[idx3(2*b + par, y, z, Ny, Nz)];
                        px += 0.5 * u[idx3(xa, y, z, Ny, Nz)] * acc;
                    }
        *Px_out = px;
    }
    if (Dy2 && Py_out) {
        for (int x = 0; x < Nx; ++x)
            for (int z = 0; z < Nz; ++z)
                for (int par = 0; par < 2; ++par)
                    for (int a = 0; a < Hy; ++a) {
                        int ya = 2 * a + par;
                        double acc = 0.0;
                        for (int b = 0; b < Hy; ++b)
                            acc += Dy2[a * Hy + b] * v[idx3(x, 2*b + par, z, Ny, Nz)];
                        py += 0.5 * u[idx3(x, ya, z, Ny, Nz)] * acc;
                    }
        *Py_out = py;
    }
    free(u); free(v);
}

void run_spin_cubic_afm_fly(
    int Nx, int Ny, int Nz, const double *S0,
    const double *Kx, const double *Ky, const double *Kz,
    double J_c, double D_c, int order4, double t0, double dt, int n_steps,
    const int *planes, int y0,
    double *S_out, double *ST_out, double *SY_out,
    double *H0_out, double *He_out, double *Hdrift_out, double *norm_err_out,
    double *Px0_out, double *dPy_out, double *S_end_out
) {
    const int N = Nx * Ny * Nz;
    double *S = (double *)malloc(sizeof(double) * (size_t)(3 * N));
    memcpy(S, S0, sizeof(double) * (size_t)(3 * N));
    double *Dx2 = (double *)malloc(sizeof(double) * (size_t)((Nx/2)*(Nx/2)));
    double *Dy2 = (double *)malloc(sizeof(double) * (size_t)((Ny/2)*(Ny/2)));
    build_spec_D_mat(Nx / 2, Dx2);
    build_spec_D_mat(Ny / 2, Dy2);
    double Px0 = 0.0, Py0 = 0.0, Pxe = 0.0, Pye = 0.0;
    cubic_afm_mom_xy(Nx, Ny, Nz, Dx2, Dy2, S, &Px0, &Py0);
    double H0 = cubic_afm_energy(Nx, Ny, Nz, S, Kx, Ky, Kz, J_c, D_c);
    double max_dH = 0.0, max_nerr = 0.0;
    double Fl[3] = {0,0,0}, FT[3] = {0,0,0}, FY[3] = {0,0,0};
    const double w1 = 1.3512071919596577718181151794854;
    const double w0 = -1.7024143839193155436362303589708;

    for (int step = 0; step < n_steps; ++step) {
        if (order4) {
            cubic_afm_step_S2(Nx, Ny, Nz, S, Kx, Ky, Kz, J_c, D_c, w1 * dt);
            cubic_afm_step_S2(Nx, Ny, Nz, S, Kx, Ky, Kz, J_c, D_c, w0 * dt);
            cubic_afm_step_S2(Nx, Ny, Nz, S, Kx, Ky, Kz, J_c, D_c, w1 * dt);
        } else {
            cubic_afm_step_S2(Nx, Ny, Nz, S, Kx, Ky, Kz, J_c, D_c, dt);
        }
        double t_cur = t0 + (double)(step + 1) * dt;
        if (planes) {
            for (int p = 0; p < 3; ++p) {
                int x = planes[p], xp = (x + 1 == Nx) ? 0 : (x + 1);
                double ft = 0.0, fy = 0.0;
                for (int y = 0; y < Ny; ++y) {
                    int dy = y - y0;
                    if (dy > Ny / 2) dy -= Ny;
                    if (dy < -Ny / 2) dy += Ny;
                    for (int z = 0; z < Nz; ++z) {
                        int i = idx3(x, y, z, Ny, Nz), j = idx3(xp, y, z, Ny, Nz);
                        double dSi[3], dSj[3];
                        cubic_site_Sdot(x, y, z, Nx, Ny, Nz, S, Kx, Ky, Kz, J_c, D_c, dSi);
                        cubic_site_Sdot(xp, y, z, Nx, Ny, Nz, S, Kx, Ky, Kz, J_c, D_c, dSj);
                        const double *si = &S[3*i], *sj = &S[3*j];
                        /* Antiferromagnetic bond energy +J_c*Kx*(1 + Si.Sj) => flux has MINUS sign! */
                        double jx = -0.5 * J_c * Kx[i] * (
                            (si[0]*dSj[0] + si[1]*dSj[1] + si[2]*dSj[2]) - (dSi[0]*sj[0] + dSi[1]*sj[1] + dSi[2]*sj[2])
                        );
                        ft += jx; fy += jx * (double)dy;
                    }
                }
                Fl[p] += ft * dt; FT[p] += ft * t_cur * dt; FY[p] += fy * dt;
            }
        }
        if (((step + 1) % 50) == 0 || step + 1 == n_steps) {
            double Hc = cubic_afm_energy(Nx, Ny, Nz, S, Kx, Ky, Kz, J_c, D_c);
            double dh = fabs(Hc - H0) / (fabs(H0) > 1e-30 ? fabs(H0) : 1.0);
            if (dh > max_dH) max_dH = dh;
        }
    }
    for (int i = 0; i < N; ++i) {
        double ne = fabs(sqrt(S[3*i]*S[3*i] + S[3*i+1]*S[3*i+1] + S[3*i+2]*S[3*i+2]) - 1.0);
        if (ne > max_nerr) max_nerr = ne;
    }
    double He = cubic_afm_energy(Nx, Ny, Nz, S, Kx, Ky, Kz, J_c, D_c);
    cubic_afm_mom_xy(Nx, Ny, Nz, Dx2, Dy2, S, &Pxe, &Pye);
    if (S_out)  for (int p = 0; p < 3; ++p) S_out[p]  = Fl[p];
    if (ST_out) for (int p = 0; p < 3; ++p) ST_out[p] = FT[p];
    if (SY_out) for (int p = 0; p < 3; ++p) SY_out[p] = FY[p];
    if (H0_out) *H0_out = H0;
    if (He_out) *He_out = He;
    if (Hdrift_out) *Hdrift_out = max_dH;
    if (norm_err_out) *norm_err_out = max_nerr;
    if (Px0_out) *Px0_out = Px0;
    if (dPy_out) *dPy_out = Pye - Py0;
    if (S_end_out) memcpy(S_end_out, S, sizeof(double) * (size_t)(3 * N));
    free(Dx2); free(Dy2); free(S);
}

/* Exact linearized tangent of single staggered cubic AFM */
void run_spin_cubic_afm_tangent(
    int Nx, int Ny, int Nz, const double *sx0, const double *sy0,
    const double *dKx, const double *dKy, const double *dKz, const double *dSs,
    double J_c, double D_c, int order4, double dt, int n_steps,
    double *Px0_out, double *dPy_out
) {
    const int N = Nx * Ny * Nz;
    double *sx = (double *)malloc(sizeof(double) * (size_t)N);
    double *sy = (double *)malloc(sizeof(double) * (size_t)N);
    double *dsx = (double *)calloc((size_t)N, sizeof(double));
    double *dsy = (double *)calloc((size_t)N, sizeof(double));
    memcpy(sx, sx0, sizeof(double) * (size_t)N);
    memcpy(sy, sy0, sizeof(double) * (size_t)N);
    int *sgn = (int *)malloc(sizeof(int) * (size_t)N);
    for (int x = 0; x < Nx; ++x)
        for (int y = 0; y < Ny; ++y)
            for (int z = 0; z < Nz; ++z)
                sgn[idx3(x,y,z,Ny,Nz)] = (((x+y+z) & 1) == 0) ? 1 : -1;

    double *Dx2 = (double *)malloc(sizeof(double) * (size_t)((Nx/2)*(Nx/2)));
    double *Dy2 = (double *)malloc(sizeof(double) * (size_t)((Ny/2)*(Ny/2)));
    build_spec_D_mat(Nx / 2, Dx2);
    build_spec_D_mat(Ny / 2, Dy2);
    const int Hx = Nx / 2, Hy = Ny / 2;
    double Px0 = 0.0;
    for (int y = 0; y < Ny; ++y)
        for (int z = 0; z < Nz; ++z)
            for (int par = 0; par < 2; ++par)
                for (int a = 0; a < Hx; ++a) {
                    int ia = idx3(2*a+par, y, z, Ny, Nz);
                    double acc = 0.0;
                    for (int b = 0; b < Hx; ++b) {
                        int ib = idx3(2*b+par, y, z, Ny, Nz);
                        acc += Dx2[a*Hx+b] * (sgn[ib] > 0 ? sy[ib] : sx[ib]);
                    }
                    Px0 += 0.5 * (sgn[ia] > 0 ? sx[ia] : sy[ia]) * acc;
                }

    const double w1 = 1.3512071919596577718181151794854;
    const double w0 = -1.7024143839193155436362303589708;
    int nsub = order4 ? 3 : 1;
    double ws[3] = {w1, w0, w1};

    for (int step = 0; step < n_steps; ++step) {
        for (int ss = 0; ss < nsub; ++ss) {
            double h = order4 ? (ws[ss] * dt) : dt;
            double h2 = 0.5 * h;
            if (D_c != 0.0) {
                for (int i = 0; i < N; ++i) {
                    double phi = h2 * D_c * (double)sgn[i];
                    double c = cos(phi), s = sin(phi);
                    double x0 = sx[i], y0 = sy[i], dx0 = dsx[i], dy0 = dsy[i];
                    sx[i] = x0*c + y0*s; sy[i] = -x0*s + y0*c;
                    dsx[i] = dx0*c + dy0*s; dsy[i] = -dx0*s + dy0*c;
                }
            }
            /* F_x(h2): w = -J_c*sum K*sx_nb, sy += h2*sgn*w */
            for (int x = 0; x < Nx; ++x) {
                int xm=(x==0)?Nx-1:x-1, xp=(x+1==Nx)?0:x+1;
                for (int y = 0; y < Ny; ++y) {
                    int ym=(y==0)?Ny-1:y-1, yp=(y+1==Ny)?0:y+1;
                    for (int z = 0; z < Nz; ++z) {
                        int zm=(z==0)?Nz-1:z-1, zp=(z+1==Nz)?0:z+1;
                        int i=idx3(x,y,z,Ny,Nz), imx=idx3(xm,y,z,Ny,Nz), ipx=idx3(xp,y,z,Ny,Nz);
                        int imy=idx3(x,ym,z,Ny,Nz), ipy=idx3(x,yp,z,Ny,Nz), imz=idx3(x,y,zm,Ny,Nz), ipz=idx3(x,y,zp,Ny,Nz);
                        double sg = (double)sgn[i];
                        double w = -J_c*(sx[ipx]+sx[imx]+sx[ipy]+sx[imy]+sx[ipz]+sx[imz]);
                        double dw = -J_c*(dsx[ipx]+dsx[imx]+dsx[ipy]+dsx[imy]+dsx[ipz]+dsx[imz]
                                        + dKx[i]*sx[ipx]+dKx[imx]*sx[imx]+dKy[i]*sx[ipy]+dKy[imy]*sx[imy]+dKz[i]*sx[ipz]+dKz[imz]*sx[imz]);
                        sy[i] += h2 * sg * w; dsy[i] += h2 * sg * dw;
                    }
                }
            }
            /* F_y(h2): w = -J_c*sum K*sy_nb, sx -= h2*sgn*w */
            for (int x = 0; x < Nx; ++x) {
                int xm=(x==0)?Nx-1:x-1, xp=(x+1==Nx)?0:x+1;
                for (int y = 0; y < Ny; ++y) {
                    int ym=(y==0)?Ny-1:y-1, yp=(y+1==Ny)?0:y+1;
                    for (int z = 0; z < Nz; ++z) {
                        int zm=(z==0)?Nz-1:z-1, zp=(z+1==Nz)?0:z+1;
                        int i=idx3(x,y,z,Ny,Nz), imx=idx3(xm,y,z,Ny,Nz), ipx=idx3(xp,y,z,Ny,Nz);
                        int imy=idx3(x,ym,z,Ny,Nz), ipy=idx3(x,yp,z,Ny,Nz), imz=idx3(x,y,zm,Ny,Nz), ipz=idx3(x,y,zp,Ny,Nz);
                        double sg = (double)sgn[i];
                        double w = -J_c*(sy[ipx]+sy[imx]+sy[ipy]+sy[imy]+sy[ipz]+sy[imz]);
                        double dw = -J_c*(dsy[ipx]+dsy[imx]+dsy[ipy]+dsy[imy]+dsy[ipz]+dsy[imz]
                                        + dKx[i]*sy[ipx]+dKx[imx]*sy[imx]+dKy[i]*sy[ipy]+dKy[imy]*sy[imy]+dKz[i]*sy[ipz]+dKz[imz]*sy[imz]);
                        sx[i] -= h2 * sg * w; dsx[i] -= h2 * sg * dw;
                    }
                }
            }
            /* F_z(h): neighbor Sz = -sgn[i], so w = -J_c * (-sgn[i]) * 6*(1+dSs) = +6*J_c*sgn[i]*(1+dSs) */
            for (int i = 0; i < N; ++i) {
                double phi = h * 6.0 * J_c * (double)sgn[i];
                double dphi = phi * dSs[i];
                double c = cos(phi), s = sin(phi);
                double x0 = sx[i], y0 = sy[i], dx0 = dsx[i], dy0 = dsy[i];
                sx[i] = x0*c + y0*s; sy[i] = -x0*s + y0*c;
                dsx[i] = dx0*c + dy0*s + (-x0*s + y0*c)*dphi;
                dsy[i] = -dx0*s + dy0*c + (-x0*c - y0*s)*dphi;
            }
            /* F_y(h2) */
            for (int x = 0; x < Nx; ++x) {
                int xm=(x==0)?Nx-1:x-1, xp=(x+1==Nx)?0:x+1;
                for (int y = 0; y < Ny; ++y) {
                    int ym=(y==0)?Ny-1:y-1, yp=(y+1==Ny)?0:y+1;
                    for (int z = 0; z < Nz; ++z) {
                        int zm=(z==0)?Nz-1:z-1, zp=(z+1==Nz)?0:z+1;
                        int i=idx3(x,y,z,Ny,Nz), imx=idx3(xm,y,z,Ny,Nz), ipx=idx3(xp,y,z,Ny,Nz);
                        int imy=idx3(x,ym,z,Ny,Nz), ipy=idx3(x,yp,z,Ny,Nz), imz=idx3(x,y,zm,Ny,Nz), ipz=idx3(x,y,zp,Ny,Nz);
                        double sg = (double)sgn[i];
                        double w = -J_c*(sy[ipx]+sy[imx]+sy[ipy]+sy[imy]+sy[ipz]+sy[imz]);
                        double dw = -J_c*(dsy[ipx]+dsy[imx]+dsy[ipy]+dsy[imy]+dsy[ipz]+dsy[imz]
                                        + dKx[i]*sy[ipx]+dKx[imx]*sy[imx]+dKy[i]*sy[ipy]+dKy[imy]*sy[imy]+dKz[i]*sy[ipz]+dKz[imz]*sy[imz]);
                        sx[i] -= h2 * sg * w; dsx[i] -= h2 * sg * dw;
                    }
                }
            }
            /* F_x(h2) */
            for (int x = 0; x < Nx; ++x) {
                int xm=(x==0)?Nx-1:x-1, xp=(x+1==Nx)?0:x+1;
                for (int y = 0; y < Ny; ++y) {
                    int ym=(y==0)?Ny-1:y-1, yp=(y+1==Ny)?0:y+1;
                    for (int z = 0; z < Nz; ++z) {
                        int zm=(z==0)?Nz-1:z-1, zp=(z+1==Nz)?0:z+1;
                        int i=idx3(x,y,z,Ny,Nz), imx=idx3(xm,y,z,Ny,Nz), ipx=idx3(xp,y,z,Ny,Nz);
                        int imy=idx3(x,ym,z,Ny,Nz), ipy=idx3(x,yp,z,Ny,Nz), imz=idx3(x,y,zm,Ny,Nz), ipz=idx3(x,y,zp,Ny,Nz);
                        double sg = (double)sgn[i];
                        double w = -J_c*(sx[ipx]+sx[imx]+sx[ipy]+sx[imy]+sx[ipz]+sx[imz]);
                        double dw = -J_c*(dsx[ipx]+dsx[imx]+dsx[ipy]+dsx[imy]+dsx[ipz]+dsx[imz]
                                        + dKx[i]*sx[ipx]+dKx[imx]*sx[imx]+dKy[i]*sx[ipy]+dKy[imy]*sx[imy]+dKz[i]*sx[ipz]+dKz[imz]*sx[imz]);
                        sy[i] += h2 * sg * w; dsy[i] += h2 * sg * dw;
                    }
                }
            }
            if (D_c != 0.0) {
                for (int i = 0; i < N; ++i) {
                    double phi = h2 * D_c * (double)sgn[i];
                    double c = cos(phi), s = sin(phi);
                    double x0 = sx[i], y0 = sy[i], dx0 = dsx[i], dy0 = dsy[i];
                    sx[i] = x0*c + y0*s; sy[i] = -x0*s + y0*c;
                    dsx[i] = dx0*c + dy0*s; dsy[i] = -dx0*s + dy0*c;
                }
            }
        }
    }

    double dPy = 0.0;
    for (int x = 0; x < Nx; ++x)
        for (int z = 0; z < Nz; ++z)
            for (int par = 0; par < 2; ++par)
                for (int a = 0; a < Hy; ++a) {
                    int ia = idx3(x, 2*a+par, z, Ny, Nz);
                    double acc_v = 0.0, acc_dv = 0.0;
                    for (int b = 0; b < Hy; ++b) {
                        int ib = idx3(x, 2*b+par, z, Ny, Nz);
                        double w = Dy2[a*Hy+b];
                        acc_v  += w * (sgn[ib] > 0 ? sy[ib] : sx[ib]);
                        acc_dv += w * (sgn[ib] > 0 ? dsy[ib] : dsx[ib]);
                    }
                    double ua = (sgn[ia] > 0 ? sx[ia] : sy[ia]);
                    double dua = (sgn[ia] > 0 ? dsx[ia] : dsy[ia]);
                    dPy += 0.5 * (dua * acc_v + ua * acc_dv);
                }
    *Px0_out = Px0;
    *dPy_out = dPy;
    free(sx); free(sy); free(dsx); free(dsy); free(sgn); free(Dx2); free(Dy2);
}

/* ============================================================================
 * 6. Pillar IIc (H6): 4-Arm Conformal Graph Rescaling Harmonic Propagator
 *    H = 0.5 sum M_kin[i] p_i^2 + 0.5 sum (Wx (dqx)^2 + Wy (dqy)^2 + Wz (dqz)^2) + 0.5 sum V_site[i] q_i^2
 * ============================================================================ */
void run_scalar_4arm_fly(
    int Nx, int Ny, int Nz,
    const double *q0, const double *p0,
    const double *Mkin, const double *Wx, const double *Wy, const double *Wz, const double *Vsite,
    double t0, double dt, int n_steps,
    const int *planes, int y0,
    double *S_out, double *ST_out, double *SY_out,
    double *H0_out, double *He_out, double *Px0_out, double *dPy_out
) {
    const int N = Nx * Ny * Nz;
    double *q = (double *)malloc(sizeof(double) * (size_t)N);
    double *p = (double *)malloc(sizeof(double) * (size_t)N);
    double *f = (double *)malloc(sizeof(double) * (size_t)N);
    memcpy(q, q0, sizeof(double) * (size_t)N);
    memcpy(p, p0, sizeof(double) * (size_t)N);

    double *Dx = (double *)malloc(sizeof(double) * (size_t)(Nx * Nx));
    double *Dy = (double *)malloc(sizeof(double) * (size_t)(Ny * Ny));
    double *tmp = (double *)malloc(sizeof(double) * (size_t)N);
    build_spec_D_mat(Nx, Dx);
    build_spec_D_mat(Ny, Dy);
    double Px0 = 0.0, Py0 = 0.0, Pye = 0.0;
    apply_D_axis0(Nx, Ny, Nz, Dx, q, tmp); for (int i = 0; i < N; ++i) Px0 -= p[i] * tmp[i];
    apply_D_axis1(Nx, Ny, Nz, Dy, q, tmp); for (int i = 0; i < N; ++i) Py0 -= p[i] * tmp[i];

    #define COMPUTE_F_AND_E(H_VAR) do { \
        double _H = 0.0; \
        for (int x = 0; x < Nx; ++x) { \
            int xm=(x==0)?Nx-1:x-1, xp=(x+1==Nx)?0:x+1; \
            for (int y = 0; y < Ny; ++y) { \
                int ym=(y==0)?Ny-1:y-1, yp=(y+1==Ny)?0:y+1; \
                for (int z = 0; z < Nz; ++z) { \
                    int zm=(z==0)?Nz-1:z-1, zp=(z+1==Nz)?0:z+1; \
                    int i=idx3(x,y,z,Ny,Nz), imx=idx3(xm,y,z,Ny,Nz), ipx=idx3(xp,y,z,Ny,Nz); \
                    int imy=idx3(x,ym,z,Ny,Nz), ipy=idx3(x,yp,z,Ny,Nz), imz=idx3(x,y,zm,Ny,Nz), ipz=idx3(x,y,zp,Ny,Nz); \
                    double qi = q[i]; \
                    double dxp = q[ipx]-qi, dyp = q[ipy]-qi, dzp = q[ipz]-qi; \
                    f[i] = Wx[i]*dxp - Wx[imx]*(qi-q[imx]) + Wy[i]*dyp - Wy[imy]*(qi-q[imy]) + Wz[i]*dzp - Wz[imz]*(qi-q[imz]) - Vsite[i]*qi; \
                    _H += 0.5*(Mkin[i]*p[i]*p[i] + Wx[i]*dxp*dxp + Wy[i]*dyp*dyp + Wz[i]*dzp*dzp + Vsite[i]*qi*qi); \
                } \
            } \
        } \
        (H_VAR) = _H; \
    } while (0)

    double H0 = 0.0, He = 0.0;
    COMPUTE_F_AND_E(H0);
    double S[3] = {0,0,0}, ST[3] = {0,0,0}, SY[3] = {0,0,0};
    for (int step = 0; step < n_steps; ++step) {
        for (int i = 0; i < N; ++i) p[i] += 0.5 * dt * f[i];
        for (int i = 0; i < N; ++i) q[i] += dt * Mkin[i] * p[i];
        COMPUTE_F_AND_E(He);
        for (int i = 0; i < N; ++i) p[i] += 0.5 * dt * f[i];
        double t_cur = t0 + (double)(step + 1) * dt;
        if (planes) {
            for (int pp = 0; pp < 3; ++pp) {
                int x = planes[pp], xp = (x+1==Nx)?0:x+1;
                double ft = 0.0, fy = 0.0;
                for (int y = 0; y < Ny; ++y) {
                    int dy = y - y0;
                    if (dy > Ny/2) dy -= Ny;
                    if (dy < -Ny/2) dy += Ny;
                    for (int z = 0; z < Nz; ++z) {
                        int i = idx3(x,y,z,Ny,Nz), j = idx3(xp,y,z,Ny,Nz);
                        double jx = -0.5 * Wx[i] * (q[j] - q[i]) * (Mkin[i]*p[i] + Mkin[j]*p[j]);
                        ft += jx; fy += jx * (double)dy;
                    }
                }
                S[pp] += ft * dt; ST[pp] += ft * t_cur * dt; SY[pp] += fy * dt;
            }
        }
    }
    COMPUTE_F_AND_E(He);
    apply_D_axis1(Nx, Ny, Nz, Dy, q, tmp); for (int i = 0; i < N; ++i) Pye -= p[i] * tmp[i];
    for (int pp = 0; pp < 3; ++pp) { S_out[pp] = S[pp]; ST_out[pp] = ST[pp]; SY_out[pp] = SY[pp]; }
    *H0_out = H0; *He_out = He; *Px0_out = Px0; *dPy_out = Pye - Py0;
    #undef COMPUTE_F_AND_E
    free(q); free(p); free(f); free(Dx); free(Dy); free(tmp);
}

/* ============================================================================
 * 7. Pillar I (H5) & G5: Unpinned Active Spin(3) Living 3D XY + Bessel CLR
 *    Complete exact g_e = (1/K_eq)*[J_par*(2 - SA_i.SA_j - SB_i.SB_j)
 *                                 + (1/6)*sum_{a=i,j}(P*f'(s_a)*G_a + D'(s_a)*A_a)]
 * ============================================================================ */
static void bilayer_accum_g_and_E(
    int L, const double *K3, double K_eq, const double *SA, const double *SB,
    double J_par, double J_perp, double D_z, int branch,
    double *g3_acc, double *E_out
) {
    const int N = L * L * L;
    double *Ssite = (double *)malloc(sizeof(double) * (size_t)N);
    double *csite = (double *)malloc(sizeof(double) * (size_t)N);
    const double invK = 1.0 / K_eq;
    double E = 0.0;

    for (int x = 0; x < L; ++x) {
        int xm=(x==0)?L-1:x-1;
        for (int y = 0; y < L; ++y) {
            int ym=(y==0)?L-1:y-1;
            for (int z = 0; z < L; ++z) {
                int zm=(z==0)?L-1:z-1;
                int i=idx3(x,y,z,L,L), imx=idx3(xm,y,z,L,L), imy=idx3(x,ym,z,L,L), imz=idx3(x,y,zm,L,L);
                double s = (K3[i] + K3[imx] + K3[N+i] + K3[N+imy] + K3[2*N+i] + K3[2*N+imz]) * (invK / 6.0);
                Ssite[i] = s;
                const double *a = &SA[3*i], *b = &SB[3*i];
                double sx = a[0]+b[0], sy = a[1]+b[1], sz = a[2]+b[2];
                double G_i = 0.5 * (sx*sx + sy*sy + sz*sz);
                double A_i = 0.5 * ((a[0]*a[0] + a[1]*a[1]) + (b[0]*b[0] + b[1]*b[1]));
                double Pl, Dl, dPl_ds, dDl_ds;
                if (branch == 0) {
                    Pl = J_perp * s; Dl = D_z; dPl_ds = J_perp; dDl_ds = 0.0;
                } else if (branch == 1) {
                    Pl = J_perp; Dl = D_z * s; dPl_ds = 0.0; dDl_ds = D_z;
                } else {
                    Pl = J_perp / s; Dl = D_z * s * s; dPl_ds = -J_perp / (s * s); dDl_ds = 2.0 * D_z * s;
                }
                E += Pl * G_i + Dl * A_i;
                csite[i] = (dPl_ds * G_i + dDl_ds * A_i) * (invK / 6.0);
            }
        }
    }
    for (int x = 0; x < L; ++x) {
        int xp=(x+1==L)?0:x+1;
        for (int y = 0; y < L; ++y) {
            int yp=(y+1==L)?0:y+1;
            for (int z = 0; z < L; ++z) {
                int zp=(z+1==L)?0:z+1;
                int i=idx3(x,y,z,L,L);
                int nbs[3] = {idx3(xp,y,z,L,L), idx3(x,yp,z,L,L), idx3(x,y,zp,L,L)};
                const double *a = &SA[3*i], *b = &SB[3*i];
                for (int d = 0; d < 3; ++d) {
                    int j = nbs[d];
                    const double *aj = &SA[3*j], *bj = &SB[3*j];
                    double dAx=a[0]-aj[0], dAy=a[1]-aj[1], dAz=a[2]-aj[2];
                    double dBx=b[0]-bj[0], dBy=b[1]-bj[1], dBz=b[2]-bj[2];
                    double e_bond = 0.5 * J_par * (dAx*dAx+dAy*dAy+dAz*dAz + dBx*dBx+dBy*dBy+dBz*dBz);
                    E += (K3[d*N + i] * invK) * e_bond;
                    if (g3_acc) g3_acc[d*N + i] += e_bond * invK + csite[i] + csite[j];
                }
            }
        }
    }
    if (E_out) *E_out = E;
    free(Ssite); free(csite);
}

static inline double wrap_pi_s(double x) {
    while (x > M_PI) x -= 2.0 * M_PI;
    while (x < -M_PI) x += 2.0 * M_PI;
    return x;
}

static inline double slice_step_s(double th, double H, double phi, double u1, double u2) {
    if (H < 1e-12) return (2.0 * u2 - 1.0) * M_PI;
    double d0 = wrap_pi_s(th - phi);
    double cmin = cos(d0) + log(u1) / H;
    double dmax = (cmin <= -1.0) ? M_PI : acos(cmin < 1.0 ? cmin : 1.0);
    return wrap_pi_s(phi + (2.0 * u2 - 1.0) * dmax);
}

static void xy_sweep_uniform_s(int L, double *th, double *ct, double *st, double t_val, int n_or,
                               uint32_t k0, uint32_t k1, uint32_t sw) {
    for (int p = 0; p < 2; ++p)
        for (int x = 0; x < L; ++x) {
            int xp=(x+1==L)?0:x+1, xm=(x==0)?L-1:x-1;
            for (int y = 0; y < L; ++y) {
                int yp=(y+1==L)?0:y+1, ym=(y==0)?L-1:y-1;
                for (int z = 0; z < L; ++z) {
                    if (((x+y+z)&1) != p) continue;
                    int zp=(z+1==L)?0:z+1, zm=(z==0)?L-1:z-1;
                    int s = idx3(x,y,z,L,L);
                    double hx = t_val * (ct[idx3(xp,y,z,L,L)]+ct[idx3(xm,y,z,L,L)]+ct[idx3(x,yp,z,L,L)]+ct[idx3(x,ym,z,L,L)]+ct[idx3(x,y,zp,L,L)]+ct[idx3(x,y,zm,L,L)]);
                    double hy = t_val * (st[idx3(xp,y,z,L,L)]+st[idx3(xm,y,z,L,L)]+st[idx3(x,yp,z,L,L)]+st[idx3(x,ym,z,L,L)]+st[idx3(x,y,zp,L,L)]+st[idx3(x,y,zm,L,L)]);
                    u4_t r = philox4x32_10((uint32_t)s, sw, (uint32_t)p, 0u, k0, k1);
                    double nt = slice_step_s(th[s], hypot(hx, hy), atan2(hy, hx), u01(r.v[0]), u01(r.v[1]));
                    th[s] = nt; ct[s] = cos(nt); st[s] = sin(nt);
                }
            }
        }
    for (int ro = 0; ro < n_or; ++ro)
        for (int p = 0; p < 2; ++p)
            for (int x = 0; x < L; ++x) {
                int xp=(x+1==L)?0:x+1, xm=(x==0)?L-1:x-1;
                for (int y = 0; y < L; ++y) {
                    int yp=(y+1==L)?0:y+1, ym=(y==0)?L-1:y-1;
                    for (int z = 0; z < L; ++z) {
                        if (((x+y+z)&1) != p) continue;
                        int zp=(z+1==L)?0:z+1, zm=(z==0)?L-1:z-1;
                        int s = idx3(x,y,z,L,L);
                        double hx = ct[idx3(xp,y,z,L,L)]+ct[idx3(xm,y,z,L,L)]+ct[idx3(x,yp,z,L,L)]+ct[idx3(x,ym,z,L,L)]+ct[idx3(x,y,zp,L,L)]+ct[idx3(x,y,zm,L,L)];
                        double hy = st[idx3(xp,y,z,L,L)]+st[idx3(xm,y,z,L,L)]+st[idx3(x,yp,z,L,L)]+st[idx3(x,ym,z,L,L)]+st[idx3(x,y,zp,L,L)]+st[idx3(x,y,zm,L,L)];
                        if (hx*hx + hy*hy > 1e-24) {
                            double nt = wrap_pi_s(2.0 * atan2(hy, hx) - th[s]);
                            th[s] = nt; ct[s] = cos(nt); st[s] = sin(nt);
                        }
                    }
                }
            }
}

static void xy_sweep_coupled_s(int L, double *th0, double *c0, double *s0,
                               double *th1, double *c1, double *s1,
                               double K_eq, const double *K3, double beta, int n_or,
                               uint32_t k0, uint32_t k1, uint32_t sw) {
    const int N = L * L * L;
    const double t0 = beta * K_eq;
    for (int p = 0; p < 2; ++p)
        for (int x = 0; x < L; ++x) {
            int xp=(x+1==L)?0:x+1, xm=(x==0)?L-1:x-1;
            for (int y = 0; y < L; ++y) {
                int yp=(y+1==L)?0:y+1, ym=(y==0)?L-1:y-1;
                for (int z = 0; z < L; ++z) {
                    if (((x+y+z)&1) != p) continue;
                    int zp=(z+1==L)?0:z+1, zm=(z==0)?L-1:z-1;
                    int i=idx3(x,y,z,L,L), imx=idx3(xm,y,z,L,L), ipx=idx3(xp,y,z,L,L);
                    int imy=idx3(x,ym,z,L,L), ipy=idx3(x,yp,z,L,L), imz=idx3(x,y,zm,L,L), ipz=idx3(x,y,zp,L,L);
                    u4_t r = philox4x32_10((uint32_t)i, sw, (uint32_t)p, 1u, k0, k1);
                    double u1 = u01(r.v[0]), u2 = u01(r.v[1]);
                    double hx0 = t0*(c0[ipx]+c0[imx]+c0[ipy]+c0[imy]+c0[ipz]+c0[imz]);
                    double hy0 = t0*(s0[ipx]+s0[imx]+s0[ipy]+s0[imy]+s0[ipz]+s0[imz]);
                    double nt0 = slice_step_s(th0[i], hypot(hx0, hy0), atan2(hy0, hx0), u1, u2);
                    th0[i] = nt0; c0[i] = cos(nt0); s0[i] = sin(nt0);
                    double kxp=beta*K3[i], kxm=beta*K3[imx], kyp=beta*K3[N+i], kym=beta*K3[N+imy], kzp=beta*K3[2*N+i], kzm=beta*K3[2*N+imz];
                    double hx1 = kxp*c1[ipx]+kxm*c1[imx]+kyp*c1[ipy]+kym*c1[imy]+kzp*c1[ipz]+kzm*c1[imz];
                    double hy1 = kxp*s1[ipx]+kxm*s1[imx]+kyp*s1[ipy]+kym*s1[imy]+kzp*s1[ipz]+kzm*s1[imz];
                    double nt1 = slice_step_s(th1[i], hypot(hx1, hy1), atan2(hy1, hx1), u1, u2);
                    th1[i] = nt1; c1[i] = cos(nt1); s1[i] = sin(nt1);
                }
            }
        }
    for (int ro = 0; ro < n_or; ++ro)
        for (int p = 0; p < 2; ++p)
            for (int x = 0; x < L; ++x) {
                int xp=(x+1==L)?0:x+1, xm=(x==0)?L-1:x-1;
                for (int y = 0; y < L; ++y) {
                    int yp=(y+1==L)?0:y+1, ym=(y==0)?L-1:y-1;
                    for (int z = 0; z < L; ++z) {
                        if (((x+y+z)&1) != p) continue;
                        int zp=(z+1==L)?0:z+1, zm=(z==0)?L-1:z-1;
                        int i=idx3(x,y,z,L,L), imx=idx3(xm,y,z,L,L), ipx=idx3(xp,y,z,L,L);
                        int imy=idx3(x,ym,z,L,L), ipy=idx3(x,yp,z,L,L), imz=idx3(x,y,zm,L,L), ipz=idx3(x,y,zp,L,L);
                        double hx0 = c0[ipx]+c0[imx]+c0[ipy]+c0[imy]+c0[ipz]+c0[imz];
                        double hy0 = s0[ipx]+s0[imx]+s0[ipy]+s0[imy]+s0[ipz]+s0[imz];
                        if (hx0*hx0 + hy0*hy0 > 1e-24) {
                            double nt0 = wrap_pi_s(2.0 * atan2(hy0, hx0) - th0[i]);
                            th0[i] = nt0; c0[i] = cos(nt0); s0[i] = sin(nt0);
                        }
                        double kxp=K3[i], kxm=K3[imx], kyp=K3[N+i], kym=K3[N+imy], kzp=K3[2*N+i], kzm=K3[2*N+imz];
                        double hx1 = kxp*c1[ipx]+kxm*c1[imx]+kyp*c1[ipy]+kym*c1[imy]+kzp*c1[ipz]+kzm*c1[imz];
                        double hy1 = kxp*s1[ipx]+kxm*s1[imx]+kyp*s1[ipy]+kym*s1[imy]+kzp*s1[ipz]+kzm*s1[imz];
                        if (hx1*hx1 + hy1*hy1 > 1e-24) {
                            double nt1 = wrap_pi_s(2.0 * atan2(hy1, hx1) - th1[i]);
                            th1[i] = nt1; c1[i] = cos(nt1); s1[i] = sin(nt1);
                        }
                    }
                }
            }
}

void run_spin_active_living_3d(
    int L, double beta, double K_eq, double c_inf,
    const double *SA0, const double *SB0,
    double J_par, double J_perp, double D_z, int branch, int fb_on,
    double dt_mat, int n_mat, int n_therm0, int n_eq, int n_prod,
    int n_sw, int n_or, double eta_dt, uint32_t k0, uint32_t k1,
    double *dK_total_mean_out, double *Kg_mean_out, double *E_mean_out,
    double *euler_err_max_out, double *jump_err_max_out, double *min_K_out,
    double *norm_err_out, double *K_prod_mean_out
) {
    const int N = L * L * L;
    const int M3 = 3 * N;
    double *th0 = (double *)malloc(sizeof(double) * (size_t)N);
    double *c0 = (double *)malloc(sizeof(double) * (size_t)N);
    double *s0 = (double *)malloc(sizeof(double) * (size_t)N);
    double *th1 = (double *)malloc(sizeof(double) * (size_t)N);
    double *c1 = (double *)malloc(sizeof(double) * (size_t)N);
    double *s1 = (double *)malloc(sizeof(double) * (size_t)N);
    double *K3 = (double *)malloc(sizeof(double) * (size_t)M3);
    double *Kx = (double *)malloc(sizeof(double) * (size_t)N);
    double *Ky = (double *)malloc(sizeof(double) * (size_t)N);
    double *Kz = (double *)malloc(sizeof(double) * (size_t)N);
    double *Ss = (double *)malloc(sizeof(double) * (size_t)N);
    double *g3 = (double *)malloc(sizeof(double) * (size_t)M3);
    double *g_inst = (double *)malloc(sizeof(double) * (size_t)M3);
    double *dE = (double *)malloc(sizeof(double) * (size_t)M3);
    double *SA = (double *)malloc(sizeof(double) * (size_t)(3 * N));
    double *SB = (double *)malloc(sizeof(double) * (size_t)(3 * N));
    double *K_acc = (double *)calloc((size_t)M3, sizeof(double));
    double *K_p = (double *)malloc(sizeof(double) * (size_t)M3);
    double *K_m = (double *)malloc(sizeof(double) * (size_t)M3);
    memcpy(SA, SA0, sizeof(double) * (size_t)(3 * N));
    memcpy(SB, SB0, sizeof(double) * (size_t)(3 * N));

    for (int i = 0; i < N; ++i) {
        u4_t r = philox4x32_10((uint32_t)i, 0u, 0u, 0xB071u, k0, k1);
        double a = (2.0 * u01(r.v[0]) - 1.0) * 0.25;
        th0[i] = th1[i] = a; c0[i] = c1[i] = cos(a); s0[i] = s1[i] = sin(a);
    }
    for (int e = 0; e < M3; ++e) K3[e] = K_eq;
    uint32_t sw = 1u;
    double t_val = beta * K_eq;
    for (int s = 0; s < n_therm0; ++s) xy_sweep_uniform_s(L, th0, c0, s0, t_val, n_or, k0, k1, sw++);
    memcpy(th1, th0, sizeof(double) * (size_t)N);
    memcpy(c1, c0, sizeof(double) * (size_t)N);
    memcpy(s1, s0, sizeof(double) * (size_t)N);

    double min_K = K_eq, max_eul = 0.0, max_jmp = 0.0, max_nerr = 0.0;
    double sum_dK_tot = 0.0, sum_Kg = 0.0, sum_E = 0.0;
    const double invK = 1.0 / K_eq;
    const double inv_sw = 1.0 / (double)n_sw;
    int n_tot = n_eq + n_prod;

    for (int ep = 0; ep < n_tot; ++ep) {
        for (int i = 0; i < N; ++i) { Kx[i] = K3[i]*invK; Ky[i] = K3[N+i]*invK; Kz[i] = K3[2*N+i]*invK; }
        for (int x = 0; x < L; ++x) {
            int xm=(x==0)?L-1:x-1;
            for (int y = 0; y < L; ++y) {
                int ym=(y==0)?L-1:y-1;
                for (int z = 0; z < L; ++z) {
                    int zm=(z==0)?L-1:z-1;
                    int i=idx3(x,y,z,L,L), imx=idx3(xm,y,z,L,L), imy=idx3(x,ym,z,L,L), imz=idx3(x,y,zm,L,L);
                    Ss[i] = (Kx[i]+Kx[imx]+Ky[i]+Ky[imy]+Kz[i]+Kz[imz]) / 6.0;
                }
            }
        }
        memset(g3, 0, sizeof(double) * (size_t)M3);
        double E_ep = 0.0;
        for (int m = 0; m < n_mat; ++m) {
            bilayer_step_S2(L, L, L, SA, SB, Kx, Ky, Kz, Ss, J_par, J_perp, D_z, branch, dt_mat);
            double Em = 0.0;
            bilayer_accum_g_and_E(L, K3, K_eq, SA, SB, J_par, J_perp, D_z, branch, g3, &Em);
            E_ep += Em;
        }
        E_ep /= (double)n_mat;
        for (int e = 0; e < M3; ++e) g3[e] /= (double)n_mat;

        memset(g_inst, 0, sizeof(double) * (size_t)M3);
        double E_before = 0.0;
        bilayer_accum_g_and_E(L, K3, K_eq, SA, SB, J_par, J_perp, D_z, branch, g_inst, &E_before);
        if (ep == 0 || ep == n_tot - 1) {
            double Kg_i = 0.0;
            for (int e = 0; e < M3; ++e) Kg_i += K3[e] * g_inst[e];
            const double eps = 1e-6;
            for (int e = 0; e < M3; ++e) { K_p[e] = K3[e]*(1.0+eps); K_m[e] = K3[e]*(1.0-eps); }
            double Ep_fd = 0.0, Em_fd = 0.0;
            bilayer_accum_g_and_E(L, K_p, K_eq, SA, SB, J_par, J_perp, D_z, branch, NULL, &Ep_fd);
            bilayer_accum_g_and_E(L, K_m, K_eq, SA, SB, J_par, J_perp, D_z, branch, NULL, &Em_fd);
            double fd = (Ep_fd - Em_fd) / (2.0 * eps);
            double eerr = fabs(Kg_i - fd) / (fabs(E_before) > 1e-30 ? fabs(E_before) : 1.0);
            if (eerr > max_eul) max_eul = eerr;
        }

        /* Coupled CRN 3D XY sweeps matching CB-006 */
        memset(dE, 0, sizeof(double) * (size_t)M3);
        for (int si = 0; si < n_sw; ++si) {
            xy_sweep_coupled_s(L, th0, c0, s0, th1, c1, s1, K_eq, K3, beta, n_or, k0, k1, sw++);
            for (int x = 0; x < L; ++x) {
                int xp=(x+1==L)?0:x+1;
                for (int y = 0; y < L; ++y) {
                    int yp=(y+1==L)?0:y+1;
                    for (int z = 0; z < L; ++z) {
                        int zp=(z+1==L)?0:z+1;
                        int i=idx3(x,y,z,L,L), ix=idx3(xp,y,z,L,L), iy=idx3(x,yp,z,L,L), iz=idx3(x,y,zp,L,L);
                        dE[i]       += (c1[ix]*c1[i]+s1[ix]*s1[i]) - (c0[ix]*c0[i]+s0[ix]*s0[i]);
                        dE[N+i]     += (c1[iy]*c1[i]+s1[iy]*s1[i]) - (c0[iy]*c0[i]+s0[iy]*s0[i]);
                        dE[2*N+i]   += (c1[iz]*c1[i]+s1[iz]*s1[i]) - (c0[iz]*c0[i]+s0[iz]*s0[i]);
                    }
                }
            }
        }
        double lin_work = 0.0;
        for (int e = 0; e < M3; ++e) {
            double c_used = c_inf + dE[e] * inv_sw - (fb_on ? g3[e] : 0.0);
            double ke = K3[e];
            double dk = eta_dt * (c_used * bessel_R0(ke) - ke / 3.0);
            double knew = ke + dk;
            if (knew < 0.05) { dk = 0.05 - ke; knew = 0.05; }
            lin_work += g_inst[e] * dk;
            K3[e] = knew;
            if (knew < min_K) min_K = knew;
        }
        double E_after = 0.0;
        bilayer_accum_g_and_E(L, K3, K_eq, SA, SB, J_par, J_perp, D_z, branch, NULL, &E_after);
        double jerr = fabs((E_after - E_before) - lin_work) / (fabs(E_before) > 1e-30 ? fabs(E_before) : 1.0);
        if (jerr > max_jmp) max_jmp = jerr;

        if (ep >= n_eq) {
            double dK_tot = 0.0, Kg_ep = 0.0;
            for (int e = 0; e < M3; ++e) {
                dK_tot += (K_eq - K3[e]);
                Kg_ep += K3[e] * g3[e];
                K_acc[e] += K3[e];
            }
            sum_dK_tot += dK_tot;
            sum_Kg += Kg_ep;
            sum_E += E_ep;
        }
    }

    for (int i = 0; i < N; ++i) {
        double na = fabs(sqrt(SA[3*i]*SA[3*i]+SA[3*i+1]*SA[3*i+1]+SA[3*i+2]*SA[3*i+2]) - 1.0);
        double nb = fabs(sqrt(SB[3*i]*SB[3*i]+SB[3*i+1]*SB[3*i+1]+SB[3*i+2]*SB[3*i+2]) - 1.0);
        if (na > max_nerr) max_nerr = na;
        if (nb > max_nerr) max_nerr = nb;
    }
    *dK_total_mean_out = sum_dK_tot / (double)n_prod;
    *Kg_mean_out = sum_Kg / (double)n_prod;
    *E_mean_out = sum_E / (double)n_prod;
    *euler_err_max_out = max_eul;
    *jump_err_max_out = max_jmp;
    *min_K_out = min_K;
    *norm_err_out = max_nerr;
    if (K_prod_mean_out) {
        for (int e = 0; e < M3; ++e) K_prod_mean_out[e] = K_acc[e] / (double)n_prod;
    }
    free(th0); free(c0); free(s0); free(th1); free(c1); free(s1);
    free(K3); free(Kx); free(Ky); free(Kz); free(Ss); free(g3); free(g_inst); free(dE);
    free(SA); free(SB); free(K_acc); free(K_p); free(K_m);
}

static inline double radial_taper_s(double r, double R_cut) {
    if (r >= R_cut) return 0.0;
    double r0 = R_cut - 2.0;
    if (r <= r0) return 1.0;
    return 0.5 * (1.0 + cos(M_PI * (r - r0) / 2.0));
}

static void embed_K3_dirmajor(int L, int Nx, int Ny, int Nz, double K_eq, double R_cut,
                              const double *K3_L, double *Kx, double *Ky, double *Kz, double *Ss) {
    const int N = Nx * Ny * Nz, NL = L * L * L;
    for (int i = 0; i < N; ++i) { Kx[i] = 1.0; Ky[i] = 1.0; Kz[i] = 1.0; }
    int x0 = Nx / 2, y0 = Ny / 2, z0 = Nz / 2, half = L / 2;
    double invK = 1.0 / K_eq;
    for (int dx = -half; dx < half; ++dx) {
        int lx = (dx + L) % L, px = x0 + dx;
        for (int dy = -half; dy < half; ++dy) {
            int ly = (dy + L) % L, py = y0 + dy;
            for (int dz = -half; dz < half; ++dz) {
                int lz = (dz + L) % L, pz = z0 + dz;
                int iL = idx3(lx, ly, lz, L, L);
                int idx = idx3(px, py, pz, Ny, Nz);
                double wx = radial_taper_s(sqrt((dx+0.5)*(dx+0.5) + dy*dy + dz*dz), R_cut);
                double wy = radial_taper_s(sqrt(dx*dx + (dy+0.5)*(dy+0.5) + dz*dz), R_cut);
                double wz = radial_taper_s(sqrt(dx*dx + dy*dy + (dz+0.5)*(dz+0.5)), R_cut);
                if (wx > 0.0) Kx[idx] += wx * (K3_L[iL] - K_eq) * invK;
                if (wy > 0.0) Ky[idx] += wy * (K3_L[NL + iL] - K_eq) * invK;
                if (wz > 0.0) Kz[idx] += wz * (K3_L[2*NL + iL] - K_eq) * invK;
            }
        }
    }
    for (int x = 0; x < Nx; ++x) {
        int xm = (x == 0) ? Nx - 1 : x - 1;
        for (int y = 0; y < Ny; ++y) {
            int ym = (y == 0) ? Ny - 1 : y - 1;
            for (int z = 0; z < Nz; ++z) {
                int zm = (z == 0) ? Nz - 1 : z - 1;
                int i = idx3(x,y,z,Ny,Nz);
                Ss[i] = (Kx[i]+Kx[idx3(xm,y,z,Ny,Nz)]+Ky[i]+Ky[idx3(x,ym,z,Ny,Nz)]+Kz[i]+Kz[idx3(x,y,zm,Ny,Nz)]) / 6.0;
            }
        }
    }
}

/* G5: Live continuing-CLR (dK/dt != 0) flying Spin(3) bilayer passage over actively evolving bowl */
void run_spin_live_passage(
    int L, int Nx, int Ny, int Nz,
    const double *K3_init_L, double beta, double K_eq, double c_inf, const double *src_mask_L, double R_cut,
    const double *SA0, const double *SB0,
    double J_par, double J_perp, double D_z, int branch, int fb_on,
    double t0, double dt, int n_steps, int clr_stride, int n_pre_eq, int n_sw, int n_or, double eta_dt,
    uint32_t k0, uint32_t k1, const int *planes, int y0,
    double *S_out, double *ST_out, double *SY_out,
    double *H0_out, double *He_out, double *Px0_out, double *dPy_out,
    double *W_signed_out, double *W_abs_out, double *jump_err_max_out,
    double *min_K_live_out, double *max_step_out, double *norm_err_out
) {
    const int N = Nx * Ny * Nz, NL = L * L * L, M3L = 3 * NL;
    double *th0 = (double *)malloc(sizeof(double) * (size_t)NL);
    double *c0 = (double *)malloc(sizeof(double) * (size_t)NL);
    double *s0 = (double *)malloc(sizeof(double) * (size_t)NL);
    double *th1 = (double *)malloc(sizeof(double) * (size_t)NL);
    double *c1 = (double *)malloc(sizeof(double) * (size_t)NL);
    double *s1 = (double *)malloc(sizeof(double) * (size_t)NL);
    double *K3_L = (double *)malloc(sizeof(double) * (size_t)M3L);
    double *dE_L = (double *)malloc(sizeof(double) * (size_t)M3L);
    double *g3_L = (double *)malloc(sizeof(double) * (size_t)M3L);
    memcpy(K3_L, K3_init_L, sizeof(double) * (size_t)M3L);

    double *SA = (double *)malloc(sizeof(double) * (size_t)(3 * N));
    double *SB = (double *)malloc(sizeof(double) * (size_t)(3 * N));
    double *Kx = (double *)malloc(sizeof(double) * (size_t)N);
    double *Ky = (double *)malloc(sizeof(double) * (size_t)N);
    double *Kz = (double *)malloc(sizeof(double) * (size_t)N);
    double *Ss = (double *)malloc(sizeof(double) * (size_t)N);
    double *csite = (double *)malloc(sizeof(double) * (size_t)N);
    memcpy(SA, SA0, sizeof(double) * (size_t)(3 * N));
    memcpy(SB, SB0, sizeof(double) * (size_t)(3 * N));

    for (int i = 0; i < NL; ++i) {
        u4_t r = philox4x32_10((uint32_t)i, 0u, 0u, 0x7105u, k0, k1);
        double a = (2.0 * u01(r.v[0]) - 1.0) * 0.25;
        th0[i] = th1[i] = a; c0[i] = c1[i] = cos(a); s0[i] = s1[i] = sin(a);
    }
    uint32_t sw = 1u;
    double t_val = beta * K_eq, inv_sw = 1.0 / (double)n_sw, invK = 1.0 / K_eq;
    for (int s = 0; s < 80; ++s) xy_sweep_uniform_s(L, th0, c0, s0, t_val, n_or, k0, k1, sw++);
    memcpy(th1, th0, sizeof(double) * (size_t)NL);
    memcpy(c1, c0, sizeof(double) * (size_t)NL);
    memcpy(s1, s0, sizeof(double) * (size_t)NL);
    for (int ep = 0; ep < n_pre_eq; ++ep) {
        memset(dE_L, 0, sizeof(double) * (size_t)M3L);
        for (int si = 0; si < n_sw; ++si) {
            xy_sweep_coupled_s(L, th0, c0, s0, th1, c1, s1, K_eq, K3_L, beta, n_or, k0, k1, sw++);
            for (int x = 0; x < L; ++x) {
                int xp=(x+1==L)?0:x+1;
                for (int y = 0; y < L; ++y) {
                    int yp=(y+1==L)?0:y+1;
                    for (int z = 0; z < L; ++z) {
                        int zp=(z+1==L)?0:z+1;
                        int i=idx3(x,y,z,L,L), ix=idx3(xp,y,z,L,L), iy=idx3(x,yp,z,L,L), iz=idx3(x,y,zp,L,L);
                        dE_L[i]       += (c1[ix]*c1[i]+s1[ix]*s1[i]) - (c0[ix]*c0[i]+s0[ix]*s0[i]);
                        dE_L[NL+i]    += (c1[iy]*c1[i]+s1[iy]*s1[i]) - (c0[iy]*c0[i]+s0[iy]*s0[i]);
                        dE_L[2*NL+i]  += (c1[iz]*c1[i]+s1[iz]*s1[i]) - (c0[iz]*c0[i]+s0[iz]*s0[i]);
                    }
                }
            }
        }
        for (int e = 0; e < M3L; ++e) {
            double c_used = c_inf + dE_L[e] * inv_sw - (src_mask_L ? src_mask_L[e] : 0.0);
            double Kn = K3_L[e] + eta_dt * (c_used * bessel_R0(K3_L[e]) - K3_L[e] / 3.0);
            if (Kn < 0.05) Kn = 0.05;
            K3_L[e] = Kn;
        }
    }

    embed_K3_dirmajor(L, Nx, Ny, Nz, K_eq, R_cut, K3_L, Kx, Ky, Kz, Ss);
    double *Dx = (double *)malloc(sizeof(double) * (size_t)(Nx * Nx));
    double *Dy = (double *)malloc(sizeof(double) * (size_t)(Ny * Ny));
    build_spec_D_mat(Nx, Dx);
    build_spec_D_mat(Ny, Dy);
    double Px0 = 0.0, Py0 = 0.0, Pxe = 0.0, Pye = 0.0;
    bilayer_lambert_mom_xy(Nx, Ny, Nz, Dx, Dy, SA, SB, &Px0, &Py0);
    double H0 = bilayer_energy(Nx, Ny, Nz, SA, SB, Kx, Ky, Kz, Ss, J_par, J_perp, D_z, branch);

    double S[3]={0,0,0}, ST[3]={0,0,0}, SY[3]={0,0,0};
    double W_signed = 0.0, W_abs = 0.0, max_jmp = 0.0, min_K_live = K_eq, max_step = 0.0;
    int x0 = Nx / 2, y0c = Ny / 2, z0 = Nz / 2, half = L / 2;

    for (int st = 0; st < n_steps; ++st) {
        bilayer_step_S2(Nx, Ny, Nz, SA, SB, Kx, Ky, Kz, Ss, J_par, J_perp, D_z, branch, dt);
        double t_cur = t0 + (double)(st + 1) * dt;
        if (planes) {
            for (int p = 0; p < 3; ++p) {
                int x = planes[p], xp = (x+1==Nx)?0:x+1;
                double ft = 0.0, fy = 0.0;
                for (int y = 0; y < Ny; ++y) {
                    int dy = y - y0;
                    if (dy > Ny/2) dy -= Ny;
                    if (dy < -Ny/2) dy += Ny;
                    for (int z = 0; z < Nz; ++z) {
                        int i=idx3(x,y,z,Ny,Nz), j=idx3(xp,y,z,Ny,Nz);
                        double dAi[3], dBi[3], dAj[3], dBj[3];
                        bilayer_site_Sdot(x, y, z, Nx, Ny, Nz, SA, SB, Kx, Ky, Kz, Ss, J_par, J_perp, D_z, branch, dAi, dBi);
                        bilayer_site_Sdot(xp, y, z, Nx, Ny, Nz, SA, SB, Kx, Ky, Kz, Ss, J_par, J_perp, D_z, branch, dAj, dBj);
                        const double *ai=&SA[3*i], *aj=&SA[3*j], *bi=&SB[3*i], *bj=&SB[3*j];
                        double jx = 0.5 * J_par * Kx[i] * (
                            (ai[0]*dAj[0]+ai[1]*dAj[1]+ai[2]*dAj[2]) - (dAi[0]*aj[0]+dAi[1]*aj[1]+dAi[2]*aj[2])
                          + (bi[0]*dBj[0]+bi[1]*dBj[1]+bi[2]*dBj[2]) - (dBi[0]*bj[0]+dBi[1]*bj[1]+dBi[2]*bj[2])
                        );
                        ft += jx; fy += jx * (double)dy;
                    }
                }
                S[p] += ft * dt; ST[p] += ft * t_cur * dt; SY[p] += fy * dt;
            }
        }
        if (((st + 1) % clr_stride) == 0) {
            /* Compute exact adjoint g3_L = B^T (dH/dK_embed) */
            for (int i = 0; i < N; ++i) {
                const double *a=&SA[3*i], *b=&SB[3*i];
                double sx=a[0]+b[0], sy=a[1]+b[1], sz=a[2]+b[2];
                double G = 0.5*(sx*sx+sy*sy+sz*sz), A = 0.5*(a[0]*a[0]+a[1]*a[1]+b[0]*b[0]+b[1]*b[1]);
                double dP = (branch==0) ? J_perp : ((branch==1) ? 0.0 : (-J_perp/(Ss[i]*Ss[i])));
                double dD = (branch==0) ? 0.0 : ((branch==1) ? D_z : (2.0*D_z*Ss[i]));
                csite[i] = (dP * G + dD * A) / 6.0;
            }
            memset(g3_L, 0, sizeof(double) * (size_t)M3L);
            for (int dx = -half; dx < half; ++dx) {
                int lx=(dx+L)%L, px=x0+dx, pxp=(px+1==Nx)?0:px+1;
                for (int dy = -half; dy < half; ++dy) {
                    int ly=(dy+L)%L, py=y0c+dy, pyp=(py+1==Ny)?0:py+1;
                    for (int dz = -half; dz < half; ++dz) {
                        int lz=(dz+L)%L, pz=z0+dz, pzp=(pz+1==Nz)?0:pz+1;
                        int iL = idx3(lx, ly, lz, L, L);
                        int i  = idx3(px, py, pz, Ny, Nz);
                        int nbs[3] = {idx3(pxp,py,pz,Ny,Nz), idx3(px,pyp,pz,Ny,Nz), idx3(px,py,pzp,Ny,Nz)};
                        double ws[3] = {
                            radial_taper_s(sqrt((dx+0.5)*(dx+0.5)+dy*dy+dz*dz), R_cut),
                            radial_taper_s(sqrt(dx*dx+(dy+0.5)*(dy+0.5)+dz*dz), R_cut),
                            radial_taper_s(sqrt(dx*dx+dy*dy+(dz+0.5)*(dz+0.5)), R_cut)
                        };
                        const double *a=&SA[3*i], *b=&SB[3*i];
                        for (int d = 0; d < 3; ++d) {
                            if (ws[d] <= 0.0) continue;
                            int j = nbs[d];
                            const double *aj=&SA[3*j], *bj=&SB[3*j];
                            double eb = 0.5*J_par*((a[0]-aj[0])*(a[0]-aj[0])+(a[1]-aj[1])*(a[1]-aj[1])+(a[2]-aj[2])*(a[2]-aj[2])
                                                 + (b[0]-bj[0])*(b[0]-bj[0])+(b[1]-bj[1])*(b[1]-bj[1])+(b[2]-bj[2])*(b[2]-bj[2]));
                            g3_L[d*NL + iL] += ws[d] * (eb + csite[i] + csite[j]) * invK;
                        }
                    }
                }
            }
            double H_bef = bilayer_energy(Nx, Ny, Nz, SA, SB, Kx, Ky, Kz, Ss, J_par, J_perp, D_z, branch);
            memset(dE_L, 0, sizeof(double) * (size_t)M3L);
            for (int si = 0; si < n_sw; ++si) {
                xy_sweep_coupled_s(L, th0, c0, s0, th1, c1, s1, K_eq, K3_L, beta, n_or, k0, k1, sw++);
                for (int x = 0; x < L; ++x) {
                    int xp=(x+1==L)?0:x+1;
                    for (int y = 0; y < L; ++y) {
                        int yp=(y+1==L)?0:y+1;
                        for (int z = 0; z < L; ++z) {
                            int zp=(z+1==L)?0:z+1;
                            int i=idx3(x,y,z,L,L), ix=idx3(xp,y,z,L,L), iy=idx3(x,yp,z,L,L), iz=idx3(x,y,zp,L,L);
                            dE_L[i]       += (c1[ix]*c1[i]+s1[ix]*s1[i]) - (c0[ix]*c0[i]+s0[ix]*s0[i]);
                            dE_L[NL+i]    += (c1[iy]*c1[i]+s1[iy]*s1[i]) - (c0[iy]*c0[i]+s0[iy]*s0[i]);
                            dE_L[2*NL+i]  += (c1[iz]*c1[i]+s1[iz]*s1[i]) - (c0[iz]*c0[i]+s0[iz]*s0[i]);
                        }
                    }
                }
            }
            double w_pred = 0.0;
            for (int e = 0; e < M3L; ++e) {
                double c_used = c_inf + dE_L[e] * inv_sw - (src_mask_L ? src_mask_L[e] : 0.0) - (fb_on ? g3_L[e] : 0.0);
                double dk = eta_dt * (c_used * bessel_R0(K3_L[e]) - K3_L[e] / 3.0);
                double Kn = K3_L[e] + dk;
                if (Kn < 0.05) { dk = 0.05 - K3_L[e]; Kn = 0.05; }
                K3_L[e] = Kn;
                w_pred += g3_L[e] * dk;
                if (Kn < min_K_live) min_K_live = Kn;
                if (fabs(dk) > max_step) max_step = fabs(dk);
            }
            embed_K3_dirmajor(L, Nx, Ny, Nz, K_eq, R_cut, K3_L, Kx, Ky, Kz, Ss);
            double H_aft = bilayer_energy(Nx, Ny, Nz, SA, SB, Kx, Ky, Kz, Ss, J_par, J_perp, D_z, branch);
            double dH_act = H_aft - H_bef;
            double jerr = fabs(dH_act - w_pred) / (fabs(H_bef) > 1e-30 ? fabs(H_bef) : 1.0);
            if (jerr > max_jmp) max_jmp = jerr;
            W_signed += dH_act; W_abs += fabs(dH_act);
        }
    }
    double max_ne = 0.0;
    for (int i = 0; i < N; ++i) {
        double na = fabs(sqrt(SA[3*i]*SA[3*i]+SA[3*i+1]*SA[3*i+1]+SA[3*i+2]*SA[3*i+2]) - 1.0);
        double nb = fabs(sqrt(SB[3*i]*SB[3*i]+SB[3*i+1]*SB[3*i+1]+SB[3*i+2]*SB[3*i+2]) - 1.0);
        if (na > max_ne) max_ne = na;
        if (nb > max_ne) max_ne = nb;
    }
    double He = bilayer_energy(Nx, Ny, Nz, SA, SB, Kx, Ky, Kz, Ss, J_par, J_perp, D_z, branch);
    bilayer_lambert_mom_xy(Nx, Ny, Nz, Dx, Dy, SA, SB, &Pxe, &Pye);
    for (int p = 0; p < 3; ++p) { S_out[p] = S[p]; ST_out[p] = ST[p]; SY_out[p] = SY[p]; }
    *H0_out = H0; *He_out = He; *Px0_out = Px0; *dPy_out = Pye - Py0;
    *W_signed_out = W_signed; *W_abs_out = W_abs; *jump_err_max_out = max_jmp;
    *min_K_live_out = min_K_live; *max_step_out = max_step; *norm_err_out = max_ne;

    free(th0); free(c0); free(s0); free(th1); free(c1); free(s1);
    free(K3_L); free(dE_L); free(g3_L);
    free(SA); free(SB); free(Kx); free(Ky); free(Kz); free(Ss); free(csite);
    free(Dx); free(Dy);
}

/* ============================================================================
 * 8. Pillar IIa (V2a): Resolved 1D Spin(3) Néel Domain-Wall Relaxer & Boosted
 *    Dynamic Evolution (L = 128, 256)
 * ============================================================================ */
void run_spin_wall_1d(
    int L, double J_par, double J_perp, double D_z,
    double beta_v, double dt, int n_steps,
    double *grad_rest_out, double *E_rest_out, double *active_rest_out,
    double *E_boost0_out, double *E_boost_end_out, double *dH_rel_out,
    double *active_mean_out, double *v_meas_out, double *sep_drift_out,
    double *rad_frac_out, double *norm_err_out
) {
    /* 1. Relax exact discrete 1D periodic kink-antikink at L/4 and 3L/4 */
    double *th = (double *)malloc(sizeof(double) * (size_t)L);
    double *gr = (double *)malloc(sizeof(double) * (size_t)L);
    double w0 = sqrt(J_par / D_z);
    for (int i = 0; i < L; ++i) {
        double x = (double)i;
        th[i] = 2.0 * atan(exp((x - 0.25 * (double)L) / w0)) - 2.0 * atan(exp((x - 0.75 * (double)L) / w0));
    }
    double gmax = 1.0;
    for (int it = 0; it < 30000; ++it) {
        gmax = 0.0;
        for (int i = 0; i < L; ++i) {
            int im = (i == 0) ? (L - 1) : (i - 1);
            int ip = (i + 1 == L) ? 0 : (i + 1);
            double g = -2.0 * J_par * (sin(th[ip] - th[i]) - sin(th[i] - th[im])) + D_z * sin(2.0 * th[i]);
            gr[i] = g;
            if (fabs(g) > gmax) gmax = fabs(g);
        }
        if (gmax < 1e-13) break;
        double step = 0.20 / (4.0 * J_par + 2.0 * D_z);
        for (int i = 0; i < L; ++i) th[i] -= step * gr[i];
    }
    double E_par_r = 0.0, E_an_r = 0.0;
    for (int i = 0; i < L; ++i) {
        int ip = (i + 1 == L) ? 0 : (i + 1);
        E_par_r += 2.0 * J_par * one_minus_cos(th[ip] - th[i]);
        double st = sin(th[i]);
        E_an_r += D_z * st * st;
    }
    *grad_rest_out = gmax;
    *E_rest_out = E_par_r + E_an_r;
    *active_rest_out = E_par_r / (E_par_r + E_an_r);

    /* 2. Build Lorentz-boosted Spin(3) kink-antikink at speed v = beta_v * c0 */
    double c0 = sqrt(2.0 * J_par * J_perp);
    double v = beta_v * c0;
    double gam = 1.0 / sqrt(1.0 - beta_v * beta_v);
    double wv = w0 / gam;
    double *SA = (double *)malloc(sizeof(double) * (size_t)(3 * L));
    double *SB = (double *)malloc(sizeof(double) * (size_t)(3 * L));
    double *ones = (double *)malloc(sizeof(double) * (size_t)L);
    for (int i = 0; i < L; ++i) {
        ones[i] = 1.0;
        double x = (double)i;
        double tv, dtdx;
        if (fabs(beta_v) < 1e-14) {
            tv = th[i];
            dtdx = 0.0;
        } else {
            double u1 = (x - 0.25 * (double)L) / wv;
            double u2 = (x - 0.75 * (double)L) / wv;
            tv = 2.0 * atan(exp(u1)) - 2.0 * atan(exp(u2));
            dtdx = (1.0 / wv) / cosh(u1) - (1.0 / wv) / cosh(u2);
        }
        double my = -v * dtdx / (2.0 * J_perp);
        if (my > 0.95) my = 0.95;
        if (my < -0.95) my = -0.95;
        double rt = sqrt(1.0 - my * my);
        SA[3*i+0] =  rt * sin(tv); SA[3*i+1] = my; SA[3*i+2] =  rt * cos(tv);
        SB[3*i+0] = -rt * sin(tv); SB[3*i+1] = my; SB[3*i+2] = -rt * cos(tv);
    }

    /* Helper: compute 1D kink-center positions, total energy, active fraction, far-from-core radiation energy */
    #define WALL_DIAG(E_TOT, ACT_FR, X1, X2, RAD_FR) do { \
        double _ep = 0.0, _ec = 0.0, _ea = 0.0; \
        double _s1 = 0.0, _c1 = 0.0, _s2 = 0.0, _c2 = 0.0; \
        double *_ed = (double *)malloc(sizeof(double) * (size_t)L); \
        for (int _i = 0; _i < L; ++_i) { \
            int _ip = (_i + 1 == L) ? 0 : (_i + 1); \
            const double *_a = &SA[3*_i], *_b = &SB[3*_i], *_ap = &SA[3*_ip], *_bp = &SB[3*_ip]; \
            double _dA = (_a[0]-_ap[0])*(_a[0]-_ap[0]) + (_a[1]-_ap[1])*(_a[1]-_ap[1]) + (_a[2]-_ap[2])*(_a[2]-_ap[2]); \
            double _dB = (_b[0]-_bp[0])*(_b[0]-_bp[0]) + (_b[1]-_bp[1])*(_b[1]-_bp[1]) + (_b[2]-_bp[2])*(_b[2]-_bp[2]); \
            double _p = 0.5 * J_par * (_dA + _dB); \
            double _sx = _a[0]+_b[0], _sy = _a[1]+_b[1], _sz = _a[2]+_b[2]; \
            double _c = 0.5 * J_perp * (_sx*_sx + _sy*_sy + _sz*_sz); \
            double _an = 0.5 * D_z * ((_a[0]*_a[0]+_a[1]*_a[1]) + (_b[0]*_b[0]+_b[1]*_b[1])); \
            _ep += _p; _ec += _c; _ea += _an; \
            _ed[_i] = _p + _c + _an; \
            double _ang = 2.0 * M_PI * (double)_i / (double)L; \
            /* Track kink (d(SzA)/dx < 0) vs antikink (d(SzA)/dx > 0) via topological charge density -d(nz)/dx */ \
            double _nz = 0.5 * (_a[2] - _b[2]), _nzp = 0.5 * (_ap[2] - _bp[2]); \
            double _q = _nz - _nzp; \
            if (_q > 0.0) { _s1 += _q * sin(_ang); _c1 += _q * cos(_ang); } \
            else          { _s2 += (-_q) * sin(_ang); _c2 += (-_q) * cos(_ang); } \
        } \
        double _x1 = atan2(_s1, _c1) * (double)L / (2.0 * M_PI); if (_x1 < 0.0) _x1 += (double)L; \
        double _x2 = atan2(_s2, _c2) * (double)L / (2.0 * M_PI); if (_x2 < 0.0) _x2 += (double)L; \
        double _rad = 0.0; \
        for (int _i = 0; _i < L; ++_i) { \
            double _d1 = fabs((double)_i - _x1); if (_d1 > 0.5*(double)L) _d1 = (double)L - _d1; \
            double _d2 = fabs((double)_i - _x2); if (_d2 > 0.5*(double)L) _d2 = (double)L - _d2; \
            if (_d1 > 5.0 * w0 && _d2 > 5.0 * w0) _rad += _ed[_i]; \
        } \
        (E_TOT) = _ep + _ec + _ea; \
        (ACT_FR) = (_ep + _ec) / (_ep + _ec + _ea); \
        (X1) = _x1; (X2) = _x2; \
        (RAD_FR) = _rad / (_ep + _ec + _ea); \
        free(_ed); \
    } while (0)

    double E0 = 0.0, act0 = 0.0, x1_0 = 0.0, x2_0 = 0.0, rad0 = 0.0;
    WALL_DIAG(E0, act0, x1_0, x2_0, rad0);
    double sep0 = x2_0 - x1_0; if (sep0 < 0.0) sep0 += (double)L;

    /* Evolve dynamically via exact 1D Cartesian-component Rodrigues-Yoshida-4 (Nx=L, Ny=1, Nz=1!) */
    double max_dH = 0.0, sum_act = act0;
    double x1_prev = x1_0, x1_unwrap = x1_0;
    int n_meas = 1;
    double Ec = E0, actc = act0, x1c = x1_0, x2c = x2_0, radc = rad0;
    for (int st = 0; st < n_steps; ++st) {
        bilayer_step_Y4(L, 1, 1, SA, SB, ones, ones, ones, ones, J_par, J_perp, D_z, 0, dt);
        if (((st + 1) % 10) == 0 || st + 1 == n_steps) {
            WALL_DIAG(Ec, actc, x1c, x2c, radc);
            double dh = fabs(Ec - E0) / (fabs(E0) > 1e-30 ? fabs(E0) : 1.0);
            if (dh > max_dH) max_dH = dh;
            double dx = x1c - x1_prev;
            if (dx > 0.5 * (double)L) dx -= (double)L;
            if (dx < -0.5 * (double)L) dx += (double)L;
            x1_unwrap += dx;
            x1_prev = x1c;
            sum_act += actc;
            n_meas++;
        }
    }
    double sep1 = x2c - x1c; if (sep1 < 0.0) sep1 += (double)L;
    double dsep = fabs(sep1 - sep0); if (dsep > 0.5 * (double)L) dsep = (double)L - dsep;
    double max_ne = 0.0;
    for (int i = 0; i < L; ++i) {
        double na = fabs(sqrt(SA[3*i]*SA[3*i]+SA[3*i+1]*SA[3*i+1]+SA[3*i+2]*SA[3*i+2]) - 1.0);
        double nb = fabs(sqrt(SB[3*i]*SB[3*i]+SB[3*i+1]*SB[3*i+1]+SB[3*i+2]*SB[3*i+2]) - 1.0);
        if (na > max_ne) max_ne = na;
        if (nb > max_ne) max_ne = nb;
    }
    *E_boost0_out = E0;
    *E_boost_end_out = Ec;
    *dH_rel_out = max_dH;
    *active_mean_out = sum_act / (double)n_meas;
    *v_meas_out = (x1_unwrap - x1_0) / ((double)n_steps * dt * c0);
    *sep_drift_out = dsep;
    *rad_frac_out = radc;
    *norm_err_out = max_ne;
    #undef WALL_DIAG
    free(th); free(gr); free(SA); free(SB); free(ones);
}

/* ============================================================================
 * 9. Pillar IIb (V2b): Exact LP-094 3D Living-CliffordCLR Degree-1 S^3 Skyrmion
 *    Relaxer, 4-Diagonal Kuhn Degree Audit, & Nonlinear Metric-Virial Auditor
 * ============================================================================ */
static double gl16_psi(int cmode, double a, double b) {
    static const double X[8] = {
        0.095012509837637440185, 0.281603550779258913230, 0.458016777657227386342, 0.617876244402643748447,
        0.755404408355003033895, 0.865631202387831743880, 0.944575023073232576078, 0.989400934991649932596
    };
    static const double W[8] = {
        0.189450610455068496285, 0.182603415044923588867, 0.169156519395002538189, 0.149595988816576732081,
        0.124628971255533872052, 0.095158511682492784810, 0.062253523938647892863, 0.027152459411754094852
    };
    double mid = 0.5 * (a + b), half = 0.5 * (b - a), acc = 0.0;
    for (int i = 0; i < 8; ++i) {
        double dx = half * X[i];
        acc += W[i] * (1.0 / lp094_R_div_K(cmode, mid - dx) + 1.0 / lp094_R_div_K(cmode, mid + dx));
    }
    return half * acc;
}

static double lp094_psi_exact(int cmode, double K) {
    if (K <= 0.0) return 0.0;
    int nseg = (int)ceil(K / 2.0);
    if (nseg < 2) nseg = 2;
    if (nseg > 64) nseg = 64;
    double h = K / (double)nseg, sum = 0.0;
    for (int s = 0; s < nseg; ++s) sum += gl16_psi(cmode, (double)s * h, (double)(s + 1) * h);
    return sum;
}

#define LP_CHEB_NSEG 16
#define LP_CHEB_DEG  20
#define LP_CHEB_H    2.0
#define LP_CHEB_MAXK 32.0
static int g_lp_ready = 0;
static double g_lp_psi[2][LP_CHEB_NSEG][LP_CHEB_DEG + 1];
static double g_lp_rdk[2][LP_CHEB_NSEG][LP_CHEB_DEG + 1];

static void lp094_init_cheb(void) {
    if (g_lp_ready) return;
    const int M = LP_CHEB_DEG + 1;
    double fpsi[LP_CHEB_DEG + 1], frdk[LP_CHEB_DEG + 1];
    for (int cm = 0; cm < 2; ++cm) {
        for (int seg = 0; seg < LP_CHEB_NSEG; ++seg) {
            double a = (double)seg * LP_CHEB_H, b = (double)(seg + 1) * LP_CHEB_H;
            double mid = 0.5 * (a + b), half = 0.5 * (b - a);
            for (int k = 0; k < M; ++k) {
                double th = M_PI * ((double)k + 0.5) / (double)M;
                double x = mid + half * cos(th);
                fpsi[k] = lp094_psi_exact(cm, x);
                frdk[k] = lp094_R_div_K(cm, x);
            }
            for (int j = 0; j <= LP_CHEB_DEG; ++j) {
                double sp = 0.0, sr = 0.0;
                for (int k = 0; k < M; ++k) {
                    double th = M_PI * ((double)k + 0.5) / (double)M;
                    double c = cos((double)j * th);
                    sp += fpsi[k] * c; sr += frdk[k] * c;
                }
                double fac = (j == 0) ? (1.0 / (double)M) : (2.0 / (double)M);
                g_lp_psi[cm][seg][j] = fac * sp;
                g_lp_rdk[cm][seg][j] = fac * sr;
            }
        }
    }
    g_lp_ready = 1;
}

static inline double lp_eval_cheb(const double c[LP_CHEB_DEG + 1], double u) {
    double b1 = 0.0, b2 = 0.0, tu = 2.0 * u;
    for (int j = LP_CHEB_DEG; j >= 1; --j) {
        double b0 = tu * b1 - b2 + c[j];
        b2 = b1; b1 = b0;
    }
    return u * b1 - b2 + c[0];
}

static inline double lp094_rdk_fast(int cmode, double K) {
    if (K < 1e-4) return lp094_R_div_K(cmode, K);
    if (K < LP_CHEB_MAXK && g_lp_ready) {
        int seg = (int)(K / LP_CHEB_H);
        if (seg >= LP_CHEB_NSEG) seg = LP_CHEB_NSEG - 1;
        double u = 2.0 * (K - (double)seg * LP_CHEB_H) / LP_CHEB_H - 1.0;
        return lp_eval_cheb(g_lp_rdk[cmode][seg], u);
    }
    return lp094_R_div_K(cmode, K);
}

static double lp094_phi(int cmode, double r, double K) {
    if (K <= 0.0) return 0.0;
    if (K < LP_CHEB_MAXK && g_lp_ready) {
        int seg = (int)(K / LP_CHEB_H);
        if (seg >= LP_CHEB_NSEG) seg = LP_CHEB_NSEG - 1;
        double u = 2.0 * (K - (double)seg * LP_CHEB_H) / LP_CHEB_H - 1.0;
        return (2.0 / r) * lp_eval_cheb(g_lp_psi[cmode][seg], u);
    }
    return (2.0 / r) * lp094_psi_exact(cmode, K);
}

static double lp094_K_eq(int cmode, double r, double c) {
    /* Solve R(K)/K = 2/(c*r). Existence iff c*r > 4. */
    if (c * r <= 4.0) return 0.0;
    double target = 2.0 / (c * r);
    double lo = 0.0, hi = 0.5 * c * r;
    while (lp094_rdk_fast(cmode, hi) > target && hi < 200.0) hi *= 2.0;
    for (int it = 0; it < 64; ++it) {
        double mid = 0.5 * (lo + hi);
        if (lp094_rdk_fast(cmode, mid) > target) lo = mid; else hi = mid;
        if (hi - lo <= 1e-15 * (1.0 + mid)) break;
    }
    return 0.5 * (lo + hi);
}

static inline double qdist2_half(const double *a, const double *b) {
    double d0=a[0]-b[0], d1=a[1]-b[1], d2=a[2]-b[2], d3=a[3]-b[3];
    return 0.5 * (d0*d0 + d1*d1 + d2*d2 + d3*d3);
}

static inline void q_im_mul(const double *x, const double *y, double out[3]) {
    out[0] = x[0]*y[1] - x[1]*y[0] - x[2]*y[3] + x[3]*y[2];
    out[1] = x[0]*y[2] + x[1]*y[3] - x[2]*y[0] - x[3]*y[1];
    out[2] = x[0]*y[3] - x[1]*y[2] + x[2]*y[1] - x[3]*y[0];
}

static inline double skyrme_corner_chordal_sq(const double *qx, const double *qy, const double *qz) {
    double u[3], v[3];
    q_im_mul(qx, qy, u);
    q_im_mul(qx, qz, v);
    double cx = u[1]*v[2] - u[2]*v[1], cy = u[2]*v[0] - u[0]*v[2], cz = u[0]*v[1] - u[1]*v[0];
    double sA = qdist2_half(qx, qy), sB = qdist2_half(qx, qz);
    double px = sA*v[0] - sB*u[0], py = sA*v[1] - sB*u[1], pz = sA*v[2] - sB*u[2];
    return (cx*cx + cy*cy + cz*cz) + (px*px + py*py + pz*pz);
}

/* Exact S^3 spherical tetrahedron solid angle (Van Oosterom-Strackee / Berg-Lüscher 4D determinant sign + ray hit) */
static double det4(const double a[4], const double b[4], const double c[4], const double d[4]) {
    double m00 = b[1]*(c[2]*d[3]-c[3]*d[2]) - b[2]*(c[1]*d[3]-c[3]*d[1]) + b[3]*(c[1]*d[2]-c[2]*d[1]);
    double m01 = b[0]*(c[2]*d[3]-c[3]*d[2]) - b[2]*(c[0]*d[3]-c[3]*d[0]) + b[3]*(c[0]*d[2]-c[2]*d[0]);
    double m02 = b[0]*(c[1]*d[3]-c[3]*d[1]) - b[1]*(c[0]*d[3]-c[3]*d[0]) + b[3]*(c[0]*d[1]-c[1]*d[0]);
    double m03 = b[0]*(c[1]*d[2]-c[2]*d[1]) - b[1]*(c[0]*d[2]-c[2]*d[0]) + b[2]*(c[0]*d[1]-c[1]*d[0]);
    return a[0]*m00 - a[1]*m01 + a[2]*m02 - a[3]*m03;
}

static int tet_covers_target(const double q0[4], const double q1[4], const double q2[4], const double q3[4],
                             const double tgt[4]) {
    /* Solve c0*q0 + c1*q1 + c2*q2 + c3*q3 = tgt; positive iff all c_k > 0, orientation = sign(det4(q0,q1,q2,q3)) */
    double D = det4(q0, q1, q2, q3);
    if (fabs(D) < 1e-15) return 0;
    double c0 = det4(tgt, q1, q2, q3) / D;
    double c1 = det4(q0, tgt, q2, q3) / D;
    double c2 = det4(q0, q1, tgt, q3) / D;
    double c3 = det4(q0, q1, q2, tgt) / D;
    if (c0 > 0.0 && c1 > 0.0 && c2 > 0.0 && c3 > 0.0) return (D > 0.0) ? 1 : -1;
    return 0;
}

static void skyrme_eval_and_grad(
    int L, int cmode, double r, double w2, double e4, double Kvac, double evac,
    const double *q, const double *K, double *gq, int eval_E,
    double *E2_out, double *E4_out, double *D_clr_out, double *E2_dir_out, double *E4_dir_out,
    double *min_K_out, double *rel_gap_out
) {
    const int N = L * L * L;
    if (gq) memset(gq, 0, sizeof(double) * (size_t)(4 * N));
    double E2 = 0.0, uK_sum = 0.0, E2_env = 0.0, min_K = Kvac;
    double E2_d[3] = {0.0, 0.0, 0.0}, E4_d[3] = {0.0, 0.0, 0.0};

    for (int x = 0; x < L; ++x) {
        int xp = (x+1==L)?0:x+1;
        for (int y = 0; y < L; ++y) {
            int yp = (y+1==L)?0:y+1;
            for (int z = 0; z < L; ++z) {
                int zp = (z+1==L)?0:z+1;
                int i = idx3(x,y,z,L,L);
                int nbs[3] = {idx3(xp,y,z,L,L), idx3(x,yp,z,L,L), idx3(x,y,zp,L,L)};
                const double *qi = &q[4*i];
                for (int mu = 0; mu < 3; ++mu) {
                    int j = nbs[mu];
                    const double *qj = &q[4*j];
                    double Kv = K[3*i + mu];
                    if (eval_E) {
                        double s2 = qdist2_half(qi, qj);
                        double u_e = w2 * s2;
                        double c_e = 1.0 - u_e;
                        if (Kv < min_K) min_K = Kv;
                        double vf = lp094_phi(cmode, r, Kv) - Kv * c_e - evac;
                        E2 += vf;
                        E2_d[mu] += vf;
                        uK_sum += u_e * Kv;
                        if (rel_gap_out) {
                            double Kstar = lp094_K_eq(cmode, r, c_e);
                            E2_env += lp094_phi(cmode, r, Kstar) - Kstar * c_e - evac;
                        }
                    }
                    if (gq) {
                        double fac = -Kv * w2;
                        double *gi = &gq[4*i], *gj = &gq[4*j];
                        for (int a = 0; a < 4; ++a) { gi[a] += fac * qj[a]; gj[a] += fac * qi[a]; }
                    }
                }
            }
        }
    }

    double E4 = 0.0;
    const double wpair = 0.25 * e4;
    static const int p_mu[3] = {0, 0, 1};
    static const int p_nu[3] = {1, 2, 2};
    for (int x = 0; x < L; ++x) {
        int xm=(x==0)?L-1:x-1, xp=(x+1==L)?0:x+1;
        for (int y = 0; y < L; ++y) {
            int ym=(y==0)?L-1:y-1, yp=(y+1==L)?0:y+1;
            for (int z = 0; z < L; ++z) {
                int zm=(z==0)?L-1:z-1, zp=(z+1==L)?0:z+1;
                int i = idx3(x,y,z,L,L);
                int nb[6] = {idx3(xm,y,z,L,L), idx3(xp,y,z,L,L), idx3(x,ym,z,L,L), idx3(x,yp,z,L,L), idx3(x,y,zm,L,L), idx3(x,y,zp,L,L)};
                const double *qx = &q[4*i];
                for (int p = 0; p < 3; ++p) {
                    int mu = p_mu[p], nu = p_nu[p];
                    for (int sm = 0; sm < 2; ++sm) {
                        int j = nb[2*mu + sm];
                        const double *qy = &q[4*j];
                        double sA = qdist2_half(qx, qy);
                        for (int sn = 0; sn < 2; ++sn) {
                            int k = nb[2*nu + sn];
                            const double *qz = &q[4*k];
                            if (eval_E) {
                                double term = wpair * skyrme_corner_chordal_sq(qx, qy, qz);
                                E4 += term;
                                E4_d[mu] += 0.5 * term;
                                E4_d[nu] += 0.5 * term;
                            }
                            if (gq) {
                                double sB = qdist2_half(qx, qz), sC = qdist2_half(qy, qz);
                                double c_xy = 2.0 * wpair * (sA - sB - sC);
                                double c_xz = 2.0 * wpair * (sB - sA - sC);
                                double c_yz = 2.0 * wpair * (sC - sA - sB);
                                double *gi = &gq[4*i], *gj = &gq[4*j], *gk = &gq[4*k];
                                for (int a = 0; a < 4; ++a) {
                                    gi[a] += c_xy*qy[a] + c_xz*qz[a];
                                    gj[a] += c_xy*qx[a] + c_yz*qz[a];
                                    gk[a] += c_xz*qx[a] + c_yz*qy[a];
                                }
                            }
                        }
                    }
                }
            }
        }
    }
    if (gq) {
        for (int i = 0; i < N; ++i) {
            const double *qi = &q[4*i]; double *gi = &gq[4*i];
            double dot = qi[0]*gi[0] + qi[1]*gi[1] + qi[2]*gi[2] + qi[3]*gi[3];
            for (int a = 0; a < 4; ++a) gi[a] -= dot * qi[a];
        }
    }
    if (E2_out) *E2_out = E2;
    if (E4_out) *E4_out = E4;
    if (D_clr_out) *D_clr_out = 3.0 * E2 - 2.0 * uK_sum;
    if (E2_dir_out) for (int d = 0; d < 3; ++d) E2_dir_out[d] = E2_d[d];
    if (E4_dir_out) for (int d = 0; d < 3; ++d) E4_dir_out[d] = E4_d[d];
    if (min_K_out) *min_K_out = min_K;
    if (rel_gap_out) *rel_gap_out = fabs(E2 - E2_env) / (fabs(E2 + E4) > 1e-30 ? fabs(E2 + E4) : 1.0);
}

void relax_living_skyrmion_3d(
    int L, int cmode, double r, double w2, double e4_ratio,
    double R_init, double eps_asym, int n_steps, double dt, int n_hold,
    double *out_diag /* length 24 */
) {
    lp094_init_cheb();
    const int N = L * L * L;
    double Kvac = lp094_K_eq(cmode, r, 1.0);
    double evac = lp094_phi(cmode, r, Kvac) - Kvac;
    double e4 = e4_ratio * w2 * Kvac;

    double *q = (double *)malloc(sizeof(double) * (size_t)(4 * N));
    double *K = (double *)malloc(sizeof(double) * (size_t)(3 * N));
    double *gq = (double *)malloc(sizeof(double) * (size_t)(4 * N));
    double *vel = (double *)calloc((size_t)(4 * N), sizeof(double));
    const double c0 = 0.5 * (double)(L - 1);

    /* Degree-1 hedgehog initial state (with optional non-spherical perturbation eps_asym) */
    for (int x = 0; x < L; ++x)
        for (int y = 0; y < L; ++y)
            for (int z = 0; z < L; ++z) {
                int i = idx3(x, y, z, L, L);
                double dx = ((double)x - c0) * (1.0 + eps_asym);
                double dy = ((double)y - c0) * (1.0 - 0.5 * eps_asym);
                double dz = ((double)z - c0) * (1.0 - 0.5 * eps_asym);
                double rad = sqrt(dx*dx + dy*dy + dz*dz);
                double f = M_PI * exp(-rad / R_init);
                double cf = cos(f), sf = sin(f);
                q[4*i+0] = cf;
                if (rad > 1e-12) {
                    q[4*i+1] = sf * dx / rad;
                    q[4*i+2] = sf * dy / rad;
                    q[4*i+3] = sf * dz / rad;
                } else {
                    q[4*i+1] = 0.0; q[4*i+2] = 0.0; q[4*i+3] = 0.0;
                }
            }
    for (int e = 0; e < 3 * N; ++e) K[e] = Kvac;

    /* Accelerated Nesterov/FIRE-like damped relaxation on S^3 + exact living CLR equilibrium K_e */
    double E2 = 0.0, E4 = 0.0, D_clr = 0.0, min_K = Kvac, rel_gap = 0.0;
    double E2d[3] = {0,0,0}, E4d[3] = {0,0,0};
    for (int st = 0; st < n_steps; ++st) {
        /* Update K_e to exact CLR fixed point every 5 steps (and last step) */
        if ((st % 5) == 0 || st + 1 == n_steps) {
            for (int x = 0; x < L; ++x) {
                int xp = (x+1==L)?0:x+1;
                for (int y = 0; y < L; ++y) {
                    int yp = (y+1==L)?0:y+1;
                    for (int z = 0; z < L; ++z) {
                        int zp = (z+1==L)?0:z+1;
                        int i = idx3(x,y,z,L,L);
                        int nbs[3] = {idx3(xp,y,z,L,L), idx3(x,yp,z,L,L), idx3(x,y,zp,L,L)};
                        for (int mu = 0; mu < 3; ++mu) {
                            double c_e = 1.0 - w2 * qdist2_half(&q[4*i], &q[4*nbs[mu]]);
                            K[3*i + mu] = lp094_K_eq(cmode, r, c_e);
                        }
                    }
                }
            }
        }
        skyrme_eval_and_grad(L, cmode, r, w2, e4, Kvac, evac, q, K, gq, 0, NULL, NULL, NULL, NULL, NULL, NULL, NULL);
        double gv = 0.0;
        for (int k = 0; k < 4 * N; ++k) gv += vel[k] * gq[k];
        if (gv > 0.0) memset(vel, 0, sizeof(double) * (size_t)(4 * N));
        for (int i = 0; i < N; ++i) {
            double n2 = 0.0;
            for (int a = 0; a < 4; ++a) {
                vel[4*i+a] = 0.85 * vel[4*i+a] - dt * gq[4*i+a];
                q[4*i+a] += vel[4*i+a];
                n2 += q[4*i+a] * q[4*i+a];
            }
            double inv = 1.0 / sqrt(n2);
            for (int a = 0; a < 4; ++a) q[4*i+a] *= inv;
        }
    }
    /* Final exact K_e equilibration + steepest-descent hold test */
    double E_hold0 = 0.0, E_hold1 = 0.0;
    for (int st = 0; st <= n_hold; ++st) {
        for (int x = 0; x < L; ++x) {
            int xp=(x+1==L)?0:x+1;
            for (int y = 0; y < L; ++y) {
                int yp=(y+1==L)?0:y+1;
                for (int z = 0; z < L; ++z) {
                    int zp=(z+1==L)?0:z+1;
                    int i = idx3(x,y,z,L,L);
                    int nbs[3] = {idx3(xp,y,z,L,L), idx3(x,yp,z,L,L), idx3(x,y,zp,L,L)};
                    for (int mu = 0; mu < 3; ++mu) {
                        double c_e = 1.0 - w2 * qdist2_half(&q[4*i], &q[4*nbs[mu]]);
                        K[3*i + mu] = lp094_K_eq(cmode, r, c_e);
                    }
                }
            }
        }
        int do_eval = (st == 0 || st == n_hold);
        skyrme_eval_and_grad(L, cmode, r, w2, e4, Kvac, evac, q, K, gq, do_eval, &E2, &E4, &D_clr, E2d, E4d, &min_K, &rel_gap);
        if (st == 0) E_hold0 = E2 + E4;
        if (st == n_hold) { E_hold1 = E2 + E4; break; }
        for (int i = 0; i < N; ++i) {
            double n2 = 0.0;
            for (int a = 0; a < 4; ++a) { q[4*i+a] -= 0.5 * dt * gq[4*i+a]; n2 += q[4*i+a]*q[4*i+a]; }
            double inv = 1.0 / sqrt(n2);
            for (int a = 0; a < 4; ++a) q[4*i+a] *= inv;
        }
    }

    /* 4-diagonal Kuhn-simplex topological degree & admissibility check */
    static const int perms[6][3] = {{0,1,2},{0,2,1},{1,0,2},{1,2,0},{2,0,1},{2,1,0}};
    /* 4 cube body diagonals: flip signs along (0,0,0), (1,0,0), (0,1,0), (0,0,1) */
    static const int diag_flip[4][3] = {{0,0,0},{1,0,0},{0,1,0},{0,0,1}};
    /* Generic off-axis S^3 targets (strictly interior to simplices, avoiding pole-boundary degeneracies) */
    static const double targets[2][4] = {{0.0, 0.6, 0.8, 0.0}, {-0.2, 0.4, -0.4, 0.8}};
    int B_diags[4] = {0, 0, 0, 0};
    int B_tgt2 = 0;
    double min_admiss = 1.0;

    for (int dg = 0; dg < 4; ++dg) {
        int bsum = 0, bsum2 = 0;
        int fx = diag_flip[dg][0], fy = diag_flip[dg][1], fz = diag_flip[dg][2];
        int parity_flip = ((fx + fy + fz) & 1) ? -1 : 1;
        for (int x = 0; x < L; ++x)
            for (int y = 0; y < L; ++y)
                for (int z = 0; z < L; ++z) {
                    int v[4][3];
                    for (int p = 0; p < 6; ++p) {
                        int sgn_p = ((p == 0 || p == 3 || p == 4) ? 1 : -1) * parity_flip;
                        int cx = x + fx, cy = y + fy, cz = z + fz;
                        v[0][0] = cx % L; v[0][1] = cy % L; v[0][2] = cz % L;
                        for (int step = 0; step < 3; ++step) {
                            int ax = perms[p][step];
                            if (ax == 0) cx += (fx ? -1 : 1);
                            else if (ax == 1) cy += (fy ? -1 : 1);
                            else cz += (fz ? -1 : 1);
                            v[step+1][0] = (cx + L) % L;
                            v[step+1][1] = (cy + L) % L;
                            v[step+1][2] = (cz + L) % L;
                        }
                        const double *q0 = &q[4*idx3(v[0][0],v[0][1],v[0][2],L,L)];
                        const double *q1 = &q[4*idx3(v[1][0],v[1][1],v[1][2],L,L)];
                        const double *q2 = &q[4*idx3(v[2][0],v[2][1],v[2][2],L,L)];
                        const double *q3 = &q[4*idx3(v[3][0],v[3][1],v[3][2],L,L)];
                        /* Check simplex admissibility across ALL 4 cube diagonals */
                        const double *qs[4] = {q0, q1, q2, q3};
                        for (int a = 0; a < 4; ++a)
                            for (int b = a + 1; b < 4; ++b) {
                                double dp = qs[a][0]*qs[b][0]+qs[a][1]*qs[b][1]+qs[a][2]*qs[b][2]+qs[a][3]*qs[b][3];
                                if (dp < min_admiss) min_admiss = dp;
                            }
                        bsum += sgn_p * tet_covers_target(q0, q1, q2, q3, targets[0]);
                        if (dg == 0) bsum2 += sgn_p * tet_covers_target(q0, q1, q2, q3, targets[1]);
                    }
                }
        B_diags[dg] = bsum;
        if (dg == 0) B_tgt2 = bsum2;
    }

    /* R_90 total-energy radius (E2 + E4) & exact nonlinear living-envelope metric/dilation derivatives */
    double E_tot = E2 + E4;
    double *u_arr = (double *)malloc(sizeof(double) * (size_t)(3 * N));
    double *rad_e = (double *)calloc((size_t)L, sizeof(double));
    static const int r_pmu[3] = {0, 0, 1};
    static const int r_pnu[3] = {1, 2, 2};
    const double r_wpair = 0.25 * e4;
    for (int x = 0; x < L; ++x) {
        int xm=(x==0)?L-1:x-1, xp=(x+1==L)?0:x+1;
        for (int y = 0; y < L; ++y) {
            int ym=(y==0)?L-1:y-1, yp=(y+1==L)?0:y+1;
            for (int z = 0; z < L; ++z) {
                int zm=(z==0)?L-1:z-1, zp=(z+1==L)?0:z+1;
                int i = idx3(x,y,z,L,L);
                int nbs[3] = {idx3(xp,y,z,L,L), idx3(x,yp,z,L,L), idx3(x,y,zp,L,L)};
                int nb6[6] = {idx3(xm,y,z,L,L), idx3(xp,y,z,L,L), idx3(x,ym,z,L,L), idx3(x,yp,z,L,L), idx3(x,y,zm,L,L), idx3(x,y,zp,L,L)};
                double rsite = sqrt(((double)x-c0)*((double)x-c0)+((double)y-c0)*((double)y-c0)+((double)z-c0)*((double)z-c0));
                int rb = (int)floor(rsite); if (rb >= L) rb = L - 1;
                for (int mu = 0; mu < 3; ++mu) {
                    double u_e = w2 * qdist2_half(&q[4*i], &q[4*nbs[mu]]);
                    u_arr[3*i + mu] = u_e;
                    double Kv = K[3*i + mu];
                    rad_e[rb] += lp094_phi(cmode, r, Kv) - Kv * (1.0 - u_e) - evac;
                }
                const double *qx = &q[4*i];
                for (int p = 0; p < 3; ++p) {
                    int mu = r_pmu[p], nu = r_pnu[p];
                    for (int sm = 0; sm < 2; ++sm)
                        for (int sn = 0; sn < 2; ++sn)
                            rad_e[rb] += r_wpair * skyrme_corner_chordal_sq(qx, &q[4*nb6[2*mu+sm]], &q[4*nb6[2*nu+sn]]);
                }
            }
        }
    }
    double cum = 0.0, R90 = (double)L;
    for (int rb = 0; rb < L; ++rb) {
        cum += rad_e[rb];
        if (cum >= 0.90 * E_tot) { R90 = (double)rb + 0.5; break; }
    }

    /* Exact numerical derivatives of E_zeta(s, lam) at (1, 1) for zeta = 0 (Z=1 minimal) & zeta = 1 (Z=s weighted) */
    double eps = 1e-5;
    double Es_p[2] = {0,0}, Es_m[2] = {0,0}, El_p[2] = {0,0}, El_m[2] = {0,0};
    for (int zi = 0; zi < 2; ++zi) {
        double zt = (double)zi;
        double sp = 1.0 + eps, sm = 1.0 - eps;
        double sE2_sp = 0.0, sE2_sm = 0.0, sE2_lp = 0.0, sE2_lm = 0.0;
        for (int e = 0; e < 3 * N; ++e) {
            double u = u_arr[e];
            double Kp, Km, Klp, Klm;
            double cp = 1.0 - sp * u, cm = 1.0 - sm * u;
            double clp = 1.0 - u / (sp * sp), clm = 1.0 - u / (sm * sm);
            Kp = lp094_K_eq(cmode, r, cp); Km = lp094_K_eq(cmode, r, cm);
            Klp = lp094_K_eq(cmode, r, clp); Klm = lp094_K_eq(cmode, r, clm);
            sE2_sp  += lp094_phi(cmode, r, Kp)  - Kp * cp  - evac;
            sE2_sm  += lp094_phi(cmode, r, Km)  - Km * cm  - evac;
            sE2_lp  += lp094_phi(cmode, r, Klp) - Klp * clp - evac;
            sE2_lm  += lp094_phi(cmode, r, Klm) - Klm * clm - evac;
        }
        Es_p[zi] = pow(sp, zt - 1.0) * sE2_sp + pow(sp, zt + 1.0) * E4;
        Es_m[zi] = pow(sm, zt - 1.0) * sE2_sm + pow(sm, zt + 1.0) * E4;
        El_p[zi] = (sp * sp * sp) * sE2_lp + E4 / sp;
        El_m[zi] = (sm * sm * sm) * sE2_lm + E4 / sm;
    }
    double Q0 = (Es_p[0] - Es_m[0]) / (2.0 * eps);
    double Q1 = (Es_p[1] - Es_m[1]) / (2.0 * eps);
    double Dlam = (El_p[0] - El_m[0]) / (2.0 * eps);

    out_diag[0]  = E_tot;
    out_diag[1]  = E2;
    out_diag[2]  = E4;
    out_diag[3]  = D_clr;
    out_diag[4]  = (E4 - D_clr) / E_tot;       /* honest normalized discrete virial residual! */
    out_diag[5]  = Q0 / E_tot;                 /* Z=1 minimal active coupling (~0.5 + 0.5*virial_res) */
    out_diag[6]  = Q1 / E_tot;                 /* Z=s weighted active coupling (~1.5 + 0.5*virial_res) */
    out_diag[7]  = fabs((Q1 - Q0) - E_tot) / E_tot;
    out_diag[8]  = fabs((2.0 * Q0 - E_tot) + Dlam) / E_tot;      /* Astra nonlinear envelope identity err (zeta=0)! */
    out_diag[9]  = fabs((2.0 * Q1 - 3.0 * E_tot) + Dlam) / E_tot; /* Astra nonlinear envelope identity err (zeta=1)! */
    out_diag[10] = (double)B_diags[0];
    out_diag[11] = (double)((B_diags[0]==B_diags[1] && B_diags[1]==B_diags[2] && B_diags[2]==B_diags[3] && B_diags[0]==B_tgt2) ? 1 : 0);
    out_diag[12] = min_admiss;
    out_diag[13] = R90;
    out_diag[14] = fabs(E_hold1 - E_hold0) / E_tot;
    out_diag[15] = min_K / Kvac;
    out_diag[16] = rel_gap;
    out_diag[17] = (E4d[0] - E2d[0]) / E_tot; /* directional stress anisotropy x */
    out_diag[18] = (E4d[1] - E2d[1]) / E_tot; /* y */
    out_diag[19] = (E4d[2] - E2d[2]) / E_tot; /* z */
    out_diag[20] = Kvac;
    out_diag[21] = Dlam / E_tot;
    out_diag[22] = (double)B_tgt2;
    out_diag[23] = 0.0;

    free(q); free(K); free(gq); free(vel); free(u_arr); free(rad_e);
}

/* ============================================================================
 * 10. Pillar III (H7, H8a, H8b): Autonomous 3D Conservative Spin(3) + Dynamical
 *     Living-Bond (K_e, Pi_e) Evolution via Translation-Equivariant Cartesian
 *     Rodrigues-Yoshida-4 Splitting, with EVERY-STEP Spectral & Pole Accounting!
 * ============================================================================ */
/* Exact CB-006 calibrated nonlinear Bessel U_CLR(K) (direction-major K3[d*N + i]):
 *   U_CLR(K) = sum_e U_loc(K_e; K_eq, c_inf) - 0.5*g_b*sum_e dK_e^2 - 1.5*g_s*sum_i s_i^2 + 1.5*k_s*sum_<ij>(s_j - s_i)^2
 * where s_i = (1/6) sum_{e ni i} (K_e - K_eq). Zero mallocs using caller scratch s_buf, lap_buf! */
static void uclr_bessel_grad_and_E(
    int L, double K_eq, double c_inf, double g_b, double g_s, double k_s,
    const double *K3, double *s_buf, double *lap_buf, double *gU_out, double *U_out, int eval_Uloc
) {
    const int N = L * L * L;
    for (int x = 0; x < L; ++x) {
        int xm=(x==0)?L-1:x-1;
        for (int y = 0; y < L; ++y) {
            int ym=(y==0)?L-1:y-1;
            for (int z = 0; z < L; ++z) {
                int zm=(z==0)?L-1:z-1;
                int i=idx3(x,y,z,L,L), imx=idx3(xm,y,z,L,L), imy=idx3(x,ym,z,L,L), imz=idx3(x,y,zm,L,L);
                double sm = (K3[i]-K_eq) + (K3[imx]-K_eq)
                          + (K3[N+i]-K_eq) + (K3[N+imy]-K_eq)
                          + (K3[2*N+i]-K_eq) + (K3[2*N+imz]-K_eq);
                s_buf[i] = sm * (1.0 / 6.0);
            }
        }
    }
    double U_grad = 0.0, U_s2 = 0.0;
    for (int x = 0; x < L; ++x) {
        int xm=(x==0)?L-1:x-1, xp=(x+1==L)?0:x+1;
        for (int y = 0; y < L; ++y) {
            int ym=(y==0)?L-1:y-1, yp=(y+1==L)?0:y+1;
            for (int z = 0; z < L; ++z) {
                int zm=(z==0)?L-1:z-1, zp=(z+1==L)?0:z+1;
                int i=idx3(x,y,z,L,L);
                double sc = s_buf[i];
                double sxp=s_buf[idx3(xp,y,z,L,L)], sxm=s_buf[idx3(xm,y,z,L,L)];
                double syp=s_buf[idx3(x,yp,z,L,L)], sym=s_buf[idx3(x,ym,z,L,L)];
                double szp=s_buf[idx3(x,y,zp,L,L)], szm=s_buf[idx3(x,y,zm,L,L)];
                lap_buf[i] = 6.0 * sc - (sxp + sxm + syp + sym + szp + szm);
                if (U_out) {
                    U_s2 += sc * sc;
                    double dx=sxp-sc, dy=syp-sc, dz=szp-sc;
                    U_grad += dx*dx + dy*dy + dz*dz;
                }
            }
        }
    }
    double U_loc_tot = 0.0, U_b2 = 0.0;
    for (int x = 0; x < L; ++x) {
        int xp=(x+1==L)?0:x+1;
        for (int y = 0; y < L; ++y) {
            int yp=(y+1==L)?0:y+1;
            for (int z = 0; z < L; ++z) {
                int zp=(z+1==L)?0:z+1;
                int i=idx3(x,y,z,L,L);
                int nbs[3] = {idx3(xp,y,z,L,L), idx3(x,yp,z,L,L), idx3(x,y,zp,L,L)};
                double c_i = -0.5 * g_s * s_buf[i] + 0.5 * k_s * lap_buf[i];
                for (int d = 0; d < 3; ++d) {
                    int e = d * N + i;
                    double ke = K3[e], dk = ke - K_eq;
                    int j = nbs[d];
                    double c_j = -0.5 * g_s * s_buf[j] + 0.5 * k_s * lap_buf[j];
                    if (gU_out) gU_out[e] = (bessel_F_U1(ke) - c_inf) - g_b * dk + c_i + c_j;
                    if (U_out) {
                        U_b2 += dk * dk;
                        if (eval_Uloc) U_loc_tot += bessel_U_loc(ke, K_eq, c_inf);
                    }
                }
            }
        }
    }
    if (U_out) *U_out = U_loc_tot - 0.5 * g_b * U_b2 - 1.5 * g_s * U_s2 + 1.5 * k_s * U_grad;
}

void eval_spin_uclr_grad(
    int L, double K_eq, double c_inf, double g_b, double g_s, double k_s,
    const double *K3, double *U_out, double *gU_out
) {
    const int N = L * L * L;
    double *s_buf = (double *)malloc(sizeof(double) * (size_t)N);
    double *lap_buf = (double *)malloc(sizeof(double) * (size_t)N);
    uclr_bessel_grad_and_E(L, K_eq, c_inf, g_b, g_s, k_s, K3, s_buf, lap_buf, gU_out, U_out, 1);
    free(s_buf); free(lap_buf);
}

/* Continuous exact Poisson time-derivative dP_y/dt = {P_tot, H} on nonlinear Spin(3) + (K, Pi) */
void eval_spin_closed_Pdot_residual(
    int L, int n_flav, double K_eq, double c_inf, double g_b, double g_s, double k_s, double m_K,
    double J_par, double J_perp, const double *D_z_flav,
    const double *SA, const double *SB, const double *K3, const double *Pi3,
    double *P_tot_out, double *Pdot_spin_out, double *Pdot_bond_out, double *Pdot_tot_out
) {
    const int N = L * L * L, M3 = 3 * N;
    const double invK = 1.0 / K_eq;
    double *Dy = (double *)malloc(sizeof(double) * (size_t)(L * L));
    build_spec_D_mat(L, Dy);
    double *Kx = (double *)malloc(sizeof(double) * (size_t)N);
    double *Ky = (double *)malloc(sizeof(double) * (size_t)N);
    double *Kz = (double *)malloc(sizeof(double) * (size_t)N);
    double *Ss = (double *)malloc(sizeof(double) * (size_t)N);
    double *s_buf = (double *)malloc(sizeof(double) * (size_t)N);
    double *lap_buf = (double *)malloc(sizeof(double) * (size_t)N);
    double *gK = (double *)malloc(sizeof(double) * (size_t)M3);
    double *uA = (double *)malloc(sizeof(double) * (size_t)N);
    double *vA = (double *)malloc(sizeof(double) * (size_t)N);
    double *uB = (double *)malloc(sizeof(double) * (size_t)N);
    double *vB = (double *)malloc(sizeof(double) * (size_t)N);
    double *duA = (double *)malloc(sizeof(double) * (size_t)N);
    double *dvA = (double *)malloc(sizeof(double) * (size_t)N);
    double *duB = (double *)malloc(sizeof(double) * (size_t)N);
    double *dvB = (double *)malloc(sizeof(double) * (size_t)N);
    double *tmp = (double *)malloc(sizeof(double) * (size_t)N);
    double *dK_t = (double *)malloc(sizeof(double) * (size_t)N);

    for (int i = 0; i < N; ++i) { Kx[i]=K3[i]*invK; Ky[i]=K3[N+i]*invK; Kz[i]=K3[2*N+i]*invK; }
    for (int x = 0; x < L; ++x) {
        int xm=(x==0)?L-1:x-1;
        for (int y = 0; y < L; ++y) {
            int ym=(y==0)?L-1:y-1;
            for (int z = 0; z < L; ++z) {
                int zm=(z==0)?L-1:z-1;
                int i=idx3(x,y,z,L,L);
                Ss[i] = (Kx[i]+Kx[idx3(xm,y,z,L,L)]+Ky[i]+Ky[idx3(x,ym,z,L,L)]+Kz[i]+Kz[idx3(x,y,zm,L,L)]) / 6.0;
            }
        }
    }
    uclr_bessel_grad_and_E(L, K_eq, c_inf, g_b, g_s, k_s, K3, s_buf, lap_buf, gK, NULL, 0);
    double P_spin = 0.0, Pdot_spin = 0.0;
    for (int fl = 0; fl < n_flav; ++fl) {
        const double *sa = &SA[fl*3*N], *sb = &SB[fl*3*N];
        bilayer_accum_g_and_E(L, K3, K_eq, sa, sb, J_par, J_perp, D_z_flav[fl], 0, gK, NULL);
        for (int x = 0; x < L; ++x)
            for (int y = 0; y < L; ++y)
                for (int z = 0; z < L; ++z) {
                    int i = idx3(x,y,z,L,L);
                    double dA[3], dB[3];
                    bilayer_site_Sdot(x, y, z, L, L, L, sa, sb, Kx, Ky, Kz, Ss, J_par, J_perp, D_z_flav[fl], 0, dA, dB);
                    /* Exact chain rule on Lambert coordinates u = f*Sx, v = f*Sy (f = sqrt(2/(1+Sz))) */
                    const double *a=&sa[3*i], *b=&sb[3*i];
                    double pA = 1.0 + a[2], fA = sqrt(2.0 / pA);
                    uA[i] = fA * a[0]; vA[i] = fA * a[1];
                    double dfA = -0.5 * fA * dA[2] / pA;
                    duA[i] = fA * dA[0] + dfA * a[0];
                    dvA[i] = fA * dA[1] + dfA * a[1];
                    double pB = 1.0 - b[2], fB = sqrt(2.0 / pB);
                    uB[i] = fB * b[1]; vB[i] = fB * b[0];
                    double dfB = +0.5 * fB * dB[2] / pB;
                    duB[i] = fB * dB[1] + dfB * b[1];
                    dvB[i] = fB * dB[0] + dfB * b[0];
                }
        /* P_spin = <uA, Dy vA> + <uB, Dy vB>; dP_spin/dt = <duA, Dy vA> + <uA, Dy dvA> + <duB, Dy vB> + <uB, Dy dvB> */
        apply_D_axis1(L, L, L, Dy, vA, tmp);
        for (int i = 0; i < N; ++i) { P_spin += uA[i]*tmp[i]; Pdot_spin += duA[i]*tmp[i]; }
        apply_D_axis1(L, L, L, Dy, dvA, tmp);
        for (int i = 0; i < N; ++i) Pdot_spin += uA[i]*tmp[i];
        apply_D_axis1(L, L, L, Dy, vB, tmp);
        for (int i = 0; i < N; ++i) { P_spin += uB[i]*tmp[i]; Pdot_spin += duB[i]*tmp[i]; }
        apply_D_axis1(L, L, L, Dy, dvB, tmp);
        for (int i = 0; i < N; ++i) Pdot_spin += uB[i]*tmp[i];
    }
    /* P_bond = -<Pi, Dy dK>; dP_bond/dt = -<Pi_dot, Dy dK> - <Pi, Dy (Pi/m_K)> = <gK, Dy dK> (since <Pi, Dy Pi>=0!) */
    double P_bond = 0.0, Pdot_bond = 0.0;
    for (int d = 0; d < 3; ++d) {
        for (int i = 0; i < N; ++i) dK_t[i] = K3[d*N + i] - K_eq;
        apply_D_axis1(L, L, L, Dy, dK_t, tmp);
        for (int i = 0; i < N; ++i) {
            P_bond    -= Pi3[d*N + i] * tmp[i];
            Pdot_bond += gK[d*N + i]  * tmp[i];
        }
    }
    (void)m_K;
    *P_tot_out = P_spin + P_bond;
    *Pdot_spin_out = Pdot_spin;
    *Pdot_bond_out = Pdot_bond;
    *Pdot_tot_out = Pdot_spin + Pdot_bond;

    free(Dy); free(Kx); free(Ky); free(Kz); free(Ss); free(s_buf); free(lap_buf); free(gK);
    free(uA); free(vA); free(uB); free(vB); free(duA); free(dvA); free(duB); free(dvB); free(tmp); free(dK_t);
}

/* Exact spectral occupancy along y using caller-hoisted (ct, st) trig tables */
static void spec_occ_y_3d_tab(int L, const double *f, const double *c_tab, const double *s_tab,
                              double *nyq_out, double *hi_out) {
    const int half = L / 2, hi_cut = L / 4;
    double tot = 0.0, nyq = 0.0, hi = 0.0;
    for (int x = 0; x < L; ++x)
        for (int z = 0; z < L; ++z)
            for (int m = 0; m <= half; ++m) {
                double r = 0.0, ii = 0.0;
                const double *ct = &c_tab[m * L], *st = &s_tab[m * L];
                for (int y = 0; y < L; ++y) {
                    double v = f[(x * L + y) * L + z];
                    r += v * ct[y]; ii -= v * st[y];
                }
                double p = r * r + ii * ii;
                double w = (m == 0 || m == half) ? 1.0 : 2.0;
                if (m > 0) tot += w * p;
                if (m == half) nyq += p;
                if (m >= hi_cut) hi += w * p;
            }
    *nyq_out = (tot > 1e-30) ? (nyq / tot) : 0.0;
    *hi_out  = (tot > 1e-30) ? (hi / tot)  : 0.0;
}

/* Exact 1D-along-y orthogonal spectral partition of Lambert spin momentum <u, Dy v> using hoisted tables */
static void lambert_partitioned_mom_y_tab(
    int L, const double *uA, const double *vA, const double *uB, const double *vB,
    const double *ct, const double *st, const int *mode_mask,
    double *P_pulse_out, double *P_comp_out, double *nyq_out, double *hi_out
) {
    const int half = L / 2, hi_cut = L / 4;
    const double scale = 2.0 * M_PI / (double)L, invL = 1.0 / (double)L;
    double Pp = 0.0, Pc = 0.0, tot = 0.0, nyq = 0.0, hi = 0.0;
    for (int x = 0; x < L; ++x)
        for (int z = 0; z < L; ++z)
            for (int m = 0; m <= half; ++m) {
                double uAr=0, uAi=0, vAr=0, vAi=0, uBr=0, uBi=0, vBr=0, vBi=0;
                const double *c = &ct[m * L], *s = &st[m * L];
                for (int y = 0; y < L; ++y) {
                    int idx = (x * L + y) * L + z;
                    double cc = c[y], ss = s[y];
                    uAr += uA[idx]*cc; uAi -= uA[idx]*ss;
                    vAr += vA[idx]*cc; vAi -= vA[idx]*ss;
                    uBr += uB[idx]*cc; uBi -= uB[idx]*ss;
                    vBr += vB[idx]*cc; vBi -= vB[idx]*ss;
                }
                double powm = (uAr*uAr + uAi*uAi + vAr*vAr + vAi*vAi + uBr*uBr + uBi*uBi + vBr*vBr + vBi*vBi);
                double w = (m == 0 || m == half) ? 1.0 : 2.0;
                if (m > 0) tot += w * powm;
                if (m == half) nyq += powm;
                if (m >= hi_cut) hi += w * powm;
                if (m >= 1 && m < half) {
                    double km = scale * (double)m;
                    double pm = 2.0 * invL * km * ((uAi * vAr - uAr * vAi) + (uBi * vBr - uBr * vBi));
                    if (mode_mask && mode_mask[m]) Pp += pm;
                    else Pc += pm;
                }
            }
    *P_pulse_out = Pp;
    *P_comp_out = Pc;
    *nyq_out = (tot > 1e-30) ? (nyq / tot) : 0.0;
    *hi_out  = (tot > 1e-30) ? (hi / tot)  : 0.0;
}

static void closed_spin_S2_step(
    int L, int n_flav, double K_eq, double c_inf, double g_b, double g_s, double k_s, double m_K,
    double J_par, double J_perp, const double *D_z_flav,
    double *SA, double *SB, double *K3, double *Pi3,
    double *s_buf, double *lap_buf, double *gU, double *ep_site, double h
) {
    const int N = L * L * L;
    const int M3 = 3 * N;
    const double h2 = 0.5 * h;
    const double invK = 1.0 / K_eq;

    /* 1. V_U(h/2) */
    uclr_bessel_grad_and_E(L, K_eq, c_inf, g_b, g_s, k_s, K3, s_buf, lap_buf, gU, NULL, 0);
    for (int e = 0; e < M3; ++e) Pi3[e] -= h2 * gU[e];
    /* 2. T_K(h/2) */
    for (int e = 0; e < M3; ++e) K3[e] += h2 * Pi3[e] / m_K;

    /* 3. F_aniso(h/2) */
    for (int fl = 0; fl < n_flav; ++fl) {
        double Dz = D_z_flav[fl];
        if (Dz == 0.0) continue;
        double *sa = &SA[fl * 3 * N], *sb = &SB[fl * 3 * N];
        for (int i = 0; i < N; ++i) {
            rot_axis_inplace(&sa[3*i], Dz * sa[3*i+2], 2, h2);
            rot_axis_inplace(&sb[3*i], Dz * sb[3*i+2], 2, h2);
        }
    }
    /* 4. F_comp(x, y, z; h/2) with exact matching Pi3 kick */
    for (int ax = 0; ax < 3; ++ax) {
        for (int x = 0; x < L; ++x) {
            int xm=(x==0)?L-1:x-1, xp=(x+1==L)?0:x+1;
            for (int y = 0; y < L; ++y) {
                int ym=(y==0)?L-1:y-1, yp=(y+1==L)?0:y+1;
                for (int z = 0; z < L; ++z) {
                    int zm=(z==0)?L-1:z-1, zp=(z+1==L)?0:z+1;
                    int i=idx3(x,y,z,L,L), imx=idx3(xm,y,z,L,L), ipx=idx3(xp,y,z,L,L);
                    int imy=idx3(x,ym,z,L,L), ipy=idx3(x,yp,z,L,L), imz=idx3(x,y,zm,L,L), ipz=idx3(x,y,zp,L,L);
                    double sxp=K3[i]*invK, sxm=K3[imx]*invK, syp=K3[N+i]*invK, sym=K3[N+imy]*invK, szp=K3[2*N+i]*invK, szm=K3[2*N+imz]*invK;
                    double gx=0.0, gy=0.0, gz=0.0;
                    for (int fl = 0; fl < n_flav; ++fl) {
                        double *sa = &SA[fl * 3 * N], *sb = &SB[fl * 3 * N];
                        double a0 = sa[3*i+ax], b0 = sb[3*i+ax];
                        double wA = J_par*(sxp*sa[3*ipx+ax] + sxm*sa[3*imx+ax] + syp*sa[3*ipy+ax] + sym*sa[3*imy+ax] + szp*sa[3*ipz+ax] + szm*sa[3*imz+ax]);
                        double wB = J_par*(sxp*sb[3*ipx+ax] + sxm*sb[3*imx+ax] + syp*sb[3*ipy+ax] + sym*sb[3*imy+ax] + szp*sb[3*ipz+ax] + szm*sb[3*imz+ax]);
                        rot_axis_inplace(&sa[3*i], wA, ax, h2);
                        rot_axis_inplace(&sb[3*i], wB, ax, h2);
                        gx += J_par * invK * (2.0/3.0 - a0*sa[3*ipx+ax] - b0*sb[3*ipx+ax]);
                        gy += J_par * invK * (2.0/3.0 - a0*sa[3*ipy+ax] - b0*sb[3*ipy+ax]);
                        gz += J_par * invK * (2.0/3.0 - a0*sa[3*ipz+ax] - b0*sb[3*ipz+ax]);
                    }
                    Pi3[i]       -= h2 * gx;
                    Pi3[N + i]   -= h2 * gy;
                    Pi3[2*N + i] -= h2 * gz;
                }
            }
        }
    }
    /* 5. F_perp(h) */
    for (int x = 0; x < L; ++x) {
        int xm=(x==0)?L-1:x-1;
        for (int y = 0; y < L; ++y) {
            int ym=(y==0)?L-1:y-1;
            for (int z = 0; z < L; ++z) {
                int zm=(z==0)?L-1:z-1;
                int i=idx3(x,y,z,L,L), imx=idx3(xm,y,z,L,L), imy=idx3(x,ym,z,L,L), imz=idx3(x,y,zm,L,L);
                double si = (K3[i]+K3[imx]+K3[N+i]+K3[N+imy]+K3[2*N+i]+K3[2*N+imz]) * (invK / 6.0);
                double Pl = J_perp * si;
                double ep = 0.0;
                for (int fl = 0; fl < n_flav; ++fl) {
                    double *sa = &SA[fl * 3 * N], *sb = &SB[fl * 3 * N];
                    double sx = sa[3*i+0]+sb[3*i+0], sy = sa[3*i+1]+sb[3*i+1], sz = sa[3*i+2]+sb[3*i+2];
                    ep += 0.5 * J_perp * (sx*sx + sy*sy + sz*sz);
                    rodrigues_inplace(&sa[3*i], -Pl*sx, -Pl*sy, -Pl*sz, h);
                    rodrigues_inplace(&sb[3*i], -Pl*sx, -Pl*sy, -Pl*sz, h);
                }
                ep_site[i] = ep * (invK / 6.0);
            }
        }
    }
    for (int x = 0; x < L; ++x) {
        int xp=(x+1==L)?0:x+1;
        for (int y = 0; y < L; ++y) {
            int yp=(y+1==L)?0:y+1;
            for (int z = 0; z < L; ++z) {
                int zp=(z+1==L)?0:z+1;
                int i=idx3(x,y,z,L,L);
                Pi3[i]       -= h * (ep_site[i] + ep_site[idx3(xp,y,z,L,L)]);
                Pi3[N + i]   -= h * (ep_site[i] + ep_site[idx3(x,yp,z,L,L)]);
                Pi3[2*N + i] -= h * (ep_site[i] + ep_site[idx3(x,y,zp,L,L)]);
            }
        }
    }
    /* 6. F_comp(z, y, x; h/2) */
    for (int ax = 2; ax >= 0; --ax) {
        for (int x = 0; x < L; ++x) {
            int xm=(x==0)?L-1:x-1, xp=(x+1==L)?0:x+1;
            for (int y = 0; y < L; ++y) {
                int ym=(y==0)?L-1:y-1, yp=(y+1==L)?0:y+1;
                for (int z = 0; z < L; ++z) {
                    int zm=(z==0)?L-1:z-1, zp=(z+1==L)?0:z+1;
                    int i=idx3(x,y,z,L,L), imx=idx3(xm,y,z,L,L), ipx=idx3(xp,y,z,L,L);
                    int imy=idx3(x,ym,z,L,L), ipy=idx3(x,yp,z,L,L), imz=idx3(x,y,zm,L,L), ipz=idx3(x,y,zp,L,L);
                    double sxp=K3[i]*invK, sxm=K3[imx]*invK, syp=K3[N+i]*invK, sym=K3[N+imy]*invK, szp=K3[2*N+i]*invK, szm=K3[2*N+imz]*invK;
                    double gx=0.0, gy=0.0, gz=0.0;
                    for (int fl = 0; fl < n_flav; ++fl) {
                        double *sa = &SA[fl * 3 * N], *sb = &SB[fl * 3 * N];
                        double a0 = sa[3*i+ax], b0 = sb[3*i+ax];
                        double wA = J_par*(sxp*sa[3*ipx+ax] + sxm*sa[3*imx+ax] + syp*sa[3*ipy+ax] + sym*sa[3*imy+ax] + szp*sa[3*ipz+ax] + szm*sa[3*imz+ax]);
                        double wB = J_par*(sxp*sb[3*ipx+ax] + sxm*sb[3*imx+ax] + syp*sb[3*ipy+ax] + sym*sb[3*imy+ax] + szp*sb[3*ipz+ax] + szm*sb[3*imz+ax]);
                        rot_axis_inplace(&sa[3*i], wA, ax, h2);
                        rot_axis_inplace(&sb[3*i], wB, ax, h2);
                        gx += J_par * invK * (2.0/3.0 - a0*sa[3*ipx+ax] - b0*sb[3*ipx+ax]);
                        gy += J_par * invK * (2.0/3.0 - a0*sa[3*ipy+ax] - b0*sb[3*ipy+ax]);
                        gz += J_par * invK * (2.0/3.0 - a0*sa[3*ipz+ax] - b0*sb[3*ipz+ax]);
                    }
                    Pi3[i]       -= h2 * gx;
                    Pi3[N + i]   -= h2 * gy;
                    Pi3[2*N + i] -= h2 * gz;
                }
            }
        }
    }
    /* 7. F_aniso(h/2) */
    for (int fl = 0; fl < n_flav; ++fl) {
        double Dz = D_z_flav[fl];
        if (Dz == 0.0) continue;
        double *sa = &SA[fl * 3 * N], *sb = &SB[fl * 3 * N];
        for (int i = 0; i < N; ++i) {
            rot_axis_inplace(&sa[3*i], Dz * sa[3*i+2], 2, h2);
            rot_axis_inplace(&sb[3*i], Dz * sb[3*i+2], 2, h2);
        }
    }
    /* 8. T_K(h/2) */
    for (int e = 0; e < M3; ++e) K3[e] += h2 * Pi3[e] / m_K;
    /* 9. V_U(h/2) */
    uclr_bessel_grad_and_E(L, K_eq, c_inf, g_b, g_s, k_s, K3, s_buf, lap_buf, gU, NULL, 0);
    for (int e = 0; e < M3; ++e) Pi3[e] -= h2 * gU[e];
}

/* Compute exact periodic circular energy centroid along y (strictly translation-invariant, zero antipodal bias) */
static void flavor_y_centroid_and_E(
    int L, const double *SA, const double *SB, double J_par, double J_perp, double D_z,
    double y_ref, double *E_out, double *dy_out
) {
    double Etot = 0.0, num_s = 0.0, num_c = 0.0;
    const double scale = 2.0 * M_PI / (double)L;
    for (int x = 0; x < L; ++x) {
        int xm=(x==0)?L-1:x-1, xp=(x+1==L)?0:x+1;
        for (int y = 0; y < L; ++y) {
            int ym=(y==0)?L-1:y-1, yp=(y+1==L)?0:y+1;
            double ang = scale * ((double)y - y_ref);
            double sy_w = sin(ang), cy_w = cos(ang);
            for (int z = 0; z < L; ++z) {
                int zm=(z==0)?L-1:z-1, zp=(z+1==L)?0:z+1;
                int i=idx3(x,y,z,L,L);
                int nbs[6] = {idx3(xp,y,z,L,L),idx3(xm,y,z,L,L),idx3(x,yp,z,L,L),idx3(x,ym,z,L,L),idx3(x,y,zp,L,L),idx3(x,y,zm,L,L)};
                const double *a = &SA[3*i], *b = &SB[3*i];
                double sx=a[0]+b[0], sy=a[1]+b[1], sz=a[2]+b[2];
                double ei = 0.5 * J_perp * (sx*sx + sy*sy + sz*sz)
                          + 0.5 * D_z * ((a[0]*a[0]+a[1]*a[1]) + (b[0]*b[0]+b[1]*b[1]));
                for (int d = 0; d < 6; ++d) {
                    const double *aj = &SA[3*nbs[d]], *bj = &SB[3*nbs[d]];
                    double dA = (a[0]-aj[0])*(a[0]-aj[0])+(a[1]-aj[1])*(a[1]-aj[1])+(a[2]-aj[2])*(a[2]-aj[2]);
                    double dB = (b[0]-bj[0])*(b[0]-bj[0])+(b[1]-bj[1])*(b[1]-bj[1])+(b[2]-bj[2])*(b[2]-bj[2]);
                    ei += 0.25 * J_par * (dA + dB);
                }
                Etot += ei;
                num_s += ei * sy_w;
                num_c += ei * cy_w;
            }
        }
    }
    *E_out = Etot;
    *dy_out = (Etot > 1e-30 && (num_s*num_s + num_c*num_c) > 1e-60) ? (atan2(num_s, num_c) / scale) : 0.0;
}

void run_spin_closed_y4_3d(
    int L, int n_flav, double K_eq, double c_inf, double g_b, double g_s, double k_s, double m_K,
    double J_par, double J_perp, const double *D_z_flav,
    const double *SA0, const double *SB0, const double *K0, const double *Pi0,
    const int *mode_mask, double yA_ref, double yB_ref,
    double dt, int n_steps, int order4,
    double *series_out, /* (n_steps + 1) x 18 */
    double *SA_end_out, double *SB_end_out, double *K_end_out, double *Pi_end_out
) {
    const int N = L * L * L, M3 = 3 * N, half = L / 2;
    const size_t spin_sz = sizeof(double) * (size_t)(n_flav * 3 * N);
    double *SA = (double *)malloc(spin_sz);
    double *SB = (double *)malloc(spin_sz);
    double *K3 = (double *)malloc(sizeof(double) * (size_t)M3);
    double *Pi3 = (double *)malloc(sizeof(double) * (size_t)M3);
    memcpy(SA, SA0, spin_sz);
    memcpy(SB, SB0, spin_sz);
    memcpy(K3, K0, sizeof(double) * (size_t)M3);
    memcpy(Pi3, Pi0, sizeof(double) * (size_t)M3);

    double *Dy = (double *)malloc(sizeof(double) * (size_t)(L * L));
    build_spec_D_mat(L, Dy);
    double *c_tab = (double *)malloc(sizeof(double) * (size_t)((half + 1) * L));
    double *s_tab = (double *)malloc(sizeof(double) * (size_t)((half + 1) * L));
    for (int m = 0; m <= half; ++m)
        for (int y = 0; y < L; ++y) {
            double ang = 2.0 * M_PI * (double)(m * y) / (double)L;
            c_tab[m * L + y] = cos(ang);
            s_tab[m * L + y] = sin(ang);
        }
    double *uA = (double *)malloc(sizeof(double) * (size_t)N);
    double *vA = (double *)malloc(sizeof(double) * (size_t)N);
    double *uB = (double *)malloc(sizeof(double) * (size_t)N);
    double *vB = (double *)malloc(sizeof(double) * (size_t)N);
    double *tmp = (double *)malloc(sizeof(double) * (size_t)N);
    double *dK_tmp = (double *)malloc(sizeof(double) * (size_t)N);
    double *s_buf = (double *)malloc(sizeof(double) * (size_t)N);
    double *lap_buf = (double *)malloc(sizeof(double) * (size_t)N);
    double *gU = (double *)malloc(sizeof(double) * (size_t)M3);
    double *ep_site = (double *)malloc(sizeof(double) * (size_t)N);

    const double w1 = 1.3512071919596577718181151794854;
    const double w0 = -1.7024143839193155436362303589708;

    #define RECORD_CLOSED_STEP(ST_IDX) do { \
        double *_row = &series_out[(ST_IDX) * 18]; \
        double _U = 0.0, _TK = 0.0, _Es = 0.0, _minK = K3[0], _max_ne = 0.0; \
        uclr_bessel_grad_and_E(L, K_eq, c_inf, g_b, g_s, k_s, K3, s_buf, lap_buf, NULL, &_U, 1); \
        for (int _e = 0; _e < M3; ++_e) { _TK += 0.5 * Pi3[_e] * Pi3[_e] / m_K; if (K3[_e] < _minK) _minK = K3[_e]; } \
        double _P_f0 = 0.0, _P_f1 = 0.0, _P_pulse = 0.0, _P_comp = 0.0; \
        double _s_nyq = 0.0, _s_hi = 0.0, _mpA = 2.0, _mpB = 2.0; \
        for (int _fl = 0; _fl < n_flav; ++_fl) { \
            double _ef = 0.0, _mpA_f = 2.0, _mpB_f = 2.0; \
            const double *_sa = &SA[_fl*3*N], *_sb = &SB[_fl*3*N]; \
            bilayer_accum_g_and_E(L, K3, K_eq, _sa, _sb, J_par, J_perp, D_z_flav[_fl], 0, NULL, &_ef); \
            _Es += _ef; \
            bilayer_lambert_uv(N, _sa, _sb, uA, vA, uB, vB, &_mpA_f, &_mpB_f); \
            if (_mpA_f < _mpA) _mpA = _mpA_f; \
            if (_mpB_f < _mpB) _mpB = _mpB_f; \
            double _pp = 0.0, _pc = 0.0, _ny = 0.0, _hi = 0.0; \
            lambert_partitioned_mom_y_tab(L, uA, vA, uB, vB, c_tab, s_tab, mode_mask, &_pp, &_pc, &_ny, &_hi); \
            if (_ny > _s_nyq) _s_nyq = _ny; \
            if (_hi > _s_hi)  _s_hi  = _hi; \
            if (_fl == 0) { _P_f0 = _pp + _pc; _P_pulse = _pp; _P_comp = _pc; } \
            else          { _P_f1 = _pp + _pc; } \
            for (int _i = 0; _i < N; ++_i) { \
                double _na = fabs(sqrt(_sa[3*_i]*_sa[3*_i]+_sa[3*_i+1]*_sa[3*_i+1]+_sa[3*_i+2]*_sa[3*_i+2]) - 1.0); \
                double _nb = fabs(sqrt(_sb[3*_i]*_sb[3*_i]+_sb[3*_i+1]*_sb[3*_i+1]+_sb[3*_i+2]*_sb[3*_i+2]) - 1.0); \
                if (_na > _max_ne) _max_ne = _na; if (_nb > _max_ne) _max_ne = _nb; \
            } \
        } \
        double _P_bond = 0.0, _dk_nyq = 0.0, _dk_hi = 0.0, _pi_nyq = 0.0, _pi_hi = 0.0; \
        for (int _d = 0; _d < 3; ++_d) { \
            for (int _i = 0; _i < N; ++_i) dK_tmp[_i] = K3[_d*N + _i] - K_eq; \
            apply_D_axis1(L, L, L, Dy, dK_tmp, tmp); \
            for (int _i = 0; _i < N; ++_i) _P_bond -= Pi3[_d*N + _i] * tmp[_i]; \
            double _ny1 = 0.0, _hi1 = 0.0, _ny2 = 0.0, _hi2 = 0.0; \
            spec_occ_y_3d_tab(L, dK_tmp, c_tab, s_tab, &_ny1, &_hi1); \
            spec_occ_y_3d_tab(L, &Pi3[_d*N], c_tab, s_tab, &_ny2, &_hi2); \
            if (_ny1 > _dk_nyq) _dk_nyq = _ny1; if (_hi1 > _dk_hi) _dk_hi = _hi1; \
            if (_ny2 > _pi_nyq) _pi_nyq = _ny2; if (_hi2 > _pi_hi) _pi_hi = _hi2; \
        } \
        double _E0c = 0.0, _dyA = 0.0, _E1c = 0.0, _dyB = 0.0; \
        if (n_flav >= 2) { \
            flavor_y_centroid_and_E(L, &SA[0],   &SB[0],   J_par, J_perp, D_z_flav[0], yA_ref, &_E0c, &_dyA); \
            flavor_y_centroid_and_E(L, &SA[3*N], &SB[3*N], J_par, J_perp, D_z_flav[1], yB_ref, &_E1c, &_dyB); \
        } \
        _row[0]  = (double)(ST_IDX) * dt; \
        _row[1]  = _Es + _U + _TK; \
        _row[2]  = _P_f0; \
        _row[3]  = _P_f1; \
        _row[4]  = _P_bond; \
        _row[5]  = _P_pulse; \
        _row[6]  = _P_comp; \
        _row[7]  = _dyA; \
        _row[8]  = _dyB; \
        _row[9]  = _E0c; \
        _row[10] = _E1c; \
        _row[11] = _minK; \
        _row[12] = _max_ne; \
        _row[13] = (_mpA < _mpB) ? _mpA : _mpB; \
        _row[14] = (_s_nyq > _dk_nyq ? (_s_nyq > _pi_nyq ? _s_nyq : _pi_nyq) : (_dk_nyq > _pi_nyq ? _dk_nyq : _pi_nyq)); \
        _row[15] = _s_hi; \
        _row[16] = _dk_hi; \
        _row[17] = _pi_hi; \
    } while (0)

    RECORD_CLOSED_STEP(0);
    for (int st = 0; st < n_steps; ++st) {
        if (order4) {
            closed_spin_S2_step(L, n_flav, K_eq, c_inf, g_b, g_s, k_s, m_K, J_par, J_perp, D_z_flav, SA, SB, K3, Pi3, s_buf, lap_buf, gU, ep_site, w1 * dt);
            closed_spin_S2_step(L, n_flav, K_eq, c_inf, g_b, g_s, k_s, m_K, J_par, J_perp, D_z_flav, SA, SB, K3, Pi3, s_buf, lap_buf, gU, ep_site, w0 * dt);
            closed_spin_S2_step(L, n_flav, K_eq, c_inf, g_b, g_s, k_s, m_K, J_par, J_perp, D_z_flav, SA, SB, K3, Pi3, s_buf, lap_buf, gU, ep_site, w1 * dt);
        } else {
            closed_spin_S2_step(L, n_flav, K_eq, c_inf, g_b, g_s, k_s, m_K, J_par, J_perp, D_z_flav, SA, SB, K3, Pi3, s_buf, lap_buf, gU, ep_site, dt);
        }
        RECORD_CLOSED_STEP(st + 1);
    }
    if (SA_end_out) memcpy(SA_end_out, SA, spin_sz);
    if (SB_end_out) memcpy(SB_end_out, SB, spin_sz);
    if (K_end_out)  memcpy(K_end_out,  K3, sizeof(double) * (size_t)M3);
    if (Pi_end_out) memcpy(Pi_end_out, Pi3, sizeof(double) * (size_t)M3);

    #undef RECORD_CLOSED_STEP
    free(SA); free(SB); free(K3); free(Pi3);
    free(Dy); free(c_tab); free(s_tab); free(uA); free(vA); free(uB); free(vB);
    free(tmp); free(dK_tmp); free(s_buf); free(lap_buf); free(gU); free(ep_site);
}
"""

C99_SHA256 = sha256(C99_SRC.encode("utf-8")).hexdigest()


def make_cb07_philox_key(stage_id: int, job_id: int, sub_id: int = 0) -> tuple[int, int]:
    """Deterministic disjoint Philox-4x32-10 key in namespace 0xCB07."""
    assert 0 <= stage_id < 256 and 0 <= sub_id < 256 and 0 <= job_id < (1 << 32)
    k0 = (PHILOX_NAMESPACE << 16) | (stage_id << 8) | sub_id
    return int(k0), int(job_id)


def compile_spin_engine(build_dir: str | Path) -> ctypes.CDLL:
    """Compile C99_SRC with strict IEEE-754 flags (`-O3 -std=c99 -Wall -Wextra -Werror -shared -fPIC`, NO `-ffast-math`)."""
    bd = Path(build_dir)
    bd.mkdir(parents=True, exist_ok=True)
    src_path = bd / "spin_engine.c"
    so_path = bd / "spin_engine.so"
    src_path.write_text(C99_SRC, encoding="utf-8")
    subprocess.run(
        ["cc", "-O3", "-std=c99", "-Wall", "-Wextra", "-Werror", "-shared", "-fPIC", str(src_path), "-o", str(so_path), "-lm"],
        check=True,
    )
    lib = ctypes.CDLL(str(so_path))
    dp = ctypes.POINTER(ctypes.c_double)
    ip = ctypes.POINTER(ctypes.c_int)
    c_d, c_i, c_u = ctypes.c_double, ctypes.c_int, ctypes.c_uint32

    lib.check_bilayer_poynting_continuity.argtypes = [c_i, dp, dp, dp, dp, dp, dp, c_d, c_d, c_d, c_i]
    lib.check_bilayer_poynting_continuity.restype = c_d

    lib.run_spin_bilayer_fly.argtypes = [
        c_i, c_i, c_i, dp, dp, dp, dp, dp, dp, c_d, c_d, c_d, c_i, c_i,
        c_d, c_d, c_i, ip, c_i, dp, dp, dp, dp, dp, dp, dp, dp, dp, dp, dp,
    ]
    lib.run_spin_bilayer_tangent.argtypes = [
        c_i, c_i, c_i, dp, dp, dp, dp, dp, dp, dp, dp, c_d, c_d, c_d, c_i, c_i, c_d, c_i, dp, dp,
    ]
    lib.run_spin_cubic_afm_fly.argtypes = [
        c_i, c_i, c_i, dp, dp, dp, dp, c_d, c_d, c_i, c_d, c_d, c_i, ip, c_i,
        dp, dp, dp, dp, dp, dp, dp, dp, dp, dp,
    ]
    lib.run_spin_cubic_afm_tangent.argtypes = [
        c_i, c_i, c_i, dp, dp, dp, dp, dp, dp, c_d, c_d, c_i, c_d, c_i, dp, dp,
    ]
    lib.run_scalar_4arm_fly.argtypes = [
        c_i, c_i, c_i, dp, dp, dp, dp, dp, dp, dp, c_d, c_d, c_i, ip, c_i,
        dp, dp, dp, dp, dp, dp, dp,
    ]
    lib.run_spin_active_living_3d.argtypes = [
        c_i, c_d, c_d, c_d, dp, dp, c_d, c_d, c_d, c_i, c_i,
        c_d, c_i, c_i, c_i, c_i, c_i, c_i, c_d, c_u, c_u,
        dp, dp, dp, dp, dp, dp, dp, dp,
    ]
    lib.run_spin_live_passage.argtypes = [
        c_i, c_i, c_i, c_i, dp, c_d, c_d, c_d, dp, c_d,
        dp, dp, c_d, c_d, c_d, c_i, c_i,
        c_d, c_d, c_i, c_i, c_i, c_i, c_i, c_d,
        c_u, c_u, ip, c_i,
        dp, dp, dp, dp, dp, dp, dp, dp, dp, dp, dp, dp, dp,
    ]
    lib.run_spin_wall_1d.argtypes = [
        c_i, c_d, c_d, c_d, c_d, c_d, c_i,
        dp, dp, dp, dp, dp, dp, dp, dp, dp, dp, dp,
    ]
    lib.relax_living_skyrmion_3d.argtypes = [
        c_i, c_i, c_d, c_d, c_d, c_d, c_d, c_i, c_d, c_i, dp,
    ]
    lib.eval_spin_uclr_grad.argtypes = [c_i, c_d, c_d, c_d, c_d, c_d, dp, dp, dp]
    lib.eval_spin_closed_Pdot_residual.argtypes = [
        c_i, c_i, c_d, c_d, c_d, c_d, c_d, c_d, c_d, c_d, dp,
        dp, dp, dp, dp, dp, dp, dp, dp,
    ]
    lib.run_spin_closed_y4_3d.argtypes = [
        c_i, c_i, c_d, c_d, c_d, c_d, c_d, c_d, c_d, c_d, dp,
        dp, dp, dp, dp, ip, c_d, c_d, c_d, c_i, c_i, dp, dp, dp, dp, dp,
    ]
    return lib


def uv_to_bilayer_spins(uA: np.ndarray, vA: np.ndarray, uB: np.ndarray, vB: np.ndarray) -> tuple[np.ndarray, np.ndarray]:
    """Exact inverse Lambert equal-area Darboux map (u, v) -> unit vectors (SA, SB) on S^2."""
    rA2 = uA * uA + vA * vA
    fA = np.sqrt(np.maximum(1.0 - 0.25 * rA2, 0.0))
    SA = np.stack([fA * uA, fA * vA, 1.0 - 0.5 * rA2], axis=-1)
    rB2 = uB * uB + vB * vB
    fB = np.sqrt(np.maximum(1.0 - 0.25 * rB2, 0.0))
    SB = np.stack([fB * vB, fB * uB, -1.0 + 0.5 * rB2], axis=-1)
    return np.ascontiguousarray(SA, dtype=np.float64), np.ascontiguousarray(SB, dtype=np.float64)


def check_spin_primitives(lib: ctypes.CDLL) -> dict[str, float]:
    """Deterministic primitive verification suite for CB-007 G1."""
    dp = ctypes.POINTER(ctypes.c_double)
    rng = np.random.default_rng(7007)
    L = 12
    # 1. Nonlinear discrete Spin(3) Poynting continuity across all 3 branches
    uA = 0.06 * rng.standard_normal((L, L, L))
    vA = 0.06 * rng.standard_normal((L, L, L))
    uB = 0.06 * rng.standard_normal((L, L, L))
    vB = 0.06 * rng.standard_normal((L, L, L))
    SA, SB = uv_to_bilayer_spins(uA, vA, uB, vB)
    Kx = np.ascontiguousarray(1.0 + 0.04 * rng.standard_normal((L, L, L)))
    Ky = np.ascontiguousarray(1.0 + 0.04 * rng.standard_normal((L, L, L)))
    Kz = np.ascontiguousarray(1.0 + 0.04 * rng.standard_normal((L, L, L)))
    Ss = np.ascontiguousarray(
        (Kx + np.roll(Kx, 1, 0) + Ky + np.roll(Ky, 1, 1) + Kz + np.roll(Kz, 1, 2)) / 6.0
    )
    poynt = max(
        float(lib.check_bilayer_poynting_continuity(
            L, SA.ctypes.data_as(dp), SB.ctypes.data_as(dp),
            Kx.ctypes.data_as(dp), Ky.ctypes.data_as(dp), Kz.ctypes.data_as(dp), Ss.ctypes.data_as(dp),
            1.0 / 11.0, 5.5, 0.22, br,
        ))
        for br in (0, 1, 2)
    )

    # 2. Exact bilayer tangent vs centered finite difference of full nonlinear Spin(3) simulator (all 3 branches!)
    amp = 1e-4
    xs = np.arange(L, dtype=np.float64)
    ys = np.arange(L, dtype=np.float64)
    zs = np.arange(L, dtype=np.float64)
    X, Y, Z = np.meshgrid(xs, ys, zs, indexing="ij")
    k0 = 2.0 * math.pi / L
    env = amp * np.exp(-0.5 * ((Y - L / 2) ** 2 + (Z - L / 2) ** 2) / 4.0)
    ax0 = np.ascontiguousarray(env * np.cos(k0 * X))
    ay0 = np.ascontiguousarray(env * np.sin(k0 * X))
    bx0 = np.ascontiguousarray(-0.7 * env * np.cos(k0 * X))
    by0 = np.ascontiguousarray(-0.7 * env * np.sin(k0 * X))
    SA_fd, SB_fd = uv_to_bilayer_spins(ax0, ay0, by0, bx0)
    dKx = np.ascontiguousarray(0.05 * np.exp(-0.5 * ((X - 6) ** 2 + (Y - 4) ** 2 + (Z - 6) ** 2) / 4.0))
    dKy = dKx.copy()
    dKz = dKx.copy()
    dSs = np.ascontiguousarray((dKx + np.roll(dKx, 1, 0) + dKy + np.roll(dKy, 1, 1) + dKz + np.roll(dKz, 1, 2)) / 6.0)
    eps = 1e-4
    tan_errs = {}
    for bname, br in (("living", 0), ("frozen", 1), ("borrowed", 2)):
        Px_t, dPy_t = ctypes.c_double(), ctypes.c_double()
        lib.run_spin_bilayer_tangent(
            L, L, L, ax0.ctypes.data_as(dp), ay0.ctypes.data_as(dp), bx0.ctypes.data_as(dp), by0.ctypes.data_as(dp),
            dKx.ctypes.data_as(dp), dKy.ctypes.data_as(dp), dKz.ctypes.data_as(dp), dSs.ctypes.data_as(dp),
            1.0 / 11.0, 5.5, 0.22, br, 0, 0.04, 15, ctypes.byref(Px_t), ctypes.byref(dPy_t),
        )
        dPy_pm = []
        for sgn in (1.0, -1.0):
            Kxp = np.ascontiguousarray(1.0 + sgn * eps * dKx)
            Kyp = np.ascontiguousarray(1.0 + sgn * eps * dKy)
            Kzp = np.ascontiguousarray(1.0 + sgn * eps * dKz)
            Ssp = np.ascontiguousarray(1.0 + sgn * eps * dSs)
            H0, He, Hd, ne, Px0, dPy = [ctypes.c_double() for _ in range(6)]
            lib.run_spin_bilayer_fly(
                L, L, L, SA_fd.ctypes.data_as(dp), SB_fd.ctypes.data_as(dp),
                Kxp.ctypes.data_as(dp), Kyp.ctypes.data_as(dp), Kzp.ctypes.data_as(dp), Ssp.ctypes.data_as(dp),
                1.0 / 11.0, 5.5, 0.22, br, 0, 0.0, 0.04, 15, None, L // 2,
                None, None, None, ctypes.byref(H0), ctypes.byref(He), ctypes.byref(Hd), ctypes.byref(ne),
                ctypes.byref(Px0), ctypes.byref(dPy), None, None,
            )
            dPy_pm.append(float(dPy.value))
        fd_val = (dPy_pm[0] - dPy_pm[1]) / (2.0 * eps)
        tan_errs[bname] = abs(float(dPy_t.value) - fd_val) / max(abs(fd_val), 1e-30)

    # 3. Single staggered cubic AFM tangent vs centered FD of nonlinear cubic AFM simulator
    Jc, Dc = 1.0 / math.sqrt(12.0), 0.20
    sgn_c = np.where(((X.astype(int) + Y.astype(int) + Z.astype(int)) % 2) == 0, 1.0, -1.0)
    sx0 = np.ascontiguousarray(env * np.cos(k0 * X) * np.where(sgn_c > 0, 1.0, -0.75))
    sy0 = np.ascontiguousarray(env * np.sin(k0 * X) * np.where(sgn_c > 0, 1.0, -0.75))
    S0_c = np.ascontiguousarray(np.stack([sx0, sy0, sgn_c * np.sqrt(1.0 - sx0 * sx0 - sy0 * sy0)], axis=-1))
    Pxc_t, dPyc_t = ctypes.c_double(), ctypes.c_double()
    lib.run_spin_cubic_afm_tangent(
        L, L, L, sx0.ctypes.data_as(dp), sy0.ctypes.data_as(dp),
        dKx.ctypes.data_as(dp), dKy.ctypes.data_as(dp), dKz.ctypes.data_as(dp), dSs.ctypes.data_as(dp),
        Jc, Dc, 0, 0.04, 15, ctypes.byref(Pxc_t), ctypes.byref(dPyc_t),
    )
    dPyc_pm = []
    for sgn in (1.0, -1.0):
        Kxp = np.ascontiguousarray(1.0 + sgn * eps * dKx)
        Kyp = np.ascontiguousarray(1.0 + sgn * eps * dKy)
        Kzp = np.ascontiguousarray(1.0 + sgn * eps * dKz)
        H0, He, Hd, ne, Px0, dPy = [ctypes.c_double() for _ in range(6)]
        lib.run_spin_cubic_afm_fly(
            L, L, L, S0_c.ctypes.data_as(dp), Kxp.ctypes.data_as(dp), Kyp.ctypes.data_as(dp), Kzp.ctypes.data_as(dp),
            Jc, Dc, 0, 0.0, 0.04, 15, None, L // 2, None, None, None,
            ctypes.byref(H0), ctypes.byref(He), ctypes.byref(Hd), ctypes.byref(ne), ctypes.byref(Px0), ctypes.byref(dPy), None,
        )
        dPyc_pm.append(float(dPy.value))
    fd_c = (dPyc_pm[0] - dPyc_pm[1]) / (2.0 * eps)
    cubic_tan_err = abs(float(dPyc_t.value) - fd_c) / max(abs(fd_c), 1e-30)

    # 4. Exact Lambert inverse sphere reconstruction & 4-arm conformal graph identity error
    norm_inv_err = float(max(
        np.max(np.abs(np.linalg.norm(SA, axis=-1) - 1.0)),
        np.max(np.abs(np.linalg.norm(SB, axis=-1) - 1.0)),
    ))
    a_site = np.sqrt(Ss)
    wx = Kx / (a_site * np.roll(a_site, -1, 0))
    wy = Ky / (a_site * np.roll(a_site, -1, 1))
    wz = Kz / (a_site * np.roll(a_site, -1, 2))
    V_site = (
        wx * (np.roll(a_site, -1, 0) - a_site) + np.roll(wx, 1, 0) * (np.roll(a_site, 1, 0) - a_site)
        + wy * (np.roll(a_site, -1, 1) - a_site) + np.roll(wy, 1, 1) * (np.roll(a_site, 1, 1) - a_site)
        + wz * (np.roll(a_site, -1, 2) - a_site) + np.roll(wz, 1, 2) * (np.roll(a_site, 1, 2) - a_site)
    ) / a_site
    q_t = rng.standard_normal((L, L, L))
    psi_t = a_site * q_t
    E_orig = float(np.sum(
        Kx * (np.roll(q_t, -1, 0) - q_t) ** 2 + Ky * (np.roll(q_t, -1, 1) - q_t) ** 2 + Kz * (np.roll(q_t, -1, 2) - q_t) ** 2
    ))
    E_conf = float(np.sum(
        wx * (np.roll(psi_t, -1, 0) - psi_t) ** 2 + wy * (np.roll(psi_t, -1, 1) - psi_t) ** 2 + wz * (np.roll(psi_t, -1, 2) - psi_t) ** 2
        + V_site * psi_t * psi_t
    ))
    conf_id_err = abs(E_orig - E_conf) / max(abs(E_orig), 1e-30)

    # 5. Exact calibrated Bessel U_CLR gradient FD check, 1-site translation equivariance, and continuous Pdot vs FD
    K_eq_t, c_inf_t, g_b_t, g_s_t, k_s_t, m_K_t = 1.4178, 0.8217, 0.05, 0.08, 0.02, 0.25
    K3 = np.ascontiguousarray(K_eq_t * np.stack([Kx, Ky, Kz], axis=0))
    Pi3 = np.ascontiguousarray(0.01 * rng.standard_normal(K3.shape))
    U0 = ctypes.c_double()
    gU = np.zeros_like(K3)
    lib.eval_spin_uclr_grad(L, K_eq_t, c_inf_t, g_b_t, g_s_t, k_s_t, K3.ctypes.data_as(dp), ctypes.byref(U0), gU.ctypes.data_as(dp))
    dK_dir = rng.standard_normal(K3.shape)
    eps_u = 1e-6
    Up, Um = ctypes.c_double(), ctypes.c_double()
    Kp_u = np.ascontiguousarray(K3 + eps_u * dK_dir)
    Km_u = np.ascontiguousarray(K3 - eps_u * dK_dir)
    lib.eval_spin_uclr_grad(L, K_eq_t, c_inf_t, g_b_t, g_s_t, k_s_t, Kp_u.ctypes.data_as(dp), ctypes.byref(Up), None)
    lib.eval_spin_uclr_grad(L, K_eq_t, c_inf_t, g_b_t, g_s_t, k_s_t, Km_u.ctypes.data_as(dp), ctypes.byref(Um), None)
    fd_u = (Up.value - Um.value) / (2.0 * eps_u)
    an_u = float(np.sum(gU * dK_dir))
    uclr_grad_err = abs(an_u - fd_u) / max(abs(fd_u), 1e-30)

    Dz_arr = np.array([0.22], dtype=np.float64)
    ser1 = np.zeros((6, 18), dtype=np.float64)
    ser2 = np.zeros((6, 18), dtype=np.float64)
    SA1, SB1, K1, Pi1 = np.empty_like(SA), np.empty_like(SB), np.empty_like(K3), np.empty_like(Pi3)
    SA2, SB2, K2, Pi2 = np.empty_like(SA), np.empty_like(SB), np.empty_like(K3), np.empty_like(Pi3)
    lib.run_spin_closed_y4_3d(
        L, 1, K_eq_t, c_inf_t, g_b_t, g_s_t, k_s_t, m_K_t, 1.0 / 11.0, 5.5, Dz_arr.ctypes.data_as(dp),
        SA.ctypes.data_as(dp), SB.ctypes.data_as(dp), K3.ctypes.data_as(dp), Pi3.ctypes.data_as(dp),
        None, 0.0, 0.0, 0.02, 5, 1, ser1.ctypes.data_as(dp),
        SA1.ctypes.data_as(dp), SB1.ctypes.data_as(dp), K1.ctypes.data_as(dp), Pi1.ctypes.data_as(dp),
    )
    SA_sh = np.ascontiguousarray(np.roll(SA, 1, axis=1))
    SB_sh = np.ascontiguousarray(np.roll(SB, 1, axis=1))
    K3_sh = np.ascontiguousarray(np.roll(K3, 1, axis=2))
    Pi3_sh = np.ascontiguousarray(np.roll(Pi3, 1, axis=2))
    lib.run_spin_closed_y4_3d(
        L, 1, K_eq_t, c_inf_t, g_b_t, g_s_t, k_s_t, m_K_t, 1.0 / 11.0, 5.5, Dz_arr.ctypes.data_as(dp),
        SA_sh.ctypes.data_as(dp), SB_sh.ctypes.data_as(dp), K3_sh.ctypes.data_as(dp), Pi3_sh.ctypes.data_as(dp),
        None, 0.0, 0.0, 0.02, 5, 1, ser2.ctypes.data_as(dp),
        SA2.ctypes.data_as(dp), SB2.ctypes.data_as(dp), K2.ctypes.data_as(dp), Pi2.ctypes.data_as(dp),
    )
    trans_err = float(max(
        np.max(np.abs(SA2 - np.roll(SA1, 1, axis=1))),
        np.max(np.abs(SB2 - np.roll(SB1, 1, axis=1))),
        np.max(np.abs(K2 - np.roll(K1, 1, axis=2))),
        np.max(np.abs(Pi2 - np.roll(Pi1, 1, axis=2))),
    ))
    # Continuous Pdot_tot check vs centered tiny-step Y4 time derivative on full nonlinear state
    P_t0, Pds, Pdb, Pdt = ctypes.c_double(), ctypes.c_double(), ctypes.c_double(), ctypes.c_double()
    lib.eval_spin_closed_Pdot_residual(
        L, 1, K_eq_t, c_inf_t, g_b_t, g_s_t, k_s_t, m_K_t, 1.0 / 11.0, 5.5, Dz_arr.ctypes.data_as(dp),
        SA.ctypes.data_as(dp), SB.ctypes.data_as(dp), K3.ctypes.data_as(dp), Pi3.ctypes.data_as(dp),
        ctypes.byref(P_t0), ctypes.byref(Pds), ctypes.byref(Pdb), ctypes.byref(Pdt),
    )
    dt_p = 1e-4
    sp_p = np.zeros((2, 18), dtype=np.float64)
    sp_m = np.zeros((2, 18), dtype=np.float64)
    lib.run_spin_closed_y4_3d(
        L, 1, K_eq_t, c_inf_t, g_b_t, g_s_t, k_s_t, m_K_t, 1.0 / 11.0, 5.5, Dz_arr.ctypes.data_as(dp),
        SA.ctypes.data_as(dp), SB.ctypes.data_as(dp), K3.ctypes.data_as(dp), Pi3.ctypes.data_as(dp),
        None, 0.0, 0.0, dt_p, 1, 1, sp_p.ctypes.data_as(dp), None, None, None, None,
    )
    lib.run_spin_closed_y4_3d(
        L, 1, K_eq_t, c_inf_t, g_b_t, g_s_t, k_s_t, m_K_t, 1.0 / 11.0, 5.5, Dz_arr.ctypes.data_as(dp),
        SA.ctypes.data_as(dp), SB.ctypes.data_as(dp), K3.ctypes.data_as(dp), Pi3.ctypes.data_as(dp),
        None, 0.0, 0.0, -dt_p, 1, 1, sp_m.ctypes.data_as(dp), None, None, None, None,
    )
    pdot_fd = ((sp_p[1, 2] + sp_p[1, 4]) - (sp_m[1, 2] + sp_m[1, 4])) / (2.0 * dt_p)
    pdot_err = abs(Pdt.value - pdot_fd) / max(abs(Pds.value) + abs(Pdb.value), 1e-30)

    return {
        "bilayer_poynting_continuity_rel_err": poynt,
        "bilayer_tangent_living_fd_err": tan_errs["living"],
        "bilayer_tangent_frozen_fd_err": tan_errs["frozen"],
        "bilayer_tangent_borrowed_fd_err": tan_errs["borrowed"],
        "cubic_afm_tangent_fd_err": cubic_tan_err,
        "lambert_inverse_norm_err": norm_inv_err,
        "conformal_graph_identity_rel_err": conf_id_err,
        "uclr_bessel_grad_fd_err": uclr_grad_err,
        "closed_y4_1site_translation_err": trans_err,
        "closed_Pdot_vs_fd_err": pdot_err,
    }


if __name__ == "__main__":
    with TemporaryDirectory() as td:
        lib = compile_spin_engine(td)
        import json
        print("C99_SHA256:", C99_SHA256)
        print(json.dumps(check_spin_primitives(lib), indent=2))

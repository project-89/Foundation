"""CB-003C. Persistent open SU(5) heatbath using the pinned LP073b C kernel.

h and v multiply Re Tr(loop)/5 in log weight, with geometry already in v.
A sweep samples the lattice. Time labels below are Euclidean coordinates.
"""
import ctypes as ct
from hashlib import sha256
from pathlib import Path
import subprocess
import weakref

import numpy as np


SOURCE = 'experiments/lattice_physics/exp_lp073b_elitzur_mode_l2_and_living_anisotropy_bootstrap.py'
SHA256 = 'd0ed6abbff324f766837bddfbae499dfd68daad1cb2f900c209832ca2adc48c3'
BOX = r"""
typedef struct { int L, T; } box;

static int shift(box g, int x, const int d[4]) {
    int L = g.L;
    int b2 = 2*(x % (L/2)); x /= L/2;
    int b1 = x % L; x /= L;
    int b0 = x % L, t = x / L;
    b2 += (t+b0+b1) % 2;
    int dt = -2*d[0]-d[1]-d[2]-d[3];
    t = ((t+dt) % g.T + g.T) % g.T;
    b0 = ((b0+d[1]) % L + L) % L;
    b1 = ((b1+d[2]) % L + L) % L;
    b2 = ((b2+d[3]) % L + L) % L;
    return ((t*L+b0)*L+b1)*(L/2) + b2/2;
}
"""

WRAPPER = r"""
typedef struct {
    int L, T, V, n;
    int *plus, *minus;
    a4_fast_staple_t *st;
    a4_fast_hex_t *hx;
    rng_t rng;
    double *u, *va, *vb;
} slab;

void release_slab(slab *b) {
    free(b->plus); free(b->minus);
    free(b->st); free(b->hx); free(b);
}

slab *new_slab(int L, int T, int n, uint64_t seed, int hot, double *u, double *va, double *vb) {
    slab *b = calloc(1, sizeof(slab));
    if (!b) return NULL;
    box g = {L, T};
    int V = T*L*L*(L/2);
    b->L = L; b->T = T; b->V = V; b->n = n;
    b->u = u; b->va = va; b->vb = vb;
    b->plus = malloc(sizeof(int)*5*V);
    b->minus = malloc(sizeof(int)*5*V);
    if (!b->plus || !b->minus) { release_slab(b); return NULL; }
    build_a4_tables(g, &b->st, &b->hx, NULL);
    for (int x = 0; x < V; ++x) {
        for (int a = 0; a < 5; ++a) {
            int nb = shift(g, x, A4_DELTA[a]);
            b->plus[5*x+a] = nb;
            b->minus[5*nb+a] = x;
        }
    }
    rng_seed(&b->rng, seed);
    for (int i = 0; i < n*V*5; ++i) {
        if (hot) su_haar_random(5, u+50*i, &b->rng);
        else su_id(5, u+50*i);
    }
    for (int i = 0; i < (n-1)*V; ++i) {
        if (hot) {
            su_haar_random(5, va+50*i, &b->rng);
            su_haar_random(5, vb+50*i, &b->rng);
        } else {
            su_id(5, va+50*i); su_id(5, vb+50*i);
        }
    }
    return b;
}

// Same sequential Cabibbo-Marinari heatbath order as run_5d_slab_mc_layered.
// Retain its RNG across calls. Project back onto SU(5) after each one-sweep job.
void sweep_slab(slab *b, const double *h, const double *v) {
    const int V = b->V, n = b->n;
    double w[50];
    for (int s = 0; s < n; ++s)
        for (int x = 0; x < V; ++x)
            for (int a = 0; a < 5; ++a) {
                slab5d_u4_staple_su(V,n,0,5,b->u,b->va,b->vb,b->st,b->plus,s,x,a,h,v,w);
                su_link_update(5, b->u + 50*((s*V+x)*5+a), w, 0, &b->rng);
            }
    for (int s = 0; s < n-1; ++s)
        for (int x = 0; x < V; ++x) {
            slab5d_va_staple_su(V,n,5,b->u,b->vb,b->plus,s,x,v[s],w);
            su_link_update(5, b->va + 50*(s*V+x), w, 0, &b->rng);
            slab5d_vb_staple_su(V,n,5,b->u,b->va,b->minus,s,x,v[s],w);
            su_link_update(5, b->vb + 50*(s*V+x), w, 0, &b->rng);
        }
    for (int i = 0; i < n*V*5; ++i) su_reunitarize(5, b->u+50*i);
    for (int i = 0; i < (n-1)*V; ++i) {
        su_reunitarize(5, b->va+50*i);
        su_reunitarize(5, b->vb+50*i);
    }
}

// Update a whole transported column on its SU(5) orbit. Its vertical
// plaquettes are unchanged, so only horizontal staples enter the heatbath.
// Return the predicted log-weight change for a normalization diagnostic.
double column_sweep(slab *b, const double *h) {
    const int n = b->n, V = b->V;
    double T[n][50], m[50], w[50], tmp[50], acc[50], g[50];
    double delta = 0;
    su_id(5, T[0]);
    for (int x = 0; x < V; ++x) {
        for (int s = 1; s < n; ++s)
            su_mul(5, T[s-1], b->va+50*((s-1)*V+x), T[s]);
        for (int a = 0; a < 5; ++a) {
            su_zero(5, m);
            int link = 5*x+a;
            for (int s = 0; s < n; ++s) {
                const double *layer = b->u+50*(s*5*V);
                a4_staple_su(5, layer, b->st+12*link, h[s], w);
                su_mul(5, layer+50*link, w, acc);
                su_mul(5, T[s], acc, tmp);
                su_mul_dag(5, tmp, T[s], acc);
                su_axpy(5, 1., acc, m);
            }
            su_id(5, g);
            su_link_update(5, g, m, 0, &b->rng);
            delta += (su_retr_mul(5, g, m)-su_retr(5, m))/5.;
            for (int s = 0; s < n; ++s) {
                double *u = b->u+50*(s*5*V+link);
                su_dag(5, T[s], tmp);
                su_mul(5, tmp, g, acc);
                su_mul(5, acc, T[s], tmp);
                su_mul(5, tmp, u, u);
                su_reunitarize(5, u);
            }
        }
    }
    return delta;
}

// Every loop is binned by its base A vertex. Only H234 and V234 are
// supported entirely within that time plane. Aggregate before normalization.
void measure_slab(const slab *b, double *H, double *V, double *H234, double *V234,
                  double *Hpi, double *Vpi) {
    int n = b->n, vol = b->V;
    double t1[50], t2[50];
    for (int s = 0; s < n; ++s) {
        const double *layer = b->u + 50*5*vol*s;
        for (int x = 0; x < vol; ++x) {
            int t = x/(vol/b->T);
            int phase = (x/(b->L*(b->L/2)))%2 ? -1 : 1;
            for (int j = 0; j < 10; ++j) {
                const int *idx = b->hx[10*x+j].link_idx;
                // LP073b table alternates +,-,+,-,+,- on p,q,r,p,q,r.
                su_mul_dag(5, layer+50*idx[0], layer+50*idx[1], t1);
                su_mul(5, t1, layer+50*idx[2], t2);
                su_mul_dag(5, t2, layer+50*idx[3], t1);
                su_mul(5, t1, layer+50*idx[4], t2);
                su_dag(5, layer+50*idx[5], t1);
                double p = su_retr_mul(5, t2, t1);
                H[t*n+s] += p;
                if (j == 9) { H234[t*n+s] += p; Hpi[t*n+s] += phase*p; }
            }
            if (s == n-1) continue;
            for (int a = 0; a < 5; ++a) {
                int nb = b->plus[5*x+a];
                const double *u = layer + 50*(5*x+a);
                su_mul(5, u, b->vb+50*(s*vol+nb), t1);
                su_mul_dag(5, t1, u+50*5*vol, t2);
                su_dag(5, b->va+50*(s*vol+x), t1);
                double p = su_retr_mul(5, t2, t1);
                V[t*(n-1)+s] += p;
                if (a >= 2) { V234[t*(n-1)+s] += p; Vpi[t*(n-1)+s] += phase*p; }
            }
        }
    }
    const double den = (vol / b->T)*5.0;
    for (int i = 0; i < b->T*n; ++i) {
        H[i] /= 10*den; H234[i] /= den; Hpi[i] /= den;
    }
    for (int i = 0; i < b->T*(n-1); ++i) {
        V[i] /= 5*den; V234[i] /= 3*den; Vpi[i] /= 3*den;
    }
}
"""


def compile_engine(F, tmp):
    """Build once before starting workers. No Foundation Python code is run."""
    raw = (Path(F) / SOURCE).read_bytes()
    if sha256(raw).hexdigest() != SHA256:
        raise ValueError('LP073b source differs from the pinned version')
    kernel = raw.decode().split('C_ENGINE_SOURCE = r"""', 1)[1].split('"""', 1)[0]
    # Retain the SU kernels, loop paths and open staples verbatim. Change
    # the torus quotient used when converting offsets into table indices.
    tables = kernel[kernel.index('static void build_a4_tables'):kernel.index('static double a4_mean_plaq_su')]
    tables = tables.replace('build_a4_tables(int L,', 'build_a4_tables(box g,')
    tables = tables.replace('int V = L * L * L * L;', 'int V = g.T*g.L*g.L*(g.L/2);')
    tables = tables.replace('a4_shift_vec(L,', 'shift(g,')
    kernel = (kernel[:kernel.index('static inline void so_id')]
              + kernel[kernel.index('typedef struct { int d[4]'):kernel.index('static inline int a4_shift_vec')]
              + BOX + tables
              + kernel[kernel.index('static void slab5d_u4_staple_su'):kernel.index('static void slab5d_u4_staple_so')])
    c_path = Path(tmp) / 'interacting.c'
    library = Path(tmp) / 'interacting.so'
    c_path.write_text(kernel + WRAPPER)
    subprocess.run(['clang', '-O3', '-march=native', '-shared', '-fPIC',
                    str(c_path), '-o', str(library), '-lm'], check=True)
    return library.resolve()


class Chain:
    """T planes of L³/2 cells, N open layers, independent RNG and gauge links."""

    def __init__(self, path, L, N, seed, hot=False, T=8):
        if L < 2 or L % 2 or T < 4 or T % 4 or N < 2:
            raise ValueError('Require even L, T divisible by four, and at least two layers')
        self.L, self.N, self.T = L, N, T
        vol = T * L**3 // 2
        self._links = [np.empty(shape+(5, 5), dtype=np.complex128)
                       for shape in ((N, vol, 5), (N-1, vol), (N-1, vol))]
        self.lib = lib = ct.CDLL(str(path))
        ptr = ct.c_void_p
        lib.new_slab.argtypes = [ct.c_int, ct.c_int, ct.c_int, ct.c_uint64, ct.c_int, ptr, ptr, ptr]
        lib.new_slab.restype = ptr
        lib.release_slab.argtypes = [ptr]
        lib.sweep_slab.argtypes = [ptr, ptr, ptr]
        lib.column_sweep.argtypes = [ptr, ptr]
        lib.column_sweep.restype = ct.c_double
        lib.measure_slab.argtypes = [ptr]*7
        lib.release_slab.restype = lib.sweep_slab.restype = lib.measure_slab.restype = None
        self._b = lib.new_slab(L, T, N, int(seed), int(hot), *(a.ctypes.data for a in self._links))
        if not self._b:
            raise MemoryError('Failed to allocate slab geometry')
        weakref.finalize(self, lib.release_slab, self._b)

    def measure(self):
        """H, V, H234, V234, H234(π), V234(π), indexed by plane then layer/edge."""
        out = tuple(np.zeros((self.T, n)) for n in (self.N, self.N-1)*3)
        self.lib.measure_slab(self._b, *(a.ctypes.data for a in out))
        return out

    def step(self, h, v):
        h = np.ascontiguousarray(h, dtype=np.float64)
        v = np.ascontiguousarray(v, dtype=np.float64)
        if h.shape != (self.N,) or v.shape != (self.N-1,):
            raise ValueError('Expected N and N−1 Wilson coefficients')
        if not (np.isfinite(h).all() and np.isfinite(v).all()):
            raise ValueError('Nonfinite Wilson coefficient')
        self.lib.sweep_slab(self._b, h.ctypes.data, v.ctypes.data)
        self.lib.column_sweep(self._b, h.ctypes.data)
        return self.measure()


def _check_box(path, L, T):
    """Synthetic couplings. Check direct matrix products on enumerated vertices."""
    from itertools import combinations

    n, seed = 4, 73104
    h, v = np.array([.5, 1.3, 2.25, .9]), np.array([15., 26., 31.])
    cold = Chain(path, L, n, seed, T=T)
    assert all((m == (i < 4)).all() for i, m in enumerate(cold.measure()))
    chain = Chain(path, L, n, seed, hot=True, T=T)
    actual = chain.step(h, v)
    replay = Chain(path, L, n, seed, hot=True, T=T)
    assert all(np.array_equal(a, b) for a, b in zip(actual, replay.step(h, v)))

    # Independent parity enumeration and literal loop products.
    cells = np.array([x for x in np.ndindex(T, L, L, L) if sum(x) % 2 == 0])
    lookup = {tuple(row): i for i, row in enumerate(cells)}
    shifts = np.array([[0, 0, 0, 0], [-2, 0, 0, 0], [-1, 1, 0, 0],
                       [-1, 0, 1, 0], [-1, 0, 0, 1]])
    u, va, vb = chain._links

    def offset(delta):
        return np.array([lookup[tuple(row)] for row in (cells + delta) % [T, L, L, L]])

    def adj(a):
        return a.conj().swapaxes(-1, -2)

    def trace(a):
        return a.trace(axis1=-1, axis2=-2).real / 5

    def squares():
        return np.array([trace(u[:-1, :, j] @ vb[:, offset(d)] @
                               adj(u[1:, :, j]) @ adj(va)) for j, d in enumerate(shifts)])

    def hexagons():
        out = []
        for p, q, r in combinations(range(5), 3):
            y, z = offset(shifts[p]-shifts[q]), offset(shifts[r]-shifts[q])
            out.append(trace(u[:, :, p] @ adj(u[:, y, q]) @ u[:, y, r] @
                             adj(u[:, z, p]) @ u[:, z, q] @ adj(u[:, :, r])))
        return np.array(out)

    def plane(a):
        return a.reshape(len(a), T, -1).mean(axis=2).T

    hx, sq = hexagons(), squares()
    sign = (-1)**cells[:, 1]
    spatial = sq[2:].mean(axis=0)
    ref = [plane(a) for a in (hx.mean(axis=0), sq.mean(axis=0), hx[-1], spatial,
                              sign*hx[-1], sign*spatial)]
    direct_error = max(abs(a-b).max() for a, b in zip(actual, ref))
    predicted = chain.lib.column_sweep(chain._b, h.ctypes.data)
    measured = (hexagons()-hx).sum(axis=(0, 2)) @ h
    mixed_error = abs(squares()-sq).max()
    action_error = abs(measured-predicted)
    before = chain.measure()
    # Independent noncommuting gauge transformations at every A and B site.
    cold.step(h, v)
    ga, gb = cold._links[0][:, :, 0], cold._links[0][:, :, 1]
    for j, d in enumerate(shifts):
        u[:, :, j] = ga @ u[:, :, j] @ adj(gb[:, offset(d)])
    va[:] = ga[:-1] @ va @ adj(ga[1:])
    vb[:] = gb[:-1] @ vb @ adj(gb[1:])
    gauge_error = max(abs(a-b).max() for a, b in zip(before, chain.measure()))
    assert max(direct_error, mixed_error, gauge_error) < 1e-11 and action_error < 1e-8
    return dict(L=L, T=T, direct_error=float(direct_error), gauge_error=float(gauge_error),
                column_action_error=float(action_error), column_vertical_error=float(mixed_error))


def validate(path):
    """Repeatable synthetic diagnostics on two even boxes, outside measured chains."""
    return [_check_box(path, L, T) for L, T in ((2, 12), (4, 8))]

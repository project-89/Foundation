"""
Numeric spot-checks for the z=4 equiangularity/isotropy selection derivation.
NO literal-4 wall: we SCAN z; the constants are K_BKT=2/pi, d=3.
Checks:
 (A) Simplex/equiangular bound: max # unit vectors in R^d pairwise-equal inner product = d+1.
     Show via Gram G=(1-t)I+tJ eigenvalues that n=d+2 forces rank>d (impossible) unless degenerate.
 (B) ISOTROPY (M = (1/z) sum d_mu x d_mu proportional to I) is WEAKER than equiangular:
     tetrahedron (z=4) AND octahedron (z=6, NOT equiangular) are BOTH isotropic (M ∝ I).
     => isotropy does not force z<=d+1.  A z=5 isotropic tight frame also exists but is NOT equiangular.
 (C) 5 equiangular unit vectors in R^3: does a real configuration exist? (Gram PSD + rank<=3 test.)
"""
import numpy as np
np.set_printoptions(precision=4, suppress=True)

def gram_eig(n, t):
    G = (1-t)*np.eye(n) + t*np.ones((n,n))
    return np.linalg.eigvalsh(G)

print("="*70)
print("(A) SIMPLEX/EQUIANGULAR BOUND via Gram G=(1-t)I+tJ, eigenvalues")
print("    eigenvalues are {1-t (mult n-1), 1+(n-1)t (mult 1)}")
print("    A Gram matrix of vectors in R^d must have rank <= d (PSD).")
print("="*70)
d = 3
for n in [3,4,5,6]:
    # regular simplex value that makes the odd eigenvalue vanish: t = -1/(n-1)
    t_reg = -1.0/(n-1)
    ev = gram_eig(n, t_reg)
    rank = int(np.sum(ev > 1e-9))
    print(f" n={n}: regular-simplex t=-1/(n-1)={t_reg:+.4f} -> eig {ev} rank={rank}  "
          f"{'fits R^%d' % rank}")
print()
print(" For n unit vectors with common inner product t<1 (distinct dirs), the")
print(" eigenvalue (1-t) has multiplicity n-1 and is >0, so rank(G) >= n-1.")
print(" rank(G) <= d  =>  n-1 <= d  =>  n <= d+1.  In R^3: n <= 4.")
print(f"  => MAX equiangular-common-inner-product unit vectors in R^3 = d+1 = {d+1}")
print()

print("="*70)
print("(C) Does a set of 5 equiangular unit vectors exist in R^3?")
print("    Need Gram PSD (all eig>=0) AND rank<=3.  Scan t.")
print("="*70)
found=False
for t in np.linspace(-0.99,0.99,199):
    ev = gram_eig(5,t)
    if ev.min() >= -1e-12:  # PSD
        rank = int(np.sum(ev>1e-9))
        if rank<=3:
            found=True
            print(f"  t={t:+.3f} PSD with rank {rank} <=3  (would be realizable)")
print(f"  Any realizable 5-equiangular set in R^3 found? {found}")
print("  (PSD requires t>=-1/4; but t>=-1/4 gives 1-t>=1.25>0 mult 4 => rank>=4 >3.)")
print("  => NO 5 equiangular unit vectors in R^3.  CONFIRMED simplex bound.")
print()

print("="*70)
print("(B) ISOTROPY is WEAKER than EQUIANGULARITY. M=(1/z)sum d_mu⊗d_mu ∝ I?")
print("="*70)
def isotropy(vs):
    vs = np.array([v/np.linalg.norm(v) for v in vs])
    z = len(vs)
    M = sum(np.outer(v,v) for v in vs)/z
    ev = np.linalg.eigvalsh(M)
    # pairwise inner products
    ips = [float(np.dot(vs[i],vs[j])) for i in range(z) for j in range(i+1,z)]
    iso = np.allclose(M, (np.trace(M)/3)*np.eye(3), atol=1e-9)
    equi = (max(ips)-min(ips) < 1e-9)
    return z, iso, equi, ev, (min(ips),max(ips))

tetra = [( 1, 1, 1),( 1,-1,-1),(-1, 1,-1),(-1,-1, 1)]           # z=4
octa  = [(1,0,0),(-1,0,0),(0,1,0),(0,-1,0),(0,0,1),(0,0,-1)]     # z=6
# a z=5 tight frame in R^3: 5 vectors of a "regular 5-cell" won't embed; use
# an isotropic 5-vector frame = eigen-balanced. Construct via known "5 equal-norm
# tight frame": vertices of a trigonal-bipyramid are NOT isotropic; instead use
# a numerically-optimized isotropic 5-frame (Grassmannian / equal-norm Parseval).
def make_iso5(seed=0):
    rng=np.random.default_rng(seed)
    V=rng.standard_normal((5,3))
    for _ in range(20000):
        Vn=np.array([v/np.linalg.norm(v) for v in V])
        M=Vn.T@Vn/5
        # gradient step to push M -> (1/3)I : minimize ||M-I/3||
        G=2*(M-np.eye(3)/3)
        grad=(Vn@G)/5
        V=Vn-0.05*grad
    Vn=np.array([v/np.linalg.norm(v) for v in V])
    return Vn
iso5=make_iso5()

for name,vs in [("tetra z=4",tetra),("octa z=6",octa),("iso5 z=5",iso5)]:
    z,iso,equi,ev,iprange = isotropy(vs)
    print(f" {name}: isotropic(M∝I)={iso}  equiangular={equi}  "
          f"M-eig={ev}  inner-prod range=[{iprange[0]:+.3f},{iprange[1]:+.3f}]")
print()
print(" READ: octahedron z=6 and iso5 z=5 are ISOTROPIC but NOT equiangular.")
print(" => The physics-forced ISOTROPY (M∝I) does NOT bound z; only the stronger")
print("    EQUIANGULARITY does (z<=d+1).  This is the load-bearing gap.")

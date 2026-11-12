# The 128-back prediction from the measured 64-back cells and the hand-off ratio (closed-form arithmetic only).
import numpy as np
from scipy.optimize import least_squares
A,k=1.0,3.25          # the soft ladder's shared asymptote and slope (DESIGN 11.215 SOFT LADDER COMPLETE)
def acc(P,c): return 0.25+(A-0.25)/(1+2**(-k*(np.log2(P)-c)))
def Pstar(c,a=0.80): return 2**(c-(1/k)*np.log2((A-a)/(a-0.25)))
cells={'C64d':([48,96,120],[0.466,0.810,0.916]),'C64f':([48,96,120],[0.3535,0.736,0.852]),
       'L32':([48,96,160],[0.454,0.830,0.977]),'L24':([48,96,160],[0.525,0.873,0.987]),'L16':([48,96,160],[0.611,0.943,0.986])}
cs={}
for n,(P,a) in cells.items():
    s=least_squares(lambda c: acc(np.array(P),c[0])-np.array(a),[6.0]); cs[n]=s.x[0]
    print(f'{n}: c {s.x[0]:.3f}  fitted acc', ' '.join('%.3f'%acc(p,s.x[0]) for p in P), ' measured', a, f' P*(0.80) {Pstar(s.x[0]):.1f}')
print('local exponent 32->64 (dev) %.3f, (fresh) %.3f'%(cs['C64d']-cs['L32'], cs['C64f']-cs['L32']))
print('local exponent 16->32 %.3f per doubling'%((cs['L32']-cs['L16'])))
# x_read ratio 64 -> 128: share ratio from the hand-off model (handoff2.out: F fitted 0.808 (P96), 0.843 (P48);
# F and cv fitted 0.906 (P96), 0.885 (P48)) times a transfer-ratio factor kappa in [0.95, 1.08]
for lab,xr in [('central',0.86*1.00),('low (costly)',0.808*0.95),('high (cheap)',0.906*1.08)]:
    sh=-np.log2(xr)
    print(f'{lab}: x_read ratio {xr:.3f} -> budget x{1/xr:.3f}, shift {sh:.3f}')
    for n in ('C64d','C64f'):
        c=cs[n]+sh
        print(f'   from {n}: P*(128;0.80) {Pstar(c):.1f}; acc at 128 back: P48 {acc(48,c):.3f}, P96 {acc(96,c):.3f}, P120 {acc(120,c):.3f}, P160 {acc(160,c):.3f}')

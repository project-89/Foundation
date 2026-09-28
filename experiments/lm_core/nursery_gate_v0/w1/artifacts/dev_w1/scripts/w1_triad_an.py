import sys, numpy as np
D='/Users/parzival/workspace/foundation-thesis/experiments/lm_core/nursery_gate_v0'
sys.path[:0]=[D+'/w1', D]
import organism_w1 as ow
from world1 import make_factor_world
w=make_factor_world(101,'G2'); T=np.load(sys.argv[1])
qi=np.repeat(np.arange(4),4); q=lambda k:(k%8)//2
match=np.array([[ (ow.IU[p]<8 and ow.JU[p]>=8 and q(ow.IU[p])==q(ow.JU[p])==qi[i]) for p in range(120)] for i in range(16)])
def pred(Tm, c):
    wP=2*np.exp(1j*w.cue_codes[c]); drive=Tm@(wP[ow.IU]*wP[ow.JU])
    return int(ow.decode(drive[None,:], w.action_codes)[0]), drive
for name,Tm in (('full',T),('matched-only',np.where(match,T,0)),('other-only',np.where(match,0,T))):
    tr=[pred(Tm,c)[0]==w.rule[c] for c in w.sets['train']]; te=[pred(Tm,c)[0]==w.rule[c] for c in w.sets['test']]
    print(name,'train',np.mean(tr),'test',np.mean(te))
c=w.sets['test'][0]; p,d=pred(np.where(match,T,0),c)
print('test combo',c,'f1,f2',c//4,c%4,'truth',w.rule[c],'matched pred',p)
print('matched drive phase minus codes per quarter:')
for a in range(4):
    print(a, np.round(np.angle(d*np.exp(-1j*w.action_codes[a])),2))

# Re-creates the V16 filler sequence (history_world_vocab.make_history_world_vocab's RNG calls, copied; numpy only;
# no organism) to count distinct fillers and per-trial repeats at each depth, and filler hearings per combination.
import numpy as np
from collections import Counter
VOCAB=16; K=8; T=2; width=64; MAXP=255; N_ACTIONS=4
def seq_for(seed):
    rng=np.random.default_rng([20261104,388,seed,K,T,VOCAB])
    rng.uniform(-np.pi,np.pi,size=(VOCAB,width))
    rng.permutation(np.arange(VOCAB)%N_ACTIONS)
    s=[int(rng.integers(VOCAB))]
    while len(s)<MAXP:
        n=int(rng.integers(VOCAB-1)); s.append(n if n<s[-1] else n+1)
    return s
print('seed  D: distinct, busiest filler per trial, mean per distinct filler')
for seed in (105,106,1301,1302,1303,1304,1305,1306,1307,1308):
    s=seq_for(seed); out=[]
    for D in (16,24,32,64,128,256):
        c=Counter(s[:D-1]); out.append(f'D{D}: {len(c)}, {max(c.values())}, {(D-1)/len(c):.2f}')
    print(seed,' | '.join(out))
# filler hearings per combination: 16 trials per combination (8 contexts x 2 targets)
print()
for D,V in ((32,15),(64,15.5),(128,16)):
    for P in (48,96,108,120,160):
        print(f'D{D} P{P}: mean hearings per distinct filler = 16*P*(D-1)/V = {16*P*(D-1)/V:,.0f}')

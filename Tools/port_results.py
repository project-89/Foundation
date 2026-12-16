"""Recompute decisions from stored traces. Ties give half credit and mean cost."""
import numpy as np

from contact_panel import require

TOL = 1.e-10


def sign(x):
    return np.where(abs(x)<=TOL,0.,np.sign(x))


def games(scores, values):
    """Positive forecast picks 0. Larger value is better, regardless of units."""
    truth = sign(values[:,0]-values[:,1])
    out = {}
    for name,vec in scores.items():
        side = sign(np.asarray(vec))
        got = values.mean(axis=1)+.5*side*(values[:,0]-values[:,1])
        out[name] = dict(right=float(np.sum((1.+side*truth)/2)),
                         ties=int(sum(side==0)), mean=float(got.mean()),
                         regret=float(np.mean(values.max(axis=1)-got)))
    return out


def toy_stats(pre,post):
    c = np.array(post["compliance"])
    names = pre["scores"]
    y = sign(c[:,0]-c[:,1])
    # Count each contrast just once. Reversal of port labels is a check.
    base = np.arange(0,len(y),4)
    switched = base[y[base]*y[base+1]<0]
    high = [i for i in base if min(pre["cases"][i]["pins"])==.125]
    def metrics(idx):
        j = np.array([[i,i+1] for i in idx],int).ravel()
        if len(j)==0:
            return {}
        return games({k:np.asarray(v)[j] for k,v in names.items()}, c[j])
    main, hard = metrics(base), metrics(high)
    flipped = sum(int(i in switched) for i in high)
    require(np.allclose(c[base],c[base+3,::-1],rtol=0,atol=1.e-11)
            and np.allclose(c[base+1],c[base+2,::-1],rtol=0,atol=1.e-11),"mirrored grades")
    split = np.array(pre["history"]["living"])-np.array(pre["history"]["replay"])
    return dict(pairs=len(base),switched=len(switched),wide_switched=flipped,all=main,
                wide=hard,switched_only=metrics(switched),
                max_feedback=float(abs(split).max()), max_load=post["max_port"],
                gates=dict(return_use=flipped==4 and hard["living"]["right"]==8 and
                           hard["sham"]["right"]==8 and hard["swap"]["right"]==0 and
                           hard["cut"]["right"]==4 and post["max_port"]<np.pi,
                           living_edge=all(main["living"]["regret"]+TOL<main[k]["regret"]
                                           for k in ("fixed","replay","elastic"))))


def physical_check(packet,pre,post):
    x = np.array(pre["history"]["living"])
    require(np.array_equal(x[:,:,:2],np.array(pre["history"]["clamp"])[:,:,:2]),
            "identical local steps")
    for k,s in pre["history"].items():
        y = np.asarray(s)
        z = np.zeros(len(y))
        for row in (y[:,0]-y[:,1]).T:
            z += .1*row*np.cos(z)
        require(np.allclose(z,pre["scores"][k],atol=1.e-12,rtol=0),"rebuild selector")
    require(np.allclose(np.array(post["load"]["history"])[:,:,-80:].mean(axis=2)/.18,
                        post["load"]["compliance"],atol=1.e-12,rtol=0),"late loading")
    for start,opts,row in zip(packet["items"],pre["turns"],post["arms"],strict=True):
        require(len(row)==3 and len(opts)==2 and opts[0][3]<=opts[1][3],"fork order")
        for i,endpoint in enumerate(row):
            a = np.array(endpoint["frames"])
            cost = np.asarray(endpoint["cost"])
            trace = np.asarray(endpoint["trace"])
            impulse = 0 if i==2 else opts[i][3]
            require(np.array_equal(a[0],start["bb"]) and np.array_equal(a[1],endpoint["first_bb"])
                    and np.array_equal(a[-1],endpoint["bb"]),"trial frames")
            require(np.array_equal(trace[:11],row[0]["trace"][:11]) and
                    np.max(abs(cost[:,0]-trace[[10,11,35,59,83,96]]))<1.e-7 and
                    abs(cost[1,0]-cost[0,0]-impulse)<1.e-7,"timing")
            require(abs(endpoint["base"]+sum(cost[-1,2:])-endpoint["score"])<1.e-7,
                    "equilibrium rescore")
            hits = endpoint["hits"]
            require(len(hits)==6 and hits[0]==row[0]["hits"][0] and
                    all(0<=u<v<3*len(a[0]) and 0<w<=1.00000001
                        for snapshot in hits for u,v,w in snapshot),"contact snapshots")
            if i==2:
                require(np.array_equal(a[0],a[1]) and hits[0]==hits[1],"hold")
            else:
                left,right = map(int,opts[i][:2])
                fixed = np.r_[0:left,right+1:len(a[0])]
                require(np.array_equal(a[1,fixed],a[0,fixed]) and
                        np.max(abs(a[1,[left,right],1]-a[0,[left,right],1]))<1.e-9,
                        "anchors")


def changes(arm):
    """Group pairs crossing 0.5 at recorded checkpoints, not chemical rates."""
    sets = [{(i,j) for i,j,w in hits if w>=.5} for hits in arm["hits"]]
    lost = sets[0]-sets[-1]
    new = sets[-1]-sets[0]
    new_nodes = {i for e in new for i in e}
    return [len(lost),len(new),sum(bool(new_nodes.intersection(e)) for e in lost),
            len((sets[0]&sets[-1])-set.intersection(*sets))]


def panel_stats(pre,post,geometry):
    s = {k:np.asarray(x) for k,x in pre["scores"].items()}
    responses = np.asarray(post["load"]["compliance"])
    energies = np.array([[a["score"] for a in row] for row in post["arms"]])
    norm = lambda key: np.array([[v[key] for v in g["final"]] for g in geometry])
    rms, scaled = norm("rmsd"), norm("size_normalized")
    start = np.array([g["start"]["rmsd"] for g in geometry])
    swaps = np.array([[changes(a) for a in row] for row in post["arms"]])
    picks = sign(s["living"])
    def selected(v):
        return np.where(picks==0,(v[:,0]+v[:,1])/2,np.where(picks>0,v[:,0],v[:,1]))
    def stats(j):
        j = np.asarray(j,dtype=int)
        z = {k:v[j] for k,v in s.items()}
        def game(v):
            return games(z,v[j,:2])
        def mean(a):
            return float(a[j].mean())
        return dict(n=len(j), load=game(responses), energy=game(-energies),
                    rmsd=game(-rms), size_normalized=game(-scaled),
                    mean_start=mean(start),hold=mean(rms[:,2]),
                    better_start=int(sum(selected(rms)[j]<start[j]-TOL)),
                    better_greedy=int(sum(selected(rms)[j]<rms[j,0]-TOL)),
                    worse_greedy=int(sum(selected(rms)[j]>rms[j,0]+TOL)),
                    lost_new_replaced_restored=[mean(selected(v)) for v in swaps.transpose(2,0,1)],
                    mean_reversal_opportunity=mean((energies[:,0]>energies[:,1]+TOL)*1.),
                    selection_changes={k:int(sum(sign(v[j])!=picks[j])) for k,v in s.items()},
                    first_uphill=int(sum(selected(np.asarray(pre["turns"])[:,:,3])[j]>TOL)))
    groups = {"all":stats(range(len(geometry)))}
    for band in ("near","far"):
        groups[band] = stats([i for i,g in enumerate(geometry) if g["band"]==band])
        for pid in ("1vii","1crn","1pgb"):
            groups[pid+"_"+band] = stats([i for i,g in enumerate(geometry)
                                         if g["band"]==band and g["pid"]==pid])
    for key,idx in {"later_beats_greedy":energies[:,1]<energies[:,0]-TOL,
                    "later_beats_local":sign(s["local"])*sign(energies[:,1]-energies[:,0])<0}.items():
        groups[key] = stats(np.flatnonzero(idx)) if idx.any() else None
    p = groups["all"]
    near = [groups[k+"_near"] for k in ("1vii","1crn","1pgb")]
    def ahead(table,controls):
        return all(table["living"]["regret"]+TOL<table[c]["regret"] for c in controls)
    gates = dict(load=p["load"]["living"]["right"]>72 and ahead(p["load"],["local","clamp"]),
                 energy=p["energy"]["living"]["right"]>72 and ahead(p["energy"],["greedy","local"]),
                 feedback=all(ahead(p[k],["fixed","elastic","replay"]) for k in ("load","energy")),
                 restoration=all(-g["rmsd"]["living"]["mean"]<min(g["hold"],g["mean_start"])-TOL
                                 and all(ahead(g[k],["greedy","local","fixed","clamp"])
                                         for k in ("rmsd","size_normalized")) for g in near))
    return dict(groups=groups,gates=gates, max_load=post["load"]["max_port"],
                participation=float(np.mean(pre["fields"]["living"]["participation"])),
                far_fraction=float(np.mean(pre["fields"]["living"]["far_fraction"])))

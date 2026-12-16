"""Grade sealed paths against the counterfactual of keeping the old contact."""
from collections import defaultdict

import numpy as np

from recombination_project import MODES, TIE, SAMPLES, composite


def stats(choose, gain):
    choose = np.asarray(choose,bool)
    truth = gain>TIE
    missed = (~choose) & truth
    wrong = choose & (gain < -TIE)
    return dict(releases=int(choose.sum()), helpful=int(sum(choose & truth)),
                harmful=int(wrong.sum()), missed=int(missed.sum()),
                right=int(sum(~(wrong | missed))), ties=int(sum(abs(gain)<=TIE)),
                mean_gain=float(np.mean(choose*gain)),
                regret=float(np.mean(np.maximum(gain,0.)-choose*gain)))


def oracle(worlds, gain, keys):
    """Favorable hindsight bound for ANY rule restricted to the named data."""
    group = defaultdict(list)
    for i,w in enumerate(worlds):
        group[tuple(w[k] for k in keys)].append(i)
    decision = np.zeros(len(gain),bool)
    for ids in group.values():
        decision[ids] = sum(gain[ids])>0.
    return stats(decision,gain)


def measures(worlds, paths):
    b = np.array([w["b"] for w in worlds])
    return {action:np.stack([composite(states[:,t],b) for t in (0,2,24,48)],axis=1)
            for action,states in paths.items()}


def summary(worlds, partners, obs, pred, paths, canon):
    a,u = paths["hold"],paths["release"]
    if a.shape!=u.shape or u.shape!=(108,49,8):
        raise ValueError("paths")
    gains = u[:,:,7]-a[:,:,7]
    gain, later = gains[:,24],gains[:,48]
    truth = gain>TIE
    if not (np.all(gains[:,0]<0) and np.all(gains[:,0]==gains[partners,0])
            and np.all(a==a[partners])):
        raise ValueError("initial loss or matched keep paths")
    trace = np.array([r["readings"] for r in obs])
    if not np.array_equal(trace[:,:2],trace[partners,:2]):
        raise ValueError("observable prefix")
    if not np.allclose(pred["living"]["gains"],pred["sham"]["gains"],atol=1e-12,rtol=0):
        raise ValueError("sham")
    if not np.allclose(pred["swap"]["gains"],np.array(pred["living"]["gains"])[partners],
                       atol=1e-12,rtol=0):
        raise ValueError("swap")
    choices = {}
    for key in MODES:
        item = pred[key]
        est = np.array(item["release"])[:,:,7]-np.array(item["keep"])[:,:,7]
        if (not np.array_equal(est,np.asarray(item["gains"])) or
            not np.array_equal(est[:,-1]>TIE,item["choice"])):
            raise ValueError("unsealed choice")
        choices[key] = est[:,-1]>TIE
    live = choices["living"]
    model = np.array(pred["living"]["gains"])
    choices.update(short=model[:,SAMPLES.index(2)]>TIE,
                   greedy=model[:,0]>TIE,keep=np.zeros(len(a),bool), release=np.ones(len(a),bool))
    scores = {k:stats(v,gain) for k,v in choices.items()}
    scores["best_static"] = oracle(worlds,gain,("b","seed","pin"))
    scores["best_support"] = oracle(worlds,gain,("pin","speed"))
    # Every pair changes only remote speed. Exclude ties from the reversal count.
    left = np.arange(len(a))<partners
    opposite = (truth & (gain[partners]<-TIE)) | (truth[partners] & (gain<-TIE))
    split = left & opposite
    both = (truth==live)&(truth[partners]==live[partners])
    hits = int(sum(split & both))
    def closes(t):
        # Open old gate, majority replacement above ignition, main K regrowing.
        late = u[:,t,:]
        return ((np.maximum(np.cos(late[:,0]),0.)**2<.01) &
                (late[:,3]<.25*u[:,0,3]) &
                (np.minimum(np.cos(late[:,0]),0.)**2*np.sin(late[:,1])>2/3) &
                (late[:,4]>np.min(u[:,:t,4],axis=1)+TIE))
    exchange = closes(24)
    persistent = exchange & truth & closes(48) & (later>TIE)
    ah,ar = canon["hold"][:,:,0],canon["release"][:,:,0]
    product = ar[:,2]-ah[:,2]
    net = ar[:,2]-ah[:,0]
    dual = truth & (product>TIE) & (net>TIE)
    capital = {}
    for key in ("living","fixed","replay","blind","rounded"):
        c = np.array(pred[key]["product"])
        choose = (c[:,1,0]-c[:,0,0])>TIE
        if not np.array_equal(choose,pred[key]["product_choice"]):
            raise ValueError("product choices")
        capital[key] = stats(choose,product)
    capital.update(free_choice=stats(live,product),keep=stats(choices["keep"],product),
                   release=stats(choices["release"],product),
                   best_static=oracle(worlds,product,("b","seed","pin")),
                   best_support=oracle(worlds,product,("pin","speed")))
    def wins(table,opponents):
        return all(table["living"]["regret"]+TIE<table[c]["regret"] for c in opponents)
    def errors(key):
        return {k:float(np.max(abs(np.asarray(pred[key][k])-
                         np.array([w[k] for w in worlds])))) for k in ("pin","speed")}
    easy = ("best_static","best_support","short","greedy","swap")
    return dict(total=len(a),positive=int(sum(truth)),pairs=int(sum(left)),
                opposite=int(sum(split)),paired_right=hits,score=scores,canonical=capital,
                worst_calibration=errors("living"),rounded_calibration=errors("rounded"),
                min_loss=float(-gains[:,0].max()),max_loss=float(-gains[:,0].min()),
                mean_absolute_forecast_error=float(np.mean(abs(model[:,-1]-gain))),
                recombined=int(sum(exchange)),successful_exchange=int(sum(exchange & truth)),
                successful_selected=int(sum(exchange & truth & live)),
                still_ahead=int(sum(truth & (later>TIE))),persistent=int(sum(persistent)),
                persistent_selected=int(sum(persistent & live)),
                positive_late=int(sum(later>TIE)),rank_changes=int(sum(truth!=(later>TIE))),
                later_score=stats(live,later),above_original=int(sum(u[:,24,7]>a[:,0,7]+TIE)),
                product_above_hold=int(sum(product>TIE)),product_above_initial=int(sum(net>TIE)),
                product_agrees=int(sum(truth==(product>TIE))),dual=int(sum(dual)),
                dual_recombined=int(sum(dual & exchange)), dual_selected=int(sum(dual & live)),
                forecast_depth={str(t):stats(model[:,j]>TIE,gain) for j,t in enumerate(SAMPLES)},
                gates=dict(contrast=bool(sum(split)>=8 and sum(exchange & truth)>=8),
                           projection=bool(sum(split)>=8 and hits>=.75*sum(split) and
                                           scores["living"]["right"]>=81 and wins(scores,easy)),
                           feedback=wins(scores,("fixed","replay")),
                           rounded=all(scores["rounded"]["regret"]+TIE<scores[k]["regret"]
                                       for k in easy),
                           canonical=bool(sum(product>TIE)>=8 and sum(product<-TIE)>=8 and
                                          wins(capital,("best_static","best_support","keep","release")))))

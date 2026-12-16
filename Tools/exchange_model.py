"""Hydration accounting and contact dynamics on one anonymous record at a time."""
import ctypes as ct
from concurrent.futures import ThreadPoolExecutor
import gzip
import json
from pathlib import Path
import subprocess
import sys

import numpy as np

from bend_model import FIELDS, FLAGS, HERE, STARTS, lp100, properties, ptr, ref, require
from contact_panel import digest, encode, sidecar
from water_model import EXTRA, KAPPA, trans

# Polar geometry rule, exchange channel and original contact schedule.
# Rule 0 reruns the original C1 living code unchanged. Schedules are
# 0 absent, 1 held high, 2 living, 3 held at initial optimum.
ARMS = dict(prior=(0,0,2),backbone=(1,0,2),product=(2,0,2),exact=(3,0,2),
            held=(3,1,2),frozen=(3,1,1),local=(3,3,3),living=(3,2,2))
STAGES = ("eq","matched","harmonic")
EVENTS = ("strengthened","released","peak_credit","max_increase","min_increase","drop")


def load(work):
    path = work/"exchange.so"
    subprocess.run(["clang++",*FLAGS,str(HERE/"exchange_relax.cpp"),"-o",str(path)],check=True)
    require(lp100.compile_benchmark(work)==
            "c29531c449582fcd9a2e17970905a6b20efe2669f371f97cc162718831f01bdb","LP100")
    lp100.init_worker(work)
    lib = ct.CDLL(str(path))
    p,i,f = ct.c_void_p,ct.c_int,ct.c_double
    lib.exchange_run.argtypes = [i,p,p,p,p,i,i,i,i,f,p,p,p,p,p,p,p,p]
    lib.exchange_run.restype = i
    lib.exchange_probe.argtypes = [i,p,p,p,p,i,i,f,p,p,p,p]
    lib.exchange_probe.restype = f
    lib.exchange_turn_check.argtypes = [i,p,p,p,p,i,i,f]
    lib.exchange_turn_check.restype = f
    return lib


def ledger(info,buf,law,channel):
    rows = buf[:int(info[0])]
    b,y,k = rows[:,2:].T
    require(np.isfinite(rows).all() and np.isfinite(info).all(),"site finiteness")
    require(((b>=0)&(b<1)&(y>=0)&(y<=1)&(k>=0)&(k<=3)).all(),"site range")
    deficit = np.maximum(0.,b-y)
    require(np.allclose(1.-b+np.minimum(b,y)+deficit,1.,rtol=0.,atol=1e-12),"partition")
    require((deficit<=b*(1.-y)+1.e-12).all(),"deficit bound")
    cost = 1.60*np.sum(b*(1.-y) if law==2 else deficit)
    require(abs(info[1]-cost)<1.e-8 and info[2]>=-1.e-8,"group costs")
    if channel!=2:
        require(not info[3:].any(),"held channel changed")
    if channel==0:
        require(info[2]==0. and not k.any(),"inactive channel")
    elif channel==1:
        require((k==lp100.k_hi).all(),"high channel")
    return rows.tolist(),dict(zip(EVENTS,info[3:].tolist(),strict=True))


def trial(lib,aa,data,x,stiffness,arm,start):
    law,channel,mode = ARMS[arm]
    n = len(aa)
    phase, delta = np.empty(n,np.int32), np.empty(3*n-2)
    metrics, trace = np.empty(len(FIELDS)+len(EXTRA)), np.empty(225)
    bb, theta = np.empty((n,4,3)), np.empty_like(x)
    info, buf = np.zeros(9),np.empty((3*n,5))
    code = lib.exchange_run(n,ptr(aa),ptr(data),ptr(x),ptr(stiffness),law,channel,mode,start,
                         lp100.k_hi,ptr(delta),ptr(phase),ptr(metrics),ptr(trace),ptr(bb),ptr(theta),ptr(info),ptr(buf))
    require(code==0,f"descent or domain error in {arm} at step {code}")
    sites, updates = ledger(info,buf,law,channel)
    parts = dict(zip((*FIELDS,*EXTRA),metrics.tolist(),strict=True))
    rama, clash0 = parts.pop("rama"), parts.pop("initial_clash")
    eq, matched = parts.pop("eq"), parts.pop("matched")
    phi = trans(theta[2])
    harmonic = float(.5*KAPPA*(phi @ phi))
    omega = float(KAPPA*np.sum(1.+np.cos(theta[2,1:])))
    require(np.max(abs(delta))<=np.deg2rad(8.)+1.e-12, "bend cap")
    require((abs(phi)<=np.maximum(abs(trans(x[2])),np.deg2rad(15.))+1.e-12).all(),"omega cap")
    require(theta[2,0]==x[2,0] and
            theta[0,0]==x[0,0] and theta[1,-1]==x[1,-1],"fixed torsions")
    require(abs(parts["spring"]-.5*np.resize(stiffness,len(delta)) @ delta**2)<1e-8,"spring")
    require(abs(parts["donor_b"]+parts["acceptor_b"]-parts["paired"]-
                parts["polar"]/1.60)<1e-8,"polar partition")
    require(-1e-9<=parts["excess"]<=-parts["hydrophobic"]+1e-8,"saturation")
    # The inherited polar diagnostic is always the old backbone product.
    base_polar = parts["polar"]
    parts["old_backbone_polar"] = base_polar
    parts["polar"] = base_polar if law==0 else float(info[1])
    correction = parts["excess"]+parts["polar"]
    require(abs(eq-sum(parts[k] for k in FIELDS[2:] if k!="raw"))<1e-7, "components")
    require(abs(parts["raw"]+rama+harmonic+correction+info[2]-trace[-5])<1e-7,
            "raw trace endpoint")
    sweeps = trace[1:].reshape(32,7)
    require(sweeps[:,5].max()<=.125 and sweeps[:,6].max()<=.0625,"movement guard")
    if mode!=2:
        require(np.array_equal(sweeps[:,1],sweeps[:,2]),"frozen strengths")
    mask = (data[:,2]>.35) & (data[:,5]<1.)
    return dict(start=start, eq=eq+rama+omega+correction, matched=matched+rama+omega+correction,
                sites=sites,updates=updates,lag=float(info[2]),
                shadow=eq+rama+omega+parts["excess"]+float(info[1]) if law==0 else None,
                harmonic=eq+rama+harmonic+correction, terms=parts, rama=rama,
                omega=omega, harmonic_cost=harmonic, amides=theta[2].tolist(),
                phase=phase[mask].tolist(), delta=delta.tolist(), bb=bb.tolist(),
                twists=theta[:2].tolist(), trace=trace.tolist(), initial_clash=clash0)


def predict(lib,item,stiffness):
    aa = np.array(item["sequence"],np.int32)
    x = np.array(item["torsions"],float)
    data = properties(aa)
    ini = ref.eval_state_py(lp100.lib,aa,ref.default_params(),*x,0,0.)
    omega = ini["E_omega"]
    arms = {a:[trial(lib,aa,data,x,stiffness,a,s) for s in STARTS] for a in ARMS}
    return dict(torsion_sha256=digest(x.tobytes()),initial_rama=ini["E_rama"],
                initial_omega=omega, initial_bb=ini["pos"][:,:4].tolist(), arms=arms)


def run(source,output,work,workers):
    blob = source.read_bytes()
    payload = json.loads(gzip.decompress(blob))
    k = np.array(payload["stiffness"],float)
    lib = load(work)
    rows = []
    with ThreadPoolExecutor(max_workers=workers) as pool:
        for i,s in enumerate(pool.map(lambda r:predict(lib,r,k),payload["cases"]),1):
            rows.append(s)
            if i%24==0 or i==6:
                print(i,"relaxed",flush=True)
    raw = dict(input_sha256=digest(blob),rows=rows)
    output.write_bytes(gzip.compress(encode(raw),compresslevel=4,mtime=0))
    output.with_name(output.name+".sha256").write_text(sidecar(output))
    print(sidecar(output),flush=True)


if __name__=="__main__":
    run(*map(Path,sys.argv[1:4]),int(sys.argv[4]))

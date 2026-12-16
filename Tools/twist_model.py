"""Independent numerical worker. A single call to predict sees one anonymized structure."""
import ctypes as ct
from concurrent.futures import ThreadPoolExecutor
import gzip
import json
from pathlib import Path
import subprocess
import sys

import numpy as np

from bend_model import (FIELDS, FLAGS, HERE, STARTS, lp100, properties, ptr, ref,
                        require, trial as bend_trial)
from contact_panel import digest, encode, sidecar

LEGACY = dict(rigid="free_rigid", bend="free_elastic")
NEW = dict(damped=0, frozen=1, living=2, local_frozen=3)
ARMS = (*LEGACY, *NEW)
STAGES = ("eq", "matched")


def load(work):
    path = work/"twist.so"
    subprocess.run(["clang++", *FLAGS, str(HERE/"twist_relax.cpp"), "-o", str(path)], check=True)
    require(lp100.compile_benchmark(work) ==
            "c29531c449582fcd9a2e17970905a6b20efe2669f371f97cc162718831f01bdb", "LP100")
    lp100.init_worker(work)
    lib = ct.CDLL(str(path))
    p, i, f = ct.c_void_p, ct.c_int, ct.c_double
    lib.elastic_run.argtypes = [i,p,p,p,p,i,i,i,f,p,p,p,p,p]
    lib.elastic_run.restype = i
    lib.twist_run.argtypes = [i,p,p,p,p,i,i,f,p,p,p,p,p,p]
    lib.twist_run.restype = i
    lib.twist_probe.argtypes = [i,p,p,p,p,i,f,p,p,p,p]
    lib.twist_probe.restype = f
    return lib


def coupled(lib, aa, data, x, stiffness, arm, start, omega):
    n = len(aa)
    phase, delta = np.empty(n,np.int32), np.empty(3*n-2)
    metrics, trace = np.empty(len(FIELDS)+2), np.empty(1+32*7)
    bb, theta = np.empty((n,4,3)), np.empty_like(x)
    code = lib.twist_run(n, ptr(aa), ptr(data), ptr(x), ptr(stiffness), NEW[arm], start,
                         lp100.k_hi, ptr(delta), ptr(phase), ptr(metrics), ptr(trace),
                         ptr(bb), ptr(theta))
    require(code == 0, f"descent or domain error, {arm} at step {code}")
    parts = dict(zip(FIELDS, metrics[:-2].tolist(), strict=True))
    rama, initial_clash = metrics[-2:].tolist()
    eq = parts.pop("eq")+rama+omega
    matched = parts.pop("matched")+rama+omega
    require(abs(eq-rama-omega-sum(v for k,v in parts.items() if k!="raw")) < 1e-7, "score")
    require(abs(parts["raw"]+rama-trace[-5]) < 1e-7, "trace endpoint")
    require(abs(parts["spring"]-.5*np.resize(stiffness,len(delta)) @ delta**2) < 1e-8, "spring")
    require(np.max(abs(delta)) <= np.deg2rad(8.)+1.e-12, "bend cap")
    require(np.array_equal(theta[2],x[2]) and theta[0,0]==x[0,0] and theta[1,-1]==x[1,-1],
            "fixed torsions")
    if arm == "damped":
        require(np.array_equal(theta,x), "damped bend")
    sweeps = trace[1:].reshape(32,7)
    require(sweeps[:,5].max()<=.125 and sweeps[:,6].max()<=.0625, "trust region")
    if "frozen" in arm:
        require(np.array_equal(sweeps[:,1],sweeps[:,2]), "frozen contacts")
    mask = (data[:,2]>.35) & (data[:,5]<1.)
    return dict(start=start, eq=eq, matched=matched, terms=parts, rama=rama,
                phase=phase[mask].tolist(), delta=delta.tolist(), bb=bb.tolist(),
                twists=theta[:2].tolist(), trace=trace.tolist(), initial_clash=initial_clash)


def predict(lib, item, stiffness):
    aa = np.array(item["sequence"], np.int32)
    x = np.array(item["torsions"], float)
    data = properties(aa)
    ini = ref.eval_state_py(lp100.lib, aa, ref.default_params(), *x, 0, 0.)
    rama, omega = ini["E_rama"], ini["E_omega"]
    arms = {arm:[coupled(lib,aa,data,x,stiffness,arm,start,omega) for start in STARTS]
            for arm in NEW}
    for arm, old in LEGACY.items():
        trials = arms[arm] = []
        for start, control in zip(STARTS,arms["damped"],strict=True):
            t = bend_trial(lib,aa,data,x,stiffness,old,start,rama+omega)
            t.update(rama=rama, twists=x[:2].tolist(), initial_clash=control["initial_clash"])
            require(abs(t["trace"][0]+rama-control["trace"][0])<1.e-7, "initial energy")
            trials.append(t)
    return dict(torsion_sha256=digest(x.tobytes()), omega=omega, initial_rama=rama, arms=arms)


def run(source, output, work, workers):
    blob = source.read_bytes()
    payload = json.loads(gzip.decompress(blob))
    k = np.array(payload["stiffness"], float)
    lib = load(work)
    with ThreadPoolExecutor(max_workers=workers) as pool:
        rows = list(pool.map(lambda t: predict(lib,t,k), payload["cases"]))
    raw = dict(input_sha256=digest(blob), rows=rows)
    output.write_bytes(gzip.compress(encode(raw), compresslevel=4, mtime=0))
    output.with_name(output.name+".sha256").write_text(sidecar(output))
    print(sidecar(output),flush=True)


if __name__ == "__main__":
    run(*map(Path,sys.argv[1:4]),int(sys.argv[4]))

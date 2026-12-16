"""Seal the projected choices before generating either physical future."""
from pathlib import Path
from collections import defaultdict
import platform
import sys

import numpy as np
import scipy

from port_study import digest, encode, get, git, put
from recombination_project import METRIC, ROOT, altered, intervention, predict
from recombination_physics import execute, grid, observations
from recombination_grade import measures, summary
from exchange_replay import verify

DOC = ROOT / "docs/audits/contact-projection"
HERE = ROOT / "Tools"


def manifest():
    if git("status","--porcelain","--untracked-files=all"):
        raise ValueError("dirty entry or exit")
    inputs = [DOC/"protocol.md", METRIC, HERE/"port_study.py", HERE/"exchange_replay.py",
              ROOT/"Foundation/Rung3_Biology/LivingPeptideCliffordRotorsAndKineticAnnealing.lean",
              *HERE.glob("recombination_*.py")]
    data = {str(f.relative_to(ROOT)):digest(f.read_bytes()) for f in inputs}
    return dict(head=git("rev-parse","HEAD"),sources=data,pre_run_bundle_sha256=digest(encode(data)),
                python=platform.python_version(),numpy=np.__version__,scipy=scipy.__version__)


def partners(worlds):
    pairs = defaultdict(list)
    for i,w in enumerate(worlds):
        pairs[w["pair"]].append(i)
    idx = np.empty(len(worlds),int)
    for i,j in pairs.values():
        a,b = worlds[i],worlds[j]
        if any(a[k]!=b[k] for k in ("b","seed","pin")) or a["speed"]==b["speed"]:
            raise ValueError("pair mismatch")
        idx[i],idx[j] = j,i
    return idx


def check(folder):
    lock = get(folder/"source.json")
    if digest(encode(lock["sources"]))!=lock["pre_run_bundle_sha256"]:
        raise ValueError("source digest")
    for name,h in lock["sources"].items():
        if digest((ROOT/name).read_bytes())!=h:
            raise ValueError(name)
    obs = get(folder/"readings.json.gz")
    forecasts = get(folder/"forecasts.json.gz")
    plant = get(folder/"paths.json.gz")
    worlds = plant["worlds"]
    if worlds!=grid() or encode(observations(worlds))!=encode(obs):
        raise ValueError("calibration")
    paths = {k:np.asarray(plant["paths"][k]) for k in ("hold","release")}
    canon = measures(worlds,paths)
    if encode(canon)!=encode(plant["canon"]):
        raise ValueError("product readout")
    result = summary(worlds,partners(worlds),obs,forecasts,paths,canon)
    if encode(result)!=encode(get(folder/"results.json")):
        raise ValueError("decision reconstruction")
    if encode(verify(worlds,paths))!=encode(get(folder/"verification.json")):
        raise ValueError("independent reconstruction")
    print("Verified all decisions, summaries, physical traces and product readouts",flush=True)


def run(folder):
    lock = manifest()
    folder.mkdir(parents=True,exist_ok=False)
    put(folder/"source.json",lock)
    worlds = grid()
    j = partners(worlds)
    put(folder/"readings.json.gz",observations(worlds))
    obs = get(folder/"readings.json.gz")
    pre = predict(obs)
    for key in ("sham","swap"):
        pre[key] = intervention(altered(obs,j,sham=key=="sham"))
    seal = put(folder/"forecasts.json.gz",pre)
    # The continuations know only initial states, intervention and plant.
    paths,checks = {},{}
    for key in ("hold","release"):
        paths[key],checks[key] = execute(worlds,key=="release")
    canon = measures(worlds,paths)
    put(folder/"paths.json.gz",dict(worlds=worlds,paths=paths,canon=canon,checks=checks))
    put(folder/"verification.json",verify(worlds,paths))
    pred = get(folder/"forecasts.json.gz",seal)
    put(folder/"results.json",summary(worlds,j,obs,pred,paths,canon))
    check(folder)
    if manifest()!=lock:
        raise ValueError("source changed during run")


if __name__=="__main__":
    if len(sys.argv)!=3 or sys.argv[1] not in ("run","check"):
        raise SystemExit("usage: python Tools/recombination_study.py run|check DIR")
    (run if sys.argv[1]=="run" else check)(Path(sys.argv[2]).resolve())

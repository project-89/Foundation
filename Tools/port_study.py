"""Run with an empty ignored destination, or verify a saved run with 'check DIR'."""
from hashlib import sha256
import gzip
import json
from pathlib import Path
import platform
import subprocess
import sys
from tempfile import TemporaryDirectory

import numpy as np
import scipy

from port_audit import audit
from port_lattice import toy_predictions, outcome
from port_results import physical_check, toy_stats, panel_stats
from port_panel import build, predict, settle

ROOT = Path(__file__).resolve().parents[1]
DOC = ROOT / "docs/audits/port-return"
DATA = DOC.parent / "water-response"
PINS = {"inputs":"ccb754e53eca4e8ef5701d1ea871c54b945309172d9ef9a04909dfa2fef283cf",
        "labels":"fa28baac8d0e0a310552267129d9031f813d580a5e4edb890868817089d2a3ad"}


def git(*args):
    return subprocess.check_output(["git",*args],cwd=ROOT,text=True).strip()


def digest(b):
    return sha256(b).hexdigest()


def encode(obj):
    def convert(x):
        if isinstance(x,(np.ndarray,np.generic)):
            return x.tolist()
        raise TypeError(type(x))
    return (json.dumps(obj,sort_keys=True,separators=(",",":"),allow_nan=False,default=convert)+"\n").encode()


def put(file,obj):
    b = encode(obj)
    if file.suffix==".gz":
        b = gzip.compress(b,compresslevel=5,mtime=0)
    with file.open("xb") as f:
        f.write(b)
    (file.parent/(file.name+".sha256")).write_text(f"{digest(b)}  {file.name}\n")
    print(file.name,digest(b),flush=True)
    return digest(b)


def get(file,pin=None):
    b = file.read_bytes()
    if pin is None:
        pin = (file.parent/(file.name+".sha256")).read_text().split()[0]
    if digest(b)!=pin:
        raise ValueError(file.name)
    return json.loads(gzip.decompress(b) if file.suffix==".gz" else b)


def archive(key):
    return get(DATA/(key+".json.gz"),PINS[key])


def manifest():
    if git("status","--porcelain","--untracked-files=all"):
        raise ValueError("unclean study entry")
    names = [p for p in git("ls-files","Tools").splitlines()
             if p.endswith((".py",".cpp",".hpp"))]
    names += [str((DOC/"protocol.md").relative_to(ROOT))]
    names += ["experiments/lattice_physics/"+p for p in (
        "exp_lp099_living_pdb_protein_folding.py", "exp_lp100_summary.py",
        "exp_lp100_multiscale_living_protein_folding.py",
        "results/exp_lp096_r3d_10elem_form_factors.json")]
    sources = {p:digest((ROOT/p).read_bytes()) for p in names}
    return dict(head=git("rev-parse","HEAD"),sources=sources,archives=PINS,
                pre_run_bundle_sha256=digest(encode(sources)), python=platform.python_version(),
                numpy=np.__version__,scipy=scipy.__version__,
                compiler=subprocess.check_output(["clang++","--version"],text=True).splitlines()[0])


def readout(folder):
    # The sealed endpoints are opened and verified before label access.
    toy = get(folder/"toy.json.gz")
    loaded = get(folder/"loads.json.gz")
    pre = get(folder/"choices.json.gz")
    post = get(folder/"endpoints.json.gz")
    packet = archive("inputs")
    physical_check(packet,pre,post)
    verification = audit(toy,loaded)
    labels = archive("labels")
    if labels["input_sha256"]!=PINS["inputs"]:
        raise ValueError("archive pairing")
    from port_structure import grade
    geo = grade(packet["items"],post["arms"],labels["cases"])
    return geo,dict(toy=toy_stats(toy,loaded),panel=panel_stats(pre,post,geo),
                    reconstruction=verification)


def check(folder):
    pin = get(folder/"source.json")
    if digest(encode(pin["sources"]))!=pin["pre_run_bundle_sha256"]:
        raise ValueError("pre-run bundle")
    for p,h in pin["sources"].items():
        if digest((ROOT/p).read_bytes())!=h:
            raise ValueError(p)
    geo, stats = readout(folder)
    if any(encode(obj)!=encode(get(folder/file)) for obj,file in
           [(geo,"geometry.json.gz"),(stats,"results.json")]):
        raise ValueError("results mismatch")
    print("Verified source, raw rows, geometry, numerical audit and summaries",flush=True)


def run(folder):
    lock = manifest()
    folder.mkdir(parents=True,exist_ok=False)
    put(folder/"source.json",lock)
    graphs,pre = toy_predictions()
    put(folder/"toy.json.gz",pre)
    put(folder/"loads.json.gz",outcome(graphs))
    audit(get(folder/"toy.json.gz"),get(folder/"loads.json.gz"))
    packet = archive("inputs")
    if set(packet)!={"springs","items","fixtures"} or len(packet["items"])!=144:
        raise ValueError("anonymous archive")
    with TemporaryDirectory(dir=folder) as work:
        lib = build(Path(work))
        seal = put(folder/"choices.json.gz",predict(lib,packet))
        put(folder/"endpoints.json.gz",settle(lib,packet,get(folder/"choices.json.gz",seal)))
    get(folder/"choices.json.gz",seal)
    if manifest()!=lock:
        raise ValueError("source or choices changed")
    geo,stats = readout(folder)
    put(folder/"geometry.json.gz",geo)
    put(folder/"results.json",stats)
    check(folder)
    if manifest()!=lock:
        raise ValueError("dirty exit")


if __name__=="__main__":
    if len(sys.argv)!=3 or sys.argv[1] not in ("run","check"):
        raise SystemExit("usage: python Tools/port_study.py run|check DIR")
    (run if sys.argv[1]=="run" else check)(Path(sys.argv[2]).resolve())

"""Run the registered comparison. No selection process receives a reference file."""
import gzip
import json
from pathlib import Path
import subprocess
import sys
from tempfile import TemporaryDirectory

import numpy as np

from contact_panel import digest, encode, git, require
from return_study import DOC as OLD, manifest
from tip_archive import HERE, ROOT, checked, pack, save

DOC = ROOT/"docs/audits/water-response"
PINS = {
    "original":("5e8f648f697d4fc557a6d6a9f60369b44876946664b33064be6bf833930b88df",
                "d01a04382d1c691739fa6f0247d31f3f6f653a694864df7f79f8b64185462068",
                "d88690c82380c0038bf2835132cd61620a9b73ad987d2739b6b9f43ca49ed366"),
    "reserve":("3bf8f5de4ccd103c1948b12381fadc8d805e880f7c428fe6a9e2cbf9d7616a11",
               "5252afb1b24389924a9fd3696aef6dfc05f8fc753ce06a125dcd82399db52d2f",
               "3a1869879aa160278dd19ac43b8237e4a1c758ec2010f1cd1ce7f38e89a91b00")}


def lock():
    info = manifest()
    files = [DOC/"protocol.md",HERE/"WaterResponse.lean",HERE/"exchange_geometry.hpp",
             HERE/"check_collective_return.py",HERE/"check_response.py",
             *HERE.glob("response_*.*"),*HERE.glob("test_response*.*")]
    info["sources"].update({str(p.relative_to(ROOT)):digest(p.read_bytes()) for p in files})
    info.update(pre_run_bundle_sha256=digest(encode(info["sources"])),archives=PINS)
    return info


def prepare(folder):
    flat,fixtures,springs = [],[],None
    for source,(input_pin,label_pin,_) in PINS.items():
        path = OLD if source=="original" else OLD/source
        raw,meta = (checked(path/(name+".json.gz")) for name in ("inputs","labels"))
        require((digest(raw),digest(meta))==(input_pin,label_pin),"pool hashes")
        packet,labels = [json.loads(gzip.decompress(x)) for x in (raw,meta)]
        if springs is None:
            springs = packet["springs"]
        require(packet["springs"]==springs and labels["input_sha256"]==input_pin,"pool metadata")
        for pair in packet["fixtures"]:
            pid = labels["cases"][pair[0]]["pid"]
            if (pid=="1vii") != (source=="original"):
                continue
            require(labels["provenance"][pid]["balance"]["ok"],"matched sample")
            fixtures.append([len(flat),len(flat)+1])
            for i in pair:
                flat.append((packet["items"][i],dict(labels["cases"][i],old=i)))
    require(len(flat)==144,"panel count")
    rng = np.random.default_rng(89310001)
    order = rng.permutation(len(flat))
    inverse = np.argsort(order)
    pairs = [rng.permutation(inverse[fixtures[j]]).tolist() for j in rng.permutation(len(fixtures))]
    raw = pack(dict(springs=springs,items=[flat[i][0] for i in order],fixtures=pairs))
    save(folder/"inputs.json.gz",raw)
    save(folder/"labels.json.gz",pack(dict(cases=[flat[i][1] for i in order],input_sha256=digest(raw))))


def run(folder):
    require(not git("status","--porcelain","--untracked-files=all"),"dirty entry")
    folder.mkdir(parents=True,exist_ok=False)
    start = lock()
    save(folder/"source.json",encode(start))
    prepare(folder)
    print("anonymous input",digest(checked(folder/"inputs.json.gz")),flush=True)
    with TemporaryDirectory(dir=folder) as work:
        subprocess.run([sys.executable,str(HERE/"response_worker.py"),work,
                        str(folder/"inputs.json.gz"),str(folder)],cwd=work,check=True)
    print("sealed",digest(checked(folder/"choices.json.gz")),flush=True)
    from response_grade import grade
    grade(folder,PINS)
    print("graded",digest(checked(folder/"results.json")),flush=True)
    from check_response import check
    save(folder/"verification.json",encode(check(folder)))
    require(not git("status","--porcelain") and lock()==start,"dirty exit")
    print("verified",digest(checked(folder/"verification.json")),flush=True)


if __name__=="__main__":
    run(Path(sys.argv[1]).resolve())

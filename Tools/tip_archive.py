"""Pinned, candidate-only endpoint packet. The native probes have separate files."""
import gzip
import json
from pathlib import Path

from contact_panel import digest, encode, require
from twist_study import BLIND, ROOT, checked, save

HERE = Path(__file__).resolve().parent
PRIOR = ROOT/"docs/audits/hydration-exchange"
DOC = ROOT/"docs/audits/heavy-tips"
INPUT = PRIOR/"candidates.json.gz"
PROBE_INPUT = PRIOR/"probes.json.gz"
SOURCES = ("living","frozen")
PINS = {
    INPUT:"0848d8f069d481b42915383b9151ab450c2f20cf587439a92ec9fa4fdcf5603b",
    PROBE_INPUT:"815557f88ab39cb5995acf8bc89be5051db1b591626e1f73d13c9b6a329aee6d",
    BLIND:"9415deb87967c7ccf33d22120a253c9d3a89796c6a3a905d14d47947ce75f073",
    PRIOR/"probe-input.json.gz":"ea187ce66072235a993c92544684fd80b032ec5003d41e62a5e1371e97832963",
    PRIOR/"scores.json":"f951a7f8804b7b258315bbef1be5fe2933437aa8e4bd1d4784a9c8ade82d79d6",
    PRIOR/"selections.json":"95d735b384b9b420342897cf4b47f833e21e724dc1b0243dbf042e285cbd31e5"}


def read(path):
    payload = checked(path)
    require(digest(payload)==PINS[path],path.name)
    return json.loads(gzip.decompress(payload) if path.suffix==".gz" else payload)


def cases(probes=False):
    import numpy as np
    inputs = PRIOR/"probe-input.json.gz" if probes else BLIND
    rows = read(PROBE_INPUT if probes else INPUT)
    require(rows["input_sha256"]==PINS[inputs],"archive input")
    for case,row in zip(read(inputs)["cases"],rows["rows"],strict=True):
        require(digest(np.array(case["torsions"],float).tobytes())==row["torsion_sha256"],"order")
        yield dict(sequence=case["sequence"],arms={name:row["arms"][name] for name in SOURCES})


def pack(obj):
    return gzip.compress(encode(obj),compresslevel=5,mtime=0)

"""Prediction worker. Its only structure inputs are sequence and torsions."""
import ctypes as ct
import gzip
import json
from pathlib import Path
import subprocess
import sys
from concurrent.futures import ThreadPoolExecutor

import numpy as np

from centered_contact import AROM, HYDRO, fractions, lp100, ref, require
from contact_panel import digest, encode, sidecar
from pocket_contacts import ACCEPT, CHARGE, DONOR, TIP
from side_rotor import LENGTH, RADIUS, STARTS

HERE = Path(__file__).resolve().parent
CPP = ("elastic_chain.hpp", "elastic_environment.hpp", "elastic_contacts.hpp", "elastic_relax.cpp")
FLAGS = ("-std=c++17", "-O3", "-ffp-contract=off", "-Wall", "-Wextra", "-Werror", "-fPIC", "-shared")
# Chemistry 0 old, 1 signed, 2 no mismatch, 3 sterics. Mode 0 rigid / 1 frozen / 2 living.
ARMS = {"rigid": (0, 0), "frozen": (0, 1), "living": (0, 2),
        "signed_rigid": (1, 0), "signed_elastic": (1, 2), "free_rigid": (2, 0),
        "free_frozen": (2, 1), "free_elastic": (2, 2), "steric": (3, 0),
        "steric_elastic": (3, 2), "local_frozen": (0, 3)}
FIELDS = ("eq", "matched", "clash", "spring", "burial", "flory", "debye", "raw",
          "backbone_hb", "disulfide", "salt", "hydrophobic", "directional",
          "opposite", "mismatch", "like")


def load(root):
    binary = root/"bend.so"
    subprocess.run(["clang++", *FLAGS, str(HERE/CPP[-1]), "-o", str(binary)], check=True)
    kernel = lp100.compile_benchmark(root)
    require(kernel == "c29531c449582fcd9a2e17970905a6b20efe2669f371f97cc162718831f01bdb", "kernel")
    lp100.init_worker(root)
    lib = ct.CDLL(str(binary))
    p, i, f = ct.c_void_p, ct.c_int, ct.c_double
    lib.elastic_run.argtypes = [i,p,p,p,p,i,i,i,f,p,p,p,p,p]
    lib.elastic_run.restype = i
    lib.elastic_probe.argtypes = [i,p,p,p,p,i,f,p,p,p,p]
    lib.elastic_probe.restype = f
    return lib


def properties(aa):
    return np.ascontiguousarray(np.column_stack(
        (LENGTH, RADIUS, HYDRO, AROM, CHARGE, fractions("living"), DONOR, ACCEPT, TIP))[aa])


def ptr(v):
    require(v.flags.c_contiguous and v.dtype in (np.int32, np.float64), "array layout")
    return v.ctypes.data


def trial(lib, aa, data, x, stiffness, arm, start, invariant):
    n = len(aa)
    delta, phase = np.empty(3*n-2), np.empty(n, np.int32)
    values, trace, bb = np.empty(len(FIELDS)), np.empty(161), np.empty((n, 4, 3))
    code = lib.elastic_run(n, ptr(aa), ptr(data), ptr(x), ptr(stiffness), *ARMS[arm],
                           start, lp100.k_hi, ptr(delta), ptr(phase), ptr(values), ptr(trace), ptr(bb))
    require(code == 0, f"energy increase or domain violation in {arm} at {code}")
    terms = dict(zip(FIELDS, values.tolist(), strict=True))
    eq, matched = terms.pop("eq")+invariant, terms.pop("matched")+invariant
    require(abs(terms["raw"]-trace[-3]) < 1e-7, "raw endpoint")
    require(abs(eq-invariant-sum(v for k, v in terms.items() if k != "raw")) < 1e-7, "energy sum")
    require(abs(terms["spring"]-.5*np.resize(stiffness, len(delta)) @ delta**2) < 1e-9,
            "spring sum")
    require(np.max(abs(delta)) <= np.deg2rad(8.)+1e-12, "bend domain")
    mask = (data[:, 2] > .35) & (data[:, 5] < 1)
    return dict(start=start, phase=phase[mask].tolist(), delta=delta.tolist(), bb=bb.tolist(),
                eq=eq, matched=matched, terms=terms, trace=trace.tolist())


def predict(lib, item, stiffness):
    aa = np.array(item["sequence"], np.int32)
    x = np.array(item["torsions"], np.float64)
    require(x.shape == (3, len(aa)), "torsions")
    data = properties(aa)
    initial = ref.eval_state_py(lp100.lib, aa, ref.default_params(), *x, 0, 0.)
    invariant = initial["E_rama"]+initial["E_omega"]
    arms = {arm: [trial(lib, aa, data, x, stiffness, arm, start, invariant) for start in STARTS]
            for arm in ARMS}
    for arm in ("rigid", "signed_rigid", "free_rigid", "steric"):
        for t in arms[arm]:
            require(np.max(abs(np.asarray(t["bb"])-initial["pos"][:, :4])) < 1e-8, "rigid parity")
    return dict(arms=arms, torsion_sha256=digest(x.tobytes()), torsion_cost=invariant)


def run(inputs, work, workers):
    payload = json.loads(gzip.decompress(inputs.read_bytes()))
    lib = load(work)
    stiffness = np.array(payload["stiffness"], float)
    rows = []
    with ThreadPoolExecutor(max_workers=workers) as pool:
        for i, record in enumerate(pool.map(lambda z: predict(lib, z, stiffness), payload["cases"]), 1):
            rows.append(record)
            if i == 6 or (i-6) % 24 == 0:
                print(i, "predicted", flush=True)
    names = payload["reference_order"]
    raw = dict(header=payload["header"], input_sha256=digest(inputs.read_bytes()),
               references=dict(zip(names, rows[:len(names)], strict=True)), candidates=rows[len(names):])
    out = inputs.parent/"predictions.json.gz"
    out.write_bytes(gzip.compress(encode(raw), compresslevel=4, mtime=0))
    out.with_name(out.name+".sha256").write_text(sidecar(out))
    print(sidecar(out), flush=True)


if __name__ == "__main__":
    run(Path(sys.argv[1]), Path(sys.argv[2]), int(sys.argv[3]))

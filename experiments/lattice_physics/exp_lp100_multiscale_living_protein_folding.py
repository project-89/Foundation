#!/usr/bin/env python3
"""EXP-LP-100. Fixed LP099 benchmark of multiscale torsion proposals and kink recovery.

Run from a clean lock with --workers 4. To compare complete deterministic bytes
repeat at the lock with the same external --output-dir. --verify recomputes a
saved receipt without starting a simulation.
"""
from __future__ import annotations

import argparse
from concurrent.futures import ProcessPoolExecutor
import ctypes as ct
import hashlib
import json
import math
from pathlib import Path
import platform
import subprocess
from tempfile import TemporaryDirectory

import numpy as np
import scipy

import exp_lp099_living_pdb_protein_folding as ref
from exp_lp100_summary import (
    BLIND, BLIND_ARMS, BLIND_SEEDS, KINK, KINK_ARMS, KINK_SEEDS, PRIMARY, summarize,
)

HERE = Path(__file__).resolve().parent
ROOT = ref.REPO_ROOT
PATCH = HERE / "exp_lp100_multiscale.patch"
PREREG = HERE / "exp-lp100-preregistration.md"
BASELINE = ref.RESULTS_DIR / "exp_lp099_results.json"
RECEIPT = ref.RESULTS_DIR / "exp_lp100_results.json"
CFLAGS = "-std=c99 -O3 -Wall -Wextra -pedantic -Werror -shared -fPIC".split()
D, I, U, P = ct.c_double, ct.c_int, ct.c_uint64, ct.byref
NULL_FRAMES = (0, None, None, None, P(I()))
NULL_CONTACTS = (0, None, None, None, None, None, P(I()))


def require(condition, explanation):
    if not condition:
        raise ValueError(explanation)


def digest(data):
    return hashlib.sha256(data).hexdigest()


def canonical(obj):
    return (json.dumps(obj, allow_nan=False, sort_keys=True, indent=2) + "\n").encode()


def git(*args):
    return subprocess.check_output(["git", *args], cwd=ROOT, text=True).strip()


def check_inputs():
    verify = ref.verify_pdb_sha256sums()
    require(verify["all_verified"] and verify["sums_sha256"] ==
            "cf308bae478962f451afef9fbe138ddd9ac0efaf467154ec22306452f8b43dda", "PDB input mismatch")
    require(digest(ref.SCRIPT_PATH.read_bytes()) ==
            "e6b31f789e478244c9c412fc08df31c888266b321d2afe0a250c7d845a13405c", "LP099 source drift")
    require(digest(BASELINE.read_bytes()) ==
            "ac4b97f9c3dab95f053363c1275457f81e10f4d374e6dacf2ebaf58d8f155b97", "LP099 result drift")
    files = [Path(__file__).resolve(), HERE / "exp_lp100_summary.py", PATCH, PREREG,
             ref.SCRIPT_PATH, BASELINE, ref.DATA_DIR / "SHA256SUMS",
             ROOT / "Foundation/Rung3_Biology/MultiScaleBlockRotorCoarseToFineFolding.lean"]
    return {str(f.relative_to(ROOT)): digest(f.read_bytes()) for f in files}


def compile_benchmark(folder):
    # The small unified diff is the entire change to the pinned LP099 C kernel.
    (folder / "lp099.c").write_text(ref.C99_KERNEL_SRC)
    subprocess.run(["patch", "-s", "-F", "0", "-o", "lp100.c", "lp099.c"],
                   input=PATCH.read_bytes(), check=True, cwd=folder)
    subprocess.run(["cc", *CFLAGS, "lp100.c", "-lm", "-o", "lp100.so"], cwd=folder, check=True)
    return digest((folder / "lp100.c").read_bytes())


def init_worker(folder):
    global lib, k_hi
    lib = ct.CDLL(str(folder / "lp100.so"))
    lib.solve_clr_Kstar.argtypes = [D, D]
    lib.solve_clr_Kstar.restype = D
    lib.lp100_project.restype = None
    k_hi = lib.solve_clr_Kstar(6.0, 0.88)


def ptr(arr):
    return arr.ctypes.data_as(ct.c_void_p)


def check_projectors():
    # Columns of both implemented transforms, including a partial group of two.
    eye = np.eye(10)
    p2 = np.kron(np.eye(4), np.ones((2, 2)) / 2)
    p4 = np.kron(np.eye(2), np.ones((4, 4)) / 4)
    for stage in range(3):
        expected = eye.copy()
        expected[:8, :8] += (stage < 2) * p2 + (stage == 0) * 2 * p4
        drift, noise = eye.copy(), eye.copy()
        for j in range(10):
            lib.lp100_project(ptr(drift[j]), 10, stage, 0)
            lib.lp100_project(ptr(noise[j]), 10, stage, 1)
        require(np.array_equal(drift, expected), "wrong block drift")
        require(np.max(np.abs(noise.T @ noise - expected)) < 1e-14, "wrong noise covariance")


def arm_params(arm, aa, seed, trap):
    aa = aa.copy()
    if arm == "shuffled":
        np.random.default_rng(8800 + len(aa) * 17 + seed).shuffle(aa)
    if arm in ("base", "base_legacy"):
        return aa, 2, 0.0
    if arm in ("frozen_hi", "frozen_legacy", "frozen_dm"):
        return aa, 1, 0.68 if arm == "frozen_dm" else k_hi
    return aa, 0, k_hi if trap else 0.5


def budget(n):
    # LP099 sweeps, proposals, Langevin steps and polish cap.
    return (260, 22, 6, 800) if n <= 28 else (180 if n <= 36 else 120, 16, 5, 600)


def blind(aa_original, arm, seed):
    """Only the sequence, arm and seed enter this function. No reference structure."""
    aa, mode, k = arm_params(arm, aa_original, seed, False)
    schedule = 0 if arm in ("legacy", "base_legacy") else 1 if arm == "single" else 2
    n = len(aa)
    sw, mv, lang, polish = budget(n)
    torsions = np.zeros((3, n))
    counts = np.zeros(4, dtype=np.int32)
    erod, ef, km, fall, kpool, fpool = (D() for _ in range(6))
    sup, swaps, lv, it, rej, exh, npool = (I() for _ in range(7))
    edges = lib.run_blind_pt_fold(
        schedule, ptr(counts), n, ptr(aa), P(ref.default_params()), mode, D(k), U(seed),
        8, sw, mv, lang, polish, D(0.08), D(2.2), D(0.005), D(0.05),
        *map(ptr, torsions), P(erod), P(ef), P(km), P(fall), P(sup), P(swaps), P(lv),
        P(it), P(rej), P(exh), P(npool), P(kpool), P(fpool), *NULL_FRAMES, *NULL_CONTACTS)
    expected = [8 * (mv // 2) * sum(3 * s // sw == stage for s in range(sw))
                for stage in (1, 0)] if schedule == 2 else [0, 0]
    require(edges > 0 and counts[:2].tolist() == expected, "invalid blind schedule")
    return torsions, dict(seed=seed, E_final=ef.value, lyap_violations=lv.value,
                          polish_iters=it.value, polish_rejections=rej.value, exhausted=exh.value,
                          swaps=swaps.value, pooled_annealed=fpool.value, pooled_edges=npool.value,
                          proposals_b2_b4=counts[:2].tolist(), accepts_b2_b4=counts[2:].tolist())


def kink_start(chain):
    n = chain["N"]
    rng = np.random.default_rng(700 + n)
    x = np.array([chain["phi_nat"], chain["psi_nat"], np.full(n, math.pi)])
    for j in range(n // 2 - 2, n // 2 + 3):
        for angle in x[:2]:
            delta = rng.uniform(0.65, 1.15) * rng.choice([-1, 1])
            angle[j] = (angle[j] + delta + math.pi) % (2 * math.pi) - math.pi
    return x


def kink(chain, arm, seed):
    aa, mode, k = arm_params(arm, chain["aa"], seed, True)
    x = kink_start(chain)
    initial = score(x, chain)["rmsd_ang"]
    multi = int(arm not in ("legacy", "frozen_legacy"))
    ef, lv, it, rej, exh = D(), I(), I(), I(), I()
    edges = lib.run_trap_escape(
        multi, len(aa), ptr(aa), P(ref.default_params()), mode, D(k), U(seed),
        3200, 700, D(0.35), D(0.004), D(0.05), *map(ptr, x),
        P(D()), P(ef), P(D()), P(D()), P(I()), P(D()), P(I()),
        None, None, None, None, None, None, P(lv), P(it), P(rej), P(exh),
        0, None, None, None, *NULL_FRAMES)
    require(edges > 0, "invalid kink contact list")
    return x, dict(seed=seed, E_final=ef.value, initial_rmsd=initial, lyap_violations=lv.value,
                   polish_iters=it.value, polish_rejections=rej.value, exhausted=exh.value)


def score(x, chain):
    # On every arm, including the shuffle, restore the target sequence for rescoring.
    state = ref.eval_state_py(lib, chain["aa"], ref.default_params(), *x, 1, 0.5)
    xyz = state["pos"][:, 1, :]
    aligned, rmsd, _ = ref.kabsch_align(xyz, chain["ca_nat"])
    dist = np.linalg.norm(aligned - chain["ca_nat"], axis=1)
    gdt = 0.25 * sum(np.mean(dist < t) for t in (1., 2., 4., 8.))
    return dict(E_rescore_living=state["E_tot"], rmsd_ang=rmsd, gdt_ts=float(gdt))


def k0_relax(x, aa, generation_seed=None):
    """Reproduce LP099 T1B. One common decoy bank for all scoring rules."""
    param = ref.default_params()
    gen = generation_seed is not None
    param.live_omega = int(not gen)
    lv, it = I(), I()
    edges = lib.run_single_chain(
        len(aa), ptr(aa), P(param), 2, D(0), U(generation_seed if gen else 1),
        800 if gen else 0, 0 if gen else 300, D(2 if gen else 1), D(0.3 if gen else 0.1),
        D(0.008), D(0.05), *map(ptr, x), P(D()), P(D()), P(D()), P(I()), P(lv),
        P(it), P(I()), P(I()), P(I()), P(D()), P(D()), *NULL_FRAMES, *NULL_CONTACTS)
    require(edges > 0 and lv.value == 0 and (gen or it.value == 300), "decoy relaxation failure")


def decoy_panel(chain):
    n, aa = chain["N"], chain["aa"]
    bank = [np.array([chain["phi_nat"], chain["psi_nat"], chain["omg_nat"]])]
    rng = np.random.default_rng(77 + n)
    for i in range(32):
        x = np.full((3, n), math.pi)
        x[:2] = rng.uniform(-math.pi, math.pi, (2, n))
        x[0, 0] = 0.
        k0_relax(x, aa, 9000 + i)
        bank.append(x)
    for x in bank:
        k0_relax(x, aa)

    def energies(seq, living, k):
        return [ref.eval_state_py(lib, seq, ref.default_params(), *x, living, k)["E_tot"]
                for x in bank]

    shuffles = []
    for i in range(8):
        seq = aa.copy()
        np.random.default_rng(500 + n * 31 + i).shuffle(seq)
        shuffles.append(energies(seq, 1, 0.5))
    return {"living": [energies(aa, 1, 0.5)], "base": [energies(aa, 0, 0)],
            "frozen_hi": [energies(aa, 0, k_hi)], "frozen_dm": [energies(aa, 0, 0.68)],
            "shuffled": shuffles}


def trial(job):
    kind, pid, arm, seed = job
    chain = ref.load_pdb_chain(pid)
    if kind == "decoy":
        return decoy_panel(chain)
    if kind == "blind":
        x, row = blind(chain["aa"], arm, seed)
    else:
        x, row = kink(chain, arm, seed)
    row.update(score(x, chain))
    row["torsion_sha256"] = digest(x.tobytes())
    if kind == "blind" and pid == "1pgb":
        twin = ref.load_pdb_chain("2gb1")
        require(np.array_equal(chain["aa"], twin["aa"]), "twin sequence mismatch")
        return row, dict(row, **score(x, twin))
    return row, None


def run_panel(folder, workers):
    rows = {
        "blind": {p: {a: [] for a in BLIND_ARMS} for p in BLIND},
        "kink": {p: {a: [] for a in KINK_ARMS} for p in KINK},
        "decoy": {},
    }
    jobs = [("decoy", p, None, None) for p in PRIMARY]
    jobs += [("kink", p, a, s) for p in KINK for s in KINK_SEEDS for a in KINK_ARMS]
    jobs += [("blind", p, a, s) for p in PRIMARY for s in BLIND_SEEDS for a in BLIND_ARMS]
    with ProcessPoolExecutor(workers, initializer=init_worker, initargs=(folder,)) as pool:
        for i, (job, result) in enumerate(zip(jobs, pool.map(trial, jobs)), start=1):
            kind, pid, arm, _ = job
            if kind == "decoy":
                rows[kind][pid] = result
            else:
                row, twin = result
                rows[kind][pid][arm].append(row)
                if twin is not None:
                    rows[kind]["2gb1"][arm].append(twin)
            if i % 24 == 0 or i == len(jobs):
                print(f"{i}/{len(jobs)} {kind} {pid}", flush=True)
    return rows


def parity(rows):
    """Compare unchanged LP099 paths to its locked R2 receipt, seed for seed."""
    prior = json.loads(BASELINE.read_bytes())
    for kind, ids, arms in [
        ("blind", PRIMARY, {"legacy": "living", "base_legacy": "base_no_clr"}),
        ("kink", KINK, {"legacy": "living", "frozen_legacy": "frozen_hi"}),
    ]:
        old = prior["T2_blind_ab_initio"]["summary"] if kind == "blind" else prior["T3A_trap_escape"]
        keys = ["seed", "E_final", "rmsd_ang", "gdt_ts", "polish_iters", "lyap_violations"]
        if kind == "blind":
            keys.append("E_rescore_living")
        for p in ids:
            for arm, original in arms.items():
                previous = old[p][original]["raw_seeds"]
                for r, v in zip(rows[kind][p][arm], previous, strict=True):
                    for key in keys:
                        require(r[key] == v[key], f"LP099 mismatch {kind} {p} {arm} {r['seed']} {key}")
    for p in PRIMARY:
        old = prior["T1_native_and_funnel"][p]["T1B_fair_decoy_funnel"]
        for arm, name in [("living", "living"), ("base", "base_no_clr"),
                          ("frozen_hi", "frozen_hi"), ("frozen_dm", "frozen_dm")]:
            expected = [old[name]["E_nat"]] + [d["E_" + name] for d in old["raw_decoys"]]
            require(rows["decoy"][p][arm][0] == expected, f"LP099 decoy mismatch {p} {arm}")


def verify_receipt(path, inputs):
    raw = path.read_bytes()
    require(path.with_suffix(".json.sha256").read_text() == f"{digest(raw)}  {path.name}\n", "SHA-256")
    record = json.loads(raw)
    require(record["provenance"]["inputs"] == inputs, "input manifest")
    require(record["provenance"]["pre_run_bundle_sha256"] == digest(canonical(inputs)), "bundle")
    require(record["summary"] == summarize(record["rows"]), "summary mismatch")
    parity(record["rows"])
    print(digest(raw), record["summary"]["gates"])


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--workers", type=int, default=4)
    parser.add_argument("--output-dir", type=Path, default=RECEIPT.parent)
    parser.add_argument("--verify", action="store_true")
    args = parser.parse_args()
    dest = args.output_dir / RECEIPT.name
    inputs = check_inputs()
    if args.verify:
        verify_receipt(dest, inputs)
        return
    head = git("rev-parse", "HEAD")
    require(not git("status", "--porcelain"), "lock the clean worktree before running")
    with TemporaryDirectory(prefix="lp100-") as tmp:
        folder = Path(tmp)
        kernel = compile_benchmark(folder)
        init_worker(folder)
        check_projectors()
        provenance = dict(git_head=head, git_worktree_dirty=False, inputs=inputs,
                          pre_run_bundle_sha256=digest(canonical(inputs)), kernel_sha256=kernel,
                          python=platform.python_version(), numpy=np.__version__, scipy=scipy.__version__,
                          cc=subprocess.check_output(["cc", "--version"], text=True).splitlines()[0],
                          flags=CFLAGS)
        print(head, kernel, flush=True)
        rows = run_panel(folder, args.workers)
    require(git("rev-parse", "HEAD") == head and not git("status", "--porcelain")
            and inputs == check_inputs(), "source changed during run")
    summary = summarize(rows)
    raw = canonical(dict(schema="EXP-LP-100-v1", provenance=provenance, rows=rows, summary=summary))
    dest.parent.mkdir(parents=True, exist_ok=True)
    if dest.exists():
        previous = dest.read_bytes()
        if raw == previous:
            print("Full byte-exact replay")
        else:
            saved = json.loads(previous)
            require(saved["provenance"]["git_head"] != head and
                    canonical([rows, summary]) == canonical([saved["rows"], saved["summary"]]),
                    "replay mismatch, original receipt preserved")
            print("Rows and summary replayed exactly from a different commit")
    else:
        with dest.open("xb") as f:
            f.write(raw)
        with dest.with_suffix(".json.sha256").open("x") as f:
            f.write(f"{digest(raw)}  {dest.name}\n")
    verify_receipt(dest, inputs)


if __name__ == "__main__":
    main()

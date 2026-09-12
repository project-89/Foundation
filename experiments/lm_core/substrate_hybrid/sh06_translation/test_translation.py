"""One-shot same-byte qualification candidate. Never run as an ad hoc smoke.

Run only through the separately frozen native formal-tier staged transaction.
All new fixtures/logs remain under one preserved directory inside run TMPDIR.
"""
import hashlib
import json
import os
from pathlib import Path
import pwd
import subprocess
import sys
import tempfile
import time
import unittest

from experiments.lm_core.substrate_hybrid.sh06 import runtime as R
from experiments.lm_core.substrate_hybrid.sh06_translation import cases, compare as C
from experiments.lm_core.substrate_hybrid.sh06_translation.process_control import stop_group

SOURCE = "experiments/lm_core/substrate_hybrid/sh06_translation"
OWNERS = ("Foundation.Rung0_Substrate.ExecutableAssociationKernel",
          "Foundation.Rung0_Substrate.ExecutableAssociationController")
TOOLCHAIN = "leanprover--lean4---v4.31.0-rc1"
PINS = {
    "Foundation/Rung0_Substrate/ExecutableAssociationKernel.lean":
        "1abde027b38ed292d3428e92130b893e500c343713ce74950938adea901bc7a7",
    "Foundation/Rung0_Substrate/ExecutableAssociationController.lean":
        "6249a05570c3564bb97a29cb89ed4022a7b16361931fcd4087dddb8acaba9085",
    "experiments/lm_core/substrate_hybrid/sh06/runtime.py":
        "b8253f321f74e68f9d96ae1d0a7e8cfbf1ef51ae5f0da6a36a476b9c02ea3118",
    "experiments/lm_core/substrate_hybrid/sh06/port.py":
        "59767b86db698c845030afbee17adec21717d72b2b83dfe0f728e93c9ddb2f79",
}
TOOL_PINS = {"lean": "1b370cfcbf44e80d1b004ab1b1ab9a4c73951f9f7c242140bcff9bc577576554",
             "lake": "58261a1a2fa1a362376c71e02ca854a093e71cc5e6ea64b287a931cb2565273d"}


def digest(raw):
    return hashlib.sha256(raw).hexdigest()


def inventory(paths):
    return [{"path": str(path), "bytes": path.stat().st_size,
             "sha256": digest(path.read_bytes())} for path in paths]


def save(path, raw):
    with path.open("xb") as stream:
        stream.write(raw)
    path.chmod(0o444)


def owner_products(root):
    products = []
    for owner in OWNERS:
        relative = Path(*owner.split("."))
        for directory in (root / ".lake/build/lib/lean", root / ".lake/build/ir"):
            products.extend((directory / relative.parent).glob(relative.name + ".*"))
    if any(path.is_symlink() or not path.is_file() for path in products):
        raise RuntimeError("unsafe owner product")
    return sorted(products)


def child(argv, root, output, label, environment, deadline, timeout):
    """Bound children and preserve all outputs, including failures and timeouts."""
    paths = [output / (label + suffix) for suffix in (".stdout", ".stderr")]
    began = time.monotonic()
    stop = None
    monitor_error = None
    cleanup_error = None
    code = None
    with paths[0].open("xb") as stdout, paths[1].open("xb") as stderr:
        process = subprocess.Popen(argv, cwd=root, env=environment, stdout=stdout,
                                   stderr=stderr, start_new_session=True)
        try:
            while process.poll() is None:
                if time.monotonic() >= min(deadline, began + timeout):
                    stop = "timeout"
                if any(path.stat().st_size > 8 * 1024**2 for path in paths):
                    stop = "output_limit"
                if stop:
                    break
                time.sleep(0.05)
        except BaseException as error:
            monitor_error = error
        try:
            # One termination path; normal leader exit does not imply that
            # descendants are absent. EPERM cannot license stream sealing.
            code = stop_group(process)
        except BaseException as error:
            cleanup_error = error
    if cleanup_error is not None:
        # Preserve the original stop observation without falsely sealing logs
        # that may still have a writer. This metadata is not a child receipt.
        save(output / (label + ".unsealed.json"), C.stable({
            "status": "cleanup_failed", "streams_sealed": False,
            "argv": argv, "pid": process.pid, "exit_observed": process.returncode,
            "stop_observed": stop, "seconds_observed": time.monotonic() - began,
            "monitor_error": None if monitor_error is None else repr(monitor_error),
            "cleanup_error": repr(cleanup_error),
        }))
        raise cleanup_error
    for path in paths:
        path.chmod(0o444)
    record = {"argv": argv, "exit": code, "stop": stop,
              "seconds": time.monotonic() - began, "streams": inventory(paths)}
    if monitor_error is not None:
        record["monitor_error"] = repr(monitor_error)
    save(output / (label + ".json"), C.stable(record))
    print(C.stable({"child": record}).decode(), end="", flush=True)
    if monitor_error is not None:
        raise monitor_error
    if code != 0 or stop or any(path.stat().st_size > 8 * 1024**2 for path in paths):
        raise RuntimeError(f"{label} failed; preserved logs at {output}")
    return paths[0].read_bytes()


class TranslationTests(unittest.TestCase):
    def test_exact_same_byte_reference_trace(self):
        root = Path.cwd().resolve()
        self.assertEqual(root / SOURCE / "test_translation.py", Path(__file__).resolve())
        self.assertEqual((root / "lean-toolchain").read_text().strip(), "leanprover/lean4:v4.31.0-rc1")
        for relative, expected in PINS.items():
            self.assertEqual(digest((root / relative).read_bytes()), expected)
        account = Path(pwd.getpwuid(os.getuid()).pw_dir)
        toolroot = account / ".elan/toolchains" / TOOLCHAIN
        for name, expected in TOOL_PINS.items():
            self.assertEqual(digest((toolroot / "bin" / name).read_bytes()), expected)
        # Native formalization preparation owns and verifies this offline clone.
        self.assertTrue((root / ".lake/build/lib/lean").is_dir())
        self.assertFalse((root / ".lake").is_symlink())
        out = Path(tempfile.mkdtemp(prefix="sh06-same-byte-", dir=os.environ["TMPDIR"]))
        print(f"SH06_TRANSLATION_ARTIFACTS={out}", flush=True)
        deadline = time.monotonic() + 1050
        env = dict(os.environ)
        env.update({"FOUNDATION_OFFLINE": "1", "ELAN_HOME": str(account / ".elan"),
                    "PATH": str(toolroot / "bin") + os.pathsep + env["PATH"]})
        for key in ("LEAN_PATH", "LEAN_SRC_PATH", "LEAN_SYSROOT", "LAKE_HOME"):
            env.pop(key, None)
        requests = cases.requests()
        tapes = cases.tapes()
        self.assertEqual(len(requests), 399)
        self.assertEqual([r["id"] for r in requests], [f"case-{i:04d}" for i in range(len(requests))])
        self.assertEqual(len(tapes), 19)
        self.assertEqual([len(tape) for tape in tapes], [18] * 3 + [589824] * 4 + [18] * 12)
        for request in requests:
            self.assertEqual(set(request), {"id", "kind", "memory", "argument", "sample",
                                            "cue", "observed", "cell", "tape", "wire"})
        save(out / "requests.json", C.stable(requests))
        for index, tape in enumerate(tapes):
            save(out / f"tape-{index}.bin", tape)
        inputs = [out / "requests.json"] + [out / f"tape-{i}.bin" for i in range(19)]
        inputs_before = inventory(inputs)
        save(out / "input-manifest.json", C.stable(inputs_before))
        # Fail on inherited owners, rather than silently reusing or deleting them.
        self.assertEqual(owner_products(root), [])
        save(out / "owners-before-build.json", C.stable([]))
        # One fresh build of the unchanged owners; no historical proof driver/audit.
        child([str(toolroot / "bin/lake"), "--no-cache", "build", *OWNERS],
              root, out, "reference-build", env, deadline, 600)
        for owner in OWNERS:
            self.assertTrue((root / ".lake/build/lib/lean" /
                             (owner.replace(".", "/") + ".olean")).is_file())
        built_owners = inventory(owner_products(root))
        save(out / "owners-before-oracle.json", C.stable(built_owners))
        # The exec-only launcher records Lake's ordered import environment and
        # rejects owner shadowing before replacing itself with the pinned Lean.
        raw = child([str(toolroot / "bin/lake"), "--no-cache", "env",
                     sys.executable, "-I", "-B", str(root / SOURCE / "oracle_exec.py"),
                     str(toolroot / "bin/lean"), str(root), str(out)],
                    root, out, "lean-oracle", env, deadline, 600)
        self.assertEqual(inventory(owner_products(root)), built_owners)
        save(out / "owners-after-oracle.json", C.stable(built_owners))
        lean_rows = C.decode_rows(raw)
        expected_ids = [(r["id"], r["kind"]) for r in requests]
        self.assertEqual([(r["id"], r["kind"]) for r in lean_rows], expected_ids)
        # Parse the exact serialized inputs again; not a separately regenerated corpus.
        consumed_requests = json.loads((out / "requests.json").read_bytes(),
                                       object_pairs_hook=C.reject_duplicate_keys)
        consumed_tapes = tuple((out / f"tape-{i}.bin").read_bytes() for i in range(19))
        python_rows = C.execute(R, consumed_requests, consumed_tapes)
        self.assertLess(time.monotonic(), deadline)
        self.assertEqual([(r["id"], r["kind"]) for r in python_rows], expected_ids)
        save(out / "python-output.json", C.stable(python_rows))
        C.compare(lean_rows, python_rows)
        self.assertEqual(inventory(inputs), inputs_before)
        for relative, expected in PINS.items():
            self.assertEqual(digest((root / relative).read_bytes()), expected)
        for name, expected in TOOL_PINS.items():
            self.assertEqual(digest((toolroot / "bin" / name).read_bytes()), expected)
        artifacts = inventory(sorted(path for path in out.iterdir() if path.is_file()))
        result = {"status": "finite_translation_checks_passed", "credit": False,
                  "rows": len(requests), "inputs": inputs_before, "artifacts": artifacts,
                  "source_pins": PINS, "tool_pins": TOOL_PINS,
                  "owner_products": built_owners,
                  "limitations": ["finite corpus, not universal translation equivalence",
                                  "inherited offline cache/toolchain trusted",
                                  "no PRNG, sensor, process isolation, model or science"]}
        save(out / "result.json", C.stable(result))
        print(C.stable(result).decode(), end="", flush=True)

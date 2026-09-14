"""Exclusive ten-file provision; no package installation, overwrite or inference."""
import hashlib
import json
import os
from pathlib import Path
import shutil
import subprocess
import urllib.request

RELATIVE = "foundation-coordination-v1/research-runtime-v1/toolchains/rr02-qwen3-4b-v1/model"


def write_new(path, value):
    raw = (json.dumps(value, sort_keys=True, indent=2, allow_nan=False) + "\n").encode()
    with Path(path).open("xb") as stream:
        stream.write(raw)
        stream.flush()
        os.fsync(stream.fileno())
    return dict(bytes=len(raw), sha256=hashlib.sha256(raw).hexdigest())


def provision(root, folder, budget):
    lock = json.loads((folder / "model_lock.json").read_text())
    common = Path(subprocess.check_output(["git", "rev-parse", "--path-format=absolute", "--git-common-dir"], cwd=root, text=True).strip())
    directory = common / RELATIVE
    required = sum(f["size"] for f in lock["files"].values())
    if shutil.disk_usage(common).free < required + 20 * 1024**3:
        raise RuntimeError("insufficient download plus disk reserve")
    budget.check()
    directory.parent.mkdir(exist_ok=False)
    directory.mkdir()
    records = []
    for name, expected in sorted(lock["files"].items()):
        if Path(name).name != name:
            raise ValueError("unsafe checkpoint filename")
        budget.phase = "download_" + name
        budget.check()
        url = f"https://huggingface.co/{lock['model_id']}/resolve/{lock['revision']}/{name}?download=true"
        size = 0
        sha256, sha1 = hashlib.sha256(), hashlib.sha1()
        sha1.update(f"blob {expected['size']}\0".encode())
        with urllib.request.urlopen(url, timeout=30) as response, (directory / name).open("xb") as stream:
            while True:
                budget.check()
                chunk = response.read(1024 * 1024)
                if not chunk:
                    break
                size += len(chunk)
                if size > expected["size"]:
                    raise ValueError("download exceeds pinned size")
                stream.write(chunk)
                sha256.update(chunk)
                sha1.update(chunk)
            stream.flush()
            os.fsync(stream.fileno())
        if size != expected["size"] or (sha256.hexdigest() != expected["sha256"] if "sha256" in expected else sha1.hexdigest() != expected["git_blob_sha1"]):
            raise ValueError("download identity mismatch: " + name)
        records.append(dict(name=name, bytes=size, sha256=sha256.hexdigest(), url=url))
        print(json.dumps({"checkpoint_file_authenticated": records[-1]}, sort_keys=True), flush=True)
    inventory = dict(schema="rr02-qwen-provisioned-model-v1", model_id=lock["model_id"], revision=lock["revision"],
        relative_to_git_common=RELATIVE, files=records, model_loaded=False, model_inference=False, credit=False)
    seal = write_new(directory.parent / "inventory.json", inventory)
    result = dict(inventory=inventory, seal=seal)
    write_new(folder / "provision_result.json", result)
    budget.check()
    return directory, result

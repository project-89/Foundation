"""One explicitly authorized whitespace amendment, never a reset of an attempt."""
import fcntl
import hashlib
import importlib.util
import json
import os
from pathlib import Path
import shutil
import subprocess
import sys
import time

BASE = Path(__file__).resolve().parent
ROOT = BASE.parents[1]
ORIGINAL = 'a15c20ddaf53a31fa3b9221ecf1b14e23811bb73'
OWNER = Path('Foundation/Rung0_Substrate/ExecutableAssociationController.lean')
SOURCE = '34eb98b7b08508ea373a096f9aeb54ba5a91f5caf8492e3a15f38b0f63d63936'
OLEAN = '45ec3d01bdc23962b7fdccbbdb159cfc9d60ba92065404e3fd17928c93c7d5df'
BEGIN = 'a08a9ac61edcb4dddd10763850fcf87aefc782cace518ce8586b645b6680aec9'
WRAPPER = 'f7544ec62d86ce555e7501e0e0cbbbe976e3141ab824bea6a92c117fedcfc362'


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def require(ok, message):
    if not ok:
        raise RuntimeError(message)


def main():
    require(len(sys.argv) == 3 and sys.argv[1] == '--amendment-sha256',
            'Usage: resume_whitespace.py --amendment-sha256 REVIEWED_SHA256')
    manifest = BASE / 'whitespace_amendment.json'
    require(sha(manifest) == sys.argv[2], 'Amendment identity changed')
    amendment = json.loads(manifest.read_text())
    for name, digest in amendment['files'].items():
        require(sha(BASE / name) == digest, f'Amended input changed: {name}')
    require(sha(BASE / 'check.py') == WRAPPER, 'Original wrapper changed')
    spec = importlib.util.spec_from_file_location('controller_driver', BASE / 'check.py')
    wrapper = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(wrapper)  # It verifies its own imported driver first.
    d = wrapper.driver
    require(sha(d.CACHE / 'Foundation/Rung0_Substrate/ExecutableAssociationKernel.olean') ==
            '39e575f3656d4b497d02962d028f87cd7a3c404ba4a4d7467cafd7330e242d91',
            'Inherited executable kernel changed')
    common = Path(subprocess.check_output(
        ['git', 'rev-parse', '--path-format=absolute', '--git-common-dir'], cwd=ROOT, text=True).strip())
    with (common / 'foundation-coordination-v1/sh06-executable.lock').open('a') as lock:
        fcntl.flock(lock, fcntl.LOCK_EX | fcntl.LOCK_NB)
        require(not subprocess.check_output(['git', 'status', '--porcelain'], cwd=ROOT).strip(),
                'Commit the reviewed amendment before execution')
        begin_path = d.ATTEMPT / 'begin.json'
        require(sha(begin_path) == BEGIN, 'Original attempt record changed')
        begin = json.loads(begin_path.read_text())
        require(begin['max_seconds'] == 3600 and begin['max_calls'] == 16,
                'No budget extension authorized')
        original = subprocess.check_output(['git', 'show',
            f'{ORIGINAL}:{(BASE / "diagnostics.lean").relative_to(ROOT)}'], cwd=ROOT)
        require(hashlib.sha256(original).hexdigest() == begin['frozen']['diagnostics.lean'],
                'Original diagnostic identity mismatch')
        corrected = original
        for left, right in [
            (b'  | some p => check "upper high-coordinate accepted in exact order"',
             b'      ((p 0).val == 65536 && (p 1).val == 0)'),
            (b'  | some s => check "restart retains current endpoints and clears pending/control"',
             b'      (s.memory 0 == -32768 && s.memory 1 == 32768 && s.pending.isNone && !s.control.permitted)'),
        ]:
            old = left + b'\n' + right
            require(corrected.count(old) == 1, 'Repair location missing or nonunique')
            corrected = corrected.replace(old, left + b' ' + right.lstrip(), 1)
        require((BASE / 'diagnostics.lean').read_bytes() == corrected,
                'Correction differs from exactly two authorized whitespace joins')
        for name, digest in begin['frozen'].items():
            if name == 'diagnostics.lean':
                continue  # Old bytes verified above; actual new hash recorded below.
            path = ROOT / name if name in ['lean-toolchain', 'lake-manifest.json'] else BASE / name
            require(sha(path) == digest, f'Original frozen input changed: {name}')
        inherited = {str(p.relative_to(ROOT)): sha(p) for p in (ROOT / 'Foundation').rglob('*.lean')
                     if p.relative_to(ROOT) != OWNER}
        require(inherited == begin['inherited'], 'Inherited source changed')
        slots = sorted(d.ATTEMPT.glob('call-*'))
        require([p.name for p in slots] == [f'call-{i:03}' for i in range(1, 5)],
                'Only the single call-005 continuation is authorized')
        for slot in slots:
            result = slot / 'result.json'
            require(sha(result) == amendment['prior_results'][slot.name], 'Prior receipt changed')
            rec = json.loads(result.read_text())
            require(sha(slot / 'raw.log') == rec['raw_sha256'], 'Prior raw output changed')
            require(sha(slot / OWNER.name) == rec['source_sha256'], 'Prior snapshot changed')
        require(sha(ROOT / OWNER) == SOURCE, 'No source changes authorized')
        require(sha(d.BUILD / OWNER.with_suffix('.olean')) == OLEAN, 'Compiled source changed')
        remaining = begin['max_seconds'] - (time.time() - begin['started_unix'])
        require(remaining > 0 and len(slots) < begin['max_calls'], 'Original budget exhausted')
        d.limits()
        slot = d.ATTEMPT / 'call-005'
        slot.mkdir()
        shutil.copyfile(ROOT / OWNER, slot / OWNER.name)
        shutil.copyfile(BASE / 'diagnostics.lean', slot / 'diagnostics.lean')
        argv = ['/Users/parzival/.elan/bin/lean', '--run', str(BASE / 'diagnostics.lean')]
        env = os.environ.copy()
        env['LEAN_PATH'] = os.pathsep.join(map(str, [d.BUILD, d.CACHE] + sorted(
            (ROOT / '.lake/packages').glob('*/.lake/build/lib/lean'))))
        rec = {'mode': 'diagnostics', 'source_sha256': SOURCE, 'olean_sha256': OLEAN,
               'amendment_sha256': sha(manifest), 'diagnostics_sha256': sha(BASE / 'diagnostics.lean'),
               'original_diagnostics_sha256': begin['frozen']['diagnostics.lean'],
               'original_begin_sha256': BEGIN, 'argv': argv, 'started_unix': time.time(),
               'head': subprocess.check_output(['git', 'rev-parse', 'HEAD'], cwd=ROOT, text=True).strip(),
               'before': d.limits(), 'remaining_seconds_at_launch': remaining}
        d.put(slot / 'start.json', rec)
        reason = None
        with (slot / 'raw.log').open('xb') as log:
            proc = subprocess.Popen(argv, cwd=ROOT, env=env, stdout=log,
                stderr=subprocess.STDOUT, start_new_session=True, preexec_fn=d.child_limits)
            try:
                deadline = time.monotonic() + min(300, remaining)
                while proc.poll() is None:
                    d.limits()
                    if time.monotonic() >= deadline:
                        raise RuntimeError('Unchanged per-call/shared time limit')
                    time.sleep(0.25)
            except BaseException as exc:
                reason = str(exc)
                d.stop(proc)
        rec.update(exit=proc.returncode, finished_unix=time.time(), stop_reason=reason,
                   raw_sha256=sha(slot / 'raw.log'), after=d.resources())
        d.put(slot / 'result.json', rec)
        print(json.dumps(rec, sort_keys=True))
        print((slot / 'raw.log').read_text()[-16000:])
        raise SystemExit(proc.returncode or (1 if reason else 0))


if __name__ == '__main__':
    main()

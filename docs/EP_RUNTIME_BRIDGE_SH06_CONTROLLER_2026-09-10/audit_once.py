"""Explicit single audit window; original attempt clock/history are never reset."""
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
SOURCE = '6249a05570c3564bb97a29cb89ed4022a7b16361931fcd4087dddb8acaba9085'
OLEAN = 'fe635985ffee242f34cd374df2b218cc0b9b10ecdb8254b106037aeb3ec12bdc'
DIAGNOSTIC = 'e0f15229fa02ece1d3330a23b12c3b52de1950ef2b4a60d3e010315cbec22aca'


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def require(ok, message):
    if not ok:
        raise RuntimeError(message)


def main():
    require(len(sys.argv) == 3, 'Supply reviewed runner and authorization SHA256 values')
    require(sha(Path(__file__)) == sys.argv[1], 'Runner changed')
    require(sha(BASE / 'FINAL_AUDIT_AUTHORIZATION.md') == sys.argv[2], 'Authorization changed')
    require(sha(BASE / 'check.py') ==
        'f7544ec62d86ce555e7501e0e0cbbbe976e3141ab824bea6a92c117fedcfc362', 'Original wrapper changed')
    spec = importlib.util.spec_from_file_location('controller_driver', BASE / 'check.py')
    wrapper = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(wrapper)  # verifies its own inherited driver before execution
    d = wrapper.driver
    common = Path(subprocess.check_output(['git', 'rev-parse', '--path-format=absolute',
        '--git-common-dir'], cwd=ROOT, text=True).strip())
    with (common / 'foundation-coordination-v1/sh06-executable.lock').open('a') as lock:
        fcntl.flock(lock, fcntl.LOCK_EX | fcntl.LOCK_NB)
        require(not subprocess.check_output(['git', 'status', '--porcelain'], cwd=ROOT).strip(),
                'Commit reviewed authorization before execution')
        require(sha(d.ATTEMPT / 'begin.json') ==
            'a08a9ac61edcb4dddd10763850fcf87aefc782cace518ce8586b645b6680aec9', 'Original freeze changed')
        begin = json.loads((d.ATTEMPT / 'begin.json').read_text())
        require(begin['max_seconds'] == 3600 and begin['max_calls'] == 16,
                'Original limits must remain recorded unchanged')
        for name, digest in begin['frozen'].items():
            expected = DIAGNOSTIC if name == 'diagnostics.lean' else digest
            path = ROOT / name if name in ['lean-toolchain', 'lake-manifest.json'] else BASE / name
            require(sha(path) == expected, f'Frozen input changed: {name}')
        require({str(p.relative_to(ROOT)): sha(p) for p in (ROOT / 'Foundation').rglob('*.lean')
            if p.relative_to(ROOT) != d.OWNER} == begin['inherited'], 'Inherited source changed')
        require(sha(ROOT / d.OWNER) == SOURCE, 'No source changes authorized')
        require(sha(d.BUILD / d.OWNER.with_suffix('.olean')) == OLEAN, 'Controller olean changed')
        require(sha(d.CACHE / 'Foundation/Rung0_Substrate/ExecutableAssociationKernel.olean') ==
            '39e575f3656d4b497d02962d028f87cd7a3c404ba4a4d7467cafd7330e242d91', 'Inherited kernel changed')
        slots = sorted(d.ATTEMPT.glob('call-*'))
        require([p.name for p in slots] == [f'call-{i:03}' for i in range(1, 9)],
                'Only original call009 authorized; no retry')
        for slot in slots:
            r = json.loads((slot / 'result.json').read_text())
            require(sha(slot / 'raw.log') == r['raw_sha256'], 'Prior output changed')
            require(sha(slot / d.OWNER.name) == r['source_sha256'], 'Prior source snapshot changed')
        for name, digest in {
            'call-007': '5afbd627ee34736b10f48384f8cd2954c03a99555c217845214374592f5a069e',
            'call-008': 'd7fa1ed3c2d1c4820d1a5962a0f6c10635b103d31c56732593eec981ab95412d',
        }.items():
            require(sha(d.ATTEMPT / name / 'result.json') == digest, 'Verified predecessor changed')
        d.limits()
        slot = d.ATTEMPT / 'call-009'
        slot.mkdir()
        shutil.copyfile(ROOT / d.OWNER, slot / d.OWNER.name)
        shutil.copyfile(BASE / 'axiom_audit.lean', slot / 'axiom_audit.lean')
        argv = ['/Users/parzival/.elan/bin/lean', '--run', str(BASE / 'axiom_audit.lean')]
        env = os.environ.copy()
        env['LEAN_PATH'] = os.pathsep.join(map(str, [d.BUILD, d.CACHE] + sorted(
            (ROOT / '.lake/packages').glob('*/.lake/build/lib/lean'))))
        rec = {'mode': 'audit', 'source_sha256': SOURCE, 'olean_sha256': OLEAN,
            'runner_sha256': sys.argv[1], 'authorization_sha256': sys.argv[2], 'argv': argv,
            'original_started_unix': begin['started_unix'],
            'original_deadline_unix': begin['started_unix'] + begin['max_seconds'],
            'authorized_audit_seconds': 300, 'consumed_calls_before': 8,
            'head': subprocess.check_output(['git', 'rev-parse', 'HEAD'], cwd=ROOT, text=True).strip(),
            'started_unix': time.time(), 'before': d.limits()}
        d.put(slot / 'start.json', rec)
        reason = None
        with (slot / 'raw.log').open('xb') as log:
            proc = subprocess.Popen(argv, cwd=ROOT, env=env, stdout=log, stderr=subprocess.STDOUT,
                start_new_session=True, preexec_fn=d.child_limits)
            deadline = time.monotonic() + 300
            try:
                while proc.poll() is None:
                    d.limits()
                    if time.monotonic() >= deadline:
                        raise RuntimeError('Explicit single audit window exhausted')
                    time.sleep(0.25)
            except BaseException as exc:
                reason = str(exc)
                d.stop(proc)
        rec.update(exit=proc.returncode, stop_reason=reason, finished_unix=time.time(),
            raw_sha256=sha(slot / 'raw.log'), after=d.resources())
        d.put(slot / 'result.json', rec)
        print(json.dumps(rec, sort_keys=True))
        print((slot / 'raw.log').read_text()[-16000:])
        raise SystemExit(proc.returncode or (1 if reason else 0))


if __name__ == '__main__':
    main()

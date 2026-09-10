"""Same-attempt focused repair checks with unchanged tests and original budget."""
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


def sha(p):
    return hashlib.sha256(p.read_bytes()).hexdigest()


def require(ok, msg):
    if not ok:
        raise RuntimeError(msg)


def main():
    require(len(sys.argv) == 4 and sys.argv[1] in ['build', 'diagnostics', 'audit'],
            'Usage: perf_check.py MODE REVIEWED_RUNNER_SHA REVIEWED_PATCH_SHA')
    mode = sys.argv[1]
    require(sha(Path(__file__)) == sys.argv[2], 'Runner changed')
    require(sha(BASE / 'PERFORMANCE_PATCH.md') == sys.argv[3], 'Repair scope changed')
    require(sha(BASE / 'PERFORMANCE_AUTHORIZATION.md') ==
        'ea0ae90c11393a268a3a14467e35b59bc2abf4d4d3587f48c3c0bc7b6a960bbf', 'Authorization changed')
    require(sha(BASE / 'check.py') ==
        'f7544ec62d86ce555e7501e0e0cbbbe976e3141ab824bea6a92c117fedcfc362', 'Original wrapper changed')
    spec = importlib.util.spec_from_file_location('controller_driver', BASE / 'check.py')
    w = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(w)
    d = w.driver
    common = Path(subprocess.check_output(['git', 'rev-parse', '--path-format=absolute',
        '--git-common-dir'], cwd=ROOT, text=True).strip())
    with (common / 'foundation-coordination-v1/sh06-executable.lock').open('a') as lock:
        fcntl.flock(lock, fcntl.LOCK_EX | fcntl.LOCK_NB)
        require(sha(d.ATTEMPT / 'begin.json') ==
            'a08a9ac61edcb4dddd10763850fcf87aefc782cace518ce8586b645b6680aec9', 'Original freeze changed')
        begin = json.loads((d.ATTEMPT / 'begin.json').read_text())
        for name, digest in begin['frozen'].items():
            expected = 'e0f15229fa02ece1d3330a23b12c3b52de1950ef2b4a60d3e010315cbec22aca' if name == 'diagnostics.lean' else digest
            path = ROOT / name if name in ['lean-toolchain', 'lake-manifest.json'] else BASE / name
            require(sha(path) == expected, f'Frozen input changed: {name}')
        require({str(p.relative_to(ROOT)): sha(p) for p in (ROOT / 'Foundation').rglob('*.lean')
            if p.relative_to(ROOT) != d.OWNER} == begin['inherited'], 'Inherited source changed')
        require(sha(d.CACHE / 'Foundation/Rung0_Substrate/ExecutableAssociationKernel.olean') ==
            '39e575f3656d4b497d02962d028f87cd7a3c404ba4a4d7467cafd7330e242d91', 'Kernel olean changed')
        slots = sorted(d.ATTEMPT.glob('call-*'))
        require([p.name for p in slots] == [f'call-{i:03}' for i in range(1, len(slots)+1)] and
                6 <= len(slots) < 16, 'Original call sequence/budget violated')
        require(begin['max_seconds'] == 3600 and begin['max_calls'] == 16, 'No budget change')
        remaining = begin['started_unix'] + 3600 - time.time()
        require(remaining > 0, 'Original elapsed budget exhausted')
        output = d.BUILD / d.OWNER.with_suffix('.olean')
        if mode != 'build':
            good = [json.loads((p / 'result.json').read_text()) for p in slots]
            good = [r for r in good if r['mode'] == 'build' and r['exit'] == 0]
            require(good and good[-1]['source_sha256'] == sha(ROOT / d.OWNER) and
                    good[-1]['olean_sha256'] == sha(output), 'Need exact successful build')
        d.limits()
        slot = d.ATTEMPT / f'call-{len(slots)+1:03}'
        slot.mkdir()
        shutil.copyfile(ROOT / d.OWNER, slot / d.OWNER.name)
        argv = ['/Users/parzival/.elan/bin/lean'] + (['-o', str(output), str(d.OWNER)] if mode == 'build'
            else ['--run', str(BASE / ('diagnostics.lean' if mode == 'diagnostics' else 'axiom_audit.lean'))])
        env = os.environ.copy()
        env['LEAN_PATH'] = os.pathsep.join(map(str, [d.BUILD, d.CACHE] + sorted(
            (ROOT / '.lake/packages').glob('*/.lake/build/lib/lean'))))
        rec = {'mode': mode, 'source_sha256': sha(ROOT / d.OWNER), 'runner_sha256': sys.argv[2],
            'patch_sha256': sys.argv[3], 'argv': argv, 'started_unix': time.time(),
            'before': d.limits(), 'remaining_seconds_at_launch': remaining}
        d.put(slot / 'start.json', rec)
        reason = None
        with (slot / 'raw.log').open('xb') as log:
            proc = subprocess.Popen(argv, cwd=ROOT, env=env, stdout=log, stderr=subprocess.STDOUT,
                start_new_session=True, preexec_fn=d.child_limits)
            try:
                deadline = time.monotonic() + min(300, remaining)
                while proc.poll() is None:
                    d.limits()
                    if time.monotonic() >= deadline:
                        raise RuntimeError('Original per-call/shared time limit')
                    time.sleep(0.25)
            except BaseException as exc:
                reason = str(exc)
                d.stop(proc)
        rec.update(exit=proc.returncode, stop_reason=reason, finished_unix=time.time(),
            raw_sha256=sha(slot / 'raw.log'), after=d.resources())
        if mode == 'build' and proc.returncode == 0:
            rec['olean_sha256'] = sha(output)
        d.put(slot / 'result.json', rec)
        print(json.dumps(rec, sort_keys=True))
        print((slot / 'raw.log').read_text()[-16000:])
        raise SystemExit(proc.returncode or (1 if reason else 0))


if __name__ == '__main__':
    main()

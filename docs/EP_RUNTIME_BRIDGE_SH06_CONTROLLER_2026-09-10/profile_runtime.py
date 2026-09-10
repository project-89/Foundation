"""Bounded observation of the same diagnostic: no source or test modification."""
import fcntl
import hashlib
import importlib.util
import json
import os
from pathlib import Path
import select
import shutil
import subprocess
import sys
import time

BASE = Path(__file__).resolve().parent
ROOT = BASE.parents[1]
SOURCE = '34eb98b7b08508ea373a096f9aeb54ba5a91f5caf8492e3a15f38b0f63d63936'
DIAGNOSTIC = 'e0f15229fa02ece1d3330a23b12c3b52de1950ef2b4a60d3e010315cbec22aca'


def sha(p):
    return hashlib.sha256(p.read_bytes()).hexdigest()


def require(ok, msg):
    if not ok:
        raise RuntimeError(msg)


def main():
    require(len(sys.argv) == 3, 'Supply reviewed runner and authorization SHA256 values')
    require(sha(Path(__file__)) == sys.argv[1], 'Runner changed')
    require(sha(BASE / 'PERFORMANCE_AUTHORIZATION.md') == sys.argv[2], 'Authorization changed')
    require(sha(BASE / 'check.py') ==
            'f7544ec62d86ce555e7501e0e0cbbbe976e3141ab824bea6a92c117fedcfc362', 'Wrapper changed')
    spec = importlib.util.spec_from_file_location('controller_driver', BASE / 'check.py')
    wrapper = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(wrapper)  # verifies inherited driver before executing it
    d = wrapper.driver
    common = Path(subprocess.check_output(['git', 'rev-parse', '--path-format=absolute',
        '--git-common-dir'], cwd=ROOT, text=True).strip())
    with (common / 'foundation-coordination-v1/sh06-executable.lock').open('a') as lock:
        fcntl.flock(lock, fcntl.LOCK_EX | fcntl.LOCK_NB)
        require(not subprocess.check_output(['git', 'status', '--porcelain'], cwd=ROOT).strip(),
                'Need clean reviewed candidate')
        require(sha(d.ATTEMPT / 'begin.json') ==
            'a08a9ac61edcb4dddd10763850fcf87aefc782cace518ce8586b645b6680aec9', 'Freeze changed')
        begin = json.loads((d.ATTEMPT / 'begin.json').read_text())
        require(sorted(p.name for p in d.ATTEMPT.glob('call-*')) ==
                [f'call-{i:03}' for i in range(1, 6)], 'Only call006 profile authorized')
        for name, digest in begin['frozen'].items():
            path = ROOT / name if name in ['lean-toolchain', 'lake-manifest.json'] else BASE / name
            require(sha(path) == (DIAGNOSTIC if name == 'diagnostics.lean' else digest),
                    f'Input changed: {name}')
        require({str(p.relative_to(ROOT)): sha(p) for p in (ROOT / 'Foundation').rglob('*.lean')
            if p.relative_to(ROOT) != d.OWNER} == begin['inherited'], 'Inherited source changed')
        require(sha(ROOT / d.OWNER) == SOURCE, 'Controller source changed')
        require(sha(d.BUILD / d.OWNER.with_suffix('.olean')) ==
            '45ec3d01bdc23962b7fdccbbdb159cfc9d60ba92065404e3fd17928c93c7d5df', 'Controller olean changed')
        require(sha(d.CACHE / 'Foundation/Rung0_Substrate/ExecutableAssociationKernel.olean') ==
            '39e575f3656d4b497d02962d028f87cd7a3c404ba4a4d7467cafd7330e242d91', 'Kernel olean changed')
        remaining = begin['started_unix'] + begin['max_seconds'] - time.time()
        require(remaining > 0 and begin['max_calls'] == 16 and begin['max_seconds'] == 3600,
                'Original budget exhausted or changed')
        d.limits()
        slot = d.ATTEMPT / 'call-006'
        slot.mkdir()
        shutil.copyfile(ROOT / d.OWNER, slot / d.OWNER.name)
        shutil.copyfile(BASE / 'diagnostics.lean', slot / 'diagnostics.lean')
        argv = ['/Users/parzival/.elan/bin/lean', '--profile', '--run', str(BASE / 'diagnostics.lean')]
        env = os.environ.copy()
        env['LEAN_PATH'] = os.pathsep.join(map(str, [d.BUILD, d.CACHE] + sorted(
            (ROOT / '.lake/packages').glob('*/.lake/build/lib/lean'))))
        rec = {'mode': 'profile', 'source_sha256': SOURCE, 'diagnostics_sha256': DIAGNOSTIC,
            'runner_sha256': sys.argv[1], 'authorization_sha256': sys.argv[2], 'argv': argv,
            'started_unix': time.time(), 'before': d.limits(), 'remaining_seconds_at_launch': remaining}
        d.put(slot / 'start.json', rec)
        master, slave = os.openpty()
        proc = subprocess.Popen(argv, cwd=ROOT, env=env, stdin=subprocess.DEVNULL,
            stdout=slave, stderr=slave, start_new_session=True, preexec_fn=d.child_limits)
        os.close(slave)
        start = time.monotonic()
        reason = None
        sampled = set()
        arrivals = []
        try:
            with (slot / 'raw.log').open('xb') as log:
                while True:
                    elapsed = time.monotonic() - start
                    d.limits()
                    if elapsed >= min(120, remaining) and proc.poll() is None:
                        reason = 'Bounded 120-second profiling observation complete'
                        d.stop(proc)
                    for when in [45, 75]:
                        if elapsed >= when and when not in sampled and proc.poll() is None:
                            sampled.add(when)
                            with (slot / f'sample-{when}-command.log').open('xb') as sample_log:
                                subprocess.run(['/usr/bin/sample', str(proc.pid), '1', '1', '-file',
                                    str(slot / f'sample-{when}.txt')], stdout=sample_log,
                                    stderr=subprocess.STDOUT, timeout=10, preexec_fn=d.child_limits)
                    ready, _, _ = select.select([master], [], [], 0.25)
                    if ready:
                        try:
                            data = os.read(master, 65536)
                        except OSError:
                            break
                        if not data:
                            break
                        log.write(data)
                        log.flush()
                        arrivals.append({'elapsed_seconds': time.monotonic()-start, 'bytes': len(data)})
                        print(data.decode(errors='replace'), end='', flush=True)
                    elif proc.poll() is not None:
                        break
        finally:
            d.stop(proc)
            os.close(master)
            rec.update(exit=proc.returncode, stop_reason=reason, finished_unix=time.time(),
                raw_sha256=sha(slot / 'raw.log'), arrivals=arrivals, after=d.resources())
            d.put(slot / 'result.json', rec)
        print(json.dumps(rec, sort_keys=True))


if __name__ == '__main__':
    main()

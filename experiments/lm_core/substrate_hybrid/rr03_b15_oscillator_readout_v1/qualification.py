"""Registered B15 offline build and frozen fixture qualification, never learning."""
from fractions import Fraction as F
from hashlib import sha256
import json
import math
import os
from pathlib import Path
import signal
import struct
import tarfile
import time
import tomllib

BASE = Path(__file__).resolve().parent
S = 1 << 24
TOOLCHAIN = Path('/Users/parzival/.rustup/toolchains/1.90.0-aarch64-apple-darwin/bin')
CARGO_HOME = Path('/Users/parzival/.cargo')
REGISTRY = CARGO_HOME/'registry/src/index.crates.io-1949cf8c6b5b557f'


def canonical(x):
    return json.dumps(x, sort_keys=True, separators=(',', ':'), allow_nan=False).encode()


def exact_scores(q):
    return [F(sum(x*y for x, y in zip(w, q['signs'], strict=True)), 4*S) for w in q['weights']]


def fixtures():
    cases = []
    for i in range(16):
        w = [0]*16; signs = [1]*16
        if i in (1, 2): w[0] = (4 if i == 1 else -4)*S
        if i in (3, 4, 6): w = [(32 if i != 4 else -32)*S]*16
        if i == 5: w = [32*S*(-1)**j for j in range(16)]
        if i == 6: signs = [(-1)**j for j in range(16)]
        if i in (7, 8, 9, 10, 11, 12): w[0] = {7:2*S, 8:-2*S, 9:2*S+4, 10:2*S-4, 11:-2*S+4, 12:-2*S-4}[i]
        if i == 13: w = [1]*16
        if i == 14: w = [32*S if j%2 == 0 else 1-32*S for j in range(16)]
        weights = [w[:] for _ in range(3)]
        if i == 15:
            weights = [[(b+1)*4*S if j == b else 0 for j in range(16)] for b in range(3)]
        cases.append({'weights': weights, 'signs': signs, 'mode':'evolved', 'steps':512})
    requests = []
    for i, q in enumerate(cases):
        for mode in ('evolved', 'frozen', 'severed'):
            requests.append((f'case{i}:{mode}', {**q, 'mode':mode}, True))
    for i, q in enumerate(cases): requests.append((f'case{i}:one_step', {**q, 'steps':1}, True))
    template = cases[0]
    bad = [dict(template, weights=[[0]*16]*2), dict(template, weights=[[0]*15]*3),
           dict(template, weights=[[32*S+1]+[0]*15]*3), dict(template, signs=[0]+[1]*15),
           dict(template, signs=[1]*15), dict(template, steps=2), dict(template, mode='unknown'),
           dict(template, expected=0)]
    for i, q in enumerate(bad): requests.append((f'invalid{i}', q, False))
    raw = canonical(template)
    requests += [('duplicate', raw[:-1]+b',"steps":512}', False),
                 ('float_weight', dict(template, weights=[[0.0]*16]*3), False),
                 ('trailing', raw+b'x', False), ('oversize', b' '*16385, False),
                 ('recovery', cases[1], True)]
    assert len(requests) == 77
    return requests


def within_error(actual, expected):
    return math.isfinite(actual) and abs(F(*actual.as_integer_ratio())-expected) <= F(1,64)


def ruler_checks():
    values = [(0.0, True), (1/64, True), (1/64+1/S, False), (float('inf'), False)]
    result = [within_error(x, F(0)) == wanted for x, wanted in values]
    if not all(result): raise RuntimeError('error ruler')
    return result


def authenticate():
    pins = json.loads((BASE/'source_pins.json').read_bytes())
    root = Path.cwd()
    for path, expected in pins.items():
        if sha256((root/path).read_bytes()).hexdigest() != expected: raise RuntimeError('source drift:'+path)
    external = json.loads((BASE/'external_pins.json').read_bytes())
    for path, expected in external.items():
        if sha256(Path(path).read_bytes()).hexdigest() != expected: raise RuntimeError('external drift:'+path)
    lock = tomllib.loads((BASE/'rust/Cargo.lock').read_text())
    crates = []
    for package in lock['package']:
        if 'source' not in package: continue
        if package['source'] != 'registry+https://github.com/rust-lang/crates.io-index': raise RuntimeError('nonregistry dependency')
        if package['name'] in ('wasi', 'zerocopy-derive'):
            # Locked but not built: wasi is target_os=wasi; zerocopy's derive
            # feature is disabled (its remaining dependency is cfg(any())).
            crates.append({'name':package['name'], 'version':package['version'],
                           'checksum':package['checksum'], 'built':False})
            continue
        directory = REGISTRY/f"{package['name']}-{package['version']}"
        archive = CARGO_HOME/'registry/cache/index.crates.io-1949cf8c6b5b557f'/f'{directory.name}.crate'
        if sha256(archive.read_bytes()).hexdigest() != package['checksum']: raise RuntimeError('crate package drift')
        seen = set()
        with tarfile.open(archive, 'r:gz') as tar:
            for member in tar:
                parts = Path(member.name).parts
                if not parts or parts[0] != directory.name or '..' in parts or Path(member.name).is_absolute():
                    raise RuntimeError('unsafe crate path')
                if member.isdir(): continue
                if not member.isfile(): raise RuntimeError('nonregular crate member')
                rel = str(Path(*parts[1:]))
                if rel in seen: raise RuntimeError('duplicate crate member')
                seen.add(rel)
                path = directory/rel
                if any(p.is_symlink() for p in (path, *path.parents)): raise RuntimeError('crate source symlink')
                if path.read_bytes() != tar.extractfile(member).read(): raise RuntimeError('crate source drift:'+str(path))
        actual = {str(p.relative_to(directory)) for p in directory.rglob('*') if p.is_file()}
        if actual-seen != {'.cargo-ok'}: raise RuntimeError('unexpected extracted crate files:'+str(actual-seen))
        crates.append({'name':package['name'], 'version':package['version'], 'checksum':package['checksum'], 'files':len(seen), 'built':True})
    return crates


def build(pc, budget):
    target = Path(os.environ['TMPDIR'])/'b15-cargo-target'
    if target.exists(): raise RuntimeError('fresh build target required')
    target.mkdir()
    budget.build_root = target
    os.environ.update(CARGO_HOME=str(CARGO_HOME), RUSTC=str(TOOLCHAIN/'rustc'),
        CARGO_TARGET_DIR=str(target), CARGO_BUILD_JOBS='1', CARGO_INCREMENTAL='0',
        CARGO_NET_OFFLINE='true')
    for k in ('RUSTFLAGS','CARGO_ENCODED_RUSTFLAGS','RUSTC_WRAPPER','RUSTC_WORKSPACE_WRAPPER'):
        if k in os.environ: raise RuntimeError('unexpected build override:'+k)
    pc.run_bounded([str(TOOLCHAIN/'cargo'), 'build','--offline','--locked','--release','--target','aarch64-apple-darwin',
                    '--manifest-path',str(BASE/'rust/Cargo.toml')], budget)
    binary = target/'aarch64-apple-darwin/release/b15-phase-reader'
    return binary, {'sha256':sha256(binary.read_bytes()).hexdigest(), 'bytes':binary.stat().st_size,
                    'rustc':pc.run_bounded([str(TOOLCHAIN/'rustc'),'--version'],budget).strip(),
                    'target_bytes':sum(p.stat().st_size for p in target.rglob('*') if p.is_file())}


def budget_for(pc, seconds):
    class Bounded(pc.Budget):
        build_root = None
        next_size = 0
        def check(self, pgid=None):
            super().check(pgid)
            if self.build_root and time.monotonic() >= self.next_size:
                self.next_size = time.monotonic()+1
                if sum(p.stat().st_size for p in self.build_root.rglob('*') if p.is_file()) > 512*1024**2:
                    raise RuntimeError('build-tree ceiling')
    return Bounded(seconds=seconds)


def verify(name, request, valid, result):
    if not valid:
        if result.get('status') != 'rejected': raise RuntimeError('invalid request admitted:'+name)
        return {'rejected':True}
    if result.get('status') != 'ok': raise RuntimeError('valid request rejected:'+name+str(result))
    if result['state']['weights'] != request['weights'] or result['state']['signs'] != request['signs']: raise RuntimeError('request/state mismatch')
    costs = result['cost']; calls = 0 if request['mode']=='frozen' else request['steps']
    for key, expected in {'solver_calls':calls,'node_updates':36*calls,'edge_sines':198*calls,
                          'normal_samples':36*calls,'phase_remainders':72*calls,
                          'clamp_assignments':33+66*calls,'directed_edges':198,'signed_coordinates':48,
                          'rail_coefficients':96,'anchors':3,'decoder_tans':3}.items():
        if costs[key] != expected: raise RuntimeError('cost count:'+key)
    schedule=[0]+[2**i for i in range(10) if 2**i<=calls]
    if [row['step'] for row in result['trace']] != schedule: raise RuntimeError('trace schedule')
    if result['trace'][0]['bits'] != [0]*3: raise RuntimeError('initial output')
    bits=result['phase_bits']
    if len(bits)!=36 or any(type(b) is not int or not 0<=b<2**32 for b in bits): raise RuntimeError('phase bit encoding')
    if result['trace'][-1]['bits']!=bits[33:]: raise RuntimeError('final trace/state disagreement')
    f32=lambda b:struct.unpack('<f',struct.pack('<I',b))[0]
    for b,t in zip(bits,result['state']['phase']['theta'],strict=True):
        if struct.unpack('<I',struct.pack('<f',t))[0]!=b: raise RuntimeError('serialized phase disagreement')
    angles=[f32(b)-(f32(0x40c90fdb) if f32(b)>f32(0x40490fdb) else 0) for b in bits[33:]]
    if any(not math.isfinite(a) or abs(a)>1 for a in angles): raise RuntimeError('reconstructed output branch')
    if result['signed_angles']!=angles: raise RuntimeError('signed phase reconstruction')
    scores=[128*math.tan(a) for a in angles]
    if len(result['scores'])!=3: raise RuntimeError('score shape')
    for actual,reconstructed in zip(result['scores'],scores,strict=True):
        if not math.isfinite(actual) or abs(actual-reconstructed)>2*math.ulp(reconstructed): raise RuntimeError('phase/score mismatch')
    decoded=sum(1<<b for b,z in enumerate(result['scores']) if z>0.5) if all(abs(z)>0.5 for z in result['scores']) else None
    if result['answer']!=decoded: raise RuntimeError('reader threshold mismatch')
    exact = exact_scores(request); errors = []
    if request['mode'] != 'evolved':
        if result['scores'] != [0.0]*3 or result['answer'] is not None: raise RuntimeError('null signal')
    elif request['steps'] == 512:
        for actual, z in zip(scores,exact,strict=True):
            e=abs(F(*actual.as_integer_ratio())-z); errors.append([e.numerator,e.denominator])
            if not within_error(actual,z): raise RuntimeError('score error:'+name)
        if all(min(abs(z-F(1,2)),abs(z+F(1,2))) > F(1,64) for z in exact):
            decoded=sum((1<<b) for b,z in enumerate(exact) if z>F(1,2)) if all(abs(z)>F(1,2) for z in exact) else None
            if result['answer'] != decoded: raise RuntimeError('decision margin:'+name)
    else:
        for theta,z in zip(result['signed_angles'],exact,strict=True):
            if abs(F(*theta.as_integer_ratio())-z/2048)>F(1,2**19): raise RuntimeError('one-step ruler:'+name)
    return {'exact_scores':[[z.numerator,z.denominator] for z in exact], 'errors':errors,
            'phase_reconstructed_scores':scores}


def main():
    from ..rr01_runtime_repair_v1 import process_control as pc
    old = pc.FREE_BYTES,pc.RSS_BYTES
    pc.FREE_BYTES,pc.RSS_BYTES = 5*1024**3,2*1024**3
    budget=budget_for(pc,780)
    out=BASE/'artifacts/qualification_v1';out.mkdir(parents=True,exist_ok=False)
    summary={'status':'failed','completed_requests':0,'errors':[],'accuracy_scope':'frozen fixtures only',
             'learning_executed':False,'oscillator_native_learning':False}
    def interrupt(sig,frame): raise InterruptedError('signal:'+str(sig))
    previous={sig:signal.signal(sig,interrupt) for sig in (signal.SIGINT,signal.SIGTERM)}
    try:
        budget.check();summary['dependencies']=authenticate();summary['rulers']=ruler_checks()
        binary,summary['build']=build(pc,budget)
        requests=fixtures()
        payload=b''.join((q if isinstance(q,bytes) else canonical(q))+b'\n' for _,q,_ in requests)
        (out/'requests.jsonl').write_bytes(payload)
        raw=pc.run_bounded([str(binary)],budget,payload)
        (out/'responses.jsonl').write_text(raw)
        lines=raw.splitlines(); results=[]
        summary['received_responses']=len(lines)
        summary['transport_bytes']={'requests':len(payload),'responses':len(raw.encode())}
        summary['response_bytes']=[len(line.encode())+1 for line in lines]
        audits=[]
        for i,(name,q,valid) in enumerate(requests):
            try:
                r=json.loads(lines[i]);results.append(r)
                audit=verify(name,q,valid,r);audits.append({'id':name,'passed':True,**audit})
            except Exception as exc:
                audits.append({'id':name,'passed':False,'error':repr(exc)})
            summary['completed_requests']+=int(i<len(lines))
        summary['fixture_failures']=sum(not a['passed'] for a in audits)
        (out/'audit.json').write_bytes(canonical(audits)+b'\n')
        if len(lines)!=77:raise RuntimeError('reader response census')
        if summary['fixture_failures']:raise RuntimeError('one or more frozen fixtures failed')
        for i in (1,2,3,4,15):
            evolved=results[3*i]; z=exact_scores(requests[3*i][1])
            if not all(abs(F(*a.as_integer_ratio())-b)<abs(b) for a,b in zip(evolved['scores'],z)):raise RuntimeError('ablation gap')
        summary.update(status='engineering_unadjudicated',valid=65,invalid=12,numerical_fixtures=16)
        budget.check()
    except BaseException as exc:
        summary['errors'].append(repr(exc));raise
    finally:
        summary.update(seconds=time.monotonic()-budget.started,peak_observed_rss_bytes=budget.peak_observed_rss,
                       stream_bytes=budget.stream_bytes)
        (out/'summary.json').write_bytes(canonical(summary)+b'\n')
        inventory={p.name:{'bytes':p.stat().st_size,'sha256':sha256(p.read_bytes()).hexdigest()} for p in sorted(out.iterdir()) if p.is_file()}
        if sum(x['bytes'] for x in inventory.values())>64*1024**2:raise RuntimeError('artifact ceiling')
        (out/'manifest.json').write_bytes(canonical(inventory)+b'\n')
        for sig,handler in previous.items():signal.signal(sig,handler)
        pc.FREE_BYTES,pc.RSS_BYTES=old
        print(json.dumps(summary),flush=True)


if __name__=='__main__': main()

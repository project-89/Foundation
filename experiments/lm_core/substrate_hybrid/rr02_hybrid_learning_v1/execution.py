"""Require an actual native execution before consuming the exclusive claim.

The future trusted publication binding is a code-reviewed constant, not supplied
by the executor. Until that module is lawfully installed, this path is inert.
"""
import hashlib
import datetime as dt
import json
import os
from pathlib import Path
import subprocess
import time

from experiments.lm_core.substrate_hybrid.sh06 import wire


def check_executor_lease(lease, state, root, output, claim, assigned_executor):
    """Unconditional executor authorization; producer/readiness is refused."""
    now = dt.datetime.now(dt.timezone.utc)
    def covers(path):
        return any(path == scope or path.startswith(scope+'/') for scope in lease.get('write_scope', []))
    if not (lease.get('id') == state['session_id'] and lease.get('status') == 'active' and
            lease.get('actor') == assigned_executor and lease.get('role') == 'executor' and
            lease.get('packet') == 'LM-CORE-RIG' and lease.get('mode') == 'write' and
            Path(lease.get('worktree', '')).resolve() == Path(root).resolve() and
            lease.get('base_commit') == state['authority_commit'] and
            lease.get('branch') == state['branch'] and
            dt.datetime.fromisoformat(lease['expires_at'].replace('Z', '+00:00')) > now and
            covers(output) and covers(claim)):
        raise PermissionError('scientific runner requires live separate packet-executor custody; no claim/model/seed consumed')


def authorize(root, output, claim):
    from .production_binding import BINDING
    from . import publication as V
    BINDING.check()
    if output != V.OUTPUT or claim != V.CLAIM:
        raise ValueError('output/claim differs from closed command')
    if subprocess.check_output(['git', 'status', '--porcelain'], cwd=root, text=True).strip():
        raise ValueError('scientific source checkout is dirty')
    common = Path(subprocess.check_output(['git', 'rev-parse', '--path-format=absolute', '--git-common-dir'],
                                         cwd=root, text=True).strip())
    temporary = Path(os.environ['TMPDIR']).resolve()
    native_runs = (common/'foundation-coordination-v1/research-runtime-v1/runs').resolve()
    if temporary.name != 'tmp' or native_runs not in temporary.parents:
        raise ValueError('not a native research run temporary directory')
    run_directory = temporary.parent
    state_path = run_directory/'state.json'
    deadline = time.monotonic()+10
    while True:
        state = json.loads(state_path.read_text())
        if state.get('stage') == 'running':
            break
        if time.monotonic() >= deadline:
            raise ValueError('native executor did not publish running identity')
        time.sleep(0.05)
    if (state['pid'] != os.getpid() or Path(state['worktree']).resolve() != Path(root).resolve() or
        state['command_id'] != V.COMMAND_ID or state['run_id'] != run_directory.name or
        state['work_id'] != run_directory.parent.name):
        raise ValueError('native running identity mismatch')
    packet = json.loads((Path(root)/'program/packets/LM-CORE-RIG.json').read_text())
    lease_path = common/'foundation-coordination-v1/sessions'/(state['session_id']+'.json')
    check_executor_lease(json.loads(lease_path.read_text()), state, root, output, claim, packet['roles']['executor'])
    objects = Path(root)/'program/living_mind/work_objects'/state['work_id']
    specs = [json.loads(path.read_text()) for path in (objects/'work_spec').glob('*.json')]
    specs = [s for s in specs if s['question']['protocol_evidence_id'] == V.PROTOCOL]
    if len(specs) != 1 or specs[0]['gate'] != 'scientific':
        raise ValueError('scientific WorkSpec identity not unique')
    spec = specs[0]
    candidates = [json.loads(path.read_text()) for path in (objects/'candidate').glob('*.json')]
    candidates = [c for c in candidates if c['work_spec_sha256'] == spec['object_sha256']]
    if len(candidates) != 1:
        raise ValueError('pre-existing reviewed scientific Candidate required')
    candidate = candidates[0]
    command = [c for c in spec['exact_commands'] if c['command_id'] == V.COMMAND_ID]
    if len(command) != 1 or command[0]['argv'] != list(V.ARGV) or command[0]['cwd'] != '.':
        raise ValueError('native scientific command drift')
    dependencies = sorted([{'work_id': d.work_id, 'work_spec_sha256': d.work_spec_sha256,
                            'decision_sha256': d.decision_sha256} for d in BINDING.dependencies],
                          key=lambda row: row['work_id'])
    if spec['dependencies'] != dependencies or spec['claim_ceiling'] != [
        {'claim_id': BINDING.claim_id, 'max_rung': 0, 'statement': BINDING.claim_statement}]:
        raise ValueError('native dependency/claim binding drift')
    head = subprocess.check_output(['git', 'rev-parse', 'HEAD'], cwd=root, text=True).strip()
    if state['authority_commit'] != head:
        raise ValueError('run source differs from its native authority snapshot')
    rows = []
    for seal in BINDING.sources:
        path = Path(root)/seal.path
        raw = path.read_bytes()
        if path.is_symlink() or path.stat().st_nlink != 1 or len(raw) != seal.bytes or hashlib.sha256(raw).hexdigest() != seal.sha256:
            raise ValueError('frozen scientific source drift: '+seal.path)
        if subprocess.check_output(['git', 'show', head+':'+seal.path], cwd=root) != raw:
            raise ValueError('scientific source differs from native Git authority')
        rows.append({'path': seal.path, 'sha256': seal.sha256, 'bytes': seal.bytes})
    identity = {'protocol_id': V.PROTOCOL, 'work_id': spec['work_id'],
                'work_spec_sha256': spec['object_sha256'], 'candidate_sha256': candidate['object_sha256'],
                'run_id': state['run_id'], 'sources_sha256': hashlib.sha256(wire.stable(rows)).hexdigest()}
    path = Path(root)/claim
    path.parent.mkdir(parents=True, exist_ok=True)
    raw = wire.stable({'schema': 'rr02-execution-claim-v1', 'credit': False,
                       'identity': identity, 'output_directory': output})
    # Exclusive creation is the one-shot local claim, before model or seeds.
    descriptor = os.open(path, os.O_CREAT|os.O_EXCL|os.O_WRONLY|os.O_NOFOLLOW, 0o444)
    with os.fdopen(descriptor, 'wb') as stream:
        stream.write(raw)
        stream.flush()
        os.fsync(stream.fileno())
    return identity

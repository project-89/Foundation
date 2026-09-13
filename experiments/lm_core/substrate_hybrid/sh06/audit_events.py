"""Read-only replay of recorded experimental inputs; no extra model scoring.

This is the preregistered within-run deterministic validation pass, not another
learning trial, selected seed, replacement trajectory or operational retry.
"""
from collections import Counter
from dataclasses import asdict, replace
import hashlib

from . import inputs as I, runtime as R, wire
from .validate_results import require

KINDS = {'treatment': 'substrate', 'substrate_reset': 'reset',
         'no_learning': 'no_learning', 'whole_memory_scramble': 'substrate',
         'context_only': 'context_only', 'lookup': 'lookup', 'recurrent': 'recurrent',
         'unchanged_world_twin': 'substrate'}
BASELINES = {'lookup', 'recurrent', 'context_only'}
SEQUENCE = [('start', 0), ('acquire', 1), ('acquire', 2), ('checkpoint', 3),
            ('restart', 3), ('acquire', 4), ('query', 5), ('observe', 5)] + [
                ('advance', b) for b in range(6, 14)] + [('close', 13)]


def snapshot(state, boundary, counts):
    return {'memory': list(state.memory), 'control': asdict(state.control),
            'pending': None if state.pending is None else list(state.pending),
            'boundary': boundary, **counts}


def signature(w, r, arm, boundary, sample, tape_hash, prediction):
    return (w, r, arm, boundary, sample, tape_hash,
            'none' if prediction is None else 'true' if prediction else 'false')


def validate(events, routing, trajectories, input_rows, lineage_rows, accounting, *, domain=I.DOMAIN,
             check_budget=lambda: None):
    expected_groups = {(w, r, arm) for w in range(4) for r in range(8) for arm in KINDS}
    groups = {key: [] for key in expected_groups}
    read_counts = Counter()
    # A bypass read actually goes to treatment's worker and must not be treated
    # as an independent learner state. Preserve its observed placement in order.
    for event in events:
        effective = 'treatment' if event['arm'] == 'transformer_bypass' else event['arm']
        key = (event['world'], event['replicate'], effective)
        require(key in groups, 'unknown event lineage')
        groups[key].append(event)
    lineage_by = {(row['world'], row['replicate']): row for row in lineage_rows}
    require(len(lineage_by) == len(lineage_rows) == 32, 'lineage map census')
    seeds = {}
    for row in input_rows:
        key = (row['world'], row['replicate'], row['purpose'], row['ordinal'])
        require(key not in seeds, 'duplicate tape inventory')
        seeds[key] = row
    expected_seeds = {(w, r, purpose, ordinal) for w in range(4) for r in range(8)
                      for purpose, ordinals in [('training', range(11)), ('heldout', range(8)),
                           ('detection', range(1)), ('trajectory', [16*h+8*s+k for h, horizon in
                            enumerate((1, 2, 4, 8)) for s in (0, 1) for k in range(horizon)])]
                      for ordinal in ordinals}
    require(set(seeds) == expected_seeds, 'tape address census')
    cached = {}
    def words(w, r, purpose, ordinal):
        check_budget()
        key = (w, r, purpose, ordinal)
        if key not in cached:
            raw = I.tape(w, r, purpose, ordinal, domain=domain)
            row = seeds[key]
            require(row['sha256'] == hashlib.sha256(raw).hexdigest() and row['bytes'] == len(raw)
                    and row['seed_ascii'] == I.seed_bytes(w, r, purpose, ordinal, domain=domain).decode('ascii'),
                    'recorded seed/tape hash mismatch')
            cached[key] = raw
        return cached[key]
    totals, segments = [], {}
    for w in range(4):
        for r in range(8):
            cached.clear()  # retain at most one lineage's approximately7MiB tapes
            surrogate = I.surrogate(w, r, domain=domain)
            line = lineage_by[w, r]
            require(line['actual_world'] == list(I.WORLDS[w]) and line['surrogate_world'] == list(surrogate)
                    and line['surrogate_seed_ascii'] == I.seed_bytes(w, r, 'scramble', 0, domain=domain).decode('ascii'),
                    'whole-surrogate history identity mismatch')
            # Authenticate every input even when an abstaining trajectory never uses it.
            for key in sorted(seeds):
                if key[:2] == (w, r):
                    words(*key)
            hash_to_words = {hashlib.sha256(raw).hexdigest(): raw for raw in cached.values()}
            for arm, kind in KINDS.items():
                state, boundary, seq = R.Runtime(), 0, 0
                counts = dict(proposals=0, guard_admitted=0, state_changes=0, observations=0)
                first_counts, saved, old_pid = None, None, None
                for event in groups[w, r, arm]:
                    check_budget()
                    b = event['boundary']
                    response = event['response']
                    operation = event.get('lifecycle', event.get('request', {}).get('kind'))
                    require(operation == 'read' or
                            seq < len(SEQUENCE) and (operation, b) == SEQUENCE[seq], 'event epoch/order mismatch')
                    if operation != 'read':
                        seq += 1
                    if operation in ('start', 'restart'):
                        require(response['kind'] == 'ready' and type(response['pid']) is int and
                                response['segment'] not in segments, 'worker lifecycle identity')
                        segments[response['segment']] = {'arm': arm, 'pid': response['pid']}
                        if operation == 'restart':
                            require(response['pid'] != old_pid and event['checkpoint_hex'] == saved,
                                    'restart reused process or wrong current checkpoint')
                            state = R.restore(bytes.fromhex(saved))
                            boundary = 3
                            first_counts = dict(counts)
                            counts = dict(proposals=0, guard_admitted=0, state_changes=0, observations=0)
                        old_pid = response['pid']
                    else:
                        request = event['request']
                        fields = {
                            'read': {'kind', 'sample', 'words_sha256', 'words_bytes'},
                            'query': {'kind', 'sample', 'words_sha256', 'words_bytes'},
                            'acquire': {'kind', 'sample', 'observed', 'words_sha256', 'words_bytes'},
                            'observe': {'kind', 'observed'},
                            'advance': {'kind', 'words_sha256', 'words_bytes'},
                            'checkpoint': {'kind'}, 'close': {'kind'}}
                        require(set(request) == fields.get(operation), 'unexpected recorded worker request fields')
                        require(response['kind'] == ('closed' if operation == 'close' else operation), 'worker response operation')
                        before = state.memory
                        prediction = None
                        raw = None
                        if 'words_sha256' in request:
                            require(request['words_sha256'] in hash_to_words, 'unregistered worker tape')
                            raw = hash_to_words[request['words_sha256']]
                            require(request['words_bytes'] == len(raw), 'worker tape size')
                        if operation in ('read', 'query'):
                            cell = R.sense(request['sample'])
                            require(cell is not None and raw is not None and len(raw) == R.READ_BYTES,
                                    'unregistered sensed sample')
                            if operation == 'query':
                                require(request['sample'] == I.CENTERS[0] and raw == words(w, r, 'detection', 0),
                                        'detection query drift')
                            coordinate = state.memory[cell]
                            prediction = (None if kind == 'context_only' else
                                None if kind == 'lookup' and coordinate == 0 else
                                coordinate > 0 if kind in {'lookup', 'recurrent'} else
                                R.read((0, 0) if kind == 'reset' and operation == 'read' else state.memory,
                                       request['sample'], False, raw))
                            if operation == 'query' and kind not in BASELINES:
                                state, own = R.query(state, request['sample'], False, raw)
                                require(own is prediction, 'own mismatch prediction drift')
                            if operation == 'read':
                                require(b == boundary, 'read outside continuing scored boundary')
                                read_counts[signature(w, r, event['arm'], b, request['sample'],
                                                      request['words_sha256'], prediction)] += 1
                        elif operation in ('acquire', 'observe'):
                            cell = 1 if b == 4 else 0
                            observed = (surrogate if arm == 'whole_memory_scramble' else I.WORLDS[w])[cell]
                            if operation == 'observe' and arm != 'unchanged_world_twin':
                                observed = not observed
                            require(request['observed'] is observed, 'observation leaked/drifted/intervention incomplete')
                            counts['observations'] += 1
                            if kind in BASELINES:
                                values = list(state.memory)
                                if kind == 'lookup':
                                    values[cell] = 1 if observed else -1
                                elif kind == 'recurrent':
                                    values[cell] = (values[cell]+16384*(1 if observed else -1))//2
                                state = R.Runtime(tuple(values))
                            elif operation == 'observe':
                                state = R.observe(state, observed)
                            else:
                                counts['proposals'] += 1
                                values, saturated = R.guarded_train(state.memory, cell, False, not observed, raw)
                                counts['guard_admitted'] += int(not saturated)
                                state = replace(state, memory=before if kind == 'no_learning' else values)
                            if operation == 'acquire':
                                ordinal = {1: 0, 2: 1, 4: 2}[b]
                                require(request['sample'] == I.CENTERS[cell] and raw == words(w, r, 'training', ordinal),
                                        'acquisition address/tape drift')
                            boundary = b
                        elif operation == 'advance':
                            require(raw == words(w, r, 'training', b-3), 'revision tape drift')
                            if kind not in BASELINES:
                                proposed = state.control.permitted and state.control.remaining > 0
                                counts['proposals'] += int(proposed)
                                state = R.advance(state, raw)
                                counts['guard_admitted'] += int(proposed and not state.control.saturation)
                                if kind == 'no_learning':
                                    state = replace(state, memory=before)
                            boundary = b
                        elif operation == 'checkpoint':
                            saved = R.checkpoint(state).hex()
                            require(response['bytes'] == saved and len(bytes.fromhex(saved)) == 5,
                                    'not the current canonical checkpoint')
                        elif operation == 'close':
                            require(boundary == 13, 'premature terminal close')
                        else:
                            raise ValueError('undeclared event')
                        counts['state_changes'] += int(state.memory != before)
                        if operation not in ('checkpoint', 'close'):
                            require(response['prediction'] is prediction, 'recorded prediction mismatch')
                    require(wire.stable(response['snapshot']) == wire.stable(snapshot(state, boundary, counts)),
                            'worker state/control/accounting replay mismatch')
                require(seq == len(SEQUENCE) and first_counts is not None, 'partial worker trajectory')
                total = {name: first_counts[name]+counts[name] for name in counts}
                require(total['proposals'] <= 11 and total['observations'] == 4, 'cross-restart budget mismatch')
                totals.append({'world': w, 'replicate': r, 'arm': arm, **total})
    expected_reads = Counter(signature(row['world'], row['replicate'], row['arm'], row['boundary'],
                                      row['sample'], row['words_sha256'], row['prediction'])
                             for row in [*routing, *trajectories] if row['cell'] is not None)
    require(expected_reads == read_counts, 'scored prediction is not an actual recorded worker read')
    observed_segments = accounting['memory_segments']
    require(len(observed_segments) == len(segments) == 512, 'actual process segment census')
    for row in observed_segments:
        require(row['segment'] in segments and segments.pop(row['segment']) ==
                {'arm': row['arm'], 'pid': row['pid']} and row['closed'] is True and row['exit_code'] == 0,
                'unclosed or mismatched memory process')
    require(not segments and accounting['model']['closed'] is True and accounting['model']['exit_code'] == 0
            and accounting['parameters_before_sha256'] == accounting['parameters_after_sha256'],
            'model did not close with frozen parameters')
    return totals

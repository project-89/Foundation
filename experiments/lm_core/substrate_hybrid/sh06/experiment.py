"""Closed finite evaluator. Workers never import this module.

Truth and intervention maps remain here. Only scheduled past observations go
to memory, and only public cue / actual memory prediction go to the model.
"""
import hashlib
import time

from . import inputs as I, metrics, runtime as R

KINDS = {'treatment': 'substrate', 'substrate_reset': 'reset',
         'no_learning': 'no_learning', 'whole_memory_scramble': 'substrate',
         'context_only': 'context_only', 'lookup': 'lookup', 'recurrent': 'recurrent',
         'unchanged_world_twin': 'substrate'}
LEARNERS = tuple(KINDS)


class Experiment:
    def __init__(self, backend, emit, *, domain=I.DOMAIN):
        self.backend, self.emit, self.domain = backend, emit, domain
        self.cache = {}
        self.world = self.replicate = None
        self.boundary = None

    def words(self, purpose, ordinal):
        key = (purpose, ordinal)
        if key not in self.cache:
            data = I.tape(self.world, self.replicate, purpose, ordinal, domain=self.domain)
            self.cache[key] = data
            self.emit('inputs', {'world': self.world, 'replicate': self.replicate,
                'purpose': purpose, 'ordinal': ordinal, 'bytes': len(data),
                'seed_ascii': I.seed_bytes(self.world, self.replicate, purpose, ordinal,
                                          domain=self.domain).decode('ascii'),
                'sha256': hashlib.sha256(data).hexdigest()})
        return self.cache[key]

    def memory(self, arm, message):
        effective = 'treatment' if arm == 'transformer_bypass' else arm
        started = time.monotonic()
        response = self.backend.memory(effective, message)
        request = dict(message)
        if 'words' in request:
            raw = bytes.fromhex(request.pop('words'))
            request['words_sha256'] = hashlib.sha256(raw).hexdigest()
            request['words_bytes'] = len(raw)
        self.emit('events', {'world': self.world, 'replicate': self.replicate,
            'boundary': self.boundary, 'arm': arm, 'request': request,
            'response': response, 'roundtrip_seconds': time.monotonic()-started})
        return response

    def model_actions(self, jobs):
        queries = [{'cue': ('amber', 'violet')[j['cell']],
                    'prediction': j['prediction']} for j in jobs
                   if j['arm'] != 'transformer_bypass' and j['cell'] is not None]
        responses = []
        for offset in range(0, len(queries), 64):
            responses.extend(self.backend.model(queries[offset:offset+64]))
        actual = iter(responses)
        for job in jobs:
            if job['cell'] is None:
                job.update(action=None, scores=None)
            elif job['arm'] == 'transformer_bypass':
                job.update(action=job['prediction'], scores=None)
            else:
                result = next(actual)
                job.update(action=result['action'], scores=result['scores'])
        if next(actual, None) is not None:
            raise ValueError('extra model result')

    def base_row(self, arm, cell, sample):
        return {'world': self.world, 'replicate': self.replicate, 'arm': arm,
                'boundary': self.boundary, 'cell': cell, 'sample': sample,
                'truth': None if cell is None else I.truth(self.world, cell, self.boundary, arm)}

    def score_boundary(self):
        jobs = []
        for arm in metrics.ARMS:
            for point in range(8):
                cell, sample = I.point(point)
                words = self.words('heldout', point)
                response = self.memory(arm, {'kind': 'read', 'sample': sample,
                                             'words': words.hex()})
                row = self.base_row(arm, cell, sample)
                row.update(point=point, prediction=response['prediction'],
                           words_sha256=hashlib.sha256(words).hexdigest())
                jobs.append(row)
        self.model_actions(jobs)
        for row in jobs:
            self.emit('routing', row)

    def trajectories(self):
        # Parallel frontiers batch model *calls*, never cache an answer. Each
        # arm's next reached cell follows its own actual previous action.
        lanes = []
        for arm in metrics.ARMS:
            for hindex, horizon in enumerate((1, 2, 4, 8)):
                for start in (0, 1):
                    lanes.append({'arm': arm, 'hindex': hindex, 'horizon': horizon,
                                  'start': start, 'cell': start})
        for step in range(8):
            jobs, active = [], []
            for lane in lanes:
                if step >= lane['horizon']:
                    continue
                cell = lane['cell']
                sample = None if cell is None else I.CENTERS[cell] + I.OFFSETS[step % 4]
                ordinal = I.trajectory_ordinal(lane['hindex'], lane['start'], step)
                words = self.words('trajectory', ordinal)
                prediction = None if cell is None else self.memory(lane['arm'], {
                    'kind': 'read', 'sample': sample, 'words': words.hex()})['prediction']
                row = self.base_row(lane['arm'], cell, sample)
                row.update(horizon=lane['horizon'], start=lane['start'], step=step,
                           prediction=prediction, words_sha256=hashlib.sha256(words).hexdigest())
                jobs.append(row)
                active.append(lane)
            self.model_actions(jobs)
            for row, lane in zip(jobs, active, strict=True):
                row['actuator'] = I.phase_servo(row['action'])
                lane['cell'] = row['actuator']['reached_cell']
                self.emit('trajectories', row)

    def lineage(self, world, replicate):
        self.world, self.replicate = world, replicate
        self.cache.clear()
        surrogate = I.surrogate(world, replicate, domain=self.domain)
        self.emit('lineages', {'world': world, 'replicate': replicate,
            'actual_world': list(I.WORLDS[world]), 'surrogate_world': list(surrogate),
            'surrogate_seed_ascii': I.seed_bytes(world, replicate, 'scramble', 0,
                                                domain=self.domain).decode('ascii')})
        self.boundary = 0
        for arm, kind in KINDS.items():
            ready = self.backend.start(arm, kind, None)
            self.emit('events', {'world': world, 'replicate': replicate, 'boundary': 0,
                                'arm': arm, 'lifecycle': 'start', 'response': ready})
        for boundary in range(14):
            self.boundary = boundary
            if boundary in (1, 2, 4):
                cell, ordinal = {1: (0, 0), 2: (0, 1), 4: (1, 2)}[boundary]
                words = self.words('training', ordinal)
                for arm in LEARNERS:
                    observed = (surrogate if arm == 'whole_memory_scramble' else I.WORLDS[world])[cell]
                    self.memory(arm, {'kind': 'acquire', 'sample': I.CENTERS[cell],
                                     'observed': observed, 'words': words.hex()})
            elif boundary == 3:
                for arm, kind in KINDS.items():
                    saved = self.memory(arm, {'kind': 'checkpoint'})
                    self.backend.finish_memory(arm)
                    ready = self.backend.start(arm, kind, saved['bytes'])
                    if (len(bytes.fromhex(saved['bytes'])) != 5 or
                        ready['snapshot']['memory'] != saved['snapshot']['memory']):
                        raise ValueError('current-memory restart mismatch')
                    self.emit('events', {'world': world, 'replicate': replicate,
                        'boundary': 3, 'arm': arm, 'lifecycle': 'restart',
                        'checkpoint_hex': saved['bytes'], 'response': ready})
            elif boundary == 5:
                words = self.words('detection', 0)
                for arm in LEARNERS:
                    self.memory(arm, {'kind': 'query', 'sample': I.CENTERS[0], 'words': words.hex()})
                    old = (surrogate if arm == 'whole_memory_scramble' else I.WORLDS[world])[0]
                    observed = old if arm == 'unchanged_world_twin' else not old
                    self.memory(arm, {'kind': 'observe', 'observed': observed})
            elif boundary >= 6:
                words = self.words('training', boundary-3)
                for arm in LEARNERS:
                    self.memory(arm, {'kind': 'advance', 'words': words.hex()})
            self.score_boundary()
            if boundary in (4, 13):
                self.trajectories()
        for arm in LEARNERS:
            self.memory(arm, {'kind': 'close'})
            self.backend.finish_memory(arm)

    def all_lineages(self):
        for world in range(4):
            for replicate in range(8):
                self.lineage(world, replicate)
                print(f'SH06 completed finite lineage {8*world+replicate+1}/32', flush=True)

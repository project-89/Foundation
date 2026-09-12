"""Evaluator-only finite input construction. Never imported by either worker."""
import hashlib

from . import runtime as R

DOMAIN = 'SH06_FROZEN_TRANSFORMER_HYBRID_V1|evaluation-v1'
WORLDS = ((False, False), (False, True), (True, False), (True, True))
CENTERS = (32768, 98304)
OFFSETS = (-1024, 1024, -2048, 2048)
PURPOSES = {'training', 'heldout', 'detection', 'trajectory', 'scramble'}


def seed_bytes(world, replicate, purpose, ordinal, *, domain=DOMAIN):
    R.integer(world, 0, 3)
    R.integer(replicate, 0, 7)
    R.integer(ordinal, 0, 4095)
    if purpose not in PURPOSES or type(domain) is not str or not domain.isascii():
        raise ValueError('invalid seed domain')
    return f'{domain}|{world}|{replicate}|{purpose}|{ordinal}'.encode('ascii')


def tape(world, replicate, purpose, ordinal, *, domain=DOMAIN):
    if purpose not in {'training', 'heldout', 'detection', 'trajectory'}:
        raise ValueError('invalid tape purpose')
    length = R.TRAIN_BYTES if purpose == 'training' else R.READ_BYTES
    data = bytearray(hashlib.shake_256(seed_bytes(world, replicate, purpose, ordinal,
                                               domain=domain)).digest(length))
    for pos in range(0, length, 3):
        data[pos] &= 1
    return bytes(data)


def surrogate(world, replicate, *, domain=DOMAIN):
    value = hashlib.shake_256(seed_bytes(world, replicate, 'scramble', 0,
                                       domain=domain)).digest(1)[0]
    return (bool(value & 1), bool(value & 2))


def point(index):
    R.integer(index, 0, 7)
    cell, offset = divmod(index, 4)
    return cell, CENTERS[cell] + OFFSETS[offset]


def truth(world, cell, boundary, arm):
    bit = WORLDS[world][cell]
    return not bit if boundary >= 5 and cell == 0 and arm != 'unchanged_world_twin' else bit


def trajectory_ordinal(horizon_index, start, step):
    return 16 * horizon_index + 8 * start + step


def phase_servo(action):
    """Explicit discrete two-tick binary phase actuator, not a physical sensor.

    Units are half-turns. Tick1 writes the Boolean target, tick2 holds it;
    decoding that reached phase supplies the next public cell.
    """
    if action is None:
        return {'ticks': [None, None], 'reached_cell': None, 'phase_error': None}
    R.boolean(action)
    target = int(action)
    return {'ticks': [target, target], 'reached_cell': target, 'phase_error': 0}

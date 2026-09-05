"""Target-blind data-flow boundary. No protocol, history, scoring or teacher imports."""
import numpy as np
from experiments.lm_core.nursery_cue_association_frontier_v1_4 import model as m


def envelope(count, prefix):
    row, active, additive = m.padded_carrier(m.shared_carrier(prefix))
    return (np.repeat(row[None, ...], count, axis=0),
            np.repeat(active[None, ...], count, axis=0),
            np.full(count, additive, dtype=bool))


def release(states, *, prefix, duration, dt, deadline):
    rows, active, additive = envelope(len(states), prefix)
    return m.v2.evolve_rk4_batched_carriers(
        states.copy(), rows, active, additive, duration=duration, dt=dt,
        deadline=deadline)


def recall(initial, source_cues, associations, cue_gains, *,
           prefix, association_gain, pulse_duration, release_duration, dt, deadline):
    """Cue vectors have only seven source phases; no output label is accepted."""
    if source_cues.shape != (len(initial), m.N_SOURCE):
        raise ValueError("source cue shape")
    cues = np.zeros_like(initial)
    cues[:, :m.N_SOURCE] = source_cues
    rows, active, additive = envelope(len(initial), prefix)
    pulse = m.evolve_association_rk4_batched(
        initial.copy(), rows, active, additive, associations.copy(),
        duration=pulse_duration, cue_targets=cues, cue_strengths=cue_gains,
        source_masks=np.ones((len(initial), m.N_SOURCE)),
        association_strengths=np.full(len(initial), association_gain),
        deadline=deadline)
    return pulse, release(pulse, prefix=prefix, duration=release_duration,
                          dt=dt, deadline=deadline)


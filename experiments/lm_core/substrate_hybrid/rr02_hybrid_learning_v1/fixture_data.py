"""Explicitly synthetic rulers only. Never imported by scientific workers/runner."""
import itertools

from experiments.lm_core.substrate_hybrid.rr02_qwen_qualification_v1 import protocol as Q
from . import protocol as P


def model_row(context, action=None):
    if action is None:
        if context["kind"] == "copy":
            action = context["value"]
        else:
            q = context["query"]
            facts = [q["amber"], q["violet"]]
            action = False if None in facts else P.truth(facts, q["operation"])
    ids = [1, 2]  # synthetic token fixture, never presented as actual inference
    token = Q.SUFFIX_IDS[int(action)][0]
    answer = "TRUE" if action else "FALSE"
    scores = [-2., -.25] if action else [-.25, -2.]
    return dict(context=context, prompt=Q.prompt(context), prompt_ids=ids,
        suffix_ids=list(Q.SUFFIX_IDS), joint_ids=[ids + s for s in Q.SUFFIX_IDS],
        scores=scores, reference=list(scores), margin=scores[1] - scores[0], action=action,
        generation=dict(ids=[token, Q.EOS], text=answer + "<|im_end|>", answer_text=answer,
            action=action, stop="eos", first_top5=[dict(id=i, logp=-float(n + 1), text=str(i))
                for n, i in enumerate((token, 3, 4, 5, 6))]),
        forward_counts=dict(full=2, reference=1, greedy=2))


def planted():
    """Complete positive treatment with beatable ablations and perfect strong controls."""
    composition, trajectories, lineages = [], [], []
    serial = 0
    for world, replicate, arm in itertools.product(range(4), range(2), P.ALL_ARMS):
        weak = arm in {"reset", "no_learning", "scramble", "context_only"}
        for boundary in P.BOUNDARIES:
            facts = list(P.current(world, arm, boundary))
            if weak or boundary == 0:
                facts = [None, None]
            for operation in P.OPERATIONS:
                serial += 1
                truth = P.truth(P.current(world, arm, boundary), operation)
                action = P.symbolic(facts, operation) if arm == "symbolic_bypass" else False if weak or boundary == 0 else truth
                composition.append(dict(world=world, replicate=replicate, arm=arm, boundary=boundary,
                    operation=operation, order=replicate, facts=facts, read_ids=[1, 2],
                    model_id=None if arm == "symbolic_bypass" else serial,
                    action=action, forced_action=action, truth=truth, state=None, step=None))
        for boundary in (4, 13):
            state = replicate
            facts = [None, None] if weak else list(P.current(world, arm, boundary))
            for step in range(4):
                operation = P.operation_at(state, step)
                truth = P.truth(P.current(world, arm, boundary), operation)
                action = False if weak else truth
                serial += 1
                trajectories.append(dict(world=world, replicate=replicate, arm=arm, boundary=boundary,
                    operation=operation, order=replicate, facts=facts, read_ids=[1, 2],
                    model_id=None if arm == "symbolic_bypass" else serial,
                    action=action, forced_action=action, truth=truth, state=state, step=step))
                state = int(action)
        if arm in P.ARMS:
            size = 1 if arm == "attention" else 0 if arm in {"context_only", "oracle_facts"} else 5
            readout = dict(decision=False, positives=0, samples=8192, mode="synthetic_ruler")
            permission = arm != "unchanged_world_twin"
            lineages.append(dict(world=world, replicate=replicate, arm=arm, costs=dict(observations=4, proposals=0,
                admitted=0, changes=0, endpoint_samples=0, saturations=0, training_endpoint_samples=0, worker_message_seconds=0.),
                persistence=dict(checkpoint="00" * size, before=dict(readout), after=dict(readout), after_b=dict(readout),
                    original_memory=[0, 0], restored_memory=[0, 0], after_b_memory=[0, 0]),
                protected_B_exact=True, final_snapshot=dict(permission=permission), permission=permission, checkpoint_bytes=size))
    return composition, trajectories, lineages


class SyntheticEngine:
    """In-process real memory + fabricated model/process records, fixtures ONLY."""
    def __init__(self):
        self.active, self.history = {}, []
        self.serial = self.calls = 0
        self.forwards = dict(full=0, reference=0, greedy=0)

    def start(self, arm, checkpoint=None):
        from .memory import Memory
        if arm in self.active:
            raise ValueError("synthetic duplicate start")
        self.serial += 1
        memory = Memory(arm, None if checkpoint is None else bytes.fromhex(checkpoint))
        value = dict(kind="ready", snapshot=memory.snapshot(), pid=1000 + self.serial, segment=self.serial)
        self.active[arm] = dict(memory=memory, ready=value, requests=0)
        return value

    def memory(self, arm, message):
        value = self.active[arm]
        value["requests"] += 1
        return dict(value["memory"].message(message), seconds=0.)

    @staticmethod
    def fake_closure(pid, requests):
        return dict(pid=pid, closed=True, exit_code=0, requests=requests,
            stream_bytes=dict(stdout=0, stderr=0), peak_observed_rss_bytes=0,
            rss_measurement="FABRICATED engineering fixture, no process observation",
            quiescence=dict(pgid=pid, leader_returncode=0, empty_censuses=2, separation_seconds=.1,
                term_sent=False, kill_sent=False, invariant="reaped leader plus two separated complete empty group censuses"))

    def finish_memory(self, arm):
        value = self.active.pop(arm)
        if not value["memory"].terminal:
            raise ValueError("synthetic premature close")
        record = dict(arm=arm, segment=value["ready"]["segment"],
                      **self.fake_closure(value["ready"]["pid"], value["requests"]))
        self.history.append(record)
        return record

    def model(self, context):
        self.calls += 1
        row = model_row(context)
        for name in self.forwards:
            self.forwards[name] += row["forward_counts"][name]
        return dict(kind="inference", row=row, call=self.calls, seconds=0.)

    def close(self):
        if self.active:
            raise ValueError("synthetic active memory remains")
        digest = "01efc526bb3e473631f2273e6e9173c8c145192a3d771c761009729a9e67fb8e"
        return dict(parameters_before=digest, parameters_after=digest, model_calls=self.calls,
            model_forwards=self.forwards, model_seconds=0., model_worker=self.fake_closure(999, self.calls + 1),
            memory_workers=self.history, peak_observed_total_rss=0)

"""
THE V15 ADAPTER: driving this organism with the old test harnesses
==================================================================

The experiments that established the organism's results (the Gate, the scaling ladders) were run by test harnesses
written for the v15 research code: experiments/lm_core/nursery_gate_v0/v15/gate_life.py, scale_study.py and
test_minimal_scaffold.py. Those files are frozen as the historical record, and they call the organism by v15's
names (present, after_trial, reward, depress, ...) and read some of its attributes directly (carved, next_register,
_beat_log, ...).

This class gives the organism those names, and nothing else. It changes no behaviour: every method below forwards to
the organism's own method of the same meaning. It exists for two reasons: so that tests/test_twin.py can run the
organism through the exact protocol code that produced the published results, and so that the frozen harnesses can
be used with this organism until they are ported.

    v15 name                         this organism
    -------------------------------  -------------------------------------------------------------------
    present(cue, mask)               respond(cue, mask)
    present(cue, mask, register=r)   read_on_register(r, cue, mask)
    after_trial(...)                 apply_evidence_gate(...)
    reward(cue, mask, target, ok)    learn_toward(cue, mask, target, after_success=ok)
    depress()                        weaken_answer()
    extra_routing()                  filing_report()
    organism                         body
    sub                              substrate
    codes                            action_codes
    screen_k                         race_size
    n_registers                      body.registers
    carved                           filing.in_use
    next_register                    the number of registers in use
    engaged                          reads_on_given_register
    _current_register                current_register
    _beat_log                        beat_log (absent until the first beat check, as in v15)
    recycled, protos                 always 0 and empty (v15 bookkeeping this organism does not have)
"""

from __future__ import annotations

from .organism import Organism


class V15Organism(Organism):

    # --- methods ------------------------------------------------------------------------------------------------
    def present(self, cue, cue_mask, register=None, learn=True, rng=None):
        if register is None:
            return self.respond(cue, cue_mask, learn=learn, rng=rng)
        assert learn, "v15's harnesses only read on a given register while learning"
        return self.read_on_register(register, cue, cue_mask, rng=rng)

    def after_trial(self, reg, cue, mask, success):
        return self.apply_evidence_gate(reg, cue, mask, success)

    def reward(self, cue, cue_mask, target, success):
        self.learn_toward(cue, cue_mask, target, after_success=success)

    def depress(self):
        self.weaken_answer()

    def extra_routing(self):
        return self.filing_report()

    # --- attributes ---------------------------------------------------------------------------------------------
    @property
    def organism(self):
        return self.body

    @property
    def sub(self):
        return self.substrate

    @property
    def codes(self):
        return self.action_codes

    @property
    def screen_k(self):
        return self.race_size

    @screen_k.setter
    def screen_k(self, value):
        self.race_size = value

    @property
    def n_registers(self):
        return self.body.registers

    @property
    def carved(self):
        return self.filing.in_use

    @property
    def next_register(self):
        return int(self.filing.in_use.sum())

    @property
    def engaged(self):
        return self.reads_on_given_register

    @property
    def _current_register(self):
        return self.current_register

    @_current_register.setter
    def _current_register(self, value):
        self.current_register = value

    @property
    def _beat_log(self):
        if not self.beat_log:
            raise AttributeError("_beat_log")        # v15 created it at the first beat check
        return self.beat_log

    recycled = 0
    protos = ()

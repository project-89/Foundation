"""v0.12 candidate and ablation classes, defined at module level so that a pickled learner can be restored in a fresh
process (the R3 restart suites pickle the learner; classes built with type() in the harness's __main__ cannot be)."""
import learners_v011_dev as V11
import learners_v012_dev as V12

CAND_CLASS = V12.V012e


class V012NoIdentityCheck(CAND_CLASS):
    """No group-identity test before an evidence-gated reopen (V012a/b's reopen rule on the V012e organism)."""
    def _confirm_change(self, w):
        return True


class V012NoWriteGating(CAND_CLASS):
    """Engaged settles gated, EP write settles not (V011d's engagement)."""
    def engage(self, org, regs, w):
        return V11.V011d.engage(self, org, regs, w)


class V012OneMismatch(CAND_CLASS):
    """The evidence gate removed: alpha = 1 (one failure reopens) and no identity test."""
    ALPHA = 1.0

    def _confirm_change(self, w):
        return True


class V012NoHop(CAND_CLASS):
    hop_enabled = False


class V012NoProtoHygiene(CAND_CLASS):
    """The v0.9.2 prototype table: forced absorption past N_PROTO_MAX; single observations enter familiarity."""
    _proto_update = V12.V012c._proto_update
    _id_unit = V12.V012c._id_unit
    _absorb = V12.V012c._absorb

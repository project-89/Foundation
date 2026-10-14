"""v0.13 candidate and ablation classes, defined at module level so a pickled learner can be restored in a fresh process."""
import learners_v011_dev as V11
import learners_v012_dev as V12
import learners_v013_dev as V13

CAND_CLASS = V13.V013b


class V013NoCommittedAcceptance(CAND_CLASS):
    """Sleep acceptance validated against the recent-experience archive (v0.12), with per-prototype familiarity kept."""
    def slow_accuracy(self, org, codes):
        return V12.V012e.slow_accuracy(self, org, codes)


class V013NoProtoFamiliarity(CAND_CLASS):
    """The global theta_fam (V012d/e confirmed-only, max over pairs), committed-memory acceptance kept (= V013a)."""
    _absorb = V12.V012e._absorb
    _id_unit = V12.V012e._id_unit


class V013NoIdentityCheck(CAND_CLASS):
    def _confirm_change(self, w):
        return True


class V013OneMismatch(CAND_CLASS):
    """The evidence gate removed: alpha = 1 (one failure reopens) and no identity test."""
    ALPHA = 1.0

    def _confirm_change(self, w):
        return True


class V013NoHop(CAND_CLASS):
    hop_enabled = False


class V013NoWriteGating(CAND_CLASS):
    def engage(self, org, regs, w):
        return V11.V011d.engage(self, org, regs, w)

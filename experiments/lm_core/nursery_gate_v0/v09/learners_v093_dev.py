"""Dev learners for items 1-2 after v0.9.2 (Decision 3673ac70 narrowings P2-3, P2-4).
  LocalCGP  (item 1): the coherence-gated rule as LOCAL, PERSISTENT synaptic state. Each organ coupling keeps integrators
            Z (complex), W across ALL sleeps (no rebuild); each sleep adds one block per prototype (body-measured drive,
            reliability weight). Strength = locally normalized margin S_T * m / (1 - rho*(N_now)) with
            m = max(0, |Z|/W - rho*(N_now)), N_now = the CURRENT sleep's effective stimulus count (W^2 / sum w^2 over this
            sleep's blocks: repeated replays of one stimulus across sleeps are not extra voters). No global max rescale.
  Guided    (item 2): while a FAMILIAR register is still UNCOMMITTED (its memory is not yet reliable), the rule organ
            proposes: settle with the register engaged and T_rule coupled; used when confident (tau_conf), otherwise the
            register-only settle as before. (Registered v0.9.2's guidance was inert: post-sleep episodes all take the
            familiar branch with the organ off.)"""
import contextlib, os, sys
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import learners_v092 as L2  # noqa: E402
import learners_v091 as L91  # noqa: E402
import learners_v08 as LV  # noqa: E402
from learners_2s import organ_off  # noqa: E402
from learners_w1 import STEPS  # noqa: E402
from organism_w1 import IU, JU, L, decode, init_state, langevin  # noqa: E402


class LocalCGP(L2.TwoSystemV092):
    def sleep(self, org, world):
        if self.frozen or self.replay == "none" or org.T is None or not self.archive:
            return
        LV._sleep_v08(self, org, world)
        self._absorb()
        if not self.P_ph:
            return
        self._n_sleep += 1
        codes = world.action_codes
        if getattr(self, "_Z", None) is None:
            self._Z = np.zeros((16, len(IU)), complex); self._W = np.zeros((16, len(IU)))
        Wn = np.zeros((16, len(IU))); Qn = np.zeros((16, len(IU)))
        order = np.random.default_rng([self._seed_base, self._n_sleep, 3]).permutation(len(self.P_ph))
        for k in order:                                           # one block per prototype: local incremental update
            ph, a, cnt = self.P_ph[k], self.P_act[k], self.P_cnt[k]
            seen = cnt > 0
            z = np.where(seen, ph / np.maximum(np.abs(ph), 1e-12), 0.0)
            x = L2.body_drive(org, self, np.angle(z), seen, codes[a], 7919 * self._n_sleep + self._seed_base * 1000 + int(k), L2.K_REPLAY)
            r = L2.site_reliability(ph, cnt); w = np.broadcast_to((r[IU] * r[JU])[None, :], x.shape)
            obs = (np.abs(x) > 1e-9 * max(np.abs(x).max(), 1e-300)) & (w > 0)
            u = np.where(obs, x / np.maximum(np.abs(x), 1e-300), 0); w = np.where(obs, w, 0)
            if self.replay == "random":
                u = u * np.exp(1j * np.random.default_rng([self._seed_base, self._n_sleep, int(k), 5]).uniform(0, 2 * np.pi))
            self._Z += w * u; self._W += w; Wn += w; Qn += w ** 2
        Neff = Wn ** 2 / np.maximum(Qn, 1e-300)
        rho = np.where(Neff >= 2, L91.rho_star(np.maximum(Neff, 2)), 2.0)
        C = np.abs(self._Z) / np.maximum(self._W, 1e-300)
        m = np.maximum(0.0, C - rho)
        self.T_rule = np.where(rho < 1, L91.S_T * m / np.maximum(1 - rho, 1e-12), 0) * np.exp(1j * np.angle(self._Z))
        self.diag.append({"protos": len(self.P_sum), "rule_nz": int((np.abs(self.T_rule) > 0).sum())})


def _rule_drive(self, cue, mask):
    Tr = self.T_rule
    if Tr is None or not np.abs(Tr).any():
        return False
    z = np.where(mask[0], np.exp(1j * cue[0]), 0.0)
    return bool(np.abs((z[IU] * z[JU]) @ Tr.T).sum() > 1e-12)


def guided_episode(self, org, cue_idx, cue, mask, world, reward_fn):
    """learners_v08.TwoSystemV08.episode, unchanged except the familiar & UNCOMMITTED branch (rule organ proposes)."""
    regs = self._regs(org)
    if self.last_use is None:
        self.last_use = np.zeros(len(regs), dtype=int)
    self.clock += 1
    codes = world.action_codes
    B = self.reps
    cue_b, mask_b = np.repeat(cue, B, axis=0), np.repeat(mask, B, axis=0)
    if self.frozen:
        a = int(np.bincount(self.respond(org, cue_idx, cue_b, mask_b, world, rng=org.rng), minlength=4).argmax())
        r = bool(reward_fn(a))
        self.log.append((int(cue_idx), a, int(r), -3, 0))
        return a, r
    w, familiar = self.address(org, cue, mask, regs)
    self._instrument(cue_idx, w, familiar, cue, mask)
    if w < 0:
        q = np.zeros(org.N); q[org.body.hidden] -= self.quench
        free, _ = langevin(init_state(org.rng, B, org.N), org, org.rng, STEPS, cue_b, mask_b, mu_extra=q)
        a = int(np.bincount(decode(free[:, L], codes), minlength=4).argmax())
        r = bool(reward_fn(a))
        if r:
            self._archive(cue, mask, a, -1)
        self.log.append((int(cue_idx), a, int(r), -1, int(self.committed.sum())))
        return a, r
    self.last_use[w] = self.clock
    mu_extra = self.engage(org, regs, w)
    if familiar and self.arbitrate and not self.committed[w] and _rule_drive(self, cue, mask):
        T_dense = org.T; org.T = self.T_rule
        try:
            free, _ = langevin(init_state(org.rng, B, org.N), org, org.rng, STEPS, cue_b, mask_b, mu_extra=mu_extra)
        finally:
            org.T = T_dense
        th = np.angle(free[:, L])
        conf = float(np.abs(np.mean(np.exp(1j * (th[:, None, :] - codes[None, :, :])), axis=2)).max(axis=1).mean())
        if conf < self.tau_conf:
            with organ_off(org):
                free, _ = langevin(init_state(org.rng, B, org.N), org, org.rng, STEPS, cue_b, mask_b, mu_extra=mu_extra)
        else:
            self.rule_proposed = getattr(self, "rule_proposed", 0) + 1
    elif familiar or not self.arbitrate or org.T is None:
        ctx = organ_off(org) if (familiar and self.arbitrate) else contextlib.nullcontext()
        with ctx:
            free, _ = langevin(init_state(org.rng, B, org.N), org, org.rng, STEPS, cue_b, mask_b, mu_extra=mu_extra)
    else:
        free, _ = langevin(init_state(org.rng, B, org.N), org, org.rng, STEPS, cue_b, mask_b, mu_extra=mu_extra)
        th = np.angle(free[:, L])
        conf = float(np.abs(np.mean(np.exp(1j * (th[:, None, :] - codes[None, :, :])), axis=2)).max(axis=1).mean())
        if conf < self.tau_conf:
            with organ_off(org):
                free, _ = langevin(init_state(org.rng, B, org.N), org, org.rng, STEPS, cue_b, mask_b, mu_extra=mu_extra)
            self.explored += 1
        else:
            self.proposed += 1
    a = int(np.bincount(decode(free[:, L], codes), minlength=4).argmax())
    r = bool(reward_fn(a))
    if r and self.use_proto:
        self._proto_write(w, cue, mask, init=False)
    was_committed = bool(self.committed[w])
    if not was_committed:
        self.crm_key(org, free, regs[w], w)
        self.carved[w] = True
    if r:
        if not was_committed:
            self._archive(cue, mask, a, w)
            self.streak[w] += 1
            if self.streak[w] >= self.commit_streak:
                self.committed[w] = True
            else:
                with organ_off(org):
                    self.write(org, free, regs[w], cue_b, mask_b, codes[a], +1.0, mu_extra)
    else:
        if was_committed and self._last_match < self.theta_protect:
            self.protected_failures += 1
            self.log.append((int(cue_idx), a, int(r), 2, int(self.committed.sum())))
            return a, r
        if was_committed:
            self.archive = [e for e in self.archive
                            if not (e["reg"] == w and self._cue_cos(e["cue"], e["mask"], cue[0], mask[0]) >= self.theta_new)]
        self.committed[w] = False
        self.streak[w] = 0
        self.depress(org, regs[w], free)
    self.log.append((int(cue_idx), a, int(r), 0 if familiar else 1, int(self.committed.sum())))
    return a, r


class _GuidedMixin:
    def episode(self, org, cue_idx, cue, mask, world, reward_fn):
        a, r = guided_episode(self, org, cue_idx, cue, mask, world, reward_fn)
        self.wake_rule.append(int(getattr(self, "rule_proposed", 0)))
        if r and not self.frozen:
            self._proto_update(cue[0], mask[0], a)
        return a, r


class GuidedV092(_GuidedMixin, L2.TwoSystemV092):
    pass


class GuidedLocalCGP(_GuidedMixin, LocalCGP):
    pass


class LocalNormPerSleep(L2.TwoSystemV092):
    """B1: rebuilt each sleep (as v0.9.2) but LOCAL normalization S_T * m / (1 - rho*) instead of the global max."""
    def sleep(self, org, world):
        T_prev = self.T_rule
        super().sleep(org, world)
        if self.T_rule is None or self.T_rule is T_prev or not self.P_ph:
            return
        codes = world.action_codes
        # recompute the margin with local normalization from the same block drives is not possible post hoc without the
        # drives, so the sleep is re-run here with the v0.9.2 drives cached by the patched cgp_organ below
        X, Wb = self._last_blocks
        Xs = np.stack(X); Ws = np.stack(Wb)
        obs = (np.abs(Xs) > 1e-9 * np.abs(Xs).max()) & (Ws > 0)
        U = np.where(obs, Xs / np.maximum(np.abs(Xs), 1e-300), 0); w = np.where(obs, Ws, 0)
        W = w.sum(0); Z = (w * U).sum(0); C = np.abs(Z) / np.maximum(W, 1e-300)
        Neff = W ** 2 / np.maximum((w ** 2).sum(0), 1e-300)
        rho = np.where(Neff >= 2, L91.rho_star(np.maximum(Neff, 2)), 2.0)
        m = np.maximum(0.0, C - rho)
        self.T_rule = np.where(rho < 1, L91.S_T * m / np.maximum(1 - rho, 1e-12), 0) * np.exp(1j * np.angle(Z))


class PersistentGlobal(LocalCGP):
    """B2: persistent integrators (as LocalCGP) but the GLOBAL max rescale of v0.9.2."""
    def sleep(self, org, world):
        super().sleep(org, world)
        if self.T_rule is not None and np.abs(self.T_rule).any():
            self.T_rule = L91.S_T * self.T_rule / np.abs(self.T_rule).max()


_cgp_orig = L2.cgp_organ


def _cgp_caching(drives, weights):
    import inspect
    fr = inspect.currentframe().f_back
    slf = fr.f_locals.get("self")
    if slf is not None:
        slf._last_blocks = (list(drives), list(weights))
    return _cgp_orig(drives, weights)


L2.cgp_organ = _cgp_caching

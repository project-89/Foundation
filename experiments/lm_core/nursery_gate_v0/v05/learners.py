"""LEARNING slot for organism v0.5 (amplitude substrate). Episodes are unchanged.

EPAmp: centered-EP contrast on the amplitude-phase energy (organism.py). The coupling enters the energy
linearly, -1/2 Re sum C_kj conj(w_k) w_j, so the EP estimator is the contrast of the AMPLITUDE-WEIGHTED pair
moments M_kj = E[w_k conj(w_j)]:
    Delta C = eta (M_toward - M_away) / (2 nu) - eta * decay * C          (decay 0 by default in v0.5)
followed by project() (mask, Hermitian, cap). No engineered write or read gate: a quiet unit (small |w|) is
written weakly (its moments are small) and read weakly (its field on L is small).
Optional mismatch gate: write only when the organism's own free-phase answer differs from the observed
consequence (ContinualAssociationControls.lean mismatch_opens).
Formal status: the finite-ensemble EP identity (FiniteTempEP.finiteTempEP) covers any parameter that enters
the energy differentiably, and C does so linearly here. The continuum caveat of the 2026-09-22 review applies,
as for v0.2-v0.4. EP has not been formalized for the Stuart-Landau sector.
"""

from __future__ import annotations

import numpy as np

from organism import L, Organism, decode, init_state, langevin, pair_moments, project

STEPS = 856


class EPAmp:
    name = "EP-amp"
    native = True

    def __init__(self, eta=0.05, nu=1.0, decay=0.0, reps=4, mismatch=False, shuffle=False, frozen=False,
                 learn_io=False, eta_rf=0.0, reset=False, max_resets=3, commit=0.15, quench=4.0):
        self.eta, self.nu, self.decay, self.reps = eta, nu, decay, reps
        # MISMATCH RESET (adaptive-resonance search): on a wrong free-phase answer from a COMMITTED module (mean
        # |C| of its H-L bonds >= commit), that module is transiently quenched (mu -= quench for this episode)
        # and the organism re-settles, up to max_resets times; learning then writes whichever module engages.
        self.reset, self.max_resets, self.commit, self.quench = reset, max_resets, commit, quench
        self.eta_rf = eta_rf      # RECRUITMENT: Oja-normalized competitive Hebbian on P-H receptive fields
        self.learn_io = learn_io  # False: P-P and L-L bonds are not plastic (only bonds touching H learn)
        self.mismatch, self.shuffle, self.frozen = mismatch, shuffle, frozen
        self.log = []

    def episode(self, org: Organism, cue_idx: int, cue, mask, consequence, world):
        if self.frozen:
            return
        if self.shuffle:
            consequence = world.outcome_codes[org.rng.integers(len(world.outcome_codes))]
        B = self.reps
        cue_b, mask_b = np.repeat(cue, B, axis=0), np.repeat(mask, B, axis=0)
        tgt = np.repeat(consequence[None, :], B, axis=0)
        codes = world.outcome_codes
        truth = int(decode(np.exp(1j * consequence[None, :]), codes)[0])
        b = org.body
        modidx = b.module_index()
        mu_extra = np.zeros(org.N)
        resets = 0
        while True:
            free, _ = langevin(init_state(org.rng, B, org.N), org, org.rng, STEPS, cue_b, mask_b, mu_extra=mu_extra)
            pred = int(np.bincount(decode(free[:, L], codes), minlength=len(codes)).argmax())
            amps = np.abs(free[:, b.hidden]).reshape(B, b.modules, -1).mean(axis=(0, 2))
            win = int(np.argmax(amps))
            size = b.n_hidden // b.modules
            hm = slice(32 + win * size, 32 + (win + 1) * size)
            committed = float(np.abs(org.C[hm, L]).mean()) >= self.commit
            if not (self.reset and pred != truth and committed and resets < self.max_resets):
                break
            mu_extra[modidx == win] -= self.quench
            resets += 1
        seed = int(org.rng.integers(2**63))
        self.log.append((int(cue_idx), int(pred != truth), win, resets))
        if self.eta_rf:
            self.recruit(org, free, win)
        if self.mismatch and pred == truth:
            return
        phys = org.phys
        _, s_to = langevin(free, org, np.random.default_rng(seed), STEPS, cue_b, mask_b, tgt, +self.nu,
                           phys.ep_burn_in, phys.ep_samples, phys.ep_stride, mu_extra=mu_extra)
        _, s_aw = langevin(free, org, np.random.default_rng(seed), STEPS, cue_b, mask_b, tgt, -self.nu,
                           phys.ep_burn_in, phys.ep_samples, phys.ep_stride, mu_extra=mu_extra)
        contrast = (pair_moments(s_to) - pair_moments(s_aw)) / (2.0 * self.nu)
        if not org.body.hermitian:
            contrast = np.real(contrast)
        C = org.C
        upd = self.eta * contrast - self.eta * self.decay * C
        if not self.learn_io:
            upd[0:16, 0:16] = 0.0
            upd[16:32, 16:32] = 0.0
        org.C = project(C + upd, org.mask, org.body.hermitian, phys.entry_cap)

    def recruit(self, org, free, win=None):
        """Competitive recruitment on P-H receptive fields, free (cue-clamped) phase: a Hebbian step
        dC_hp = eta_rf <w_h conj(w_p)> / <|w_p|^2>, then synaptic scaling: each hidden unit's P-H row is renormalized
        to the initial receptive-field norm (4 * init_ph). The step is activity-gated, so quiet units barely turn;
        with winner-take-all between modules, the engaged module's receptive fields rotate toward the cue it wins."""
        H = org.body.hidden
        wh, wp = free[:, H], free[:, 0:16]
        hebb = (wh.T @ np.conj(wp)) / free.shape[0]
        pp = np.mean(np.abs(wp) ** 2)
        C = org.C.copy()
        step = self.eta_rf * hebb / pp
        if win is not None:  # only the ENGAGED module consolidates (competitive learning; quiet modules untouched)
            size = org.body.n_hidden // org.body.modules
            keep = np.zeros((org.body.n_hidden, 1))
            keep[win * size:(win + 1) * size] = 1.0
            step = step * keep
        rows = C[H, 0:16] + step
        target = 4.0 * org.body.init_ph
        norms = np.linalg.norm(rows, axis=1, keepdims=True)
        moved = np.abs(step).sum(axis=1, keepdims=True) > 0
        rows = np.where(moved, rows * (target / np.maximum(norms, 1e-12)), rows)
        C[H, 0:16] = rows
        C[0:16, H] = np.conj(rows).T
        org.C = project(C, org.mask, org.body.hermitian, org.phys.entry_cap)

    def respond(self, org: Organism, cue_idx, cue, mask, world, reps=1, rng=None):
        return decode(org.settle(cue, mask, reps=reps, rng=rng)[:, L], world.outcome_codes)


class SegregatedEP(EPAmp):
    """v0.5 canon learner: SEGREGATED GATED REGISTERS, ported from the program's validated design rather than
    invented.
    Sources:
      - RetentionPlasticity.lean: retention on a shared variable forces zero plasticity; the escape is segregation.
      - TWO_VARIABLE_SUBSTRATE / FACTORIZED_SUBSTRATE / FASTSLOW_SCALING / CONTINUAL_LOOP (parent repo, 2026-07-21):
        gated additive registers, gated read, frozen catalogue during carving, cue-steered addressing, and
        segregated consolidation, with retention 1.000 through 8 tasks.
      - ContinualAssociationControls.lean: mismatch_opens / matched_success_no_permission.
    Physical realization in the amplitude organism (each module of the body is one REGISTER):
      GATED READ    inhibition between registers (winner-take-all): the engaged register is read and the
                    others are quiet.
      ADDRESS       the cue engages the register whose receptive field (P-H bonds) best matches it.
      WRITE GATE    a correct free-phase answer opens no write. On a wrong answer from a COMMITTED register,
                    all committed registers are quenched (mu -= quench, a novelty signal) and the organism
                    re-settles, so a free register engages. Only that register is written: it is carved
                    (receptive field rotated toward the cue, with synaptic scaling), and the EP contrast
                    writes only the bonds touching it.
      HOLD          a carved register that then answers correctly is COMMITTED; its bonds are never written
                    again (the frozen catalogue).
    Controls: hold=False (NO-HOLD: the winner is always rewritten, i.e. the shared-register regime);
    lam = 0 on the body (SHARED read: no winner-take-all)."""
    name = "EP-segregated"

    def __init__(self, hold=True, commit_streak=3, steer=False, eta_steer=0.05, beta_steer=0.5, vigilance=None,
                 crm=False, **kw):
        kw.setdefault("eta_rf", 0.5)
        super().__init__(**kw)
        self.hold = hold
        # CRM KEYS (canon: completion-gated running mean, Nursery cue-association CRM repair, 2026-08-26): an open
        # register's key is the running mean of EVERY cue presentation it accepts (resonates with), whether the
        # answer was right or wrong, so the key converges to the clean cue instead of tracking one noisy sample.
        self.crm = crm
        self.n_acc = None
        # STEERING (canon: LIVING_MIND_STEERING_2026-07-20, FASTSLOW_SCALING Q3): the address keys (P-H receptive
        # fields) are trained with EP for ARRIVAL. The cost term nudges the hidden amplitudes toward "target
        # register engaged, all others quiet"; its gradient is a per-unit mu shift of +-2*beta_steer, so the
        # contrast of E[w w^H] on P-H bonds moves the keys so that this cue drives its register.
        self.steer, self.eta_steer, self.beta_steer = steer, eta_steer, beta_steer
        # VIGILANCE (the canon selector's nearest-key test): a committed register that answers wrong while its
        # key still matches the cue (cosine >= vigilance) counts as a noise error; no duplicate is allocated.
        self.vigilance = vigilance
        self.commit_streak = commit_streak   # commit only on evidence: this many consecutive correct engagements
        self.committed = None
        self.carved = None
        self.streak = None

    def _regs(self, org):
        b = org.body
        size = b.n_hidden // b.modules
        return [np.arange(32 + m * size, 32 + (m + 1) * size) for m in range(b.modules)], size

    def _winner(self, org, free):
        b = org.body
        amps = np.abs(free[:, b.hidden]).reshape(free.shape[0], b.modules, -1).mean(axis=(0, 2))
        return int(np.argmax(amps))

    def episode(self, org: Organism, cue_idx: int, cue, mask, consequence, world):
        if self.frozen:
            return
        regs, size = self._regs(org)
        if self.committed is None:
            self.committed = np.zeros(len(regs), dtype=bool)
            self.carved = np.zeros(len(regs), dtype=bool)
            self.streak = np.zeros(len(regs), dtype=int)
        if self.shuffle:
            consequence = world.outcome_codes[org.rng.integers(len(world.outcome_codes))]
        if self.vigilance is not None:   # hold=False here is the clean NO-HOLD ablation (same search + CRM, no freeze)
            return self.episode_vigilant(org, cue_idx, cue, mask, consequence, world)
        B = self.reps
        cue_b, mask_b = np.repeat(cue, B, axis=0), np.repeat(mask, B, axis=0)
        tgt = np.repeat(consequence[None, :], B, axis=0)
        codes = world.outcome_codes
        truth = int(decode(np.exp(1j * consequence[None, :]), codes)[0])
        free, _ = langevin(init_state(org.rng, B, org.N), org, org.rng, STEPS, cue_b, mask_b)
        pred = int(np.bincount(decode(free[:, L], codes), minlength=len(codes)).argmax())
        w = self._winner(org, free)
        if pred == truth:
            if self.hold and self.carved[w] and not self.committed[w]:
                self.streak[w] += 1
                if self.streak[w] >= self.commit_streak:
                    self.committed[w] = True
            self.log.append((int(cue_idx), 0, w, 0, int(self.committed.sum())))
            return
        mu_extra = np.zeros(org.N)
        target, novelty = w, 0
        if self.hold and self.committed[w] and self.vigilance is not None:
            if self.key_match(org, cue, mask, regs[w]) >= self.vigilance:
                self.log.append((int(cue_idx), 1, w, -2, int(self.committed.sum())))
                return
        if self.hold and self.committed[w]:
            if self.committed.all():
                self.log.append((int(cue_idx), 1, w, -1, int(self.committed.sum())))
                return                                  # no free register left: nothing may be written
            for m in np.flatnonzero(self.committed):
                mu_extra[regs[m]] -= self.quench
            free, _ = langevin(init_state(org.rng, B, org.N), org, org.rng, STEPS, cue_b, mask_b,
                               mu_extra=mu_extra)
            target, novelty = self._winner(org, free), 1
            if self.committed[target]:
                self.log.append((int(cue_idx), 1, target, -1, int(self.committed.sum())))
                return
        self.log.append((int(cue_idx), 1, target, novelty, int(self.committed.sum())))
        self.streak[target] = 0
        seed = int(org.rng.integers(2**63))
        if self.steer:
            self.steer_keys(org, free, cue_b, mask_b, regs, target, mu_extra)
        else:
            self.recruit(org, free, target)
        self.carved[target] = True
        phys = org.phys
        _, s_to = langevin(free, org, np.random.default_rng(seed), STEPS, cue_b, mask_b, tgt, +self.nu,
                           phys.ep_burn_in, phys.ep_samples, phys.ep_stride, mu_extra=mu_extra)
        _, s_aw = langevin(free, org, np.random.default_rng(seed), STEPS, cue_b, mask_b, tgt, -self.nu,
                           phys.ep_burn_in, phys.ep_samples, phys.ep_stride, mu_extra=mu_extra)
        contrast = (pair_moments(s_to) - pair_moments(s_aw)) / (2.0 * self.nu)
        W = np.zeros((org.N, org.N), dtype=bool)
        t = regs[target]
        W[np.ix_(t, np.arange(0, 32))] = True
        W[np.ix_(np.arange(0, 32), t)] = True
        W[np.ix_(t, t)] = True
        C = org.C
        org.C = project(np.where(W, C + self.eta * contrast, C), org.mask, org.body.hermitian, phys.entry_cap)

    def state(self):
        """Learner-held organism state (register commitments and key counts), serialized with every checkpoint."""
        f = lambda a: None if a is None else [int(x) for x in a]
        return {"committed": f(self.committed), "carved": f(self.carved), "streak": f(self.streak), "n_acc": f(self.n_acc)}

    def episode_vigilant(self, org, cue_idx, cue, mask, consequence, world):
        """Search with universal vigilance (the canon selector: nearest key with a threshold; a novel item
        carves its own register). A carved register accepts a cue only if its key matches it (cosine >=
        vigilance). Otherwise it is quenched and the organism re-settles, up to max_resets times. A fresh
        (uncarved) register accepts any cue. Prediction, commitment and writing then use the resonant
        register. A committed register that matches but answers wrong is a noise error: HOLD, no write."""
        regs, size = self._regs(org)
        B = self.reps
        cue_b, mask_b = np.repeat(cue, B, axis=0), np.repeat(mask, B, axis=0)
        tgt = np.repeat(consequence[None, :], B, axis=0)
        codes = world.outcome_codes
        truth = int(decode(np.exp(1j * consequence[None, :]), codes)[0])
        mu_extra = np.zeros(org.N)
        resets = 0
        free, _ = langevin(init_state(org.rng, B, org.N), org, org.rng, STEPS, cue_b, mask_b)
        while True:
            w = self._winner(org, free)
            if not self.carved[w] or self.key_match(org, cue, mask, regs[w]) >= self.vigilance:
                break
            if resets >= self.max_resets:
                self.log.append((int(cue_idx), 1, w, -1, int(self.committed.sum())))
                return
            mu_extra[regs[w]] -= self.quench
            resets += 1
            free, _ = langevin(init_state(org.rng, B, org.N), org, org.rng, STEPS, cue_b, mask_b, mu_extra=mu_extra)
        pred = int(np.bincount(decode(free[:, L], codes), minlength=len(codes)).argmax())
        if self.crm and not self.committed[w]:
            self.crm_key(org, free, regs[w], w)
            self.carved[w] = True
        if pred == truth:
            if self.hold and self.carved[w] and not self.committed[w]:
                self.streak[w] += 1
                if self.streak[w] >= self.commit_streak:
                    self.committed[w] = True
            self.log.append((int(cue_idx), 0, w, resets, int(self.committed.sum())))
            return
        if self.hold and self.committed[w]:
            self.log.append((int(cue_idx), 1, w, -2, int(self.committed.sum())))
            return
        self.log.append((int(cue_idx), 1, w, resets, int(self.committed.sum())))
        self.streak[w] = 0
        if self.crm:
            pass                                   # key already updated by the running mean above
        elif self.steer:
            self.steer_keys(org, free, cue_b, mask_b, regs, w, mu_extra)
        else:
            self.recruit(org, free, w)
        self.carved[w] = True
        seed = int(org.rng.integers(2**63))
        phys = org.phys
        _, s_to = langevin(free, org, np.random.default_rng(seed), STEPS, cue_b, mask_b, tgt, +self.nu,
                           phys.ep_burn_in, phys.ep_samples, phys.ep_stride, mu_extra=mu_extra)
        _, s_aw = langevin(free, org, np.random.default_rng(seed), STEPS, cue_b, mask_b, tgt, -self.nu,
                           phys.ep_burn_in, phys.ep_samples, phys.ep_stride, mu_extra=mu_extra)
        contrast = (pair_moments(s_to) - pair_moments(s_aw)) / (2.0 * self.nu)
        W = np.zeros((org.N, org.N), dtype=bool)
        t = regs[w]
        W[np.ix_(t, np.arange(0, 32))] = True
        W[np.ix_(np.arange(0, 32), t)] = True
        W[np.ix_(t, t)] = True
        org.C = project(np.where(W, org.C + self.eta * contrast, org.C), org.mask, org.body.hermitian, phys.entry_cap)

    def crm_key(self, org, free, units, m):
        """Running mean of accepted presentations: sample = <w_h conj(w_p)> (the Hebbian direction that aligns
        unit h with this cue), row-normalized. key <- normalize((n * key + sample) / (n + 1))."""
        if self.n_acc is None:
            self.n_acc = np.zeros(org.body.modules, dtype=int)
        target = 4.0 * org.body.init_ph
        wh, wp = free[:, units], free[:, 0:16]
        sample = (wh.T @ np.conj(wp)) / free.shape[0]
        sample = sample * (target / np.maximum(np.linalg.norm(sample, axis=1, keepdims=True), 1e-12))
        n = self.n_acc[m]
        rows = org.C[np.ix_(units, np.arange(0, 16))]
        new = sample if n == 0 else (n * rows + sample) / (n + 1)
        new = new * (target / np.maximum(np.linalg.norm(new, axis=1, keepdims=True), 1e-12))
        C = org.C.copy()
        C[np.ix_(units, np.arange(0, 16))] = new
        C[np.ix_(np.arange(0, 16), units)] = np.conj(new).T
        org.C = project(C, org.mask, org.body.hermitian, org.phys.entry_cap)
        self.n_acc[m] = n + 1

    def key_match(self, org, cue, mask, units):
        """Cosine between a register's receptive-field keys and the observed (unmasked) cue."""
        u = np.where(mask[0], np.exp(1j * cue[0]), 0.0)
        K = org.C[np.ix_(units, np.arange(0, 16))]
        return float(np.mean(np.abs(K @ u) / (np.linalg.norm(K, axis=1) * np.linalg.norm(u) + 1e-12)))

    def steer_keys(self, org, free, cue_b, mask_b, regs, target, mu_extra):
        """EP arrival training of the address keys (P-H bonds of every uncommitted register)."""
        phys = org.phys
        shift = np.zeros(org.N)
        for m, units in enumerate(regs):
            shift[units] = 2.0 * self.beta_steer * (1.0 if m == target else -1.0)
        seed = int(org.rng.integers(2**63))
        _, s_to = langevin(free, org, np.random.default_rng(seed), STEPS, cue_b, mask_b, burn_in=phys.ep_burn_in,
                           samples=phys.ep_samples, stride=phys.ep_stride, mu_extra=mu_extra + shift)
        _, s_aw = langevin(free, org, np.random.default_rng(seed), STEPS, cue_b, mask_b, burn_in=phys.ep_burn_in,
                           samples=phys.ep_samples, stride=phys.ep_stride, mu_extra=mu_extra - shift)
        contrast = (pair_moments(s_to) - pair_moments(s_aw)) / (2.0 * self.beta_steer)
        W = np.zeros((org.N, org.N), dtype=bool)
        for m, units in enumerate(regs):
            if self.hold and self.committed[m]:
                continue
            W[np.ix_(units, np.arange(0, 16))] = True
            W[np.ix_(np.arange(0, 16), units)] = True
        C = org.C
        org.C = project(np.where(W, C + self.eta_steer * contrast, C), org.mask, org.body.hermitian, phys.entry_cap)

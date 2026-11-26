def _steps_unit0_phasor(state, sensory_from_hidden, mouth_from_hidden, hidden_from_sensory, hidden_from_mouth, within_register,
           excitability, cubic, quintic, drive, lateral_rate, lit_threshold, frozen_field, field_is_frozen, dt,
           noise, noise_size, amp_max, steps_before, record_every, records, n_recorded, feedforward_gain,
           feedforward_floor, key_row_norms, plasticity, key_length, key_weight, feedback_scale, tuned,
           use_sensory_from_hidden, use_mouth_from_hidden, use_hidden_from_sensory, use_hidden_from_mouth,
           mouth_from_mouth, use_mouth_from_mouth,
           bank_state, bank_in, bank_rate, bank_sd, bank_cap, bank_noise, use_bank, bank_reads_hidden,
           bank_channel, bank_reg, bank_scale, bank_heat, bank_hold, use_context, hidden_from_bank, context_read,
           context_trace, context_length, context_plastic, bank_mean,
           sensory_from_hidden_t, mouth_from_hidden_t, hidden_from_sensory_t, hidden_from_mouth_t, mouth_from_mouth_t,
           answer_columns, answer_rows, sensory_from_sensory_t, use_sensory_from_sensory,
           bank_resource=_NO_RESOURCE, use_resource=False, resource_use=0.0, drift_rate=False,
           bank_open=_NO_OPEN, use_open=False, bank_rot=_NO_ROT, use_rot=False, bank_add=False):
    """Advance `state` in place by one step per row of `noise` (the equation of motion at the top of this file).
    drift_rate (THE RATE STEP, substrate.drift_step "rate"; 11.145): the hidden units' own drift is applied as a rate,
    w <- w exp(dt g) with g = excitability + cubic |w|^2 - quintic |w|^4 at the step's start, instead of w + dt g w.

    Only the simulated units are passed in, in the order [sensory | mouth | simulated hidden units], and the coupling
    matrix is passed in blocks:
        sensory_from_hidden[i, k]   how hidden unit k pushes sensory unit i   (C[sensory, hidden])
        mouth_from_hidden[i, k]     how hidden unit k pushes mouth unit i     (C[mouth, hidden]: the answers)
        hidden_from_sensory[k, j]   how sensory unit j pushes hidden unit k   (C[hidden, sensory]: the keys)
        hidden_from_mouth[k, j]     how mouth unit j pushes hidden unit k     (C[hidden, mouth])
        within_register[m, a, b]    how unit b of simulated register m pushes its unit a
    The sensory <-> sensory and mouth <-> mouth blocks of C are always zero (body.py) and are skipped. One exception
    lives outside C: mouth_from_mouth, a transient coupling among the mouth units (organism.py, mouth_avoid), used
    only when use_mouth_from_mouth is set.

    With use_bank, the slow bank (organism.py, THE SLOW BANK) advances each step too, driven by the sensory units:
        bank_q <- bank_q + dt (-bank_rate_q bank_q + sum_j bank_in[q, j] w_j) + bank_sd_q (noise), clipped at bank_cap.
    j runs over the sensory units, or (bank_reads_hidden) over the simulated hidden units. It pushes nothing back
    (until keys are given bank columns).
    With bank_channel > 0 (organism.py, bank_source "slots") each bank unit q is instead joined to ONE memory slot m
    (bank_reg[q], its position among the simulated registers; -1: not simulated) by a LIT-GATED CHANNEL:
        bank_q <- bank_q + dt (-bank_rate_q bank_q + g (bank_scale x phase(sum_u w_(m,u)) - bank_q)) + noise,
        g = bank_channel x max(A_m - lit_threshold, 0),   A_m = the slot's power (the lit test inhibition uses),
    and noise of variance bank_sd_q^2 + bank_heat x g (bank_heat = 2 T dt: fluctuation-dissipation for the channel's
    extra damping). Quiet slots (A_m below the threshold) do not reach the bank at all; while lit, the bell relaxes
    toward the slot's phase at the ceiling's amplitude (bank_scale), so a strike moves it a fixed fraction of the way
    there and no bell grows past the ceiling (Lean: SoftCeilingBank). No cap is needed (bank_cap is infinite).
    STRIKES THAT ADD (only with bank_add; organism.py bank_strike "add", 11.193): while lit the bell is driven without
    the pull toward the target, dz = (g x bank_scale x phase(sum_u w_(m,u)) - bank_rate_q z) dt, with only its own
    noise (no extra damping, so no fluctuation-dissipation term): strikes superpose instead of blending, and the strike's
    phase is the slot's (PhasorSuperposition, PhaseRead). Decay alone bounds the bell.
    STRIKE DEPRESSION (only with use_resource; organism.py, strike_depression, 11.142): each simulated slot m also has
    a resource x_m in (0, 1] (bank_resource, indexed like the slots), and its channel conducts g x_m instead of g. While
    the channel is open the resource is used up, x_m <- x_m exp(-dt resource_use (A_m - lit_threshold)) after the slot's
    gate is read, so a slot that strikes often strikes softer. It recovers toward 1 with time (run, in closed form over
    each run: not here). One copy only.
    OPEN BANDS (only with use_open and use_resource; organism.py, write_gate "bells", 11.155): a bell q with
    bank_open[q] > 0 hears its slot through the channel before the resource (g, not g x_m): the slot's resource gates
    only its other bells (the write gate's fast bell is the sensory echo of what just struck: always open).
    ROTATION (only with use_rot; organism.py, bell_omega, 11.162): after each step bell q turns by bank_rot[q] =
    e^{i omega_q dt} (an exact rotation: the bell is an underdamped oscillator, its phase a clock of the time since it
    was struck; the amplitude, which the reading uses, is untouched).
    With bank_hold the bank does not move this run (the learning rule's measurement runs, under a context: 11.97).
    With use_context (stage 2, 11.97) each simulated hidden unit k of slot m also hears the bells of every OTHER slot's
    row through its context columns: push_k += sum over q with bank_reg[q] != m of hidden_from_bank[k, q] context_read[q]
    bank_q. Never its own row (it would learn its own ringing and prime itself). context_read[q] reads each bell through
    its loss channel (its normalized trace: fast bells loud, slow bells soft; organism.py, CONTEXT_SCALE). The Hebbian
    trace (step 6) tunes these columns with the sensory key, each unit's context row kept at context_length, its size
    in context_trace, but only with context_plastic: a newborn memory's first tuning window (a memory is born into its
    context; after that its context is written only on rewarded trials, organism.py).

    Every `record_every` steps (counted from the start of the run, `steps_before` steps ago) the state is copied into
    `records`. Returns the number of records written so far.

    With plasticity > 0 (THE HEBBIAN TRACE above), lit hidden units' key rows (hidden_from_sensory) and their mirror
    columns (sensory_from_hidden, times feedback_scale) are changed in place after each step, key_weight holds the
    trace sizes, and tuned[k] is set for every hidden unit whose key changed.

    The four use_* flags say which coupling blocks are switched on in this run. A block switched off (scaled by 0:
    encoding mode, the encoding feedback gate, a decoupled gap) is all zeros, and its sums are skipped: adding zeros
    changes nothing, so the result is the same, only faster.

    HOW THE SUMS ARE ORGANIZED (speed, 2026-10-27; the arithmetic is unchanged, bit for bit). The four big coupling
    blocks are also passed TRANSPOSED, with real and imaginary parts split (the *_t arguments, built by run):
        sensory_from_hidden_t[0 or 1, k, i]   the real or imaginary part of sensory_from_hidden[i, k]
        mouth_from_hidden_t[0 or 1, c, i]     ... of mouth_from_hidden[i, answer_columns[c]]
        hidden_from_sensory_t[0 or 1, j, k]   ... of hidden_from_sensory[k, j]
        hidden_from_mouth_t[0 or 1, j, r]     ... of hidden_from_mouth[answer_rows[r], j]
        mouth_from_mouth_t[0 or 1, j, i]      ... of mouth_from_mouth[i, j]
    With use_sensory_from_sensory (active-set runs only: run, ACTIVE-SET RUNS) the sensory units also feel
    sum_j E[i, j] w_j, E the quiet registers' mean field (sensory_from_sensory_t[0 or 1, j, i]: E[i, j]'s parts).
    The two answer blocks keep only the hidden units whose answer couplings are not all zero (answer_columns: the
    columns of mouth_from_hidden, answer_rows: the rows of hidden_from_mouth). A register has no answer until it has
    learned one (body.py, BIRTH), and an exact zero coupling adds an exact zero to a sum, which never changes it (a
    sum started at +0 is never -0, and a sum of doubles never rounds to zero), so leaving those terms out gives the
    same sums.
    Each unit's coupling sum is still accumulated term by term in the same order, starting from 0, with the same
    complex products (re = a c - b d, im = a d + b c), so every sum is the same number as before. What changes is
    which loop is inside: the inner loop now runs over the RECEIVING units, whose sums are independent of each other,
    instead of along one unit's sum, where each addition had to wait for the previous one. (The plastic step keeps
    the transposed copies equal to the blocks it changes.) Three other savings that cannot change a result:
      - the feedforward match reuses each hidden unit's sensory sum (it is the same sum, computed the same way);
      - the bank channel's gate and target depend only on the slot, so they are computed once per slot per step,
        not once per bell;
      - the safety rail and the bell cap first compare |w|^2 (computed in floating point) with a bound safely below
        the rail; only when that test cannot rule a clip out is |w| computed exactly and compared as before (an
        infinite bell cap is never compared at all: nothing exceeds it)."""
    n_copies, n_units = state.shape
    n_sensory, n_mouth = sensory_from_hidden.shape[0], mouth_from_hidden.shape[0]
    first_hidden = n_sensory + n_mouth
    n_hidden = n_units - first_hidden
    n_registers = within_register.shape[0]
    per_register = within_register.shape[1] if n_registers > 0 else 1
    n_bank = bank_state.shape[1]
    trace = np.empty(n_sensory, dtype=np.complex128)      # one key row's trace, while it is updated
    ctx_trace = np.empty(n_bank, dtype=np.complex128)     # one context row's trace (stage 2)
    push = np.empty(n_units, dtype=np.complex128)
    power_above = np.empty(max(n_registers, 1))           # each register's power above the lit threshold
    inhibition = np.empty(max(n_hidden, 1))               # each hidden unit's inhibition this step
    sum_re = np.empty(max(n_hidden, n_sensory, 1))        # coupling sums being accumulated (real, imaginary parts)
    sum_im = np.empty(max(n_hidden, n_sensory, 1))
    key_re = np.empty(max(n_hidden, 1))                   # each hidden unit's sensory sum (its key's current)
    key_im = np.empty(max(n_hidden, 1))
    row_re = np.empty(max(answer_rows.shape[0], 1))       # the answer rows' sums, while the mouth's terms are added
    row_im = np.empty(max(answer_rows.shape[0], 1))
    slot_g = np.empty(max(n_registers, 1))                # the bank channel's conductance per slot, this step
    slot_g_open = np.empty(max(n_registers, 1))           # ... before the slot's resource (OPEN BANDS)
    slot_target = np.empty(max(n_registers, 1), dtype=np.complex128)   # and its target
    feedforward = feedforward_gain > 0.0
    need_key_sums = use_hidden_from_sensory or feedforward
    # |w|^2 at or below this cannot be clipped by the rail: fl(re^2 + im^2) <= (amp_max (1 - 1e-9))^2 implies |w| (and
    # its computed value) is below amp_max, whatever the rounding (relative errors of a few 1e-16)
    rail_safe = (amp_max * (1.0 - 1e-9)) ** 2
    cap_finite = bank_cap < math.inf
    cap_safe = (bank_cap * (1.0 - 1e-9)) ** 2 if cap_finite else 0.0
    quiet_sd = np.empty(n_bank)                          # a bell's noise size while its slot is quiet (g = 0)
    if use_bank and bank_channel > 0.0:
        for q in range(n_bank):
            quiet_sd[q] = math.sqrt(bank_sd[q] * bank_sd[q] + bank_heat * 0.0)
    for t in range(noise.shape[0]):
        for b in range(n_copies):
            # ---- 0. the slow bank (only with a bank): additive input, heavy noise, an amplitude cap ---------------
            if use_bank and bank_channel > 0.0 and not bank_hold:
                # the lit-gated channel (docstring above): one memory slot per bank unit. The gate g and the target
                # depend only on the slot: computed once per slot
                for m in range(n_registers):
                    power = 0.0
                    target = 0j
                    for u in range(per_register):
                        w = state[b, first_hidden + m * per_register + u]
                        power += w.real * w.real + w.imag * w.imag
                        target += w
                    g = 0.0
                    slot_g_open[m] = 0.0
                    if power > lit_threshold:
                        g = bank_channel * (power - lit_threshold)
                        slot_g_open[m] = g
                        if use_resource:                     # STRIKE DEPRESSION (docstring): the slot's resource
                            g = g * bank_resource[m]
                            bank_resource[m] = bank_resource[m] * math.exp(-dt * resource_use
                                                                           * (power - lit_threshold))
                    slot_g[m] = g
                    w0_bell = state[b, first_hidden + m * per_register]
                    slot_target[m] = bank_scale * w0_bell / max(abs(w0_bell), 1e-300)   # (c3) unit0_phasor
                for q in range(n_bank):
                    m = bank_reg[q]
                    g = 0.0
                    target = 0j
                    if m >= 0:
                        if use_open and bank_open[q] > 0.0:      # OPEN BANDS (docstring)
                            g = slot_g_open[m]
                        else:
                            g = slot_g[m]
                        target = slot_target[m]
                    zq = bank_state[b, q]
                    if g == 0.0 or bank_add:
                        sd = quiet_sd[q]                                 # the same number, computed once
                    else:
                        sd = math.sqrt(bank_sd[q] * bank_sd[q] + bank_heat * g)
                    if bank_add:                             # STRIKES THAT ADD (docstring): dz = g target dt, no pull
                        zq = (zq + dt * (g * target - bank_rate[q] * zq)
                              + sd * (bank_noise[t, 0, b, q] + 1j * bank_noise[t, 1, b, q]))
                    else:
                        zq = (zq + dt * (g * (target - zq) - bank_rate[q] * zq)
                              + sd * (bank_noise[t, 0, b, q] + 1j * bank_noise[t, 1, b, q]))
                    if use_rot:                              # ROTATION (docstring)
                        zq = zq * bank_rot[q]
                    if cap_finite and not (zq.real * zq.real + zq.imag * zq.imag <= cap_safe):
                        aq = abs(zq)
                        if aq > bank_cap:
                            zq = zq * (bank_cap / max(aq, 1e-300))
                    bank_state[b, q] = zq
            elif use_bank and not bank_hold:
                for q in range(n_bank):
                    acc = 0j
                    if bank_reads_hidden:
                        for j in range(n_hidden):
                            acc += bank_in[q, j] * state[b, first_hidden + j]
                    else:
                        for j in range(n_sensory):
                            acc += bank_in[q, j] * state[b, j]
                    zq = (bank_state[b, q] + dt * (acc - bank_rate[q] * bank_state[b, q])
                          + bank_sd[q] * (bank_noise[t, 0, b, q] + 1j * bank_noise[t, 1, b, q]))
                    if use_rot:                              # ROTATION (docstring)
                        zq = zq * bank_rot[q]
                    if cap_finite and not (zq.real * zq.real + zq.imag * zq.imag <= cap_safe):
                        aq = abs(zq)
                        if aq > bank_cap:
                            zq = zq * (bank_cap / max(aq, 1e-300))
                    bank_state[b, q] = zq

            # ---- 1. each unit's own drift, plus the drive from outside --------------------------------------------
            for i in range(n_units):
                z = state[b, i]
                a2 = z.real * z.real + z.imag * z.imag                          # |w|^2
                push[i] = (excitability[b, i] + cubic[i] * a2 - quintic[i] * a2 * a2) * z + drive[b, i]

            # ---- 2. the couplings: what the other units do to each unit -------------------------------------------
            if use_sensory_from_hidden:                                          # hidden -> sensory
                for i in range(n_sensory):
                    sum_re[i] = 0.0
                    sum_im[i] = 0.0
                for k in range(n_hidden):
                    hr = state[b, first_hidden + k].real
                    hi = state[b, first_hidden + k].imag
                    for i in range(n_sensory):
                        cr = sensory_from_hidden_t[0, k, i]
                        ci = sensory_from_hidden_t[1, k, i]
                        sum_re[i] += cr * hr - ci * hi
                        sum_im[i] += cr * hi + ci * hr
                for i in range(n_sensory):
                    push[i] += complex(sum_re[i], sum_im[i])
            if use_sensory_from_sensory:                                         # quiet registers' mean field
                for i in range(n_sensory):
                    sum_re[i] = 0.0
                    sum_im[i] = 0.0
                for j in range(n_sensory):
                    sr = state[b, j].real
                    si = state[b, j].imag
                    for i in range(n_sensory):
                        cr = sensory_from_sensory_t[0, j, i]
                        ci = sensory_from_sensory_t[1, j, i]
                        sum_re[i] += cr * sr - ci * si
                        sum_im[i] += cr * si + ci * sr
                for i in range(n_sensory):
                    push[i] += complex(sum_re[i], sum_im[i])
            if use_mouth_from_hidden:                                            # hidden -> mouth (the answers)
                for i in range(n_mouth):
                    sum_re[i] = 0.0
                    sum_im[i] = 0.0
                for c in range(answer_columns.shape[0]):                     # only units with an answer
                    k = answer_columns[c]
                    hr = state[b, first_hidden + k].real
                    hi = state[b, first_hidden + k].imag
                    for i in range(n_mouth):
                        cr = mouth_from_hidden_t[0, c, i]
                        ci = mouth_from_hidden_t[1, c, i]
                        sum_re[i] += cr * hr - ci * hi
                        sum_im[i] += cr * hi + ci * hr
                for i in range(n_mouth):
                    push[n_sensory + i] += complex(sum_re[i], sum_im[i])
            if use_mouth_from_mouth:                                             # mouth -> mouth (transient)
                for i in range(n_mouth):
                    sum_re[i] = 0.0
                    sum_im[i] = 0.0
                for j in range(n_mouth):
                    mr = state[b, n_sensory + j].real
                    mi = state[b, n_sensory + j].imag
                    for i in range(n_mouth):
                        cr = mouth_from_mouth_t[0, j, i]
                        ci = mouth_from_mouth_t[1, j, i]
                        sum_re[i] += cr * mr - ci * mi
                        sum_im[i] += cr * mi + ci * mr
                for i in range(n_mouth):
                    push[n_sensory + i] += complex(sum_re[i], sum_im[i])
            # sensory, mouth and own register -> hidden unit k
            for k in range(n_hidden):
                sum_re[k] = 0.0
                sum_im[k] = 0.0
            if need_key_sums:
                # the keys' sums (also what the feedforward inhibition reads in step 3)
                for j in range(n_sensory):
                    sr = state[b, j].real
                    si = state[b, j].imag
                    for k in range(n_hidden):
                        cr = hidden_from_sensory_t[0, j, k]
                        ci = hidden_from_sensory_t[1, j, k]
                        sum_re[k] += cr * sr - ci * si
                        sum_im[k] += cr * si + ci * sr
                if feedforward:
                    for k in range(n_hidden):
                        key_re[k] = sum_re[k]
                        key_im[k] = sum_im[k]
                if not use_hidden_from_sensory:
                    for k in range(n_hidden):
                        sum_re[k] = 0.0
                        sum_im[k] = 0.0
            if use_hidden_from_mouth and answer_rows.shape[0] > 0:             # only units with an answer
                n_rows = answer_rows.shape[0]
                for r in range(n_rows):
                    row_re[r] = sum_re[answer_rows[r]]
                    row_im[r] = sum_im[answer_rows[r]]
                for j in range(n_mouth):
                    mr = state[b, n_sensory + j].real
                    mi = state[b, n_sensory + j].imag
                    for r in range(n_rows):
                        cr = hidden_from_mouth_t[0, j, r]
                        ci = hidden_from_mouth_t[1, j, r]
                        row_re[r] += cr * mr - ci * mi
                        row_im[r] += cr * mi + ci * mr
                for r in range(n_rows):
                    sum_re[answer_rows[r]] = row_re[r]
                    sum_im[answer_rows[r]] = row_im[r]
            for k in range(n_hidden):
                acc = complex(sum_re[k], sum_im[k])
                m = k // per_register                                            # k's register (among the simulated)
                a = k - m * per_register                                         # k's position inside it
                for q in range(per_register):
                    acc += within_register[m, a, q] * state[b, first_hidden + m * per_register + q]
                if use_context:                                                  # the bells of the other rows
                    ctx = 0j
                    for q in range(n_bank):
                        if bank_reg[q] != m:
                            ctx += hidden_from_bank[k, q] * context_read[q] * (bank_state[b, q] - bank_mean[q])
                    acc += ctx
                push[first_hidden + k] += acc

            # ---- 3. the inhibition each hidden unit receives this step -------------------------------------------
            if field_is_frozen:
                # during the learning rule's measurement windows: held at the value given
                for k in range(n_hidden):
                    inhibition[k] = frozen_field[b, k]
            else:
                # lateral, lit-only: every lit register inhibits every other register
                total = 0.0
                for m in range(n_registers):
                    power = 0.0
                    for q in range(per_register):
                        z = state[b, first_hidden + m * per_register + q]
                        power += z.real * z.real + z.imag * z.imag
                    power = max(power - lit_threshold, 0.0)
                    power_above[m] = power
                    total += power
                for k in range(n_hidden):
                    # everyone's lit power except the unit's own register's
                    inhibition[k] = lateral_rate * (total - power_above[k // per_register])
            if feedforward:
                # feedforward: driven by how well each register's key matches the present sensory state. match_m is
                # the mean over m's units of |key row . sensory state| / (|key row| |sensory state|).
                sensory_size = 0.0
                for j in range(n_sensory):
                    z = state[b, j]
                    sensory_size += z.real * z.real + z.imag * z.imag
                sensory_size = math.sqrt(sensory_size)
                total_match = 0.0
                for m in range(n_registers):
                    match = 0.0
                    for q in range(per_register):
                        k = m * per_register + q
                        current = complex(key_re[k], key_im[k])
                        match += abs(current) / (key_row_norms[k] * sensory_size + 1e-12)
                    match = match / per_register - feedforward_floor
                    if match > 0.0:
                        total_match += match
                for k in range(n_hidden):
                    inhibition[k] += feedforward_gain * total_match

            # ---- 4. the step itself (inhibition applied exactly, as a shrinking factor) ---------------------------
            for i in range(first_hidden):
                state[b, i] = state[b, i] + dt * push[i]
            last_inhibition = math.nan
            shrink = 1.0
            for k in range(n_hidden):
                if not (inhibition[k] == last_inhibition):                       # a register's units share it
                    last_inhibition = inhibition[k]
                    shrink = math.exp(-dt * last_inhibition)
                if drift_rate:
                    # THE RATE STEP: the own drift as a growth or decay factor (never below zero, so no overshoot);
                    # the rest of the push (couplings and drive) as before. push was built from this same state.
                    z = state[b, first_hidden + k]
                    a2 = z.real * z.real + z.imag * z.imag
                    i = first_hidden + k
                    g = excitability[b, i] + cubic[i] * a2 - quintic[i] * a2 * a2
                    state[b, i] = (z * math.exp(dt * g) + dt * (push[i] - g * z)) * shrink
                else:
                    state[b, first_hidden + k] = (state[b, first_hidden + k] + dt * push[first_hidden + k]) * shrink

            # ---- 5. thermal noise, then the safety rail ------------------------------------------------------------
            for i in range(n_units):
                z = state[b, i] + noise_size * (noise[t, 0, b, i] + 1j * noise[t, 1, b, i])
                if not (z.real * z.real + z.imag * z.imag <= rail_safe):
                    a = abs(z)
                    if a > amp_max:
                        z = z * (amp_max / max(a, 1e-300))
                state[b, i] = z

            # ---- 6. the Hebbian trace (only with plasticity on): lit units' keys follow what they hear -------------
            if plasticity > 0.0:
                for k in range(n_hidden):
                    m = k // per_register
                    power = 0.0
                    for q in range(per_register):
                        z = state[b, first_hidden + m * per_register + q]
                        power += z.real * z.real + z.imag * z.imag
                    if power <= lit_threshold:
                        continue                                                 # register not lit: learns nothing
                    zk = state[b, first_hidden + k]
                    row = 0.0
                    for j in range(n_sensory):
                        c = hidden_from_sensory[k, j]
                        row += c.real * c.real + c.imag * c.imag
                    to_trace = key_weight[k] / max(math.sqrt(row), 1e-300)       # key (direction) -> trace
                    size = 0.0
                    for j in range(n_sensory):
                        v = hidden_from_sensory[k, j] * to_trace + dt * plasticity * zk * state[b, j].conjugate()
                        trace[j] = v
                        size += v.real * v.real + v.imag * v.imag
                    size = math.sqrt(size)
                    key_weight[k] = size
                    to_key = key_length / max(size, 1e-300)                      # trace -> key (direction)
                    for j in range(n_sensory):
                        c = trace[j] * to_key
                        hidden_from_sensory[k, j] = c
                        mirror = c.conjugate() * feedback_scale
                        sensory_from_hidden[j, k] = mirror
                        if need_key_sums:                                        # keep the transposed copies equal
                            hidden_from_sensory_t[0, j, k] = c.real
                            hidden_from_sensory_t[1, j, k] = c.imag
                        if use_sensory_from_hidden:
                            sensory_from_hidden_t[0, k, j] = mirror.real
                            sensory_from_hidden_t[1, k, j] = mirror.imag
                    if key_row_norms.shape[0] == n_hidden:
                        key_row_norms[k] = key_length
                    if use_context and context_plastic:                          # its context columns (11.97)
                        row = 0.0
                        for q in range(n_bank):
                            c = hidden_from_bank[k, q]
                            row += c.real * c.real + c.imag * c.imag
                        to_trace = context_trace[k] / math.sqrt(row) if row > 0.0 else 0.0
                        size = 0.0
                        for q in range(n_bank):
                            if bank_reg[q] == m:
                                ctx_trace[q] = 0j                                # never its own row
                                continue
                            v = (hidden_from_bank[k, q] * to_trace
                                 + dt * plasticity * zk * (context_read[q] * (bank_state[b, q] - bank_mean[q])).conjugate())
                            ctx_trace[q] = v
                            size += v.real * v.real + v.imag * v.imag
                        size = math.sqrt(size)
                        context_trace[k] = size
                        to_key = context_length / max(size, 1e-300)
                        for q in range(n_bank):
                            hidden_from_bank[k, q] = ctx_trace[q] * to_key
                    tuned[k] = True
        if record_every > 0 and (steps_before + t + 1) % record_every == 0:
            records[n_recorded, :, :] = state[:, :]
            n_recorded += 1
    return n_recorded

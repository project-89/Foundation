"""Fixed-input prediction. No experimental side-chain tensors or quality labels."""
import numpy as np
from scipy.special import i0, i1

from centered_contact import alignments, lp100, minimize, ref, require
from contact_panel import digest
from pocket_backbone import fit, rebuild
from pocket_contacts import FAMILIES, Pocket
from pocket_geometry import drift, tetra_frames, variants
from rotor_panel import read_backbone
from rotor_tail import CAP, equilibrium, margin
from side_rotor import STARTS, STEPS, TOL, frames

ARMS = ("repulsion", "living", "signed")


def background(aa, x):
    xyz, edges, c, base = alignments(aa, x)
    geom = ref.eval_state_py(lp100.lib, aa, ref.default_params(), *x, 0, 0.)
    require(abs(base-geom["E_tot"]) < 1e-9, "kernel background")
    hp = edges["kind"] == 1
    salt = edges["kind"] == 2
    costs = edges["scale"]*minimize(c)
    old = float(base+costs[~hp].sum())
    # Retire both of the old charge terms only in the signed arm.
    signed = float(old-costs[salt].sum()-geom["E_elec_rep"])
    return xyz, dict(repulsion=old, living=old, signed=signed), geom


def relax(t, arm, start, common):
    """Matched cut, then a separate stability sensitivity check with the same grid."""
    fixed = arm == "repulsion"
    x = np.full(t.n, start)
    k = np.where(t.scale > 0, 0. if fixed else t.high, 0.)
    clash, c = t.values(x)

    def channels():
        return t.scale*(k*k/6-c*np.log(i0(k)))

    def record(limit):
        cost = channels()-t.offset[limit]
        energy = float(cost.sum())
        result = dict(phase=x[t.active].tolist(), clash=clash, interaction=energy,
                      score=common+clash+energy)
        if arm == "signed":
            result["components"] = {name: float(cost[t.kind == i].sum())
                                    for i, name in enumerate(FAMILIES) if i}
        return result

    moves, trace = [], [clash+float(channels().sum())]
    gap, settled = None, False
    for n in range(1, CAP+1):
        moves.append(t.turn(x, k, t.active if n % 2 else t.active[::-1]))
        clash, c = t.values(x)
        mid = clash+float(channels().sum())
        if not fixed:
            delta = c*i1(k)/i0(k)-k/3
            k = k+delta
            require(np.all((k[t.scale > 0] > 0) & (k[t.scale > 0] <= 3)), "coupling interval")
        after = clash+float(channels().sum())
        trace.extend((mid, after))
        if not fixed:
            require(after+(5/6)*(t.scale*delta**2).sum() <= mid+1e-8, "CLR descent")
        if n < STEPS:
            continue
        if n == STEPS:
            cut = record(False)
        if fixed:
            if moves[-1] == 0:
                settled = True
                break
            continue
        if n == STEPS or moves[-1] == 0 or n == CAP:
            target = equilibrium(c, t.scale)
            gap = margin(t, x, k, target)
            if gap >= -TOL/2:
                require(t.turn(x.copy(), target, t.active) == 0, "turn at limiting strengths")
                k = target
                settled = True
                trace.append(clash+float(channels().sum()))
                break
    require(max(np.diff(trace)) < 1e-8, "energy increase")
    return dict(start=start, moves=moves, trace=trace, sweeps=n, settled=settled, margin=gap,
                cut=cut, end=record(settled))


def state(aa, bb, *, tetra=False, center=None, costs=None, geom=None, all_arms=False):
    frame = tetra_frames(bb) if tetra else frames(bb)
    base = Pocket(aa, bb, lp100.k_hi, center=center, frame=frame)
    bg = dict.fromkeys(ARMS, 0.)
    out = dict(background=bg)
    if costs is not None:
        # Original LP099 steric subtotal at the collapsed bead positions.
        from side_rotor import BEAD, Tables
        bead = Tables(aa, bb, center, lp100.k_hi).values(np.full(base.n, BEAD))[0]
        bg.update({m: v-bead for m, v in costs.items()})
        out.update(steric_base=geom["E_steric"]-bead, strain=geom["E_omega"]+geom["E_rama"],
                   amide=geom["E_omega"])
    if tetra:
        idx = base.ids[base.active]
        out["basis"] = (frame[idx] @ frames(bb)[idx].transpose(0, 2, 1)).tolist()
    for arm in ARMS if all_arms else ("repulsion", "living"):
        t = base if arm != "signed" else Pocket(aa, bb, lp100.k_hi, center=center,
                                                frame=frame, signed=True)
        out[arm] = [relax(t, arm, start, bg[arm]) for start in STARTS]
    return out


def observed(pid):
    aa, _, bb, x = read_backbone(pid)
    xyz, costs, geom = background(aa, x)
    out = {}
    for key, fragment, tetra in variants(bb):
        options = {}
        if key == "LAO":
            err = np.max(abs(fit(fragment, xyz[:, :4])-xyz[:, :4]))
            require(err < 1e-8, "LP099 reconstruction parity")
            # Use the exact archived conventions for the rank probe.
            fragment = xyz[:, :4]
            options.update(center=xyz[:, 5], costs=costs, geom=geom)
        s = state(aa, fragment, tetra=tetra, all_arms=key in ("M", "LAO"), **options)
        s["drift"] = drift(aa, bb, fragment, tetra)
        out[key] = s
    return out


def candidate(item):
    aa, x = item
    xyz, costs, geom = background(aa, x)
    bb = xyz[:, :4]
    # The endpoint contains no measured stretches, bends or O offsets.
    same = rebuild(bb, lengths=True, angles=True, oxygen=True, terminal_psi=x[1, -1])
    require(np.max(abs(same-bb)) < 1e-8, "endpoint is not already ideal")
    trans = rebuild(bb, trans=True)
    states = dict(M=state(aa, bb, center=xyz[:, 5], costs=costs, geom=geom, all_arms=True),
                  T=state(aa, trans), B=state(aa, bb, tetra=True))
    for key, fragment in (("T", trans), ("B", bb)):
        states[key]["drift"] = drift(aa, bb, fragment, key == "B")
    return dict(torsion_sha256=digest(x.tobytes()), variants=states)

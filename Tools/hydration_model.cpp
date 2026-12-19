// Split first-shell backbone occlusion ([4.0, 7.0], K=6) + forward-hemisphere
// side-chain occlusion ([5.5, 10.5], K=1.5), group-specific amplitude controls,
// and consistent living-state hydrophobic saturation cap (Rung 31 Phase 5).
// Includes directional_model.cpp unchanged so all prior studies and parity checks
// remain intact. No native coordinates, contacts, labels, or neural models.
#include "directional_model.cpp"
#include <algorithm>
#include <cmath>
#include <cstring>
#include <limits>
#include <memory>
#include <stdexcept>
#include <utility>
#include <vector>

namespace hydmodel {

using elastic::Vec;
using tips::Cell;
using tips::Match;
using tips::Move;

constexpr int N_SWEEPS = 64;
constexpr int MID_SWEEP = 31;  // 0-indexed sweep 31 = end of sweep 32 (4-move checkpoint)

constexpr double K_ISO = 6.0;
constexpr double K_FWD = 1.5;   // 6 * E_{S^2}[rising(cos t, 0, 1)] = 6 * (1/4)
constexpr double K_FS40 = 6.0;  // Octahedral reference scale on [4.0, 7.0]
constexpr double K_FS35 = 6.0;  // Neutral-only sensitivity on [3.5, 6.5]

enum BbShellMode {
    BB_ISO = 0,
    BB_FWD = 1,
    BB_FS40 = 2
};

enum ScShellMode {
    SC_ISO = 0,
    SC_FWD = 1
};

enum CapMode {
    CAP_EQ = 0,
    CAP_LIVE = 1
};

struct NpStateMeta {
    int link_pos;      // index into model.links
    int edge_idx;      // link.index in model.c / model.w
    int res_a;
    int res_b;
    int phase_idx;     // -1 for phase-invariant (no TIP), else 0, 1, 2
    double full_weight;// full physical w_e in each active phase
    double avg_weight; // w_e if phase_idx == -1, else w_e / 3.0 (sum across all states = phase avg)
};

struct CapLiveEval {
    double energy = 0.;   // 1/3 sum_p [sum_e w_e V_e + sum_i excess_i(z_{i,p})]
    double cap_avg = 0.;  // 1/3 sum_p sum_i excess_i(z_{i,p})
    double pair_avg = 0.; // 1/3 sum_p sum_e w_e V_e
};

struct ShellState {
    bool degenerate = false;
    Vec b_iso, b_fwd, b_fs40, b_fs35, b_rev;
    Vec s_iso, s_fs40, s_fwd;
    Vec c_hb, c_np;
    double burial = 0., shielded = 0., np_cap_avg = 0., np_pair_eq = 0., hb_eq = 0.;
};

class ShellCalc {
    Vec zeros;
    water::Solver model;
    std::vector<exchange::Group> sites;
    std::vector<int> hb_donor, hb_acceptor;
    std::vector<NpStateMeta> np_meta;
    std::vector<int> np_link_pos;
    std::vector<int> np_state_for_link_phase; // size np_link_pos.size() * 3
    Vec h_cap; // 1.60 * model.hydro[i]

    struct Sums {
        bool degenerate = false;
        double s_iso = 0., s_fwd = 0., s_fs40 = 0., s_fs35 = 0., s_rev = 0.;
    };

    Sums site_sums(exchange::Group site) const {
        Sums out;
        const V point = model.x[site.i][site.slot];
        const V ray = point - model.x[site.i][site.anchor];
        const double rn = norm(ray);
        if (!(rn > 1.e-12 && std::isfinite(rn))) {
            out.degenerate = true;
            return out;
        }
        const V u = ray / rn;
        for (int j = 0; j < model.n; ++j) if (std::abs(j - site.i) >= 3) {
            const V dv = model.x[j][CA] - point;
            const double r2 = dot(dv, dv);
            if (r2 >= 10.5 * 10.5) continue;
            if (!(r2 > 1.e-24 && std::isfinite(r2))) {
                out.degenerate = true;
                return out;
            }
            const double d = std::sqrt(r2);
            const double w = exchange::fall(d, 5.5, 10.5).value;
            const double cos_t = std::clamp(dot(dv, u) / d, -1.0, 1.0);
            out.s_iso += w;
            if (cos_t > 0.0) out.s_fwd += w * exchange::rise(cos_t, 0.0, 1.0).value;
            if (cos_t < 0.0) out.s_rev += w * exchange::rise(-cos_t, 0.0, 1.0).value;
            if (d < 7.0) out.s_fs40 += exchange::fall(d, 4.0, 7.0).value;
            if (d < 6.5) out.s_fs35 += exchange::fall(d, 3.5, 6.5).value;
        }
        return out;
    }

public:
    ShellCalc(int n, const int* aa, const double* data)
        : zeros(3 * n), model(n, aa, data, zeros.data(), zeros.data(), 2,
                              elastic::optimal_k(.88), 1, true),
          sites(exchange::groups(model, true)), h_cap(n) {
        for (int i = 0; i < n; ++i) h_cap[i] = 1.60 * model.hydro[i];
        for (int i = 1; i < n; ++i) {
            if (aa[i] == 12) continue;
            for (int j = 0; j < n; ++j) {
                if (std::abs(i - j) < 3) continue;
                hb_donor.push_back(i);
                hb_acceptor.push_back(j);
            }
        }
        if (int(hb_donor.size()) != model.envt.nh)
            throw std::logic_error("hb edge table mismatch");

        for (int idx = 0; idx < int(model.links.size()); ++idx) {
            const auto& link = model.links[idx];
            if (link.kind != elastic::NONPOLAR) continue;
            np_link_pos.push_back(idx);
            const bool has_tip = (link.a.slot == TIP || link.b.slot == TIP);
            const double we = model.w[link.index];
            if (!has_tip) {
                const int sid = int(np_meta.size());
                np_meta.push_back({idx, link.index, link.a.i, link.b.i, -1, we, we});
                np_state_for_link_phase.push_back(sid);
                np_state_for_link_phase.push_back(sid);
                np_state_for_link_phase.push_back(sid);
            } else {
                for (int p = 0; p < 3; ++p) {
                    const int sid = int(np_meta.size());
                    np_meta.push_back({idx, link.index, link.a.i, link.b.i, p, we, we / 3.0});
                    np_state_for_link_phase.push_back(sid);
                }
            }
        }
    }

    int nh() const { return model.envt.nh; }
    int n_np() const { return int(np_meta.size()); }
    const std::vector<int>& hb_donors() const { return hb_donor; }
    const std::vector<int>& hb_acceptors() const { return hb_acceptor; }
    const std::vector<NpStateMeta>& np_states() const { return np_meta; }
    const Vec& hydro_caps() const { return h_cap; }

    // Exact phase-by-phase living-state saturation cap evaluation:
    // reconstructs each phase p in {0, 1, 2} with full physical edge weights w_e,
    // replicates phase-invariant (CB-CB) links into all 3 phases, accumulates
    // g_{l,p} = max(0, -0.5 * w_e * V(K, c)) at both endpoints, applies nonlinear
    // excess_i(z) = z^2 / (h_i + z) independently per phase, and averages over 3 phases.
    CapLiveEval eval_np_cap_live(const Vec& k_np, const Vec& log_np, const Vec& c_np) const {
        const int n = model.n;
        const int m = int(np_meta.size());
        Vec v(m);
        for (int s = 0; s < m; ++s) {
            const double z = k_np[s];
            v[s] = (z * z) / bbmodel::HB_R - (c_np[s] > 0.0 ? c_np[s] * log_np[s] : 0.0);
        }
        CapLiveEval out;
        Vec loads(n);
        for (int p = 0; p < 3; ++p) {
            std::fill(loads.begin(), loads.end(), 0.0);
            double pair_p = 0.0;
            for (int s = 0; s < m; ++s) {
                const int pi = np_meta[s].phase_idx;
                if (pi != -1 && pi != p) continue;
                const double ve = np_meta[s].full_weight * v[s];
                pair_p += ve;
                if (ve < 0.0) {
                    const double g = -0.5 * ve;
                    loads[np_meta[s].res_a] += g;
                    loads[np_meta[s].res_b] += g;
                }
            }
            double cap_p = 0.0;
            for (int i = 0; i < n; ++i) {
                const double z = loads[i];
                if (z > 0.0) {
                    if (!(h_cap[i] > 0.0)) throw std::logic_error("nonpositive hydro cap on active residue");
                    cap_p += (z * z) / (h_cap[i] + z);
                }
            }
            out.pair_avg += pair_p / 3.0;
            out.cap_avg += cap_p / 3.0;
            out.energy += (pair_p + cap_p) / 3.0;
        }
        return out;
    }

    ShellState operator()(const Chain& x) {
        if (int(x.size()) != model.n) throw std::invalid_argument("shell length");
        model.x = x;
        for (int i = 0; i < model.n; ++i) {
            Row& p = model.x[i];
            const V ray = elastic_chain::beta_ray(p, i == 0);
            p[SC] = p[CA] + ray * model.lengths[i];
            p[CB] = p[CA] + (i == 0 ? unit(ray) : ray) * 1.53;
        }
        model.environment();
        const int nh_count = model.envt.nh;
        const int np_count = int(np_meta.size());
        ShellState result;
        result.b_iso.assign(3 * model.n, -1.);
        result.b_fwd.assign(3 * model.n, -1.);
        result.b_fs40.assign(3 * model.n, -1.);
        result.b_fs35.assign(3 * model.n, -1.);
        result.b_rev.assign(3 * model.n, -1.);
        result.s_iso.assign(3 * model.n, -1.);
        result.s_fs40.assign(3 * model.n, -1.);
        result.s_fwd.assign(3 * model.n, -1.);
        result.c_hb.resize(nh_count);
        for (int e = 0; e < nh_count; ++e) result.c_hb[e] = std::max(0.0, model.c[e]);
        result.c_np.assign(np_count, 0.);
        result.burial = model.envt.burial;

        double hb_eq = 0.;
        for (int e = 0; e < nh_count; ++e) {
            const double ce = result.c_hb[e];
            if (bbmodel::HB_R * ce > 4.0) hb_eq += bbmodel::HB_WEIGHT * cap::minimum(ce, bbmodel::HB_R);
        }
        result.hb_eq = hb_eq;

        const int phases[3] = {2, 6, 10};
        for (int p_idx = 0; p_idx < 3; ++p_idx) {
            const int phase = phases[p_idx];
            for (int i = 0; i < model.n; ++i)
                model.x[i][TIP] = tip_at(model.x[i], model.reach[i], phase);
            for (auto site : sites) {
                const int g = 3 * site.i + (site.slot == HYD ? 0 : site.slot == OXY ? 1 : 2);
                if (site.slot != TIP) {
                    if (p_idx == 0) {
                        const Sums sm = site_sums(site);
                        if (sm.degenerate) { result.degenerate = true; return result; }
                        result.s_iso[g] = sm.s_iso;
                        result.s_fs40[g] = sm.s_fs40;
                        result.s_fwd[g] = sm.s_fwd;
                        result.b_iso[g] = sm.s_iso / (K_ISO + sm.s_iso);
                        result.b_fwd[g] = sm.s_fwd / (K_FWD + sm.s_fwd);
                        result.b_fs40[g] = sm.s_fs40 / (K_FS40 + sm.s_fs40);
                        result.b_fs35[g] = sm.s_fs35 / (K_FS35 + sm.s_fs35);
                        result.b_rev[g] = sm.s_rev / (K_FWD + sm.s_rev);
                    }
                } else {
                    if (p_idx == 0) {
                        result.s_iso[g] = result.s_fs40[g] = result.s_fwd[g] = 0.;
                        result.b_iso[g] = result.b_fwd[g] = result.b_fs40[g] = 0.;
                        result.b_fs35[g] = result.b_rev[g] = 0.;
                    }
                    const Sums sm = site_sums(site);
                    if (sm.degenerate) { result.degenerate = true; return result; }
                    result.s_iso[g] += sm.s_iso / 3.;
                    result.s_fs40[g] += sm.s_fs40 / 3.;
                    result.s_fwd[g] += sm.s_fwd / 3.;
                    result.b_iso[g] += (sm.s_iso / (K_ISO + sm.s_iso)) / 3.;
                    result.b_fwd[g] += (sm.s_fwd / (K_FWD + sm.s_fwd)) / 3.;
                    result.b_fs40[g] += (sm.s_fs40 / (K_FS40 + sm.s_fs40)) / 3.;
                    result.b_fs35[g] += (sm.s_fs35 / (K_FS35 + sm.s_fs35)) / 3.;
                    result.b_rev[g] += (sm.s_rev / (K_FWD + sm.s_rev)) / 3.;
                }
            }
            for (int lp = 0; lp < int(np_link_pos.size()); ++lp) {
                const auto& link = model.links[np_link_pos[lp]];
                const int e = link.index;
                const double cval = std::max(
                    0.0, elastic::alignment<false>(model.x, link, model.coop[e], model.slope[e]).c
                );
                model.c[e] = cval;
                const int sid = np_state_for_link_phase[3 * lp + p_idx];
                if (np_meta[sid].phase_idx == -1) {
                    if (p_idx == 0) result.c_np[sid] = cval;
                } else {
                    result.c_np[sid] = cval;
                }
            }
            model.measure(false);
            double pair = 0.;
            for (double z : model.loads) pair -= z;
            result.np_cap_avg += model.cap / 3.;
            result.shielded += (pair + model.cap) / 3.;
        }

        double np_pair_eq = 0.;
        for (int s = 0; s < np_count; ++s) {
            const double cs = result.c_np[s];
            if (bbmodel::HB_R * cs > 4.0)
                np_pair_eq += np_meta[s].avg_weight * cap::minimum(cs, bbmodel::HB_R);
        }
        result.np_pair_eq = np_pair_eq;
        if (std::abs((result.np_cap_avg + result.np_pair_eq) - result.shielded) > 1.e-10)
            throw std::logic_error("phase-resolved NP equilibrium identity mismatch");
        return result;
    }
};

inline Vec compose_burial(int bb_shell, int sc_shell, const ShellState& s) {
    const int n3 = int(s.b_iso.size());
    Vec out(n3, -1.);
    for (int g = 0; g < n3; ++g) {
        if (s.b_iso[g] < 0.) continue;
        if (g % 3 != 2) {
            out[g] = (bb_shell == BB_FS40) ? s.b_fs40[g]
                   : (bb_shell == BB_FWD)  ? s.b_fwd[g]
                                           : s.b_iso[g];
        } else {
            out[g] = (sc_shell == SC_FWD) ? s.b_fwd[g] : s.b_iso[g];
        }
    }
    return out;
}

inline double group_polar_scale(int g, double bb_scale, double sc_scale) {
    return (g % 3 == 2) ? sc_scale : bb_scale;
}

struct Trial {
    int n;
    const int* aa;
    const double *data, *spring;
    int rule, bb_shell, sc_shell, hb_mode, np_mode, cap_mode;
    double bb_scale, sc_scale;
    Vec angles, initial, burial;
    double ref;
    double background_change = 0.;
    std::unique_ptr<tips::Packing> p;

    // Backbone H-bond lattice (size nh)
    int nh = 0;
    Vec c_hb, k_hb, log_hb, c_hb_init;
    double hb_eq_init = 0., hb_eq_cur = 0.;
    double hb_quad = 0., hb_lin = 0., hb_eq_shift = 0., hb_lag = 0.;

    // Phase-resolved nonpolar hydrophobic lattice (size n_np)
    int n_np = 0;
    Vec w_np_avg, c_np, k_np, log_np, c_np_init;
    double np_cap_eq_cur = 0., np_pair_eq_cur = 0., np_shielded_cur = 0.;
    double np_quad = 0., np_lin = 0., np_cap_live_cur = 0., np_pair_lag = 0., np_lag = 0.;

    // Diagnostic counters
    int degenerate_proposals = 0;
    int hb_prop_zero_sup = 0;
    int np_prop_zero_sup = 0;

    Trial(int size, const int* ids, const double* params, const double* xyz,
          const double* b_init, const double* stiff, const double* torsions,
          int start, int gated,
          int bb_sh, int sc_sh, int h_mode, int n_mode, int c_mode,
          double bb_sc, double sc_sc)
        : n(size), aa(ids), data(params), spring(stiff), rule(gated),
          bb_shell(bb_sh), sc_shell(sc_sh), hb_mode(h_mode), np_mode(n_mode), cap_mode(c_mode),
          bb_scale(bb_sc), sc_scale(sc_sc),
          angles(torsions, torsions + 6 * n - 2), initial(angles),
          burial(b_init, b_init + 3 * n),
          ref(fit::internal(aa, spring, angles)),
          p(new tips::Packing(n, aa, data, xyz, burial.data(), nullptr, start, true, false)) {
        if (rule) fit::restrict_grid(*p, rule);
        p->omit_polar = false;
        const double k0 = cap::optimal_k(.88, 6.);
        std::fill(p->k.begin(), p->k.end(), k0);
    }

    double site_scale(int g) const {
        return group_polar_scale(g, bb_scale, sc_scale);
    }

    void bind_initial_lattices(const ShellState& s0, const ShellCalc& calc) {
        // HB lattice
        nh = int(s0.c_hb.size());
        c_hb = s0.c_hb;
        c_hb_init = s0.c_hb;
        hb_eq_init = s0.hb_eq;
        hb_eq_cur = s0.hb_eq;
        const double k0 = cap::optimal_k(.88, 6.);
        k_hb.assign(nh, k0);
        log_hb.assign(nh, 0.);
        if (hb_mode == bbmodel::HB_FIXED || hb_mode == bbmodel::HB_LIVE) {
            dirmodel::Trial::warm_init_r6(c_hb, k_hb);
        } else {
            for (int e = 0; e < nh; ++e)
                k_hb[e] = (bbmodel::HB_R * c_hb[e] > 4.0) ? cap::optimal_k(c_hb[e], bbmodel::HB_R) : 0.;
        }
        update_hb_coeff();

        // Phase-resolved NP lattice
        const auto& np_meta = calc.np_states();
        n_np = int(np_meta.size());
        w_np_avg.resize(n_np);
        for (int s = 0; s < n_np; ++s) w_np_avg[s] = np_meta[s].avg_weight;
        c_np = s0.c_np;
        c_np_init = s0.c_np;
        np_cap_eq_cur = s0.np_cap_avg;
        np_pair_eq_cur = s0.np_pair_eq;
        np_shielded_cur = s0.shielded;
        k_np.assign(n_np, k0);
        log_np.assign(n_np, 0.);
        if (np_mode == dirmodel::NP_FIXED || np_mode == dirmodel::NP_LIVE) {
            dirmodel::Trial::warm_init_r6(c_np, k_np);
        } else {
            for (int s = 0; s < n_np; ++s)
                k_np[s] = (bbmodel::HB_R * c_np[s] > 4.0) ? cap::optimal_k(c_np[s], bbmodel::HB_R) : 0.;
        }
        update_np_coeff();
        eval_lattice_terms(calc);
    }

    void update_hb_coeff() {
        double quad = 0., prev = -1., prev_log = 0.;
        for (int e = 0; e < nh; ++e) {
            const double z = k_hb[e];
            if (!(z >= 0. && z <= 3. && std::isfinite(z)))
                throw std::domain_error("hb K bounds");
            if (z != prev) { prev_log = cap::bessel(z).log_i0; prev = z; }
            log_hb[e] = prev_log;
            quad += z * z;
        }
        hb_quad = bbmodel::HB_WEIGHT * (quad / bbmodel::HB_R);
    }

    void update_np_coeff() {
        double quad = 0., prev = -1., prev_log = 0.;
        for (int s = 0; s < n_np; ++s) {
            const double z = k_np[s];
            if (!(z >= 0. && z <= 3. && std::isfinite(z)))
                throw std::domain_error("np K bounds");
            if (z != prev) { prev_log = cap::bessel(z).log_i0; prev = z; }
            log_np[s] = prev_log;
            quad += w_np_avg[s] * (z * z / bbmodel::HB_R);
        }
        np_quad = quad;
    }

    void step_hb_living() {
        dirmodel::Trial::step_live_r6(c_hb, k_hb);
        update_hb_coeff();
    }

    void step_np_living() {
        dirmodel::Trial::step_live_r6(c_np, k_np);
        update_np_coeff();
    }

    void eval_lattice_terms(const ShellCalc& calc) {
        // HB terms
        if (hb_mode == bbmodel::HB_HELD) {
            hb_lin = hb_eq_shift = hb_lag = 0.;
        } else if (hb_mode == bbmodel::HB_EQ) {
            hb_lin = 0.;
            hb_eq_shift = hb_eq_cur - hb_eq_init;
            hb_lag = 0.;
        } else {
            double lin = 0.;
            for (int e = 0; e < nh; ++e)
                if (c_hb[e] > 0.) lin -= bbmodel::HB_WEIGHT * c_hb[e] * log_hb[e];
            hb_lin = lin;
            hb_eq_shift = hb_eq_cur - hb_eq_init;
            hb_lag = (hb_quad + hb_lin) - hb_eq_cur;
            if (hb_lag < -1.e-8) throw std::domain_error("negative hb lag");
        }

        // NP terms
        if (np_mode == dirmodel::NP_EQ) {
            np_lin = np_pair_lag = np_lag = 0.;
            np_cap_live_cur = np_cap_eq_cur;
        } else {
            double lin = 0.;
            for (int s = 0; s < n_np; ++s)
                if (c_np[s] > 0.) lin -= w_np_avg[s] * c_np[s] * log_np[s];
            np_lin = lin;
            np_pair_lag = (np_quad + np_lin) - np_pair_eq_cur;
            if (np_pair_lag < -1.e-8) throw std::domain_error("negative np pair lag");
            if (cap_mode == CAP_EQ) {
                np_cap_live_cur = np_cap_eq_cur;
                np_lag = np_pair_lag;
            } else {
                const CapLiveEval ev = calc.eval_np_cap_live(k_np, log_np, c_np);
                if (std::abs(ev.pair_avg - (np_quad + np_lin)) > 1.e-9)
                    throw std::logic_error("cap_live pair sum mismatch");
                np_cap_live_cur = ev.cap_avg;
                np_lag = ev.energy - np_shielded_cur;
                if (np_lag < -1.e-8) throw std::domain_error("negative np cap_live lag");
                if (np_lag > np_pair_lag + 1.e-8)
                    throw std::domain_error("np cap_live lag exceeds pair lag");
            }
        }
    }

    double change() const { return fit::internal(aa, spring, angles) - ref; }

    double full_packing() {
        auto& pk = *p;
        std::fill(pk.remaining.begin(), pk.remaining.end(), 1.);
        pk.bonds = pk.pairing();
        pk.clash = pk.bonds.correction;
        for (const auto& e : pk.edges) {
            const auto& c = e.get(pk.state);
            c.apply(pk.remaining);
            pk.clash += c.clash;
        }
        pk.polar = pk.lag = 0.;
        for (int g : pk.active) {
            const double c = std::min(burial[g], 1. - pk.remaining[g]);
            pk.polar += cap::WEIGHT * site_scale(g) * (burial[g] - c);
        }
        return pk.clash + pk.bonds.bonus + pk.polar;
    }

    double energy(const ShellCalc& calc) {
        eval_lattice_terms(calc);
        return full_packing() + change() + background_change + hb_eq_shift + hb_lag + np_lag;
    }

    // Rotamer coordinate sweep with group-specific polar scales applied consistently.
    void turn(const Move& m, int sweep) {
        auto& pk = *p;
        std::fill(pk.rest.begin(), pk.rest.end(), 1.);
        for (int e : m.other) pk.edges[e].get(pk.state).apply(pk.rest);
        auto local = [&] {
            for (int g : m.groups) pk.remaining[g] = pk.rest[g];
            double cost = 0.;
            for (int e : m.incident) {
                const Cell& c = pk.edges[e].get(pk.state);
                c.apply(pk.remaining);
                cost += c.clash;
            }
            if (aa[m.i] == 1 && !pk.candidates.empty()) {
                Match result = pk.pairing();
                cost += result.correction + result.bonus;
            }
            for (int g : m.groups) {
                const double c = std::min(burial[g], 1. - pk.remaining[g]);
                cost -= cap::WEIGHT * site_scale(g) * c;
            }
            return cost;
        };
        const int i = m.i, j = m.j;
        int left = pk.state[i], right = j < 0 ? -1 : pk.state[j];
        double best = local();
        const int limit = j < 0 ? pk.counts[i] : std::min(12, pk.counts[i] * pk.counts[j]);
        for (int s = 0; s < limit; ++s) {
            pk.state[i] = s % pk.counts[i];
            if (j >= 0) pk.state[j] = (s / pk.counts[i] + pk.state[i] + sweep) % pk.counts[j];
            const double value = local();
            if (value < best - 1.e-11) {
                best = value;
                left = pk.state[i];
                if (j >= 0) right = pk.state[j];
            }
        }
        pk.state[i] = left;
        if (j >= 0) pk.state[j] = right;
    }

    Chain contact_gradient(bool clash_only = false) const {
        const auto& pk = *p;
        auto poses = fit::current(pk, pk.frames);
        Vec adj(3 * n);
        if (!clash_only) {
            for (int g : pk.active) {
                const double e = 1. - pk.remaining[g];
                if (e < burial[g]) adj[g] = -cap::WEIGHT * site_scale(g) * pk.remaining[g];
            }
        }
        std::vector<std::vector<fit::Adj>> neighbors(n);
        for (const auto& edge : pk.edges) {
            const auto& c = edge.get(pk.state);
            if (c.clash == 0. && (clash_only || c.contacts.empty())) continue;
            fit::Adj w{edge.i, edge.j, {}};
            if (!clash_only) {
                for (auto h : c.contacts) if (h.free > 1.e-12)
                    w.weights[h.g % 3][h.h % 3] = (adj[h.g] + adj[h.h]) / h.free;
            }
            neighbors[w.i].push_back(w);
            neighbors[w.j].push_back(w);
        }
        Chain result(n);
        constexpr double eps = 1.e-5;
        for (int i = 0; i < n; ++i) {
            auto local = [&](int k_atom, V v) {
                Row row = pk.frames[i];
                row[k_atom] += v;
                auto r_pose = fit::pose(row, i, aa[i], pk.state[i]);
                double cost = 0.;
                for (const auto& w : neighbors[i]) {
                    auto d = w.i == i ? fit::pair(r_pose, poses[w.j], rule)
                                      : fit::pair(poses[w.i], r_pose, rule);
                    cost += d.clash;
                    if (!clash_only) {
                        for (int u = 0; u < 3; ++u) for (int v2 = 0; v2 < 3; ++v2)
                            cost += w.weights[u][v2] * d.h[u][v2];
                    }
                }
                return cost;
            };
            for (int k_atom = 0; k_atom <= HYD; ++k_atom) {
                auto diff = [&](V v) { return (local(k_atom, v) - local(k_atom, -v)) / (2. * eps); };
                result[i][k_atom] = {diff({eps, 0., 0.}), diff({0., eps, 0.}), diff({0., 0., eps})};
            }
        }
        return result;
    }

    // Group-specific credit gradient for BB vs SC directional derivative diagnostics.
    Chain credit_gradient_group(bool side_chain_only) const {
        const auto& pk = *p;
        auto poses = fit::current(pk, pk.frames);
        Vec adj(3 * n);
        for (int g : pk.active) {
            const bool is_sc = (g % 3 == 2);
            if (is_sc != side_chain_only) continue;
            const double e = 1. - pk.remaining[g];
            if (e < burial[g]) adj[g] = -cap::WEIGHT * site_scale(g) * pk.remaining[g];
        }
        std::vector<std::vector<fit::Adj>> neighbors(n);
        for (const auto& edge : pk.edges) {
            const auto& c = edge.get(pk.state);
            if (c.contacts.empty()) continue;
            fit::Adj w{edge.i, edge.j, {}};
            bool any = false;
            for (auto h : c.contacts) if (h.free > 1.e-12) {
                const double wt = (adj[h.g] + adj[h.h]) / h.free;
                if (wt != 0.) { w.weights[h.g % 3][h.h % 3] = wt; any = true; }
            }
            if (any) {
                neighbors[w.i].push_back(w);
                neighbors[w.j].push_back(w);
            }
        }
        Chain result(n);
        constexpr double eps = 1.e-5;
        for (int i = 0; i < n; ++i) {
            if (neighbors[i].empty()) continue;
            auto local = [&](int k_atom, V v) {
                Row row = pk.frames[i];
                row[k_atom] += v;
                auto r_pose = fit::pose(row, i, aa[i], pk.state[i]);
                double cost = 0.;
                for (const auto& w : neighbors[i]) {
                    auto d = w.i == i ? fit::pair(r_pose, poses[w.j], rule)
                                      : fit::pair(poses[w.i], r_pose, rule);
                    for (int u = 0; u < 3; ++u) for (int v2 = 0; v2 < 3; ++v2)
                        cost += w.weights[u][v2] * d.h[u][v2];
                }
                return cost;
            };
            for (int k_atom = 0; k_atom <= HYD; ++k_atom) {
                auto diff = [&](V v) { return (local(k_atom, v) - local(k_atom, -v)) / (2. * eps); };
                result[i][k_atom] = {diff({eps, 0., 0.}), diff({0., eps, 0.}), diff({0., 0., eps})};
            }
        }
        return result;
    }

    double evaluate_at(const Chain& x, const Vec& b_use, int* bi_cross_out = nullptr,
                       const Vec* b_ref = nullptr, const Vec* i_ref = nullptr) const {
        const auto& pk = *p;
        auto a = fit::current(pk, x);
        Vec free_frac(3 * n, 1.);
        double cost = 0.;
        for (int i = 0; i < n; ++i) for (int j = i + 1; j < n; ++j) {
            auto d = fit::pair(a[i], a[j], rule);
            cost += d.clash;
            for (int u = 0; u < 3; ++u) for (int v = 0; v < 3; ++v) if (d.h[u][v] > 0.) {
                free_frac[3 * i + u] *= 1. - d.h[u][v];
                free_frac[3 * j + v] *= 1. - d.h[u][v];
            }
        }
        if (bi_cross_out && b_ref && i_ref) {
            int cnt = 0;
            for (int g : pk.active) {
                const double s1 = b_use[g] - (1. - free_frac[g]);
                const double s0 = (*b_ref)[g] - (*i_ref)[g];
                if ((s1 > 0. && s0 <= 0.) || (s1 <= 0. && s0 > 0.)) ++cnt;
            }
            *bi_cross_out += cnt;
        }
        for (int g : pk.active) {
            const double c = std::min(b_use[g], 1. - free_frac[g]);
            cost += cap::WEIGHT * site_scale(g) * (b_use[g] - c);
        }
        return cost;
    }

    void install(const Chain& x, const Vec& next_angles, const ShellState& s, double bg_shift) {
        burial = compose_burial(bb_shell, sc_shell, s);
        c_hb = s.c_hb;
        hb_eq_cur = s.hb_eq;
        if (hb_mode == bbmodel::HB_EQ || hb_mode == bbmodel::HB_HELD) {
            for (int e = 0; e < nh; ++e)
                k_hb[e] = (bbmodel::HB_R * c_hb[e] > 4.0) ? cap::optimal_k(c_hb[e], bbmodel::HB_R) : 0.;
            update_hb_coeff();
        }
        c_np = s.c_np;
        np_cap_eq_cur = s.np_cap_avg;
        np_pair_eq_cur = s.np_pair_eq;
        np_shielded_cur = s.shielded;
        if (np_mode == dirmodel::NP_EQ) {
            for (int u = 0; u < n_np; ++u)
                k_np[u] = (bbmodel::HB_R * c_np[u] > 4.0) ? cap::optimal_k(c_np[u], bbmodel::HB_R) : 0.;
            update_np_coeff();
        }
        background_change = bg_shift;
        Vec xyz;
        xyz.reserve(24 * n);
        for (const auto& r : x) for (auto v : r) xyz.insert(xyz.end(), {v.x, v.y, v.z});
        auto other = std::make_unique<tips::Packing>(n, aa, data, xyz.data(), burial.data(),
                                                     nullptr, 0, true, false);
        if (rule) fit::restrict_grid(*other, rule);
        other->omit_polar = false;
        other->k = p->k;
        other->state = p->state;
        p = std::move(other);
        angles = next_angles;
    }

    std::vector<crank::Hinge> windows(int mode) const {
        if (mode != 3) return crank::hinges(aa, n, mode);
        std::vector<crank::Hinge> out;
        for (int i = 1; i < n - 1; ++i) {
            if (aa[i] != 12) out.push_back({i, -1});
            out.push_back({i, -2});
        }
        return out;
    }

    restore::Proposal propose_hinge(crank::Hinge h, double theta) const {
        const Chain& x = p->frames;
        if (h.j > 0) {
            Chain y = crank::rotate(x, h, theta);
            Vec updated = crank::update(x, y, angles, h);
            return {std::move(y), std::move(updated)};
        }
        const int k = 3 * n - 2 + (h.j == -1 ? 0 : n) + h.i;
        Vec delta(angles.size()), updated = angles;
        delta[k] = theta;
        updated[k] += theta;
        return {fit::moved(x, delta), std::move(updated)};
    }
};

struct FreshWater {
    ShellCalc calc;
    ShellState initial, proposed;

    explicit FreshWater(const Trial& t) : calc(t.n, t.aa, t.data), initial(calc(t.p->frames)) {
        if (initial.degenerate) throw std::domain_error("degenerate initial geometry");
        const Vec b_init = compose_burial(t.bb_shell, t.sc_shell, initial);
        for (int j = 0; j < 3 * t.n; ++j) {
            if (std::abs(b_init[j] - t.burial[j]) > 1.e-8)
                throw std::domain_error("initial shell b mismatch");
        }
    }

    double shift(const ShellState& s) const {
        return (s.burial - initial.burial) + (s.shielded - initial.shielded);
    }

    // Identical NP energy evaluator used in partial, evaluate, and installed energy.
    double np_energy_at(const Trial& t, const ShellState& s) const {
        if (t.np_mode == dirmodel::NP_EQ) return s.shielded - initial.shielded;
        if (t.cap_mode == CAP_LIVE) {
            return calc.eval_np_cap_live(t.k_np, t.log_np, s.c_np).energy - initial.shielded;
        }
        double lin_np = 0.;
        for (int u = 0; u < t.n_np; ++u)
            if (s.c_np[u] > 0.) lin_np -= t.w_np_avg[u] * s.c_np[u] * t.log_np[u];
        return (s.np_cap_avg + t.np_quad + lin_np) - initial.shielded;
    }

    double hb_energy_at(const Trial& t, const ShellState& s) const {
        if (t.hb_mode == bbmodel::HB_HELD) return 0.;
        if (t.hb_mode == bbmodel::HB_EQ) return s.hb_eq - initial.hb_eq;
        double lin_hb = 0.;
        for (int e = 0; e < t.nh; ++e)
            if (s.c_hb[e] > 0.) lin_hb -= bbmodel::HB_WEIGHT * s.c_hb[e] * t.log_hb[e];
        return (t.hb_quad + lin_hb) - initial.hb_eq;
    }

    // Exact shell + HB + NP partial at fixed I, K_hb, K_np (uses identical np_energy_at!).
    bool partial(const Trial& t, const Chain& x, double& out_val, ShellState* s_out = nullptr) {
        const ShellState s = calc(x);
        if (s.degenerate) return false;
        double value = (s.burial - initial.burial) + np_energy_at(t, s) + hb_energy_at(t, s);
        const auto& pk = *t.p;
        const Vec b_use = compose_burial(t.bb_shell, t.sc_shell, s);
        for (int g : pk.active) {
            const double c = std::min(b_use[g], 1. - pk.remaining[g]);
            value += cap::WEIGHT * t.site_scale(g) * (b_use[g] - c);
        }
        out_val = value;
        if (s_out) *s_out = s;
        return true;
    }

    bool evaluate(Trial& t, const Chain& x, double& out_val, bool track_prop = true) {
        proposed = calc(x);
        if (proposed.degenerate) return false;
        if (track_prop) {
            for (int e = 0; e < t.nh; ++e) {
                if (t.c_hb_init[e] == 0. && bbmodel::HB_R * proposed.c_hb[e] > 4.0) {
                    ++t.hb_prop_zero_sup;
                    break;
                }
            }
            for (int u = 0; u < t.n_np; ++u) {
                if (t.c_np_init[u] == 0. && bbmodel::HB_R * proposed.c_np[u] > 4.0) {
                    ++t.np_prop_zero_sup;
                    break;
                }
            }
        }
        const Vec b_use = compose_burial(t.bb_shell, t.sc_shell, proposed);
        out_val = t.evaluate_at(x, b_use)
                  + (proposed.burial - initial.burial)
                  + np_energy_at(t, proposed)
                  + hb_energy_at(t, proposed);
        return true;
    }

    // History layout per (slot, side): 8 + 15*n
    // [burial, shielded, np_cap_eq, np_pair_eq, hb_eq, np_lin, np_cap_live, np_pair_lag,
    //  b_iso(3n), b_fwd(3n), b_fs40(3n), I(3n), s_fs40(3n)]
    void snapshot(const Trial& t, double* out) {
        const auto& pk = *t.p;
        const ShellState s = calc(pk.frames);
        if (s.degenerate) throw std::domain_error("degenerate snapshot geometry");
        if (std::abs(s.hb_eq - t.hb_eq_cur) > 1.e-8)
            throw std::domain_error("snapshot hb_eq drift");
        if (std::abs(s.shielded - t.np_shielded_cur) > 1.e-8)
            throw std::domain_error("snapshot shielded drift");
        out[0] = s.burial;
        out[1] = s.shielded;
        out[2] = s.np_cap_avg;
        out[3] = s.np_pair_eq;
        out[4] = s.hb_eq;
        out[5] = t.np_lin;
        out[6] = t.np_cap_live_cur;
        out[7] = t.np_pair_lag;
        const int stride = 3 * t.n;
        for (int g : pk.active) {
            out[8 + g] = s.b_iso[g];
            out[8 + stride + g] = s.b_fwd[g];
            out[8 + 2 * stride + g] = s.b_fs40[g];
            out[8 + 3 * stride + g] = 1. - pk.remaining[g];
            out[8 + 4 * stride + g] = s.s_fs40[g];
        }
    }
};

// step_fresh: records exact directional derivatives along the selected hinge into
// derivs_out[8]: [d_total, d_polar_bb, d_polar_sc, d_clash, d_hb, d_np, d_burial, d_internal]
// (signed along the descent direction, i.e., multiplied by sign(amount) when accepted or by 1
// as raw dE/dtheta before step scaling — specifically we store raw dE/dtheta so
// amount * dE/dtheta gives the exact linearized energy change!).
void step_fresh(Trial& t, FreshWater& water, int mode, int slot, double before,
                double* receipt, double* log, double* derivs_out) {
    const auto options = t.windows(mode);
    const int count = int(std::min({t.windows(1).size(), t.windows(2).size(), t.windows(3).size()}));
    if (!count) throw std::domain_error("empty window list");
    const Chain force = t.contact_gradient(false);
    auto internal = [&](const Vec& q) { return fit::internal(t.aa, t.spring, q); };
    double best = 0., amount = 0.;
    crank::Hinge pick{-1, -1};
    constexpr double eps = 1.e-5;
    const int phase_slot = slot % 4;
    for (int k = 0; k < count; ++k) {
        const crank::Hinge h = options[((8 * k + 2 * phase_slot + 1) * options.size()) / (8 * count)];
        auto a = t.propose_hinge(h, eps), b = t.propose_hinge(h, -eps);
        double plus = 0., minus = 0.;
        if (!water.partial(t, a.x, plus) || !water.partial(t, b.x, minus)) {
            ++t.degenerate_proposals;
            continue;
        }
        double diff = internal(a.angle) - internal(b.angle);
        for (int i = 0; i < t.n; ++i) for (int j = 0; j <= HYD; ++j)
            diff += dot(force[i][j], a.x[i][j] - b.x[i][j]);
        diff += plus - minus;
        const double slope = diff / (2. * eps);
        if (!std::isfinite(slope)) throw std::domain_error("tangent");
        double alpha = std::min(.25, .40 * 2. * eps / std::max(1.e-14, fit::peak(a.x, b.x)));
        for (int i = 0; i < int(t.angles.size()); ++i) {
            const double limit = (i < 3 * t.n - 2 ? 1. : 3.) * fit::radian;
            const double speed = std::abs(a.angle[i] - b.angle[i]) / (2. * eps);
            if (speed > 0.) alpha = std::min(alpha, limit / speed);
        }
        const double gain = alpha * std::abs(slope);
        if (gain > best) {
            best = gain;
            pick = h;
            amount = -std::copysign(.98 * alpha, slope);
        }
    }
    log[0] = pick.i;
    log[1] = pick.j;
    log[3] = count;
    std::fill_n(derivs_out, 8, 0.0);
    if (!best) return;

    // Record exact directional derivatives dE_term/dtheta along the selected hinge pick.
    {
        auto a = t.propose_hinge(pick, eps), b = t.propose_hinge(pick, -eps);
        ShellState sa, sb;
        double pa_val = 0., pb_val = 0.;
        if (water.partial(t, a.x, pa_val, &sa) && water.partial(t, b.x, pb_val, &sb)) {
            const Chain clash_g = t.contact_gradient(true);
            const Chain bb_cred_g = t.credit_gradient_group(false);
            const Chain sc_cred_g = t.credit_gradient_group(true);
            double d_cl = 0., d_bb_cr = 0., d_sc_cr = 0., d_all_ct = 0.;
            for (int i = 0; i < t.n; ++i) for (int j = 0; j <= HYD; ++j) {
                const V dx = a.x[i][j] - b.x[i][j];
                d_cl += dot(clash_g[i][j], dx);
                d_bb_cr += dot(bb_cred_g[i][j], dx);
                d_sc_cr += dot(sc_cred_g[i][j], dx);
                d_all_ct += dot(force[i][j], dx);
            }
            const auto& pk = *t.p;
            const Vec ba = compose_burial(t.bb_shell, t.sc_shell, sa);
            const Vec bb = compose_burial(t.bb_shell, t.sc_shell, sb);
            double d_bb_b = 0., d_sc_b = 0.;
            for (int g : pk.active) {
                const double I_g = 1. - pk.remaining[g];
                const double ta = cap::WEIGHT * t.site_scale(g) * (ba[g] - std::min(ba[g], I_g));
                const double tb = cap::WEIGHT * t.site_scale(g) * (bb[g] - std::min(bb[g], I_g));
                if (g % 3 == 2) d_sc_b += (ta - tb);
                else d_bb_b += (ta - tb);
            }
            const double inv2e = 1.0 / (2. * eps);
            const double d_int = (internal(a.angle) - internal(b.angle)) * inv2e;
            const double d_hb = (water.hb_energy_at(t, sa) - water.hb_energy_at(t, sb)) * inv2e;
            const double d_np = (water.np_energy_at(t, sa) - water.np_energy_at(t, sb)) * inv2e;
            const double d_bur = (sa.burial - sb.burial) * inv2e;
            derivs_out[0] = (internal(a.angle) - internal(b.angle) + d_all_ct + pa_val - pb_val) * inv2e;
            derivs_out[1] = (d_bb_b + d_bb_cr) * inv2e;
            derivs_out[2] = (d_sc_b + d_sc_cr) * inv2e;
            derivs_out[3] = d_cl * inv2e;
            derivs_out[4] = d_hb;
            derivs_out[5] = d_np;
            derivs_out[6] = d_bur;
            derivs_out[7] = d_int;
        }
    }

    for (int k = 0; k < 10; ++k, amount *= .5) {
        receipt[0] = k + 1;
        auto q = t.propose_hinge(pick, amount);
        const double peak = fit::peak(t.p->frames, q.x);
        if (peak > .4 || !crank::allowed(t.initial, t.angles, q.angle)) continue;
        double external = 0.;
        if (!water.evaluate(t, q.x, external, true)) {
            ++t.degenerate_proposals;
            continue;
        }
        const double score = external + (internal(q.angle) - t.ref);
        if (!(score < before - 1.e-10)) continue;
        t.install(q.x, q.angle, water.proposed, water.shift(water.proposed));
        if (std::abs(t.energy(water.calc) - score) > 1.e-7) throw std::domain_error("step rebuild");
        log[2] = amount;
        receipt[1] = peak;
        receipt[2] = before - score;
        return;
    }
}

inline void write_checkpoint(Trial& t, FreshWater& water, double* vals, int* st_out,
                             double* field_out, double* bb_out, double* shells_out) {
    auto& pk = *t.p;
    t.energy(water.calc);
    vals[0] = pk.clash;
    vals[1] = pk.polar;
    vals[2] = t.change();
    vals[3] = t.np_cap_live_cur;
    vals[4] = t.np_pair_lag;
    vals[5] = t.background_change;
    vals[6] = t.hb_eq_shift;
    vals[7] = t.hb_lag;
    vals[8] = t.np_lag;
    for (int i = 0; i < t.n; ++i) {
        st_out[i] = pk.state[i];
        for (int j = 0; j <= OXY; ++j) {
            bb_out[12 * i + 3 * j + 0] = pk.frames[i][j].x;
            bb_out[12 * i + 3 * j + 1] = pk.frames[i][j].y;
            bb_out[12 * i + 3 * j + 2] = pk.frames[i][j].z;
        }
    }
    const ShellState s = water.calc(pk.frames);
    if (s.degenerate) throw std::domain_error("degenerate checkpoint geometry");
    if (std::abs(s.hb_eq - t.hb_eq_cur) > 1.e-8)
        throw std::domain_error("checkpoint hb_eq drift");
    if (std::abs(s.shielded - t.np_shielded_cur) > 1.e-8)
        throw std::domain_error("checkpoint shielded drift");
    for (int g = 0; g < 3 * t.n; ++g) {
        field_out[3 * g + 0] = 1. - pk.remaining[g];
        field_out[3 * g + 1] = s.s_iso[g];
        field_out[3 * g + 2] = s.s_fs40[g];
        shells_out[5 * g + 0] = s.b_iso[g];
        shells_out[5 * g + 1] = s.b_fwd[g];
        shells_out[5 * g + 2] = s.b_fs40[g];
        shells_out[5 * g + 3] = s.b_fs35[g];
        shells_out[5 * g + 4] = s.b_rev[g];
    }
}

} // namespace hydmodel

extern "C" int hydration_counts(int n, const int* aa, const double* data,
                                int* nh_out, int* n_np_out) {
    try {
        hydmodel::ShellCalc calc(n, aa, data);
        *nh_out = calc.nh();
        *n_np_out = calc.n_np();
        return 0;
    } catch (const std::exception&) { return 800; }
}

// Compute all hydration-shell fields (b_iso, b_fwd, b_fs40, b_fs35, b_rev, s_iso, s_fs40, s_fwd)
// plus offsets [burial, shielded, np_cap_eq, np_pair_eq, hb_eq], and optional HB/NP edge tables.
// np_w_out stores pairs [full_weight, avg_weight] (2 * n_np doubles) when non-null.
extern "C" int hydration_shell(int n, const int* aa, const double* data, const double* xyz,
                               double* shells_out, double* offsets_out,
                               int* hb_meta_out, double* hb_c_out,
                               int* np_meta_out, double* np_w_out, double* np_c_out) {
    try {
        Chain frames(n);
        for (int i = 0; i < n; ++i) for (int j = 0; j < 8; ++j) {
            const double* v = xyz + 24 * i + 3 * j;
            frames[i][j] = {v[0], v[1], v[2]};
        }
        hydmodel::ShellCalc calc(n, aa, data);
        const auto st = calc(frames);
        if (st.degenerate) return 802;
        for (int g = 0; g < 3 * n; ++g) {
            shells_out[8 * g + 0] = st.b_iso[g];
            shells_out[8 * g + 1] = st.b_fwd[g];
            shells_out[8 * g + 2] = st.b_fs40[g];
            shells_out[8 * g + 3] = st.b_fs35[g];
            shells_out[8 * g + 4] = st.b_rev[g];
            shells_out[8 * g + 5] = st.s_iso[g];
            shells_out[8 * g + 6] = st.s_fs40[g];
            shells_out[8 * g + 7] = st.s_fwd[g];
        }
        offsets_out[0] = st.burial;
        offsets_out[1] = st.shielded;
        offsets_out[2] = st.np_cap_avg;
        offsets_out[3] = st.np_pair_eq;
        offsets_out[4] = st.hb_eq;
        if (hb_meta_out) {
            const auto& ds = calc.hb_donors();
            const auto& as = calc.hb_acceptors();
            for (int e = 0; e < calc.nh(); ++e) {
                hb_meta_out[2 * e] = ds[e];
                hb_meta_out[2 * e + 1] = as[e];
            }
        }
        if (hb_c_out) std::copy(st.c_hb.begin(), st.c_hb.end(), hb_c_out);
        if (np_meta_out || np_w_out) {
            const auto& ns = calc.np_states();
            for (int s = 0; s < calc.n_np(); ++s) {
                if (np_meta_out) {
                    np_meta_out[4 * s + 0] = ns[s].res_a;
                    np_meta_out[4 * s + 1] = ns[s].res_b;
                    np_meta_out[4 * s + 2] = ns[s].phase_idx;
                    np_meta_out[4 * s + 3] = ns[s].edge_idx;
                }
                if (np_w_out) {
                    np_w_out[2 * s + 0] = ns[s].full_weight;
                    np_w_out[2 * s + 1] = ns[s].avg_weight;
                }
            }
        }
        if (np_c_out) std::copy(st.c_np.begin(), st.c_np.end(), np_c_out);
        return 0;
    } catch (const std::exception&) { return 801; }
}

// Off-panel tangent & kink-crossing probe:
// Compares decomposed solver central difference (at eps_solver = 1e-5) against direct
// central difference and one-sided differences (at caller-supplied h_eps), and counts
// transverse crossings of V_e = 0 and B_g = I_g between -h_eps and +h_eps.
extern "C" int hydration_tangent_probe(int n, const int* aa, const double* data, const double* xyz,
                                       const double* b_in, const double* spring, const double* torsions,
                                       int start, int bb_shell, int sc_shell, int hb_mode, int np_mode,
                                       int cap_mode, double bb_scale, double sc_scale, int mode, double h_eps,
                                       double* solver_slopes_out, double* direct_slopes_out,
                                       double* direct_plus_out, double* direct_minus_out,
                                       int* crossings_out, int* count_out) {
    try {
        hydmodel::Trial t(n, aa, data, xyz, b_in, spring, torsions, start, 3,
                          bb_shell, sc_shell, hb_mode, np_mode, cap_mode, bb_scale, sc_scale);
        hydmodel::FreshWater water(t);
        t.bind_initial_lattices(water.initial, water.calc);
        const double e0 = t.energy(water.calc);
        const Chain force = t.contact_gradient(false);
        auto internal = [&](const hydmodel::Vec& q) { return fit::internal(t.aa, t.spring, q); };
        const auto opts = t.windows(mode);
        constexpr double eps_solver = 1.e-5;
        const hydmodel::Vec b0 = hydmodel::compose_burial(bb_shell, sc_shell, water.initial);
        hydmodel::Vec i0(3 * n, 0.);
        for (int g : t.p->active) i0[g] = 1. - t.p->remaining[g];

        int k = 0;
        for (auto h : opts) {
            auto a = t.propose_hinge(h, eps_solver), b = t.propose_hinge(h, -eps_solver);
            double pa_val = 0., pb_val = 0.;
            if (!water.partial(t, a.x, pa_val) || !water.partial(t, b.x, pb_val)) return 805;
            double diff = internal(a.angle) - internal(b.angle);
            for (int i = 0; i < n; ++i) for (int j = 0; j <= HYD; ++j)
                diff += dot(force[i][j], a.x[i][j] - b.x[i][j]);
            diff += pa_val - pb_val;
            solver_slopes_out[k] = diff / (2. * eps_solver);

            auto fa = t.propose_hinge(h, h_eps), fb = t.propose_hinge(h, -h_eps);
            double ea = 0., eb = 0.;
            if (!water.evaluate(t, fa.x, ea, false)) return 806;
            const hydmodel::ShellState sa = water.proposed;
            if (!water.evaluate(t, fb.x, eb, false)) return 806;
            const hydmodel::ShellState sb = water.proposed;
            ea += internal(fa.angle) - t.ref;
            eb += internal(fb.angle) - t.ref;
            direct_slopes_out[k] = (ea - eb) / (2. * h_eps);
            if (direct_plus_out) direct_plus_out[k] = (ea - e0) / h_eps;
            if (direct_minus_out) direct_minus_out[k] = (e0 - eb) / h_eps;

            if (crossings_out) {
                int v_cross = 0;
                for (int u = 0; u < t.n_np; ++u) {
                    const double z = t.k_np[u];
                    const double va = (z * z) / bbmodel::HB_R - (sa.c_np[u] > 0. ? sa.c_np[u] * t.log_np[u] : 0.);
                    const double vb = (z * z) / bbmodel::HB_R - (sb.c_np[u] > 0. ? sb.c_np[u] * t.log_np[u] : 0.);
                    if ((va < 0. && vb >= 0.) || (va >= 0. && vb < 0.)) ++v_cross;
                }
                int bi_cross = 0;
                const hydmodel::Vec ba = hydmodel::compose_burial(bb_shell, sc_shell, sa);
                const hydmodel::Vec bb = hydmodel::compose_burial(bb_shell, sc_shell, sb);
                t.evaluate_at(fa.x, ba, &bi_cross, &b0, &i0);
                t.evaluate_at(fb.x, bb, &bi_cross, &b0, &i0);
                crossings_out[2 * k + 0] = v_cross;
                crossings_out[2 * k + 1] = bi_cross;
            }
            ++k;
        }
        *count_out = k;
        return 0;
    } catch (const std::exception&) { return 804; }
}

// Primary 8-move / 64-sweep study runner with dual move-4 (sweep 32) and move-8 (sweep 64) checkpoints.
// values[9], mid_values[9]: clash, polar, internal, np_cap_live_cur, np_pair_lag, solvent_eq_shift, hb_eq_shift, hb_lag, np_lag
// ledger:  8 x (30 + 12*n) -> [i, j, amount, count, pre(9), post(9), derivs(8), bb(12*n)]
// history: 8 x 2 x (8 + 15*n) -> [burial, shielded, np_cap_eq, np_pair_eq, hb_eq, np_lin, np_cap_live, np_pair_lag,
//                                 b_iso(3n), b_fwd(3n), b_fs40(3n), I(3n), s_fs40(3n)]
// field / mid_field: 3*n x 3 -> [I, s_iso, s_fs40]
// shells / mid_shells: 3*n x 5 -> [b_iso, b_fwd, b_fs40, b_fs35, b_rev]
// trace: 193 (1 + 3*64), steps: 8 x 3
// hb_meta: nh x 2, hb_trace: nh x 12 -> [c0, c_post0..7, k0, k_mid, k_end]
// np_meta: n_np x 4, np_w: n_np x 2 -> [full_weight, avg_weight], np_trace: n_np x 12 -> [c0, c_post0..7, k0, k_mid, k_end]
// diag_counts[3]: [degenerate_proposals, hb_prop_zero_sup, np_prop_zero_sup]
extern "C" int hydration_run(int n, const int* aa, const double* data, const double* xyz,
                             const double* b_in, const double* spring, const double* initial,
                             int start, int gated, int motion,
                             int bb_shell, int sc_shell, int hb_mode, int np_mode, int cap_mode,
                             double bb_scale, double sc_scale,
                             double* values, int* state, double* field, double* bb, double* shells,
                             double* mid_values, int* mid_state, double* mid_field, double* mid_bb,
                             double* mid_shells,
                             double* angles, double* hits, double* init_hits,
                             double* trace, double* steps, double* ledger, double* history,
                             int* hb_meta, double* hb_trace,
                             int* np_meta, double* np_w, double* np_trace,
                             int* diag_counts) {
    try {
        if (motion != 3 || gated != 3) return 820;
        if (bb_shell < 0 || bb_shell > hydmodel::BB_FS40) return 821;
        if (sc_shell < 0 || sc_shell > hydmodel::SC_FWD) return 822;
        if (hb_mode < 0 || hb_mode > bbmodel::HB_LIVE) return 823;
        if (np_mode < 0 || np_mode > dirmodel::NP_LIVE) return 824;
        if (cap_mode < 0 || cap_mode > hydmodel::CAP_LIVE) return 825;
        if (np_mode == dirmodel::NP_EQ && cap_mode != hydmodel::CAP_EQ) return 826;
        if (!(bb_scale > 0. && std::isfinite(bb_scale) && sc_scale > 0. && std::isfinite(sc_scale)))
            return 827;

        hydmodel::Trial t(n, aa, data, xyz, b_in, spring, initial,
                          start, gated, bb_shell, sc_shell, hb_mode, np_mode, cap_mode,
                          bb_scale, sc_scale);
        hydmodel::FreshWater water(t);
        t.bind_initial_lattices(water.initial, water.calc);

        const int nh = t.nh;
        const auto& ds = water.calc.hb_donors();
        const auto& as = water.calc.hb_acceptors();
        for (int e = 0; e < nh; ++e) {
            hb_meta[2 * e] = ds[e];
            hb_meta[2 * e + 1] = as[e];
            hb_trace[12 * e + 0] = t.c_hb[e];
            hb_trace[12 * e + 9] = t.k_hb[e];
        }
        const int n_np = t.n_np;
        const auto& ns = water.calc.np_states();
        for (int s = 0; s < n_np; ++s) {
            np_meta[4 * s + 0] = ns[s].res_a;
            np_meta[4 * s + 1] = ns[s].res_b;
            np_meta[4 * s + 2] = ns[s].phase_idx;
            np_meta[4 * s + 3] = ns[s].edge_idx;
            np_w[2 * s + 0] = ns[s].full_weight;
            np_w[2 * s + 1] = ns[s].avg_weight;
            np_trace[12 * s + 0] = t.c_np[s];
            np_trace[12 * s + 9] = t.k_np[s];
        }

        auto write_parts = [&](double* out) {
            const auto& pk = *t.p;
            out[0] = pk.clash;
            out[1] = pk.polar;
            out[2] = t.change();
            out[3] = t.np_cap_live_cur;
            out[4] = t.np_pair_lag;
            out[5] = t.background_change;
            out[6] = t.hb_eq_shift;
            out[7] = t.hb_lag;
            out[8] = t.np_lag;
        };

        auto record_hits = [&](double* out) {
            const auto& pk = *t.p;
            std::fill_n(out, 9 * n * n, 0.);
            for (const auto& e : pk.edges)
                for (auto h : e.get(pk.state).contacts)
                    out[3 * n * h.g + h.h] = 1. - h.free;
        };

        const int lstride = 30 + 12 * n;
        const int hstride = 8 + 15 * n;
        std::fill_n(steps, 24, 0.);
        std::fill_n(ledger, 8 * lstride, 0.);
        std::fill_n(history, 16 * hstride, 0.);

        int at = 0;
        double current = t.energy(water.calc);
        trace[at++] = current;
        if (init_hits) record_hits(init_hits);

        for (int sweep = 0; sweep < hydmodel::N_SWEEPS; ++sweep) {
            if (sweep % 2) {
                for (auto it = t.p->moves.rbegin(); it != t.p->moves.rend(); ++it)
                    t.turn(*it, sweep);
            } else {
                for (const auto& mv : t.p->moves) t.turn(mv, sweep);
            }
            double next = t.energy(water.calc);
            if (next > current + 1.e-8) throw std::domain_error("turn ascent");
            trace[at++] = current = next;

            if (sweep % 8 == 3) {
                const int slot = sweep / 8;
                double* row = ledger + slot * lstride;
                row[0] = row[1] = -1.;
                write_parts(row + 4);
                water.snapshot(t, history + 2 * slot * hstride);
                // motion == 3 maps to crank::hinges mode 2 (block spans {4, 8, 12})
                hydmodel::step_fresh(t, water, 2, slot, current,
                                     steps + 3 * slot, row, row + 22);
                next = t.energy(water.calc);
                if (next > current + 1.e-8) throw std::domain_error("move ascent");
                write_parts(row + 13);
                water.snapshot(t, history + (2 * slot + 1) * hstride);
                const auto& pk2 = *t.p;
                for (int i = 0; i < n; ++i) for (int j = 0; j <= OXY; ++j) {
                    row[30 + 12 * i + 3 * j + 0] = pk2.frames[i][j].x;
                    row[30 + 12 * i + 3 * j + 1] = pk2.frames[i][j].y;
                    row[30 + 12 * i + 3 * j + 2] = pk2.frames[i][j].z;
                }
                for (int e = 0; e < nh; ++e) hb_trace[12 * e + 1 + slot] = t.c_hb[e];
                for (int s = 0; s < n_np; ++s) np_trace[12 * s + 1 + slot] = t.c_np[s];
                current = next;
            }
            trace[at++] = current;

            if (hb_mode == bbmodel::HB_LIVE) t.step_hb_living();
            if (np_mode == dirmodel::NP_LIVE) t.step_np_living();
            next = t.energy(water.calc);
            if (next > current + 1.e-8) throw std::domain_error("lattice clr ascent");
            trace[at++] = current = next;

            if (sweep == hydmodel::MID_SWEEP) {
                for (int e = 0; e < nh; ++e) hb_trace[12 * e + 10] = t.k_hb[e];
                for (int s = 0; s < n_np; ++s) np_trace[12 * s + 10] = t.k_np[s];
                hydmodel::write_checkpoint(t, water, mid_values, mid_state,
                                           mid_field, mid_bb, mid_shells);
            }
        }

        for (int e = 0; e < nh; ++e) hb_trace[12 * e + 11] = t.k_hb[e];
        for (int s = 0; s < n_np; ++s) np_trace[12 * s + 11] = t.k_np[s];
        hydmodel::write_checkpoint(t, water, values, state, field, bb, shells);

        std::copy(t.angles.begin(), t.angles.end(), angles);
        record_hits(hits);
        if (diag_counts) {
            diag_counts[0] = t.degenerate_proposals;
            diag_counts[1] = t.hb_prop_zero_sup;
            diag_counts[2] = t.np_prop_zero_sup;
        }
        return 0;
    } catch (const std::exception&) { return 819; }
}

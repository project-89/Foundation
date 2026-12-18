// Directional forward-hemisphere water occlusion, concerted crankshaft motion,
// and joint phase-resolved living backbone-HB + nonpolar CliffordCLR solver (Rung 31).
// Includes backbone_model.cpp unchanged so all prior studies and parity checks
// remain intact. No native coordinates, contacts, labels, or neural models.
#include "backbone_model.cpp"
#include <algorithm>
#include <cmath>
#include <cstring>
#include <limits>
#include <memory>
#include <stdexcept>
#include <utility>
#include <vector>

namespace dirmodel {

using elastic::Vec;
using tips::Cell;
using tips::Match;
using tips::Move;

constexpr int N_SWEEPS = 64;
constexpr int MID_SWEEP = 31;  // 0-indexed sweep 31 = end of sweep 32 (4-move checkpoint)

constexpr double K_ISO = 6.0;
constexpr double K_FWD = 1.5;   // 6 * E_{S^2}[rising(cos t, 0, 1)] = 6 * (1/4)
constexpr double K_CONE = 2.0;  // 6 * E_{S^2}[((1+cos t)/2)^2]     = 6 * (1/3)
constexpr double K_HEMI = 3.0;  // 6 * E_{S^2}[rising(cos t, -1, 1)]= 6 * (1/2)

enum ShellMode {
    SHELL_ISO = 0,
    SHELL_FWD = 1,
    SHELL_ISO_AMP = 2
};

enum DirSiteLaw {
    DSITE_POLAR_ONLY = 0,
    DSITE_SAT_CLR = 1
};

enum NpMode {
    NP_EQ = 0,
    NP_FIXED = 1,
    NP_LIVE = 2
};

struct NpStateMeta {
    int link_pos;   // index into model.links
    int edge_idx;   // link.index in model.c / model.w
    int res_a;
    int res_b;
    int phase_idx;  // -1 for phase-invariant (no TIP), else 0, 1, 2
    double weight;  // full w_e if phase_idx == -1, else w_e / 3.0
};

struct ShellState {
    bool degenerate = false;
    Vec b_iso, b_fwd, b_cone, b_hemi, b_rev;
    Vec s_iso, s_fwd, r_sat;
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

    struct Sums {
        bool degenerate = false;
        double s_iso = 0., s_fwd = 0., s_cone = 0., s_hemi = 0., s_rev = 0.;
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
            const double half = 0.5 * (1.0 + cos_t);
            out.s_cone += w * half * half;
            out.s_hemi += w * exchange::rise(cos_t, -1.0, 1.0).value;
        }
        return out;
    }

public:
    ShellCalc(int n, const int* aa, const double* data)
        : zeros(3 * n), model(n, aa, data, zeros.data(), zeros.data(), 2,
                              elastic::optimal_k(.88), 1, true),
          sites(exchange::groups(model, true)) {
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
            const int lp = int(np_link_pos.size());
            np_link_pos.push_back(idx);
            const bool has_tip = (link.a.slot == TIP || link.b.slot == TIP);
            const double we = model.w[link.index];
            if (!has_tip) {
                const int sid = int(np_meta.size());
                np_meta.push_back({idx, link.index, link.a.i, link.b.i, -1, we});
                np_state_for_link_phase.push_back(sid);
                np_state_for_link_phase.push_back(sid);
                np_state_for_link_phase.push_back(sid);
            } else {
                for (int p = 0; p < 3; ++p) {
                    const int sid = int(np_meta.size());
                    np_meta.push_back({idx, link.index, link.a.i, link.b.i, p, we / 3.0});
                    np_state_for_link_phase.push_back(sid);
                }
            }
            (void)lp;
        }
    }

    int nh() const { return model.envt.nh; }
    int n_np() const { return int(np_meta.size()); }
    const std::vector<int>& hb_donors() const { return hb_donor; }
    const std::vector<int>& hb_acceptors() const { return hb_acceptor; }
    const std::vector<NpStateMeta>& np_states() const { return np_meta; }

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
        result.b_cone.assign(3 * model.n, -1.);
        result.b_hemi.assign(3 * model.n, -1.);
        result.b_rev.assign(3 * model.n, -1.);
        result.s_iso.assign(3 * model.n, -1.);
        result.s_fwd.assign(3 * model.n, -1.);
        result.r_sat.assign(3 * model.n, -1.);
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
                        result.s_fwd[g] = sm.s_fwd;
                        result.b_iso[g] = sm.s_iso / (K_ISO + sm.s_iso);
                        result.b_fwd[g] = sm.s_fwd / (K_FWD + sm.s_fwd);
                        result.b_cone[g] = sm.s_cone / (K_CONE + sm.s_cone);
                        result.b_hemi[g] = sm.s_hemi / (K_HEMI + sm.s_hemi);
                        result.b_rev[g] = sm.s_rev / (K_FWD + sm.s_rev);
                    }
                } else {
                    if (p_idx == 0) {
                        result.s_iso[g] = result.s_fwd[g] = 0.;
                        result.b_iso[g] = result.b_fwd[g] = result.b_cone[g] = 0.;
                        result.b_hemi[g] = result.b_rev[g] = 0.;
                    }
                    const Sums sm = site_sums(site);
                    if (sm.degenerate) { result.degenerate = true; return result; }
                    result.s_iso[g] += sm.s_iso / 3.;
                    result.s_fwd[g] += sm.s_fwd / 3.;
                    result.b_iso[g] += (sm.s_iso / (K_ISO + sm.s_iso)) / 3.;
                    result.b_fwd[g] += (sm.s_fwd / (K_FWD + sm.s_fwd)) / 3.;
                    result.b_cone[g] += (sm.s_cone / (K_CONE + sm.s_cone)) / 3.;
                    result.b_hemi[g] += (sm.s_hemi / (K_HEMI + sm.s_hemi)) / 3.;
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
                np_pair_eq += np_meta[s].weight * cap::minimum(cs, bbmodel::HB_R);
        }
        result.np_pair_eq = np_pair_eq;
        if (std::abs((result.np_cap_avg + result.np_pair_eq) - result.shielded) > 1.e-10)
            throw std::logic_error("phase-resolved NP equilibrium identity mismatch");

        for (int g = 0; g < 3 * model.n; ++g) {
            if (result.b_iso[g] >= 0.) {
                const int i = g / 3;
                const int n_local = std::min(2, i) + std::min(2, model.n - 1 - i);
                result.r_sat[g] = bbmodel::sat_coord(n_local, result.s_iso[g]);
            }
        }
        return result;
    }
};

inline const Vec& active_burial(int shell_mode, const ShellState& s) {
    return (shell_mode == SHELL_FWD) ? s.b_fwd : s.b_iso;
}

inline cap::SiteTerms dir_site_terms(int site_law, double polar_scale, double b, double r_sat,
                                     double I, double k, double log_k) {
    const double c = std::min(b, I);
    const double polar = cap::WEIGHT * polar_scale * (b - c);
    if (site_law == DSITE_POLAR_ONLY) {
        return {polar, 0., 0., polar};
    }
    // DSITE_SAT_CLR (historical bridge Arm 12; polar_scale == 1.0)
    const double v_k = k * k / r_sat - c * log_k;
    const double v_min_c = cap::minimum(c, r_sat);
    const double lag = cap::WEIGHT * (v_k - v_min_c);
    return {polar, cap::WEIGHT * v_min_c, lag, polar + cap::WEIGHT * v_k};
}

struct Trial {
    int n;
    const int* aa;
    const double *data, *spring;
    int rule, shell_mode, site_law, hb_mode, np_mode;
    double polar_scale;
    Vec angles, initial, burial, r_sat;
    double ref;
    double background_change = 0.;
    std::unique_ptr<tips::Packing> p;
    double v_eq = 0.;

    // Backbone H-bond lattice (size nh)
    int nh = 0;
    Vec c_hb, k_hb, log_hb, c_hb_init;
    double hb_eq_init = 0., hb_eq_cur = 0.;
    double hb_quad = 0., hb_lin = 0., hb_eq_shift = 0., hb_lag = 0.;

    // Phase-resolved nonpolar hydrophobic lattice (size n_np)
    int n_np = 0;
    Vec w_np, c_np, k_np, log_np, c_np_init;
    double np_cap_cur = 0., np_pair_eq_cur = 0., np_shielded_cur = 0.;
    double np_quad = 0., np_lin = 0., np_lag = 0.;

    // Diagnostic counters
    int degenerate_proposals = 0;
    int hb_prop_zero_sup = 0;
    int np_prop_zero_sup = 0;

    Trial(int size, const int* ids, const double* params, const double* xyz,
          const double* b_init, const double* r_sat_init, const double* stiff,
          const double* torsions, int start, int gated,
          int sh_mode, int s_law, int h_mode, int n_mode, double p_scale)
        : n(size), aa(ids), data(params), spring(stiff), rule(gated),
          shell_mode(sh_mode), site_law(s_law), hb_mode(h_mode), np_mode(n_mode),
          polar_scale(p_scale),
          angles(torsions, torsions + 6 * n - 2), initial(angles),
          burial(b_init, b_init + 3 * n),
          r_sat(r_sat_init, r_sat_init + 3 * n),
          ref(fit::internal(aa, spring, angles)),
          p(new tips::Packing(n, aa, data, xyz, burial.data(), nullptr, start, true, false)) {
        if (rule) fit::restrict_grid(*p, rule);
        p->omit_polar = false;
        const double k0 = cap::optimal_k(.88, 6.);
        std::fill(p->k.begin(), p->k.end(), k0);
    }

    void bind_initial_lattices(const ShellState& s0, const std::vector<NpStateMeta>& np_meta) {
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
            warm_init_r6(c_hb, k_hb);
        } else {
            for (int e = 0; e < nh; ++e)
                k_hb[e] = (bbmodel::HB_R * c_hb[e] > 4.0) ? cap::optimal_k(c_hb[e], bbmodel::HB_R) : 0.;
        }
        update_hb_coeff();

        // Phase-resolved NP lattice
        n_np = int(np_meta.size());
        w_np.resize(n_np);
        for (int s = 0; s < n_np; ++s) w_np[s] = np_meta[s].weight;
        c_np = s0.c_np;
        c_np_init = s0.c_np;
        np_cap_cur = s0.np_cap_avg;
        np_pair_eq_cur = s0.np_pair_eq;
        np_shielded_cur = s0.shielded;
        k_np.assign(n_np, k0);
        log_np.assign(n_np, 0.);
        if (np_mode == NP_FIXED || np_mode == NP_LIVE) {
            warm_init_r6(c_np, k_np);
        } else {
            for (int s = 0; s < n_np; ++s)
                k_np[s] = (bbmodel::HB_R * c_np[s] > 4.0) ? cap::optimal_k(c_np[s], bbmodel::HB_R) : 0.;
        }
        update_np_coeff();
        eval_lattice_terms();
    }

    static void warm_init_r6(const Vec& c_vec, Vec& k_vec) {
        const int m = int(k_vec.size());
        for (int w = 0; w < 8; ++w) {
            for (int e = 0; e < m; ++e) {
                double& k = k_vec[e];
                const double ce = c_vec[e];
                if (ce <= 0.) k *= (2.0 / 3.0);
                else k += ce * cap::bessel(k).response - k / 3.0;
                if (!(k > 0. && k <= 3.0 && std::isfinite(k)))
                    throw std::domain_error("warm r=6 K");
            }
        }
    }

    static void step_live_r6(const Vec& c_vec, Vec& k_vec) {
        const int m = int(k_vec.size());
        for (int e = 0; e < m; ++e) {
            double& k = k_vec[e];
            const double ce = c_vec[e];
            if (ce <= 0.) k *= (2.0 / 3.0);
            else k += ce * cap::bessel(k).response - k / 3.0;
            if (!(k > 0. && k <= 3.0 && std::isfinite(k)))
                throw std::domain_error("live r=6 K");
        }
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
            quad += w_np[s] * (z * z / bbmodel::HB_R);
        }
        np_quad = quad;
    }

    void step_hb_living() {
        step_live_r6(c_hb, k_hb);
        update_hb_coeff();
    }

    void step_np_living() {
        step_live_r6(c_np, k_np);
        update_np_coeff();
    }

    void eval_lattice_terms() {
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
        if (np_mode == NP_EQ) {
            np_lin = np_lag = 0.;
        } else {
            double lin = 0.;
            for (int s = 0; s < n_np; ++s)
                if (c_np[s] > 0.) lin -= w_np[s] * c_np[s] * log_np[s];
            np_lin = lin;
            np_lag = (np_quad + np_lin) - np_pair_eq_cur;
            if (np_lag < -1.e-8) throw std::domain_error("negative np lag");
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
        pk.polar = pk.lag = v_eq = 0.;
        for (int g : pk.active) {
            if (site_law == DSITE_SAT_CLR) {
                pk.logs[g] = cap::bessel(pk.k[g]).log_i0;
            }
            const auto st = dir_site_terms(site_law, polar_scale, burial[g], r_sat[g],
                                           1. - pk.remaining[g], pk.k[g], pk.logs[g]);
            pk.polar += st.polar;
            v_eq += st.v_eq;
            pk.lag += st.lag;
        }
        return pk.clash + pk.bonds.bonus + pk.polar + v_eq + pk.lag;
    }

    double energy() {
        eval_lattice_terms();
        return full_packing() + change() + background_change + hb_eq_shift + hb_lag + np_lag;
    }

    void warm_init_sites() {
        if (site_law != DSITE_SAT_CLR) return;
        full_packing();
        auto& pk = *p;
        for (int w = 0; w < 8; ++w) {
            for (int g : pk.active) {
                const double c = std::min(burial[g], 1. - pk.remaining[g]);
                double& k = pk.k[g];
                k += c * cap::bessel(k).response - k / 3.;
                if (!(k >= 0. && std::isfinite(k))) throw std::domain_error("warm site K");
            }
        }
        full_packing();
    }

    // Rotamer coordinate sweep: genuine polar-only vs saturated CLR site law.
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
                if (site_law == DSITE_POLAR_ONLY) {
                    cost -= cap::WEIGHT * polar_scale * c;
                } else {
                    cost -= cap::WEIGHT * c * (1. + pk.logs[g]);
                }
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

    Chain contact_gradient() const {
        const auto& pk = *p;
        auto poses = fit::current(pk, pk.frames);
        Vec adj(3 * n);
        for (int g : pk.active) {
            const double e = 1. - pk.remaining[g];
            if (e < burial[g]) {
                const double dc = (site_law == DSITE_POLAR_ONLY)
                    ? (-cap::WEIGHT * polar_scale)
                    : (-cap::WEIGHT * (1. + pk.logs[g]));
                adj[g] = dc * pk.remaining[g];
            }
        }
        std::vector<std::vector<fit::Adj>> neighbors(n);
        for (const auto& edge : pk.edges) {
            const auto& c = edge.get(pk.state);
            if (c.clash == 0. && c.contacts.empty()) continue;
            fit::Adj w{edge.i, edge.j, {}};
            for (auto h : c.contacts) if (h.free > 1.e-12)
                w.weights[h.g % 3][h.h % 3] = (adj[h.g] + adj[h.h]) / h.free;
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

    double evaluate_at(const Chain& x, const Vec& b_use, const Vec& r_sat_use) const {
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
        for (int g : pk.active) {
            const auto st = dir_site_terms(site_law, polar_scale, b_use[g], r_sat_use[g],
                                           1. - free_frac[g], pk.k[g], pk.logs[g]);
            cost += st.search;
        }
        return cost;
    }

    void install(const Chain& x, const Vec& next_angles, const ShellState& s, double bg_shift) {
        burial = active_burial(shell_mode, s);
        r_sat = s.r_sat;
        c_hb = s.c_hb;
        hb_eq_cur = s.hb_eq;
        if (hb_mode == bbmodel::HB_EQ || hb_mode == bbmodel::HB_HELD) {
            for (int e = 0; e < nh; ++e)
                k_hb[e] = (bbmodel::HB_R * c_hb[e] > 4.0) ? cap::optimal_k(c_hb[e], bbmodel::HB_R) : 0.;
            update_hb_coeff();
        }
        c_np = s.c_np;
        np_cap_cur = s.np_cap_avg;
        np_pair_eq_cur = s.np_pair_eq;
        np_shielded_cur = s.shielded;
        if (np_mode == NP_EQ) {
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
        const Vec& b_init = active_burial(t.shell_mode, initial);
        for (int j = 0; j < 3 * t.n; ++j) {
            if (std::abs(b_init[j] - t.burial[j]) > 1.e-8)
                throw std::domain_error("initial shell b mismatch");
            if (t.burial[j] >= 0. && std::abs(initial.r_sat[j] - t.r_sat[j]) > 1.e-8)
                throw std::domain_error("initial shell r_sat mismatch");
        }
    }

    double shift(const ShellState& s) const {
        return (s.burial - initial.burial) + (s.shielded - initial.shielded);
    }

    // Exact shell + HB + phase-resolved NP partial at fixed I, K_site, K_hb, K_np.
    // Both quadratic terms cancel identically across geometry probes.
    // Returns false if proposed coordinates are geometrically degenerate.
    bool partial(const Trial& t, const Chain& x, double& out_val) {
        const ShellState s = calc(x);
        if (s.degenerate) return false;
        double value = (s.burial - initial.burial);
        // NP part (quadratic np_quad cancels across probes!)
        if (t.np_mode == NP_EQ) {
            value += (s.shielded - initial.shielded);
        } else {
            double lin_np = 0.;
            for (int u = 0; u < t.n_np; ++u)
                if (s.c_np[u] > 0.) lin_np -= t.w_np[u] * s.c_np[u] * t.log_np[u];
            value += s.np_cap_avg + lin_np;
        }
        // Site part
        const auto& pk = *t.p;
        const Vec& b_use = active_burial(t.shell_mode, s);
        for (int g : pk.active) {
            const auto st = dir_site_terms(t.site_law, t.polar_scale, b_use[g], s.r_sat[g],
                                           1. - pk.remaining[g], pk.k[g], pk.logs[g]);
            value += st.search;
        }
        // HB part (quadratic hb_quad cancels across probes!)
        if (t.hb_mode == bbmodel::HB_EQ) {
            value += s.hb_eq;
        } else if (t.hb_mode == bbmodel::HB_FIXED || t.hb_mode == bbmodel::HB_LIVE) {
            double lin_hb = 0.;
            for (int e = 0; e < t.nh; ++e)
                if (s.c_hb[e] > 0.) lin_hb -= bbmodel::HB_WEIGHT * s.c_hb[e] * t.log_hb[e];
            value += lin_hb;
        }
        out_val = value;
        return true;
    }

    bool evaluate(Trial& t, const Chain& x, double& out_val) {
        proposed = calc(x);
        if (proposed.degenerate) return false;
        // Track proposal-level crossings of initially-absent edges above threshold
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
        double hb_part = 0.;
        if (t.hb_mode == bbmodel::HB_EQ) {
            hb_part = proposed.hb_eq - initial.hb_eq;
        } else if (t.hb_mode == bbmodel::HB_FIXED || t.hb_mode == bbmodel::HB_LIVE) {
            double lin = 0.;
            for (int e = 0; e < t.nh; ++e)
                if (proposed.c_hb[e] > 0.) lin -= bbmodel::HB_WEIGHT * proposed.c_hb[e] * t.log_hb[e];
            hb_part = (t.hb_quad + lin) - initial.hb_eq;
        }
        double np_part = proposed.shielded - initial.shielded;
        if (t.np_mode == NP_FIXED || t.np_mode == NP_LIVE) {
            double lin = 0.;
            for (int u = 0; u < t.n_np; ++u)
                if (proposed.c_np[u] > 0.) lin -= t.w_np[u] * proposed.c_np[u] * t.log_np[u];
            np_part = (proposed.np_cap_avg + t.np_quad + lin) - initial.shielded;
        }
        const Vec& b_use = active_burial(t.shell_mode, proposed);
        out_val = t.evaluate_at(x, b_use, proposed.r_sat)
                  + (proposed.burial - initial.burial) + np_part + hb_part;
        return true;
    }

    // History layout per (slot, side): 6 + 15*n
    // [burial, shielded, np_cap_avg, np_pair_eq, hb_eq, np_lin,
    //  b_iso(3n), b_fwd(3n), s_iso(3n), I(3n), K(3n)]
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
        const int stride = 3 * t.n;
        for (int g : pk.active) {
            out[6 + g] = s.b_iso[g];
            out[6 + stride + g] = s.b_fwd[g];
            out[6 + 2 * stride + g] = s.s_iso[g];
            out[6 + 3 * stride + g] = 1. - pk.remaining[g];
            out[6 + 4 * stride + g] = pk.k[g];
        }
    }
};

void step_fresh(Trial& t, FreshWater& water, int mode, int slot, double before,
                double* receipt, double* log) {
    const auto options = t.windows(mode);
    const int count = int(std::min({t.windows(1).size(), t.windows(2).size(), t.windows(3).size()}));
    if (!count) throw std::domain_error("empty window list");
    const Chain force = t.contact_gradient();
    auto internal = [&](const Vec& q) { return fit::internal(t.aa, t.spring, q); };
    double best = 0., amount = 0.;
    crank::Hinge pick{-1, -1};
    constexpr double eps = 1.e-5;
    const int phase_slot = slot % 4;  // safe for all slots 0..7, preserves 0..3 identically!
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
    if (!best) return;
    for (int k = 0; k < 10; ++k, amount *= .5) {
        receipt[0] = k + 1;
        auto q = t.propose_hinge(pick, amount);
        const double peak = fit::peak(t.p->frames, q.x);
        if (peak > .4 || !crank::allowed(t.initial, t.angles, q.angle)) continue;
        double external = 0.;
        if (!water.evaluate(t, q.x, external)) {
            ++t.degenerate_proposals;
            continue;
        }
        const double score = external + (internal(q.angle) - t.ref);
        if (!(score < before - 1.e-10)) continue;
        t.install(q.x, q.angle, water.proposed, water.shift(water.proposed));
        if (std::abs(t.energy() - score) > 1.e-7) throw std::domain_error("step rebuild");
        log[2] = amount;
        receipt[1] = peak;
        receipt[2] = before - score;
        return;
    }
}

inline void write_checkpoint(Trial& t, FreshWater& water, double* vals, int* st_out,
                             double* field_out, double* bb_out, double* shells_out) {
    auto& pk = *t.p;
    t.energy();
    vals[0] = pk.clash;
    vals[1] = pk.polar;
    vals[2] = t.change();
    vals[3] = pk.lag;
    vals[4] = t.v_eq;
    vals[5] = t.background_change;
    vals[6] = t.hb_eq_shift;
    vals[7] = t.hb_lag;
    vals[8] = t.np_lag;
    for (int i = 0; i < t.n; ++i) {
        st_out[i] = pk.state[i];
        for (int j = 0; j <= OXY; ++j) {
            V v = pk.frames[i][j];
            double* w = bb_out + 12 * i + 3 * j;
            w[0] = v.x; w[1] = v.y; w[2] = v.z;
        }
    }
    const ShellState s = water.calc(pk.frames);
    if (s.degenerate) throw std::domain_error("degenerate checkpoint geometry");
    // shells_out: 3*n x 6 -> [b_iso, b_fwd, b_cone, b_hemi, b_rev, r_sat]
    for (int g : pk.active) {
        field_out[3 * g] = 1. - pk.remaining[g];
        field_out[3 * g + 1] = pk.k[g];
        field_out[3 * g + 2] = s.s_iso[g];
        shells_out[6 * g] = s.b_iso[g];
        shells_out[6 * g + 1] = s.b_fwd[g];
        shells_out[6 * g + 2] = s.b_cone[g];
        shells_out[6 * g + 3] = s.b_hemi[g];
        shells_out[6 * g + 4] = s.b_rev[g];
        shells_out[6 * g + 5] = s.r_sat[g];
    }
}

} // namespace dirmodel

// Query exact HB edge count (nh) and phase-resolved NP state count (n_np).
extern "C" int directional_counts(int n, const int* aa, const double* data,
                                  int* nh_out, int* n_np_out) {
    try {
        dirmodel::ShellCalc calc(n, aa, data);
        *nh_out = calc.nh();
        *n_np_out = calc.n_np();
        return 0;
    } catch (const std::exception&) { return 700; }
}

// Export all directional shell evaluations (b_iso, b_fwd, b_cone, b_hemi, b_rev, s_iso, s_fwd, r_sat),
// offsets[5] = [burial, shielded, np_cap_avg, np_pair_eq, hb_eq], and optional HB/NP edge vectors.
extern "C" int directional_shell(int n, const int* aa, const double* data, const double* xyz,
                                 double* shells_out, double* offsets_out,
                                 int* hb_meta_out, double* hb_c_out,
                                 int* np_meta_out, double* np_w_out, double* np_c_out) {
    try {
        Chain frames(n);
        for (int i = 0; i < n; ++i) for (int j = 0; j < 8; ++j) {
            const double* v = xyz + 24 * i + 3 * j;
            frames[i][j] = {v[0], v[1], v[2]};
        }
        dirmodel::ShellCalc calc(n, aa, data);
        const auto st = calc(frames);
        if (st.degenerate) return 702;
        // shells_out: 3*n x 8 -> [b_iso, b_fwd, b_cone, b_hemi, b_rev, s_iso, s_fwd, r_sat]
        for (int g = 0; g < 3 * n; ++g) {
            shells_out[8 * g + 0] = st.b_iso[g];
            shells_out[8 * g + 1] = st.b_fwd[g];
            shells_out[8 * g + 2] = st.b_cone[g];
            shells_out[8 * g + 3] = st.b_hemi[g];
            shells_out[8 * g + 4] = st.b_rev[g];
            shells_out[8 * g + 5] = st.s_iso[g];
            shells_out[8 * g + 6] = st.s_fwd[g];
            shells_out[8 * g + 7] = st.r_sat[g];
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
                if (np_w_out) np_w_out[s] = ns[s].weight;
            }
        }
        if (np_c_out) std::copy(st.c_np.begin(), st.c_np.end(), np_c_out);
        return 0;
    } catch (const std::exception&) { return 701; }
}

// Off-panel multi-step-size derivative probe verifying decomposed tangent
// (internal + contact_gradient + FreshWater::partial) against direct full-energy central diffs.
extern "C" int directional_tangent_probe(int n, const int* aa, const double* data, const double* xyz,
                                         const double* b_in, const double* r_sat_in,
                                         const double* spring, const double* torsions, int start,
                                         int shell_mode, int site_law, int hb_mode, int np_mode,
                                         double polar_scale, int mode, double h_eps,
                                         double* solver_slopes_out, double* direct_slopes_out,
                                         int* count_out) {
    try {
        dirmodel::Trial t(n, aa, data, xyz, b_in, r_sat_in, spring, torsions,
                          start, 3, shell_mode, site_law, hb_mode, np_mode, polar_scale);
        dirmodel::FreshWater water(t);
        t.bind_initial_lattices(water.initial, water.calc.np_states());
        if (site_law == dirmodel::DSITE_SAT_CLR) t.warm_init_sites();
        t.energy();
        const Chain force = t.contact_gradient();
        auto internal = [&](const dirmodel::Vec& q) { return fit::internal(t.aa, t.spring, q); };
        const auto opts = t.windows(mode);
        constexpr double eps_solver = 1.e-5;
        int k = 0;
        for (auto h : opts) {
            auto a = t.propose_hinge(h, eps_solver), b = t.propose_hinge(h, -eps_solver);
            double pa_val = 0., pb_val = 0.;
            if (!water.partial(t, a.x, pa_val) || !water.partial(t, b.x, pb_val)) return 705;
            double diff = internal(a.angle) - internal(b.angle);
            for (int i = 0; i < n; ++i) for (int j = 0; j <= HYD; ++j)
                diff += dot(force[i][j], a.x[i][j] - b.x[i][j]);
            diff += pa_val - pb_val;
            solver_slopes_out[k] = diff / (2. * eps_solver);

            auto fa = t.propose_hinge(h, h_eps), fb = t.propose_hinge(h, -h_eps);
            double ea = 0., eb = 0.;
            if (!water.evaluate(t, fa.x, ea) || !water.evaluate(t, fb.x, eb)) return 706;
            ea += internal(fa.angle) - t.ref;
            eb += internal(fb.angle) - t.ref;
            direct_slopes_out[k] = (ea - eb) / (2. * h_eps);
            ++k;
        }
        *count_out = k;
        return 0;
    } catch (const std::exception&) { return 704; }
}

// Primary 8-move / 64-sweep study runner with dual move-4 (sweep 32) and move-8 (sweep 64) checkpoints.
// values[9], mid_values[9]: clash, polar, internal, site_lag, site_veq, solvent_eq_shift, hb_eq_shift, hb_lag, np_lag
// ledger:  8 x (22 + 12*n) -> [i, j, amount, count, pre(9), post(9), bb(12*n)]
// history: 8 x 2 x (6 + 15*n) -> [burial, shielded, np_cap_avg, np_pair_eq, hb_eq, np_lin, b_iso(3n), b_fwd(3n), s_iso(3n), I(3n), K(3n)]
// field / mid_field: 3*n x 3 -> [I, K, s_iso]
// shells / mid_shells: 3*n x 6 -> [b_iso, b_fwd, b_cone, b_hemi, b_rev, r_sat]
// trace: 193 (1 + 3*64), steps: 8 x 3
// hb_meta: nh x 2, hb_trace: nh x 12 -> [c0, c_post0..7, k0, k_mid, k_end]
// np_meta: n_np x 4, np_w: n_np, np_trace: n_np x 12 -> [c0, c_post0..7, k0, k_mid, k_end]
// diag_counts[3]: [degenerate_proposals, hb_prop_zero_sup, np_prop_zero_sup]
extern "C" int directional_run(int n, const int* aa, const double* data, const double* xyz,
                               const double* b_in, const double* r_sat_in,
                               const double* spring, const double* initial, int start, int gated,
                               int motion, int shell_mode, int site_law, int hb_mode, int np_mode,
                               double polar_scale,
                               double* values, int* state, double* field, double* bb, double* shells,
                               double* mid_values, int* mid_state, double* mid_field, double* mid_bb,
                               double* mid_shells,
                               double* angles, double* hits, double* init_hits,
                               double* trace, double* steps, double* ledger, double* history,
                               int* hb_meta, double* hb_trace,
                               int* np_meta, double* np_w, double* np_trace,
                               int* diag_counts) {
    try {
        if ((motion != 3 && motion != 4) || gated != 3) return 720;
        if (shell_mode < 0 || shell_mode > dirmodel::SHELL_ISO_AMP) return 721;
        if (site_law < 0 || site_law > dirmodel::DSITE_SAT_CLR) return 722;
        if (hb_mode < 0 || hb_mode > bbmodel::HB_LIVE) return 723;
        if (np_mode < 0 || np_mode > dirmodel::NP_LIVE) return 724;
        if (!(polar_scale > 0. && std::isfinite(polar_scale))) return 725;
        if (site_law == dirmodel::DSITE_SAT_CLR && std::abs(polar_scale - 1.0) > 1.e-15) return 726;

        dirmodel::Trial t(n, aa, data, xyz, b_in, r_sat_in, spring, initial,
                          start, gated, shell_mode, site_law, hb_mode, np_mode, polar_scale);
        dirmodel::FreshWater water(t);
        t.bind_initial_lattices(water.initial, water.calc.np_states());
        if (site_law == dirmodel::DSITE_SAT_CLR) t.warm_init_sites();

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
        const auto& nps = water.calc.np_states();
        for (int u = 0; u < n_np; ++u) {
            np_meta[4 * u + 0] = nps[u].res_a;
            np_meta[4 * u + 1] = nps[u].res_b;
            np_meta[4 * u + 2] = nps[u].phase_idx;
            np_meta[4 * u + 3] = nps[u].edge_idx;
            np_w[u] = nps[u].weight;
            np_trace[12 * u + 0] = t.c_np[u];
            np_trace[12 * u + 9] = t.k_np[u];
        }

        t.energy();
        for (const auto& e : t.p->edges) for (auto h : e.get(t.p->state).contacts)
            init_hits[3 * n * h.g + h.h] = 1. - h.free;

        trace[0] = t.energy();
        for (int s = 0; s < dirmodel::N_SWEEPS; ++s) {
            if (s % 2) for (auto it = t.p->moves.rbegin(); it != t.p->moves.rend(); ++it) t.turn(*it, s);
            else for (const auto& mv : t.p->moves) t.turn(mv, s);
            double* out = trace + 1 + 3 * s;
            out[0] = t.energy();
            if (s % 8 == 3) {
                const int slot = s / 8;
                double* log = ledger + slot * (22 + 12 * n);
                auto record = [&](int side) {
                    double* v = log + 4 + 9 * side;
                    t.energy();
                    v[0] = t.p->clash;
                    v[1] = t.p->polar;
                    v[2] = t.change();
                    v[3] = t.p->lag;
                    v[4] = t.v_eq;
                    v[5] = t.background_change;
                    v[6] = t.hb_eq_shift;
                    v[7] = t.hb_lag;
                    v[8] = t.np_lag;
                    water.snapshot(t, history + (2 * slot + side) * (6 + 15 * n));
                };
                record(0);
                dirmodel::step_fresh(t, water, motion - 1, slot, out[0], steps + 3 * slot, log);
                record(1);
                for (int e = 0; e < nh; ++e) hb_trace[12 * e + 1 + slot] = t.c_hb[e];
                for (int u = 0; u < n_np; ++u) np_trace[12 * u + 1 + slot] = t.c_np[u];
                double* dest = log + 22;
                for (const auto& row : t.p->frames) for (int j = 0; j <= OXY; ++j) {
                    *dest++ = row[j].x; *dest++ = row[j].y; *dest++ = row[j].z;
                }
            }
            out[1] = t.energy();
            if (site_law == dirmodel::DSITE_SAT_CLR) {
                for (int g : t.p->active) {
                    const double r = t.r_sat[g];
                    const double c = std::min(t.burial[g], 1. - t.p->remaining[g]);
                    double& k = t.p->k[g];
                    k += c * cap::bessel(k).response - 2. * k / r;
                    const double hi = std::max(3.0, 0.5 * r + 2.0);
                    if (!(k >= 0. && k <= hi && std::isfinite(k)))
                        throw std::domain_error("site K bounds");
                }
            }
            if (hb_mode == bbmodel::HB_LIVE) t.step_hb_living();
            if (np_mode == dirmodel::NP_LIVE) t.step_np_living();
            out[2] = t.energy();

            if (s == dirmodel::MID_SWEEP) {
                dirmodel::write_checkpoint(t, water, mid_values, mid_state, mid_field, mid_bb, mid_shells);
                for (int e = 0; e < nh; ++e) hb_trace[12 * e + 10] = t.k_hb[e];
                for (int u = 0; u < n_np; ++u) np_trace[12 * u + 10] = t.k_np[u];
            }
        }
        for (int e = 0; e < nh; ++e) hb_trace[12 * e + 11] = t.k_hb[e];
        for (int u = 0; u < n_np; ++u) np_trace[12 * u + 11] = t.k_np[u];

        dirmodel::write_checkpoint(t, water, values, state, field, bb, shells);
        std::copy(t.angles.begin(), t.angles.end(), angles);
        for (const auto& e : t.p->edges) for (auto h : e.get(t.p->state).contacts)
            hits[3 * n * h.g + h.h] = 1. - h.free;

        diag_counts[0] = t.degenerate_proposals;
        diag_counts[1] = t.hb_prop_zero_sup;
        diag_counts[2] = t.np_prop_zero_sup;
        return 0;
    } catch (const std::exception&) { return 729; }
}

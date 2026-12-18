// Responsive backbone H-bond + bounded 3D coordination CliffordCLR solver (Rung 31).
// Includes capacity_model.cpp unchanged so all prior studies and parity checks
// remain intact. No native coordinates, contacts, labels, or neural models.
#include "capacity_model.cpp"
#include <algorithm>
#include <cmath>
#include <cstring>
#include <limits>
#include <memory>
#include <stdexcept>
#include <utility>
#include <vector>

namespace bbmodel {

using elastic::Vec;
using tips::Cell;
using tips::Edge;
using tips::Match;
using tips::Move;

constexpr double HB_WEIGHT = 22.0;
constexpr double HB_R = 6.0;
constexpr double R_CAP = 12.0;

enum CoordMode {
    COORD_R6 = 0,
    COORD_UNB = 1,
    COORD_SAT = 2
};

enum SiteLaw {
    SITE_LAG = 0,
    SITE_CLR = 1,
    SITE_EQ = 2,
    SITE_BLIND = 3
};

enum HbMode {
    HB_HELD = 0,
    HB_EQ = 1,
    HB_FIXED = 2,
    HB_LIVE = 3
};

inline double sat_coord(int n_local, double s_raw) {
    const double H = R_CAP - double(n_local);
    return double(n_local) + (H * s_raw) / (H + s_raw);
}

inline double eff_r(int coord_mode, double r_unb, double r_sat) {
    if (coord_mode == COORD_R6) return 6.0;
    return (coord_mode == COORD_UNB) ? r_unb : r_sat;
}

inline cap::SiteTerms site_terms(int coord_mode, int site_law, double b,
                                 double r_unb, double r_sat, double I,
                                 double k, double log_k, double alpha) {
    const double r = eff_r(coord_mode, r_unb, r_sat);
    const double c = std::min(b, I);
    const double polar = cap::WEIGHT * (b - c);
    if (site_law == SITE_EQ) {
        const double v_eq = cap::WEIGHT * cap::minimum(c, r);
        return {polar, v_eq, 0., polar + v_eq};
    }
    const double v_k = k * k / r - c * log_k;
    const double v_min_c = cap::minimum(c, r);
    const double lag = cap::WEIGHT * (v_k - v_min_c);
    if (site_law == SITE_CLR) {
        return {polar, cap::WEIGHT * v_min_c, lag, polar + cap::WEIGHT * v_k};
    }
    if (site_law == SITE_BLIND) {
        const double v_eq = cap::WEIGHT * alpha * cap::minimum(b, r);
        return {polar, v_eq, lag, polar + v_eq + lag};
    }
    // SITE_LAG
    return {polar, 0., lag, polar + lag};
}

// Shell calculator reusing the single model.environment() pass for both
// hydrophobic/burial/shell terms and directed cooperative backbone H-bonds.
struct ShellState {
    Vec b, s, r_unb, r_sat, c_hb;
    double burial, shielded, hb_eq;
};

class ShellCalc {
    Vec zeros;
    water::Solver model;
    std::vector<exchange::Group> sites;
    std::vector<int> hb_donor, hb_acceptor;

    double neighbor_sum(exchange::Group site) const {
        const V point = model.x[site.i][site.slot];
        double sum = 0.;
        for (int j = 0; j < model.n; ++j) if (std::abs(j - site.i) >= 3) {
            const V d = model.x[j][CA] - point;
            const double r2 = dot(d, d);
            if (r2 < 10.5 * 10.5) sum += exchange::fall(std::sqrt(r2), 5.5, 10.5).value;
        }
        return sum;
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
    }

    int nh() const { return model.envt.nh; }
    const std::vector<int>& donors() const { return hb_donor; }
    const std::vector<int>& acceptors() const { return hb_acceptor; }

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
        Vec c_hb(model.c.begin(), model.c.begin() + nh_count);
        double hb_eq = 0.;
        for (int e = 0; e < nh_count; ++e) {
            const double ce = c_hb[e];
            if (HB_R * ce > 4.0) hb_eq += HB_WEIGHT * cap::minimum(ce, HB_R);
        }
        ShellState result{
            Vec(3 * model.n, -1.), Vec(3 * model.n, -1.),
            Vec(3 * model.n, -1.), Vec(3 * model.n, -1.),
            std::move(c_hb), model.envt.burial, 0., hb_eq
        };
        for (int phase : {2, 6, 10}) {
            for (int i = 0; i < model.n; ++i)
                model.x[i][TIP] = tip_at(model.x[i], model.reach[i], phase);
            for (auto site : sites) {
                const int g = 3 * site.i + (site.slot == HYD ? 0 : site.slot == OXY ? 1 : 2);
                if (site.slot != TIP) {
                    if (phase == 2) {
                        const double sum = neighbor_sum(site);
                        result.s[g] = sum;
                        result.b[g] = sum / (6. + sum);
                    }
                } else {
                    if (phase == 2) { result.b[g] = 0.; result.s[g] = 0.; }
                    const double sum = neighbor_sum(site);
                    result.s[g] += sum / 3.;
                    result.b[g] += (sum / (6. + sum)) / 3.;
                }
            }
            for (const auto& link : model.links) if (link.kind == elastic::NONPOLAR) {
                const int e = link.index;
                model.c[e] = elastic::alignment<false>(model.x, link, model.coop[e], model.slope[e]).c;
            }
            model.measure(false);
            double pair = 0.;
            for (double z : model.loads) pair -= z;
            result.shielded += (pair + model.cap) / 3.;
        }
        for (int g = 0; g < 3 * model.n; ++g) {
            if (result.b[g] >= 0.) {
                const int i = g / 3;
                const int n_local = std::min(2, i) + std::min(2, model.n - 1 - i);
                result.r_unb[g] = double(n_local) + result.s[g];
                result.r_sat[g] = sat_coord(n_local, result.s[g]);
            }
        }
        return result;
    }
};

struct Trial {
    int n;
    const int* aa;
    const double *data, *spring;
    int rule, coord_mode, site_law, hb_mode;
    double alpha;
    Vec angles, initial, burial, r_unb, r_sat;
    double ref;
    double background_change = 0.;
    std::unique_ptr<tips::Packing> p;
    double v_eq = 0.;

    // Backbone H-bond state (size nh)
    int nh = 0;
    Vec c_hb, k_hb, log_hb;
    double hb_eq_init = 0., hb_eq_cur = 0.;
    double hb_quad = 0., hb_lin = 0., hb_eq_shift = 0., hb_lag = 0.;

    Trial(int size, const int* ids, const double* params, const double* xyz,
          const double* b_init, const double* r_unb_init, const double* r_sat_init,
          const double* stiff, const double* torsions, int start, int gated,
          int c_mode, int s_law, int h_mode, double blind_alpha)
        : n(size), aa(ids), data(params), spring(stiff), rule(gated),
          coord_mode(c_mode), site_law(s_law), hb_mode(h_mode), alpha(blind_alpha),
          angles(torsions, torsions + 6 * n - 2), initial(angles),
          burial(b_init, b_init + 3 * n),
          r_unb(r_unb_init, r_unb_init + 3 * n),
          r_sat(r_sat_init, r_sat_init + 3 * n),
          ref(fit::internal(aa, spring, angles)),
          p(new tips::Packing(n, aa, data, xyz, burial.data(), nullptr, start, true, false)) {
        if (rule) fit::restrict_grid(*p, rule);
        p->omit_polar = false;
        const double k0 = cap::optimal_k(.88, 6.);
        std::fill(p->k.begin(), p->k.end(), k0);
    }

    void bind_initial_hb(const ShellState& s0) {
        nh = int(s0.c_hb.size());
        c_hb = s0.c_hb;
        hb_eq_init = s0.hb_eq;
        hb_eq_cur = s0.hb_eq;
        const double k0 = cap::optimal_k(.88, 6.);
        k_hb.assign(nh, k0);
        log_hb.assign(nh, 0.);
        if (hb_mode == HB_EQ) {
            for (int e = 0; e < nh; ++e)
                k_hb[e] = (HB_R * c_hb[e] > 4.0) ? cap::optimal_k(c_hb[e], HB_R) : 0.;
            update_hb_coeff();
        } else if (hb_mode == HB_FIXED || hb_mode == HB_LIVE) {
            warm_init_hb();
        } else {
            // HB_HELD: populate equilibrium K_hb for diagnostics only; zero search contribution
            for (int e = 0; e < nh; ++e)
                k_hb[e] = (HB_R * c_hb[e] > 4.0) ? cap::optimal_k(c_hb[e], HB_R) : 0.;
            update_hb_coeff();
        }
        eval_hb_terms();
    }

    void update_hb_coeff() {
        double quad = 0.;
        double prev = -1.;
        double prev_log = 0.;
        for (int e = 0; e < nh; ++e) {
            const double z = k_hb[e];
            if (!(z >= 0. && z <= 3. && std::isfinite(z)))
                throw std::domain_error("hb K out of bounds");
            if (z != prev) {
                prev_log = cap::bessel(z).log_i0;
                prev = z;
            }
            log_hb[e] = prev_log;
            quad += z * z;
        }
        hb_quad = HB_WEIGHT * (quad / HB_R);
    }

    void warm_init_hb() {
        for (int w = 0; w < 8; ++w) {
            for (int e = 0; e < nh; ++e) {
                double& k = k_hb[e];
                const double ce = c_hb[e];
                if (ce == 0.) {
                    k *= (2.0 / 3.0);
                } else {
                    k += ce * cap::bessel(k).response - k / 3.0;
                }
                if (!(k > 0. && k <= 3.0 && std::isfinite(k)))
                    throw std::domain_error("warm hb K");
            }
        }
        update_hb_coeff();
    }

    void step_hb_living() {
        for (int e = 0; e < nh; ++e) {
            double& k = k_hb[e];
            const double ce = c_hb[e];
            if (ce == 0.) {
                k *= (2.0 / 3.0);
            } else {
                k += ce * cap::bessel(k).response - k / 3.0;
            }
            if (!(k > 0. && k <= 3.0 && std::isfinite(k)))
                throw std::domain_error("live hb K");
        }
        update_hb_coeff();
    }

    void eval_hb_terms() {
        if (hb_mode == HB_HELD) {
            hb_lin = 0.;
            hb_eq_shift = 0.;
            hb_lag = 0.;
            return;
        }
        if (hb_mode == HB_EQ) {
            hb_lin = 0.;
            hb_eq_shift = hb_eq_cur - hb_eq_init;
            hb_lag = 0.;
            return;
        }
        double lin = 0.;
        for (int e = 0; e < nh; ++e) {
            if (c_hb[e] > 0.) lin -= HB_WEIGHT * c_hb[e] * log_hb[e];
        }
        hb_lin = lin;
        const double hb_tot = hb_quad + hb_lin;
        hb_eq_shift = hb_eq_cur - hb_eq_init;
        hb_lag = hb_tot - hb_eq_cur;
        if (hb_lag < -1.e-8) throw std::domain_error("negative hb lag");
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
            if (site_law == SITE_EQ) {
                const double c = std::min(burial[g], 1. - pk.remaining[g]);
                pk.k[g] = cap::optimal_k(c, eff_r(coord_mode, r_unb[g], r_sat[g]));
            }
            pk.logs[g] = cap::bessel(pk.k[g]).log_i0;
            const auto st = site_terms(coord_mode, site_law, burial[g], r_unb[g], r_sat[g],
                                       1. - pk.remaining[g], pk.k[g], pk.logs[g], alpha);
            pk.polar += st.polar;
            v_eq += st.v_eq;
            pk.lag += st.lag;
        }
        return pk.clash + pk.bonds.bonus + pk.polar + v_eq + pk.lag;
    }

    double energy() {
        eval_hb_terms();
        return full_packing() + change() + background_change + hb_eq_shift + hb_lag;
    }

    void warm_init_sites() {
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

    // Rotamer coordinate sweep (HB depends only on backbone, so invariant across rotamers).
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
                const double b = burial[g];
                const double r = eff_r(coord_mode, r_unb[g], r_sat[g]);
                const double c = std::min(b, 1. - pk.remaining[g]);
                if (site_law == SITE_CLR) {
                    cost -= cap::WEIGHT * c * (1. + pk.logs[g]);
                } else if (site_law == SITE_EQ) {
                    cost += cap::WEIGHT * (-c + cap::minimum(c, r));
                } else {
                    // SITE_LAG and SITE_BLIND (v_eq(b, r) independent of I)
                    cost -= cap::WEIGHT * (c * (1. + pk.logs[g]) + cap::minimum(c, r));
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

    // Contact Cartesian gradient holding shell (B, r, c_hb) and (K_site, K_hb) fixed.
    Chain contact_gradient() const {
        const auto& pk = *p;
        auto poses = fit::current(pk, pk.frames);
        Vec adj(3 * n);
        for (int g : pk.active) {
            const double e = 1. - pk.remaining[g];
            if (e < burial[g]) {
                const double r = eff_r(coord_mode, r_unb[g], r_sat[g]);
                double dc = 0.;
                if (site_law == SITE_CLR) {
                    dc = -cap::WEIGHT * (1. + pk.logs[g]);
                } else if (site_law == SITE_EQ) {
                    dc = -cap::WEIGHT * (1. + cap::bessel(cap::optimal_k(e, r)).log_i0);
                } else {
                    dc = -cap::WEIGHT * (1. + pk.logs[g] - cap::bessel(cap::optimal_k(e, r)).log_i0);
                }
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

    double evaluate_at(const Chain& x, const Vec& b_use,
                       const Vec& r_unb_use, const Vec& r_sat_use) const {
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
            const auto st = site_terms(coord_mode, site_law, b_use[g], r_unb_use[g], r_sat_use[g],
                                       1. - free_frac[g], pk.k[g], pk.logs[g], alpha);
            cost += st.search;
        }
        return cost;
    }

    void install(const Chain& x, const Vec& next_angles, const ShellState& s, double bg_shift) {
        burial = s.b;
        r_unb = s.r_unb;
        r_sat = s.r_sat;
        c_hb = s.c_hb;
        hb_eq_cur = s.hb_eq;
        if (hb_mode == HB_EQ || hb_mode == HB_HELD) {
            for (int e = 0; e < nh; ++e)
                k_hb[e] = (HB_R * c_hb[e] > 4.0) ? cap::optimal_k(c_hb[e], HB_R) : 0.;
            update_hb_coeff();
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
        for (int j = 0; j < 3 * t.n; ++j) {
            if (std::abs(initial.b[j] - t.burial[j]) > 1.e-8)
                throw std::domain_error("initial shell b mismatch");
            if (t.burial[j] >= 0.) {
                if (std::abs(initial.r_unb[j] - t.r_unb[j]) > 1.e-8)
                    throw std::domain_error("initial shell r_unb mismatch");
                if (std::abs(initial.r_sat[j] - t.r_sat[j]) > 1.e-8)
                    throw std::domain_error("initial shell r_sat mismatch");
            }
        }
    }

    double shift(const ShellState& s) const {
        return (s.burial - initial.burial) + (s.shielded - initial.shielded);
    }

    // Exact shell + HB partial at fixed I, K_site, and K_hb.
    // For HB_FIXED / HB_LIVE, the quadratic K^2/6 cancels identically across
    // geometry probes, so only the linear -22 * sum c_e(x) * log I0(K_e) term enters.
    double partial(const Trial& t, const Chain& x) {
        const ShellState s = calc(x);
        double value = shift(s);
        const auto& pk = *t.p;
        for (int g : pk.active) {
            const auto st = site_terms(t.coord_mode, t.site_law, s.b[g], s.r_unb[g], s.r_sat[g],
                                       1. - pk.remaining[g], pk.k[g], pk.logs[g], t.alpha);
            value += st.search;
        }
        if (t.hb_mode == HB_EQ) {
            value += s.hb_eq;
        } else if (t.hb_mode == HB_FIXED || t.hb_mode == HB_LIVE) {
            double lin = 0.;
            for (int e = 0; e < t.nh; ++e) {
                if (s.c_hb[e] > 0.) lin -= HB_WEIGHT * s.c_hb[e] * t.log_hb[e];
            }
            value += lin;
        }
        return value;
    }

    double evaluate(const Trial& t, const Chain& x) {
        proposed = calc(x);
        double hb_part = 0.;
        if (t.hb_mode == HB_EQ) {
            hb_part = proposed.hb_eq - initial.hb_eq;
        } else if (t.hb_mode == HB_FIXED || t.hb_mode == HB_LIVE) {
            double lin = 0.;
            for (int e = 0; e < t.nh; ++e) {
                if (proposed.c_hb[e] > 0.) lin -= HB_WEIGHT * proposed.c_hb[e] * t.log_hb[e];
            }
            hb_part = (t.hb_quad + lin) - initial.hb_eq;
        }
        return t.evaluate_at(x, proposed.b, proposed.r_unb, proposed.r_sat)
               + shift(proposed) + hb_part;
    }

    void snapshot(const Trial& t, double* out) {
        const auto& pk = *t.p;
        const ShellState s = calc(pk.frames);
        if (std::abs(s.hb_eq - t.hb_eq_cur) > 1.e-8)
            throw std::domain_error("snapshot hb_eq drift");
        out[0] = s.burial;
        out[1] = s.shielded;
        out[2] = s.hb_eq;
        const int stride = 3 * t.n;
        for (int g : pk.active) {
            out[3 + g] = s.b[g];
            out[3 + stride + g] = s.s[g];
            out[3 + 2 * stride + g] = s.r_sat[g];
            out[3 + 3 * stride + g] = 1. - pk.remaining[g];
            out[3 + 4 * stride + g] = pk.k[g];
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
    for (int k = 0; k < count; ++k) {
        const crank::Hinge h = options[((8 * k + 2 * slot + 1) * options.size()) / (8 * count)];
        auto a = t.propose_hinge(h, eps), b = t.propose_hinge(h, -eps);
        double diff = internal(a.angle) - internal(b.angle);
        for (int i = 0; i < t.n; ++i) for (int j = 0; j <= HYD; ++j)
            diff += dot(force[i][j], a.x[i][j] - b.x[i][j]);
        const double plus = water.partial(t, a.x);
        diff += plus - water.partial(t, b.x);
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
        const double external = water.evaluate(t, q.x);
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

inline int write_output(Trial& t, double* values, int* state, double* positions, char* names,
                        double* field, double* bb, double* angles, double* hits) {
    const int n = t.n;
    auto& pk = *t.p;
    t.energy();
    values[0] = pk.clash;
    values[1] = pk.polar;
    values[2] = t.change();
    values[3] = pk.lag;
    values[4] = t.v_eq;
    values[5] = t.background_change;
    values[6] = t.hb_eq_shift;
    values[7] = t.hb_lag;
    std::copy(t.angles.begin(), t.angles.end(), angles);
    for (int i = 0; i < n; ++i) {
        state[i] = pk.state[i];
        for (int j = 0; j <= OXY; ++j) {
            V v = pk.frames[i][j];
            double* w = bb + 12 * i + 3 * j;
            w[0] = v.x; w[1] = v.y; w[2] = v.z;
        }
        int slot = 10 * i;
        auto atoms = tips::build(pk.frames[i], t.aa[i], pk.state[i]);
        if (atoms.size() > 10) return 301;
        for (const auto& a : atoms) {
            if (a.name.size() >= 5) return 302;
            std::memcpy(names + 5 * slot, a.name.c_str(), a.name.size() + 1);
            double* v = positions + 3 * slot++;
            v[0] = a.pos.x; v[1] = a.pos.y; v[2] = a.pos.z;
        }
    }
    for (int g : pk.active) {
        field[4 * g] = 1. - pk.remaining[g];
        field[4 * g + 1] = pk.k[g];
        field[4 * g + 2] = t.r_unb[g];
        field[4 * g + 3] = t.r_sat[g];
    }
    for (const auto& e : pk.edges) for (auto h : e.get(pk.state).contacts)
        hits[3 * n * h.g + h.h] = 1. - h.free;
    return 0;
}

} // namespace bbmodel

// Query exact backbone H-bond edge count nh for sequence (n, aa, data).
extern "C" int backbone_nh(int n, const int* aa, const double* data, int* nh_out) {
    try {
        bbmodel::ShellCalc calc(n, aa, data);
        *nh_out = calc.nh();
        return 0;
    } catch (const std::exception&) { return 600; }
}

// Export extended shell calculator (B, S, r_unb, r_sat, [burial, shielded, hb_eq], optional HB edges & c_hb).
extern "C" int backbone_shell(int n, const int* aa, const double* data, const double* xyz,
                              double* b_out, double* s_out, double* r_unb_out, double* r_sat_out,
                              double* offsets_out, int* hb_meta_out, double* hb_c_out) {
    try {
        Chain frames(n);
        for (int i = 0; i < n; ++i) for (int j = 0; j < 8; ++j) {
            const double* v = xyz + 24 * i + 3 * j;
            frames[i][j] = {v[0], v[1], v[2]};
        }
        bbmodel::ShellCalc calc(n, aa, data);
        const auto st = calc(frames);
        std::copy(st.b.begin(), st.b.end(), b_out);
        std::copy(st.s.begin(), st.s.end(), s_out);
        std::copy(st.r_unb.begin(), st.r_unb.end(), r_unb_out);
        std::copy(st.r_sat.begin(), st.r_sat.end(), r_sat_out);
        offsets_out[0] = st.burial;
        offsets_out[1] = st.shielded;
        offsets_out[2] = st.hb_eq;
        if (hb_meta_out) {
            const auto& ds = calc.donors();
            const auto& as = calc.acceptors();
            for (int e = 0; e < calc.nh(); ++e) {
                hb_meta_out[2 * e] = ds[e];
                hb_meta_out[2 * e + 1] = as[e];
            }
        }
        if (hb_c_out) std::copy(st.c_hb.begin(), st.c_hb.end(), hb_c_out);
        return 0;
    } catch (const std::exception&) { return 601; }
}

// Measure directional hinge slopes of 1.60 * sum V_min(c, r_mode) and 1.60 * sum V_min(B, r_mode)
// at fixed rotamers for disjoint blind-compaction scale calibration.
extern "C" int backbone_slope_probe(int n, const int* aa, const double* data, const double* xyz,
                                    const double* b_in, const double* r_unb_in, const double* r_sat_in,
                                    const double* spring, const double* torsions, int mode, int start,
                                    int coord_mode, double* slope_clr_out, double* slope_blind_out,
                                    int* count_out) {
    try {
        if (coord_mode != bbmodel::COORD_UNB && coord_mode != bbmodel::COORD_SAT) return 602;
        bbmodel::Trial t(n, aa, data, xyz, b_in, r_unb_in, r_sat_in, spring, torsions,
                         start, 3, coord_mode, bbmodel::SITE_EQ, bbmodel::HB_HELD, 1.0);
        bbmodel::ShellCalc calc(n, aa, data);
        for (int s = 0; s < 4; ++s) {
            if (s % 2) for (auto it = t.p->moves.rbegin(); it != t.p->moves.rend(); ++it) t.turn(*it, s);
            else for (const auto& mv : t.p->moves) t.turn(mv, s);
        }
        t.full_packing();
        auto eval_rewards = [&](const Chain& x) {
            const auto st = calc(x);
            auto a = fit::current(*t.p, x);
            bbmodel::Vec free_frac(3 * n, 1.);
            for (int i = 0; i < n; ++i) for (int j = i + 1; j < n; ++j) {
                auto d = fit::pair(a[i], a[j], 3);
                for (int u = 0; u < 3; ++u) for (int v = 0; v < 3; ++v) if (d.h[u][v] > 0.) {
                    free_frac[3 * i + u] *= 1. - d.h[u][v];
                    free_frac[3 * j + v] *= 1. - d.h[u][v];
                }
            }
            double v_clr = 0., v_blind = 0.;
            for (int g : t.p->active) {
                const double r = bbmodel::eff_r(coord_mode, st.r_unb[g], st.r_sat[g]);
                const double c = std::min(st.b[g], 1. - free_frac[g]);
                v_clr += cap::WEIGHT * cap::minimum(c, r);
                v_blind += cap::WEIGHT * cap::minimum(st.b[g], r);
            }
            return std::pair<double, double>{v_clr, v_blind};
        };
        const auto opts = t.windows(mode);
        constexpr double eps = 1.e-5;
        int k = 0;
        for (auto h : opts) {
            auto pa = t.propose_hinge(h, eps), pb = t.propose_hinge(h, -eps);
            auto va = eval_rewards(pa.x), vb = eval_rewards(pb.x);
            slope_clr_out[k] = (va.first - vb.first) / (2. * eps);
            slope_blind_out[k] = (va.second - vb.second) / (2. * eps);
            ++k;
        }
        *count_out = k;
        return 0;
    } catch (const std::exception&) { return 603; }
}

// Off-panel derivative verification probe: compares the solver's exact decomposed tangent
// (internal + contact_gradient + FreshWater::partial) against direct full-energy central
// differences of FreshWater::evaluate + internal at caller-supplied step size h_eps.
extern "C" int backbone_tangent_probe(int n, const int* aa, const double* data, const double* xyz,
                                      const double* b_in, const double* r_unb_in, const double* r_sat_in,
                                      const double* spring, const double* torsions, int start,
                                      int coord_mode, int site_law, int site_init, int hb_mode,
                                      double blind_alpha, int mode, double h_eps,
                                      double* solver_slopes_out, double* direct_slopes_out,
                                      int* count_out) {
    try {
        bbmodel::Trial t(n, aa, data, xyz, b_in, r_unb_in, r_sat_in, spring, torsions,
                         start, 3, coord_mode, site_law, hb_mode, blind_alpha);
        bbmodel::FreshWater water(t);
        t.bind_initial_hb(water.initial);
        if (site_init == 1 && site_law != bbmodel::SITE_EQ) t.warm_init_sites();
        t.energy();
        const Chain force = t.contact_gradient();
        auto internal = [&](const bbmodel::Vec& q) { return fit::internal(t.aa, t.spring, q); };
        const auto opts = t.windows(mode);
        constexpr double eps_solver = 1.e-5;
        int k = 0;
        for (auto h : opts) {
            auto a = t.propose_hinge(h, eps_solver), b = t.propose_hinge(h, -eps_solver);
            double diff = internal(a.angle) - internal(b.angle);
            for (int i = 0; i < n; ++i) for (int j = 0; j <= HYD; ++j)
                diff += dot(force[i][j], a.x[i][j] - b.x[i][j]);
            diff += water.partial(t, a.x) - water.partial(t, b.x);
            solver_slopes_out[k] = diff / (2. * eps_solver);

            auto fa = t.propose_hinge(h, h_eps), fb = t.propose_hinge(h, -h_eps);
            const double ea = water.evaluate(t, fa.x) + (internal(fa.angle) - t.ref);
            const double eb = water.evaluate(t, fb.x) + (internal(fb.angle) - t.ref);
            direct_slopes_out[k] = (ea - eb) / (2. * h_eps);
            ++k;
        }
        *count_out = k;
        return 0;
    } catch (const std::exception&) { return 604; }
}

// Primary study runner.
// values[8]: clash, polar_deficit, internal_change, site_lag, site_veq, solvent_offset, hb_eq_shift, hb_lag
// ledger: 4 x (20 + 12*n) -> [i, j, amount, count, pre(8), post(8), bb(12*n)]
// history: 4 x 2 x (3 + 15*n) -> [burial, shielded, hb_eq, b(3n), s_raw(3n), r_sat(3n), I(3n), K(3n)]
// field: 3*n x 4 -> [I, K, r_unb, r_sat]
// hb_meta: nh x 2 -> [donor_i, acceptor_j]
// hb_trace: nh x 7 -> [c0, c_post0, c_post1, c_post2, c_post3, k0, k_end]
extern "C" int backbone_run(int n, const int* aa, const double* data, const double* xyz,
                            const double* b_in, const double* r_unb_in, const double* r_sat_in,
                            const double* spring, const double* initial, int start, int gated,
                            int motion, int coord_mode, int site_law, int site_init,
                            int site_live, int hb_mode, double blind_alpha,
                            double* values, int* state, double* positions, char* names,
                            double* field, double* bb, double* angles, double* hits,
                            double* trace, double* steps, double* ledger, double* history,
                            double* init_hits, int* hb_meta, double* hb_trace) {
    try {
        if ((motion != 3 && motion != 4) || gated != 3) return 620;
        if (coord_mode < 0 || coord_mode > bbmodel::COORD_SAT) return 621;
        if (site_law < 0 || site_law > bbmodel::SITE_BLIND) return 622;
        if (site_init != 0 && site_init != 1) return 623;
        if (site_live != 0 && site_live != 1) return 624;
        if (site_law == bbmodel::SITE_EQ && site_live != 0) return 625;
        if (hb_mode < 0 || hb_mode > bbmodel::HB_LIVE) return 626;

        bbmodel::Trial t(n, aa, data, xyz, b_in, r_unb_in, r_sat_in, spring, initial,
                         start, gated, coord_mode, site_law, hb_mode, blind_alpha);
        bbmodel::FreshWater water(t);
        t.bind_initial_hb(water.initial);
        if (site_init == 1 && site_law != bbmodel::SITE_EQ) t.warm_init_sites();

        const int nh = t.nh;
        const auto& ds = water.calc.donors();
        const auto& as = water.calc.acceptors();
        for (int e = 0; e < nh; ++e) {
            hb_meta[2 * e] = ds[e];
            hb_meta[2 * e + 1] = as[e];
            hb_trace[7 * e] = t.c_hb[e];
            hb_trace[7 * e + 5] = t.k_hb[e];
        }

        // Record initial heavy-atom contact matrix before sweep 0
        t.energy();
        for (const auto& e : t.p->edges) for (auto h : e.get(t.p->state).contacts)
            init_hits[3 * n * h.g + h.h] = 1. - h.free;

        trace[0] = t.energy();
        for (int s = 0; s < 32; ++s) {
            if (s % 2) for (auto it = t.p->moves.rbegin(); it != t.p->moves.rend(); ++it) t.turn(*it, s);
            else for (const auto& mv : t.p->moves) t.turn(mv, s);
            double* out = trace + 1 + 3 * s;
            out[0] = t.energy();
            if (s % 8 == 3) {
                const int slot = s / 8;
                double* log = ledger + slot * (20 + 12 * n);
                auto record = [&](int side) {
                    double* v = log + 4 + 8 * side;
                    t.energy();
                    v[0] = t.p->clash;
                    v[1] = t.p->polar;
                    v[2] = t.change();
                    v[3] = t.p->lag;
                    v[4] = t.v_eq;
                    v[5] = t.background_change;
                    v[6] = t.hb_eq_shift;
                    v[7] = t.hb_lag;
                    water.snapshot(t, history + (2 * slot + side) * (3 + 15 * n));
                };
                record(0);
                bbmodel::step_fresh(t, water, motion - 1, slot, out[0], steps + 3 * slot, log);
                record(1);
                for (int e = 0; e < nh; ++e) hb_trace[7 * e + 1 + slot] = t.c_hb[e];
                double* dest = log + 20;
                for (const auto& row : t.p->frames) for (int j = 0; j <= OXY; ++j) {
                    *dest++ = row[j].x; *dest++ = row[j].y; *dest++ = row[j].z;
                }
            }
            out[1] = t.energy();
            if (site_live) {
                for (int g : t.p->active) {
                    const double r = bbmodel::eff_r(coord_mode, t.r_unb[g], t.r_sat[g]);
                    const double c = std::min(t.burial[g], 1. - t.p->remaining[g]);
                    double& k = t.p->k[g];
                    k += c * cap::bessel(k).response - 2. * k / r;
                    const double hi = std::max(3.0, 0.5 * r + 2.0);
                    if (!(k >= 0. && k <= hi && std::isfinite(k)))
                        throw std::domain_error("site K out of bounds");
                }
            }
            if (hb_mode == bbmodel::HB_LIVE) {
                t.step_hb_living();
            }
            out[2] = t.energy();
        }
        for (int e = 0; e < nh; ++e) hb_trace[7 * e + 6] = t.k_hb[e];
        return bbmodel::write_output(t, values, state, positions, names, field, bb, angles, hits);
    } catch (const std::exception&) { return 625; }
}
